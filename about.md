---
title: 법인소개 — 부산 동래 노무법인 정암 연혁과 실적
heading: 법인소개
eyebrow: About
description: 노무법인 정암은 2006년 부산 동래에서 설립되어 부산·경남 기업의 노무자문과 공공기관 위탁 컨설팅을 수행해 왔습니다. 연혁, 주요 수행 실적, 오시는 길.
lede: 2006년 부산 동래에서 설립되어 부산·경남 기업의 노무 문제를 다뤄 왔습니다. 사건이 생긴 뒤의 대응보다 생기기 전의 정비를 중시합니다.
permalink: /about/
---
{%- assign firm = site.data.firm -%}

## 연혁

- **2006년 9월** 노무법인 정암 설립(부산 동래)
- **2008년~** 중소기업청 비즈니스지원단 현장클리닉 인사·노무 분야 컨설팅 수행
- **현재** 공인노무사 3인과 급여·아웃소싱 전담 인력 7인이 자문·사건·아웃소싱을 함께 수행

## 주요 수행 실적

공공기관 위탁 컨설팅과 민간 기업 자문을 병행해 왔습니다. 기업명은 비밀유지 의무에 따라 표기하지 않습니다.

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
</dl>

<p class="more"><a href="https://map.naver.com/p/search/%EB%85%B8%EB%AC%B4%EB%B2%95%EC%9D%B8%20%EC%A0%95%EC%95%94" target="_blank" rel="noopener">네이버 지도에서 보기 →</a></p>
