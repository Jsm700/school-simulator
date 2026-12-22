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
  // Урок 80 „Първи признак за еднаквост на триъгълници“ (стр. 10–11)
  // 1. Кои са еднакви? (зад. 6)
  function sas(p, q, t) { return { A: [0, 0], B: [p, 0], C: [q * Math.cos(R(t)), q * Math.sin(R(t))] }; }               // ъгълът е между p = AB и q = AC
  function ssa(p, q, t) { return sas(p, p * Math.cos(R(t)) + Math.sqrt(q * q - p * p * Math.pow(Math.sin(R(t)), 2)), t); }   // ъгълът е при p, срещу q: AB = p, BC = q
  function genPair(lv) {
    var p = 10, q = pick([12, 12.5]), t = ri(42, 52), rot = shuffle([0, 80, 160, 250]), it = [], nums = lv === 2, c1 = RED, c2 = BLU, P0 = nums ? ri(5, 7) : 0, Q0 = P0 + 2;
    function item(P, s1, s2, ang, good) { var th = ang; it.push({ good: good, P: turn(P, rot[it.length], Math.random() < 0.5), o: nums ? { poly: ["ABC"], ang: [["BAC", ORG, th + "°"]], lab: [[s1, P0 + "", c1], [s2, Q0 + "", c2]] } : { poly: ["ABC"], ang: [["BAC", ORG]], seg: [[s1, c1], [s2, c2]], tick: [[s1, 1, c1], [s2, 2, c2]] } }); }
    item(sas(p, q, t), "AB", "AC", t, true); item(sas(p, q, t), "AB", "AC", t, true); item(ssa(p, q, t), "AB", "BC", t, false);
    if (nums) item(sas(p, q, t + 25), "AB", "AC", t + 25, false); else item(ssa(q, p, t), "BC", "AB", t, false);
    var r = pairOf(it);
    return Q("p" + t + r.ans + P0, nums ? "Страните са в cm." : "Равните страни са с един цвят и еднакъв брой чертички. Оцветените ъгли са равни.", r.ans, r.wrong, "При " + r.ans + " ъгълът е между двете равни страни — I признак. При другите " + (nums ? "или ъгълът не е между тях, или е друг." : "ъгълът е срещу едната от страните."),
      { fig: r.fig, ask: "Кои два триъгълника са еднакви по първи признак?", wrong: "Провери дали ъгълът е МЕЖДУ двете отбелязани страни" + (nums ? " и дали числата съвпадат." : "."),
        steps: [S("Какво иска първият признак?", "две страни и ъгълът между тях", "Ъгълът трябва да е заключен между двете страни."), S("При кои триъгълници отбелязаният ъгъл е между двете отбелязани страни?", nums ? "провери всеки поотделно" : r.ans, "Двете страни излизат от върха на ъгъла."), S("Кой е отговорът?", r.ans, nums ? "Съвпадат и страните, и ъгълът между тях." : "Две съответно равни страни и равен ъгъл между тях.")] });
  }
  // 2. Третата страна (зад. 1 и 2). [AB, AC, ъгъл при A, BC] — истински триъгълници
  var TR = [[8, 5, 60, 7], [8, 3, 60, 7], [15, 7, 60, 13], [15, 8, 60, 13], [3, 5, 120, 7], [7, 8, 120, 13], [5, 16, 120, 19], [6, 10, 120, 14], [3, 4, 90, 5], [6, 8, 90, 10], [5, 12, 90, 13], [8, 15, 90, 17], [10, 16, 60, 14], [21, 5, 60, 19]];
  function genThird(lv) {
    var t = pick(TR), k = lv === 2 ? pick([1, 0.5]) : 1, b = t[0] * k, c = t[1] * k, g = t[2], a = t[3] * k, n = names(lv), T = n.join("");
    var P = bySid(b, a, c), P2 = turn(ren(P, T), pick([0, 90, 180]), Math.random() < 0.5), s1 = sd(n, 0, 1), s2 = sd(n, 0, 2), s3 = sd(n, 1, 2), A2 = an(n, 0);
    return { key: "t" + t + k, fig: geo2(P, { poly: ["ABC"], ang: [["BAC", ORG]], tick: [["AB", 1, RED], ["AC", 2, BLU]] }, P2, { poly: [T], ang: [[A2.slice(1), ORG]], tick: [[s1, 1, RED], [s2, 2, BLU]] }),
      q: "В △ABC: AB = " + cm(b) + ", AC = " + cm(c) + ", BC = " + cm(a) + ", ∢BAC = " + g + "°. В △" + T + ": " + s1 + " = " + cm(b) + ", " + s2 + " = " + cm(c) + ", " + A2 + " = " + g + "°.", ask: "Колко е " + s3 + "?", fields: [F(s3, a)], check: false,
      why: "AB = " + s1 + ", AC = " + s2 + ", ∢BAC = " + A2 + " ⇒ △ABC ≅ △" + T + " (I признак) ⇒ " + s3 + " = BC = " + cm(a) + ".", hints: ["Кои елементи на двата триъгълника са равни?", "Ъгълът между равните страни ли е? Тогава триъгълниците са еднакви."],
      steps: [S("Кои елементи са равни?", "AB = " + s1 + ",  AC = " + s2 + ",\n∢BAC = " + A2, "По условие."), S("Еднакви ли са триъгълниците?", "△ABC ≅ △" + T + " (I признак)", "Две страни и ъгълът между тях."), S("Коя страна е съответна на " + s3 + "?", s3 + " = BC = " + cm(a), "B ↔ " + n[1] + ", C ↔ " + n[2] + ".")] };
  }
  // 3. Отсечки с обща среда (задача 2, зад. 4)
  function genCross(lv) {
    var x = ri(35, 75), y = ri(45, 100), z = 180 - x - y, ad = ri(3, 12) + (lv === 2 ? 0.5 : 0); if (z < 30) return genCross(lv);
    var P = byAng(x, y, "AOD"), O = P.O, B = [2 * O[0] - P.A[0], 2 * O[1] - P.A[1]], C = [2 * O[0] - P.D[0], 2 * O[1] - P.D[1]], W = turn({ A: P.A, D: P.D, O: O, B: B, C: C }, 20);
    var f = geo(W, { seg: [["AB"], ["CD"], ["AD"], ["BC"]], tick: [["AO", 1], ["OB", 1], ["DO", 2], ["OC", 2]], ang: [["OAD", ORG, x + "°"]].concat(lv === 2 ? [["AOD", BLU, y + "°", 18]] : []), cross: "O", h: 230 });
    var S0 = [S("Кои елементи на △AOD и △BOC са равни?", "AO = OB,  DO = OC,\n∢AOD = ∢BOC", "O е среда на двете отсечки; ъглите са противоположни."), S("Еднакви ли са?", "△AOD ≅ △BOC (I признак)", "Ъгълът при O е между равните страни."), S("Кои елементи са съответни?", "BC = AD = " + cm(ad) + ",  ∢OBC = ∢OAD = " + x + "°", "A ↔ B, O ↔ O, D ↔ C.")];
    var t = { key: "x" + x + "_" + y + "_" + ad, fig: f, check: false, q: "O е среда и на AB, и на CD. AD = " + cm(ad) + ", ∢OAD = " + x + "°" + (lv === 2 ? ", ∢AOD = " + y + "°" : "") + ".", hints: ["Сравни △AOD и △BOC.", "Ъглите при O са противоположни."] };
    if (lv === 1) { t.ask = "Намери BC и ∢OBC."; t.fields = [F("BC", ad), F("∢OBC", x, "°")]; t.why = "△AOD ≅ △BOC (I признак: AO = OB, DO = OC, ∢AOD = ∢BOC). Затова BC = AD = " + cm(ad) + " и ∢OBC = ∢OAD = " + x + "°."; t.steps = S0; }
    else { t.ask = "Намери BC, ∢OBC и ∢OCB."; t.fields = [F("BC", ad), F("∢OBC", x, "°"), F("∢OCB", z, "°")]; t.why = "△AOD ≅ △BOC (I признак). BC = AD = " + cm(ad) + ", ∢OBC = ∢OAD = " + x + "°, ∢OCB = ∢ODA = 180° − " + x + "° − " + y + "° = " + z + "°."; t.steps = S0.concat([S("Колко е ∢OCB?", "∢OCB = ∢ODA = 180° − (" + x + "° + " + y + "°) = " + z + "°", "Сбор на ъглите в △AOD.")]); }
    return t;
  }
  // 4. Съответни медиани (задача 1, зад. 3)
  function genMed(lv) {
    var n = names(lv), T = n.join("");
    if (lv === 2 && Math.random() < 0.5) {
      var am = ri(3, 9), mc = ri(3, 9), ac = ri(Math.abs(am - mc) + 1, am + mc - 1), p = am + mc + ac, pr = sd(n, 0, 2), pq = sd(n, 0, 1);
      return { key: "q" + am + mc + ac, q: "△ABC ≅ △" + T + ". CM е медиана в △ABC, CM = " + mc + " cm, P(AMC) = " + p + " cm, а " + pq + " = " + 2 * am + " cm.", ask: "Колко е " + pr + "?", fields: [F(pr, ac)], check: false,
        why: "AB = " + pq + " = " + 2 * am + " cm ⇒ AM = " + am + " cm. AC = " + p + " − " + am + " − " + mc + " = " + ac + " cm, а " + pr + " = AC.", hints: ["Колко е AB? А AM?", "P(AMC) = AM + CM + AC."],
        steps: [S("Колко е AB?", "AB = " + pq + " = " + 2 * am + " cm", "Съответни страни."), S("Колко е AM?", "AM = " + 2 * am + " : 2 = " + am + " cm", "M е средата на AB."), S("Колко е AC?", "AC = " + p + " − (" + am + " + " + mc + ") = " + ac + " cm", "От P(AMC)."), S("Колко е " + pr + "?", pr + " = AC = " + ac + " cm", "Съответни страни.")] };
    }
    var h = lv === 2 ? 0.5 : 0, a = ri(3, 9) + h, b = ri(3, 9), c = ri(Math.floor(Math.abs(a - b)) + 1, Math.ceil(a + b) - 1), s = a + b + c;
    return { key: "m" + a + "_" + b + "_" + c, q: "△ABC ≅ △" + T + ". Медианите AM = " + cm(a) + ", BN = " + cm(b) + " и " + n[2] + "S = " + cm(c) + " (S е средата на " + sd(n, 0, 1) + ").", ask: "Колко е сборът на медианите на △" + T + "?", fields: [{ label: "=", val: s, after: "cm" }], check: false,
      why: "Съответните медиани на еднакви триъгълници са равни: медианата през " + n[0] + " е " + cm(a) + ", през " + n[1] + " — " + cm(b) + ", през " + n[2] + " — " + cm(c) + ". Сборът е " + cm(s) + ".", hints: ["Какво знаем за съответните медиани на еднакви триъгълници?", "A ↔ " + n[0] + ", B ↔ " + n[1] + "."],
      steps: [S("Какво знаем за съответните медиани?", "в еднакви триъгълници са равни", "Доказва се с I признак."), S("Колко са медианите на △" + T + "?", "през " + n[0] + ": " + cm(a) + ",  през " + n[1] + ": " + cm(b) + ",\nпрез " + n[2] + ": " + cm(c), "A ↔ " + n[0] + ", B ↔ " + n[1] + ", C ↔ " + n[2] + "."), S("Колко е сборът?", num(a) + " + " + num(b) + " + " + num(c) + " = " + cm(s), "")] };
  }
  // 5. Хвани грешката в доказателството
  var T1 = byAng(55, 65), T2 = ren(T1, "A′B′C′"); 
  var genProof = proof([
    { k: "cross", prob: "O е среда на AB и на CD. Докажи, че AD = BC и AD ∥ BC.", fig: function () { return geo({ A: [-1.3, -0.6], B: [1.3, 0.6], D: [-1.2, 0.5], C: [1.2, -0.5], O: [0, 0] }, { seg: [["AB"], ["CD"], ["AD"], ["BC"]], tick: [["AO", 1], ["OB", 1], ["DO", 2], ["OC", 2]], cross: "O", h: 180 }); },
      L: [["AO = OB, DO = OC", "Какво дава условието?", "O е среда и на двете отсечки."], ["∢AOD = ∢BOC (противоположни)", "Кой ъгъл е между равните страни?", "Двете прави се пресичат в O."], ["⇒ △AOD ≅ △BOC (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AD = BC", "Кои страни са съответни?", "A ↔ B, D ↔ C."], ["∢OAD = ∢OBC — кръстни ⇒ AD ∥ BC", "Защо правите са успоредни?", "Равни кръстни ъгли при AD, BC и пресечна AB."]],
      E: [[1, "∢AOD = ∢BOD (противоположни)", "∢AOD и ∢BOD са съседни, не противоположни."], [3, "⇒ AD = BD", "BD не е страна на △BOC. A ↔ B, D ↔ C."], [4, "∢OAD = ∢OCB — кръстни ⇒ AD ∥ BC", "Кръстен на ∢OAD (при A) е ъгълът при B."]] },
    { k: "med", prob: "△ABC ≅ △A′B′C′, CM и C′M′ са медиани. Докажи, че CM = C′M′.", fig: function () { var a = { A: T1.A, B: T1.B, C: T1.C, M: [0.5, 0] }, b = ren(a, "A′B′C′M′"); return geo2(a, { poly: ["ABC"], seg: [["CM", BLU]], at: { M: [0, 18] } }, b, { poly: ["A′B′C′"], seg: [["C′M′", BLU]], at: { "M′": [0, 18] } }); },
      L: [["AC = A′C′, AB = A′B′, ∢A = ∢A′", "Какво дава условието?", "Съответни елементи на еднакви триъгълници."], ["AM = 1/2 AB, A′M′ = 1/2 A′B′ ⇒ AM = A′M′", "Какво прави медианата CM?", "M е средата на AB, а AB = A′B′."], ["AC = A′C′, AM = A′M′, ∢MAC = ∢M′A′C′", "Кои елементи на △AMC и △A′M′C′ са равни?", "Ъгълът при A е между AC и AM."], ["⇒ △AMC ≅ △A′M′C′ (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ CM = C′M′", "Кои страни са съответни?", "C ↔ C′, M ↔ M′."]],
      E: [[1, "AM = 1/2 AC, A′M′ = 1/2 A′C′ ⇒ AM = A′M′", "M е средата на AB, не на AC."], [2, "AC = A′C′, AM = A′M′, ∢AMC = ∢A′M′C′", "∢AMC не е между AC и AM, а и още не знаем, че е равен."], [3, "⇒ △AMC ≅ △B′M′C′ (I признак)", "На A отговаря A′, не B′."]] },
    { k: "leg", prob: "Катетите на △ABC и △A′B′C′ (∢C = ∢C′ = 90°) са съответно равни. Докажи, че хипотенузите са равни.", fig: function () { var a = { C: [0, 0], A: [1.3, 0], B: [0, 0.9] }; return geo2(a, { poly: ["ABC"], right: ["ACB"], tick: [["AC", 1], ["BC", 2]] }, ren(a, "C′A′B′"), { poly: ["A′B′C′"], right: ["A′C′B′"], tick: [["A′C′", 1], ["B′C′", 2]] }); },
      L: [["AC = A′C′, BC = B′C′", "Какво дава условието?", "Равни катети."], ["Ъгълът между катетите е ∢C", "Кой ъгъл е между равните страни?", "Катетите са страните на правия ъгъл."], ["∢C = ∢C′ = 90°", "Равни ли са тези ъгли?", "И двата са прави."], ["⇒ △ABC ≅ △A′B′C′ (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AB = A′B′", "Кои страни са хипотенузите?", "AB и A′B′ — срещу правите ъгли."]],
      E: [[1, "Ъгълът между катетите е ∢A", "Катетите са AC и BC — ъгълът между тях е ∢C."], [4, "⇒ AB = A′C′", "A′C′ е катет. Хипотенузата е A′B′."], [3, "⇒ △ABC ≅ △B′A′C′ (I признак)", "AC = A′C′, затова на A отговаря A′, а не B′."]] },
    { k: "iso", lv: 2, prob: "В △ABC AC = BC, M и N са средите на BC и AC. Докажи, че медианите AM и BN са равни.", fig: function () { return geo({ A: [0, 0], B: [1, 0], C: [0.5, 1.2], M: [0.75, 0.6], N: [0.25, 0.6] }, { poly: ["ABC"], seg: [["AM", BLU], ["BN", BLU]], ang: [["ACB", ORG]], tick: [["AN", 1], ["NC", 1], ["CM", 1], ["MB", 1]] }); },
      L: [["AC = BC", "Какво дава условието?", "Равните бедра."], ["CM = 1/2 BC, CN = 1/2 AC ⇒ CM = CN", "Какво следва за половинките?", "M и N са среди на равни отсечки."], ["∢ACM = ∢BCN (общ ъгъл)", "Кой ъгъл е между равните страни?", "И двата са ∢ACB."], ["⇒ △AMC ≅ △BNC (I признак)", "Какво следва?", "AC = BC, CM = CN и ъгълът между тях."], ["⇒ AM = BN", "Кои страни са съответни?", "A ↔ B, M ↔ N."]],
      E: [[1, "CM = 1/2 AB, CN = 1/2 AC ⇒ CM = CN", "M е средата на BC, не на AB."], [2, "∢CAM = ∢CBN (общ ъгъл)", "Това са два различни ъгъла. Общият е при C."], [3, "⇒ △AMC ≅ △BNC (по три страни)", "Третите страни AM и BN тепърва ги доказваме."], [4, "⇒ AM = CN", "CN е страната, съответна на CM."]] }
  ]);

  var MG = { genPair: genPair, genThird: genThird, genCross: genCross, genMed: genMed, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 80", title: "Първи признак за еднаквост на триъгълници", color: "#2F6FDB",
    introRule: "<b>I признак:</b> ако <b>две страни и ъгълът между тях</b> от един триъгълник са съответно равни на две страни и ъгъла между тях от друг, триъгълниците са еднакви. Внимавай: ъгълът трябва да е <b>между</b> двете страни. Щом триъгълниците са еднакви, равни са и всички останали съответни елементи, дори медианите.",
    levels: [["основно", "буквите са по ред, цели числа"], ["като в учебника", "разбъркани букви, повече стъпки"]],
    cards: [{ title: "Кои са еднакви?", n: 3, kind: "quiz", gen: "genPair", rule: "Ъгълът трябва да е между двете равни страни." },
      { title: "Третата страна", n: 3, kind: "inputs", gen: "genThird", rule: "Първо докажи, че са еднакви. После намери съответната страна." },
      { title: "Отсечки с обща среда", n: 3, kind: "inputs", gen: "genCross", rule: "△AOD ≅ △BOC — ъглите при O са противоположни." },
      { title: "Съответни медиани", n: 3, kind: "inputs", gen: "genMed", rule: "В еднакви триъгълници съответните медиани са равни." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Провери всеки ред: какво е дадено, кой ъгъл е между страните, кое на кое отговаря." }],
    printLead: "Намери търсеното. Обоснови се с първи признак.", print: sheet([genThird, genCross, genMed], 6) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
