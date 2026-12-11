import streamlit as st
from PIL import Image, ImageOps
import cv2
import numpy as np
from kasa import kasa_goster
from ultralytics import YOLO
from tanima import tahmin_goster, renk_goster
from deney import deney_goster
from plaka import plaka_gizle
from tema import tema_uygula
from karsilastir import karsilastir_goster

@st.cache_resource
def model_yukle():
    return YOLO("yolov8n.pt")


def arabayi_bul(resim):
    # 2 = car, 5 = bus, 7 = truck
    sonuc = model_yukle()(resim, classes=[2, 5, 7])[0]
    kutular = sonuc.boxes.xyxy.tolist()
    if not kutular:
        return None, None
    en_buyuk = max(kutular, key=lambda k: (k[2] - k[0]) * (k[3] - k[1]))
    koordinat = [int(x) for x in en_buyuk]
    return resim.crop(koordinat), koordinat


def kutu_ciz(dizi, koordinat):
    x1, y1, x2, y2 = koordinat
    kopya = dizi.copy()
    kalinlik = max(2, dizi.shape[1] // 200)
    cv2.rectangle(kopya, (x1, y1), (x2, y2), (0, 255, 0), kalinlik)
    return kopya


tema_uygula()

if st.sidebar.radio("Mod", ["Tek araç", "Karşılaştır"]) == "Karşılaştır":
    karsilastir_goster(arabayi_bul)
    st.stop()
kaynak = st.radio("Fotoğraf kaynağı", ["Galeriden yükle", "Kamera"])
if kaynak == "Kamera":
    dosya = st.camera_input("Fotoğraf çek")
else:
    dosya = st.file_uploader("Araç fotoğrafı seç", type=["jpg", "jpeg", "png"])

st.sidebar.header("Kenar ayarları")
alt_esik = st.sidebar.slider("Alt eşik", 0, 255, 50)
ust_esik = st.sidebar.slider("Üst eşik", 0, 255, 150)

if dosya is not None:
    resim = ImageOps.exif_transpose(Image.open(dosya)).convert("RGB")
    _, kutu = arabayi_bul(resim)
    resim = plaka_gizle(resim, kutu)
    dizi = np.array(resim)

    gri = cv2.cvtColor(dizi, cv2.COLOR_RGB2GRAY)
    bulanik = cv2.GaussianBlur(gri, (5, 5), 0)
    kontrast = cv2.equalizeHist(gri)
    kenar = cv2.Canny(bulanik, alt_esik, ust_esik)

    st.image(resim, caption="Orijinal fotoğraf")
    sol, sag = st.columns(2)
    sol.image(gri, caption="Gri tonlama")
    sag.image(bulanik, caption="Gaussian bulanıklaştırma")
    sol.image(kontrast, caption="Histogram eşitleme")
    sag.image(kenar, caption="Canny kenar tespiti")

    st.subheader("Araç tespiti")
    araba, koordinat = arabayi_bul(resim)
    if araba is None:
        st.warning("Fotoğrafta araç bulunamadı.")
    else:
        st.image(kutu_ciz(dizi, koordinat), caption="Tespit edilen araç")
        st.image(araba, caption="Kırpılan araç")
        model_adi = tahmin_goster(araba)
        renk_goster(araba)
        kasa_goster(model_adi)
        deney_goster(araba)