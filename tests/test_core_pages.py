from conftest import page_text, soup_of

FEES = ["10인 미만", "110,000원", "10~15인", "150,000원", "16~20인", "200,000원",
        "21~25인", "250,000원", "26~30인", "300,000원", "31인 이상", "별도 협의", "부가세 별도"]


def test_fee_table_values(site_dir):
    t = page_text(site_dir / "consult/index.html")
    for s in FEES:
        assert s in t, s
    for s in ["급여", "사건 대리", "외부조사", "컨설팅"]:
        assert s in t, s


def test_home_stats(site_dir):
    t = page_text(site_dir / "index.html")
    for s in ["2006", "250여 개소", "150여 개소", "200개 사업장"]:
        assert s in t, s


def test_faq_has_15_plus_and_jsonld(site_dir):
    soup = soup_of(site_dir / "faq/index.html")
    assert len(soup.select("[data-faq-item]")) >= 15
    assert '"FAQPage"' in str(soup)


def test_individual_page_scope(site_dir):
    t = page_text(site_dir / "consult/individual/index.html")
    assert "노동청 진정 대리" in t and "구제신청" in t


def test_privacy_mentions_kakao_and_analytics(site_dir):
    t = page_text(site_dir / "privacy/index.html")
    assert "카카오톡 채널" in t and "개인정보 보호책임자" in t and "접속 분석" in t


def test_about_has_directions(site_dir):
    t = page_text(site_dir / "about/index.html")
    assert "수안역 4번 출구" in t and "2006" in t
