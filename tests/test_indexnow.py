import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.indexnow import changed_urls  # noqa: E402


def test_changed_urls_maps_sources():
    assert changed_urls(["_services/advisory.md",
                         "_posts/2026-12-08-employees-10-work-rules.md",
                         "assets/css/style.css"]) == [
        "https://jeongamhr.kr/services/advisory/",
        "https://jeongamhr.kr/insights/employees-10-work-rules/"]


def test_changed_urls_pages_and_people():
    assert changed_urls(["consult/index.md", "about.md", "_people/kim-dongyu.md",
                         "_industries/hospital.md", "_data/firm.yml"]) == [
        "https://jeongamhr.kr/consult/",
        "https://jeongamhr.kr/about/",
        "https://jeongamhr.kr/people/kim-dongyu/",
        "https://jeongamhr.kr/industries/hospital/",
        "https://jeongamhr.kr/"]


def test_changed_urls_region_and_root_pages():
    urls = changed_urls(["region/gimhae-yangsan.md", "busan-labor-attorney-guide.html", "assets/img/people/kim-dongyu.jpg"])
    assert urls == ["https://jeongamhr.kr/region/gimhae-yangsan/", "https://jeongamhr.kr/busan-labor-attorney-guide.html"]
