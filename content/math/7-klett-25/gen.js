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
  // Урок 25 „Формулата (a + b)(a − b) = a² − b²“ (Опитай сам — стр. 50)
  function pairAB(lv) {
    if (lv === 1) return Math.random() < 0.7 ? [T(ri(1, 6), "x"), T(ri(1, 9))] : [T(ri(1, 5), pick(["a", "b", "m"])), T(ri(1, 5), pick(["x", "y", "n"]))];
    var u = pick([["a", "b"], ["x", "y"], ["m", "n"]]), r = Math.random();
    if (r < 0.25) return [T(pick([0.5, 0.7, 0.3, 0.2]), u[0]), T(1, u[1] + "2")];
    if (r < 0.5) return [T(ri(2, 7), u[0] + "2"), T(ri(1, 9), u[1])];
    return [T(ri(2, 7), u[0]), T(ri(2, 9), u[1] + pick(["", "2"]))];
  }
  function ftext(f) { return Math.random() < 0.5 ? f.text : bin(f.A, sc(f.B, -1)) + bin(f.A, f.B); }
  function steps25(f) { return [S("Коя формула пасва?", "(a + b)(a − b) = a² − b²", "Едната скоба е сбор, другата — разлика на същите два члена."),
    S("Кое е a и кое е b?", "a = " + m1(f.A) + ",  b = " + m1(A.abs1(f.B)), ""), S("Повдигни всеки на квадрат.", "a² = " + str(pw(f.A, 2)) + ",  b² = " + str(pw(f.B, 2)), "Повдига се и коефициентът: (3x)² = 9x²."),
    S("Запиши разликата.", str(f.exp), "Първият на квадрат минус вторият на квадрат.")]; }
  // 1. Кой е резултатът?
  function genRecog(lv) {
    var p = pairAB(lv), f = F("dif", p[0], p[1]), q = ftext(f);
    return Q(q, q + " = ?", str(f.exp), f.bad.map(str).concat([str(add(pw(p[0], 2), sc(pw(p[1], 2), -1), sc(mul(p[0], p[1]), 2)))]),
      q + " = " + pq(p[0]) + "² " + M + " " + pq(p[1]) + "² = " + str(f.exp) + ".", { ask: "Избери резултата.", wrong: "Не е това. Квадрат на първия МИНУС квадрат на втория — без среден член.", steps: steps25(f) });
  }
  // 2. Попълни
  function genFill(lv) {
    var p = pairAB(lv), f = F("dif", p[0], p[1]), q = ftext(f);
    return cf(f.exp, tplP(f.exp), { key: q, q: q + " = ?", why: q + " = " + str(f.exp) + ".", hints: ["(a + b)(a − b) = a² − b², a = " + m1(p[0]) + ", b = " + m1(p[1]) + ".", "Повдигни и коефициента: (" + m1(p[0]) + ")² = " + str(pw(p[0], 2)) + "."], steps: steps25(f) });
  }
  // 3. Пресметни по рационален начин
  function genCalc(lv) {
    var c, d;
    if (lv === 1) { c = pick([20, 30, 40, 50, 60, 70, 80, 90, 100]); d = ri(1, 4); }
    else { var r = ri(0, 2); if (r === 0) { c = pick([100, 1000]); d = ri(1, 5); } else if (r === 1) { c = ri(2, 9); d = pick([0.1, 0.2, 0.3]); } else { c = pick([200, 300, 500]); d = ri(1, 4); } }
    var a = A.fix(c + d), b = A.fix(c - d), res = A.fix(c * c - d * d), q = Math.random() < 0.5 ? num(a) + " · " + num(b) : num(b) + " · " + num(a);
    return { key: q, q: q, ask: "Пресметни с формулата.", fields: [{ label: "=", val: res, wide: true }], check: false, noEqCheck: true,
      why: q + " = (" + num(c) + " + " + num(d) + ")(" + num(c) + " " + M + " " + num(d) + ") = " + num(c) + "² " + M + " " + num(d) + "² = " + num(c * c) + " " + M + " " + num(A.fix(d * d)) + " = " + num(res) + ".",
      hints: ["Двете числа са на еднакво разстояние от " + num(c) + ".", "(" + num(c) + " + " + num(d) + ")(" + num(c) + " " + M + " " + num(d) + ") = " + num(c) + "² " + M + " " + num(d) + "²"],
      steps: [S("Около кое кръгло число са двете?", num(a) + " = " + num(c) + " + " + num(d) + ",  " + num(b) + " = " + num(c) + " " + M + " " + num(d), "Търсим число по средата."),
        S("Коя формула?", "(" + num(c) + " + " + num(d) + ")(" + num(c) + " " + M + " " + num(d) + ") = " + num(c) + "² " + M + " " + num(d) + "²", "Сбор по разлика."), S("Пресметни.", num(c * c) + " " + M + " " + num(A.fix(d * d)) + " = " + num(res), "")] };
  }
  // изрази за опростяване (карти 4 и 5)
  function parts25(lv) {
    var x = T(1, "x"), r = ri(0, lv === 1 ? 2 : 3), a = ri(1, 6), b = ri(1, 6), k = ri(2, 5);
    if (r === 0) return [{ s: 1, f: { text: m1(T(k, "x2")), exp: T(k, "x2"), plain: 1 } }, { s: -1, f: F("dif", x, T(a)) }];
    if (r === 1) return [{ s: 1, f: F("dif", x, T(a)) }, { s: pick([1, -1]), f: F("dif", T(b), T(-1, "x")) }];
    if (r === 2) return [{ s: 1, f: F("dif", T(lv === 1 ? 1 : ri(2, 3), "x"), T(a)) }, { s: -1, f: F("sq", x, T(-b)) }];
    return [{ s: 1, k: T(k), f: F("dif", T(ri(1, 3), "x"), T(a)) }, { s: -1, f: F("dif", T(ri(2, 3), "x"), T(-b)) }];
  }
  // 4. Хвани грешката
  function genCatch(lv) { var c = A.chain(parts25(lv)); return lines(c); }
  // 5. Опрости
  function genSimp(lv) {
    var P = parts25(lv), v = A.value(P), q = A.expr(P), tpl = ["x2", "x1", ""];
    var c = A.chain(P, "none");
    return cf(v, tpl, { key: q, q: q + " = ?", why: c.lines.join(" ").replace(/ = =/g, " ="),
      hints: ["Разкрий всяко произведение по формулата.", "Минус пред скобата сменя знака на всички членове в нея."],
      steps: [S("Разкрий произведенията по формулите.", c.lines[1].slice(2), "(a + b)(a − b) = a² − b²."), S("Махни скобите.", c.lines[2].slice(2), "Минус пред скобата сменя всички знаци в нея."), S("Събери подобните.", c.lines[3].slice(2), "")] });
  }

  var MG = { genRecog: genRecog, genFill: genFill, genCalc: genCalc, genCatch: genCatch, genSimp: genSimp, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 25", title: "Формулата (a + b)(a − b) = a² − b²", color: "#D0461F",
    introRule: "Произведението на сбор и разлика на два израза е равно на <b>разликата от квадратите им</b>: (a + b)(a − b) = a² − b². Среден член няма. Повдигаш и коефициента: (3x)² = 9x².",
    levels: [["основно", "(3x + 5)(3x − 5), 37 · 43, кратки изрази"], ["като в учебника", "две променливи, степени, дробни коефициенти, 1002 · 998"]],
    cards: [
      { title: "Кой е резултатът?", n: 4, kind: "quiz", gen: "genRecog", rule: "(a + b)(a − b) = a² − b². Редът на скобите няма значение." },
      { title: "Попълни", n: 4, kind: "inputs", gen: "genFill", rule: "Квадрат на първия, минус квадрат на втория. Знака пиши в кутийката." },
      { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genCalc", rule: "37 · 43 = (40 − 3)(40 + 3) = 1600 − 9 = 1591." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Внимавай за: (a − b)² ≠ a² − b²; минус пред скоба сменя ВСИЧКИ знаци в нея." },
      { title: "Опрости", n: 3, kind: "inputs", gen: "genSimp", rule: "Разкрий по формулите, махни скобите, събери подобните." }
    ],
    printLead: "Пресметни или опрости.",
    print: printFrom([genRecog, genFill, genCalc, genSimp])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
