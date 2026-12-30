---
layout: default
description: 노무법인 정암 — 부산·김해·양산 사업장의 공인노무사. 2006년 부산에서 설립, 기업 노무자문, 직장 내 괴롭힘 외부조사, 노동위원회 사건, 급여·사회보험 아웃소싱을 수행합니다.
primary_keyword: 부산 노무법인
last_modified_at: '2026-12-30'
---
{%- assign firm = site.data.firm -%}
<section class="hero" data-hero style="--hero-img:url('https://images.unsplash.com/photo-1704544993415-9c6b80c359ed?auto=format&fit=crop&w=2200&q=72')">
  <div class="wrap hero-inner hero-split">
    <div class="hero-copy">
      <p class="hero-kicker">부산 · 김해 · 양산 공인노무사</p>
      <h1>사내 인사노무이슈 <br>노무법인 정암이 함께합니다.</h1>
      <p class="hero-lede">2006년 부산에서 시작해 부산·경남 기업의 자문과 사건을 맡아 왔습니다. <br>담당 공인노무사가 상담부터 결과까지 직접 수행합니다.</p>
      <p class="hero-cta">
        <a class="btn primary" href="/consult/apply/">상담 신청하기</a>
        <a class="btn line" href="{{ firm.tel_href }}"><svg class="ico" aria-hidden="true"><use href="#i-phone"/></svg>{{ firm.tel }}</a>
      </p>
    </div>
    <div class="doors" data-audience>
      <div class="door corp">
        <span class="tag">기업 · 사업주 · 인사담당자</span>
        <h2>회사의 노무 문제</h2>
        <p>정기 노무자문, 근로감독·진정 대응, 노동위원회 사건의 회사 측 대리, 취업규칙·임금체계 정비, 급여·4대보험 아웃소싱을 수행합니다.</p>
        <div class="chips">
          <a href="/services/advisory/">노무자문</a><a href="/services/harassment-investigation/">괴롭힘 외부조사</a><a href="/services/labor-commission/">노동위원회 사건</a><a href="/services/payroll-outsourcing/">급여·4대보험</a>
        </div>
        <div class="door-cta"><a class="btn primary" href="/consult/apply/employer/">기업 상담 신청</a><a class="door-link" href="/consult/">자문료 보기<svg class="ico" aria-hidden="true"><use href="#i-arrow"/></svg></a></div>
      </div>
      <div class="door emp">
        <span class="tag">근로자 · 직장인</span>
        <h2>근로자 개인 사건</h2>
        <p>임금·퇴직금 체불 진정, 부당해고 구제신청, 산재 신청과 불승인 심사청구를 대리하고 직장 내 괴롭힘 대응을 상담합니다.</p>
        <div class="chips">
          <a href="/consult/apply/worker/?w=임금·퇴직금 체불">임금·퇴직금 체불</a><a href="/consult/apply/worker/?w=부당해고·징계">부당해고</a><a href="/consult/apply/worker/?w=산업재해">산재 신청</a><a href="/consult/apply/worker/?w=직장 내 괴롭힘·성희롱">직장 내 괴롭힘</a>
        </div>
        <div class="door-cta"><a class="btn primary" href="/consult/apply/worker/">근로자 상담 신청</a></div>
      </div>
    </div>
  </div>
</section>

<section class="finder-sec" data-finder>
  <div class="wrap">
    <div class="finder">
      <div class="finder-head">
        <h2>어떤 상담이 필요하신지 고민되십니까?</h2>
        <p>두 가지만 고르시면 맞는 안내와 상담 신청서를 바로 보여 드립니다.</p>
      </div>
      <div class="finder-step">
        <span class="step-no">1</span><span class="step-q">상담하시는 분</span>
        <div class="finder-opts" data-finder-who>
          <button type="button" data-who="사업주·인사담당자">기업·사업주·인사담당자</button>
          <button type="button" data-who="근로자">근로자</button>
        </div>
      </div>
      <div class="finder-step" data-finder-topics hidden>
        <span class="step-no">2</span><span class="step-q">고민하시는 문제</span>
        <div class="finder-opts" data-for="사업주·인사담당자">
          <button type="button" data-t="노무자문·인사제도" data-go="/services/advisory/">정기 노무자문</button>
          <button type="button" data-t="직장 내 괴롭힘·성희롱" data-go="/services/harassment-investigation/">괴롭힘 신고·조사</button>
          <button type="button" data-t="해고·징계·노동위원회" data-go="/services/labor-commission/">해고·징계·노동위원회</button>
          <button type="button" data-t="노동청 진정·근로감독" data-go="/services/advisory/">노동청 진정·근로감독</button>
          <button type="button" data-t="근로시간·임금" data-go="/services/working-hours-wages/">근로시간·임금체계</button>
          <button type="button" data-t="급여·4대보험 아웃소싱" data-go="/services/payroll-outsourcing/">급여·4대보험 아웃소싱</button>
          <button type="button" data-t="산업재해·중대재해" data-go="/services/industrial-accident/">산재·중대재해</button>
          <button type="button" data-t="노무자문·인사제도" data-go="/services/work-rules/">취업규칙·인사제도</button>
        </div>
        <div class="finder-opts" data-for="근로자">
          <button type="button" data-t="임금·퇴직금 체불" data-go="/consult/apply/worker/">임금·퇴직금 체불</button>
          <button type="button" data-t="해고·징계·노동위원회" data-go="/consult/apply/worker/">부당해고·징계</button>
          <button type="button" data-t="직장 내 괴롭힘·성희롱" data-go="/consult/apply/worker/">직장 내 괴롭힘</button>
          <button type="button" data-t="산업재해·중대재해" data-go="/consult/apply/worker/">산재 신청·불승인</button>
          <button type="button" data-t="기타" data-go="/consult/apply/worker/">기타</button>
        </div>
      </div>
      <div class="finder-result" data-finder-result hidden>
        <p><b data-finder-summary></b> 상담은 아래에서 바로 신청하실 수 있습니다.</p>
        <div class="finder-actions">
          <a class="btn primary" data-finder-apply href="/consult/apply/">이 내용으로 상담 신청</a>
          <a class="btn line" data-finder-info href="/services/">업무 안내 보기</a>
        </div>
      </div>
    </div>
  </div>
</section>
<script>
(function(){
  var box=document.querySelector('[data-finder]'); if(!box) return;
  var who=null, topics=box.querySelector('[data-finder-topics]'), result=box.querySelector('[data-finder-result]');
  function on(group,btn){Array.prototype.forEach.call(group.querySelectorAll('button'),function(b){b.classList.toggle('on',b===btn)})}
  Array.prototype.forEach.call(box.querySelectorAll('[data-who]'),function(b){b.addEventListener('click',function(){
    who=b.getAttribute('data-who'); on(b.parentNode,b); topics.hidden=false; result.hidden=true;
    Array.prototype.forEach.call(topics.querySelectorAll('[data-for]'),function(g){g.hidden=g.getAttribute('data-for')!==who; on(g,null)});
  })});
  Array.prototype.forEach.call(box.querySelectorAll('[data-t]'),function(b){b.addEventListener('click',function(){
    on(b.parentNode,b);
    var t=b.getAttribute('data-t');
    box.querySelector('[data-finder-summary]').textContent=(who==='근로자'?'근로자':'기업')+' · '+b.textContent;
    box.querySelector('[data-finder-apply]').href='/consult/apply/?k='+encodeURIComponent(who)+'&t='+encodeURIComponent(t)+'#quick-form';
    var info=box.querySelector('[data-finder-info]'); info.href=b.getAttribute('data-go');
    info.textContent=(who==='근로자')?'근로자 상담 안내 보기':'업무 안내 보기';
    result.hidden=false;
  })});
})();
</script>

<section class="intro">
  <div class="wrap">
    <img class="intro-emblem" src="/assets/img/brand/emblem.svg" alt="" width="92" height="104">
    <h2 class="intro-title">노무법인 정암<small>JEONGAM LABOR LAW FIRM</small></h2>
    <p>임금·퇴직금 체불, 해고·징계, 직장 내 괴롭힘, 산업재해 사건부터 <br>취업규칙·임금체계 정비와 급여·4대보험 아웃소싱까지 맡습니다. <br><b>상담한 노무사가 사건을 직접 맡아 마무리합니다.</b></p>
  </div>
</section>

<section class="svc-sec">
  <div class="wrap">
    <div class="svc-grid">
      {%- assign svcs = site.services | sort: "order" %}
      {%- for s in svcs %}
      <a class="svc" data-svc-card href="{{ s.url }}">
        <span class="svc-ico"><svg aria-hidden="true"><use href="#i-{{ s.icon }}"/></svg></span>
        <h3>{{ s.heading }}</h3>
        <ul>{% for t in s.subtopics %}<li>{{ t }}</li>{% endfor %}</ul>
      </a>
      {%- endfor %}
      <a class="svc svc-fee" href="/services/#fees">
        <span class="svc-ico"><svg aria-hidden="true"><use href="#i-fees"/></svg></span>
        <h3>보수 기준 공개</h3>
        <ul><li>월 자문료 19인 이하 10만 원부터</li><li>노동위원회·임금체불·산재 사건</li><li>컨설팅·지원금 업무</li></ul>
      </a>
    </div>
  </div>
</section>

<section class="team-sec" data-team>
  <div class="wrap">
    <div class="sec-head left">
      <h2>구성원</h2>
      <p>공인노무사 3인과 급여·아웃소싱팀 7인이 함께 일합니다. <br>자문 계약을 하시면 담당 노무사가 지정되어 1:1로 회신합니다.</p>
      <a class="more-btn" href="/people/">구성원 더보기<svg class="ico" aria-hidden="true"><use href="#i-arrow"/></svg></a>
    </div>
    <div class="team">
      {%- assign ppl = site.people | sort: "order" %}
      {%- for p in ppl %}
      <a class="member" href="{{ p.url }}">
        <span class="photo"><img src="{{ p.photo }}" alt="{{ p.photo_alt }}" width="300" height="400" loading="lazy"></span>
        <span class="role">{{ p.role }}</span>
        <h3>{{ p.name }}</h3>
        <p class="mq">{{ p.qualification }}</p>
        <ul>{% for s in p.specialties limit:2 %}<li>{{ s }}</li>{% endfor %}</ul>
      </a>
      {%- endfor %}
    </div>
  </div>
</section>

<section class="statband">
  <div class="wrap">
    <p class="stat-head">숫자로 보는 노무법인 정암</p>
    <div class="stats">
      {%- for s in firm.stats %}
      <div class="stat"><div class="num">{{ s.value }}<small>{{ s.unit }}</small></div><div class="lab">{{ s.label }}</div><div class="sub">{{ s.note }}</div></div>
      {%- endfor %}
    </div>
  </div>
</section>

<section class="quick-sec" id="quick-apply">
  <div class="wrap quick-grid">
    <div class="quick-intro">
      <h2>간편 상담 신청</h2>
      <p>첫 상담에 필요한 내용만 적어 주시면 담당 노무사가 연락드립니다.</p>
      <dl class="quick-hours">
        <div><dt>상담 가능 시간</dt><dd>{{ firm.hours }}</dd></div>
        <div><dt>신청서 확인</dt><dd>매일 실시간 확인</dd></div>
      </dl>
      <p class="quick-more">사안을 자세히 적고 싶으시면 <a href="/consult/apply/employer/">사업주 상담 신청서</a> · <a href="/consult/apply/worker/">근로자 상담 신청서</a>를 이용해 주십시오.</p>
    </div>
    {% include quick-form.html %}
  </div>
</section>

<section class="info-sec">
  <div class="wrap info-grid">
    <div class="info-col">
      <div class="info-head"><h2>노무 인사이트</h2><a href="/insights/">전체 보기<svg class="ico" aria-hidden="true"><use href="#i-arrow"/></svg></a></div>
      <ul class="board">
        {%- for p in site.posts limit:5 %}
        <li><a href="{{ p.url }}">{{ p.title }}</a><span>{{ p.date | date: "%Y.%m.%d" }}</span></li>
        {%- endfor %}
      </ul>
    </div>
    <div class="info-col" data-home-blog>
      <div class="info-head"><h2>노동법 이야기(블로그)</h2><a href="/blog/">전체 보기<svg class="ico" aria-hidden="true"><use href="#i-arrow"/></svg></a></div>
      <ul class="board">
        {%- for p in site.data.naver_blog.items limit:5 %}
        <li><a href="{{ p.url }}" target="_blank" rel="noopener">{{ p.title }}</a><span>{{ p.date | date: "%Y.%m.%d" }}</span></li>
        {%- endfor %}
      </ul>
    </div>
  </div>
</section>

<script src="/assets/js/consult-form.js?v={{ site.time | date: '%Y%m%d%H%M' }}" defer></script>

<section class="contact-sec">
  <div class="wrap contact-grid">
    <div class="contact-main">
      <p class="label">상담 안내</p>
      <a class="big-tel" href="{{ firm.tel_href }}">{{ firm.tel }}</a>
      <p>상시근로자 수와 업종, 지금 고민하시는 사항을 알려주시면 <br>담당 노무사가 진단 범위와 자문료를 안내해 드립니다.</p>
      <p class="hero-cta">
        <a class="btn primary" href="/consult/apply/"><svg class="ico" aria-hidden="true"><use href="#i-doc"/></svg>상담 신청서 작성</a>
        <a class="btn line dark" href="{{ firm.kakao_url }}" target="_blank" rel="noopener"><svg class="ico" aria-hidden="true"><use href="#i-chat"/></svg>카카오톡 상담</a>
        <a class="btn line dark" href="/consult/">자문료 보기</a>
      </p>
    </div>
    <dl class="contact-info">
      <div><dt>주소</dt><dd>{{ firm.address }}<br>{{ firm.address_note }}</dd></div>
      <div><dt>팩스</dt><dd>{{ firm.fax }}</dd></div>
      <div><dt>이메일</dt><dd>{{ firm.email }}</dd></div>
      <div><dt>오시는 길</dt><dd><a href="/about/#오시는-길">지도·교통 안내 보기</a></dd></div>
    </dl>
  </div>
</section>
