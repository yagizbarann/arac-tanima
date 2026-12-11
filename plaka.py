from ultralytics import YOLO
from huggingface_hub import hf_hub_download
import streamlit as st
import numpy as np
import cv2
from PIL import Image


@st.cache_resource
def plaka_modeli():
    yol = hf_hub_download("morsetechlab/yolov11-license-plate-detection",
                          "license-plate-finetune-v1n.pt")
    return YOLO(yol)


def plaka_bul(dizi, koordinat):
    x1, y1, x2, y2 = koordinat
    araba = Image.fromarray(dizi[y1:y2, x1:x2])
    kutular = plaka_modeli()(araba, conf=0.25, imgsz=960)[0].boxes
    if len(kutular) == 0:
        return None
    en_iyi = int(kutular.conf.argmax())
    a, b, c, d = [int(v) for v in kutular.xyxy[en_iyi].tolist()]
    pay = (d - b) // 5  # kenarlardan biraz taşır
    a, b = max(0, a - pay), max(0, b - pay)
    return (x1 + a, y1 + b, c + pay - a, d + pay - b)

def plaka_gizle(resim, koordinat):
    if not st.sidebar.checkbox("Plakayı gizle", value=True):
        return resim
    dizi = np.array(resim)
    yukseklik, genislik = dizi.shape[:2]
    kutu = plaka_bul(dizi, koordinat) if koordinat else None

    if st.sidebar.checkbox("Plaka alanını elle seç"):
        x = st.sidebar.slider("Soldan (%)", 0, 90, 40) * genislik // 100
        y = st.sidebar.slider("Üstten (%)", 0, 90, 60) * yukseklik // 100
        w = st.sidebar.slider("Genişlik (%)", 5, 60, 20) * genislik // 100
        h = st.sidebar.slider("Yükseklik (%)", 2, 30, 8) * yukseklik // 100
        kutu = (x, y, w, h)

    if kutu is None:
        st.warning("Plaka bulunamadı, soldan elle seçebilirsin.")
        return resim

    x, y, w, h = kutu
    alan = dizi[y:y + h, x:x + w]
    if alan.size:
        dizi[y:y + h, x:x + w] = cv2.GaussianBlur(alan, (0, 0), max(8, w // 10))
    return Image.fromarray(dizi)