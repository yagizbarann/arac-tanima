# (model, kasa): (taban, tavan) -> TL, ilanlardan bakıp doldur
TARIH = "Aralık 2026"

FIYATLAR = {
    ("BMW 3 Series", "F30 (2012-2015)"): (0, 0),
    ("BMW 3 Series", "F30 makyajlı (2015-2018)"): (0, 0),
    ("Fiat Egea", "İlk kasa (2015-2020)"): (0, 0),
    ("Toyota Corolla", "E210 (2019-2026)"): (0, 0),
}


def fiyat_araligi(model, kasa):
    taban, tavan = FIYATLAR.get((model, kasa), (0, 0))
    if not taban or not tavan:
        return "Henüz girilmedi"
    yazi = f"{taban:,} - {tavan:,} TL".replace(",", ".")
    return f"{yazi} ({TARIH})"