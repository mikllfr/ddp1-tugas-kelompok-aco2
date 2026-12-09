"""Logika filter, pencarian, pengurutan, dan pagination.

Fungsi-fungsi di sini murni (tidak memakai Streamlit) sehingga mudah diuji.
Padanan JS asli: isNotExpired, getFilteredAndSortedData, dan hitungan di renderCards.
"""

from datetime import date
from typing import Sequence

from core.models import Opportunity


def is_not_expired(deadline: date, today: date | None = None) -> bool:
    """True jika tenggat belum lewat (tenggat hari ini masih dianggap aktif)."""
    today = today or date.today()
    return deadline >= today


def matches_query(item: Opportunity, query: str) -> bool:
    """Pencarian case-insensitive di judul, tagline, nama organisasi, dan deskripsi."""
    q = query.strip().lower()
    if not q:
        return True
    haystack = (item.title, item.tagline, item.org_name, item.about_text)
    return any(q in field.lower() for field in haystack)


def filter_and_sort(
    items: Sequence[Opportunity],
    *,
    category: str = "all",
    query: str = "",
    sort: str = "nearest",
    hide_expired: bool = True,
    today: date | None = None,
) -> list[Opportunity]:
    """Terapkan filter kedaluwarsa, kategori, pencarian, lalu urutkan berdasarkan tenggat."""
    result = [
        item
        for item in items
        if (not hide_expired or is_not_expired(item.deadline, today))
        and (category == "all" or item.category == category)
        and matches_query(item, query)
    ]
    result.sort(key=lambda i: i.deadline, reverse=(sort == "furthest"))
    return result


def visible_items(items: Sequence[Opportunity], displayed_count: int) -> list[Opportunity]:
    """Potong daftar sesuai jumlah kartu yang sedang ditampilkan."""
    return list(items[: min(displayed_count, len(items))])


def remaining_count(total: int, displayed_count: int) -> int:
    """Sisa kartu yang belum tampil (0 berarti semua sudah tampil)."""
    return max(total - min(displayed_count, total), 0)


def show_load_more(total: int, page_size: int) -> bool:
    """Tombol 'Muat lebih banyak/Sembunyikan' hanya muncul jika hasil > satu halaman."""
    return total > page_size
