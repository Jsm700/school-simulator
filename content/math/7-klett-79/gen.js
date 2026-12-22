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
  // Урок 79 „Еднакви триъгълници“ (стр. 8–9)
  var N0 = ["A", "B", "C"];
  function cong(n) { return "△ABC ≅ △" + n.join(""); }
  function order(n) { return "A ↔ " + n[0] + ", B ↔ " + n[1] + ", C ↔ " + n[2]; }
  var ORD = "Върховете се пишат в реда, в който съвпадат.";
  // 1. Съответни елементи (зад. 1)
  function genCorr(lv) {
    var n = names(lv), side = Math.random() < 0.5, rev = Math.random() < 0.4, i = ri(0, 2), o = [0, 1, 2].filter(function (x) { return x !== i; }), a = rev ? n : N0, b = rev ? N0 : n;
    var nm = function (z, k) { var r = [0, 1, 2].filter(function (x) { return x !== k; }); return side ? sd(z, r[0], r[1]) : an(z, k); };
    var ans = nm(b, i), P = byAng(48, 72), x = { key: "c" + side + rev + i + n.join(""), ask: side ? "Коя страна е равна на " + nm(a, i) + "?" : "Кой ъгъл е равен на " + nm(a, i) + "?" };
    if (lv === 1) x.fig = geo2(P, { poly: ["ABC"] }, turn(ren(P, n.join("")), pick([40, 90, 150]), Math.random() < 0.5), { poly: [n.join("")] });
    x.steps = [S("Кои върхове са съответни?", order(n), ORD), S(side ? "Кои са краищата на " + nm(a, i) + " и техните съответни?" : "Кой е върхът на " + nm(a, i) + " и неговият съответен?", side ? a[o[0]] + " ↔ " + b[o[0]] + ",  " + a[o[1]] + " ↔ " + b[o[1]] : a[i] + " ↔ " + b[i], ""), S(side ? "Коя е съответната страна?" : "Кой е съответният ъгъл?", nm(a, i) + " = " + ans, "Съответните елементи на еднакви триъгълници са равни.")];
    x.wrong = "Гледай реда на буквите в записа " + cong(n) + ".";
    return Q(x.key, cong(n) + ".", ans, [0, 1, 2].filter(function (k) { return k !== i; }).map(function (k) { return nm(b, k); }), "Съответни върхове: " + order(n) + ". Затова " + nm(a, i) + " = " + ans + ".", x);
  }
  // 2. Страни и периметър (зад. 2 и 4)
  function genSides(lv) {
    var n = names(lv), T = n.join("");
    if (lv === 2 && Math.random() < 0.5) {
      var k = pick([2, 3, 4]), x = ri(3, 12) + pick([0, 0.5]), P = (2 * k + 1) * x, a = sd(n, 0, 1), b = sd(n, 1, 2), c = sd(n, 0, 2);
      return { key: "r" + k + x, q: cong(n) + " и P(ABC) = " + cm(P) + ". Страните " + a + " и " + b + " са " + k + " пъти по-големи от " + c + ".", ask: "Намери страните на △" + T + ".", fields: [F(a, k * x), F(b, k * x), F(c, x)], check: false,
        why: "Еднаквите триъгълници имат равни периметри: P(" + T + ") = " + cm(P) + ". Ако " + c + " = x, то " + k + "x + " + k + "x + x = " + num(P) + " ⇒ x = " + num(x) + ". Страните: " + cm(k * x) + ", " + cm(k * x) + ", " + cm(x) + ".",
        hints: ["Колко е периметърът на △" + T + "?", "Означи " + c + " = x. Тогава другите две са по " + k + "x."],
        steps: [S("Колко е P(" + T + ")?", "P(" + T + ") = P(ABC) = " + cm(P), "Съответните страни са равни, значи и сборовете им."), S("Как изразяваме страните?", c + " = x,  " + a + " = " + b + " = " + k + "x", "По условие."), S("Какво уравнение получаваме?", (2 * k + 1) + "x = " + num(P) + " ⇒ x = " + num(x), k + "x + " + k + "x + x."), S("Колко са страните?", a + " = " + b + " = " + cm(k * x) + ",  " + c + " = " + cm(x), "")] };
    }
    var ab = ri(4, 12), bc = ri(4, 12), ca = ri(Math.abs(ab - bc) + 1, Math.min(14, ab + bc - 1)); if (lv === 2) ab += 0.5; if (ca >= ab + bc || ca <= Math.abs(ab - bc)) return genSides(lv);
    var p = ab + bc + ca, qr = sd(n, 1, 2);
    return { key: "s" + ab + "_" + bc + "_" + ca, q: cong(n) + ". AB = " + cm(ab) + ", " + qr + " = " + cm(bc) + ", P(" + T + ") = " + cm(p) + ".", ask: "Намери страните на △ABC.", fields: [F("AB", ab), F("BC", bc), F("AC", ca)], check: false,
      why: "BC = " + qr + " = " + cm(bc) + ". P(ABC) = P(" + T + ") = " + cm(p) + " ⇒ AC = " + num(p) + " − " + num(ab) + " − " + num(bc) + " = " + cm(ca) + ".", hints: ["Коя страна на △ABC е съответна на " + qr + "?", "Периметрите на еднакви триъгълници са равни."],
      steps: [S("Коя страна на △ABC е равна на " + qr + "?", "BC = " + qr + " = " + cm(bc), order(n) + "."), S("Колко е P(ABC)?", "P(ABC) = P(" + T + ") = " + cm(p), "Съответните страни са равни, значи и периметрите."), S("Колко е AC?", "AC = " + num(p) + " − (" + num(ab) + " + " + num(bc) + ") = " + cm(ca), "")] };
  }
  // 3. Ъгли (задача 2, зад. 3)
  function genAng(lv) {
    var n = names(lv), T = n.join(""), h = lv === 2 ? pick([0.5, 0.25, 0.75]) : 0, a = ri(25, 85) + h, b = ri(25, 85), c = 180 - a - b; if (c < 15) return genAng(lv);
    var P = byAng(a, b), P2 = turn(ren(P, T), pick([0, 180, 25]), Math.random() < 0.5), A = an(n, 0), B = an(n, 1), D = an(n, 2);
    return { key: "a" + a + "_" + b, fig: geo2(P, { poly: ["ABC"], ang: [["BAC", ORG, dm(a)]] }, P2, { poly: [T], ang: [[B.slice(1), BLU, b + "°"]] }), q: cong(n) + ". ∢BAC = " + dm(a) + ", " + B + " = " + b + "°.", ask: "Намери другите два ъгъла на △" + T + ".",
      fields: lv === 1 ? [F(A, a, "°"), F(D, c, "°")] : DM(a, A + " =").concat(DM(c, D + " =")), check: false,
      why: A + " = ∢BAC = " + dm(a) + " (съответни). " + D + " = 180° − (" + dm(a) + " + " + b + "°) = " + dm(c) + ".", hints: ["Кой ъгъл на △" + T + " е съответен на ∢BAC?", "Сборът на ъглите в триъгълник е 180°."],
      steps: [S("Кой ъгъл е съответен на ∢BAC?", A + " = ∢BAC = " + dm(a), "A ↔ " + n[0] + "."), S("Как намираме третия ъгъл?", D + " = 180° − (" + dm(a) + " + " + b + "°) = " + dm(c), "Сбор на ъглите в триъгълник.")] };
  }
  // 4. Периметър: равнобедрени и обща страна (зад. 5 и 6)
  function genPer(lv) {
    if (Math.random() < 0.5) {
      var o = ri(4, 14), l = ri(Math.ceil(o / 2) + 1, 16) + (lv === 2 ? 0.5 : 0), p = o + 2 * l;
      return { key: "i" + o + "_" + l, q: "Два равнобедрени триъгълника са еднакви. Основата на първия е " + o + " cm, а периметърът на втория е " + cm(p) + ".", ask: "Колко е бедрото на първия триъгълник?", fields: [{ label: "бедро:", val: l, after: "cm" }], check: false,
        why: "Периметрите са равни: и първият е с P = " + cm(p) + ". Двете бедра заедно са " + num(p) + " − " + o + " = " + num(2 * l) + " cm, едното е " + cm(l) + ".", hints: ["Колко е периметърът на първия?", "P = основа + 2 · бедро."],
        steps: [S("Колко е периметърът на първия триъгълник?", "P = " + cm(p), "Еднаквите триъгълници имат равни периметри."), S("Колко са двете бедра заедно?", num(p) + " − " + o + " = " + cm(2 * l), "P = основа + 2 · бедро."), S("Колко е едното?", num(2 * l) + " : 2 = " + cm(l), "")] };
    }
    var ab = ri(5, 10), ac = ri(3, 8), bc = ri(3, 9); if (ac + bc <= ab + 0.5 || Math.abs(ac * ac - bc * bc) >= ab * ab * 0.9) return genPer(lv);
    var P = bySid(ab, bc, ac), pp = ab + bc + ac, r = 2 * (pp - ab); P.D = [P.C[0], -P.C[1]];
    var fig = geo(P, { poly: ["ACBD"], seg: [["AB"]], h: 230 });
    if (lv === 2 && Math.random() < 0.6) return { key: "K" + ab + ac + bc, fig: fig, q: "△ABC ≅ △ABD. Периметърът на ADBC е " + r + " cm, а P(ABC) = " + pp + " cm.", ask: "Колко е AB?", fields: [F("AB", ab)], check: false,
      why: "Обиколката на ADBC е 2 · (AC + BC) = " + r + " ⇒ AC + BC = " + r / 2 + " cm. AB = " + pp + " − " + r / 2 + " = " + ab + " cm.", hints: ["Кои страни образуват ADBC? AB не е от тях.", "AD = AC, BD = BC."],
      steps: [S("Кои страни са равни?", "AD = AC,  BD = BC", "Съответни страни на △ABC ≅ △ABD."), S("Колко е AC + BC?", r + " : 2 = " + r / 2 + " cm", "Периметърът на ADBC е 2 · (AC + BC)."), S("Колко е AB?", pp + " − " + r / 2 + " = " + ab + " cm", "P(ABC) = AB + (AC + BC).")] };
    return { key: "k" + ab + ac + bc, fig: fig, q: "△ABC ≅ △ABD, AB = " + ab + " cm, P(ABC) = " + pp + " cm.", ask: "Колко е периметърът на ADBC?", fields: [{ label: "P =", val: r, after: "cm" }], check: false,
      why: "AC + BC = " + pp + " − " + ab + " = " + (pp - ab) + " cm. AD = AC и BD = BC ⇒ P(ADBC) = 2 · " + (pp - ab) + " = " + r + " cm.", wrong: "AB е вътре във фигурата — не влиза в периметъра на ADBC.", hints: ["Кои страни образуват ADBC? AB не е от тях.", "Намери AC + BC."],
      steps: [S("Колко е AC + BC?", pp + " − " + ab + " = " + (pp - ab) + " cm", "P(ABC) без AB."), S("Колко е AD + BD?", "AD + BD = AC + BC = " + (pp - ab) + " cm", "Съответни страни на еднакви триъгълници."), S("Колко е периметърът на ADBC?", "2 · " + (pp - ab) + " = " + r + " cm", "AB е вътре — не се брои.")] };
  }
  // 5. Верните равенства
  function genTrue(lv) {
    var n = names(lv), T = n.join(""), side = function (z, k) { var r = [0, 1, 2].filter(function (x) { return x !== k; }); return sd(z, r[0], r[1]); }, ok = [], no = [];
    for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) { (i === j ? ok : no).push(side(N0, i) + " = " + side(n, j)); (i === j ? ok : no).push(an(N0, i) + " = " + an(n, j)); }
    var k = ri(2, 4), ch = shuffle(shuffle(ok).slice(0, k).map(function (t) { return { t: t, ok: true }; }).concat(shuffle(no).slice(0, 6 - k).map(function (t) { return { t: t, ok: false }; })));
    var good = ch.filter(function (c) { return c.ok; }).map(function (c) { return c.t; }).join(";  ");
    return { key: "t" + ch.map(function (c) { return c.t; }).join(), q: cong(n) + ".", ask: "Отметни всички равенства, които следват от записа.", chips: ch, why: "Съответни върхове: " + order(n) + ". Верни: " + good + ".", wrong: "Провери всяко по реда на върховете: " + order(n) + ".",
      steps: [S("Кои върхове са съответни?", order(n), ORD), S("Кои страни са съответни?", [2, 0, 1].map(function (i) { return side(N0, i) + " = " + side(n, i); }).join(",  "), "Замени всяка буква със съответната ѝ."), S("Кои ъгли са съответни?", [0, 1, 2].map(function (i) { return an(N0, i) + " = " + an(n, i); }).join(",\n"), "Върхът на ъгъла е средната буква."), S("Кои от дадените са верни?", good.replace(/; {2}/g, "\n"), "")] };
  }

  var MG = { genCorr: genCorr, genSides: genSides, genAng: genAng, genPer: genPer, genTrue: genTrue, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 79", title: "Еднакви триъгълници", color: "#2F6FDB",
    introRule: "Два триъгълника са <b>еднакви</b>, когато страните и ъглите на единия са съответно равни на страните и ъглите на другия — при налагане съвпадат. В записа <b>△ABC ≅ △MNP</b> редът на буквите показва кое на кое отговаря: A ↔ M, B ↔ N, C ↔ P. Еднаквите триъгълници имат и <b>равни периметри</b>.",
    levels: [["основно", "буквите са по ред, цели числа"], ["като в учебника", "разбъркани букви, отношения, минути"]],
    cards: [{ title: "Съответни елементи", n: 4, kind: "quiz", gen: "genCorr", rule: "Редът на буквите показва съответните върхове." },
      { title: "Страни и периметър", n: 3, kind: "inputs", gen: "genSides", rule: "Съответните страни са равни. Периметрите — също." },
      { title: "Ъгли", n: 3, kind: "inputs", gen: "genAng", rule: "Съответните ъгли са равни. Третият: 180° − другите два." },
      { title: "Задачи с периметър", n: 3, kind: "inputs", gen: "genPer", rule: "Внимавай коя страна влиза в периметъра и коя не." },
      { title: "Кои равенства са верни?", n: 3, kind: "chips", gen: "genTrue", rule: "Може да са повече от едно. Гледай реда на върховете." }],
    printLead: "Намери търсеното.", print: sheet([genSides, genAng, genPer, genPer], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
