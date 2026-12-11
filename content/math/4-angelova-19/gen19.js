// Генератори за 4. клас „Окръжност. Чертане на окръжност“ (уроци 19–20, Ангелова и др.)
// Работи в браузъра (window.MG19) и в node (module.exports) за тестове.
(function (root) {
  "use strict";
  function ri(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function parse(s) {
    s = String(s || "").replace(/[\s  .]/g, "").replace(/мм|mm/gi, "");
    return /^\d+$/.test(s) ? parseInt(s, 10) : NaN;
  }
  function r1(x) { return Math.round(x * 10) / 10; }

  // дължина в мм → текст. style: "mm" → „35 мм“, "cm" → „3 см 5 мм“ (или „3 см“)
  function len(mm, style) {
    if (style === "mm") return mm + " мм";
    var c = Math.floor(mm / 10), m = mm % 10;
    if (!c) return m + " мм";
    return m ? c + " см " + m + " мм" : c + " см";
  }
  // радиус за задача: ниво 1 — „35 мм“ или цели см; ниво 2 — „3 см 5 мм“ или мм
  function radius(lv, lo, hi) {
    var mm = ri(lo, hi);
    if (lv === 1) { if (Math.random() < 0.5) { mm = Math.max(10, Math.round(mm / 10) * 10); return { mm: mm, text: len(mm, "cm") }; } return { mm: mm, text: len(mm, "mm") }; }
    if (mm % 10 === 0) mm += ri(1, 9);
    return { mm: mm, text: len(mm, Math.random() < 0.75 ? "cm" : "mm") };
  }

  // ---------- SVG помощници ----------
  var INK = "#17233B", BLUE = "#2563C9", RED = "#E8743B", MUT = "#6B7385";
  function svg(w, h, body) { return '<svg viewBox="0 0 ' + w + ' ' + h + '" width="100%" style="max-width:' + w + 'px;display:block;margin:0 auto" xmlns="http://www.w3.org/2000/svg" font-family="Nunito,Arial,sans-serif">' + body + "</svg>"; }
  function circ(x, y, r, fill, stroke, sw) { return '<circle cx="' + r1(x) + '" cy="' + r1(y) + '" r="' + r1(r) + '" fill="' + (fill || "none") + '" stroke="' + (stroke || INK) + '" stroke-width="' + (sw || 2.5) + '"/>'; }
  function dot(x, y, c) { return '<circle cx="' + r1(x) + '" cy="' + r1(y) + '" r="4" fill="' + (c || INK) + '"/>'; }
  function line(x1, y1, x2, y2, c, sw, dash) { return '<line x1="' + r1(x1) + '" y1="' + r1(y1) + '" x2="' + r1(x2) + '" y2="' + r1(y2) + '" stroke="' + (c || INK) + '" stroke-width="' + (sw || 2.5) + '"' + (dash ? ' stroke-dasharray="6 5"' : "") + "/>"; }
  function txt(x, y, s, c, sz) { return '<text x="' + r1(x) + '" y="' + r1(y) + '" font-size="' + (sz || 18) + '" font-weight="800" fill="' + (c || INK) + '" text-anchor="middle" dominant-baseline="middle">' + s + "</text>"; }

  // ---------- 1. Понятия ----------
  // Първият вариант е верният (разбъркват се при показване).
  function figOutline() { return svg(140, 120, circ(70, 60, 48)); }
  function figDisk() { return svg(140, 120, circ(70, 60, 48, "#E8743B", "#E8743B")); }
  function figRadii(rTxt) {
    var b = circ(110, 95, 75) + dot(110, 95) + txt(98, 104, "O", INK, 16);
    var ang = [-50, 200, 95], L = ["A", "B", "C"];
    ang.forEach(function (a, i) { var x = 110 + 75 * Math.cos(a * Math.PI / 180), y = 95 + 75 * Math.sin(a * Math.PI / 180);
      b += line(110, 95, x, y, BLUE) + dot(x, y) + txt(110 + 90 * Math.cos(a * Math.PI / 180), 95 + 90 * Math.sin(a * Math.PI / 180), L[i], INK, 16); });
    b += txt(150, 58, rTxt, BLUE, 14);
    return svg(220, 190, b);
  }
  function figCount(kind, n) {
    var b = "";
    if (kind === "conc") { for (var i = 0; i < n; i++) b += circ(110, 80, 70 - i * (60 / n)); b += dot(110, 80); return svg(220, 160, b); }
    var r = 34, step = 44, w = step * (n - 1) + 2 * r + 20;
    for (var k = 0; k < n; k++) b += circ(10 + r + k * step, 50 + (k % 2) * 16, r);
    return svg(w, 116, b);
  }
  var CONCEPTS = [
    function () { return { q: "Как се нарича тази фигура?", fig: figOutline(), opts: ["окръжност", "кръг", "отсечка"], why: "Окръжността е само затворената крива линия. Вътрешността ѝ не е част от нея." }; },
    function () { return { q: "Как се нарича оцветената фигура?", fig: figDisk(), opts: ["кръг", "окръжност", "ъгъл"], why: "Кръгът е окръжността заедно с цялата част вътре в нея." }; },
    function () { return { q: "Точката, от която всички точки на окръжността са на еднакво разстояние, е…", opts: ["центърът", "радиусът", "върхът"], why: "Центърът е точката, в която забиваш острието на пергела." }; },
    function () { return { q: "Отсечката от центъра до точка от окръжността се нарича…", opts: ["радиус", "център", "лъч"], why: "Радиус — от центъра до самата окръжност." }; },
    function () { var r = pick([2, 3, 4, 5]); return { q: "OA = " + r + " см. Колко е OC?", fig: figRadii("OA = " + r + " см"), opts: [r + " см", (r * 2) + " см", (r + 1) + " см"], why: "OA, OB и OC са радиуси на една окръжност — всички са равни." }; },
    function () { return { q: "С кой инструмент чертаем окръжност?", opts: ["пергел", "транспортир", "триъгълник"], why: "Пергелът има острие (забиваш го в центъра) и рамо с молив, което описва окръжността." }; },
    function () { return { q: "Колко радиуса може да се начертаят в една окръжност?", opts: ["колкото искаме", "точно 4", "само 1"], why: "Всяка точка от окръжността дава нов радиус — те са безброй и всички са равни." }; },
    function () { return { q: "Точка K е вътре в окръжността с център O. Отсечката OK е…", opts: ["по-къса от радиуса", "равна на радиуса", "по-дълга от радиуса"], why: "Точките вътре са по-близо до центъра от точките на окръжността." }; },
    function () { return { q: "Точка P е вън от окръжността с център O. Отсечката OP е…", opts: ["по-дълга от радиуса", "равна на радиуса", "по-къса от радиуса"], why: "Точките вън са по-далеч от центъра от точките на окръжността." }; },
    function () { var c = pick([3, 4, 5, 6]); return { q: "Разтвориш пергела на " + c + " см. Колко милиметра ще е радиусът?", opts: [c * 10 + " мм", c + " мм", c * 100 + " мм"], why: "1 см = 10 мм, значи " + c + " см = " + c * 10 + " мм." }; },
    function () { var k = pick(["conc", "row"]), n = ri(2, 5); return { q: "Колко окръжности има на чертежа?", fig: figCount(k, n), opts: [String(n), String(n + 1), String(n - 1 || n + 2)], why: "Брои всяка затворена крива линия по веднъж: " + n + "." }; }
  ];
  function genConcept(lv) {
    var f = lv === 2 ? pick(CONCEPTS) : pick(CONCEPTS.slice(0, 9).concat(CONCEPTS[10]));
    var t = f(); t.ans = t.opts[0]; return t;
  }

  // ---------- 2. Пергел ----------
  function genCompass(lv) {
    var c = pick(["M", "O", "A", "K", "P", "B"]), r = radius(lv, lv === 2 ? 21 : 15, lv === 2 ? 58 : 55);
    return { center: c, mm: r.mm, text: "Начертай окръжност с център " + c + " и радиус " + r.text + "." };
  }

  // ---------- 3. Точки по окръжността ----------
  function genPoints(lv) {
    var r = radius(lv, 20, 49), R = 90, cx = 160, cy = 140, letters = shuffle(["A", "B", "C", "D", "E", "K", "M", "N", "P"]).slice(0, 6);
    var nOn = ri(2, 3), pts = [], ang = [], tries = 0;
    while (pts.length < 6 && tries++ < 500) {
      var a = Math.random() * 360;
      if (ang.some(function (b) { var d = Math.abs(a - b) % 360; return Math.min(d, 360 - d) < 38; })) continue;
      var kind = pts.length < nOn ? "on" : pick(["in", "out"]);
      var d = kind === "on" ? R : kind === "in" ? R * (0.4 + Math.random() * 0.22) : R * (1.3 + Math.random() * 0.12);
      var x = cx + d * Math.cos(a * Math.PI / 180), y = cy + d * Math.sin(a * Math.PI / 180);
      if (x < 24 || x > 296 || y < 26 || y > 256) continue;
      ang.push(a); pts.push({ name: letters[pts.length], x: x, y: y, on: kind === "on", a: a });
    }
    if (pts.length < 6) return genPoints(lv);
    pts = shuffle(pts);
    var ask = pts.filter(function (p) { return p.on; })[0];
    return { r: r, cx: cx, cy: cy, R: R, pts: pts, ask: ask.name, ans: r.mm };
  }
  function pointsSvg(t) {
    var b = circ(t.cx, t.cy, t.R) + dot(t.cx, t.cy) + txt(t.cx - 12, t.cy + 14, "O", INK, 16);
    t.pts.forEach(function (p) {
      var lx = p.x + 16 * Math.cos(p.a * Math.PI / 180) * (p.on ? 1 : 0.9), ly = p.y + 16 * Math.sin(p.a * Math.PI / 180);
      lx = Math.max(10, Math.min(310, lx)); ly = Math.max(12, Math.min(270, ly));
      b += '<g class="pt" data-n="' + p.name + '" style="cursor:pointer"><circle cx="' + r1(p.x) + '" cy="' + r1(p.y) + '" r="16" fill="transparent"/>' +
        '<circle class="pd" cx="' + r1(p.x) + '" cy="' + r1(p.y) + '" r="5" fill="' + INK + '"/>' + txt(lx, ly, p.name, INK, 16) + "</g>";
    });
    return svg(320, 280, b);
  }

  // ---------- 4. Отсечки от радиуси ----------
  function genSegment(lv) {
    var kinds = lv === 2 ? ["chain", "touch", "tri", "conc"] : ["chain", "touch", "tri"], k = pick(kinds), t = { kind: k };
    if (k === "chain") {
      var n = ri(2, 4), r = lv === 2 ? radius(2, 21, 39) : radius(1, 15, 40);
      t.n = n; t.r = r; t.ans = (n + 1) * r.mm;
      t.text = n + " еднакви окръжности с радиус " + r.text + ". Центърът на всяка следваща е върху предишната окръжност. Колко милиметра е отсечката AB?";
      t.why = "AB е съставена от " + (n + 1) + " радиуса: " + (n + 1) + " . " + r.mm + " = " + t.ans + " мм.";
    } else if (k === "touch") {
      var n2 = ri(2, 3), r2 = lv === 2 ? radius(2, 21, 39) : radius(1, 15, 40);
      t.n = n2; t.r = r2; t.ans = 2 * n2 * r2.mm;
      t.text = n2 + " еднакви окръжности с радиус " + r2.text + " се допират една до друга. Колко милиметра е отсечката AB?";
      t.why = "Във всяка окръжност AB минава през 2 радиуса. Общо " + (2 * n2) + " радиуса: " + (2 * n2) + " . " + r2.mm + " = " + t.ans + " мм.";
    } else if (k === "tri") {
      var R = lv === 2 ? radius(2, 41, 79) : { mm: ri(4, 8) * 10 }, rr;
      if (lv === 1) R.text = len(R.mm, "cm");
      do { rr = lv === 2 ? radius(2, 12, 39) : { mm: ri(1, 4) * 10 }; } while (rr.mm * 1.2 >= R.mm);
      if (lv === 1) rr.text = len(rr.mm, "cm");
      t.R = R; t.r = rr; t.ans = 2 * R.mm + rr.mm;
      t.text = "Радиусът на окръжността с център A е " + R.text + ", а на окръжността с център B — " + rr.text + ". Намери обиколката на триъгълника ABC в милиметри.";
      t.why = "AB и AC са радиуси на голямата окръжност (по " + R.mm + " мм), BC е радиус на малката (" + rr.mm + " мм): " + R.mm + " + " + R.mm + " + " + rr.mm + " = " + t.ans + " мм.";
    } else {
      var Rb = radius(2, 35, 59), rs;
      do { rs = radius(2, 12, 33); } while (Rb.mm - rs.mm < 8);
      t.R = Rb; t.r = rs; t.ans = Rb.mm - rs.mm;
      t.text = "Двете окръжности имат общ център O. Радиусът на голямата е " + Rb.text + ", а на малката — " + rs.text + ". Колко милиметра е отсечката AB?";
      t.why = "OB е радиус на голямата, OA — на малката. AB = OB − OA = " + Rb.mm + " − " + rs.mm + " = " + t.ans + " мм.";
    }
    return t;
  }
  function segmentSvg(t) {
    var b = "";
    if (t.kind === "chain") {
      var n = t.n, r = 300 / (n + 1) * 0.92, x0 = 10 + r, y = 90;
      for (var i = 0; i < n; i++) { b += circ(x0 + i * r, y, r); b += dot(x0 + i * r, y); }
      var ax = x0 - r, bx = x0 + (n - 1) * r + r;
      b += line(ax, y, bx, y, BLUE, 3) + dot(ax, y, BLUE) + dot(bx, y, BLUE) + txt(ax + 2, y - 14, "A", BLUE) + txt(bx - 2, y - 14, "B", BLUE);
      return svg(320, 180, b);
    }
    if (t.kind === "touch") {
      var n2 = t.n, r2 = 300 / (2 * n2), y2 = 80;
      for (var j = 0; j < n2; j++) { b += circ(10 + r2 + j * 2 * r2, y2, r2); b += dot(10 + r2 + j * 2 * r2, y2); }
      b += line(10, y2, 310, y2, BLUE, 3) + dot(10, y2, BLUE) + dot(310, y2, BLUE) + txt(18, y2 - 14, "A", BLUE) + txt(302, y2 - 14, "B", BLUE);
      return svg(320, 160, b);
    }
    if (t.kind === "tri") {
      var Rp = 95, rp = Math.max(18, Math.min(Rp * 0.8, Rp * t.r.mm / t.R.mm)), ax2 = 120, ay = 150, bx2 = ax2 + Rp, by = ay;
      // C: пресечна точка (горе) на двете окръжности; d = Rp
      var d = Rp, a = (Rp * Rp - rp * rp + d * d) / (2 * d), h = Math.sqrt(Math.max(0, Rp * Rp - a * a)), cx = ax2 + a, cy = ay - h;
      b += circ(ax2, ay, Rp) + circ(bx2, by, rp, "none", MUT, 2);
      b += '<polygon points="' + ax2 + "," + ay + " " + bx2 + "," + by + " " + r1(cx) + "," + r1(cy) + '" fill="rgba(37,99,201,.12)" stroke="' + BLUE + '" stroke-width="3"/>';
      b += dot(ax2, ay) + dot(bx2, by) + dot(cx, cy) + txt(ax2 - 14, ay + 4, "A") + txt(bx2 + 6, by + 18, "B") + txt(cx + 4, cy - 16, "C");
      return svg(320, 270, b);
    }
    var cxx = 160, cyy = 130, Rq = 110, rq = Math.max(30, Math.min(Rq - 24, Rq * t.r.mm / t.R.mm)), ang = -25 * Math.PI / 180;
    b += circ(cxx, cyy, Rq) + circ(cxx, cyy, rq) + dot(cxx, cyy) + txt(cxx - 12, cyy + 16, "O");
    var axx = cxx + rq * Math.cos(ang), ayy = cyy + rq * Math.sin(ang), bxx = cxx + Rq * Math.cos(ang), byy = cyy + Rq * Math.sin(ang);
    b += line(cxx, cyy, axx, ayy, MUT, 2, true) + line(axx, ayy, bxx, byy, BLUE, 3.5) + dot(axx, ayy, BLUE) + dot(bxx, byy, BLUE) + txt(axx - 4, ayy - 16, "A", BLUE) + txt(bxx + 4, byy - 16, "B", BLUE);
    return svg(320, 260, b);
  }

  // ---------- 5. Числова пирамида ----------
  // rows[0] = основата (4 тухли); всяка горна тухла = сбора на двете под нея
  function build(base) { var rows = [base]; for (var i = 1; i < base.length; i++) { var p = rows[i - 1], q = []; for (var j = 0; j < p.length - 1; j++) q.push(p[j] + p[j + 1]); rows.push(q); } return rows; }
  function solvable(rows, hid) {
    var known = rows.map(function (r, i) { return r.map(function (_, j) { return !hid[i + "," + j]; }); }), ch = true, subtr = false;
    while (ch) {
      ch = false;
      for (var i = 1; i < rows.length; i++) for (var j = 0; j < rows[i].length; j++) {
        var t = known[i][j], l = known[i - 1][j], r = known[i - 1][j + 1];
        if (t + l + r === 2) { if (!t) known[i][j] = true; else { subtr = true; if (!l) known[i - 1][j] = true; else known[i - 1][j + 1] = true; } ch = true; }
      }
    }
    return { all: known.every(function (r) { return r.every(Boolean); }), subtr: subtr };
  }
  function genPyramid(lv) {
    for (var t = 0; t < 5000; t++) {
      var base = [0, 0, 0, 0].map(function () { return lv === 2 ? ri(15, 240) : ri(10, 180); });
      var rows = build(base); if (rows[3][0] > 1000 || rows[3][0] < 300) continue;
      var cells = []; rows.forEach(function (r, i) { r.forEach(function (_, j) { cells.push(i + "," + j); }); });
      var hid = {};
      if (lv === 1) shuffle(cells.filter(function (c) { return c[0] !== "0"; })).slice(0, 5).forEach(function (c) { hid[c] = 1; });
      else shuffle(cells).slice(0, 6).forEach(function (c) { hid[c] = 1; });
      var s = solvable(rows, hid);
      if (!s.all) continue;
      if (lv === 2 && (!s.subtr || !Object.keys(hid).some(function (c) { return c[0] === "0"; }))) continue;
      return { rows: rows, hid: hid };
    }
  }

  var MG19 = { genConcept: genConcept, genCompass: genCompass, genPoints: genPoints, pointsSvg: pointsSvg, genSegment: genSegment, segmentSvg: segmentSvg,
    genPyramid: genPyramid, solvable: solvable, build: build, len: len, parse: parse, shuffle: shuffle, svg: svg, circ: circ, dot: dot, txt: txt, line: line, CONCEPTS: CONCEPTS };
  if (typeof module !== "undefined" && module.exports) module.exports = MG19; else root.MG19 = MG19;
})(this);
