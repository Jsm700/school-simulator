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
  // Урок 96 „Признак за еднаквост на правоъгълни триъгълници“ (стр. 35–36)
  var KIND = ["два катета", "катет и остър ъгъл", "хипотенуза и остър ъгъл", "катет и хипотенуза", "не следва, че са еднакви"];
  function rtl(p, q) { return { C: [0, 0], A: [p, 0], B: [0, q] }; }   // прав ъгъл при C
  // 1. Кои са еднакви? (зад. 3)
  function genPair(lv) {
    var rot = shuffle([0, 80, 160, 250]), it = [];
    function item(P, o, good) { o.poly = ["ABC"]; o.right = ["ACB"]; it.push({ good: good, P: turn(P, rot[it.length], Math.random() < 0.5), o: o }); }
    if (lv === 1) {
      var h = ri(9, 12), l = h - pick([3, 4]), r = Math.sqrt(h * h - l * l), l2 = l + 2, t = function () { return { lab: [["AC", l + "", BLU], ["AB", h + "", RED]] }; };
      item(rtl(l, r), t(), true); item(rtl(l, r), t(), true); item(rtl(l, h), { lab: [["AC", l + "", BLU], ["BC", h + "", RED]] }, false); item(rtl(l2, Math.sqrt(h * h - l2 * l2)), { lab: [["AC", l2 + "", BLU], ["AB", h + "", RED]] }, false);
      var q = pairOf(it, 82); return Q("p" + h + l + q.ans, "Страните са в cm.", q.ans, q.wrong, "При " + q.ans + " равни са хипотенузата (" + h + " cm) и катетът (" + l + " cm). При другите " + h + " cm е катет или катетът е друг.", { fig: q.fig, ask: "Кои два триъгълника са еднакви?", wrong: "Коя страна е хипотенузата? Тя е срещу правия ъгъл.",
        steps: [S("При кои триъгълници хипотенузата е " + h + " cm?", "три от четирите", "Хипотенузата е срещу правия ъгъл. При единия " + h + " cm е катет."), S("При кои от тях катетът е " + l + " cm?", q.ans, ""), S("Защо са еднакви?", "катет и хипотенуза", "Признак за еднаквост на правоъгълни триъгълници.")] });
    }
    var a = ri(33, 40), b = 90 - a, u = ri(5, 9), c = Math.cos(R(a)), s = Math.sin(R(a)), T = rtl(c, s), A1 = ["BAC", INK, a + "°", 18, true], B1 = ["ABC", INK, b + "°", 18, true], hy = [["AB", u + "", RED]];
    item(T, { lab: hy, ang: [A1] }, true); item(T, { lab: hy, ang: [B1] }, true); item(rtl(1, s / c), { lab: [["AC", u + "", RED]], ang: [A1] }, false); var w = (u + 2) / u; item(rtl(c * w, s * w), { lab: [["AB", (u + 2) + "", RED]], ang: [A1] }, false);
    var z = pairOf(it, 82); return Q("q" + a + u + z.ans, "Страните са в cm.", z.ans, z.wrong, "90° − " + b + "° = " + a + "°. При " + z.ans + " хипотенузата е " + u + " cm и острият ъгъл е " + a + "°. При другите " + u + " cm е катет или хипотенузата е друга.", { fig: z.fig, ask: "Кои два триъгълника са еднакви?", wrong: "Намери втория остър ъгъл и виж дали страната е катет или хипотенуза.",
      steps: [S("Един от триъгълниците е с ъгъл " + b + "°. Колко е другият му остър ъгъл?", "90° − " + b + "° = " + a + "°", "Острите ъгли имат сбор 90°."), S("При кои страната " + u + " cm е хипотенуза?", z.ans, "Срещу правия ъгъл."), S("Защо са еднакви?", "хипотенуза и остър ъгъл", "")] });
  }
  // 2. По кой признак?
  function genWhich(lv) {
    var k = pick([0, 1, 2, 3, 3, 4]), P = rtl(1.35, 0.85), o = { poly: ["ABC"], right: ["ACB"], tick: [], ang: [] }, n = names(lv), sw = Math.random() < 0.5, eq, N0 = ["A", "B", "C"];
    var leg = sw ? 1 : 0, L1 = sw ? "BC" : "AC", V = ["BAC", "ABC"], ac = Math.random() < 0.5 ? 0 : 1; function es(i, j) { return sd(N0, i, j) + " = " + sd(n, i, j); } function ea(i) { return an(N0, i) + " = " + an(n, i); }
    if (k === 0) { o.tick = [["AC", 1, RED], ["BC", 2, BLU]]; eq = [es(0, 2), es(1, 2)]; } if (k === 1) { o.tick = [[L1, 1, RED]]; o.ang = [[V[ac], BLU]]; eq = [es(leg, 2), ea(ac)]; } if (k === 2) { o.tick = [["AB", 1, RED]]; o.ang = [[V[ac], BLU]]; eq = [es(0, 1), ea(ac)]; }
    if (k === 3) { o.tick = [["AB", 1, RED], [L1, 2, BLU]]; eq = [es(0, 1), es(leg, 2)]; } if (k === 4) { o.ang = [["BAC", BLU], ["ABC", GRN]]; eq = [ea(0), ea(1)]; }
    var ans = KIND[k], ex = k === 4 ? "Ъглите са равни, но няма нито една равна страна. Може да са с различна големина." : "Равни са " + ans + ".", x = { ask: "Кои равни елементи показват, че триъгълниците са еднакви?", wrong: "Намери правия ъгъл. Страната срещу него е хипотенузата, другите две са катети.", steps: [S("Коя страна е хипотенузата?", lv === 1 ? "страната срещу правия ъгъл" : "AB и " + sd(n, 0, 1), "Правите ъгли са при " + (lv === 1 ? "означените върхове." : "C и " + n[2] + ".")), S("Какво е дадено?", ex, ""), S("Какъв е изводът?", ans, k === 4 ? "Трябва поне една равна страна." : "")] };
    if (lv === 1) { o.noNames = true; var g2 = k === 4 ? rtl(0.85, 0.85 * 0.85 / 1.35) : P, o2 = { poly: o.poly, right: o.right, tick: o.tick, ang: o.ang, noNames: true }, ks = 85; x.fig = G.svg(380, 160, geoI(P, o, 0, 0, 190, 160, ks) + geoI(turn(g2, pick([90, 180]), Math.random() < 0.5), o2, 190, 0, 190, 160, ks)); }
    var t = Q("w" + k + sw + ac + (lv === 2 ? n.join("") : ""), lv === 1 ? "Триъгълниците са правоъгълни. Еднакво отбелязаните елементи са равни." : "△ABC и △" + n.join("") + " са с прави ъгли при C и " + n[2] + ". " + shuffle(eq).join(", ") + ".", ans, shuffle(KIND.filter(function (z) { return z !== ans; })), ex, x); if (t.opts.indexOf(KIND[4]) < 0) t.opts[3] = KIND[4]; return t;
  }
  // 3. Пренеси елементите (зад. 1, 2, 4)
  function genMove(lv) {
    var h = ri(6, 20), n = names(lv), T = n.join(""), hy = sd(n, 0, 1), bc2 = sd(n, 1, 2), ac2 = sd(n, 0, 2);
    if (lv === 2 && Math.random() < 0.5) {
      var y = ri(3, 12); return { key: "t" + y, fig: geo2(rtl(Math.sqrt(3), 1), { poly: ["ABC"], right: ["ACB"], ang: [["ABC", ORG, "60°"]] }, turn(ren(rtl(Math.sqrt(3), 1), n[2] + n[0] + n[1]), pick([0, 180]), true), { poly: [T], right: [an(n, 2).slice(1)] }), q: "∢C = ∢" + n[2] + " = 90°, ∢ABC = 60°, " + hy + " = 2 · " + bc2 + " и AB = " + hy + " = " + 2 * y + " cm.", ask: "Намери ∢" + n[0] + ", ∢" + n[1] + " и BC.", fields: [F("∢" + n[0], 30, "°"), F("∢" + n[1], 60, "°"), F("BC", y)], check: false,
        why: bc2 + " = " + hy + " : 2 ⇒ ∢" + n[0] + " = 30°, ∢" + n[1] + " = 60° = ∢B. AB = " + hy + " ⇒ △ABC ≅ △" + T + " (хипотенуза и остър ъгъл). BC = " + bc2 + " = " + y + " cm.", hints: ["Катет, равен на половината хипотенуза — кой ъгъл е срещу него?", "Еднакви ли са триъгълниците?"],
        steps: [S("Колко е ∢" + n[0] + "?", bc2 + " = " + hy + " : 2 ⇒ ∢" + n[0] + " = 30°", "Катет, равен на половината хипотенуза."), S("Колко е ∢" + n[1] + "?", "90° − 30° = 60°", ""), S("Еднакви ли са?", "△ABC ≅ △" + T, "Хипотенуза и остър ъгъл: AB = " + hy + ", ∢B = ∢" + n[1] + "."), S("Колко е BC?", "BC = " + bc2 + " = " + 2 * y + " : 2 = " + y + " cm", "")] };
    }
    var b = ri(20, 70), a = 90 - b, hyp = Math.random() < 0.5, BC = Math.round(h * Math.cos(R(b)) * 10) / 10, AC = Math.round(h * Math.sin(R(b)) * 10) / 10; if (Math.abs(a - b) < 6) return genMove(lv);
    var P = byAng(a, b), g = hyp ? "AB = " + hy + " = " + h + " cm" : "AC = " + ac2 + " = " + cm(AC), al = hyp ? "AC = " + cm(AC) : "AB = " + h + " cm", askS = hyp ? ac2 : hy, val = hyp ? AC : h, how = hyp ? "хипотенуза и остър ъгъл" : "катет и остър ъгъл", A2 = "∢" + n[0], B2 = "∢" + n[1];
    return { key: "m" + b + h + hyp, fig: geo2(P, { poly: ["ABC"], right: ["ACB"], ang: [["ABC", BLU, b + "°"]] }, turn(ren(P, T), pick([0, 180]), true), { poly: [T], right: [an(n, 2).slice(1)], ang: [[an(n, 0).slice(1), ORG, a + "°"]] }), q: "∢C = ∢" + n[2] + " = 90°, " + g + ", ∢B = " + b + "°, " + A2 + " = " + a + "°. " + al + ".", ask: "Намери ∢A и " + askS + ".", fields: [F("∢A", a, "°"), F(askS, val)], check: false,
      why: "∢A = 90° − " + b + "° = " + a + "° = " + A2 + ". " + (hyp ? "Хипотенузите" : "Катетите AC и " + ac2) + " са равни ⇒ △ABC ≅ △" + T + " (" + how + ") ⇒ " + askS + " = " + (hyp ? "AC" : "AB") + " = " + cm(val) + ".", hints: ["Намери ∢A и го сравни с " + A2 + ".", "Равни са " + how + "."],
      steps: [S("Колко е ∢A?", "90° − " + b + "° = " + a + "°", "Острите ъгли имат сбор 90°."), S("Кои елементи са равни?", "∢A = " + A2 + ",  " + (hyp ? "AB = " + hy : "AC = " + ac2), ""), S("Еднакви ли са триъгълниците?", "△ABC ≅ △" + T, "По " + how + "."), S("Колко е " + askS + "?", askS + " = " + (hyp ? "AC" : "AB") + " = " + cm(val), "Съответни страни.")] };
  }
  // 4. Обща хипотенуза
  function genCom(lv) {
    var a = ri(22, 40), b = 90 - a, two = lv === 1, P = byAng(a, b); P.D = two ? [P.C[0], -P.C[1]] : [1 - P.C[0], P.C[1]];
    if (two) return { key: "k" + a, fig: geo(P, { poly: ["ADBC"], seg: [["AB", RED]], right: ["ACB", "ADB"], tick: [["AC", 1], ["AD", 1]], ang: [["BAC", ORG, a + "°"]], h: 230 }), q: "∢ACB = ∢ADB = 90°, AC = AD, ∢BAC = " + a + "°.", ask: "Намери ∢CAD и ∢CBD.", fields: [F("∢CAD", 2 * a, "°"), F("∢CBD", 2 * b, "°")], check: false, why: "AB е обща хипотенуза, AC = AD ⇒ △ABC ≅ △ABD. ∢BAD = ∢BAC = " + a + "° ⇒ ∢CAD = " + 2 * a + "°. ∢ABC = ∢ABD = " + b + "° ⇒ ∢CBD = " + 2 * b + "°.", hints: ["Коя страна е обща? Каква е тя?", "∢ABC = 90° − " + a + "°."],
      steps: [S("Защо △ABC ≅ △ABD?", "катет и хипотенуза", "AC = AD, а AB е обща хипотенуза."), S("Колко е ∢CAD?", a + "° + " + a + "° = " + 2 * a + "°", "∢BAD = ∢BAC."), S("Колко е ∢CBD?", "∢ABC = 90° − " + a + "° = " + b + "°,\n∢CBD = 2 · " + b + "° = " + 2 * b + "°", "∢ABD = ∢ABC.")] };
    var s = a, d = b - a, rev = Math.random() < 0.5;   // ∢BAC = a, ∢ABC = b; △ABC ≅ △BAD: ∢ABD = a, ∢BAD = b
    var f = geo(P, { seg: [["AB", RED], ["AC"], ["BC", BLU], ["BD"], ["AD", BLU]], right: ["ACB", "ADB"], ang: rev ? [["CAD", GRN]] : [["BAC", ORG, a + "°"]], h: 210 });
    if (!rev) return { key: "c" + a, fig: f, q: "∢ACB = ∢ADB = 90°, BC = AD, ∢BAC = " + a + "°.", ask: "Намери ∢ABD, ∢BAD и ∢CAD.", fields: [F("∢ABD", a, "°"), F("∢BAD", b, "°"), F("∢CAD", d, "°")], check: false, why: "AB е обща хипотенуза, BC = AD ⇒ △ABC ≅ △BAD. ∢ABD = ∢BAC = " + a + "°. ∢BAD = 90° − " + a + "° = " + b + "°. ∢CAD = " + b + "° − " + a + "° = " + d + "°.", hints: ["AB е обща хипотенуза. Кои катети са равни?", "A ↔ B, C ↔ D."],
      steps: [S("Защо △ABC ≅ △BAD?", "катет и хипотенуза", "BC = AD, AB е обща."), S("Колко е ∢ABD?", "∢ABD = ∢BAC = " + a + "°", "Съответни ъгли: A ↔ B."), S("Колко е ∢BAD?", "90° − " + a + "° = " + b + "°", "△ABD е правоъгълен при D."), S("Колко е ∢CAD?", b + "° − " + a + "° = " + d + "°", "∢CAD = ∢BAD − ∢BAC.")] };
    return { key: "d" + a, fig: f, q: "∢ACB = ∢ADB = 90°, BC = AD, ∢CAD = " + d + "°.", ask: "Намери ∢BAC и ∢ABC.", fields: [F("∢BAC", a, "°"), F("∢ABC", b, "°")], check: false, why: "△ABC ≅ △BAD (катет и хипотенуза) ⇒ ∢ABC = ∢BAD = x + " + d + "°, където x = ∢BAC. x + x + " + d + "° = 90° ⇒ x = " + a + "°. ∢ABC = " + b + "°.", hints: ["△ABC ≅ △BAD. Означи ∢BAC = x.", "∢BAD = x + " + d + "° = ∢ABC."],
      steps: [S("Защо △ABC ≅ △BAD?", "катет и хипотенуза", "BC = AD, AB е обща."), S("Как изразяваме ъглите?", "∢BAC = x,  ∢ABC = ∢BAD = x + " + d + "°", "∢BAD = ∢BAC + ∢CAD."), S("Какво уравнение получаваме?", "2x + " + d + "° = 90° ⇒ x = " + a + "°", "△ABC е правоъгълен."), S("Колко е ∢ABC?", a + "° + " + d + "° = " + b + "°", "")] };
  }
  // 5. Хвани грешката
  var genProof = proof([
    { k: "h", prob: "Правоъгълните △ABC и △A′B′C′ (∢C = ∢C′ = 90°) са еднакви. Докажи, че височините към хипотенузите CH и C′H′ са равни.", fig: function () { var P = byAng(35, 55); P.H = [P.C[0], 0]; return geo2(P, { poly: ["ABC"], seg: [["CH", BLU]], right: ["CHB"], ang: [["BAC", ORG]], at: { H: [0, 18] } }, ren(P, "A′B′C′H′"), { poly: ["A′B′C′"], seg: [["C′H′", BLU]], right: ["C′H′B′"], ang: [["B′A′C′", ORG]], at: { "H′": [0, 18] } }); },
      L: [["AC = A′C′, ∢A = ∢A′", "Какво дава условието?", "Съответни елементи."], ["∢AHC = ∢A′H′C′ = 90°", "Какво дават височините?", "Те са перпендикулярни на хипотенузите."], ["⇒ △AHC ≅ △A′H′C′ (хипотенуза и остър ъгъл)", "Какво следва?", "AC е срещу правия ъгъл при H — хипотенуза в △AHC."], ["⇒ CH = C′H′", "Кои страни са съответни?", "C ↔ C′, H ↔ H′."]],
      E: [[1, "∢ACH = ∢A′C′H′ = 90°", "Правият ъгъл е при петата H, не при C."], [2, "⇒ △AHC ≅ △A′H′C′ (катет и остър ъгъл)", "В △AHC страната AC е срещу правия ъгъл, значи е хипотенуза."], [3, "⇒ CH = A′H′", "На CH отговаря C′H′."]] },
    { k: "a", prob: "∢C = ∢C′ = 90°, AC = A′C′, ∢B = 15°, ∢A′ = 75°. Докажи, че △ABC ≅ △A′B′C′.", fig: function () { var P = rtl(0.8, 1.9); return geo2(P, { poly: ["ABC"], right: ["ACB"], tick: [["AC", 1]] }, ren(P, "C′A′B′"), { poly: ["A′B′C′"], right: ["A′C′B′"], tick: [["A′C′", 1]] }); },
      L: [["AC = A′C′, ∢B = 15°, ∢A′ = 75°", "Какво е дадено?", ""], ["∢A = 90° − 15° = 75°", "Колко е ∢A?", "Острите ъгли имат сбор 90°."], ["⇒ ∢A = ∢A′", "Кои ъгли са равни?", "И двата са 75°."], ["⇒ △ABC ≅ △A′B′C′ (катет и остър ъгъл)", "Какъв е изводът?", "AC и A′C′ са катети."]],
      E: [[1, "∢A = 180° − 15° = 165°", "В правоъгълен триъгълник острите ъгли имат сбор 90°."], [2, "⇒ ∢A = ∢B′", "∢A′ = 75°, значи ∢A е равен на ∢A′."], [3, "⇒ △ABC ≅ △A′B′C′ (хипотенуза и остър ъгъл)", "AC е страна на правия ъгъл C — тя е катет."]] },
    { k: "c", prob: "∢ACB = ∢ADB = 90° и AC = AD. Докажи, че AB разполовява ∢CAD.", fig: function () { var P = byAng(35, 55); P.D = [P.C[0], -P.C[1]]; return geo(P, { poly: ["ADBC"], seg: [["AB", RED]], right: ["ACB", "ADB"], tick: [["AC", 1], ["AD", 1]] }); },
      L: [["∢ACB = ∢ADB = 90°, AC = AD", "Какво е дадено?", ""], ["AB = AB (обща хипотенуза)", "Коя страна е обща?", "AB е срещу двата прави ъгъла."], ["⇒ △ABC ≅ △ABD (катет и хипотенуза)", "Какво следва?", ""], ["⇒ ∢BAC = ∢BAD", "Кои ъгли са съответни?", "A ↔ A, C ↔ D."], ["⇒ AB разполовява ∢CAD", "Какъв е изводът?", ""]],
      E: [[1, "AB = AB (общ катет)", "AB е срещу правите ъгли при C и D — хипотенуза е."], [2, "⇒ △ABC ≅ △ABD (два катета)", "Знаем един катет и хипотенузата."], [3, "⇒ ∢BAC = ∢ABD", "A отговаря на A: ∢BAC = ∢BAD."]] },
    { k: "i", lv: 2, prob: "Два остроъгълни равнобедрени триъгълника (AC = BC, A′C′ = B′C′) имат равни бедра и равни височини към бедрата: AH = A′H′. Докажи, че са еднакви.", fig: function () { var P = byAng(68, 68), d = [P.C[0] - 1, P.C[1]], t = -d[0] / (d[0] * d[0] + d[1] * d[1]); P.H = [1 + t * d[0], t * d[1]]; return geo2(P, { poly: ["ABC"], seg: [["AH", BLU]], right: ["AHB"], tick: [["AC", 1], ["BC", 1]] }, ren(P, "A′B′C′H′"), { poly: ["A′B′C′"], seg: [["A′H′", BLU]], right: ["A′H′B′"], tick: [["A′C′", 1], ["B′C′", 1]] }); },
      L: [["AC = A′C′, AH = A′H′", "Какво е дадено?", ""], ["⇒ △AHC ≅ △A′H′C′ (катет и хипотенуза)", "Кои правоъгълни триъгълници сравняваме?", "AH е катет, AC е хипотенуза."], ["⇒ ∢C = ∢C′", "Кои ъгли са съответни?", ""], ["BC = AC = A′C′ = B′C′", "Какво знаем за бедрата?", "Всичките са равни."], ["⇒ △ABC ≅ △A′B′C′ (I признак)", "Какъв е изводът?", "Две страни и ъгълът между тях."]],
      E: [[1, "⇒ △AHC ≅ △A′H′C′ (два катета)", "AC е срещу правия ъгъл при H — тя е хипотенуза."], [2, "⇒ ∢C = ∢A′", "C отговаря на C′."], [4, "⇒ △ABC ≅ △A′B′C′ (III признак)", "За AB и A′B′ не знаем нищо. Имаме две страни и ъгъла между тях."]] }
  ]);
  var MG = { genPair: genPair, genWhich: genWhich, genMove: genMove, genCom: genCom, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 96", title: "Признак за еднаквост на правоъгълни триъгълници", color: "#2F6FDB",
    introRule: "Два правоъгълни триъгълника са еднакви, ако са съответно равни: <b>два катета</b>; <b>катет и остър ъгъл</b>; <b>хипотенуза и остър ъгъл</b>; <b>катет и хипотенуза</b> — това е специалният признак. Хипотенузата е срещу правия ъгъл. Само двата остри ъгъла не стигат.",
    levels: [["основно", "буквите са по ред, цели градуси"], ["като в учебника", "разбъркани букви, втори остър ъгъл, уравнение"]],
    cards: [{ title: "Кои са еднакви?", n: 3, kind: "quiz", gen: "genPair", rule: "Първо намери хипотенузата — срещу правия ъгъл.", rule2: "Намери и втория остър ъгъл." },
      { title: "Кои елементи са равни?", n: 4, kind: "quiz", gen: "genWhich", rule: "Катет или хипотенуза? Има ли равен остър ъгъл?" },
      { title: "Пренеси елементите", n: 3, kind: "inputs", gen: "genMove", rule: "Докажи еднаквостта, после намери съответната страна." },
      { title: "Обща хипотенуза", n: 3, kind: "inputs", gen: "genCom", rule: "Общата хипотенуза и равен катет стигат." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Провери коя страна е хипотенуза във ВСЕКИ от триъгълниците." }],
    printLead: "Намери търсеното. Обоснови защо триъгълниците са еднакви.", print: sheet([genMove, genCom], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
