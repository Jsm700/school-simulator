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
  // Урок 91 „Правоъгълен триъгълник с ъгъл 30°“ (стр. 28–29)
  function P30() { return byAng(60, 30); }   // ∢C = 90°, ∢A = 60°, ∢B = 30°; AC = AB : 2
  // 1. Катет и хипотенуза (зад. 1, 2, 4)
  function genLeg(lv) {
    var a = lv === 1 ? ri(2, 14) + pick([0, 0, 0.5]) : ri(20, 99) / 10, n = pick(["ABC", "MNP", "KLM", "DEF"]).split(""), T = n.join(""), P = turn(ren(P30(), T), pick([0, 60, 180, 90]), Math.random() < 0.5), leg = sd(n, 0, 2), hyp = sd(n, 0, 1), C = an(n, 2), B = an(n, 1), A = an(n, 0), k = pick(lv === 1 ? ["h", "l"] : ["h", "l", "sum", "dif"]), six = lv === 2 && Math.random() < 0.5;
    var fig = geo(P, { poly: [T], right: [C.slice(1)], ang: six ? [[A.slice(1), BLU, "60°"]] : [[B.slice(1), ORG, "30°"]] }), g = "∢" + n[2] + " = 90°, " + (six ? "∢" + n[0] + " = 60°" : "∢" + n[1] + " = 30°"), s0 = (six ? [S("Колко е третият ъгъл?", "∢" + n[1] + " = 90° − 60° = 30°", "Острите ъгли имат сбор 90°.")] : []).concat([S("Кой катет е срещу 30°?", leg, "Той не минава през върха " + n[1] + "."), S("Какво знаем за него?", leg + " = " + hyp + " : 2", "Катетът срещу 30° е половината от хипотенузата.")]);
    var t = { key: k + a, fig: fig, check: false, hints: ["Кой катет е срещу ъгъла 30°?", hyp + " е хипотенузата, " + leg + " = " + hyp + " : 2."] }, w0 = (six ? "∢" + n[1] + " = 30°. " : "");
    if (k === "h") { t.q = "В △" + T + " " + g + ", " + hyp + " = " + cm(2 * a) + "."; t.ask = "Колко е " + leg + "?"; t.fields = [F(leg, a)]; t.why = w0 + leg + " е срещу 30° ⇒ " + leg + " = " + num(Math.round(20 * a) / 10) + " : 2 = " + cm(a) + "."; t.steps = s0.concat([S("Колко е " + leg + "?", num(Math.round(20 * a) / 10) + " : 2 = " + cm(a), "")]); }
    if (k === "l") { t.q = "В △" + T + " " + g + ", " + leg + " = " + cm(a) + "."; t.ask = "Колко е " + hyp + "?"; t.fields = [F(hyp, 2 * a)]; t.why = w0 + leg + " е срещу 30° ⇒ " + hyp + " = 2 · " + num(a) + " = " + cm(2 * a) + "."; t.steps = s0.concat([S("Колко е " + hyp + "?", "2 · " + num(a) + " = " + cm(2 * a), "")]); }
    if (k === "sum") { t.q = "В △" + T + " " + g + ", а " + leg + " + " + hyp + " = " + cm(3 * a) + "."; t.ask = "Намери " + leg + " и " + hyp + "."; t.fields = [F(leg, a), F(hyp, 2 * a)]; t.why = w0 + leg + " = x, " + hyp + " = 2x ⇒ 3x = " + num(Math.round(30 * a) / 10) + " ⇒ x = " + num(a) + ". " + leg + " = " + cm(a) + ", " + hyp + " = " + cm(2 * a) + "."; t.steps = s0.concat([S("Какво уравнение получаваме?", "x + 2x = " + num(Math.round(30 * a) / 10) + " ⇒ x = " + num(a), leg + " = x, " + hyp + " = 2x."), S("Колко са страните?", leg + " = " + cm(a) + ",  " + hyp + " = " + cm(2 * a), "")]); }
    if (k === "dif") { t.q = "В △" + T + " " + g + ", а " + hyp + " е с " + cm(a) + " по-голяма от " + leg + "."; t.ask = "Намери " + leg + " и " + hyp + "."; t.fields = [F(leg, a), F(hyp, 2 * a)]; t.why = w0 + leg + " = x, " + hyp + " = 2x ⇒ 2x − x = " + num(a) + " ⇒ x = " + num(a) + ". " + leg + " = " + cm(a) + ", " + hyp + " = " + cm(2 * a) + "."; t.steps = s0.concat([S("Какво уравнение получаваме?", "2x − x = " + num(a) + " ⇒ x = " + num(a), leg + " = x, " + hyp + " = 2x."), S("Колко са страните?", leg + " = " + cm(a) + ",  " + hyp + " = " + cm(2 * a), "")]); }
    return t;
  }
  // 2. Равностранен триъгълник (зад. 3 и 5)
  function genEq(lv) {
    var d = ri(3, 16) / 2 + (lv === 2 ? pick([0, 0.2, 0.4]) : 0), P = byAng(60, 60); d = Math.round(d * 10) / 10; P.M = [0.5, 0]; P.K = [0.125, 0.125 * Math.sqrt(3)];
    var f = geo(P, { poly: ["ABC"], seg: [["CM", BLU], ["MK", RED]], right: ["CKM", "CMB"], tick: [["AM", 1], ["MB", 1]], at: { M: [0, 18] }, h: 230 });
    var st = [S("Колко е ∢ACM?", "60° : 2 = 30°", "В равностранен триъгълник медианата CM разполовява ъгъла."), S("Какъв е △MKC?", "правоъгълен с ъгъл 30° при C", "MK ⊥ AC."), S("Какво знаем за MK?", "MK = CM : 2", "MK е катетът срещу 30°, CM е хипотенузата.")];
    if (Math.random() < 0.5) return { key: "m" + d, fig: f, q: "△ABC е равностранен, CM е медиана, CM = " + cm(2 * d) + ". MK ⊥ AC.", ask: "Колко е разстоянието от M до AC? А до BC?", fields: [{ label: "до AC:", val: d, after: "cm" }, { label: "до BC:", val: d, after: "cm" }], check: false, why: "∢ACM = 30°. В правоъгълния △MKC MK е срещу 30° ⇒ MK = " + num(Math.round(20 * d) / 10) + " : 2 = " + cm(d) + ". До BC е същото: ∢BCM = 30°.", hints: ["Колко е ∢ACM?", "MK е катет срещу 30°."], steps: st.concat([S("Колко са разстоянията?", num(Math.round(20 * d) / 10) + " : 2 = " + cm(d) + " до двете страни", "И ∢BCM = 30°.")]) };
    return { key: "k" + d, fig: f, q: "△ABC е равностранен, M е средата на AB. Разстоянието от M до AC е MK = " + cm(d) + ".", ask: "Колко е медианата CM?", fields: [F("CM", 2 * d)], check: false, why: "∢ACM = 30° ⇒ MK = CM : 2 ⇒ CM = 2 · " + num(d) + " = " + cm(2 * d) + ".", hints: ["Колко е ∢ACM?", "CM е хипотенузата в △MKC."], steps: st.concat([S("Колко е CM?", "2 · " + num(d) + " = " + cm(2 * d), "")]) };
  }
  // 3. Равнобедрен със 120° (зад. 6 и 7)
  function genIso(lv) {
    var h = ri(3, 16) / 2 + (lv === 2 ? pick([0, 0.2, 0.3]) : 0); h = Math.round(h * 10) / 10; var P = byAng(30, 30);
    if (lv === 1 || Math.random() < 0.35) {
      P.H = [0.5, 0]; var rev = Math.random() < 0.5, f = geo(P, { poly: ["ABC"], seg: [["CH", RED]], right: ["CHB"], tick: [["AC", 1], ["BC", 1]], ang: [["ACB", ORG]], at: { H: [0, 18] }, h: 180 });
      return { key: (rev ? "r" : "h") + h, fig: f, q: "AC = BC, ∢ACB = 120°, CH е височина. " + (rev ? "CH = " + cm(h) : "AC = " + cm(2 * h)) + ".", ask: rev ? "Колко е AC?" : "Колко е CH?", fields: [rev ? F("AC", 2 * h) : F("CH", h)], check: false, why: "∢CAB = (180° − 120°) : 2 = 30°. CH е срещу 30° в △AHC ⇒ CH = AC : 2, " + (rev ? "AC = " + cm(2 * h) : "CH = " + cm(h)) + ".", hints: ["Колко са ъглите при основата?", "△AHC е правоъгълен с ъгъл 30°."],
        steps: [S("Колко е ∢CAB?", "(180° − 120°) : 2 = 30°", "Ъглите при основата са равни."), S("Какво знаем за CH?", "CH = AC : 2", "Катет срещу 30° в △AHC."), S("Колко е търсената отсечка?", rev ? "AC = 2 · " + num(h) + " = " + cm(2 * h) : "CH = " + cm(2 * h) + " : 2 = " + cm(h), "")] };
    }
    P.M = [0.5, 0]; P.K = [1 - 0.5 * 0.75, 0.5 * Math.sin(R(30)) * Math.cos(R(30))];
    var r2 = Math.random() < 0.5; return { key: "b" + r2 + h, fig: geo(P, { poly: ["ABC"], seg: [["MK", RED]], right: ["MKB"], tick: [["AM", 1], ["MB", 1]], ang: [["ACB", ORG, "120°"]], at: { M: [0, 18], K: [12, -8] }, h: 180 }), q: "AC = BC, ∢ACB = 120°, M е средата на AB, MK ⊥ BC. " + (r2 ? "AB = " + cm(4 * h) : "MK = " + cm(h)) + ".", ask: r2 ? "Колко е MK?" : "Колко е AB?", fields: [r2 ? F("MK", h) : F("AB", 4 * h)], check: false,
      why: "∢ABC = 30° ⇒ в △MKB MK = MB : 2. " + (r2 ? "MB = " + cm(2 * h) + ", MK = " + cm(h) : "MB = " + cm(2 * h) + ", AB = 2 · MB = " + cm(4 * h)) + ".", hints: ["Колко е ∢ABC?", "MK е катет срещу 30°, MB е хипотенузата."],
      steps: [S("Колко е ∢ABC?", "(180° − 120°) : 2 = 30°", ""), S("Какво знаем за MK?", "MK = MB : 2", "Катет срещу 30° в △MKB."), S("Колко е MB?", r2 ? cm(4 * h) + " : 2 = " + cm(2 * h) : "2 · " + num(h) + " = " + cm(2 * h), r2 ? "M е средата на AB." : ""), S("Колко е търсената отсечка?", r2 ? "MK = " + cm(2 * h) + " : 2 = " + cm(h) : "AB = 2 · MB = " + cm(4 * h), "")] };
  }
  // 4. Намери ъглите (теорема б, зад. 8)
  function genAng(lv) {
    var x = ri(3, 12) + (lv === 2 ? 0.5 : 0);
    if (lv === 1) {
      var n = pick(["ABC", "MNP", "KLM", "DEF"]).split(""), T = n.join(""), P = turn(ren(P30(), T), pick([0, 90, 180]), Math.random() < 0.5), leg = sd(n, 0, 2), hyp = sd(n, 0, 1);
      return { key: "a" + x + T, fig: geo(P, { poly: [T], right: [an(n, 2).slice(1)] }), q: "В △" + T + " ∢" + n[2] + " = 90°, " + hyp + " = " + 2 * x + " cm, " + leg + " = " + x + " cm.", ask: "Намери острите ъгли.", fields: [F("∢" + n[1], 30, "°"), F("∢" + n[0], 60, "°")], check: false, why: leg + " = " + hyp + " : 2 ⇒ ъгълът срещу " + leg + " е 30°: ∢" + n[1] + " = 30°. ∢" + n[0] + " = 60°.", wrong: "30° е ъгълът СРЕЩУ по-късия катет.", hints: ["Сравни " + leg + " с " + hyp + ".", "Кой ъгъл е срещу " + leg + "?"],
        steps: [S("Как са " + leg + " и " + hyp + "?", leg + " = " + hyp + " : 2", x + " е половината от " + 2 * x + "."), S("Кой ъгъл е 30°?", "∢" + n[1] + " = 30°", "Ъгълът срещу катета, равен на половината хипотенуза."), S("Колко е другият?", "∢" + n[0] + " = 90° − 30° = 60°", "")] };
    }
    var iso = Math.random() < 0.5, al = iso ? 45 : 30, W = byAng(al, 30), flip = Math.random() < 0.5; if (flip) W = byAng(30, al); W.H = [W.C[0], 0]; var a = flip ? 30 : al, b = flip ? al : 30, c = 180 - a - b, e = flip ? "BH = CH" : "AH = CH", s1 = flip ? "AC" : "BC", s2 = flip ? "BC" : "AC";
    return { key: "h" + iso + flip + x, fig: geo(W, { poly: ["ABC"], seg: [["CH", RED]], right: ["CHB"], at: { H: [0, 18] } }), q: "CH е височина, CH = " + cm(x) + ", " + s1 + " = " + cm(2 * x) + (iso ? " и " + e : " и " + s2 + " = " + cm(2 * x)) + ".", ask: "Намери ъглите на △ABC.", fields: [F("∢A", a, "°"), F("∢B", b, "°"), F("∢C", c, "°")], check: false,
      why: "CH = " + s1 + " : 2 ⇒ ъгълът срещу CH е 30°: ∢" + (flip ? "A" : "B") + " = 30°. " + (iso ? e + " ⇒ ∢" + (flip ? "B" : "A") + " = 45°" : "CH = " + s2 + " : 2 ⇒ ∢" + (flip ? "B" : "A") + " = 30°") + ". ∢C = 180° − " + a + "° − " + b + "° = " + c + "°.", hints: ["Сравни CH с " + s1 + ".", iso ? "Правоъгълен триъгълник с равни катети — какви са острите му ъгли?" : "Сравни CH и с " + s2 + "."],
      steps: [S("Колко е ∢" + (flip ? "A" : "B") + "?", "CH = " + s1 + " : 2 ⇒ 30°", "Катет, равен на половината хипотенуза."), S("Колко е ∢" + (flip ? "B" : "A") + "?", iso ? e + " ⇒ 45°" : "CH = " + s2 + " : 2 ⇒ 30°", iso ? "Правоъгълен и равнобедрен триъгълник." : "По същата причина."), S("Колко е ∢C?", "180° − " + a + "° − " + b + "° = " + c + "°", "")] };
  }
  // 5. С ъглополовяща (задача 3, зад. 9)
  function genBis(lv) {
    var y = ri(3, 15) + (lv === 2 ? pick([0, 0.5]) : 0);
    if (lv === 2 && Math.random() < 0.4) {
      y = ri(3, 12); var s3 = Math.sqrt(3), W = { A: [0, 0], B: [s3, 0], C: [0, 1], D: [0.75 * s3, 0.75] }; W.O = [s3 / 2, 0.5];
      return { key: "z" + y, fig: geo(W, { seg: [["AB"], ["AC"], ["BC"], ["AD", BLU], ["BD", BLU]], right: ["BAC", "ADB"], ang: [["ACB", ORG], ["ABD", ORG]], at: { O: [0, 22] } }), q: "∢BAC = ∢ADB = 90°, ∢ACB = ∢ABD = 60°. BC = " + 4 * y + " cm, O е пресечната точка на AD и BC.", ask: "Намери AO и AD.", fields: [F("AO", 2 * y), F("AD", 3 * y)], check: false,
        why: "△AOC е с ъгли 60° ⇒ AO = OC. ∢OAB = ∢OBA = 30° ⇒ AO = OB. Значи AO = OB = BC : 2 = " + 2 * y + " cm. В △ODB ∢OBD = 60° − 30° = 30° ⇒ OD = OB : 2 = " + y + " cm. AD = " + 3 * y + " cm.", hints: ["∢ABC = 30°, ∢BAD = 30°. Какъв е △AOB? А △AOC?", "В △ODB: ∢OBD = 30°."],
        steps: [S("Какъв е △AOB?", "∢OAB = ∢OBA = 30° ⇒ AO = OB", "90° − 60° = 30° в △ABC и в △ABD."), S("Какъв е △AOC?", "равностранен ⇒ AO = OC", "∢OAC = 90° − 30° = 60°, ∢C = 60°."), S("Колко е AO?", "BC : 2 = " + 2 * y + " cm", "BO = AO = OC."), S("Колко е OD?", "OD = OB : 2 = " + y + " cm", "∢OBD = 60° − 30° = 30°, OD е срещу него."), S("Колко е AD?", 2 * y + " + " + y + " = " + 3 * y + " cm", "AD = AO + OD.")] };
    }
    var P = byAng(30, 90); P.L = [2 / 3, 0]; var k = pick(lv === 1 ? ["ab", "bl"] : ["ab", "al", "dif"]), rat = lv === 2 || Math.random() < 0.4;
    var g = rat ? "Ъглите ∢A, ∢C и ∢B на △ABC се отнасят както 1 : 2 : 3. " : "В △ABC ∢A = 30°, ∢B = 90°. ", given = { ab: "AB = " + cm(3 * y), bl: "BL = " + cm(y), al: "AL = " + cm(2 * y), dif: "AL е с " + cm(y) + " по-голяма от BL" }[k];
    var F2 = { ab: [F("AL", 2 * y), F("BL", y)], bl: [F("AL", 2 * y), F("AB", 3 * y)], al: [F("BL", y), F("AB", 3 * y)], dif: [F("BL", y), F("AB", 3 * y)] }[k], ask = { ab: "Намери AL и BL.", bl: "Намери AL и AB.", al: "Намери BL и AB.", dif: "Намери BL и AB." }[k];
    return { key: k + rat + y, fig: geo(P, { poly: ["ABC"], seg: [["CL", RED]], right: ["ABC"], ang: [["ACL", ORG, null, 30], ["LCB", ORG, null, 30]], at: { L: [0, 18] } }), q: g + "CL е ъглополовяща, " + given + ".", ask: ask, fields: F2, check: false,
      why: (rat ? "x + 2x + 3x = 180° ⇒ ∢A = 30°, ∢C = 60°, ∢B = 90°. " : "∢C = 60°. ") + "∢ACL = ∢LCB = 30°. ∢A = ∢ACL ⇒ AL = CL. В △BCL BL е срещу 30° ⇒ CL = 2 · BL. Значи AL = 2 · BL, AB = 3 · BL. BL = " + cm(y) + ", AL = " + cm(2 * y) + ", AB = " + cm(3 * y) + ".", hints: [rat ? "Първо намери ъглите: x + 2x + 3x = 180°." : "Колко е ∢C? А половината му?", "Какъв е △ALC? Коя страна е срещу 30° в △BCL?", "Ако BL = y, то AL = 2y и AB = 3y."],
      steps: [S("Колко са ъглите?", "∢A = 30°,  ∢C = 60°,  ∢B = 90°", rat ? "6x = 180° ⇒ x = 30°." : "Острите ъгли имат сбор 90°."), S("Какъв е △ALC?", "∢ACL = 30° = ∢A ⇒ AL = CL", "CL разполовява 60°."), S("Какво знаем за BL?", "CL = 2 · BL", "BL е срещу ∢LCB = 30° в правоъгълния △BCL."), S("Как изразяваме отсечките с BL = y?", "AL = 2y,  AB = 3y", ""), S("Реши.", "BL = " + cm(y) + ",  AL = " + cm(2 * y) + ",\nAB = " + cm(3 * y), "")] };
  }
  var MG = { genLeg: genLeg, genEq: genEq, genIso: genIso, genAng: genAng, genBis: genBis, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 91", title: "Правоъгълен триъгълник с ъгъл 30°", color: "#2F6FDB",
    introRule: "В правоъгълен триъгълник с ъгъл <b>30°</b> катетът <b>срещу</b> този ъгъл е равен на <b>половината от хипотенузата</b>. И обратно: ако катет е половината от хипотенузата, ъгълът срещу него е 30°. Такъв триъгълник се получава, когато разрежем равностранен по медианата.",
    levels: [["основно", "един правоъгълен триъгълник"], ["като в учебника", "ъгъл 60°, уравнение, повече стъпки"]],
    cards: [{ title: "Катет и хипотенуза", n: 4, kind: "inputs", gen: "genLeg", rule: "Катетът срещу 30° = хипотенузата : 2." },
      { title: "В равностранен", n: 3, kind: "inputs", gen: "genEq", rule: "Медианата в равностранния триъгълник дели 60° на две по 30°." },
      { title: "Равнобедрен със 120°", n: 3, kind: "inputs", gen: "genIso", rule: "Ъглите при основата са по 30°." },
      { title: "Намери ъглите", n: 3, kind: "inputs", gen: "genAng", rule: "Катет = половината хипотенуза ⇒ срещу него е 30°." },
      { title: "С ъглополовяща", n: 3, kind: "inputs", gen: "genBis", rule: "Намери ъглите, после търси равнобедрен триъгълник и катет срещу 30°." }],
    printLead: "Намери търсеното.", print: sheet([genLeg, genEq, genIso, genAng, genBis], 10) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
