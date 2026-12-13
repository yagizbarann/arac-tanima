from pathlib import Path
import torch
import streamlit as st
from PIL import Image

# Her araç için referans/ klasörüne bir alt klasör açılır: referans/Togg_T10X/1.jpg ...
REF_KLASOR = Path(__file__).with_name("referans")
REF_ESIK = 0.85 


def goruntu_vektoru(model, islemci, resimler):
    girdi = islemci(images=resimler, return_tensors="pt")
    with torch.no_grad():
        v = model.get_image_features(**girdi)
    if not torch.is_tensor(v):
        e = getattr(v, "image_embeds", None)
        v = e if e is not None else v.pooler_output
    return torch.nn.functional.normalize(v, dim=-1)


@st.cache_resource
def referans_yukle():
    from tanima import clip_yukle
    model, islemci = clip_yukle()
    veri = {}
    if not REF_KLASOR.exists():
        return veri
    for klasor in REF_KLASOR.iterdir():
        if not klasor.is_dir():
            continue
        resimler = [Image.open(d).convert("RGB") for d in klasor.iterdir()
                    if d.suffix.lower() in (".jpg", ".jpeg", ".png")]
        if resimler:
            veri[klasor.name.replace("_", " ")] = goruntu_vektoru(model, islemci, resimler)
    return veri


def referans_bul(araba):
    veri = referans_yukle()
    if not veri:
        return None
    from tanima import clip_yukle
    model, islemci = clip_yukle()
    q = goruntu_vektoru(model, islemci, [araba])[0]
    return max(((ad, float((v @ q).max())) for ad, v in veri.items()),
               key=lambda x: x[1])
