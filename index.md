---
layout: default
description: 노무법인 정암 — 부산·김해·양산 사업장의 공인노무사. 2006년 부산 동래에 설립, 기업 노무자문, 직장 내 괴롭힘 외부조사, 노동위원회 사건, 급여·사회보험 아웃소싱을 수행합니다.
primary_keyword: 부산 노무법인
---
{%- assign firm = site.data.firm -%}
<section class="hero" data-hero style="--hero-img:url('https://images.unsplash.com/photo-1704544993415-9c6b80c359ed?auto=format&fit=crop&w=2000&q=70')">
  <div class="wrap hero-inner">
    <div class="eyebrow">부산 · 김해 · 양산 공인노무사</div>
    <h1>부산 노무법인 정암</h1>
    <p class="hero-lede">2006년부터 부산·경남 사업장의 노무 문제를 다뤄 왔습니다.<br>상담한 공인노무사가 사건과 자문을 직접 맡아 끝까지 수행합니다.</p>
    <p class="hero-cta">
      <a class="btn kakao" href="{{ firm.kakao_url }}" target="_blank" rel="noopener">카카오톡으로 상담하기</a>
      <a class="btn call" href="{{ firm.tel_href }}">전화 {{ firm.tel }}</a>
    </p>
  </div>
</section>

<div class="wrap">
  <nav class="quick" data-quick aria-label="바로가기">
    <a href="/consult/"><b>상담 신청</b><span>상담 절차와 월 자문료</span></a>
    <a href="/services/#fees"><b>보수 기준</b><span>사건·컨설팅 단가 공개</span></a>
    <a href="/services/"><b>주요업무</b><span>자문·조사·사건·아웃소싱</span></a>
    <a href="/insights/"><b>노무 인사이트</b><span>조문과 판례로 답하는 글</span></a>
  </nav>
</div>

<div class="statband">
  <div class="wrap">
    {%- for s in firm.stats %}
    <div class="stat"><div class="num">{{ s.value }}<small>{{ s.unit }}</small></div><div class="lab">{{ s.label }}</div><div class="sub">{{ s.note }}</div></div>
    {%- endfor %}
  </div>
</div>

<div class="wrap">
<section class="home-sec">
  <div class="sec-head">
    <div class="eyebrow">Services</div>
    <h2 class="sec-title">주요업무</h2>
    <p class="sec-lede">임금·해고·괴롭힘 같은 사건 대응부터 취업규칙·임금체계 정비와 급여 아웃소싱까지, 사업장의 노무를 한곳에서 맡습니다.</p>
  </div>
  <div class="svc-grid">
    {%- assign svcs = site.services | sort: "order" %}
    {%- for s in svcs %}
    <a class="svc" data-svc-card href="{{ s.url }}">
      <span class="no">{% if forloop.index < 10 %}0{% endif %}{{ forloop.index }}</span>
      <h3>{{ s.heading }}</h3>
      <ul>{% for t in s.subtopics %}<li>{{ t }}</li>{% endfor %}</ul>
    </a>
    {%- endfor %}
    <a class="svc alt" href="/services/#fees">
      <span class="no">₩</span>
      <h3>보수 기준</h3>
      <ul><li>월 자문료 19인 이하 10만 원부터</li><li>노동위원회·임금체불·산재 사건 보수</li><li>컨설팅·지원금 업무 보수</li></ul>
    </a>
  </div>
</section>

<section class="home-sec" data-audience>
  <div class="sec-head">
    <div class="eyebrow">For you</div>
    <h2 class="sec-title">누구의 일을 맡습니까</h2>
  </div>
  <div class="aud">
    <div class="aud-card corp">
      <div class="tag">FOR COMPANIES</div>
      <h3>사업주·인사담당자</h3>
      <p>정기 노무자문, 근로감독·진정 대응, 노동위원회 사건의 회사 측 대리, 취업규칙·임금체계 정비, 급여·4대보험 아웃소싱을 수행합니다.</p>
      <a class="go" href="/consult/">기업 상담·자문료 보기 →</a>
    </div>
    <div class="aud-card person">
      <div class="tag">FOR EMPLOYEES</div>
      <h3>근로자 개인</h3>
      <p>임금·퇴직금 체불 진정, 부당해고 구제신청, 산재 신청과 불승인 심사청구를 대리하고 직장 내 괴롭힘 대응을 상담합니다. 이해관계가 충돌하는 사건은 맡지 않을 수 있습니다.</p>
      <a class="go" href="/consult/individual/">개인 상담 안내 보기 →</a>
    </div>
  </div>
</section>

<section class="home-sec" data-team>
  <div class="sec-head">
    <div class="eyebrow">People</div>
    <h2 class="sec-title">공인노무사가 직접 맡습니다</h2>
    <p class="sec-lede">공인노무사 3인과 급여·아웃소싱팀 6인이 함께 일합니다. 자문 계약을 하시면 담당 노무사가 지정되어 1:1로 회신합니다.</p>
  </div>
  <div class="team">
    {%- assign ppl = site.people | sort: "order" %}
    {%- for p in ppl %}
    <a class="member" href="{{ p.url }}">
      <img src="{{ p.photo }}" alt="{{ p.photo_alt }}" width="300" height="400" loading="lazy">
      <div class="mtext">
        <div class="role">{{ p.role }}</div>
        <h3>{{ p.name }}</h3>
        <ul>{% for s in p.specialties limit:2 %}<li>{{ s }}</li>{% endfor %}</ul>
      </div>
    </a>
    {%- endfor %}
    <a class="member team-card" href="/services/payroll-outsourcing/">
      <div class="mtext">
        <div class="role">급여·아웃소싱팀</div>
        <h3>6인</h3>
        <ul><li>급여 산정·임금명세서</li><li>4대보험 신고 대행</li><li>170여 개 사업장 전담</li></ul>
      </div>
    </a>
  </div>
  <p class="more"><a href="/people/">구성원 상세 보기 →</a></p>
</section>

<section class="home-sec">
  <div class="sec-head">
    <div class="eyebrow">Industries &amp; Regions</div>
    <h2 class="sec-title">업종별 자문과 지역별 안내</h2>
  </div>
  <div class="pair">
    <div>
      <h3 class="mini">업종별 자문</h3>
      <ul class="linklist">
        {%- assign inds = site.industries | sort: "order" %}
        {%- for i in inds %}<li><a href="{{ i.url }}">{{ i.heading }}</a><span>{{ i.summary | strip_html | truncate: 46 }}</span></li>{% endfor %}
      </ul>
    </div>
    <div>
      <h3 class="mini">지역별 안내</h3>
      <ul class="linklist">
        <li><a href="/region/busan/">부산 노무사</a><span>부산 16개 구·군의 노동청·노동위원회 관할</span></li>
        <li><a href="/region/gimhae/">김해 노무사</a><span>양산지청·경남지방노동위원회 관할 사업장</span></li>
        <li><a href="/region/yangsan/">양산 노무사</a><span>양산지청·경남지방노동위원회 관할 사업장</span></li>
        <li><a href="/dongnae-labor-attorney.html">부산 동래 노무사</a><span>동래·연제·금정 사업장 안내</span></li>
      </ul>
    </div>
  </div>
</section>

{%- assign recent = site.posts | slice: 0, 3 %}
{%- if recent.size > 0 %}
<section class="home-sec">
  <div class="sec-head">
    <div class="eyebrow">Insights</div>
    <h2 class="sec-title">최근 노무 인사이트</h2>
    <p class="sec-lede">사업주가 자주 묻는 질문에 근거 조문과 함께 답합니다.</p>
  </div>
  <div class="posts">
    {%- for p in recent %}
    <a class="post" href="{{ p.url }}"><span class="yr">{{ p.date | date: "%Y-%m-%d" }}</span><b>{{ p.title }}</b></a>
    {%- endfor %}
  </div>
  <p class="more"><a href="/insights/">인사이트 전체 보기 →</a></p>
</section>
{%- endif %}

<section class="home-sec banners">
  <a class="banner b1" href="/services/#fees">
    <div><b>자문료와 사건 보수를 미리 확인하십시오</b><span>월 자문료, 노동위원회·임금체불·산재 사건, 컨설팅 단가를 공개합니다.</span></div>
    <em>보수 기준 보기 →</em>
  </a>
  <a class="banner b2" href="{{ firm.kakao_url }}" target="_blank" rel="noopener">
    <div><b>상시근로자 수와 업종만 알려주십시오</b><span>담당 노무사가 진단 범위와 자문료를 안내해 드립니다.</span></div>
    <em>카카오톡 상담 →</em>
  </a>
</section>
</div>
