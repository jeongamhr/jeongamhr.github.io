---
title: 법인소개 — 부산 동래 노무법인 정암 설립·실적·오시는 길
heading: 법인소개
eyebrow: About
description: 노무법인 정암은 2006년 부산에서 설립되어 부산·경남 기업의 노무자문과 공공기관 위탁 컨설팅을 수행해 왔습니다. 연혁, 주요 수행 실적, 오시는 길.
lede: 2006년 부산에서 설립되어 부산·경남 기업의 노무 문제를 다뤄 왔습니다. 사건이 생긴 뒤의 대응보다 생기기 전의 정비를 중시합니다.
permalink: /about/
last_modified_at: '2026-12-30'
---
{%- assign firm = site.data.firm -%}

## 법인 설립일

- **2006년 9월** 노무법인 정암 설립(부산 동구)
- **2021년 8월** 부경노무법인 부산지사 흡수합병
- **2021년 9월** 부산시 동래구 수안동 이전

## 주요 수행 실적

노무법인 정암은 기업 전문 노무법인으로 민간 기업 자문 및 컨설팅, 공공기관 위탁 컨설팅 업무를 주로 수행하여 왔습니다.

<ul class="bullets">
{%- for t in site.data.track %}
  <li><b>{{ t.title }}</b>{% if t.detail != "" %} {{ t.detail }}{% endif %} <span class="yr">({{ t.years }})</span></li>
{%- endfor %}
</ul>

## 오시는 길

<dl class="cta-rows">
  <div><dt>주소</dt><dd>{{ firm.address }}</dd></div>
  <div><dt>교통</dt><dd>부산 도시철도 4호선 {{ firm.address_note }}</dd></div>
  <div><dt>전화</dt><dd><a href="{{ firm.tel_href }}">{{ firm.tel }}</a></dd></div>
  <div><dt>팩스</dt><dd>{{ firm.fax }}</dd></div>
  <div><dt>이메일</dt><dd><a href="mailto:{{ firm.email }}">{{ firm.email }}</a></dd></div>
</dl>

<p class="more"><a href="https://map.naver.com/p/search/%EB%85%B8%EB%AC%B4%EB%B2%95%EC%9D%B8%20%EC%A0%95%EC%95%94" target="_blank" rel="noopener">네이버 지도에서 보기 →</a></p>
