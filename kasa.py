import streamlit as st
from kasa_ek import EK
import torch
from tanima import clip_yukle, GOVDE

KASALAR = {
    "BMW 3 Series": ("bmw-3-serisi", {
        "E90 (2005-2011)": (2005, 2011, "320d 2.0 dizel", "163-184 hp"),
        "F30 (2012-2015)": (2012, 2015, "320d 2.0 dizel", "184 hp"),
        "F30 makyajlı (2015-2018)": (2015, 2018, "320d 2.0 dizel", "190 hp"),
        "G20 (2019-2026)": (2019, 2026, "320d 2.0 dizel", "190 hp"),
    }),
    "Volkswagen Golf": ("volkswagen-golf", {
        "Golf 7 (2013-2016)": (2013, 2016, "1.6 TDI dizel", "105-110 hp"),
        "Golf 7.5 (2017-2020)": (2017, 2020, "1.6 TDI dizel", "115 hp"),
        "Golf 8 (2020-2026)": (2020, 2026, "1.5 TSI benzin", "130-150 hp"),
    }),
    "Fiat Egea": ("fiat-egea", {
        "İlk kasa (2015-2020)": (2015, 2020, "1.4 Fire benzin", "95 hp"),
        "Makyajlı (2020-2026)": (2020, 2026, "1.4 Fire benzin", "95 hp"),
    }),
    "Toyota Corolla": ("toyota-corolla", {
        "E150 (2007-2013)": (2007, 2013, "1.33 benzin", "99 hp"),
        "E170 (2013-2018)": (2013, 2018, "1.6 benzin", "132 hp"),
        "E210 (2019-2026)": (2019, 2026, "1.5-1.6 benzin", "123-132 hp"),
    }),
    "Honda Civic": ("honda-civic", {
        "9. nesil (2012-2016)": (2012, 2016, "1.6 benzin", "125 hp"),
        "10. nesil (2016-2021)": (2016, 2021, "1.6 benzin", "125 hp"),
        "11. nesil (2022-2026)": (2022, 2026, "1.5 turbo benzin", "129 hp"),
    }),
    "Renault Clio": ("renault-clio", { 
        "Clio 4 (2012-2019)": (2012, 2019, "1.5 dCi dizel", "75-90 hp"),
        "Clio 5 (2019-2026)": (2019, 2026, "1.0 TCe benzin", "90-100 hp"),
    }),
}

KASALAR.update(EK)
KASALAR["Tesla Model 3"] = ("", {
    "Model 3 (2019-2023)": (2019, 2023, "Arkadan itişli elektrik", "283 hp"),
    "Model 3 Highland (2023-2026)": (2023, 2026, "Arkadan itişli elektrik", "283 hp"),
})
KASALAR["Togg T10X"] = ("", {
    "T10X (2023-2026)": (2023, 2026, "Arkadan itişli elektrik", "218 hp"),
    
})
KASALAR["Tesla Model Y"] = ("", {
    "Model Y (2022-2026)": (2022, 2026, "Arkadan itişli elektrik", "295 hp"),
})
KASALAR["Tesla Model S"] = ("", {
    "Model S (2014-2026)": (2014, 2026, "Çift motorlu elektrik", "670 hp"),
})
KASALAR["Tesla Model X"] = ("", {
    "Model X (2016-2026)": (2016, 2026, "Çift motorlu elektrik", "670 hp"),
})

# Kurala uymayan Sahibinden adresleri. Yanlış açılan bir model olursa doğrusunu buraya yaz.
OZEL_ADRES = {
    "Fiat Doblo": "minivan-panelvan-fiat-doblo-combi",
    "Fiat 500": "fiat-500-ailesi",
    # Tesla'nın SUV'ları da Sahibinden'de otomobil kategorisinde
    "Tesla Model Y": "tesla-model-y",
    "Tesla Model X": "tesla-model-x",
}


def suv_mu(ad):
    return GOVDE.get(ad) == "suv"


def model_slug(ad):
    """"Mercedes C-Class" -> "mercedes-benz-c-serisi", "Hyundai Tucson" -> "hyundai-tucson" """
    ad = ad.replace("Mercedes", "Mercedes-Benz").replace("-Class", " Serisi").replace("Series", "Serisi")
    return ad.lower().replace(" ", "-")


def slug_bul(ad, adres=""):
    if ad in OZEL_ADRES:
        return OZEL_ADRES[ad]
    # Sahibinden'de SUV'lar ayrı kategoride
    return ("arazi-suv-pickup-" if suv_mu(ad) else "") + model_slug(ad)


def ilan_linkleri(ad, adres, ilk, son, fiyat=0):
    slug = slug_bul(ad, adres)
    # Yıl filtresinin kodu kategoriye göre değişiyor: otomobilde a5, SUV'da a277
    yil = "a277" if slug.startswith("arazi-suv-pickup-") else "a5"
    sahibinden = f"https://www.sahibinden.com/{slug}?{yil}_min={ilk}&{yil}_max={son}"
    if fiyat:
        sahibinden += f"&price_max={fiyat}"

    if suv_mu(ad) and not ad.startswith("Tesla"):
        arabam = (f"https://www.arabam.com/ikinci-el/arazi-suv-pick-up/{model_slug(ad)}"
                  f"?minyear={ilk}&maxyear={son}")
    else:
        arama = ad.replace("Series", "Serisi").replace("-Class", " Serisi").replace(" ", "+")
        arabam = (f"https://www.arabam.com/ikinci-el/otomobil?searchText={arama}"
                  f"&minyear={ilk}&maxyear={son}")
    if fiyat:
        arabam += f"&maxprice={fiyat}"
    return sahibinden, arabam


def kasa_tahmin(araba, ad, kasalar):
    anahtar = ("kasa", ad, araba.size, hash(araba.tobytes()))
    if anahtar in st.session_state:
        return st.session_state[anahtar]
    model, islemci = clip_yukle()
    adlar = list(kasalar)
    toplam = 0
    with torch.no_grad():
        for sablon in ("a photo of a {} {}", "a {} {} car"):
            metinler = [sablon.format(ad, k) for k in adlar]
            girdi = islemci(text=metinler, images=araba,
                            return_tensors="pt", padding=True)
            toplam = toplam + model(**girdi).logits_per_image.softmax(dim=1)[0]
    skor = (toplam / 2).tolist()
    en = max(range(len(adlar)), key=lambda i: skor[i])
    st.session_state[anahtar] = (en, skor[en])
    return en, skor[en]


def kasa_goster(model_adi, araba=None):
    st.subheader("Kasa ve ilanlar")
    if model_adi not in KASALAR:
        st.info("Bu modelin kasa bilgisi henüz eklenmedi.")
        return
    adres, kasalar = KASALAR[model_adi]
    en, guven = 0, 0
    if araba is not None:
        en, guven = kasa_tahmin(araba, model_adi, kasalar)
        st.caption(f"Kasa tahmini: %{guven * 100:.0f} güvenle. Yanlışsa listeden değiştir.")
    secim = st.selectbox("Kasa", list(kasalar), index=en, key=f"kasa_sec_{model_adi}")
    ilk, son, motor, guc = kasalar[secim]

    sol, sag = st.columns(2)
    sol.metric("Örnek motor", motor)
    sag.metric("Güç", guc)

    sahibinden, arabam = ilan_linkleri(model_adi, adres, ilk, son)
    st.link_button("Sahibinden'de bu kasayı gör", sahibinden)
    st.link_button("Arabam.com'da bu kasayı gör", arabam)