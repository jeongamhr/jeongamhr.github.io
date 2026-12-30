"""검색엔진·AI 답변엔진이 읽는 정보(구조화 데이터·사이트맵·llms.txt) 검사."""
import json
import re

from conftest import soup_of

AUTHORS = {"김동유", "이현욱", "박소영", "노무법인 정암"}


def nodes(soup):
    out = []
    for s in soup.find_all("script", type="application/ld+json"):
        d = json.loads(s.string)
        out += d.get("@graph", [d])
    return out


def test_no_blogposting_and_real_author_names(content_pages):
    for path, soup in content_pages:
        assert "BlogPosting" not in [n["@type"] for n in nodes(soup)], path
        m = soup.find("meta", attrs={"name": "author"})
        assert m and m["content"] in AUTHORS, (path, m)


def test_every_page_has_webpage_and_org(content_pages):
    for path, soup in content_pages:
        ids = [n.get("@id", "") for n in nodes(soup)]
        assert any(i.endswith("#webpage") for i in ids), path
        assert "https://jeongamhr.kr/#organization" in ids, path


def test_guide_faq_matches_visible_text(site_dir):
    soup = soup_of(site_dir / "busan-labor-attorney-guide.html")
    faq = next(n for n in nodes(soup) if n["@type"] == "FAQPage")
    visible = soup.find("main").get_text(" ", strip=True)
    for q in faq["mainEntity"]:
        assert q["name"] in visible


def test_service_and_profile_nodes(site_dir):
    svc = [n["@type"] for n in nodes(soup_of(site_dir / "services/advisory/index.html"))]
    assert "Service" in svc and "BreadcrumbList" in svc
    ppl = {n["@type"]: n for n in nodes(soup_of(site_dir / "people/kim-dongyu/index.html"))}
    assert ppl["ProfilePage"]["mainEntity"]["@id"] == ppl["Person"]["@id"]


def test_sitemap_only_real_pages_with_true_dates(site_dir):
    sm = (site_dir / "sitemap.xml").read_text(encoding="utf-8")
    assert "google" not in sm and "naver" not in sm and "404" not in sm and "llms" not in sm
    for block in re.findall(r"<url>.*?</url>", sm, re.S):
        assert "<lastmod>" in block, block
        assert "T00:00:00" in block, block   # 빌드 시각이 아니라 실제 수정일


def test_404_noindex(site_dir):
    assert "noindex" in soup_of(site_dir / "404.html").find("meta", attrs={"name": "robots"})["content"]


def test_llms_txt(site_dir):
    t = (site_dir / "llms.txt").read_text(encoding="utf-8")
    assert t.startswith("# 노무법인 정암") and "{{" not in t and "<html" not in t
    for u in ["/people/kim-dongyu/", "/services/harassment-investigation/", "/region/busan/", "/insights/"]:
        assert "https://jeongamhr.kr" + u in t, u
