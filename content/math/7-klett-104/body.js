  // Урок 104 „Еквивалентни неравенства“ (стр. 50–51)
  function par(t) { return t.charAt(0) === M ? "(" + t + ")" : t; }
  function two(lv) { var a, b; do { a = ri(-9, 9); b = ri(-9, 9); } while (a === b); if (lv === 2 && Math.random() < 0.4) a = A.fix(a + 0.5); return [a, a > b ? ">" : "<", b]; }
  // 1. Прибави (зад. 1 и 4)
  function genAdd(lv) {
    var x = two(lv);
    if (Math.random() < 0.45) { var y; do { y = two(lv); } while (y[1] !== x[1]); var l = A.fix(x[0] + y[0]), r = A.fix(x[2] + y[2]), T0 = function (z) { return num(z[0]) + " " + z[1] + " " + num(z[2]); };
      return { key: "s" + T0(x) + T0(y), q: T0(x) + "   и   " + T0(y), ask: "Събери ги почленно. Какво се получава?", fields: [{ label: "", val: l, after: x[1] }, { label: "", val: r }], check: false, why: num(x[0]) + " + " + par(num(y[0])) + " = " + num(l) + ", " + num(x[2]) + " + " + par(num(y[2])) + " = " + num(r) + " ⇒ " + num(l) + " " + x[1] + " " + num(r) + ".", hints: ["Лява с лява, дясна с дясна."], steps: [S("Еднопосочни ли са?", "да — и двете са със знак " + x[1], "Почленно се събират само еднопосочни неравенства."), S("Събери левите страни.", num(x[0]) + " + " + par(num(y[0])) + " = " + num(l), ""), S("Събери десните.", num(x[2]) + " + " + par(num(y[2])) + " = " + num(r), ""), S("Запиши.", num(l) + " " + x[1] + " " + num(r), "")] }; }
    var c = lv === 1 ? nz(-9, 9) : pick([3.5, -2.4, 0.25, -0.5, 1.2, -7.5]), L1 = A.fix(x[0] + c), R1 = A.fix(x[2] + c), cs = (c < 0 ? " " + M + " " : " + ") + num(Math.abs(c));
    return { key: "a" + x + c, q: num(x[0]) + " " + x[1] + " " + num(x[2]), ask: "Прибави " + num(c) + " към двете страни.", fields: [{ label: "", val: L1, after: x[1] }, { label: "", val: R1 }], check: false, why: num(x[0]) + cs + " " + x[1] + " " + num(x[2]) + cs + " ⇒ " + num(L1) + " " + x[1] + " " + num(R1) + ". Знакът не се променя.", hints: ["Едно и също число и вляво, и вдясно."], steps: [S("Какво става със знака?", "остава " + x[1], "Ако a > b, то a + c > b + c — за всяко c."), S("Лявата страна:", num(x[0]) + cs + " = " + num(L1), ""), S("Дясната страна:", num(x[2]) + cs + " = " + num(R1), "")] };
  }
  // 2. Умножи (зад. 2)
  function genMul(lv) {
    var x = two(1), c = lv === 1 ? nz(-6, 6) : pick([-2.4, 0.5, -0.5, -1.5, 2.5, -10, 0.1, -0.2]); if (Math.abs(c) === 1 && lv === 1) c *= 2; var l = A.fix(x[0] * c), r = A.fix(x[2] * c), o = c < 0 ? flip(x[1]) : x[1], w = function (a, s, b) { return num(a) + " " + s + " " + num(b); }, ans = w(l, o, r);
    return Q("m" + x + c, num(x[0]) + " " + x[1] + " " + num(x[2]), ans, shuffle([w(l, flip(o), r), l ? w(-l, o, r) : w(l + 1, o, r), r ? w(l, o, -r) : w(l, o, r - 1)]).sort(function (a) { return a === w(l, flip(o), r) ? -1 : 1; }), "Умножаваме с " + (c < 0 ? "отрицателно" : "положително") + " число ⇒ знакът " + (c < 0 ? "се обръща" : "остава") + ": " + ans + ".",
      { ask: "Умножи двете страни с " + num(c) + ".", wrong: "Провери знака на всяко произведение и посоката на неравенството.", steps: [S("Какво е числото " + num(c) + "?", c < 0 ? "отрицателно ⇒ знакът се обръща" : "положително ⇒ знакът остава", ""), S("Пресметни страните.", num(x[0]) + " · " + par(num(c)) + " = " + num(l) + ",\n" + num(x[2]) + " · " + par(num(c)) + " = " + num(r), ""), S("Запиши.", ans, "")] });
  }
  // израз k·v + m като текст
  function forms(lv) { var k = ri(2, 9), m = ri(1, 9), f = pick(lv === 1 ? [0, 1, 2, 3, 4] : [2, 3, 4, 5, 6, 7, 8]);
    return [[k, function (v) { return k + v; }], [-k, function (v) { return M + k + v; }], [1, function (v) { return v + (m % 2 ? " + " + m : " " + M + " " + m); }, 1], [k, function (v) { return k + v + (m % 2 ? " + " + m : " " + M + " " + m); }, 2], [-k, function (v) { return m + " " + M + " " + k + v; }, 2], [0.2, function (v) { return v + "/" + k; }], [-0.2, function (v) { return M + v + "/" + k + " + " + m; }, 2], [-2.5, function (v) { return M + num(k + 0.5) + v; }], [1, function (v) { return v + " + 3/4"; }, 1]][f]; }
  function whyF(f, rel) { return f[2] === 1 ? "Прибавяме едно и също число — знакът остава." : (f[0] > 0 ? "Умножаваме с положително число — знакът остава" : "Умножаваме с отрицателно число — знакът се обръща") + (f[2] ? ", а прибавянето не го променя." : "."); }
  // 3. Постави знака (зад. 5)
  function genSign(lv) {
    var f = forms(lv), s = pick([">", "<"]), o = f[0] < 0 ? flip(s) : s, l = f[1]("a"), r = f[1]("b");
    if (lv === 2 && Math.random() < 0.4) return Q("R" + l + o, "Знаем, че " + l + " " + o + " " + r + ".", "a " + s + " b", ["a > b", "a < b", "a = b"], whyF(f) + " Тук тръгваме обратно: " + l + " " + o + " " + r + " ⇒ a " + s + " b.", { ask: "Сравни a и b.", wrong: "Какъв е коефициентът пред a и b?", steps: [S("Какъв е коефициентът пред a и b?", f[0] < 0 ? "отрицателен" : "положителен", ""), S("Какво става със знака, когато разделим на него?", f[0] < 0 ? "обръща се" : "остава", ""), S("Какъв е изводът?", "a " + s + " b", "")] });
    var ans = l + " " + o + " " + r; return Q("S" + s + l, "Нека a " + s + " b.", ans, [l + " > " + r, l + " < " + r, l + " = " + r], whyF(f) + " " + ans + ".", { ask: "Сравни " + l + " и " + r + ".", wrong: "С какво число са умножени a и b — положително или отрицателно?", steps: [S("С какво умножаваме a и b?", f[2] === 1 ? "не умножаваме, само прибавяме" : f[0] < 0 ? "с отрицателно число" : "с положително число", ""), S("Какво става със знака?", o === s ? "остава " + s : "обръща се: " + o, whyF(f)), S("Запиши.", ans, "")] });
  }
  // 4. Кое НЕ е вярно (зад. 3)
  function genFalse(lv) {
    var s = pick([">", "<"]), used = {}, fs = []; for (var g = 0; fs.length < 4 && g < 200; g++) { var f = forms(lv), t = f[1]("a"); if (used[t]) continue; used[t] = 1; fs.push(f); }
    var bad = pick([0, 1, 2, 3]), op = fs.map(function (f, i) { var o = f[0] < 0 ? flip(s) : s; return f[1]("a") + " " + (i === bad ? flip(o) : o) + " " + f[1]("b"); }), B = fs[bad], right = B[1]("a") + " " + (B[0] < 0 ? flip(s) : s) + " " + B[1]("b");
    return Q("f" + s + op.join(), "Нека a " + s + " b.", op[bad], op.filter(function (_, i) { return i !== bad; }), whyF(B) + " Вярно е " + right + ".", { ask: "Кое от твърденията НЕ е вярно?", wrong: "Това е вярно. Търсим НЕвярното.", steps: [S("Кога знакът се обръща?", "само при умножение с отрицателно число", ""), S("Провери всяко.", fs.map(function (f) { return f[1]("a") + " " + (f[0] < 0 ? flip(s) : s) + " " + f[1]("b"); }).join("\n"), "Така изглеждат верните."), S("Кое е различно?", op[bad], "")] });
  }
  // 5. Хвани грешката (задача 2)
  function genCatch(lv) {
    var s = pick([">", "<"]), k = ri(2, 6) * (lv === 1 ? pick([1, -1]) : -1), m = ri(1, 9), n = m + ri(2, 8), o = k < 0 ? flip(s) : s; if (o === ">") { var z = m; m = n; n = z; }   // m o n
    var kt = function (v) { return (k < 0 ? M : "") + Math.abs(k) + v; }, Lr = ["a " + s + " b", "⇒ " + kt("a") + " " + o + " " + kt("b"), "⇒ " + kt("a") + " + " + m + " " + o + " " + kt("b") + " + " + m, m + " " + o + " " + n + " ⇒ " + kt("b") + " + " + m + " " + o + " " + kt("b") + " + " + n, "⇒ " + kt("a") + " + " + m + " " + o + " " + kt("b") + " + " + n];
    var e = pick([1, 2, 3]), f = flip(o), ls = Lr.slice(), why;
    if (e === 1) { ls[1] = "⇒ " + kt("a") + " " + f + " " + kt("b"); why = k < 0 ? "Умножаваме с " + num(k) + " — отрицателно число, знакът трябва да се обърне." : "Умножаваме с " + k + " — положително число, знакът не се обръща."; }
    if (e === 2) { ls[2] = "⇒ " + kt("a") + " + " + m + " " + f + " " + kt("b") + " + " + m; why = "Прибавянето на едно и също число не променя знака."; }
    if (e === 3) { ls[3] = m + " " + o + " " + n + " ⇒ " + kt("b") + " + " + m + " " + f + " " + kt("b") + " + " + n; why = m + " " + o + " " + n + ", а " + kt("b") + " е и вляво, и вдясно — знакът остава."; }
    return { key: Lr.join() + e, prob: "Дадено: a " + s + " b. Докажи, че " + Lr[4].slice(2) + ".", lines: ls, bad: e, why: "Ред " + (e + 1) + " е грешен. " + why + " Вярно е: " + Lr[e].replace(/^⇒ /, "") + ".",
      steps: [S("Умножи двете страни с " + num(k) + ".", Lr[1].slice(2), k < 0 ? "Отрицателно число — знакът се обръща." : "Положително число — знакът остава."), S("Прибави " + m + " към двете страни.", Lr[2].slice(2), "Знакът остава."), S("Как са " + m + " и " + n + "?", Lr[3], ""), S("Свържи двете неравенства.", Lr[4].slice(2), "Основно свойство."), S("Къде е разликата?", "Ред " + (e + 1), why)] };
  }
  var MG = { genAdd: genAdd, genMul: genMul, genSign: genSign, genFalse: genFalse, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 104", title: "Еквивалентни неравенства", color: "#7A8F00",
    introRule: "Към двете страни може да <b>прибавим едно и също число</b> — знакът остава. Ако ги умножим с <b>положително</b> число, знакът остава. Ако ги умножим с <b>отрицателно</b> — знакът <b>се обръща</b>. Еднопосочни неравенства може да събираме почленно, но <b>не и да ги изваждаме</b>.",
    levels: [["основно", "цели числа"], ["като в учебника", "десетични числа, дроби, обратни задачи"]],
    cards: [{ title: "Прибави", n: 3, kind: "inputs", gen: "genAdd", rule: "При събиране знакът не се променя." },
      { title: "Умножи", n: 4, kind: "quiz", gen: "genMul", rule: "С отрицателно число — обърни знака." },
      { title: "Постави знака", n: 4, kind: "quiz", gen: "genSign", rule: "Гледай коефициента пред a и b." },
      { title: "Кое НЕ е вярно?", n: 3, kind: "quiz", gen: "genFalse", rule: "Три са верни, едно не е." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Провери знака на всеки ред." }],
    printLead: "Запиши полученото неравенство.", print: printFrom([genAdd, genMul, genSign, genAdd]) };
