import html
import re
from urllib.parse import quote
import streamlit as st
from events import *
from styles import CSS


# ---------------------------------------------------------------
# Helper
# ---------------------------------------------------------------
def esc(x) -> str:
    return html.escape(str(x), quote=True)


def squash_css(s: str) -> str:
    """Hapus baris kosong: baris kosong memutus blok HTML di st.markdown."""
    return "\n".join(line.rstrip() for line in s.splitlines() if line.strip())


def cal_url(title, sub, dates, loc) -> str:
    return (
        "https://calendar.google.com/calendar/render?action=TEMPLATE"
        f"&text={quote(title, safe='!()')}&dates={dates}"
        f"&details={quote(sub, safe='!()')}&location={quote(loc, safe='!()')}"
    )


def inject_css() -> None:
    st.markdown(f"<style>\n{squash_css(CSS)}\n</style>", unsafe_allow_html=True)


# ---------------------------------------------------------------
# Builder HTML (satu baris, tanpa baris kosong & tanpa indentasi,
# supaya tidak dibaca sebagai blok kode Markdown)
# ---------------------------------------------------------------
def navbar_html() -> str:
    return (
        '<div class="ay"><div class="ay-nav">'
        '<div class="logo"><div class="sq"></div></div>'
        '<span class="brand">AktifYuk</span>'
        "</div></div>"
    )


def hero_html() -> str:
    return (
        '<div class="ay"><div class="hero"><div class="hwrap">'
        '<div class="htitle">Mau ikut apa?</div>'
        '<div class="mega"><span class="ms">campaign</span><span class="mdot"></span></div>'
        "</div></div></div>"
    )


def status_html(n: int) -> str:
    return (
        '<div class="ay"><div class="sbar"><div class="sl">'
        '<span class="ping"></span><span class="lbl">Kurasi Terkini</span>'
        f'<span class="cnt">{n} Aktif Minggu Ini</span></div>'
        '<div class="sort"><span>Urutkan: Tenggat Terdekat</span>'
        '<span class="ms">expand_more</span></div></div></div>'
    )


def card_header_html(c: dict) -> str:
    banner_bg = f"linear-gradient(135deg,{c['g_from']},{c['g_via']},#080d1e)"
    glow_bg = f"radial-gradient(ellipse at top,{c['glow']},transparent 70%)"
    return (
        '<div class="ay"><div class="head">'
        f'<div class="banner" style="background:{banner_bg}">'
        f'<div class="glow" style="background:{glow_bg}"></div>'
        f'<span class="ms" style="color:{c["icon_color"]};filter:drop-shadow(0 0 8px {c["icon_glow"]})">{esc(c["icon"])}</span>'
        f'<span class="bn">{esc(c["banner"])}</span></div>'
        '<div class="cbody"><div class="row">'
        f'<span class="badge" style="background:{c["badge_bg"]};color:{c["badge_fg"]}">{esc(c["cat_label"])}</span>'
        f'<span class="tag">• {esc(c["tag"])}</span></div>'
        f'<div class="ctitle">{esc(c["title"])}</div>'
        f'<div class="csub">{esc(c["sub"])}</div>'
        '<div class="meta">'
        f'<div class="mi"><span class="ms">calendar_today</span><span>{esc(c["date"])}</span></div>'
        f'<div class="mi"><span class="ms">{esc(c["loc_icon"])}</span><span>{esc(c["loc"])}</span></div>'
        f'<div class="mi"><span class="ms">{esc(c["elig_icon"])}</span><span>{esc(c["elig"])}</span></div>'
        "</div></div></div></div>"
    )


def card_panel_html(c: dict) -> str:
    return (
        '<div class="ay"><div class="panel">'
        f'<div class="h3"><span class="dot" style="background:{c["dot"]}"></span>Tentang Kegiatan</div>'
        f'<p>{esc(c["about"])}</p>'
        '<div class="pills">'
        f'<div class="pill"><span class="ms">{esc(c["pill1"][0])}</span><span>{esc(c["pill1"][1])}</span></div>'
        f'<div class="pill"><span class="ms">{esc(c["pill2"][0])}</span><span>{esc(c["pill2"][1])}</span></div>'
        "</div></div></div>"
    )


def card_actions_html(c: dict) -> str:
    cal = cal_url(c["title"], c["sub"], c["cal_dates"], c["loc"])
    return (
        '<div class="ay"><div class="acts">'
        f'<a class="bell" href="{esc(cal)}" target="_blank" rel="noopener noreferrer" aria-label="Notify">'
        '<span class="ms">notifications</span></a>'
        f'<a class="reg" href="{esc(c["url"])}" target="_blank" rel="noopener noreferrer">'
        '<span>Register</span><span class="ms">open_in_new</span></a>'
        "</div></div>"
    )


def empty_html(query: str) -> str:
    if query:
        title = "Tidak ada kegiatan yang cocok"
        desc = (
            f'Tidak ada kegiatan yang cocok dengan kata kunci "{esc(query)}". '
            "Coba gunakan kata kunci lain atau bersihkan pencarian."
        )
    else:
        title = "Belum ada kegiatan untuk kategori ini"
        desc = (
            "Peluang baru sedang dikurasi oleh tim. Coba periksa kembali kategori "
            "lainnya atau kembali ke opsi Semua."
        )
    return (
        '<div class="ay"><div class="empty">'
        '<div class="ico"><span class="ms">search_off</span></div>'
        f'<div class="et">{title}</div><div class="ed">{desc}</div>'
        "</div></div>"
    )


def aside_html() -> str:
    return (
        '<div class="ay"><div class="aside">'
        '<div class="a1"><span class="ms">bolt</span>'
        "<span>1,420 mahasiswa sedang menjelajah peluang saat ini</span></div>"
        '<div class="a2"><span>Muat lebih banyak</span><span class="ms">arrow_downward</span></div>'
        "</div></div>"
    )


# ---------------------------------------------------------------
# State & callback
# ---------------------------------------------------------------
if "open_ids" not in st.session_state:
    st.session_state.open_ids = {1}  # kartu pertama terbuka (seperti di HTML)
if "cat" not in st.session_state:
    st.session_state.cat = "all"
if "q" not in st.session_state:
    st.session_state.q = ""


def toggle_card(card_id: int) -> None:
    st.session_state.open_ids.symmetric_difference_update({card_id})


def reset_filters() -> None:
    st.session_state.q = ""
    st.session_state.cat = "all"


def haystack(c: dict) -> str:
    return " ".join(
        [
            c["banner"], c["cat_label"], c["tag"], c["title"], c["sub"], c["date"],
            c["loc"], c["elig"], c["about"], c["pill1"][1], c["pill2"][1],
        ]
    ).lower()


# ---------------------------------------------------------------
# Render
# ---------------------------------------------------------------
inject_css()
st.markdown(navbar_html(), unsafe_allow_html=True)
st.markdown(hero_html(), unsafe_allow_html=True)

with st.container(key="search_box"):
    st.text_input(
        "Cari kegiatan",
        key="q",
        placeholder="Cari kegiatan, organisasi, atau kata kunci...",
        label_visibility="collapsed",
    )

with st.container(key="chips"):
    st.pills(
        "Filter kategori",
        options=[k for k, _, _ in CATEGORIES],
        format_func=lambda k: CAT_FORMAT[k],
        selection_mode="single",
        key="cat",
        label_visibility="collapsed",
    )

query = (st.session_state.q or "").strip()
category = st.session_state.cat or "all"  # jika pill di-deselect → "Semua"

visible = [
    c
    for c in CARDS
    if (category == "all" or c["cat"] == category)
    and (not query or query.lower() in c["title"].lower() or query.lower() in haystack(c))
]

st.markdown(status_html(len(visible)), unsafe_allow_html=True)

with st.container(key="feed"):
    for c in visible:
        is_open = c["id"] in st.session_state.open_ids
        with st.container(key=f"card_{c['id']}"):
            left, right = st.columns([24, 1], vertical_alignment="top")
            with left:
                st.markdown(card_header_html(c), unsafe_allow_html=True)
            with right:
                st.button(
                    ":material/info:",
                    key=f"info_{c['id']}",
                    type="primary" if is_open else "secondary",
                    on_click=toggle_card,
                    args=(c["id"],),
                    help="Tutup detail" if is_open else "Lihat detail",
                )
            if is_open:
                st.markdown(card_panel_html(c), unsafe_allow_html=True)
            st.markdown(card_actions_html(c), unsafe_allow_html=True)

    if not visible:
        with st.container(key="empty_state"):
            st.markdown(empty_html(query), unsafe_allow_html=True)
            st.button(
                ":material/refresh: Tampilkan Semua Kegiatan",
                key="reset_btn",
                on_click=reset_filters,
            )

st.markdown(aside_html(), unsafe_allow_html=True)
