import numpy as np
import cv2
import streamlit as st
from sklearn.cluster import KMeans


def palet_bul(araba, k):
    dizi = np.array(araba)
    h, w = dizi.shape[:2]
    orta = dizi[int(h * 0.2):int(h * 0.85), int(w * 0.1):int(w * 0.9)]
    kucuk = cv2.resize(orta, (80, 60)).reshape(-1, 3).astype(float)

    kume = KMeans(n_clusters=k, n_init=10, random_state=0).fit(kucuk)
    sayilar = np.bincount(kume.labels_, minlength=k)
    sira = np.argsort(-sayilar)
    renkler = kume.cluster_centers_[sira].astype(np.uint8)
    oranlar = sayilar[sira] / sayilar.sum()
    return renkler, oranlar

def renk_adi(renk):
    hsv = cv2.cvtColor(np.uint8([[renk]]), cv2.COLOR_RGB2HSV)[0, 0]
    ton, doygunluk, parlaklik = int(hsv[0]), int(hsv[1]), int(hsv[2])
    if parlaklik < 60:
        return "Siyah"
    if doygunluk < 40:
        if parlaklik > 200:
            return "Beyaz"
        if parlaklik > 140:
            return "Açık gri"
        return "Koyu gri"
    if ton < 10 or ton >= 170:
        return "Kırmızı"
    for sinir, ad in [(25, "Turuncu"), (35, "Sarı"), (85, "Yeşil"), (130, "Mavi")]:
        if ton < sinir:
            return ad
    return "Mor"

def palet_goster(araba):
    st.subheader("🎨 Renk paleti (K-Means)")
    st.write("Piksel renkleri birbirine yakın gruplara ayrılır, "
             "en kalabalık gruplar aracın baskın renkleridir.")
    k = st.slider("Renk sayısı", 3, 8, 5)
    renkler, oranlar = palet_bul(araba, k)

    serit = np.zeros((60, 600, 3), np.uint8)
    baslangic = 0
    for renk, oran in zip(renkler, oranlar):
        bitis = baslangic + int(oran * 600)
        serit[:, baslangic:bitis] = renk
        baslangic = bitis
    serit[:, baslangic:] = renkler[-1]
    st.image(serit, caption="Baskınlık sırasına göre palet")

    for renk, oran in zip(renkler, oranlar):
        r, g, b = [int(x) for x in renk]
        st.html(
            f'<div style="display:flex;align-items:center;gap:12px;margin:6px 0">'
            f'<div style="width:36px;height:36px;border-radius:8px;'
            f'background:rgb({r},{g},{b});border:1px solid #ffffff55"></div>'
            f'<b>{renk_adi(renk)}</b> · %{oran * 100:.0f}</div>'
        )