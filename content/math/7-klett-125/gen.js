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
  // Урок 125 „Правоъгълник“ (стр. 85–86)
  function rc(a, b) { return withO({ A: [0, 0], B: [a, 0], C: [a, b], D: [0, b] }); }
  function rF(a, b, o) { o = o || {}; o.seg = [["AC", RED], ["BD", BLU]].concat(o.seg || []); o.at = o.at || {}; o.at.O = o.at.O || [0, 22]; return pg(rc(a, b), o); }
  var EQ = "Диагоналите на правоъгълника са равни и се разполовяват: AO = BO = CO = DO.", PT = [[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17], [9, 12, 15], [12, 16, 20], [7, 24, 25], [10, 24, 26]];
  // 1. Диагоналите (теорема 1)
  function genDiag(lv) {
    var x = ri(3, 13) + (lv === 2 ? pick([0.5, 0.2]) : 0), a = ri(2, Math.ceil(2 * x) - 1), k = pick(lv === 1 ? [0, 0, 1] : [1, 2]), sd2 = pick([["AB", "ABO"], ["BC", "BCO"]]), f = rF(2.4, 1.5);
    if (k === 0) return { key: "a" + x, fig: f, q: "ABCD е правоъгълник, AO = " + cm(x) + ".", ask: "Намери BD и CO.", fields: [F("BD", 2 * x), F("CO", x)], check: false, why: "CO = AO = " + cm(x) + ". BD = AC = 2 · " + num(x) + " = " + cm(2 * x) + ".", hints: ["AC = BD.", "O е средата на двата диагонала."], steps: [S("Колко е CO?", "CO = AO = " + cm(x), "O е средата на AC."), S("Колко е AC?", "2 · " + num(x) + " = " + cm(2 * x), ""), S("Колко е BD?", "BD = AC = " + cm(2 * x), "Диагоналите на правоъгълник са равни.")] };
    if (k === 1) return { key: "p" + x + "_" + a, fig: f, q: "ABCD е правоъгълник, AC = " + cm(2 * x) + ", " + sd2[0] + " = " + a + " cm.", ask: "Колко е P(" + sd2[1] + ")?", fields: [F("P", 2 * x + a)], check: false, why: EQ + " Всяка половинка е " + cm(x) + ". P = " + a + " + " + num(x) + " + " + num(x) + " = " + cm(2 * x + a) + ".", hints: ["Колко са половинките на двата диагонала?"], steps: [S("Колко са половинките?", num(2 * x) + " : 2 = " + cm(x), EQ), S("Колко е P(" + sd2[1] + ")?", a + " + " + num(x) + " + " + num(x) + " = " + cm(2 * x + a), "")] };
    return { key: "r" + x + "_" + a, fig: f, q: "ABCD е правоъгълник, " + sd2[0] + " = " + a + " cm, P(" + sd2[1] + ") = " + cm(2 * x + a) + ".", ask: "Колко са диагоналите?", fields: [F("AC", 2 * x), F("BD", 2 * x)], check: false, why: "Двете половинки са " + num(2 * x + a) + " − " + a + " = " + num(2 * x) + " cm. Те са равни ⇒ заедно правят цял диагонал: AC = BD = " + cm(2 * x) + ".", hints: ["Две половинки на диагонали правят един диагонал."], steps: [S("Колко са двете половинки заедно?", num(2 * x + a) + " − " + a + " = " + num(2 * x) + " cm", ""), S("Какви са те?", "равни", EQ), S("Колко е диагоналът?", "AC = BD = " + cm(2 * x), "")] };
  }
  // 2. Ъгли (задачата, зад. 5)
  function genAng(lv) {
    var x = ri(18, 42) + (lv === 2 ? pick([0, 0.5]) : 0), b = 2.6 * Math.tan(R(x)), f = function (m) { return rF(2.6, b, { ang: m, h: 210, at: { O: [0, -18] } }); };
    if (lv === 1) return { key: "a" + x, fig: f([["BDC", ORG, x + "°"]]), q: "Диагоналите на правоъгълника ABCD се пресичат в O. ∢BDC = " + x + "°.", ask: "Намери ∢AOB и ∢AOD.", fields: [F("∢AOB", 180 - 2 * x, "°"), F("∢AOD", 2 * x, "°")], check: false, why: "∢ABO = ∢BDC = " + x + "° (кръстни). AO = BO ⇒ ∢BAO = " + x + "°. ∢AOB = 180° − 2 · " + x + "° = " + (180 - 2 * x) + "°, ∢AOD = 180° − " + (180 - 2 * x) + "° = " + 2 * x + "°.", hints: ["∢ABD = ∢BDC (кръстни).", "△AOB е равнобедрен."], steps: [S("Колко е ∢ABO?", "∢ABO = ∢BDC = " + x + "°", "Кръстни при AB ∥ CD."), S("Какъв е △AOB?", "равнобедрен ⇒ ∢BAO = " + x + "°", "AO = BO."), S("Колко е ∢AOB?", "180° − 2 · " + x + "° = " + (180 - 2 * x) + "°", ""), S("Колко е ∢AOD?", "180° − " + (180 - 2 * x) + "° = " + 2 * x + "°", "Съседен на ∢AOB.")] };
    return { key: "b" + x, fig: f([["AOB", BLU, num(180 - 2 * x) + "°"]]), q: "Диагоналите на правоъгълника ABCD се пресичат в O. ∢AOB = " + num(180 - 2 * x) + "°.", ask: "Намери ∢CAB и ∢CAD.", fields: DM(x, "∢CAB =").concat(DM(90 - x, "∢CAD =")), check: false, why: "AO = BO ⇒ ∢CAB = (180° − " + num(180 - 2 * x) + "°) : 2 = " + dm(x) + ". ∢CAD = 90° − " + dm(x) + " = " + dm(90 - x) + ".", hints: ["△AOB е равнобедрен.", "∢DAB = 90°."], steps: [S("Какъв е △AOB?", "равнобедрен: AO = BO", EQ), S("Колко е ∢CAB?", "(180° − " + num(180 - 2 * x) + "°) : 2 = " + dm(x), ""), S("Колко е ∢CAD?", "90° − " + dm(x) + " = " + dm(90 - x), "∢DAB = 90°.")] };
  }
  // 3. С ъгъл 60° (задачата, зад. 6)
  function gen60(lv) {
    var x = ri(3, 14) + (lv === 2 ? pick([0, 0.5]) : 0), k = pick(lv === 1 ? [0, 1] : [1, 2, 3]), f = rF(2.6, 1.5, { ang: k === 0 || k === 1 ? [["BOC", ORG, "60°"]] : [], h: 200 }), s1 = S("Какъв е △BOC?", "равностранен: BC = BO = CO", "BO = CO и ъгъл 60°.");
    if (k === 0) return { key: "a" + x, fig: f, q: "Диагоналите на правоъгълника ABCD се пресичат в O, ∢BOC = 60°, BC = " + cm(x) + ".", ask: "Колко е AC?", fields: [F("AC", 2 * x)], check: false, why: "△BOC е равностранен ⇒ CO = BC = " + cm(x) + ". AC = 2 · " + num(x) + " = " + cm(2 * x) + ".", hints: ["Какъв е △BOC?"], steps: [s1, S("Колко е AC?", "2 · CO = " + cm(2 * x), "O е средата на AC.")] };
    if (k === 1) return { key: "b" + x, fig: f, q: "Диагоналите на правоъгълника ABCD се пресичат в O, ∢BOC = 60°, BD = " + cm(2 * x) + ".", ask: "Намери BC и ∢CAB.", fields: [F("BC", x), F("∢CAB", 30, "°")], check: false, why: "BO = CO = " + cm(x) + " и ∢BOC = 60° ⇒ △BOC е равностранен ⇒ BC = " + cm(x) + ". AC = 2 · BC ⇒ ∢CAB = 30°.", hints: ["Какъв е △BOC?", "BC = AC : 2 в правоъгълния △ABC."], steps: [s1, S("Колко е BC?", num(2 * x) + " : 2 = " + cm(x), ""), S("Колко е ∢CAB?", "BC = AC : 2 ⇒ 30°", "Катет, равен на половината хипотенуза.")] };
    if (k === 2) return { key: "c" + x, fig: rF(1.5, 2.6, { h: 270 }), q: "В правоъгълника ABCD ∢BAC = 2 · ∢ACB и AB = " + cm(x) + ".", ask: "Намери ∢ACB и диагонала.", fields: [F("∢ACB", 30, "°"), F("AC", 2 * x)], check: false, why: "2x + x = 90° ⇒ x = 30°. AB е срещу 30° ⇒ AC = 2 · " + num(x) + " = " + cm(2 * x) + ".", hints: ["△ABC е правоъгълен.", "Катет срещу 30°."], steps: [S("Какво уравнение получаваме?", "x + 2x = 90° ⇒ x = 30°", "Острите ъгли на △ABC."), S("Как са AB и AC?", "AB = AC : 2", "AB е срещу ∢ACB = 30°."), S("Колко е AC?", "2 · " + num(x) + " = " + cm(2 * x), "")] };
    return { key: "d" + x, fig: rF(2.6, 1.5, { ang: [["AOB", BLU, "120°"]], h: 200, at: { O: [0, -18] } }), q: "Диагоналите на правоъгълника ABCD се пресичат в O, ∢AOB = 120°, AD = " + cm(x) + ".", ask: "Намери AO и BD.", fields: [F("AO", x), F("BD", 2 * x)], check: false, why: "∢AOD = 180° − 120° = 60°, AO = DO ⇒ △AOD е равностранен ⇒ AO = AD = " + cm(x) + ". BD = AC = " + cm(2 * x) + ".", hints: ["Колко е ∢AOD?", "Какъв е △AOD?"], steps: [S("Колко е ∢AOD?", "180° − 120° = 60°", "Съседни ъгли."), S("Какъв е △AOD?", "равностранен ⇒ AO = AD = " + cm(x), "AO = DO и ъгъл 60°."), S("Колко е BD?", "2 · " + num(x) + " = " + cm(2 * x), "")] };
  }
  // 4. Разстояния и страни (зад. 3, 4 и 7)
  function genDist(lv) {
    if (lv === 1 && Math.random() < 0.5) { var b = ri(2, 12), W = { A: [0, 0], B: [2, 0], C: [2, 1], D: [0, 1], M: [1, 1] }; return { key: "m" + b, fig: pg(W, { seg: [["AM", RED], ["BM", RED]], right: ["AMB"], tick: [["AM", 1], ["BM", 1]], at: { M: [0, -14] }, h: 180 }), q: "В правоъгълника ABCD M е средата на CD, а △ABM е правоъгълен и равнобедрен. AB = " + 2 * b + " cm.", ask: "Намери BC и периметъра на ABCD.", fields: [F("BC", b), F("P", 6 * b)], check: false, why: "∢MAB = 45° ⇒ ∢DAM = 45° ⇒ AD = DM = " + 2 * b + " : 2 = " + b + " cm. P = 2(" + 2 * b + " + " + b + ") = " + 6 * b + " cm.", hints: ["Колко е ∢MAB? А ∢DAM?", "Какъв е △ADM?"], steps: [S("Колко е ∢MAB?", "45°", "△ABM е правоъгълен и равнобедрен."), S("Какъв е △ADM?", "∢DAM = 90° − 45° = 45° ⇒ AD = DM", "∢D = 90°."), S("Колко е BC?", "BC = AD = DM = " + 2 * b + " : 2 = " + b + " cm", "M е средата на CD."), S("Колко е периметърът?", "2 · (" + 2 * b + " + " + b + ") = " + 6 * b + " cm", "")] }; }
    var t = pick(PT), x = t[0], y = t[1]; if (Math.random() < 0.5) { x = t[1]; y = t[0]; } var P = rc(y, x); P.M = [y / 2, 0]; P.N = [y, x / 2]; var f = pg(P, { seg: [["AC", "#6B7385"], ["BD", "#6B7385"], ["OM", RED], ["ON", BLU]], right: ["OMB", "ONB"], at: { O: [-6, -14], M: [0, 18], N: [16, 0] }, h: 220 }), g = "Диагоналите на правоъгълника ABCD се пресичат в O. Разстоянията от O до AB и BC са OM = " + num(x / 2) + " cm и ON = " + num(y / 2) + " cm.", s = [S("На какво е равно OM?", "OM = BC : 2 ⇒ BC = " + x + " cm", "OMBN е правоъгълник, а N е средата на BC (△OBC е равнобедрен)."), S("А ON?", "ON = AB : 2 ⇒ AB = " + y + " cm", "")];
    if (lv === 1) return { key: "s" + x + "_" + y, fig: f, q: g, ask: "Намери BC и AB.", fields: [F("BC", x), F("AB", y)], check: false, why: "BC = 2 · OM = " + x + " cm, AB = 2 · ON = " + y + " cm.", wrong: "Внимавай: OM е перпендикулярна на AB, значи е половината от BC.", hints: ["OM е успоредна на BC."], steps: s };
    return { key: "S" + x + "_" + y, fig: f, q: g, ask: "Намери AB, BC и диагонала AC.", fields: [F("AB", y), F("BC", x), F("AC", t[2])], check: false, why: "AB = 2 · ON = " + y + " cm, BC = 2 · OM = " + x + " cm. AC² = " + y + "² + " + x + "² = " + t[2] * t[2] + " ⇒ AC = " + t[2] + " cm.", wrong: "OM ⊥ AB, значи OM е половината от BC.", hints: ["OM е половината от BC, ON — от AB.", "Диагоналът — с Питагоровата теорема."], steps: s.concat([S("Колко е AC?", "AC² = " + y + "² + " + x + "² = " + t[2] * t[2] + " ⇒ AC = " + t[2] + " cm", "Питагорова теорема за △ABC.")]) };
  }
  // 5. Хвани грешката
  var genProof = proof([
    { k: "1", prob: "ABCD е правоъгълник. Докажи, че AC = BD.", fig: function () { return rF(2.4, 1.4, { right: ["DAB", "ABC"], at: { O: [-900, 0] } }); }, L: [["BC = AD", "Какво знаем за страните?", "Срещуположни страни."], ["∢ABC = ∢BAD = 90°", "А за ъглите?", ""], ["AB = BA (обща)", "Коя страна е обща?", ""], ["⇒ △ABC ≅ △BAD (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AC = BD", "Кои страни са съответни?", "A ↔ B, C ↔ D."]],
      E: [[1, "∢ACB = ∢BDA = 90°", "Правите ъгли са при върховете на правоъгълника A и B."], [3, "⇒ △ABC ≅ △BAD (III признак)", "За третите страни AC и BD тепърва доказваме."], [4, "⇒ AC = AD", "На AC отговаря BD."]] },
    { k: "2", prob: "ABCD е успоредник с AC = BD. Докажи, че е правоъгълник.", fig: function () { return rF(2.4, 1.4, { at: { O: [-900, 0] } }); }, L: [["AC = BD, BC = AD", "Какво знаем?", "Условието и свойството на успоредника."], ["AB = BA (обща) ⇒ △ABC ≅ △BAD (III признак)", "Какво следва?", "Три страни."], ["⇒ ∢ABC = ∢BAD", "Кои ъгли са съответни?", "B ↔ A."], ["∢ABC + ∢BAD = 180° ⇒ ∢ABC = 90°", "Колко е сборът им?", "Прилежащи ъгли на успоредник."], ["⇒ ABCD е правоъгълник", "Какъв е изводът?", "Успоредник с прав ъгъл."]],
      E: [[1, "AB = BA (обща) ⇒ △ABC ≅ △BAD (II признак)", "Използвахме три страни — III признак."], [3, "∢ABC + ∢BAD = 90° ⇒ ∢ABC = 45°", "Прилежащите ъгли на успоредник имат сбор 180°."], [2, "⇒ ∢ABC = ∢ACB", "На ъгъла при B отговаря ъгълът при A."]] },
    { k: "3", prob: "Три от ъглите на ABCD са прави: ∢A = ∢B = ∢C = 90°. Докажи, че е правоъгълник.", fig: function () { return pg({ A: [0, 0], B: [2.4, 0], C: [2.4, 1.4], D: [0, 1.4] }, { right: ["DAB", "ABC", "BCD"] }); }, L: [["∢A = ∢B = ∢C = 90°", "Какво е дадено?", ""], ["∢A + ∢B = 180° ⇒ AD ∥ BC", "Какво дават ъглите при AB?", ""], ["∢B + ∢C = 180° ⇒ AB ∥ CD", "А при BC?", ""], ["⇒ ABCD е успоредник", "Какво следва?", "Определението."], ["∢A = 90° ⇒ ABCD е правоъгълник", "Какъв е изводът?", "Успоредник с прав ъгъл."]],
      E: [[1, "∢A + ∢B = 180° ⇒ AB ∥ CD", "∢A и ∢B са при страната AB ⇒ успоредни са AD и BC."], [2, "∢B + ∢C = 90° ⇒ AB ∥ CD", "90° + 90° = 180°."], [3, "⇒ ABCD е ромб", "Имаме две двойки успоредни страни — успоредник. За равни страни нищо не знаем."]] }
  ]);
  var MG = { genDiag: genDiag, genAng: genAng, gen60: gen60, genDist: genDist, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 125", title: "Правоъгълник", color: "#1E9E6A",
    introRule: "<b>Правоъгълник</b> — успоредник с прав ъгъл. Има всички свойства на успоредника и още едно: <b>диагоналите му са равни</b>. Затова AO = BO = CO = DO и диагоналите го делят на четири <b>равнобедрени</b> триъгълника. <b>Признаци:</b> три прави ъгъла; или успоредник с равни диагонали.",
    levels: [["основно", "цели числа"], ["като в учебника", "минути, ъгъл 60°, диагонал с Питагоровата теорема"]],
    cards: [{ title: "Диагоналите", n: 3, kind: "inputs", gen: "genDiag", rule: "AC = BD, а половинките са и четирите равни." }, { title: "Ъгли при диагоналите", n: 3, kind: "inputs", gen: "genAng", rule: "△AOB и △BOC са равнобедрени." }, { title: "Когато има 60°", n: 3, kind: "inputs", gen: "gen60", rule: "Равнобедрен триъгълник с ъгъл 60° е равностранен." },
      { title: "Разстояния и страни", n: 3, kind: "inputs", gen: "genDist", rule: "Разстоянието от O до AB е половината от BC." }, { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Успоредник + прав ъгъл = правоъгълник." }],
    printLead: "Намери търсеното.", print: sheet([genDiag, genAng, gen60, genDist], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
