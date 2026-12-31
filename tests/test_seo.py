import json

LEGACY = [("services.html", "/services/"), ("people.html", "/people/"),
          ("kim-dongyu.html", "/people/kim-dongyu/"), ("faq.html", "/faq/")]
BOTS = ["GPTBot", "OAI-SearchBot", "PerplexityBot", "ClaudeBot", "Yeti", "Google-Extended", "Googlebot", "Bingbot"]
VERIFY = ["googleaf093d06029104ae.html", "BingSiteAuth.xml", "navere8ad49f73548eb2e414290c22c3a2adf.html", "naver2b95ae6f4a08ee7799d58e67cc3eedf2.html"]


def test_legacy_urls_redirect(site_dir):
    for old, new in LEGACY:
        html = (site_dir / old).read_text(encoding="utf-8")
        assert f"https://jeongamhr.kr{new}" in html and 'http-equiv="refresh"' in html, old


def test_titles_and_descriptions_unique(content_pages):
    titles, descs = {}, {}
    for path, soup in content_pages:
        if path == "404.html":
            continue
        t = soup.title.get_text(strip=True)
        d = soup.find("meta", attrs={"name": "description"})
        assert d and d.get("content"), path
        d = d["content"]
        assert t not in titles, (path, titles.get(t)); titles[t] = path
        assert d not in descs, (path, descs.get(d)); descs[d] = path


def test_robots_and_sitemap(site_dir):
    r = (site_dir / "robots.txt").read_text(encoding="utf-8")
    for bot in BOTS:
        assert f"User-agent: {bot}\nAllow: /" in r, bot
    assert "Sitemap: https://jeongamhr.kr/sitemap.xml" in r
    sm = (site_dir / "sitemap.xml").read_text(encoding="utf-8")
    for u in ["https://jeongamhr.kr/services/advisory/", "https://jeongamhr.kr/insights/employees-10-work-rules/"]:
        assert u in sm, u
    assert "jeongamhr.github.io" not in sm


def test_canonical_and_verification_files(content_pages, site_dir):
    for path, soup in content_pages:
        c = soup.find("link", rel="canonical")
        assert c and c["href"].startswith("https://jeongamhr.kr/"), path
    for f in VERIFY:
        assert (site_dir / f).exists(), f


def test_jsonld_is_valid_json(site_pages):
    for path, soup in site_pages:
        for b in soup.find_all("script", type="application/ld+json"):
            json.loads(b.string)


def test_indexnow_key_file(site_dir):
    keys = [p for p in site_dir.glob("*.txt") if p.name != "robots.txt"]
    assert any(p.read_text().strip() == p.stem and len(p.stem) == 32 for p in keys)


def test_jsonld_dates_have_time_and_zone(content_pages):
    """구글은 구조화된 데이터의 날짜에 시각과 시간대까지 요구한다(Search Console 2026-12-31 알림)."""
    import re
    found = 0
    for path, soup in content_pages:
        for s in soup.find_all("script", type="application/ld+json"):
            for v in re.findall(r'"date(?:Modified|Published)":\s*"([^"]*)"', s.string or ""):
                assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\+09:00|Z)", v), (path, v)
                found += 1
    assert found
