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
  // Урок 82 „Втори признак за еднаквост на триъгълници“ (стр. 13–14)
  // 1. Кои са еднакви? (зад. 7)
  function scale(P, k) { var o = {}; Object.keys(P).forEach(function (n) { o[n] = [P[n][0] * k, P[n][1] * k]; }); return o; }
  function genPair(lv) {
    var a = ri(38, 52), b = ri(68, 82), g = 180 - a - b; if (Math.abs(g - a) < 8 || Math.abs(g - b) < 8) return genPair(lv);
    var T = byAng(a, b), sa = Math.sin(R(a)) / Math.sin(R(g)), sb = Math.sin(R(b)) / Math.sin(R(g)), rot = shuffle([0, 80, 160, 250]), it = [], u = ri(4, 9);
    function item(P, side, marks, good) { it.push({ good: good, P: turn(P, rot[it.length], Math.random() < 0.5), o: { poly: ["ABC"], seg: [[side, RED]], tick: lv === 1 ? [[side, 1, RED]] : [], lab: lv === 2 ? [[side, u + "", RED]] : [], ang: marks.map(function (m) { var v = m === "a" ? ["BAC", ORG, a] : m === "b" ? ["ABC", BLU, b] : ["ACB", GRN, g]; return lv === 1 ? [v[0], v[1]] : [v[0], INK, v[2] + "°", 18, true]; }) } }); }
    item(T, "AB", ["a", "b"], true); item(T, "AB", lv === 1 ? ["a", "b"] : ["a", "g"], true); item(scale(T, 1 / sa), "BC", ["a", "b"], false); item(scale(T, 1 / sb), "AC", ["a", "b"], false);
    var r = pairOf(it, lv === 2 ? 82 : 56), third = "180° − " + a + "° − " + g + "° = " + b + "°";
    return Q("p" + a + b + r.ans, lv === 1 ? "Равните страни са червени, равните ъгли — с един цвят." : "Страните са в cm.", r.ans, r.wrong, lv === 1 ? "При " + r.ans + " червената страна е между двата отбелязани ъгъла — II признак. При другите тя е срещу един от тях." : "Намери третия ъгъл: " + third + ". При " + r.ans + " страната " + u + " cm е между ъгли " + a + "° и " + b + "°. При другите е срещу един от тях.",
      { fig: r.fig, ask: "Кои два триъгълника са еднакви по втори признак?", wrong: lv === 1 ? "Виж къде е червената страна спрямо двата ъгъла." : "Намери третия ъгъл и виж кои два са при страната.",
        steps: lv === 1 ? [S("Какво иска вторият признак?", "страна и двата ѝ прилежащи ъгъла", ""), S("При кои триъгълници червената страна е между двата ъгъла?", r.ans, "Ъглите са в двата края на страната."), S("Защо другите не стават?", "страната е срещу един от ъглите", "Няма друг триъгълник с такова разположение.")]
          : [S("Има ли триъгълник с различни дадени ъгли?", "да — с " + a + "° и " + g + "°", ""), S("Колко е третият му ъгъл?", third, "Сбор на ъглите в триъгълник."), S("При кои страната " + u + " cm е между " + a + "° и " + b + "°?", r.ans, "Страна и двата ѝ прилежащи ъгъла — II признак.")] });
  }
  // 2. Намери страна или периметър (зад. 1 и 2)
  function genSide(lv) {
    var n = names(lv), T = n.join("");
    if (Math.random() < 0.4) {
      var x = ri(2, 9) + (lv === 2 ? pick([0, 0.5]) : 0), P0 = byAng(90, 60), s1 = sd(n, 0, 1), s3 = sd(n, 1, 2), C2 = an(n, 2), B2 = an(n, 1), A2 = an(n, 0);
      return { key: "h" + x + lv, fig: geo2(P0, { poly: ["ABC"], right: ["BAC"], ang: [["ABC", ORG, "60°"]], m: 34 }, turn(ren(P0, T), pick([0, 90]), true), { poly: [T], right: [A2.slice(1)], ang: lv === 1 ? [[B2.slice(1), ORG, "60°"]] : [[C2.slice(1), BLU, "30°"]], m: 34 }), check: false,
        q: "В △ABC: AB = " + cm(x) + ", BC = " + cm(2 * x) + ", ∢BAC = 90°, ∢ABC = 60°. В △" + T + ": " + s1 + " = " + cm(x) + ", " + A2 + " = 90°, " + (lv === 1 ? B2 + " = 60°." : C2 + " = 30°."), ask: "Колко е " + s3 + "?", fields: [F(s3, 2 * x)],
        why: (lv === 2 ? B2 + " = 180° − 90° − 30° = 60°. " : "") + "AB = " + s1 + " и двата прилежащи ъгъла са равни ⇒ △ABC ≅ △" + T + " (II признак) ⇒ " + s3 + " = BC = " + cm(2 * x) + ".", hints: [lv === 2 ? "Колко е " + B2 + "?" : "Кои ъгли са при AB и при " + s1 + "?", "Коя страна е съответна на " + s3 + "?"],
        steps: (lv === 2 ? [S("Колко е " + B2 + "?", "180° − 90° − 30° = 60°", "Сбор на ъглите.")] : []).concat([S("Кои елементи са равни?", "AB = " + s1 + ",  ∢A = ∢" + n[0] + ",  ∢B = ∢" + n[1], ""), S("Еднакви ли са?", "△ABC ≅ △" + T + " (II признак)", "Страна и двата ѝ прилежащи ъгъла."), S("Колко е " + s3 + "?", s3 + " = BC = " + cm(2 * x), "B ↔ " + n[1] + ", C ↔ " + n[2] + ".")]) };
    }
    var c = ri(4, 12), b = ri(4, 12), a = ri(Math.abs(c - b) + 1, Math.min(14, c + b - 1)); if (lv === 2) c += 0.5; if (a >= b + c || a <= Math.abs(b - c)) return genSide(lv);
    var i = pick([[0, 1], [1, 2], [0, 2]]), ea = "∢" + "ABC"[i[0]] + " = ∢" + n[i[0]] + ", ∢" + "ABC"[i[1]] + " = ∢" + n[i[1]], qr = sd(n, 1, 2), pq = sd(n, 0, 1), p = a + b + c, two2 = lv === 1 || i[0] === 0 && i[1] === 1;
    if (lv === 1) { i = [0, 1]; ea = "∢A = ∢" + n[0] + ", ∢B = ∢" + n[1]; }
    return { key: "s" + a + "_" + b + "_" + c, q: "За △ABC и △" + T + " е дадено: " + ea + ", AB = " + pq + " = " + cm(c) + ", AC = " + cm(b) + " и " + qr + " = " + cm(a) + ".", ask: "Колко е периметърът на △ABC?", fields: [{ label: "P =", val: p, after: "cm" }], check: false,
      why: (two2 ? "" : "Щом два ъгъла са съответно равни, равни са и третите. ") + "△ABC ≅ △" + T + " (II признак) ⇒ BC = " + qr + " = " + cm(a) + ". P = " + num(c) + " + " + num(a) + " + " + num(b) + " = " + cm(p) + ".", hints: ["Равни страна и два ъгъла — какво следва?", "BC = " + qr + "."],
      steps: [S("Кои елементи са равни?", ea + ",\nAB = " + pq, "По условие."), S("Еднакви ли са?", "△ABC ≅ △" + T + " (II признак)", two2 ? "Страна и двата ѝ прилежащи ъгъла." : "Два равни ъгъла ⇒ и третите са равни. Значи и двата ъгъла при AB."), S("Коя страна липсва?", "BC = " + qr + " = " + cm(a), "Съответни страни."), S("Колко е периметърът?", num(c) + " + " + num(a) + " + " + num(b) + " = " + cm(p), "")] };
  }
  // 3. Успоредни отсечки (зад. 3)
  function genPar(lv) {
    var h = lv === 2 ? 0.5 : 0, o = ri(3, 7) + h, ad = ri(Math.ceil(o) + 1, Math.ceil(o) + 6), ac = ri(Math.ceil(o) + 1, Math.ceil(o) + 6); if (ad === ac || ad + ac <= 2 * o + 1 || Math.abs(ad - ac) >= 2 * o - 1) return genPar(lv);
    var P = bySid(2 * o, ad, ac), D = [P.A[0] + P.B[0] - P.C[0], -P.C[1]], W = turn({ A: P.A, B: P.B, C: P.C, D: D, O: [o, 0] }, 25, true);
    var t = { key: "u" + o + "_" + ad + "_" + ac, fig: geo(W, { seg: [["AB"], ["CD"], ["AD", BLU], ["BC", BLU]].concat(lv === 2 ? [["AC", "#6B7385", true]] : []), tick: [["DO", 1], ["OC", 1]], cross: "O", h: 240 }), check: false, hints: ["Кои ъгли са равни, щом AD ∥ BC? А при O?", "△AOD ≅ △BOC по II признак."] };
    var st = [S("Кои елементи на △AOD и △BOC са равни?", "DO = OC,  ∢AOD = ∢BOC,\n∢ADO = ∢BCO", "Противоположни ъгли при O; кръстни ъгли при AD ∥ BC."), S("Еднакви ли са?", "△AOD ≅ △BOC (II признак)", "Страна и двата ѝ прилежащи ъгъла."), S("Кои страни са съответни?", "OB = AO,  BC = AD", "A ↔ B, D ↔ C.")];
    if (lv === 1) { t.q = "DO = OC и AD ∥ BC. AO = " + cm(o) + ", AD = " + cm(ad) + "."; t.ask = "Намери AB и BC."; t.fields = [F("AB", 2 * o), F("BC", ad)]; t.why = "△AOD ≅ △BOC (II признак) ⇒ OB = AO = " + cm(o) + ", BC = AD = " + cm(ad) + ". AB = 2 · " + num(o) + " = " + cm(2 * o) + "."; t.steps = st.concat([S("Колко са AB и BC?", "AB = 2 · " + num(o) + " = " + cm(2 * o) + ",  BC = " + cm(ad), "")]); return t; }
    var p = 2 * o + ad + ac;
    t.q = "DO = OC и AD ∥ BC. AO = " + cm(o) + ", AD = " + cm(ad) + ", AC = " + cm(ac) + "."; t.ask = "Намери AB, BC и P(ABC)."; t.fields = [F("AB", 2 * o), F("BC", ad), { label: "P =", val: p, after: "cm" }];
    t.why = "△AOD ≅ △BOC (II признак) ⇒ OB = AO, BC = AD = " + cm(ad) + ". AB = " + cm(2 * o) + ". P(ABC) = " + num(2 * o) + " + " + ad + " + " + ac + " = " + cm(p) + ".";
    t.steps = st.concat([S("Колко са AB и BC?", "AB = 2 · " + num(o) + " = " + cm(2 * o) + ",  BC = " + cm(ad), ""), S("Колко е P(ABC)?", num(2 * o) + " + " + ad + " + " + ac + " = " + cm(p), "AB + BC + AC.")]); return t;
  }
  // 4. Два триъгълника с обща страна (зад. 4)
  function genCommon(lv) {
    var b = ri(25, 45), c = ri(35, 70), a = 180 - b - c, two = lv === 2 && Math.random() < 0.6; if (a <= b + 12 || a > 125) return genCommon(lv);
    var P = byAng(a, b); P.D = two ? [1 - P.C[0], -P.C[1]] : [1 - P.C[0], P.C[1]];
    var r = two ? a + b : a - b; if (two && r >= 175) return genCommon(lv);
    var fig = geo(P, { seg: [["AB"], ["AC"], ["BC"], ["BD"], ["AD"]], ang: [["ABC", BLU, null, 30], ["BAD", BLU, null, 30], ["BAC", RED, null, 18], ["ABD", RED, null, 18]], h: two ? 240 : 200 });
    return { key: "o" + b + c + two, fig: fig, q: "∢BAC = ∢ABD и ∢ABC = ∢BAD. ∢ABC = " + b + "°, ∢ADB = " + c + "°.", ask: "Намери ∢BAC и ∢DBC.", fields: [F("∢BAC", a, "°"), F("∢DBC", r, "°")], check: false,
      why: "AB е обща ⇒ △ABC ≅ △BAD (II признак) ⇒ ∢ACB = ∢ADB = " + c + "°. ∢BAC = 180° − " + b + "° − " + c + "° = " + a + "°. ∢ABD = " + a + "°, ∢DBC = " + a + "° " + (two ? "+" : "−") + " " + b + "° = " + r + "°.",
      hints: ["Коя страна е обща? Кои триъгълници са еднакви?", "∢ACB = ∢ADB.", two ? "C и D са от двете страни на AB — ъглите се събират." : "C и D са от една страна на AB — извади ъглите."],
      steps: [S("Кои триъгълници са еднакви?", "△ABC ≅ △BAD (II признак)", "AB е обща, а двата ъгъла при нея са съответно равни."), S("Колко е ∢ACB?", "∢ACB = ∢ADB = " + c + "°", "Съответни ъгли."), S("Колко е ∢BAC?", "180° − (" + b + "° + " + c + "°) = " + a + "°", "Сбор на ъглите в △ABC."), S("Колко е ∢DBC?", "∢DBC = ∢ABD " + (two ? "+" : "−") + " ∢ABC = " + a + "° " + (two ? "+" : "−") + " " + b + "° = " + r + "°", two ? "C и D са от различни страни на AB." : "C и D са от една и съща страна на AB.")] };
  }
  // 5. Хвани грешката
  var T1 = byAng(55, 65);
  var genProof = proof([
    { k: "h", prob: "△ABC ≅ △A′B′C′, AH и A′H′ са височини. Докажи, че AH = A′H′.", fig: function () { var C = T1.C, B = T1.B, d = [C[0] - B[0], C[1] - B[1]], t = -(B[0] * d[0] + B[1] * d[1]) / (d[0] * d[0] + d[1] * d[1]), a = { A: T1.A, B: B, C: C, H: [B[0] + t * d[0], B[1] + t * d[1]] }; return geo2(a, { poly: ["ABC"], seg: [["AH", BLU]], right: ["AHB"], ang: [["ACB", ORG]] }, ren(a, "A′B′C′H′"), { poly: ["A′B′C′"], seg: [["A′H′", BLU]], right: ["A′H′B′"], ang: [["A′C′B′", ORG]] }); },
      L: [["AC = A′C′, ∢ACB = ∢A′C′B′", "Какво дава условието?", "Съответни елементи на еднакви триъгълници."], ["∢AHC = ∢A′H′C′ = 90°", "Какво знаем за височините?", "Височината е перпендикулярна на страната."], ["⇒ △AHC ≅ △A′H′C′ (II признак)", "Какво следва?", "Равни страна и два ъгъла."], ["⇒ AH = A′H′", "Кои страни са съответни?", "A ↔ A′, H ↔ H′."]],
      E: [[1, "∢HAC = ∢H′A′C′ = 90°", "Правият ъгъл е при петата H, не при A."], [2, "⇒ △AHC ≅ △A′H′C′ (I признак)", "Имаме една страна и два ъгъла — това е II признак."], [3, "⇒ AH = C′H′", "На A отговаря A′, значи на AH отговаря A′H′."]] },
    { k: "l", prob: "△ABC ≅ △A′B′C′, CL и C′L′ са ъглополовящи. Докажи, че CL = C′L′.", fig: function () { var bc = Math.hypot(T1.C[0] - 1, T1.C[1]), ac = Math.hypot(T1.C[0], T1.C[1]), a = { A: T1.A, B: T1.B, C: T1.C, L: [ac / (ac + bc), 0] }; return geo2(a, { poly: ["ABC"], seg: [["CL", BLU]], ang: [["BAC", ORG], ["ACL", GRN], ["LCB", GRN]], at: { L: [0, 18] } }, ren(a, "A′B′C′L′"), { poly: ["A′B′C′"], seg: [["C′L′", BLU]], ang: [["B′A′C′", ORG], ["A′C′L′", GRN], ["L′C′B′", GRN]], at: { "L′": [0, 18] } }); },
      L: [["AC = A′C′, ∢A = ∢A′, ∢ACB = ∢A′C′B′", "Какво дава условието?", "Съответни елементи."], ["∢ACL = 1/2 ∢ACB, ∢A′C′L′ = 1/2 ∢A′C′B′ ⇒ ∢ACL = ∢A′C′L′", "Какво прави ъглополовящата?", "Дели ъгъла на две равни части, а целите ъгли са равни."], ["⇒ △ACL ≅ △A′C′L′ (II признак)", "Какво следва?", "AC и двата ѝ прилежащи ъгъла."], ["⇒ CL = C′L′", "Кои страни са съответни?", "C ↔ C′, L ↔ L′."]],
      E: [[1, "AL = 1/2 AB, A′L′ = 1/2 A′B′ ⇒ AL = A′L′", "Ъглополовящата дели ъгъла наполовина, не страната. Страната я дели медианата."], [2, "⇒ △ACL ≅ △A′C′L′ (I признак)", "Имаме една страна и два ъгъла — това е II признак."], [3, "⇒ CL = A′L′", "На C отговаря C′, значи на CL отговаря C′L′."]] },
    { k: "par", prob: "AB и CD се пресичат в O, DO = OC и AD ∥ BC. Докажи, че AO = OB.", fig: function () { return geo({ A: [-1.3, -0.6], B: [1.3, 0.6], D: [-1.2, 0.5], C: [1.2, -0.5], O: [0, 0] }, { seg: [["AB"], ["CD"], ["AD", BLU], ["BC", BLU]], tick: [["DO", 1], ["OC", 1]], cross: "O", h: 180 }); },
      L: [["DO = OC", "Какво дава условието?", ""], ["∢AOD = ∢BOC (противоположни)", "Кои ъгли при O са равни?", "Правите AB и CD се пресичат в O."], ["∢ADO = ∢BCO (кръстни, AD ∥ BC)", "Какво дава успоредността?", "Кръстни ъгли при пресечна CD."], ["⇒ △AOD ≅ △BOC (II признак)", "Какво следва?", "Страна и двата ѝ прилежащи ъгъла."], ["⇒ AO = OB", "Кои страни са съответни?", "A ↔ B, O ↔ O."]],
      E: [[1, "∢AOD = ∢AOC (противоположни)", "∢AOD и ∢AOC са съседни."], [2, "∢ADO = ∢OBC (кръстни, AD ∥ BC)", "Кръстен на ъгъла при D е ъгълът при C. Пресечната е CD."], [4, "⇒ AO = OC", "OC е съответна на OD. На AO отговаря OB."]] },
    { k: "com", lv: 2, prob: "∢BAC = ∢ABD и ∢ABC = ∢BAD. Докажи, че AC = BD и BC = AD.", fig: function () { var P = byAng(80, 40); P.D = [1 - P.C[0], P.C[1]]; return geo(P, { seg: [["AB"], ["AC"], ["BC"], ["BD"], ["AD"]], ang: [["ABC", BLU, null, 30], ["BAD", BLU, null, 30], ["BAC", RED, null, 18], ["ABD", RED, null, 18]] }); },
      L: [["∢BAC = ∢ABD, ∢ABC = ∢BAD", "Какво дава условието?", ""], ["AB = BA (обща страна)", "Коя страна е равна?", "AB е страна и на двата триъгълника."], ["⇒ △ABC ≅ △BAD (II признак)", "Какво следва? Внимавай с реда.", "Ъгълът при A е равен на ъгъла при B: A ↔ B, B ↔ A, C ↔ D."], ["⇒ AC = BD, BC = AD", "Кои страни са съответни?", "A ↔ B, C ↔ D."]],
      E: [[1, "AC = BD (по условие)", "Това не е дадено — точно него доказваме."], [2, "⇒ △ABC ≅ △ABD (II признак)", "Буквите не са в точния ред: ∢BAC = ∢ABD, значи A ↔ B."], [3, "⇒ AC = AD, BC = BD", "A ↔ B и C ↔ D, затова на AC отговаря BD."]] }
  ]);

  var MG = { genPair: genPair, genSide: genSide, genPar: genPar, genCommon: genCommon, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 82", title: "Втори признак за еднаквост на триъгълници", color: "#2F6FDB",
    introRule: "<b>II признак:</b> ако <b>страна и двата прилежащи към нея ъгъла</b> от един триъгълник са съответно равни на страна и двата ѝ прилежащи ъгъла от друг, триъгълниците са еднакви. Знаеш ли два ъгъла, знаеш и третия, затова стига <b>страна и два съответни ъгъла</b>. В еднакви триъгълници са равни и съответните <b>височини</b> и <b>ъглополовящи</b>.",
    levels: [["основно", "буквите са по ред, цели числа"], ["като в учебника", "трети ъгъл, разбъркани букви, два случая"]],
    cards: [{ title: "Кои са еднакви?", n: 3, kind: "quiz", gen: "genPair", rule: "Къде е страната — между двата ъгъла или срещу единия?", rule2: "Ако са дадени различни ъгли, намери третия." },
      { title: "Страна и периметър", n: 3, kind: "inputs", gen: "genSide", rule: "Първо докажи еднаквостта, после пренеси страната." },
      { title: "Успоредни отсечки", n: 3, kind: "inputs", gen: "genPar", rule: "AD ∥ BC дава равни кръстни ъгли." },
      { title: "Обща страна", n: 3, kind: "inputs", gen: "genCommon", rule: "Общата страна е равна сама на себе си. Гледай къде са C и D." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Кой признак е използван? Кое на кое отговаря?" }],
    printLead: "Намери търсеното. Обоснови се с втори признак.", print: sheet([genSide, genPar, genCommon], 6) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
