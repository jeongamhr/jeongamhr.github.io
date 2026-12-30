"""김동유 노무사 네이버 블로그 최신 글 목록 검사."""
import importlib.util
import json

from conftest import ROOT, soup_of

SAMPLE = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>김노무사 블로그</title><link>https://blog.naver.com/kimmusa92</link>
<item>
  <title><![CDATA[퇴직금 중간정산 &amp; 요건 정리]]></title>
  <link><![CDATA[https://blog.naver.com/kimmusa92/224100000001?fromRss=true&trackingCode=rss]]></link>
  <category><![CDATA[노무 Q&A]]></category>
  <pubDate>Mon, 28 Dec 2026 09:10:00 +0900</pubDate>
  <description><![CDATA[본문 요약]]></description>
</item>
<item>
  <title><![CDATA[연차휴가 사용촉진 절차]]></title>
  <link>https://blog.naver.com/kimmusa92/224100000002?fromRss=true&amp;trackingCode=rss</link>
  <pubDate>Tue, 29 Dec 2026 23:30:00 +0900</pubDate>
</item>
</channel></rss>"""


def load_tool():
    spec = importlib.util.spec_from_file_location("fetch_blog", ROOT / "tools/fetch_blog.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_parse_rss_items_newest_first_clean_links():
    items = load_tool().parse(SAMPLE)
    assert [i["date"] for i in items] == ["2026-12-29", "2026-12-28"]
    assert items[0]["url"] == "https://blog.naver.com/kimmusa92/224100000002"
    assert items[1]["title"] == "퇴직금 중간정산 & 요건 정리"
    assert items[1]["category"] == "노무 Q&A"
    assert items[0]["category"] == ""


def test_data_file_shape():
    data = json.loads((ROOT / "_data/naver_blog.json").read_text(encoding="utf-8"))
    assert data["blog_url"] == "https://blog.naver.com/kimmusa92"
    assert isinstance(data["items"], list)


def test_blog_page_lists_posts_and_links_out(site_dir):
    soup = soup_of(site_dir / "insights/blog/index.html")
    data = json.loads((ROOT / "_data/naver_blog.json").read_text(encoding="utf-8"))
    links = soup.select("[data-blog-list] a")
    assert len(links) == min(len(data["items"]), 30)
    for a in links:
        assert a["href"].startswith("https://blog.naver.com/kimmusa92/")
        assert a.get("target") == "_blank" and "noopener" in a.get("rel", [])
    go = soup.find("a", href="https://blog.naver.com/kimmusa92")
    assert go is not None and go.get("target") == "_blank"
    assert "김동유" in soup.get_text(" ")


def test_blog_page_in_menu(site_dir):
    soup = soup_of(site_dir / "index.html")
    assert soup.select_one("header a[href='/insights/blog/']")


def test_sync_workflow_exists():
    wf = (ROOT / ".github/workflows/blog-sync.yml").read_text(encoding="utf-8")
    assert "schedule" in wf and "tools/fetch_blog.py" in wf and "pages/builds" in wf
