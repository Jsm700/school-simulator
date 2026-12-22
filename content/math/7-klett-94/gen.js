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
  // Урок 94 „Медиана към хипотенузата в правоъгълен триъгълник“ (стр. 32–33)
  function rt(a) { var P = byAng(a, 90 - a); P.M = [0.5, 0]; return P; }   // ∢C = 90°, M — среда на AB
  function mFig(a, o) { var P = rt(a); o = o || {}; if (o.H) P.H = [P.C[0], 0]; return geo(P, { poly: ["ABC"], seg: [["CM", RED]].concat(o.H ? [["CH", BLU]] : []), right: (o.noR ? [] : ["ACB"]).concat(o.H ? ["CHB"] : []), tick: o.noT ? [] : [["AM", 1], ["MB", 1]], ang: o.ang || [], at: { M: [0, 18], H: [0, 18] }, h: 200 }); }
  var TH = "Медианата към хипотенузата е половината от нея.";
  // 1. Медиана и хипотенуза (теорема 1)
  function genMed(lv) {
    var x = ri(2, 15) + (lv === 2 ? pick([0.5, 0.2, 0.7]) : pick([0, 0, 0.5])), x2 = Math.round(20 * x) / 10, a = ri(28, 62), k = pick(lv === 1 ? ["c", "h"] : ["c", "s", "d"]);
    if (k === "c") return { key: "c" + x, fig: mFig(a), q: "∢ACB = 90°, CM е медиана, AB = " + cm(x2) + ".", ask: "Намери CM и AM.", fields: [F("CM", x), F("AM", x)], check: false, why: "CM = AB : 2 = " + num(x2) + " : 2 = " + cm(x) + ". AM също е половината от AB: " + cm(x) + ".", hints: ["AB е хипотенузата. CM е медиана към нея."],
      steps: [S("Коя страна е хипотенузата?", "AB", "Срещу правия ъгъл."), S("Колко е CM?", num(x2) + " : 2 = " + cm(x), TH), S("Колко е AM?", num(x2) + " : 2 = " + cm(x), "M е средата на AB.")] };
    if (k === "h") return { key: "h" + x, fig: mFig(a), q: "∢ACB = 90°, медианата CM = " + cm(x) + ".", ask: "Колко е хипотенузата AB?", fields: [F("AB", x2)], check: false, why: "CM = AB : 2 ⇒ AB = 2 · " + num(x) + " = " + cm(x2) + ".", hints: ["CM е половината от AB."], steps: [S("Как са CM и AB?", "CM = AB : 2", TH), S("Колко е AB?", "2 · " + num(x) + " = " + cm(x2), "")] };
    var s = k === "s", v = s ? Math.round(30 * x) / 10 : x;
    return { key: k + x, fig: mFig(a), q: "∢ACB = 90°, CM е медиана. " + (s ? "AB + CM = " + cm(v) : "AB е с " + cm(v) + " по-голяма от CM") + ".", ask: "Намери CM и AB.", fields: [F("CM", x), F("AB", x2)], check: false, why: "CM = x, AB = 2x ⇒ " + (s ? "3x = " + num(v) : "2x − x = " + num(v)) + " ⇒ x = " + num(x) + ". CM = " + cm(x) + ", AB = " + cm(x2) + ".", hints: ["Означи CM = x. Колко е AB?"],
      steps: [S("Как изразяваме отсечките?", "CM = x,  AB = 2x", TH), S("Какво уравнение получаваме?", (s ? "3x = " : "2x − x = ") + num(v) + " ⇒ x = " + num(x), "По условие."), S("Колко са отсечките?", "CM = " + cm(x) + ",  AB = " + cm(x2), "")] };
  }
  // 2. Периметрите на △AMC и △BMC (зад. 1, 3, 4) — [AC, BC, AB]
  var TR = [[6, 8, 10], [5, 12, 13], [8, 15, 17], [9, 12, 15], [12, 16, 20], [7, 24, 25], [15, 20, 25], [10, 24, 26], [3, 4, 5], [20, 21, 29]];
  function genPer(lv) {
    var t = pick(TR), sw = Math.random() < 0.5, b = sw ? t[1] : t[0], a = sw ? t[0] : t[1], c = t[2], al = Math.atan2(a, b) * 180 / Math.PI, p1 = c + b, p2 = c + a, f = mFig(al), s0 = S("Колко е CM?", "CM = AM = MB = " + c + " : 2 = " + num(c / 2) + " cm", TH);
    if (lv === 1) return { key: "p" + t + sw, fig: f, q: "∢ACB = 90°, M е средата на AB. AB = " + c + " cm, AC = " + b + " cm, BC = " + a + " cm.", ask: "Намери P(AMC) и P(BMC).", fields: [{ label: "P(AMC) =", val: p1, after: "cm" }, { label: "P(BMC) =", val: p2, after: "cm" }], check: false, why: "AM = CM = BM = " + num(c / 2) + " cm. P(AMC) = " + num(c / 2) + " + " + num(c / 2) + " + " + b + " = " + p1 + " cm. P(BMC) = " + num(c / 2) + " + " + num(c / 2) + " + " + a + " = " + p2 + " cm.", hints: ["Колко е CM?", "AM + CM = AB."],
      steps: [s0, S("Колко е P(AMC)?", num(c / 2) + " + " + num(c / 2) + " + " + b + " = " + p1 + " cm", "AM + CM + AC."), S("Колко е P(BMC)?", num(c / 2) + " + " + num(c / 2) + " + " + a + " = " + p2 + " cm", "BM + CM + BC.")] };
    if (Math.random() < 0.4) return { key: "g" + t + sw, fig: f, q: "∢ACB = 90°, M е средата на AB. Катетите са AC = " + b + " cm и BC = " + a + " cm.", ask: "Намери AB, P(AMC) и P(BMC).", fields: [F("AB", c), { label: "P(AMC) =", val: p1, after: "cm" }, { label: "P(BMC) =", val: p2, after: "cm" }], check: false, why: "AB² = " + b + "² + " + a + "² = " + c * c + " ⇒ AB = " + c + " cm. AM + CM = AB = " + c + " cm. P(AMC) = " + c + " + " + b + " = " + p1 + " cm, P(BMC) = " + c + " + " + a + " = " + p2 + " cm.", hints: ["Намери хипотенузата: AB² = AC² + BC².", "AM + CM = AB."],
      steps: [S("Колко е хипотенузата?", "AB² = " + b + "² + " + a + "² = " + c * c + " ⇒ AB = " + c + " cm", "Питагорова теорема."), s0, S("Колко е P(AMC)?", "AM + CM + AC = " + c + " + " + b + " = " + p1 + " cm", "AM + CM са две половини от AB."), S("Колко е P(BMC)?", "BM + CM + BC = " + c + " + " + a + " = " + p2 + " cm", "")] };
    var per = Math.random() < 0.5;
    return { key: "r" + t + sw + per, fig: f, q: "∢ACB = 90°, M е средата на AB, AB = " + c + " cm. P(AMC) = " + p1 + " cm, P(BMC) = " + p2 + " cm.", ask: per ? "Колко е периметърът на △ABC?" : "Намери катетите AC и BC.", fields: per ? [{ label: "P =", val: a + b + c, after: "cm" }] : [F("AC", b), F("BC", a)], check: false, why: "AM + CM = AB = " + c + " cm. AC = " + p1 + " − " + c + " = " + b + " cm, BC = " + p2 + " − " + c + " = " + a + " cm." + (per ? " P(ABC) = " + c + " + " + b + " + " + a + " = " + (a + b + c) + " cm." : ""), hints: ["Колко е AM + CM?", "AC = P(AMC) − (AM + CM)."],
      steps: [s0, S("Колко е AM + CM?", "AM + CM = " + c + " cm", "Две половини от AB."), S("Колко са катетите?", "AC = " + p1 + " − " + c + " = " + b + " cm,\nBC = " + p2 + " − " + c + " = " + a + " cm", "")].concat(per ? [S("Колко е P(ABC)?", c + " + " + b + " + " + a + " = " + (a + b + c) + " cm", "")] : []) };
  }
  // 3. Ъгли при медианата (задача 1)
  function genAng(lv) {
    var a = ri(22, 42);
    if (lv === 1) return { key: "a" + a, fig: mFig(a, { ang: [["BAC", ORG, a + "°"]] }), q: "∢ACB = 90°, CM е медиана, ∢BAC = " + a + "°.", ask: "Намери ∢ACM и ∢BMC.", fields: [F("∢ACM", a, "°"), F("∢BMC", 2 * a, "°")], check: false, why: "CM = AM ⇒ ∢ACM = ∢BAC = " + a + "°. ∢BMC е външен за △AMC: " + a + "° + " + a + "° = " + 2 * a + "°.", hints: ["CM = AM. Какъв е △AMC?", "∢BMC е външен ъгъл за △AMC."],
      steps: [S("Какъв е △AMC?", "равнобедрен: AM = CM", "CM = AB : 2 = AM."), S("Колко е ∢ACM?", "∢ACM = ∢BAC = " + a + "°", "Ъгли при основата AC."), S("Колко е ∢BMC?", a + "° + " + a + "° = " + 2 * a + "°", "Външен ъгъл за △AMC.")] };
    if (Math.random() < 0.5) return { key: "h" + a, fig: mFig(a, { H: 1, noT: 1, ang: [["BAC", ORG, a + "°"]] }), q: "∢ACB = 90°, CM е медиана, CH е височина, ∢BAC = " + a + "°.", ask: "Намери ∢ACM, ∢BCH и ∢MCH.", fields: [F("∢ACM", a, "°"), F("∢BCH", a, "°"), F("∢MCH", 90 - 2 * a, "°")], check: false, why: "AM = CM ⇒ ∢ACM = " + a + "°. ∢ABC = " + (90 - a) + "° ⇒ ∢BCH = 90° − " + (90 - a) + "° = " + a + "°. ∢MCH = 90° − " + a + "° − " + a + "° = " + (90 - 2 * a) + "°.", hints: ["△AMC е равнобедрен.", "△BCH е правоъгълен.", "Трите ъгъла при C дават 90°."],
      steps: [S("Колко е ∢ACM?", "∢ACM = ∢BAC = " + a + "°", "AM = CM."), S("Колко е ∢BCH?", "90° − " + (90 - a) + "° = " + a + "°", "∢ABC = 90° − " + a + "° = " + (90 - a) + "°, △BCH е правоъгълен."), S("Колко е ∢MCH?", "90° − " + a + "° − " + a + "° = " + (90 - 2 * a) + "°", "∢ACM + ∢MCH + ∢HCB = 90°.")] };
    return { key: "b" + a, fig: mFig(a, { ang: [["BMC", BLU, 2 * a + "°"]] }), q: "∢ACB = 90°, CM е медиана, ∢BMC = " + 2 * a + "°.", ask: "Намери острите ъгли на △ABC.", fields: [F("∢BAC", a, "°"), F("∢ABC", 90 - a, "°")], check: false, why: "MB = MC ⇒ ∢ABC = (180° − " + 2 * a + "°) : 2 = " + (90 - a) + "°. ∢BAC = 90° − " + (90 - a) + "° = " + a + "°.", hints: ["Какъв е △BMC?"],
      steps: [S("Какъв е △BMC?", "равнобедрен: MB = MC", TH), S("Колко е ∢ABC?", "(180° − " + 2 * a + "°) : 2 = " + (90 - a) + "°", "Ъгли при основата BC."), S("Колко е ∢BAC?", "90° − " + (90 - a) + "° = " + a + "°", "")] };
  }
  // 4. Прав ли е ъгълът? (теорема 2, зад. 5 и 6)
  function genRev(lv) {
    var b = ri(20, 70), x = ri(3, 12);
    if (lv === 2 && Math.random() < 0.45) {
      var y = ri(3, 14), l = pick(["AC", "BC"]), A = l === "AC" ? 60 : 30;
      return { key: "e" + y + l, fig: mFig(A), q: "∢ACB = 90°, медианата CM е равна на катета " + l + ". " + l + " = " + y + " cm.", ask: "Намери ∢A, ∢B и AB.", fields: [F("∢A", A, "°"), F("∢B", 90 - A, "°"), F("AB", 2 * y)], check: false, why: "CM = AB : 2 = " + (l === "AC" ? "AM" : "BM") + ", а CM = " + l + " ⇒ △" + (l === "AC" ? "AMC" : "BMC") + " е равностранен ⇒ ∢" + l[0] + " = 60°, другият е 30°. AB = 2 · " + y + " = " + 2 * y + " cm.", hints: ["CM = AM = BM = AB : 2.", "Какъв е △" + (l === "AC" ? "AMC" : "BMC") + "?"],
        steps: [S("Кои отсечки са равни?", "CM = AM = BM = " + l, "Медиана към хипотенузата и условието."), S("Какъв е △" + (l === "AC" ? "AMC" : "BMC") + "?", "равностранен ⇒ ∢" + l[0] + " = 60°", "Трите му страни са равни."), S("Колко е другият остър ъгъл?", "90° − 60° = 30°", ""), S("Колко е AB?", "2 · " + y + " = " + 2 * y + " cm", "AB = 2 · CM.")] };
    }
    if (Math.abs(b - 45) < 3) return genRev(lv); var nums = lv === 1 || Math.random() < 0.5;
    return { key: "r" + b + (nums ? x : "t"), fig: mFig(90 - b, { noR: 1, ang: [["ABC", BLU, b + "°"]] }), q: "M е средата на AB, " + (nums ? "AB = " + 2 * x + " cm, CM = " + x + " cm" : "AB = 2 · CM") + ", ∢ABC = " + b + "°.", ask: "Намери ∢ACB и ∢BAC.", fields: [F("∢ACB", 90, "°"), F("∢BAC", 90 - b, "°")], check: false, why: "Медианата CM е половината от AB ⇒ ъгълът срещу AB е прав: ∢ACB = 90°. ∢BAC = 90° − " + b + "° = " + (90 - b) + "°.", hints: ["Сравни CM с AB.", "Медиана = половината страна ⇒ срещу страната има прав ъгъл."],
      steps: [S("Как са CM и AB?", "CM = AB : 2", ""), S("Какво следва?", "∢ACB = 90°", "Ако медианата е половината от страната, ъгълът срещу страната е прав."), S("Колко е ∢BAC?", "90° − " + b + "° = " + (90 - b) + "°", "")] };
  }
  // 5. Ъгъл 15° (задача 2, зад. 7)
  function genF(lv) {
    var h = ri(1, 9) + (lv === 2 ? 0 : pick([0, 0, 0.5])), c = 4 * h, big = lv === 2 && Math.random() < 0.5, A = big ? 75 : 15, f = mFig(A, { H: 1, noT: 1, ang: [["BAC", ORG]] }), g = "∢ACB = 90°, ∢BAC = " + A + "°, CM е медиана, CH е височина. ";
    var pre = big ? [S("Колко е ∢ABC?", "90° − 75° = 15°", "Острите ъгли имат сбор 90°.")] : [], v = big ? "B" : "A", w = big ? "A" : "B", st = pre.concat([S("Колко е ∢" + w + "MC?", "15° + 15° = 30°", v + "M = CM ⇒ △" + v + "MC е равнобедрен, а ъгълът е външен за него."), S("Какво следва за CH?", "CH = CM : 2", "CH е срещу 30° в правоъгълния △MHC."), S("А спрямо AB?", "CM = AB : 2 ⇒ CH = AB : 4", TH)]);
    var why = "∢" + w + "MC = 30° ⇒ CH = CM : 2, а CM = AB : 2. Значи CH = AB : 4. ", hs = [(big ? "∢ABC = 15°. " : "") + "Колко е ∢" + w + "MC?", "CH е срещу 30° в △MHC."];
    if (lv === 1) return Math.random() < 0.6 ? { key: "a" + h, fig: f, q: g + "AB = " + cm(c) + ".", ask: "Намери CM и CH.", fields: [F("CM", 2 * h), F("CH", h)], check: false, why: why + "CM = " + cm(2 * h) + ", CH = " + cm(h) + ".", hints: hs, steps: st.concat([S("Колко са отсечките?", "CM = " + cm(2 * h) + ",  CH = " + cm(h), "")]) }
      : { key: "b" + h, fig: f, q: g + "CH = " + cm(h) + ".", ask: "Колко е AB?", fields: [F("AB", c)], check: false, why: why + "AB = 4 · " + num(h) + " = " + cm(c) + ".", hints: hs, steps: st.concat([S("Колко е AB?", "4 · " + num(h) + " = " + cm(c), "")]) };
    return { key: "s" + h + big, fig: f, q: g + "AB = " + c + " cm.", ask: "Намери CH и лицето на △ABC.", fields: [F("CH", h), F("S", c * h / 2, "cm²")], check: false, why: why + "CH = " + h + " cm. S = AB · CH : 2 = " + c + " · " + h + " : 2 = " + c * h / 2 + " cm².", hints: hs.concat(["S = AB · CH : 2."]), steps: st.concat([S("Колко е CH?", c + " : 4 = " + h + " cm", ""), S("Колко е лицето?", c + " · " + h + " : 2 = " + c * h / 2 + " cm²", "Страна по височината към нея, делено на 2.")]) };
  }
  var MG = { genMed: genMed, genPer: genPer, genAng: genAng, genRev: genRev, genF: genF, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 94", title: "Медиана към хипотенузата в правоъгълен триъгълник", color: "#2F6FDB",
    introRule: "В правоъгълен триъгълник <b>медианата към хипотенузата е половината от хипотенузата</b>: CM = AM = BM. Тя дели триъгълника на два <b>равнобедрени</b>. И обратно: ако медианата към една страна е половината от нея, ъгълът <b>срещу тази страна е 90°</b>.",
    levels: [["основно", "една стъпка, цели числа"], ["като в учебника", "уравнение, височина, лице"]],
    cards: [{ title: "Медиана и хипотенуза", n: 3, kind: "inputs", gen: "genMed", rule: "CM = AB : 2, когато ∢ACB = 90°." },
      { title: "Два периметъра", n: 3, kind: "inputs", gen: "genPer", rule: "AM + CM = AB. Остава само катетът." },
      { title: "Ъгли при медианата", n: 3, kind: "inputs", gen: "genAng", rule: "△AMC и △BMC са равнобедрени." },
      { title: "Прав ъгъл", n: 3, kind: "inputs", gen: "genRev", rule: "Медиана = половината страна ⇒ срещу страната има прав ъгъл." },
      { title: "Ъгъл 15°", n: 3, kind: "inputs", gen: "genF", rule: "При ъгъл 15° медианата прави с хипотенузата ъгъл 30°." }],
    printLead: "Намери търсеното.", print: sheet([genMed, genPer, genAng, genRev, genF], 10) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
