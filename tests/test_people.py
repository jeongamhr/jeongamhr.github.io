from conftest import page_text, soup_of

PEOPLE = [("lee-hyunwook", "이현욱"), ("kim-dongyu", "김동유"), ("park-soyoung", "박소영")]


def test_people_pages_and_jsonld(site_dir):
    for slug, name in PEOPLE:
        soup = soup_of(site_dir / f"people/{slug}/index.html")
        assert name in soup.h1.get_text(), slug
        assert '"Person"' in str(soup), slug


def test_team_section(site_dir):
    t = page_text(site_dir / "people/index.html")
    assert "급여·아웃소싱팀" in t
    for _, name in PEOPLE:
        assert name in t


def test_kim_dongyu_facts(site_dir):
    t = page_text(site_dir / "people/kim-dongyu/index.html")
    for s in ["부대표 공인노무사", "2017", "노사발전재단", "국선 공인노무사", "부산교육청 직업계고", "50여 건"]:
        assert s in t, s


def test_service_owner_links_resolve(site_dir):
    soup = soup_of(site_dir / "services/harassment-investigation/index.html")
    assert soup.select_one("[data-owner] a[href='/people/kim-dongyu/']")


def test_lee_hyunwook_profile_from_brochure(site_dir):
    t = page_text(site_dir / "people/lee-hyunwook/index.html")
    for s in ["부산고등법원 민사조정위원", "이현욱 꼭 필요한 노무이야기", "부산·울산·경남지회 지회장"]:
        assert s in t, s
    assert "[확인 필요]" not in t


def test_team_size_seven(site_dir):
    t = page_text(site_dir / "people/index.html")
    assert "총 7인" in t and "6인" not in t


PROFILE = {
    "lee-hyunwook": ["자격", "2005", "공인노무사 자격 취득", "학력", "부산대학교 경영학 석사", "2011",
                     "경성대학교 경영학 박사과정 수료", "2019", "현재 위촉", "주요 경력", "부산고등법원 민사조정위원"],
    "kim-dongyu": ["자격", "2017", "공인노무사 자격 취득", "학력", "부경대학교 경제학부 졸업",
                   "부경대학교 법학과 노동법 전공 수료", "2024", "국선 공인노무사"],
    "park-soyoung": ["자격", "2025", "제34회 공인노무사시험 합격", "학력", "부산교육대학교 초등교육과 졸업", "2022",
                     "초등교원 임용시험 합격", "2024", "2025년 12월", "노무법인 정암 입사"],
}


def test_person_profile_sections(site_dir):
    for slug, items in PROFILE.items():
        soup = soup_of(site_dir / f"people/{slug}/index.html")
        prof = soup.select_one("[data-profile]")
        assert prof is not None, slug
        t = prof.get_text(" ", strip=True)
        for s in items:
            assert s in t, (slug, s)


def test_people_index_shows_qualification_and_education(site_dir):
    soup = soup_of(site_dir / "people/index.html")
    t = soup.get_text(" ", strip=True)
    for s in ["2005년 공인노무사 자격 취득", "2017년 공인노무사 자격 취득", "2025년 제34회 공인노무사시험 합격",
              "부산대학교 경영학 석사", "부경대학교 경제학부 졸업", "부산교육대학교 초등교육과 졸업"]:
        assert s in t, s


def test_home_team_cards_show_qualification_year(site_dir):
    t = soup_of(site_dir / "index.html").select_one("[data-team]").get_text(" ", strip=True)
    for y in ["2005년", "2017년", "2025년"]:
        assert y in t, y
