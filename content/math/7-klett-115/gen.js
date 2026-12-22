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
  // Урок 115 „Неравенство на триъгълника“ (стр. 68–69)
  function can(s) { var m = Math.max.apply(0, s); return s[0] + s[1] + s[2] - m > m; }
  function chkT(s) { var z = s.slice().sort(function (a, b) { return b - a; }), r = z[1] + z[2]; return num(z[0]) + " " + (z[0] < r ? "<" : z[0] === r ? "=" : ">") + " " + num(z[1]) + " + " + num(z[2]); }
  var RULE = "Най-голямата страна трябва да е по-малка от сбора на другите две.";
  // 1. Съществува ли? (зад. 1)
  function genEx(lv) {
    var ch = [], seen = {}, i = 0;
    while (ch.length < 5 && i++ < 200) { var a = ri(3, 14), b = ri(3, 14), k = pick([0, 0, 1, 2]), c = k === 0 ? ri(Math.abs(a - b) + 1, a + b - 1) : k === 1 ? a + b : a + b + ri(1, 5), s = shuffle([a, b, c]), key = s.slice().sort().join(); if (seen[key]) continue; seen[key] = 1;
      var u = lv === 1 ? [0, 0, 0] : shuffle([0, pick([0, 1]), pick([1, 2])]), t = s.map(function (v, j) { return u[j] === 0 ? v + " cm" : u[j] === 1 ? num(v / 10) + " dm" : v * 10 + " mm"; }).join(", "); ch.push({ t: t, ok: can(s), s: s }); }
    if (!ch.some(function (z) { return z.ok; }) || ch.every(function (z) { return z.ok; })) return genEx(lv);
    return { key: ch.map(function (z) { return z.t; }).join("|"), q: "Дадени са тройки отсечки.", ask: "Отбележи всички, които могат да са страни на триъгълник.", chips: ch, why: ch.map(function (z) { return z.t + ": " + chkT(z.s) + (z.ok ? " — да" : " — не"); }).join(";\n") + ".", wrong: (lv === 2 ? "Превърни в сантиметри. " : "") + "Сравни най-голямата със сбора на другите две. Равни ли са — пак няма триъгълник.",
      steps: (lv === 2 ? [S("Превърни в сантиметри.", ch.map(function (z) { return z.s.join("; "); }).join("\n"), "1 dm = 10 cm, 10 mm = 1 cm.")] : []).concat([S("Какво проверяваме?", "най-голямата < сбора на другите две", "Стига да проверим само нея."), S("Провери всяка тройка.", ch.map(function (z) { return chkT(z.s) + (z.ok ? " — да" : " — не"); }).join("\n"), "При равенство отсечките лягат на една права.")]) };
  }
  // 2. Третата страна на равнобедрен (зад. 2)
  function genIso(lv) {
    var a = ri(2, 12) + (lv === 2 ? pick([0, 0.5]) : 0), b = ri(2, 20); if (a === b || 2 * Math.min(a, b) === Math.max(a, b)) return genIso(lv); var lo = Math.min(a, b), hi = Math.max(a, b), two = 2 * lo > hi, q = "Две от страните на равнобедрен триъгълник са " + cm(a) + " и " + cm(b) + "."; if (lv === 1 && two) return genIso(lv); if (lv === 2 && !two && Math.random() < 0.5) return genIso(lv);
    var s1 = S("Ако третата е " + cm(lo) + ", има ли триъгълник?", num(lo) + "; " + num(lo) + "; " + num(hi) + ":  " + chkT([lo, lo, hi]) + (two ? " — да" : " — не"), RULE), s2 = S("Ако третата е " + cm(hi) + "?", num(hi) + "; " + num(hi) + "; " + num(lo) + ":  " + chkT([hi, hi, lo]) + " — да", "");
    if (two) return { key: "t" + a + "_" + b, q: q, ask: "Колко може да е третата страна? Има два случая.", fields: [{ label: "", val: lo, after: "cm" }, { label: "или", val: hi, after: "cm" }], anyOrder: true, check: false, why: "И двата случая са възможни: " + chkT([lo, lo, hi]) + " и " + chkT([hi, hi, lo]) + ". Третата страна е " + cm(lo) + " или " + cm(hi) + ".", hints: ["Третата е равна на една от двете.", "Провери неравенството на триъгълника."], steps: [s1, s2, S("Какъв е изводът?", cm(lo) + " или " + cm(hi), "")] };
    return { key: "o" + a + "_" + b, q: q, ask: "Намери третата страна и периметъра.", fields: [F("третата", hi), F("P", 2 * hi + lo)], check: false, why: "Не може да е " + cm(lo) + ", защото " + chkT([lo, lo, hi]) + ". Третата страна е " + cm(hi) + ", P = " + num(hi) + " + " + num(hi) + " + " + num(lo) + " = " + cm(2 * hi + lo) + ".", wrong: "Провери неравенството на триъгълника за твоя отговор.", hints: ["Третата е равна на една от двете. На коя?", "Може ли " + num(lo) + ", " + num(lo) + " и " + num(hi) + "?"], steps: [s1, s2, S("Колко е периметърът?", num(hi) + " + " + num(hi) + " + " + num(lo) + " = " + cm(2 * hi + lo), "")] };
  }
  // 3. Между кои числа е третата страна? (теоремата и следствието)
  function genRange(lv) {
    var a = ri(3, 15) + (lv === 2 ? pick([0, 0.5]) : 0), b = ri(3, 15); if (a === b) return genRange(lv); var lo = Math.abs(a - b), hi = a + b, mn = Math.floor(lo) + 1, mx = Math.ceil(hi) - 1, st = [S("Какво казва неравенството на триъгълника?", "c < " + num(a) + " + " + num(b) + " = " + num(hi), "Всяка страна е по-малка от сбора на другите две."), S("А следствието?", "c > " + num(Math.max(a, b)) + " − " + num(Math.min(a, b)) + " = " + num(lo), "Всяка страна е по-голяма от разликата на другите две.")], q = "Две страни на триъгълник са " + cm(a) + " и " + cm(b) + ".", w = num(lo) + " < c < " + num(hi);
    if (lv === 1 || Math.random() < 0.3) return { key: "r" + a + "_" + b, q: q, ask: "Между кои числа е третата страна c?", fields: [{ label: "повече от", val: lo, after: "cm" }, { label: "по-малко от", val: hi, after: "cm" }], check: false, why: "Разликата е " + num(lo) + ", сборът е " + num(hi) + " ⇒ " + w + ".", hints: ["По-малка е от сбора им.", "По-голяма е от разликата им."], steps: st.concat([S("Запиши двойното неравенство.", w, "")]) };
    return { key: "R" + a + "_" + b, q: q + " Третата страна е цяло число сантиметри.", ask: "Колко най-малко и колко най-много може да е? Колко са възможностите?", fields: [{ label: "най-малко:", val: mn, after: "cm" }, { label: "най-много:", val: mx, after: "cm" }, { label: "брой:", val: mx - mn + 1 }], check: false, why: w + ". Целите стойности са от " + mn + " до " + mx + " — общо " + (mx - mn + 1) + ".", hints: [w + ".", "Границите не влизат — неравенствата са строги."], steps: st.concat([S("Кои цели числа влизат?", "от " + mn + " до " + mx, "Неравенствата са строги."), S("Колко са?", mx + " − " + mn + " + 1 = " + (mx - mn + 1), "")]) };
  }
  // 4. С уравнение (задача 1, зад. 3 и 4)
  function genEqn(lv) {
    var k = pick(lv === 1 ? [0, 0, 1] : [0, 1, 2, 3]), x = ri(4, 16), d = ri(1, 6), e = ri(1, 5), s, txt, P, ex;
    if (k === 0) { if (x <= d) return genEqn(lv); s = [x, x - d, x - d]; txt = "равнобедрен триъгълник, на който бедрото е с " + d + " cm по-малко от основата"; ex = "x + (x − " + d + ") + (x − " + d + ")"; }
    if (k === 1) { if (x <= d) return genEqn(lv); s = [x, x - d, x + e]; txt = "триъгълник, на който едната страна е с " + d + " cm по-голяма от втората и с " + e + " cm по-малка от третата"; ex = "x + (x − " + d + ") + (x + " + e + ")"; }
    if (k === 2) { if (x <= d) return genEqn(lv); s = [x, 2 * x, x - d]; if (Math.random() < 0.5) s = [x, 2 * x, x + d]; txt = "триъгълник, на който едната страна е два пъти по-малка от втората и с " + d + " cm " + (s[2] > x ? "по-малка" : "по-голяма") + " от третата"; ex = "x + 2x + (x " + (s[2] > x ? "+ " : "− ") + d + ")"; }
    if (k === 3) { s = [x, 3 * x, 3 * x - d]; if (s[2] <= 0) return genEqn(lv); txt = "триъгълник, на който втората страна е 3 пъти по-голяма от първата, а третата е с " + d + " cm по-малка от втората"; ex = "x + 3x + (3x − " + d + ")"; }
    if (Math.max.apply(0, s) > 40 || Math.min.apply(0, s) < 1) return genEqn(lv); P = s[0] + s[1] + s[2]; var y = can(s), f = function (z, v) { return (v ? "да, " : "не, ") + z.join(", ") + " cm" + (v ? "" : " не стават"); }, s2 = [s[0] + 1, s[1] + 1, s[2] - 2 > 0 ? s[2] - 2 : s[2] + 1], ans = f(s, y);
    return Q("e" + k + s, "Периметърът е " + P + " cm.", ans, [f(s, !y), f(s2, true), f(s2, false)], ex + " = " + P + " ⇒ x = " + x + ". Страните: " + s.join(", ") + " cm. " + chkT(s) + " ⇒ " + (y ? "съществува." : "не съществува."), { ask: "Съществува ли " + txt + "?", wrong: "Намери страните с уравнение, после провери неравенството на триъгълника.",
      steps: [S("Как изразяваме страните?", ex.replace(/ \+ (?=\(|2x|3x)/g, ";  ").replace(/[()]/g, ""), "x е " + (k === 0 ? "основата." : "първата страна.")), S("Реши уравнението.", ex + " = " + P + " ⇒ x = " + x, ""), S("Колко са страните?", s.join(", ") + " cm", ""), S("Може ли да са страни на триъгълник?", chkT(s) + (y ? " — да" : " — не"), RULE)] });
  }
  // 5. Хвани грешката
  var genProof = proof([
    { k: "m", prob: "M е точка във вътрешността на △ABC. Докажи, че AM + BM + CM е повече от половината периметър.", fig: function () { var P = byAng(58, 52); P.M = [0.5, 0.42]; return geo(P, { poly: ["ABC"], seg: [["AM", RED], ["BM", RED], ["CM", RED]], at: { M: [16, 0] }, h: 200 }); },
      L: [["В △ABM: AM + BM > AB", "Какво дава △ABM?", "Неравенство на триъгълника."], ["В △BCM: BM + CM > BC", "А △BCM?", ""], ["В △ACM: AM + CM > AC", "А △ACM?", ""], ["⇒ 2(AM + BM + CM) > AB + BC + AC", "Събери трите неравенства.", "Всяка от отсечките AM, BM, CM се среща два пъти."], ["⇒ AM + BM + CM > (AB + BC + AC)/2", "Раздели на 2.", "Положително число — знакът остава."]],
      E: [[1, "В △BCM: BM + CM < BC", "Сборът на две страни е по-ГОЛЯМ от третата."], [3, "⇒ AM + BM + CM > AB + BC + AC", "При събирането всяка отсечка се среща два пъти — отляво има 2(AM + BM + CM)."], [4, "⇒ AM + BM + CM > 2(AB + BC + AC)", "Делим двете страни на 2, не умножаваме дясната."]] },
    { k: "c", prob: "CM е медиана в △ABC. Докажи, че CM е по-малка от половината от сбора AC + BC.", fig: function () { var P = byAng(62, 50); P.M = [0.5, 0]; P.D = [1 - P.C[0], -P.C[1]]; return geo(P, { poly: ["ABC"], seg: [["CM", RED], ["MD", RED, true], ["AD", BLU, true]], tick: [["AM", 1], ["MB", 1], ["CM", 2], ["MD", 2]], at: { M: [16, -12] }, h: 270 }); },
      L: [["Продължаваме CM до D така, че MD = CM", "Какво построяваме?", ""], ["△ADM ≅ △BCM (I признак) ⇒ AD = BC", "Кои триъгълници са еднакви?", "AM = BM, MD = MC, противоположни ъгли при M."], ["В △ADC: CD < AC + AD", "Какво дава △ADC?", "Неравенство на триъгълника."], ["CD = 2 · CM и AD = BC ⇒ 2 · CM < AC + BC", "Замести.", ""], ["⇒ CM < (AC + BC)/2", "Раздели на 2.", ""]],
      E: [[1, "△ADM ≅ △BCM (I признак) ⇒ AD = AC", "На AD отговаря BC: A ↔ B, D ↔ C."], [2, "В △ADC: CD > AC + AD", "Всяка страна е по-МАЛКА от сбора на другите две."], [3, "CD = CM и AD = BC ⇒ CM > AC + BC", "CD = CM + MD = 2 · CM, а знакът остава <."]] },
    { k: "p", prob: "Докажи, че всяка страна c на триъгълник е по-малка от половината периметър P.", fig: function () { return geo(byAng(55, 48), { poly: ["ABC"], lab: [["AB", "c"], ["BC", "a"], ["AC", "b"]], h: 190 }); },
      L: [["c < a + b", "От какво тръгваме?", "Неравенство на триъгълника."], ["⇒ c + c < a + b + c", "Прибави c към двете страни.", "Знакът остава."], ["⇒ 2c < P", "Какво е a + b + c?", "Периметърът."], ["⇒ c < P/2", "Раздели на 2.", ""]],
      E: [[1, "⇒ c + c < a + b", "Прибавяме c и към двете страни: отдясно става a + b + c."], [2, "⇒ 2c > P", "Знакът не се променя."], [3, "⇒ c < 2P", "Делим двете страни на 2."]] },
    { k: "q", lv: 2, prob: "Докажи, че в четириъгълника ABCD страната AD е по-малка от сбора на другите три.", fig: function () { return geo({ A: [0, 0], B: [0.3, 0.9], C: [1.3, 1], D: [1.8, 0] }, { poly: ["ABCD"], seg: [["AC", RED]], h: 190 }); },
      L: [["Построяваме диагонала AC", "Как да получим триъгълници?", ""], ["В △ABC: AC < AB + BC", "Какво дава △ABC?", ""], ["В △ACD: AD < AC + CD", "Какво дава △ACD?", ""], ["⇒ AD < AB + BC + CD", "Какво следва?", "AC < AB + BC, затова AC + CD < AB + BC + CD."]],
      E: [[1, "В △ABC: AC > AB + BC", "Всяка страна е по-МАЛКА от сбора на другите две."], [2, "В △ACD: AD > AC + CD", "Всяка страна е по-МАЛКА от сбора на другите две."], [3, "⇒ AD < AB + BC", "Изпуснато е CD."]] }
  ]);
  var MG = { genEx: genEx, genIso: genIso, genRange: genRange, genEqn: genEqn, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 115", title: "Неравенство на триъгълника", color: "#2F6FDB",
    introRule: "Всяка страна в триъгълник е <b>по-малка от сбора</b> на другите две и <b>по-голяма от разликата</b> им. За да проверим дали три отсечки стават за триъгълник, стига да сравним <b>най-голямата</b> със сбора на другите две. При равенство триъгълник няма — отсечките лягат на една права.",
    levels: [["основно", "цели сантиметри"], ["като в учебника", "мерни единици, два случая, уравнение"]],
    cards: [{ title: "Има ли такъв триъгълник?", n: 3, kind: "chips", gen: "genEx", rule: "Най-голямата < сбора на другите две." },
      { title: "Равнобедрен", n: 3, kind: "inputs", gen: "genIso", rule: "Третата е равна на една от двете. Провери дали става.", rule2: "Провери и двете възможности." },
      { title: "Третата страна", n: 3, kind: "inputs", gen: "genRange", rule: "Между разликата и сбора на другите две." },
      { title: "С уравнение", n: 3, kind: "quiz", gen: "genEqn", rule: "Намери страните, после провери." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "В кой триъгълник сме? По-малко или по-голямо?" }],
    printLead: "Реши задачите.", print: sheet([genIso, genRange, genEqn], 9) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
