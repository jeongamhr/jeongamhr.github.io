/* 상담 신청서 전송
 * - 필수 항목·상담 분야(1개 이상) 검사
 * - 구글 Apps Script 웹 앱으로 전송(no-cors). 응답 본문은 읽을 수 없으므로 전송 완료를 접수로 본다.
 * - 전송 주소가 비어 있으면 전화·카카오톡을 안내한다.
 */
(function () {
  "use strict";
  var forms = document.querySelectorAll("form[data-consult-form]");
  if (!forms.length) return;

  function status(form, kind, html) {
    var box = form.querySelector("[data-form-status]");
    box.className = "f-status " + kind;
    box.innerHTML = html;
    box.hidden = false;
    box.scrollIntoView({ behavior: "smooth", block: "center" });
  }

  var FALLBACK = '전화(<a href="tel:0515585522">051-558-5522</a>)나 ' +
    '<a href="https://pf.kakao.com/_EDKxoG" target="_blank" rel="noopener">카카오톡</a>으로 연락해 주십시오.';

  Array.prototype.forEach.call(forms, function (form) {
    var started = form.querySelector('input[name="started_at"]');
    if (started) started.value = String(Date.now());

    // 글자 수 표시
    Array.prototype.forEach.call(form.querySelectorAll("[data-count-for]"), function (c) {
      var ta = document.getElementById(c.getAttribute("data-count-for"));
      if (!ta) return;
      var update = function () {
        c.textContent = ta.value.length.toLocaleString("ko-KR") + " / 1,500자";
      };
      ta.addEventListener("input", update);
      update();
    });

    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      Array.prototype.forEach.call(form.querySelectorAll(".f-invalid"), function (el) {
        el.classList.remove("f-invalid");
      });

      var first = null;
      Array.prototype.forEach.call(form.querySelectorAll("[required]"), function (el) {
        if (!el.checkValidity()) {
          var row = el.closest(".f-row, .chk") || el;
          row.classList.add("f-invalid");
          if (!first) first = el;
        }
      });
      Array.prototype.forEach.call(form.querySelectorAll("[data-required-group]"), function (g) {
        var name = g.getAttribute("data-required-group");
        if (!form.querySelector('input[name="' + name + '"]:checked')) {
          g.classList.add("f-invalid");
          if (!first) first = g.querySelector("input");
        }
      });
      if (first) {
        status(form, "err", "표시된 항목을 확인해 주십시오. 별표(*) 항목과 개인정보 동의는 꼭 필요합니다.");
        first.focus();
        return;
      }

      var action = form.getAttribute("action");
      if (!action) {
        status(form, "err", "온라인 신청 접수를 준비하고 있습니다. " + FALLBACK);
        return;
      }

      var btn = form.querySelector('button[type="submit"]');
      btn.disabled = true;
      btn.textContent = "보내는 중입니다…";

      fetch(action, {
        method: "POST",
        mode: "no-cors",
        body: new URLSearchParams(new FormData(form))
      }).then(function () {
        form.reset();
        if (started) started.value = String(Date.now());
        status(form, "ok", "<b>상담 신청서가 접수되었습니다.</b> 담당 노무사가 확인한 뒤 선택하신 방법으로 연락드리겠습니다. 급한 사안은 " + FALLBACK);
        if (window.gtag) window.gtag("event", "consult_form_submit", { form_type: form.form_type.value });
      }).catch(function () {
        status(form, "err", "전송하지 못했습니다. 인터넷 연결을 확인하신 뒤 다시 제출하시거나 " + FALLBACK);
      }).then(function () {
        btn.disabled = false;
        btn.textContent = "상담 신청서 제출하기";
      });
    });
  });
})();
