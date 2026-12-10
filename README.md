# AktifYuk
### Oleh :
### Mikail Farras Fairuzzabad (2606805941) - mikllfr
### Sultan Annaba (2606888490) - Sena0987-astro
### Yehezkiel Gultom (2606860284) - daunpath
=======
### Link web: https://aktif-yuk.streamlit.app

## Struktur Aplikasi

| Path | Fungsi |
|------|--------|
| `app.py` | Titik masuk: merangkai semua komponen |
| `core/config.py` | Konstanta & pengaturan (PAGE_SIZE, kategori, opsi urut, HIDE_EXPIRED) |
| `core/models.py` | Dataclass `Opportunity`, `Chip`, `Category` |
| `core/filters.py` | Filter, pencarian, sort, pagination (fungsi murni) |
| `core/state.py` | Session state + callback |
| `data/opportunities.py` | Data kegiatan |
| `components/*.py` | Satu file per bagian UI |
| `styles/tokens.py` | Warna tema terang/gelap sebagai CSS variable |
| `styles/*.css` | CSS per area UI |
| `styles/loader.py` | Menyuntikkan CSS ke Streamlit |
| `utils/html.py` | Helper HTML (escape, ratakan, encodeURIComponent) |
| `utils/js.py` | JS kecil: smooth-scroll |
| `tests/test_logic.py` | Unit test |
