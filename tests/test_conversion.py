"""상담 신청 전환 개선(2026-12-30) 검사: 간편 신청서, 유입 경로, 상담 시간, 떠 있는 버튼, 블로그 노출, 분야 미리 선택."""
import os
import re

from conftest import ROOT, soup_of

STRICT = os.environ.get("STRICT") == "1"
QUICK_PAGES = ["index.html", "consult/apply/index.html"]
QUICK_FIELDS = [("kind", True), ("name", True), ("phone", True), ("company", False),
                ("region", True), ("topic", True), ("message", True), ("source", False)]


def quick_form(site_dir, rel):
    soup = soup_of(site_dir / rel)
    f = soup.find("form", attrs={"data-consult-form": True})
    assert f is not None, rel
    assert f.find("input", attrs={"type": "hidden", "name": "form_type", "value": "quick"}), rel
    return soup, f


def test_quick_form_fields(site_dir):
    for rel in QUICK_PAGES:
        soup, f = quick_form(site_dir, rel)
        for name, req in QUICK_FIELDS:
            els = f.find_all(attrs={"name": name})
            assert els, (rel, name)
            assert any(e.has_attr("required") for e in els) == req, (rel, name)
        for c in ("consent_collect", "consent_transfer"):
            assert f.find("input", attrs={"name": c, "required": True}), (rel, c)
        assert f.find(attrs={"data-consent": "collect"}) and f.find(attrs={"data-consent": "transfer"})
        assert f.find("input", attrs={"name": "website", "tabindex": "-1"}), rel
        assert f.find("textarea", attrs={"name": "message"}).get("maxlength") == "1000"
        assert soup.find("script", src=re.compile(r"/assets/js/consult-form\.js")), rel


def test_detailed_forms_ask_source(site_dir):
    for rel in ["consult/apply/worker/index.html", "consult/apply/employer/index.html"]:
        f = soup_of(site_dir / rel).find("form", attrs={"data-consult-form": True})
        sel = f.find("select", attrs={"name": "source"})
        assert sel is not None and not sel.has_attr("required"), rel
        opts = sel.get_text(" ")
        for o in ("네이버 검색", "네이버 블로그", "지인 소개"):
            assert o in opts, (rel, o)


def test_hours_shown(content_pages):
    for path, soup in content_pages:
        util = soup.select_one(".utilbar")
        assert util and "평일 09:00 ~ 18:00" in util.get_text(" "), path


def test_hours_and_realtime_note_on_forms(site_dir):
    for rel in ["consult/apply/worker/index.html", "consult/apply/employer/index.html", "index.html"]:
        t = soup_of(site_dir / rel).select_one("form[data-consult-form]").get_text(" ")
        assert "평일 09:00 ~ 18:00" in t and "매일" in t, rel


def test_floating_apply_button(content_pages):
    for path, soup in content_pages:
        a = soup.select_one("[data-float-apply]")
        assert a is not None and a.get("href", "").startswith("/consult/apply/"), path


def test_hero_cta_is_apply(site_dir):
    hero = soup_of(site_dir / "index.html").select_one("[data-hero] .hero-cta a")
    assert hero.get("href") == "/consult/apply/" and "상담 신청하기" in hero.get_text()


def test_home_shows_latest_blog(site_dir):
    box = soup_of(site_dir / "index.html").select_one("[data-home-blog]")
    assert box is not None
    links = box.select("ul a")
    assert 1 <= len(links) <= 5
    assert all(a["href"].startswith("https://blog.naver.com/kimmusa92/") for a in links)
    assert box.find("a", href="/blog/")


def test_service_cta_preselects_topic(site_dir):
    for p in (site_dir / "services").glob("*/index.html"):
        a = soup_of(p).select_one(".cta a[href^='/consult/apply/']")
        assert a is not None and "?e=" in a["href"], p
    js = (ROOT / "assets/js/consult-form.js").read_text(encoding="utf-8")
    assert "URLSearchParams(location.search)" in js


def test_privacy_mentions_quick_form_and_source(site_dir):
    t = soup_of(site_dir / "privacy/index.html").get_text(" ")
    assert "간편 상담 신청서" in t and "유입 경로" in t


def test_ga4_connected():
    import yaml
    firm = yaml.safe_load((ROOT / "_data/firm.yml").read_text(encoding="utf-8"))
    if STRICT:
        assert re.fullmatch(r"G-[A-Z0-9]{6,}", firm.get("ga4_id") or ""), "GA4 측정 ID 미연결"
