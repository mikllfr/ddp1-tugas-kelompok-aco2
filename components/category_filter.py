"""Chip filter kategori: Semua, Kepanitiaan, Beasiswa, Lomba, Magang."""

import streamlit as st

from core.config import CATEGORIES
from core.state import KEY_CATEGORY, on_category_change

_LABELS = {c.id: f":material/{c.icon}: {c.label}" for c in CATEGORIES}


def render_category_filter() -> None:
    with st.container(key="category_filter"):
        _, center_col, _ = st.columns([1.1, 3.5, 1.11])
        with center_col:
            st.pills(
                "Kategori",
                options=[c.id for c in CATEGORIES],
                format_func=lambda category_id: _LABELS[category_id],
                selection_mode="single",
                key=KEY_CATEGORY,
                on_change=on_category_change,
                label_visibility="collapsed",
            )
