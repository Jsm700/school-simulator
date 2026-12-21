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
  // Урок 11 „Едночлен. Нормален вид на едночлен“ (стр. 28–29)
  var VARS = [["x", "y"], ["a", "b"], ["a", "b", "c"], ["x", "y", "z"], ["m", "n"]];
  function rv(vs, lv) { return vs.filter(function () { return Math.random() < 0.8; }).map(function (v) { var e = ri(1, 2); return v + (e > 1 ? e : ""); }).join(""); }
  // произведение от 2–3 множителя, някои повдигнати на степен
  function mono(lv) {
    var vs = pick(VARS), n = lv === 1 ? 2 : pick([2, 3]), fs = [];
    for (var i = 0; i < n; i++) { var s = rv(vs, lv), c = i === 0 ? pick([1, 2, 3, 4, 5]) : pick([1, 2, 3, -1, -2]), p = 1;
      if (Math.random() < (lv === 1 ? 0.35 : 0.6)) { p = pick([2, 3]); if (Math.abs(c) > 3) c = 2; }
      if (!s && c === 1) s = vs[0]; fs.push(A.fac(c, s, p)); }
    var v = A.pval(fs); if (Math.abs(v[0].c) > 300 || A.mdeg(v) > 16) return mono(lv);
    return { fs: fs, txt: A.ptxt(fs), v: v, n: str(v), c: v[0].c, d: A.mdeg(v) };
  }
  function stepsN(o) { return [S("Повдигни на степен всеки множител в скоби.", o.fs.map(function (f) { return f.p > 1 ? str(pw(f.m, f.p)) : m1(f.m); }).join(" · "), "(ab)ⁿ = aⁿbⁿ, (aᵐ)ⁿ = aᵐⁿ. Отрицателно число на нечетна степен остава отрицателно."),
    S("Умножи числата и събери степенните показатели на еднаквите букви.", o.n, "aᵐ · aⁿ = aᵐ⁺ⁿ."), S("Кой е коефициентът и каква е степента?", "коефициент " + num(o.c) + ", степен " + o.d, "Степента е сборът от степенните показатели на всички букви.")]; }
  // 1. Едночлен ли е?
  var YES = ["3a²b · 5", "(2xy)³", M + "5", "x", "3/4 · x²y", "5x²y³", "πr²", "0,5abc"], NO = ["2(x + y)³", "3 " + M + " x²", "x + 2", "1/x", "ab + ac", "π(r + l)", "x² " + M + " y²"];
  function genIs(lv) {
    var y = shuffle(YES).slice(0, ri(2, 4)), n = shuffle(NO).slice(0, 6 - y.length), all = shuffle(y.concat(n));
    return { key: all.join(","), ask: "Отбележи ЕДНОЧЛЕНИТЕ.", chips: all.map(function (t) { return { t: t, ok: y.indexOf(t) >= 0 }; }), why: "Едночлени: " + y.join(";  ") + ". Останалите имат събиране, изваждане или деление на буква.",
      wrong: "Не съвсем. Едночленът е число, буква или произведение от числа и букви — без + и − между тях и без буква в знаменателя.", steps: [S("Какво е едночлен?", "Число, буква или произведение на числа и букви", "Ако между частите има + или − — не е едночлен."), S("Кои са едночлени?", y.join(";  "), "")] };
  }
  // 2. Нормален вид
  function genNorm(lv) {
    var o = mono(lv), w = [], k = o.v[0];
    w.push(str([{ c: -k.c, v: k.v }]));
    var add1 = {}; for (var x in k.v) add1[x] = k.v[x] + 1; w.push(str([{ c: k.c, v: add1 }]));
    var cs = o.fs.reduce(function (s, f) { return s * f.m[0].c; }, 1); if (cs !== k.c) w.push(str([{ c: cs, v: k.v }])); // коефициентите не са повдигнати
    var ex = {}; o.fs.forEach(function (f) { for (var y in f.m[0].v) ex[y] = (ex[y] || 0) + f.m[0].v[y] + (f.p > 1 ? 1 : 0); }); w.push(str([{ c: k.c, v: ex }]));
    return Q(o.txt, o.txt + " = ?", o.n, shuffle(w), o.txt + " = " + o.n + ".", { ask: "Приведи в нормален вид.", wrong: "Не е това. Първо повдигни на степен (и коефициента!), после умножи числата и събери степенните показатели.", steps: stepsN(o) });
  }
  // 3. Коефициент и степен
  function genCoef(lv) {
    var o = mono(lv);
    return { key: o.txt, q: o.txt, ask: "Какъв е коефициентът и каква е степента?", fields: [{ label: "коефициент:", val: o.c }, { label: "степен:", val: o.d }], check: false, noEqCheck: true,
      why: o.txt + " = " + o.n + ". Коефициент " + num(o.c) + ", степен " + o.d + ".", hints: ["Първо приведи в нормален вид.", "Степента е сборът от степенните показатели на всички букви. x = x¹."], steps: stepsN(o) };
  }
  // 4. Изрази и пресметни (тела и фигури)
  function genSolid(lv) {
    var r = ri(0, 2), k = pick([2, 3, 1.5, 2.5]), a = lv === 1 ? ri(1, 6) : pick([2, 0.5, 4, 1.2, 3]), q, ex, res, unit;
    if (r === 0) { q = "Правилна четириъгълна призма: основен ръб a, височина " + num(k) + " пъти по-голяма. V = a · a · " + num(k) + "a."; ex = num(k) + "a³"; res = A.fix(k * a * a * a); unit = "cm³"; }
    else if (r === 1) { q = "Правоъгълен паралелепипед: a = " + num(k) + "b, c = b. V = abc = " + num(k) + "b · b · b."; ex = num(k) + "b³"; res = A.fix(k * a * a * a); unit = "cm³"; }
    else { q = "Равнобедрен триъгълник: височината е " + num(k) + " пъти по-голяма от основата a. S = a · " + num(k) + "a / 2."; ex = num(k / 2) + "a²"; res = A.fix(k / 2 * a * a); unit = "cm²"; }
    var L0 = r === 1 ? "b" : "a";
    return { key: q + a, prob: q, q: L0 + " = " + num(a) + " cm", ask: "Пресметни (" + (r === 2 ? "лицето" : "обема") + ").", fields: [{ label: (r === 2 ? "S" : "V") + " =", val: res, after: unit }], check: false, noEqCheck: true,
      why: (r === 2 ? "S" : "V") + " = " + ex + " = " + ex.replace(L0, " · " + num(a)) + " = " + num(res) + " " + unit + ".", hints: ["Приведи в нормален вид: " + ex + ".", "Замести " + L0 + " = " + num(a) + "."],
      steps: [S("Приведи в нормален вид.", ex, "Умножи числата, събери степените на буквата."), S("Замести.", num(res) + " " + unit, "")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) {
    var o = mono(lv); if (!o.fs.some(function (f) { return f.p > 1; })) return genCatch(lv);
    var l1 = o.fs.map(function (f, i) { var t = f.p > 1 ? str(pw(f.m, f.p)) : m1(f.m); return i && t.charAt(0) === M ? "(" + t + ")" : t; }), kind = pick(["coef", "exp", "add"]), bad, why, L1 = l1.slice(), res = o.v;
    var j = o.fs.findIndex(function (f) { return f.p > 1; }), f = o.fs[j];
    if (kind === "coef" && Math.abs(f.m[0].c) > 1) { var w1 = [{ c: f.m[0].c * f.p, v: pw(f.m, f.p)[0].v }]; L1[j] = j && w1[0].c < 0 ? "(" + str(w1) + ")" : str(w1); res = A.pval(o.fs.map(function (g, i) { return i === j ? { m: w1, p: 1 } : g; })); bad = 1; why = "Грешката е в ред 2: " + A.ftext(f, 1) + " — коефициентът се повдига на степен: " + num(f.m[0].c) + A.sup(f.p) + " = " + num(Math.pow(f.m[0].c, f.p)) + ", не " + num(f.m[0].c * f.p) + "."; }
    else if (kind === "exp" && A.vstr(f.m[0].v)) { var vv = {}; for (var y in f.m[0].v) vv[y] = f.m[0].v[y] + f.p; var w2 = [{ c: Math.pow(f.m[0].c, f.p), v: vv }]; L1[j] = j && w2[0].c < 0 ? "(" + str(w2) + ")" : str(w2); res = A.pval(o.fs.map(function (g, i) { return i === j ? { m: w2, p: 1 } : g; })); bad = 1; why = "Грешката е в ред 2: при степен на степен показателите се УМНОЖАВАТ: (aᵐ)ⁿ = aᵐⁿ."; }
    else { var vv2 = {}; for (var z in o.v[0].v) vv2[z] = o.v[0].v[z] + 1; res = [{ c: o.v[0].c, v: vv2 }]; bad = 2; why = "Грешката е в ред 3: при умножение показателите на еднаквите букви се събират. Вярно: " + o.n + "."; }
    return { key: o.txt + kind, lines: [o.txt + " =", "= " + L1.join(" · "), "= " + str(res)], bad: bad, why: why };
  }

  var MG = { genIs: genIs, genNorm: genNorm, genCoef: genCoef, genSolid: genSolid, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 11", title: "Едночлен. Нормален вид на едночлен", color: "#D0461F",
    introRule: "<b>Едночлен</b> — число, буква или произведение от тях. <b>Нормален вид</b>: едно число отпред (коефициент) и всяка буква веднъж, със степен: 3a²·5b³a = 15a³b³. <b>Степен</b> на едночлена — сборът от показателите на буквите.",
    levels: [["основно", "по два множителя, малки степени"], ["като в учебника", "три множителя, степен на степен, отрицателни"]],
    cards: [
      { title: "Едночлен ли е?", n: 3, kind: "chips", gen: "genIs", rule: "Едночленът няма + и − между частите и няма буква в знаменателя." },
      { title: "Нормален вид", n: 4, kind: "quiz", gen: "genNorm", rule: "Повдигни (и коефициента!), после умножи числата и събери показателите." },
      { title: "Коефициент и степен", n: 3, kind: "inputs", gen: "genCoef", rule: "Коефициентът е числото отпред; степента — сборът от показателите. Коефициент 1 не се пише." },
      { title: "Изрази и пресметни", n: 3, kind: "inputs", gen: "genSolid", rule: "Изрази с една буква, приведи в нормален вид, замести." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "(2x²)³ = 8x⁶: коефициентът се повдига, показателите се умножават." }
    ],
    printLead: "Приведи в нормален вид, намери коефициента и степента.",
    print: printFrom([genNorm, genCoef, genSolid])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
