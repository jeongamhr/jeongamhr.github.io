---
title: 업무분야 — 노무자문·외부조사·노동위원회·급여 아웃소싱
heading: 업무분야
eyebrow: Services
description: 노무법인 정암의 7개 업무분야와 보수 기준. 기업 노무자문, 직장 내 괴롭힘 외부조사, 노동위원회 사건 대리, 취업규칙, 근로시간·임금체계, 급여·사회보험 아웃소싱, 산재·중대재해 대응.
lede: 사건이 생긴 뒤의 대응보다 생기기 전의 정비가 비용과 위험 모두에서 유리합니다. 정암은 두 국면을 함께 담당합니다.
permalink: /services/
redirect_from:
  - /services.html
last_modified_at: '2026-12-30'
---
<div class="cards">
{%- assign svcs = site.services | sort: "order" %}
{%- for s in svcs %}
  <a class="card link" href="{{ s.url }}"><h3>{{ s.heading }}</h3><p>{{ s.summary | strip_html | truncate: 110 }}</p></a>
{%- endfor %}
</div>

## 상시근로자 수에 따라 달라지는 의무

| 상시근로자 수 | 새로 적용되는 주요 의무 |
| --- | --- |
| 1명 이상 | 근로계약서 작성·교부, 최저임금, 퇴직금, 4대보험 |
| 5명 이상 | 해고 제한, 연장·야간·휴일근로 가산수당, 연차유급휴가, 직장 내 괴롭힘 금지, 중대재해처벌법 |
| 10명 이상 | 취업규칙 작성·신고 |
| 30명 이상 | 노사협의회 설치, 고충처리위원 선임 |

정확한 적용 여부는 근로기준법 시행령 제7조의2의 상시근로자 수 산정 방식에 따라 판단합니다.

{% include fee-schedule.html %}
