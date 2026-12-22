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
  // Урок 99 „Височина, ъглополовяща и медиана в равнобедрен триъгълник“ (стр. 41–42)
  function iso(b, o) { var P = byAng(b, b); P.M = [0.5, 0]; o = o || {}; o.poly = ["ABC"]; o.seg = [["CM", RED]]; o.tick = [["AC", 1], ["BC", 1]].concat(o.tick || []); o.at = { M: [0, 18] }; o.h = 220; return geo(P, o); }
  var ONE = "В равнобедрен триъгълник медианата, височината и ъглополовящата към основата съвпадат.";
  // 1. Едно дава другите две (зад. 1, 2, 4, 5)
  function genOne(lv) {
    var c = 2 * ri(20, 62), ab = ri(4, 16), b = 90 - c / 2, h = ab / 2, k = pick(lv === 1 ? ["bis", "med", "hgt"] : ["bisM", "medC", "ang"]);
    if (k === "bis") return { key: "b" + c, fig: iso(b, { ang: [["ACM", ORG], ["MCB", ORG, null, 30]] }), q: "AC = BC, M е на AB. ∢ACB = " + c + "°, ∢BCM = " + c / 2 + "°.", ask: "Колко е ∢BMC?", fields: [F("∢BMC", 90, "°")], check: false, why: "∢BCM е половината от ∢ACB ⇒ CM е ъглополовяща, а значи и височина: ∢BMC = 90°.", hints: ["Сравни ∢BCM с ∢ACB."], steps: [S("Какво е CM?", "ъглополовяща: " + c / 2 + "° = " + c + "° : 2", ""), S("Какво още е CM?", "височина", ONE), S("Колко е ∢BMC?", "90°", "")] };
    if (k === "med") return { key: "m" + ab, fig: iso(ri(50, 68), { tick: [["AM", 2], ["MB", 2]] }), q: "AC = BC, основата AB = " + ab + " cm, M е на AB и AM = " + cm(h) + ".", ask: "Колко е ∢BMC?", fields: [F("∢BMC", 90, "°")], check: false, why: "AM = AB : 2 ⇒ CM е медиана към основата, а значи и височина: ∢BMC = 90°.", hints: ["Каква част от AB е AM?"], steps: [S("Какво е CM?", "медиана: AM = AB : 2", num(h) + " е половината от " + ab + "."), S("Какво още е CM?", "височина", ONE), S("Колко е ∢BMC?", "90°", "")] };
    if (k === "hgt") return { key: "h" + ab + c, fig: iso(b, { right: ["CMB"] }), q: "AC = BC, CM ⊥ AB. AB = " + ab + " cm, ∢ACB = " + c + "°.", ask: "Намери AM и ∢ACM.", fields: [F("AM", h), F("∢ACM", c / 2, "°")], check: false, why: "Височината към основата е и медиана: AM = " + ab + " : 2 = " + cm(h) + ". Тя е и ъглополовяща: ∢ACM = " + c + "° : 2 = " + c / 2 + "°.", hints: ["CM е височина към основата. Какво още е?"], steps: [S("Какво още е CM?", "медиана и ъглополовяща", ONE), S("Колко е AM?", ab + " : 2 = " + cm(h), "Медиана."), S("Колко е ∢ACM?", c + "° : 2 = " + c / 2 + "°", "Ъглополовяща.")] };
    if (k === "bisM") return { key: "B" + c + ab, fig: iso(b, { ang: [["ACM", ORG]] }), q: "AC = BC, M е на AB. ∢BCA = " + c + "°, ∢BCM = " + c / 2 + "°, AB = " + ab + " cm.", ask: "Намери AM и ∢CAM.", fields: [F("AM", h), F("∢CAM", b, "°")], check: false, why: "CM е ъглополовяща ⇒ и медиана: AM = " + cm(h) + ". И височина ⇒ ∢CAM = 90° − " + c / 2 + "° = " + b + "°.", hints: ["Каква част от ∢BCA е ∢BCM?", "CM е и височина."], steps: [S("Какво е CM?", "ъглополовяща", c / 2 + "° е половината от " + c + "°."), S("Колко е AM?", ab + " : 2 = " + cm(h), "CM е и медиана."), S("Колко е ∢CAM?", "90° − " + c / 2 + "° = " + b + "°", "CM е и височина ⇒ △AMC е правоъгълен.")] };
    if (k === "medC") { c += 1; return { key: "M" + c + ab, fig: iso(90 - c / 2, { tick: [["AM", 2], ["MB", 2]] }), q: "AC = BC, основата AB = " + ab + " cm, M е на AB и AM = " + cm(h) + ". ∢ACB = " + c + "°.", ask: "Колко е ∢BCM?", fields: DM(c / 2, "∢BCM ="), check: false, why: "AM = AB : 2 ⇒ CM е медиана, а значи и ъглополовяща: ∢BCM = " + c + "° : 2 = " + dm(c / 2) + ".", hints: ["Каква част от AB е AM?", "Половин градус = 30′."], steps: [S("Какво е CM?", "медиана", num(h) + " е половината от " + ab + "."), S("Какво още е CM?", "ъглополовяща", ONE), S("Колко е ∢BCM?", c + "° : 2 = " + dm(c / 2), "")] }; }
    return { key: "A" + b, fig: iso(b, { tick: [["AM", 2], ["MB", 2]], ang: [["BAC", BLU, b + "°"]] }), q: "AC = BC, CM е медиана, ∢BAC = " + b + "°.", ask: "Намери ∢ACM и ∢ACB.", fields: [F("∢ACM", c / 2, "°"), F("∢ACB", c, "°")], check: false, why: "CM е и височина ⇒ ∢ACM = 90° − " + b + "° = " + c / 2 + "°. CM е и ъглополовяща ⇒ ∢ACB = 2 · " + c / 2 + "° = " + c + "°.", hints: ["CM е медиана към основата. Какво още е?"], steps: [S("Какво още е CM?", "височина и ъглополовяща", ONE), S("Колко е ∢ACM?", "90° − " + b + "° = " + c / 2 + "°", "△AMC е правоъгълен."), S("Колко е ∢ACB?", "2 · " + c / 2 + "° = " + c + "°", "")] };
  }
  // 2. Лице (зад. 3 и 6)
  function genArea(lv) {
    var ab = ri(4, 14), m = ri(3, 13), nm = pick(["медианата", "ъглополовящата"]), s = ab * m / 2, b = Math.atan2(m, ab / 2) * 180 / Math.PI, f = iso(b), st = [S("Какво още е CM?", "височина към AB", ONE)]; if (m < ab / 4) return genArea(lv);
    if (lv === 1) return { key: "s" + ab + m + nm[0], fig: f, q: "AC = BC, основата AB = " + ab + " cm, " + nm + " CM = " + m + " cm.", ask: "Колко е лицето на △ABC?", fields: [F("S", s, "cm²")], check: false, why: "CM е и височина. S = " + ab + " · " + m + " : 2 = " + num(s) + " cm².", hints: ["Каква е CM спрямо AB?", "S = основа · височина : 2."], steps: st.concat([S("Колко е лицето?", ab + " · " + m + " : 2 = " + num(s) + " cm²", "Страна по височината към нея, делено на 2.")]) };
    if (Math.random() < 0.5) return { key: "r" + ab + m, fig: f, q: "AC = BC, основата AB = " + ab + " cm, лицето на △ABC е " + num(s) + " cm².", ask: "Колко е " + nm + " CM?", fields: [F("CM", m)], check: false, why: "CM е и височина ⇒ " + ab + " · CM : 2 = " + num(s) + " ⇒ CM = 2 · " + num(s) + " : " + ab + " = " + m + " cm.", hints: ["CM е и височина.", "CM = 2S : AB."], steps: st.concat([S("Какво уравнение получаваме?", ab + " · CM : 2 = " + num(s), "Формулата за лице."), S("Колко е CM?", num(2 * s) + " : " + ab + " = " + m + " cm", "")]) };
    return { key: "h" + ab + m, fig: f, q: "AC = BC, " + nm + " CM = " + m + " cm, MB = " + cm(ab / 2) + ".", ask: "Намери AB и лицето на △ABC.", fields: [F("AB", ab), F("S", s, "cm²")], check: false, why: "CM е и медиана: AB = 2 · " + num(ab / 2) + " = " + ab + " cm. CM е и височина: S = " + ab + " · " + m + " : 2 = " + num(s) + " cm².", hints: ["CM е медиана, височина и ъглополовяща."], steps: [S("Какво е CM?", "медиана и височина", ONE), S("Колко е AB?", "2 · " + num(ab / 2) + " = " + ab + " cm", "M е средата."), S("Колко е лицето?", ab + " · " + m + " : 2 = " + num(s) + " cm²", "")] };
  }
  // 3. Равнобедрен ли е? (теорема 2)
  function genIs(lv) {
    var v = pick(["A", "B", "C"]), o = ["A", "B", "C"].filter(function (x) { return x !== v; }), X = pick(["M", "H", "L"]), seg = v + X, k = pick([0, 1, 2, 3, 3]), a = ri(18, 40), m = ri(3, 9), sg = function (p, q) { return [p, q].sort().join(""); }, base = sg(o[0], o[1]);
    var med = lv === 1 ? "медиана" : o[0] + X + " = " + X + o[1] + " = " + m + " cm", hgt = lv === 1 ? "височина" : "∢" + v + X + o[0] + " = 90°", bis = lv === 1 ? "ъглополовяща" : "∢" + o[0] + v + X + " = ∢" + X + v + o[1] + " = " + a + "°";
    var two = [[med, hgt], [med, bis], [bis, hgt]][k] || [pick([med, hgt, bis])], nm = [["медиана", "височина"], ["медиана", "ъглополовяща"], ["ъглополовяща", "височина"]][k], eq = [sg(v, o[0]), sg(v, o[1])].sort().join(" = "), ans = k === 3 ? "не следва нищо" : eq;
    var all = ["AB = BC", "AC = BC", "AB = AC"].map(function (z) { return z.split(" = ").sort().join(" = "); }), q = "В △ABC точка " + X + " лежи на " + base + ". " + (lv === 1 ? seg + " е " + two.join(" и ") + "." : two.join(", ") + ".");
    var one = two[0] === med ? "медиана" : two[0] === hgt ? "височина" : "ъглополовяща", why = k === 3 ? seg + " е само " + one + ". Всеки триъгълник има такава — от едно свойство не следва, че е равнобедрен." : seg + " е " + nm[0] + " и " + nm[1] + " през " + v + " ⇒ △ABC е равнобедрен с връх " + v + ": " + eq + ".";
    var t = Q("i" + v + X + k + two.join(), q, ans, [], why, { ask: "Кои страни са равни?", wrong: "Нужни са ДВЕ от трите: медиана, височина, ъглополовяща. Равните страни излизат от същия връх.", steps: [S("Какво е " + seg + "?", k === 3 ? "само " + one : nm[0] + " и " + nm[1], ""), S("Стига ли това?", k === 3 ? "не — трябват две съвпадащи" : "да — две от трите съвпадат", "Признак за равнобедрен триъгълник."), S("Какъв е изводът?", ans, k === 3 ? "" : "Бедрата излизат от върха " + v + ".")] }); t.opts = all.concat(["не следва нищо"]); return t;
  }
  // 4. Перпендикуляр към ъглополовяща (зад. 7 и 8)
  function genPerp(lv) {
    var p = ri(48, 64), a = 180 - 2 * p, g = 180 - 2 * a; if (a < 64 || a > 78) return genPerp(lv);   // ∢APC = p, ∢BAC = a, ∢ACB = g
    var P = byAng(a, a), ac = Math.hypot(P.C[0], P.C[1]); if (ac < 1.02) return genPerp(lv); P.P = [ac, 0]; P.K = mid(P.C, P.P);
    if (lv === 1) {
      var x = ri(4, 15), W = { A: P.A, C: P.C, P: P.P, K: P.K }; return { key: "p" + p + x, fig: geo(W, { poly: ["APC"], seg: [["AK", RED]], right: ["AKP"], ang: [["CAK", ORG], ["KAP", ORG, null, 30], ["APC", BLU, p + "°"]], h: 220 }), q: "AK разполовява ∢CAP и AK ⊥ CP. AC = " + x + " cm, ∢APC = " + p + "°.", ask: "Намери AP, ∢ACP и ∢CAP.", fields: [F("AP", x), F("∢ACP", p, "°"), F("∢CAP", a, "°")], check: false, why: "AK е ъглополовяща и височина в △ACP ⇒ AP = AC = " + x + " cm. ∢ACP = ∢APC = " + p + "°. ∢CAP = 180° − 2 · " + p + "° = " + a + "°.", hints: ["AK е ъглополовяща и височина. Какъв е △ACP?"],
        steps: [S("Какъв е △ACP?", "равнобедрен: AP = AC = " + x + " cm", "AK е и ъглополовяща, и височина."), S("Колко е ∢ACP?", "∢ACP = ∢APC = " + p + "°", "Ъгли при основата CP."), S("Колко е ∢CAP?", "180° − 2 · " + p + "° = " + a + "°", "Сбор на ъглите.")] };
    }
    var y = ac / (ac + 1); P.L = [1 + (P.C[0] - 1) / (ac + 1), P.C[1] / (ac + 1)]; var rev = Math.random() < 0.4; delete P.K; P.K = mid(P.C, P.P);
    var f = geo(P, { poly: ["ABC"], seg: [["AK", BLU], ["CP", RED], ["BP", null, true]], right: ["AKP"], tick: [["AC", 1], ["BC", 1]], ang: rev ? [["ACB", ORG]] : [["APC", BLU, p + "°"]], at: { L: [9, 15], B: [-4, 18] }, h: 250 });
    if (rev) return { key: "g" + g, fig: f, q: "AC = BC, AL е ъглополовяща на ∢BAC, CP ⊥ AL и P е на правата AB. ∢ACB = " + g + "°.", ask: "Намери ∢BAC и ∢APC.", fields: [F("∢BAC", a, "°"), F("∢APC", p, "°")], check: false, why: "∢BAC = (180° − " + g + "°) : 2 = " + a + "°. В △APC ъглополовящата е и височина ⇒ AP = AC ⇒ ∢APC = (180° − " + a + "°) : 2 = " + p + "°.", hints: ["Започни от △ABC.", "Какъв е △APC?"], steps: [S("Колко е ∢BAC?", "(180° − " + g + "°) : 2 = " + a + "°", "AC = BC."), S("Какъв е △APC?", "равнобедрен: AP = AC", "AL е ъглополовяща и е перпендикулярна на CP."), S("Колко е ∢APC?", "(180° − " + a + "°) : 2 = " + p + "°", "Ъгли при основата CP.")] };
    return { key: "q" + p, fig: f, q: "AC = BC, AL е ъглополовяща на ∢BAC, CP ⊥ AL и P е на правата AB. ∢APC = " + p + "°.", ask: "Намери ∢BAC и ∢ACB.", fields: [F("∢BAC", a, "°"), F("∢ACB", g, "°")], check: false, why: "В △APC ъглополовящата е и височина ⇒ AP = AC ⇒ ∢ACP = " + p + "°, ∢BAC = 180° − 2 · " + p + "° = " + a + "°. AC = BC ⇒ ∢ACB = 180° − 2 · " + a + "° = " + g + "°.", hints: ["Какъв е △APC? AL е ъглополовяща и височина в него.", "После виж △ABC: AC = BC."], steps: [S("Какъв е △APC?", "равнобедрен: AP = AC", "AL е ъглополовяща и е перпендикулярна на CP."), S("Колко е ∢BAC?", "180° − 2 · " + p + "° = " + a + "°", "∢ACP = ∢APC."), S("Колко е ∢ACB?", "180° − 2 · " + a + "° = " + g + "°", "∢ABC = ∢BAC, защото AC = BC.")] };
  }
  // 5. Хвани грешката
  function pf(o) { return function () { var P = byAng(58, 58); P.M = [0.5, 0]; o.poly = ["ABC"]; o.seg = [["CM", RED]]; o.at = { M: [0, 18] }; o.h = 200; return geo(P, o); }; }
  var genProof = proof([
    { k: "h", prob: "AC = BC и CM ⊥ AB. Докажи, че CM е медиана и ъглополовяща.", fig: pf({ right: ["CMB"], tick: [["AC", 1], ["BC", 1]] }),
      L: [["AC = BC, ∢AMC = ∢BMC = 90°", "Какво е дадено?", ""], ["CM = CM (общ катет)", "Коя страна е обща?", "CM е страна на правите ъгли."], ["⇒ △AMC ≅ △BMC (катет и хипотенуза)", "Какво следва?", "AC и BC са хипотенузите."], ["⇒ AM = BM — CM е медиана", "Кои страни са съответни?", "A ↔ B, M ↔ M."], ["⇒ ∢ACM = ∢BCM — CM е ъглополовяща", "Кои ъгли са съответни?", "Ъглите при C."]],
      E: [[1, "CM = CM (обща хипотенуза)", "CM е страна на правите ъгли при M — катет е."], [3, "⇒ AM = CM — CM е медиана", "Медианата дели основата на равни части: AM = BM."], [4, "⇒ ∢ACM = ∢CAM — CM е ъглополовяща", "Ъглополовящата дели ъгъла при C: ∢ACM = ∢BCM."]] },
    { k: "a", prob: "CM е медиана и височина в △ABC. Докажи, че AC = BC.", fig: pf({ right: ["CMB"], tick: [["AM", 1], ["MB", 1]] }),
      L: [["AM = BM", "Какво дава медианата?", ""], ["∢AMC = ∢BMC = 90°", "Какво дава височината?", ""], ["CM = CM (обща)", "Коя страна е обща?", ""], ["⇒ △AMC ≅ △BMC (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AC = BC", "Какъв е изводът?", "Съответни страни."]],
      E: [[1, "∢ACM = ∢BCM = 90°", "Височината прави прав ъгъл с AB — при M."], [3, "⇒ △AMC ≅ △BMC (III признак)", "AC = BC тепърва го доказваме. Имаме две страни и ъгъла между тях."], [4, "⇒ AC = AB", "На AC отговаря BC."]] },
    { k: "v", prob: "CM е ъглополовяща и височина в △ABC. Докажи, че AC = BC.", fig: pf({ right: ["CMB"], ang: [["ACM", ORG], ["MCB", ORG, null, 30]] }),
      L: [["∢ACM = ∢BCM", "Какво дава ъглополовящата?", ""], ["∢AMC = ∢BMC = 90°", "Какво дава височината?", ""], ["CM = CM (обща)", "Коя страна е обща?", ""], ["⇒ △AMC ≅ △BMC (II признак)", "Какво следва?", "Страна и двата ѝ прилежащи ъгъла."], ["⇒ AC = BC", "Какъв е изводът?", ""]],
      E: [[2, "AM = BM (по условие)", "Не е дадено — CM е ъглополовяща и височина, не медиана."], [3, "⇒ △AMC ≅ △BMC (I признак)", "Имаме една страна и два ъгъла — II признак."], [4, "⇒ AB = BC", "На AC отговаря BC."]] },
    { k: "b", lv: 2, prob: "CM е медиана и ъглополовяща. На продължението ѝ вземаме D така, че MD = CM. Докажи, че AC = BC.", fig: function () { var P = byAng(58, 58); P.M = [0.5, 0]; P.D = [0.5, -P.C[1]]; return geo(P, { poly: ["ABC"], seg: [["CM", RED], ["MD", RED, true], ["AD", BLU, true]], tick: [["AM", 1], ["MB", 1], ["CM", 2], ["MD", 2]], at: { M: [16, 14] }, h: 270 }); },
      L: [["AM = BM, CM = MD, ∢ACM = ∢BCM", "Какво знаем?", "Медиана, построение, ъглополовяща."], ["∢AMD = ∢BMC (противоположни)", "Кои ъгли при M са равни?", ""], ["⇒ △ADM ≅ △BCM (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AD = BC, ∢ADM = ∢BCM", "Кои елементи са съответни?", "A ↔ B, D ↔ C."], ["⇒ ∢ADM = ∢ACM ⇒ AC = AD", "Какъв е △ACD?", "И двата ъгъла са равни на ∢BCM — равнобедрен."], ["⇒ AC = BC", "Какъв е изводът?", "И двете са равни на AD."]],
      E: [[1, "∢AMD = ∢BMC (съседни)", "∢AMD и ∢BMC са противоположни ъгли."], [3, "⇒ AD = AB, ∢ADM = ∢BCM", "На AD отговаря BC."], [4, "⇒ ∢ADM = ∢ACM ⇒ AC = CD", "Срещу равните ъгли при D и C лежат AC и AD."]] }
  ]);
  var MG = { genOne: genOne, genArea: genArea, genIs: genIs, genPerp: genPerp, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 99", title: "Височина, ъглополовяща и медиана в равнобедрен триъгълник", color: "#2F6FDB",
    introRule: "В равнобедрен триъгълник <b>медианата, височината и ъглополовящата</b> към основата <b>съвпадат</b> и лежат на симетралата ѝ. Знаеш ли едно, знаеш и другите две. И обратно: ако <b>две от трите</b> през един връх съвпадат, триъгълникът е равнобедрен. Внимавай: важи за основата, не за бедрата.",
    levels: [["основно", "едно свойство, цели числа"], ["като в учебника", "минути, лице, повече стъпки"]],
    cards: [{ title: "Три в едно", n: 3, kind: "inputs", gen: "genOne", rule: "Разбери какво е CM. После е и другите две." },
      { title: "Лице", n: 3, kind: "inputs", gen: "genArea", rule: "Медианата и ъглополовящата към основата са и височина." },
      { title: "Кои страни са равни?", n: 4, kind: "quiz", gen: "genIs", rule: "Трябват две от трите: медиана, височина, ъглополовяща." },
      { title: "Перпендикуляр към ъглополовяща", n: 3, kind: "inputs", gen: "genPerp", rule: "Ъглополовяща + височина ⇒ равнобедрен триъгълник." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Какво е дадено и какво тепърва доказваме?" }],
    printLead: "Намери търсеното.", print: sheet([genOne, genArea, genPerp], 9) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
