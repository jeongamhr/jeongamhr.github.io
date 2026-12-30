import json

import pytest

from conftest import page_text, soup_of

HERO_PHOTO = "photo-1704544993415-9c6b80c359ed"
REGIONS = {
    "busan": ("부산 노무사", ["부산지방고용노동청", "부산동부지청", "부산북부지청", "부산지방노동위원회"]),
    "gimhae-yangsan": ("김해·양산 노무사", ["양산지청", "경남지방노동위원회", "김해시", "양산시", "김해고용센터", "양산고용센터"]),
}
SERVICES = ["advisory", "harassment-investigation", "labor-commission", "work-rules",
            "working-hours-wages", "payroll-outsourcing", "industrial-accident"]


def test_home_title_format(site_dir):
    soup = soup_of(site_dir / "index.html")
    assert soup.title.get_text(strip=True) == "노무법인 정암 | 부산 노무사·노무법인, 김해·양산 기업 노무자문"


def test_home_hero_photo_and_credit(site_dir):
    soup = soup_of(site_dir / "index.html")
    hero = soup.select_one("[data-hero]")
    assert hero is not None
    assert HERO_PHOTO in str(hero)
    assert "Lucas Schneider" in page_text(site_dir / "index.html")
    assert "Unsplash" in page_text(site_dir / "index.html")


def test_home_doors_and_finder(site_dir):
    # 첫 화면: 기업·근로자 두 갈래와 상담 찾기
    soup = soup_of(site_dir / "index.html")
    doors = soup.select("[data-hero] [data-audience] .door")
    assert len(doors) == 2
    hrefs = [a["href"] for a in soup.select("[data-hero] [data-audience] a")]
    assert "/consult/apply/employer/" in hrefs and "/consult/apply/worker/" in hrefs and "/consult/" in hrefs
    f = soup.select_one("[data-finder]")
    assert f and len(f.select("[data-finder-who] option")) == 3 and f.select_one("[data-finder-topic]")


def test_home_service_cards_with_subtopics(site_dir):
    soup = soup_of(site_dir / "index.html")
    cards = soup.select("[data-svc-card]")
    hrefs = [c.get("href") for c in cards]
    for s in SERVICES:
        assert f"/services/{s}/" in hrefs, s
    for c in cards:
        assert len(c.select("li")) >= 2, c.get("href")


def test_home_team_cards_with_photos(site_dir):
    soup = soup_of(site_dir / "index.html")
    imgs = soup.select("[data-team] img")
    assert len(imgs) == 3
    for img in imgs:
        assert img.get("alt")
        assert (site_dir / img["src"].lstrip("/")).is_file(), img["src"]


def test_home_audience_split(site_dir):
    soup = soup_of(site_dir / "index.html")
    hrefs = [a["href"] for a in soup.select("[data-audience] a")]
    assert "/consult/" in hrefs and "/consult/apply/worker/" in hrefs


def test_header_dropdown_menu(site_dir):
    soup = soup_of(site_dir / "index.html")
    groups = soup.select("nav.main .nav-group")
    assert len(groups) >= 5
    for g in groups:
        assert g.select(".sub a"), g.get_text(" ", strip=True)[:20]
    hrefs = [a["href"] for a in soup.select("nav.main a")]
    for r in REGIONS:
        assert f"/region/{r}/" in hrefs, r


def test_footer_guide_rows(content_pages):
    for path, soup in content_pages:
        f = soup.find("footer")
        t = f.get_text(" ", strip=True)
        for label in ["업무별 안내", "지역별 안내", "바로가기"]:
            assert label in t, (path, label)
        hrefs = [a["href"] for a in f.find_all("a")]
        assert "/region/gimhae-yangsan/" in hrefs, path


def test_quickbar_on_every_page(content_pages):
    for path, soup in content_pages:
        q = soup.select_one("[data-quickbar]")
        assert q is not None, path
        hrefs = [a["href"] for a in q.find_all("a")]
        assert "tel:0515585522" in hrefs and "https://pf.kakao.com/_EDKxoG" in hrefs, path


@pytest.mark.parametrize("slug", REGIONS)
def test_region_pages(site_dir, slug):
    h1, facts = REGIONS[slug]
    soup = soup_of(site_dir / f"region/{slug}/index.html")
    assert soup.h1.get_text(strip=True) == h1
    t = soup.get_text(" ", strip=True)
    for f in facts:
        assert f in t, (slug, f)
    types = []
    for sc in soup.find_all("script", type="application/ld+json"):
        d = json.loads(sc.string)
        types += [x.get("@type") for x in d.get("@graph", [d])]
    assert "FAQPage" in types
    assert f"https://jeongamhr.kr/region/{slug}/" in (site_dir / "sitemap.xml").read_text(encoding="utf-8")


def test_person_pages_show_photo(site_dir):
    for slug in ["lee-hyunwook", "kim-dongyu", "park-soyoung"]:
        soup = soup_of(site_dir / f"people/{slug}/index.html")
        img = soup.select_one(f"img[src='/assets/img/people/{slug}.jpg']")
        assert img is not None and img.get("alt"), slug


def test_no_old_fee_in_meta_descriptions(content_pages):
    for path, soup in content_pages:
        for m in soup.find_all("meta"):
            c = m.get("content", "")
            assert "110,000" not in c and "10인 미만 월" not in c, path
