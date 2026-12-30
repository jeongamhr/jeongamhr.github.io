import re
from conftest import soup_of

KAKAO = "https://pf.kakao.com/_EDKxoG"
TEL = "tel:0515585522"
BANNED = ["최고", "1위", "최상", "승소율", "100%", "보장", "무조건", "완벽"]


def test_every_page_has_contact_links(content_pages):
    assert content_pages
    for path, soup in content_pages:
        hrefs = {a.get("href") for a in soup.find_all("a")}
        assert KAKAO in hrefs, path
        assert TEL in hrefs, path


def test_footer_nap_exact(content_pages, firm):
    for path, soup in content_pages:
        footer = soup.find("footer")
        assert footer is not None, path
        text = footer.get_text(" ", strip=True)
        for key in ["name", "biz_no", "address", "tel", "fax", "email"]:
            assert firm[key] in text, (path, key)


def test_no_forms(site_pages):
    for path, soup in site_pages:
        assert soup.find("form") is None, path


def test_no_forbidden_phrases(site_pages):
    for path, soup in site_pages:
        text = soup.get_text(" ") + " ".join(
            m.get("content", "") for m in soup.find_all("meta"))
        # 법령 이름(근로자퇴직급여 보장법 등)은 광고 표현이 아니므로 뺀다
        text = re.sub(r"[가-힣·]*보장법", "", text)
        for word in BANNED:
            assert word not in text, (path, word)


def test_org_jsonld_on_home(site_dir):
    soup = soup_of(site_dir / "index.html")
    blocks = [s.string or "" for s in soup.find_all("script", type="application/ld+json")]
    assert any('"LegalService"' in b for b in blocks)
