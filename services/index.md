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
<div class="svc-cards" data-svc-cards>
{%- assign svcs = site.services | sort: "order" %}
{%- for s in svcs %}
  <a class="svc-card" href="{{ s.url }}">
    <img src="/assets/img/services/{{ s.slug }}.svg" alt="" width="320" height="160" loading="lazy">
    <div class="svc-card-body">
      <h3>{{ s.heading }}</h3>
      <p>{{ s.card_line }}</p>
      <span class="go">자세히 보기<svg class="ico" aria-hidden="true"><use href="#i-arrow"/></svg></span>
    </div>
  </a>
{%- endfor %}
</div>

{% include fee-schedule.html %}
