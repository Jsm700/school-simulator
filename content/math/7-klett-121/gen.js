(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var G = typeof module !== "undefined" && module.exports ? require("../common/glib.js") : root.GL;
  var M = L.M, ri = L.ri, pick = L.pick, num = L.num, shuffle = L.shuffle;
  function S(q, f, w) { return { q: q, f: f, w: w }; }
  function two(right, c) { var o = []; c.forEach(function (v) { if (v !== right && o.indexOf(v) < 0 && o.length < 3) o.push(v); }); return o; }
  function dm(v) { var m = Math.round(v * 60), d = Math.floor(m / 60); m -= d * 60; return d + "°" + (m ? m + "′" : ""); }   // градуси с минути
  function DM(v, lab) { var m = Math.round(v * 60), d = Math.floor(m / 60); return [{ label: lab || "", val: d, after: "°" }, { label: "", val: m - d * 60, after: "′" }]; }
  function Q(key, q, ans, wrong, why, extra) { var t = { key: key, q: q, opts: [ans].concat(two(ans, wrong)), ans: ans, why: why }; for (var k in extra || {}) t[k] = extra[k]; return t; }
  // ── Чертежи по точки (уроци 79+). P = {A: [x, y], …} — y нагоре; мащабът се намира сам, чертежът е верен.
  // o: poly ["ABC"], seg [["AM", цвят, пунктир]], tick [["AB", брой, цвят]], ang [["BAC", цвят, надпис]], right ["AHC"], lab [["AB", "5 cm", цвят, обърни]], ang с 5-и елемент true — надписът е извън върха; at {O: [dx, dy]}, cross "O" — пресечна точка на AB и CD, dots ["M"]
  var RED = "#D0461F", BLU = "#2F6FDB", GRN = "#1E9E6A", ORG = "#E8743B", INK = "#17233B";
  function pts(s) { return s.match(/[A-Z][′″₁]?/g); }
  function esc(s) { return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;"); }
  function geoI(P, o, X, Y, W, H, scale) {
    var ks = Object.keys(P), xs = ks.map(function (k) { return P[k][0]; }), ys = ks.map(function (k) { return P[k][1]; }), m = o.m || 30;
    var x0 = Math.min.apply(0, xs), x1 = Math.max.apply(0, xs), y0 = Math.min.apply(0, ys), y1 = Math.max.apply(0, ys);
    var k = scale || Math.min((W - 2 * m) / (x1 - x0 || 1), (H - 2 * m) / (y1 - y0 || 1)), p = {}, s = "";
    ks.forEach(function (n) { p[n] = [X + W / 2 + (P[n][0] - (x0 + x1) / 2) * k, Y + H / 2 - (P[n][1] - (y0 + y1) / 2) * k]; });
    var cx = 0, cy = 0; ks.forEach(function (n) { cx += p[n][0] / ks.length; cy += p[n][1] / ks.length; });
    (o.poly || []).forEach(function (q) { s += '<polygon points="' + pts(q).map(function (n) { return p[n][0].toFixed(1) + "," + p[n][1].toFixed(1); }).join(" ") + '" fill="#FFF3E8" fill-opacity="0.7" stroke="none"/>'; });
    (o.ang || []).forEach(function (a) {
      var q = pts(a[0]), v = p[q[1]], u = p[q[0]], w = p[q[2]], a1 = Math.atan2(u[1] - v[1], u[0] - v[0]), a2 = Math.atan2(w[1] - v[1], w[0] - v[0]), d = a2 - a1;
      while (d > Math.PI) d -= 2 * Math.PI; while (d < -Math.PI) d += 2 * Math.PI;
      var r = a[3] || 24, c = a[1] || ORG;
      s += '<path d="M' + v[0].toFixed(1) + " " + v[1].toFixed(1) + " L" + (v[0] + r * Math.cos(a1)).toFixed(1) + " " + (v[1] + r * Math.sin(a1)).toFixed(1) + " A" + r + " " + r + " 0 0 " + (d > 0 ? 1 : 0) + " " + (v[0] + r * Math.cos(a2)).toFixed(1) + " " + (v[1] + r * Math.sin(a2)).toFixed(1) + 'Z" fill="' + c + '" fill-opacity="0.35" stroke="' + c + '" stroke-width="2"/>';
      if (a[2]) { var b = a1 + d / 2, n = String(a[2]).length, hw = 4 + n * 4.3 * Math.abs(Math.sin(b)), R = a[4] ? -(12 + n * 3.5 * Math.abs(Math.cos(b))) : Math.max(r + 9 + n * 3 * Math.abs(Math.cos(b)), Math.min(92, hw / Math.sin(Math.abs(d) / 2) + 6)); s += G.tx(v[0] + R * Math.cos(b), v[1] + R * Math.sin(b) + 5, a[2], c, 15); }
    });
    (o.right || []).forEach(function (a) { var q = pts(a), v = p[q[1]]; function u(n) { var x = p[n][0] - v[0], y = p[n][1] - v[1], l = Math.hypot(x, y); return [x / l * 13, y / l * 13]; } var e = u(q[0]), f = u(q[2]);
      s += '<path d="M' + (v[0] + e[0]).toFixed(1) + " " + (v[1] + e[1]).toFixed(1) + " l" + f[0].toFixed(1) + " " + f[1].toFixed(1) + " l" + (-e[0]).toFixed(1) + " " + (-e[1]).toFixed(1) + '" fill="none" stroke="' + INK + '" stroke-width="2"/>'; });
    (o.poly || []).forEach(function (q) { var a = pts(q); a.forEach(function (n, i) { var b = a[(i + 1) % a.length]; s += G.ln(p[n][0], p[n][1], p[b][0], p[b][1], INK, 2.5); }); });
    (o.seg || []).forEach(function (g) { var a = pts(g[0]); s += G.ln(p[a[0]][0], p[a[0]][1], p[a[1]][0], p[a[1]][1], g[1] || INK, g[1] ? 4 : 2.5, g[2]); });
    (o.tick || []).forEach(function (g) { var a = pts(g[0]), A = p[a[0]], B = p[a[1]], l = Math.hypot(B[0] - A[0], B[1] - A[1]), ux = (B[0] - A[0]) / l, uy = (B[1] - A[1]) / l;
      for (var i = 0; i < g[1]; i++) { var t = (i - (g[1] - 1) / 2) * 6, mx = (A[0] + B[0]) / 2 + ux * t, my = (A[1] + B[1]) / 2 + uy * t; s += G.ln(mx - uy * 7, my + ux * 7, mx + uy * 7, my - ux * 7, g[2] || INK, 2.5); } });
    (o.lab || []).forEach(function (g) { var a = pts(g[0]), A = p[a[0]], B = p[a[1]], l = Math.hypot(B[0] - A[0], B[1] - A[1]), nx = -(B[1] - A[1]) / l, ny = (B[0] - A[0]) / l, mx = (A[0] + B[0]) / 2, my = (A[1] + B[1]) / 2;
      if ((mx - cx) * nx + (my - cy) * ny < 0) { nx = -nx; ny = -ny; } if (g[3]) { nx = -nx; ny = -ny; }
      var off = 13 + Math.abs(nx) * String(g[1]).length * 3.6; s += G.tx(mx + nx * off, my + ny * off + 5, g[1], g[2] || INK, 15); });
    (o.dots || []).forEach(function (n) { s += '<circle cx="' + p[n][0].toFixed(1) + '" cy="' + p[n][1].toFixed(1) + '" r="4" fill="' + INK + '"/>'; });
    if (!o.noNames) ks.forEach(function (n) { var d = o.at && o.at[n]; if (n === o.cross) { var ua = Math.atan2(p.A[1] - p[n][1], p.A[0] - p[n][0]), best = null; ["C", "D"].forEach(function (z) { var w = Math.atan2(p[z][1] - p[n][1], p[z][0] - p[n][0]) - ua; while (w > Math.PI) w -= 2 * Math.PI; while (w < -Math.PI) w += 2 * Math.PI; if (!best || Math.abs(w) > Math.abs(best)) best = w; }); var dir = ua + best / 2; if (Math.sin(dir) < 0) dir += Math.PI; d = [20 * Math.cos(dir), 20 * Math.sin(dir)]; } if (!d) { var x = p[n][0] - cx, y = p[n][1] - cy, l = Math.hypot(x, y) || 1; d = [x / l * 16, y / l * 16]; } s += G.tx(p[n][0] + d[0], p[n][1] + d[1] + 6, n, INK, 18); });
    return s;
  }
  function geo(P, o) { var w = o.w || 340, h = o.h || 210; return G.svg(w, h, geoI(P, o, 0, 0, w, h)); }
  function geo2(P1, o1, P2, o2, h) { h = h || 170; return G.svg(380, h, geoI(P1, o1, 0, 0, 190, h) + geoI(P2, o2, 190, 0, 190, h)); }
  function R(d) { return d * Math.PI / 180; }
  function byAng(a, b, n) { n = pts(n || "ABC"); var c = Math.sin(R(b)) / Math.sin(R(a + b)), P = {}; P[n[0]] = [0, 0]; P[n[1]] = [1, 0]; P[n[2]] = [c * Math.cos(R(a)), c * Math.sin(R(a))]; return P; }   // AB = 1, ъгли при A и B
  function bySid(ab, bc, ca, n) { n = pts(n || "ABC"); var x = (ab * ab + ca * ca - bc * bc) / (2 * ab), P = {}; P[n[0]] = [0, 0]; P[n[1]] = [ab, 0]; P[n[2]] = [x, Math.sqrt(ca * ca - x * x)]; return P; }
  function ren(P, n) { var k = Object.keys(P), o = {}; pts(n).forEach(function (x, i) { o[x] = P[k[i]]; }); return o; }
  function turn(P, d, flip) { var o = {}; Object.keys(P).forEach(function (k) { var x = flip ? -P[k][0] : P[k][0], y = P[k][1]; o[k] = [x * Math.cos(R(d)) - y * Math.sin(R(d)), x * Math.sin(R(d)) + y * Math.cos(R(d))]; }); return o; }
  function mid(a, b, t) { t = t == null ? 0.5 : t; return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]; }
  // четири номерирани триъгълника в общ мащаб; list = [{P, o}]
  function four(list, pad) {
    var W = 180, H = 150, k = 1e9; pad = pad || 56; list.forEach(function (t) { var v = Object.keys(t.P).map(function (n) { return t.P[n]; }), xs = v.map(function (a) { return a[0]; }), ys = v.map(function (a) { return a[1]; });
      k = Math.min(k, (W - pad) / (Math.max.apply(0, xs) - Math.min.apply(0, xs)), (H - pad) / (Math.max.apply(0, ys) - Math.min.apply(0, ys))); });
    return G.svg(2 * W, 2 * H, list.map(function (t, i) { var x = i % 2 * W, y = i > 1 ? H : 0; t.o.noNames = true; return geoI(t.P, t.o, x + 6, y + 6, W - 6, H - 6, k) + '<circle cx="' + (x + 16) + '" cy="' + (y + 16) + '" r="13" fill="#A9C4E4"/>' + G.tx(x + 16, y + 22, i + 1, INK, 16); }).join(""));
  }
  // кой е верният чифт: list = [{P, o, good}] → {fig, ans, wrong}
  function pairOf(list, pad) { list = shuffle(list); var g = [], all = []; list.forEach(function (t, i) { if (t.good) g.push(i + 1); for (var j = i + 1; j < 4; j++) all.push((i + 1) + " и " + (j + 1)); }); var a = g.join(" и "); return { fig: four(list, pad), g: g, ans: a, wrong: shuffle(all.filter(function (x) { return x !== a; })) }; }
  // доказателство с една грешка: pr = {k, prob, fig, L: [[ред, въпрос, защо]], E: [[№ на ред, грешен ред, обяснение]]}
  function proof(list) { return function (lv) {
    var pr = pick(list.filter(function (x) { return !x.lv || x.lv <= lv; })), e = pick(pr.E), ls = pr.L.map(function (l) { return l[0]; }); ls[e[0]] = e[1];
    return { key: pr.k, prob: { html: pr.fig().html + "<div>" + esc(pr.prob) + "</div>" }, lines: ls, bad: e[0], why: "Ред " + (e[0] + 1) + " е грешен. " + e[2] + " Вярно е: " + pr.L[e[0]][0].replace(/^⇒ /, "") + ".",
      steps: pr.L.map(function (l) { return S(l[1], l[0], l[2]); }).concat([S("Къде е разликата с редовете в задачата?", "Ред " + (e[0] + 1), e[2])]) }; }; }
  // △ABC ≅ △XYZ: два триъгълника с произволни букви; lv 2 — разбъркан ред
  function names(lv) { var n = pick(["MNP", "PQR", "KLM", "DEF"]).split(""); return lv === 1 ? n : (function () { var s; do { s = shuffle(n); } while (s.join() === n.join()); return s; })(); }
  function sd(n, i, j) { return [n[i], n[j]].sort().join(""); }
  function an(n, i) { var o = [0, 1, 2].filter(function (x) { return x !== i; }).map(function (x) { return n[x]; }).sort(); return "∢" + o[0] + n[i] + o[1]; }
  // лист за печат: по реда на gens, с чертежа
  function sheet(gens, k) { return function (lv) { var o = [], seen = {}; for (var i = 0; i < k; i++) { var t, n = 0; do { t = gens[i % gens.length](lv); } while (seen[t.key] && n++ < 20); seen[t.key] = 1; var tx = esc((t.q || "") + " " + (t.ask || "")); o.push({ q: t.fig ? { html: tx + '<div style="width:250px">' + t.fig.html + "</div>" } : (t.q || "") + " " + (t.ask || ""), a: t.why }); } return o; }; }
  function cm(v) { return num(Math.round(v * 100) / 100) + " cm"; }
  function F(l, v, a) { return { label: l + " =", val: Math.round(v * 100) / 100, after: a || "cm" }; }
  // ── Успоредници (уроци 119+), след gfig.txt. par(a, b, α): ABCD с AB = a, AD = b, ∢A = α; O — пресечната точка на диагоналите
  function par(a, b, al) { var P = { A: [0, 0], B: [a, 0], C: [a + b * Math.cos(R(al)), b * Math.sin(R(al))], D: [b * Math.cos(R(al)), b * Math.sin(R(al))] }; return P; }
  function withO(P) { P.O = mid(P.A, P.C); return P; }
  function pg(P, o) { o = o || {}; o.poly = ["ABCD"]; o.h = o.h || 190; return geo(P, o); }
  function ftq(P, A, B) { var x = B[0] - A[0], y = B[1] - A[1], t = ((P[0] - A[0]) * x + (P[1] - A[1]) * y) / (x * x + y * y); return [A[0] + t * x, A[1] + t * y]; }
  // „успоредник ли е“ и подобни: rows = [[условие, номер на верния отговор, защо, lv?]]
  function judge(rows, opts, ask, wrong) { return function (lv) { var r = pick(rows.filter(function (x) { return !x[3] || x[3] <= lv; })), t = Q("j" + r[0], r[0], opts[r[1]], [], r[2], { ask: ask, wrong: wrong, steps: [S("Какво точно е дадено?", r[0], ""), S("Кое свойство или признак се отнася за това?", r[2], ""), S("Какъв е изводът?", opts[r[1]], "")] }); t.opts = opts; return t; }; }
  // Урок 121 „Свойства на диагоналите на успоредник“ (стр. 79–80)
  function oF(a, b, al, o) { var P = withO(par(a, b, al)); o = o || {}; o.seg = (o.seg || []).concat([["AC", RED], ["BD", BLU]]); o.at = o.at || {}; o.at.O = o.at.O || [0, 20]; return pg(P, o); }
  // 1. Половинките (теорема 1)
  function genHalf(lv) {
    var x = ri(3, 12) + (lv === 2 ? pick([0.5, 0.3]) : 0), y = ri(3, 12); if (x === y) return genHalf(lv); var hi = Math.max(x, y), a = ri(Math.floor(Math.abs(x - y)) + 1, Math.ceil(x + y) - 1), k = pick(lv === 1 ? [0, 0, 1] : [1, 2]), f = oF(2.4, 1.6, x > y ? 60 : 115, { tick: [["AO", 1], ["OC", 1], ["BO", 2], ["OD", 2]] }), T0 = S("Какво знаем за диагоналите?", "AO = OC,  BO = OD", "Пресечната точка ги разполовява.");
    if (k === 0) return { key: "h" + x + "_" + y, fig: f, q: "ABCD е успоредник. AO = " + cm(x) + ", BD = " + cm(2 * y) + ".", ask: "Намери AC и BO.", fields: [F("AC", 2 * x), F("BO", y)], check: false, why: "O разполовява диагоналите: AC = 2 · " + num(x) + " = " + cm(2 * x) + ", BO = " + num(2 * y) + " : 2 = " + cm(y) + ".", hints: ["O е средата на AC и на BD."], steps: [T0, S("Колко е AC?", "2 · " + num(x) + " = " + cm(2 * x), ""), S("Колко е BO?", num(2 * y) + " : 2 = " + cm(y), "")] };
    if (k === 1) return { key: "p" + x + "_" + y + "_" + a, fig: f, q: "ABCD е успоредник. AC = " + cm(2 * x) + ", BD = " + cm(2 * y) + ", AB = " + cm(a) + ".", ask: "Колко е периметърът на △ABO?", fields: [F("P", x + y + a)], check: false, why: "AO = " + cm(x) + ", BO = " + cm(y) + ". P = " + num(a) + " + " + num(x) + " + " + num(y) + " = " + cm(x + y + a) + ".", hints: ["AO и BO са половините на диагоналите."], steps: [T0, S("Колко са AO и BO?", cm(x) + " и " + cm(y), ""), S("Колко е P(ABO)?", num(a) + " + " + num(x) + " + " + num(y) + " = " + cm(x + y + a), "")] };
    return { key: "c" + x + "_" + y + "_" + a, fig: f, q: "ABCD е успоредник. CD = " + cm(a) + ", P(ABO) = " + cm(x + y + a) + ".", ask: "Колко е сборът на диагоналите AC + BD?", fields: [{ label: "=", val: 2 * (x + y), after: "cm" }], check: false, why: "AB = CD = " + cm(a) + " ⇒ AO + BO = " + num(x + y + a) + " − " + num(a) + " = " + num(x + y) + ". AC + BD = 2(AO + BO) = " + cm(2 * (x + y)) + ".", hints: ["AB = CD.", "AC + BD = 2(AO + BO)."], steps: [S("Колко е AB?", "AB = CD = " + cm(a), "Срещуположни страни."), S("Колко е AO + BO?", num(x + y + a) + " − " + num(a) + " = " + num(x + y), "От P(ABO)."), S("Колко е AC + BD?", "2 · " + num(x + y) + " = " + cm(2 * (x + y)), "AC = 2 · AO, BD = 2 · BO.")] };
  }
  // 2. Периметри на триъгълниците (задача 1, зад. 2)
  function genPer(lv) {
    var b = ri(4, 12), d = ri(1, 7), a = b + d, h = lv === 2 ? 0.5 : 0; a += h; b += h; var P = 2 * (a + b), f = oF(a, b, 62);
    if (lv === 1 || Math.random() < 0.5) return { key: "d" + a + "_" + b, fig: f, q: "Периметърът на успоредника ABCD е " + cm(P) + ". P(ABO) е с " + d + " cm по-голям от P(ADO).", ask: "Намери страните AB и AD.", fields: [F("AB", a), F("AD", b)], check: false, why: "AO е обща, BO = DO ⇒ P(ABO) − P(ADO) = AB − AD = " + d + ". AB + AD = " + num(P / 2) + " ⇒ 2 · AD + " + d + " = " + num(P / 2) + " ⇒ AD = " + cm(b) + ", AB = " + cm(a) + ".", hints: ["Кои страни на △ABO и △ADO са равни?", "AB − AD = " + d + ", AB + AD = " + num(P / 2) + "."],
      steps: [S("Кои отсечки са равни?", "BO = DO, а AO е обща", "O е средата на BD."), S("На какво е равна разликата на периметрите?", "AB − AD = " + d, "Останалото се съкращава."), S("Колко е AB + AD?", num(P) + " : 2 = " + num(P / 2), ""), S("Реши.", "AD = (" + num(P / 2) + " − " + d + ") : 2 = " + num(b) + ",\nAB = " + num(b) + " + " + d + " = " + num(a), "")] };
    return { bad: 1, fig: f, P: P, a: a, b: b };
  }
  function genPer2(lv) {
    var t = genPer(lv); if (!t.bad) return t; var a = t.a, b = t.b, P = t.P, ac = ri(Math.ceil(a - b) + 1, Math.floor(a + b) - 1), bd2 = 2 * a * a + 2 * b * b - ac * ac, D = Math.sqrt(bd2) + ac, sm = Math.round(D); if (sm <= 2 * a || sm >= P) return genPer2(lv); var tot = P / 2 + sm;
    return { key: "s" + P + "_" + sm, fig: t.fig, q: "ABCD е успоредник, P(ABCD) = " + cm(P) + ", а P(ABO) + P(BCO) = " + cm(tot) + ".", ask: "Колко е сборът на диагоналите AC + BD?", fields: [{ label: "=", val: sm, after: "cm" }], check: false, why: "P(ABO) + P(BCO) = AB + BC + AO + CO + 2 · BO = AB + BC + AC + BD. AB + BC = " + num(P / 2) + " ⇒ AC + BD = " + num(tot) + " − " + num(P / 2) + " = " + cm(sm) + ".", hints: ["AO + CO = AC, а 2 · BO = BD.", "AB + BC е половината от P(ABCD)."], steps: [S("От какво се състои сборът?", "AB + BC + (AO + CO) + 2 · BO", "BO участва и в двата триъгълника."), S("Как да го запишем с диагоналите?", "AB + BC + AC + BD", "2 · BO = BD."), S("Колко е AB + BC?", num(P) + " : 2 = " + num(P / 2), ""), S("Колко е AC + BD?", num(tot) + " − " + num(P / 2) + " = " + cm(sm), "")] };
  }
  // 3. Точки върху диагонала (задача 2, зад. 3 и 4)
  function genIn(lv) {
    var x = ri(1, 4) + (lv === 2 ? pick([0, 0.5]) : 0), r = ri(2, 6), d = 2 * (x + r), P = withO(par(2.6, 1.8, 62)), t = x / d; P.P = mid(P.B, P.D, t); P.Q = mid(P.B, P.D, 1 - t); var f = pg(P, { seg: [["AC", "#9AA3B5", true], ["BD", BLU], ["AP", RED], ["PC", RED], ["CQ", RED], ["QA", RED]], at: { O: [0, 20], P: [15, -3], Q: [-15, 3] }, h: 220 });
    if (lv === 2 && Math.random() < 0.5) { var m = pick([[1, 4, 1], [1, 2, 1], [2, 3, 2], [3, 4, 3], [1, 3, 1]]), u = ri(1, 4), n = m[0] + m[1] + m[2], BD = n * u; P.P = mid(P.B, P.D, m[0] / n); P.Q = mid(P.B, P.D, 1 - m[2] / n); f = pg(P, { seg: [["AC", "#9AA3B5", true], ["BD", BLU], ["AP", RED], ["PC", RED], ["CQ", RED], ["QA", RED]], at: { O: [0, 20], P: [15, -3], Q: [-15, 3] }, h: 220 });
      return { key: "r" + m + u, fig: f, q: "P и Q лежат на диагонала BD на успоредника ABCD, BP : PQ : QD = " + m.join(" : ") + ", BD = " + BD + " cm.", ask: "Намери OP и OQ.", fields: [F("OP", m[1] * u / 2), F("OQ", m[1] * u / 2)], check: false, why: "Една част е " + BD + " : " + n + " = " + u + " cm. BP = QD = " + m[0] * u + " cm, BO = OD = " + num(BD / 2) + " cm ⇒ OP = OQ = " + num(BD / 2) + " − " + m[0] * u + " = " + cm(m[1] * u / 2) + ". Значи APCQ е успоредник.", hints: ["Колко е една част?", "OP = BO − BP."], steps: [S("Колко е една част?", BD + " : " + n + " = " + u + " cm", ""), S("Колко са BP и BO?", "BP = " + m[0] * u + " cm, BO = " + num(BD / 2) + " cm", "O е средата на BD."), S("Колко е OP?", num(BD / 2) + " − " + m[0] * u + " = " + cm(m[1] * u / 2), ""), S("А OQ?", "OQ = OD − QD = " + cm(m[1] * u / 2), "OP = OQ и AO = OC ⇒ APCQ е успоредник.")] }; }
    return { key: "q" + x + "_" + r, fig: f, q: "O е пресечната точка на диагоналите на успоредника ABCD. P и Q са на BD, BD = " + cm(d) + ", BP = " + cm(x) + ".", ask: "Колко трябва да е OQ, за да е APCQ успоредник? Колко е тогава DQ?", fields: [F("OQ", r), F("DQ", x)], check: false, why: "AO = OC. За да е успоредник, трябва и OP = OQ. OP = " + num(d / 2) + " − " + num(x) + " = " + cm(r) + " ⇒ OQ = " + cm(r) + ", DQ = " + cm(x) + ".", hints: ["Диагоналите на APCQ са AC и PQ.", "Кога четириъгълник с диагонали AC и PQ е успоредник?"], steps: [S("Кога APCQ е успоредник?", "когато OP = OQ", "AO = OC вече е вярно. Диагоналите трябва да се разполовяват."), S("Колко е OP?", "BO − BP = " + num(d / 2) + " − " + num(x) + " = " + cm(r), "BO = BD : 2."), S("Колко са OQ и DQ?", "OQ = " + cm(r) + ",  DQ = " + num(d / 2) + " − " + num(r) + " = " + cm(x), "")] };
  }
  // 4. С ъгъл 30° (зад. 5 и 10; урок 122, зад. 1)
  function gen30(lv) {
    var x = ri(2, 9) + (lv === 2 ? pick([0, 0.5]) : 0), k = lv === 1 ? 0 : ri(0, 2), P;
    if (k === 0) { P = par(2.3, 1.55, 0); var bd = 2, ab = 2.3; P.D = [ab - 1.732, 1]; P.C = [2 * ab - 1.732, 1]; P.H = [P.D[0], 0]; var rv = Math.random() < 0.5; return { key: "h" + rv + x, fig: pg(P, { seg: [["BD", BLU], ["DH", RED]], right: ["DHB"], ang: [["BDC", ORG, "30°"]], at: { H: [0, 18] } }), q: "В успоредника ABCD DH е височина, ∢BDC = 30°, " + (rv ? "DH = " + cm(x) : "BD = " + cm(2 * x)) + ".", ask: rv ? "Колко е BD?" : "Колко е DH?", fields: [rv ? F("BD", 2 * x) : F("DH", x)], check: false, why: "∢DBH = ∢BDC = 30° (кръстни). DH е катет срещу 30° ⇒ DH = BD : 2, " + (rv ? "BD = " + cm(2 * x) : "DH = " + cm(x)) + ".", hints: ["∢ABD и ∢BDC са кръстни.", "△DHB е правоъгълен с ъгъл 30°."], steps: [S("Колко е ∢ABD?", "∢ABD = ∢BDC = 30°", "Кръстни ъгли при AB ∥ CD."), S("Какво знаем за DH?", "DH = BD : 2", "Катет срещу 30° в △DHB."), S("Колко е търсената отсечка?", rv ? "BD = " + cm(2 * x) : "DH = " + cm(x), "")] }; }
    if (k === 1) { P = { A: [0, 0], D: [1.732, 0], O: [1.732, -1] }; P.B = [1.732, -2]; P.C = [3.464, -2]; var Q2 = {}; Object.keys(P).forEach(function (z) { Q2[z] = turn({ q: P[z] }, 49).q; }); return { key: "k" + x, fig: pg({ A: Q2.A, B: Q2.B, C: Q2.C, D: Q2.D, O: Q2.O }, { seg: [["AC", RED], ["BD", BLU]], right: ["ADB"], ang: [["OAD", ORG, "30°"]], at: { O: [4, 20] }, h: 230 }), q: "В успоредника ABCD диагоналите се пресичат в O. ∢ADB = 90°, ∢OAD = 30°, BO = " + cm(x) + ".", ask: "Намери диагоналите.", fields: [F("BD", 2 * x), F("AC", 4 * x)], check: false, why: "DO = BO = " + cm(x) + " ⇒ BD = " + cm(2 * x) + ". В △ADO DO е срещу 30° ⇒ AO = 2 · " + num(x) + " = " + cm(2 * x) + " ⇒ AC = " + cm(4 * x) + ".", hints: ["DO = BO.", "△ADO е правоъгълен с ъгъл 30°."], steps: [S("Колко е DO?", "DO = BO = " + cm(x) + " ⇒ BD = " + cm(2 * x), ""), S("Колко е AO?", "AO = 2 · DO = " + cm(2 * x), "DO е срещу 30°, AO е хипотенузата."), S("Колко е AC?", "2 · " + num(2 * x) + " = " + cm(4 * x), "")] }; }
    P = { A: [0, 0], B: [1.9, 0], C: [3.464, 2], D: [1.564, 2] }; P.O = [1.732, 1]; P.H = [3.464, 0]; return { key: "a" + x, fig: pg(P, { seg: [["AC", RED], ["BD", BLU], ["CH", GRN], ["BH", null, true]], right: ["CHB"], at: { O: [-4, -14], H: [0, 18], B: [0, 18] }, h: 220 }), q: "Диагоналите на успоредника ABCD се пресичат в O. CH е височина към правата AB и CH = AO = " + cm(x) + ".", ask: "Намери AC и ∢BAC.", fields: [F("AC", 2 * x), F("∢BAC", 30, "°")], check: false, why: "AC = 2 · AO = " + cm(2 * x) + ". CH = AO = AC : 2 ⇒ в правоъгълния △AHC ъгълът срещу CH е 30°: ∢BAC = 30°.", hints: ["AO е половината от AC.", "△AHC е правоъгълен. Сравни CH и AC."], steps: [S("Колко е AC?", "2 · " + num(x) + " = " + cm(2 * x), "O е средата на AC."), S("Как са CH и AC?", "CH = AC : 2", ""), S("Колко е ∢BAC?", "30°", "Катет, равен на половината хипотенуза.")] };
  }
  // 5. Хвани грешката
  var genProof = proof([
    { k: "1", prob: "ABCD е успоредник, AC и BD се пресичат в O. Докажи, че AO = OC и BO = OD.", fig: function () { return oF(2.4, 1.6, 62, { ang: [["OAB", ORG], ["OCD", ORG]] }); }, L: [["AB ∥ CD и AB = CD", "Какво знаем за успоредника?", ""], ["∢OAB = ∢OCD (кръстни)", "Какво дава пресечната AC?", ""], ["∢OBA = ∢ODC (кръстни)", "А пресечната BD?", ""], ["⇒ △OAB ≅ △OCD (II признак)", "Какво следва?", "Страна и двата ѝ прилежащи ъгъла."], ["⇒ AO = OC, BO = OD", "Кои страни са съответни?", "A ↔ C, B ↔ D."]],
      E: [[1, "∢OAB = ∢OAD (кръстни)", "∢OAD е съседен по рамо. Кръстен на ∢OAB е ∢OCD."], [3, "⇒ △OAB ≅ △OCD (I признак)", "Имаме една страна и два ъгъла — II признак."], [4, "⇒ AO = OD, BO = OC", "A ↔ C и B ↔ D, значи AO = CO."]] },
    { k: "2", prob: "В ABCD диагоналите се разполовяват: AO = OC, BO = OD. Докажи, че е успоредник.", fig: function () { return oF(2.4, 1.6, 62, { tick: [["AO", 1], ["OC", 1], ["BO", 2], ["OD", 2]] }); }, L: [["AO = OC, BO = OD", "Какво е дадено?", ""], ["∢AOB = ∢COD (противоположни)", "Кои ъгли са равни?", ""], ["⇒ △OAB ≅ △OCD (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AB = CD и ∢OAB = ∢OCD", "Кои елементи са съответни?", ""], ["∢OAB и ∢OCD са кръстни ⇒ AB ∥ CD ⇒ успоредник", "Какъв е изводът?", "Две страни са успоредни и равни."]],
      E: [[1, "∢AOB = ∢BOC (противоположни)", "∢AOB и ∢BOC са съседни."], [2, "⇒ △OAB ≅ △OCD (III признак)", "За AB и CD още не знаем. I признак."], [4, "∢OAB и ∢OCD са съответни ⇒ AB ∥ CD ⇒ успоредник", "Лежат от двете страни на AC — кръстни са."]] },
    { k: "3", prob: "AM е медиана в △ABD. C е на правата AM и AM = MC. Докажи, че ABCD е успоредник.", fig: function () { var P = par(2.4, 1.6, 62); P.M = mid(P.A, P.C); return pg(P, { seg: [["AC", RED], ["BD", BLU]], at: { M: [0, 20] } }); }, L: [["AM е медиана в △ABD", "Какво е дадено?", ""], ["⇒ BM = MD", "Какво дава медианата?", "M е средата на BD."], ["AM = MC (по условие)", "Какво още знаем?", ""], ["⇒ AC и BD се разполовяват в M", "Какво следва за диагоналите на ABCD?", ""], ["⇒ ABCD е успоредник", "Какъв е изводът?", "Теорема 2."]],
      E: [[1, "⇒ AB = AD", "Медианата дели срещуположната страна BD, не прави AB и AD равни."], [2, "AM = BM (по условие)", "По условие AM = MC."], [3, "⇒ AC и BD са перпендикулярни", "Знаем само, че се разполовяват."]] },
    { k: "4", lv: 2, prob: "През пресечната точка O на диагоналите на успоредник минава права, която пресича AB в M и CD в N. Докажи, че OM = ON.", fig: function () { var P = withO(par(2.4, 1.6, 62)); P.M = [0.9, 0]; P.N = [2 * P.O[0] - 0.9, P.D[1]]; return pg(P, { seg: [["AC", BLU], ["MN", RED]], at: { O: [18, 12], M: [0, 18], N: [0, -14] } }); }, L: [["AO = CO", "Какво знаем за O?", "Диагоналите се разполовяват."], ["∢AOM = ∢CON (противоположни)", "Кои ъгли при O са равни?", ""], ["∢MAO = ∢NCO (кръстни)", "Какво дава AB ∥ CD?", ""], ["⇒ △AMO ≅ △CNO (II признак)", "Какво следва?", ""], ["⇒ OM = ON", "Кои страни са съответни?", ""]],
      E: [[1, "∢AOM = ∢AON (противоположни)", "∢AOM и ∢AON са съседни."], [2, "∢MAO = ∢CNO (кръстни)", "Кръстен на ъгъла при A е ъгълът при C."], [4, "⇒ OM = OC", "На OM отговаря ON."]] }
  ]);
  var MG = { genHalf: genHalf, genPer: genPer2, genIn: genIn, gen30: gen30, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 121", title: "Свойства на диагоналите на успоредник", color: "#1E9E6A",
    introRule: "Диагоналите на успоредник <b>се разполовяват</b> от пресечната си точка: AO = OC, BO = OD. И обратно: ако диагоналите на четириъгълник се разполовяват, той е <b>успоредник</b>. Внимавай: диагоналите се разполовяват, но <b>не са непременно равни</b>.",
    levels: [["основно", "една стъпка, цели числа"], ["като в учебника", "сборове от периметри, отношения, ъгъл 30°"]],
    cards: [{ title: "Половинките", n: 3, kind: "inputs", gen: "genHalf", rule: "O е средата и на AC, и на BD." }, { title: "Периметри на триъгълници", n: 3, kind: "inputs", gen: "genPer", rule: "BO = DO, затова при изваждане се съкращават." },
      { title: "Точки върху диагонала", n: 3, kind: "inputs", gen: "genIn", rule: "Успоредник има, когато двата диагонала имат обща среда." }, { title: "С ъгъл 30°", n: 3, kind: "inputs", gen: "gen30", rule: "Търси правоъгълен триъгълник с ъгъл 30°." }, { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Кои ъгли са равни и по кой признак?" }],
    printLead: "Намери търсеното.", print: sheet([genHalf, genPer2, genIn, gen30], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
