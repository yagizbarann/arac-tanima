import cv2
import numpy as np
import streamlit as st
import torch
from transformers import CLIPModel, CLIPProcessor
from referans import referans_bul, REF_ESIK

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
    "Tesla Model 3", "Tesla Model Y", "Tesla Model S", "Tesla Model X",
    "Togg T10X",
]


@st.cache_resource
def clip_yukle():
    ad = "openai/clip-vit-large-patch14"
    return CLIPModel.from_pretrained(ad), CLIPProcessor.from_pretrained(ad)

TAKMA_AD = {
    "Fiat Egea": "Fiat Tipo",
}

SABLONLAR = [
    "a photo of a {}, a type of car",
    "a photo of the front of a {}",
    "a photo of a {} on the road",
    "a {} car",
]

GOVDE_TIPLERI = ["sedan", "hatchback", "SUV", "station wagon", "minivan"]
KISA = {"s": "sedan", "h": "hatchback", "suv": "SUV", "w": "station wagon", "van": "minivan"}
GOVDE = {
    "BMW 1 Series": "h", "BMW 3 Series": "s w", "BMW 5 Series": "s w", "BMW X5": "suv",
    "Mercedes A-Class": "h s", "Mercedes C-Class": "s w", "Mercedes E-Class": "s w",
    "Mercedes GLC": "suv", "Audi A3": "h s", "Audi A4": "s w", "Audi A6": "s w",
    "Audi Q5": "suv", "Volkswagen Polo": "h", "Volkswagen Golf": "h w",
    "Volkswagen Passat": "s w", "Volkswagen Tiguan": "suv", "Volkswagen T-Roc": "suv",
    "Skoda Octavia": "h s w", "Skoda Superb": "h s w", "Skoda Fabia": "h w",
    "Seat Leon": "h w", "Seat Ibiza": "h", "Fiat Egea": "s h w", "Fiat Linea": "s",
    "Fiat Doblo": "van", "Fiat 500": "h", "Renault Clio": "h", "Renault Megane": "h s w",
    "Renault Captur": "suv", "Renault Fluence": "s", "Dacia Duster": "suv",
    "Dacia Sandero": "h", "Toyota Corolla": "s h w", "Toyota Yaris": "h",
    "Toyota C-HR": "suv", "Toyota RAV4": "suv", "Honda Civic": "s h", "Honda CR-V": "suv",
    "Honda Jazz": "h", "Hyundai i10": "h", "Hyundai i20": "h", "Hyundai Elantra": "s",
    "Hyundai Tucson": "suv", "Kia Ceed": "h w", "Kia Sportage": "suv", "Kia Rio": "h s",
    "Ford Fiesta": "h", "Ford Focus": "h s w", "Ford Kuga": "suv", "Ford Mondeo": "s h w",
    "Opel Corsa": "h", "Opel Astra": "h s w", "Opel Insignia": "s h w",
    "Peugeot 208": "h", "Peugeot 301": "s", "Peugeot 3008": "suv", "Peugeot 508": "s h w",
    "Citroen C3": "h", "Citroen C-Elysee": "s", "Citroen C4": "h suv",
    "Nissan Qashqai": "suv", "Nissan Juke": "suv", "Mazda 3": "h s", "Mazda CX-5": "suv",
    "Volvo S60": "s", "Volvo XC60": "suv", "Mini Cooper": "h", "Suzuki Vitara": "suv",
    "Tesla Model 3": "s", "Tesla Model Y": "suv", "Tesla Model S": "s h",
    "Tesla Model X": "suv", "Togg T10X": "suv",
}


def govde_olasiliklari(araba):
    model, islemci = clip_yukle()
    metinler = [f"a photo of a {g} car" for g in GOVDE_TIPLERI]
    girdi = islemci(text=metinler, images=araba, return_tensors="pt", padding=True)
    with torch.no_grad():
        p = model(**girdi).logits_per_image.softmax(dim=1)[0].tolist()
    return dict(zip(GOVDE_TIPLERI, p))


def model_skorlari(araba):
    model, islemci = clip_yukle()
    adlar = [TAKMA_AD.get(a, a) for a in ARACLAR]
    toplam = 0
    with torch.no_grad():
        for sablon in SABLONLAR:
            metinler = [sablon.format(a) for a in adlar]
            girdi = islemci(text=metinler, images=araba,
                            return_tensors="pt", padding=True)
            toplam = toplam + model(**girdi).logits_per_image.softmax(dim=1)[0]
    skorlar = (toplam / len(SABLONLAR)).tolist()

    govde = govde_olasiliklari(araba)
    yeni = []
    for ad, s in zip(ARACLAR, skorlar):
        kodlar = GOVDE.get(ad)
        if kodlar:
            s = s * (0.1 + sum(govde[KISA[k]] for k in kodlar.split()))
        yeni.append(s)
    toplam_skor = sum(yeni)
    return [s / toplam_skor for s in yeni]


def tahmin_goster(araba):
    ref = referans_bul(araba)
    if ref:
        st.sidebar.caption(f"En yakın referans: {ref[0]} (benzerlik %{ref[1] * 100:.0f})")
    if ref and ref[1] >= REF_ESIK:
        st.subheader("Marka ve model tahmini")
        st.success(f"Tahmin: {ref[0]} (referans fotoğraflarla eşleşti)")
        st.caption(f"Benzerlik: %{ref[1] * 100:.0f}")
        return ref[0]

    skorlar = model_skorlari(araba)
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
        (doygunluk < 65) & (parlaklik > 150),
        doygunluk < 65,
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