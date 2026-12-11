import numpy as np
import cv2
import torch
import streamlit as st
from tanima import ARACLAR, clip_yukle


def olasiliklar(resimler):
    model, islemci = clip_yukle()
    metinler = [f"a photo of a {a}" for a in ARACLAR]
    girdi = islemci(text=metinler, images=resimler, return_tensors="pt", padding=True)
    with torch.no_grad():
        return model(**girdi).logits_per_image.softmax(dim=1).numpy()


def isi_haritasi(araba, n):
    dizi = np.array(araba)
    h, w = dizi.shape[:2]
    ortalama = dizi.mean(axis=(0, 1)).astype(np.uint8)

    resimler = [dizi]
    for i in range(n):
        for j in range(n):
            kopya = dizi.copy()
            kopya[i * h // n:(i + 1) * h // n, j * w // n:(j + 1) * w // n] = ortalama
            resimler.append(kopya)

    p = olasiliklar(resimler)
    sinif = p[0].argmax()
    dusus = np.clip(p[0, sinif] - p[1:, sinif], 0, None).reshape(n, n)
    if dusus.max() > 0:
        dusus = dusus / dusus.max()

    buyuk = cv2.resize(dusus.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    sayilar = np.clip(buyuk * 255, 0, 255).astype(np.uint8)
    renkli = cv2.cvtColor(cv2.applyColorMap(sayilar, cv2.COLORMAP_JET), cv2.COLOR_BGR2RGB)
    harita = cv2.addWeighted(dizi, 0.5, renkli, 0.5, 0)
    return harita, ARACLAR[sinif], p[0, sinif]


def isi_goster(araba):
    st.subheader("🔥 Yapay zekâ nereye bakıyor?")
    st.write("Fotoğrafın bir bölümü kapatılınca tahmin ne kadar düşüyorsa, "
             "orası o kadar önemlidir. Kırmızı alanlar kararı en çok etkileyenler.")
    n = st.select_slider("Izgara boyutu", [4, 6, 8], value=6)
    if not st.checkbox("Isı haritasını hesapla"):
        return
    with st.spinner("Hesaplanıyor, bu biraz sürebilir..."):
        harita, ad, olasilik = isi_haritasi(araba, n)
    sol, sag = st.columns(2)
    sol.image(araba, caption="Araç")
    sag.image(harita, caption=f"{ad} tahmini (%{olasilik * 100:.0f}) için ısı haritası")