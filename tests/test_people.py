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
    assert "학력" not in t


def test_team_size_six(site_dir):
    t = page_text(site_dir / "people/index.html")
    assert "총 6인" in t and "7인" not in t
