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
  // Урок 27 „Формулата (a ± b)³ = a³ ± 3a²b + 3ab² ± b³“ (стр. 52–53)
  function pair(lv) {
    var s = pick([1, -1]);
    if (lv === 1) return Math.random() < 0.7 ? [T(pick([1, 1, 2, 3]), "x"), T(s * ri(1, 4))] : [T(1, "a"), T(s, "b")];
    var u = pick([["a", "b"], ["x", "y"], ["m", "n"]]), r = Math.random();
    if (r < 0.35) return [T(ri(1, 3), u[0]), T(s * ri(1, 3), u[1])];
    if (r < 0.7) return [T(ri(1, 2), u[0] + "2"), T(s * ri(1, 3), u[1])];
    return [T(ri(2, 5), u[0]), T(s * ri(1, 3))];
  }
  function stepsCube(f) { var a = f.A, b = A.abs1(f.B), mn = f.B[0].c < 0;
    return [S("Коя формула?", f.rule, mn ? "При разлика знаците се редуват: +, −, +, −." : "При сбор всички знаци са +."), S("Кое е a и кое е b?", "a = " + m1(a) + ",  b = " + m1(b), ""),
      S("Пресметни четирите члена.", "a³ = " + str(pw(a, 3)) + ";  3a²b = 3 · " + str(pw(a, 2)) + " · " + m1(b) + " = " + str(sc(mul(pw(a, 2), b), 3)) + ";  3ab² = 3 · " + m1(a) + " · " + str(pw(b, 2)) + " = " + str(sc(mul(a, pw(b, 2)), 3)) + ";  b³ = " + str(pw(b, 3)), "Тройката се умножава по коефициентите."),
      S("Сглоби със знаците.", str(f.exp), "")]; }
  // 1. Кой е резултатът?
  function genRecog(lv) {
    if (lv === 2 && Math.random() < 0.5) return genWhose(lv);
    var p = pair(lv), f = F("cube", p[0], p[1]), flip = add(pw(p[0], 3), sc(sub(f.exp, add(pw(p[0], 3))), -1));
    var wrong = f.bad.map(str).concat([str(flip), str(add(pw(p[0], 3), sc(mul(pw(p[0], 2), p[1]), 3), sc(mul(p[0], pw(p[1], 2)), 3), sc(pw(p[1], 3), p[1][0].c < 0 ? 1 : -1)))]);
    return Q(f.text, f.text + " = ?", str(f.exp), shuffle(wrong), f.text + " = " + str(f.exp) + ".", { ask: "Избери резултата.", wrong: "Не е това. Четири члена: a³, 3a²b, 3ab², b³ — при разлика знаците се редуват.", steps: stepsCube(f) });
  }
  // 2. Попълни
  function genFill(lv) {
    var p = pair(lv), f = F("cube", p[0], p[1]);
    return cf(f.exp, tplP(f.exp), { key: f.text, q: f.text + " = ?", why: f.text + " = " + str(f.exp) + ".", hints: [f.rule, "a = " + m1(p[0]) + ", b = " + m1(A.abs1(p[1])) + ". 3a²b = 3 · " + str(pw(p[0], 2)) + " · " + m1(A.abs1(p[1])) + "."], steps: stepsCube(f) });
  }
  // 3. Пресметни по рационален начин
  function genCalc(lv) {
    var c = lv === 1 ? pick([10, 20, 30, 100]) : pick([100, 200, 1000]), d = lv === 1 ? pick([-1, 1, 2]) : pick([-2, -1, 1, 2]);
    if (c === 10 && d === 2) d = 1;
    var n = c + d, res = n * n * n, s = d < 0 ? M : "+", ad = Math.abs(d), q = n + "³";
    var t1 = c * c * c, t2 = 3 * c * c * ad, t3 = 3 * c * ad * ad, t4 = ad * ad * ad;
    return { key: q, q: q, ask: "Пресметни с формулата за куб.", fields: [{ label: "=", val: res, wide: true }], check: false, noEqCheck: true,
      why: q + " = (" + c + " " + s + " " + ad + ")³ = " + grp(t1) + " " + s + " " + grp(t2) + " + " + grp(t3) + " " + s + " " + t4 + " = " + grp(res) + ".",
      hints: [n + " = " + c + " " + s + " " + ad, "(a " + s + " b)³ = a³ " + s + " 3a²b + 3ab² " + s + " b³"],
      steps: [S("Как да го запишем с кръгло число?", n + " = " + c + " " + s + " " + ad, ""), S("Пресметни четирите члена.", grp(t1) + ";  3 · " + grp(c * c) + " · " + ad + " = " + grp(t2) + ";  3 · " + c + " · " + ad * ad + " = " + grp(t3) + ";  " + t4, "a³, 3a²b, 3ab², b³"),
        S("Сглоби със знаците.", grp(t1) + " " + s + " " + grp(t2) + " + " + grp(t3) + " " + s + " " + t4 + " = " + grp(res), "")] };
  }
  // 4. Чий куб е това?
  function genWhose(lv) {
    var p = pair(lv), f = F("cube", p[0], p[1]), e = f.exp, show = A.raw(e.slice(0, 3)) + "  + …";
    if (lv === 2 && Math.random() < 0.5) show = A.mt(e[0], true) + " + …" + A.mt(e[2], false) + A.mt(e[3], false);
    var B2 = sc(p[1], 2), B3 = sc(p[1], -1), a = m1(p[0]);
    var wrong = [bin(p[0], B2) + "³", bin(p[0], B3) + "³", bin(p[0], p[1]) + "²"];
    return Q("w" + f.text, show, f.text, wrong, "Първият член е (" + a + ")³, вторият е 3 · (" + a + ")² · " + m1(A.abs1(p[1])) + " — значи b = " + m1(A.abs1(p[1])) + ". Целият куб: " + f.text + " = " + str(e) + ".",
      { ask: "Тези членове са от куба на кой двучлен?", wrong: "Не е това. От a³ намери a, после от 3a²b намери b.", steps: [S("Кое е a?", "a³ = " + str(pw(p[0], 3)) + " ⇒ a = " + a, ""), S("Кое е b?", "3a²b = " + str(sc(mul(pw(p[0], 2), p[1]), 3)) + " ⇒ b = " + m1(p[1]), "Дели на 3a²."), S("Кой е кубът?", f.text, "")] });
  }
  // изрази за опростяване
  function parts27(lv) {
    var x = T(1, "x"), a = nz(-3, 3), b = nz(-3, 3), r = ri(0, lv === 1 ? 1 : 3);
    if (r === 0) return [{ s: 1, f: F("cube", x, T(a)) }, { s: -1, f: { text: "x³", exp: T(1, "x3"), plain: 1 } }];
    if (r === 1) return [{ s: 1, f: F("cube", x, T(a)) }, { s: -1, k: x, f: F("sq", x, T(b)) }];
    if (r === 2) return [{ s: 1, f: F("cube", x, T(a)) }, { s: -1, f: F("cube", x, T(b)) }];
    return [{ s: 1, f: F("cube", T(2, "x"), T(a)) }, { s: -1, k: T(ri(2, 4), "x"), f: F("dif", T(2, "x"), T(Math.abs(b))) }];
  }
  function genCatch(lv) { return lines(A.chain(parts27(lv))); }
  function genSimp(lv) {
    var P = parts27(lv), v = A.value(P), q = A.expr(P), c = A.chain(P, "none");
    return cf(v, ["x3", "x2", "x1", ""], { key: q, q: q + " = ?", why: c.lines.join(" ").replace(/ = =/g, " ="),
      hints: ["(a ± b)³ = a³ ± 3a²b + 3ab² ± b³", "Минус пред скобата сменя знака на всички членове в нея."],
      steps: [S("Разкрий по формулите.", c.lines[1].slice(2), ""), S("Махни скобите.", c.lines[2].slice(2), "Минус пред скобата сменя всички знаци."), S("Събери подобните.", c.lines[3].slice(2), "")] });
  }

  var MG = { genRecog: genRecog, genFill: genFill, genCalc: genCalc, genWhose: genWhose, genCatch: genCatch, genSimp: genSimp, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 27", title: "Формулата (a ± b)³ = a³ ± 3a²b + 3ab² ± b³", color: "#D0461F",
    introRule: "<b>(a + b)³ = a³ + 3a²b + 3ab² + b³</b>,  <b>(a − b)³ = a³ − 3a²b + 3ab² − b³</b>. Четири члена; при разлика знаците се редуват +, −, +, −. Тройката се умножава по коефициентите.",
    levels: [["основно", "(x ± 2)³, (2x + 1)³, 99³, 101³"], ["като в учебника", "две променливи, степени, 1002³, допълване до куб"]],
    cards: [
      { title: "Кой е резултатът?", n: 4, kind: "quiz", gen: "genRecog", rule: "Четири члена: a³, 3a²b, 3ab², b³.", rule2: "Четири члена: a³, 3a²b, 3ab², b³. Когато са дадени само част от членовете — от a³ познаваш a, от 3a²b — b." },
      { title: "Попълни", n: 4, kind: "inputs", gen: "genFill", rule: "Пресметни всеки от четирите члена. Знака пиши в кутийката." },
      { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genCalc", rule: "99³ = (100 − 1)³ = 1 000 000 − 30 000 + 300 − 1 = 970 299." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Внимавай за: (a + b)³ ≠ a³ + b³; тройките; знаците при разлика; минус пред скоба." },
      { title: "Опрости", n: 3, kind: "inputs", gen: "genSimp", rule: "Разкрий по формулите, махни скобите, събери подобните." }
    ],
    printLead: "Пресметни или опрости.",
    print: printFrom([genRecog, genFill, genCalc, genWhose, genSimp])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
