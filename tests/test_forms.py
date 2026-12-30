"""홈페이지 상담 신청서(근로자용·사업주용) 검사."""
import os
import re

import pytest

from conftest import soup_of

STRICT = os.environ.get("STRICT") == "1"

CHOOSER = "consult/apply/index.html"
WORKER = "consult/apply/worker/index.html"
EMPLOYER = "consult/apply/employer/index.html"
FORM_PAGES = {WORKER, EMPLOYER, CHOOSER, "index.html"}  # 상세 신청서 2종 + 간편 신청서(홈·선택 화면)

# (name, 필수 여부)
WORKER_FIELDS = [
    ("name", True), ("phone", True), ("email", False), ("reply", True),
    ("contact_time", False), ("region", True), ("industry", False),
    ("size", False), ("status", True), ("retire_date", False),
    ("topics", True), ("notice_date", False), ("procedure", False),
    ("message", True),
]
EMPLOYER_FIELDS = [
    ("company", True), ("name", True), ("title", False), ("phone", True),
    ("email", True), ("reply", True), ("location", True), ("industry", True),
    ("size", True), ("union", False), ("topics", True), ("method", False),
    ("deadline", False), ("message", True),
]


def form_of(site_dir, rel):
    soup = soup_of(site_dir / rel)
    form = soup.find("form", attrs={"data-consult-form": True})
    assert form is not None, rel
    return soup, form


def test_forms_only_on_apply_pages(site_pages):
    for path, soup in site_pages:
        if path in FORM_PAGES:
            continue
        assert soup.find("form") is None, path


@pytest.mark.parametrize("rel,kind,fields", [
    (WORKER, "worker", WORKER_FIELDS),
    (EMPLOYER, "employer", EMPLOYER_FIELDS),
])
def test_form_fields(site_dir, rel, kind, fields):
    _, form = form_of(site_dir, rel)
    assert form.get("method", "").lower() == "post"
    assert form.find("input", attrs={"type": "hidden", "name": "form_type",
                                     "value": kind})
    for name, required in fields:
        els = form.find_all(attrs={"name": name})
        assert els, (rel, name)
        if name == "topics":
            # 체크박스 묶음은 하나 이상 선택을 스크립트·서버에서 검사한다
            assert all(e.get("type") == "checkbox" for e in els), name
            assert form.find(attrs={"data-required-group": "topics"}), rel
        elif required:
            assert any(e.has_attr("required") for e in els), (rel, name)
        else:
            assert not any(e.has_attr("required") for e in els), (rel, name)
        for e in els:
            # 모든 입력란에 화면에 보이는 이름표가 있어야 한다
            if e.get("type") in ("radio", "checkbox"):
                assert e.find_parent("label") or e.get("id"), (rel, name)
            else:
                assert e.get("id") and form.find("label", attrs={"for": e["id"]}), (rel, name)
    msg = form.find("textarea", attrs={"name": "message"})
    assert msg.get("maxlength") == "1500"
    assert form.find("input", attrs={"type": "file"}) is None


@pytest.mark.parametrize("rel", sorted(FORM_PAGES))
def test_form_spam_guard(site_dir, rel):
    _, form = form_of(site_dir, rel)
    hp = form.find("input", attrs={"name": "website"})
    assert hp is not None
    assert hp.get("tabindex") == "-1" and hp.get("autocomplete") == "off"
    assert "hp" in (hp.find_parent(class_="hp") or {}).get("class", [])
    assert form.find("input", attrs={"type": "hidden", "name": "started_at"})


@pytest.mark.parametrize("rel", sorted(FORM_PAGES))
def test_form_consents(site_dir, rel):
    _, form = form_of(site_dir, rel)
    for name in ("consent_collect", "consent_transfer"):
        box = form.find("input", attrs={"type": "checkbox", "name": name})
        assert box is not None and box.has_attr("required"), (rel, name)
    collect = form.find(attrs={"data-consent": "collect"}).get_text(" ")
    for item in ("수집·이용 목적", "수집 항목", "보유·이용 기간",
                 "거부할 권리", "상담 종료 후 1년"):
        assert item in collect, (rel, item)
    transfer = form.find(attrs={"data-consent": "transfer"}).get_text(" ")
    for item in ("Google LLC", "미국", "googlekrsupport@google.com",
                 "이전 일시", "이전 방법", "거부"):
        assert item in transfer, (rel, item)
    text = form.get_text(" ")
    assert "주민등록번호" in text


@pytest.mark.parametrize("rel", sorted(FORM_PAGES))
def test_form_endpoint_and_script(site_dir, rel):
    soup, form = form_of(site_dir, rel)
    action = form.get("action", "")
    if STRICT:
        assert action.startswith("https://script.google.com/macros/s/"), action
    assert soup.find("script", src=re.compile(r"/assets/js/consult-form\.js"))
    assert form.find(attrs={"data-form-status": True}) is not None


def test_chooser_links_both_forms(site_dir):
    soup = soup_of(site_dir / CHOOSER)
    hrefs = {a.get("href") for a in soup.find_all("a")}
    assert "/consult/apply/worker/" in hrefs
    assert "/consult/apply/employer/" in hrefs


def test_apply_pages_linked(site_dir):
    for rel, target in [("consult/index.html", "/consult/apply/employer/"),
                        ("consult/individual/index.html", "/consult/apply/worker/"),
                        ("index.html", "/consult/apply/")]:
        hrefs = {a.get("href") for a in soup_of(site_dir / rel).find_all("a")}
        assert target in hrefs, (rel, target)
    home = soup_of(site_dir / "index.html")
    qb = home.find(attrs={"data-quickbar": True})
    assert qb.find("a", href="/consult/apply/"), "quickbar"


def test_privacy_covers_forms(site_dir):
    text = soup_of(site_dir / "privacy/index.html").get_text(" ")
    assert "입력하는 기능이 없습니다" not in text
    for item in ("홈페이지 상담 신청서", "Google LLC", "위탁", "국외 이전",
                 "googlekrsupport@google.com", "2026년 12월 31일"):
        assert item in text, item


def test_form_css_mobile_safe():
    """휴대폰 입력란 글자 16px 이상(아이폰 자동 확대 방지), 표 가로 넘침 방지."""
    from conftest import ROOT
    css = (ROOT / "assets/css/style.css").read_text(encoding="utf-8")
    m = re.search(r"\.cform input\[type=text\][^{]*\{([^}]*)\}", css)
    size = re.search(r"font-size:([\d.]+)px", m.group(1))
    assert size and float(size.group(1)) >= 16
    assert re.search(r"\.prose table\{[^}]*overflow-x:auto", css)


def test_every_contact_block_offers_application(content_pages):
    """카카오톡·전화 버튼이 있는 하단 안내 칸에는 상담 신청서 버튼도 있어야 한다."""
    kakao = "pf.kakao.com"
    for path, soup in content_pages:
        if path.startswith("consult/apply/"):
            continue
        blocks = soup.select(".cta, .hero-cta, .cta-rows, .contact-main, .mobile-bar")
        for b in blocks:
            if b.find("a", href=re.compile(kakao)):
                assert b.find("a", href=re.compile(r"^/consult/apply/")), (path, b.get("class"))
