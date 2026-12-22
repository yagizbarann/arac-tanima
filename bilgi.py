import streamlit as st

MARKA_ULKE = {
    "BMW": "Almanya", "Mercedes": "Almanya", "Audi": "Almanya", "Volkswagen": "Almanya",
    "Opel": "Almanya", "Skoda": "Çekya", "Seat": "İspanya", "Fiat": "İtalya",
    "Renault": "Fransa", "Peugeot": "Fransa", "Citroen": "Fransa", "Dacia": "Romanya",
    "Toyota": "Japonya", "Honda": "Japonya", "Nissan": "Japonya", "Mazda": "Japonya",
    "Suzuki": "Japonya", "Hyundai": "Güney Kore", "Kia": "Güney Kore", "Ford": "ABD",
    "Tesla": "ABD", "Volvo": "İsveç", "Mini": "İngiltere", "Togg": "Türkiye",
}

# Yaklaşık sınıflandırma (hafızadan, kesin değildir)
SEGMENT = {
    "Fiat 500": "A (şehir aracı)", "Hyundai i10": "A (şehir aracı)",
    "Volkswagen Polo": "B (küçük)", "Seat Ibiza": "B (küçük)", "Skoda Fabia": "B (küçük)",
    "Renault Clio": "B (küçük)", "Opel Corsa": "B (küçük)", "Ford Fiesta": "B (küçük)",
    "Peugeot 208": "B (küçük)", "Citroen C3": "B (küçük)", "Kia Rio": "B (küçük)",
    "Hyundai i20": "B (küçük)", "Toyota Yaris": "B (küçük)", "Honda Jazz": "B (küçük)",
    "Dacia Sandero": "B (küçük)", "Mini Cooper": "B (küçük)", "Peugeot 301": "B (küçük sedan)",
    "Citroen C-Elysee": "B (küçük sedan)",
    "Volkswagen Golf": "C (kompakt)", "Seat Leon": "C (kompakt)", "Skoda Octavia": "C (kompakt)",
    "Audi A3": "C (kompakt)", "Mercedes A-Class": "C (kompakt)", "BMW 1 Series": "C (kompakt)",
    "Renault Megane": "C (kompakt)", "Opel Astra": "C (kompakt)", "Ford Focus": "C (kompakt)",
    "Toyota Corolla": "C (kompakt)", "Honda Civic": "C (kompakt)", "Mazda 3": "C (kompakt)",
    "Kia Ceed": "C (kompakt)", "Fiat Egea": "C (kompakt)", "Citroen C4": "C (kompakt)",
    "Fiat Linea": "C (kompakt sedan)", "Renault Fluence": "C (kompakt sedan)",
    "Hyundai Elantra": "C (kompakt sedan)",
    "Volkswagen Passat": "D (orta)", "Skoda Superb": "D (orta)", "Audi A4": "D (orta)",
    "BMW 3 Series": "D (orta)", "Mercedes C-Class": "D (orta)", "Volvo S60": "D (orta)",
    "Opel Insignia": "D (orta)", "Ford Mondeo": "D (orta)", "Peugeot 508": "D (orta)",
    "Tesla Model 3": "D (orta)",
    "BMW 5 Series": "E (üst orta)", "Mercedes E-Class": "E (üst orta)", "Audi A6": "E (üst orta)",
    "Tesla Model S": "F (üst sınıf)",
    "Volkswagen T-Roc": "Kompakt SUV", "Toyota C-HR": "Kompakt SUV", "Renault Captur": "Kompakt SUV",
    "Nissan Juke": "Kompakt SUV", "Suzuki Vitara": "Kompakt SUV",
    "Volkswagen Tiguan": "Orta SUV", "Nissan Qashqai": "Orta SUV", "Ford Kuga": "Orta SUV",
    "Kia Sportage": "Orta SUV", "Hyundai Tucson": "Orta SUV", "Peugeot 3008": "Orta SUV",
    "Mazda CX-5": "Orta SUV", "Dacia Duster": "Orta SUV", "Toyota RAV4": "Orta SUV",
    "Honda CR-V": "Orta SUV", "Audi Q5": "Orta SUV", "Mercedes GLC": "Orta SUV",
    "Volvo XC60": "Orta SUV", "Tesla Model Y": "Orta SUV", "Togg T10X": "Orta SUV",
    "BMW X5": "Büyük SUV", "Tesla Model X": "Büyük SUV",
    "Fiat Doblo": "Hafif ticari (kombi)",
}

# Türkiye'de üretilen ya da üretilmiş modeller (haber ve üretici sitelerinden doğrulandı)
TURKIYE_URETIMI = {
    "Fiat Egea", "Fiat Doblo", "Fiat Linea", "Renault Clio", "Renault Megane",
    "Renault Fluence", "Toyota Corolla", "Toyota C-HR", "Hyundai i20", "Hyundai i10",
    "Honda Civic", "Togg T10X",
}


def bilgi_goster(model_adi):
    from kasa import KASALAR
    from tanima import GOVDE, KISA

    st.subheader(f"ℹ️ {model_adi} hakkında")
    marka = model_adi.split()[0]
    kasalar = KASALAR.get(model_adi, ("", {}))[1]

    c1, c2, c3 = st.columns(3)
    c1.metric("Marka ülkesi", MARKA_ULKE.get(marka, "-"))
    c2.metric("Sınıf", SEGMENT.get(model_adi, "-"))
    govde = GOVDE.get(model_adi)
    c3.metric("Gövde tipi", KISA[govde.split()[0]] if govde else "-")

    if kasalar:
        ilk = min(k[0] for k in kasalar.values())
        son = max(k[1] for k in kasalar.values())
        yakitlar = sorted({k[2].split()[-1] for k in kasalar.values()})
        d1, d2, d3 = st.columns(3)
        d1.metric("Üretim yılları", f"{ilk}-{son}")
        d2.metric("Yakıt türü", ", ".join(yakitlar))
        d3.metric("Kasa sayısı", len(kasalar))

    if model_adi in TURKIYE_URETIMI:
        st.success("🇹🇷 Bu modelin bazı kasaları Türkiye'de üretildi (ya da üretiliyor).")
    st.caption("Sınıf, marka ülkesi ve üretim bilgisi yaklaşıktır, resmi kaynaklardan doğrulanabilir.")
