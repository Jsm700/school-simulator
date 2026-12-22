(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var A = typeof module !== "undefined" && module.exports ? require("../common/alib.js") : root.AL;
  var M = L.M, ri = L.ri, pick = L.pick, nz = L.nz, num = L.num, rtext = L.rtext, shuffle = L.shuffle;
  var T = A.T, add = A.add, sub = A.sub, mul = A.mul, sc = A.sc, pw = A.pw, str = A.str, F = A.F, eq = A.eq, m1 = A.m1, bin = A.bin;
  function S(q, f, w) { return { q: q, f: f, w: w }; }
  // избор: верният + до 3 различни грешни
  function Q(key, q, ans, wrong, why, extra) { var o = [ans]; wrong.forEach(function (v) { if (o.indexOf(v) < 0 && o.length < 4) o.push(v); }); var t = { key: key, q: q, opts: o, ans: ans, why: why }; for (var k in extra || {}) t[k] = extra[k]; return t; }
  var COEF = "Попълни коефициентите. Знака пиши в кутийката (−12); ако член липсва — 0.";
  function sgn(n) { return n < 0 ? " " + M + " " : " + "; }
  function grp(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, " "); } // 1006012008 → 1 006 012 008
  function cf(p, tpl, extra) { var t = { fields: A.coefFields(p, tpl), check: false, noEqCheck: true, ask: "Отговорът е от вида  " + tpl.map(function (s) { return "□" + A.vstr(T(1, s)[0].v); }).join(" + ") + ".  " + COEF }; for (var k in extra || {}) t[k] = extra[k]; return t; }
  // лист за печат от генераторите (без „хвани грешката“)
  function printFrom(gens) { return function (lv) { var out = [], seen = {};
    for (var i = 0; out.length < 10 && i < 400; i++) { var t = gens[out.length % gens.length](lv); if (!t || seen[t.key]) continue; seen[t.key] = 1;
      out.push({ q: (t.prob ? t.prob + " " : "") + (t.q || "") + (t.ask && t.ask.indexOf(COEF) < 0 ? "   " + t.ask : ""), a: (t.ans ? t.ans + ".  " : "") + (t.why || "") }); }
    return out; }; }
  function tplP(p) { return p.map(function (t) { return A.vkey(t.v); }); } // шаблон за полетата = членовете на p
  function lines(c, extra) { var t = { key: c.key, lines: c.lines, bad: c.bad, why: c.why }; for (var k in extra || {}) t[k] = extra[k]; return t; }
  // заместване: −49x + 8 при x = 1/7 → „−49 · 1/7 + 8“
  function subst(v, x, xs) { return v.map(function (t, i) { var vs = A.vstr(t.v), a = Math.abs(t.c), e = t.v[x] || 0;
    var body = vs ? (a === 1 ? "" : num(a) + " · ") + (xs.charAt(0) === "−" || /\//.test(xs) || e > 1 ? "(" + xs + ")" : xs) + (e > 1 ? A.sup(e) : "") : num(a);
    return (i === 0 ? (t.c < 0 ? M : "") : (t.c < 0 ? " " + M + " " : " + ")) + body; }).join("") || "0"; }
  function pq(m) { var t = m1(m); return /^[a-z]$/.test(t) || /^\d+$/.test(t) ? t : "(" + t + ")"; } // (2x), но x, 5
  // ── Неравенства (уроци 103+), след ahead.txt. OPS, flip, holds; lin(q, L, R, o) решава линейно неравенство L o R и дава задача за карта „ineq“ с подробно решение
  var OPS = ["<", "≤", ">", "≥"];
  function flip(o) { return { "<": ">", ">": "<", "≤": "≥", "≥": "≤" }[o]; }
  function holds(a, o, b) { return Math.abs(a - b) < 1e-9 ? o === "≤" || o === "≥" : o === "<" || o === "≤" ? a < b : a > b; }
  function lt(a, b) { return str(A.norm([T(a, "x")[0], T(b)[0]])); }           // ax + b
  function X(a, b) { return A.norm([T(a, "x")[0], T(b)[0]]); }
  function co(p, e) { var t = p.filter(function (u) { return (u.v.x || 0) === e; })[0]; return t ? t.c : 0; }
  function cx(k) { return k === 1 ? "x" : k === -1 ? M + "x" : rtext(k) + "x"; }
  function dt(v) { return Math.abs(v * 100 - Math.round(v * 100)) < 1e-9 ? num(A.fix(v)) : rtext(v); }   // 8,5, но −3/7
  function solT(s) { return s.all ? "x е всяко число" : s.none ? "няма решение" : (s.v || "x") + " " + s.sign + " " + dt(s.val); }
  function sol(K, o, N) { K = A.fix(K); N = A.fix(N); if (K === 0) return holds(0, o, N) ? { all: true } : { none: true }; return { sign: K < 0 ? flip(o) : o, val: N / K }; }
  function nice(v, d) { for (var q = 1; q <= (d || 1); q++) if (Math.abs(v * q - Math.round(v * q)) < 1e-9) return true; return false; }
  // opt.pre — готови първи стъпки; opt.ask, opt.key
  function lin(q, l, r, o, opt) {
    opt = opt || {}; var D = sub(l, r), K = A.fix(co(D, 1)), N = A.fix(-co(D, 0)), s = sol(K, o, N), st = (opt.pre || []).slice(), ch = [q], e = str(l) + " " + o + " " + str(r); st.forEach(function (z) { ch.push(z.f); });
    if (co(D, 2)) throw new Error("x² " + q);
    if (e !== q) { st.push(S(/²|³/.test(q) ? "Приложи формулите и разкрий скобите." : "Разкрий скобите и направи приведение.", e, "Замяна с тъждествено равен израз.")); ch.push(e); }
    var g = (K === 0 ? "0 · x" : cx(K)) + " " + o + " " + rtext(N); if (g !== e && g !== q) { st.push(S("Прехвърли членовете с x вляво, числата — вдясно.", g, "При прехвърляне всеки член сменя знака си.")); ch.push(g); }
    if (K === 0) st.push(S("Вярно ли е 0 " + o + " " + rtext(N) + "?", s.all ? "да ⇒ всяко число е решение" : "не ⇒ няма решение", "0 · x = 0 за всяко x."));
    else if (K !== 1) st.push(S("Раздели двете страни на " + rtext(K) + ". Какво става със знака?", solT(s), K < 0 ? "Делим с отрицателно число — знакът на неравенството се обръща." : "Делим с положително число — знакът остава същият."));
    if (st.length < 2) st.unshift(S("Какво искаме да получим?", "само x от едната страна", "Решенията се записват като x > a, x < a, x ≥ a или x ≤ a."));
    ch.push(solT(s)); var uni = ch.filter(function (z, i) { return i === 0 || z !== ch[i - 1]; });
    var t = { key: opt.key || q, q: q, ask: opt.ask || "Реши неравенството.", steps: st, why: uni.join(" ⇔ ").replace("⇔ x е всяко", "⇒ x е всяко").replace("⇔ няма", "⇒ няма") + ".", hints: [K < 0 ? "Внимавай накрая: делиш с отрицателно число." : "Събери членовете с x вляво, числата — вдясно.", K === 0 ? "x изчезва. Вярно ли е това, което остава?" : "Получава се " + g + "."] };
    for (var k in s) t[k] = s[k]; return t;
  }
  // лист за печат: и за „ineq“ (отговорът е в why)
  function chk(t) { t.check = false; return t; }
  // числова ос: lo/hi може да е null (безкрайност); lc/hc — затворен ли е краят
  function axis(lo, lc, hi, hc) {
    var x1 = lo === null ? 30 : 90, x2 = hi === null ? 310 : 250, y = 62, C = "#2F6FDB", top = 26, s = '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#17233B"/></marker></defs>';
    var d = "M" + x1 + " " + y + (lo === null || lc ? " L" + x1 + " " + top : " Q" + (x1 + 4) + " " + top + " " + (x1 + 40) + " " + top) + " L" + (hi === null || hc ? x2 + " " + top + " L" + x2 + " " + y : x2 - 40 + " " + top + " Q" + (x2 - 4) + " " + top + " " + x2 + " " + y) + "Z";
    s += '<path d="' + d + '" fill="' + C + '" fill-opacity="0.22"/><path d="' + (lo === null ? "M" + x1 + " " + top + d.slice(d.indexOf(" L" + (hi === null || hc ? x2 : x2 - 40) + " " + top)) : d).replace("Z", "").replace(hi === null ? " L" + x2 + " " + y : "@", "") + '" fill="none" stroke="' + C + '" stroke-width="3"/>';
    s += '<line x1="12" y1="' + y + '" x2="330" y2="' + y + '" stroke="#17233B" stroke-width="2.5" marker-end="url(#ah)"/>';
    [[lo, lc, x1], [hi, hc, x2]].forEach(function (e) { if (e[0] === null) return; s += '<circle cx="' + e[2] + '" cy="' + y + '" r="5.5" fill="' + (e[1] ? C : "#fff") + '" stroke="' + C + '" stroke-width="3"/><text x="' + e[2] + '" y="' + (y + 26) + '" font-size="18" text-anchor="middle" fill="#17233B">' + num(e[0]) + "</text>"; });
    return { html: '<svg viewBox="0 0 340 96" width="100%" style="max-width:340px;display:block;margin:0 auto" font-family="Nunito,Arial" font-weight="800">' + s + "</svg>" };
  }
  // Урок 105 „Неравенство с едно неизвестно“ (стр. 52–53)
  function b1(a) { return "(x" + sgn(a) + Math.abs(a) + ")"; }
  // 1. Кои числа са решения? (зад. 1 и 2)
  function genPick(lv) {
    var c = ri(-3, 3), k = ri(2, 6), o = pick(["<", ">", "≤", "≥"]), P = lv === 1 ? [["x " + o + " " + num(c), function (x) { return holds(x, o, c); }], [num(c) + " " + M + " x " + o + " 0", function (x) { return holds(c - x, o, 0); }], [k + "x " + o + " " + num(k * c), function (x) { return holds(k * x, o, k * c); }]]
      : [["x² " + pick(["<", "≤"]) + " " + pick([4, 9]), null], [M + k + "x " + o + " " + num(k * c), function (x) { return holds(-k * x, o, k * c); }], ["(2 " + M + " x)(3 + x) " + o + " 6", function (x) { return holds((2 - x) * (3 + x), o, 6); }], ["(x " + M + " 1)² ≥ 0", function () { return true; }], ["x² > x", function (x) { return holds(x * x, ">", x); }]];
    var p = pick(P), f = p[1] || (function () { var m = p[0].match(/([<≤]) (\d)/); return function (x) { return holds(x * x, m[1], +m[2]); }; })(), N = lv === 1 ? [-3, -2, -0.5, 0, 1, 2.4, 3] : [-3, -2, -1, -0.5, 0, 1, 2.4, 3], ch = N.map(function (x) { return { t: num(x), ok: f(x) }; }), g = ch.filter(function (z) { return z.ok; }); if (!g.length) return genPick(lv);
    return { key: p[0], q: p[0], ask: "Отбележи всички числа, които са решения.", chips: ch, why: "Решения са: " + g.map(function (z) { return z.t; }).join("; ") + ". Заместени, дават вярно числово неравенство.", wrong: "Замести всяко число. Получава ли се вярно неравенство?", steps: [S("Какво значи „решение“?", "заместено, дава вярно числово неравенство", ""), S("Замести всяко число поотделно.", "вярно при: " + g.map(function (z) { return z.t; }).join("; "), "Квадратът на отрицателно число е положителен.")] };
  }
  // 2. Кое е еквивалентно? (зад. 3 и 4)
  function genEqv(lv) {
    var o = pick(OPS), t, r;
    if (lv === 1) { var k = nz(-5, 5), v = nz(-6, 6), m = -k * v; if (Math.abs(k) === 1) k *= 2; m = -k * v; t = lin(lt(k, m) + " " + o + " 0", X(k, m), [], o); }
    else { var a = nz(-4, 4), b = ri(2, 20) / 2; if (Math.random() < 0.5) t = lin("x(x" + sgn(a) + Math.abs(a) + ") " + M + " x² " + o + " " + num(b), X(a, 0), T(b), o); else { r = nz(-4, 4); t = lin(b1(r) + "² " + M + " x(x" + sgn(a) + Math.abs(a) + ") " + o + " " + r * r, add(X(2 * r - a, r * r)), T(r * r), o); if (2 * r === a) return genEqv(lv); } if (!nice(t.val, 5) || t.val === 0) return genEqv(lv); }
    var A0 = "x " + t.sign + " " + dt(t.val), w = ["x " + flip(t.sign) + " " + dt(t.val), "x " + t.sign + " " + dt(-t.val), "x " + flip(t.sign) + " " + dt(-t.val)]; if (t.val === 0) return genEqv(lv);
    return Q("e" + t.q, t.q, A0, w, t.why, { ask: "Кое неравенство е еквивалентно на даденото?", wrong: "Реши даденото. Внимавай със знака при прехвърляне и при делене с отрицателно число.", steps: t.steps });
  }
  // 3. Реши (задача 2, зад. 5)
  function genSolve(lv) {
    var o = pick([">", "<"]), i = 0;
    for (;;) { if (i++ > 300) return genSolve(lv);
      var a = nz(-7, 7), b = ri(-12, 12), c = lv === 1 ? pick([0, 0, nz(-6, 6)]) : nz(-6, 6), d = ri(-15, 15), t;
      if (lv === 1) { if (a === c) continue; t = lin(lt(a, b) + " " + o + " " + (c || d ? lt(c, d) : "0"), X(a, b), X(c, d), o); if (!t.val && t.val !== 0 || !Number.isInteger(t.val) || (a === 1 && !b && !c)) continue; return t; }
      var p = ri(2, 6), q = nz(-5, 5), r = ri(2, 6), s = nz(-7, 7), e = ri(-12, 12);
      var neg = Math.random() < 0.5, l = add(sc(neg ? X(-1, Math.abs(q)) : X(1, q), p), sc(X(1, s), r)), txt = p + "(" + (neg ? Math.abs(q) + " " + M + " x" : lt(1, q)) + ") + " + r + "(" + lt(1, s) + ")"; if (!co(l, 1)) continue; t = lin(txt + " " + o + " " + num(e), l, T(e), o); if (!nice(t.val, 2)) continue; return t; }
  }
  // 4. x² се съкращава (задача 3, зад. 5 е–к)
  function genSq(lv) {
    var o = pick([">", "<"]);
    for (var i = 0; i < 400; i++) { var a = nz(-5, 5), b = nz(-5, 5), c = nz(-9, 9), k = pick(lv === 1 ? [0, 0, 1] : [0, 1, 2, 3, 4]), t;
      if (k === 0) t = lin(b1(a) + "² " + o + " x(x" + sgn(b) + Math.abs(b) + ")", add(T(1, "x2"), X(2 * a, a * a)), add(T(1, "x2"), X(b, 0)), o);
      if (k === 1) { a = Math.abs(a); var n = 4 * a * ri(-3, 3) + (lv === 2 ? 2 * a : 0); t = lin("(x + " + a + ")² " + M + " (x " + M + " " + a + ")² " + o + " " + num(n), X(4 * a, 0), T(n), o); }
      if (k === 2) t = lin(b1(a) + "² " + o + " (x " + M + " " + Math.abs(b) + ")(x + " + Math.abs(b) + ")", add(T(1, "x2"), X(2 * a, a * a)), add(T(1, "x2"), T(-b * b)), o);
      if (k === 3) { a = Math.abs(a); var N0 = -ri(1, 12) - a * a; var al = o === ">", q = "2x(x " + M + " " + a + ") " + M + " (x " + M + " " + a + ")² " + o + " " + num(N0), rest = N0 + a * a, R0 = "x² " + o + " " + num(rest); return { key: q, q: q, ask: "Реши неравенството.", all: al || undefined, none: al ? undefined : true, why: q + " ⇔ " + R0 + ". Квадратът е неотрицателен ⇒ " + (al ? "всяко число е решение." : "няма решение."), hints: ["Разкрий скобите. Кое се съкращава?", "x² ≥ 0 за всяко x."], steps: [S("Разкрий скобите.", "2x² " + M + " " + 2 * a + "x " + M + " x² + " + 2 * a + "x " + M + " " + a * a + " " + o + " " + num(N0), "(x − a)² = x² − 2ax + a², а минусът сменя знаците."), S("Направи приведение.", R0, "Членовете с x се съкращават."), S("Възможно ли е?", al ? "винаги ⇒ всяко число е решение" : "никога ⇒ няма решение", "Квадратът на всяко число е по-голям или равен на 0.")] }; }
      if (k === 4) { var m = ri(2, 4); t = lin(m + "x(x" + sgn(a) + Math.abs(a) + ") " + o + " " + m + "(x² " + M + " " + Math.abs(b) + ")", add(T(m, "x2"), X(m * a, 0)), add(T(m, "x2"), T(-m * Math.abs(b))), o); }
      if (t.all || t.none || nice(t.val, lv === 1 ? 1 : 4)) return t; }
  }
  // 5. От текст (задача 1)
  function genWord(lv) {
    var k = pick(lv === 1 ? ["leg", "rect"] : ["leg", "base", "rect", "sq"]), x = ri(4, 14), b = ri(3, 15), h = lv === 2 ? pick([0, 0.5]) : 0, P, t, q, iq, l, r, o; x += h;
    if (k === "leg") { if (b >= 2 * x) return genWord(lv); P = 2 * x + b; o = ">"; q = "Основата на равнобедрен триъгълник е " + b + " cm. Бедрото е x cm. Каква трябва да е дължината му, така че периметърът да е по-голям от " + num(P) + " cm?"; l = X(2, b); iq = "2x + " + b + " > " + num(P); }
    if (k === "base") { b = ri(Math.ceil(x) + 1, 20); P = x + 2 * b; o = "<"; q = "Бедрото на равнобедрен триъгълник е " + b + " cm, а основата е x cm. За кои стойности на x периметърът е по-малък от " + num(P) + " cm?"; l = X(1, 2 * b); iq = "x + " + 2 * b + " < " + num(P); }
    if (k === "rect") { P = 2 * x + 2 * b; o = pick([">", "<"]); q = "Едната страна на правоъгълник е " + b + " cm, другата е x cm. За кои стойности на x периметърът е " + (o === ">" ? "по-голям" : "по-малък") + " от " + num(P) + " cm?"; l = X(2, 2 * b); iq = "2x + " + 2 * b + " " + o + " " + num(P); }
    if (k === "sq") { P = 4 * x; o = ">"; q = "Страната на квадрат е x cm. За кои стойности на x периметърът е по-голям от " + num(P) + " cm?"; l = X(4, 0); iq = "4x > " + num(P); }
    t = lin(iq, l, T(P), o); t.key = k + b + P + o; t.iq = iq; t.prob = q; t.q = null; t.ask = "Запиши отговора като неравенство за x."; t.after = "cm"; t.steps.unshift(S("Как изразяваме периметъра чрез x? Какво неравенство получаваме?", iq, "x > 0, защото е дължина.")); t.steps = t.steps.filter(function (z) { return z.f !== "само x от едната страна"; }); t.why = iq + " ⇔ " + solT(t) + "." + (o === "<" ? " И x > 0, защото е дължина." : ""); t.hints = ["Изрази периметъра с x.", iq]; t.noSpecial = true; return t;
  }
  var MG = { genPick: genPick, genEqv: genEqv, genSolve: genSolve, genSq: genSq, genWord: genWord, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 105", title: "Неравенство с едно неизвестно", color: "#7A8F00",
    introRule: "<b>Решение на неравенство</b> е всяка стойност на x, която го прави вярно. Обикновено са безброй много: x > 8. Решаваме като уравнение: разкриваме скоби, <b>прехвърляме с противоположен знак</b>, делим. Разликата: при умножение или делене с <b>отрицателно</b> число <b>обръщаме знака</b>.",
    levels: [["основно", "цели граници"], ["като в учебника", "скоби, формули, всяко число или няма решение"]],
    cards: [{ title: "Кои числа са решения?", n: 3, kind: "chips", gen: "genPick", rule: "Замести и провери." },
      { title: "Кое е еквивалентно?", n: 3, kind: "quiz", gen: "genEqv", rule: "Реши го и сравни знака и числото." },
      { title: "Реши", n: 4, kind: "ineq", gen: "genSolve", rule: "Делиш ли с отрицателно число — обърни знака." },
      { title: "Когато x² се съкрати", n: 3, kind: "ineq", gen: "genSq", rule: "Разкрий скобите. Ако и x изчезне — всяко число или няма решение." },
      { title: "Задача от текст", n: 2, kind: "ineq", gen: "genWord", rule: "Изрази периметъра с x и състави неравенство." }],
    printLead: "Реши неравенствата.", print: printFrom([genSolve, genSolve, genSq, genWord]) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
