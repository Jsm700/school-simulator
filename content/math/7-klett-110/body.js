  // Урок 110 „Неравенства, свеждащи се до линейни“ (стр. 60–61)
  function b1(a) { return a ? "(x" + sgn(a) + Math.abs(a) + ")" : "x"; }
  function ok(t, d) { return t.all || t.none || nice(t.val, d) && Math.abs(t.val) <= 25; }
  // 1. С формулите (задача 1 и 2, зад. 1)
  function genForm(lv, frac) {
    for (;;) { var o = pick(OPS), a = nz(-6, 6), b = nz(-6, 6), c = ri(-12, 12), d = nz(-6, 6), k = pick(lv === 1 ? [0, 1] : [0, 1, 2, 3, 4]), l, r, q, X2 = T(1, "x2"), t, tail = c ? sgn(c) + Math.abs(c) : "";
      if (k === 0) { if (a === b) continue; l = add(X2, X(2 * a, a * a)); r = add(X2, X(2 * b, b * b + c)); q = b1(a) + "² " + o + " " + b1(b) + "²" + tail; }
      if (k === 1) { a = Math.abs(a); l = add(X2, T(-a * a)); r = add(X2, X(2 * b, b * b)); q = "(x " + M + " " + a + ")(x + " + a + ") " + o + " " + b1(b) + "²"; }
      if (k === 2) { if (a === d) continue; l = add(X2, X(a + d, a * d)); r = add(X2, X(2 * b, b * b)); q = b1(a) + b1(d) + " " + o + " " + b1(b) + "²"; }
      if (k === 3) { a = Math.abs(a); l = X(2 * b, b * b + a * a); r = T(c); q = b1(b) + "² " + M + " (x " + M + " " + a + ")(x + " + a + ") " + o + " " + num(c); }
      if (k === 4) { if (Math.random() < 0.5) continue; l = T(a * a); r = T(c + 10); q = b1(a) + "² " + M + " x" + b1(2 * a) + " " + o + " " + num(c + 10); }
      t = lin(q, l, r, o); if (ok(t, frac || (lv === 1 ? 2 : 4)) && !(lv === 1 && (t.all || t.none))) return t; }
  }
  // 2. Остава x² (задача 3)
  function genSq(lv) {
    if (lv === 1 && Math.random() < 0.34) return genForm(1);
    var o = pick(OPS), a = ri(2, 7), n, q, s1, R0, pos = o === ">" || o === "≥", rest;
    if (Math.random() < 0.5) { rest = -ri(1, 12); var c = rest - a * a + 1; q = "1 " + M + " (" + a + " " + M + " x)(x + " + a + ") " + o + " " + num(c); s1 = "1 " + M + " (" + a * a + " " + M + " x²) " + o + " " + num(c); R0 = "x² " + o + " " + num(rest); }
    else { a = nz(-5, 5); n = ri(1, 9); rest = -n - a * a; q = str(X(2 * a, -n)) + " " + flip(o) + " " + b1(a) + "²"; s1 = str(X(2 * a, -n)) + " " + flip(o) + " x²" + sgn(2 * a) + 2 * Math.abs(a) + "x + " + a * a; R0 = "x² " + o + " " + num(rest); }
    return { key: q, q: q, ask: "Реши неравенството.", all: pos || undefined, none: pos ? undefined : true, why: q + " ⇔ " + s1 + " ⇔ " + R0 + ". Квадратът на всяко число е ≥ 0 ⇒ " + (pos ? "x е всяко число." : "няма решение."), hints: ["Приложи формулата и направи приведение.", "Остава x². Може ли да е отрицателно?"],
      steps: [S("Приложи формулата.", s1, ""), S("Остави x² от едната страна.", R0, "Членовете с x се съкращават."), S("Възможно ли е?", pos ? "винаги ⇒ x е всяко число" : "никога ⇒ няма решение", "x² ≥ 0 за всяко x, а " + num(rest) + " е отрицателно.")] };
  }
  // 3. Произведение (задача 4, зад. 2)
  function genProd(lv) {
    var o = pick(OPS), p = ri(1, 9), q0 = nz(-9, 9), k = pick(lv === 1 ? [0, 0, 1] : [1, 2, 3, 4]), F1, F2, sg1 = 1, l2, a = 1, b = -q0;
    F1 = "(x² + " + p + ")"; F2 = "(" + lt(1, -q0) + ")";
    if (k === 1) { a = -1; b = Math.abs(q0); F2 = "(" + b + " " + M + " x)"; } if (k === 2) { sg1 = -1; F1 = "(" + M + pick([2, 3, 4]) + "x² " + M + " " + p + ")"; } if (k === 3) { a = ri(2, 5); b = nz(-9, 9); F1 = "(x⁴ + " + p + ")"; F2 = "(" + lt(a, b) + ")"; } if (k === 4) { a = ri(2, 4); b = nz(-9, 9); sg1 = -1; F1 = "(" + M + "x² " + M + " " + p + ")"; F2 = "(" + lt(a, b) + ")"; }
    if (!nice(b / a, 5)) return genProd(lv);
    var q = (Math.random() < 0.6 ? F1 + F2 : F2 + F1) + " " + o + " 0", o2 = sg1 < 0 ? flip(o) : o, t = lin(F2.slice(1, -1) + " " + o2 + " 0", X(a, b), [], o2), s0 = [S("Какъв знак има " + F1 + "?", sg1 > 0 ? "винаги положителен" : "винаги отрицателен", "Четната степен на всяко число е ≥ 0."), S("Какво следва за другия множител?", F2.slice(1, -1) + " " + o2 + " 0", sg1 > 0 ? "Делим с положително число — знакът остава." : "Делим с отрицателно число — знакът се обръща.")];
    t.key = t.iq = t.q = q; t.steps = s0.concat(t.steps.filter(function (z) { return z.f !== "само x от едната страна"; })); t.why = F1 + (sg1 > 0 ? " > 0" : " < 0") + " за всяко x ⇒ " + t.why; t.hints = ["Какъв знак има " + F1 + "?", sg1 > 0 ? "Раздели на него — знакът остава." : "Раздели на него — знакът се обръща."]; return t;
  }
  // 4. Цели решения (зад. 3–6)
  function genWhole(lv) {
    for (;;) { var t = genForm(lv === 1 ? 1 : pick([1, 2]), 6); if (t.all || t.none) continue; var up = t.sign === "<" || t.sign === "≤", incl = t.sign === "≤" || t.sign === "≥", v = t.val, I = Number.isInteger(v), e = up ? (I && !incl ? v - 1 : Math.floor(v)) : (I && !incl ? v + 1 : Math.ceil(v)), sum = null, ls = [], i;
      if (lv === 2 && Math.random() < 0.6) { if (up && e >= 2 && e <= 9) { for (i = 1; i <= e; i++) ls.push(i); } else if (!up && e <= -2 && e >= -9) { for (i = e; i <= -1; i++) ls.push(i); } else continue; sum = ls.reduce(function (x, y) { return x + y; }, 0); }
      var name = up ? "най-голямото цяло" : "най-малкото цяло", li = ls.map(num).join("; "), base = t.why.slice(0, -1) + ". ", st = t.steps.slice(), brd = I ? (incl ? num(v) + " влиза." : num(v) + " не влиза.") : "Границата не е цяло число.";
      if (sum === null) return { key: "w" + t.q, q: t.q, ask: "Намери " + name + " число, което е решение.", fields: [{ label: "x =", val: e }], check: false, noEqCheck: true, why: base + brd + " Търсеното число е " + num(e) + ".", hints: t.hints.concat([up ? "Кое е най-голямото цяло преди границата?" : "Кое е най-малкото цяло след границата?"]), steps: st.concat([S("Влиза ли границата?", brd, ""), S("Кое е търсеното число?", num(e), "")]) };
      return { key: "s" + t.q, q: t.q, ask: "Намери сбора на всички " + (up ? "естествени числа" : "цели отрицателни числа") + ", които са решения.", fields: [{ label: "=", val: sum }], check: false, noEqCheck: true, why: base + "Числата са " + li + ". Сборът е " + num(sum) + ".", hints: t.hints.concat([up ? "Естествените числа почват от 1." : "Най-голямото цяло отрицателно е −1."]), steps: st.concat([S("Кои " + (up ? "естествени" : "цели отрицателни") + " числа са решения?", li, brd), S("Колко е сборът?", num(sum), "")]) }; }
  }
  // 5. С параметър (задачи 5–7, зад. 7, 8, 10)
  function genPar(lv) {
    var o = pick(OPS), k = ri(2, 6), x0 = nz(-6, 6), c = nz(-9, 9), m = pick(lv === 1 ? [0, 0, 1] : [0, 1, 2, 2]), t, v, txt, iq;
    if (m === 0) { v = "b"; iq = num(k * x0) + " + b " + o + " 0"; t = lin(iq.replace("b", "x"), X(1, k * x0), [], o); txt = "Числото " + num(x0) + " е решение на неравенството " + k + "x + b " + o + " 0."; t.steps = [S("Замести x с " + num(x0) + ".", k + " · " + (x0 < 0 ? "(" + num(x0) + ")" : x0) + " + b " + o + " 0", "Решение значи: заместено, дава вярно неравенство."), S("Реши спрямо b.", iq + " ⇔ b " + o + " " + num(-k * x0), "")]; }
    if (m === 1) { v = "a"; if (Math.abs(x0) === 1) x0 *= 2; iq = num(x0) + "a" + sgn(c) + Math.abs(c) + " " + o + " 0"; t = lin(iq.replace("a", "x"), X(x0, c), [], o); if (!nice(t.val, 6)) return genPar(lv); txt = "Числото " + num(x0) + " е решение на неравенството ax" + sgn(c) + Math.abs(c) + " " + o + " 0."; t.steps = [S("Замести x с " + num(x0) + ".", iq, "Решение значи: заместено, дава вярно неравенство."), S("Прехвърли числото.", num(x0) + "a " + o + " " + num(-c), ""), S("Раздели на " + num(x0) + ".", "a " + t.sign + " " + dt(t.val), x0 < 0 ? "Отрицателно число — знакът се обръща." : "Положително число — знакът остава.")]; }
    if (m === 2) { v = "b"; o = pick([">", "<"]); iq = M + "b/" + k + " " + o + " " + num(x0); t = lin(M + "x/" + k + " " + o + " " + num(x0), X(-1 / k, 0), T(x0), o); t.val = -k * x0; t.sign = flip(o); txt = "Решението на уравнението " + k + "x + b = 0 е " + (o === ">" ? "по-голямо" : "по-малко") + " от " + num(x0) + "."; t.steps = [S("Колко е решението на уравнението?", "x = " + M + "b/" + k, k + "x = −b."), S("Какво неравенство получаваме?", iq, "По условие."), S("Умножи двете страни с " + num(-k) + ".", "b " + t.sign + " " + num(t.val), "Отрицателно число — знакът се обръща.")]; }
    t.key = txt; t.v = v; t.iq = iq; t.prob = txt; t.q = null; t.ask = "За кои стойности на " + v + "?"; t.why = (m === 2 ? "Решението е x = " + M + "b/" + k + ". " : "") + iq + " ⇔ " + v + " " + t.sign + " " + dt(t.val) + "."; t.hints = m === 2 ? ["Реши уравнението: изрази x чрез b.", "Умножаваш с отрицателно число — обърни знака."] : ["Замести x с " + num(x0) + ".", "Получава се неравенство за " + v + "."]; t.noSpecial = true; return t;
  }
  var MG = { genForm: genForm, genSq: genSq, genProd: genProd, genWhole: genWhole, genPar: genPar, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 110", title: "Неравенства, свеждащи се до линейни", color: "#7A8F00",
    introRule: "Прилагаме формулите и разкриваме скобите. Често <b>x² се съкращава</b> и остава линейно неравенство. Ако остане само x², помни: <b>x² ≥ 0 винаги</b>. Затова x² + 9 ≥ 0 е вярно за всяко x, а x² + 2 < 0 няма решение. Множител като <b>x² + 5</b> е винаги положителен — делим на него и знакът остава.",
    levels: [["основно", "едно действие, прости граници"], ["като в учебника", "отрицателен множител, сбор на решения, параметър"]],
    cards: [{ title: "С формулите", n: 3, kind: "ineq", gen: "genForm", rule: "Разкрий скобите — x² се съкращава." },
      { title: "Когато остане x²", n: 3, kind: "ineq", gen: "genSq", rule: "Квадратът никога не е отрицателен." },
      { title: "Произведение", n: 3, kind: "ineq", gen: "genProd", rule: "Единият множител има постоянен знак. Раздели на него." },
      { title: "Цели решения", n: 3, kind: "inputs", gen: "genWhole", rule: "Реши неравенството, после виж целите числа до границата." },
      { title: "Намери коефициента", n: 3, kind: "ineq", gen: "genPar", rule: "Замести известната стойност — получава се неравенство за коефициента." }],
    printLead: "Реши задачите.", print: printFrom([genForm, genSq, genProd, genWhole, genPar]) };
