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
  // Урок 19 „Умножение на многочлен с едночлен“ (стр. 40–41)
  function rp(lv, n) { var ks = shuffle(lv === 1 ? ["x2", "x1", ""] : ["x2", "x1", "", "x1y1", "y1"]).slice(0, n || ri(2, 3)); return A.norm(ks.map(function (k) { return T(nz(-6, 6), k)[0]; })); }
  function rk(lv) { return lv === 1 ? pick([T(nz(-5, 5)), T(nz(-4, 4), "x"), T(1, "x")]) : pick([T(nz(-5, 5), "x"), T(nz(-3, 3), "x2"), T(nz(-4, 4), "xy"), T(0.5, "x"), T(nz(-4, 4), "y")]); }
  function kp(k, p) { return { s: k[0].c < 0 ? -1 : 1, k: A.abs1(k), f: { text: "(" + str(p) + ")", exp: p, poly: 1 } }; }
  function kt(k, p) { return m1(k).replace(/^1(?=[a-z])/, "") + "(" + str(p) + ")"; }
  function stepsK(k, p) { var terms = p.map(function (t) { return mul(k, [t])[0]; });
    return [S("Умножи едночлена по ВСЕКИ член на скобата.", p.map(function (t) { return pq(k) + " · " + (t.c < 0 ? "(" + m1([t]) + ")" : m1([t])); }).join(" + "), "Знаците: минус по минус е плюс."), S("Запиши резултата.", A.raw(terms), "")]; }
  // 1. Кой е резултатът?
  function genMul(lv) {
    var k = rk(lv), p = rp(lv), r = mul(k, p), q = kt(k, p);
    var w1 = A.raw([mul(k, [p[0]])[0]].concat(p.slice(1))), w2 = A.raw(mul(k, p).map(function (t, i) { return i === p.length - 1 ? { c: -t.c, v: t.v } : t; })), w3 = A.raw(p.map(function (t) { return { c: t.c * k[0].c, v: t.v }; }));
    return Q(q, q + " = ?", A.raw(mul(k, p).length === p.length ? p.map(function (t) { return mul(k, [t])[0]; }) : r), [w1, w2, w3], q + " = " + str(r) + ".", { ask: "Умножи.", wrong: "Не е това. Едночленът умножава ВСЕКИ член в скобата — и числото, и буквите.", steps: stepsK(k, p) });
  }
  // 2. Нормален вид
  function genNorm(lv) {
    var p0 = rp(lv), k = rk(lv), p = rp(lv), P = [{ s: 1, f: { text: str(p0), exp: p0, poly: 1, plain: 1 } }, kp(k, p)], v = A.value(P), q = A.expr(P);
    if (lv === 2 && Math.random() < 0.5) { var k2 = rk(lv), p2 = rp(lv, 2); P.push(kp(k2, p2)); v = A.value(P); q = A.expr(P); }
    var tpl = v.some(function (t) { return t.v.y; }) || v.some(function (t) { return (t.v.x || 0) > 3; }) ? tplP(v) : ["x3", "x2", "x1", ""];
    var c = A.chain(P, "none");
    return cf(v, tpl, { key: q, q: q + " = ?", why: c.lines.join(" ").replace(/ = =/g, " ="), hints: ["Умножи едночлена по всеки член в скобата.", "После събери подобните."], steps: [S("Разкрий скобите.", c.lines[1].slice(2), "Едночленът (със знака пред него) умножава всеки член."), S("Събери подобните.", c.lines[2].slice(2), "")] });
  }
  // 3. Опрости и пресметни
  function genVal(lv) {
    for (;;) { var a = nz(-4, 4), k = T(nz(-3, 3)), p = rp(1, 3), p0 = A.norm([T(a, "x2")[0], T(ri(-9, 9), "x")[0], T(ri(-9, 9))[0]]), P = [{ s: 1, f: { text: str(p0), exp: p0, poly: 1, plain: 1 } }, kp(k, p)], v = A.value(P);
      if (!v.length) continue; var x = lv === 1 ? nz(-3, 3) : pick([0.5, -0.5, 1.5, nz(-3, 3)]), r = A.val(v, { x: x }); if (Math.abs(r * 100 - Math.round(r * 100)) > 1e-9) continue;
      var q = A.expr(P), c = A.chain(P, "none");
      return { key: q + x, q: q, ask: "Опрости и пресметни при x = " + num(x) + ".", fields: [{ label: "=", val: r }], check: false, noEqCheck: true, why: q + " = " + str(v) + ". При x = " + num(x) + ": " + num(r) + ".",
        hints: ["Първо опрости: разкрий скобата, събери подобните.", "Получава се " + str(v) + "."], steps: [S("Разкрий скобата.", c.lines[1].slice(2), ""), S("Събери подобните.", str(v), ""), S("Замести x = " + num(x) + ".", subst(v, "x", num(x)) + " = " + num(r), "")] };
    }
  }
  // 4. Пресметни умно: x² − kxy = x(x − ky)
  function genSmart(lv) {
    var k = ri(2, 6), r = pick([0.5, 0.25, 0.2, 1.5]), d = pick([2, 5, 10, 4]), x = A.fix(k * r + d), y = r;
    if (lv === 1) { x = k * 2 + d; y = 2; }
    var q = "x² " + M + " " + k + "xy", res = A.fix(x * (x - k * y));
    return { key: q + x + y, q: q, ask: "Пресметни умно при x = " + num(x) + ", y = " + num(y) + ".", fields: [{ label: "=", val: res, wide: true }], check: false, noEqCheck: true,
      why: q + " = x(x " + M + " " + k + "y) = " + num(x) + " · (" + num(x) + " " + M + " " + k + " · " + num(y) + ") = " + num(x) + " · " + num(A.fix(x - k * y)) + " = " + num(res) + ".", hints: ["Изнеси x: x(x − " + k + "y).", "Скобата става кръгло число."],
      steps: [S("Представи като произведение.", "x(x " + M + " " + k + "y)", "Обратното на умножение на многочлен с едночлен."), S("Замести.", num(x) + " · " + num(A.fix(x - k * y)) + " = " + num(res), "")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) { var p0 = rp(lv), P = [{ s: 1, f: { text: str(p0), exp: p0, poly: 1, plain: 1 } }, kp(T(-ri(2, 5), pick(["x", ""])), rp(1, 3))]; return lines(A.chain(P, pick(["first", "sign", "combine"]))); }

  var MG = { genMul: genMul, genNorm: genNorm, genVal: genVal, genSmart: genSmart, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 19", title: "Умножение на многочлен с едночлен", color: "#D0461F",
    introRule: "Многочлен умножаваме с едночлен, като <b>умножим всеки член</b> на многочлена с едночлена и съберем: −5(3x − 4) = −15x + 20;  2x(x² − x + 3) = 2x³ − 2x² + 6x.",
    levels: [["основно", "число или x пред скобата"], ["като в учебника", "x², xy, y, дробни, две скоби в израза"]],
    cards: [
      { title: "Умножи", n: 4, kind: "quiz", gen: "genMul", rule: "Едночленът умножава ВСЕКИ член в скобата." },
      { title: "Нормален вид", n: 3, kind: "inputs", gen: "genNorm", rule: "Разкрий скобите (със знака пред тях), събери подобните." },
      { title: "Опрости и пресметни", n: 3, kind: "inputs", gen: "genVal", rule: "Опрости, после замести." },
      { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genSmart", rule: "x² − 5xy = x(x − 5y): при x = 12,5 и y = 0,5 → 12,5 · 10 = 125." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Умножи ВСЕКИ член; минус пред скобата сменя знаците." }
    ],
    printLead: "Умножи и приведи в нормален вид.",
    print: printFrom([genMul, genNorm, genVal, genSmart])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
