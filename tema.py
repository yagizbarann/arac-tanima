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
</style>
<div class="afis">
  <div class="baslik">🚘 Araç Tanıma</div>
  <div class="slogan">Bir kare yeter, gerisi bizde.</div>
</div>
""")