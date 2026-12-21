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
  // Урок 12 „Събиране и изваждане на едночлени. Подобни едночлени“ (стр. 30–31)
  var VS = [["x", "y"], ["a", "b"], ["a", "b", "c"], ["m", "n"]];
  function rpart(vs) { var s = ""; vs.forEach(function (v) { var e = ri(0, 2); if (e) s += v + (e > 1 ? e : ""); }); return s || vs[0]; }
  function swapTxt(c, s) { // подобен едночлен, записан с разменени букви: 3yx²
    var m = T(c, s)[0], ks = shuffle(Object.keys(m.v)), body = ks.map(function (k) { return k + A.sup(m.v[k]); }).join(""), a = Math.abs(c);
    return (c < 0 ? M : "") + (a === 1 ? "" : num(a)) + body; }
  // 1. Подобни ли са?
  function genLike(lv) {
    var vs = pick(VS).slice(0, 2), e1 = ri(1, 3), e2 = ri(1, 3), sv = function (p, q) { return vs[0] + (p > 1 ? p : "") + (q ? vs[1] + (q > 1 ? q : "") : ""); };
    var s = sv(e1, e2), tgt = T(ri(2, 9), s), near = [sv(e2, e1), sv(e1 + 1, e2), sv(e1, 0), sv(e1, e2 + 1), sv(e1 + e2, 0)].filter(function (t) { return A.vkey(T(1, t)[0].v) !== A.vkey(T(1, s)[0].v); });
    var chips = [], seen = {}, nOk = ri(2, 3), i = 0;
    while (chips.length < 6 && i++ < 100) { var ok = chips.filter(function (c) { return c.ok; }).length < nOk && (Math.random() < 0.5 || chips.length >= 6 - nOk), s2 = ok ? s : pick(near), c = A.fix(nz(-9, 9) * (lv === 2 && Math.random() < 0.3 ? 0.5 : 1));
      var t = lv === 2 || Math.random() < 0.3 ? swapTxt(c, s2) : m1(T(c, s2)); if (seen[t]) continue; seen[t] = 1; chips.push({ t: t, ok: ok }); }
    chips = shuffle(chips);
    var tt = m1(tgt);
    return { key: tt + chips.map(function (c) { return c.t; }).join(), q: tt, ask: "Отбележи всички едночлени, ПОДОБНИ на " + tt + ".", chips: chips,
      why: "Подобни са едночлените със същата буквена част " + A.vstr(tgt[0].v) + " (редът на буквите няма значение): " + chips.filter(function (c) { return c.ok; }).map(function (c) { return c.t; }).join(";  ") + ".",
      wrong: "Не съвсем. Подобни са тези с ЕДНАКВИ букви и ЕДНАКВИ степени — коефициентът може да е всякакъв.", steps: [S("Каква е буквената част?", A.vstr(tgt[0].v), ""), S("Кои имат същата?", chips.filter(function (c) { return c.ok; }).map(function (c) { return c.t; }).join(";  "), "")] };
  }
  // 2. Събери
  function genSum(lv) {
    var vs = pick(VS), s = rpart(vs), n = ri(2, lv === 1 ? 3 : 4), cs = [], txt = "";
    for (var i = 0; i < n; i++) { var c = nz(-9, 9) * (lv === 2 && Math.random() < 0.4 ? pick([0.5, 1.5, 0.2]) : 1); c = A.fix(c); cs.push(c); txt += A.mt({ c: c, v: T(1, s)[0].v }, i === 0); }
    var tot = A.fix(cs.reduce(function (a, b) { return a + b; }, 0)); if (tot === 0 && Math.random() < 0.7) return genSum(lv);
    var vs2 = A.vstr(T(1, s)[0].v);
    return { key: txt, q: txt + " = ?", ask: "Събери подобните. (Ако се получи 0, пиши 0.)", fields: [{ label: "=", val: tot, after: vs2 }], check: false, noEqCheck: true,
      why: txt + " = (" + cs.map(function (c, i) { return i && c >= 0 ? "+ " + num(c) : (i ? M + " " + num(-c) : num(c)); }).join(" ") + ")" + vs2 + " = " + str(T(tot, s)) + ".", hints: ["Събери само коефициентите: " + cs.map(num).join(", ") + ".", "Буквената част " + vs2 + " се преписва."],
      steps: [S("Какво събираме?", "само коефициентите: " + cs.map(num).join("; "), "Буквената част остава същата."), S("Колко става?", num(tot) + vs2, "")] };
  }
  // 3. Реши уравнението
  function genEq(lv) {
    var a, b, c, x;
    for (;;) { a = nz(-9, 9); b = nz(-9, 9); if (lv === 2) { a = A.fix(a * pick([1, 0.5, 1.5])); b = A.fix(b * pick([1, 0.5])); } if (A.fix(a + b) === 0) continue;
      x = lv === 1 ? nz(-9, 9) : pick([nz(-9, 9), 0.3, 0.5, -1.5, 2.5]); c = A.fix((a + b) * x); if (Math.abs(c * 100 - Math.round(c * 100)) < 1e-9) break; }
    var q = A.mt({ c: a, v: { x: 1 } }, true) + A.mt({ c: b, v: { x: 1 } }, false) + " = " + num(c);
    return { key: q, q: q, ask: "Реши уравнението.", fields: [{ label: "x =", val: x }], check: false, noEqCheck: true, why: q + " ⇒ " + num(A.fix(a + b)) + "x = " + num(c) + " ⇒ x = " + num(x) + ".", hints: ["Събери подобните отляво: " + num(A.fix(a + b)) + "x."],
      steps: [S("Събери подобните.", num(A.fix(a + b)) + "x = " + num(c), ""), S("Раздели.", "x = " + num(c) + " : " + (a + b < 0 ? "(" + num(A.fix(a + b)) + ")" : num(A.fix(a + b))) + " = " + num(x), "")] };
  }
  // 4. Задача с триъгълник
  function genTri(lv) {
    var r = lv === 1 ? 0 : ri(0, 1), q, f, why, st;
    if (r === 0) { var k = pick([1.5, 2, 1.2, 2.5]), x = ri(4, 16), P = A.fix(x + 2 * k * x); q = "Бедрото на равнобедрен триъгълник е " + num(k) + " пъти по-голямо от основата. Периметърът е " + num(P) + " cm.";
      f = [{ label: "основа =", val: x, after: "cm" }, { label: "бедро =", val: A.fix(k * x), after: "cm" }]; why = "Основата x, бедрото " + num(k) + "x: x + 2 · " + num(k) + "x = " + num(P) + " ⇒ " + num(A.fix(1 + 2 * k)) + "x = " + num(P) + " ⇒ x = " + x + ". Бедрото: " + num(A.fix(k * x)) + " cm."; st = [S("Как изразяваме страните?", "основа x, бедра " + num(k) + "x и " + num(k) + "x", ""), S("Уравнението:", num(A.fix(1 + 2 * k)) + "x = " + num(P), "Сбор на подобни едночлени."), S("Реши.", "x = " + x + ", бедро " + num(A.fix(k * x)), "")]; }
    else { var t = pick([[3, 4, 5], [2, 3, 4], [5, 6, 7], [9, 12, 16], [3, 5, 7]]), u = ri(1, 4), P2 = (t[0] + t[1] + t[2]) * u; q = "Страните на триъгълник се отнасят както " + t.join(" : ") + ". Периметърът е " + P2 + " cm.";
      f = t.map(function (k2, i) { return { label: ["най-малката", "средната", "най-голямата"][i] + " =", val: k2 * u, after: "cm" }; }); why = t[0] + "x + " + t[1] + "x + " + t[2] + "x = " + P2 + " ⇒ " + (t[0] + t[1] + t[2]) + "x = " + P2 + " ⇒ x = " + u + ". Страни: " + t.map(function (k2) { return k2 * u; }).join(", ") + " cm."; st = [S("Как изразяваме страните?", t.map(function (k2) { return k2 + "x"; }).join(", "), "„Отнасят се“ — толкова равни части."), S("Уравнението:", (t[0] + t[1] + t[2]) + "x = " + P2, ""), S("Реши.", "x = " + u, "")]; }
    return { key: q, prob: q, ask: "Намери страните.", fields: f, check: false, noEqCheck: true, why: why, hints: ["Означи с x най-подходящата страна (или една част).", "Събери подобните едночлени в уравнението."], steps: st };
  }
  // 5. Хвани грешката
  function genCatch(lv) {
    var x = pick(["x", "a"]); function V(e) { var o = {}; o[x] = e; return o; } var a = nz(-6, 6), b = nz(-8, 8), c = nz(-6, 6), d = nz(-8, 8); if (a + c === 0 || b + d === 0) return genCatch(lv);
    var t = [{ c: a, v: V(2) }, { c: b, v: V(1) }, { c: c, v: V(2) }, { c: d, v: V(1) }], e = A.raw(t);
    var g = "(" + num(a) + (c < 0 ? " " + M + " " + -c : " + " + c) + ")" + x + "² + (" + num(b) + (d < 0 ? " " + M + " " + -d : " + " + d) + ")" + x, kind = pick(["unlike", "sign", "sum"]), res = str(A.norm(t)), bad = 2, why, l1 = g;
    if (kind === "unlike") { res = str([{ c: a + b + c + d, v: V(3) }]); why = "Грешката е в ред 3: " + x + "² и " + x + " НЕ са подобни — не се събират. Вярно: " + str(A.norm(t)) + "."; }
    else if (kind === "sign") { l1 = "(" + num(a) + (c < 0 ? " + " + -c : " " + M + " " + c) + ")" + x + "² + (" + num(b) + (d < 0 ? " " + M + " " + -d : " + " + d) + ")" + x; res = str(A.norm([{ c: a - c, v: V(2) }, { c: b + d, v: V(1) }])); bad = 1; why = "Грешката е в ред 2: коефициентът на " + num(c) + x + "² е " + num(c) + " — знакът се пренася заедно с него."; }
    else { res = str(A.norm([{ c: a + c + (Math.random() < 0.5 ? 1 : -1), v: V(2) }, { c: b + d, v: V(1) }])); why = "Грешката е в ред 3: " + num(a) + (c < 0 ? " " + M + " " + -c : " + " + c) + " = " + (a + c) + "."; }
    return { key: e + kind, lines: [e + " =", "= " + l1, "= " + res], bad: bad, why: why };
  }

  var MG = { genLike: genLike, genSum: genSum, genEq: genEq, genTri: genTri, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 12", title: "Събиране и изваждане на едночлени. Подобни едночлени", color: "#D0461F",
    introRule: "<b>Подобни</b> са едночлените с еднаква буквена част (същите букви със същите степени). Събираме ги, като <b>съберем коефициентите</b> и препишем буквената част: 3x² + 5x² − 6x² = 2x². Неподобни (x² и x) <b>не</b> се събират.",
    levels: [["основно", "цели коефициенти, кратки суми"], ["като в учебника", "десетични коефициенти, разменени букви, отношения"]],
    cards: [
      { title: "Подобни ли са?", n: 3, kind: "chips", gen: "genLike", rule: "Еднакви букви, еднакви степени. Редът на буквите и коефициентът нямат значение." },
      { title: "Събери", n: 4, kind: "inputs", gen: "genSum", rule: "Събери коефициентите, буквената част се преписва." },
      { title: "Уравнение", n: 3, kind: "inputs", gen: "genEq", rule: "2x + 5x = 2,1 ⇒ 7x = 2,1 ⇒ x = 0,3." },
      { title: "Триъгълник", n: 3, kind: "inputs", gen: "genTri", rule: "Изрази страните с x, събери подобните, реши уравнението." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "x² и x не са подобни. Знакът пред едночлена е част от коефициента му." }
    ],
    printLead: "Събери подобните или реши.",
    print: printFrom([genSum, genEq, genTri])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
