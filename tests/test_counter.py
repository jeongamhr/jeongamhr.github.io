"""하단 방문자 수(Today / Total) 표시 검사."""
import re

from conftest import ROOT


def test_counter_in_footer_on_every_page(content_pages):
    for path, soup in content_pages:
        box = soup.select_one("footer .meta [data-visit-counter]")
        assert box is not None, path
        assert box.has_attr("hidden"), path  # 숫자를 받기 전에는 숨김
        assert box.select_one("[data-today]") and box.select_one("[data-total]"), path
        text = box.get_text(" ", strip=True)
        assert "Today" in text and "Total" in text, path
        src = box.get("data-endpoint", "")
        assert src.startswith("https://script.google.com/macros/s/"), path
        assert soup.find("script", src=re.compile(r"/assets/js/visit-counter\.js")), path


def test_counter_script_counts_once_per_day():
    js = (ROOT / "assets/js/visit-counter.js").read_text(encoding="utf-8")
    assert "localStorage" in js and "counter=1" in js and "hit=" in js


def test_privacy_mentions_visit_counter(site_dir):
    from conftest import page_text
    t = page_text(site_dir / "privacy/index.html")
    assert "방문자 수" in t
