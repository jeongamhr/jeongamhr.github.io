---
title: 업종별 자문 — 병원·요양시설, 요식업, 제조업, 건설업, IT·서비스업, 미용업
heading: 업종별 자문
eyebrow: Industries
description: 업종마다 반복되는 노무 쟁점이 다릅니다. 병원·요양시설, 요식업, 제조업, 건설업, IT·서비스업, 미용업의 주요 쟁점과 정암의 수행 경험.
lede: 업종마다 반복되는 쟁점이 다릅니다. 같은 업종을 오래 다룬 경험이 진단 시간을 줄입니다.
permalink: /industries/
last_modified_at: '2026-12-30'
---
<div class="svc-cards ind-cards" data-svc-cards>
{%- assign inds = site.industries | sort: "order" %}
{%- for s in inds %}
  <a class="svc-card" href="{{ s.url }}">
    <img src="/assets/img/industries/{{ s.slug }}.svg" alt="" width="320" height="160" loading="lazy">
    <div class="svc-card-body">
      <h3>{{ s.heading }}</h3>
      <p>{{ s.card_line }}</p>
      <span class="go">자세히 보기<svg class="ico" aria-hidden="true"><use href="#i-arrow"/></svg></span>
    </div>
  </a>
{%- endfor %}
</div>
