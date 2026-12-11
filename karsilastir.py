import streamlit as st
import numpy as np
import cv2
import torch
from PIL import Image, ImageOps
from tanima import ARACLAR, clip_yukle, renk_goster
from kasa import KASALAR
from plaka import plaka_bul
from fiyat import fiyat_araligi
import re


def model_tahmin(araba):
    model, islemci = clip_yukle()
    metinler = [f"a photo of a {a}" for a in ARACLAR]
    girdi = islemci(text=metinler, images=araba, return_tensors="pt", padding=True)
    with torch.no_grad():
        return model(**girdi).logits_per_image.argmax().item()


def arac_karti(no, arabayi_bul):
    bilgi = {"Model": "-", "Yıllar": "-", "Motor": "-", "Yakıt": "-",
             "Güç": "-", "Fiyat": "-", "Taban-tavan": "-"}
    fiyat = 0
    dosya = st.file_uploader(f"{no}. araç", type=["jpg", "jpeg", "png"], key=f"dosya{no}")
    if dosya is None:
        return bilgi, fiyat
    resim = ImageOps.exif_transpose(Image.open(dosya)).convert("RGB")
    araba, koordinat = arabayi_bul(resim)
    if araba is None:
        st.warning("Araç bulunamadı.")
        return bilgi, fiyat

    dizi = np.array(resim)
    kutu = plaka_bul(dizi, koordinat)
    if kutu:
        x, y, w, h = kutu
        dizi[y:y + h, x:x + w] = cv2.GaussianBlur(dizi[y:y + h, x:x + w], (0, 0), max(8, w // 10))
    araba = Image.fromarray(dizi).crop(koordinat)

    st.image(araba)
    renk_goster(araba)
    ad = st.selectbox("Model (yanlışsa düzelt)", ARACLAR,
                      index=model_tahmin(araba), key=f"model{no}")
    bilgi["Model"] = ad
    fiyat = st.number_input("En fazla fiyat (TL)", min_value=0, step=10000, key=f"fiyat{no}")
    if fiyat:
        bilgi["Fiyat"] = f"{fiyat:,} TL".replace(",", ".")

    if ad in KASALAR:
        adres, kasalar = KASALAR[ad]
        secim = st.selectbox("Kasa", list(kasalar), key=f"kasa{no}")
        ilk, son, motor, guc = kasalar[secim]
        bilgi.update({"Yıllar": f"{ilk}-{son}", "Motor": motor,
                      "Yakıt": motor.split()[-1], "Güç": guc})
        bilgi["Taban-tavan"] = fiyat_araligi(ad, secim)
        sahibinden = f"https://www.sahibinden.com/{adres}?a5_min={ilk}&a5_max={son}"
        arabam = f"https://www.arabam.com/ikinci-el/otomobil/{adres}?minyear={ilk}&maxyear={son}"
        if fiyat:
            sahibinden += f"&price_max={fiyat}"
            arabam += f"&maxprice={fiyat}"
        st.link_button("Sahibinden", sahibinden)
    else:
        arabam = f"https://www.arabam.com/ikinci-el/otomobil?searchText={ad.replace(' ', '+')}"
        if fiyat:
            arabam += f"&maxprice={fiyat}"
    st.link_button("Arabam.com", arabam)
    return bilgi, fiyat


def karsilastir_goster(arabayi_bul):
    sol, sag = st.columns(2)
    with sol:
        bir, _ = arac_karti(1, arabayi_bul)
    with sag:
        iki, _ = arac_karti(2, arabayi_bul)

    st.subheader("Karşılaştırma")
    bir.pop("Taban-tavan", None)
    iki.pop("Taban-tavan", None)
    st.table({"Özellik": list(bir), "1. araç": list(bir.values()), "2. araç": list(iki.values())})
    oneri_goster(bir, iki)


def ortalama(yazi):
    sayilar = [int(s) for s in re.findall(r"\d+", yazi)]
    return sum(sayilar) / len(sayilar) if sayilar else 0


def oneri_goster(bir, iki):
    st.subheader("Yakıt masrafı ve sistem önerisi")
    st.caption("Varsayılan litre fiyatları: Burdur, 11 Aralık 2026")
    c1, c2, c3 = st.columns(3)
    benzin = c1.number_input("Benzin (TL/L)", value=74.80, step=0.10)
    motorin = c2.number_input("Motorin (TL/L)", value=88.10, step=0.10)
    km = c3.number_input("Yıllık km", value=15000, step=1000)

    # model: (yaklaşık tüketim L/100 km, konfor 1-10)
    varsayilan = {
        "BMW 3 Series": (5.8, 9), "Volkswagen Golf": (5.2, 8),
        "Fiat Egea": (6.5, 6), "Toyota Corolla": (6.5, 7),
        "Honda Civic": (6.8, 7), "Renault Clio": (5.0, 6),
    }
    araclar = []
    for no, (sutun, bilgi) in enumerate(zip(st.columns(2), [bir, iki]), 1):
        ad = bilgi["Model"]
        tuketim, konfor = varsayilan.get(ad, (6.5, 7))
        fiyat = sutun.number_input(f"{no}. araç ilan fiyatı (TL)", min_value=0, step=10000)
        tuketim = sutun.number_input(f"{no}. araç tüketimi (L/100 km)", 3.0, 20.0, tuketim, key=f"t{no}{ad}")
        litre = motorin if bilgi["Yakıt"] == "dizel" else benzin
        masraf = km / 100 * tuketim * litre
        if bilgi["Yakıt"] != "-":
            tutar = f"{masraf:,.0f}".replace(",", ".")
            sutun.metric(f"Yıllık yakıt ({bilgi['Yakıt']})", f"{tutar} TL")
        araclar.append((ad, fiyat, masraf, konfor, ortalama(bilgi["Yıllar"])))

    if not all(a[1] and a[4] for a in araclar):
        st.info("Öneri için iki aracın kasa bilgisi ve ilan fiyatı gerekli.")
        return

    en_ucuz = min(a[1] for a in araclar)
    en_az = min(a[2] for a in araclar)
    en_yeni = max(a[4] for a in araclar)
    puanlar = [30 * en_ucuz / f + 25 * en_az / m + 25 * k / 10 + 20 * (y - 2000) / (en_yeni - 2000)
               for _, f, m, k, y in araclar]

    for no, (sutun, puan) in enumerate(zip(st.columns(2), puanlar), 1):
        sutun.metric(f"{no}. araç puanı", f"{puan:.0f} / 100")
    if abs(puanlar[0] - puanlar[1]) < 3:
        st.success("İki araç birbirine çok yakın.")
    else:
        i = 0 if puanlar[0] > puanlar[1] else 1
        st.success(f"Önerim: {i + 1}. araç ({araclar[i][0]})")