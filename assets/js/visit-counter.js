/* 하단 방문자 수(Today / Total)
 * - 같은 브라우저는 하루(한국 시간 기준)에 한 번만 셉니다. 브라우저에는 마지막 방문 날짜만 저장합니다.
 * - 집계는 법인 구글 Apps Script(form_endpoint)의 counter 기능이 맡습니다. 실패하면 표시하지 않습니다.
 */
(function () {
  "use strict";
  var box = document.querySelector("[data-visit-counter]");
  if (!box || !window.fetch) return;
  var endpoint = box.getAttribute("data-endpoint");
  if (!endpoint) return;

  var KEY = "jeongam_visit_day";
  var today = new Date(Date.now() + 9 * 3600 * 1000).toISOString().slice(0, 10);
  var hit = 1;
  try {
    if (localStorage.getItem(KEY) === today) hit = 0;
    else localStorage.setItem(KEY, today);
  } catch (e) { /* 저장 불가 브라우저는 매번 셀 수 있음 */ }

  fetch(endpoint + "?counter=1&hit=" + hit, { method: "GET" })
    .then(function (r) { return r.json(); })
    .then(function (d) {
      if (typeof d.today !== "number" || typeof d.total !== "number") return;
      box.querySelector("[data-today]").textContent = d.today.toLocaleString("ko-KR");
      box.querySelector("[data-total]").textContent = d.total.toLocaleString("ko-KR");
      box.hidden = false;
    })
    .catch(function () {});
})();
