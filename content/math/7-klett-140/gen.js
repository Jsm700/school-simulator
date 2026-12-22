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
    return { key: pr.k, prob: { html: pr.fig().html + "<div>" + esc(pr.prob) + "</div>" }, lines: ls, bad: e[0], firstCanBeBad: pr.E.some(function (z) { return z[0] === 0; }), why: "Ред " + (e[0] + 1) + " е грешен. " + e[2] + " Вярно е: " + pr.L[e[0]][0].replace(/^⇒ /, "") + ".",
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
  // Урок 140 „Еднакви триъгълници“ — годишен преговор (стр. 110–111)
  // 1. По кой признак? (зад. 2, 3 и 5)
  var PO = ["I признак", "II признак", "III признак", "по катет и хипотенуза", "не следва, че са еднакви"], pre = "За △ABC и △MNP: ", cr = "Отсечките AB и CD се пресичат в O. За △AOC и △BOD: ";
  var genPr0 = judge([
    [pre + "AB = MN, BC = NP, ∢B = ∢N.", 0, "Две страни и ъгълът МЕЖДУ тях."],
    [pre + "AC = MP, AB = MN, ∢A = ∢M.", 0, "∢A е между AB и AC ⇒ две страни и ъгълът между тях."],
    [pre + "AB = MN, ∢A = ∢M, ∢B = ∢N.", 1, "Страна и двата прилежащи към нея ъгъла."],
    [pre + "BC = NP, ∢B = ∢N, ∢C = ∢P.", 1, "Страна и двата прилежащи към нея ъгъла."],
    [pre + "AB = MN, BC = NP, AC = MP.", 2, "Три страни."],
    [pre + "AB = MN, BC = NP, ∢A = ∢M.", 4, "∢A не е между AB и BC."],
    [pre + "∢A = ∢M, ∢B = ∢N, ∢C = ∢P.", 4, "Равни ъгли имат и триъгълници с различна големина."],
    [pre + "∢C = ∢P = 90°, AB = MN, BC = NP.", 3, "AB и MN са хипотенузи, BC и NP — катети."],
    [pre + "∢C = ∢P = 90°, AC = MP, BC = NP.", 0, "Два катета и правият ъгъл между тях."],
    [cr + "AO = OB, CO = OD.", 0, "Ъглите при O са връхни ⇒ две страни и ъгълът между тях."],
    [cr + "AO = OB, ∢A = ∢B.", 1, "Ъглите при O са връхни ⇒ страна и два прилежащи ъгъла."],
    [pre + "AB = MN, ∢A = ∢M, ∢C = ∢P.", 1, "Третите ъгли също са равни (сбор 180°) ⇒ ∢B = ∢N, а AB лежи между ∢A и ∢B.", 2],
    [cr + "∢A = ∢B, AC = BD.", 1, "Ъглите при O са връхни ⇒ и ∢C = ∢D. AC е между ∢A и ∢C.", 2],
    [cr + "∢A = ∢B.", 4, "Имаме само равни ъгли — няма равна страна.", 2],
    ["Два равнобедрени триъгълника имат равни основи и равни ъгли при основата.", 1, "Основата и двата прилежащи ъгъла.", 2],
    ["Два равнобедрени триъгълника имат равни основи и равни ъгли срещу основата.", 1, "Ъглите при основата са (180° − γ) : 2 — и те са равни. Основа и два прилежащи ъгъла.", 2],
    ["Два равнобедрени триъгълника имат равни основи и по един равен ъгъл. Не е казано кой.", 4, "В единия ъгълът може да е при основата, а в другия — срещу нея.", 2]
  ], PO, "Еднакви ли са триъгълниците и защо?", "Кои елементи са дадени? Ъгълът между страните ли е? Страната между ъглите ли е?");
  // 2. Съответни елементи
  function genCor(lv) {
    for (;;) {
      var n = lv === 1 ? ["M", "N", "P"] : shuffle(["M", "N", "P"]), s = [ri(4, 15), ri(4, 15), ri(4, 15)], mx = Math.max.apply(0, s), p = s[0] + s[1] + s[2]; if (p <= 2 * mx + 1) continue;   // AB, BC, CA
      var nm = "△" + n.join(""), a = ri(30, 80), b = ri(30, 80), g = 180 - a - b, h = "△ABC ≅ " + nm + ". ", MNs = sd(n, 0, 1), NPs = sd(n, 1, 2), PMs = sd(n, 2, 0), k = pick(lv === 1 ? [0, 1] : [0, 1, 2]); if (g < 20) continue;
      if (k === 0) return { key: "s" + s + n, q: h + "AB = " + s[0] + " cm, " + NPs + " = " + s[1] + " cm, а периметърът на △ABC е " + p + " cm.", ask: "Намери " + MNs + " и " + PMs + ".", fields: [F(MNs, s[0]), F(PMs, s[2])], check: false, why: "A ↔ " + n[0] + ", B ↔ " + n[1] + ", C ↔ " + n[2] + ". " + MNs + " = AB = " + s[0] + " cm, BC = " + NPs + " = " + s[1] + " cm. " + PMs + " = AC = " + p + " − " + s[0] + " − " + s[1] + " = " + s[2] + " cm.", hints: ["Редът на буквите показва съответните върхове."], steps: [S("Кои върхове са съответни?", "A ↔ " + n[0] + ", B ↔ " + n[1] + ", C ↔ " + n[2], "По реда на буквите."), S("Колко е " + MNs + "?", MNs + " = AB = " + s[0] + " cm", ""), S("Колко е AC?", p + " − " + s[0] + " − " + s[1] + " = " + s[2] + " cm", "BC = " + NPs + " = " + s[1] + " cm."), S("Колко е " + PMs + "?", PMs + " = AC = " + s[2] + " cm", "")] };
      if (k === 1) return { key: "a" + a + "_" + b + n, q: h + "∢A = " + a + "°, ∢" + n[1] + " = " + b + "°.", ask: "Намери ∢" + n[0] + " и ∢C.", fields: [F("∢" + n[0], a, "°"), F("∢C", g, "°")], check: false, why: "∢" + n[0] + " = ∢A = " + a + "°, ∢B = ∢" + n[1] + " = " + b + "°. ∢C = 180° − " + a + "° − " + b + "° = " + g + "°.", hints: ["A ↔ " + n[0] + ", B ↔ " + n[1] + "."], steps: [S("Колко е ∢" + n[0] + "?", "∢" + n[0] + " = ∢A = " + a + "°", "Съответни ъгли."), S("Колко е ∢B?", "∢B = ∢" + n[1] + " = " + b + "°", ""), S("Колко е ∢C?", "180° − " + a + "° − " + b + "° = " + g + "°", "")] };
      var x = ri(2, 8), m = ri(2, 4), c = ri(1, 9), v = m * x + c, e = v - x; if (v === x) continue; return { key: "x" + [x, m, c] + n, q: h + "AB = (" + m + "x + " + c + ") cm, а " + MNs + " = (x + " + e + ") cm.", ask: "Намери x и AB.", fields: [F("x", x, " "), F("AB", v)], check: false, why: "AB = " + MNs + " ⇒ " + m + "x + " + c + " = x + " + e + " ⇒ " + (m === 2 ? "" : m - 1) + "x = " + (e - c) + " ⇒ x = " + x + ". AB = " + v + " cm.", hints: ["AB и " + MNs + " са съответни."], steps: [S("Коя страна съответства на AB?", MNs, "A ↔ " + n[0] + ", B ↔ " + n[1] + "."), S("Запиши уравнението.", m + "x + " + c + " = x + " + e, ""), S("Реши.", "x = " + x, ""), S("Колко е AB?", m + " · " + x + " + " + c + " = " + v + " cm", "")] };
    }
  }
  // 3. Намери чрез еднаквост (зад. 7)
  function genFind(lv) {
    for (;;) {
      var k = pick(lv === 1 ? [0, 0, 1] : [1, 1, 2]);
      if (k === 0) { var a = ri(35, 80), o = ri(40, 100), c = 180 - a - o, z = ri(4, 15); if (c < 25) continue; var T = byAng(a, o, "AOC"), P = { A: T.A, O: T.O, C: T.C }; P.B = [2, 0]; P.D = [2 - T.C[0], -T.C[1]]; return { key: "o" + a + "_" + o, fig: geo(P, { seg: [["AB"], ["CD"], ["AC", RED], ["BD", RED]], ang: [["CAO", ORG], ["AOC", BLU]], tick: [["AO", 1], ["OB", 1], ["CO", 2], ["OD", 2]], at: { O: [14, -10] }, h: 230 }), q: "O е средата на отсечките AB и CD. ∢CAO = " + a + "°, ∢AOC = " + o + "°, AC = " + z + " cm.", ask: "Намери BD и ∢ODB.", fields: [F("BD", z), F("∢ODB", c, "°")], check: false, why: "AO = OB, CO = OD, ∢AOC = ∢BOD (връхни) ⇒ △AOC ≅ △BOD (I признак). BD = AC = " + z + " cm, ∢ODB = ∢OCA = 180° − " + a + "° − " + o + "° = " + c + "°.", hints: ["Кои триъгълници са еднакви?", "D съответства на C."], steps: [S("Кои триъгълници са еднакви?", "△AOC ≅ △BOD (I признак)", "AO = OB, CO = OD и връхни ъгли при O."), S("Колко е BD?", "BD = AC = " + z + " cm", ""), S("Колко е ∢OCA?", "180° − " + a + "° − " + o + "° = " + c + "°", ""), S("Колко е ∢ODB?", "∢ODB = ∢OCA = " + c + "°", "C ↔ D.")] }; }
      if (k === 1) { var g = ri(20, 55) * 2, u = ri(10, g - 10), A = (180 - g) / 2, w = Math.abs(g - 2 * u); if (w < 14 || lv === 1 && u > g / 2) continue; var Q0 = byAng(A, A), t = Math.sin(R(u)) / Math.sin(R(180 - A - u)) * Math.hypot(Q0.C[0], Q0.C[1]); Q0.M = [t, 0]; Q0.N = [1 - t, 0]; var near = u < g / 2, cm0 = near ? A + u : 180 - A - u; return { key: "i" + g + "_" + u, fig: geo(Q0, { poly: ["ABC"], seg: [["CM", RED], ["CN", BLU]], tick: [["AC", 1], ["BC", 1]], ang: [["ACM", ORG, "", 34]], at: { M: [0, 18], N: [0, 18] }, h: 210 }), q: "В △ABC AC = BC и ∢ACB = " + g + "°. M и N са на AB и AM = BN. ∢ACM = " + u + "°.", ask: "Намери ∢NCM и ∢CMN.", fields: [F("∢NCM", w, "°"), F("∢CMN", cm0, "°")], check: false, why: "△AMC ≅ △BNC (I признак) ⇒ ∢BCN = ∢ACM = " + u + "°. ∢NCM = " + (near ? g + "° − 2 · " + u + "°" : "2 · " + u + "° − " + g + "°") + " = " + w + "°. CM = CN ⇒ ∢CMN = (180° − " + w + "°) : 2 = " + cm0 + "°.", hints: ["Сравни △AMC и △BNC.", "CM = CN."], steps: [S("Кои триъгълници са еднакви?", "△AMC ≅ △BNC (I признак)", "AC = BC, AM = BN, ∢A = ∢B."), S("Колко е ∢BCN?", "∢BCN = ∢ACM = " + u + "°", ""), S("Колко е ∢NCM?", (near ? g + "° − " + u + "° − " + u + "°" : u + "° + " + u + "° − " + g + "°") + " = " + w + "°", near ? "" : "Двата ъгъла се застъпват."), S("Колко е ∢CMN?", "(180° − " + w + "°) : 2 = " + cm0 + "°", "CM = CN ⇒ △MNC е равнобедрен.")] }; }
      var G0 = ri(35, 75), m0 = ri(5, 14), P2 = byAng(62, 118 - G0 > 20 ? 180 - 62 - G0 : 50), C = P2.C, rot = function (p, d) { var x = p[0] - C[0], y = p[1] - C[1]; return [C[0] + x * Math.cos(R(d)) - y * Math.sin(R(d)), C[1] + x * Math.sin(R(d)) + y * Math.cos(R(d))]; }; P2.M = rot(P2.A, -90); P2.N = rot(P2.B, 90);
      return { key: "n" + G0 + "_" + m0, fig: geo(P2, { poly: ["ABC"], seg: [["AM"], ["CM"], ["BN"], ["CN"], ["AN", RED], ["BM", BLU]], right: ["ACM", "BCN"], at: { C: [0, -14] }, h: 250 }), q: "Върху страните AC и BC на △ABC, извън него, са построени равнобедрени правоъгълни триъгълници ACM и BCN (AC = CM, BC = CN). ∢ACB = " + G0 + "°, AN = " + m0 + " cm.", ask: "Намери ∢ACN и BM.", fields: [F("∢ACN", 90 + G0, "°"), F("BM", m0)], check: false, why: "∢ACN = " + G0 + "° + 90° = " + (90 + G0) + "° = ∢MCB. AC = CM, CN = BC ⇒ △ACN ≅ △MCB (I признак) ⇒ BM = AN = " + m0 + " cm.", hints: ["Сравни △ACN и △MCB."], steps: [S("Колко е ∢ACN?", "∢ACB + ∢BCN = " + G0 + "° + 90° = " + (90 + G0) + "°", ""), S("А ∢MCB?", "∢ACB + ∢ACM = " + (90 + G0) + "°", ""), S("Кои триъгълници са еднакви?", "△ACN ≅ △MCB (I признак)", "AC = CM, CN = CB и равни ъгли между тях."), S("Колко е BM?", "BM = AN = " + m0 + " cm", "")] };
    }
  }
  // 4. Винаги ли? (зад. 6)
  var kite = function () { var P = byAng(58, 42), Z = {}; Z.A = P.A; Z.B = P.B; Z.C = P.C; Z.D = [P.C[0], -P.C[1]]; return geo(Z, { seg: [["AB"], ["AC", RED], ["BC", BLU], ["AD", RED], ["BD", BLU], ["CD", "#9AA3B5", true]], h: 230 }); };
  var gAlw = judge([
    ["∢ABC = ∢ABD", 0, "Съответни ъгли на еднаквите триъгълници."], ["AC = AD", 0, "Съответни страни."], ["∢ACB = ∢ADB", 0, "C ↔ D ⇒ съответни ъгли."],
    ["AB ⊥ CD", 0, "AC = AD и BC = BD ⇒ A и B лежат на симетралата на CD."], ["AB разполовява CD", 0, "AB е симетралата на CD."],
    ["AB < CD", 1, "Зависи от триъгълника: CD е два пъти височината към AB."], ["CD разполовява AB", 1, "Само ако AC = BC."], ["AC = BD", 1, "BD = BC. Равно е на AC само ако △ABC е равнобедрен."],
    ["AC > AD", 2, "AC и AD са съответни — винаги са равни."], ["∢BAC < ∢BAD", 2, "Съответни ъгли — винаги са равни."],
    ["AC ∥ BD", 1, "Само ако ∢BAC = ∢ABD, тоест ако △ABC е равнобедрен.", 2], ["AC ⊥ AD", 1, "Само ако ∢BAC = 45°.", 2], ["периметърът на △ABC е по-голям от периметъра на △ABD", 2, "Еднаквите триъгълници имат равни периметри.", 2], ["△ACD е равнобедрен", 0, "AC = AD.", 2]
  ], ["винаги е вярно", "понякога е вярно, но невинаги", "никога не е вярно"], "Точките C и D са от различни страни на AB и △ABC ≅ △ABD. Вярно ли е твърдението?", "Кои елементи са съответни? C ↔ D, а A и B са общи.");
  function genAlw(lv) { var t = gAlw(lv); t.fig = kite(); return t; }
  // 5. Хвани грешката
  function tw(o1, o2) { var P = byAng(52, 60), Q1; P.M = mid(P.B, P.C); Q1 = { "A₁": P.A, "B₁": P.B, "C₁": P.C, "M₁": P.M }; return geo2(P, { poly: ["ABC"], seg: [["AM", RED]] }, Q1, { poly: ["A₁B₁C₁"], seg: [["A₁M₁", RED]] }); }
  var genProof = proof([
    { k: "1", prob: "△ABC ≅ △A₁B₁C₁, а AM и A₁M₁ са медиани. Докажи, че AM = A₁M₁.", fig: tw, L: [["AC = A₁C₁, ∢C = ∢C₁, BC = B₁C₁", "Какво дава еднаквостта?", "Съответни елементи."], ["CM = BC : 2 = B₁C₁ : 2 = C₁M₁", "Какво дават медианите?", ""], ["⇒ △ACM ≅ △A₁C₁M₁ (I признак)", "Кои триъгълници са еднакви?", "Две страни и ъгълът C между тях."], ["⇒ AM = A₁M₁", "Какъв е изводът?", "Съответни страни."]],
      E: [[1, "CM = AC : 2 = A₁C₁ : 2 = C₁M₁", "M е средата на BC, а не на AC."], [2, "⇒ △ACM ≅ △A₁C₁M₁ (III признак)", "За AM и A₁M₁ тепърва доказваме. I признак."], [0, "AC = B₁C₁, ∢C = ∢C₁, BC = A₁C₁", "A ↔ A₁, B ↔ B₁ ⇒ AC = A₁C₁."]] },
    { k: "2", prob: "Височините AM и BP на остроъгълния △ABC се пресичат в H и PH = PC. Докажи, че AP = BP.", fig: function () { var P = byAng(45, 70); P.M = ftq(P.A, P.B, P.C); P.P = ftq(P.B, P.A, P.C); var x = P.M, s = (P.P[1] - P.B[1]) / (P.P[0] - P.B[0]), r = x[1] / x[0], hx = -s * P.B[0] / (r - s); P.H = [hx, r * hx]; return geo(P, { poly: ["ABC"], seg: [["AM", RED], ["BP", BLU]], right: ["AMB", "BPA"], at: { H: [-4, 20] }, h: 230 }); }, L: [["∢CAM = 90° − ∢C (от △AMC)", "Колко е ∢CAM?", "△AMC е правоъгълен."], ["∢CBP = 90° − ∢C (от △CBP)", "А ∢CBP?", "△CBP е правоъгълен."], ["PC = PH, ∢BPC = ∢APH = 90°, ∢CBP = ∢HAP", "Какво имат равно △CBP и △HAP?", ""], ["⇒ △CBP ≅ △HAP (II признак)", "Какво следва?", "Третите ъгли също са равни."], ["⇒ BP = AP", "Какъв е изводът?", "B ↔ A, P ↔ P."]],
      E: [[1, "∢CBP = 90° − ∢A (от △CBP)", "В △CBP другият остър ъгъл е ∢C."], [3, "⇒ △CBP ≅ △HAP (III признак)", "Имаме една страна и ъгли — II признак."], [4, "⇒ BC = AP", "BC е хипотенуза; на нея отговаря AH."]] },
    { k: "3", prob: "∢ACB = 90°, CH ⊥ AB. M е на AB и BM = BC, N е на AC и CN = CH. Докажи, че ∢CNM = 90°.", fig: function () { var P = byAng(36, 54), a = Math.hypot(1 - P.C[0], P.C[1]), b = Math.hypot(P.C[0], P.C[1]); P.H = [P.C[0], 0]; P.M = [1 - a, 0]; P.N = mid(P.C, P.A, P.C[1] / b); return geo(P, { poly: ["ABC"], seg: [["CH", BLU], ["CM", RED], ["MN", GRN]], right: ["CHB"], at: { H: [0, 18], M: [0, 18] }, h: 210 }); }, L: [["BM = BC ⇒ ∢BMC = ∢BCM", "Какъв е △BCM?", "Равнобедрен."], ["∢ACM = 90° − ∢BCM, ∢HCM = 90° − ∢BMC", "Колко са ∢ACM и ∢HCM?", "∢ACB = 90°, а △CHM е правоъгълен."], ["⇒ ∢ACM = ∢HCM", "Какво следва?", ""], ["CN = CH, CM — обща ⇒ △CNM ≅ △CHM (I признак)", "Кои триъгълници са еднакви?", "Две страни и ъгълът между тях."], ["⇒ ∢CNM = ∢CHM = 90°", "Какъв е изводът?", "N ↔ H."]],
      E: [[0, "BM = BC ⇒ ∢BMC = ∢MBC", "Равни са ъглите при основата CM: ∢BMC и ∢BCM."], [3, "CN = CH, CM — обща ⇒ △CNM ≅ △CHM (II признак)", "Използваме две страни и ъгъла между тях."], [4, "⇒ ∢CNM = ∢HCM = 90°", "На ъгъла при N отговаря ъгълът при H."]] }
  ]);
  var MG = { genPr0: genPr0, genCor: genCor, genFind: genFind, genAlw: genAlw, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 140 · Преговор", title: "Еднакви триъгълници", color: "#2F6FDB",
    introRule: "<b>I признак</b> — две страни и ъгълът <b>между</b> тях. <b>II признак</b> — страна и двата <b>прилежащи</b> ъгъла. <b>III признак</b> — три страни. За правоъгълни — и по <b>катет и хипотенуза</b>. От еднаквостта следва, че <b>съответните</b> страни и ъгли са равни.",
    levels: [["основно", "кой признак, съответни елементи"], ["като в учебника", "скрити равни ъгли, разбъркани букви"]],
    cards: [{ title: "Кой признак?", n: 3, kind: "quiz", gen: "genPr0", rule: "Три ъгъла не стигат. Две страни и ъгъл не между тях — също." }, { title: "Съответни елементи", n: 3, kind: "inputs", gen: "genCor", rule: "Редът на буквите показва кой връх на кого отговаря." }, { title: "Намери чрез еднаквост", n: 3, kind: "inputs", gen: "genFind", rule: "Първо намери еднаквите триъгълници." },
      { title: "Винаги ли е вярно?", n: 3, kind: "quiz", gen: "genAlw", rule: "Съответни елементи → винаги равни." }, { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Провери признака и съответните елементи." }],
    printLead: "Намери търсеното.", print: sheet([genPr0, genCor, genFind], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
