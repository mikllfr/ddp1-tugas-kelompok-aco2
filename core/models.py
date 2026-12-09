"""Struktur data murni (tanpa dependensi Streamlit)."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Chip:
    """Label kecil di panel detail kartu (mis. 'Sisa 6 hari pendaftaran')."""

    icon: str  # nama ikon Material Symbols
    text: str


@dataclass(frozen=True)
class Opportunity:
    """Satu kegiatan/peluang yang ditampilkan sebagai kartu."""

    id: str
    category: str  # kepanitiaan | beasiswa | lomba | magang
    category_label: str
    category_meta: str
    title: str
    tagline: str
    deadline: date
    dates_label: str
    location: str
    location_icon: str
    eligibility: str
    eligibility_icon: str
    org_name: str
    icon: str
    icon_color: str
    glow_color: str
    banner_from: str
    banner_via: str
    banner_to: str
    badge_bg: str
    badge_text: str
    accent_color: str
    about_text: str
    chips: tuple[Chip, ...]
    reg_url: str
    cal_start: str  # format YYYYMMDD untuk Google Calendar
    cal_end: str


@dataclass(frozen=True)
class Category:
    """Satu chip filter kategori."""

    id: str
    label: str
    icon: str  # nama ikon Material Symbols
