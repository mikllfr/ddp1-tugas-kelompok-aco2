# AktifYuk – versi Streamlit

Konversi dari `AktifYuk_UI_new.html` (Tailwind + vanilla JS) ke Streamlit, dipecah per komponen.

## Menjalankan

```bash
python -m venv .venv && source .venv/bin/activate   # opsional
pip install -r requirements.txt                      # streamlit>=1.40
streamlit run app.py
```

Tes logika (tanpa Streamlit): `python -m unittest discover -s tests -t .`

## Struktur

| Path | Fungsi |
|------|--------|
| `app.py` | Titik masuk: merangkai semua komponen |
| `core/config.py` | Konstanta & pengaturan (PAGE_SIZE, kategori, opsi urut, HIDE_EXPIRED) |
| `core/models.py` | Dataclass `Opportunity`, `Chip`, `Category` |
| `core/filters.py` | Filter, pencarian, sort, pagination (fungsi murni) |
| `core/state.py` | Session state + callback |
| `data/opportunities.py` | 14 data kegiatan |
| `components/*.py` | Satu file per bagian UI |
| `styles/tokens.py` | Warna tema terang/gelap sebagai CSS variable |
| `styles/*.css` | CSS per area UI |
| `styles/loader.py` | Menyuntikkan CSS ke Streamlit |
| `utils/html.py` | Helper HTML (escape, ratakan, encodeURIComponent) |
| `utils/js.py` | JS kecil: shortcut Cmd/Ctrl+K dan smooth-scroll |
| `tests/test_logic.py` | Unit test |
