import cv2
import numpy as np
import streamlit as st
import torch
from transformers import CLIPModel, CLIPProcessor

ARACLAR = [
    "BMW 1 Series", "BMW 3 Series", "BMW 5 Series",
    "Mercedes A-Class", "Mercedes C-Class", "Mercedes E-Class",
    "Audi A3", "Audi A4", "Audi A6",
    "Volkswagen Polo", "Volkswagen Golf", "Volkswagen Passat",
    "Fiat Egea", "Renault Clio", "Renault Megane",
    "Toyota Corolla", "Honda Civic", "Ford Focus", "Ford Fiesta",
    "Hyundai i20", "Opel Astra", "Opel Corsa",
    "Peugeot 3008", "Dacia Duster", "Togg T10X",
]


@st.cache_resource
def clip_yukle():
    ad = "openai/clip-vit-base-patch32"
    return CLIPModel.from_pretrained(ad), CLIPProcessor.from_pretrained(ad)


def tahmin_goster(araba):
    model, islemci = clip_yukle()
    metinler = [f"a photo of a {arac}" for arac in ARACLAR]
    girdi = islemci(text=metinler, images=araba, return_tensors="pt", padding=True)
    with torch.no_grad():
        skorlar = model(**girdi).logits_per_image.softmax(dim=1)[0]

    st.subheader("Marka ve model tahmini")
    en_iyiler = skorlar.topk(3)
    if en_iyiler.values[0].item() < 0.40:
        st.warning("Model emin değil. Daha net bir fotoğraf dene.")
    else:
        st.success(f"Tahmin: {ARACLAR[en_iyiler.indices[0].item()]}")

    for skor, sira in zip(en_iyiler.values.tolist(), en_iyiler.indices.tolist()):
        st.progress(skor, text=f"{ARACLAR[sira]}: %{skor * 100:.1f}")
    return ARACLAR[en_iyiler.indices[0].item()]
        
def renk_goster(araba):
    dizi = np.array(araba)
    h, w = dizi.shape[:2]
    orta = dizi[int(h * 0.40):int(h * 0.75), int(w * 0.25):int(w * 0.75)]
    hsv = cv2.cvtColor(orta, cv2.COLOR_RGB2HSV)
    ton, doygunluk, parlaklik = cv2.split(hsv)

    kosullar = [
        parlaklik < 60,
        (doygunluk < 40) & (parlaklik > 150),
        doygunluk < 40,
        (ton < 10) | (ton >= 170),
        ton < 25,
        ton < 35,
        ton < 85,
        ton < 130,
    ]
    renkler = ["Siyah", "Beyaz", "Gri", "Kırmızı", "Turuncu", "Sarı", "Yeşil", "Mavi"]
    piksel_renkleri = np.select(kosullar, renkler, default="Mor")
    adlar, sayilar = np.unique(piksel_renkleri, return_counts=True)
    st.info(f"Tahmini renk: {adlar[sayilar.argmax()]}")