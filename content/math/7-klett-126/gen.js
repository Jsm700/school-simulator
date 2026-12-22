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
  // ── Успоредници (уроци 119+), след gfig.txt. par(a, b, α): ABCD с AB = a, AD = b, ∢A = α; O — пресечната точка на диагоналите
  function par(a, b, al) { var P = { A: [0, 0], B: [a, 0], C: [a + b * Math.cos(R(al)), b * Math.sin(R(al))], D: [b * Math.cos(R(al)), b * Math.sin(R(al))] }; return P; }
  function withO(P) { P.O = mid(P.A, P.C); return P; }
  function pg(P, o) { o = o || {}; o.poly = ["ABCD"]; o.h = o.h || 190; return geo(P, o); }
  function ftq(P, A, B) { var x = B[0] - A[0], y = B[1] - A[1], t = ((P[0] - A[0]) * x + (P[1] - A[1]) * y) / (x * x + y * y); return [A[0] + t * x, A[1] + t * y]; }
  // „успоредник ли е“ и подобни: rows = [[условие, номер на верния отговор, защо, lv?]]
  function judge(rows, opts, ask, wrong) { return function (lv) { var r = pick(rows.filter(function (x) { return !x[3] || x[3] <= lv; })), t = Q("j" + r[0], r[0], opts[r[1]], [], r[2], { ask: ask, wrong: wrong, steps: [S("Какво точно е дадено?", r[0], ""), S("Кое свойство или признак се отнася за това?", r[2], ""), S("Какъв е изводът?", opts[r[1]], "")] }); t.opts = opts; return t; }; }
  // Урок 126 „Ромб“ (стр. 87–88)
  function rh(p, q) { return withO({ A: [-p, 0], B: [0, -q], C: [p, 0], D: [0, q] }); }   // p, q — половините диагонали
  function dF(p, q, o) { o = o || {}; o.seg = [["AC", RED], ["BD", BLU]].concat(o.seg || []); o.at = o.at || {}; o.at.O = o.at.O || [13, 18]; o.h = o.h || 210; return pg(rh(p, q), o); }
  function hF(al, o) { var P = par(2, 2, al); o = o || {}; if (o.H) { P.H = [P.D[0], 0]; o.seg = [["DH", RED]].concat(o.seg || []); o.right = ["DHB"]; o.at = { H: [0, 18] }; } return pg(P, o); }
  var PT = [[3, 4, 5], [6, 8, 10], [5, 12, 13], [8, 15, 17], [9, 12, 15], [12, 16, 20], [15, 20, 25], [7, 24, 25]], DD = "Диагоналите на ромба са перпендикулярни и се разполовяват.";
  // 1. Страна, периметър, лице
  function genArea(lv) {
    var k = pick(lv === 1 ? [0, 1] : [2, 3]);
    if (k === 0) { var a = ri(5, 16), h = ri(2, a - 1); return { key: "p" + a + "_" + h, fig: hF(65, { H: 1 }), q: "Периметърът на ромб е " + 4 * a + " cm, а височината му е " + h + " cm.", ask: "Намери страната и лицето.", fields: [F("a", a), F("S", a * h, "cm²")], check: false, why: "a = " + 4 * a + " : 4 = " + a + " cm. S = a · h = " + a + " · " + h + " = " + a * h + " cm².", hints: ["Четирите страни са равни.", "Ромбът е успоредник: S = a · h."], steps: [S("Колко е страната?", 4 * a + " : 4 = " + a + " cm", "Всички страни са равни."), S("Колко е лицето?", a + " · " + h + " = " + a * h + " cm²", "S = a · h, както при всеки успоредник.")] }; }
    if (k === 1) { var x = ri(3, 14), y = ri(3, 14) * 2; if (y === 2 * x) y += 2; return { key: "d" + x + "_" + y, fig: dF(1.6, 1), q: "Диагоналите на ромб са " + 2 * x + " cm и " + y + " cm.", ask: "Колко е лицето му?", fields: [F("S", x * y, "cm²")], check: false, why: "S = d₁ · d₂ : 2 = " + 2 * x + " · " + y + " : 2 = " + x * y + " cm².", hints: ["S = d₁ · d₂ : 2."], steps: [S("Коя формула ползваме?", "S = d₁ · d₂ : 2", "Диагоналите са перпендикулярни."), S("Колко е лицето?", 2 * x + " · " + y + " : 2 = " + x * y + " cm²", "")] }; }
    var t = pick(PT), p = t[0], q = t[1], c = t[2], s2 = S("Колко е страната?", "a² = " + p + "² + " + q + "² = " + c * c + " ⇒ a = " + c + " cm", "Питагорова теорема в △ABO: катетите са половините диагонали.");
    if (k === 2) return { key: "s" + p + "_" + q, fig: dF(1.6, 1), q: "Диагоналите на ромба ABCD са " + 2 * q + " cm и " + 2 * p + " cm.", ask: "Намери лицето и страната му.", fields: [F("S", 2 * p * q, "cm²"), F("a", c)], check: false, why: "S = " + 2 * q + " · " + 2 * p + " : 2 = " + 2 * p * q + " cm². Половините са " + q + " и " + p + " cm ⇒ a² = " + c * c + " ⇒ a = " + c + " cm.", wrong: "За страната вземи половините от диагоналите.", hints: ["S = d₁ · d₂ : 2.", "△ABO е правоъгълен."], steps: [S("Колко е лицето?", 2 * q + " · " + 2 * p + " : 2 = " + 2 * p * q + " cm²", "S = d₁ · d₂ : 2."), S("Колко са половините диагонали?", q + " cm и " + p + " cm", DD), s2] };
    return { key: "r" + p + "_" + q, fig: dF(1.6, 1), q: "Лицето на ромб е " + 2 * p * q + " cm², а единият му диагонал е " + 2 * p + " cm.", ask: "Намери другия диагонал и страната.", fields: [F("d₂", 2 * q), F("a", c)], check: false, why: "d₂ = 2 · " + 2 * p * q + " : " + 2 * p + " = " + 2 * q + " cm. Половините са " + p + " и " + q + " cm ⇒ a = " + c + " cm.", hints: ["2S = d₁ · d₂.", "△ABO е правоъгълен."], steps: [S("Колко е другият диагонал?", "2 · " + 2 * p * q + " : " + 2 * p + " = " + 2 * q + " cm", "От S = d₁ · d₂ : 2."), S("Колко са половините диагонали?", p + " cm и " + q + " cm", DD), s2] };
  }
  // 2. Ъгли
  function genAng(lv) {
    var k = pick(lv === 1 ? [0, 1] : [2, 3]), f = function (x, m) { return dF(1.5, 1.5 * Math.tan(R(x)), { ang: m }); };
    if (k === 0) { var x = ri(18, 42); return { key: "a" + x, fig: f(x, [["ACD", ORG, x + "°"]]), q: "В ромба ABCD ∢ACD = " + x + "°.", ask: "Намери ∢BCD и ∢ABC.", fields: [F("∢BCD", 2 * x, "°"), F("∢ABC", 180 - 2 * x, "°")], check: false, why: "AC е ъглополовяща ⇒ ∢BCD = 2 · " + x + "° = " + 2 * x + "°. ∢ABC = 180° − " + 2 * x + "° = " + (180 - 2 * x) + "°.", hints: ["Диагоналът разполовява ъгъла."], steps: [S("Колко е ∢BCD?", "2 · " + x + "° = " + 2 * x + "°", "AC е ъглополовяща на ∢BCD."), S("Колко е ∢ABC?", "180° − " + 2 * x + "° = " + (180 - 2 * x) + "°", "Прилежащи ъгли.")] }; }
    if (k === 1) { var y = ri(48, 72); return { key: "b" + y, fig: f(90 - y, []), q: "В ромба ABCD ∢ABC = " + 2 * y + "°.", ask: "Намери ∢ABD и ∢BAC.", fields: [F("∢ABD", y, "°"), F("∢BAC", 90 - y, "°")], check: false, why: "BD е ъглополовяща ⇒ ∢ABD = " + y + "°. AC ⊥ BD ⇒ ∢BAC = 90° − " + y + "° = " + (90 - y) + "°.", hints: ["BD разполовява ∢ABC.", "△ABO е правоъгълен."], steps: [S("Колко е ∢ABD?", 2 * y + "° : 2 = " + y + "°", "Диагоналът е ъглополовяща."), S("Какъв е △ABO?", "∢AOB = 90°", "Диагоналите са перпендикулярни."), S("Колко е ∢BAC?", "90° − " + y + "° = " + (90 - y) + "°", "")] }; }
    if (k === 2) { var n = pick([2, 4, 5, 8, 9]), z = 90 / (n + 1), sw = Math.random() < 0.5, A = sw ? z : n * z; return { key: "n" + n + sw, fig: dF(1.6, 1), q: "В ромба ABCD " + (sw ? "∢ABD = " + n + " · ∢BAC" : "∢BAC = " + n + " · ∢ABD") + ". (Чертежът е само скица.)", ask: "Намери ∢BAD и ∢ABC.", fields: [F("∢BAD", 2 * A, "°"), F("∢ABC", 180 - 2 * A, "°")], check: false, why: "∢BAC + ∢ABD = 90° ⇒ x + " + n + "x = 90° ⇒ x = " + z + "°. ∢BAC = " + A + "°, ∢ABD = " + (90 - A) + "° ⇒ ∢BAD = " + 2 * A + "°, ∢ABC = " + (180 - 2 * A) + "°.", hints: ["Колко е сборът на ∢BAC и ∢ABD?", "Диагоналите са ъглополовящи."], steps: [S("Колко е ∢BAC + ∢ABD?", "90°", "△ABO е правоъгълен."), S("Кое уравнение решаваме?", "x + " + n + "x = 90° ⇒ x = " + z + "°", "По-малкият ъгъл е x."), S("Колко са двата ъгъла?", "∢BAC = " + A + "°, ∢ABD = " + (90 - A) + "°", ""), S("Колко са ъглите на ромба?", "∢BAD = 2 · " + A + "° = " + 2 * A + "°, ∢ABC = 2 · " + (90 - A) + "° = " + (180 - 2 * A) + "°", "")] }; }
    var w = ri(16, 44), d = 180 - 3 * w; return { key: "m" + w, fig: f(w, [["ACD", ORG], ["ABC", BLU]]), q: "В ромба ABCD ∢ABC − ∢ACD = " + d + "°.", ask: "Намери ∢ACD и ∢ABC.", fields: [F("∢ACD", w, "°"), F("∢ABC", 180 - 2 * w, "°")], check: false, why: "∢ACD = x ⇒ ∢BCD = 2x, ∢ABC = 180° − 2x. 180° − 2x − x = " + d + "° ⇒ x = " + w + "°, ∢ABC = " + (180 - 2 * w) + "°.", hints: ["Означи ∢ACD = x. Колко е ∢BCD?", "∢ABC + ∢BCD = 180°."], steps: [S("Ако ∢ACD = x, колко е ∢ABC?", "∢BCD = 2x ⇒ ∢ABC = 180° − 2x", "AC е ъглополовяща."), S("Кое уравнение получаваме?", "180° − 2x − x = " + d + "°", ""), S("Колко е x?", "3x = " + (180 - d) + "° ⇒ x = " + w + "°", ""), S("Колко е ∢ABC?", "180° − " + 2 * w + "° = " + (180 - 2 * w) + "°", "")] };
  }
  // 3. Височина, 30° и 60°
  function gen30(lv) {
    var k = pick(lv === 1 ? [0, 1] : [2, 3]), a = ri(2, 10) * 2;
    if (k === 0) return { key: "a" + a, fig: hF(30, { H: 1, ang: [["DAB", ORG, "30°"]], h: 160 }), q: "Ромб има страна " + a + " cm и остър ъгъл 30°.", ask: "Намери височината и лицето.", fields: [F("h", a / 2), F("S", a * a / 2, "cm²")], check: false, why: "DH е катет срещу 30° ⇒ h = " + a + " : 2 = " + a / 2 + " cm. S = " + a + " · " + a / 2 + " = " + a * a / 2 + " cm².", hints: ["△AHD е правоъгълен с ъгъл 30°."], steps: [S("Колко е височината DH?", "AD : 2 = " + a / 2 + " cm", "Катет срещу 30°."), S("Колко е лицето?", a + " · " + a / 2 + " = " + a * a / 2 + " cm²", "S = a · h.")] };
    if (k === 1) return { key: "b" + a, fig: hF(60, { ang: [["DAB", ORG, "60°"]], seg: [["BD", BLU]] }), q: "Ромбът ABCD има ∢A = 60° и диагонал BD = " + a + " cm.", ask: "Намери страната и периметъра.", fields: [F("AB", a), F("P", 4 * a)], check: false, why: "AB = AD и ∢A = 60° ⇒ △ABD е равностранен ⇒ AB = BD = " + a + " cm. P = 4 · " + a + " = " + 4 * a + " cm.", hints: ["Какъв е △ABD?"], steps: [S("Какъв е △ABD?", "равностранен", "AB = AD и ъгъл 60°."), S("Колко е страната?", "AB = BD = " + a + " cm", ""), S("Колко е периметърът?", "4 · " + a + " = " + 4 * a + " cm", "")] };
    if (k === 2) return { key: "c" + a, fig: hF(35, { H: 1, h: 170 }), q: "Ромб има страна " + a + " cm и лице " + a * a / 2 + " cm².", ask: "Намери височината, острия ъгъл и разстоянието от пресечната точка на диагоналите до страната.", fields: [F("h", a / 2), F("ъгълът", 30, "°"), F("разстоянието", a / 4)], check: false, why: "h = " + a * a / 2 + " : " + a + " = " + a / 2 + " cm. Височината е половината от страната ⇒ острият ъгъл е 30°. O е по средата между срещуположните страни ⇒ разстоянието е " + a / 2 + " : 2 = " + num(a / 4) + " cm.", hints: ["S = a · h.", "Сравни h със страната.", "O е по средата между двете успоредни страни."], steps: [S("Колко е височината?", a * a / 2 + " : " + a + " = " + a / 2 + " cm", "S = a · h."), S("Колко е острият ъгъл?", "h = a : 2 ⇒ 30°", "Катет, равен на половината хипотенуза, лежи срещу 30°."), S("Колко е разстоянието от O?", a / 2 + " : 2 = " + num(a / 4) + " cm", "O е на равни разстояния от двете успоредни страни.")] };
    return { key: "d" + a, fig: hF(60, { ang: [["ABC", BLU]], seg: [["BD", BLU]] }), q: "Ромбът ABCD има периметър " + 4 * a + " cm и ∢ABC = 120°.", ask: "Намери ∢BAD и диагонала BD.", fields: [F("∢BAD", 60, "°"), F("BD", a)], check: false, why: "∢BAD = 180° − 120° = 60°. AB = AD = " + a + " cm ⇒ △ABD е равностранен ⇒ BD = " + a + " cm.", hints: ["Колко е ∢BAD?", "Какъв е △ABD?"], steps: [S("Колко е ∢BAD?", "180° − 120° = 60°", ""), S("Колко е страната?", 4 * a + " : 4 = " + a + " cm", ""), S("Колко е BD?", "△ABD е равностранен ⇒ BD = " + a + " cm", "AB = AD и ъгъл 60°.")] };
  }
  // 4. Ромб ли е?
  var genIs = judge([
    ["ABCD е успоредник и AB = BC.", 0, "Две съседни страни са равни, а срещуположните са равни винаги ⇒ и четирите са равни."],
    ["ABCD е успоредник и AC ⊥ BD.", 0, "Успоредник с перпендикулярни диагонали е ромб."],
    ["ABCD е успоредник и AC = BD.", 1, "Равните диагонали дават правоъгълник. За съседните страни не знаем нищо."],
    ["AB = BC = CD = DA.", 0, "Срещуположните страни са равни ⇒ успоредник, а и четирите са равни."],
    ["AC ⊥ BD. Друго не знаем.", 2, "Не е казано, че диагоналите се разполовяват."],
    ["ABCD е успоредник и AC разполовява ∢BAD.", 0, "Успоредник, в който диагонал е ъглополовяща, е ромб."],
    ["AB = CD и AD = BC.", 1, "Срещуположните страни са равни ⇒ успоредник. Съседните може да са различни."],
    ["AO = OC, BO = OD и AC ⊥ BD, където O е пресечната точка на диагоналите.", 0, "Разполовяват се ⇒ успоредник; перпендикулярни са ⇒ ромб."],
    ["AB = BC и CD = DA.", 2, "Равни са съседни страни по двойки. AB и CD може да са различни."],
    ["ABCD е успоредник и ∢A = 60°.", 1, "Ъгълът не казва нищо за страните."],
    ["AB ∥ CD, AB = CD и AC ⊥ BD.", 0, "Две успоредни и равни страни ⇒ успоредник; AC ⊥ BD ⇒ ромб.", 2],
    ["AB ∥ CD и AC ⊥ BD.", 2, "Може да е трапец с перпендикулярни диагонали.", 2],
    ["ABCD е успоредник и височините му към AB и BC са равни.", 0, "S = AB · h = BC · h ⇒ AB = BC.", 2]
  ], ["ромб е", "успоредник е, но не следва, че е ромб", "не следва, че е успоредник"], "Какво следва за четириъгълника ABCD?", "Първо виж успоредник ли е. После — равни ли са съседните страни.");
  // 5. Хвани грешката
  var genProof = proof([
    { k: "1", prob: "ABCD е ромб. Докажи, че AC ⊥ BD.", fig: function () { return dF(1.6, 1, { tick: [["AB", 1], ["AD", 1]] }); }, L: [["AB = AD", "Какво знаем за страните?", "Страни на ромб."], ["BO = DO", "А за диагоналите?", "Ромбът е успоредник."], ["AO = AO (обща) ⇒ △ABO ≅ △ADO (III признак)", "Какво следва?", "Три страни."], ["⇒ ∢AOB = ∢AOD", "Кои ъгли са съответни?", "B ↔ D."], ["∢AOB + ∢AOD = 180° ⇒ ∢AOB = 90°", "Колко е сборът им?", "Съседни ъгли."]],
      E: [[1, "BO = AO", "Диагоналите се разполовяват, но половините на различни диагонали не са равни."], [2, "AO = AO (обща) ⇒ △ABO ≅ △ADO (II признак)", "Използвахме три страни — III признак."], [4, "∢AOB + ∢AOD = 90° ⇒ ∢AOB = 45°", "Съседните ъгли имат сбор 180°."]] },
    { k: "2", prob: "ABCD е успоредник с AC ⊥ BD. Докажи, че е ромб.", fig: function () { return dF(1.6, 1, { right: ["AOB"], at: { O: [15, 20] } }); }, L: [["BO = DO", "Какво знаем за успоредника?", "Диагоналите се разполовяват."], ["∢AOB = ∢AOD = 90°", "Какво дава AC ⊥ BD?", ""], ["AO = AO (обща) ⇒ △ABO ≅ △ADO (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AB = AD", "Кои страни са съответни?", "B ↔ D."], ["⇒ ABCD е ромб", "Какъв е изводът?", "Успоредник с две равни съседни страни."]],
      E: [[2, "AO = AO (обща) ⇒ △ABO ≅ △ADO (III признак)", "Имаме две страни и ъгъла между тях — I признак."], [3, "⇒ AB = CD", "На AB отговаря AD. AB = CD важи за всеки успоредник."], [4, "⇒ ABCD е правоъгълник", "Доказахме равни съседни страни, а не прав ъгъл."]] },
    { k: "3", prob: "В успоредника ABCD диагоналът AC разполовява ∢BAD. Докажи, че ABCD е ромб.", fig: function () { return pg(par(2, 2, 62), { seg: [["AC", RED]], ang: [["BAC", ORG], ["CAD", BLU, "", 30]] }); }, L: [["∢BAC = ∢DAC", "Какво е дадено?", ""], ["∢DAC = ∢BCA (кръстни, AD ∥ BC)", "Кои ъгли са кръстни?", ""], ["⇒ ∢BAC = ∢BCA", "Какво следва?", ""], ["⇒ AB = BC", "Какъв е △ABC?", "Срещу равни ъгли — равни страни."], ["⇒ ABCD е ромб", "Какъв е изводът?", "Успоредник с две равни съседни страни."]],
      E: [[1, "∢DAC = ∢BCA (съответни, AD ∥ BC)", "Лежат от двете страни на AC — кръстни са."], [3, "⇒ AB = AC", "Срещу ∢BCA е AB, а срещу ∢BAC е BC."], [4, "⇒ ABCD е правоъгълник", "Имаме равни съседни страни — ромб."]] },
    { k: "4", prob: "ABCD е ромб. Докажи, че S = AC · BD : 2.", fig: function () { return dF(1.6, 1, { right: ["AOB"], at: { O: [15, 20] } }); }, L: [["BO и DO са височини към AC", "Какво дава AC ⊥ BD?", ""], ["S(ABC) = AC · BO : 2", "Колко е лицето на △ABC?", ""], ["S(ADC) = AC · DO : 2", "А на △ADC?", ""], ["S = AC · (BO + DO) : 2", "Колко е общото лице?", "Събираме."], ["BO + DO = BD ⇒ S = AC · BD : 2", "Колко е BO + DO?", ""]],
      E: [[1, "S(ABC) = AC · BO", "Лицето на триъгълник е половината от произведението."], [4, "BO + DO = BD ⇒ S = AC · BD", "Пропуснато е делението на 2."], [2, "S(ADC) = AD · DO : 2", "DO е височина към AC, а не към AD."]] }
  ]);
  var MG = { genArea: genArea, genAng: genAng, gen30: gen30, genIs: genIs, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 126", title: "Ромб", color: "#8A4FD8",
    introRule: "<b>Ромб</b> — успоредник с две равни съседни страни (значи и четирите са равни). Диагоналите му са <b>перпендикулярни</b> и са <b>ъглополовящи</b> на ъглите. Лице: <b>S = a · h</b> или <b>S = d₁ · d₂ : 2</b>. <b>Признаци:</b> успоредник с AC ⊥ BD или с диагонал — ъглополовяща.",
    levels: [["основно", "страна, лице, ъгли"], ["като в учебника", "уравнения за ъглите, страна от диагоналите"]],
    cards: [{ title: "Страна и лице", n: 3, kind: "inputs", gen: "genArea", rule: "S = a · h = d₁ · d₂ : 2." }, { title: "Ъгли", n: 3, kind: "inputs", gen: "genAng", rule: "Диагоналите са ъглополовящи и са перпендикулярни." }, { title: "Когато има 30° или 60°", n: 3, kind: "inputs", gen: "gen30", rule: "При 60° малкият диагонал е равен на страната." },
      { title: "Ромб ли е?", n: 3, kind: "quiz", gen: "genIs", rule: "Първо успоредник, после равни съседни страни." }, { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Всеки ред следва от предишните." }],
    printLead: "Намери търсеното.", print: sheet([genArea, genAng, gen30], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
