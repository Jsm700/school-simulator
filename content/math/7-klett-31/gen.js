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
  // Урок 31 „Разлагане на многочлени на множители чрез изнасяне на общ множител“ (стр. 58–59)
  // многочлен с общ множител G: G · (вътрешни членове)
  function mk(lv) {
    var g = lv === 1 ? pick([2, 3, 4, 5, 6]) : pick([2, 3, 4, 5, 6, 7, 8, 9, 12]), vars = lv === 1 ? pick([["x"], ["a"], ["x", "y"]]) : pick([["x", "y"], ["a", "b"], ["x", "y"]]);
    var gv = {}; vars.forEach(function (v) { gv[v] = lv === 1 ? ri(0, 1) : ri(0, 2); }); if (!A.vstr(gv)) gv[vars[0]] = 1;
    var n = lv === 1 ? pick([2, 2, 3]) : 3, inner = [], used = {};
    for (var i = 0; i < n; i++) { var v = {}; vars.forEach(function (w) { v[w] = ri(0, 2); }); var k = A.vkey(v); if (used[k]) { i--; continue; } used[k] = 1; inner.push({ c: (i === 0 ? 1 : pick([1, -1])) * ri(1, 7), v: v }); }
    if (lv === 2 && Math.random() < 0.4) { var ck = A.vkey({}); if (!used[ck]) inner[n - 1] = { c: pick([1, -1]), v: {} }; } // член, равен на ±G → остава 1
    inner = A.norm(inner); if (inner.length < 2 || inner[0].c < 0) return mk(lv);
    // вътрешните да нямат общ множител
    var cg = inner.reduce(function (s, t) { return L.gcd(s, t.c); }, 0); if (cg > 1) return mk(lv);
    var min = {}; vars.forEach(function (w) { min[w] = Math.min.apply(null, inner.map(function (t) { return t.v[w] || 0; })); }); if (vars.some(function (w) { return min[w] > 0; })) return mk(lv);
    var G = [{ c: g, v: gv }], P = mul(G, inner);
    return { G: G, inner: inner, P: P, ptxt: str(P), ftxt: m1(G) + "(" + str(inner) + ")" };
  }
  function stepsF(o) { return [S("Кой е най-големият общ делител на коефициентите?", String(o.G[0].c), "НОД на " + o.P.map(function (t) { return Math.abs(t.c); }).join(", ") + "."),
    S("Коя е най-ниската степен на всяка буква, която я има във ВСИЧКИ членове?", A.vstr(o.G[0].v) || "няма обща буква", "Буква, която липсва в някой член, не влиза в общия множител."),
    S("Изнеси общия множител.", o.ptxt + " = " + o.ftxt, "Всеки член се дели на " + m1(o.G) + "."), S("Провери, като умножиш обратно.", str(mul(o.G, o.inner)), "")]; }
  // 1. Кой е общият множител?
  function genGcf(lv) {
    var o = mk(lv), g = o.G[0], wrong = [];
    wrong.push(m1([{ c: g.c > 2 && g.c % 2 === 0 ? g.c / 2 : g.c * 2, v: g.v }]));
    var hv = {}; for (var k in g.v) hv[k] = g.v[k] + 1; wrong.push(m1([{ c: g.c, v: hv }]));
    var lv2 = {}, any = 0; for (k in g.v) if (g.v[k] > 0) { lv2[k] = g.v[k] - 1; any = 1; } wrong.push(m1([{ c: g.c, v: lv2 }]));
    wrong.push(m1([{ c: 1, v: g.v }]));
    return Q(o.ptxt, o.ptxt, m1(o.G), shuffle(wrong), o.ptxt + " = " + o.ftxt + ".", { ask: "Кой е най-големият общ множител?", wrong: "Не е това. НОД на коефициентите и най-ниската степен на всяка буква, която я има във всички членове.", steps: stepsF(o) });
  }
  // 2. Какво остава в скобата?
  function genBracket(lv) {
    var o = mk(lv);
    return { key: o.ptxt, q: o.ptxt + " = " + m1(o.G) + "(…)", ask: "Какво остава в скобата? Попълни коефициентите (знака в кутийката).", fields: o.inner.map(function (t) { return { label: "", val: t.c, after: A.vstr(t.v) }; }), check: false, noEqCheck: true,
      why: o.ptxt + " = " + o.ftxt + ". Провери: умножи обратно.", hints: ["Раздели всеки член на " + m1(o.G) + ".", "Член, равен на общия множител, оставя в скобата 1 (или −1)."], steps: stepsF(o) };
  }
  // 3. Общ множител — скоба
  function genBrk(lv) {
    var x = pick(["x", "a"]), y = pick(["y", "b"]), r = lv === 1 ? ri(0, 1) : ri(0, 3), p = ri(2, 5), q = ri(1, 5), u = ri(2, 6), w = nz(-5, 5);
    var B = bin(T(p, y), T(q)), Bn = bin(T(-p, y), T(-q)), q0, ans, wr, why;
    if (r === 0) { q0 = u + x + B + A.mt({ c: w, v: {} }, false) + B; ans = B + "(" + u + x + A.mt({ c: w, v: {} }, false) + ")"; wr = [B + "(" + u + x + A.mt({ c: -w, v: {} }, false) + ")", B + "²(" + u + x + A.mt({ c: w, v: {} }, false) + ")", "(" + u + x + A.mt({ c: w, v: {} }, false) + ")(" + p + y + ")"]; why = "Общият множител е цялата скоба " + B + "."; }
    else if (r === 1) { var X = bin(T(1, x), T(-1, y)), Xr = bin(T(1, y), T(-1, x)); q0 = u + x + X + " " + M + " " + Xr; ans = X + "(" + u + x + " + 1)"; wr = [X + "(" + u + x + " " + M + " 1)", X + "(" + u + x + ")", Xr + "(" + u + x + " + 1)"]; why = Xr + " = " + M + X + ", затова " + M + " " + Xr + " = + " + X + ". Изнасяме " + X + " и остава " + u + x + " + 1."; }
    else if (r === 2) { var C = bin(T(1, x), T(q)); q0 = C + "³ " + M + " " + C + "²"; ans = C + "²(" + x + " + " + (q - 1) + ")"; if (q === 1) ans = C + "² · " + x; wr = [C + "²(" + x + " + " + q + ")", C + "(" + x + " + " + (q - 1) + ")", C + "²(" + x + " " + M + " 1)"]; why = C + "³ " + M + " " + C + "² = " + C + "²(" + C.slice(1, -1) + " " + M + " 1) = " + ans + "."; }
    else { var D = bin(T(1, y), T(-q)), k = ri(2, 4); q0 = k + x + D + " + " + u + bin(T(q), T(-1, y)); ans = D + "(" + k + x + " " + M + " " + u + ")";
      wr = [D + "(" + k + x + " + " + u + ")", D + "(" + u + " " + M + " " + k + x + ")", D + "(" + u + x + " " + M + " " + k + ")"];
      why = "(" + q + " " + M + " " + y + ") = " + M + D + ", значи " + u + "(" + q + " " + M + " " + y + ") = " + M + " " + u + D + ". Изнасяме " + D + ": " + ans + "."; }
    return Q(q0, q0, ans, wr, why, { ask: "Разложи на множители.", wrong: "Не е това. Общият множител може да е цяла скоба. Ако скобите са (x − y) и (y − x) — изнеси минус: (y − x) = −(x − y).",
      steps: [S("Кое е общото в двата члена?", r === 1 || r === 3 ? "почти еднакви скоби — изнеси минус от едната" : "скобата", ""), S("Изнеси я.", ans, why)] });
  }
  // 4. Пресметни умно
  function genCalc(lv) {
    var a, b, c, q, res, why;
    if (lv === 1 || Math.random() < 0.5) { a = ri(11, 99); b = ri(11, 89); c = 100 - b; if (Math.random() < 0.5) c = 10 * ri(2, 9) - b; if (c <= 0) return genCalc(lv);
      q = Math.random() < 0.5 ? a + " · " + b + " + " + c + " · " + a : a + " · " + b + " + " + a + " · " + c; res = a * (b + c); why = q + " = " + a + "(" + b + " + " + c + ") = " + a + " · " + (b + c) + " = " + res + "."; }
    else { a = pick([3.4, 2.5, 1.2, 0.8, 4.5]); b = pick([0.928, 1.25, 2.6, 0.75]); var d = pick([0.2, 0.25, 1, 0.5]); c = A.fix(b + d);
      q = num(a) + " · " + num(b) + " " + M + " " + num(c) + " · " + num(a); res = A.fix(a * (b - c)); why = q + " = " + num(a) + "(" + num(b) + " " + M + " " + num(c) + ") = " + num(a) + " · (" + num(A.fix(b - c)) + ") = " + num(res) + "."; }
    return { key: q, q: q, ask: "Пресметни, като изнесеш общ множител.", fields: [{ label: "=", val: res, wide: true }], check: false, noEqCheck: true, why: why, hints: ["Кое число се повтаря в двете произведения?"],
      steps: [S("Кое число се повтаря?", "общият множител", ""), S("Изнеси го и пресметни.", why, "Скобата става кръгло число.")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) {
    var o = mk(lv), bad, why;
    var hasOne = o.inner.some(function (t) { return !A.vstr(t.v) && Math.abs(t.c) === 1; });
    var gtx = m1(o.G), l1terms = o.inner.map(function (t, i) { return (i === 0 ? (t.c < 0 ? M : "") : (t.c < 0 ? " " + M + " " : " + ")) + gtx + " · " + (A.vstr(t.v) || Math.abs(t.c) !== 1 ? m1(A.abs1([t])) : "1"); });
    var inner2 = o.inner, kind = hasOne && Math.random() < 0.6 ? "one" : pick(["coef", "sign"]);
    if (kind === "one") { inner2 = o.inner.filter(function (t) { return A.vstr(t.v) || Math.abs(t.c) !== 1; }); bad = 2; why = "Грешката е в ред 3: членът, равен на общия множител, оставя в скобата 1 — не изчезва. Вярно: " + o.ftxt + "."; }
    else if (kind === "coef") { var j = ri(0, o.inner.length - 1); inner2 = o.inner.map(function (t, i) { return i === j ? { c: t.c * (Math.abs(t.c) === 1 ? 2 : 1) + (Math.abs(t.c) === 1 ? 0 : (t.c > 0 ? 1 : -1)), v: t.v } : t; }); bad = 1;
      why = "Грешката е в ред 2: " + gtx + " · " + m1(A.abs1([inner2[j]])) + " не дава " + m1(A.abs1(mul(o.G, [o.inner[j]]))) + ". Вярно: " + o.ftxt + "."; }
    else { var j2 = ri(1, o.inner.length - 1); inner2 = o.inner.map(function (t, i) { return i === j2 ? { c: -t.c, v: t.v } : t; }); bad = 2; why = "Грешката е в ред 3: сменен е знакът на един член. Вярно: " + o.ftxt + "."; }
    var l1 = kind === "coef" ? inner2.map(function (t, i) { return (i === 0 ? (t.c < 0 ? M : "") : (t.c < 0 ? " " + M + " " : " + ")) + gtx + " · " + (A.vstr(t.v) || Math.abs(t.c) !== 1 ? m1(A.abs1([t])) : "1"); }).join("") : l1terms.join("");
    var l2 = gtx + "(" + A.raw(inner2) + ")";
    return { key: o.ptxt + kind, lines: [o.ptxt + " =", "= " + l1, "= " + l2], bad: bad, why: why };
  }

  var MG = { genGcf: genGcf, genBracket: genBracket, genBrk: genBrk, genCalc: genCalc, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 31", title: "Разлагане чрез изнасяне на общ множител", color: "#D0461F",
    introRule: "Изнасяме <b>НОД на коефициентите</b> и <b>най-ниската степен</b> на всяка буква, която я има във всички членове: 8x²y + 12xy² − 20xy = 4xy(2x + 3y − 5). Общият множител може да е и цяла скоба.",
    levels: [["основно", "една-две букви, общ множител — число или скоба"], ["като в учебника", "степени, член, равен на общия множител, (x − y) и (y − x), десетични"]],
    cards: [
      { title: "Кой е общият множител?", n: 4, kind: "quiz", gen: "genGcf", rule: "НОД на коефициентите × най-ниските степени на общите букви." },
      { title: "Какво остава в скобата?", n: 4, kind: "inputs", gen: "genBracket", rule: "Раздели всеки член на общия множител. Член, равен на него, оставя 1." },
      { title: "Скобата е общият множител", n: 3, kind: "quiz", gen: "genBrk", rule: "2x(3y + 1) − 3(3y + 1) = (3y + 1)(2x − 3). А (y − x) = −(x − y)." },
      { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genCalc", rule: "32 · 46 + 54 · 32 = 32(46 + 54) = 3200." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Провери всеки член: умножи обратно. Член не може да изчезне." }
    ],
    printLead: "Разложи на множители или пресметни.",
    print: printFrom([genGcf, genBracket, genBrk, genCalc])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
