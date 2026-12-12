import cv2
import numpy as np
import streamlit as st
import torch
from transformers import CLIPModel, CLIPProcessor

ARACLAR = [
    "BMW 1 Series", "BMW 3 Series", "BMW 5 Series", "BMW X5",
    "Mercedes A-Class", "Mercedes C-Class", "Mercedes E-Class", "Mercedes GLC",
    "Audi A3", "Audi A4", "Audi A6", "Audi Q5",
    "Volkswagen Polo", "Volkswagen Golf", "Volkswagen Passat",
    "Volkswagen Tiguan", "Volkswagen T-Roc",
    "Skoda Octavia", "Skoda Superb", "Skoda Fabia", "Seat Leon", "Seat Ibiza",
    "Fiat Egea", "Fiat Linea", "Fiat Doblo", "Fiat 500",
    "Renault Clio", "Renault Megane", "Renault Captur", "Renault Fluence",
    "Dacia Duster", "Dacia Sandero",
    "Toyota Corolla", "Toyota Yaris", "Toyota C-HR", "Toyota RAV4",
    "Honda Civic", "Honda CR-V", "Honda Jazz",
    "Hyundai i10", "Hyundai i20", "Hyundai Elantra", "Hyundai Tucson",
    "Kia Ceed", "Kia Sportage", "Kia Rio",
    "Ford Fiesta", "Ford Focus", "Ford Kuga", "Ford Mondeo",
    "Opel Corsa", "Opel Astra", "Opel Insignia",
    "Peugeot 208", "Peugeot 301", "Peugeot 3008", "Peugeot 508",
    "Citroen C3", "Citroen C-Elysee", "Citroen C4",
    "Nissan Qashqai", "Nissan Juke", "Mazda 3", "Mazda CX-5",
    "Volvo S60", "Volvo XC60", "Mini Cooper", "Suzuki Vitara",
    "Tesla Model 3", "Togg T10X",
]


@st.cache_resource
def clip_yukle():
    ad = "openai/clip-vit-large-patch14"
    return CLIPModel.from_pretrained(ad), CLIPProcessor.from_pretrained(ad)

TAKMA_AD = {
    "Fiat Egea": "Fiat Tipo",
    "Togg T10X": "Togg T10X electric SUV",
}

SABLONLAR = [
    "a photo of a {}, a type of car",
    "a photo of the front of a {}",
    "a photo of a {} on the road",
    "a {} car",
]


def tahmin_goster(araba):
    model, islemci = clip_yukle()
    toplam = 0
    with torch.no_grad():
        for sablon in SABLONLAR:
            adlar = [TAKMA_AD.get(a, a) for a in ARACLAR]
            metinler = [sablon.format(a) for a in adlar]
            girdi = islemci(text=metinler, images=araba, return_tensors="pt", padding=True)
            toplam = toplam + model(**girdi).logits_per_image.softmax(dim=1)[0]
    skorlar = (toplam / len(SABLONLAR)).tolist()

    markalar = {}
    for ad, skor in zip(ARACLAR, skorlar):
        marka = ad.split()[0]
        markalar[marka] = markalar.get(marka, 0) + skor
    en_marka = max(markalar, key=markalar.get)
    marka_guven = markalar[en_marka]

    st.subheader("Marka ve model tahmini")
    if marka_guven >= 0.5:
        adaylar = sorted(
            [(s, i) for i, (a, s) in enumerate(zip(ARACLAR, skorlar))
             if a.split()[0] == en_marka], reverse=True)
        st.success(f"Tahmin: {ARACLAR[adaylar[0][1]]}")
        st.write(f"**Marka: {en_marka}** (%{marka_guven * 100:.0f})")
        for skor, sira in adaylar[:3]:
            pay = skor / marka_guven
            st.progress(min(pay, 1.0),
                        text=f"{ARACLAR[sira]}: %{pay * 100:.0f} ({en_marka} içinde)")
        return ARACLAR[adaylar[0][1]]

    st.warning("Model emin değil: fotoğraf küçük ya da net değil olabilir. "
               "En olası üç araç aşağıda.")
    ilk3 = sorted(zip(skorlar, range(len(ARACLAR))), reverse=True)[:3]
    for skor, sira in ilk3:
        st.progress(min(skor, 1.0), text=f"{ARACLAR[sira]}: %{skor * 100:.0f}")
    return ARACLAR[ilk3[0][1]]
        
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