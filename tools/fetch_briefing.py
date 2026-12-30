"""홈페이지 수신기(Apps Script)에 쌓인 노동 뉴스 브리핑을 _data/news_briefing.json 으로 저장한다.

사무실 PC의 노동브리핑 봇이 월·수·금 카카오톡 발송 내용 중 중요 사안을 수신기로 보내면,
GitHub Actions(blog-sync)가 주기적으로 이 스크립트를 실행해 /news/ 페이지에 반영한다.
"""
import json
import sys
import urllib.request
from pathlib import Path

import re

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_data" / "news_briefing.json"
LIMIT = 60


def endpoint():
    text = (ROOT / "_data" / "firm.yml").read_text(encoding="utf-8")
    m = re.search(r'^form_endpoint:\s*"?([^"\n]+)"?', text, re.M)
    return m.group(1).strip() if m else ""


def normalize(raw):
    items = []
    for it in raw.get("items", []):
        url = str(it.get("url", "")).strip()
        title = str(it.get("title", "")).strip()
        if not title or not re.match(r"^https?://", url):
            continue
        items.append({
            "date": str(it.get("date", ""))[:10],
            "title": title[:200],
            "source": str(it.get("source", "")).strip()[:50],
            "url": url,
            "summary": str(it.get("summary", "")).strip()[:400],
            "point": str(it.get("point", "")).strip()[:300],
        })
    items.sort(key=lambda x: x["date"], reverse=True)
    return items[:LIMIT]


def main():
    url = endpoint()
    if not url:
        print("수신기 주소가 없습니다."); return 0
    with urllib.request.urlopen(url + "?briefing=1", timeout=60) as r:
        raw = json.loads(r.read().decode("utf-8"))
    data = {"items": normalize(raw)}
    new = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    old = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
    if new != old:
        OUT.write_text(new, encoding="utf-8"); print(f"갱신: {len(data['items'])}건")
    else:
        print("변경 없음")
    return 0


if __name__ == "__main__":
    sys.exit(main())
