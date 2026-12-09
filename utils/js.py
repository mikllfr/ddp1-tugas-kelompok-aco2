"""Snippet JavaScript kecil lewat iframe tak terlihat (components.html).

Iframe ini same-origin dengan halaman Streamlit sehingga bisa mengakses
``window.parent.document``. Dipakai untuk dua hal yang tidak bisa dilakukan
Streamlit murni: shortcut Cmd/Ctrl+K dan smooth-scroll.
"""

import time

import streamlit.components.v1 as components


def _run(script: str) -> None:
    # Komentar waktu membuat isi iframe selalu unik sehingga skrip dieksekusi ulang
    components.html(f"<script>{script}\n// {time.time()}</script>", height=0)


def inject_search_shortcut() -> None:
    """Cmd/Ctrl + K memfokuskan kotak pencarian (fitur dari HTML asli)."""
    _run(
        """
        const parent = window.parent;
        if (!parent.__ayShortcutInstalled) {
          parent.__ayShortcutInstalled = true;
          parent.document.addEventListener("keydown", (e) => {
            if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
              e.preventDefault();
              const input = parent.document.querySelector(".st-key-search_box input");
              if (input) input.focus();
            }
          });
        }
        """
    )


def scroll_to(element_id: str) -> None:
    """Scroll halus ke elemen dengan id tertentu."""
    _run(
        f"""
        const el = window.parent.document.getElementById("{element_id}");
        if (el) el.scrollIntoView({{ behavior: "smooth", block: "start" }});
        """
    )
