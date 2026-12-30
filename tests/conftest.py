import os
from pathlib import Path

import pytest
import yaml
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
SITE = Path(os.environ.get("SITE_DIR", ROOT / "_site"))
VERIFICATION_FILES = {
    "googleaf093d06029104ae.html",
    "google8a6c7c763bc01317.html",
    "navere8ad49f73548eb2e414290c22c3a2adf.html",
    "naver2b95ae6f4a08ee7799d58e67cc3eedf2.html",
}


def soup_of(path):
    return BeautifulSoup(Path(path).read_text(encoding="utf-8"), "html.parser")


def page_text(path):
    return soup_of(path).get_text(" ", strip=True)


@pytest.fixture(scope="session")
def site_dir():
    assert SITE.is_dir(), f"빌드 결과 없음: {SITE}"
    return SITE


@pytest.fixture(scope="session")
def site_pages(site_dir):
    pages = []
    for p in sorted(site_dir.rglob("*.html")):
        rel = p.relative_to(site_dir).as_posix()
        if rel in VERIFICATION_FILES:
            continue
        pages.append((rel, soup_of(p)))
    return pages


@pytest.fixture(scope="session")
def content_pages(site_pages):
    """리다이렉트(이동) 페이지를 뺀 실제 내용 페이지."""
    return [(p, s) for p, s in site_pages
            if not s.find("meta", attrs={"http-equiv": "refresh"})]


@pytest.fixture(scope="session")
def firm():
    return yaml.safe_load((ROOT / "_data" / "firm.yml").read_text(encoding="utf-8"))
