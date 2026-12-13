import streamlit as st

# Yaklaşık kullanılabilir batarya kapasiteleri (kWh), kutudan değiştirilebilir
BATARYA = {"Tesla Model 3": 60, "Tesla Model Y": 60, "Tesla Model S": 95,
           "Tesla Model X": 95, "Togg T10X": 52}


def yolculuk_goster(hesaplar):
    st.subheader("🛣️ Yolculuk hesaplayıcı")
    st.caption("Seçtiğin mesafede aracın ne kadar yakıt ya da elektrik harcadığını "
               "ve ne kadar tuttuğunu gösterir.")
    mesafe = st.number_input("Yol (km)", min_value=1, value=100, step=50)

    sutunlar = st.columns(max(len(hesaplar), 1))
    for sira, (sutun, (ad, yakit, tuketim, birim)) in enumerate(zip(sutunlar, hesaplar)):
        if yakit == "-":
            continue
        miktar = mesafe / 100 * tuketim
        maliyet = miktar * birim
        olcu = "kWh" if yakit == "elektrik" else "L"

        sutun.markdown(f"**{ad}** ({yakit})")
        sutun.metric(f"{mesafe} km'de harcanan", f"{miktar:.1f} {olcu}")
        sutun.metric("Yol maliyeti", f"{maliyet:,.0f} TL".replace(",", "."))
        sutun.metric("100 km maliyeti", f"{tuketim * birim:,.0f} TL".replace(",", "."))

        if yakit == "elektrik":
            kapasite = sutun.number_input("Batarya (kWh)", min_value=20, max_value=120,
                                          value=BATARYA.get(ad, 60), key=f"batarya{sira}")
            menzil = kapasite / tuketim * 100
            sutun.metric("Tam şarjla menzil", f"{menzil:.0f} km")
            sutun.metric(f"{mesafe} km için şarj sayısı", f"{mesafe / menzil:.1f}")
    st.caption("Menzil teorik hesaptır. Kışın ve yüksek hızda gerçek değer düşer.")
