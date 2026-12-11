import streamlit as st


def tema_uygula():
    st.html("""
<style>
.stApp {
    background:
        radial-gradient(circle at 10% 20%, #ffd54a55, transparent 30%),
        radial-gradient(circle at 90% 35%, #ff6b8a44, transparent 30%),
        radial-gradient(circle at 20% 85%, #38c8ff55, transparent 35%),
        linear-gradient(160deg, #dbe7ff, #f4eaff, #e6fbff);
    background-attachment: fixed;
}
[data-testid="stFileUploader"] {
    background: white;
    border: 3px dashed #1f4e8c;
    border-radius: 18px;
    padding: 14px;
}
.stApp img { border-radius: 16px; box-shadow: 0 8px 22px #0b1d3a33; }
[data-testid="stLinkButton"] a {
    background: linear-gradient(90deg, #1f4e8c, #7b3fe4);
    color: white;
    border-radius: 30px;
}
[data-testid="stSidebar"] { background: #cfdcf0; }
.afis {
    background: linear-gradient(135deg, #0b1d3a, #1f4e8c);
    border-radius: 20px;
    padding: 40px 24px 24px;
    text-align: center;
    color: white;
}
.araba { font-size: 56px; }
.baslik { font-size: 40px; font-weight: 800; }
.slogan { font-size: 19px; color: #ffd54a; margin-top: 6px; }
.serit {
    height: 6px;
    margin-top: 24px;
    background: repeating-linear-gradient(90deg,
        #ffd54a 0 40px, transparent 40px 70px);
}
</style>
<div class="afis">
    <div class="araba">🚘</div>
    <div class="baslik">Araç Tanıma</div>
    <div class="slogan">Fotoğrafını çek, arabanı tanıyalım.</div>
    <div class="serit"></div>
</div>
""")