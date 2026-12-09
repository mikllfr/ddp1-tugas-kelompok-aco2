"""Header tetap: logo AktifYuk + tombol ganti tema terang/gelap."""

import streamlit as st

from core.config import APP_TITLE
from core.state import toggle_theme
from utils.html import esc, one_line

_LOGO = one_line(
    f"""
    <div class="ay-logo">
      <div class="ay-logo__mark"></div>
      <span class="ay-logo__name">{esc(APP_TITLE)}</span>
    </div>
    """
)


def render_header(dark: bool) -> None:
    target = "Light Mode" if dark else "Dark Mode"
    with st.container(key="app_header"):
        st.markdown(_LOGO, unsafe_allow_html=True)
        # Teks tombol disembunyikan lewat CSS (header.css); yang tampil hanya pill + knob
        st.button(
            "Ganti tema",
            key="theme_toggle",
            on_click=toggle_theme,
            help=f"Switch to {target}",
        )
