"""변경된 소스 파일을 공개 URL로 바꾸어 IndexNow(네이버·빙)에 알린다.

사용: python tools/indexnow.py <이전 커밋> <현재 커밋>
키는 저장소 루트의 <32자 16진수>.txt 파일에서 읽는다(공개 파일이므로 비밀값이 아님).
"""
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://jeongamhr.kr"
HOST = "jeongamhr.kr"
ENDPOINTS = ["https://api.indexnow.org/indexnow", "https://searchadvisor.naver.com/indexnow"]

PAGES = {
    "index.md": "/", "about.md": "/about/", "faq.md": "/faq/", "privacy.md": "/privacy/",
    "consult/index.md": "/consult/", "blog.html": "/blog/", "news.html": "/news/",
    "consult/apply/index.html": "/consult/apply/", "consult/apply/employer.html": "/consult/apply/employer/",
    "consult/apply/worker.html": "/consult/apply/worker/", "llms.txt": "/llms.txt",
    "services/index.md": "/services/", "industries/index.md": "/industries/",
    "people/index.md": "/people/", "insights/index.md": "/insights/",
}
COLLECTIONS = {"_services": "services", "_industries": "industries", "_people": "people"}
POST = re.compile(r"^_posts/\d{4}-\d{2}-\d{2}-(.+)\.(md|markdown|html)$")


def changed_urls(paths, base=BASE):
    """소스 경로 목록 → 공개 URL 목록(순서 유지, 중복 제거). 공개 페이지가 아니면 제외."""
    out = []
    for p in paths:
        path = None
        if p in PAGES:
            path = PAGES[p]
        elif (m := POST.match(p)):
            path = f"/insights/{m.group(1)}/"
        elif p.split("/")[0] in COLLECTIONS and p.endswith(".md"):
            coll, name = p.split("/", 1)
            path = f"/{COLLECTIONS[coll]}/{Path(name).stem}/"
        elif (m := re.fullmatch(r"region/([a-z-]+)\.md", p)):
            path = f"/region/{m.group(1)}/"
        elif "/" not in p and p.endswith(".html") and not p.startswith(("google", "naver", "404")):
            path = f"/{p}"
        elif p.startswith("_data/"):
            path = "/"
        if path and base + path not in out:
            out.append(base + path)
    return out


def find_key(root=ROOT):
    for f in root.glob("*.txt"):
        if re.fullmatch(r"[0-9a-f]{32}", f.stem) and f.read_text().strip() == f.stem:
            return f.stem
    raise SystemExit("IndexNow 키 파일 없음")


def submit(urls, key, host=HOST, endpoint=ENDPOINTS[0]):
    """IndexNow에 URL 목록을 보내고 HTTP 상태코드를 돌려준다."""
    body = json.dumps({"host": host, "key": key, "keyLocation": f"https://{host}/{key}.txt",
                       "urlList": urls}).encode("utf-8")
    req = urllib.request.Request(endpoint, data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def main(before, after):
    files = subprocess.run(["git", "diff", "--name-only", before, after],
                           capture_output=True, text=True, cwd=ROOT, check=True).stdout.split()
    urls = changed_urls(files)
    if not urls:
        print("알릴 URL 없음")
        return
    key = find_key()
    for ep in ENDPOINTS:
        print(ep, submit(urls, key, endpoint=ep), len(urls), "건")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
