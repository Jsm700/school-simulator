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
  // Урок 32 „Разлагане чрез формулите за съкратено умножение“ (стр. 60–61)
  function pair(lv, cube) {
    var u = pick([["x", ""], ["a", ""], ["a", "b"], ["x", "y"], ["m", "n"]]);
    if (lv === 1) return Math.random() < 0.6 ? [T(cube ? pick([1, 1, 2]) : ri(1, 5), u[0]), T(ri(1, cube ? 4 : 9))] : [T(cube ? 1 : ri(1, 3), u[0]), T(ri(1, cube ? 2 : 4), u[1] || "y")];
    var r = Math.random();
    if (r < 0.4) return [T(ri(2, cube ? 3 : 7), u[0] + (cube ? "" : "2")), T(ri(1, cube ? 3 : 9), u[1] || "y")];
    return [T(ri(1, cube ? 3 : 9), u[0]), T(ri(1, cube ? 4 : 9), (u[1] || "y") + (cube ? "" : pick(["", "2"])))];
  }
  function sq(m) { return pq(m) + "²"; }
  // 1. Разлика от квадрати
  function genDif(lv) {
    var p = pair(lv), a = p[0], b = p[1], e = sub(pw(a, 2), pw(b, 2)), right, wrong, q, why;
    if (lv === 2 && Math.random() < 0.4) { var c = ri(2, 9), sB = pick([1, -1]), xs = bin(T(1, "a"), T(sB, "b")); q = c * c + " " + M + " " + xs + "²";
      var o1 = sB > 0 ? " " + M + " b" : " + b", o2 = sB > 0 ? " + b" : " " + M + " b";
      right = "(" + c + " " + M + " a" + o1 + ")(" + c + " + a" + o2 + ")"; wrong = ["(" + c + " " + M + " a" + o2 + ")(" + c + " + a" + o2 + ")", "(" + c + " " + M + " a" + o1 + ")²", "(" + c * c + " " + M + " a" + o1 + ")(" + c * c + " + a" + o2 + ")"];
      why = q + " = " + c + "² " + M + " " + xs + "² = (" + c + " " + M + " " + xs + ")(" + c + " + " + xs + ") = " + right + ". Минусът пред скобата сменя и двата знака.";
      return Q(q, q, right, wrong, why, { ask: "Разложи на множители.", wrong: "Не е това. a² − b² = (a − b)(a + b), където b е цялата скоба. Внимавай с минуса пред нея.", steps: [S("Какво е a и какво е b?", "a = " + c + ",  b = " + xs, ""), S("Приложи формулата.", "(" + c + " " + M + " " + xs + ")(" + c + " + " + xs + ")", "a² − b² = (a − b)(a + b)"), S("Махни вътрешните скоби.", right, "Минус пред скоба сменя всички знаци в нея.")] }); }
    q = str(e); right = bin(a, sc(b, -1)) + bin(a, b);
    wrong = [bin(a, sc(b, -1)) + "²", "(" + str(pw(a, 2)) + " " + M + " " + m1(b) + ")(" + str(pw(a, 2)) + " + " + m1(b) + ")", bin(a, b) + "²"];
    if (Math.abs(a[0].c) > 1) wrong[1] = bin(T(a[0].c * a[0].c, A.vkey(a[0].v)), sc(b, -1)) + bin(T(a[0].c * a[0].c, A.vkey(a[0].v)), b);
    why = q + " = " + sq(a) + " " + M + " " + sq(b) + " = " + right + ".";
    return Q(q, q, right, wrong, why, { ask: "Разложи на множители.", wrong: "Не е това. Запиши двата члена като квадрати: " + sq(a) + " " + M + " " + sq(b) + ".",
      steps: [S("Запиши всеки член като квадрат.", sq(a) + " " + M + " " + sq(b), "Корен от коефициента, половината от степента."), S("Приложи a² − b² = (a − b)(a + b).", right, "")] });
  }
  // 2. Точен квадрат
  function genSq(lv) {
    var p = pair(lv), a = p[0], b = sc(p[1], pick([1, -1])), e = pw(add(a, b), 2), q = str(e), right = bin(a, b) + "²";
    var wrong = [bin(a, sc(b, -1)) + "²", bin(a, b) + bin(a, sc(b, -1)), bin(a, sc(b, 2)) + "²", bin(pw(a, 2), b) + "²"];
    var mid = sc(mul(a, b), 2);
    return Q(q, q, right, shuffle(wrong), q + " = " + sq(a) + (b[0].c < 0 ? " − " : " + ") + "2 · " + m1(a) + " · " + m1(A.abs1(b)) + " + " + sq(A.abs1(b)) + " = " + right + ".",
      { ask: "Представи като квадрат на двучлен.", wrong: "Не е това. Намери a и b от крайните членове и провери дали средният е ±2ab.",
        steps: [S("Кои са a² и b²?", "a = " + m1(a) + ",  b = " + m1(A.abs1(b)), "Корен от първия и от последния член."), S("Средният член 2ab ли е?", "2 · " + m1(a) + " · " + m1(A.abs1(b)) + " = " + m1(A.abs1(mid)) + " ✓", "Знакът му казва дали е сбор или разлика."), S("Запиши квадрата.", right, "")] });
  }
  // 3. Кубове
  function genCubes(lv) {
    var p = pair(lv, true), a = p[0], b = sc(p[1], pick([1, -1])), cubeBin = lv === 2 && Math.random() < 0.35;
    if (cubeBin) { var e3 = pw(add(a, b), 3), q3 = str(e3), r3 = bin(a, b) + "³";
      return Q(q3, q3, r3, [bin(a, sc(b, -1)) + "³", bin(a, b) + "(" + A.raw([pw(a, 2)[0], mul(a, sc(b, -1))[0], pw(b, 2)[0]]) + ")", bin(a, b) + "²"], q3 + " е куб на двучлен: " + r3 + ".",
        { ask: "Разложи на множители.", wrong: "Не е това. Четири члена с коефициенти 1, 3, 3, 1 → куб на двучлен.", steps: [S("Колко члена има?", "четири: a³, 3a²b, 3ab², b³", ""), S("Кое е a и кое е b?", "a = " + m1(a) + ",  b = " + m1(b), ""), S("Значи:", r3, "")] }); }
    var e = add(pw(a, 3), pw(b, 3)), q = str(e), inc = A.raw([pw(a, 2)[0], mul(a, sc(b, -1))[0], pw(b, 2)[0]]), right = bin(a, b) + "(" + inc + ")";
    var full = A.raw([pw(a, 2)[0], sc(mul(a, sc(b, -1)), 2)[0], pw(b, 2)[0]]), same = A.raw([pw(a, 2)[0], mul(a, b)[0], pw(b, 2)[0]]);
    return Q(q, q, right, [bin(a, b) + "(" + same + ")", bin(a, b) + "(" + full + ")", bin(a, b) + "³"], q + " = (" + m1(a) + ")³ " + (b[0].c < 0 ? M : "+") + " (" + m1(A.abs1(b)) + ")³ = " + right + ".",
      { ask: "Разложи на множители.", wrong: "Не е това. a³ ± b³ = (a ± b)(a² ∓ ab + b²) — в средата е ab, със знак, обратен на първата скоба.",
        steps: [S("Запиши като кубове.", pq(a) + "³ " + (b[0].c < 0 ? M : "+") + " " + pq(A.abs1(b)) + "³", "8 = 2³, 27 = 3³, 64 = 4³, 125 = 5³."), S("Приложи формулата.", right, b[0].c < 0 ? "a³ − b³ = (a − b)(a² + ab + b²)" : "a³ + b³ = (a + b)(a² − ab + b²)")] });
  }
  // 4. Пресметни умно
  function genCalc(lv) {
    var r = ri(0, lv === 1 ? 1 : 2), q, res, why, h;
    if (r === 0) { var s = 10 * ri(3, 99), d = 2 * ri(1, 30), a = (s + d) / 2, b = (s - d) / 2; if (b <= 0) return genCalc(lv); q = a + "² " + M + " " + b + "²"; res = a * a - b * b; why = q + " = (" + a + " " + M + " " + b + ")(" + a + " + " + b + ") = " + (a - b) + " · " + (a + b) + " = " + res + "."; h = "a² − b² = (a − b)(a + b)"; }
    else if (r === 1) { var a1 = ri(30, 99), b1 = a1 - 10 * ri(1, 5); if (Math.random() < 0.5) b1 = 10 * ri(2, 6) - a1; if (b1 <= 0 || b1 === a1) return genCalc(lv); var sgn1 = a1 - b1 > 0 && Math.random() < 0.5;
      if (sgn1) { q = a1 + "² " + M + " 2 · " + a1 + " · " + b1 + " + " + b1 + "²"; res = (a1 - b1) * (a1 - b1); why = q + " = (" + a1 + " " + M + " " + b1 + ")² = " + (a1 - b1) + "² = " + res + "."; h = "a² − 2ab + b² = (a − b)²"; }
      else { q = a1 + "² + 2 · " + a1 + " · " + b1 + " + " + b1 + "²"; res = (a1 + b1) * (a1 + b1); why = q + " = (" + a1 + " + " + b1 + ")² = " + (a1 + b1) + "² = " + res + "."; h = "a² + 2ab + b² = (a + b)²"; } }
    else { var c = ri(2, 9), x = c + pick([0.1, 0.2, 0.5]), y = c - pick([0.1, 0.2, 0.5]); x = A.fix(x); y = A.fix(y); q = num(x) + "² " + M + " " + num(y) + "²"; res = A.fix(x * x - y * y); why = q + " = (" + num(x) + " " + M + " " + num(y) + ")(" + num(x) + " + " + num(y) + ") = " + num(A.fix(x - y)) + " · " + num(A.fix(x + y)) + " = " + num(res) + "."; h = "a² − b² = (a − b)(a + b)"; }
    return { key: q, q: q, ask: "Пресметни, като разложиш.", fields: [{ label: "=", val: res, wide: true }], check: false, noEqCheck: true, why: why, hints: [h], steps: [S("Коя формула?", h, ""), S("Пресметни.", why, "")] };
  }
  // 5. Допълни до точен квадрат
  function genMiss(lv) {
    var p = pair(lv), a = p[0], b = sc(p[1], pick([1, -1])), e = pw(add(a, b), 2), r = Math.random(), q, f, why;
    if (r < 0.5) { q = A.raw([e[0], e[1]]) + " + m"; f = [{ label: "m =", val: e[2].c, after: A.vstr(e[2].v) }]; why = q.replace(" + m", "") + " = " + sq(a) + (b[0].c < 0 ? " − " : " + ") + "2 · " + m1(a) + " · " + m1(A.abs1(b)) + " → липсва " + sq(A.abs1(b)) + " = " + m1([e[2]]) + ". Тогава изразът е " + bin(a, b) + "²."; }
    else { q = A.mt(e[0], true) + " + m" + (A.vstr(e[1].v) ? "·" + A.vstr(e[1].v) : "") + A.mt(e[2], false); f = [{ label: "m =", val: e[1].c }];
      why = "Средният член е ±2ab = ±2 · " + m1(a) + " · " + m1(A.abs1(b)) + ". За " + bin(a, b) + "²: m = " + num(e[1].c) + " (за " + bin(a, sc(b, -1)) + "²: m = " + num(-e[1].c) + ")."; }
    return { key: q, q: q, ask: r < 0.5 ? "За каква стойност на m изразът е квадрат на двучлен?" : "Намери m, за да е изразът квадрат на двучлен (" + (b[0].c < 0 ? "отрицателно" : "положително") + " m).", fields: f, check: false, noEqCheck: true, why: why,
      hints: ["a² ± 2ab + b²: намери a от първия член.", r < 0.5 ? "От средния член: 2ab → b." : "2ab — удвоеното произведение."],
      steps: [S("Кое е a?", "a = " + m1(a), "Корен от първия член."), S("Кое е b?", "b = " + m1(A.abs1(b)), r < 0.5 ? "Средният член е 2 · a · b." : "Корен от последния член."), S("Липсващото:", why, "")] };
  }

  var MG = { genDif: genDif, genSq: genSq, genCubes: genCubes, genCalc: genCalc, genMiss: genMiss, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 32", title: "Разлагане чрез формулите за съкратено умножение", color: "#D0461F",
    introRule: "Формулите отдясно наляво: <b>a² − b² = (a − b)(a + b)</b>;  <b>a² ± 2ab + b² = (a ± b)²</b>;  <b>a³ ± b³ = (a ± b)(a² ∓ ab + b²)</b>;  <b>a³ ± 3a²b + 3ab² ± b³ = (a ± b)³</b>.",
    levels: [["основно", "x² − 16, x² + 10x + 25, x³ − 8, 749² − 251²"], ["като в учебника", "степени, две букви, 49 − (a + b)², куб на двучлен, десетични"]],
    cards: [
      { title: "Разлика от квадрати", n: 4, kind: "quiz", gen: "genDif", rule: "Запиши двата члена като квадрати: 4a² − 25 = (2a)² − 5² = (2a − 5)(2a + 5)." },
      { title: "Точен квадрат", n: 3, kind: "quiz", gen: "genSq", rule: "Крайните членове са a² и b²; средният трябва да е ±2ab." },
      { title: "Кубове", n: 3, kind: "quiz", gen: "genCubes", rule: "x³ − 8 = x³ − 2³ = (x − 2)(x² + 2x + 4).", rule2: "Два члена — сбор или разлика от кубове. Четири члена 1, 3, 3, 1 — куб на двучлен." },
      { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genCalc", rule: "749² − 251² = (749 − 251)(749 + 251) = 498 · 1000." },
      { title: "Допълни до квадрат", n: 3, kind: "inputs", gen: "genMiss", rule: "4a² − 12ax + m = (2a)² − 2 · 2a · 3x + m → m = (3x)² = 9x²." }
    ],
    printLead: "Разложи на множители или пресметни.",
    print: printFrom([genDif, genSq, genCubes, genCalc, genMiss])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
