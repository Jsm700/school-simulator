// 7. клас (Клет), урок 53 „Задачи от работа“ (стр. 93–95; упражнение 54)
// Всяка задача от карти 3–5 носи подробно решение (t.steps): въпрос „какво би направил?“ → стъпка → „Защо?“
(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var M = L.M, ri = L.ri, pick = L.pick, num = L.num, rtext = L.rtext, shuffle = L.shuffle, frac = L.frac, gcd = L.gcd;
  function lcm(a, b) { return a / gcd(a, b) * b; }
  function hm(h) { var H = Math.floor(h + 1e-9), m = Math.round((h - H) * 60); return (H ? H + " h" : "") + (H && m ? " " : "") + (m ? m + " min" : "") || "0 h"; }
  function S(q, f, w) { return { q: q, f: f, w: w }; }
  function two(right, c) { var o = []; c.forEach(function (v) { if (v !== right && o.indexOf(v) < 0 && o.length < 2) o.push(v); }); return o; }

  // ---------- фигура: триъгълникът A = N · T ----------
  function tri() {
    return { html: '<svg viewBox="0 0 220 110" width="100%" style="max-width:220px;display:block;margin:0 auto" font-family="Nunito,Arial" font-weight="800">' +
      '<path d="M110 8 L206 100 L14 100 Z" fill="#FFF3E8" stroke="#E8743B" stroke-width="3"/><line x1="52" y1="62" x2="168" y2="62" stroke="#E8743B" stroke-width="3"/><line x1="110" y1="62" x2="110" y2="100" stroke="#E8743B" stroke-width="3"/>' +
      '<text x="110" y="52" font-size="22" text-anchor="middle" fill="#17233B">A</text><text x="80" y="90" font-size="22" text-anchor="middle" fill="#17233B">N</text><text x="140" y="90" font-size="22" text-anchor="middle" fill="#17233B">T</text></svg>' };
  }

  // ---------- задачите ----------
  // всяка връща: key, prob, varText, cellQ, cell, cellWrong, cellWhy, eq, eqWrong, eqWhy, root, final, unit, ans, pre[], solve[]
  function together() {
    var pr = pick([[2, 3], [3, 6], [4, 12], [6, 3], [10, 15], [4, 6], [6, 12], [5, 20], [12, 24], [12, 6], [20, 30]]), a = pr[0], b = pr[1];
    var u = pick(["h", "дни"]), x = a * b / (a + b); if (Math.abs(x * 60 - Math.round(x * 60)) > 1e-9) return together(); var mins = u === "h" && !Number.isInteger(x);
    if (!mins && !Number.isInteger(x)) u = "h", mins = true;
    var who = pick([["Иван", "Петър"], ["Мая", "Ния"], ["майсторът", "чиракът"]]), Lc = lcm(a, b), sa = Lc / a, sb = Lc / b;
    var uw = u === "h" ? "часа" : "дни";
    return { key: "t" + a + b + u, prob: cap(who[0]) + " може да свърши дадена работа за " + a + " " + uw + ", а " + who[1] + " — за " + b + " " + uw + ". За колко " + (mins ? "минути" : uw) + " ще я свършат, ако работят заедно?",
      varText: "x " + (u === "h" ? "h" : "дни") + " — времето, за което двамата я свършват заедно (x > 0)",
      cellQ: "Каква част от работата върши " + who[1] + " за x " + (u === "h" ? "h" : "дни") + "?", cell: "x/" + b, cellWrong: [b + "x", "x/" + a], cellWhy: "Нормата на " + who[1] + " е 1/" + b + " от работата за 1 " + (u === "h" ? "час" : "ден") + ". За x: A = N · T = 1/" + b + " · x = x/" + b + ".",
      eq: "x/" + a + " + x/" + b + " = 1", eqWrong: [a + "x + " + b + "x = 1", "x/" + a + " = x/" + b], eqWhy: "Двете части заедно правят цялата работа, а тя е 1.",
      root: x, final: mins ? Math.round(x * 60) : x, unit: mins ? "min" : uw,
      pre: [S("Количеството работа не е дадено. Колко я приемаме?", "A = 1", "Когато не знаем колко е работата (колко текст, колко стена…), удобно е цялата да е 1, а всеки да върши част от нея."),
        S("Каква част върши " + who[0] + " за 1 " + (u === "h" ? "час" : "ден") + "?", "N = 1/" + a, "От A = N · T: N = A : T = 1 : " + a + ". За 1 " + (u === "h" ? "час" : "ден") + " — една " + a + "-та от работата.")],
      solve: [S("Как се махат знаменателите?", "x/" + a + " + x/" + b + " = 1   | · " + Lc, "Умножаваме двете страни по най-малкото общо кратно на " + a + " и " + b + "."),
        S(null, sa + "x + " + sb + "x = " + Lc, Lc + " : " + a + " = " + sa + ", " + Lc + " : " + b + " = " + sb + "."),
        S(null, (sa + sb) + "x = " + Lc + "  ⇒  x = " + rtext(x), "Събираме подобните и делим на " + (sa + sb) + ".")],
      ansText: mins ? rtext(x) + " h = " + hm(x) + " = " + Math.round(x * 60) + " min." : "Заедно я свършват за " + num(x) + " " + uw + "." };
  }
  function alone() {
    for (;;) {
      var a = pick([6, 8, 10, 12, 15, 20]), b = pick([6, 8, 10, 12, 15, 20, 30]), k = ri(1, 6); if (a === b || k >= b) continue;
      var x = (b - k) * a / (a + b); if (!Number.isInteger(x) || x < 1) continue;
      var Lc = lcm(a, b), sa = Lc / a, sb = Lc / b;
      return { key: "a" + a + b + k, prob: "Митко може да свърши дадена работа за " + a + " дни, а Вальо — за " + b + " дни. Вальо работил сам " + k + " " + (k === 1 ? "ден" : "дни") + ", след което се включил и Митко. За колко дни е свършена цялата работа?",
        varText: "x дни — колко дни са работили заедно (x > 0)", cellQ: "Колко дни общо е работил Вальо?", cell: "x + " + k, cellWrong: ["x " + M + " " + k, "x"], cellWhy: "Вальо работи " + k + " дни сам и още x дни с Митко: x + " + k + ". Значи върши (x + " + k + ")/" + b + " от работата.",
        eq: "x/" + a + " + (x + " + k + ")/" + b + " = 1", eqWrong: ["x/" + a + " + x/" + b + " = 1", "x/" + a + " + (x " + M + " " + k + ")/" + b + " = 1"], eqWhy: "Частта на Митко (x дни) плюс частта на Вальо (x + " + k + " дни) е цялата работа — 1.",
        root: x, final: x + k, unit: "дни",
        pre: [S("Колко приемаме цялата работа?", "A = 1", "Количеството не е дадено → цялата работа = 1."),
          S("Каква част върши всеки за 1 ден?", "Митко: 1/" + a + ",   Вальо: 1/" + b, "N = A : T = 1 : T.")],
        solve: [S("Как се махат знаменателите?", "x/" + a + " + (x + " + k + ")/" + b + " = 1   | · " + Lc, "НОК на " + a + " и " + b + " е " + Lc + "."),
          S(null, sa + "x + " + sb + "(x + " + k + ") = " + Lc, "Числителят x + " + k + " остава в скоби — умножава се целият."),
          S(null, (sa + sb) + "x + " + sb * k + " = " + Lc + "  ⇒  x = " + x, "Пренасяме " + sb * k + " отдясно със сменен знак и делим на " + (sa + sb) + ".")],
        ansText: "x = " + x + " дни заедно — но въпросът е за цялата работа: " + x + " + " + k + " = " + (x + k) + " дни." };
    }
  }
  function late() {
    for (;;) {
      var p = pick([20, 25, 30, 40, 50]), q = p - pick([5, 10]), k = ri(5, 12), d = ri(1, 3), m = k - d;
      var x = k + q * d / (p - q); if (!Number.isInteger(x) || x <= k || q <= 0) continue;
      return { key: "l" + p + q + k + d, prob: "Шивашка фирма приела поръчка за костюми, която трябвало да изработва по " + p + " костюма на ден. След " + k + " дни започнала да произвежда по " + q + " на ден и изпълнила поръчката с " + d + " " + (d === 1 ? "ден" : "дни") + " закъснение. Колко костюма е била поръчката?",
        varText: "x дни — срокът по план (x > " + k + ")", cellQ: "Колко дни е шила по " + q + " костюма на ден?", cell: "x " + M + " " + m, cellWrong: ["x " + M + " " + (k + d), "x + " + d], cellWhy: "Общо е шила x + " + d + " дни (със закъснението). Първите " + k + " са по " + p + ", остават x + " + d + " " + M + " " + k + " = x " + M + " " + m + ".",
        eq: p + "x = " + p * k + " + " + q + "(x " + M + " " + m + ")", eqWrong: [p + "x = " + p * k + " + " + q + "(x " + M + " " + (k + d) + ")", p + "x = " + q + "(x " + M + " " + m + ")"], eqWhy: "Поръчката е една и съща: по план " + p + "x; в действителност " + p + " · " + k + " = " + p * k + " за първите дни плюс " + q + "(x " + M + " " + m + ").",
        root: x, final: p * x, unit: "костюма",
        pre: [S("Тук количеството работа дадено ли е?", "A = N · T", "Не знаем колко са костюмите, но знаем нормата по план — по " + p + " на ден. Затова неизвестното е срокът, а поръчката е " + p + "x.")],
        solve: [S("Как се разкриват скобите?", p + "x = " + p * k + " + " + q + "x " + M + " " + q * m, q + " умножава и x, и " + m + "."),
          S(null, (p - q) + "x = " + (p * k - q * m) + "  ⇒  x = " + x, "Членовете с x — вляво, числата — вдясно, със сменен знак.")],
        ansText: "x = " + x + " дни е срокът, но питат за костюмите: " + p + " · " + x + " = " + p * x + " костюма." };
    }
  }
  function crew() {
    for (;;) {
      var n = pick([4, 6, 8, 10, 12]), T = pick([3, 4, 5, 6, 9]), T2 = pick([2, 3, 4, 6]); if (T2 >= T) continue;
      var tot = n * T; if (tot % T2) continue; var x = tot / T2 - n; if (x < 1) continue;
      return { key: "c" + n + T + T2, prob: "Бригада от " + n + " работници може да свърши дадена работа за " + T + " дни. Колко работници още трябва да се присъединят, за да свършат работата за " + T2 + " дни? (Всички работят еднакво.)",
        varText: "x — колко работници се присъединяват (x ∈ ℕ)", cellQ: "Каква част от работата върши един работник за 1 ден?", cell: "1/" + tot, cellWrong: two("1/" + tot, ["1/" + n, "1/" + T, "1/" + T2, "1/" + (n * T2)]), cellWhy: "Бригадата за 1 ден върши 1/" + T + ". Един работник — " + n + " пъти по-малко: 1/" + T + " : " + n + " = 1/" + tot + ".",
        eq: "(" + n + " + x) · " + T2 + "/" + tot + " = 1", eqWrong: [n + " · " + T2 + "/" + tot + " + x = 1", "x · " + T2 + "/" + tot + " = 1"], eqWhy: "В бригадата вече са " + n + " + x работници. Всеки върши 1/" + tot + " на ден, за " + T2 + " дни — " + T2 + "/" + tot + ". Заедно — цялата работа.",
        root: x, final: x, unit: "работници",
        pre: [S("Колко приемаме цялата работа?", "A = 1", "Количеството не е дадено → 1.")],
        solve: [S("Как се маха дробта?", "(" + n + " + x) · " + T2 + " = " + tot + "   | двете страни · " + tot, "Умножаваме по знаменателя " + tot + "."),
          S(null, n + " + x = " + tot / T2 + "  ⇒  x = " + x, "Делим на " + T2 + " и изваждаме " + n + ".")],
        ansText: "Трябва да се присъединят " + x + " работници." };
    }
  }
  function pipes() {
    for (;;) {
      var y = ri(5, 20), a = pick([2, 4, 5, 10]), T1 = ri(2, 6), T2 = ri(2, 6), V = (y + a) * T1 + y * T2; if (V > 200) continue;
      return { key: "p" + y + a + T1 + T2, prob: "Басейн с вместимост " + V + " m³ е празен и се пълни от две тръби. За 1 h първата тръба налива с " + a + " m³ повече от втората. До напълването първата тръба е текла " + T1 + " h, а втората — " + T2 + " h. Колко m³ налива първата тръба за 1 h?",
        varText: "x m³ — колко налива втората тръба за 1 h (x > 0)", cellQ: "Колко m³ налива първата тръба за " + T1 + " h?", cell: T1 + "(x + " + a + ")", cellWrong: two(T1 + "(x + " + a + ")", [T1 + "x + " + a, T2 + "(x + " + a + ")", "(x + " + a + ")/" + T1]), cellWhy: "Нормата на първата е x + " + a + " m³ за 1 h. За " + T1 + " h: A = N · T = (x + " + a + ") · " + T1 + ".",
        eq: T1 + "(x + " + a + ") + " + T2 + "x = " + V, eqWrong: [T1 + "x + " + a + " + " + T2 + "x = " + V, "(x + " + a + ") + x = " + V], eqWhy: "Двете тръби заедно наливат целия басейн — " + V + " m³.",
        root: y, final: y + a, unit: "m³",
        pre: [S("Тук количеството работа дадено ли е?", "A = " + V + " m³", "Да — вместимостта на басейна. Затова не приемаме 1.")],
        solve: [S("Как се разкриват скобите?", T1 + "x + " + T1 * a + " + " + T2 + "x = " + V, T1 + " умножава и x, и " + a + "."),
          S(null, (T1 + T2) + "x = " + (V - T1 * a) + "  ⇒  x = " + y, "Пренасяме " + T1 * a + " и делим на " + (T1 + T2) + ".")],
        ansText: "x = " + y + " m³ е втората тръба; питат за първата: " + y + " + " + a + " = " + (y + a) + " m³ за 1 h." };
    }
  }
  function typist() {
    for (;;) {
      var T = pick([2, 3, 4, 5, 6]), p = pick([25, 50, 60, 75, 80]), q = pick([30, 40, 50, 60, 70, 75, 90]);
      var x = q * T / (100 + p); if (Math.abs(x * 60 - Math.round(x * 60)) > 1e-9 || x * 60 < 10) continue;
      var n2 = frac(p, 100 * T);
      return { key: "y" + T + p + q, prob: "Една секретарка може да набере определен текст за " + T + " h, а друга за същото време набира " + p + " % от него. За колко минути двете заедно ще наберат " + q + " % от текста?",
        varText: "x h — времето, за което двете заедно набират " + q + " % (x > 0)", cellQ: "Каква част от текста набира втората за 1 h?", cell: n2, cellWrong: two(n2, [frac(p, 100), frac(1, T), frac(p, 100 * T + 100)]), cellWhy: "За " + T + " h набира " + p + " % = " + frac(p, 100) + " от текста. За 1 h — " + T + " пъти по-малко: " + frac(p, 100) + " : " + T + " = " + n2 + ".",
        eq: "x/" + T + " + " + n2 + "x = " + frac(q, 100), eqWrong: ["x/" + T + " + " + n2 + "x = 1", "x/" + T + " + " + frac(p, 100) + "x = " + frac(q, 100)], eqWhy: "Заедно не правят целия текст, а " + q + " % от него = " + frac(q, 100) + ".",
        root: x, final: Math.round(x * 60), unit: "min",
        pre: [S("Колко приемаме целия текст?", "A = 1", "Количеството не е дадено → целият текст е 1, а " + q + " % от него е " + frac(q, 100) + "."), S("Каква е нормата на първата?", "N₁ = 1/" + T, "Целият текст за " + T + " h → за 1 h една " + T + "-та.")],
        solve: [S("Как се решава?", "(" + frac(1, T) + " + " + n2 + ")x = " + frac(q, 100) + "  ⇒  " + frac(100 + p, 100 * T) + "x = " + frac(q, 100), "Изнасяме x пред скоби и събираме дробите."),
          S(null, "x = " + frac(q, 100) + " : " + frac(100 + p, 100 * T) + " = " + rtext(x), "Деление на дроб = умножение по обратната.")],
        ansText: "x = " + rtext(x) + " h = " + rtext(x) + " · 60 = " + Math.round(x * 60) + " min." };
    }
  }
  function cap(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function problem(lv) { return pick(lv === 1 ? [together, alone, late, crew, together] : [together, alone, late, crew, pipes, typist])(); }
  function steps(p) {
    return p.pre.concat([S("Какво означаваме с x?", p.varText, "Обикновено неизвестното е това, за което пита задачата. Понякога е по-удобно друго — тогава накрая внимавай какво точно питат."),
      S(p.cellQ, p.cell, p.cellWhy), S("Какво уравнение съставяме?", p.eq, p.eqWhy)], p.solve, [S("Какъв е отговорът на въпроса?", p.ansText, "Връщаме се към въпроса — понякога x не е самият отговор.")]);
  }

  // ---------- 1. A = N · T ----------
  function genANT(lv) {
    var ctx = pick([["Багер изкопава по N m³ пръст за 1 h.", "m³", "h", "m³/h"], ["Шивачка шие по N рокли на ден.", "рокли", "дни", "рокли на ден"], ["Ученик решава по N задачи за 1 h.", "задачи", "h", "задачи на час"]]);
    var N = ri(2, 12) * (ctx[1] === "m³" ? 5 : 1), T = lv === 1 ? ri(2, 8) : pick([1.5, 2.5, 0.75, 2.25, 1.25]), A = N * T, t = pick(["A", "N", "T"]);
    if (!Number.isInteger(A) || (ctx[2] !== "h" && !Number.isInteger(T))) return genANT(lv);
    var tt = ctx[2] === "h" ? hm(T) : T + " дни";
    if (t === "A") return { key: "A" + N + T, fig: tri(), q: "N = " + N + " " + ctx[3] + ",   T = " + tt, fields: [{ label: "A =", val: A, after: ctx[1] }], check: false, why: "A = N · T = " + N + " · " + rtext(T) + " = " + A + " " + ctx[1] + ".", hints: ["Закрий A в триъгълника: остава N · T.", "Минутите в часове: 30 min = 1/2 h, 45 min = 3/4 h."] };
    if (t === "N") return { key: "N" + N + T, fig: tri(), q: "A = " + A + " " + ctx[1] + ",   T = " + tt, fields: [{ label: "N =", val: N, after: ctx[3] }], check: false, why: "N = A : T = " + A + " : " + rtext(T) + " = " + N + ".", hints: ["Закрий N: остава A над T, значи A : T."] };
    return { key: "T" + N + T, fig: tri(), q: "A = " + A + " " + ctx[1] + ",   N = " + N + " " + ctx[3], ask: ctx[2] === "h" ? "Отговори в минути." : null, fields: [{ label: "T =", val: ctx[2] === "h" ? Math.round(T * 60) : T, after: ctx[2] === "h" ? "min" : "дни" }], check: false, why: "T = A : N = " + A + " : " + N + " = " + rtext(T) + (ctx[2] === "h" ? " h = " + Math.round(T * 60) + " min." : " дни."), hints: ["Закрий T: остава A над N, значи A : N.", "После часовете по 60."] };
  }
  // ---------- 2. Част от работата ----------
  function genPart(lv) {
    var T = pick([3, 4, 5, 6, 8, 10, 12, 15]), k = ri(2, T - 1);
    if (lv === 2 && Math.random() < 0.6) {
      var T2 = pick([2, 3, 4, 6, 12].filter(function (v) { return v !== T; }));
      return { key: "p2" + T + T2, q: "Иван: цялата работа за " + T + " h.   Петър: за " + T2 + " h.", ask: "Каква част от работата вършат двамата заедно за 1 h?", fields: [{ label: "", val: 1 / T + 1 / T2, after: "" }], check: false, why: "1/" + T + " + 1/" + T2 + " = " + frac(T + T2, T * T2) + ".", hints: ["Всеки върши 1/T за 1 h. Събери дробите — общ знаменател."] };
    }
    return { key: "p" + T + k, q: "Цялата работа (A = 1) се свършва за " + T + " h.", ask: "Каква част се свършва за 1 h и каква — за " + k + " h? Пиши като дроб, напр. 2/7.", fields: [{ label: "за 1 h:", val: 1 / T }, { label: "за " + k + " h:", val: k / T }], check: false, why: "N = 1/" + T + ". За " + k + " h: " + k + " · 1/" + T + " = " + frac(k, T) + ".", hints: ["N = A : T = 1 : " + T + ".", "A = N · T: умножи нормата по " + k + "."] };
  }
  // ---------- 3–5 ----------
  function genCell(lv) { var p = problem(lv); return { key: p.key, prob: p.prob, ask: "Нека " + p.varText + ". " + p.cellQ, opts: [p.cell].concat(p.cellWrong), ans: p.cell, why: p.cellWhy, wrong: "Не е това. Кой колко време работи? Каква е нормата му?", steps: steps(p) }; }
  function genEq(lv) { var p = problem(lv); return { key: p.key, prob: p.prob, ask: "Нека " + p.varText + ". Кое е уравнението?", opts: [p.eq].concat(p.eqWrong), ans: p.eq, why: p.eqWhy, steps: steps(p) }; }
  function genFull(lv) {
    var p = problem(lv);
    return { key: p.key, prob: p.prob, fields: [{ label: "Отговор:", val: p.final, after: p.unit, wide: true }], check: false, why: p.ansText,
      hints: ["Нека " + p.varText + ".", p.cellQ + " → " + p.cell, "Уравнение: " + p.eq], steps: steps(p) };
  }

  var MG = { genANT: genANT, genPart: genPart, genCell: genCell, genEq: genEq, genFull: genFull, shuffle: shuffle, parse: L.parse, problem: problem, steps: steps };
  var LESSON = {
    eyebrow: "Урок 53", title: "Задачи от работа", color: "#D0461F",
    introRule: "<b>A = N · T</b> (работа = норма × време), N = A : T, T = A : N. Ако не е казано колко е работата — приемаме <b>цялата работа = 1</b>; тогава който я свършва за 5 дни, на ден върши 1/5.",
    levels: [["основно", "заедно, единият започва по-рано, срок със закъснение, бригада"], ["като в учебника", "и басейн с две тръби, проценти от работата, минути"]],
    cards: [
      { title: "A = N · T", n: 4, kind: "inputs", gen: "genANT", rule: "Закрий в триъгълника това, което търсиш: A = N · T, N = A : T, T = A : N." },
      { title: "Част от работата", n: 4, kind: "inputs", gen: "genPart", rule: "Цялата работа = 1. За 1 h се върши 1/T, за k h — k/T. Дроб пиши така: 3/8." },
      { title: "Таблицата", n: 4, kind: "quiz", gen: "genCell", rule: "За всеки: N (за 1 ден/час), T (колко е работил), A = N · T. Внимавай кой колко време е работил." },
      { title: "Уравнението", n: 3, kind: "quiz", gen: "genEq", rule: "Частите на всички заедно = цялата работа (1 или даденото количество)." },
      { title: "Цялата задача", n: 3, kind: "inputs", gen: "genFull", rule: "Таблица → уравнение → реши → отговори на <b>въпроса</b> (може да пита за минути, за общия брой дни или за количеството)." }
    ],
    printLead: "Направи таблица (A, N, T), състави уравнение и отговори на въпроса.",
    print: function (lv) {
      var out = [], seen = {};
      while (out.length < 6) { var p = problem(lv); if (seen[p.key]) continue; seen[p.key] = 1; out.push({ q: p.prob, a: p.varText + ":  " + p.eq + ".  Отговор: " + num(p.final) + " " + p.unit + ". " + p.ansText }); }
      return out;
    }
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
