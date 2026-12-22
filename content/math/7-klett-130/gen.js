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
  // Урок 130 „Построяване на успоредник“ (стр. 93)
  function skP(o) { return pg(withO(par(2.6, 1.7, 62)), o); }
  function noO(o) { o.at = { O: [-900, 0] }; return skP(o); }
  function rhF(o) { var P = { A: [-1.6, 0], B: [0, -1], C: [1.6, 0], D: [0, 1], O: [0, 0] }; o.at = { O: [13, 18] }; return pg(P, o); }
  // k, име, чертеж (анализ), стъпки [текст, защо], swap — двойки, които може да се разменят, bad — неверни стъпки
  var C = {
    ang: { n: "успоредник ABCD по страни AB = a, AD = b и ∢A = α", fig: function () { return noO({ lab: [["AB", "a", RED], ["AD", "b", BLU]], ang: [["DAB", ORG, "α"]] }); },
      st: [["построяваме ъгъл с връх A, равен на α", "Той определя посоките на двете страни."], ["върху едното рамо нанасяме AB = a", "Получаваме B."], ["върху другото рамо нанасяме AD = b", "Получаваме D."], ["чертаем окръжност k₁(B; b)", "BC = AD = b ⇒ C е на k₁."], ["чертаем окръжност k₂(D; a)", "DC = AB = a ⇒ C е на k₂."], ["C е пресечната точка на k₁ и k₂ (във вътрешността на ъгъла)", "Срещуположните страни са равни ⇒ успоредник."]],
      swap: [[1, 2], [3, 4]], bad: ["чертаем окръжност k(B; a)", "чертаем окръжност k(D; b)", "C е средата на BD"] },
    dg: { n: "успоредник ABCD по диагонали AC = d₁, BD = d₂ и ъгъл φ между тях", fig: function () { return skP({ seg: [["AC", RED], ["BD", BLU]], ang: [["AOB", ORG, "φ"]], at: { O: [0, -14] } }); },
      st: [["построяваме две прави, които се пресичат в O под ъгъл φ", "На тях ще лежат диагоналите."], ["на едната права нанасяме OA = OC = d₁ : 2", "O е средата на AC."], ["на другата права нанасяме OB = OD = d₂ : 2", "O е средата на BD."], ["свързваме A, B, C и D", "Диагоналите се разполовяват ⇒ успоредник."]],
      swap: [[1, 2]], bad: ["на едната права нанасяме OA = OC = d₁", "на другата права нанасяме OB = OD = d₂", "чертаем окръжност k(A; d₂)"] },
    sd: { n: "успоредник ABCD по страни AB = a, AD = b и диагонал BD = d", fig: function () { return noO({ seg: [["BD", GRN]], lab: [["AB", "a", RED], ["AD", "b", BLU], ["BD", "d", GRN]] }); },
      st: [["нанасяме отсечка AB = a", "Първата страна."], ["чертаем окръжност k₁(A; b)", "AD = b ⇒ D е на k₁."], ["чертаем окръжност k₂(B; d)", "BD = d ⇒ D е на k₂."], ["D е пресечната точка на k₁ и k₂", "△ABD е построен по три страни."], ["през D построяваме права, успоредна на AB", "На нея е страната CD."], ["през B построяваме права, успоредна на AD", "На нея е страната BC."], ["C е пресечната точка на двете прави", "Срещуположните страни са успоредни."]],
      swap: [[1, 2], [4, 5]], bad: ["чертаем окръжност k(A; d)", "чертаем окръжност k(B; b)", "построяваме симетралата на AB"] },
    dd: { n: "успоредник ABCD по страна AB = a и диагонали AC = d₁, BD = d₂", fig: function () { return skP({ seg: [["AC", RED], ["BD", BLU]], lab: [["AB", "a"]], at: { O: [0, -14] } }); },
      st: [["нанасяме отсечка AB = a", "Дадената страна."], ["чертаем окръжност k₁(A; d₁ : 2)", "AO = d₁ : 2."], ["чертаем окръжност k₂(B; d₂ : 2)", "BO = d₂ : 2."], ["O е пресечната точка на k₁ и k₂", "△ABO е построен по три страни."], ["на лъча AO нанасяме OC = OA", "O е средата на AC."], ["на лъча BO нанасяме OD = OB", "O е средата на BD."]],
      swap: [[1, 2], [4, 5]], bad: ["чертаем окръжност k(A; d₁)", "чертаем окръжност k(B; d₂)", "построяваме симетралата на AB"] },
    rh: { n: "ромб ABCD по диагонали AC = d₁ и BD = d₂", fig: function () { return rhF({ seg: [["AC", RED], ["BD", BLU]] }); },
      st: [["нанасяме отсечка AC = d₁", "Единият диагонал."], ["построяваме симетралата на AC; тя пресича AC в средата O", "Диагоналите са перпендикулярни и се разполовяват."], ["върху симетралата нанасяме OB = OD = d₂ : 2", "O е средата на BD."], ["свързваме A, B, C и D", "Диагоналите се разполовяват и са перпендикулярни ⇒ ромб."]],
      swap: [], bad: ["върху симетралата нанасяме OB = OD = d₂", "построяваме ъглополовящата на ъгъла при A", "чертаем окръжност k(A; d₂)"] }
  };
  function next(ks) { return function (lv) {
    var key = pick(ks), c = C[key], T = c.st.map(function (s) { return s[0]; }), k = ri(lv === 1 ? 0 : 1, T.length - 1), no = [k], done = T.slice(0, k), n = k + 1;
    c.swap.forEach(function (w) { if (w.indexOf(k) >= 0) no = no.concat(w); });
    var w = shuffle(T.filter(function (s, i) { return i > k && no.indexOf(i) < 0; })).slice(0, 1).concat(shuffle(c.bad)), sl = c.st.map(function (s, i) { return (i + 1) + ") " + s[0]; });
    return Q(key + k, "Построяваме " + c.n + "." + (k ? " Направено е: " + done.map(function (s, i) { return (i + 1) + ") " + s; }).join("; ") + "." : ""), T[k], w, c.st[k][1], { fig: c.fig(), ask: k ? "Коя може да е следващата стъпка?" : "С какво започваме?", wrong: "Виж какво вече е построено и каква точка още липсва.",
      steps: [S("Какво вече имаме?", k ? done[k - 1] : "само дадените елементи", ""), S("Каква е стъпка " + n + "?", T[k], c.st[k][1])].concat(k < T.length - 1 ? [S("Какво остава след нея?", sl.slice(k + 1).join("; "), "")] : [S("Защо фигурата е търсената?", c.st[k][1], "")]) });
  }; }
  // Има ли решение?
  function genHas(lv) {
    var two2 = lv === 2 && Math.random() < 0.6, a = ri(3, 12), b = ri(3, 12), mode = pick([0, 0, 1, 2]), lo = Math.abs(a - b), hi = a + b, x = mode === 0 ? ri(lo + 1, hi - 1) : mode === 1 ? hi + ri(0, 3) : (lo > 0 ? ri(Math.max(1, lo - 2), lo) : hi + ri(0, 3)), ok = x > lo && x < hi, m = Math.max(a, b, x), o = [a, b, x].sort(function (p, q) { return p - q; });
    var y = "да, има решение", n = "не, няма решение", q = two2 ? "Дадени са страна AB = " + x + " cm и диагонали AC = " + 2 * a + " cm и BD = " + 2 * b + " cm." : "Дадени са страни AB = " + a + " cm, AD = " + b + " cm и диагонал BD = " + x + " cm.", tr = two2 ? "△ABO със страни " + x + ", " + a + " и " + b + " cm" : "△ABD със страни " + a + ", " + b + " и " + x + " cm", cmp = o[0] + " + " + o[1] + " = " + (o[0] + o[1]) + (ok ? " > " : o[0] + o[1] === m ? " = " : " < ") + m;
    var t = Q((two2 ? "o" : "d") + a + "_" + b + "_" + x, q, ok ? y : n, [], "Трябва да може да се построи " + tr + ". " + cmp + " ⇒ " + (ok ? "може" : "не може") + ".", { fig: two2 ? C.dd.fig() : C.sd.fig(), ask: "Може ли да се построи успоредник ABCD?", wrong: two2 ? "Страните на △ABO са половините диагонали и AB. Провери неравенството на триъгълника." : "Провери неравенството на триъгълника за △ABD.", steps: [S("Кой триъгълник строим първо?", tr, two2 ? "Диагоналите се разполовяват." : ""), S("Изпълнено ли е неравенството на триъгълника?", cmp, "Сборът на двете по-малки страни трябва да е по-голям от третата."), S("Какъв е изводът?", ok ? y : n, "")] });
    t.opts = [y, n, "само ако е ромб"]; return t;
  }
  // В какви граници е диагоналът?
  function genInt(lv) {
    var a = ri(4, 14), b = ri(3, 13); if (a === b) b--; var lo = Math.abs(a - b), hi = a + b;
    if (lv === 1) return { key: "a" + a + "_" + b, fig: C.sd.fig(), q: "Страните на успоредник са " + a + " cm и " + b + " cm, а диагоналът BD е цяло число сантиметри.", ask: "Намери най-малката и най-голямата възможна дължина на BD.", fields: [F("най-малко", lo + 1), F("най-много", hi - 1)], check: false, why: "В △ABD: " + lo + " < BD < " + hi + " ⇒ BD е от " + (lo + 1) + " до " + (hi - 1) + " cm.", hints: ["Приложи неравенството на триъгълника за △ABD."], steps: [S("От какво е по-голям BD?", "BD > " + Math.max(a, b) + " − " + Math.min(a, b) + " = " + lo, "По-голям от разликата на другите две страни."), S("От какво е по-малък?", "BD < " + a + " + " + b + " = " + hi, "По-малък от сбора им."), S("Кои цели числа стават?", "от " + (lo + 1) + " до " + (hi - 1), "")] };
    return { key: "b" + a + "_" + b, fig: C.dd.fig(), q: "В успоредника ABCD AB = " + a + " cm и AC = " + 2 * b + " cm, а BD е цяло число сантиметри.", ask: "Намери най-малката и най-голямата възможна дължина на BD.", fields: [F("най-малко", 2 * lo + 1), F("най-много", 2 * hi - 1)], check: false, why: "В △ABO: AO = " + b + " cm ⇒ " + lo + " < BO < " + hi + " ⇒ " + 2 * lo + " < BD < " + 2 * hi + ". BD е от " + (2 * lo + 1) + " до " + (2 * hi - 1) + " cm.", wrong: "Намери границите за BO, после ги удвои.", hints: ["Работи с △ABO: AO = AC : 2.", "BD = 2 · BO."], steps: [S("Колко е AO?", 2 * b + " : 2 = " + b + " cm", "Диагоналите се разполовяват."), S("В какви граници е BO?", lo + " < BO < " + hi, "Неравенството на триъгълника за △ABO."), S("А BD?", 2 * lo + " < BD < " + 2 * hi, "BD = 2 · BO."), S("Кои цели числа стават?", "от " + (2 * lo + 1) + " до " + (2 * hi - 1), "")] };
  }
  // Хвани грешната стъпка
  var ERR = { ang: [[3, "чертаем окръжност k₁(B; a)", "BC = AD = b, затова радиусът е b."], [4, "чертаем окръжност k₂(D; b)", "DC = AB = a, затова радиусът е a."]], dg: [[1, "на едната права нанасяме OA = OC = d₁", "O е средата на AC ⇒ OA = OC = d₁ : 2."], [2, "на другата права нанасяме OB = d₂, OD = d₂", "O е средата на BD ⇒ половин диагонал."]], sd: [[1, "чертаем окръжност k₁(A; d)", "D е на разстояние b от A."], [2, "чертаем окръжност k₂(B; b)", "D е на разстояние d от B."], [5, "през B построяваме права, перпендикулярна на AB", "BC е успоредна на AD."]], dd: [[1, "чертаем окръжност k₁(A; d₁)", "AO е половината от AC."], [2, "чертаем окръжност k₂(B; d₂)", "BO е половината от BD."], [4, "на лъча AO нанасяме OC = OB", "O е средата на AC ⇒ OC = OA."]], rh: [[1, "построяваме перпендикуляр към AC в точка A; O е произволна точка от него", "Другият диагонал минава през средата на AC."], [2, "върху симетралата нанасяме OB = OD = d₂", "O е средата на BD ⇒ OB = OD = d₂ : 2."]] };
  var genErr = proof(Object.keys(ERR).map(function (k) { return { k: k, lv: k === "dd" ? 2 : 1, prob: "Построяваме " + C[k].n + ". Коя стъпка е грешна?", fig: C[k].fig, L: C[k].st.map(function (s, i) { return [s[0], "Каква е стъпка " + (i + 1) + "?", s[1]]; }), E: ERR[k] }; }));
  var genA = next(["ang", "dg"]), genB = next(["sd", "dd", "rh"]);
  var MG = { genA: genA, genB: genB, genHas: genHas, genInt: genInt, genErr: genErr, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 130", title: "Построяване на успоредник", color: "#E8743B",
    introRule: "Първо чертаем <b>скица</b> и търсим <b>триъгълник</b>, който можем да построим по дадените елементи. После намираме останалите върхове: срещуположните страни са <b>равни и успоредни</b>, а диагоналите се <b>разполовяват</b>. Ако триъгълникът не може да се построи, <b>няма решение</b>.",
    levels: [["основно", "стъпка по стъпка"], ["като в учебника", "страна и два диагонала, граници за диагонала"]],
    cards: [{ title: "Следващата стъпка", n: 3, kind: "quiz", gen: "genA", rule: "Кой връх още липсва и на какво разстояние е?" }, { title: "По диагонали", n: 3, kind: "quiz", gen: "genB", rule: "Диагоналите се разполовяват — работи с половинките." }, { title: "Има ли решение?", n: 3, kind: "quiz", gen: "genHas", rule: "Провери неравенството на триъгълника." },
      { title: "Колко може да е диагоналът?", n: 3, kind: "inputs", gen: "genInt", rule: "Разликата на две страни < третата < сбора им." }, { title: "Хвани грешната стъпка", n: 3, kind: "lines", gen: "genErr", rule: "Провери центъра и радиуса на всяка окръжност." }],
    printLead: "Отговори или намери търсеното.", print: sheet([genHas, genInt], 8) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
