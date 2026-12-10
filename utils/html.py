"""Helper kecil untuk membangun HTML yang aman dipakai di st.markdown."""

from html import escape
from urllib.parse import quote


def esc(value: object) -> str:
    """Escape teks untuk disisipkan ke HTML (isi elemen maupun atribut)."""
    return escape(str(value), quote=True)


def one_line(markup: str) -> str:
    """Ratakan HTML multi-baris menjadi satu baris.

    Markdown menganggap baris yang diindentasi >= 4 spasi sebagai code block dan
    baris kosong mengakhiri blok HTML, jadi HTML yang dikirim ke st.markdown
    harus tanpa indentasi dan tanpa baris kosong.
    """
    return " ".join(line.strip() for line in markup.splitlines() if line.strip())


def encode_uri_component(value: str) -> str:
    """Padanan encodeURIComponent() di JavaScript."""
    return quote(value, safe="-_.!~*'()")
