// 7. клас (Клет), урок 49 „Моделиране с линейни уравнения“ (стр. 87–89)
(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var M = L.M, ri = L.ri, pick = L.pick, num = L.num, rtext = L.rtext, shuffle = L.shuffle;
  var FR = [[1, 2], [1, 3], [2, 3], [1, 4], [3, 4], [2, 5], [3, 5], [4, 5]];
  function ft(f) { return f[0] + "/" + f[1]; }
  var PAIRS = [["Митко", "Тошко"], ["Ива", "Мила"], ["Петър", "Иван"], ["Ани", "Вики"], ["Калин", "Боби"]];
  var GIRLS = ["Дара", "Ния", "Елица", "Мира"];

  // Всяка задача: prob, varText, cons (вярно ограничение) + consWrong, exprQ, expr, exprWrong, eq, eqWrong, root, rootVar, finalQ, final, none
  function money() {
    for (;;) {
      var P = pick(PAIRS), f1 = pick(FR), f2 = pick(FR), k = ri(2, 10);
      var a = f1[0] / f1[1], b = f2[0] / f2[1]; if (a >= b) continue;
      var x = k * (1 + b) / (b - a); if (!Number.isInteger(x) || x <= k || x > 200 || !Number.isInteger(a * x)) continue;
      return { key: "m" + P[0] + x + k, prob: P[0] + " и " + P[1] + " събират пари. Парите на " + P[1] + " са " + ft(f1) + " от парите на " + P[0] + ". Ако " + P[0] + " даде " + k + " € на " + P[1] + ", парите на " + P[1] + " ще станат " + ft(f2) + " от парите на " + P[0] + ". По колко евро е събрал всеки?",
        v: "x", varText: "x — парите на " + P[0] + " (в евро)", cons: "x > " + k, consWrong: ["x > 0", "x < " + k], consWhy: P[0] + " дава " + k + " €, значи трябва да има повече от " + k + ".",
        exprQ: "Колко пари има " + P[1] + ", след като получи " + k + " €?", expr: ft(f1) + "x + " + k, exprWrong: [ft(f1) + "(x + " + k + ")", ft(f1) + "x " + M + " " + k],
        eq: ft(f1) + "x + " + k + " = " + ft(f2) + "(x " + M + " " + k + ")", eqWrong: [ft(f1) + "x " + M + " " + k + " = " + ft(f2) + "(x + " + k + ")", ft(f1) + "x + " + k + " = " + ft(f2) + "x " + M + " " + k],
        root: x, finalQ: "Колко евро са събрали двамата общо?", final: x + a * x, finalWhy: P[0] + ": " + x + " €, " + P[1] + ": " + ft(f1) + " · " + x + " = " + a * x + " €. Общо " + (x + a * x) + " €." };
    }
  }
  function cards(lv) {
    for (;;) {
      var g = pick(GIRLS), k = ri(3, 9), m = ri(2, 3), bad = lv === 2 && Math.random() < 0.4;
      var x = bad ? ri(1, k) : ri(k + 1, k + 12), n = x - k + m * x; if (n <= 0) continue;
      var mt = m === 2 ? "2 пъти повече" : "3 пъти повече";
      return { key: "c" + g + n + k + m, prob: g + " има няколко картички. Тя пресметнала, че ако даде " + k + " на приятелка, а след това си купи " + mt + ", отколкото е имала първоначално, ще има " + n + " картички. Колко картички е имала първоначално?",
        v: "x", varText: "x — картичките в началото", cons: "x > " + k + ", x е естествено", consWrong: ["x > 0", "x е всяко число"], consWhy: "Дава " + k + " картички — трябва да има повече от " + k + ", и картичките са цял брой.",
        exprQ: "Колко картички ще има накрая?", expr: "x " + M + " " + k + " + " + m + "x", exprWrong: [m + "(x " + M + " " + k + ")", "x " + M + " " + k + " + " + m],
        eq: "x " + M + " " + k + " + " + m + "x = " + n, eqWrong: [m + "(x " + M + " " + k + ") = " + n, "x + " + k + " + " + m + "x = " + n],
        root: x, none: bad, finalQ: "Колко картички е имала първоначално?", final: x,
        finalWhy: bad ? "Коренът е x = " + x + ", но трябва x > " + k + " — не може да даде " + k + " картички, ако има " + x + ". Пресметнала е грешно: задачата няма решение." : "x = " + x + " > " + k + " — изпълнява условието. Имала е " + x + " картички." };
    }
  }
  function shelves() {
    for (;;) {
      var a = ri(14, 22), b = a - ri(1, 4), e = ri(1, 4), f = ri(2, 12), y = (a * e + f) / (a - b);
      if (!Number.isInteger(y) || y <= e || y > 60) continue;
      return { key: "s" + a + b + e + f, prob: "Ако книгите в библиотеката се подредят по " + a + " на рафт, последните " + e + " рафта ще останат празни. Ако се сложат по " + b + " на рафт, за " + f + " книги няма да има място. Колко са книгите?",
        v: "y", varText: "y — броят на рафтовете", cons: "y > " + e + ", y е естествено", consWrong: ["y > 0", "y < " + e], consWhy: e + " рафта остават празни — значи рафтовете са повече от " + e + ".",
        exprQ: "Колко са книгите, ако са по " + a + " на рафт?", expr: a + "(y " + M + " " + e + ")", exprWrong: [a + "y " + M + " " + e, a + "(y + " + e + ")"],
        eq: a + "(y " + M + " " + e + ") = " + b + "y + " + f, eqWrong: [a + "y " + M + " " + e + " = " + b + "y + " + f, a + "(y " + M + " " + e + ") = " + b + "y " + M + " " + f],
        root: y, finalQ: "Колко са книгите?", final: b * y + f, finalWhy: "Рафтовете са y = " + y + ". Книгите: " + b + " · " + y + " + " + f + " = " + (b * y + f) + ". Проверка: " + a + " · (" + y + " " + M + " " + e + ") = " + a * (y - e) + " ✓" };
    }
  }
  function ages() {
    for (;;) {
      var m = ri(3, 6), k = ri(2, m - 1), n = ri(2, 20), x = n * (k - 1) / (m - k);
      if (!Number.isInteger(x) || x < 3 || x > 15) continue;
      return { key: "a" + m + k + n, prob: "Бащата е " + m + " пъти по-възрастен от сина си. След " + n + " години той ще е " + k + " пъти по-възрастен от сина. На колко години е бащата сега?",
        v: "x", varText: "x — годините на сина сега", cons: "x > 0", consWrong: ["x > " + n, "x < " + m], consWhy: "Годините на сина са положително число — друго ограничение условието не дава.",
        exprQ: "На колко години ще е бащата след " + n + " години?", expr: m + "x + " + n, exprWrong: [m + "(x + " + n + ")", m + "x " + M + " " + n],
        eq: m + "x + " + n + " = " + k + "(x + " + n + ")", eqWrong: [m + "(x + " + n + ") = " + k + "x + " + n, m + "x + " + n + " = " + k + "x + " + n],
        root: x, finalQ: "На колко години е бащата сега?", final: m * x, finalWhy: "Синът е на " + x + ", бащата — на " + m + " · " + x + " = " + m * x + ". След " + n + " г.: " + (m * x + n) + " = " + k + " · " + (x + n) + " ✓" };
    }
  }
  function problem(lv) { var t = pick(lv === 1 ? [money, cards, shelves, ages, cards] : [money, cards, shelves, ages, money])(lv); return t; }

  function genVar(lv) { var p = problem(lv); return { key: p.key, prob: p.prob, ask: "Нека " + p.varText + ". Какво ограничение има за " + p.v + "?", opts: [p.cons].concat(p.consWrong), ans: p.cons, why: p.consWhy }; }
  function genExpr(lv) { var p = problem(lv); return { key: p.key, prob: p.prob, ask: "Нека " + p.varText + ". " + p.exprQ, opts: [p.expr].concat(p.exprWrong), ans: p.expr, why: p.exprQ.replace(/\?$/, "") + ": " + p.expr + ".", wrong: "Прочети пак условието: кое се случва първо и с кое количество?" }; }
  function genEq(lv) { var p = problem(lv); return { key: p.key, prob: p.prob, ask: "Нека " + p.varText + ". Кое е уравнението?", opts: [p.eq].concat(p.eqWrong), ans: p.eq, why: "Двете страни описват едно и също количество по два начина: " + p.eq + "." }; }
  function genSolve(lv) {
    var p = problem(lv);
    return { key: p.key, q: p.eq, noEqCheck: p.v !== "x", ask: "Реши уравнението.", fields: [{ label: p.v + " =", val: p.root }],
      why: p.v + " = " + p.root + ". " + (p.none ? "Но виж ограничението: " + p.cons + "!" : "Изпълнява ли ограничението " + p.cons + "? Да."),
      hints: ["Разкрий скобите" + (/\//.test(p.eq) ? " и умножи по общия знаменател" : "") + ", събери " + p.v + " от едната страна.", "Ограничението: " + p.cons + "."] };
  }
  function genFull(lv) {
    var p = problem(lv);
    return { key: p.key, prob: p.prob, ask: p.finalQ + (p.none ? "" : ""), fields: [{ label: "Отговор:", val: p.final, wide: true }], allowNone: lv === 2, none: !!p.none, check: false,
      why: p.finalWhy, hints: ["Неизвестно: " + p.varText + " (" + p.cons + ").", "Уравнение: " + p.eq + ".", "Корен: " + p.v + " = " + p.root + ". Отговори на въпроса — той може да пита за друго количество!"] };
  }

  var MG = { genVar: genVar, genExpr: genExpr, genEq: genEq, genSolve: genSolve, genFull: genFull, shuffle: shuffle, parse: L.parse, problem: problem };
  var LESSON = {
    eyebrow: "Урок 49", title: "Моделиране с линейни уравнения", color: "#D0461F",
    introRule: "4 стъпки: (1) избери неизвестното и <b>ограничението</b> за него · (2) изрази останалото чрез него и състави уравнението · (3) реши · (4) провери ограничението и отговори на <b>въпроса</b>.",
    levels: [["основно", "пари, картички, рафтове, години"], ["като в учебника", "и задачи, в които коренът не става — „∅ Няма решение“"]],
    cards: [
      { title: "Неизвестното", n: 4, kind: "quiz", gen: "genVar", rule: "Ограничението идва от условието: ако някой дава 6, трябва да има повече от 6. Броят на нещата е естествено число." },
      { title: "Изрази чрез x", n: 4, kind: "quiz", gen: "genExpr", rule: "Следи реда: какво е било в началото и какво се случва после. Таблица „в началото / след това“ помага." },
      { title: "Уравнението", n: 4, kind: "quiz", gen: "genEq", rule: "Уравнението казва едно и също количество по два начина." },
      { title: "Реши", n: 3, kind: "inputs", gen: "genSolve", rule: "Махни знаменателите, разкрий скобите, неизвестното — от едната страна." },
      { title: "Цялата задача", n: 3, kind: "inputs", gen: "genFull", rule: "Всичките 4 стъпки. Внимавай: въпросът може да е за друго, а не за x.", rule2: "Ако коренът не изпълнява ограничението — задачата няма решение: „∅ Няма решение“." }
    ],
    printLead: "Реши задачите: неизвестно и ограничение, уравнение, решение, проверка, отговор.",
    print: function (lv) {
      var out = [], seen = {};
      while (out.length < 6) { var p = problem(lv); if (seen[p.key]) continue; seen[p.key] = 1;
        out.push({ q: p.prob, a: p.varText + " (" + p.cons + "):  " + p.eq + "  →  " + p.v + " = " + p.root + ".  " + (p.none ? "Коренът не изпълнява ограничението — няма решение." : "Отговор: " + num(p.final) + ". " + p.finalWhy) }); }
      return out;
    }
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
