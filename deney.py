import streamlit as st
import numpy as np
import cv2
import torch
from tanima import ARACLAR, clip_yukle


def tahmin_et(dizi):
    model, islemci = clip_yukle()
    metinler = [f"a photo of a {arac}" for arac in ARACLAR]
    girdi = islemci(text=metinler, images=dizi, return_tensors="pt", padding=True)
    with torch.no_grad():
        skorlar = model(**girdi).logits_per_image.softmax(dim=1)[0]
    sira = skorlar.argmax().item()
    return f"{ARACLAR[sira]} (%{skorlar[sira].item() * 100:.1f})"


def boz(dizi, parlaklik, bulaniklik, gurultu):
    sonuc = cv2.convertScaleAbs(dizi, alpha=1, beta=0)
    sonuc = np.clip(sonuc.astype(float) + parlaklik, 0, 255)
    if bulaniklik > 0:
        k = 2 * bulaniklik + 1
        sonuc = cv2.GaussianBlur(sonuc, (k, k), 0)
    rastgele = np.random.default_rng(1)
    sonuc = sonuc + rastgele.normal(0, gurultu, sonuc.shape)
    return np.clip(sonuc, 0, 255).astype(np.uint8)


def duzelt(dizi):
    temiz = cv2.medianBlur(dizi, 3)  # gürültü azaltma
    lab = cv2.cvtColor(temiz, cv2.COLOR_RGB2LAB)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    lab[:, :, 0] = clahe.apply(lab[:, :, 0])  # kontrast artırma
    return cv2.cvtColor(lab, cv2.COLOR_LAB2RGB)


def deney_goster(araba):
    st.subheader("🧪 Dayanıklılık laboratuvarı")
    parlaklik = st.slider("Parlaklık", -150, 100, 0)
    bulaniklik = st.slider("Bulanıklık", 0, 15, 0)
    gurultu = st.slider("Gürültü", 0, 100, 0)

    bozuk = boz(np.array(araba), parlaklik, bulaniklik, gurultu)
    duzeltilmis = duzelt(bozuk)

    sol, sag = st.columns(2)
    sol.image(bozuk, caption="Bozulmuş")
    sol.write(tahmin_et(bozuk))
    sag.image(duzeltilmis, caption="Düzeltilmiş")
    sag.write(tahmin_et(duzeltilmis))