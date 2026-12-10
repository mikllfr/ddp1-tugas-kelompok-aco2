"""Snippet JavaScript kecil lewat iframe tak terlihat (components.iframe).

Iframe ini same-origin dengan halaman Streamlit sehingga bisa mengakses
``window.parent.document``. Dipakai untuk dua hal yang tidak bisa dilakukan
Streamlit murni: shortcut Cmd/Ctrl+K dan smooth-scroll.
"""

import time
import streamlit as st


def _run(script: str) -> None:
    # Komentar waktu membuat isi iframe selalu unik sehingga skrip dieksekusi ulang
    st.iframe(f"<script>{script}\n// {time.time()}</script>", height=1)


def inject_search_shortcut() -> None:
    st.iframe(
        """
        <script>
        // kode shortcut Anda
        </script>
        """,
        width="content",
        height="content",
    )


def scroll_to(element_id: str) -> None:
    """Scroll halus ke elemen dengan id tertentu."""
    _run(
        f"""
        const el = window.parent.document.getElementById("{element_id}");
        if (el) el.scrollIntoView({{ behavior: "smooth", block: "start" }});
        """
    )
