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
  // Урок 134 „Организиране и представяне на данни“ (стр. 98–99)
  var COL = ["#2F6FDB", "#E8743B", "#1E9E6A", "#8A4FD8"];
  var CTX = [["Любим спорт на учениците", "ученици", ["футбол", "волейбол", "плуване", "тенис"]], ["Как учениците идват на училище", "ученици", ["пеша", "с автобус", "с кола", "с колело"]], ["Прочетени книги по вид", "книги", ["приключенски", "фантастика", "исторически", "поезия"]], ["Продадени напитки", "напитки", ["вода", "сок", "чай", "айран"]], ["Домашни любимци в квартала", "любимци", ["кучета", "котки", "папагали", "хамстери"]]];
  function parts() { for (;;) { var a = ri(3, 10) * 5, b = ri(2, 8) * 5, c = ri(1, 6) * 5, d = 100 - a - b - c; if (d >= 5 && d % 5 === 0 && [a, b, c, d].filter(function (v, i, s) { return s.indexOf(v) === i; }).length === 4) return shuffle([a, b, c, d]); } }
  function tab(heads, rows) { return { html: '<table class="tbl"><tr>' + heads.map(function (h) { return "<th>" + h + "</th>"; }).join("") + "</tr>" + rows.map(function (r) { return "<tr>" + r.map(function (v) { return "<td>" + v + "</td>"; }).join("") + "</tr>"; }).join("") + "</table>" }; }
  function pie(vals, labs, shown) {   // vals — проценти
    var a = -90, s = "", X = 105, Y = 105, r = 88; vals.forEach(function (v, i) { var b = a + v * 3.6, p = function (d, q) { return (X + q * Math.cos(R(d))).toFixed(1) + " " + (Y + q * Math.sin(R(d))).toFixed(1); }, m = (a + b) / 2;
      s += '<path d="M' + X + " " + Y + " L" + p(a, r) + " A" + r + " " + r + " 0 " + (v > 50 ? 1 : 0) + " 1 " + p(b, r) + 'Z" fill="' + COL[i] + '" stroke="#fff" stroke-width="2.5"/>'; if (shown[i]) s += G.tx(X + 60 * Math.cos(R(m)), Y + 60 * Math.sin(R(m)) + 5, shown[i], "#fff", v < 8 ? 12 : 15); a = b; });
    labs.forEach(function (l, i) { var y = 48 + i * 32; s += '<rect x="212" y="' + (y - 13) + '" width="16" height="16" rx="4" fill="' + COL[i] + '"/>' + G.tx(236, y + 1, l, INK, 15, "start"); });
    return G.svg(360, 212, s);
  }
  function bars(vals, labs, step) {
    var top = Math.ceil(Math.max.apply(0, vals) / step) * step, n = top / step, H = 150, y0 = 175, s = ""; for (var i = 0; i <= n; i++) { var y = y0 - H * i / n; s += '<line x1="38" y1="' + y.toFixed(1) + '" x2="350" y2="' + y.toFixed(1) + '" stroke="' + (i ? "#D9DEE7" : INK) + '" stroke-width="' + (i ? 1.5 : 2.5) + '"/>' + G.tx(30, y + 5, i * step, "#6B7385", 13, "end"); }
    vals.forEach(function (v, k) { var h = H * v / top, x = 50 + k * 76; s += '<rect x="' + x + '" y="' + (y0 - h).toFixed(1) + '" width="50" height="' + h.toFixed(1) + '" rx="3" fill="#2F6FDB"/>' + G.tx(x + 25, y0 + 19, labs[k], INK, 12); }); return G.svg(360, 202, s);
  }
  function FP(l, v) { return { label: l + " =", val: v, after: "%" }; }
  function FN(l, v, a) { return { label: l + " =", val: v, after: a || "" }; }
  // 1. От брой към процент
  function genTab(lv) {
    var c = pick(CTX), p = parts(), N = pick(lv === 1 ? [20, 40, 100, 200] : [60, 80, 120, 160, 180, 240]), v = p.map(function (x) { return x * N / 100; }), i = ri(0, 3), j = (i + ri(1, 3)) % 4, L4 = c[2];
    if (lv === 1) return { key: L4[0] + p + N + i + j, fig: tab([c[0], "брой"], L4.map(function (l, k) { return [l, v[k]]; })), q: "В таблицата са данни за " + N + " " + c[1] + ".", ask: "Колко процента са „" + L4[i] + "“ и колко — „" + L4[j] + "“?", fields: [FP(L4[i], p[i]), FP(L4[j], p[j])], check: false, why: v[i] + " : " + N + " · 100 = " + p[i] + "%, " + v[j] + " : " + N + " · 100 = " + p[j] + "%.", hints: ["Раздели броя на общия брой и умножи по 100."], steps: [S("Как намираме процента?", "брой : общ брой · 100%", ""), S("Колко процента са „" + L4[i] + "“?", v[i] + " : " + N + " · 100 = " + p[i] + "%", ""), S("Колко процента са „" + L4[j] + "“?", v[j] + " : " + N + " · 100 = " + p[j] + "%", "")] };
    var o = v.map(function (x, k) { return k === i ? "?" : x; }), rest = v.filter(function (x, k) { return k !== i; });
    return { key: L4[0] + p + N + "x" + i, fig: tab([c[0], "брой"], L4.map(function (l, k) { return [l, o[k]]; }).concat([["общо", N]])), q: "В таблицата липсва едно число.", ask: "Намери го и пресметни колко процента от всички са „" + L4[i] + "“.", fields: [FN("брой", v[i]), FP("процент", p[i])], check: false, why: N + " − " + rest.join(" − ") + " = " + v[i] + ". " + v[i] + " : " + N + " · 100 = " + p[i] + "%.", hints: ["Извади другите три числа от общия брой."], steps: [S("Кое число липсва?", N + " − " + rest.join(" − ") + " = " + v[i], "Сборът е " + N + "."), S("Колко процента са?", v[i] + " : " + N + " · 100 = " + p[i] + "%", "")] };
  }
  // 2. От процент към брой
  function genPct(lv) {
    var c = pick(CTX), p = parts(), N = pick(lv === 1 ? [20, 40, 60, 100, 200] : [80, 120, 140, 160, 240, 300]), i = ri(0, 3), j = (i + ri(1, 3)) % 4, l = c[2], v = p[i] * N / 100, w = p[j] * N / 100, sh = p.map(function (x) { return x + "%"; });
    if (lv === 1) return { key: "a" + l[0] + p + N + i, fig: pie(p, l, sh), q: c[0] + ". Общият брой е " + N + ".", ask: "Колко на брой са „" + l[i] + "“ и колко — „" + l[j] + "“?", fields: [FN(l[i], v), FN(l[j], w)], check: false, why: p[i] + "% от " + N + " = " + num(p[i] / 100) + " · " + N + " = " + v + ". " + p[j] + "% от " + N + " = " + num(p[j] / 100) + " · " + N + " = " + w + ".", hints: ["p% от N е p : 100 · N."], steps: [S("Как намираме броя?", "процент : 100 · общ брой", ""), S("Колко са „" + l[i] + "“?", num(p[i] / 100) + " · " + N + " = " + v, ""), S("Колко са „" + l[j] + "“?", num(p[j] / 100) + " · " + N + " = " + w, "")] };
    return { key: "b" + l[0] + p + N + i, fig: pie(p, l, sh), q: c[0] + ". „" + l[i] + "“ са " + v + " на брой.", ask: "Колко са всички и колко са „" + l[j] + "“?", fields: [FN("всички", N), FN(l[j], w)], check: false, why: p[i] + "% са " + v + " ⇒ всички са " + v + " : " + num(p[i] / 100) + " = " + N + ". „" + l[j] + "“: " + num(p[j] / 100) + " · " + N + " = " + w + ".", hints: ["Първо намери общия брой."], steps: [S("Колко са всички?", v + " : " + num(p[i] / 100) + " = " + N, p[i] + "% от всички са " + v + "."), S("Колко са „" + l[j] + "“?", num(p[j] / 100) + " · " + N + " = " + w, "")] };
  }
  // 3. Ъгъл на сектор
  var EXP = ["храна", "сметки", "дрехи", "спестявания"];
  function genSec(lv) {
    var p = parts(), i = ri(0, 3);
    if (lv === 1) { var c = pick(CTX), l = c[2], rev = Math.random() < 0.4, g = Math.round(p[i] * 3.6), s1 = S("Колко градуса е 1%?", "360° : 100 = 3,6°", "Целият кръг е 100%.");
      if (rev) return { key: "r" + p[i], fig: pie(p, l, l.map(function (x, k) { return k === i ? g + "°" : ""; })), q: "Секторът „" + l[i] + "“ в кръговата диаграма е с ъгъл " + g + "°.", ask: "Колко процента са „" + l[i] + "“?", fields: [FP("процент", p[i])], check: false, why: g + " : 3,6 = " + p[i] + "%.", hints: ["1% е 3,6°."], steps: [s1, S("Колко процента са " + g + "°?", g + " : 3,6 = " + p[i] + "%", "")] };
      return { key: "a" + p[i], fig: pie(p, l, p.map(function (x) { return x + "%"; })), q: c[0] + ".", ask: "Колко градуса е ъгълът на сектора „" + l[i] + "“?", fields: [FN("ъгълът", g, "°")], check: false, why: "1% е 3,6° ⇒ " + p[i] + " · 3,6° = " + g + "°.", hints: ["Целият кръг е 360° — това са 100%."], steps: [s1, S("Колко градуса са " + p[i] + "%?", p[i] + " · 3,6° = " + g + "°", "")] }; }
    var N = ri(4, 16) * 200, gs = p.map(function (x) { return Math.round(x * 3.6); }), e = p[i] * N / 100;
    return { key: "e" + p + N + i, fig: pie(p, EXP, gs.map(function (x) { return x + "°"; })), q: "Семейство има месечен доход " + N + " €. Диаграмата показва как го разпределя.", ask: "Колко процента и колко евро са за „" + EXP[i] + "“?", fields: [FP("процент", p[i]), FN("сума", e, "€")], check: false, why: gs[i] + "° : 3,6° = " + p[i] + "%. " + num(p[i] / 100) + " · " + N + " = " + e + " €.", hints: ["1% е 3,6°.", "После намери толкова процента от " + N + " €."], steps: [S("Колко градуса е 1%?", "360° : 100 = 3,6°", ""), S("Колко процента са " + gs[i] + "°?", gs[i] + " : 3,6 = " + p[i] + "%", ""), S("Колко евро са?", num(p[i] / 100) + " · " + N + " = " + e + " €", "")] };
  }
  // 4. Правоъгълна диаграма
  var BC = [["Продадени билети", ["пон.", "вт.", "ср.", "чет."]], ["Ученици в кръжоците", ["шах", "танци", "хор", "роботика"]], ["Посетители в музея", ["май", "юни", "юли", "август"]]];
  function genBar(lv) {
    var c = pick(BC), st = pick([5, 10, 20]), v, sum, l = c[1]; do { v = [0, 0, 0, 0].map(function () { return ri(1, 7) * st; }); sum = v[0] + v[1] + v[2] + v[3]; } while (new Set(v).size < 4 || (lv === 2 && (sum % 4 || !Number.isInteger(100 * Math.max.apply(0, v) / sum)))); var mx = Math.max.apply(0, v), mn = Math.min.apply(0, v), f = bars(v, l, st), s0 = S("Какво четем от диаграмата?", l.map(function (x, i) { return x + " — " + v[i]; }).join(", "), "Едно деление е " + st + ".");
    if (lv === 1) return { key: c[0] + v, fig: f, q: c[0] + ".", ask: "Колко са общо и с колко най-голямото число е по-голямо от най-малкото?", fields: [FN("общо", sum), FN("разликата", mx - mn)], check: false, why: v.join(" + ") + " = " + sum + ". " + mx + " − " + mn + " = " + (mx - mn) + ".", hints: ["Прочети височината на всеки стълб."], steps: [s0, S("Колко са общо?", v.join(" + ") + " = " + sum, ""), S("Колко е разликата?", mx + " − " + mn + " = " + (mx - mn), "")] };
    var i = v.indexOf(mx), p = 100 * mx / sum;
    return { key: c[0] + v + "p", fig: f, q: c[0] + ".", ask: "Колко е средното аритметично и колко процента от всички са „" + l[i] + "“?", fields: [FN("средното", sum / 4), FP(l[i], p)], check: false, why: "Общо " + sum + ". Средно " + sum + " : 4 = " + sum / 4 + ". " + mx + " : " + sum + " · 100 = " + p + "%.", hints: ["Първо намери общия брой."], steps: [s0, S("Колко са общо?", v.join(" + ") + " = " + sum, ""), S("Колко е средното?", sum + " : 4 = " + sum / 4, ""), S("Колко процента са „" + l[i] + "“?", mx + " : " + sum + " · 100 = " + p + "%", "")] };
  }
  // 5. Кое твърдение е вярно?
  function genTrue(lv) {
    var c = pick(CTX), l = c[2], p = parts(), N = pick([40, 60, 80, 120, 200]), o = [0, 1, 2, 3].sort(function (a, b) { return p[b] - p[a]; }), good = [], bad = [], n = function (i) { return "„" + l[i] + "“"; };
    function add(t, ok, w) { (ok ? good : bad).push([t, w]); }
    for (var i = 0; i < 4; i++) { var j = (i + 1) % 4, w = p[i] + "%"; add(n(i) + " са повече от половината", p[i] > 50, w + (p[i] > 50 ? " > 50%" : " ≤ 50%")); add(n(i) + " са точно една четвърт", p[i] === 25, w + (p[i] === 25 ? " = 25%" : " ≠ 25%"));
      var k = pick([0, 5, -5]), q = Math.round((p[i] / 100 * N) + k * N / 100); add(n(i) + " са " + q + " на брой", k === 0, num(p[i] / 100) + " · " + N + " = " + num(p[i] / 100 * N)); add(n(i) + " и " + n(j) + " заедно са повече от половината", p[i] + p[j] > 50, p[i] + "% + " + p[j] + "% = " + (p[i] + p[j]) + "%");
      if (lv === 2) { var g = Math.round(p[i] * 3.6), z = pick([0, 18]); add("ъгълът на сектора " + n(i) + " е " + (g + z) + "°", z === 0, p[i] + " · 3,6° = " + g + "°"); } }
    add(n(o[0]) + " са най-много", true, p[o[0]] + "% е най-големият дял"); add(n(o[1]) + " са най-много", false, "най-големият дял е " + p[o[0]] + "%");
    var a = pick(good), b = shuffle(bad).slice(0, 2);
    return Q(p + a[0] + N + b[0][0], c[0] + " — общо " + N + " на брой.", a[0], b.map(function (x) { return x[0]; }), "Вярно е: " + a[0] + ", защото " + a[1] + ".", { fig: pie(p, l, p.map(function (x) { return x + "%"; })), ask: "Кое твърдение е вярно?", wrong: "Провери всяко твърдение с числата от диаграмата.", steps: b.map(function (x) { return S("Вярно ли е, че " + x[0] + "?", "не: " + x[1], ""); }).concat([S("Вярно ли е, че " + a[0] + "?", "да: " + a[1], "")]) });
  }
  var MG = { genTab: genTab, genPct: genPct, genSec: genSec, genBar: genBar, genTrue: genTrue, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 134", title: "Организиране и представяне на данни", color: "#2F6FDB",
    introRule: "Данните подреждаме в <b>таблица</b> и ги показваме с <b>диаграма</b>. Процентът е <b>брой : общ брой · 100</b>. В кръговата диаграма целият кръг е 100% = 360°, затова <b>1% е 3,6°</b>, а 25% са 90°. В правоъгълната диаграма числото е височината на стълба.",
    levels: [["основно", "четем и пресмятаме"], ["като в учебника", "липсващи данни, семеен бюджет, средно"]],
    cards: [{ title: "От брой към процент", n: 3, kind: "inputs", gen: "genTab", rule: "брой : общ брой · 100." }, { title: "От процент към брой", n: 3, kind: "inputs", gen: "genPct", rule: "процент : 100 · общ брой." }, { title: "Ъгъл на сектора", n: 3, kind: "inputs", gen: "genSec", rule: "1% = 3,6°." },
      { title: "Правоъгълна диаграма", n: 3, kind: "inputs", gen: "genBar", rule: "Първо виж колко е едно деление." }, { title: "Кое е вярно?", n: 3, kind: "quiz", gen: "genTrue", rule: "Провери всяко твърдение с числа." }],
    printLead: "Разчети данните и пресметни.", print: sheet([genTab, genPct, genSec, genBar], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
