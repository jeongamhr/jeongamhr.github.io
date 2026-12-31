/**
 * 노무법인 정암 홈페이지 상담 신청서 수신기 (Google Apps Script 웹 앱)
 *
 * 설치
 *  1. 법인 구글 계정으로 접수용 구글 스프레드시트를 만들고 그 ID를 SHEET_ID에 넣는다.
 *  2. script.google.com에서 새 프로젝트를 만들어 이 파일 내용을 Code.gs에 붙여 넣고 저장한다.
 *  3. [배포 → 새 배포 → 유형: 웹 앱]
 *       실행 사용자: 나(법인 계정) / 액세스 권한: 모든 사용자
 *  4. 권한 승인 후 나오는 웹 앱 URL(https://script.google.com/macros/s/…/exec)을
 *     _data/firm.yml 의 form_endpoint 에 넣는다.
 *
 * 하는 일
 *  - 스팸 방지 칸(website)이 채워졌거나 작성 시간이 3초 미만이면 버린다.
 *  - 시트(근로자·사업주 탭)에 한 줄 기록하고, 법인 메일로 신청 내용을 보낸다.
 *  - 신청인의 이메일이 있으면 회신 주소(Reply-To)로 지정한다. 신청인에게 자동 메일은 보내지 않는다.
 */

var TO = "ja6058178812@gmail.com,bk5585522@gmail.com";
var MAX_LEN = 1500;
// 접수 기록 시트(법인 계정 ja6058178812 소유 「홈페이지 상담 신청서 접수」)
var SHEET_ID = "1N-zGYkr4LBdqumCY99FMLyPBInt63Yi0Ny_2r_G70kE";

var LABELS = {
  quick: [
    ["kind", "신청하시는 분"], ["name", "성명"], ["phone", "연락처"], ["company", "회사명"],
    ["region", "사업장 지역"], ["topic", "상담 분야"], ["message", "상담 내용"], ["source", "유입 경로"]
  ],
  worker: [
    ["name", "성명"], ["phone", "휴대전화"], ["email", "이메일"], ["reply", "회신 방법"],
    ["contact_time", "연락 가능한 시간"], ["region", "근무지 지역"], ["industry", "회사 업종"],
    ["size", "회사 직원 수"], ["status", "재직 상태"], ["retire_date", "퇴직일"],
    ["topics", "상담 분야"], ["notice_date", "해고·징계 통보일"], ["procedure", "진행 중인 절차"],
    ["message", "상담 내용"], ["source", "유입 경로"]
  ],
  employer: [
    ["company", "회사명"], ["name", "담당자 성명"], ["title", "직책"], ["phone", "연락처"],
    ["email", "이메일"], ["reply", "회신 방법"], ["location", "사업장 소재지"], ["industry", "업종"],
    ["size", "근로자 수"], ["union", "노동조합"], ["topics", "상담 분야"], ["method", "희망 상담 방식"],
    ["deadline", "처리 기한"], ["message", "상담 내용"], ["source", "유입 경로"]
  ]
};
var TITLES = { quick: "간편", worker: "근로자", employer: "사업주" };
var REQUIRED = {
  quick: ["kind", "name", "phone", "region", "topic", "message"],
  worker: ["name", "phone", "reply", "region", "status", "topics", "message"],
  employer: ["company", "name", "phone", "email", "reply", "location", "industry", "size", "topics", "message"]
};

function doPost(e) {
  var p = e.parameter || {};
  var ps = e.parameters || {};
  if (p.form_type === "briefing") return briefingPost_(p);
  var kind = LABELS[p.form_type] ? p.form_type : "";
  if (!kind) return reply_("invalid");

  // 스팸 방지
  if (p.website) return reply_("ok");
  var started = Number(p.started_at || 0);
  if (started && Date.now() - started < 3000) return reply_("ok");

  if (p.consent_collect !== "동의" || p.consent_transfer !== "동의") return reply_("invalid");

  var v = {};
  LABELS[kind].forEach(function (pair) {
    var key = pair[0];
    var val = key === "topics" ? (ps.topics || []).join(", ") : (p[key] || "");
    v[key] = String(val).slice(0, key === "message" ? MAX_LEN : 200).trim();
  });
  for (var i = 0; i < REQUIRED[kind].length; i++) {
    if (!v[REQUIRED[kind][i]]) return reply_("invalid");
  }

  var now = new Date();
  var stamp = Utilities.formatDate(now, "Asia/Seoul", "yyyy-MM-dd HH:mm");
  var title = TITLES[kind];

  // 1) 시트 기록 — 메일이 실패해도 접수 기록은 남긴다
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var ss = SpreadsheetApp.openById(SHEET_ID);
    var sh = ss.getSheetByName(title) || ss.insertSheet(title);
    // 기존 시트(유입 경로 칸이 없던 때)와 열이 어긋나지 않도록 유입 경로는 맨 뒤 열에 둔다
    var cols = LABELS[kind].filter(function (x) { return x[0] !== "source"; });
    var header = ["접수 일시"].concat(cols.map(function (x) { return x[1]; }))
      .concat(["수집·이용 동의", "국외 이전 동의", "신청 페이지", "유입 경로"]);
    if (sh.getLastRow() === 0) {
      sh.appendRow(header);
      sh.setFrozenRows(1);
    } else if (sh.getRange(1, header.length).getValue() !== "유입 경로") {
      sh.getRange(1, 1, 1, header.length).setValues([header]);
    }
    sh.appendRow([stamp].concat(cols.map(function (x) { return safeCell_(v[x[0]]); }))
      .concat(["동의", "동의", p.page || "", safeCell_(v.source)]));
  } finally {
    lock.releaseLock();
  }

  // 2) 법인 메일 발송
  var who = kind === "employer" ? v.company + " " + v.name : (v.company ? v.company + " " + v.name : v.name);
  if (kind === "quick") who = "(" + v.kind + ") " + who;
  var subject = "[홈페이지 상담 신청·" + title + "] " + who + " — " + (v.topics || v.topic);
  var rows = LABELS[kind].map(function (x) {
    var val = esc_(v[x[0]] || "-").replace(/\n/g, "<br>");
    return "<tr><th style=\"text-align:left;vertical-align:top;background:#f2f4f7;padding:8px 12px;border:1px solid #dde3e2;white-space:nowrap\">" +
      x[1] + "</th><td style=\"padding:8px 12px;border:1px solid #dde3e2\">" + val + "</td></tr>";
  }).join("");
  var html = "<div style=\"font-family:'Malgun Gothic',sans-serif;font-size:14px;line-height:1.7\">" +
    "<p><b>홈페이지 " + title + " 상담 신청서</b>가 접수되었습니다. (" + stamp + ")</p>" +
    "<table style=\"border-collapse:collapse;max-width:720px\">" + rows + "</table>" +
    "<p style=\"color:#7c878c;font-size:12px\">개인정보 수집·이용 및 국외 이전 동의 완료. 보유 기간: 상담 종료 후 1년.</p></div>";
  var plain = LABELS[kind].map(function (x) { return x[1] + ": " + (v[x[0]] || "-"); }).join("\n");
  var opt = { htmlBody: html, name: "노무법인 정암 홈페이지" };
  if (v.email && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.email)) opt.replyTo = v.email;
  MailApp.sendEmail(TO, subject, plain, opt);

  return reply_("ok");
}

function doGet(e) {
  var p = (e && e.parameter) || {};
  if (p.counter) return counter_(p.hit === "1");
  if (p.briefing) return briefingGet_();
  return ContentService.createTextOutput("노무법인 정암 상담 신청서 수신기");
}

// 홈페이지 방문자 수: 스크립트 속성에 날짜·오늘·누적 값만 저장한다(방문자 정보는 저장하지 않음)
function counter_(hit) {
  var props = PropertiesService.getScriptProperties();
  var day = Utilities.formatDate(new Date(), "Asia/Seoul", "yyyy-MM-dd");
  var lock = LockService.getScriptLock();
  var today = 0, total = 0;
  if (lock.tryLock(5000)) {
    try {
      var v = props.getProperties();
      today = v.visit_day === day ? Number(v.visit_today || 0) : 0;
      total = Number(v.visit_total || 0);
      if (hit) {
        today += 1; total += 1;
        props.setProperties({ visit_day: day, visit_today: String(today), visit_total: String(total) });
      }
    } finally {
      lock.releaseLock();
    }
  } else {
    var w = props.getProperties();
    today = w.visit_day === day ? Number(w.visit_today || 0) : 0;
    total = Number(w.visit_total || 0);
  }
  return ContentService.createTextOutput(JSON.stringify({ today: today, total: total }))
    .setMimeType(ContentService.MimeType.JSON);
}

function reply_(status) {
  return ContentService.createTextOutput(JSON.stringify({ status: status }))
    .setMimeType(ContentService.MimeType.JSON);
}

function esc_(s) {
  return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
}

// 시트에서 수식으로 실행되지 않도록 = + - @ 로 시작하는 값 앞에 ' 를 붙인다
function safeCell_(s) {
  s = String(s || "");
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}

// ── 노동 뉴스 브리핑 ──────────────────────────────────────────────
// 사무실 PC의 노동브리핑 봇이 월·수·금 카카오톡 발송 내용 중 중요 사안을 보내면
// 「뉴스브리핑」 탭에 쌓고, 홈페이지(노무 인사이트 [금주 노동 뉴스])는 briefing=1 로 최근 목록을 가져간다.
// 보내는 쪽 확인용 토큰은 [프로젝트 설정 → 스크립트 속성] BRIEFING_TOKEN 에 둔다(코드에 적지 않음).
var BRIEFING_SHEET = "뉴스브리핑";
var BRIEFING_COLS = ["등록 일시", "기사 날짜", "제목", "출처", "주소", "요약", "사업주 체크 포인트"];

function briefingPost_(p) {
  var token = PropertiesService.getScriptProperties().getProperty("BRIEFING_TOKEN");
  if (!token || p.token !== token) return reply_("forbidden");
  var items;
  try { items = JSON.parse(p.items || "[]"); } catch (err) { return reply_("invalid"); }
  if (!Array.isArray(items) || !items.length) return reply_("invalid");

  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  var added = 0;
  try {
    var ss = SpreadsheetApp.openById(SHEET_ID);
    var sh = ss.getSheetByName(BRIEFING_SHEET) || ss.insertSheet(BRIEFING_SHEET);
    if (sh.getLastRow() === 0) { sh.appendRow(BRIEFING_COLS); sh.setFrozenRows(1); }
    var seen = {};
    if (sh.getLastRow() > 1) {
      sh.getRange(2, 5, sh.getLastRow() - 1, 1).getValues().forEach(function (r) { seen[r[0]] = true; });
    }
    var stamp = Utilities.formatDate(new Date(), "Asia/Seoul", "yyyy-MM-dd HH:mm");
    items.slice(0, 20).forEach(function (it) {
      var url = String(it.url || "").trim();
      var title = String(it.title || "").trim().slice(0, 200);
      if (!/^https?:\/\//.test(url) || !title || seen[url]) return;
      sh.appendRow([stamp, String(it.date || "").slice(0, 10), safeCell_(title), safeCell_(String(it.source || "").slice(0, 50)),
        url, safeCell_(String(it.summary || "").slice(0, 400)), safeCell_(String(it.point || "").slice(0, 300))]);
      seen[url] = true; added++;
    });
  } finally {
    lock.releaseLock();
  }
  return ContentService.createTextOutput(JSON.stringify({ status: "ok", added: added }))
    .setMimeType(ContentService.MimeType.JSON);
}

function briefingGet_() {
  var out = [];
  var sh = SpreadsheetApp.openById(SHEET_ID).getSheetByName(BRIEFING_SHEET);
  if (sh && sh.getLastRow() > 1) {
    var n = Math.min(sh.getLastRow() - 1, 300);
    var rows = sh.getRange(sh.getLastRow() - n + 1, 1, n, BRIEFING_COLS.length).getDisplayValues();
    rows.reverse().forEach(function (r) {
      out.push({ posted: r[0], date: r[1] || r[0].slice(0, 10), title: r[2].replace(/^'/, ""), source: r[3].replace(/^'/, ""),
        url: r[4], summary: r[5].replace(/^'/, ""), point: r[6].replace(/^'/, "") });
    });
  }
  return ContentService.createTextOutput(JSON.stringify({ items: out }))
    .setMimeType(ContentService.MimeType.JSON);
}
