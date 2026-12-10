import streamlit as st
from PIL import Image, ImageOps
import cv2
import numpy as np

st.title("🚗 Araç Tanıma Uygulaması")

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