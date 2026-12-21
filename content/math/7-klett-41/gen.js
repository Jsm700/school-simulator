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
  // Урок 41 „Еквивалентни уравнения“ (стр. 74–75)
  function lt(a, b) { return str(A.norm([T(a, "x")[0], T(b)[0]])); } // ax + b като текст
  // уравнение с x² отляво, което се съкращава: (x + a)² − (x + b)(x + c) = mx + n, с корен r
  function eqq(lv) {
    for (;;) {
      var a = nz(-6, 6), b = nz(-6, 6), c = nz(-6, 6), r = lv === 1 ? nz(-6, 6) : pick([nz(-6, 6), 0.5, -1.5, 2.5]), m = nz(-5, 5), P, kind = ri(0, lv === 1 ? 1 : 2);
      if (kind === 0) P = [{ s: 1, f: F("sq", T(1, "x"), T(a)) }, { s: -1, f: { text: "(" + lt(1, b) + ")(" + lt(1, c) + ")", exp: mul(add(T(1, "x"), T(b)), add(T(1, "x"), T(c))), bad: [add(T(1, "x2"), T(b * c))], note: "Всеки член по всеки член." } }];
      else if (kind === 1) { var k = ri(2, 6); P = [{ s: 1, f: F("sq", T(1, "x"), T(a)) }, { s: -1, k: T(k), f: { text: "(" + lt(1, b) + ")", exp: add(T(1, "x"), T(b)) } }, { s: -1, f: { text: "x²", exp: T(1, "x2"), plain: 1 } }]; }
      else P = [{ s: 1, f: F("sq", T(3, "x"), T(a)) }, { s: -1, k: T(9, "x"), f: { text: "(" + lt(1, b) + ")", exp: add(T(1, "x"), T(b)) } }];
      var Lp = A.value(P); if (Lp.some(function (t) { return (t.v.x || 0) > 1; })) continue;
      var kx = Lp.filter(function (t) { return t.v.x === 1; }).map(function (t) { return t.c; })[0] || 0, k0 = A.cval(Lp.filter(function (t) { return !t.v.x; }));
      if (kx === m) continue; var n = A.fix(kx * r + k0 - m * r); if (Math.abs(n) > 60 || !Number.isInteger(n)) continue;
      var R = A.norm([T(m, "x")[0], T(n)[0]]), q = A.expr(P) + " = " + str(R);
      return { P: P, L: Lp, R: R, r: r, q: q, kx: kx, k0: k0, m: m, n: n };
    }
  }
  function stepsE(e) { var c = A.chain(e.P, "none");
    return [S("Преобразувай лявата страна тъждествено.", c.lines.slice(1).map(function (l) { return l.slice(2); }).pop(), "Разкрий формулите и скобите — x² ще се съкратят."), S("Прехвърли членовете с x вляво, числата — вдясно.", num(A.fix(e.kx - e.m)) + "x = " + num(A.fix(e.n - e.k0)), "При прехвърляне знакът се сменя."), S("Раздели.", "x = " + num(e.r), "")]; }
  // 1. Реши
  function genSolve(lv) { var e = eqq(lv);
    return { key: e.q, q: e.q, ask: "Реши уравнението.", fields: [{ label: "x =", val: e.r }], check: false, noEqCheck: true, why: e.q + " ⇔ " + str(e.L) + " = " + str(e.R) + " ⇔ " + num(A.fix(e.kx - e.m)) + "x = " + num(A.fix(e.n - e.k0)) + " ⇔ x = " + num(e.r) + ".",
      hints: ["Опрости лявата страна: членовете с x² ще се унищожат.", "Получава се " + str(e.L) + " = " + str(e.R) + "."], steps: stepsE(e) }; }
  // 2. Еквивалентни ли са?
  function genEquiv(lv) {
    var r = nz(-6, 6), ok = Math.random() < 0.5, kind = ri(0, lv === 1 ? 1 : 2), e1, e2, why;
    if (kind === 0) { var a = ri(2, 5), b = nz(-9, 9), k = ri(2, 6), r2 = ok ? r : r + pick([1, -1, 2]); e1 = lt(a, b) + " = " + num(a * r + b); e2 = lt(k, 0) + " = " + num(k * r2);
      why = "Корен на първото: x = " + num(r) + ". Корен на второто: x = " + num(r2) + ". " + (ok ? "Еднакви корени — еквивалентни са." : "Различни корени — не са еквивалентни."); }
    else if (kind === 1) { var p = Math.abs(r) || 2; ok = Math.random() < 0.3; e1 = "|x| = " + p; e2 = ok ? "x² = " + p * p : lt(2, 0) + " = " + num(-2 * p);
      why = "|x| = " + p + " има корени " + p + " и " + M + p + ". " + (ok ? "x² = " + p * p + " има същите корени — еквивалентни са." : "Второто има само корен " + M + p + " — не са еквивалентни."); }
    else { var e = eqq(2); e1 = e.q; e2 = ok ? str(e.L) + " = " + str(e.R) : str(add(e.L, T(1))) + " = " + str(e.R); var r3 = ok ? e.r : A.fix((A.cval(e.R.filter(function (t) { return !t.v.x; })) - e.k0 - 1) / (e.kx - e.m));
      why = "Преобразуваме тъждествено лявата страна на първото: " + str(e.L) + " = " + str(e.R) + ". " + (ok ? "Това е второто — еквивалентни са." : "Второто е различно (корен " + num(r3) + " ≠ " + num(e.r) + ") — не са еквивалентни."); }
    var q = e1 + "   и   " + e2;
    return Q(q, q, ok ? "Да, еквивалентни са" : "Не, не са еквивалентни", ["Да, еквивалентни са", "Не, не са еквивалентни"], why,
      { ask: "Еквивалентни ли са уравненията?", wrong: "Не. Еквивалентни са, ако имат ЕДНИ И СЪЩИ корени — всички.", steps: [S("Намери корените на всяко.", why, "Или: виж дали едното се получава от другото с еквивалентни преобразувания.")] });
  }
  // 3. Кое преобразуване е еквивалентно?
  function genStep(lv) {
    var a = ri(2, 6), b = nz(-9, 9), c = nz(-9, 9), q = lt(a, b) + " = " + num(c);
    var right = m1(T(a, "x")) + " = " + num(c) + (b < 0 ? " + " + -b : " " + M + " " + b), w = [m1(T(a, "x")) + " = " + num(c) + (b < 0 ? " " + M + " " + -b : " + " + b), m1(T(a, "x")) + " = " + num(c * a) + (b < 0 ? " + " + -b : " " + M + " " + b), "x = " + num(c) + (b < 0 ? " + " + -b : " " + M + " " + b)];
    return Q(q, q, right, w, "Прехвърляме " + num(b) + " от лявата страна в дясната с противоположен знак: " + right + ".",
      { ask: "Кое уравнение е еквивалентно на даденото?", wrong: "Не е това. Събираемо се прехвърля с ПРОТИВОПОЛОЖЕН знак; двете страни се умножават (делят) с едно и също число ≠ 0.",
        steps: [S("Кои преобразувания са еквивалентни?", "прехвърляне с противоположен знак; умножаване на двете страни с едно и също число ≠ 0; тъждествено преобразуване", ""), S("Приложи.", right, "")] });
  }
  // 4. Кои са корени?
  function genRoots(lv) {
    var p = nz(-4, 4), qv = ri(1, 4), kind = ri(0, 2), eq0, rs;
    if (kind === 0) { eq0 = "(x" + (p < 0 ? " + " + -p : " " + M + " " + p) + ")² = " + qv * qv; rs = [p + qv, p - qv]; }
    else if (kind === 1) { eq0 = "|x" + (p < 0 ? " + " + -p : " " + M + " " + p) + "| = " + qv; rs = [p + qv, p - qv]; }
    else { eq0 = "x(x" + (p < 0 ? " + " + -p : " " + M + " " + p) + ") = 0"; rs = [0, p]; }
    var cand = A.uniqStr([rs[0], rs[1], -rs[0], -rs[1], p, qv, 1].map(String)).slice(0, 7).map(Number);
    return { key: eq0, q: eq0, ask: "Отбележи всички числа, които са корени.", chips: shuffle(cand).map(function (v) { return { t: num(v), ok: rs.indexOf(v) >= 0 }; }),
      why: "Корени: " + num(rs[0]) + " и " + num(rs[1]) + " — заместени, дават вярно равенство.", wrong: "Не съвсем. Замести всяко число и провери дали равенството е вярно.",
      steps: [S("Замести всяко число.", "Вярно равенство при x = " + num(rs[0]) + " и x = " + num(rs[1]), ""), S("Отговор:", num(rs[0]) + ";  " + num(rs[1]), "")] };
  }
  // 5. Хвани грешката при решаване
  function genCatch(lv) {
    var e = eqq(lv), kind = pick(["formula", "sign", "move", "div"]), Rt = str(e.R), c, Lw = e.L, bad, why, l2, l3;
    if (kind === "formula" || kind === "sign") { c = A.chain(e.P, kind); if (c.bad < 1 || c.res.some(function (t) { return (t.v.x || 0) > 1; })) kind = "move"; }
    if (kind === "formula" || kind === "sign") { Lw = c.res; l2 = c.lines[2].slice(2); bad = c.bad; why = c.why; }
    else { c = A.chain(e.P, "none"); l2 = c.lines[2].slice(2); }
    var kx = (Lw.filter(function (t) { return t.v.x === 1; })[0] || { c: 0 }).c, k0 = A.cval(Lw.filter(function (t) { return !t.v.x; })), K = A.fix(kx - e.m), N = A.fix(e.n - k0);
    if (K === 0) return genCatch(lv);
    if (kind === "move") { N = A.fix(e.n + k0); bad = 4; why = "Грешката е в ред 5: при прехвърляне " + num(k0) + " сменя знака. Вярно: " + num(K) + "x = " + num(A.fix(e.n - k0)) + "."; if (k0 === 0) return genCatch(lv); }
    var xr = A.fix(N / K);
    if (kind === "div") { xr = A.fix(K / N); bad = 5; why = "Грешката е в ред 6: x = " + num(N) + " : " + (K < 0 ? "(" + num(K) + ")" : num(K)) + " = " + rtext(A.fix(N / K)) + " — делим дясната страна на коефициента, не обратно."; if (N === 0 || A.fix(K / N) === A.fix(N / K)) return genCatch(lv); }
    var lines0 = [e.q + "  ⇔", "⇔ " + c.lines[1].slice(2) + " = " + Rt, "⇔ " + l2 + " = " + Rt, "⇔ " + str(Lw) + " = " + Rt, "⇔ " + num(K) + "x = " + num(N), "⇔ x = " + rtext(xr)];
    return { key: lines0.join("|"), lines: lines0, bad: bad, why: why };
  }

  var MG = { genSolve: genSolve, genEquiv: genEquiv, genStep: genStep, genRoots: genRoots, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 41", title: "Еквивалентни уравнения", color: "#D0461F",
    introRule: "Две уравнения са <b>еквивалентни</b>, ако имат <b>едни и същи корени</b>. Еквивалентни преобразувания: <b>1)</b> заместване на израз с тъждествено равен; <b>2)</b> прехвърляне на събираемо с противоположен знак; <b>3)</b> умножаване на двете страни с едно и също число ≠ 0.",
    levels: [["основно", "цели корени, x² се съкращава"], ["като в учебника", "(3x + 1)² − 9x(2 + x) = 25, дробни корени"]],
    cards: [
      { title: "Реши", n: 4, kind: "inputs", gen: "genSolve", rule: "Преобразувай тъждествено — x² се съкращава. После прехвърли и раздели." },
      { title: "Еквивалентни ли са?", n: 3, kind: "quiz", gen: "genEquiv", rule: "Сравни ВСИЧКИ корени. |x| = 2 има два корена!" },
      { title: "Правилната стъпка", n: 3, kind: "quiz", gen: "genStep", rule: "Прехвърляне — с противоположен знак." },
      { title: "Кои са корени?", n: 3, kind: "chips", gen: "genRoots", rule: "Замести и провери." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Проверявай всяко преобразуване и всеки знак." }
    ],
    printLead: "Реши уравненията.",
    print: printFrom([genSolve, genEquiv, genStep])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
