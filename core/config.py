"""Konstanta & pengaturan aplikasi. Ubah perilaku app dari sini."""

from datetime import date

from core.models import Category

APP_TITLE = "AktifYuk"
PAGE_ICON = "🔥"

# --- Pagination ("Muat lebih banyak") ---------------------------------------
PAGE_SIZE = 5  # jumlah kartu awal sekaligus tambahan per klik

# --- Kegiatan kedaluwarsa ----------------------------------------------------
# HTML asli menyembunyikan kegiatan yang tenggatnya sudah lewat dari hari ini.
# Seluruh data contoh bertanggal 2025, jadi dengan True semua kartu akan hilang
# dan yang tampil hanya empty state. Set True saat data sudah memakai tanggal
# yang masih berlaku.
HIDE_EXPIRED = False
REFERENCE_DATE: date | None = None  # None = pakai date.today()

# --- Filter kategori ---------------------------------------------------------
CATEGORIES: tuple[Category, ...] = (
    Category("all", "Semua", "group"),
    Category("kepanitiaan", "Kepanitiaan", "badge"),
    Category("beasiswa", "Beasiswa", "school"),
    Category("lomba", "Lomba", "emoji_events"),
    Category("magang", "Magang", "work"),
)

# --- Pengurutan --------------------------------------------------------------
SORT_OPTIONS: dict[str, str] = {
    "nearest": "Tenggat Terdekat",
    "furthest": "Tenggat Terjauh",
}
DEFAULT_SORT = "nearest"

# --- Hero --------------------------------------------------------------------
HERO_TITLE = "Mau ikut apa?"
SEARCH_PLACEHOLDER = "Cari kegiatan, organisasi, atau kata kunci..."
# Ilustrasi megafon ada di markup HTML asli, tetapi tidak pernah tampil di sana
# (memakai breakpoint `xs:` yang tidak ada di Tailwind). Aktifkan jika mau.
SHOW_HERO_ILLUSTRATION = False
