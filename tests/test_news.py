"""노동 뉴스 브리핑(/news/) 검사 — 사무실 PC 노동브리핑 봇이 보낸 중요 사안을 자동 게시."""
import importlib.util
import json

from conftest import ROOT, soup_of


def load_tool():
    spec = importlib.util.spec_from_file_location("fetch_briefing", ROOT / "tools/fetch_briefing.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def test_normalize_keeps_valid_items_newest_first():
    raw = {"items": [
        {"date": "2026-12-28", "title": "A", "source": "연합", "url": "https://a.example/1", "summary": "s", "point": "p"},
        {"date": "2026-12-30", "title": "B", "source": "", "url": "https://a.example/2", "summary": "", "point": ""},
        {"date": "2026-12-29", "title": "", "url": "https://a.example/3"},
        {"date": "2026-12-29", "title": "C", "url": "javascript:alert(1)"},
    ]}
    items = load_tool().normalize(raw)
    assert [i["title"] for i in items] == ["B", "A"]


def test_news_page_lists_items(site_dir):
    soup = soup_of(site_dir / "news/index.html")
    data = json.loads((ROOT / "_data/news_briefing.json").read_text(encoding="utf-8"))
    links = soup.select("[data-news-list] li a[href^='http']")
    assert len(links) == min(len(data["items"]), 60)
    for a in links:
        assert a.get("target") == "_blank" and "noopener" in a.get("rel", [])
    text = soup.get_text(" ")
    assert "첫 브리핑은" not in text and "AI 도구를 활용해" not in text   # 사용자 요청: 안내 문구 없이 목록만


def test_news_in_menu(site_dir):
    assert soup_of(site_dir / "index.html").select_one("header a[href='/news/']")


def test_workflow_syncs_briefing():
    wf = (ROOT / ".github/workflows/blog-sync.yml").read_text(encoding="utf-8")
    assert "tools/fetch_briefing.py" in wf and "_data/news_briefing.json" in wf


def test_pc_client_has_no_token_in_repo():
    src = (ROOT / "tools/homepage_briefing.py").read_text(encoding="utf-8")
    assert "BRIEFING_TOKEN" in src and "LisdaZd3" not in src
