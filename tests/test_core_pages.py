from conftest import page_text, soup_of

FEES = ["19인 이하", "100,000원", "20~29인", "150,000원", "30~49인", "200,000원",
        "50~99인", "250,000원", "100인 이상", "별도 협의", "부가세"]
OLD_FEES = ["110,000원", "11만 원", "10~15인", "16~20인", "21~25인", "26~30인", "31인 이상"]


def test_fee_table_values(site_dir):
    t = page_text(site_dir / "consult/index.html")
    for s in FEES:
        assert s in t, s
    for s in ["급여", "사건 대리", "외부조사", "컨설팅"]:
        assert s in t, s


def test_home_stats(site_dir):
    # 숫자와 단위를 다른 크기로 표시하므로 공백을 빼고 비교한다
    t = page_text(site_dir / "index.html").replace(" ", "")
    for s in ["2006", "290여개소", "170여개소", "200개사업장"]:
        assert s in t, s


def test_faq_has_15_plus_and_jsonld(site_dir):
    soup = soup_of(site_dir / "faq/index.html")
    assert len(soup.select("[data-faq-item]")) >= 15
    assert '"FAQPage"' in str(soup)


def test_worker_form_carries_individual_guide(site_dir):
    # 근로자 개인 상담 안내는 근로자 신청서로 합침. 옛 주소는 신청서로 연결
    t = page_text(site_dir / "consult/apply/worker/index.html")
    for s in ["노동청 진정 대리", "구제신청 대리", "3개월 이내", "제49조", "제112조", "이해관계가 충돌"]:
        assert s in t, s
    old = (site_dir / "consult/individual/index.html").read_text(encoding="utf-8")
    assert "https://jeongamhr.kr/consult/apply/worker/" in old and 'http-equiv="refresh"' in old


def test_privacy_mentions_kakao_and_analytics(site_dir):
    t = page_text(site_dir / "privacy/index.html")
    assert "카카오톡 채널" in t and "개인정보 보호책임자" in t and "접속 분석" in t


def test_about_has_directions(site_dir):
    t = page_text(site_dir / "about/index.html")
    assert "수안역 4번 출구" in t and "2006" in t


def test_no_old_fee_tiers_anywhere(content_pages):
    for path, soup in content_pages:
        t = soup.get_text(" ", strip=True)
        for old in OLD_FEES:
            assert old not in t, f"{path}: {old}"


def test_services_fee_schedule(site_dir):
    soup = soup_of(site_dir / "services/index.html")
    sec = soup.find(id="fees")
    assert sec is not None
    t = sec.get_text(" ", strip=True)
    for s in ["19인 이하", "4대보험 아웃소싱", "1인당 월 1만 원", "300만 원부터", "200만 원부터",
              "30~50% 감액", "유연근무제 설계", "체당금", "50만~100만 원", "최초요양신청", "유족보상", "고용유지지원금"]:
        assert s in t, s


def test_fee_schedule_layout_requests(site_dir):
    soup = soup_of(site_dir / "services/index.html")
    t = soup.get_text(" ", strip=True)
    assert "상시근로자 수에 따라 달라지는 의무" not in t
    assert "50% 증액" not in t and "노동조합이 있는 사업장" not in t
    h2 = soup.find(id="fees").find("h2")
    assert h2.find("small") and "10% VAT 별도" in h2.get_text()
    assert "사전 미팅 간 금액을 안내해 드립니다" in t
    rows = soup.select("[data-outsourcing-fee] tbody tr")
    assert len(rows) == 3 and "법률자문료 + 27만 원" in t
