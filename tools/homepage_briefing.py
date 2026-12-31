"""노동브리핑 봇 → 홈페이지 노무 인사이트 「[금주 노동 뉴스]」 전송 모듈 (사무실 PC용)

사용법
  1) 이 파일을 노동브리핑 봇 폴더에 넣는다.
  2) 같은 폴더에 homepage_briefing.ini 파일을 만들고 아래 두 줄을 적는다(토큰은 따로 전달받은 값).
       [homepage]
       BRIEFING_TOKEN = 전달받은_토큰
  3) 봇이 카카오톡 발송을 마친 직후에 아래 두 줄을 추가한다.
       from homepage_briefing import push_briefing
       push_briefing(뉴스_목록)        # 뉴스_목록: 아래 형식의 dict 목록
     각 뉴스 dict 키: title(제목, 필수), url(원문 주소, 필수), date(YYYY-MM-DD), source(언론사),
                       summary(요약 2~3문장), point(사업주 체크 포인트 1문장), important(True/False, 선택)

중요 사안 고르기
  - 뉴스에 important=True 가 있으면 그 뉴스만 보낸다.
  - 없으면 제목·요약에 아래 KEYWORDS 가 많이 들어간 순으로 최대 MAX_ITEMS 건을 고른다.
  - 기사 본문을 그대로 옮기지 말고, 봇이 쓴 요약(우리 말로 다시 쓴 2~3문장)만 보낸다.

전송된 뉴스는 법인 구글 시트 「뉴스브리핑」 탭에 쌓이고, 보낸 날짜별로 글 1건이 되어 노무 인사이트에 자동 게시된다(약 3시간 간격 확인).
같은 주소(url)의 뉴스는 한 번만 올라간다.
"""
import configparser
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ENDPOINT = "https://script.google.com/macros/s/AKfycbxzriEhTccPU6pNA5uSU2YJ2GkH8dtD3Ug-HK0-Mbjqs4SuXQfDnMl25dTyoVif4RE/exec"
MAX_ITEMS = 5
KEYWORDS = [
    "개정", "시행", "입법예고", "국회", "최저임금", "통상임금", "근로시간", "주52시간", "연장근로",
    "대법원", "판결", "판례", "행정해석", "고용노동부", "근로감독", "과태료", "중대재해", "산업재해", "산재",
    "직장 내 괴롭힘", "성희롱", "부당해고", "해고", "임금체불", "퇴직금", "육아휴직", "출산휴가",
    "노동조합", "노란봉투법", "단체교섭", "파업", "4대보험", "고용보험", "정년", "외국인 근로자", "지원금",
]


def _token():
    tok = os.environ.get("BRIEFING_TOKEN", "").strip()
    if tok:
        return tok
    ini = Path(__file__).with_name("homepage_briefing.ini")
    if ini.exists():
        cp = configparser.ConfigParser()
        cp.read(ini, encoding="utf-8")
        return cp.get("homepage", "BRIEFING_TOKEN", fallback="").strip()
    return ""


def select_important(items, limit=MAX_ITEMS):
    flagged = [i for i in items if i.get("important")]
    if flagged:
        return flagged[:limit]

    def score(i):
        text = f"{i.get('title', '')} {i.get('summary', '')}"
        return sum(1 for k in KEYWORDS if k in text)

    ranked = sorted((i for i in items if score(i) > 0), key=score, reverse=True)
    return ranked[:limit]


def push_briefing(items, select=True, dry_run=False):
    """뉴스 목록 중 중요 사안을 홈페이지 수신기로 보낸다. 실패해도 봇이 멈추지 않도록 예외를 삼킨다."""
    try:
        chosen = select_important(items) if select else list(items)[:20]
        payload = [{k: str(i.get(k, "") or "") for k in ("date", "title", "source", "url", "summary", "point")}
                   for i in chosen if i.get("title") and str(i.get("url", "")).startswith("http")]
        if not payload:
            print("[홈페이지] 보낼 중요 뉴스가 없습니다.")
            return 0
        if dry_run:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            return len(payload)
        token = _token()
        if not token:
            print("[홈페이지] BRIEFING_TOKEN 이 없어 전송하지 않았습니다(homepage_briefing.ini 확인).")
            return 0
        body = urllib.parse.urlencode({"form_type": "briefing", "token": token,
                                       "items": json.dumps(payload, ensure_ascii=False)}).encode("utf-8")
        req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                     headers={"Content-Type": "application/x-www-form-urlencoded"})
        with urllib.request.urlopen(req, timeout=60) as r:
            res = json.loads(r.read().decode("utf-8"))
        print(f"[홈페이지] 전송 결과: {res}")
        return int(res.get("added", 0)) if res.get("status") == "ok" else 0
    except Exception as e:  # 봇 본래 작업(카톡 발송)에 영향 주지 않기
        print(f"[홈페이지] 전송 실패: {e}")
        return 0


if __name__ == "__main__":
    # 확인용: python homepage_briefing.py  → 전송하지 않고, 토큰 설정 여부와 고른 결과만 출력한다
    print("BRIEFING_TOKEN 설정:", "있음" if _token() else "없음")
    sample = [{"title": "예시) 최저임금 고시 관련 기사", "url": "https://example.com/news/1",
               "date": "2026-12-30", "source": "예시", "summary": "요약 예시", "point": "체크 포인트 예시"}]
    push_briefing(sample, dry_run=True)
