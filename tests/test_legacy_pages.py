import json

import pytest

from conftest import soup_of

LEGACY = {
    "busan-labor-attorney-guide.html": "부산 노무사·노무법인을 고를 때 확인할 것",
}


@pytest.mark.parametrize("path,h1", LEGACY.items())
def test_legacy_seo_page_kept_at_same_url(site_dir, path, h1):
    soup = soup_of(site_dir / path)
    assert not soup.find("meta", attrs={"http-equiv": "refresh"})
    assert soup.find("h1").get_text(strip=True) == h1
    canon = soup.find("link", rel="canonical")["href"]
    assert canon == f"https://jeongamhr.kr/{path}"
    types = []
    for sc in soup.find_all("script", type="application/ld+json"):
        d = json.loads(sc.string)
        types += [x.get("@type") for x in d.get("@graph", [d])]
    assert "FAQPage" in types


@pytest.mark.parametrize("path", LEGACY)
def test_legacy_page_uses_current_numbers_and_links(site_dir, path):
    soup = soup_of(site_dir / path)
    html = str(soup)
    t = soup.get_text(" ", strip=True)
    for old in ["250여", "150여", "jeongamhr.github.io", "아웃소싱팀 6인", 'href="/services.html', 'href="/people.html', 'href="/faq.html']:
        assert old not in html, old
    assert "급여·아웃소싱팀 7인" in t and "290여" not in t   # 구성원 7인, 실적 칸 삭제


def test_legacy_pages_in_sitemap(site_dir):
    sm = (site_dir / "sitemap.xml").read_text(encoding="utf-8")
    for p in LEGACY:
        assert f"https://jeongamhr.kr/{p}" in sm


def test_google_verification_file_kept(site_dir):
    f = site_dir / "google8a6c7c763bc01317.html"
    assert f.read_text(encoding="utf-8").strip() == "google-site-verification: google8a6c7c763bc01317.html"


@pytest.mark.parametrize("old,new", [
    ("dongnae-labor-attorney.html", "/region/busan/"),        # 부산 동래 → 부산으로 통합
    ("region/gimhae/index.html", "/region/gimhae-yangsan/"),  # 김해·양산 통합
    ("region/yangsan/index.html", "/region/gimhae-yangsan/"),
])
def test_merged_pages_redirect(site_dir, old, new):
    html = (site_dir / old).read_text(encoding="utf-8")
    assert 'http-equiv="refresh"' in html and f"https://jeongamhr.kr{new}" in html
