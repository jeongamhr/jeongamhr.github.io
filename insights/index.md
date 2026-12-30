---
title: 인사이트 — 사업주가 묻는 노무 질문과 답
heading: 인사이트
eyebrow: Insights
description: 사업주와 인사담당자가 실제로 묻는 노무 질문에 결론부터 답합니다. 근거 조문과 판례, 작성 노무사, 기준 법령일을 함께 표시합니다.
lede: 사업주가 실제로 묻는 질문에 결론부터 답합니다. 모든 글에 작성 노무사, 근거 조문, 기준 법령일을 표시합니다.
permalink: /insights/
last_modified_at: '2026-12-07'
---
{%- assign alltags = "" | split: "" -%}
{%- for p in site.posts -%}{%- assign alltags = alltags | concat: p.tags -%}{%- endfor -%}
{%- assign alltags = alltags | uniq | sort -%}
{%- if alltags.size > 0 %}
{%- assign areas = site.services | concat: site.industries -%}
<p class="tags">{% for t in alltags %}{% assign a = areas | where: "tag", t | first %}<a href="#t-{{ t }}"><span>{{ a.heading | default: t }}</span></a>{% endfor %}</p>
{%- endif %}

<ul class="postlist big">
{%- for p in site.posts %}
  {%- assign who = site.people | where_exp: "x", "x.slug == p.author" | first %}
  <li data-post-item>
    <a href="{{ p.url }}"><b>{{ p.title }}</b></a>
    <p>{{ p.description }}</p>
    <span class="yr">{{ p.date | date: "%Y-%m-%d" }}{% if who %} · {{ who.name }} {{ who.role }}{% endif %}</span>
  </li>
{%- endfor %}
</ul>

{%- for t in alltags %}
{%- assign a = areas | where: "tag", t | first %}
<h2 id="t-{{ t }}">{{ a.heading | default: t }}</h2>
<ul class="postlist">
{%- for p in site.posts %}{% if p.tags contains t %}<li><a href="{{ p.url }}">{{ p.title }}</a></li>{% endif %}{% endfor %}
</ul>
{%- endfor %}
