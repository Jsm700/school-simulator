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
  // Урок 23 „Тъждествени изрази“ (стр. 44–46)
  function lin(a, b) { return A.norm([T(a, "x")[0], T(b)[0]]); }
  // израз от две части: k1·(…)(…) или k·(…) ± k2·(…)
  function expr2(lv) {
    var r = ri(0, lv === 1 ? 1 : 3), P;
    if (r === 0) { var k = nz(-4, 4), a = ri(1, 3), b = nz(-6, 6), c = nz(-5, 5); P = [{ s: 1, k: T(Math.abs(k)), f: { text: "(" + str(lin(a, b)) + ")", exp: lin(a, b), poly: 1 } }, { s: c < 0 ? -1 : 1, f: { text: m1(T(Math.abs(c), "x")), exp: T(Math.abs(c), "x"), poly: 1, plain: 1 } }]; if (k < 0) P[0].s = -1; }
    else if (r === 1) { var p = lin(1, nz(-5, 5)), q = lin(1, nz(-5, 5)); P = [{ s: 1, f: { text: "(" + str(p) + ")(" + str(q) + ")", exp: mul(p, q), poly: 1 } }]; }
    else if (r === 2) { var d = nz(-4, 4), e = nz(-4, 4); P = [{ s: 1, k: T(1, "x"), f: { text: "(" + str(lin(1, d)) + ")", exp: lin(1, d), poly: 1 } }, { s: e < 0 ? -1 : 1, k: T(Math.abs(e)), f: { text: "(" + str(lin(1, d)) + ")", exp: lin(1, d), poly: 1 } }]; }
    else { var c2 = ri(2, 4), c3 = ri(2, 3); P = [{ s: 1, f: { text: m1(T(c2, "x")) + " · " + m1(T(c3, "x2")), exp: T(c2 * c3, "x3"), poly: 1, plain: 1 } }]; }
    return { P: P, t: A.expr(P), v: A.value(P) };
  }
  function alter(v) { var j = ri(0, v.length - 1); return A.norm(v.map(function (t, i) { return i === j ? { c: t.c === 1 || t.c === -1 ? t.c * 2 : -t.c, v: t.v } : t; })); }
  // 1. Тъждество ли е?
  function genIs(lv) {
    var o = expr2(lv), ok = Math.random() < 0.5, R = ok ? o.v : alter(o.v); if (!ok && eq(R, o.v)) R = add(R, T(1));
    var q = o.t + " = " + str(R);
    return Q(q, q, ok ? "Да, тъждество е" : "Не, не е тъждество", ["Да, тъждество е", "Не, не е тъждество"],
      "Лявата страна в нормален вид: " + str(o.v) + ". " + (ok ? "Същото е отдясно — тъждество е." : "Отдясно е " + str(R) + " — различно. Не е тъждество (има x, при които страните са различни)."),
      { ask: "Тъждество ли е?", wrong: "Не. Приведи лявата страна в нормален вид и сравни с дясната.", steps: [S("Приведи лявата страна в нормален вид.", str(o.v), ""), S("Сравни.", ok ? str(o.v) + " = " + str(R) + " ✓" : str(o.v) + " ≠ " + str(R), "Тъждество — ако е вярно за ВСИЧКИ стойности на x.")] });
  }
  // 2. При кои x са равни?
  function genWhen(lv) {
    var a = nz(-5, 5), r = ri(0, 2), L0, R0, ans, why;
    if (r === 0) { L0 = "x(x" + (a < 0 ? " + " + -a : " " + M + " " + a) + ")"; R0 = "x" + (a < 0 ? " + " + -a : " " + M + " " + a); ans = [1, a]; why = "x(x − a) − (x − a) = (x − a)(x − 1) = 0 ⇒ x = 1 или x = " + num(a) + "."; }
    else if (r === 1) { L0 = "x²"; R0 = m1(T(a, "x")); ans = [0, a]; why = "x² − " + L.pn(a) + "x = x(x " + (a < 0 ? "+ " + -a : M + " " + a) + ") = 0 ⇒ x = 0 или x = " + num(a) + "."; }
    else { L0 = "x(x" + (a < 0 ? " " + M + " " + -a : " + " + a) + ")"; R0 = "2(x" + (a < 0 ? " " + M + " " + -a : " + " + a) + ")"; ans = [2, -a]; why = "(x + a)(x − 2) = 0 ⇒ x = 2 или x = " + num(-a) + "."; }
    if (ans[0] === ans[1]) return genWhen(lv);
    var cand = A.uniqStr([ans[0], ans[1], -ans[1], ans[0] + 1, 0, 1, -1, 2, a + 1].map(String)).slice(0, 7).map(Number);
    return { key: L0 + R0, q: L0 + "   и   " + R0, ask: "Тези изрази НЕ са тъждествено равни. При кои стойности на x все пак са равни? Отбележи всички.", chips: shuffle(cand).map(function (v) { return { t: num(v), ok: ans.indexOf(v) >= 0 }; }),
      why: why + " При останалите x стойностите са различни.", wrong: "Не съвсем. Пробвай: замести всяко число в двата израза и сравни.",
      steps: [S("Замести кандидатите в двата израза.", "x = " + num(ans[0]) + " и x = " + num(ans[1]) + " дават равни стойности", ""), S("Защо само тези?", why, "")] };
  }
  // 3. Замени ∗
  function genStar(lv) {
    var two = lv === 2 && Math.random() < 0.5;
    if (two) { var k = ri(2, 5), a = ri(1, 4), b = ri(1, 4), K = T(k, "x"), s1 = T(a, "x"), s2 = T(b, "y"), R = sub(mul(K, s1), mul(K, s2)), q = m1(K) + "(∗ " + M + " ∗) = " + str(R);
      return { key: q, q: q, ask: "Замени звездичките с едночлени (първата и втората).", fields: [{ label: "1-ва ∗ =", val: a, after: "x" }, { label: "2-ра ∗ =", val: b, after: "y" }], check: false, noEqCheck: true,
        why: m1(K) + " · ∗ = " + str(mul(K, s1)) + " ⇒ ∗ = " + m1(s1) + ";  " + m1(K) + " · ∗ = " + str(mul(K, s2)) + " ⇒ ∗ = " + m1(s2) + ".", hints: ["Раздели всеки член отдясно на " + m1(K) + "."], steps: [S("Какво по " + m1(K) + " дава " + str(mul(K, s1)) + "?", m1(s1), ""), S("Какво по " + m1(K) + " дава " + str(mul(K, s2)).replace(/^−/, "") + "?", m1(s2), "")] }; }
    var c = ri(2, 5), t1 = T(ri(1, 4), "a"), st = T(ri(1, 4), pick(["a2", "b", "ab"])), R2 = sub(mul(T(c), t1), mul(T(c), st)), q2 = c + "(" + m1(t1) + " " + M + " ∗) = " + str(R2);
    return { key: q2, q: q2, ask: "С какъв едночлен да заменим ∗, за да е тъждество?", fields: [{ label: "∗ =", val: st[0].c, after: A.vstr(st[0].v) }], check: false, noEqCheck: true,
      why: c + " · ∗ = " + str(mul(T(c), st)) + " ⇒ ∗ = " + m1(st) + ".", hints: ["Разкрий скобата отляво: " + c + " · " + m1(t1) + " − " + c + " · ∗.", "Сравни с дясната страна."], steps: [S("Разкрий скобата.", str(mul(T(c), t1)) + " " + M + " " + c + " · ∗", ""), S("Сравни: " + c + " · ∗ = " + str(mul(T(c), st)) + ".", "∗ = " + m1(st), "")] };
  }
  // 4. На какво е тъждествено равен?
  function genEq(lv) {
    var o = Math.random() < 0.4 ? null : expr2(lv), q, v;
    if (!o) { var a = A.fix(ri(1, 9) + pick([0, 0.5, 0.6, 0.4])), b = A.fix(ri(5, 12)), c = A.fix(b - a + pick([0, 0, 1, -1])); q = "u = " + num(a) + "x² " + M + " " + num(b) + "x² + " + num(c) + "x²"; v = T(A.fix(a - b + c), "x2"); }
    else { q = o.t; v = o.v; }
    var right = str(v), w = [str(alter(v.length ? v : T(1, "x"))), v.length ? str(sc(v, -1)) : "x²", v.length === 1 && v[0].v.x === 2 ? m1(T(v[0].c * 3, "x6")) : str(add(v, T(1, "x2")))];
    if (!v.length) w = ["x²", "20x⁶", "20x²"];
    return Q(q, q, right, w, q + " = " + right + ".", { ask: "На кой израз е тъждествено равен?", wrong: "Не е това. Приведи в нормален вид — подобните се събират, степента не се променя.", steps: [S("Приведи в нормален вид.", right, "При събиране на подобни степента НЕ се променя: 3x² + 6x² = 9x², не 9x⁴.")] });
  }
  // 5. Хвани грешката в проверка на тъждество
  function genCatch(lv) {
    var p = lin(1, nz(-5, 5)), q = lin(1, nz(-5, 5)), rr = lin(1, nz(-4, 4)), P = [{ s: 1, f: { text: "(" + str(p) + ")(" + str(q) + ")", exp: mul(p, q), bad: [add(mul([p[0]], [q[0]]), mul(p.slice(1), q.slice(1)))], note: "Всеки член по всеки член — средните произведения липсват." } }, { s: -1, k: T(1, "x"), f: { text: "(" + str(rr) + ")", exp: rr } }];
    var c = A.chain(P); c.key += "t";
    return lines(c, { prob: "Проверяваме дали " + A.expr(P) + " = " + str(A.value(P)) + " е тъждество." });
  }

  var MG = { genIs: genIs, genWhen: genWhen, genStar: genStar, genEq: genEq, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 23", title: "Тъждествени изрази", color: "#D0461F",
    introRule: "Два израза са <b>тъждествено равни</b>, ако при <b>всяка</b> стойност на буквите стойностите им са равни. Равенство на тъждествено равни изрази е <b>тъждество</b>. Проверяваме, като приведем двете страни в нормален вид.",
    levels: [["основно", "кратки изрази, една скоба"], ["като в учебника", "произведения, две звездички"]],
    cards: [
      { title: "Тъждество ли е?", n: 4, kind: "quiz", gen: "genIs", rule: "Приведи лявата страна в нормален вид и сравни с дясната." },
      { title: "Кога са равни?", n: 3, kind: "chips", gen: "genWhen", rule: "x(x − 3) и x − 3 не са тъждествено равни, но при x = 1 и x = 3 са равни." },
      { title: "Замени ∗", n: 3, kind: "inputs", gen: "genStar", rule: "2(2a − ∗) = 4a − 6a² ⇒ 2 · ∗ = 6a² ⇒ ∗ = 3a²." },
      { title: "Тъждествено равен на…", n: 3, kind: "quiz", gen: "genEq", rule: "Нормален вид. При събиране степента не се променя." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Проверката е вярна само ако всеки ред е верен." }
    ],
    printLead: "Провери или намери.",
    print: printFrom([genIs, genStar, genEq])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
