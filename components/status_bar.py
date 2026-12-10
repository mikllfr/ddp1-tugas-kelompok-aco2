"""Bar status: jumlah pendaftaran yang tersedia + dropdown urutan."""

import streamlit as st

from core.config import SORT_OPTIONS
from core.state import set_sort
from utils.html import one_line


def _counter_html(total: int) -> str:
    return one_line(
        f"""
        <div class="ay-status">
          <span class="ay-status__dot"></span>
          <span class="ay-status__label">Pendaftaran yang tersedia:</span>
          <span class="ay-count">{total}</span>
        </div>
        """
    )


def render_status_bar(total: int) -> None:
    active = st.session_state["sort"]
    with st.container(key="status_bar"):
        left, right = st.columns([3, 2], vertical_alignment="center")
        with left:
            st.markdown(_counter_html(total), unsafe_allow_html=True)
        with right:
            with st.container(key="sort_menu"):
                with st.popover(f"Urutkan: {SORT_OPTIONS[active]}"):
                    for sort_id, label in SORT_OPTIONS.items():
                        st.button(
                            label,
                            key=f"sort_{sort_id}",
                            on_click=set_sort,
                            args=(sort_id,),
                            icon=":material/check:" if sort_id == active else None,
                            use_container_width=True,
                        )
    # Tandai item urutan yang aktif (bold + latar menu aktif)
    st.markdown(
        f"<style>.st-key-sort_{active} button{{"
        "background:var(--ay-menu-active-bg)!important;"
        "color:var(--ay-menu-active-text)!important;font-weight:600}}</style>",
        unsafe_allow_html=True,
    )
