// 7. клас (Клет), урок 56 „Задачи от смеси и сплави“ (стр. 99–100; упражнение 57)
(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var M = L.M, ri = L.ri, pick = L.pick, num = L.num, shuffle = L.shuffle;
  function S(q, f, w) { return { q: q, f: f, w: w }; }
  function two(right, c) { var o = []; c.forEach(function (v) { if (v !== right && o.indexOf(v) < 0 && o.length < 2) o.push(v); }); return o; }
  function I(v) { return Math.abs(v - Math.round(v)) < 1e-9; }
  var SUB = [["солен разтвор", "сол", "L"], ["захарен разтвор", "захар", "L"], ["сироп", "захар", "kg"]];

  // 1. m_в = k% · m
  function genAmount(lv) {
    var s = pick(SUB), m = pick([2, 4, 5, 8, 10, 20, 25, 40, 50]), k = pick([5, 10, 12, 15, 20, 25, 30, 40, 45]), mv = m * k / 100;
    if (!I(mv * 10)) return genAmount(lv);
    if (lv === 2 && Math.random() < 0.5)
      return { key: "k" + m + k, q: "В " + num(m) + " " + s[2] + " " + s[0] + " има " + num(mv) + " " + s[2] + " " + s[1] + ".", ask: "Каква е концентрацията?", fields: [{ label: "k =", val: k, after: "%" }], check: false,
        why: "k% = m_в : m = " + num(mv) + " : " + num(m) + " = " + num(k / 100) + " = " + k + " %.", hints: ["Концентрацията е каква част от сместа е веществото.", "Раздели и умножи по 100."],
        steps: [S("Каква част от сместа е " + s[1] + "та?", num(mv) + " : " + num(m) + " = " + num(k / 100), "Количество вещество : количество смес."), S("Колко процента е това?", num(k / 100) + " · 100 = " + k + " %", "")] };
    return { key: "m" + m + k, q: num(m) + " " + s[2] + " " + k + "%-ен " + s[0] + ".", ask: "Колко " + s[2] + " " + s[1] + " има в него?", fields: [{ label: "m_в =", val: mv, after: s[2] }], check: false,
      why: "m_в = k% · m = " + k + "/100 · " + num(m) + " = " + num(mv) + " " + s[2] + ".", hints: [k + " % = " + num(k / 100) + ".", "Умножи по количеството на разтвора."],
      steps: [S("Какво значи " + k + "%-ен?", k + " % от разтвора е " + s[1], ""), S("Колко е това?", num(k / 100) + " · " + num(m) + " = " + num(mv) + " " + s[2], "m_в = k% · m.")] };
  }
  // 2. Смесване: каква е новата концентрация?
  function genMix(lv) {
    var m1 = ri(1, 6), m2 = ri(1, 6), k1 = pick([10, 20, 30, 40, 45, 50, 60]), k2 = pick([5, 10, 15, 20, 25, 30, 40]);
    if (k1 === k2) return genMix(lv);
    var a = m1 * k1 / 100, b = m2 * k2 / 100, k = (a + b) / (m1 + m2) * 100; if (!I(k)) return genMix(lv);
    return { key: "x" + m1 + m2 + k1 + k2, q: "Смесваме " + m1 + " L " + k1 + "%-ен и " + m2 + " L " + k2 + "%-ен солен разтвор.", ask: "Колко сол има в сместа и каква е концентрацията ѝ?",
      fields: [{ label: "сол:", val: a + b, after: "L" }, { label: "k =", val: k, after: "%" }], check: false,
      why: "Сол: " + num(a) + " + " + num(b) + " = " + num(a + b) + " L; смес: " + (m1 + m2) + " L; k = " + num(a + b) + " : " + (m1 + m2) + " = " + k + " %.",
      hints: ["Солта в сместа = солта от първия + солта от втория.", "Количеството на сместа = " + m1 + " + " + m2 + "."],
      steps: [S("Колко сол има в първия?", k1 + "% · " + m1 + " = " + num(a) + " L", ""), S("А във втория?", k2 + "% · " + m2 + " = " + num(b) + " L", ""),
        S("Колко сол и колко разтвор има сместа?", "сол " + num(a + b) + " L;  разтвор " + (m1 + m2) + " L", "При смесване солта се събира и разтворът се събира."),
        S("Каква е концентрацията?", num(a + b) + " : " + (m1 + m2) + " = " + num(k / 100) + " = " + k + " %", "k% = m_в : m.")] };
  }
  // ---------- задачи с уравнение ----------
  function addX() {   // към m1 L k1% добавили m2 L x% → k%
    for (;;) {
      var m1 = pick([2, 4, 5, 6, 8, 10]), m2 = pick([2, 4, 5, 10, 15, 20, 25]), k1 = pick([10, 20, 30, 40, 60]), k = pick([15, 20, 25, 30, 35, 40, 45, 50]);
      var x = (k * (m1 + m2) - k1 * m1) / m2; if (!I(x) || x <= 0 || x >= 100 || x === k || k1 === k) continue;
      return { key: "a" + m1 + m2 + k1 + k, prob: "Към " + m1 + " L " + k1 + "%-ен захарен разтвор прибавили " + m2 + " L захарен разтвор с друга концентрация и получили " + k + "%-ен разтвор. Каква е концентрацията на втория разтвор?",
        varText: "x % — концентрацията на втория разтвор (x > 0)", cellQ: "Колко захар има във втория разтвор?", cell: "x% · " + m2, cellWrong: two("x% · " + m2, ["x% · " + (m1 + m2), "x · " + m2, k + "% · " + m2]), cellWhy: "m_в = k% · m: концентрацията е x %, количеството — " + m2 + " L.",
        eq: k1 + "% · " + m1 + " + x% · " + m2 + " = " + k + "% · " + (m1 + m2), eqWrong: [k1 + "% · " + m1 + " + x% · " + m2 + " = " + k + "% · " + m2, k1 + "% + x% = " + k + "%"], eqWhy: "Захарта от двата разтвора = захарта в получения. Получените литри са " + m1 + " + " + m2 + " = " + (m1 + m2) + ".",
        root: x, final: x, unit: "%",
        solve: [S("Колко са числата?", num(k1 * m1 / 100) + " + " + num(m2 / 100) + "x = " + num(k * (m1 + m2) / 100), "Пресмятаме: " + k1 + "% · " + m1 + " = " + num(k1 * m1 / 100) + ";  " + k + "% · " + (m1 + m2) + " = " + num(k * (m1 + m2) / 100) + "."),
          S(null, num(m2 / 100) + "x = " + num((k * (m1 + m2) - k1 * m1) / 100) + "  ⇒  x = " + num(x), "Пренасяме и делим.")], ansText: "Вторият разтвор е " + num(x) + "%-ен." };
    }
  }
  function water() {  // x L k1% + w L вода → k%
    for (;;) {
      var k1 = pick([10, 12, 15, 20, 25, 30, 40]), k = pick([4, 5, 6, 8, 10, 12, 15, 20]), w = pick([1, 2, 3, 4, 5, 6, 10]); if (k >= k1) continue;
      var x = k * w / (k1 - k); if (!I(x * 2) || x <= 0 || x > 40) continue;
      return { key: "w" + k1 + k + w, prob: "Колко литра " + k1 + "%-ен солен разтвор трябва да се смесят с " + w + " L вода, за да се получи " + k + "%-ен разтвор?",
        varText: "x L — колко литра " + k1 + "%-ен разтвор взимаме (x > 0)", cellQ: "Колко литра е полученият разтвор?", cell: "x + " + w, cellWrong: ["x", w + "x"], cellWhy: "Литрите се събират: x L разтвор + " + w + " L вода.",
        eq: k1 + "% · x = " + k + "% · (x + " + w + ")", eqWrong: [k1 + "% · x + " + w + " = " + k + "% · (x + " + w + ")", k1 + "% · x = " + k + "% · x"], eqWhy: "Водата е 0%-ен разтвор — в нея няма сол. Солта е само от първия разтвор и толкова остава в новия.",
        root: x, final: x, unit: "L",
        solve: [S("Как махаме процентите?", k1 + "x = " + k + "(x + " + w + ")   | · 100", "Умножаваме двете страни по 100."), S(null, k1 + "x = " + k + "x + " + k * w + "  ⇒  " + (k1 - k) + "x = " + k * w + "  ⇒  x = " + num(x), "")],
        ansText: "Трябват " + num(x) + " L " + k1 + "%-ен разтвор." };
    }
  }
  function addStrong() { // към m L k1% колко L k2% → k%
    for (;;) {
      var m = pick([2, 3, 4, 5, 6, 8, 10]), k1 = pick([10, 15, 20, 30, 34, 40]), k2 = pick([5, 10, 13, 15, 20, 50, 60]), k = pick([12, 16, 18, 20, 25, 30, 40]);
      if (!((k1 < k && k < k2) || (k2 < k && k < k1))) continue;
      var x = m * (k1 - k) / (k - k2); if (!I(x * 2) || x <= 0 || x > 30 || x === m) continue;
      return { key: "s" + m + k1 + k2 + k, prob: "Колко литра " + k2 + "%-ен солен разтвор трябва да се добавят към " + m + " L " + k1 + "%-ен солен разтвор, за да се получи " + k + "%-ен разтвор?",
        varText: "x L — колко литра " + k2 + "%-ен разтвор добавяме (x > 0)", cellQ: "Колко сол има в получения разтвор?", cell: k + "% · (" + m + " + x)", cellWrong: two(k + "% · (" + m + " + x)", [k + "% · x", k + "% · " + m, k2 + "% · (" + m + " + x)"]), cellWhy: "Полученият разтвор е " + m + " + x литра с концентрация " + k + " %.",
        eq: k1 + "% · " + m + " + " + k2 + "% · x = " + k + "% · (" + m + " + x)", eqWrong: [k1 + "% · " + m + " + " + k2 + "% · x = " + k + "% · x", k1 + "% · x + " + k2 + "% · " + m + " = " + k + "% · (" + m + " + x)"], eqWhy: "Солта от двата разтвора = солта в получения.",
        root: x, final: x, unit: "L",
        solve: [S("Как махаме процентите?", k1 * m + " + " + k2 + "x = " + k + "(" + m + " + x)   | · 100", ""), S(null, k1 * m + " + " + k2 + "x = " + k * m + " + " + k + "x  ⇒  x = " + num(x), "Членовете с x на едната страна, числата на другата.")],
        ansText: "Трябва да се добавят " + num(x) + " L." };
    }
  }
  function dry() {   // сушене: m kg с a% вода → b% вода
    for (;;) {
      var m = pick([10, 12, 15, 20, 25, 30, 40, 50]), a = pick([60, 70, 75, 80, 85, 90]), b = pick([10, 20, 25, 30, 40]); if (b >= a) continue;
      var dryM = m * (100 - a) / 100, x = dryM * 100 / (100 - b); if (!I(x * 2) || !I(dryM * 10)) continue;
      var fr = pick([["сливи", "сушени сливи"], ["гъби", "сушени гъби"], ["кайсии", "сушени кайсии"]]);
      return { key: "d" + m + a + b, prob: "Пресните " + fr[0] + " съдържат " + a + " % вода, а " + fr[1] + " — " + b + " % вода. Колко килограма " + fr[1] + " ще се получат от " + m + " kg пресни?",
        varText: "x kg — колко са " + fr[1] + " (x > 0)", cellQ: "Колко е сухото вещество (без водата) в " + fr[1] + "?", cell: (100 - b) + "% · x", cellWrong: two((100 - b) + "% · x", [b + "% · x", (100 - a) + "% · x", (100 - b) + "% · " + m]), cellWhy: "Щом водата е " + b + " %, сухото вещество е 100 − " + b + " = " + (100 - b) + " %.",
        eq: (100 - a) + "% · " + m + " = " + (100 - b) + "% · x", eqWrong: [a + "% · " + m + " = " + b + "% · x", (100 - a) + "% · " + m + " = " + b + "% · x"], eqWhy: "При сушенето излиза само вода — сухото вещество остава същото.",
        root: x, final: x, unit: "kg",
        pre: [S("Какво НЕ се променя при сушене?", "сухото вещество", "Изпарява се вода. Затова следим сухото вещество, а не водата.")],
        solve: [S("Колко е сухото вещество в пресните?", (100 - a) + "% · " + m + " = " + num(dryM) + " kg", ""), S("Реши уравнението.", num((100 - b) / 100) + "x = " + num(dryM) + "  ⇒  x = " + num(x), "")],
        ansText: "Ще се получат " + num(x) + " kg " + fr[1] + "." };
    }
  }
  function problem(lv) { return pick(lv === 1 ? [addX, water, addStrong, water] : [addX, water, addStrong, dry, dry])(); }
  function steps(p) {
    return (p.pre || []).concat([S("Какво означаваме с x?", p.varText, "Обикновено неизвестното е това, за което пита задачата."),
      S("Как подреждаме данните?", "таблица: количество · концентрация · количество вещество", "За всеки разтвор: количество вещество = концентрация × количество разтвор."),
      S(p.cellQ, p.cell, p.cellWhy), S("Какво уравнение съставяме?", p.eq, p.eqWhy)], p.solve, [S("Какъв е отговорът на въпроса?", p.ansText, "Връщаме се към въпроса.")]);
  }
  function genCell(lv) { var p = problem(lv); return { key: p.key, prob: p.prob, ask: "Нека " + p.varText + ". " + p.cellQ, opts: [p.cell].concat(p.cellWrong), ans: p.cell, why: p.cellWhy, steps: steps(p) }; }
  function genEq(lv) { var p = problem(lv); return { key: p.key, prob: p.prob, ask: "Нека " + p.varText + ". Кое е уравнението?", opts: [p.eq].concat(p.eqWrong), ans: p.eq, why: p.eqWhy, steps: steps(p) }; }
  function genFull(lv) { var p = problem(lv); return { key: p.key, prob: p.prob, fields: [{ label: "Отговор:", val: p.final, after: p.unit, wide: true }], check: false, why: p.ansText, hints: ["Нека " + p.varText + ".", p.cellQ + " → " + p.cell, "Уравнение: " + p.eq], steps: steps(p) }; }

  var MG = { genAmount: genAmount, genMix: genMix, genCell: genCell, genEq: genEq, genFull: genFull, shuffle: shuffle, parse: L.parse, problem: problem };
  var LESSON = {
    eyebrow: "Урок 56", title: "Задачи от смеси и сплави", color: "#D0461F",
    introRule: "<b>m_в = k% · m</b>: количество вещество = концентрация × количество смес. При смесване веществото се събира и сместа се събира. Водата е 0%-ен разтвор. При сушене сухото вещество не се променя.",
    levels: [["основно", "колко вещество, смесване, добавяне на вода и на друг разтвор"], ["като в учебника", "и сушене на плодове, по-трудни числа"]],
    cards: [
      { title: "Колко вещество има?", n: 4, kind: "inputs", gen: "genAmount", rule: "m_в = k% · m. 25 % = 0,25 — умножи по количеството." },
      { title: "Смесване", n: 3, kind: "inputs", gen: "genMix", rule: "Сол + сол, разтвор + разтвор, после k = сол : разтвор." },
      { title: "Таблицата", n: 4, kind: "quiz", gen: "genCell", rule: "Редове: първият, вторият, полученият. Колони: количество · концентрация · вещество." },
      { title: "Уравнението", n: 3, kind: "quiz", gen: "genEq", rule: "Веществото в първия + във втория = веществото в получения." },
      { title: "Цялата задача", n: 3, kind: "inputs", gen: "genFull", rule: "Таблица → уравнение → реши → отговори на въпроса." }
    ],
    printLead: "Направи таблица, състави уравнение и реши.",
    print: function (lv) { var out = [], seen = {}; while (out.length < 6) { var p = problem(lv); if (seen[p.key]) continue; seen[p.key] = 1; out.push({ q: p.prob, a: p.eq + " ⇒ " + p.ansText }); } return out; }
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
