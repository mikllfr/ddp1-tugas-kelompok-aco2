"""Satu kartu kegiatan.

Tombol info memakai elemen HTML native <details>/<summary>, jadi membuka/menutup
panel detail terjadi di browser tanpa rerun Streamlit.
"""

from core.models import Opportunity
from utils.html import encode_uri_component, esc, one_line


def google_calendar_url(item: Opportunity) -> str:
    return (
        "https://calendar.google.com/calendar/render?action=TEMPLATE"
        f"&text={encode_uri_component(item.title)}"
        f"&dates={item.cal_start}/{item.cal_end}"
        f"&details={encode_uri_component(item.tagline)}"
        f"&location={encode_uri_component(item.location)}"
    )


def _fact(icon: str, text: str) -> str:
    return (
        f'<div class="ay-fact"><span class="material-symbols-outlined">{esc(icon)}</span>'
        f"<span>{esc(text)}</span></div>"
    )


def _chip(icon: str, text: str) -> str:
    return (
        f'<div class="ay-chip"><span class="material-symbols-outlined">{esc(icon)}</span>'
        f"<span>{esc(text)}</span></div>"
    )


def render_card_html(item: Opportunity) -> str:
    facts = "".join(
        (
            _fact("calendar_today", item.dates_label),
            _fact(item.location_icon, item.location),
            _fact(item.eligibility_icon, item.eligibility),
        )
    )
    chips = "".join(_chip(c.icon, c.text) for c in item.chips)
    banner_vars = f"--g-from:{item.banner_from};--g-via:{item.banner_via};--g-to:{item.banner_to}"
    icon_style = f"color:{item.icon_color};filter:drop-shadow(0 0 8px {item.glow_color})"
    about_html = (
        esc(item.about_text)
        .replace("\n\n", "<br><br>")
        .replace("\n", "<br>")
    )

    return one_line(
        f"""
        <article class="ay-card" data-id="{esc(item.id)}" data-category="{esc(item.category)}">
          <div class="ay-card__header">
            <div class="ay-card__banner" style="{banner_vars}">
              <span class="material-symbols-outlined" style="{icon_style}">{esc(item.icon)}</span>
              <span class="ay-card__org">{esc(item.org_name)}</span>
            </div>
            <div class="ay-card__body">
              <div class="ay-card__meta">
                <span class="ay-card__badge" style="background:{item.badge_bg};color:{item.badge_text}">{esc(item.category_label)}</span>
                <span class="ay-card__meta-text">• {esc(item.category_meta)}</span>
              </div>
              <div class="ay-card__title" role="heading" aria-level="2">{esc(item.title)}</div>
              <p class="ay-card__tagline">{esc(item.tagline)}</p>
              <div class="ay-card__facts">{facts}</div>
            </div>
          </div>
          <details class="ay-card__details">
            <summary aria-label="Toggle Details"><span class="material-symbols-outlined">info</span></summary>
            <div class="ay-panel">
              <div class="ay-panel__inner">
                <div class="ay-panel__title"><span class="ay-panel__dot" style="background:{item.accent_color}"></span>Tentang Kegiatan</div>
                <p class="ay-panel__text">{about_html}</p>
                <div class="ay-panel__chips">{chips}</div>
              </div>
            </div>
          </details>
          <div class="ay-card__actions">
            <a class="ay-btn-notify" aria-label="Notify" title="Simpan ke Google Calendar" href="{esc(google_calendar_url(item))}" target="_blank" rel="noopener noreferrer"><span class="material-symbols-outlined">notifications</span></a>
            <a class="ay-btn-register" href="{esc(item.reg_url)}" target="_blank" rel="noopener noreferrer"><span>Register</span><span class="material-symbols-outlined">open_in_new</span></a>
          </div>
        </article>
        """
    )
