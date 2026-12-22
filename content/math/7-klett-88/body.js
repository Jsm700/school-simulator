  // Урок 88 „Трети признак за еднаквост на триъгълници“ (стр. 22–23)
  var OPT = ["I признак", "II признак", "III признак", "не следва, че са еднакви"];
  // 1. По кой признак?
  function genWhich(lv) {
    var k = pick([0, 1, 2, 2, 3, 3]), sub = Math.random() < 0.5, P = bySid(10, 8.5, 7), P1 = P, P2 = P, o = { poly: ["ABC"], tick: [], ang: [] }, n = names(lv), eq, exp, i = ri(0, 2), j = (i + 1) % 3, l = (i + 2) % 3, N0 = ["A", "B", "C"], V = ["BAC", "ABC", "ACB"], SD = function (z, x, y) { return sd(z, x, y); };
    var col = [RED, BLU, GRN]; function side(x, y, c) { var a = [N0[x], N0[y]].sort().join(""); o.tick.push([a, c, col[c - 1]]); } function angle(x, c) { o.ang.push([V[x], col[c - 1]]); }
    function es(x, y) { return SD(N0, x, y) + " = " + SD(n, x, y); } function ea(x) { return an(N0, x) + " = " + an(n, x); }
    if (k === 0) { side(i, j, 1); side(i, l, 2); angle(i, 3); eq = [es(i, j), es(i, l), ea(i)]; exp = "Две страни и ъгълът между тях."; }
    if (k === 1) { side(i, j, 1); angle(i, 2); angle(sub ? l : j, 3); eq = [es(i, j), ea(i), ea(sub ? l : j)]; exp = "Страна и два съответни ъгъла."; }
    if (k === 2) { side(0, 1, 1); side(1, 2, 2); side(0, 2, 3); eq = [es(0, 1), es(1, 2), es(0, 2)]; exp = "Трите страни."; }
    if (k === 3 && sub) { angle(0, 1); angle(1, 2); angle(2, 3); eq = [ea(0), ea(1), ea(2)]; exp = "Равни ъгли не стигат: триъгълниците може да са с различна големина."; P2 = { A: [0, 0], B: [6, 0], C: [P.C[0] * 0.6, P.C[1] * 0.6] }; }
    if (k === 3 && !sub) { var p = 12, q = 10, t = 48, r = Math.sqrt(q * q - Math.pow(p * Math.sin(R(t)), 2)), mk = function (z) { return { A: [0, 0], B: [p, 0], C: [z * Math.cos(R(t)), z * Math.sin(R(t))] }; }; P1 = mk(p * Math.cos(R(t)) + r); P2 = mk(p * Math.cos(R(t)) - r); i = 0; side(0, 1, 1); side(1, 2, 2); angle(0, 3); eq = [es(0, 1), es(1, 2), ea(0)]; exp = "Ъгълът не е между двете страни. Такива триъгълници може да са различни."; }
    var ans = OPT[k], x = { ask: "Еднакви ли са триъгълниците? По кой признак?", wrong: "Преброй: колко равни страни има и къде са ъглите спрямо тях?", steps: [S("Колко равни страни и колко равни ъгли имаме?", ["две страни и един ъгъл", "една страна и два ъгъла", "три страни", sub ? "три ъгъла, нито една страна" : "две страни и един ъгъл"][k], ""), S("Къде са един спрямо друг?", ["ъгълът е между страните", "два съответни ъгъла и страна", "и трите страни са съответно равни", sub ? "няма равна страна" : "ъгълът е срещу едната от страните"][k], ""), S("Какъв е изводът?", ans, exp)] };
    if (lv === 1) { o.noNames = true; var o2 = { poly: o.poly, tick: o.tick, ang: o.ang, noNames: true }, big = Math.max(P1.B[0], P1.C[0]); var ks = 135 / Math.max(big, 9), a = pick([0, 180]), fl = Math.random() < 0.5; x.fig = G.svg(380, 170, geoI(P1, o, 0, 0, 190, 170, ks) + geoI(turn(P2, a, fl), o2, 190, 0, 190, 170, ks)); }
    var tt = Q("w" + k + sub + (lv === 1 ? i : eq.join()), lv === 1 ? "Еднакво отбелязаните елементи са равни." : "За △ABC и △" + n.join("") + ": " + shuffle(eq).join(", ") + ".", ans, [], exp + " Отговор: " + ans + ".", x); tt.opts = OPT; return tt;
  }
  // 2. Обща страна (задача 2)
  function comFig(b, a, two, big) { var P = byAng(a, b); P.D = two ? [1 - P.C[0], -P.C[1]] : [1 - P.C[0], P.C[1]]; return geo(P, { seg: [["AB", RED], ["AC", BLU], ["BD", BLU], ["BC", GRN], ["AD", GRN]], ang: big || [], h: two ? 240 : 200 }); }
  function genCommon(lv) {
    var b = ri(22, 42), c = ri(45, 95), a = 180 - b - c, two = lv === 2 && Math.random() < 0.6; if (a <= b + 12 || a > 115) return genCommon(lv);
    var r = two ? a + b : a - b, s = two ? "+" : "−";
    return { key: "o" + b + "_" + c + two, fig: comFig(b, a, two, [["ACB", ORG], ["BAD", INK]]), q: "AC = BD и AD = BC. ∢ACB = " + c + "°, ∢BAD = " + b + "°.", ask: "Намери ∢ABD и ∢DBC.", fields: [F("∢ABD", a, "°"), F("∢DBC", r, "°")], check: false,
      why: "AB е обща ⇒ △ABC ≅ △BAD (III признак) ⇒ ∢ADB = ∢ACB = " + c + "°, ∢ABC = ∢BAD = " + b + "°. ∢ABD = 180° − " + b + "° − " + c + "° = " + a + "°. ∢DBC = " + a + "° " + s + " " + b + "° = " + r + "°.",
      hints: ["AB е обща. Колко равни страни имат △ABC и △BAD?", "∢ADB = ∢ACB, ∢ABC = ∢BAD.", two ? "C и D са от различни страни на AB — ъглите се събират." : "C и D са от една страна на AB — извади."],
      steps: [S("Кои триъгълници са еднакви?", "△ABC ≅ △BAD (III признак)", "AC = BD, BC = AD, AB е обща."), S("Кои ъгли са равни?", "∢ADB = ∢ACB = " + c + "°,\n∢ABC = ∢BAD = " + b + "°", "Съответни ъгли: A ↔ B, C ↔ D."), S("Колко е ∢ABD?", "180° − (" + b + "° + " + c + "°) = " + a + "°", "Сбор на ъглите в △ABD."), S("Колко е ∢DBC?", a + "° " + s + " " + b + "° = " + r + "°", two ? "C и D са от различни страни на AB." : "C и D са от една и съща страна на AB.")] };
  }
  // 3. С уравнение (зад. 6)
  function genEq(lv) {
    var g = ri(80, 110), d = ri(8, 30), x = (180 - g - d) / 2; if (lv === 1 ? !Number.isInteger(x) : Number.isInteger(x)) return genEq(lv); if (x < 18) return genEq(lv); var a = x + d;
    return { key: "e" + g + "_" + d, fig: comFig(x, a, false, [["ACB", ORG, g + "°"]]), q: "AC = BD и AD = BC. ∢ACB = " + g + "°, ∢DBC = " + d + "°.", ask: "Колко е ∢BAD?", fields: lv === 1 ? [F("∢BAD", x, "°")] : DM(x, "∢BAD ="), check: false,
      why: "△ABC ≅ △BAD (III признак) ⇒ ∢ABC = ∢BAD = x, ∢BAC = ∢ABD = x + " + d + "°. В △ABC: x + x + " + d + "° + " + g + "° = 180° ⇒ x = " + dm(x) + ".", hints: ["△ABC ≅ △BAD. Означи ∢BAD = ∢ABC = x.", "∢ABD = x + " + d + "° и е равен на ∢BAC."],
      steps: [S("Кои триъгълници са еднакви?", "△ABC ≅ △BAD (III признак)", "AC = BD, BC = AD, AB е обща."), S("Как изразяваме ъглите?", "∢ABC = ∢BAD = x,\n∢BAC = ∢ABD = x + " + d + "°", "∢ABD = ∢ABC + ∢DBC."), S("Какво уравнение получаваме?", "2x + " + d + "° + " + g + "° = 180°", "Сбор на ъглите в △ABC."), S("Реши.", "2x = " + dm(2 * x) + " ⇒ x = " + dm(x), "")] };
  }
  // 4. Два триъгълника от двете страни (зад. 3)
  function genKite(lv) {
    var a = ri(25, 50), b = ri(20, 45), c = 180 - a - b; if (a === b) return genKite(lv); var P = byAng(a, b); P.D = [P.C[0], -P.C[1]];
    var f = function (x) { return geo(P, { poly: ["ADBC"], seg: [["AB", RED]], tick: [["AC", 1], ["AD", 1], ["BC", 2], ["BD", 2]], ang: x, h: 240 }); };
    if (lv === 1) return { key: "k" + a + "_" + b, fig: f([["BAC", ORG, a + "°"], ["ABC", BLU, b + "°"]]), q: "AC = AD и BC = BD. ∢BAC = " + a + "°, ∢ABC = " + b + "°.", ask: "Намери ∢CAD и ∢ADB.", fields: [F("∢CAD", 2 * a, "°"), F("∢ADB", c, "°")], check: false, why: "△ABC ≅ △ABD (III признак) ⇒ ∢BAD = ∢BAC = " + a + "° ⇒ ∢CAD = " + 2 * a + "°. ∢ADB = ∢ACB = 180° − " + a + "° − " + b + "° = " + c + "°.", hints: ["AB е обща.", "∢ADB = ∢ACB."],
      steps: [S("Кои триъгълници са еднакви?", "△ABC ≅ △ABD (III признак)", "AC = AD, BC = BD, AB е обща."), S("Колко е ∢CAD?", a + "° + " + a + "° = " + 2 * a + "°", "∢BAD = ∢BAC."), S("Колко е ∢ADB?", "∢ADB = ∢ACB = 180° − " + a + "° − " + b + "° = " + c + "°", "Съответни ъгли.")] };
    return { key: "K" + a + "_" + b, fig: f([["CAD", ORG]]), q: "AC = AD и BC = BD. ∢CAD = " + 2 * a + "°, ∢ADB = " + c + "°.", ask: "Намери ∢CBD и ∢ACB.", fields: [F("∢CBD", 2 * b, "°"), F("∢ACB", c, "°")], check: false, why: "△ABC ≅ △ABD (III признак) ⇒ AB разполовява ∢CAD и ∢CBD. ∢BAD = " + a + "°, ∢ABD = 180° − " + a + "° − " + c + "° = " + b + "°, ∢CBD = " + 2 * b + "°. ∢ACB = ∢ADB = " + c + "°.", hints: ["Какво прави AB с ∢CAD?", "Намери ∢ABD, после удвои."],
      steps: [S("Кои триъгълници са еднакви?", "△ABC ≅ △ABD (III признак)", "AC = AD, BC = BD, AB е обща."), S("Колко е ∢BAD?", 2 * a + "° : 2 = " + a + "°", "∢BAC = ∢BAD."), S("Колко е ∢ABD?", "180° − (" + a + "° + " + c + "°) = " + b + "°", "Сбор на ъглите в △ABD."), S("Колко са ∢CBD и ∢ACB?", "∢CBD = 2 · " + b + "° = " + 2 * b + "°,\n∢ACB = ∢ADB = " + c + "°", "Съответни ъгли.")] };
  }
  // 5. Хвани грешката
  var genProof = proof([
    { k: "s", prob: "C и D лежат на симетралата на AB. Докажи, че △ACD ≅ △BCD.", fig: function () { return geo({ A: [-1, 0], B: [1, 0], C: [0, 1.9], D: [0, 0.55] }, { seg: [["AB"], ["CD", RED], ["AC", BLU], ["BC", BLU], ["AD", GRN], ["BD", GRN]], at: { D: [0, 18] } }); },
      L: [["C и D са на симетралата на AB", "Какво е дадено?", ""], ["⇒ CA = CB", "Какво следва за C?", "Точка от симетралата е на равни разстояния от A и B."], ["⇒ DA = DB", "А за D?", "По същата причина."], ["CD = CD (обща)", "Коя е третата страна?", ""], ["⇒ △ACD ≅ △BCD (III признак)", "Какъв е изводът?", "Три съответно равни страни."]],
      E: [[1, "⇒ CA = CD", "Симетралата дава равни разстояния до A и до B: CA = CB."], [2, "⇒ DA = DC", "Симетралата дава DA = DB."], [4, "⇒ △ACD ≅ △BDC (III признак)", "C отговаря на C и D на D: CA = CB, DA = DB."]] },
    { k: "p", prob: "C и D са от различни страни на AB, AC = BD и AD = BC. Докажи, че AC ∥ BD.", fig: function () { return comFig(40, 75, true); },
      L: [["AC = BD, BC = AD", "Какво е дадено?", ""], ["AB = BA (обща)", "Коя е третата страна?", ""], ["⇒ △ABC ≅ △BAD (III признак)", "Какво следва?", "A ↔ B, C ↔ D."], ["⇒ ∢BAC = ∢ABD", "Кои ъгли са съответни?", "Ъгълът при A и ъгълът при B."], ["Те са кръстни ⇒ AC ∥ BD", "Защо са успоредни?", "Равни кръстни ъгли при пресечна AB."]],
      E: [[2, "⇒ △ABC ≅ △BAD (I признак)", "Използвахме три равни страни — това е III признак."], [3, "⇒ ∢BAC = ∢BAD", "A ↔ B и C ↔ D, значи ∢BAC = ∢ABD."], [4, "Те са съседни ⇒ AC ∥ BD", "∢BAC и ∢ABD са кръстни ъгли при пресечна AB."]] },
    { k: "k", prob: "AC = AD и BC = BD. Докажи, че AB разполовява ∢CAD.", fig: function () { var P = byAng(45, 30); P.D = [P.C[0], -P.C[1]]; return geo(P, { poly: ["ADBC"], seg: [["AB", RED]], tick: [["AC", 1], ["AD", 1], ["BC", 2], ["BD", 2]] }); },
      L: [["AC = AD, BC = BD", "Какво е дадено?", ""], ["AB = AB (обща)", "Коя е третата страна?", ""], ["⇒ △ABC ≅ △ABD (III признак)", "Какво следва?", "Три съответно равни страни."], ["⇒ ∢CAB = ∢DAB", "Кои ъгли са съответни?", "C ↔ D, A ↔ A, B ↔ B."], ["⇒ AB разполовява ∢CAD", "Какъв е изводът?", "Двата ъгъла при A са равни."]],
      E: [[2, "⇒ △ABC ≅ △BAD (III признак)", "AC = AD, значи A отговаря на A, а не на B."], [3, "⇒ ∢CAB = ∢ABD", "A отговаря на A: ∢CAB = ∢DAB."], [4, "⇒ AB разполовява ∢ACB", "Равните ъгли са при A."]] },
    { k: "e", lv: 2, prob: "△ABC и △A′B′C′ са равностранни и AB = A′B′. Докажи, че са еднакви.", fig: function () { var P = byAng(60, 60); return geo2(P, { poly: ["ABC"], tick: [["AB", 1], ["BC", 1], ["AC", 1]] }, ren(P, "A′B′C′"), { poly: ["A′B′C′"], tick: [["A′B′", 1], ["B′C′", 1], ["A′C′", 1]] }); },
      L: [["AB = A′B′", "Какво е дадено?", ""], ["AB = BC = AC", "Какво знаем за △ABC?", "Равностранен е."], ["A′B′ = B′C′ = A′C′", "А за △A′B′C′?", "И той е равностранен."], ["⇒ BC = B′C′, AC = A′C′", "Какво следва?", "Всички са равни на AB = A′B′."], ["⇒ △ABC ≅ △A′B′C′ (III признак)", "Какъв е изводът?", "Три съответно равни страни."]],
      E: [[4, "⇒ △ABC ≅ △A′B′C′ (защото ъглите са по 60°)", "Равни ъгли не стигат — всички равностранни триъгълници са с ъгли 60°, но не са еднакви."], [3, "⇒ BC = B′C′, AC = 2 · A′C′", "Всичките шест страни са равни помежду си."]] }
  ]);
  var MG = { genWhich: genWhich, genCommon: genCommon, genEq: genEq, genKite: genKite, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 88", title: "Трети признак за еднаквост на триъгълници", color: "#2F6FDB",
    introRule: "<b>III признак:</b> ако <b>трите страни</b> на един триъгълник са съответно равни на трите страни на друг, триъгълниците са еднакви. Припомни си: <b>I</b> — две страни и ъгълът между тях; <b>II</b> — страна и два ъгъла. Само три равни ъгъла <b>не стигат</b>. Общата страна също се брои за равна.",
    levels: [["основно", "чертеж, цели градуси"], ["като в учебника", "два случая, уравнение, минути"]],
    cards: [{ title: "По кой признак?", n: 4, kind: "quiz", gen: "genWhich", rule: "Преброй равните страни. Ако има ъгъл — къде е спрямо тях?" },
      { title: "Обща страна", n: 3, kind: "inputs", gen: "genCommon", rule: "AC = BD, AD = BC и общата AB — III признак." },
      { title: "С уравнение", n: 3, kind: "inputs", gen: "genEq", rule: "Означи равните ъгли с x." },
      { title: "От двете страни на AB", n: 3, kind: "inputs", gen: "genKite", rule: "△ABC ≅ △ABD, затова AB разполовява ъглите при A и при B." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Кои страни са равни? Кой връх на кой отговаря?" }],
    printLead: "Намери ъглите. Обоснови се с трети признак.", print: sheet([genCommon, genEq, genKite], 6) };
