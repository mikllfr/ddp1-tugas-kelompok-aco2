"""Hero: judul "Mau ikut apa?" dan kotak pencarian."""

import streamlit as st

from core.config import HERO_TITLE, SEARCH_PLACEHOLDER, SHOW_HERO_ILLUSTRATION
from core.state import KEY_SEARCH, on_search_change
from utils.html import esc, one_line


def render_hero() -> None:
    art = (
        '<div class="ay-hero__art"><span class="material-symbols-outlined">campaign</span></div>'
        if SHOW_HERO_ILLUSTRATION
        else ""
    )
    st.markdown(
        one_line(
            f"""
            <div class="ay-hero">
              <div class="ay-hero__title" role="heading" aria-level="1">{esc(HERO_TITLE)}</div>
              {art}
            </div>
            """
        ),
        unsafe_allow_html=True,
    )
    with st.container(key="search_box"):
        st.text_input(
            "Cari kegiatan",
            key=KEY_SEARCH,
            placeholder=SEARCH_PLACEHOLDER,
            label_visibility="collapsed",
            on_change=on_search_change,
        )
