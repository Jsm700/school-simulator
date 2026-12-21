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
  // Урок 38 „Тъждествено преобразуване на изрази — приложение“ (стр. 68–70)
  // тъждества: [ляво като части за A.chain, дясно като многочлен]
  function idPool(lv) {
    var a = T(1, "a"), b = T(1, "b"), x = T(1, "x"), y = T(1, "y"), k = ri(1, 3), m = ri(2, 4);
    var P = [
      [[{ s: 1, f: F("sq", a, b) }, { s: -1, f: { text: "2ab", exp: T(2, "ab"), plain: 1 } }], add(pw(a, 2), pw(b, 2))],
      [[{ s: 1, f: F("sq", x, y) }, { s: -1, f: F("sq", x, T(-1, "y")) }], T(4, "xy")],
      [[{ s: 1, f: F("sq", T(m, "a"), b) }, { s: -1, f: { text: 4 * m + "ab", exp: T(4 * m, "ab"), plain: 1 } }], pw(add(T(m, "a"), sc(b, -1)), 2)],
      [[{ s: 1, f: F("cube", a, b) }, { s: -1, k: T(3, "ab"), f: { text: "(a + b)", exp: add(a, b) } }], add(pw(a, 3), pw(b, 3))],
      [[{ s: 1, f: F("dif", T(k, "x"), y) }, { s: 1, f: F("sq", y, T(-k, "x")) }], sub(T(2 * k * k, "x2"), T(2 * k, "xy"))],
      [[{ s: 1, f: F("cub", x, T(-k)) }, { s: -1, f: F("cube", x, T(-k)) }], add(T(3 * k, "x2"), T(-3 * k * k, "x"))]
    ];
    return pick(P);
  }
  // 1. Тъждество ли е?
  function genIs(lv) {
    var p = idPool(lv), L0 = A.expr(p[0]), R = p[1], ok = Math.random() < 0.5, Rw = R;
    if (!ok) { var j = ri(0, R.length - 1); Rw = R.map(function (t, i) { return i === j ? { c: t.c === 2 || t.c === -2 ? t.c * 2 : (Math.abs(t.c) === 1 && R.length > 1 ? -t.c : t.c * 2), v: t.v } : t; }); Rw = A.norm(Rw); if (eq(Rw, R)) Rw = add(R, T(1)); }
    var q = L0 + " = " + str(Rw), c = A.chain(p[0], "none");
    return Q(q, q, ok ? "Да, тъждество е" : "Не, не е тъждество", ["Да, тъждество е", "Не, не е тъждество", "Само при някои стойности на буквите"],
      "Лявата страна: " + c.lines.join(" ").replace(/ = =/g, " =") + ". " + (ok ? "Съвпада с дясната — тъждество е." : "Дясната е " + str(Rw) + " — не съвпада. Не е тъждество."),
      { ask: "Тъждество ли е?", wrong: "Не. Опрости лявата страна докрай и сравни с дясната.", steps: [S("Разкрий лявата страна.", c.lines[1].slice(2), ""), S("Махни скобите.", c.lines[2].slice(2), ""), S("Събери подобните.", c.lines[3].slice(2), ""), S("Сравни с дясната.", ok ? "= " + str(R) + " ✓" : str(R) + " ≠ " + str(Rw), "")] });
  }
  // 2. Замени * с едночлен
  function genStar(lv) {
    var r = ri(0, lv === 1 ? 1 : 2), k = ri(1, 5), m = ri(1, 6), q, f, why, st;
    if (r === 0) { var kx = T(k, "x"); q = "(" + m1(kx) + " + " + m + ")² = ∗ + " + m * m + " + " + str(pw(kx, 2)); f = [{ label: "∗ =", val: 2 * k * m, after: "x" }]; why = "(a + b)² = a² + 2ab + b²; липсва 2ab = 2 · " + m1(kx) + " · " + m + " = " + 2 * k * m + "x."; st = "Кой член на (a + b)² липсва?"; }
    else if (r === 1) { var p2 = ri(2, 5); q = "(" + p2 + "x + " + m + ")(" + m + " " + M + " ∗) = " + m * m + " " + M + " " + p2 * p2 + "x²"; f = [{ label: "∗ =", val: p2, after: "x" }]; why = "Дясната страна е разлика от квадрати: " + m + "² − (" + p2 + "x)². Значи скобите са (" + m + " + " + p2 + "x)(" + m + " − " + p2 + "x) → ∗ = " + p2 + "x."; st = "Каква формула дава разлика от квадрати?"; }
    else { q = "(a " + M + " b)³ " + M + " (a " + M + " b)(a² + ab + b²) = 3ab² + ∗"; f = [{ label: "∗ =", val: -3, after: "a²b" }]; why = "(a − b)³ = a³ − 3a²b + 3ab² − b³, а (a − b)(a² + ab + b²) = a³ − b³. Разликата: −3a²b + 3ab² → ∗ = −3a²b."; st = "Разкрий двете произведения."; }
    return { key: q, q: q, ask: "С какъв едночлен да заменим ∗, за да е тъждество?", fields: f, check: false, noEqCheck: true, why: why, hints: [st], steps: [S(st, why, "")] };
  }
  // 3. При коя стойност на параметъра?
  function genParam(lv) {
    var p = nz(-6, 6), q, kind = lv === 1 ? pick(["x2", "x0"]) : pick(["x2", "x1", "x1"]), e, aval, why;
    if (kind === "x1") { var c = p * nz(-3, 3); q = c; aval = c / p; } else { q = nz(-9, 9); aval = kind === "x2" ? p : 0; }
    var P = "(x² " + (p < 0 ? M : "+") + " " + (Math.abs(p) === 1 ? "" : Math.abs(p)) + "x " + (q < 0 ? M : "+") + " " + Math.abs(q) + ")(x " + M + " a)";
    function ka(n) { return (n < 0 ? " + " : " " + M + " ") + (Math.abs(n) === 1 ? "" : Math.abs(n)) + "a"; } // −n·a като текст
    var cx = num(q) + ka(p), c0 = ka(q).trim();
    e = "x³ + (" + num(p) + " " + M + " a)x² + (" + cx + ")x " + (q < 0 ? "+ " : M + " ") + (Math.abs(q) === 1 ? "" : Math.abs(q)) + "a";
    var ask = kind === "x2" ? "не съдържа x²" : kind === "x1" ? "не съдържа x" : "няма свободен член";
    why = P + " = " + e + ". " + (kind === "x2" ? num(p) + " − a = 0 → a = " + num(p) : kind === "x1" ? cx + " = 0 → a = " + num(aval) : num(q) + "a = 0 → a = 0") + ".";
    return { key: P + kind, q: P, ask: "При коя стойност на a нормалният вид " + ask + "?", fields: [{ label: "a =", val: aval }], check: false, noEqCheck: true, why: why,
      hints: ["Умножи и събери подобните: x³ + (… )x² + (… )x + …", "Коефициентът пред търсения член трябва да е 0."],
      steps: [S("Приведи в нормален вид (а остава буква).", e, "Членовете с x² са " + num(p) + "x² и −ax²; с x — " + num(q) + "x и " + (p < 0 ? "+" : "−") + (Math.abs(p) === 1 ? "" : Math.abs(p)) + "ax."), S("Кой коефициент трябва да е 0?", kind === "x2" ? num(p) + " − a = 0" : kind === "x1" ? cx + " = 0" : num(q) + "a = 0", ""), S("Реши.", "a = " + num(aval), "")] };
  }
  // 4. Квадрат на число, завършващо на 5: (10a + 5)² = 100a(a + 1) + 25
  function genFive(lv) {
    var a = lv === 1 ? ri(1, 9) : ri(10, 19), n = 10 * a + 5, res = n * n;
    return { key: "f" + n, q: n + "²", ask: "Пресметни наум с правилото (10a + 5)² = 100a(a + 1) + 25.", fields: [{ label: "=", val: res, wide: true }], check: false, noEqCheck: true,
      why: n + "² = 100 · " + a + " · " + (a + 1) + " + 25 = " + a * (a + 1) + "00 + 25 = " + res + ".", hints: ["a = " + a + ". Умножи " + a + " по следващото число " + (a + 1) + " и допиши 25."],
      steps: [S("Кое е a?", "a = " + a, n + " = 10 · " + a + " + 5"), S("Умножи a по (a + 1).", a + " · " + (a + 1) + " = " + a * (a + 1), ""), S("Допиши 25.", String(res), "100a(a + 1) значи „допиши две нули“, после + 25.")] };
  }
  // 5. Хвани грешката в доказателство
  function genCatch(lv) { var p = idPool(lv), c = A.chain(p[0]); c.lines[3] += "  ⇒ тъждество"; c.key += "t"; return lines(c, { prob: "Доказваме, че " + A.expr(p[0]) + " = " + str(p[1]) + "." }); }

  var MG = { genIs: genIs, genStar: genStar, genParam: genParam, genFive: genFive, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 38", title: "Тъждествено преобразуване на изрази — приложение", color: "#D0461F",
    introRule: "Тъждество доказваме, като <b>преобразуваме едната страна, докато получим другата</b>, или като покажем, че <b>разликата на двете страни е 0</b>.",
    levels: [["основно", "проверка на тъждества, липсващ едночлен, 35²"], ["като в учебника", "кубове, параметър в нормалния вид, 115²"]],
    cards: [
      { title: "Тъждество ли е?", n: 4, kind: "quiz", gen: "genIs", rule: "Опрости лявата страна докрай и сравни с дясната." },
      { title: "Замени ∗", n: 3, kind: "inputs", gen: "genStar", rule: "Позна ли формулата — ще видиш кой член липсва." },
      { title: "Параметърът", n: 3, kind: "inputs", gen: "genParam", rule: "Умножи, събери подобните (буквата a остава в коефициентите). Коефициентът пред търсения член = 0." },
      { title: "Квадрат на …5", n: 3, kind: "inputs", gen: "genFive", rule: "65² = 100 · 6 · 7 + 25 = 4225: умножи десетиците по следващото число и допиши 25." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Доказателството е вярно само ако всеки ред е верен." }
    ],
    printLead: "Докажи, пресметни или намери.",
    print: printFrom([genIs, genStar, genParam, genFive])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
