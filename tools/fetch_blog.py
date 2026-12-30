"""김동유 노무사 네이버 블로그 RSS에서 최신 글 목록을 받아 _data/naver_blog.json 으로 저장한다.

사용: python3 tools/fetch_blog.py   (GitHub Actions blog-sync 워크플로가 주기적으로 실행)
글 제목·주소·날짜·분류만 저장하고 본문은 가져오지 않는다.
"""
import html
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

BLOG_ID = "kimmusa92"
BLOG_URL = f"https://blog.naver.com/{BLOG_ID}"
RSS_URL = f"https://rss.blog.naver.com/{BLOG_ID}.xml"
OUT = Path(__file__).resolve().parent.parent / "_data" / "naver_blog.json"
LIMIT = 30


def parse(xml_text):
    root = ET.fromstring(xml_text)
    items = []
    for it in root.iter("item"):
        title = html.unescape(it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip().split("?")[0]
        if not title or not link.startswith(BLOG_URL + "/"):
            continue
        when = parsedate_to_datetime(it.findtext("pubDate"))
        items.append({
            "title": title,
            "url": link,
            "date": when.strftime("%Y-%m-%d"),
            "category": html.unescape(it.findtext("category") or "").strip(),
            "_ts": when.timestamp(),
        })
    items.sort(key=lambda x: x["_ts"], reverse=True)
    for i in items:
        del i["_ts"]
    return items[:LIMIT]


def main():
    req = urllib.request.Request(RSS_URL, headers={"User-Agent": "jeongamhr.kr blog-sync"})
    with urllib.request.urlopen(req, timeout=30) as r:
        items = parse(r.read().decode("utf-8"))
    if not items:
        print("RSS에서 글을 찾지 못해 기존 파일을 유지합니다.")
        return 0
    data = {"blog_url": BLOG_URL, "items": items}
    new = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    if new != old:
        OUT.write_text(new, encoding="utf-8")
        print(f"갱신: {len(items)}건")
    else:
        print("변경 없음")
    return 0


if __name__ == "__main__":
    sys.exit(main())
