"""Daftar kartu kegiatan."""

from typing import Sequence

import streamlit as st

from components.opportunity_card import render_card_html
from core.models import Opportunity


def render_feed(items: Sequence[Opportunity]) -> None:
    # Jangkar untuk scroll-ke-atas saat tombol "Sembunyikan" diklik
    st.markdown('<div id="feed-anchor" class="ay-anchor"></div>', unsafe_allow_html=True)
    with st.container(key="feed"):
        for item in items:
            st.markdown(render_card_html(item), unsafe_allow_html=True)
