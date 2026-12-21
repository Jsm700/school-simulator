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
  // Урок 16 „Многочлен. Нормален вид на многочлен“ (стр. 34–36)
  // многочлен с подобни членове: нормалният вид + записът „разбъркан“
  function mk(lv, opt) {
    opt = opt || {};
    var keys = lv === 1 ? ["x3", "x2", "x1", ""] : pick([["x2", "x1y1", "y2", "x1", "y1", ""], ["x2y1", "x1y2", "x1y1", "x1", ""], ["y3", "y2", "y1", ""]]);
    var n = ri(2, Math.min(4, keys.length)), chosen = shuffle(keys).slice(0, n), norm = A.norm(chosen.map(function (k) { return T(nz(-7, 7), k)[0]; }));
    var raw = [];
    norm.forEach(function (t) { if (Math.random() < 0.6) { var a = nz(-6, 6), b = t.c - a; if (b === 0) b = 1, a = t.c - 1; raw.push({ c: a, v: t.v }, { c: b, v: t.v }); } else raw.push(t); });
    if (opt.cancel || Math.random() < 0.3) { var hk = opt.cancel ? keys[0] : pick(keys); if (!norm.some(function (t) { return A.vkey(t.v) === A.vkey(T(1, hk)[0].v); })) { var cc = nz(-5, 5); raw.push(T(cc, hk)[0], T(-cc, hk)[0]); } }
    raw = shuffle(raw); var nn = A.norm(raw); if (nn.length < 2 || raw.length < 4) return mk(lv, opt);
    return { raw: raw, txt: A.raw(raw), n: nn, nt: str(nn), deg: Math.max.apply(null, nn.map(function (t) { return A.deg(t.v); })), keys: keys };
  }
  function grouped(o) { // (5 − 2)x² + …
    var g = {}, ord = []; o.raw.forEach(function (t) { var k = A.vkey(t.v); if (!g[k]) { g[k] = { v: t.v, cs: [] }; ord.push(k); } g[k].cs.push(t.c); });
    ord.sort(function (a, b) { return A.vkey(A.norm([{ c: 1, v: g[a].v }, { c: 2, v: g[b].v }])[0].v) === a ? -1 : 1; });
    return ord.map(function (k, i) { var G = g[k], vs = A.vstr(G.v), inner = G.cs.map(function (c, j) { return j === 0 ? num(c) : (c < 0 ? " " + M + " " + num(-c) : " + " + num(c)); }).join("");
      return G.cs.length > 1 ? (i ? " + " : "") + "(" + inner + ")" + vs : A.mt({ c: G.cs[0], v: G.v }, i === 0); }).join(""); }
  function stepsN(o) { return [S("Подреди подобните заедно.", grouped(o), "Подчертай подобните с еднаква линия — така не изпускаш нито един."), S("Събери коефициентите им.", o.nt, "Ако сборът е 0, членът изчезва.")]; }
  // 1. Нормален вид
  function genNorm(lv) {
    var o = mk(lv), tpl = lv === 1 ? ["x3", "x2", "x1", ""] : tplP(o.n);
    return cf(o.n, tpl, { key: o.txt, q: o.txt + " = ?", why: o.txt + " = " + o.nt + ".", hints: ["Намери подобните членове.", "Събери коефициентите им; знакът пред члена е част от коефициента."], steps: stepsN(o) });
  }
  // 2. Степен
  function genDeg(lv) {
    var o = mk(lv, { cancel: Math.random() < 0.5 });
    return { key: o.txt, q: o.txt, ask: "Каква е степента на многочлена?", fields: [{ label: "степен:", val: o.deg }], check: false, noEqCheck: true,
      why: "Нормален вид: " + o.nt + ". Най-високата степен на член е " + o.deg + ".", hints: ["Първо приведи в нормален вид — някои членове може да изчезнат!", "Степен на член = сборът от показателите на буквите в него (xy² е от 3-та)."],
      steps: stepsN(o).concat([S("Коя е най-високата степен на член?", String(o.deg), "При xy² степента е 1 + 2 = 3.")]) };
  }
  // 3. Стойност
  function genVal(lv) {
    var o = mk(lv), env = { x: nz(-3, 3), y: nz(-2, 2) }, v = A.val(o.n, env), two = o.keys.join("").indexOf("y") >= 0, one = o.keys.join("").indexOf("x") >= 0;
    var at = (one ? "x = " + num(env.x) : "") + (one && two ? ", " : "") + (two ? "y = " + num(env.y) : "");
    return { key: o.txt + at, q: o.txt, ask: "Приведи в нормален вид и пресметни при " + at + ".", fields: [{ label: "=", val: v, wide: true }], check: false, noEqCheck: true,
      why: o.txt + " = " + o.nt + ". При " + at + ": " + num(v) + ".", hints: ["Първо нормален вид — става по-кратко.", "Отрицателните числа замествай в скоби."], steps: stepsN(o).concat([S("Замести " + at + ".", num(v), "")]) };
  }
  // 4. Колко члена?
  function genKind(lv) {
    var o = mk(lv), n = o.n.length, names = ["едночлен", "двучлен", "тричлен", "многочлен с 4 члена", "многочлен с 5 члена", "многочлен с 6 члена"];
    return Q(o.txt + "k", o.txt, names[n - 1], [names[o.raw.length > 6 ? 5 : o.raw.length - 1], names[Math.max(0, n - 2)], names[Math.min(5, n)]].filter(function (x) { return !!x; }), "Нормален вид: " + o.nt + " — " + n + " " + (n === 1 ? "член" : "члена") + ".",
      { ask: "След привеждане в нормален вид това е:", wrong: "Не е това. Броят членовете СЛЕД като съберем подобните.", steps: stepsN(o) });
  }
  // 5. Хвани грешката
  function genCatch(lv) {
    var o = mk(lv); if (o.n.length < 2) return genCatch(lv);
    var kind = pick(["unlike", "sign", "sum"]), res = o.n, bad = 2, why, l1 = grouped(o);
    if (kind === "unlike") { var a = o.n[0], b = o.n[1];
      res = A.norm([{ c: a.c + b.c, v: a.v }].concat(o.n.slice(2))); why = "Грешката е в ред 3: " + m1([a]) + " и " + m1([b]) + " не са подобни — не се събират. Вярно: " + o.nt + "."; }
    else if (kind === "sign") { var j = ri(0, o.raw.length - 1); var r2 = o.raw.map(function (t, i) { return i === j ? { c: -t.c, v: t.v } : t; }); var o2 = { raw: r2 }; l1 = grouped(o2); res = A.norm(r2); bad = 1; why = "Грешката е в ред 2: при прегрупирането е сменен знакът на " + m1([o.raw[j]]) + ". Знакът се мести заедно с члена."; }
    else { var q = ri(0, o.n.length - 1); res = A.norm(o.n.map(function (t, i) { return i === q ? { c: t.c + pick([1, -1, 2]), v: t.v } : t; })); why = "Грешката е в ред 3: сбор на коефициентите. Вярно: " + o.nt + "."; }
    if (A.eq(res, o.n)) return genCatch(lv);
    return { key: o.txt + kind, lines: [o.txt + " =", "= " + l1, "= " + str(res)], bad: bad, why: why };
  }

  var MG = { genNorm: genNorm, genDeg: genDeg, genVal: genVal, genKind: genKind, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 16", title: "Многочлен. Нормален вид на многочлен", color: "#D0461F",
    introRule: "<b>Многочлен</b> — сбор от едночлени. <b>Нормален вид</b>: без подобни членове. <b>Степен на многочлена</b> — най-високата степен на член в нормалния вид. Два члена — двучлен, три — тричлен.",
    levels: [["основно", "една буква, до 3-та степен"], ["като в учебника", "две букви, степен на член като xy²"]],
    cards: [
      { title: "Нормален вид", n: 4, kind: "inputs", gen: "genNorm", rule: "Събери подобните. Знакът пред члена е част от коефициента." },
      { title: "Степен", n: 3, kind: "inputs", gen: "genDeg", rule: "Първо нормален вид! Членове, които се унищожават, не се броят." },
      { title: "Стойност", n: 3, kind: "inputs", gen: "genVal", rule: "Нормален вид → замести." },
      { title: "Колко члена?", n: 3, kind: "quiz", gen: "genKind", rule: "Броят се членовете след привеждане в нормален вид." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Само подобни се събират; знакът върви с члена." }
    ],
    printLead: "Приведи в нормален вид.",
    print: printFrom([genNorm, genDeg, genVal, genKind])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
