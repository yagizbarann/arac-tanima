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
from karsilastir import karsilastir_goster, standart_boyut
from isi import isi_goster
from renk import palet_goster
from bilgi import bilgi_goster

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


st.set_page_config(page_title="Araç Tanıma", page_icon="🚘", layout="wide")
tema_uygula()

if st.sidebar.radio("Mod", ["Tek araç", "Karşılaştır"]) == "Karşılaştır":
    karsilastir_goster(arabayi_bul)
    st.stop()

kaynak = st.sidebar.radio("Fotoğraf kaynağı", ["Galeriden yükle", "Kamera"])
if kaynak == "Kamera":
    dosya = st.sidebar.camera_input("Fotoğraf çek")
else:
    dosya = st.sidebar.file_uploader("Araç fotoğrafı seç", type=["jpg", "jpeg", "png"])

if dosya is None:
    st.info("👈 Başlamak için soldan bir araç fotoğrafı yükle.")
    st.stop()

resim = ImageOps.exif_transpose(Image.open(dosya)).convert("RGB")
if resim.width < 800:
    oran = 800 / resim.width
    resim = resim.resize((800, int(resim.height * oran)), Image.LANCZOS)
_, kutu = arabayi_bul(resim)
resim = plaka_gizle(resim, kutu)
dizi = np.array(resim)
araba, koordinat = arabayi_bul(resim)
if araba is None:
    st.warning("Fotoğrafta araç bulunamadı.")
    st.stop()

sol, sag = st.columns([3, 2], gap="large")
sol.image(standart_boyut(Image.fromarray(kutu_ciz(dizi, koordinat))), caption="Tespit edilen araç")
with sag:
    model_adi = tahmin_goster(araba)
    renk_goster(araba)

t1, t2, t3, t4, t5, t6 = st.tabs(["🔧 Kasa ve ilanlar", "🖼️ Görüntü işleme", "🧪 Laboratuvar", "🔥 Isı haritası", "🎨 Renk paleti", "ℹ️ Araç bilgisi"])
with t1:
    kasa_goster(model_adi, araba)
with t2:
    alt = st.slider("Alt eşik", 0, 255, 50)
    ust = st.slider("Üst eşik", 0, 255, 150)
    gri = cv2.cvtColor(dizi, cv2.COLOR_RGB2GRAY)
    bulanik = cv2.GaussianBlur(gri, (5, 5), 0)
    adimlar = [("Gri tonlama", gri), ("Bulanıklaştırma", bulanik),
               ("Histogram eşitleme", cv2.equalizeHist(gri)),
               ("Canny", cv2.Canny(bulanik, alt, ust))]
    for sutun, (ad, sonuc) in zip(st.columns(4), adimlar):
        sutun.image(sonuc, caption=ad)
with t3:
    deney_goster(araba)
with t4:
    isi_goster(araba)
with t5:
    palet_goster(araba)
with t6:
    bilgi_goster(model_adi)