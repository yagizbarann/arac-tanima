import base64
from pathlib import Path
import streamlit as st


def tema_uygula():
    arka = ""
    dosya = Path(__file__).with_name("arkaplan.jpg")
    if dosya.exists():
        kod = base64.b64encode(dosya.read_bytes()).decode()
        arka = f"""
.stApp {{
    background: linear-gradient(#0e1117b3, #0e1117e6),
        url("data:image/jpeg;base64,{kod}") center / cover fixed;
}}
[data-testid="stHeader"] {{ background: transparent; }}
"""
    st.html("<style>" + arka + """
.afis { border-left: 8px solid #ffb000; border-radius: 14px; padding: 18px 26px;
        background: #1b212ccc; }
.baslik { font-size: 34px; font-weight: 800; color: white; }
.slogan { color: #ffb000; font-size: 17px; }
.stApp img { border-radius: 14px; }
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0b1d3a 0%, #121826 60%, #0e1117 100%);
    border-right: 3px solid #ffb000;
}
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    color: #ffb000;
    font-weight: 700;
    font-size: 13px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
}
[data-testid="stSidebar"] [data-baseweb="radio"] {
    background: #1b212ccc;
    border: 1px solid #2c3446;
    border-radius: 12px;
    padding: 8px 14px;
    margin: 4px 0;
    width: 100%;
    transition: all 0.15s;
}
[data-testid="stSidebar"] [data-baseweb="radio"]:hover {
    border-color: #ffb000;
    transform: translateX(3px);
}
[data-testid="stSidebar"] [data-baseweb="radio"]:has(input:checked) {
    background: linear-gradient(90deg, #ffb00040, #1b212c);
    border-color: #ffb000;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background: #1b212c;
    border: 2px dashed #ffb000;
    border-radius: 14px;
}
[data-testid="stSidebar"] [data-testid="stCheckbox"] {
    background: #1b212c99;
    border-radius: 10px;
    padding: 6px 10px;
    margin: 4px 0;
}
.yan-baslik { font-size: 22px; font-weight: 800; color: white; padding: 4px 0 14px; }
.yan-baslik span { display: block; font-size: 12px; font-weight: 400; color: #ffb000; margin-top: 2px; }
</style>
<div class="afis">
  <div class="baslik">🚘 Araç Tanıma</div>
  <div class="slogan">Bir kare yeter, gerisi bizde.</div>
</div>
""")
    with st.sidebar:
        st.html('<div class="yan-baslik">🚘 Araç Tanıma<span>Fotoğrafını yükle, gerisi bizde</span></div>')