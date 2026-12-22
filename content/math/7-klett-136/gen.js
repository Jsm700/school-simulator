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
  // Урок 136 „Задачи от вероятност на събития“ (стр. 101–102)
  function gcd(a, b) { return b ? gcd(b, a % b) : a; }
  function sh(a, b) { var g = gcd(a, b); return b / g === 1 ? String(a / g) : a / g + "/" + b / g; }
  function fr(a, b) { return a + "/" + b + (gcd(a, b) > 1 ? " = " + sh(a, b) : ""); }
  function FP(l, a, b) { return { label: "P(" + l + ") =", val: a / b }; }
  function FN(l, v, a) { return { label: l + " =", val: v, after: a || "" }; }
  var CO = [["червена", "червени", "#D0461F"], ["синя", "сини", "#2F6FDB"], ["зелена", "зелени", "#1E9E6A"]], FO = "Вероятността е броят на благоприятните изходи, разделен на броя на всички.";
  function balls(v) { var s = "", i = 0, n = v[0] + v[1] + v[2], per = 10; v.forEach(function (c, k) { for (var j = 0; j < c; j++, i++) s += '<circle cx="' + (28 + (i % per) * 32) + '" cy="' + (24 + Math.floor(i / per) * 32) + '" r="13" fill="' + CO[k][2] + '"/>'; }); return G.svg(346, 16 + Math.ceil(n / per) * 32, s); }
  function wheel(n, k) { var s = "", X = 100, r = 86; for (var i = 0; i < n; i++) { var a = -90 + 360 * i / n, b = a + 360 / n; s += '<path d="M' + X + " " + X + " L" + (X + r * Math.cos(R(a))).toFixed(1) + " " + (X + r * Math.sin(R(a))).toFixed(1) + " A" + r + " " + r + " 0 0 1 " + (X + r * Math.cos(R(b))).toFixed(1) + " " + (X + r * Math.sin(R(b))).toFixed(1) + 'Z" fill="' + (i < k ? "#E8743B" : "#EAF0FA") + '" stroke="#17233B" stroke-width="2"/>'; } return G.svg(200, 200, s + G.dot(X, X)); }
  // 1. Вероятност
  function genP(lv) {
    var k = pick(lv === 1 ? [0] : [1, 2, 3]), v = [ri(2, 9), ri(2, 9), ri(1, 7)], n = v[0] + v[1] + v[2], i = ri(0, 2), j = (i + 1) % 3, g = "В кутия има " + v[0] + " червени, " + v[1] + " сини и " + v[2] + " зелени топчета. Вадим едно, без да гледаме.", s0 = S("Колко са всички топчета?", v.join(" + ") + " = " + n, "Толкова са възможните изходи.");
    if (k === 0) return { key: "a" + v + i, fig: balls(v), q: g, ask: "Каква е вероятността да е " + CO[i][0].replace(/а$/, "о").replace("синя", "синьо") + "? (Напиши дроб, напр. 3/7.)", fields: [FP("A", v[i], n)], check: false, why: "Всички са " + n + ", " + CO[i][1] + " са " + v[i] + ". P(A) = " + fr(v[i], n) + ".", hints: ["Колко са всички топчета?", FO], steps: [s0, S("Колко са благоприятните?", v[i] + " " + CO[i][1], ""), S("Колко е вероятността?", "P(A) = " + fr(v[i], n), FO)] };
    if (k === 1) return { key: "b" + v + i, fig: balls(v), q: g, ask: "Намери вероятността топчето да не е от " + CO[i][1] + "те. (Напиши дроб.)", fields: [FP("A", n - v[i], n)], check: false, why: "Другите са " + n + " − " + v[i] + " = " + (n - v[i]) + ". P(A) = " + fr(n - v[i], n) + ".", hints: ["Колко топчета не са " + CO[i][1] + "?"], steps: [s0, S("Колко са благоприятните?", n + " − " + v[i] + " = " + (n - v[i]), "Всички без " + CO[i][1] + "те."), S("Колко е вероятността?", "P(A) = " + fr(n - v[i], n), FO)] };
    if (k === 2) return { key: "c" + v + i, fig: balls(v), q: g, ask: "Намери вероятността топчето да е от " + CO[i][1] + "те или от " + CO[j][1] + "те. (Напиши дроб.)", fields: [FP("A", v[i] + v[j], n)], check: false, why: "Благоприятните са " + v[i] + " + " + v[j] + " = " + (v[i] + v[j]) + ". P(A) = " + fr(v[i] + v[j], n) + ".", hints: ["Събери двата цвята."], steps: [s0, S("Колко са благоприятните?", v[i] + " + " + v[j] + " = " + (v[i] + v[j]), ""), S("Колко е вероятността?", "P(A) = " + fr(v[i] + v[j], n), FO)] };
    var N = ri(15, 40), d = ri(3, 7), c = Math.floor(N / d); return { key: "d" + N + "_" + d, q: "На картончета са написани числата от 1 до " + N + ". Теглим едно.", ask: "Намери вероятността числото да се дели на " + d + ". (Напиши дроб.)", fields: [FN("брой", c), FP("A", c, N)], check: false, why: "На " + d + " се делят " + c + " числа: " + d + ", " + 2 * d + ", …, " + c * d + ". P(A) = " + fr(c, N) + ".", hints: ["Изброй кратните на " + d + " до " + N + "."], steps: [S("Колко са всички?", String(N), ""), S("Колко се делят на " + d + "?", d + ", " + 2 * d + ", …, " + c * d + " — " + c + " числа", ""), S("Колко е вероятността?", "P(A) = " + fr(c, N), FO)] };
  }
  // 2. Очакван брой
  function genExp(lv) {
    var n = ri(5, 10), k = ri(1, lv === 1 ? n - 1 : Math.floor((n - 1) / 2)), m = ri(4, 20), N = n * m, f = wheel(n, k);
    if (lv === 1) return { key: "a" + n + k + "_" + N, fig: f, q: "Въртележката има " + n + " еднакви сектора, " + k + (k === 1 ? " е оранжев" : " са оранжеви") + ". Завъртаме я " + N + " пъти.", ask: "Колко пъти очакваме да спре на оранжево?", fields: [FN("очакваме", k * m)], check: false, why: "P = " + fr(k, n) + ". " + k + "/" + n + " · " + N + " = " + k * m + " пъти.", hints: ["Колко е вероятността при едно завъртане?", "Умножи я по броя на завъртанията."], steps: [S("Колко е вероятността?", "P = " + fr(k, n), ""), S("Колко пъти очакваме?", k + "/" + n + " · " + N + " = " + k * m, "Вероятността по броя на опитите.")] };
    return { key: "b" + n + k + "_" + N, fig: f, q: "Въртележката има " + n + " еднакви сектора, " + k + (k === 1 ? " е оранжев" : " са оранжеви") + ". Една игра струва 1 €, а при оранжево печелиш 2 €. Изиграни са " + N + " игри.", ask: "Колко печалби очакваме и колко евро ще се изплатят за тях?", fields: [FN("печалби", k * m), FN("сума", 2 * k * m, "€")], check: false, why: k + "/" + n + " · " + N + " = " + k * m + " печалби. " + k * m + " · 2 = " + 2 * k * m + " €. (Събрани са " + N + " €.)", hints: ["Очакван брой = вероятност · брой игри."], steps: [S("Колко е вероятността за печалба?", "P = " + fr(k, n), ""), S("Колко печалби очакваме?", k + "/" + n + " · " + N + " = " + k * m, ""), S("Колко евро се изплащат?", k * m + " · 2 = " + 2 * k * m + " €", "Събрани са " + N + " €.")] };
  }
  // 3. Оценка по данни
  var EST = [["Баскетболист", "вкарва", "пропуска", "стрелби", "попадения"], ["Вратар", "спасява", "пропуска", "дузпи", "спасявания"], ["Стрелец", "уцелва", "пропуска", "изстрела", "попадения"]];
  var BK = [["баници", "кифли", "гевреци"], ["чая", "сока", "кафета"]];
  function genEst(lv) {
    var b = pick([2, 3, 4, 5, 7]), a = ri(1, b - 1), t = ri(2, 6), ok = a * t, no = (b - a) * t, tot = b * t, m = ri(2, 12), N = b * m, X = a * m;
    if (lv === 1 || Math.random() < 0.4) { var e = pick(EST); return { key: e[0] + ok + "_" + no + "_" + N, fig: { html: '<table class="tbl"><tr><th>успешни</th><th>неуспешни</th></tr><tr><td>' + ok + "</td><td>" + no + "</td></tr></table>" }, q: e[0] + " " + e[1] + " " + ok + " и " + e[2] + " " + no + " пъти.", ask: "Колко " + e[4] + " очакваме при следващите " + N + " опита?", fields: [FN("очакваме", X)], check: false, why: "Опитите са " + ok + " + " + no + " = " + tot + ". P ≈ " + fr(ok, tot) + ". " + a_(a, b) + " · " + N + " = " + X + ".", wrong: "Дели на всички опити, а не на неуспешните.", hints: ["Колко са всички опити досега?", "P ≈ успешни : всички."], steps: [S("Колко са всички опити?", ok + " + " + no + " = " + tot, ""), S("Колко е вероятността по данните?", "P ≈ " + fr(ok, tot), "Успешни към всички."), S("Колко очакваме от " + N + "?", a_(a, b) + " · " + N + " = " + X, "")] }; }
    var c = pick(BK), r = ri(1, Math.max(1, no - 1)), n2 = [ok, r, no - r]; return { key: c[0] + n2 + "_" + N, fig: { html: '<table class="tbl"><tr>' + c.map(function (x) { return "<th>" + x + "</th>"; }).join("") + "</tr><tr>" + n2.map(function (x) { return "<td>" + x + "</td>"; }).join("") + "</tr></table>" }, q: "В таблицата са последните продажби в една пекарна.", ask: "Колко са продажбите общо и колко " + c[0] + " очакваме при следващите " + N + " продажби?", fields: [FN("общо", tot), FN("очакваме", X)], check: false, why: n2.join(" + ") + " = " + tot + ". P ≈ " + fr(ok, tot) + ". " + a_(a, b) + " · " + N + " = " + X + ".", hints: ["Събери продажбите.", "P ≈ " + c[0] + " : всички."], steps: [S("Колко са продажбите?", n2.join(" + ") + " = " + tot, ""), S("Колко е вероятността по данните?", "P ≈ " + fr(ok, tot), ""), S("Колко очакваме от " + N + "?", a_(a, b) + " · " + N + " = " + X, "")] };
  }
  function a_(a, b) { return sh(a, b); }
  // 4. Дефектни изделия
  var GO = ["лампи", "батерии", "химикалки", "чаши", "слушалки"];
  function genDef(lv) {
    var g = pick(GO), n = pick(lv === 1 ? [100] : [50, 200, 100]), d = ri(2, 12) * (n === 200 ? 2 : 1), N = pick([200, 300, 500, 1000, 2000]), p = d / n;
    if (lv === 1) return { key: "a" + g + d, q: "Проверени са " + n + " " + g + ". " + d + " са дефектни.", ask: "Намери вероятността изделие да е дефектно и вероятността да е здраво.", fields: [FP("дефектно", d, n), FP("здраво", n - d, n)], check: false, why: "P(дефектно) = " + d + "/100 = " + num(p) + ". Здравите са " + (n - d) + " ⇒ P(здраво) = " + num(1 - p) + ".", hints: ["Колко са здравите?"], steps: [S("Колко е P(дефектно)?", d + "/100 = " + num(p), ""), S("Колко са здравите?", "100 − " + d + " = " + (n - d), ""), S("Колко е P(здраво)?", (n - d) + "/100 = " + num(1 - p), "Двете вероятности имат сбор 1.")] };
    var X = Math.round(p * N * 100) / 100; if (!Number.isInteger(X)) { N = 1000; X = Math.round(p * N); }
    return { key: "b" + g + d + "_" + n + "_" + N, q: "Проверени са " + n + " " + g + " и " + d + " от тях са дефектни. В магазина пристигат " + N + " " + g + ".", ask: "Намери вероятността изделие да е здраво и колко дефектни очакваме в доставката.", fields: [FP("здраво", n - d, n), FN("дефектни", X)], check: false, why: "P(здраво) = " + (n - d) + "/" + n + " = " + num(1 - p) + ". P(дефектно) = " + num(p) + " ⇒ " + num(p) + " · " + N + " = " + X + ".", hints: ["Колко са здравите от проверените?", "Очакван брой = вероятност · " + N + "."], steps: [S("Колко е P(здраво)?", (n - d) + "/" + n + " = " + num(1 - p), "Здравите са " + n + " − " + d + "."), S("Колко е P(дефектно)?", d + "/" + n + " = " + num(p), ""), S("Колко дефектни очакваме?", num(p) + " · " + N + " = " + X, "")] };
  }
  // 5. Два зара
  function genDice(lv) {
    var E = [], add = function (t, f) { var l = []; for (var a = 1; a < 7; a++) for (var b = 1; b < 7; b++) if (f(a, b)) l.push("(" + a + "; " + b + ")"); E.push([t, l]); };
    if (lv === 1) for (var s = 2; s <= 12; s++) (function (s) { add("сборът да е " + s, function (a, b) { return a + b === s; }); })(s);
    else { [4, 5, 9, 10].forEach(function (s) { add(s < 7 ? "сборът да е най-много " + s : "сборът да е поне " + s, function (a, b) { return s < 7 ? a + b <= s : a + b >= s; }); }); [4, 6, 12].forEach(function (s) { add("произведението да е " + s, function (a, b) { return a * b === s; }); }); add("да се падне чифт (еднакви числа)", function (a, b) { return a === b; }); [1, 2, 3, 4].forEach(function (s) { add("числата да се различават с " + s, function (a, b) { return Math.abs(a - b) === s; }); }); }
    var e = pick(E), n = e[1].length, ls = e[1].join(", ");
    return { key: e[0], q: "Хвърляме два зара — червен и син.", ask: "Намери броя на благоприятните изходи и вероятността " + e[0] + ". (Напиши дроб.)", fields: [FN("брой", n), FP("A", n, 36)], check: false, why: "Всички изходи са 6 · 6 = 36. Благоприятни: " + ls + " — " + n + ". P(A) = " + fr(n, 36) + ".", wrong: "(1; 2) и (2; 1) са различни изходи. Всички са 36.", hints: ["Всички изходи са 6 · 6 = 36.", "Брой и (1; 2), и (2; 1)."], steps: [S("Колко са всички изходи?", "6 · 6 = 36", "За всяко число на първия зар има 6 на втория."), S("Кои са благоприятните?", ls + " — " + n, ""), S("Колко е вероятността?", "P(A) = " + fr(n, 36), FO)] };
  }
  var MG = { genP: genP, genExp: genExp, genEst: genEst, genDef: genDef, genDice: genDice, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 136", title: "Задачи от вероятност на събития", color: "#1E9E6A",
    introRule: "Ако всички изходи са еднакво възможни, <b>P(A) = благоприятни : всички</b>. Вероятността е число от 0 до 1. <b>Очакван брой</b> = вероятност · брой опити. Когато изходите не са еднакво възможни, <b>оценяваме</b> вероятността по събрани данни: успешни : всички опити.",
    levels: [["основно", "топчета, въртележка, зарове"], ["като в учебника", "„или“, „не“, доставки, печалби"]],
    cards: [{ title: "Колко е вероятността?", n: 3, kind: "inputs", gen: "genP", rule: "Благоприятни : всички." }, { title: "Колко пъти очакваме?", n: 3, kind: "inputs", gen: "genExp", rule: "Вероятност · брой опити." }, { title: "Прогноза по данни", n: 3, kind: "inputs", gen: "genEst", rule: "Първо намери всички опити." },
      { title: "Дефектни изделия", n: 3, kind: "inputs", gen: "genDef", rule: "P(здраво) + P(дефектно) = 1." }, { title: "Два зара", n: 3, kind: "inputs", gen: "genDice", rule: "Всички изходи са 36." }],
    printLead: "Пресметни.", print: sheet([genP, genExp, genEst, genDef, genDice], 10) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
