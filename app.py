"""AktifYuk - titik masuk aplikasi Streamlit.

Jalankan dengan:  streamlit run app.py
"""

import streamlit as st

from core.config import APP_TITLE, PAGE_ICON

# set_page_config harus menjadi perintah Streamlit pertama
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=PAGE_ICON,
    layout="wide",
    initial_sidebar_state="collapsed",
)

from components.category_filter import render_category_filter  # noqa: E402
from components.empty_state import render_empty_state  # noqa: E402
from components.feed import render_feed  # noqa: E402
from components.header import render_header  # noqa: E402
from components.hero import render_hero  # noqa: E402
from components.load_more import render_load_more  # noqa: E402
from components.status_bar import render_status_bar  # noqa: E402
from core.filters import visible_items  # noqa: E402
from core.state import KEY_SEARCH, get_results, init_state  # noqa: E402
from styles.loader import inject_styles  # noqa: E402
from utils.js import inject_search_shortcut, scroll_to  # noqa: E402


def main() -> None:
    init_state()
    inject_styles(dark=st.session_state["dark"])
    render_header(dark=st.session_state["dark"])

    results = get_results()
    displayed = st.session_state["displayed_count"]

    with st.container(key="page"):
        render_hero()
        render_category_filter()
        render_status_bar(total=len(results))

        if results:
            render_feed(visible_items(results, displayed))
            render_load_more(total=len(results), displayed_count=displayed)
        else:
            render_empty_state(query=st.session_state[KEY_SEARCH] or "")

    inject_search_shortcut()
    if st.session_state.pop("scroll_to_feed", False):
        scroll_to("feed-anchor")


main()
