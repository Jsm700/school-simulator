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
  // Урок 123 „Свойства на ъглите на успоредника“ (стр. 82–83)
  function kx(k) { return k === 1 ? "x" : k + "x"; }
  function two2(a, w, why, st, hints, key) { return { key: key, q: w, ask: "Намери острия и тъпия ъгъл.", fields: [{ label: "остър:", val: a, after: "°" }, { label: "тъп:", val: 180 - a, after: "°" }], check: false, why: why + " Ъглите са " + num(a) + "°, " + num(180 - a) + "°, " + num(a) + "°, " + num(180 - a) + "°.", hints: hints, steps: st.concat([S("Колко са ъглите?", num(a) + "°, " + num(180 - a) + "°, " + num(a) + "°, " + num(180 - a) + "°", "Срещуположните са равни.")]) }; }
  var N1 = "Прилежащите ъгли имат сбор 180°.", N2 = "Срещуположните ъгли са равни.";
  // 1. Ъглите (зад. 2 и 5; урок 124, зад. 3)
  function genAng(lv) {
    var k = pick(lv === 1 ? ["one", "times", "sum"] : ["diff", "ratio", "sum", "sum3", "less"]), a = ri(35, 85), d, r, x;
    if (k === "one") { var ob = Math.random() < 0.5; return two2(a, "Един от ъглите на успоредник е " + (ob ? 180 - a : a) + "°.", "180° − " + (ob ? 180 - a : a) + "° = " + (ob ? a : 180 - a) + "°.", [S("Колко е прилежащият му ъгъл?", "180° − " + (ob ? 180 - a : a) + "° = " + (ob ? a : 180 - a) + "°", N1)], [N1], "o" + a + ob); }
    if (k === "times") { x = pick([2, 3, 4, 5, 8]); a = 180 / (x + 1); return two2(a, "Един от ъглите на успоредник е " + x + " пъти по-голям от друг.", "x + " + x + "x = 180° ⇒ x = " + a + "°.", [S("Кои ъгли са различни?", "прилежащите", N2), S("Какво уравнение получаваме?", (x + 1) + "x = 180° ⇒ x = " + a + "°", N1)], ["Равните ъгли са срещуположни — тук говорим за прилежащи.", "x + " + x + "x = 180°."], "t" + x); }
    if (k === "sum") { var o2 = Math.random() < 0.5 ? a : 180 - a; return two2(a, "Сборът на два от ъглите на успоредник е " + 2 * o2 + "°.", "Сборът не е 180° ⇒ ъглите са срещуположни, значи равни: " + 2 * o2 + "° : 2 = " + o2 + "°. Другият: " + (180 - o2) + "°.", [S("Прилежащи ли са тези ъгли?", "не — " + 2 * o2 + "° ≠ 180°", N1), S("Колко е всеки от тях?", 2 * o2 + "° : 2 = " + o2 + "°", "Срещуположни са, значи са равни."), S("Колко е прилежащият?", "180° − " + o2 + "° = " + (180 - o2) + "°", "")], ["Прилежащите имат сбор 180°. Тези прилежащи ли са?", N2], "s" + o2); }
    if (k === "diff" || k === "less") { d = 2 * ri(3, 40); a = 90 - d / 2; return two2(a, k === "diff" ? "Разликата на два от ъглите на успоредник е " + d + "°." : "Един от ъглите на успоредник е с " + d + "° по-малък от друг.", "x + x + " + d + "° = 180° ⇒ x = " + num(a) + "°.", [S("Как изразяваме ъглите?", "x и x + " + d + "°", "Различни са прилежащите ъгли."), S("Какво уравнение получаваме?", "2x + " + d + "° = 180° ⇒ x = " + num(a) + "°", N1)], [N1, "x + (x + " + d + "°) = 180°."], "d" + d); }
    if (k === "ratio") { r = pick([[4, 5], [1, 4], [2, 7], [1, 2], [7, 8], [2, 3], [5, 7], [1, 5], [7, 11]]); x = 180 / (r[0] + r[1]); a = r[0] * x; return two2(a, "Два от ъглите на успоредник се отнасят както " + r.join(" : ") + ".", kx(r[0]) + " + " + r[1] + "x = 180° ⇒ x = " + num(x) + "°.", [S("Как изразяваме ъглите?", kx(r[0]) + " и " + kx(r[1]) + "", "Различни са прилежащите."), S("Какво уравнение получаваме?", (r[0] + r[1]) + "x = 180° ⇒ x = " + num(x) + "°", N1)], [N1], "r" + r); }
    var s3 = 360 - a; if (Math.random() < 0.5) s3 = 180 + a; var last = 360 - s3; return two2(a, "Сборът на три от ъглите на успоредник е " + s3 + "°.", "Четвъртият е 360° − " + s3 + "° = " + last + "°. Прилежащият му е " + (180 - last) + "°.", [S("Колко е четвъртият ъгъл?", "360° − " + s3 + "° = " + last + "°", "Сборът на ъглите в четириъгълник е 360°."), S("Колко е прилежащият му?", "180° − " + last + "° = " + (180 - last) + "°", N1)], ["Сборът на четирите е 360°."], "q" + s3);
  }
  // 2. Успоредник ли е? (зад. 1, 3, 4 и 7)
  function genIs(lv) {
    if (lv === 2 && Math.random() < 0.4) { var u = ri(30, 85), kk = ri(0, 2), v = kk === 0 ? 180 - u : kk === 1 ? u : pick([ri(95, 170), ri(20, 89)]), O2 = ["може, но не е сигурно", "не, не може"]; if (kk === 2 && (v === u || u + v === 180)) return genIs(lv); var c2 = kk < 2 ? 0 : 1, wy = kk === 0 ? "Сборът им е 180°: може да са прилежащи ъгли на успоредник. Но за другите два ъгъла не знаем нищо, може да е и трапец." : kk === 1 ? "Равни са: може да са срещуположни. Но за другите два не знаем нищо." : "Не са нито равни, нито със сбор 180°. В успоредник всеки два ъгъла са или равни, или със сбор 180°."; var t2 = Q("b" + u + "_" + v, "Два от ъглите на четириъгълник са " + u + "° и " + v + "°.", O2[c2], [], wy, { ask: "Успоредник ли е той?", wrong: "Какви може да са два ъгъла на успоредник? И стигат ли само два ъгъла, за да сме сигурни?", steps: [S("Какви са всеки два ъгъла в успоредник?", "равни или със сбор 180°", ""), S("А тези два?", u + "° и " + v + "°: " + (kk === 0 ? "сбор 180°" : kk === 1 ? "равни" : "нито едното, нито другото"), ""), S("Какъв е изводът?", O2[c2], wy)] }); t2.opts = ["да, сигурно е"].concat(O2); return t2; }
    var a = ri(35, 80), k = pick([0, 0, 1, 2]), A = Math.random() < 0.5 ? a : 180 - a, B = k === 2 ? 180 - A + pick([10, -10, 15]) : 180 - A, C = k === 1 ? A + pick([10, -10, 20]) : A, D = 360 - A - B - C, O = ["да", "не, защото ∢A ≠ ∢C", "не, защото ∢B ≠ ∢D"]; if (k === 2 && B === D) return genIs(lv);
    var t = Q("a" + A + "_" + B + "_" + C, "В ABCD ∢A = " + A + "°, ∢B = " + B + "°, ∢C = " + C + "°.", O[k], [], "∢D = 360° − " + A + "° − " + B + "° − " + C + "° = " + D + "°. " + (k === 0 ? "∢A = ∢C и ∢B = ∢D ⇒ успоредник." : O[k].replace("не, защото ", "") + " ⇒ не е успоредник."), { ask: "Успоредник ли е?", wrong: "Намери ∢D и сравни срещуположните ъгли.", steps: [S("Колко е ∢D?", "360° − (" + A + "° + " + B + "° + " + C + "°) = " + D + "°", "Сбор на ъглите в четириъгълник."), S("Сравни срещуположните ъгли.", "∢A = " + A + "°, ∢C = " + C + "°;  ∢B = " + B + "°, ∢D = " + D + "°", ""), S("Какъв е изводът?", O[k], "Срещуположните ъгли трябва да са два по два равни.")] }); t.opts = O; return t;
  }
  // 3. Ъгъл между височините (задача 1, зад. 6; урок 124, зад. 1)
  function genH(lv) {
    var a = ri(50, 75), P = par(2.3, 1.7, a), rv = lv === 2 && Math.random() < 0.6;
    if (lv === 2 && Math.random() < 0.45) { P = par(2, 1.7, a); P.P = [0, P.D[1]]; P.Q = ftq(P.A, P.B, P.C); return { key: "q" + a, fig: pg(P, { seg: [["AP", RED], ["AQ", RED], ["PD", null, true], ["BQ", null, true]], right: ["APC", "AQB"], at: { P: [-12, -10], Q: [14, 8] }, h: 250 }), q: "AP и AQ са височини от острия ъгъл A на успоредника ABCD към правите DC и BC. ∢PAQ = " + (180 - a) + "°.", ask: "Намери ∢BAD и ∢ABC.", fields: [F("∢BAD", a, "°"), F("∢ABC", 180 - a, "°")], check: false, why: "В четириъгълника APCQ: ∢P = ∢Q = 90° ⇒ ∢C = 360° − 180° − " + (180 - a) + "° = " + a + "°. ∢BAD = ∢C = " + a + "°, ∢ABC = " + (180 - a) + "°. Ъгълът между височините от острия ъгъл е равен на тъпия.", hints: ["Виж четириъгълника APCQ.", "∢BAD = ∢BCD."], steps: [S("Кой четириъгълник има два прави ъгъла?", "APCQ", "При P и Q."), S("Колко е ∢C?", "360° − 90° − 90° − " + (180 - a) + "° = " + a + "°", ""), S("Колко са ъглите на успоредника?", "∢BAD = " + a + "°,  ∢ABC = " + (180 - a) + "°", N2)] }; }
    P.H = [P.D[0], 0]; P.P = ftq(P.D, P.B, P.C); var f = pg(P, { seg: [["DH", RED], ["DP", RED]], right: ["DHB", "DPB"], ang: rv ? [["HDP", BLU]] : [["BAD", ORG, a + "°"]], at: { H: [0, 18], P: [16, 6] }, h: 220 });
    if (rv) return { key: "r" + a, fig: f, q: "DH и DP са височини от тъпия ъгъл D на успоредника ABCD. ∢HDP = " + a + "°.", ask: "Намери ∢ABC и ∢BAD.", fields: [F("∢ABC", 180 - a, "°"), F("∢BAD", a, "°")], check: false, why: "В HBPD: ∢B = 360° − 90° − 90° − " + a + "° = " + (180 - a) + "°. ∢BAD = 180° − " + (180 - a) + "° = " + a + "°.", hints: ["Виж четириъгълника HBPD."], steps: [S("Кой четириъгълник има два прави ъгъла?", "HBPD", ""), S("Колко е ∢ABC?", "360° − 180° − " + a + "° = " + (180 - a) + "°", "Сбор на ъглите в HBPD."), S("Колко е ∢BAD?", "180° − " + (180 - a) + "° = " + a + "°", N1)] };
    return { key: "h" + a, fig: f, q: "DH и DP са височини в успоредника ABCD, ∢BAD = " + a + "°.", ask: "Намери ∢ABC и ∢HDP.", fields: [F("∢ABC", 180 - a, "°"), F("∢HDP", a, "°")], check: false, why: "∢ABC = 180° − " + a + "° = " + (180 - a) + "°. В HBPD: ∢HDP = 360° − 90° − 90° − " + (180 - a) + "° = " + a + "°. Равен е на острия ъгъл.", hints: ["∢ABC е прилежащ на ∢BAD.", "Сборът на ъглите в HBPD е 360°."], steps: [S("Колко е ∢ABC?", "180° − " + a + "° = " + (180 - a) + "°", N1), S("Какви са ъглите при H и P?", "по 90°", "DH и DP са височини."), S("Колко е ∢HDP?", "360° − 90° − 90° − " + (180 - a) + "° = " + a + "°", "Сбор на ъглите в HBPD.")] };
  }
  // 4. С диагонал (зад. 8; урок 124, зад. 2)
  function genD(lv) {
    var x = ri(25, 50), y = ri(35, 80), a = 180 - x - y; if (a < 35 || a > 100) return genD(lv);
    if (lv === 2 && Math.random() < 0.4) { var g = ri(35, 62), P = par(2, 1 / Math.cos(R(90 - g)), 90 - g); P.H = [1, 0]; return { key: "m" + g, fig: pg(P, { seg: [["DH", RED], ["BD", BLU]], right: ["DHB"], tick: [["AH", 1], ["HB", 1]], ang: [["HDB", ORG, g + "°"]], at: { H: [0, 18] }, h: 220 }), q: "DH е височина в успоредника ABCD и H е средата на AB. ∢HDB = " + g + "°.", ask: "Намери ∢BAD и ∢ABC.", fields: [F("∢BAD", 90 - g, "°"), F("∢ABC", 90 + g, "°")], check: false, why: "DH е височина и медиана в △ABD ⇒ AD = BD. ∢ABD = 90° − " + g + "° = " + (90 - g) + "° = ∢BAD. ∢ABC = 180° − " + (90 - g) + "° = " + (90 + g) + "°.", hints: ["DH е и височина, и медиана в △ABD.", "∢ABD = 90° − " + g + "°."], steps: [S("Какъв е △ABD?", "равнобедрен: AD = BD", "DH е височина и медиана."), S("Колко е ∢ABD?", "90° − " + g + "° = " + (90 - g) + "°", "△DHB е правоъгълен."), S("Колко е ∢BAD?", "∢BAD = ∢ABD = " + (90 - g) + "°", ""), S("Колко е ∢ABC?", "180° − " + (90 - g) + "° = " + (90 + g) + "°", N1)] }; }
    var r = null; if (lv === 2) { r = pick([[2, 1, 3], [2, 1, 2], [3, 2, 4], [4, 2, 3], [5, 3, 4], [4, 3, 5]]); var u = 180 / (r[0] + r[1] + r[2]); a = r[0] * u; x = r[1] * u; y = r[2] * u; }
    var b1 = Math.sin(R(x)) / Math.sin(R(y)), Pp = par(1, b1, a), f = pg(Pp, { seg: [["BD", BLU]], ang: r ? [] : [["ABD", ORG, x + "°"], ["DBC", GRN, y + "°"]], h: 220 });
    if (r) return { key: "r" + r, fig: f, q: "В успоредника ABCD ∢BAD : ∢ABD : ∢DBC = " + r.join(" : ") + ".", ask: "Намери ∢BAD и ∢ABC.", fields: [F("∢BAD", a, "°"), F("∢ABC", x + y, "°")], check: false, why: "∢ADB = ∢DBC (кръстни). В △ABD: " + kx(r[0]) + " + " + kx(r[1]) + " + " + r[2] + "x = 180° ⇒ x = " + num(u) + "°. ∢BAD = " + num(a) + "°, ∢ABC = 180° − " + num(a) + "° = " + num(x + y) + "°.", hints: ["∢DBC = ∢ADB (кръстни).", "Сборът на ъглите в △ABD е 180°."], steps: [S("Кой ъгъл е равен на ∢DBC?", "∢ADB", "Кръстни при AD ∥ BC."), S("Какво уравнение получаваме за △ABD?", (r[0] + r[1] + r[2]) + "x = 180° ⇒ x = " + num(u) + "°", ""), S("Колко е ∢BAD?", r[0] + " · " + num(u) + "° = " + num(a) + "°", ""), S("Колко е ∢ABC?", "180° − " + num(a) + "° = " + num(x + y) + "°", N1)] };
    return { key: "d" + x + "_" + y, fig: f, q: "BD е диагонал в успоредника ABCD. ∢ABD = " + x + "°, ∢DBC = " + y + "°.", ask: "Намери ∢ABC и ∢BAD.", fields: [F("∢ABC", x + y, "°"), F("∢BAD", a, "°")], check: false, why: "∢ABC = " + x + "° + " + y + "° = " + (x + y) + "°. ∢BAD = 180° − " + (x + y) + "° = " + a + "°.", hints: ["∢ABC = ∢ABD + ∢DBC.", N1], steps: [S("Колко е ∢ABC?", x + "° + " + y + "° = " + (x + y) + "°", ""), S("Колко е ∢BAD?", "180° − " + (x + y) + "° = " + a + "°", N1)] };
  }
  // 5. Хвани грешката
  var genProof = proof([
    { k: "1", prob: "ABCD е успоредник. Докажи, че ∢A = ∢C.", fig: function () { return pg(par(2.3, 1.6, 62), { ang: [["DAB", ORG], ["BCD", ORG]] }); }, L: [["AD ∥ BC и AB ∥ CD", "Какво знаем?", ""], ["∢A + ∢B = 180° (прилежащи, AD ∥ BC)", "Какво дава AD ∥ BC?", "Пресечна AB."], ["∢B + ∢C = 180° (прилежащи, AB ∥ CD)", "Какво дава AB ∥ CD?", "Пресечна BC."], ["⇒ ∢A + ∢B = ∢B + ∢C", "Какво следва?", "И двата сбора са 180°."], ["⇒ ∢A = ∢C", "Какъв е изводът?", ""]],
      E: [[1, "∢A + ∢B = 90° (прилежащи, AD ∥ BC)", "Прилежащите ъгли при успоредни прави имат сбор 180°."], [2, "∢B = ∢C (прилежащи, AB ∥ CD)", "Прилежащите не са равни — сборът им е 180°."], [4, "⇒ ∢A = ∢B", "∢B се съкращава и остава ∢A = ∢C."]] },
    { k: "2", prob: "В ABCD ∢A = ∢C = α и ∢B = ∢D = β. Докажи, че е успоредник.", fig: function () { return pg(par(2.3, 1.6, 62), { ang: [["DAB", ORG, "α"], ["BCD", ORG, "α"], ["ABC", BLU, "β"], ["CDA", BLU, "β"]], h: 210 }); }, L: [["∢A = ∢C = α, ∢B = ∢D = β", "Какво е дадено?", ""], ["2α + 2β = 360°", "Колко е сборът на ъглите?", "Четириъгълник — 360°."], ["⇒ α + β = 180°", "Раздели на 2.", ""], ["∢A + ∢B = 180° ⇒ AD ∥ BC", "Какво дават ъглите при AB?", ""], ["∢B + ∢C = 180° ⇒ AB ∥ CD ⇒ успоредник", "Какъв е изводът?", ""]],
      E: [[1, "2α + 2β = 180°", "Сборът на ъглите в четириъгълник е 360°."], [2, "⇒ α + β = 90°", "360° : 2 = 180°."], [3, "∢A + ∢B = 180° ⇒ AB ∥ CD", "∢A и ∢B са при страната AB ⇒ успоредни са AD и BC."]] },
    { k: "3", prob: "В ABCD AB ∥ CD и ∢A = ∢C. Докажи, че е успоредник.", fig: function () { return pg(par(2.3, 1.6, 62), { seg: [["BD", RED]], ang: [["DAB", ORG], ["BCD", ORG]] }); }, L: [["AB ∥ CD, ∢A = ∢C", "Какво е дадено?", ""], ["∢ABD = ∢CDB (кръстни)", "Какво дава AB ∥ CD?", "Пресечна BD."], ["BD = DB (обща) ⇒ △ABD ≅ △CDB (II признак)", "Какво следва?", "Страна и два ъгъла."], ["⇒ AB = CD", "Кои страни са съответни?", "A ↔ C, B ↔ D."], ["AB ∥ CD и AB = CD ⇒ успоредник", "Какъв е изводът?", ""]],
      E: [[1, "∢ABD = ∢ADB (кръстни)", "Те са в един триъгълник. Кръстен на ∢ABD е ∢CDB."], [2, "BD = DB (обща) ⇒ △ABD ≅ △CDB (I признак)", "Имаме една страна и два ъгъла."], [3, "⇒ AB = BC", "На AB отговаря CD."]] }
  ]);
  var MG = { genAng: genAng, genIs: genIs, genH: genH, genD: genD, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 123", title: "Свойства на ъглите на успоредника", color: "#1E9E6A",
    introRule: "В успоредник <b>срещуположните ъгли са равни</b>, а <b>прилежащите имат сбор 180°</b>. Затова всеки два ъгъла са или равни, или със сбор 180°. И обратно: ако срещуположните ъгли на четириъгълник са два по два равни, той е успоредник.",
    levels: [["основно", "една стъпка"], ["като в учебника", "отношения, височини, диагонал"]],
    cards: [{ title: "Ъглите", n: 4, kind: "inputs", gen: "genAng", rule: "Знаеш ли един, знаеш и четирите." }, { title: "Успоредник ли е?", n: 3, kind: "quiz", gen: "genIs", rule: "Намери ∢D и сравни срещуположните." }, { title: "Ъгъл между височините", n: 3, kind: "inputs", gen: "genH", rule: "Търси четириъгълник с два прави ъгъла. Сборът е 360°." },
      { title: "С диагонал", n: 3, kind: "inputs", gen: "genD", rule: "Диагоналът дава кръстни ъгли." }, { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Равни или със сбор 180°?" }],
    printLead: "Намери ъглите.", print: sheet([genAng, genH, genD], 9) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
