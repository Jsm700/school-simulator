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
  // Урок 34 „Разлагане чрез групиране“ (стр. 62–63)
  // (p·x + q)(r·y + s), разкрито в реда xy, x, y, 1 → групиране: px(ry + s) + q(ry + s)
  function mk(lv) {
    var X = pick(["x", "a", "m"]), Y = pick(["y", "b", "n"]), p = lv === 1 ? 1 : ri(1, 4), q = nz(-6, 6), r = lv === 1 ? 1 : ri(1, 3), s = nz(-7, 7);
    if (L.gcd(r, s) > 1 || L.gcd(p, q) > 1) return mk(lv);
    var x = T(p, X), y = T(r, Y), e = mul(add(x, T(q)), add(y, T(s))), Yb = bin(y, T(s)), Xb = bin(x, T(q));
    var terms = [mul(x, y)[0], mul(x, T(s))[0], mul(T(q), y)[0], { c: q * s, v: {} }];
    if (lv === 2 && Math.random() < 0.5) terms = [terms[0], terms[2], terms[1], terms[3]]; // разбъркан ред: групира се 1 с 3, 2 с 4
    var g1 = A.raw([terms[0], terms[1]]), shown = A.raw(terms);
    return { X: X, Y: Y, x: x, y: y, q: q, s: s, Yb: Yb, Xb: Xb, shown: shown, ans: Yb + Xb, mixed: terms[1].v[Y] !== undefined && !terms[1].v[X] };
  }
  function grpText(o) { return m1(o.x) + o.Yb + A.mt({ c: o.q, v: {} }, false) + o.Yb; }
  function stepsG(o) { return [S("Кои членове да групираме?", o.mixed ? "1-ви с 3-ти и 2-ри с 4-ти" : "първите два и последните два", "Търсим двойки, в които има общ множител, и след изнасянето скобите да са еднакви."),
    S("Изнеси общия множител от всяка група.", grpText(o), "От първата група — " + m1(o.x) + ", от втората — " + num(o.q) + "."), S("Изнеси общата скоба.", o.ans, "Скобата " + o.Yb + " е общ множител.")]; }
  // 1. Първата стъпка
  function genFirst(lv) {
    var o = mk(lv), right = grpText(o), Ys = bin(o.y, T(-o.s));
    var wrong = [m1(o.x) + o.Yb + A.mt({ c: o.q, v: {} }, false) + Ys, m1(o.x) + o.Yb + A.mt({ c: -o.q, v: {} }, false) + Ys, m1(o.x) + o.Yb + A.mt({ c: o.q, v: {} }, false) + bin(o.y, T(o.s * o.q))];
    return Q("f" + o.shown, o.shown, right, wrong, o.shown + " = " + right + " = " + o.ans + ".", { ask: "Коя е вярната първа стъпка (групиране и изнасяне)?", wrong: "Не е това. Провери: умножи обратно — трябва да се получат същите членове, със същите знаци. И двете скоби трябва да са еднакви.", steps: stepsG(o) });
  }
  // 2. Разложи
  function genFactor(lv) {
    var o = mk(lv), Ys = bin(o.y, T(-o.s)), Xs = bin(o.x, T(-o.q));
    return Q("g" + o.shown, o.shown, o.ans, [Xs + o.Yb, o.Xb + Ys, bin(o.x, T(o.s)) + bin(o.y, T(o.q))], o.shown + " = " + grpText(o) + " = " + o.ans + ".",
      { ask: "Разложи на множители.", wrong: "Не е това. Групирай по двойки, изнеси общите множители, после изнеси общата скоба.", steps: stepsG(o) });
  }
  // 3. Пресметни умно: a·p − b·q + p·c − b·d = p(a + c) − b(q + d)
  function genCalc(lv) {
    var S0 = pick([10, 20, 30, 50, 100]), a = ri(3, S0 - 3), c = S0 - a, q = ri(3, S0 - 3), d = S0 - q, p = ri(40, 150), b = ri(11, p - 5);
    var qq = a + " · " + p + " " + M + " " + b + " · " + q + " + " + p + " · " + c + " " + M + " " + b + " · " + d, res = (p - b) * S0;
    return { key: qq, q: qq, ask: "Пресметни, като групираш.", fields: [{ label: "=", val: res, wide: true }], check: false, noEqCheck: true,
      why: "= " + p + "(" + a + " + " + c + ") " + M + " " + b + "(" + q + " + " + d + ") = " + p + " · " + S0 + " " + M + " " + b + " · " + S0 + " = " + S0 + "(" + p + " " + M + " " + b + ") = " + res + ".",
      hints: ["Кои числа се повтарят? " + p + " и " + b + ".", "Групирай произведенията с " + p + " и тези с " + b + "."],
      steps: [S("Кои произведения имат общ множител?", "с " + p + ": " + a + " · " + p + " и " + p + " · " + c + ";  с " + b + ": " + b + " · " + q + " и " + b + " · " + d, ""),
        S("Изнеси.", p + "(" + a + " + " + c + ") " + M + " " + b + "(" + q + " + " + d + ") = " + p + " · " + S0 + " " + M + " " + b + " · " + S0, "Скобите стават кръгли числа."), S("Изнеси пак.", S0 + "(" + p + " " + M + " " + b + ") = " + res, "")] };
  }
  // 4. Разложи и пресметни: k·a(pa − q) + k·x(pa − q) = k(pa − q)(a + x)
  function genValue(lv) {
    var k = ri(2, 5), p = ri(2, 4), q = ri(1, 7), av, xv;
    if (lv === 1) { av = ri(2, 9); xv = ri(1, 9); } else { var den = 3, n1 = ri(1, 2); av = ri(3, 12) + n1 / den; xv = ri(2, 9) + (den - n1) / den; }
    var a = T(1, "a"), x = T(1, "x"), B = add(T(p, "a"), T(-q)), e = mul(T(k), B, add(a, x));
    var shown = A.raw([mul(T(k * p), a, a)[0], mul(T(-k * q), a)[0], mul(T(k * p), a, x)[0], mul(T(-k * q), x)[0]]), res = A.fix(k * (p * av - q) * (av + xv));
    if (!Number.isInteger(Math.round(res * 1e6) / 1e6) && lv === 1) return genValue(lv);
    if (Math.abs(res - Math.round(res)) > 1e-6) return genValue(lv);
    var as = lv === 1 ? String(av) : Math.floor(av) + " " + Math.round((av - Math.floor(av)) * 3) + "/3", xs = lv === 1 ? String(xv) : Math.floor(xv) + " " + Math.round((xv - Math.floor(xv)) * 3) + "/3";
    var f = k + "(" + str(B) + ")(a + x)";
    return { key: shown + as + xs, q: shown, ask: "Разложи и пресметни при a = " + as + ", x = " + xs + ".", fields: [{ label: "=", val: Math.round(res) }], check: false, noEqCheck: true,
      why: shown + " = " + k + "a(" + str(B) + ") + " + k + "x(" + str(B) + ") = " + f + " = " + k + " · " + num(A.fix(p * av - q)) + " · " + num(A.fix(av + xv)) + " = " + num(Math.round(res)) + ".",
      hints: ["Групирай първите два и последните два члена.", "a + x = " + num(A.fix(av + xv)) + " — затова разлагаме, преди да заместим."],
      steps: [S("Групирай и изнеси.", k + "a(" + str(B) + ") + " + k + "x(" + str(B) + ")", ""), S("Изнеси общата скоба.", f, ""), S("Замести.", k + " · " + num(A.fix(p * av - q)) + " · " + num(A.fix(av + xv)) + " = " + num(Math.round(res)), lv === 2 ? "Дробните части се събират до цяло число." : "")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) {
    var o = mk(lv), kind = pick(["sign", "brk", "last"]), l1 = grpText(o), l2 = o.ans, bad, why;
    var Ys = bin(o.y, T(-o.s));
    if (kind === "sign") { l1 = m1(o.x) + o.Yb + A.mt({ c: o.q, v: {} }, false) + Ys; l2 = o.Yb + o.Xb; bad = 1; why = "Грешката е в ред 2: " + num(o.q) + Ys + " дава " + str(mul(T(o.q), add(o.y, T(-o.s)))) + " — знакът на последния член не съвпада. Вярно: " + num(o.q) + o.Yb + "."; }
    if (kind === "brk") { l2 = o.Yb + bin(o.x, T(-o.q)); bad = 2; why = "Грешката е в ред 3: след изнасяне на " + o.Yb + " остава " + str(add(o.x, T(o.q))) + ", не " + str(add(o.x, T(-o.q))) + "."; }
    if (kind === "last") { l2 = o.Yb + "(" + m1(o.x) + ")"; bad = 2; why = "Грешката е в ред 3: забравен е вторият множител от групата — остава " + o.Xb + "."; }
    return { key: o.shown + kind, lines: [o.shown + " =", "= " + l1, "= " + l2], bad: bad, why: why };
  }

  var MG = { genFirst: genFirst, genFactor: genFactor, genCalc: genCalc, genValue: genValue, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 34", title: "Разлагане чрез групиране", color: "#D0461F",
    introRule: "Групираме членовете по двойки, от всяка двойка изнасяме общия множител и ако скобите станат <b>еднакви</b> — изнасяме и тях: xy − x + 2y − 2 = x(y − 1) + 2(y − 1) = (y − 1)(x + 2).",
    levels: [["основно", "xy − x + 2y − 2, по една буква в групата"], ["като в учебника", "коефициенти, разбъркан ред на членовете, дробни стойности"]],
    cards: [
      { title: "Първата стъпка", n: 4, kind: "quiz", gen: "genFirst", rule: "Изнеси от всяка двойка. Двете скоби трябва да са еднакви — провери знаците." },
      { title: "Разложи", n: 3, kind: "quiz", gen: "genFactor", rule: "Групирай → изнеси от групите → изнеси общата скоба." },
      { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genCalc", rule: "17 · 131 − 31 · 19 + 131 · 13 − 31 · 11 = 131 · 30 − 31 · 30 = 3000." },
      { title: "Разложи и пресметни", n: 3, kind: "inputs", gen: "genValue", rule: "Първо разложи, после замествай — числата стават лесни." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Умножи обратно всяка група. Минус пред група сменя знаците в нея." }
    ],
    printLead: "Разложи на множители или пресметни.",
    print: printFrom([genFirst, genFactor, genCalc, genValue])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
