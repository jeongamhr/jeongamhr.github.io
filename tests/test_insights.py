from conftest import soup_of


def test_post_required_meta(site_dir):
    posts = [p for p in (site_dir / "insights").glob("*/index.html")
             if p.parent.name != "insights"]
    assert posts, "글이 하나도 없음"
    for p in posts:
        soup = soup_of(p)
        for attr in ["data-author", "data-last-reviewed", "data-law-basis-date"]:
            el = soup.select_one(f"[{attr}]")
            assert el and el.get_text(strip=True), (p, attr)
        assert soup.select_one("[data-answer]").get_text(strip=True), p
        assert '"Article"' in str(soup), p
        assert soup.select_one("[data-author] a[href^='/people/']"), p


def test_feed_full_content(site_dir):
    xml = (site_dir / "feed.xml").read_text(encoding="utf-8")
    assert "<content" in xml and "data-answer" in xml


def test_insights_index_lists_posts(site_dir):
    soup = soup_of(site_dir / "insights/index.html")
    assert soup.select("[data-post-item]")
