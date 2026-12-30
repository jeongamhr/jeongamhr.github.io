---
title: 구성원 — 공인노무사 3인과 급여·아웃소싱팀
heading: 구성원
eyebrow: People
description: 노무법인 정암 구성원. 이현욱 대표 공인노무사, 김동유 부대표 공인노무사, 박소영 공인노무사와 급여·아웃소싱팀 7인.
lede: 공인노무사 3인과 급여·아웃소싱 전담 인력 7인이 함께 일합니다. 자문 계약을 하시면 담당 노무사가 지정되어 1:1로 회신합니다.
permalink: /people/
redirect_from:
  - /people.html
last_modified_at: '2026-12-30'
---
<div class="people">
{%- assign ppl = site.people | sort: "order" %}
{%- for p in ppl %}
  <div class="person">
    {%- if p.photo %}<img class="thumb" src="{{ p.photo }}" alt="{{ p.photo_alt }}" width="120" height="160" loading="lazy">{% else %}<span class="badge{% if forloop.index > 1 %} alt{% endif %}">{{ p.role }}</span>{% endif %}
    <div>
      <h3><a href="{{ p.url }}">{{ p.name }}</a> <small>{{ p.role }}</small></h3>
      <p>{{ p.intro }}</p>
      <dl class="pmeta">
        {%- if p.qualification %}<div><dt>자격</dt><dd>{{ p.qualification }}</dd></div>{% endif %}
        {%- if p.education %}<div><dt>학력</dt><dd>{% for e in p.education %}{{ e.text }} ({{ e.year }}){% unless forloop.last %}<br>{% endunless %}{% endfor %}</dd></div>{% endif %}
        {%- assign cur = p.appointments | where_exp: "a", "a contains '現'" %}
        {%- if cur.size > 0 %}<div><dt>현재 위촉</dt><dd>{% for a in cur limit:4 %}{{ a | remove_first: '現 ' }}{% unless forloop.last %}<br>{% endunless %}{% endfor %}{% if cur.size > 4 %}<br>외 {{ cur.size | minus: 4 }}건{% endif %}</dd></div>{% endif %}
      </dl>
      <p class="more"><a href="{{ p.url }}">전체 프로필 보기</a></p>
    </div>
  </div>
{%- endfor %}
</div>

## 급여·아웃소싱팀

총 7인으로 구성되어 있습니다. 170여 개 사업장의 급여 산정과 4대보험 사무를 전담합니다.

- **급여 산정**: 임금대장·임금명세서 작성, 연장가산수당·퇴직금·연차수당 등 각종 수당 반영
- **4대보험 사무 대행**: 취득·상실 신고, 보수총액 신고, 건설업 개산·확정보험료 신고
- **일용직 관리**: 근로내용 확인 신고
- **정밀 진단**: 4대보험 추징 위험 사전 점검

자세한 내용은 [급여·사회보험 아웃소싱](/services/payroll-outsourcing/)을 참고해 주십시오.
