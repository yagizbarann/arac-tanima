from fiyat import fiyat_araligi
import streamlit as st

# yıl aralığı + örnek bir motor seçeneği (motor, güç)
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


def kasa_goster(model_adi):
    st.subheader("Kasa, özellikler ve fiyatlar")
    if model_adi not in KASALAR:
        st.info("Bu modelin kasa bilgisi henüz eklenmedi.")
        return
    adres, kasalar = KASALAR[model_adi]
    secim = st.selectbox("Kasayı seç", list(kasalar))
    ilk, son, motor, guc = kasalar[secim]

    sol, sag = st.columns(2)
    sol.metric("Örnek motor", motor)
    sag.metric("Güç", guc)

    link = f"https://www.sahibinden.com/{adres}?a5_min={ilk}&a5_max={son}"
    st.link_button("Sahibinden'de ilanları gör", link)
    link2 = f"https://www.arabam.com/ikinci-el/otomobil/{adres}?minyear={ilk}&maxyear={son}"
    st.link_button("Arabam.com'da ilanları gör", link2)