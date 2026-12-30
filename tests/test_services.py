from conftest import soup_of

SERVICES = ["advisory", "harassment-investigation", "labor-commission", "work-rules",
            "working-hours-wages", "payroll-outsourcing", "industrial-accident"]
INDUSTRIES = ["hospital", "manufacturing", "construction", "startup-sme"]


def test_service_pages_structure(site_dir):
    for s in SERVICES:
        soup = soup_of(site_dir / f"services/{s}/index.html")
        assert soup.select_one("[data-summary]").get_text(strip=True), s
        assert len(soup.select("[data-faq-item]")) >= 3, s
        assert soup.select_one("[data-owner] a[href^='/people/']"), s


def test_industry_pages_exist(site_dir):
    for s in INDUSTRIES:
        soup = soup_of(site_dir / f"industries/{s}/index.html")
        assert soup.select_one("[data-summary]").get_text(strip=True), s
        text = soup.get_text(" ")
        assert "담당 노무사" not in text and "산출물" not in text, s   # 업종별 자문에는 두 목차를 두지 않음


def test_primary_keyword_in_title_or_h1(site_dir):
    for p in [f"services/{s}" for s in SERVICES] + [f"industries/{s}" for s in INDUSTRIES]:
        soup = soup_of(site_dir / p / "index.html")
        kw = soup.body["data-keyword"]
        head = soup.title.get_text() + soup.h1.get_text()
        assert all(w in head for w in kw.split()), (p, kw)


def test_index_pages_list_all(site_dir):
    s = str(soup_of(site_dir / "services/index.html"))
    for x in SERVICES:
        assert f"/services/{x}/" in s, x
    i = str(soup_of(site_dir / "industries/index.html"))
    for x in INDUSTRIES:
        assert f"/industries/{x}/" in i, x
