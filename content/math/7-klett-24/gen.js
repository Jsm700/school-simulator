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
  // Урок 24 „Формулата (a ± b)² = a² ± 2ab + b²“ (стр. 47–48)
  function pair(lv) {
    var s = pick([1, -1]);
    if (lv === 1) return Math.random() < 0.7 ? [T(ri(1, 5), "x"), T(s * ri(1, 9))] : [T(ri(1, 3), "a"), T(s * ri(1, 3), "b")];
    var u = pick([["a", "b"], ["x", "y"], ["m", "n"]]), r = Math.random();
    if (r < 0.3) return [T(ri(2, 5), u[0] + "2"), T(s * ri(1, 4), u[1])];
    if (r < 0.55) return [T(pick([0.5, 0.3, 0.2]), u[0]), T(s * ri(1, 5), u[1])];
    if (r < 0.75) return [T(ri(2, 3), u[0] + "3"), T(s * ri(1, 3), u[0] + u[1] + "2")];
    return [T(ri(2, 9), u[0]), T(s * ri(2, 9), u[1])];
  }
  function stepsSq(f) { var a = f.A, b = A.abs1(f.B), mn = f.B[0].c < 0;
    return [S("Коя формула?", f.rule, "Квадратът на двучлен има ТРИ члена — не забравяй удвоеното произведение."), S("Кое е a и кое е b?", "a = " + m1(a) + ",  b = " + m1(b), ""),
      S("Пресметни трите члена.", "a² = " + str(pw(a, 2)) + ";  2ab = 2 · " + m1(a) + " · " + m1(b) + " = " + str(sc(mul(a, b), 2)) + ";  b² = " + str(pw(b, 2)), "Повдигаш и коефициента: (3a)² = 9a²."), S("Сглоби със знаците.", str(f.exp), mn ? "При разлика средният член е с минус." : "")]; }
  // 1. Кой е резултатът?
  function genRecog(lv) {
    var p = pair(lv), f = F("sq", p[0], p[1]);
    return Q(f.text, f.text + " = ?", str(f.exp), shuffle(f.bad.map(str).concat([str(add(pw(p[0], 2), sc(mul(p[0], p[1]), -2), pw(p[1], 2)))])), f.text + " = " + str(f.exp) + ".",
      { ask: "Избери резултата.", wrong: "Не е това. Три члена: a², 2ab и b². (a ± b)² ≠ a² ± b².", steps: stepsSq(f) });
  }
  // 2. Попълни
  function genFill(lv) {
    var p = pair(lv), f = F("sq", p[0], p[1]);
    return cf(f.exp, tplP(f.exp), { key: f.text, q: f.text + " = ?", why: f.text + " = " + str(f.exp) + ".", hints: [f.rule, "a = " + m1(p[0]) + ", b = " + m1(A.abs1(p[1])) + "."], steps: stepsSq(f) });
  }
  // 3. Пресметни умно
  function genCalc(lv) {
    var c, d;
    if (lv === 1) { c = pick([20, 30, 40, 50, 60, 70, 80, 100]); d = pick([-2, -1, 1, 2]); } else { var r = ri(0, 2); if (r === 0) { c = pick([100, 300, 2000]); d = pick([-1, 1, 2]); } else if (r === 1) { c = pick([20, 10, 5]); d = pick([0.2, 0.1, -0.1, 0.3]); } else { c = pick([50, 60, 70]); d = pick([-3, -1, 3]); } }
    var n = A.fix(c + d), res = A.fix(n * n), s = d < 0 ? M : "+", ad = Math.abs(d), q = num(n) + "²";
    return { key: q, q: q, ask: "Пресметни с формулата.", fields: [{ label: "=", val: res, wide: true }], check: false, noEqCheck: true,
      why: q + " = (" + c + " " + s + " " + num(ad) + ")² = " + grp(c * c) + " " + s + " " + num(A.fix(2 * c * ad)) + " + " + num(A.fix(ad * ad)) + " = " + num(res).replace(/\B(?=(\d{3})+(?!\d))/g, " ") + ".",
      hints: [num(n) + " = " + c + " " + s + " " + num(ad), "(a " + s + " b)² = a² " + s + " 2ab + b²"],
      steps: [S("Как да го запишем с кръгло число?", num(n) + " = " + c + " " + s + " " + num(ad), ""), S("Приложи формулата.", grp(c * c) + " " + s + " 2 · " + c + " · " + num(ad) + " + " + num(ad) + "²", ""), S("Пресметни.", num(res), "")] };
  }
  // 4. Замени ∗
  function genStar(lv) {
    var p = pair(1), a = p[0], b = p[1], e = pw(add(a, b), 2), two = lv === 2 && Math.random() < 0.6;
    if (two) { var q = "(∗ " + (b[0].c < 0 ? M : "+") + " ∗)² = " + str(e);
      return { key: q, q: q, ask: "Замени звездичките с едночлени (положителни).", fields: [{ label: "1-ва ∗ =", val: a[0].c, after: A.vstr(a[0].v) }, { label: "2-ра ∗ =", val: Math.abs(b[0].c), after: A.vstr(b[0].v) }], check: false, noEqCheck: true,
        why: str([e[0]]) + " = " + pq(a) + "², " + m1([e[e.length - 1]]) + " = " + pq(A.abs1(b)) + "², проверка: 2 · " + m1(a) + " · " + m1(A.abs1(b)) + " = " + m1(A.abs1(sc(mul(a, b), 2))) + " ✓.", hints: ["Първият член отдясно е квадратът на първата ∗.", "Последният член е квадратът на втората ∗."],
        steps: [S("Кое на квадрат дава първия член?", m1(a), ""), S("Кое на квадрат дава последния член?", m1(A.abs1(b)), ""), S("Провери средния: 2ab.", m1(A.abs1(sc(mul(a, b), 2))), "")] }; }
    var q2 = "(" + m1(a) + " " + (b[0].c < 0 ? M : "+") + " ∗)² = " + str(e);
    return { key: q2, q: q2, ask: "С какъв едночлен да заменим ∗ (положителен)?", fields: [{ label: "∗ =", val: Math.abs(b[0].c), after: A.vstr(b[0].v) }], check: false, noEqCheck: true,
      why: "Последният член " + m1([e[e.length - 1]]) + " = " + pq(A.abs1(b)) + "². Проверка: 2 · " + m1(a) + " · " + m1(A.abs1(b)) + " = " + m1(A.abs1(sc(mul(a, b), 2))) + " ✓.", hints: ["Последният член е ∗².", "Провери средния член: 2 · " + m1(a) + " · ∗."],
      steps: [S("Кое на квадрат дава последния член?", m1(A.abs1(b)), ""), S("Провери средния: 2 · " + m1(a) + " · ∗.", m1(A.abs1(sc(mul(a, b), 2))) + " ✓", "")] };
  }
  // 5. Хвани грешката
  function parts24(lv) {
    var x = T(1, "x"), a = nz(-6, 6), r = ri(0, lv === 1 ? 1 : 2), k = ri(2, 5);
    if (r === 0) return [{ s: 1, f: F("sq", x, T(a)) }, { s: -1, f: { text: m1(T(2 * a, "x")), exp: T(2 * a, "x"), plain: 1 } }];
    if (r === 1) return [{ s: 1, f: F("sq", T(2, "x"), T(a)) }, { s: -1, k: x, f: { text: "(4x + " + k + ")", exp: add(T(4, "x"), T(k)) } }];
    return [{ s: 1, f: F("sq", T(ri(2, 3), "x"), T(a)) }, { s: -1, f: F("sq", x, T(nz(-4, 4))) }];
  }
  function genCatch(lv) { return lines(A.chain(parts24(lv))); }

  var MG = { genRecog: genRecog, genFill: genFill, genCalc: genCalc, genStar: genStar, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 24", title: "Формулата (a ± b)² = a² ± 2ab + b²", color: "#D0461F",
    introRule: "<b>(a + b)² = a² + 2ab + b²</b>,  <b>(a − b)² = a² − 2ab + b²</b>. Три члена: квадрат на първия, <b>удвоеното произведение</b>, квадрат на втория. (a ± b)² ≠ a² ± b².",
    levels: [["основно", "(x + 5)², (2a − 3b)², 102², 59²"], ["като в учебника", "степени, десетични коефициенти, две звездички"]],
    cards: [
      { title: "Кой е резултатът?", n: 4, kind: "quiz", gen: "genRecog", rule: "Три члена: a², 2ab, b². Средният е със знака на скобата." },
      { title: "Попълни", n: 3, kind: "inputs", gen: "genFill", rule: "Повдигни и коефициентите: (3a)² = 9a². Знака пиши в кутийката." },
      { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genCalc", rule: "59² = (60 − 1)² = 3600 − 120 + 1 = 3481." },
      { title: "Замени ∗", n: 3, kind: "inputs", gen: "genStar", rule: "Крайните членове са квадрати; средният — удвоеното произведение." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Най-честата грешка: (a − b)² = a² − b² — липсва 2ab." }
    ],
    printLead: "Пресметни или опрости.",
    print: printFrom([genRecog, genFill, genCalc, genStar])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
