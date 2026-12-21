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
  // Урок 28 „Формулата a³ ± b³ = (a ± b)(a² ∓ ab + b²)“ (стр. 54–55)
  function pair(lv) {
    var s = pick([1, -1]);
    if (lv === 1) return Math.random() < 0.7 ? [T(pick([1, 1, 2, 3]), "x"), T(s * ri(1, 4))] : [T(1, pick(["a", "m"])), T(s, pick(["b", "n"]))];
    var u = pick([["a", "b"], ["x", "y"], ["m", "n"]]), r = Math.random();
    if (r < 0.4) return [T(ri(1, 4), u[0]), T(s * ri(1, 3), u[1])];
    if (r < 0.7) return [T(1, u[0] + "2"), T(s * ri(1, 3))];
    return [T(ri(2, 5), u[0]), T(s * ri(1, 4))];
  }
  function sqText(a, b) { return A.raw([pw(a, 2)[0], mul(a, sc(b, -1))[0], pw(b, 2)[0]]); } // непълният квадрат при (a + b) — b със знака
  function name(b) { return b[0].c < 0 ? "разлика от кубове" : "сбор от кубове"; }
  function stepsCub(f) { var a = f.A, b = A.abs1(f.B), mn = f.B[0].c < 0;
    return [S("Как изглежда втората скоба?", sqText(a, f.B), "Това е „непълен квадрат“: a², ab и b² — средният член е ab, не 2ab, със знак, обратен на първата скоба."),
      S("Коя формула пасва?", f.rule, ""), S("Кое е a и кое е b?", "a = " + m1(a) + ",  b = " + m1(b), ""),
      S("Повдигни на трета.", "a³ = " + str(pw(a, 3)) + ",  b³ = " + str(pw(b, 3)), ""), S("Резултатът.", str(f.exp), mn ? "Разлика — минус." : "Сбор — плюс.")]; }
  // 1. Кой е резултатът?
  function genRecog(lv) {
    var p = pair(lv), f = F("cub", p[0], p[1]);
    var wrong = f.bad.map(str).concat([str(add(pw(p[0], 3), sc(p[1], p[1][0].c < 0 ? -1 : 1))).replace(/^/, "")]);
    if (Math.abs(p[1][0].c) === 1 && !A.vstr(p[1][0].v)) wrong = f.bad.map(str).concat([str(add(pw(p[0], 3), sc(pw(p[1], 2), 1)))]);
    return Q(f.text, f.text + " = ?", str(f.exp), shuffle(wrong), "Втората скоба е непълният квадрат, значи " + f.text + " = " + str(f.exp) + " (" + name(p[1]) + ").",
      { ask: "Избери резултата.", wrong: "Не е това. Скоба по непълен квадрат дава само два члена: a³ и b³.", steps: stepsCub(f) });
  }
  // 2. Коя е втората скоба?
  function genSecond(lv) {
    var p = pair(lv), f = F("cub", p[0], p[1]), a = p[0], b = p[1], right = sqText(a, b);
    var full = A.raw([pw(a, 2)[0], sc(mul(a, b), 2)[0], pw(b, 2)[0]]), sameSign = A.raw([pw(a, 2)[0], mul(a, b)[0], pw(b, 2)[0]]), dbl = A.raw([pw(a, 2)[0], sc(mul(a, sc(b, -1)), 2)[0], pw(b, 2)[0]]);
    var tgt = str(f.exp), q = bin(a, b) + "( ? ) = " + tgt;
    return Q("s" + q, q, "(" + right + ")", ["(" + sameSign + ")", "(" + full + ")", "(" + dbl + ")"],
      tgt + " = " + f.text + ". Средният член е " + m1(A.abs1(mul(a, b))) + " със знак, обратен на знака в първата скоба.",
      { ask: "Какво трябва да е в скобата?", wrong: "Не е това. Непълен квадрат: a² " + (b[0].c < 0 ? "+" : M) + " ab + b² — средният член е ab, не 2ab, а знакът е обратен.", steps: stepsCub(f) });
  }
  // 3. Попълни
  function genFill(lv) {
    var p = pair(lv), f = F("cub", p[0], p[1]);
    return cf(f.exp, tplP(f.exp), { key: f.text, q: f.text + " = ?", why: f.text + " = " + str(f.exp) + ".", hints: [f.rule, "a = " + m1(p[0]) + ", b = " + m1(A.abs1(p[1])) + ". Повдигни на трета и коефициента."], steps: stepsCub(f) });
  }
  // изрази за опростяване
  function parts28(lv) {
    var x = T(1, "x"), a = nz(-3, 3), b = nz(-3, 3), r = ri(0, lv === 1 ? 1 : 3);
    if (r === 0) return [{ s: 1, f: F("cub", x, T(a)) }, { s: -1, f: { text: "x³", exp: T(1, "x3"), plain: 1 } }];
    if (r === 1) return [{ s: 1, f: F("cub", x, T(a)) }, { s: -1, k: x, f: F("sq", x, T(b)) }];
    if (r === 2) return [{ s: 1, f: F("cube", x, T(a)) }, { s: -1, f: F("cub", x, T(b)) }];
    return [{ s: 1, f: F("cub", T(2, "x"), T(a)) }, { s: -1, k: T(2, "x"), f: F("dif", T(2, "x"), T(Math.abs(b))) }];
  }
  function genCatch(lv) { return lines(A.chain(parts28(lv))); }
  function genSimp(lv) {
    var P = parts28(lv), v = A.value(P), q = A.expr(P), c = A.chain(P, "none");
    return cf(v, ["x3", "x2", "x1", ""], { key: q, q: q + " = ?", why: c.lines.join(" ").replace(/ = =/g, " ="),
      hints: ["(a ± b)(a² ∓ ab + b²) = a³ ± b³", "Минус пред скобата сменя знака на всички членове в нея."],
      steps: [S("Разкрий по формулите.", c.lines[1].slice(2), ""), S("Махни скобите.", c.lines[2].slice(2), "Минус пред скобата сменя всички знаци."), S("Събери подобните.", c.lines[3].slice(2), "")] });
  }

  var MG = { genRecog: genRecog, genSecond: genSecond, genFill: genFill, genCatch: genCatch, genSimp: genSimp, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 28", title: "Формулата a³ ± b³ = (a ± b)(a² ∓ ab + b²)", color: "#D0461F",
    introRule: "<b>a³ − b³ = (a − b)(a² + ab + b²)</b>,  <b>a³ + b³ = (a + b)(a² − ab + b²)</b>. Втората скоба е <b>непълен квадрат</b>: средният член е ab (не 2ab), със знак, обратен на първата скоба.",
    levels: [["основно", "(x − 2)(x² + 2x + 4), (2a + 1)(4a² − 2a + 1)"], ["като в учебника", "две променливи, степени, по-големи коефициенти"]],
    cards: [
      { title: "Кой е резултатът?", n: 4, kind: "quiz", gen: "genRecog", rule: "Ако втората скоба е непълният квадрат — резултатът е само a³ ± b³." },
      { title: "Коя е втората скоба?", n: 3, kind: "quiz", gen: "genSecond", rule: "a² ∓ ab + b²: знакът в средата е обратен на този в първата скоба." },
      { title: "Попълни", n: 3, kind: "inputs", gen: "genFill", rule: "Повдигни a и b на трета, сложи знака от първата скоба." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Внимавай за: (a − b)(a² + ab + b²) ≠ (a − b)³; знакът; минус пред скоба." },
      { title: "Опрости", n: 3, kind: "inputs", gen: "genSimp", rule: "Разкрий по формулите, махни скобите, събери подобните." }
    ],
    printLead: "Пресметни или опрости.",
    print: printFrom([genRecog, genSecond, genFill, genSimp])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
