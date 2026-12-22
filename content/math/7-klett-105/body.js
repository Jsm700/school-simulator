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
