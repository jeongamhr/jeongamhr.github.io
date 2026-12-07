---
layout: default
title: 부산 노무법인
description: 부산 동래 노무법인 정암 — 2006년 설립, 부산·경남 기업의 노무자문, 직장 내 괴롭힘 외부조사, 노동위원회 사건, 급여·사회보험 아웃소싱을 수행합니다.
primary_keyword: 부산 노무법인
---
{%- assign firm = site.data.firm -%}
<div class="wrap">
  <header class="phead">
    <div class="eyebrow">부산 동래 · 2006년 설립</div>
    <h1>부산 노무법인 정암<br><span class="sub-h">부산·경남 기업의 노무 문제를 20년간 다뤄 왔습니다</span></h1>
    <p class="lede">노무법인 정암은 사업주와 인사담당자를 대리하여 노동관계법령 자문, 직장 내 괴롭힘 외부조사, 노동위원회 사건, 급여·사회보험 아웃소싱을 수행합니다.</p>
    <p class="hero-cta">
      <a class="btn kakao" href="{{ firm.kakao_url }}" target="_blank" rel="noopener">카카오톡으로 상담하기</a>
      <a class="btn call" href="{{ firm.tel_href }}">전화 {{ firm.tel }}</a>
      <a class="btn ghost" href="/consult/">자문료 보기</a>
    </p>
  </header>
</div>

<div class="wrap">
  <div class="metrics">
    {%- for s in firm.stats %}
    <div><div class="num">{{ s.value }}<small>{{ s.unit }}</small></div><div class="lab">{{ s.label }}</div><div class="sub">{{ s.note }}</div></div>
    {%- endfor %}
  </div>
</div>

<div class="wrap">
<section>
  <h2 class="sec-title">고객군과 전문분야</h2>
  <p class="sec-lede">두 고객군을 중심으로 세 가지 전문분야를 깊게 다룹니다.</p>
  <div class="tablewrap">
    <table>
      <thead><tr><th scope="col">고객군</th><th scope="col">근로시간·임금체계 설계</th><th scope="col">취업규칙·인사제도 구축</th><th scope="col">직장 내 괴롭힘 외부조사</th></tr></thead>
      <tbody>
        <tr><th scope="row"><a href="/industries/hospital/">병원·요양시설</a></th><td>교대제·야간근무 임금 설계, 단체교섭 지원</td><td>직종별 인사규정, 계속고용 제도</td><td>의료기관 조직 특성을 고려한 조사</td></tr>
        <tr><th scope="row"><a href="/industries/startup-sme/">스타트업·중소기업</a></th><td>유연근무제 도입, 포괄임금 정비</td><td>상시근로자 수 구간별 의무 반영</td><td>소규모 사업장 조사·조치 설계</td></tr>
      </tbody>
    </table>
  </div>
</section>

<section>
  <h2 class="sec-title">업무분야</h2>
  <div class="cards">
    {%- assign svcs = site.services | sort: "order" %}
    {%- for s in svcs %}
    <a class="card link" href="{{ s.url }}"><h3>{{ s.title }}</h3><p>{{ s.summary | strip_html | truncate: 90 }}</p></a>
    {%- endfor %}
  </div>
  <p class="more"><a href="/services/">업무분야 전체 보기 →</a></p>
</section>

{%- assign recent = site.posts | slice: 0, 3 %}
{%- if recent.size > 0 %}
<section>
  <h2 class="sec-title">최근 인사이트</h2>
  <p class="sec-lede">사업주가 자주 묻는 질문에 근거 조문과 함께 답합니다.</p>
  <ul class="postlist">
    {%- for p in recent %}
    <li><a href="{{ p.url }}">{{ p.title }}</a> <span class="yr">{{ p.date | date: "%Y-%m-%d" }}</span></li>
    {%- endfor %}
  </ul>
  <p class="more"><a href="/insights/">인사이트 전체 보기 →</a></p>
</section>
{%- endif %}

<section>
  <h2 class="sec-title">상담은 사업장 진단부터 시작합니다</h2>
  <div class="steps">
    <div class="step"><div class="n">STEP 1</div><b>현황 진단</b><p>상시근로자 수, 근로계약서, 취업규칙, 임금 구성, 근로시간 기록을 확인합니다.</p></div>
    <div class="step"><div class="n">STEP 2</div><b>우선순위 확정</b><p>법 위반 소지와 분쟁 위험도를 기준으로 정비 순서를 정합니다.</p></div>
    <div class="step"><div class="n">STEP 3</div><b>정비 및 자문</b><p>규정을 정비한 뒤 월 단위 자문으로 전환하고 개정 법령을 반영합니다.</p></div>
  </div>
  <div class="cta">
    <h3>카카오톡이나 전화로 문의해 주십시오</h3>
    <p>상시근로자 수와 업종, 지금 고민하시는 사항을 알려주시면 담당 노무사가 진단 범위와 자문료를 안내해 드립니다.</p>
    <p class="hero-cta">
      <a class="btn kakao" href="{{ firm.kakao_url }}" target="_blank" rel="noopener">카카오톡 상담</a>
      <a class="btn call" href="{{ firm.tel_href }}">{{ firm.tel }}</a>
    </p>
  </div>
</section>
</div>
