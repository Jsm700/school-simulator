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
  // Урок 90 „Перпендикуляр от точка към права“ (стр. 26–27)
  // 1. Разстояние от точка до права
  function genDist(lv) {
    if (lv === 1 || Math.random() < 0.45) {
      var h = ri(3, 7), xs = shuffle([-1, 1])[0], b = ri(2, 4), c = ri(3, 5), P = { A: [0, h] }, L3 = pick([["B", "H", "C"], ["K", "M", "N"], ["P", "Q", "R"]]), f = L3[1]; P[L3[0]] = [-b * 1.1, 0]; P[f] = [0, 0]; P[L3[2]] = [c * 1.1, 0];
      var d1 = Math.round(Math.hypot(b * 1.1, h) * 10) / 10, d2 = Math.round(Math.hypot(c * 1.1, h) * 10) / 10; if (d1 === d2 || d1 === h) return genDist(lv);
      var pp = {}; Object.keys(P).forEach(function (k) { pp[k] = [P[k][0] * xs, P[k][1]]; });
      var at = {}; at[L3[0]] = at[f] = at[L3[2]] = [0, 18];
      return Q("d" + h + b + c + f, "A" + L3[0] + " = " + cm(d1) + ", A" + f + " = " + cm(h) + ", A" + L3[2] + " = " + cm(d2) + ".", cm(h), [cm(d1), cm(d2), cm(d1 + h)], "Разстоянието от точка до права е дължината на перпендикуляра: A" + f + " = " + cm(h) + ".",
        { fig: geo(pp, { seg: [[L3[0] + L3[2]], ["A" + L3[0]], ["A" + f], ["A" + L3[2]]], right: ["A" + f + L3[2]], at: at }), ask: "Колко е разстоянието от A до правата?", wrong: "Търси отсечката, която е перпендикулярна на правата.",
          steps: [S("Какво е разстояние от точка до права?", "дължината на перпендикуляра", "От точката до петата му."), S("Коя отсечка е перпендикулярна на правата?", "A" + f, "Там е означен правият ъгъл."), S("Колко е разстоянието?", "A" + f + " = " + cm(h), "")] });
    }
    var T = [["Точка A не лежи на права a. Колко прави през A са перпендикулярни на a?", "точно една", ["нито една", "две", "безброй много"], "Ако бяха две, щяхме да получим триъгълник с два прави ъгъла."],
      ["Перпендикулярът от A към a пресича a в точка H. Как се нарича H?", "пета на перпендикуляра", ["среда на перпендикуляра", "връх на перпендикуляра", "център на перпендикуляра"], "Петата е пресечната точка на перпендикуляра с правата."],
      ["Точка A е извън права a. Построяваме през A перпендикуляр към a. Как казваме?", "спускаме перпендикуляр", ["издигаме перпендикуляр", "построяваме симетрала", "построяваме медиана"], "Издигаме — от точка върху правата. Спускаме — от точка извън нея."],
      ["Точка O лежи на права a. Построяваме през O перпендикуляр към a. Как казваме?", "издигаме перпендикуляр", ["спускаме перпендикуляр", "построяваме височина", "построяваме ъглополовяща"], "Издигаме — от точка върху правата. Спускаме — от точка извън нея."],
      ["Колко височини може да спуснем от един връх на триъгълник към срещуположната страна?", "точно една", ["две", "три", "безброй много"], "От точка към права има само един перпендикуляр."],
      ["Къде е петата на височината от върха на остър ъгъл в тъпоъгълен триъгълник?", "върху продължението на страната", ["върху самата страна", "в тъпия връх", "в средата на страната"], "Височините от острите върхове падат извън тъпоъгълния триъгълник."],
      ["Какво е разстояние между две успоредни прави?", "разстоянието от точка на едната до другата", ["най-дългата отсечка между тях", "всяка отсечка между тях", "ъгълът между тях"], "Всички точки на едната права са на едно и също разстояние от другата."]];
    var q = pick(T); return Q("k" + q[0], q[0], q[1], q[2], q[3], { steps: [S("Какво казва теоремата?", "през точка минава само една права, перпендикулярна на дадена", ""), S("Какъв е отговорът?", q[1], q[3])] });
  }
  // 2. Успоредни прави (задача 1, зад. 3)
  function parFig(d, lab) { var tot = d[d.length - 1], s = "", k = 120 / tot; d.forEach(function (y, i) { var Y = 30 + y * k; s += G.ln(20, Y, 300, Y, INK, 3) + G.tx(316, Y + 6, lab[i], INK, 18); if (i) { var y0 = 30 + d[i - 1] * k, x = 90 + 90 * i; s += G.ln(x, y0, x, Y, RED, 3) + G.tx(x + 26, (y0 + Y) / 2 + 6, num(Math.round((y - d[i - 1]) * 10) / 10) + " cm", RED, 15); } }); return G.svg(340, 180, s); }
  function genPar(lv) {
    var h = lv === 2 ? pick([0, 0.5]) : 0, x = ri(4, 12) + h, y = ri(2, 9); if (x === y || Math.abs(x - y) < 1) return genPar(lv); var u = x + y, v = Math.abs(x - y), hi = Math.max(x, y), lo = Math.min(x, y);
    if (lv === 1) {
      if (Math.random() < 0.4) { var P = { M: [0, 1], N: [1.8, 1], P: [0, 0], Q: [1.8, 0] }; return { key: "m" + x, fig: geo(P, { seg: [["MN"], ["PQ"], ["MP", RED], ["NQ", RED]], right: ["MPQ", "NQP"], h: 160 }), q: "a ∥ b, M и N лежат на a, P и Q — на b. MP ⊥ b, NQ ⊥ b, MP = " + cm(x) + ".", ask: "Колко е NQ?", fields: [F("NQ", x)], check: false, why: "Точките на едната от две успоредни прави са на равни разстояния от другата: NQ = MP = " + cm(x) + ".", hints: ["Какво знаем за разстоянията между успоредни прави?"], steps: [S("Какво са MP и NQ?", "разстоянията от M и от N до b", "Перпендикулярни са на b."), S("Какво знаем за тях?", "NQ = MP = " + cm(x), "Правите са успоредни.")] }; }
      return { key: "b" + x + y, fig: parFig([0, x, u], ["a", "b", "c"]), q: "a ∥ b ∥ c и b е между a и c. Разстоянието между a и b е " + cm(x) + ", а между b и c — " + cm(y) + ".", ask: "Колко е разстоянието между a и c?", fields: [{ label: "=", val: u, after: "cm" }], check: false, why: "b е между a и c ⇒ разстоянията се събират: " + num(x) + " + " + num(y) + " = " + cm(u) + ".", hints: ["Виж чертежа: коя права е по средата?"], steps: [S("Коя права е между другите две?", "b", "По условие."), S("Какво правим с разстоянията?", num(x) + " + " + num(y) + " = " + cm(u), "Общ перпендикуляр към трите прави.")] };
    }
    if (Math.random() < 0.35) return { key: "r" + x + y, q: "a ∥ b ∥ c. Разстоянието между a и c е " + cm(u) + ", b е между тях и е с " + cm(v) + " по-близо до " + (x < y ? "a" : "c") + ".", ask: "Намери разстоянията от b до a и от b до c.", fields: [{ label: "до a:", val: x, after: "cm" }, { label: "до c:", val: y, after: "cm" }], check: false, why: "Нека по-малкото е x: x + x + " + num(v) + " = " + num(u) + " ⇒ x = " + num(lo) + ". До a: " + cm(x) + ", до c: " + cm(y) + ".", hints: ["Двете разстояния заедно са " + cm(u) + ".", "Означи по-малкото с x."],
      steps: [S("Какво означаваме с x?", "разстоянието до по-близката права", "Другото е x + " + num(v) + "."), S("Какво уравнение получаваме?", "2x + " + num(v) + " = " + num(u) + " ⇒ x = " + num(lo), "Сборът е " + cm(u) + "."), S("Колко са разстоянията?", "до a: " + cm(x) + ",  до c: " + cm(y), "")] };
    return { key: "t" + x + y, q: "a ∥ b ∥ c. Разстоянието между a и b е " + cm(x) + ", а между b и c — " + cm(y) + ".", ask: "Колко може да е разстоянието между a и c? Има два случая.", fields: [{ label: "", val: u, after: "cm" }, { label: "или", val: v, after: "cm" }], anyOrder: true, check: false,
      why: "Ако b е между a и c: " + num(x) + " + " + num(y) + " = " + cm(u) + ". Ако a и c са от една страна на b: " + num(hi) + " − " + num(lo) + " = " + cm(v) + ".", wrong: "Начертай правите. Може ли a и c да са от една и съща страна на b?", hints: ["Случай 1: b е между a и c.", "Случай 2: a и c са от една страна на b."],
      steps: [S("Къде може да е правата b?", "между a и c или извън тях", "Условието не казва."), S("Случай 1: b е между a и c.", num(x) + " + " + num(y) + " = " + cm(u), ""), S("Случай 2: a и c са от една страна на b.", num(hi) + " − " + num(lo) + " = " + cm(v), "")] };
  }
  // 3. Височина към хипотенузата (зад. 4 и 6)
  function genRight(lv) {
    var a = ri(25, 65), h = lv === 2 ? pick([0, 0.5, 0.25]) : 0; a += h; if (Math.abs(a - 45) < 3) return genRight(lv); var P = byAng(a, 90 - a); P.H = [P.C[0], 0]; var fg = function (x) { return geo(P, { poly: ["ABC"], seg: [["CH", RED]], right: ["ACB", "CHB"], ang: x, at: { H: [0, 18] } }); };
    if (lv === 1) return { key: "a" + a, fig: fg([["BAC", ORG, a + "°"]]), q: "∢ACB = 90°, CH ⊥ AB и ∢CAB = " + a + "°.", ask: "Намери ∢ACH и ∢HCB.", fields: [F("∢ACH", 90 - a, "°"), F("∢HCB", a, "°")], check: false, why: "В △AHC: ∢ACH = 90° − " + a + "° = " + (90 - a) + "°. ∢HCB = 90° − " + (90 - a) + "° = " + a + "°. Виж: ∢HCB = ∢CAB.", hints: ["△AHC е правоъгълен при H.", "∢ACH + ∢HCB = 90°."],
      steps: [S("Колко е ∢ACH?", "90° − " + a + "° = " + (90 - a) + "°", "△AHC е правоъгълен."), S("Колко е ∢HCB?", "90° − " + (90 - a) + "° = " + a + "°", "∢ACB = 90°.")] };
    var d = pick([8, 10, 14, 20, 24, 30]), x = (90 + d) / 2, y = 90 - x;
    if (Math.random() < 0.5) { a = x; P = byAng(a, 90 - a); P.H = [P.C[0], 0]; return { key: "d" + d, fig: fg([]), q: "∢ACB = 90°, CH ⊥ AB и ∢HCB е с " + d + "° по-голям от ∢ACH.", ask: "Намери ∢CAB и ∢ABC.", fields: [F("∢CAB", x, "°"), F("∢ABC", y, "°")], check: false, why: "∢ACH + ∢HCB = 90° и разликата е " + d + "° ⇒ ∢ACH = " + y + "°, ∢HCB = " + x + "°. ∢CAB = 90° − " + y + "° = " + x + "°, ∢ABC = " + y + "°.", hints: ["∢ACH = z, ∢HCB = z + " + d + "°.", "△AHC е правоъгълен."],
      steps: [S("Какво уравнение получаваме за ∢ACH = z?", "z + z + " + d + "° = 90° ⇒ z = " + y + "°", "Двата ъгъла заедно са ∢ACB = 90°."), S("Колко е ∢CAB?", "90° − " + y + "° = " + x + "°", "△AHC е правоъгълен."), S("Колко е ∢ABC?", "90° − " + x + "° = " + y + "°", "△ABC е правоъгълен.")] }; }
    return { key: "A" + a, fig: fg([["ABC", BLU, dm(90 - a)]]), q: "∢ACB = 90°, CH ⊥ AB и ∢ABC = " + dm(90 - a) + ".", ask: "Намери ∢ACH и ∢HCB.", fields: DM(90 - a, "∢ACH =").concat(DM(a, "∢HCB =")), check: false, why: "В △CHB: ∢HCB = 90° − " + dm(90 - a) + " = " + dm(a) + ". ∢ACH = 90° − " + dm(a) + " = " + dm(90 - a) + ".", hints: ["△CHB е правоъгълен.", "90° = 89°60′."],
      steps: [S("Колко е ∢HCB?", "90° − " + dm(90 - a) + " = " + dm(a), "△CHB е правоъгълен."), S("Колко е ∢ACH?", "90° − " + dm(a) + " = " + dm(90 - a), "∢ACB = 90°.")] };
  }
  // 4. Две височини (зад. 7 и 8)
  function ft(P, A, B) { var x = B[0] - A[0], y = B[1] - A[1], t = ((P[0] - A[0]) * x + (P[1] - A[1]) * y) / (x * x + y * y); return [A[0] + t * x, A[1] + t * y]; }
  function meet(A, B, C, D) { var a = B[0] - A[0], b = B[1] - A[1], c = D[0] - C[0], d = D[1] - C[1], t = ((C[0] - A[0]) * d - (C[1] - A[1]) * c) / (a * d - b * c); return [A[0] + t * a, A[1] + t * b]; }
  function genHts(lv) {
    if (lv === 2 && Math.random() < 0.6) {
      var a = ri(22, 38), b = ri(42, 60), c = 180 - a - b; if (c < 98) return genHts(lv);
      var T = byAng(a, b); T.N = [T.C[0], 0]; T.M = ft(T.A, T.B, T.C); T.H = meet(T.A, T.M, T.C, T.N);
      return { key: "o" + a + "_" + b, fig: geo(T, { poly: ["ABC"], seg: [["AH", BLU, true], ["CM", null, true], ["NH", BLU, true]], right: ["ANH", "AMB"], ang: [["BAC", ORG, a + "°"], ["AHN", RED]], at: { N: [0, 18], M: [-14, -12], C: [18, 0], H: [0, -14] }, h: 250 }), q: "Правите на височините AM и CN се пресичат в H. ∢BAC = " + a + "°, ∢AHN = " + b + "°.", ask: "Намери ∢ABC и ∢ACB.", fields: [F("∢ABC", b, "°"), F("∢ACB", c, "°")], check: false,
        why: "В △AHN: ∢HAN = 90° − " + b + "° = " + (90 - b) + "°. В △AMB: ∢ABC = 90° − " + (90 - b) + "° = " + b + "°. ∢ACB = 180° − " + a + "° − " + b + "° = " + c + "°.", hints: ["△AHN е правоъгълен при N.", "∢HAN = ∢MAB. Виж △AMB."],
        steps: [S("Колко е ∢HAN?", "90° − " + b + "° = " + (90 - b) + "°", "△AHN е правоъгълен."), S("Колко е ∢ABC?", "90° − " + (90 - b) + "° = " + b + "°", "△AMB е правоъгълен."), S("Колко е ∢ACB?", "180° − (" + a + "° + " + b + "°) = " + c + "°", "Сбор на ъглите.")] };
    }
    var A = ri(50, 75), h = ri(35, 65), B = 180 - A - h; if (B > 82 || B < 48 || A + h < 100) return genHts(lv);
    var P = byAng(A, B); P.M = ft(P.A, P.B, P.C); P.N = ft(P.B, P.A, P.C); P.H = meet(P.A, P.M, P.B, P.N);
    return { key: "a" + A + "_" + h, fig: geo(P, { poly: ["ABC"], seg: [["AM", BLU], ["BN", BLU]], right: ["AMB", "BNA"], ang: [["AHN", RED, h + "°"]], at: { H: [0, -20] }, h: 250 }), q: "Височините AM и BN се пресичат в H. ∢BAC = " + A + "°, ∢AHN = " + h + "°.", ask: lv === 1 ? "Намери ∢ACB и ∢ABC." : "Намери ∢ABC и ∢ABN.", fields: lv === 1 ? [F("∢ACB", h, "°"), F("∢ABC", B, "°")] : [F("∢ABC", B, "°"), F("∢ABN", 90 - A, "°")], check: false,
      why: "В △AHN: ∢HAN = 90° − " + h + "° = " + (90 - h) + "°. В △AMC: ∢ACB = 90° − " + (90 - h) + "° = " + h + "°. ∢ABC = 180° − " + A + "° − " + h + "° = " + B + "°." + (lv === 2 ? " В △ABN: ∢ABN = 90° − " + A + "° = " + (90 - A) + "°." : ""), hints: ["△AHN е правоъгълен при N.", "∢HAN = ∢MAC. Виж △AMC."],
      steps: [S("Колко е ∢HAN?", "90° − " + h + "° = " + (90 - h) + "°", "△AHN е правоъгълен."), S("Колко е ∢ACB?", "90° − " + (90 - h) + "° = " + h + "°", "△AMC е правоъгълен."), S("Колко е ∢ABC?", "180° − (" + A + "° + " + h + "°) = " + B + "°", "Сбор на ъглите в △ABC.")].concat(lv === 2 ? [S("Колко е ∢ABN?", "90° − " + A + "° = " + (90 - A) + "°", "△ABN е правоъгълен при N.")] : []) };
  }
  // 5. Хвани грешката
  var genProof = proof([
    { k: "p", prob: "a ∥ b, M и N са на a, MP ⊥ b, NQ ⊥ b. Докажи, че MP = NQ.", fig: function () { return geo({ M: [0, 1], N: [1.8, 1], P: [0, 0], Q: [1.8, 0] }, { seg: [["MN"], ["PQ"], ["MP", RED], ["NQ", RED], ["MQ", BLU]], right: ["MPQ", "QNM"], h: 170 }); },
      L: [["a ∥ b, MP ⊥ b, NQ ⊥ b", "Какво е дадено?", ""], ["∢MPQ = ∢MNQ = 90°", "Кои ъгли са прави?", "NQ ⊥ b и a ∥ b ⇒ NQ ⊥ a."], ["∢NMQ = ∢PQM (кръстни)", "Какво дава успоредността?", "Пресечната е MQ."], ["MQ = MQ (обща)", "Коя страна е обща?", ""], ["⇒ △MNQ ≅ △QPM (II признак)", "Какво следва?", "Страна и два ъгъла."], ["⇒ NQ = MP", "Кои страни са съответни?", "N ↔ P, Q ↔ M."]],
      E: [[2, "∢NMQ = ∢PMQ (кръстни)", "Кръстен на ъгъла при M е ъгълът при Q: ∢PQM."], [4, "⇒ △MNQ ≅ △QPM (I признак)", "Имаме една страна и два ъгъла — това е II признак."], [5, "⇒ NQ = PQ", "N ↔ P и Q ↔ M, значи на NQ отговаря PM."]] },
    { k: "s", prob: "В △ABC ∢A + ∢B = ∢C. Докажи, че триъгълникът е правоъгълен.", fig: function () { return geo(byAng(35, 55), { poly: ["ABC"], ang: [["BAC", ORG], ["ABC", BLU]] }); },
      L: [["∢A + ∢B = ∢C", "Какво е дадено?", ""], ["∢A + ∢B + ∢C = 180°", "Какво знаем за всеки триъгълник?", "Сбор на ъглите."], ["⇒ ∢C + ∢C = 180°", "Какво да заместим?", "∢A + ∢B с ∢C."], ["⇒ ∢C = 90°", "Реши.", "2 · ∢C = 180°."], ["⇒ △ABC е правоъгълен", "Какъв е изводът?", ""]],
      E: [[1, "∢A + ∢B + ∢C = 360°", "Сборът на ъглите в триъгълник е 180°."], [2, "⇒ ∢A + ∢A = 180°", "Заместваме ∢A + ∢B с ∢C, значи ∢C + ∢C."], [3, "⇒ ∢C = 60°", "Ъглите са два, не три: 180° : 2 = 90°."]] },
    { k: "u", prob: "Докажи, че през точка A, която не лежи на a, няма две прави, перпендикулярни на a.", fig: function () { return geo({ A: [0, 1.5], H: [-0.35, 0], "H′": [0.35, 0], K: [-1.4, 0], L: [1.4, 0] }, { seg: [["KL"], ["AH", BLU], ["AH′", RED]], at: { H: [-6, 18], "H′": [8, 18], K: [-900, 0], L: [-900, 0] }, h: 180 }); },
      L: [["Допускаме, че AH ⊥ a и AH′ ⊥ a", "Как започваме?", "Допускаме обратното на това, което доказваме."], ["⇒ ∢AHH′ = 90° и ∢AH′H = 90°", "Какво следва?", "Перпендикулярните прави образуват прав ъгъл."], ["⇒ △AHH′ има два прави ъгъла", "Какъв триъгълник получаваме?", ""], ["Това е невъзможно: сборът на ъглите е 180°", "Къде е противоречието?", "За третия ъгъл остават 0°."], ["⇒ перпендикулярът е само един", "Какъв е изводът?", "Допускането не е вярно."]],
      E: [[1, "⇒ ∢AHH′ = 90° и ∢HAH′ = 90°", "Правите ъгли са при правата a — при H и при H′."], [2, "⇒ △AHH′ е равностранен", "Равностранният има ъгли по 60°, а тук два са по 90°."], [3, "Това е възможно: сборът на ъглите е 180°", "90° + 90° = 180°, а трябва да има и трети ъгъл."]] },
    { k: "c", lv: 2, prob: "∢ACB = 90°, ∢CAB = 60° и H е на AB така, че ∢HCB = 60°. Докажи, че CH е височина.", fig: function () { var P = byAng(60, 30); P.H = [P.C[0], 0]; return geo(P, { poly: ["ABC"], seg: [["CH", RED]], right: ["ACB"], ang: [["BAC", ORG, "60°"]], at: { H: [0, 18] } }); },
      L: [["∢ACB = 90°, ∢CAB = ∢HCB = 60°", "Какво е дадено?", ""], ["∢ACH = 90° − 60° = 30°", "Колко е ∢ACH?", "∢ACH = ∢ACB − ∢HCB."], ["∢AHC = 180° − (60° + 30°) = 90°", "Колко е ∢AHC?", "Сбор на ъглите в △AHC."], ["⇒ CH ⊥ AB", "Какво следва?", ""], ["⇒ CH е височина", "Какъв е изводът?", "Перпендикулярна е на срещуположната страна."]],
      E: [[1, "∢ACH = 180° − 60° = 120°", "∢ACH и ∢HCB заедно са ∢ACB = 90°."], [2, "∢AHC = 180° − (60° + 60°) = 60°", "∢ACH е 30°, не 60°."], [4, "⇒ CH е медиана", "Перпендикулярната отсечка от връх е височина."]] }
  ]);
  var MG = { genDist: genDist, genPar: genPar, genRight: genRight, genHts: genHts, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 90", title: "Перпендикуляр от точка към права", color: "#2F6FDB",
    introRule: "През точка, която не лежи на права, минава <b>само един перпендикуляр</b> към нея. Пресечната му точка с правата е неговата <b>пета</b>. <b>Разстояние от точка до права</b> — дължината на този перпендикуляр. Точките на една от две успоредни прави са на <b>равни разстояния</b> от другата: това е разстоянието между правите.",
    levels: [["основно", "чертеж, цели числа"], ["като в учебника", "два случая, минути, височини извън триъгълника"]],
    cards: [{ title: "Разстояние до права", n: 3, kind: "quiz", gen: "genDist", rule: "Разстоянието е по перпендикуляра, не по коя да е отсечка." },
      { title: "Успоредни прави", n: 3, kind: "inputs", gen: "genPar", rule: "Коя права е между другите две?", rule2: "Начертай правите. Ако редът не е казан, случаите са два." },
      { title: "Височина в правоъгълен", n: 3, kind: "inputs", gen: "genRight", rule: "Височината прави два нови правоъгълни триъгълника." },
      { title: "Две височини", n: 3, kind: "inputs", gen: "genHts", rule: "Търси правоъгълните триъгълници. Острите им ъгли имат сбор 90°." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Провери кои ъгли са прави и по кой признак." }],
    printLead: "Намери търсеното.", print: sheet([genPar, genRight, genHts], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
