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
  // Урок 128 „Квадрат“ (стр. 90–91)
  function sq(extra) { var P = { A: [0, 0], B: [1, 0], C: [1, 1], D: [0, 1] }; for (var k in extra || {}) P[k] = extra[k]; return P; }
  function sF(extra, o) { o = o || {}; o.h = o.h || 210; return pg(sq(extra), o); }
  var EQ = "Диагоналите на квадрата са равни, перпендикулярни и се разполовяват.";
  // 1. Център, страна, периметър, лице
  function genCen(lv) {
    var m = ri(2, 12) + (lv === 2 ? 0.5 : 0), a = 2 * m, k = pick([0, 1, 2]), f = sF({ O: [0.5, 0.5], H: [0.5, 0] }, { seg: [["OH", RED]], right: ["OHB"], at: { O: [0, -12], H: [0, 18] }, dots: ["O"] }), c = S("Как са разстоянието и страната?", "разстоянието от O до страната е a : 2", "O е по средата между срещуположните страни.");
    if (k === 0) return { key: "a" + m, fig: f, q: "Разстоянието от центъра O на квадрат до страната му е " + cm(m) + ".", ask: "Намери периметъра и лицето.", fields: [F("P", 4 * a), F("S", a * a, "cm²")], check: false, why: "a = 2 · " + num(m) + " = " + a + " cm. P = 4 · " + a + " = " + 4 * a + " cm, S = " + a + "² = " + a * a + " cm².", hints: ["Колко е страната?"], steps: [c, S("Колко е страната?", "2 · " + num(m) + " = " + a + " cm", ""), S("Колко е периметърът?", "4 · " + a + " = " + 4 * a + " cm", ""), S("Колко е лицето?", a + "² = " + a * a + " cm²", "")] };
    if (k === 1) return { key: "b" + m, fig: f, q: "Лицето на квадрат е " + a * a + " cm².", ask: "Намери страната и разстоянието от центъра до нея.", fields: [F("a", a), F("OH", m)], check: false, why: "a² = " + a * a + " ⇒ a = " + a + " cm. OH = " + a + " : 2 = " + cm(m) + ".", hints: ["Кое число на квадрат дава " + a * a + "?"], steps: [S("Колко е страната?", "a² = " + a * a + " ⇒ a = " + a + " cm", ""), c, S("Колко е OH?", a + " : 2 = " + cm(m), "")] };
    return { key: "c" + m, fig: f, q: "Периметърът на квадрат е " + 4 * a + " cm.", ask: "Намери лицето и разстоянието от центъра до страната.", fields: [F("S", a * a, "cm²"), F("OH", m)], check: false, why: "a = " + 4 * a + " : 4 = " + a + " cm. S = " + a + "² = " + a * a + " cm², OH = " + a + " : 2 = " + cm(m) + ".", hints: ["Първо страната."], steps: [S("Колко е страната?", 4 * a + " : 4 = " + a + " cm", ""), S("Колко е лицето?", a + "² = " + a * a + " cm²", ""), c, S("Колко е OH?", a + " : 2 = " + cm(m), "")] };
  }
  // 2. Лице чрез диагонала
  function genDiag(lv) {
    var k = pick(lv === 1 ? [0, 1] : [2, 3]), x = ri(2, 11), f = sF({ O: [0.5, 0.5] }, { seg: [["AC", RED], ["BD", BLU]], at: { O: [0, 22] } });
    if (k === 0) return { key: "a" + x, fig: f, q: "Диагоналът на квадрат е " + 2 * x + " cm.", ask: "Колко е лицето му?", fields: [F("S", 2 * x * x, "cm²")], check: false, why: "S = d² : 2 = " + 4 * x * x + " : 2 = " + 2 * x * x + " cm².", hints: ["Квадратът е ромб: S = d₁ · d₂ : 2."], steps: [S("Коя формула ползваме?", "S = d · d : 2", "Квадратът е ромб с равни диагонали."), S("Колко е лицето?", 2 * x + "² : 2 = " + 2 * x * x + " cm²", "")] };
    if (k === 1) return { key: "b" + x, fig: f, q: "Диагоналите на квадрата ABCD се пресичат в O, AO = " + x + " cm.", ask: "Намери BD и лицето на ABCD.", fields: [F("BD", 2 * x), F("S", 2 * x * x, "cm²")], check: false, why: "BD = AC = 2 · " + x + " = " + 2 * x + " cm. S = " + 2 * x + "² : 2 = " + 2 * x * x + " cm².", hints: ["AC = BD.", "S = d² : 2."], steps: [S("Колко е BD?", "BD = AC = 2 · " + x + " = " + 2 * x + " cm", EQ), S("Колко е лицето?", 2 * x + "² : 2 = " + 2 * x * x + " cm²", "")] };
    if (k === 2) return { key: "c" + x, fig: f, q: "Лицето на квадрат е " + 2 * x * x + " cm².", ask: "Намери диагонала и разстоянието от центъра до върховете.", fields: [F("d", 2 * x), F("AO", x)], check: false, why: "d² = 2 · " + 2 * x * x + " = " + 4 * x * x + " ⇒ d = " + 2 * x + " cm. AO = " + x + " cm.", hints: ["S = d² : 2 ⇒ d² = 2S."], steps: [S("Колко е d²?", "2 · " + 2 * x * x + " = " + 4 * x * x, "От S = d² : 2."), S("Колко е диагоналът?", "d = " + 2 * x + " cm", ""), S("Колко е AO?", 2 * x + " : 2 = " + x + " cm", "O е средата на диагонала.")] };
    var t = pick([[8, 6], [10, 8], [12, 10], [18, 14], [20, 16], [14, 12], [14, 10], [16, 12]]), d = t[0], e = t[1], r = e / d, u = (1 - Math.sqrt(2 * r * r - 1)) / 2, W = (d * d - e * e) / 2, s1 = d * d / 2, s3 = e * e / 2;
    return { key: "m" + d + "_" + e, fig: sF({ M: [u, 0], N: [1, u], P: [1 - u, 1], Q: [0, 1 - u] }, { seg: [["MN", RED], ["NP", RED], ["PQ", RED], ["MQ", RED]], h: 230, at: { M: [0, 18], N: [16, 0], P: [0, -14], Q: [-16, 0] } }), q: "MNPQ е квадрат, чиито върхове лежат на страните на квадрата ABCD. AC = " + d + " cm, MP = " + e + " cm.", ask: "Намери лицето на частта от ABCD извън MNPQ и лицето на △DPQ.", fields: [F("извън MNPQ", W, "cm²"), { label: "S(DPQ) =", val: W / 4, after: "cm²" }], check: false, why: "S(ABCD) = " + d * d + " : 2 = " + num(s1) + " cm², S(MNPQ) = " + e * e + " : 2 = " + num(s3) + " cm². Разликата е " + num(W) + " cm². Тя е от 4 еднакви триъгълника ⇒ S(DPQ) = " + num(W) + " : 4 = " + numb(W / 4) + " cm².", hints: ["S = d² : 2 за двата квадрата.", "Четирите триъгълника са еднакви."],
      steps: [S("Колко е S(ABCD)?", d + "² : 2 = " + num(s1) + " cm²", "S = d² : 2."), S("Колко е S(MNPQ)?", e + "² : 2 = " + num(s3) + " cm²", ""), S("Колко е разликата?", num(s1) + " − " + num(s3) + " = " + num(W) + " cm²", ""), S("Колко е S(DPQ)?", num(W) + " : 4 = " + numb(W / 4) + " cm²", "Четирите правоъгълни триъгълника са еднакви.")] };
  }
  function numb(v) { return num(Math.round(v * 1000) / 1000); }
  // 3. Ъгли
  function genAng(lv) {
    var h = Math.sqrt(3) / 2, k = pick(lv === 1 ? [0, 0, 1, 1, 2] : [3, 4, 5, 6, 6, 6]), x = ri(10, 35);
    if (k === 0) return { key: "a" + x, fig: sF({ M: [1, Math.tan(R(x))] }, { seg: [["AC", BLU], ["AM", RED]], at: { M: [16, 0] }, ang: [["BAM", ORG, x < 18 ? "" : x + "°", 40]] }), q: "ABCD е квадрат. M е на BC и ∢BAM = " + x + "°.", ask: "Намери ∢MAC и ∢AMB.", fields: [F("∢MAC", 45 - x, "°"), F("∢AMB", 90 - x, "°")], check: false, why: "∢BAC = 45° ⇒ ∢MAC = 45° − " + x + "° = " + (45 - x) + "°. ∢B = 90° ⇒ ∢AMB = 90° − " + x + "° = " + (90 - x) + "°.", hints: ["Колко е ∢BAC?", "△ABM е правоъгълен."], steps: [S("Колко е ∢BAC?", "45°", "Диагоналът разполовява правия ъгъл."), S("Колко е ∢MAC?", "45° − " + x + "° = " + (45 - x) + "°", ""), S("Колко е ∢AMB?", "90° − " + x + "° = " + (90 - x) + "°", "△ABM е правоъгълен.")] };
    if (k === 1) return { key: "b" + x, fig: sF({ M: [Math.tan(R(x)), 0] }, { seg: [["BD", BLU], ["DM", RED]], at: { M: [0, 18] }, ang: [["ADM", ORG, x < 24 ? "" : x + "°", 40]] }), q: "ABCD е квадрат. M е на AB и ∢ADM = " + x + "°.", ask: "Намери ∢MDB и ∢DMB.", fields: [F("∢MDB", 45 - x, "°"), F("∢DMB", 90 + x, "°")], check: false, why: "∢ADB = 45° ⇒ ∢MDB = " + (45 - x) + "°. ∢DMB е външен за △AMD: 90° + " + x + "° = " + (90 + x) + "°.", hints: ["Колко е ∢ADB?", "∢DMB е външен ъгъл на △AMD."], steps: [S("Колко е ∢ADB?", "45°", "Диагоналът е ъглополовяща."), S("Колко е ∢MDB?", "45° − " + x + "° = " + (45 - x) + "°", ""), S("Колко е ∢DMB?", "90° + " + x + "° = " + (90 + x) + "°", "Външен ъгъл на △AMD.")] };
    var inn = sF({ M: [0.5, h] }, { seg: [["AM", RED], ["BM", RED], ["DM", BLU], ["CM", BLU]], at: { M: [0, 24] }, h: 230 }), out = sF({ M: [0.5, -h] }, { seg: [["AM", RED], ["BM", RED], ["DM", BLU]], h: 260 });
    if (k === 2) return { key: "c", fig: inn, q: "ABCD е квадрат, а △ABM е равностранен и M е вътре в квадрата.", ask: "Намери ∢DAM и ∢ADM.", fields: [F("∢DAM", 30, "°"), F("∢ADM", 75, "°")], check: false, why: "∢DAM = 90° − 60° = 30°. AD = AB = AM ⇒ ∢ADM = (180° − 30°) : 2 = 75°.", hints: ["∢BAM = 60°.", "Какъв е △ADM?"], steps: [S("Колко е ∢DAM?", "90° − 60° = 30°", ""), S("Какъв е △ADM?", "равнобедрен: AD = AM", "AD = AB = AM."), S("Колко е ∢ADM?", "(180° − 30°) : 2 = 75°", "")] };
    if (k === 3) return { key: "d", fig: inn, q: "ABCD е квадрат, а △ABM е равностранен и M е вътре в квадрата.", ask: "Намери ∢MDC и ∢DMC.", fields: [F("∢MDC", 15, "°"), F("∢DMC", 150, "°")], check: false, why: "∢DAM = 30°, AD = AM ⇒ ∢ADM = 75° ⇒ ∢MDC = 15°. Така и ∢MCD = 15° ⇒ ∢DMC = 150°.", hints: ["Намери ∢ADM.", "△DMC е равнобедрен."], steps: [S("Колко е ∢ADM?", "∢DAM = 30°, AD = AM ⇒ 75°", ""), S("Колко е ∢MDC?", "90° − 75° = 15°", ""), S("Колко е ∢DMC?", "180° − 2 · 15° = 150°", "По същия начин ∢MCD = 15°.")] };
    if (k === 4) return { key: "e", fig: out, q: "ABCD е квадрат, а △ABM е равностранен и M е извън квадрата.", ask: "Намери ∢DAM и ∢ADM.", fields: [F("∢DAM", 150, "°"), F("∢ADM", 15, "°")], check: false, why: "∢DAM = 90° + 60° = 150°. AD = AM ⇒ ∢ADM = (180° − 150°) : 2 = 15°.", hints: ["∢DAM = ∢DAB + ∢BAM.", "Какъв е △ADM?"], steps: [S("Колко е ∢DAM?", "90° + 60° = 150°", ""), S("Какъв е △ADM?", "равнобедрен: AD = AM", "AD = AB = AM."), S("Колко е ∢ADM?", "(180° − 150°) : 2 = 15°", "")] };
    if (k === 5) return { key: "f", fig: sF({ E: [Math.SQRT1_2, Math.SQRT1_2] }, { seg: [["AC", BLU], ["BE", RED]], at: { E: [-6, -16] }, tick: [["AB", 1], ["AE", 1]] }), q: "ABCD е квадрат. E е на диагонала AC и AE = AB.", ask: "Намери ∢ABE и ∢EBC.", fields: DM(67.5, "∢ABE =").concat(DM(22.5, "∢EBC =")), check: false, why: "∢BAE = 45°, AB = AE ⇒ ∢ABE = (180° − 45°) : 2 = 67°30′. ∢EBC = 90° − 67°30′ = 22°30′.", hints: ["Колко е ∢BAE?", "△ABE е равнобедрен."], steps: [S("Колко е ∢BAE?", "45°", "Диагоналът е ъглополовяща."), S("Колко е ∢ABE?", "(180° − 45°) : 2 = 67°30′", "AB = AE."), S("Колко е ∢EBC?", "90° − 67°30′ = 22°30′", "")] };
    var t = Math.tan(R(x)), pt = [t / (1 + t), t / (1 + t)];
    return { key: "g" + x, fig: sF({ P: pt }, { seg: [["AC", BLU], ["BP", RED], ["DP", RED]], at: { P: [-4, -14] }, ang: [["ABP", ORG, x + "°", 36]] }), q: "ABCD е квадрат. P е на диагонала AC и ∢ABP = " + x + "°.", ask: "Намери ∢APB и ∢PDC.", fields: [F("∢APB", 135 - x, "°"), F("∢PDC", 90 - x, "°")], check: false, why: "∢BAP = 45° ⇒ ∢APB = 180° − 45° − " + x + "° = " + (135 - x) + "°. △ABP ≅ △ADP (I признак) ⇒ ∢ADP = " + x + "° ⇒ ∢PDC = " + (90 - x) + "°.", hints: ["∢BAP = ∢DAP = 45°.", "Сравни △ABP и △ADP."], steps: [S("Колко е ∢APB?", "180° − 45° − " + x + "° = " + (135 - x) + "°", "∢BAP = 45°."), S("Кои триъгълници са еднакви?", "△ABP ≅ △ADP (I признак)", "AB = AD, AP — обща, ∢BAP = ∢DAP."), S("Колко е ∢PDC?", "90° − " + x + "° = " + (90 - x) + "°", "∢ADP = ∢ABP = " + x + "°.")] };
  }
  // 4. Квадрат ли е?
  var genIs = judge([
    ["ABCD е правоъгълник и AB = BC.", 0, "Правоъгълник с равни съседни страни е квадрат."],
    ["ABCD е ромб и ∢A = 90°.", 0, "Ромб с прав ъгъл е квадрат."],
    ["ABCD е ромб и AC = BD.", 0, "Успоредник с равни диагонали е правоъгълник, а е и ромб."],
    ["ABCD е правоъгълник и AC ⊥ BD.", 0, "Успоредник с перпендикулярни диагонали е ромб, а е и правоъгълник."],
    ["ABCD е успоредник и AC ⊥ BD.", 1, "Перпендикулярните диагонали дават само ромб."],
    ["ABCD е успоредник и AC = BD.", 2, "Равните диагонали дават само правоъгълник."],
    ["AB = BC = CD = DA.", 1, "Четири равни страни дават ромб. Ъглите може да не са прави."],
    ["∢A = ∢B = ∢C = 90°.", 2, "Три прави ъгъла дават правоъгълник. Страните може да са различни."],
    ["ABCD е успоредник, AC = BD и AC ⊥ BD.", 0, "Равни диагонали ⇒ правоъгълник; перпендикулярни ⇒ ромб. Двете заедно — квадрат."],
    ["AO = BO = CO = DO, където O е пресечната точка на диагоналите.", 2, "Диагоналите се разполовяват и са равни ⇒ правоъгълник.", 2],
    ["AO = BO = CO = DO и AB = BC, където O е пресечната точка на диагоналите.", 0, "Правоъгълник с равни съседни страни.", 2],
    ["ABCD е правоъгълник и AC разполовява ∢A.", 0, "Диагонал — ъглополовяща ⇒ ромб, а е и правоъгълник.", 2],
    ["ABCD е ромб и ∢ABD = 45°.", 0, "∢ABC = 2 · 45° = 90° ⇒ ромб с прав ъгъл.", 2],
    ["ABCD е успоредник и BD разполовява ∢B.", 1, "Диагонал — ъглополовяща ⇒ само ромб.", 2]
  ], ["квадрат е", "ромб е, но не следва, че е квадрат", "правоъгълник е, но не следва, че е квадрат"], "Какво следва за ABCD?", "Квадратът трябва да е и правоъгълник, и ромб. Провери и двете.");
  // 5. Хвани грешката
  var genProof = proof([
    { k: "1", prob: "ABCD е ромб с AC = BD. Докажи, че е квадрат.", fig: function () { return sF({}, { seg: [["AC", RED], ["BD", BLU]] }); }, L: [["ABCD е ромб ⇒ ABCD е успоредник", "Какво следва от ромб?", "Ромбът е вид успоредник."], ["AC = BD ⇒ ABCD е правоъгълник", "Какво дават равните диагонали?", "Признак за правоъгълник."], ["⇒ ∢A = 90°", "Какво следва за ъглите?", ""], ["AB = BC (страни на ромб)", "А за страните?", ""], ["⇒ ABCD е квадрат", "Какъв е изводът?", "Правоъгълник с равни съседни страни."]],
      E: [[1, "AC = BD ⇒ AC ⊥ BD", "Диагоналите на всеки ромб са перпендикулярни. Равенството им дава правоъгълник."], [2, "⇒ ∢A = 60°", "Ъглите на правоъгълник са прави."], [3, "AB = AC (страни на ромб)", "AC е диагонал, а не страна."]] },
    { k: "2", prob: "ABCD е квадрат и AM = BN = CP = DQ. Докажи, че MNPQ е квадрат.", fig: function () { return sF({ M: [0.3, 0], N: [1, 0.3], P: [0.7, 1], Q: [0, 0.7] }, { seg: [["MN", RED], ["NP", RED], ["PQ", RED], ["MQ", RED]], h: 230, at: { M: [0, 18], N: [16, 0], P: [0, -14], Q: [-16, 0] } }); }, L: [["AQ = AD − DQ, BM = AB − AM ⇒ AQ = BM", "Кои отсечки са равни?", "От равни страни вадим равни отсечки."], ["AM = BN, ∢A = ∢B = 90° ⇒ △AMQ ≅ △BNM (I признак)", "Кои триъгълници са еднакви?", "Два катета и правият ъгъл между тях."], ["⇒ QM = MN и ∢AQM = ∢BMN", "Какво следва?", "Съответни елементи."], ["∢AMQ + ∢BMN = ∢AMQ + ∢AQM = 90°", "Колко е сборът при M?", "Острите ъгли на △AMQ."], ["⇒ ∢QMN = 180° − 90° = 90°", "Колко е ∢QMN?", "∢AMB е изправен."], ["Така и за другите върхове ⇒ MNPQ е квадрат", "Какъв е изводът?", "Равни страни и прави ъгли."]],
      E: [[1, "AM = BN, ∢A = ∢B = 90° ⇒ △AMQ ≅ △BNM (III признак)", "За хипотенузите още нищо не знаем. I признак."], [3, "∢AMQ + ∢BMN = 180°", "∢BMN = ∢AQM, а острите ъгли на △AMQ имат сбор 90°."], [2, "⇒ QM = MN и ∢AQM = ∢BNM", "На ъгъла при Q отговаря ъгълът при M."]] },
    { k: "3", prob: "ABCD е правоъгълник с AC ⊥ BD. Докажи, че е квадрат.", fig: function () { return sF({ O: [0.5, 0.5] }, { seg: [["AC", RED], ["BD", BLU]], right: ["AOB"], at: { O: [0, -14] } }); }, L: [["BO = DO", "Какво знаем за диагоналите?", "Разполовяват се."], ["∢AOB = ∢AOD = 90°", "Какво дава AC ⊥ BD?", ""], ["AO = AO (обща) ⇒ △ABO ≅ △ADO (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AB = AD", "Кои страни са съответни?", ""], ["⇒ ABCD е квадрат", "Какъв е изводът?", "Правоъгълник с равни съседни страни."]],
      E: [[2, "AO = AO (обща) ⇒ △ABO ≅ △ADO (II признак)", "Имаме две страни и ъгъла между тях — I признак."], [3, "⇒ AB = CD", "На AB отговаря AD. AB = CD важи за всеки правоъгълник."], [1, "∢AOB = ∢AOD = 45°", "Перпендикулярните прави образуват ъгли от 90°."]] }
  ]);
  var MG = { genCen: genCen, genDiag: genDiag, genAng: genAng, genIs: genIs, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 128", title: "Квадрат", color: "#2F6FDB",
    introRule: "<b>Квадрат</b> — правоъгълник с равни съседни страни. Той е и <b>правоъгълник</b>, и <b>ромб</b>, затова има свойствата и на двата: диагоналите са <b>равни</b>, <b>перпендикулярни</b>, разполовяват се и сключват <b>45°</b> със страните. Лице: S = a² или <b>S = d² : 2</b>.",
    levels: [["основно", "цели числа"], ["като в учебника", "вписан квадрат, равностранен триъгълник, минути"]],
    cards: [{ title: "Център и страна", n: 3, kind: "inputs", gen: "genCen", rule: "Разстоянието от центъра до страната е a : 2." }, { title: "Лице чрез диагонала", n: 3, kind: "inputs", gen: "genDiag", rule: "S = d² : 2." }, { title: "Ъгли", n: 3, kind: "inputs", gen: "genAng", rule: "Диагоналът прави 45° със страната." },
      { title: "Квадрат ли е?", n: 3, kind: "quiz", gen: "genIs", rule: "Квадрат = правоъгълник + ромб." }, { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Всеки ред следва от предишните." }],
    printLead: "Намери търсеното.", print: sheet([genCen, genDiag, genAng], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
