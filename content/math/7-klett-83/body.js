  // Урок 83 „Равнобедрен триъгълник“ (стр. 15–16)
  function isoFig(b, o) { o = o || {}; o.poly = ["ABC"]; o.tick = [["AC", 1], ["BC", 1]]; o.h = o.h || 220; return geo(byAng(b, b), o); }
  // 1. Ъглите (зад. 1)
  function genAng(lv) {
    if (lv === 2 && Math.random() < 0.5) {
      var big = Math.random() < 0.5, k = big ? pick([2, 4, 7]) : pick([2, 3, 4]), top = big ? 180 / (2 * k + 1) : k * 180 / (k + 2), bs = (180 - top) / 2, x = big ? "∢ACB = x,  ∢BAC = ∢ABC = " + k + "x" : "∢BAC = ∢ABC = x,  ∢ACB = " + k + "x", s = big ? 2 * k + 1 : k + 2;
      return { key: "k" + big + k, fig: isoFig(bs), q: "В △ABC AC = BC. " + (big ? "Ъгълът при основата е " + k + " пъти по-голям от ъгъла при C." : "Ъгълът при C е " + k + " пъти по-голям от ъгъла при основата."), ask: "Намери ъглите.", fields: [F("∢BAC", bs, "°"), F("∢ABC", bs, "°"), F("∢ACB", top, "°")], check: false,
        why: x.replace(/ {2}/g, " ") + ". " + s + "x = 180° ⇒ x = " + 180 / s + "°. ∢BAC = ∢ABC = " + bs + "°, ∢ACB = " + top + "°.", hints: ["Означи по-малкия ъгъл с x.", "Ъглите при основата са ДВА и са равни."],
        steps: [S("Как изразяваме ъглите?", x, "Ъглите при основата са равни."), S("Какво уравнение получаваме?", s + "x = 180° ⇒ x = " + 180 / s + "°", "Сбор на ъглите в триъгълник."), S("Колко са ъглите?", "∢BAC = ∢ABC = " + bs + "°,  ∢ACB = " + top + "°", "")] };
    }
    var g = Math.random() < 0.5, b = lv === 1 ? ri(30, 80) : ri(30, 79) + pick([0.25, 0.5, 0.75]), t = 180 - 2 * b;
    if (g) return { key: "t" + t, fig: isoFig(b, { ang: [["ACB", ORG, dm(t)]] }), q: "В △ABC AC = BC и ∢ACB = " + dm(t) + ".", ask: "Колко е ∢BAC?", fields: lv === 1 ? [F("∢BAC", b, "°")] : DM(b, "∢BAC ="), check: false, why: "Ъглите при основата са равни: ∢BAC = ∢ABC = (180° − " + dm(t) + ") : 2 = " + dm(b) + ".", hints: ["Кои ъгли са равни?", "Двата ъгъла при основата заедно са 180° − " + dm(t) + "."],
      steps: [S("Кои ъгли са равни?", "∢BAC = ∢ABC", "Срещу равните страни AC и BC — ъгли при основата."), S("Колко са двата заедно?", "180° − " + dm(t) + " = " + dm(2 * b), "Сбор на ъглите."), S("Колко е единият?", dm(2 * b) + " : 2 = " + dm(b), "")] };
    return { key: "b" + b, fig: isoFig(b, { ang: [["ABC", ORG, dm(b)]] }), q: "В △ABC AC = BC и ∢ABC = " + dm(b) + ".", ask: "Намери ∢BAC и ∢ACB.", fields: lv === 1 ? [F("∢BAC", b, "°"), F("∢ACB", t, "°")] : DM(b, "∢BAC =").concat(DM(t, "∢ACB =")), check: false, why: "∢BAC = ∢ABC = " + dm(b) + " (при основата). ∢ACB = 180° − 2 · " + dm(b) + " = " + dm(t) + ".", hints: ["∢ABC е при основата. Кой ъгъл е равен на него?", "∢ACB = 180° − двата при основата."],
      steps: [S("Колко е ∢BAC?", "∢BAC = ∢ABC = " + dm(b), "Ъгли при основата на равнобедрен триъгълник."), S("Колко е ∢ACB?", "180° − 2 · " + dm(b) + " = " + dm(t), "Сбор на ъглите.")] };
  }
  // 2. Равни ъгли → равни страни (зад. 2, следствие 2, задача 1)
  function genPer(lv) {
    var k = pick(lv === 1 ? ["two", "two", "eq"] : ["two", "sixty", "third"]), h = lv === 2 ? 0.5 : 0;
    if (k === "two") { var a = ri(3, 12) + h, c = ri(2, Math.ceil(2 * a) - 1); return { key: "w" + a + "_" + c, q: "В △ABC ∢ABC = ∢BAC, AC = " + cm(a) + ", AB = " + cm(c) + ".", ask: "Колко е периметърът?", fields: [{ label: "P =", val: 2 * a + c, after: "cm" }], check: false,
      why: "Срещу равните ъгли лежат равни страни: BC = AC = " + cm(a) + ". P = 2 · " + num(a) + " + " + c + " = " + cm(2 * a + c) + ".", hints: ["Коя страна е срещу ∢ABC? А срещу ∢BAC?"],
      steps: [S("Кои страни са равни?", "∢ABC = ∢BAC ⇒ AC = BC = " + cm(a), "Срещу ∢ABC е AC, срещу ∢BAC е BC. Два равни ъгъла ⇒ равнобедрен."), S("Колко е периметърът?", num(a) + " + " + num(a) + " + " + c + " = " + cm(2 * a + c), "")] }; }
    if (k === "third") { var A = ri(35, 75), C = 180 - 2 * A, s = ri(4, 15) + h, r = Math.random() < 0.5; if (A === 60) return genPer(lv); return { key: "d" + A + s, q: "В △ABC ∢A = " + A + "°, " + (r ? "∢C = " + C + "°" : "∢B = " + A + "°") + " и AC = " + cm(s) + ". Периметърът е " + cm(2 * s + Math.round(2 * s * Math.cos(R(A)))) + ".", ask: "Намери BC и AB.", fields: [F("BC", s), F("AB", Math.round(2 * s * Math.cos(R(A))))], check: false,
      why: (r ? "∢B = 180° − " + A + "° − " + C + "° = " + A + "°. " : "") + "∢A = ∢B ⇒ BC = AC = " + cm(s) + ". AB = P − 2 · " + num(s) + " = " + cm(Math.round(2 * s * Math.cos(R(A)))) + ".", hints: [r ? "Колко е ∢B?" : "Кои страни са срещу равните ъгли?", "Щом ∢A = ∢B, кои страни са равни?"],
      steps: (r ? [S("Колко е ∢B?", "180° − " + A + "° − " + C + "° = " + A + "°", "Сбор на ъглите.")] : []).concat([S("Кои страни са равни?", "∢A = ∢B ⇒ BC = AC = " + cm(s), "Два равни ъгъла ⇒ равнобедрен."), S("Колко е AB?", "AB = P − AC − BC = " + cm(Math.round(2 * s * Math.cos(R(A)))), "")]) }; }
    var e = ri(3, 15) + h; return k === "eq" ? { key: "e" + e, q: "В △ABC ∢A = ∢B = ∢C и AB = " + cm(e) + ".", ask: "Колко е периметърът?", fields: [{ label: "P =", val: 3 * e, after: "cm" }], check: false, why: "Три равни ъгъла ⇒ равностранен. P = 3 · " + num(e) + " = " + cm(3 * e) + ".", hints: ["Какъв е триъгълник с три равни ъгъла?"], steps: [S("Какъв е триъгълникът?", "равностранен", "Трите ъгъла са равни (по 60°)."), S("Колко е периметърът?", "3 · " + num(e) + " = " + cm(3 * e), "")] }
      : { key: "x" + e, q: "В △ABC AC = BC, " + pick(["∢ACB", "∢BAC"]) + " = 60° и AB = " + cm(e) + ".", ask: "Колко е периметърът?", fields: [{ label: "P =", val: 3 * e, after: "cm" }], check: false, why: "Равнобедрен триъгълник с ъгъл 60° е равностранен. P = 3 · " + num(e) + " = " + cm(3 * e) + ".", hints: ["Намери другите ъгли."], steps: [S("Колко са другите ъгли?", "и трите са по 60°", "Ако 60° е при върха: (180° − 60°) : 2 = 60°. Ако е при основата: другият също е 60°, а третият — 180° − 120° = 60°."), S("Какъв е триъгълникът?", "равностранен", "Три равни ъгъла."), S("Колко е периметърът?", "3 · " + num(e) + " = " + cm(3 * e), "")] };
  }
  // 3. Точка върху страна (зад. 3 и 4)
  function genSeg(lv) {
    var x = ri(3, 12) + (lv === 2 ? pick([0, 0.5]) : 0), t;
    if (Math.random() < 0.5) {
      var al = ri(28, 45), P = byAng(al, 90); P.O = mid(P.A, P.C);
      var f = geo(P, { poly: ["ABC"], seg: [["OB", BLU]], tick: [["OC", 1], ["OB", 1]], ang: [["OAB", ORG], ["OBA", ORG]], at: { O: [-14, -14] } });
      if (lv === 2 && Math.random() < 0.6) return { key: "p" + x + al, fig: f, q: "O лежи на AC, OC = OB и ∢OAB = ∢OBA. AC = " + cm(2 * x) + ".", ask: "Колко е OB?", fields: [F("OB", x)], check: false, why: "∢OAB = ∢OBA ⇒ AO = OB. И OC = OB ⇒ AO = OC = " + cm(2 * x) + " : 2. OB = " + cm(x) + ".", hints: ["Какъв е △AOB?", "AO = OB = OC."],
        steps: [S("Какъв е △AOB?", "∢OAB = ∢OBA ⇒ AO = OB", "Срещу равни ъгли — равни страни."), S("Какво следва за AO и OC?", "AO = OB = OC", "По условие OC = OB."), S("Колко е OB?", num(2 * x) + " : 2 = " + cm(x), "AC = AO + OC.")] };
      return { key: "o" + x + al, fig: f, q: "O лежи на AC, OC = OB = " + cm(x) + " и ∢OAB = ∢OBA.", ask: "Намери AO и AC.", fields: [F("AO", x), F("AC", 2 * x)], check: false, why: "∢OAB = ∢OBA ⇒ AO = OB = " + cm(x) + ". AC = AO + OC = " + cm(2 * x) + ".", hints: ["Какъв е △AOB?", "AC = AO + OC."],
        steps: [S("Какъв е △AOB?", "равнобедрен: AO = OB = " + cm(x), "Срещу равните ъгли лежат равни страни."), S("Колко е AC?", "AO + OC = " + num(x) + " + " + num(x) + " = " + cm(2 * x), "")] };
    }
    var W = byAng(60, 30); W.M = mid(W.A, W.B);
    t = { fig: geo(W, { poly: ["ABC"], seg: [["CM", BLU]], right: ["ACB"], ang: [["BAC", ORG, "60°"], ["CMB", BLU, "120°"]], at: { M: [0, 20] } }), check: false, hints: ["Колко е ∢AMC? А ∢ACM?", "Какъв е △AMC? А △CMB — намери ъглите му."] };
    var st = [S("Колко е ∢AMC?", "180° − 120° = 60°", "Съседни ъгли."), S("Какъв е △AMC?", "равностранен: AC = CM = AM", "Два ъгъла по 60° ⇒ и третият е 60°."), S("Какви са ъглите на △CMB?", "∢MCB = 90° − 60° = 30°,  ∢CBM = 30°", "∢ACM = 60°, а 180° − 120° − 30° = 30°."), S("Какво следва?", "MB = CM", "Равни ъгли ⇒ равни страни.")];
    if (lv === 2 && Math.random() < 0.6) { t.key = "r" + x; t.q = "∢ACB = 90°, ∢BAC = 60°, M лежи на AB и ∢BMC = 120°. AB = " + cm(2 * x) + "."; t.ask = "Намери CM и AC."; t.fields = [F("CM", x), F("AC", x)]; t.why = "△AMC е равностранен (ъгли 60°), а △CMB — равнобедрен (ъгли по 30°). AM = CM = MB ⇒ CM = AC = " + cm(2 * x) + " : 2 = " + cm(x) + "."; t.steps = st.concat([S("Колко са CM и AC?", num(2 * x) + " : 2 = " + cm(x), "AB = AM + MB = 2 · CM.")]); return t; }
    t.key = "c" + x; t.q = "∢ACB = 90°, ∢BAC = 60°, M лежи на AB и ∢BMC = 120°. AC = " + cm(x) + "."; t.ask = "Намери CM и AB."; t.fields = [F("CM", x), F("AB", 2 * x)]; t.why = "△AMC е с ъгли по 60° ⇒ CM = AM = AC = " + cm(x) + ". В △CMB ъглите при B и C са по 30° ⇒ MB = CM. AB = " + cm(2 * x) + "."; t.steps = st.concat([S("Колко е AB?", "AM + MB = " + num(x) + " + " + num(x) + " = " + cm(2 * x), "")]); return t;
  }
  // 4. Два равнобедрени триъгълника (зад. 5, задача 2)
  function genChain(lv) {
    if (lv === 2 && Math.random() < 0.5) {
      var a = 2 * ri(15, 24), b = 90 - a / 2, P = { A: [0, 1], B: [-Math.tan(R(a / 2)), 0], C: [Math.tan(R(a / 2)), 0] }; P.M = mid(P.A, P.B, 0.5); var am = 0.5, an_ = 2 * am * Math.cos(R(a)); if (an_ >= 0.95) an_ = 0.95; P.N = mid(P.A, P.C, an_);
      return { key: "n" + a, fig: geo(P, { poly: ["ABC"], seg: [["MN", BLU]], tick: [["AM", 1], ["MN", 1]], ang: [["BAC", ORG, a + "°"]], h: 250 }), q: "AB = AC и ∢BAC = " + a + "°. M е на AB, N е на AC и AM = MN.", ask: "Намери ∢ABC, ∢ANM и ∢AMN.", fields: [F("∢ABC", b, "°"), F("∢ANM", a, "°"), F("∢AMN", 180 - 2 * a, "°")], check: false,
        why: "∢ABC = (180° − " + a + "°) : 2 = " + b + "°. В △AMN AM = MN ⇒ ∢ANM = ∢MAN = " + a + "°, ∢AMN = 180° − 2 · " + a + "° = " + (180 - 2 * a) + "°.", hints: ["В △ABC равните страни са AB и AC.", "В △AMN равните са AM и MN — основата е AN."],
        steps: [S("Колко е ∢ABC?", "(180° − " + a + "°) : 2 = " + b + "°", "AB = AC ⇒ ъглите при BC са равни."), S("Кои ъгли на △AMN са равни?", "∢ANM = ∢MAN = " + a + "°", "AM = MN, основата е AN."), S("Колко е ∢AMN?", "180° − 2 · " + a + "° = " + (180 - 2 * a) + "°", "")] };
    }
    var g = ri(20, 40), W = byAng(180 - 3 * g, 2 * g), bc = Math.hypot(W.B[0] - W.C[0], W.B[1] - W.C[1]); W.M = mid(W.C, W.B, 1 / bc); if (g > 40) return genChain(lv);
    var base = { key: "g" + g, fig: geo(W, { poly: ["ABC"], seg: [["AM", BLU]], tick: [["AB", 1], ["AM", 1], ["MC", 1]], ang: [["ACB", ORG, g + "°"]], h: 240 }), q: "M лежи на BC и AB = AM = MC. ∢ACB = " + g + "°.", check: false, hints: ["Започни от △AMC: AM = MC.", "∢AMB е външен за △AMC."] };
    var s2 = [S("Колко е ∢MAC?", "∢MAC = ∢ACB = " + g + "°", "AM = MC ⇒ △AMC е равнобедрен."), S("Колко е ∢AMB?", g + "° + " + g + "° = " + 2 * g + "°", "Външен ъгъл за △AMC."), S("Колко е ∢ABC?", "∢ABC = ∢AMB = " + 2 * g + "°", "AB = AM ⇒ △ABM е равнобедрен.")];
    if (lv === 1) { base.ask = "Колко е ∢ABC?"; base.fields = [F("∢ABC", 2 * g, "°")]; base.why = "△AMC: ∢MAC = " + g + "°. ∢AMB = 2 · " + g + "° = " + 2 * g + "° (външен). AB = AM ⇒ ∢ABC = ∢AMB = " + 2 * g + "°."; base.steps = s2; return base; }
    base.ask = "Намери ∢ABC и ∢BAC."; base.fields = [F("∢ABC", 2 * g, "°"), F("∢BAC", 180 - 3 * g, "°")]; base.why = "∢MAC = " + g + "°, ∢AMB = " + 2 * g + "° (външен) ⇒ ∢ABC = " + 2 * g + "°. ∢BAC = 180° − " + 2 * g + "° − " + g + "° = " + (180 - 3 * g) + "°."; base.steps = s2.concat([S("Колко е ∢BAC?", "180° − (" + 2 * g + "° + " + g + "°) = " + (180 - 3 * g) + "°", "Сбор на ъглите в △ABC.")]); return base;
  }
  // 5. Кои страни са равни?
  function genWhich(lv) {
    var k = pick(["iso", "iso", "no", "eq"]), a, b, c, ans, V = ["A", "B", "C"], OP = { A: "BC", B: "AC", C: "AB" };
    if (k === "eq") a = b = c = 60; else if (k === "iso") { a = ri(35, 80); if (a === 60) a = 58; var i = ri(0, 2), v = [a, a, a]; v[i] = 180 - 2 * a; a = v[0]; b = v[1]; c = v[2]; } else { a = ri(35, 80); b = ri(35, 80); c = 180 - a - b; if (a === b || b === c || a === c) return genWhich(lv); }
    var A = [a, b, c], hide = ri(0, 2), sh = [0, 1, 2].filter(function (x) { return x !== hide; });
    if (k === "eq") ans = "и трите"; else if (k === "no") ans = "никои"; else { var e = a === b ? [0, 1] : b === c ? [1, 2] : [0, 2]; ans = [OP[V[e[0]]], OP[V[e[1]]]].sort().join(" и "); }
    var full = "∢A = " + a + "°, ∢B = " + b + "°, ∢C = " + c + "°", W = ["AB и AC", "AB и BC", "AC и BC", "никои", "и трите"];
    var q = lv === 1 ? full : "∢" + V[sh[0]] + " = " + A[sh[0]] + "°, ∢" + V[sh[1]] + " = " + A[sh[1]] + "°";
    var concl = k === "eq" ? "Трите ъгъла са равни ⇒ равностранен." : k === "no" ? "Няма равни ъгли ⇒ няма равни страни." : "Равните страни лежат срещу равните ъгли: " + ans + ".";
    var x = { ask: "Кои страни са равни?", wrong: "Равните страни лежат СРЕЩУ равните ъгли.", steps: (lv === 2 ? [S("Колко е третият ъгъл?", "∢" + V[hide] + " = 180° − " + A[sh[0]] + "° − " + A[sh[1]] + "° = " + A[hide] + "°", "")] : []).concat([S("Има ли равни ъгли?", full, ""), S("Кои страни лежат срещу тях?", ans, concl)]) };
    var t = Q("y" + A + hide, "В △ABC " + q + ".", ans, [], (lv === 2 ? "∢" + V[hide] + " = " + A[hide] + "°. " : "") + concl, x); t.opts = W; return t;
  }

  var MG = { genAng: genAng, genPer: genPer, genSeg: genSeg, genChain: genChain, genWhich: genWhich, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 83", title: "Равнобедрен триъгълник", color: "#2F6FDB",
    introRule: "<b>Свойство:</b> в равнобедрен триъгълник ъглите при основата са равни. <b>Признак:</b> ако два ъгъла в триъгълник са равни, той е равнобедрен — равните страни са <b>срещу</b> равните ъгли. Равностранният има три ъгъла по <b>60°</b>. Равнобедрен триъгълник с ъгъл 60° е равностранен.",
    levels: [["основно", "цели градуси"], ["като в учебника", "минути, отношения, повече стъпки"]],
    cards: [{ title: "Ъглите", n: 4, kind: "inputs", gen: "genAng", rule: "Ъглите при основата са равни. Сборът на трите е 180°." },
      { title: "Равни ъгли → равни страни", n: 3, kind: "inputs", gen: "genPer", rule: "Срещу равни ъгли лежат равни страни." },
      { title: "Точка върху страна", n: 3, kind: "inputs", gen: "genSeg", rule: "Намери ъглите на малките триъгълници. Кой от тях е равнобедрен?" },
      { title: "Равнобедрен в равнобедрен", n: 3, kind: "inputs", gen: "genChain", rule: "Тръгни от триъгълника, за който знаеш ъгъл и равни страни." },
      { title: "Кои страни са равни?", n: 3, kind: "quiz", gen: "genWhich", rule: "Равните страни са срещу равните ъгли.", rule2: "Първо намери третия ъгъл." }],
    printLead: "Намери търсеното.", print: sheet([genAng, genPer, genSeg, genChain], 8) };
