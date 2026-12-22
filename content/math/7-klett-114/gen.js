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
  // Урок 114 „Неравенства между страни и ъгли в триъгълника“ (стр. 66–67)
  var V = ["A", "B", "C"], OP = ["BC", "AC", "AB"], AN = ["∢BAC", "∢ABC", "∢ACB"];
  function ord(names, vals, s) { var i = [0, 1, 2].sort(function (a, b) { return vals[b] - vals[a]; }); return i.map(function (k) { return names[k]; }).join(" > "); }
  function perms(names, ans) { var o = []; [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].forEach(function (p) { var t = p.map(function (k) { return names[k]; }).join(" > "); if (t !== ans) o.push(t); }); return shuffle(o); }
  function angs() { for (;;) { var a = ri(25, 110), b = ri(25, 110), c = 180 - a - b; if (c >= 20 && Math.min(Math.abs(a - b), Math.abs(b - c), Math.abs(a - c)) >= 4) return [a, b, c]; } }
  var R1 = "Срещу по-голям ъгъл лежи по-голяма страна.", R2 = "Срещу по-голяма страна лежи по-голям ъгъл.", OPP = "срещу ∢A е BC,\nсрещу ∢B е AC,\nсрещу ∢C е AB";
  function T3(a, o) { var P = byAng(a[0], a[1]); o = o || {}; o.poly = ["ABC"]; o.h = 200; return geo(P, o); }
  // 1. Подреди страните по ъглите (зад. 1, 3 и 4)
  function genSides(lv) {
    var a = angs(), ans = ord(OP, a), q, h = 2, pre = [];
    if (lv === 2 && Math.random() < 0.35) { var i = [0, 1, 2].sort(function (x, y) { return a[y] - a[x]; }); q = "В △ABC " + AN[i[1]] + " е по-голям от " + AN[i[2]] + " и по-малък от " + AN[i[0]] + "."; return Q("v" + i, q, ans, perms(OP, ans), "Ъглите: " + i.map(function (k) { return AN[k]; }).join(" > ") + ". Срещу тях: " + ans + ".", { ask: "Подреди страните по големина.", wrong: "Коя страна е СРЕЩУ най-големия ъгъл?", steps: [S("Подреди ъглите.", i.map(function (k) { return AN[k]; }).join(" > "), ""), S("Коя страна лежи срещу всеки?", OPP, ""), S("Подреди страните.", ans, R1)] }); }
    if (lv === 1) q = "В △ABC ∢A = " + a[0] + "°, ∢B = " + a[1] + "°, ∢C = " + a[2] + "°."; else { var k = ri(0, 2), s = [0, 1, 2].filter(function (z) { return z !== k; }); q = "В △ABC " + AN[s[0]] + " = " + a[s[0]] + "°, " + AN[s[1]] + " = " + a[s[1]] + "°."; pre = [S("Колко е третият ъгъл?", AN[k] + " = 180° − " + a[s[0]] + "° − " + a[s[1]] + "° = " + a[k] + "°", "Сбор на ъглите.")]; }
    return Q("s" + a, q, ans, perms(OP, ans), (pre.length ? pre[0].f + ". " : "") + "Срещу по-голям ъгъл лежи по-голяма страна: " + ans + ".", { fig: lv === 1 ? T3(a, { ang: [["BAC", ORG], ["ABC", BLU], ["ACB", GRN]] }) : undefined, ask: "Подреди страните по големина.", wrong: "Коя страна е СРЕЩУ най-големия ъгъл?", steps: pre.concat([S("Коя страна лежи срещу всеки ъгъл?", OPP, "Страната, която не минава през върха на ъгъла."), S("Подреди страните.", ans, R1)]) });
  }
  // 2. Подреди ъглите по страните (зад. 2)
  function genAngles(lv) {
    for (;;) { var s = [ri(4, 20), ri(4, 20), ri(4, 20)], mx = Math.max.apply(0, s); if (s[0] + s[1] + s[2] <= 2 * mx + 1 || s[0] === s[1] || s[1] === s[2] || s[0] === s[2]) continue;   // BC, AC, AB
      var u = function (v, k) { if (lv === 1) return v + " cm"; return k === 0 ? num(v / 10) + " dm" : k === 1 ? v * 10 + " mm" : v + " cm"; }, us = lv === 1 ? [2, 2, 2] : shuffle([0, 1, 2]), ans = ord(["∢A", "∢B", "∢C"], s), per = lv === 2 && Math.random() < 0.35, P = s[0] + s[1] + s[2];
      var q = per ? "BC = " + s[0] + " cm, AC = " + s[1] + " cm, а периметърът е " + P + " cm." : "AB = " + u(s[2], us[2]) + ", BC = " + u(s[0], us[0]) + ", AC = " + u(s[1], us[1]) + ".", pre = per ? [S("Колко е AB?", P + " − " + s[0] + " − " + s[1] + " = " + s[2] + " cm", "")] : lv === 2 ? [S("Превърни в сантиметри.", "AB = " + s[2] + " cm,  BC = " + s[0] + " cm,\nAC = " + s[1] + " cm", "1 dm = 10 cm, 10 mm = 1 cm.")] : [];
      return Q("a" + s + us + per, "В △ABC " + q, ans, perms(["∢A", "∢B", "∢C"], ans), (pre.length ? pre[0].f.replace(/\n/g, " ").replace(/ {2}/g, " ") + ". " : "") + "Срещу BC е ∢A, срещу AC — ∢B, срещу AB — ∢C. Подредба: " + ans + ".", { ask: "Подреди ъглите по големина.", wrong: lv === 2 ? "Превърни в едни и същи мерни единици. Кой ъгъл е СРЕЩУ най-голямата страна?" : "Кой ъгъл е СРЕЩУ най-голямата страна?", steps: pre.concat([S("Подреди страните.", ord(OP, s), ""), S("Кой ъгъл лежи срещу всяка?", OPP, ""), S("Подреди ъглите.", ans, R2)]) }); }
  }
  // 3. Основа и бедро (задача 3, зад. 5)
  var IO = ["основата е по-голяма", "бедрото е по-голямо", "равни са", "зависи — има два случая"];
  function genIso(lv) {
    var x = pick(lv === 1 ? [ri(20, 80), ri(20, 80), ri(20, 80), 60] : [ri(20, 88), ri(20, 88), ri(91, 140), 60]), k = lv === 1 ? pick(["base", "top"]) : "any", q, ans, why, st;
    function one(b, t) { return t > b ? IO[0] : t < b ? IO[1] : IO[2]; } function cmp(b, t) { return b === t ? "Ъглите са равни ⇒ и страните са равни." : "Ъгълът срещу основата (" + num(t) + "°) е " + (t > b ? "по-голям" : "по-малък") + " от ъгъла при основата (" + num(b) + "°) ⇒ " + one(b, t) + "."; }
    if (k === "base") { var t = 180 - 2 * x; q = "Ъгълът при основата на равнобедрен триъгълник е " + x + "°."; ans = one(x, t); why = "Ъгълът срещу основата е 180° − 2 · " + x + "° = " + t + "°. " + cmp(x, t); st = [S("Колко е ъгълът срещу основата?", "180° − 2 · " + x + "° = " + t + "°", "")]; }
    if (k === "top") { var b = (180 - x) / 2; q = "Ъгълът между бедрата на равнобедрен триъгълник е " + x + "°."; ans = one(b, x); why = "Ъглите при основата са (180° − " + x + "°) : 2 = " + num(b) + "°. " + cmp(b, x); st = [S("Колко са ъглите при основата?", "(180° − " + x + "°) : 2 = " + num(b) + "°", "")]; }
    if (k === "any") { var b2 = (180 - x) / 2, t2 = 180 - 2 * x; q = "Един от ъглите на равнобедрен триъгълник е " + x + "°."; if (x === 60) { ans = IO[2]; why = "Равнобедрен триъгълник с ъгъл 60° е равностранен — основата и бедрото са равни."; } else if (x > 90) { ans = IO[0]; why = "Тъпият ъгъл е само един, значи е срещу основата. Срещу най-големия ъгъл лежи най-голямата страна — основата."; } else { ans = IO[3]; why = "Ако " + x + "° е при основата, срещу нея има " + t2 + "° ⇒ " + one(x, t2) + ". Ако " + x + "° е срещу основата, другите са по " + num(b2) + "° ⇒ " + one(b2, x) + "."; }
      st = x > 90 ? [S("Може ли ъгъл от " + x + "° да е при основата?", "не — щяха да са два тъпи ъгъла", "Ъглите при основата са равни.")] : [S("Случай 1: " + x + "° е при основата.", "ъглите са " + x + "°, " + x + "° и " + t2 + "°", ""), S("Случай 2: " + x + "° е срещу основата.", "ъглите са " + num(b2) + "°, " + num(b2) + "° и " + x + "°", "")]; }
    var r = Q("i" + k + x, q, ans, [], why, { ask: "Сравни основата и бедрото.", wrong: "Намери другите ъгли. Кой ъгъл е срещу основата? Казано ли е къде е даденият ъгъл?", steps: st.concat([S("Какъв е изводът?", ans, R1)]) }); r.opts = IO; return r;
  }
  // 4. Отношения и външен ъгъл (зад. 6)
  function genRat(lv) {
    if (lv === 2 && Math.random() < 0.5) { var a = angs(), i = ri(0, 2), j = (i + 1) % 3, l = (i + 2) % 3, e = 180 - a[i], an1 = ord(OP, a); return Q("e" + a + i, "Външният ъгъл при върха " + V[i] + " на △ABC е " + e + "°, а " + AN[j] + " = " + a[j] + "°.", an1, perms(OP, an1), "∢" + V[i] + " = 180° − " + e + "° = " + a[i] + "°, ∢" + V[l] + " = " + e + "° − " + a[j] + "° = " + a[l] + "°. Затова " + an1 + ".", { ask: "Подреди страните по големина.", wrong: "Първо намери трите вътрешни ъгъла.", steps: [S("Колко е ∢" + V[i] + "?", "180° − " + e + "° = " + a[i] + "°", "Съседен на външния."), S("Колко е ∢" + V[l] + "?", e + "° − " + a[j] + "° = " + a[l] + "°", "Външният ъгъл е сбор на двата несъседни вътрешни."), S("Подреди страните.", an1, R1)] }); }
    var r = shuffle(pick([[3, 4, 5], [2, 3, 4], [1, 2, 3], [2, 3, 5], [3, 5, 7], [2, 5, 8], [4, 5, 6], [1, 3, 5], [2, 7, 9]])), s = r[0] + r[1] + r[2], p = 180 / s, ans = ord(OP, r); if (!Number.isInteger(p)) return genRat(lv);
    return Q("r" + r, "Ъглите ∢BAC, ∢ABC и ∢ACB на △ABC се отнасят както " + r.join(" : ") + ".", ans, perms(OP, ans), "Най-голям е ъгълът с най-много части. Срещу " + ord(AN, r) + " лежат " + ans + ".", { ask: "Кое е вярно за страните?", wrong: "Коя страна е срещу най-големия ъгъл?", steps: [S("Подреди ъглите.", ord(AN, r), "Повече части — по-голям ъгъл. Една част е " + p + "°."), S("Коя страна лежи срещу всеки?", OPP, ""), S("Подреди страните.", ans, R1)] });
  }
  // 5. Хвани грешката
  var genProof = proof([
    { k: "d", prob: "AC = BC и D е точка от основата AB. Докажи, че CD < AC.", fig: function () { var P = byAng(62, 62); P.D = [0.68, 0]; return geo(P, { poly: ["ABC"], seg: [["CD", RED]], tick: [["AC", 1], ["BC", 1]], at: { D: [0, 18] }, h: 200 }); },
      L: [["AC = BC, D е на AB", "Какво е дадено?", ""], ["∢ADC е външен за △DBC ⇒ ∢ADC > ∢ABC", "Какво знаем за ∢ADC?", "Външният ъгъл е по-голям от всеки несъседен вътрешен."], ["∢ABC = ∢BAC (при основата)", "Кои ъгли са равни?", "AC = BC."], ["⇒ ∢ADC > ∢BAC", "Какво следва?", ""], ["⇒ AC > CD", "Кои страни лежат срещу тях в △ADC?", "Срещу ∢ADC е AC, срещу ∢DAC е CD."]],
      E: [[1, "∢ADC е външен за △DBC ⇒ ∢ADC < ∢ABC", "Външният ъгъл е по-ГОЛЯМ от всеки несъседен вътрешен."], [2, "∢ABC = ∢ACB (при основата)", "Основата е AB — ъглите при нея са ∢A и ∢B."], [4, "⇒ CD > AC", "Срещу по-големия ∢ADC лежи AC, а срещу ∢DAC — CD."]] },
    { k: "h", prob: "∢C = 90° в △ABC. Докажи, че хипотенузата е най-голямата страна.", fig: function () { return geo(byAng(36, 54), { poly: ["ABC"], right: ["ACB"], h: 180 }); },
      L: [["∢C = 90°", "Какво е дадено?", ""], ["∢A + ∢B = 90° ⇒ ∢A < 90° и ∢B < 90°", "Какво знаем за другите ъгли?", "Острите ъгли имат сбор 90°."], ["⇒ ∢C > ∢A и ∢C > ∢B", "Кой ъгъл е най-голям?", ""], ["⇒ AB > BC и AB > AC", "Кои страни лежат срещу тях?", "Срещу ∢C е AB, срещу ∢A — BC, срещу ∢B — AC."], ["⇒ хипотенузата AB е най-голяма", "Какъв е изводът?", ""]],
      E: [[1, "∢A + ∢B = 180° ⇒ ∢A < 90° и ∢B < 90°", "Сборът на трите е 180°, на двата остри — 90°."], [2, "⇒ ∢A > ∢C и ∢B > ∢C", "∢C = 90°, а другите са остри."], [3, "⇒ BC > AB и AC > AB", "Срещу най-големия ъгъл ∢C лежи AB."]] },
    { k: "l", prob: "AL е ъглополовяща в △ABC. Докажи, че AB > BL.", fig: function () { var P = byAng(48, 62), c = Math.hypot(P.C[0], P.C[1]); P.L = mid(P.B, P.C, 1 / (1 + c)); return geo(P, { poly: ["ABC"], seg: [["AL", RED]], ang: [["BAL", ORG], ["LAC", ORG, null, 30]], h: 200 }); },
      L: [["∢CAL = ∢BAL", "Какво дава ъглополовящата?", ""], ["∢ALB е външен за △ACL ⇒ ∢ALB > ∢CAL", "Какво знаем за ∢ALB?", "Външният ъгъл е по-голям от всеки несъседен вътрешен."], ["⇒ ∢ALB > ∢BAL", "Какво следва?", "∢CAL = ∢BAL."], ["⇒ AB > BL", "Кои страни лежат срещу тях в △ABL?", "Срещу ∢ALB е AB, срещу ∢BAL е BL."]],
      E: [[1, "∢ALB е външен за △ABL ⇒ ∢ALB > ∢CAL", "∢ALB е вътрешен за △ABL. Външен е за △ACL."], [2, "⇒ ∢ALB = ∢BAL", "∢ALB е по-голям от ∢CAL = ∢BAL."], [3, "⇒ BL > AB", "Срещу по-големия ∢ALB лежи AB."]] },
    { k: "v", lv: 2, prob: "∢ACB = 90°, CD е височина към хипотенузата. Докажи, че AC > AD.", fig: function () { var P = byAng(38, 52); P.D = [P.C[0], 0]; return geo(P, { poly: ["ABC"], seg: [["CD", RED]], right: ["ACB", "CDB"], at: { D: [0, 18] }, h: 190 }); },
      L: [["CD ⊥ AB ⇒ ∢ADC = 90°", "Какво дава височината?", ""], ["△ADC е правоъгълен с хипотенуза AC", "Коя страна е хипотенуза?", "Тя е срещу правия ъгъл при D."], ["Хипотенузата е най-голямата страна", "Какво знаем за нея?", "Лежи срещу най-големия ъгъл."], ["⇒ AC > AD", "Какъв е изводът?", "AD е катет."]],
      E: [[1, "△ADC е правоъгълен с хипотенуза AD", "Правият ъгъл е при D, а AD минава през D — катет е."], [2, "Хипотенузата е най-малката страна", "Срещу правия ъгъл лежи най-голямата страна."], [3, "⇒ AD > AC", "AC е хипотенузата, AD е катет."]] }
  ]);
  var MG = { genSides: genSides, genAngles: genAngles, genIso: genIso, genRat: genRat, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 114", title: "Неравенства между страни и ъгли в триъгълника", color: "#2F6FDB",
    introRule: "В триъгълник <b>срещу по-голяма страна лежи по-голям ъгъл</b>. И обратно: <b>срещу по-голям ъгъл лежи по-голяма страна</b>. Срещу ∢A е BC, срещу ∢B — AC, срещу ∢C — AB. Затова в правоъгълен триъгълник най-голяма е хипотенузата, а в тъпоъгълен — страната срещу тъпия ъгъл.",
    levels: [["основно", "дадени трите ъгъла или страни"], ["като в учебника", "мерни единици, два случая, външен ъгъл"]],
    cards: [{ title: "Подреди страните", n: 3, kind: "quiz", gen: "genSides", rule: "Срещу най-големия ъгъл — най-голямата страна." },
      { title: "Подреди ъглите", n: 3, kind: "quiz", gen: "genAngles", rule: "Срещу най-голямата страна — най-големият ъгъл.", rule2: "Първо същите мерни единици." },
      { title: "Основа и бедро", n: 3, kind: "quiz", gen: "genIso", rule: "Намери ъглите, после сравни.", rule2: "Ако не е казано къде е ъгълът, провери двата случая." },
      { title: "Отношение на ъглите", n: 3, kind: "quiz", gen: "genRat", rule: "Повече части — по-голям ъгъл — по-голяма срещулежаща страна." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Кой ъгъл е външен? Коя страна лежи срещу него?" }],
    printLead: "Подреди или сравни.", print: function (lv) { var g = [genSides, genAngles, genIso, genRat], o = sheet(g, 8)(lv); return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
