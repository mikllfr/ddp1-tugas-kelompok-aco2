"""Tes logika murni (tanpa Streamlit). Jalankan: python -m unittest discover -s tests -t ."""

import re
import unittest
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

from components.opportunity_card import google_calendar_url, render_card_html
from core.filters import (
    filter_and_sort,
    is_not_expired,
    matches_query,
    remaining_count,
    show_load_more,
    visible_items,
)
from data.opportunities import OPPORTUNITIES
from styles.tokens import DARK, LIGHT, css_variables
from utils.html import encode_uri_component, one_line


class DataTests(unittest.TestCase):
    def test_count_and_unique_ids(self):
        self.assertEqual(len(OPPORTUNITIES), 14)
        self.assertEqual(len({o.id for o in OPPORTUNITIES}), 14)

    def test_categories(self):
        self.assertEqual({o.category for o in OPPORTUNITIES}, {"kepanitiaan", "beasiswa", "lomba", "magang"})


class FilterTests(unittest.TestCase):
    def test_sort_nearest_and_furthest(self):
        near = filter_and_sort(OPPORTUNITIES, sort="nearest", hide_expired=False)
        far = filter_and_sort(OPPORTUNITIES, sort="furthest", hide_expired=False)
        self.assertEqual(near[0].id, "bem-ui-2026")  # tenggat 2025-05-15
        self.assertEqual(far[0].id, "gemastik-2025")  # tenggat 2025-08-10
        self.assertEqual([o.id for o in near], [o.id for o in reversed(far)])

    def test_category_filter(self):
        res = filter_and_sort(OPPORTUNITIES, category="magang", hide_expired=False)
        self.assertEqual(len(res), 3)
        self.assertTrue(all(o.category == "magang" for o in res))

    def test_search_fields(self):
        self.assertTrue(matches_query(OPPORTUNITIES[0], "  BEM ui "))
        self.assertTrue(matches_query(OPPORTUNITIES[0], "kampus yang lebih baik"))  # tagline
        self.assertFalse(matches_query(OPPORTUNITIES[0], "xyz-tidak-ada"))
        res = filter_and_sort(OPPORTUNITIES, query="gojek-tidak-ada", hide_expired=False)
        self.assertEqual(res, [])

    def test_expired_filter(self):
        self.assertTrue(is_not_expired(date(2025, 5, 15), today=date(2025, 5, 15)))
        self.assertFalse(is_not_expired(date(2025, 5, 14), today=date(2025, 5, 15)))
        res = filter_and_sort(OPPORTUNITIES, hide_expired=True, today=date(2025, 6, 1))
        self.assertTrue(all(o.deadline >= date(2025, 6, 1) for o in res))
        self.assertEqual(filter_and_sort(OPPORTUNITIES, hide_expired=True, today=date(2026, 12, 6)), [])

    def test_pagination(self):
        res = filter_and_sort(OPPORTUNITIES, hide_expired=False)
        self.assertEqual(len(visible_items(res, 5)), 5)
        self.assertEqual(len(visible_items(res, 10)), 10)
        self.assertEqual(len(visible_items(res, 15)), 14)
        self.assertEqual(remaining_count(14, 5), 9)  # "Muat lebih banyak (9 lagi)"
        self.assertEqual(remaining_count(14, 15), 0)  # mode "Sembunyikan"
        self.assertTrue(show_load_more(14, 5))
        self.assertFalse(show_load_more(5, 5))


class _TagChecker(HTMLParser):
    VOID = {"br", "img", "hr", "meta", "link", "input"}

    def __init__(self):
        super().__init__()
        self.stack, self.errors = [], []

    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.errors.append(f"tag tidak seimbang: </{tag}> vs {self.stack[-1:]}")
        else:
            self.stack.pop()


class CardHtmlTests(unittest.TestCase):
    def test_well_formed_and_markdown_safe(self):
        for item in OPPORTUNITIES:
            html = render_card_html(item)
            self.assertNotIn("\n", html)  # tidak ada baris kosong/indentasi untuk Markdown
            checker = _TagChecker()
            checker.feed(html)
            self.assertEqual(checker.errors, [], item.id)
            self.assertEqual(checker.stack, [], item.id)
            self.assertIn(item.title.replace("&", "&amp;"), html)

    def test_calendar_url_matches_js(self):
        url = google_calendar_url(OPPORTUNITIES[0])
        self.assertIn("text=Open%20Recruitment%20BEM%20UI%202026", url)
        self.assertIn("dates=20250501/20250516", url)
        self.assertIn("location=Universitas%20Indonesia", url)
        self.assertIn("details=Bergabunglah%20bersama%20kami%20dalam%20membangun%20kampus%20yang%20lebih%20baik!", url)

    def test_escaping(self):
        self.assertEqual(encode_uri_component("a b&c"), "a%20b%26c")
        self.assertEqual(one_line("  <div>\n\n   <b>x</b>\n</div> "), "<div> <b>x</b> </div>")


class StyleTests(unittest.TestCase):
    def test_token_keys_match(self):
        self.assertEqual(set(LIGHT), set(DARK))

    def test_all_vars_used_in_css_are_defined(self):
        css_dir = Path(__file__).resolve().parent.parent / "styles"
        css = "".join(p.read_text(encoding="utf-8") for p in css_dir.glob("*.css"))
        used = set(re.findall(r"var\(--ay-([a-z0-9-]+)\)", css))
        self.assertEqual(used - set(LIGHT), set())

    def test_braces_balanced(self):
        css_dir = Path(__file__).resolve().parent.parent / "styles"
        for p in css_dir.glob("*.css"):
            text = p.read_text(encoding="utf-8")
            self.assertEqual(text.count("{"), text.count("}"), p.name)

    def test_root_block(self):
        self.assertTrue(css_variables(True).startswith(":root{--ay-bg:#0e1324;"))
        self.assertTrue(css_variables(False).startswith(":root{--ay-bg:#f8fafc;"))


if __name__ == "__main__":
    unittest.main()
