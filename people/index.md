---
title: 구성원 — 공인노무사 3인과 급여·아웃소싱팀
heading: 구성원
eyebrow: People
description: 노무법인 정암 구성원. 이현욱 대표 공인노무사, 김동유 부대표 공인노무사, 박소영 공인노무사와 급여·아웃소싱팀 6인.
lede: 공인노무사 3인과 급여·아웃소싱 전담 인력 6인이 함께 일합니다. 자문 계약을 하시면 담당 노무사가 지정되어 1:1로 회신합니다.
permalink: /people/
redirect_from:
  - /people.html
---
<div class="people">
{%- assign ppl = site.people | sort: "order" %}
{%- for p in ppl %}
  <div class="person">
    {%- if p.photo %}<img class="thumb" src="{{ p.photo }}" alt="{{ p.photo_alt }}" width="120" height="160" loading="lazy">{% else %}<span class="badge{% if forloop.index > 1 %} alt{% endif %}">{{ p.role }}</span>{% endif %}
    <div>
      <h3><a href="{{ p.url }}">{{ p.name }}</a> <small>{{ p.role }}</small></h3>
      <p>{{ p.intro }}</p>
    </div>
  </div>
{%- endfor %}
</div>

## 급여·아웃소싱팀

팀장 1인·과장 1인·대리 4인, 총 6인으로 구성되어 있습니다. 170여 개 사업장의 급여 산정과 4대보험 사무를 전담합니다.

- **급여 산정**: 임금대장·임금명세서 작성, 연장가산수당·퇴직금·연차수당 등 각종 수당 반영
- **4대보험 사무 대행**: 취득·상실 신고, 보수총액 신고, 건설업 개산·확정보험료 신고
- **일용직 관리**: 근로내용 확인 신고
- **정밀 진단**: 4대보험 추징 위험 사전 점검

자세한 내용은 [급여·사회보험 아웃소싱](/services/payroll-outsourcing/)을 참고해 주십시오.
