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
  // Урок 10 „Цял израз. Числена стойност на израз“ (стр. 26–27)
  var WHOLE = ["3x + y", "2x² " + M + " 3", "3a²b³", "x/2 + 5", "2(x² " + M + " 3)", "(a + b)/3", "0,5xy + 5x", M + "7", "a", "(x " + M + " 1)(x + 2)", "4,5m²n", "x³ " + M + " x/4"];
  var NOTW = ["1/(xy)", "(x + y)/x + 1", "5/a", "3/(x " + M + " 1)", "x + 2/y", "(a + 1)/(a " + M + " 1)", "7 " + M + " 1/m²"];
  // 1. Цял ли е?
  function genWhole(lv) {
    var w = shuffle(WHOLE).slice(0, ri(2, 4)), n = shuffle(NOTW).slice(0, 6 - w.length), all = shuffle(w.concat(n));
    return { key: all.join(","), q: "", ask: "Отбележи ЦЕЛИТЕ изрази.", chips: all.map(function (t) { return { t: t, ok: w.indexOf(t) >= 0 }; }),
      why: "Цели: " + w.join(";  ") + ". Не са цели тези, в които има буква в знаменателя: " + n.join(";  ") + ".", wrong: "Не съвсем. Цял израз няма деление на буква — в знаменателя може да има само число.",
      steps: [S("Какво е цял израз?", "Израз без променлива в знаменателя", "x/2 е цял (делим на числото 2), а 2/x не е."), S("Кои са цели?", w.join(";  "), "")] };
  }
  // числа за заместване
  function xval(lv) { return lv === 1 ? nz(-5, 6) : pick([nz(-5, 6), 0.5, -0.5, 1.5, 0.2, -2.5]); }
  function xs(v) { return v < 0 ? "(" + num(v) + ")" : num(v); }
  // 2. Числена стойност
  function genValue(lv) {
    var r = ri(0, 2), k = ri(2, 5), m = nz(-6, 6), n = pick([1, 2, 2.5, 3, 0.5]), x = xval(lv), q, res, sub_, why;
    if (r === 0) { q = k + "(x" + (m < 0 ? " " + M + " " + -m : " + " + m) + ") " + M + " " + num(n); res = A.fix(k * (x + m) - n); sub_ = k + "(" + xs(x) + (m < 0 ? " " + M + " " + -m : " + " + m) + ") " + M + " " + num(n) + " = " + k + " · " + num(A.fix(x + m)) + " " + M + " " + num(n); }
    else if (r === 1) { var a = ri(1, 4), b = ri(1, 9), c = nz(-9, 9); q = str(add(T(a, "x2"), T(-b, "x"), T(c))); res = A.fix(a * x * x - b * x + c); sub_ = (a === 1 ? "" : a + " · ") + xs(x) + "² " + M + " " + b + " · " + xs(x) + (c < 0 ? " " + M + " " + -c : " + " + c); }
    else { var p2 = ri(2, 5); q = "x² " + M + " " + p2 + "x(x " + M + " 1)"; res = A.fix(x * x - p2 * x * (x - 1)); sub_ = xs(x) + "² " + M + " " + p2 + " · " + xs(x) + " · (" + num(x) + " " + M + " 1)"; }
    return { key: q + x, q: q, ask: "Намери стойността при x = " + num(x) + ".", fields: [{ label: "=", val: res }], check: false, noEqCheck: true, why: "При x = " + num(x) + ": " + sub_ + " = " + num(res) + ".",
      hints: ["Замести x с " + num(x) + (x < 0 ? " — в скоби!" : "") + ".", "Ред: скоби, степени, умножение, събиране."],
      steps: [S("Замести x с числото.", sub_, x < 0 ? "Отрицателното число се пише в скоби: (" + num(x) + ")² = " + num(A.fix(x * x)) + "." : ""), S("Пресметни по реда на действията.", num(res), "Скоби → степени → умножение и деление → събиране и изваждане.")] };
  }
  // 3. Формула
  function genFormula(lv) {
    var r = ri(0, lv === 1 ? 1 : 2), q, f, why, st;
    if (r === 0) { var k = ri(2, 4), x = lv === 1 ? ri(2, 12) : pick([2.5, 4.5, 1.5, 3.2, 10]); q = "Дължината на правоъгълник е " + k + " пъти по-голяма от ширината му x cm. P = 2(x + " + k + "x) = " + 2 * (k + 1) + "x, S = " + k + "x².";
      f = [{ label: "P =", val: A.fix(2 * (k + 1) * x), after: "cm" }, { label: "S =", val: A.fix(k * x * x), after: "cm²" }]; why = "При x = " + num(x) + ": P = " + 2 * (k + 1) + " · " + num(x) + " = " + num(A.fix(2 * (k + 1) * x)) + " cm;  S = " + k + " · " + num(x) + "² = " + num(A.fix(k * x * x)) + " cm²."; st = "x = " + num(x) + " cm."; }
    else if (r === 1) { var v = pick([60, 75, 80, 90, 100]), t = pick([1.5, 2, 2.5, 3, 0.5, 4]); q = "Кола се движи с " + v + " km/h. Пътят е s = v · t."; f = [{ label: "s =", val: A.fix(v * t), after: "km" }]; why = "s = " + v + " · " + num(t) + " = " + num(A.fix(v * t)) + " km."; st = "t = " + num(t) + " h."; }
    else { var tc = pick([-40, -10, 0, 10, 20, 25, 35, 100, 37]); q = "Температурата във Фаренхайт: t_F = 9/5 · t_C + 32."; f = [{ label: "t_F =", val: A.fix(9 / 5 * tc + 32), after: "°F" }]; why = "t_F = 9/5 · " + xs(tc) + " + 32 = " + num(A.fix(9 / 5 * tc)) + " + 32 = " + num(A.fix(9 / 5 * tc + 32)) + " °F."; st = "t_C = " + tc + " °C."; }
    return { key: q + st, prob: q, q: st, ask: "Пресметни.", fields: f, check: false, noEqCheck: true, why: why, hints: ["Замести в изразите."], steps: [S("Замести.", why, "")] };
  }
  // 4. Първо опрости: p/q·(a − q·m/p) = (p/q)a − m
  function genSimp(lv) {
    var p = ri(1, 5), q = pick([2, 3, 4, 5, 7]); if (L.gcd(p, q) > 1 || p === q) return genSimp(lv); var m = ri(1, 4);
    var inner = L.frac(q * m, p), expr = p + "/" + q + " · (a " + M + " " + inner + ")", av = lv === 1 ? q * nz(-3, 4) : pick([q * nz(-3, 4), 0.1 * q * 10, q / p * 3]);
    var res = A.fix(p / q * av - m), as = Number.isInteger(av) ? String(av) : rtext(av);
    return { key: expr + av, q: expr, ask: "Опрости и пресметни при a = " + as + ".", fields: [{ label: "=", val: res }], check: false, noEqCheck: true,
      why: expr + " = " + p + "/" + q + " · a " + M + " " + m + ". При a = " + as + ": " + p + "/" + q + " · " + (av < 0 ? "(" + as + ")" : as) + " " + M + " " + m + " = " + rtext(res) + ".",
      hints: ["Разкрий скобата: " + p + "/" + q + " · " + inner + " = " + m + ".", "Остава " + p + "/" + q + " · a − " + m + "."],
      steps: [S("Разкрий скобата.", p + "/" + q + " · a " + M + " " + p + "/" + q + " · " + inner + " = " + p + "/" + q + " · a " + M + " " + m, "Разпределително свойство."), S("Замести a = " + as + ".", p + "/" + q + " · " + (av < 0 ? "(" + as + ")" : as) + " " + M + " " + m + " = " + rtext(res), "")] };
  }
  // 5. Хвани грешката при заместване
  function genCatch(lv) {
    var a = ri(1, 4), b = ri(1, 9), c = nz(-9, 9), k = ri(1, 4), x = -k, E = str(add(T(a, "x2"), T(-b, "x"), T(c)));
    var l1 = (a === 1 ? "" : a + " · ") + "(" + M + k + ")² " + M + " " + b + " · (" + M + k + ")" + (c < 0 ? " " + M + " " + -c : " + " + c);
    var good = [a * k * k, b * k, c], kind = pick(["sq", "neg", "sum"]), t = good.slice(), bad, why;
    if (kind === "sq") { t[0] = -a * k * k; bad = 2; why = "Грешката е в ред 3: (" + M + k + ")² = " + k * k + " — квадратът на отрицателно число е положителен."; }
    if (kind === "neg") { t[1] = -b * k; bad = 2; why = "Грешката е в ред 3: " + M + " " + b + " · (" + M + k + ") = + " + b * k + " — минус по минус е плюс."; }
    var l2 = num(t[0]) + (t[1] < 0 ? " " + M + " " + -t[1] : " + " + t[1]) + (c < 0 ? " " + M + " " + -c : " + " + c), r = t[0] + t[1] + c;
    if (kind === "sum") { r = r + pick([-2, 2, 10, -10]); bad = 3; why = "Грешката е в ред 4: " + l2.replace(/^/, "") + " = " + (t[0] + t[1] + c) + "."; }
    return { key: E + k + kind, prob: "Пресмятаме " + E + " при x = " + M + k + ".", lines: [E + " =", "= " + l1, "= " + l2, "= " + num(r)], bad: bad, why: why };
  }

  var MG = { genWhole: genWhole, genValue: genValue, genFormula: genFormula, genSimp: genSimp, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 10", title: "Цял израз. Числена стойност на израз", color: "#D0461F",
    introRule: "<b>Цял израз</b> — без буква в знаменателя. <b>Числена стойност</b> — числото, което се получава, като заместим буквите с числа. Отрицателното число се замества <b>в скоби</b>: при x = −2, x² = (−2)² = 4.",
    levels: [["основно", "цели стойности, кратки изрази"], ["като в учебника", "десетични и дробни стойности, формули"]],
    cards: [
      { title: "Цял ли е?", n: 3, kind: "chips", gen: "genWhole", rule: "x/2 е цял израз (делим на число), 2/x не е (делим на буква)." },
      { title: "Числена стойност", n: 4, kind: "inputs", gen: "genValue", rule: "Замести, после: скоби → степени → умножение → събиране." },
      { title: "По формула", n: 3, kind: "inputs", gen: "genFormula", rule: "Замести стойността във формулата." },
      { title: "Първо опрости", n: 3, kind: "inputs", gen: "genSimp", rule: "3/5 · (a − 5/3) = 3/5 · a − 1 — после заместването е лесно." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "(−3)² = 9; − 2 · (−3) = + 6." }
    ],
    printLead: "Пресметни.",
    print: printFrom([genValue, genFormula, genSimp])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
