import json

from conftest import soup_of


def test_header_and_footer_use_logo(content_pages, site_dir):
    for path, soup in content_pages:
        h = soup.select_one("header.topbar img[src='/assets/img/brand/logo.svg']")
        assert h is not None and h.get("alt") == "노무법인 정암", path
        assert soup.select_one("footer img[src='/assets/img/brand/logo-white.svg']"), path
    for f in ["logo.svg", "logo-white.svg", "emblem.svg", "emblem-white.svg", "og.png",
              "apple-touch-icon.png", "favicon-48.png", "emblem-512.png"]:
        assert (site_dir / "assets/img/brand" / f).is_file(), f


def test_favicon_and_share_image(content_pages):
    for path, soup in content_pages:
        icons = [l.get("href") for l in soup.find_all("link", rel=lambda r: r and "icon" in r)]
        assert "/assets/img/brand/emblem.svg" in icons, path
        og = soup.find("meta", property="og:image")
        assert og and og["content"].endswith("/assets/img/brand/og.png"), path


def test_org_jsonld_has_logo(site_dir):
    soup = soup_of(site_dir / "index.html")
    for sc in soup.find_all("script", type="application/ld+json"):
        d = json.loads(sc.string)
        if d.get("@type") == "LegalService":
            assert d["logo"].endswith("/assets/img/brand/emblem-512.png")
            assert d["image"].endswith("/assets/img/brand/og.png")
            return
    raise AssertionError("LegalService 없음")


def test_home_intro_and_bands_show_emblem(site_dir):
    soup = soup_of(site_dir / "index.html")
    assert soup.select_one(".intro img[src='/assets/img/brand/emblem.svg']")
    assert "emblem-white.svg" in (site_dir / "assets/css/style.css").read_text(encoding="utf-8")
