"""Menyuntikkan CSS ke halaman Streamlit.

Urutan: token tema (CSS variable) -> file .css per komponen -> aturan khusus
state tema (posisi & ikon knob tombol ganti tema).
"""

from functools import lru_cache
from pathlib import Path
from urllib.parse import quote

import streamlit as st

from styles.tokens import css_variables

_STYLES_DIR = Path(__file__).parent
_CSS_FILES = (
    "base.css",      # font, kanvas, tata letak
    "header.css",    # header & tombol tema
    "hero.css",      # judul & pencarian
    "filters.css",   # chip kategori, status bar, sort
    "cards.css",     # kartu kegiatan
    "feedback.css",  # empty state & muat lebih banyak
)

_SUN_SVG = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
    "stroke='#f59e0b' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>"
    "<circle cx='12' cy='12' r='4'/>"
    "<path d='M12 2v2M12 20v2M4.22 4.22l1.42 1.42M18.36 18.36l1.42 1.42M2 12h2M20 12h2"
    "M4.22 19.78l1.42-1.42M18.36 5.64l1.42-1.42'/></svg>"
)
_MOON_SVG = (
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' "
    "stroke='#000000' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'>"
    "<path d='M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z'/><path d='M19 3v4'/><path d='M21 5h-4'/></svg>"
)


@lru_cache(maxsize=None)
def _read(name: str) -> str:
    return (_STYLES_DIR / name).read_text(encoding="utf-8")


def _data_uri(svg: str) -> str:
    return 'url("data:image/svg+xml,' + quote(svg, safe="") + '")'


def _toggle_state_css(dark: bool) -> str:
    """Knob di kanan + matahari (terang) atau di kiri + bulan (gelap)."""
    offset = "0px" if dark else "28px"
    icon = _data_uri(_MOON_SVG if dark else _SUN_SVG)
    return (
        ".st-key-theme_toggle button::after{"
        f"transform:translateX({offset});background-image:{icon};"
        "}"
    )


def build_css(dark: bool) -> str:
    parts = [_read("base.css")]  # @import font harus berada paling awal
    parts.append(css_variables(dark))
    parts.extend(_read(name) for name in _CSS_FILES[1:])
    parts.append(_toggle_state_css(dark))
    return "\n".join(parts)


def inject_styles(dark: bool) -> None:
    st.markdown(f"<style>{build_css(dark)}</style>", unsafe_allow_html=True)
