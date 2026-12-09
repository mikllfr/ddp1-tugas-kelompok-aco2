"""Tombol "Muat lebih banyak (N lagi)" / "Sembunyikan"."""

import streamlit as st

from core.config import PAGE_SIZE
from core.filters import remaining_count, show_load_more
from core.state import load_more


def render_load_more(total: int, displayed_count: int) -> None:
    if not show_load_more(total, PAGE_SIZE):
        return
    remaining = remaining_count(total, displayed_count)
    if remaining > 0:
        label, icon = f"Muat lebih banyak ({remaining} lagi)", ":material/arrow_downward:"
    else:
        label, icon = "Sembunyikan", ":material/arrow_upward:"
    with st.container(key="load_more"):
        st.button(label, key="load_more_btn", icon=icon, on_click=load_more)
