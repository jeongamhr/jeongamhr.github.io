"""노무 인사이트 [금주 노동 뉴스] 검사 — 사무실 PC 노동브리핑 봇이 보낸 중요 사안을 글로 자동 게시."""
import importlib.util

import yaml

from conftest import ROOT, soup_of


def load_tool():
    spec = importlib.util.spec_from_file_location("fetch_briefing", ROOT / "tools/fetch_briefing.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


RAW = {"items": [
    {"posted": "2027-01-06 08:10", "date": "2027-01-05", "title": "C", "source": "", "url": "https://a.example/3", "summary": "", "point": ""},
    {"posted": "2027-01-04 08:10", "date": "2027-01-03", "title": "B {{ x }} <b>", "source": "연합", "url": "https://a.example/2", "summary": "s", "point": "p"},
    {"posted": "2027-01-04 08:10", "date": "2027-01-04", "title": 'A "인용": 제목', "source": "연합", "url": "https://a.example/1", "summary": "s", "point": "p"},
    {"posted": "2027-01-04 08:10", "date": "2027-01-04", "title": "", "url": "https://a.example/4"},
    {"posted": "2027-01-04 08:10", "date": "2027-01-04", "title": "D", "url": "javascript:alert(1)"},
]}


def test_one_post_per_briefing_day(tmp_path):
    m = load_tool()
    m.write_posts(RAW, tmp_path)
    assert sorted(p.name for p in tmp_path.iterdir()) == [
        "2027-01-04-labor-news-20270104.md", "2027-01-06-labor-news-20270106.md"]
    text = (tmp_path / "2027-01-04-labor-news-20270104.md").read_text(encoding="utf-8")
    meta = yaml.safe_load(text.split("---")[1])
    assert meta["title"] == '[금주 노동 뉴스] A "인용": 제목 외 1건'
    body = text.split("---", 2)[2]
    assert "{{" not in body and "javascript:" not in body and "&lt;b&gt;" in body
    assert m.write_posts(RAW, tmp_path) == []


def test_removed_news_is_removed_but_empty_sheet_is_ignored(tmp_path):
    m = load_tool()
    m.write_posts(RAW, tmp_path)
    assert m.write_posts({"items": []}, tmp_path) == [] and len(list(tmp_path.iterdir())) == 2
    (tmp_path / "2027-01-05-labor-news-20270105.md").write_text("x", encoding="utf-8")
    m.write_posts(RAW, tmp_path)
    assert not (tmp_path / "2027-01-05-labor-news-20270105.md").exists()


def test_news_merged_into_insights(site_dir):
    assert not soup_of(site_dir / "index.html").select("header a[href='/news/']")
    assert "https://jeongamhr.kr/insights/" in (site_dir / "news/index.html").read_text(encoding="utf-8")
    titles = [b.get_text() for b in soup_of(site_dir / "insights/index.html").select("[data-post-item] b")]
    for p in (ROOT / "_posts").glob("*-labor-news-*.md"):
        assert yaml.safe_load(p.read_text(encoding="utf-8").split("---")[1])["title"] in titles


def test_workflow_syncs_briefing():
    wf = (ROOT / ".github/workflows/blog-sync.yml").read_text(encoding="utf-8")
    assert "tools/fetch_briefing.py" in wf and "_posts" in wf


def test_pc_client_has_no_token_in_repo():
    src = (ROOT / "tools/homepage_briefing.py").read_text(encoding="utf-8")
    assert "BRIEFING_TOKEN" in src and "LisdaZd3" not in src
