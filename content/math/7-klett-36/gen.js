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
  // Урок 36 „Разлагане чрез комбинирано използване на различни методи“ (стр. 66–67)
  // 1. Разложи
  function genFactor(lv) {
    var x = pick(["x", "a"]), y = pick(["y", "b"]), k = ri(2, 7), p = ri(1, 4), r = ri(0, lv === 1 ? 2 : 5), q, ans, wr, why, st;
    var X = T(1, x), Y = T(p, y), d = bin(X, sc(Y, -1)), s = bin(X, Y);
    if (r === 0) { q = str(sc(sub(pw(X, 2), pw(Y, 2)), k)); ans = k + d + s; wr = [d + s, k + d + "²", k + "(" + x + "² " + M + " " + m1(Y) + ")" + s]; why = q + " = " + k + "(" + str(sub(pw(X, 2), pw(Y, 2))) + ") = " + ans + "."; st = ["Изнеси общия множител " + k + ".", "В скобата — разлика от квадрати."]; }
    else if (r === 1) { var sg = pick([1, -1]), YY = sc(Y, sg), b2 = bin(X, YY); q = str(sc(pw(add(X, YY), 2), k)); ans = k + b2 + "²"; wr = [b2 + "²", k + bin(X, sc(YY, -1)) + "²", k + d + s]; why = q + " = " + k + "(" + str(pw(add(X, YY), 2)) + ") = " + ans + "."; st = ["Изнеси общия множител " + k + ".", "В скобата — точен квадрат."]; }
    else if (r === 2) { q = str(add(sub(pw(X, 2), pw(Y, 2)), X, Y)); ans = s + "(" + x + " " + M + " " + m1(Y) + " + 1)"; wr = [s + d, s + "(" + x + " " + M + " " + m1(Y) + ")", s + "(" + x + " + " + m1(Y) + " + 1)"]; why = q + " = (" + str(sub(pw(X, 2), pw(Y, 2))) + ") + (" + str(add(X, Y)) + ") = " + d + s + " + " + s + " = " + ans + "."; st = ["Групирай x² − y² и x + y.", "Разлика от квадрати, после общата скоба (x + y). Не забравяй 1!"]; }
    else if (r === 3) { var c = ri(1, 3); q = A.raw([pw(X, 2)[0], T(-2 * c, x)[0], T(c * c)[0], sc(pw(Y, 2), -1)[0]]); var a1 = bin(X, T(-c)); ans = "(" + x + " " + M + " " + c + " " + M + " " + m1(Y) + ")(" + x + " " + M + " " + c + " + " + m1(Y) + ")"; wr = [a1 + "²" + " " + M + " " + m1(Y) + "²", "(" + x + " " + M + " " + c + " " + M + " " + m1(Y) + ")²", "(" + x + " + " + c + " " + M + " " + m1(Y) + ")(" + x + " + " + c + " + " + m1(Y) + ")"]; why = q + " = " + a1 + "² " + M + " " + pq(Y) + "² = " + ans + "."; st = ["Първите три члена са точен квадрат: " + a1 + "².", "Остава разлика от квадрати."]; }
    else if (r === 4) { q = str(sub(pw(X, 3), mul(X, pw(Y, 2)))); ans = x + d + s; wr = [x + d + "²", d + s, x + "(" + x + "² " + M + " " + m1(Y) + ")" + s]; why = q + " = " + x + "(" + str(sub(pw(X, 2), pw(Y, 2))) + ") = " + ans + "."; st = ["Изнеси " + x + ".", "Разлика от квадрати."]; }
    else { var kk = ri(2, 4), c2 = ri(1, 3); q = str(sc(sub(pw(X, 3), T(c2 * c2 * c2)), kk)); ans = kk + bin(X, T(-c2)) + "(" + str(add(pw(X, 2), T(c2, x), T(c2 * c2))) + ")"; wr = [kk + bin(X, T(-c2)) + "(" + str(add(pw(X, 2), T(-c2, x), T(c2 * c2))) + ")", bin(X, T(-c2)) + "(" + str(add(pw(X, 2), T(c2, x), T(c2 * c2))) + ")", kk + bin(X, T(-c2)) + "³"]; why = q + " = " + kk + "(" + x + "³ " + M + " " + c2 * c2 * c2 + ") = " + ans + "."; st = ["Изнеси " + kk + ".", "Разлика от кубове."]; }
    return Q(q, q, ans, wr, why, { ask: "Разложи на множители.", wrong: "Не е това. Първо изнеси общия множител (ако има), после търси формула или групиране — докрай.", steps: st.map(function (t, i) { return S(i ? "После?" : "Откъде започваме?", t, ""); }).concat([S("Резултатът:", ans, "")]) });
  }
  // 2. Кой не е множител?
  function genNot(lv) {
    var x = pick(["a", "x"]), p = ri(1, 4), q = ri(1, 5), kind = ri(0, lv === 1 ? 1 : 2), fs, wr;
    var Pp = bin(T(1, x), T(p)), Pm = bin(T(1, x), T(-p));
    if (kind === 0) { fs = [Pp, Pm, bin(T(1, x), T(q === p ? q + 1 : q))]; wr = [Pp + "²", bin(T(1, x), T(-(q === p ? q + 1 : q))), "(" + x + "² + " + p * p + ")"]; }
    else if (kind === 1) { fs = [x, Pp, Pm]; wr = [Pp + "²", x + "²", "(" + x + "² + " + p * p + ")"]; }
    else { fs = [Pp + "³", Pm]; wr = [Pm + "²", "(" + x + " + " + (p + 1) + ")", "(" + x + "² + " + p * p + ")"]; }
    var e = T(1), parts = [];
    if (kind === 0) { e = mul(add(T(1, x), T(p)), add(T(1, x), T(-p)), add(T(1, x), T(q === p ? q + 1 : q))); }
    else if (kind === 1) { e = mul(T(1, x), add(T(1, x), T(p)), add(T(1, x), T(-p))); }
    else e = mul(pw(add(T(1, x), T(p)), 3), add(T(1, x), T(-p)));
    var qq = str(e), right = pick(wr), good = kind === 2 ? [Pp + "²", Pm, Pp] : fs.slice();
    var opts = shuffle(good).slice(0, 3);
    var full = kind === 2 ? Pp + "³" + Pm : fs.join("");
    return { key: qq + right, q: qq, ask: "Кой от изразите НЕ е множител в разлагането?", opts: opts.concat([right]), ans: right, why: qq + " = " + full + ". " + right + " не е сред множителите.",
      wrong: "Този е множител. Разложи докрай и сравни.", steps: [S("Разложи.", full, "Групирай, изнеси общ множител, приложи формула."), S("Кой липсва?", right, "")] };
  }
  // 3. Разложи и пресметни
  function genValue(lv) {
    var r = lv === 1 ? 0 : ri(0, 1);
    if (r === 0) { // x³ − xy² + x² − y² = (x − y)(x + y)(x + 1)
      var xv = ri(3, 12), yv = ri(1, xv - 1); if (lv === 2) { var n = ri(1, 2); xv = xv + n / 3; yv = yv + (3 - n) / 3; }
      var res = A.fix((xv - yv) * (xv + yv) * (xv + 1)); if (Math.abs(res - Math.round(res)) > 1e-6) return genValue(lv);
      var fx = function (v) { return Number.isInteger(v) ? String(v) : Math.floor(v) + " " + Math.round((v - Math.floor(v)) * 3) + "/3"; };
      var q = "x³ " + M + " xy² + x² " + M + " y²";
      return { key: q + xv + yv, q: q, ask: "Разложи и пресметни при x = " + fx(xv) + ", y = " + fx(yv) + ".", fields: [{ label: "=", val: Math.round(res), wide: true }], check: false, noEqCheck: true,
        why: q + " = x(x² " + M + " y²) + (x² " + M + " y²) = (x² " + M + " y²)(x + 1) = (x " + M + " y)(x + y)(x + 1) = " + num(A.fix(xv - yv)) + " · " + num(A.fix(xv + yv)) + " · " + num(A.fix(xv + 1)) + " = " + num(Math.round(res)) + ".",
        hints: ["Групирай x³ − xy² и x² − y².", "Получава се (x − y)(x + y)(x + 1)."],
        steps: [S("Групирай.", "x(x² " + M + " y²) + (x² " + M + " y²)", ""), S("Изнеси общата скоба.", "(x² " + M + " y²)(x + 1) = (x " + M + " y)(x + y)(x + 1)", ""), S("Замести.", num(A.fix(xv - yv)) + " · " + num(A.fix(xv + yv)) + " · " + num(A.fix(xv + 1)) + " = " + num(Math.round(res)), "")] };
    }
    var a = pick([1001, 10001, 101, 2001, 501]), c = 1;
    var q2 = "(a³ " + M + " 3a² + 3a " + M + " 1)/(a² " + M + " 2a + 1)";
    return { key: q2 + a, q: q2, ask: "Пресметни при a = " + a + ".", fields: [{ label: "=", val: a - 1, wide: true }], check: false, noEqCheck: true,
      why: "Числителят е (a " + M + " 1)³, знаменателят — (a " + M + " 1)². Остава a " + M + " 1 = " + (a - 1) + ".", hints: ["Числителят е куб на двучлен, знаменателят — квадрат."],
      steps: [S("Разложи числителя.", "(a " + M + " 1)³", "a³ − 3a²b + 3ab² − b³"), S("Разложи знаменателя.", "(a " + M + " 1)²", ""), S("Съкрати и замести.", "a " + M + " 1 = " + (a - 1), "")] };
  }
  // 4. На какво се дели винаги?
  var DIV = [["n³ " + M + " n", function (n) { return n * n * n - n; }, "n(n − 1)(n + 1) — три поредни числа"], ["n⁴ " + M + " n²", function (n) { return n * n * n * n - n * n; }, "n²(n − 1)(n + 1)"],
    ["(2n + 3)² " + M + " (2n " + M + " 2)²", function (n) { return Math.pow(2 * n + 3, 2) - Math.pow(2 * n - 2, 2); }, "(2n + 3 − 2n + 2)(2n + 3 + 2n − 2) = 5(4n + 1)"],
    ["(3n " + M + " 2)² " + M + " (2 " + M + " n)²", function (n) { return Math.pow(3 * n - 2, 2) - Math.pow(2 - n, 2); }, "(3n − 2 − 2 + n)(3n − 2 + 2 − n) = (4n − 4) · 2n = 8n(n − 1)"],
    ["(3n " + M + " 1)³ " + M + " 8", function (n) { return Math.pow(3 * n - 1, 3) - 8; }, "(3n − 1 − 2)((3n − 1)² + 2(3n − 1) + 4) = 3(n − 1)(…)"],
    ["n⁵ " + M + " n", function (n) { return Math.pow(n, 5) - n; }, "n(n − 1)(n + 1)(n² + 1)"]];
  function genDiv(lv) {
    var d = pick(lv === 1 ? DIV.slice(0, 3) : DIV), g = 0; for (var n = 2; n < 40; n++) g = L.gcd(g, d[1](n));
    var cand = [2, 3, 4, 5, 6, 8, 9, 10, 12, 16], chips = cand.map(function (c) { return { t: String(c), ok: g % c === 0 }; });
    return { key: d[0], q: d[0], ask: "n е цяло число. Отбележи ВСИЧКИ числа, на които изразът се дели винаги.", chips: chips,
      why: d[0] + " = " + d[2] + ". Винаги се дели на " + cand.filter(function (c) { return g % c === 0; }).join(", ") + ".", wrong: "Не съвсем. Разложи на множители и виж кой множител е винаги кратен на кое число. Пробвай и с n = 2, 3.",
      steps: [S("Разложи.", d[2], ""), S("Пробвай с малки n.", "n = 2: " + d[1](2) + ";  n = 3: " + d[1](3) + ";  n = 4: " + d[1](4), "Общите делители на тези числа са кандидатите."), S("Отговор:", cand.filter(function (c) { return g % c === 0; }).join(", "), "")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) {
    var x = pick(["x", "a"]), y = pick(["y", "b"]), k = ri(2, 6), p = ri(1, 4), r = ri(0, 2), X = T(1, x), Y = T(p, y), L0, Ls, bad, why, j;
    if (r === 0) { L0 = str(sc(sub(pw(X, 2), pw(Y, 2)), k)); Ls = [k + "(" + str(sub(pw(X, 2), pw(Y, 2))) + ")", k + bin(X, sc(Y, -1)) + bin(X, Y)]; }
    else if (r === 1) { L0 = str(sc(pw(add(X, sc(Y, -1)), 2), k)); Ls = [k + "(" + str(pw(add(X, sc(Y, -1)), 2)) + ")", k + bin(X, sc(Y, -1)) + "²"]; }
    else { L0 = str(add(sub(pw(X, 2), pw(Y, 2)), X, Y)); Ls = ["(" + x + " " + M + " " + m1(Y) + ")(" + x + " + " + m1(Y) + ") + (" + x + " + " + m1(Y) + ")", "(" + x + " + " + m1(Y) + ")(" + x + " " + M + " " + m1(Y) + " + 1)"]; }
    j = ri(0, 1); bad = j + 1; var W = Ls.slice();
    if (r === 0) { if (j === 0) { W[0] = k + "(" + x + "² " + M + " " + m1(Y) + ")"; W[1] = k + "(" + x + " " + M + " " + m1(Y) + ")(" + x + " + " + m1(Y) + ")"; why = "Грешката е в ред 2: при изнасяне на " + k + " в скобата остава " + str(sub(pw(X, 2), pw(Y, 2))) + " — " + pq(Y) + "² = " + str(pw(Y, 2)) + "."; }
      else { W[1] = k + bin(X, sc(Y, -1)) + "²"; why = "Грешката е в ред 3: a² − b² = (a − b)(a + b), а не (a − b)²."; } }
    if (r === 1) { if (j === 0) { W[0] = k + "(" + str(add(pw(X, 2), pw(Y, 2))) + ")"; W[1] = k + bin(X, sc(Y, -1)) + "²"; why = "Грешката е в ред 2: изчезнал е средният член. Вярно: " + k + "(" + str(pw(add(X, sc(Y, -1)), 2)) + ")."; }
      else { W[1] = k + bin(X, sc(Y, -1)) + bin(X, Y); why = "Грешката е в ред 3: a² − 2ab + b² = (a − b)², а не (a − b)(a + b)."; } }
    if (r === 2) { if (j === 0) { W[0] = "(" + x + " " + M + " " + m1(Y) + ")² + (" + x + " + " + m1(Y) + ")"; W[1] = "(" + x + " " + M + " " + m1(Y) + ")(" + x + " " + M + " " + m1(Y) + " + 1)"; why = "Грешката е в ред 2: x² − y² е разлика от квадрати (x − y)(x + y), а не (x − y)²."; bad = 1; W[1] = "(" + x + " + " + m1(Y) + ")(" + x + " " + M + " " + m1(Y) + " + 1)"; }
      else { W[1] = "(" + x + " + " + m1(Y) + ")(" + x + " " + M + " " + m1(Y) + ")"; why = "Грешката е в ред 3: от второто събираемо (x + y) при изнасяне остава 1 — не изчезва. Вярно: (x + y)(x − y + 1)."; } }
    return { key: L0 + r + j, lines: [L0 + " =", "= " + W[0], "= " + W[1]], bad: bad, why: why };
  }

  var MG = { genFactor: genFactor, genNot: genNot, genValue: genValue, genDiv: genDiv, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 36", title: "Разлагане чрез комбиниране на методите", color: "#D0461F",
    introRule: "Ред на действие: <b>1)</b> изнеси общия множител; <b>2)</b> търси формула; <b>3)</b> групирай. Разлагай <b>докрай</b>: 5x² − 5y² = 5(x² − y²) = 5(x − y)(x + y).",
    levels: [["основно", "общ множител + формула, x² − y² + x + y"], ["като в учебника", "точен квадрат в група, кубове, съкращаване, делимост"]],
    cards: [
      { title: "Разложи", n: 4, kind: "quiz", gen: "genFactor", rule: "Общ множител → формула → групиране. Докрай." },
      { title: "Кой не е множител?", n: 3, kind: "quiz", gen: "genNot", rule: "Разложи докрай и сравни с вариантите." },
      { title: "Разложи и пресметни", n: 3, kind: "inputs", gen: "genValue", rule: "Разложи първо — после числата стават лесни." },
      { title: "На какво се дели?", n: 3, kind: "chips", gen: "genDiv", rule: "n³ − n = (n − 1)n(n + 1) — три поредни числа: едното е четно, едното се дели на 3 → дели се на 6." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Провери всяка формула. Член, равен на общата скоба, оставя 1." }
    ],
    printLead: "Разложи на множители или пресметни.",
    print: printFrom([genFactor, genNot, genValue, genDiv])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
