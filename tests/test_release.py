import os

import pytest


@pytest.mark.skipif(os.environ.get("STRICT") != "1", reason="공개(main) 빌드에서만 검사")
def test_no_unconfirmed_markers(site_pages):
    for path, soup in site_pages:
        assert "[확인 필요]" not in soup.get_text(), path


def test_cname(site_dir):
    assert (site_dir / "CNAME").read_text().strip() == "jeongamhr.kr"
