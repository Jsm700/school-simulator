  // Урок 79 „Еднакви триъгълници“ (стр. 8–9)
  var N0 = ["A", "B", "C"];
  function cong(n) { return "△ABC ≅ △" + n.join(""); }
  function order(n) { return "A ↔ " + n[0] + ", B ↔ " + n[1] + ", C ↔ " + n[2]; }
  var ORD = "Върховете се пишат в реда, в който съвпадат.";
  // 1. Съответни елементи (зад. 1)
  function genCorr(lv) {
    var n = names(lv), side = Math.random() < 0.5, rev = Math.random() < 0.4, i = ri(0, 2), o = [0, 1, 2].filter(function (x) { return x !== i; }), a = rev ? n : N0, b = rev ? N0 : n;
    var nm = function (z, k) { var r = [0, 1, 2].filter(function (x) { return x !== k; }); return side ? sd(z, r[0], r[1]) : an(z, k); };
    var ans = nm(b, i), P = byAng(48, 72), x = { key: "c" + side + rev + i + n.join(""), ask: side ? "Коя страна е равна на " + nm(a, i) + "?" : "Кой ъгъл е равен на " + nm(a, i) + "?" };
    if (lv === 1) x.fig = geo2(P, { poly: ["ABC"] }, turn(ren(P, n.join("")), pick([40, 90, 150]), Math.random() < 0.5), { poly: [n.join("")] });
    x.steps = [S("Кои върхове са съответни?", order(n), ORD), S(side ? "Кои са краищата на " + nm(a, i) + " и техните съответни?" : "Кой е върхът на " + nm(a, i) + " и неговият съответен?", side ? a[o[0]] + " ↔ " + b[o[0]] + ",  " + a[o[1]] + " ↔ " + b[o[1]] : a[i] + " ↔ " + b[i], ""), S(side ? "Коя е съответната страна?" : "Кой е съответният ъгъл?", nm(a, i) + " = " + ans, "Съответните елементи на еднакви триъгълници са равни.")];
    x.wrong = "Гледай реда на буквите в записа " + cong(n) + ".";
    return Q(x.key, cong(n) + ".", ans, [0, 1, 2].filter(function (k) { return k !== i; }).map(function (k) { return nm(b, k); }), "Съответни върхове: " + order(n) + ". Затова " + nm(a, i) + " = " + ans + ".", x);
  }
  // 2. Страни и периметър (зад. 2 и 4)
  function genSides(lv) {
    var n = names(lv), T = n.join("");
    if (lv === 2 && Math.random() < 0.5) {
      var k = pick([2, 3, 4]), x = ri(3, 12) + pick([0, 0.5]), P = (2 * k + 1) * x, a = sd(n, 0, 1), b = sd(n, 1, 2), c = sd(n, 0, 2);
      return { key: "r" + k + x, q: cong(n) + " и P(ABC) = " + cm(P) + ". Страните " + a + " и " + b + " са " + k + " пъти по-големи от " + c + ".", ask: "Намери страните на △" + T + ".", fields: [F(a, k * x), F(b, k * x), F(c, x)], check: false,
        why: "Еднаквите триъгълници имат равни периметри: P(" + T + ") = " + cm(P) + ". Ако " + c + " = x, то " + k + "x + " + k + "x + x = " + num(P) + " ⇒ x = " + num(x) + ". Страните: " + cm(k * x) + ", " + cm(k * x) + ", " + cm(x) + ".",
        hints: ["Колко е периметърът на △" + T + "?", "Означи " + c + " = x. Тогава другите две са по " + k + "x."],
        steps: [S("Колко е P(" + T + ")?", "P(" + T + ") = P(ABC) = " + cm(P), "Съответните страни са равни, значи и сборовете им."), S("Как изразяваме страните?", c + " = x,  " + a + " = " + b + " = " + k + "x", "По условие."), S("Какво уравнение получаваме?", (2 * k + 1) + "x = " + num(P) + " ⇒ x = " + num(x), k + "x + " + k + "x + x."), S("Колко са страните?", a + " = " + b + " = " + cm(k * x) + ",  " + c + " = " + cm(x), "")] };
    }
    var ab = ri(4, 12), bc = ri(4, 12), ca = ri(Math.abs(ab - bc) + 1, Math.min(14, ab + bc - 1)); if (lv === 2) ab += 0.5; if (ca >= ab + bc || ca <= Math.abs(ab - bc)) return genSides(lv);
    var p = ab + bc + ca, qr = sd(n, 1, 2);
    return { key: "s" + ab + "_" + bc + "_" + ca, q: cong(n) + ". AB = " + cm(ab) + ", " + qr + " = " + cm(bc) + ", P(" + T + ") = " + cm(p) + ".", ask: "Намери страните на △ABC.", fields: [F("AB", ab), F("BC", bc), F("AC", ca)], check: false,
      why: "BC = " + qr + " = " + cm(bc) + ". P(ABC) = P(" + T + ") = " + cm(p) + " ⇒ AC = " + num(p) + " − " + num(ab) + " − " + num(bc) + " = " + cm(ca) + ".", hints: ["Коя страна на △ABC е съответна на " + qr + "?", "Периметрите на еднакви триъгълници са равни."],
      steps: [S("Коя страна на △ABC е равна на " + qr + "?", "BC = " + qr + " = " + cm(bc), order(n) + "."), S("Колко е P(ABC)?", "P(ABC) = P(" + T + ") = " + cm(p), "Съответните страни са равни, значи и периметрите."), S("Колко е AC?", "AC = " + num(p) + " − (" + num(ab) + " + " + num(bc) + ") = " + cm(ca), "")] };
  }
  // 3. Ъгли (задача 2, зад. 3)
  function genAng(lv) {
    var n = names(lv), T = n.join(""), h = lv === 2 ? pick([0.5, 0.25, 0.75]) : 0, a = ri(25, 85) + h, b = ri(25, 85), c = 180 - a - b; if (c < 15) return genAng(lv);
    var P = byAng(a, b), P2 = turn(ren(P, T), pick([0, 180, 25]), Math.random() < 0.5), A = an(n, 0), B = an(n, 1), D = an(n, 2);
    return { key: "a" + a + "_" + b, fig: geo2(P, { poly: ["ABC"], ang: [["BAC", ORG, dm(a)]] }, P2, { poly: [T], ang: [[B.slice(1), BLU, b + "°"]] }), q: cong(n) + ". ∢BAC = " + dm(a) + ", " + B + " = " + b + "°.", ask: "Намери другите два ъгъла на △" + T + ".",
      fields: lv === 1 ? [F(A, a, "°"), F(D, c, "°")] : DM(a, A + " =").concat(DM(c, D + " =")), check: false,
      why: A + " = ∢BAC = " + dm(a) + " (съответни). " + D + " = 180° − (" + dm(a) + " + " + b + "°) = " + dm(c) + ".", hints: ["Кой ъгъл на △" + T + " е съответен на ∢BAC?", "Сборът на ъглите в триъгълник е 180°."],
      steps: [S("Кой ъгъл е съответен на ∢BAC?", A + " = ∢BAC = " + dm(a), "A ↔ " + n[0] + "."), S("Как намираме третия ъгъл?", D + " = 180° − (" + dm(a) + " + " + b + "°) = " + dm(c), "Сбор на ъглите в триъгълник.")] };
  }
  // 4. Периметър: равнобедрени и обща страна (зад. 5 и 6)
  function genPer(lv) {
    if (Math.random() < 0.5) {
      var o = ri(4, 14), l = ri(Math.ceil(o / 2) + 1, 16) + (lv === 2 ? 0.5 : 0), p = o + 2 * l;
      return { key: "i" + o + "_" + l, q: "Два равнобедрени триъгълника са еднакви. Основата на първия е " + o + " cm, а периметърът на втория е " + cm(p) + ".", ask: "Колко е бедрото на първия триъгълник?", fields: [{ label: "бедро:", val: l, after: "cm" }], check: false,
        why: "Периметрите са равни: и първият е с P = " + cm(p) + ". Двете бедра заедно са " + num(p) + " − " + o + " = " + num(2 * l) + " cm, едното е " + cm(l) + ".", hints: ["Колко е периметърът на първия?", "P = основа + 2 · бедро."],
        steps: [S("Колко е периметърът на първия триъгълник?", "P = " + cm(p), "Еднаквите триъгълници имат равни периметри."), S("Колко са двете бедра заедно?", num(p) + " − " + o + " = " + cm(2 * l), "P = основа + 2 · бедро."), S("Колко е едното?", num(2 * l) + " : 2 = " + cm(l), "")] };
    }
    var ab = ri(5, 10), ac = ri(3, 8), bc = ri(3, 9); if (ac + bc <= ab + 0.5 || Math.abs(ac * ac - bc * bc) >= ab * ab * 0.9) return genPer(lv);
    var P = bySid(ab, bc, ac), pp = ab + bc + ac, r = 2 * (pp - ab); P.D = [P.C[0], -P.C[1]];
    var fig = geo(P, { poly: ["ACBD"], seg: [["AB"]], h: 230 });
    if (lv === 2 && Math.random() < 0.6) return { key: "K" + ab + ac + bc, fig: fig, q: "△ABC ≅ △ABD. Периметърът на ADBC е " + r + " cm, а P(ABC) = " + pp + " cm.", ask: "Колко е AB?", fields: [F("AB", ab)], check: false,
      why: "Обиколката на ADBC е 2 · (AC + BC) = " + r + " ⇒ AC + BC = " + r / 2 + " cm. AB = " + pp + " − " + r / 2 + " = " + ab + " cm.", hints: ["Кои страни образуват ADBC? AB не е от тях.", "AD = AC, BD = BC."],
      steps: [S("Кои страни са равни?", "AD = AC,  BD = BC", "Съответни страни на △ABC ≅ △ABD."), S("Колко е AC + BC?", r + " : 2 = " + r / 2 + " cm", "Периметърът на ADBC е 2 · (AC + BC)."), S("Колко е AB?", pp + " − " + r / 2 + " = " + ab + " cm", "P(ABC) = AB + (AC + BC).")] };
    return { key: "k" + ab + ac + bc, fig: fig, q: "△ABC ≅ △ABD, AB = " + ab + " cm, P(ABC) = " + pp + " cm.", ask: "Колко е периметърът на ADBC?", fields: [{ label: "P =", val: r, after: "cm" }], check: false,
      why: "AC + BC = " + pp + " − " + ab + " = " + (pp - ab) + " cm. AD = AC и BD = BC ⇒ P(ADBC) = 2 · " + (pp - ab) + " = " + r + " cm.", wrong: "AB е вътре във фигурата — не влиза в периметъра на ADBC.", hints: ["Кои страни образуват ADBC? AB не е от тях.", "Намери AC + BC."],
      steps: [S("Колко е AC + BC?", pp + " − " + ab + " = " + (pp - ab) + " cm", "P(ABC) без AB."), S("Колко е AD + BD?", "AD + BD = AC + BC = " + (pp - ab) + " cm", "Съответни страни на еднакви триъгълници."), S("Колко е периметърът на ADBC?", "2 · " + (pp - ab) + " = " + r + " cm", "AB е вътре — не се брои.")] };
  }
  // 5. Верните равенства
  function genTrue(lv) {
    var n = names(lv), T = n.join(""), side = function (z, k) { var r = [0, 1, 2].filter(function (x) { return x !== k; }); return sd(z, r[0], r[1]); }, ok = [], no = [];
    for (var i = 0; i < 3; i++) for (var j = 0; j < 3; j++) { (i === j ? ok : no).push(side(N0, i) + " = " + side(n, j)); (i === j ? ok : no).push(an(N0, i) + " = " + an(n, j)); }
    var k = ri(2, 4), ch = shuffle(shuffle(ok).slice(0, k).map(function (t) { return { t: t, ok: true }; }).concat(shuffle(no).slice(0, 6 - k).map(function (t) { return { t: t, ok: false }; })));
    var good = ch.filter(function (c) { return c.ok; }).map(function (c) { return c.t; }).join(";  ");
    return { key: "t" + ch.map(function (c) { return c.t; }).join(), q: cong(n) + ".", ask: "Отметни всички равенства, които следват от записа.", chips: ch, why: "Съответни върхове: " + order(n) + ". Верни: " + good + ".", wrong: "Провери всяко по реда на върховете: " + order(n) + ".",
      steps: [S("Кои върхове са съответни?", order(n), ORD), S("Кои страни са съответни?", [2, 0, 1].map(function (i) { return side(N0, i) + " = " + side(n, i); }).join(",  "), "Замени всяка буква със съответната ѝ."), S("Кои ъгли са съответни?", [0, 1, 2].map(function (i) { return an(N0, i) + " = " + an(n, i); }).join(",\n"), "Върхът на ъгъла е средната буква."), S("Кои от дадените са верни?", good.replace(/; {2}/g, "\n"), "")] };
  }

  var MG = { genCorr: genCorr, genSides: genSides, genAng: genAng, genPer: genPer, genTrue: genTrue, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 79", title: "Еднакви триъгълници", color: "#2F6FDB",
    introRule: "Два триъгълника са <b>еднакви</b>, когато страните и ъглите на единия са съответно равни на страните и ъглите на другия — при налагане съвпадат. В записа <b>△ABC ≅ △MNP</b> редът на буквите показва кое на кое отговаря: A ↔ M, B ↔ N, C ↔ P. Еднаквите триъгълници имат и <b>равни периметри</b>.",
    levels: [["основно", "буквите са по ред, цели числа"], ["като в учебника", "разбъркани букви, отношения, минути"]],
    cards: [{ title: "Съответни елементи", n: 4, kind: "quiz", gen: "genCorr", rule: "Редът на буквите показва съответните върхове." },
      { title: "Страни и периметър", n: 3, kind: "inputs", gen: "genSides", rule: "Съответните страни са равни. Периметрите — също." },
      { title: "Ъгли", n: 3, kind: "inputs", gen: "genAng", rule: "Съответните ъгли са равни. Третият: 180° − другите два." },
      { title: "Задачи с периметър", n: 3, kind: "inputs", gen: "genPer", rule: "Внимавай коя страна влиза в периметъра и коя не." },
      { title: "Кои равенства са верни?", n: 3, kind: "chips", gen: "genTrue", rule: "Може да са повече от едно. Гледай реда на върховете." }],
    printLead: "Намери търсеното.", print: sheet([genSides, genAng, genPer, genPer], 8) };
