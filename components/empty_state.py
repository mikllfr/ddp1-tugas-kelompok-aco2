"""Tampilan saat tidak ada kegiatan yang cocok dengan filter/pencarian."""

import streamlit as st

from core.state import reset_filters
from utils.html import esc, one_line


def _copy(query: str) -> tuple[str, str]:
    if query:
        return (
            "Tidak ada kegiatan yang cocok",
            f'Tidak ada kegiatan yang cocok dengan kata kunci "{query}". '
            "Coba gunakan kata kunci lain atau bersihkan pencarian.",
        )
    return (
        "Belum ada kegiatan untuk kategori ini",
        "Peluang baru sedang dikurasi oleh tim. Coba periksa kembali kategori "
        "lainnya atau kembali ke opsi Semua.",
    )


def render_empty_state(query: str) -> None:
    title, desc = _copy(query.strip())
    with st.container(key="empty_state"):
        st.markdown(
            one_line(
                f"""
                <div class="ay-empty">
                  <div class="ay-empty__icon"><span class="material-symbols-outlined">search_off</span></div>
                  <div class="ay-empty__title" role="heading" aria-level="3">{esc(title)}</div>
                  <p class="ay-empty__desc">{esc(desc)}</p>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )
        st.button(
            "Tampilkan Semua Kegiatan",
            key="reset_filters",
            icon=":material/refresh:",
            on_click=reset_filters,
        )
