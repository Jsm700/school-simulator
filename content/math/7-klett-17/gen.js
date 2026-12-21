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
  // Урок 17 „Събиране и изваждане на многочлени“ (стр. 36–37)
  function rp(lv, n) { var ks = shuffle(["x3", "x2", "x1", ""]).slice(0, n || ri(2, 3)); if (lv === 1) ks = ks.filter(function (k) { return k !== "x3"; }).concat(ks.length < 2 ? ["x1"] : []); return A.norm(ks.map(function (k) { return T(nz(-7, 7), k)[0]; })); }
  function part(s, p) { return { s: s, f: { text: "(" + str(p) + ")", exp: p, poly: 1 } }; }
  function first(p) { return { s: 1, f: { text: str(p), exp: p, poly: 1, plain: 1 } }; }
  function opened(P) { var t = []; P.forEach(function (Q) { Q.f.exp.forEach(function (u) { t.push({ c: u.c * Q.s, v: u.v }); }); }); return t; }
  function stepsP(P) { var o = opened(P); return [S("Махни скобите.", A.raw(o), "Плюс пред скоба — знаците остават. Минус пред скоба — ВСИЧКИ знаци в нея се сменят."), S("Събери подобните.", str(A.norm(o)), "")]; }
  // 1. Махни скобите
  function genOpen(lv) {
    var a = rp(lv), b = rp(lv, 3), s = lv === 1 ? -1 : pick([-1, -1, 1]), P = [first(a), part(s, b)], q = A.expr(P), o = opened(P), right = A.raw(o);
    var w1 = A.raw(a.concat(b.map(function (t, i) { return { c: i === 0 ? -t.c : t.c, v: t.v }; }))), w2 = A.raw(a.concat(b.map(function (t) { return { c: s < 0 ? t.c : -t.c, v: t.v }; }))), w3 = A.raw(a.concat(b.map(function (t, i) { return { c: i === b.length - 1 ? t.c * s * -1 : t.c * s, v: t.v }; })));
    return Q(q, q, right, [w1, w2, w3], q + " = " + right + ".", { ask: "Как изглежда изразът без скоби?", wrong: "Не е това. " + (s < 0 ? "Минус пред скобата сменя знака на ВСЕКИ член в нея." : "Плюс пред скобата — знаците в нея остават."), steps: stepsP(P) });
  }
  // 2. Нормален вид
  function genNorm(lv) {
    var P = [first(rp(lv))].concat(lv === 1 ? [part(pick([1, -1]), rp(lv))] : [part(-1, rp(lv)), part(pick([1, -1]), rp(lv, 2))]), v = A.value(P), q = A.expr(P);
    return cf(v, ["x3", "x2", "x1", ""], { key: q, q: q + " = ?", why: q + " = " + A.raw(opened(P)) + " = " + str(v) + ".", hints: ["Махни скобите — внимавай с минуса.", "Събери подобните."], steps: stepsP(P) });
  }
  // 3. f + g − h
  function genFgh(lv) {
    var f = rp(lv), g = rp(lv), h = rp(lv), ops = lv === 1 ? pick([[1, -1], [-1, 1]]) : pick([[1, -1], [-1, -1], [-1, 1]]), name = "f" + (ops[0] > 0 ? " + " : " " + M + " ") + "g" + (ops[1] > 0 ? " + " : " " + M + " ") + "h";
    var P = [first(f), part(ops[0], g), part(ops[1], h)], v = A.value(P);
    return cf(v, ["x3", "x2", "x1", ""], { key: name + str(f) + str(g), prob: "f = " + str(f) + ",   g = " + str(g) + ",   h = " + str(h), q: name + " = ?", why: name + " = " + A.expr(P) + " = " + str(v) + ".",
      hints: ["Запиши всеки многочлен в скоби: " + A.expr(P) + ".", "Махни скобите и събери подобните."], steps: [S("Замести f, g и h — всеки в скоби.", A.expr(P), "Скобите пазят знаците.")].concat(stepsP(P)) });
  }
  // 4. Последователни числа
  function genCons(lv) {
    var kind = lv === 1 ? pick(["цели", "цели", "четни"]) : pick(["цели", "четни", "нечетни"]), n = ri(3, 4), step = kind === "цели" ? 1 : 2, a = ri(5, 60);
    if (kind === "четни" && a % 2) a++; if (kind === "нечетни" && a % 2 === 0) a++;
    var S0 = 0, xs = []; for (var i = 0; i < n; i++) { xs.push(a + i * step); S0 += a + i * step; }
    var ex = xs.map(function (_, i) { return i ? "(x + " + i * step + ")" : "x"; }).join(" + ");
    return { key: kind + n + S0, prob: "Сборът на " + n + " последователни " + kind + " числа е " + S0 + ".", ask: "Намери числата.", fields: xs.map(function (v, i) { return { label: (i + 1) + "-во:", val: v }; }), check: false, noEqCheck: true,
      why: ex + " = " + S0 + " ⇒ " + n + "x + " + (S0 - n * a) + " = " + S0 + " ⇒ x = " + a + ". Числата: " + xs.join(", ") + ".", hints: ["Означи най-малкото с x. Следващите са x + " + step + (n > 2 ? ", x + " + 2 * step : "") + "…", "Събери многочлените и реши уравнението."],
      steps: [S("Как изразяваме числата?", xs.map(function (_, i) { return i ? "x + " + i * step : "x"; }).join(";  "), kind === "цели" ? "Последователните цели се различават с 1." : "Последователните " + kind + " се различават с 2."), S("Събери.", n + "x + " + (S0 - n * a) + " = " + S0, ""), S("Реши.", "x = " + a + " → " + xs.join(", "), "")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) { var P = [first(rp(lv)), part(-1, rp(lv, 3))]; if (lv === 2) P.push(part(pick([1, -1]), rp(lv, 2))); return lines(A.chain(P, pick(["sign", "sign", "combine"]))); }

  var MG = { genOpen: genOpen, genNorm: genNorm, genFgh: genFgh, genCons: genCons, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 17", title: "Събиране и изваждане на многочлени", color: "#D0461F",
    introRule: "Многочлени събираме и изваждаме, като <b>разкрием скобите</b> и <b>съберем подобните</b>. Плюс пред скоба — знаците остават; <b>минус пред скоба — всички знаци в нея се сменят</b>.",
    levels: [["основно", "два многочлена, до x²"], ["като в учебника", "три многочлена, до x³, четни и нечетни числа"]],
    cards: [
      { title: "Махни скобите", n: 4, kind: "quiz", gen: "genOpen", rule: "−(x² − 2x + 3) = −x² + 2x − 3." },
      { title: "Нормален вид", n: 3, kind: "inputs", gen: "genNorm", rule: "Махни скобите, събери подобните." },
      { title: "f + g − h", n: 3, kind: "inputs", gen: "genFgh", rule: "Всеки многочлен — в скоби. После махни скобите." },
      { title: "Последователни числа", n: 3, kind: "inputs", gen: "genCons", rule: "x, x + 1, x + 2 … (четни и нечетни: x, x + 2, x + 4 …)." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Минус пред скоба сменя ВСИЧКИ знаци в нея, не само първия." }
    ],
    printLead: "Приведи в нормален вид или реши.",
    print: printFrom([genOpen, genNorm, genFgh, genCons])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
