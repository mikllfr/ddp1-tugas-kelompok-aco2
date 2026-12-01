import re
from urllib.parse import quote
import streamlit as st
from events import *
from styles import *
from components import *

# ---------------------------------------------------------------
# Konfigurasi halaman (harus pertama)
# ---------------------------------------------------------------
st.set_page_config(
    page_title="AktifYuk — Temukan Peluang",
    page_icon="🎯",
    layout="wide",
)


def _version_tuple(v: str):
    return tuple(int(x) for x in re.findall(r"\d+", v)[:2])


if _version_tuple(st.__version__) < (1, 40):
    st.error(
        f"Versi Streamlit kamu {st.__version__}. Aplikasi ini butuh versi 1.40 ke atas.\n\n"
        "Jalankan: `python -m pip install -U streamlit`"
    )
    st.stop()

