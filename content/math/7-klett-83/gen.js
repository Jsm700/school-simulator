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
  // Урок 83 „Равнобедрен триъгълник“ (стр. 15–16)
  function isoFig(b, o) { o = o || {}; o.poly = ["ABC"]; o.tick = [["AC", 1], ["BC", 1]]; o.h = o.h || 220; return geo(byAng(b, b), o); }
  // 1. Ъглите (зад. 1)
  function genAng(lv) {
    if (lv === 2 && Math.random() < 0.5) {
      var big = Math.random() < 0.5, k = big ? pick([2, 4, 7]) : pick([2, 3, 4]), top = big ? 180 / (2 * k + 1) : k * 180 / (k + 2), bs = (180 - top) / 2, x = big ? "∢ACB = x,  ∢BAC = ∢ABC = " + k + "x" : "∢BAC = ∢ABC = x,  ∢ACB = " + k + "x", s = big ? 2 * k + 1 : k + 2;
      return { key: "k" + big + k, fig: isoFig(bs), q: "В △ABC AC = BC. " + (big ? "Ъгълът при основата е " + k + " пъти по-голям от ъгъла при C." : "Ъгълът при C е " + k + " пъти по-голям от ъгъла при основата."), ask: "Намери ъглите.", fields: [F("∢BAC", bs, "°"), F("∢ABC", bs, "°"), F("∢ACB", top, "°")], check: false,
        why: x.replace(/ {2}/g, " ") + ". " + s + "x = 180° ⇒ x = " + 180 / s + "°. ∢BAC = ∢ABC = " + bs + "°, ∢ACB = " + top + "°.", hints: ["Означи по-малкия ъгъл с x.", "Ъглите при основата са ДВА и са равни."],
        steps: [S("Как изразяваме ъглите?", x, "Ъглите при основата са равни."), S("Какво уравнение получаваме?", s + "x = 180° ⇒ x = " + 180 / s + "°", "Сбор на ъглите в триъгълник."), S("Колко са ъглите?", "∢BAC = ∢ABC = " + bs + "°,  ∢ACB = " + top + "°", "")] };
    }
    var g = Math.random() < 0.5, b = lv === 1 ? ri(30, 80) : ri(30, 79) + pick([0.25, 0.5, 0.75]), t = 180 - 2 * b;
    if (g) return { key: "t" + t, fig: isoFig(b, { ang: [["ACB", ORG, dm(t)]] }), q: "В △ABC AC = BC и ∢ACB = " + dm(t) + ".", ask: "Колко е ∢BAC?", fields: lv === 1 ? [F("∢BAC", b, "°")] : DM(b, "∢BAC ="), check: false, why: "Ъглите при основата са равни: ∢BAC = ∢ABC = (180° − " + dm(t) + ") : 2 = " + dm(b) + ".", hints: ["Кои ъгли са равни?", "Двата ъгъла при основата заедно са 180° − " + dm(t) + "."],
      steps: [S("Кои ъгли са равни?", "∢BAC = ∢ABC", "Срещу равните страни AC и BC — ъгли при основата."), S("Колко са двата заедно?", "180° − " + dm(t) + " = " + dm(2 * b), "Сбор на ъглите."), S("Колко е единият?", dm(2 * b) + " : 2 = " + dm(b), "")] };
    return { key: "b" + b, fig: isoFig(b, { ang: [["ABC", ORG, dm(b)]] }), q: "В △ABC AC = BC и ∢ABC = " + dm(b) + ".", ask: "Намери ∢BAC и ∢ACB.", fields: lv === 1 ? [F("∢BAC", b, "°"), F("∢ACB", t, "°")] : DM(b, "∢BAC =").concat(DM(t, "∢ACB =")), check: false, why: "∢BAC = ∢ABC = " + dm(b) + " (при основата). ∢ACB = 180° − 2 · " + dm(b) + " = " + dm(t) + ".", hints: ["∢ABC е при основата. Кой ъгъл е равен на него?", "∢ACB = 180° − двата при основата."],
      steps: [S("Колко е ∢BAC?", "∢BAC = ∢ABC = " + dm(b), "Ъгли при основата на равнобедрен триъгълник."), S("Колко е ∢ACB?", "180° − 2 · " + dm(b) + " = " + dm(t), "Сбор на ъглите.")] };
  }
  // 2. Равни ъгли → равни страни (зад. 2, следствие 2, задача 1)
  function genPer(lv) {
    var k = pick(lv === 1 ? ["two", "two", "eq"] : ["two", "sixty", "third"]), h = lv === 2 ? 0.5 : 0;
    if (k === "two") { var a = ri(3, 12) + h, c = ri(2, Math.ceil(2 * a) - 1); return { key: "w" + a + "_" + c, q: "В △ABC ∢ABC = ∢BAC, AC = " + cm(a) + ", AB = " + cm(c) + ".", ask: "Колко е периметърът?", fields: [{ label: "P =", val: 2 * a + c, after: "cm" }], check: false,
      why: "Срещу равните ъгли лежат равни страни: BC = AC = " + cm(a) + ". P = 2 · " + num(a) + " + " + c + " = " + cm(2 * a + c) + ".", hints: ["Коя страна е срещу ∢ABC? А срещу ∢BAC?"],
      steps: [S("Кои страни са равни?", "∢ABC = ∢BAC ⇒ AC = BC = " + cm(a), "Срещу ∢ABC е AC, срещу ∢BAC е BC. Два равни ъгъла ⇒ равнобедрен."), S("Колко е периметърът?", num(a) + " + " + num(a) + " + " + c + " = " + cm(2 * a + c), "")] }; }
    if (k === "third") { var A = ri(35, 75), C = 180 - 2 * A, s = ri(4, 15) + h, r = Math.random() < 0.5; if (A === 60) return genPer(lv); return { key: "d" + A + s, q: "В △ABC ∢A = " + A + "°, " + (r ? "∢C = " + C + "°" : "∢B = " + A + "°") + " и AC = " + cm(s) + ". Периметърът е " + cm(2 * s + Math.round(2 * s * Math.cos(R(A)))) + ".", ask: "Намери BC и AB.", fields: [F("BC", s), F("AB", Math.round(2 * s * Math.cos(R(A))))], check: false,
      why: (r ? "∢B = 180° − " + A + "° − " + C + "° = " + A + "°. " : "") + "∢A = ∢B ⇒ BC = AC = " + cm(s) + ". AB = P − 2 · " + num(s) + " = " + cm(Math.round(2 * s * Math.cos(R(A)))) + ".", hints: [r ? "Колко е ∢B?" : "Кои страни са срещу равните ъгли?", "Щом ∢A = ∢B, кои страни са равни?"],
      steps: (r ? [S("Колко е ∢B?", "180° − " + A + "° − " + C + "° = " + A + "°", "Сбор на ъглите.")] : []).concat([S("Кои страни са равни?", "∢A = ∢B ⇒ BC = AC = " + cm(s), "Два равни ъгъла ⇒ равнобедрен."), S("Колко е AB?", "AB = P − AC − BC = " + cm(Math.round(2 * s * Math.cos(R(A)))), "")]) }; }
    var e = ri(3, 15) + h; return k === "eq" ? { key: "e" + e, q: "В △ABC ∢A = ∢B = ∢C и AB = " + cm(e) + ".", ask: "Колко е периметърът?", fields: [{ label: "P =", val: 3 * e, after: "cm" }], check: false, why: "Три равни ъгъла ⇒ равностранен. P = 3 · " + num(e) + " = " + cm(3 * e) + ".", hints: ["Какъв е триъгълник с три равни ъгъла?"], steps: [S("Какъв е триъгълникът?", "равностранен", "Трите ъгъла са равни (по 60°)."), S("Колко е периметърът?", "3 · " + num(e) + " = " + cm(3 * e), "")] }
      : { key: "x" + e, q: "В △ABC AC = BC, " + pick(["∢ACB", "∢BAC"]) + " = 60° и AB = " + cm(e) + ".", ask: "Колко е периметърът?", fields: [{ label: "P =", val: 3 * e, after: "cm" }], check: false, why: "Равнобедрен триъгълник с ъгъл 60° е равностранен. P = 3 · " + num(e) + " = " + cm(3 * e) + ".", hints: ["Намери другите ъгли."], steps: [S("Колко са другите ъгли?", "и трите са по 60°", "Ако 60° е при върха: (180° − 60°) : 2 = 60°. Ако е при основата: другият също е 60°, а третият — 180° − 120° = 60°."), S("Какъв е триъгълникът?", "равностранен", "Три равни ъгъла."), S("Колко е периметърът?", "3 · " + num(e) + " = " + cm(3 * e), "")] };
  }
  // 3. Точка върху страна (зад. 3 и 4)
  function genSeg(lv) {
    var x = ri(3, 12) + (lv === 2 ? pick([0, 0.5]) : 0), t;
    if (Math.random() < 0.5) {
      var al = ri(28, 45), P = byAng(al, 90); P.O = mid(P.A, P.C);
      var f = geo(P, { poly: ["ABC"], seg: [["OB", BLU]], tick: [["OC", 1], ["OB", 1]], ang: [["OAB", ORG], ["OBA", ORG]], at: { O: [-14, -14] } });
      if (lv === 2 && Math.random() < 0.6) return { key: "p" + x + al, fig: f, q: "O лежи на AC, OC = OB и ∢OAB = ∢OBA. AC = " + cm(2 * x) + ".", ask: "Колко е OB?", fields: [F("OB", x)], check: false, why: "∢OAB = ∢OBA ⇒ AO = OB. И OC = OB ⇒ AO = OC = " + cm(2 * x) + " : 2. OB = " + cm(x) + ".", hints: ["Какъв е △AOB?", "AO = OB = OC."],
        steps: [S("Какъв е △AOB?", "∢OAB = ∢OBA ⇒ AO = OB", "Срещу равни ъгли — равни страни."), S("Какво следва за AO и OC?", "AO = OB = OC", "По условие OC = OB."), S("Колко е OB?", num(2 * x) + " : 2 = " + cm(x), "AC = AO + OC.")] };
      return { key: "o" + x + al, fig: f, q: "O лежи на AC, OC = OB = " + cm(x) + " и ∢OAB = ∢OBA.", ask: "Намери AO и AC.", fields: [F("AO", x), F("AC", 2 * x)], check: false, why: "∢OAB = ∢OBA ⇒ AO = OB = " + cm(x) + ". AC = AO + OC = " + cm(2 * x) + ".", hints: ["Какъв е △AOB?", "AC = AO + OC."],
        steps: [S("Какъв е △AOB?", "равнобедрен: AO = OB = " + cm(x), "Срещу равните ъгли лежат равни страни."), S("Колко е AC?", "AO + OC = " + num(x) + " + " + num(x) + " = " + cm(2 * x), "")] };
    }
    var W = byAng(60, 30); W.M = mid(W.A, W.B);
    t = { fig: geo(W, { poly: ["ABC"], seg: [["CM", BLU]], right: ["ACB"], ang: [["BAC", ORG, "60°"], ["CMB", BLU, "120°"]], at: { M: [0, 20] } }), check: false, hints: ["Колко е ∢AMC? А ∢ACM?", "Какъв е △AMC? А △CMB — намери ъглите му."] };
    var st = [S("Колко е ∢AMC?", "180° − 120° = 60°", "Съседни ъгли."), S("Какъв е △AMC?", "равностранен: AC = CM = AM", "Два ъгъла по 60° ⇒ и третият е 60°."), S("Какви са ъглите на △CMB?", "∢MCB = 90° − 60° = 30°,  ∢CBM = 30°", "∢ACM = 60°, а 180° − 120° − 30° = 30°."), S("Какво следва?", "MB = CM", "Равни ъгли ⇒ равни страни.")];
    if (lv === 2 && Math.random() < 0.6) { t.key = "r" + x; t.q = "∢ACB = 90°, ∢BAC = 60°, M лежи на AB и ∢BMC = 120°. AB = " + cm(2 * x) + "."; t.ask = "Намери CM и AC."; t.fields = [F("CM", x), F("AC", x)]; t.why = "△AMC е равностранен (ъгли 60°), а △CMB — равнобедрен (ъгли по 30°). AM = CM = MB ⇒ CM = AC = " + cm(2 * x) + " : 2 = " + cm(x) + "."; t.steps = st.concat([S("Колко са CM и AC?", num(2 * x) + " : 2 = " + cm(x), "AB = AM + MB = 2 · CM.")]); return t; }
    t.key = "c" + x; t.q = "∢ACB = 90°, ∢BAC = 60°, M лежи на AB и ∢BMC = 120°. AC = " + cm(x) + "."; t.ask = "Намери CM и AB."; t.fields = [F("CM", x), F("AB", 2 * x)]; t.why = "△AMC е с ъгли по 60° ⇒ CM = AM = AC = " + cm(x) + ". В △CMB ъглите при B и C са по 30° ⇒ MB = CM. AB = " + cm(2 * x) + "."; t.steps = st.concat([S("Колко е AB?", "AM + MB = " + num(x) + " + " + num(x) + " = " + cm(2 * x), "")]); return t;
  }
  // 4. Два равнобедрени триъгълника (зад. 5, задача 2)
  function genChain(lv) {
    if (lv === 2 && Math.random() < 0.5) {
      var a = 2 * ri(15, 24), b = 90 - a / 2, P = { A: [0, 1], B: [-Math.tan(R(a / 2)), 0], C: [Math.tan(R(a / 2)), 0] }; P.M = mid(P.A, P.B, 0.5); var am = 0.5, an_ = 2 * am * Math.cos(R(a)); if (an_ >= 0.95) an_ = 0.95; P.N = mid(P.A, P.C, an_);
      return { key: "n" + a, fig: geo(P, { poly: ["ABC"], seg: [["MN", BLU]], tick: [["AM", 1], ["MN", 1]], ang: [["BAC", ORG, a + "°"]], h: 250 }), q: "AB = AC и ∢BAC = " + a + "°. M е на AB, N е на AC и AM = MN.", ask: "Намери ∢ABC, ∢ANM и ∢AMN.", fields: [F("∢ABC", b, "°"), F("∢ANM", a, "°"), F("∢AMN", 180 - 2 * a, "°")], check: false,
        why: "∢ABC = (180° − " + a + "°) : 2 = " + b + "°. В △AMN AM = MN ⇒ ∢ANM = ∢MAN = " + a + "°, ∢AMN = 180° − 2 · " + a + "° = " + (180 - 2 * a) + "°.", hints: ["В △ABC равните страни са AB и AC.", "В △AMN равните са AM и MN — основата е AN."],
        steps: [S("Колко е ∢ABC?", "(180° − " + a + "°) : 2 = " + b + "°", "AB = AC ⇒ ъглите при BC са равни."), S("Кои ъгли на △AMN са равни?", "∢ANM = ∢MAN = " + a + "°", "AM = MN, основата е AN."), S("Колко е ∢AMN?", "180° − 2 · " + a + "° = " + (180 - 2 * a) + "°", "")] };
    }
    var g = ri(20, 40), W = byAng(180 - 3 * g, 2 * g), bc = Math.hypot(W.B[0] - W.C[0], W.B[1] - W.C[1]); W.M = mid(W.C, W.B, 1 / bc); if (g > 40) return genChain(lv);
    var base = { key: "g" + g, fig: geo(W, { poly: ["ABC"], seg: [["AM", BLU]], tick: [["AB", 1], ["AM", 1], ["MC", 1]], ang: [["ACB", ORG, g + "°"]], h: 240 }), q: "M лежи на BC и AB = AM = MC. ∢ACB = " + g + "°.", check: false, hints: ["Започни от △AMC: AM = MC.", "∢AMB е външен за △AMC."] };
    var s2 = [S("Колко е ∢MAC?", "∢MAC = ∢ACB = " + g + "°", "AM = MC ⇒ △AMC е равнобедрен."), S("Колко е ∢AMB?", g + "° + " + g + "° = " + 2 * g + "°", "Външен ъгъл за △AMC."), S("Колко е ∢ABC?", "∢ABC = ∢AMB = " + 2 * g + "°", "AB = AM ⇒ △ABM е равнобедрен.")];
    if (lv === 1) { base.ask = "Колко е ∢ABC?"; base.fields = [F("∢ABC", 2 * g, "°")]; base.why = "△AMC: ∢MAC = " + g + "°. ∢AMB = 2 · " + g + "° = " + 2 * g + "° (външен). AB = AM ⇒ ∢ABC = ∢AMB = " + 2 * g + "°."; base.steps = s2; return base; }
    base.ask = "Намери ∢ABC и ∢BAC."; base.fields = [F("∢ABC", 2 * g, "°"), F("∢BAC", 180 - 3 * g, "°")]; base.why = "∢MAC = " + g + "°, ∢AMB = " + 2 * g + "° (външен) ⇒ ∢ABC = " + 2 * g + "°. ∢BAC = 180° − " + 2 * g + "° − " + g + "° = " + (180 - 3 * g) + "°."; base.steps = s2.concat([S("Колко е ∢BAC?", "180° − (" + 2 * g + "° + " + g + "°) = " + (180 - 3 * g) + "°", "Сбор на ъглите в △ABC.")]); return base;
  }
  // 5. Кои страни са равни?
  function genWhich(lv) {
    var k = pick(["iso", "iso", "no", "eq"]), a, b, c, ans, V = ["A", "B", "C"], OP = { A: "BC", B: "AC", C: "AB" };
    if (k === "eq") a = b = c = 60; else if (k === "iso") { a = ri(35, 80); if (a === 60) a = 58; var i = ri(0, 2), v = [a, a, a]; v[i] = 180 - 2 * a; a = v[0]; b = v[1]; c = v[2]; } else { a = ri(35, 80); b = ri(35, 80); c = 180 - a - b; if (a === b || b === c || a === c) return genWhich(lv); }
    var A = [a, b, c], hide = ri(0, 2), sh = [0, 1, 2].filter(function (x) { return x !== hide; });
    if (k === "eq") ans = "и трите"; else if (k === "no") ans = "никои"; else { var e = a === b ? [0, 1] : b === c ? [1, 2] : [0, 2]; ans = [OP[V[e[0]]], OP[V[e[1]]]].sort().join(" и "); }
    var full = "∢A = " + a + "°, ∢B = " + b + "°, ∢C = " + c + "°", W = ["AB и AC", "AB и BC", "AC и BC", "никои", "и трите"];
    var q = lv === 1 ? full : "∢" + V[sh[0]] + " = " + A[sh[0]] + "°, ∢" + V[sh[1]] + " = " + A[sh[1]] + "°";
    var concl = k === "eq" ? "Трите ъгъла са равни ⇒ равностранен." : k === "no" ? "Няма равни ъгли ⇒ няма равни страни." : "Равните страни лежат срещу равните ъгли: " + ans + ".";
    var x = { ask: "Кои страни са равни?", wrong: "Равните страни лежат СРЕЩУ равните ъгли.", steps: (lv === 2 ? [S("Колко е третият ъгъл?", "∢" + V[hide] + " = 180° − " + A[sh[0]] + "° − " + A[sh[1]] + "° = " + A[hide] + "°", "")] : []).concat([S("Има ли равни ъгли?", full, ""), S("Кои страни лежат срещу тях?", ans, concl)]) };
    var t = Q("y" + A + hide, "В △ABC " + q + ".", ans, [], (lv === 2 ? "∢" + V[hide] + " = " + A[hide] + "°. " : "") + concl, x); t.opts = W; return t;
  }

  var MG = { genAng: genAng, genPer: genPer, genSeg: genSeg, genChain: genChain, genWhich: genWhich, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 83", title: "Равнобедрен триъгълник", color: "#2F6FDB",
    introRule: "<b>Свойство:</b> в равнобедрен триъгълник ъглите при основата са равни. <b>Признак:</b> ако два ъгъла в триъгълник са равни, той е равнобедрен — равните страни са <b>срещу</b> равните ъгли. Равностранният има три ъгъла по <b>60°</b>. Равнобедрен триъгълник с ъгъл 60° е равностранен.",
    levels: [["основно", "цели градуси"], ["като в учебника", "минути, отношения, повече стъпки"]],
    cards: [{ title: "Ъглите", n: 4, kind: "inputs", gen: "genAng", rule: "Ъглите при основата са равни. Сборът на трите е 180°." },
      { title: "Равни ъгли → равни страни", n: 3, kind: "inputs", gen: "genPer", rule: "Срещу равни ъгли лежат равни страни." },
      { title: "Точка върху страна", n: 3, kind: "inputs", gen: "genSeg", rule: "Намери ъглите на малките триъгълници. Кой от тях е равнобедрен?" },
      { title: "Равнобедрен в равнобедрен", n: 3, kind: "inputs", gen: "genChain", rule: "Тръгни от триъгълника, за който знаеш ъгъл и равни страни." },
      { title: "Кои страни са равни?", n: 3, kind: "quiz", gen: "genWhich", rule: "Равните страни са срещу равните ъгли.", rule2: "Първо намери третия ъгъл." }],
    printLead: "Намери търсеното.", print: sheet([genAng, genPer, genSeg, genChain], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
