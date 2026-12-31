from conftest import page_text, soup_of

# 자문료·사건 보수 금액은 표시하지 않는다(2026-12-31). 단순 상담 비용(30분 기준)만 예외로 표시한다
FEE_AMOUNTS = ["월 100,000원", "150,000원", "200,000원", "250,000원", "110,000원", "19인 이하 월", "19인 이하 10만", "10~15인",
               "1인당 월", "착수금", "성공보수", "30~50% 감액", "300만 원부터", "부가세 별도"]


def test_fee_guidance_without_amounts(site_dir):
    t = page_text(site_dir / "consult/index.html")
    for s in ["대면 미팅", "사업장 상황", "업무 난이도", "최종 결정", "급여", "사건 대리", "외부조사", "컨설팅"]:
        assert s in t, s


def test_simple_consult_fee(site_dir):
    soup = soup_of(site_dir / "consult/index.html")
    t = soup.select_one("[data-simple-consult]").get_text(" ", strip=True)
    for x in ["단순 상담 안내", "근로자", "50,000", "사업주", "100,000", "30분 기준", "부가세 포함"]:
        assert x in t, x
    assert "신청서 작성만으로는 비용이 발생하지 않으며" in t and "대면 미팅은 별도 비용이 발생하지 않습니다" in t
    for f in ["index.html", "consult/apply/index.html", "consult/apply/worker/index.html", "consult/apply/employer/index.html"]:
        assert soup_of(site_dir / f).select_one("[data-cost-note]"), f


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


def test_no_fee_amounts_anywhere(site_dir, content_pages):
    for path, soup in content_pages:
        html = str(soup)  # 본문, 메타 설명, 구조화 데이터 모두 확인
        for x in FEE_AMOUNTS:
            assert x not in html, f"{path}: {x}"
        assert "보수 기준" not in html and "#fees" not in html, path
    for f in ["llms.txt", "feed.xml", "rss.xml"]:
        t = (site_dir / f).read_text(encoding="utf-8")
        for x in FEE_AMOUNTS:
            assert x not in t, f"{f}: {x}"
