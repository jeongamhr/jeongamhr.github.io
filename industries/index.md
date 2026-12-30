---
title: 업종별 자문 — 병원·요양시설, 제조업, 건설업, 스타트업
heading: 업종별 자문
eyebrow: Industries
description: 업종마다 반복되는 노무 쟁점이 다릅니다. 병원·요양시설, 제조업, 건설업, 스타트업·서비스업의 주요 쟁점과 정암의 수행 경험.
lede: 업종마다 반복되는 쟁점이 다릅니다. 같은 업종을 오래 다룬 경험이 진단 시간을 줄입니다.
permalink: /industries/
last_modified_at: '2026-12-30'
---
<div class="cards">
{%- assign inds = site.industries | sort: "order" %}
{%- for s in inds %}
  <a class="card link" href="{{ s.url }}"><h3>{{ s.heading }}</h3><p>{{ s.summary | strip_html | truncate: 110 }}</p></a>
{%- endfor %}
</div>
