"""Session state & callback Streamlit.

Semua state UI dikumpulkan di sini: tema, kategori, kata kunci, urutan, dan
jumlah kartu yang ditampilkan. Callback dijalankan Streamlit sebelum rerun.
"""

import streamlit as st

from core.config import (
    DEFAULT_SORT,
    HIDE_EXPIRED,
    PAGE_SIZE,
    REFERENCE_DATE,
)
from core.filters import filter_and_sort
from data.opportunities import OPPORTUNITIES

# Key widget (juga dipakai CSS lewat kelas `.st-key-<key>`)
KEY_CATEGORY = "category"
KEY_SEARCH = "search"


def init_state() -> None:
    defaults = {
        "dark": False,  # HTML asli mulai dari mode terang
        KEY_CATEGORY: "all",
        KEY_SEARCH: "",
        "sort": DEFAULT_SORT,
        "displayed_count": PAGE_SIZE,
        "scroll_to_feed": False,
    }
    for key, value in defaults.items():
        st.session_state.setdefault(key, value)


def get_results():
    """Daftar kegiatan yang sudah difilter & diurutkan sesuai state saat ini."""
    return filter_and_sort(
        OPPORTUNITIES,
        category=st.session_state[KEY_CATEGORY] or "all",
        query=st.session_state[KEY_SEARCH] or "",
        sort=st.session_state["sort"],
        hide_expired=HIDE_EXPIRED,
        today=REFERENCE_DATE,
    )


# --- Callback ---------------------------------------------------------------
def toggle_theme() -> None:
    st.session_state["dark"] = not st.session_state["dark"]


def on_category_change() -> None:
    # st.pills mengizinkan klik ulang untuk membatalkan pilihan -> anggap 'Semua'
    if st.session_state.get(KEY_CATEGORY) is None:
        st.session_state[KEY_CATEGORY] = "all"
    st.session_state["displayed_count"] = PAGE_SIZE


def on_search_change() -> None:
    st.session_state["displayed_count"] = PAGE_SIZE


def set_sort(value: str) -> None:
    # Urutan berubah, jumlah kartu yang tampil dipertahankan (sama seperti JS asli)
    st.session_state["sort"] = value


def reset_filters() -> None:
    st.session_state[KEY_CATEGORY] = "all"
    st.session_state[KEY_SEARCH] = ""
    st.session_state["displayed_count"] = PAGE_SIZE


def load_more() -> None:
    total = len(get_results())
    if st.session_state["displayed_count"] >= total:
        # Mode "Sembunyikan": kembali ke halaman pertama dan scroll ke atas feed
        st.session_state["displayed_count"] = PAGE_SIZE
        st.session_state["scroll_to_feed"] = True
    else:
        st.session_state["displayed_count"] += PAGE_SIZE
