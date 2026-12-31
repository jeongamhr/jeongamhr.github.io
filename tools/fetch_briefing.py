"""홈페이지 수신기(Apps Script)에 쌓인 노동 뉴스를 노무 인사이트 글로 만든다.

사무실 PC의 노동브리핑 봇이 월·수·금 카카오톡 발송 내용 중 중요 사안을 수신기로 보내면,
GitHub Actions(blog-sync)가 주기적으로 이 스크립트를 실행해 등록일마다 글 1건
(_posts/날짜-labor-news-날짜.md, 제목 앞에 [금주 노동 뉴스])을 만든다.
시트에서 지운 뉴스는 다음 실행 때 글에서도 빠진다. 시트가 비어 있으면 기존 글은 건드리지 않는다.
"""
import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "_posts"
PREFIX = "[금주 노동 뉴스]"
SHEET_LIMIT = 300  # 수신기가 한 번에 돌려주는 최대 행 수
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def endpoint():
    text = (ROOT / "_data" / "firm.yml").read_text(encoding="utf-8")
    m = re.search(r'^form_endpoint:\s*"?([^"\n]+)"?', text, re.M)
    return m.group(1).strip() if m else ""


def normalize(raw):
    """유효한 뉴스만 남긴다. day 는 글을 묶는 기준일(등록일, 없으면 기사 날짜)."""
    items = []
    for it in raw.get("items", []):
        url = str(it.get("url", "")).strip()
        title = " ".join(str(it.get("title", "")).split())
        date = str(it.get("date", ""))[:10]
        day = str(it.get("posted", ""))[:10]
        day = day if DATE.match(day) else date
        if not title or not re.match(r"^https?://", url) or not DATE.match(day):
            continue
        items.append({
            "day": day, "date": date, "title": title[:200], "url": url,
            "source": str(it.get("source", "")).strip()[:50],
            "summary": str(it.get("summary", "")).strip()[:400],
            "point": str(it.get("point", "")).strip()[:300],
        })
    return items


def esc(s):
    """HTML 이스케이프. 중괄호도 바꾸어 Liquid 문법으로 해석되지 않게 한다."""
    return " ".join(html.escape(s).split()).replace("{", "&#123;").replace("}", "&#125;")


def group(items):
    days = {}
    for it in reversed(items):  # 수신기는 최신순으로 돌려준다 → 보낸 순서로 되돌린다
        days.setdefault(it["day"], []).append(it)
    return days


def render(day, items):
    first = items[0]["title"]
    first = first if len(first) <= 60 else first[:59] + "…"
    title = f"{PREFIX} {first}" + (f" 외 {len(items) - 1}건" if len(items) > 1 else "")
    desc = " / ".join(i["title"] for i in items)
    desc = desc if len(desc) <= 150 else desc[:149] + "…"
    q = lambda s: json.dumps(s, ensure_ascii=False)
    out = ["---", "layout: labor-news", "kind: labor-news", f"title: {q(title)}", f"description: {q(desc)}",
           "tags: []", f"date: '{day}'", f"last_modified_at: '{day}'", "---", '<ul class="newslist" data-news-list>']
    for i in items:
        meta = " · ".join(x for x in [i["date"].replace("-", "."), esc(i["source"])] if x)
        out.append(f'<li><span class="yr">{meta}</span><a href="{esc(i["url"])}" target="_blank" rel="noopener nofollow"><b>{esc(i["title"])}</b></a>')
        if i["summary"]:
            out.append(f'<p>{esc(i["summary"])}</p>')
        if i["point"]:
            out.append(f'<p class="pt"><b>사업주 체크 포인트</b> {esc(i["point"])}</p>')
        out.append("</li>")
    out.append("</ul>")
    return "\n".join(out) + "\n"


def write_posts(raw, posts=POSTS):
    """글을 새로 쓰거나 고치고, 바뀐 파일 이름을 돌려준다."""
    days = group(normalize(raw))
    if days and len(raw.get("items", [])) >= SHEET_LIMIT:
        days.pop(min(days))  # 가장 오래된 날은 일부만 받아 왔을 수 있으므로 기존 글을 유지한다
    if not days:
        return []
    changed = []
    for day, items in days.items():
        f = posts / f"{day}-labor-news-{day.replace('-', '')}.md"
        new = render(day, items)
        if not f.exists() or f.read_text(encoding="utf-8") != new:
            f.write_text(new, encoding="utf-8"); changed.append(f.name)
    for f in posts.glob("*-labor-news-*.md"):
        if f.name[:10] >= min(days) and f.name[:10] not in days:
            f.unlink(); changed.append(f.name)
    return changed


def main():
    url = endpoint()
    if not url:
        print("수신기 주소가 없습니다."); return 0
    with urllib.request.urlopen(url + "?briefing=1", timeout=60) as r:
        raw = json.loads(r.read().decode("utf-8"))
    changed = write_posts(raw)
    print(f"받은 뉴스 {len(raw.get('items', []))}건, 바뀐 글: {', '.join(changed) or '없음'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
