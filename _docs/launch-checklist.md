# 홈페이지 v2 공개 체크리스트

작성 2026. 12. 7. · 작업 브랜치 `v2`(공개 사이트는 아직 기존 `main`)

`main`에 병합하는 순간 공개됩니다. 아래 1~3번이 끝나기 전에는 병합하지 않습니다.
도메인 연결 전에 병합하면 기존 jeongamhr.github.io가 아직 연결되지 않은 jeongamhr.kr로 넘어가 사이트가 열리지 않습니다.

## 1. 대표 확인 (공개 전 필수)

- [ ] 이현욱 대표 프로필의 `[확인 필요]` 3곳: 위촉 이력, TBN 부산 라디오 프로그램명, 학력 (`_people/lee-hyunwook.md`)
  - 이 항목이 남아 있으면 `main` 빌드 검사(`test_no_unconfirmed_markers`)가 실패하도록 되어 있습니다.
- [ ] 업무별 담당 노무사 배정 확인 (`_services/*.md`, `_industries/*.md`의 `owner`)
- [ ] 자문료 표 문구: 6구간 금액을 '노동 법률 자문(급여 아웃소싱 제외) 월 정액, 부가세 별도'로 표기함
- [ ] 개인정보 보호책임자: 대표 공인노무사 이현욱, 시행일 2026. 12. 18.
- [ ] 인사이트 8건 내용 검토
- [ ] 한국공인노무사회 광고 관련 규정 존재 여부 확인

## 2. 도메인 구매·확인 (대표)

1. jeongamhr.kr 구매(국내 등록업체)
2. GitHub 조직 jeongamhr → Settings → Pages → **Verified domains**에 jeongamhr.kr 추가, 안내되는 TXT 레코드를 등록업체 DNS에 입력해 소유 확인
   - GitHub 공식 문서는 DNS를 연결하기 전에 사용자 도메인을 먼저 등록·확인하도록 권고합니다(도메인 탈취 방지).

## 3. 공개 (Claude 진행 가능)

1. `v2`를 `main`에 병합 → `CNAME` 파일로 jeongamhr.kr가 Pages 사용자 도메인으로 등록됨
2. 등록업체 DNS 입력(대표, 값은 GitHub 공식 문서 기준)

| 종류 | 호스트 | 값 |
| --- | --- | --- |
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | jeongamhr.github.io |

3. 인증서 발급 후(최대 24시간) 저장소 Settings → Pages → **Enforce HTTPS** 켜기
4. 확인: https://jeongamhr.kr/ , /services/advisory/ , /services.html(이동), /robots.txt , /sitemap.xml , /feed.xml , https://jeongamhr.github.io/ (jeongamhr.kr로 이동)
5. `main` 푸시 때 IndexNow 통지(네이버·빙)가 자동 실행됨(`.github/workflows/indexnow.yml`)

## 4. 검색엔진 등록 (대표 계정)

- [ ] 구글 서치콘솔: jeongamhr.kr 속성 추가·소유확인, 사이트맵 `https://jeongamhr.kr/sitemap.xml` 제출, 기존 github.io 속성에서 주소 변경 도구 사용
- [ ] 네이버 서치어드바이저: jeongamhr.kr 등록·소유확인, 사이트맵과 RSS `https://jeongamhr.kr/feed.xml` 제출
- [ ] 빙 웹마스터도구: jeongamhr.kr 등록, 사이트맵 제출

## 5. 홈페이지 밖 정비 (대표)

- [ ] 네이버 스마트플레이스: 홈페이지 주소 jeongamhr.kr, 카카오톡 채널 연결, 업무 소개 문구를 홈페이지와 맞춤
- [ ] 구글 비즈니스 프로필 등록 또는 정비
- [ ] 블로그 서명·프로필, 명함, 제안서, 메일 서명의 홈페이지 주소 변경
- [ ] 크몽·사람인 등 외부 등재 정보의 상호·주소·전화·홈페이지 주소 통일

## 6. 공개 후

- 구글 애널리틱스(GA4) 측정 ID를 만들면 `_data/firm.yml`의 `ga4_id`에 넣기(전화·카카오 클릭 측정)
- 오픈 1개월 후 첫 점검 보고, 이후 월 1회
- `site-preview` 브랜치는 검수용 빌드 결과물이며 공개 후 삭제 가능
