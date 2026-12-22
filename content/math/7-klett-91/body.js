  // Урок 91 „Правоъгълен триъгълник с ъгъл 30°“ (стр. 28–29)
  function P30() { return byAng(60, 30); }   // ∢C = 90°, ∢A = 60°, ∢B = 30°; AC = AB : 2
  // 1. Катет и хипотенуза (зад. 1, 2, 4)
  function genLeg(lv) {
    var a = lv === 1 ? ri(2, 14) + pick([0, 0, 0.5]) : ri(20, 99) / 10, n = pick(["ABC", "MNP", "KLM", "DEF"]).split(""), T = n.join(""), P = turn(ren(P30(), T), pick([0, 60, 180, 90]), Math.random() < 0.5), leg = sd(n, 0, 2), hyp = sd(n, 0, 1), C = an(n, 2), B = an(n, 1), A = an(n, 0), k = pick(lv === 1 ? ["h", "l"] : ["h", "l", "sum", "dif"]), six = lv === 2 && Math.random() < 0.5;
    var fig = geo(P, { poly: [T], right: [C.slice(1)], ang: six ? [[A.slice(1), BLU, "60°"]] : [[B.slice(1), ORG, "30°"]] }), g = "∢" + n[2] + " = 90°, " + (six ? "∢" + n[0] + " = 60°" : "∢" + n[1] + " = 30°"), s0 = (six ? [S("Колко е третият ъгъл?", "∢" + n[1] + " = 90° − 60° = 30°", "Острите ъгли имат сбор 90°.")] : []).concat([S("Кой катет е срещу 30°?", leg, "Той не минава през върха " + n[1] + "."), S("Какво знаем за него?", leg + " = " + hyp + " : 2", "Катетът срещу 30° е половината от хипотенузата.")]);
    var t = { key: k + a, fig: fig, check: false, hints: ["Кой катет е срещу ъгъла 30°?", hyp + " е хипотенузата, " + leg + " = " + hyp + " : 2."] }, w0 = (six ? "∢" + n[1] + " = 30°. " : "");
    if (k === "h") { t.q = "В △" + T + " " + g + ", " + hyp + " = " + cm(2 * a) + "."; t.ask = "Колко е " + leg + "?"; t.fields = [F(leg, a)]; t.why = w0 + leg + " е срещу 30° ⇒ " + leg + " = " + num(Math.round(20 * a) / 10) + " : 2 = " + cm(a) + "."; t.steps = s0.concat([S("Колко е " + leg + "?", num(Math.round(20 * a) / 10) + " : 2 = " + cm(a), "")]); }
    if (k === "l") { t.q = "В △" + T + " " + g + ", " + leg + " = " + cm(a) + "."; t.ask = "Колко е " + hyp + "?"; t.fields = [F(hyp, 2 * a)]; t.why = w0 + leg + " е срещу 30° ⇒ " + hyp + " = 2 · " + num(a) + " = " + cm(2 * a) + "."; t.steps = s0.concat([S("Колко е " + hyp + "?", "2 · " + num(a) + " = " + cm(2 * a), "")]); }
    if (k === "sum") { t.q = "В △" + T + " " + g + ", а " + leg + " + " + hyp + " = " + cm(3 * a) + "."; t.ask = "Намери " + leg + " и " + hyp + "."; t.fields = [F(leg, a), F(hyp, 2 * a)]; t.why = w0 + leg + " = x, " + hyp + " = 2x ⇒ 3x = " + num(Math.round(30 * a) / 10) + " ⇒ x = " + num(a) + ". " + leg + " = " + cm(a) + ", " + hyp + " = " + cm(2 * a) + "."; t.steps = s0.concat([S("Какво уравнение получаваме?", "x + 2x = " + num(Math.round(30 * a) / 10) + " ⇒ x = " + num(a), leg + " = x, " + hyp + " = 2x."), S("Колко са страните?", leg + " = " + cm(a) + ",  " + hyp + " = " + cm(2 * a), "")]); }
    if (k === "dif") { t.q = "В △" + T + " " + g + ", а " + hyp + " е с " + cm(a) + " по-голяма от " + leg + "."; t.ask = "Намери " + leg + " и " + hyp + "."; t.fields = [F(leg, a), F(hyp, 2 * a)]; t.why = w0 + leg + " = x, " + hyp + " = 2x ⇒ 2x − x = " + num(a) + " ⇒ x = " + num(a) + ". " + leg + " = " + cm(a) + ", " + hyp + " = " + cm(2 * a) + "."; t.steps = s0.concat([S("Какво уравнение получаваме?", "2x − x = " + num(a) + " ⇒ x = " + num(a), leg + " = x, " + hyp + " = 2x."), S("Колко са страните?", leg + " = " + cm(a) + ",  " + hyp + " = " + cm(2 * a), "")]); }
    return t;
  }
  // 2. Равностранен триъгълник (зад. 3 и 5)
  function genEq(lv) {
    var d = ri(3, 16) / 2 + (lv === 2 ? pick([0, 0.2, 0.4]) : 0), P = byAng(60, 60); d = Math.round(d * 10) / 10; P.M = [0.5, 0]; P.K = [0.125, 0.125 * Math.sqrt(3)];
    var f = geo(P, { poly: ["ABC"], seg: [["CM", BLU], ["MK", RED]], right: ["CKM", "CMB"], tick: [["AM", 1], ["MB", 1]], at: { M: [0, 18] }, h: 230 });
    var st = [S("Колко е ∢ACM?", "60° : 2 = 30°", "В равностранен триъгълник медианата CM разполовява ъгъла."), S("Какъв е △MKC?", "правоъгълен с ъгъл 30° при C", "MK ⊥ AC."), S("Какво знаем за MK?", "MK = CM : 2", "MK е катетът срещу 30°, CM е хипотенузата.")];
    if (Math.random() < 0.5) return { key: "m" + d, fig: f, q: "△ABC е равностранен, CM е медиана, CM = " + cm(2 * d) + ". MK ⊥ AC.", ask: "Колко е разстоянието от M до AC? А до BC?", fields: [{ label: "до AC:", val: d, after: "cm" }, { label: "до BC:", val: d, after: "cm" }], check: false, why: "∢ACM = 30°. В правоъгълния △MKC MK е срещу 30° ⇒ MK = " + num(Math.round(20 * d) / 10) + " : 2 = " + cm(d) + ". До BC е същото: ∢BCM = 30°.", hints: ["Колко е ∢ACM?", "MK е катет срещу 30°."], steps: st.concat([S("Колко са разстоянията?", num(Math.round(20 * d) / 10) + " : 2 = " + cm(d) + " до двете страни", "И ∢BCM = 30°.")]) };
    return { key: "k" + d, fig: f, q: "△ABC е равностранен, M е средата на AB. Разстоянието от M до AC е MK = " + cm(d) + ".", ask: "Колко е медианата CM?", fields: [F("CM", 2 * d)], check: false, why: "∢ACM = 30° ⇒ MK = CM : 2 ⇒ CM = 2 · " + num(d) + " = " + cm(2 * d) + ".", hints: ["Колко е ∢ACM?", "CM е хипотенузата в △MKC."], steps: st.concat([S("Колко е CM?", "2 · " + num(d) + " = " + cm(2 * d), "")]) };
  }
  // 3. Равнобедрен със 120° (зад. 6 и 7)
  function genIso(lv) {
    var h = ri(3, 16) / 2 + (lv === 2 ? pick([0, 0.2, 0.3]) : 0); h = Math.round(h * 10) / 10; var P = byAng(30, 30);
    if (lv === 1 || Math.random() < 0.35) {
      P.H = [0.5, 0]; var rev = Math.random() < 0.5, f = geo(P, { poly: ["ABC"], seg: [["CH", RED]], right: ["CHB"], tick: [["AC", 1], ["BC", 1]], ang: [["ACB", ORG]], at: { H: [0, 18] }, h: 180 });
      return { key: (rev ? "r" : "h") + h, fig: f, q: "AC = BC, ∢ACB = 120°, CH е височина. " + (rev ? "CH = " + cm(h) : "AC = " + cm(2 * h)) + ".", ask: rev ? "Колко е AC?" : "Колко е CH?", fields: [rev ? F("AC", 2 * h) : F("CH", h)], check: false, why: "∢CAB = (180° − 120°) : 2 = 30°. CH е срещу 30° в △AHC ⇒ CH = AC : 2, " + (rev ? "AC = " + cm(2 * h) : "CH = " + cm(h)) + ".", hints: ["Колко са ъглите при основата?", "△AHC е правоъгълен с ъгъл 30°."],
        steps: [S("Колко е ∢CAB?", "(180° − 120°) : 2 = 30°", "Ъглите при основата са равни."), S("Какво знаем за CH?", "CH = AC : 2", "Катет срещу 30° в △AHC."), S("Колко е търсената отсечка?", rev ? "AC = 2 · " + num(h) + " = " + cm(2 * h) : "CH = " + cm(2 * h) + " : 2 = " + cm(h), "")] };
    }
    P.M = [0.5, 0]; P.K = [1 - 0.5 * 0.75, 0.5 * Math.sin(R(30)) * Math.cos(R(30))];
    var r2 = Math.random() < 0.5; return { key: "b" + r2 + h, fig: geo(P, { poly: ["ABC"], seg: [["MK", RED]], right: ["MKB"], tick: [["AM", 1], ["MB", 1]], ang: [["ACB", ORG, "120°"]], at: { M: [0, 18], K: [12, -8] }, h: 180 }), q: "AC = BC, ∢ACB = 120°, M е средата на AB, MK ⊥ BC. " + (r2 ? "AB = " + cm(4 * h) : "MK = " + cm(h)) + ".", ask: r2 ? "Колко е MK?" : "Колко е AB?", fields: [r2 ? F("MK", h) : F("AB", 4 * h)], check: false,
      why: "∢ABC = 30° ⇒ в △MKB MK = MB : 2. " + (r2 ? "MB = " + cm(2 * h) + ", MK = " + cm(h) : "MB = " + cm(2 * h) + ", AB = 2 · MB = " + cm(4 * h)) + ".", hints: ["Колко е ∢ABC?", "MK е катет срещу 30°, MB е хипотенузата."],
      steps: [S("Колко е ∢ABC?", "(180° − 120°) : 2 = 30°", ""), S("Какво знаем за MK?", "MK = MB : 2", "Катет срещу 30° в △MKB."), S("Колко е MB?", r2 ? cm(4 * h) + " : 2 = " + cm(2 * h) : "2 · " + num(h) + " = " + cm(2 * h), r2 ? "M е средата на AB." : ""), S("Колко е търсената отсечка?", r2 ? "MK = " + cm(2 * h) + " : 2 = " + cm(h) : "AB = 2 · MB = " + cm(4 * h), "")] };
  }
  // 4. Намери ъглите (теорема б, зад. 8)
  function genAng(lv) {
    var x = ri(3, 12) + (lv === 2 ? 0.5 : 0);
    if (lv === 1) {
      var n = pick(["ABC", "MNP", "KLM", "DEF"]).split(""), T = n.join(""), P = turn(ren(P30(), T), pick([0, 90, 180]), Math.random() < 0.5), leg = sd(n, 0, 2), hyp = sd(n, 0, 1);
      return { key: "a" + x + T, fig: geo(P, { poly: [T], right: [an(n, 2).slice(1)] }), q: "В △" + T + " ∢" + n[2] + " = 90°, " + hyp + " = " + 2 * x + " cm, " + leg + " = " + x + " cm.", ask: "Намери острите ъгли.", fields: [F("∢" + n[1], 30, "°"), F("∢" + n[0], 60, "°")], check: false, why: leg + " = " + hyp + " : 2 ⇒ ъгълът срещу " + leg + " е 30°: ∢" + n[1] + " = 30°. ∢" + n[0] + " = 60°.", wrong: "30° е ъгълът СРЕЩУ по-късия катет.", hints: ["Сравни " + leg + " с " + hyp + ".", "Кой ъгъл е срещу " + leg + "?"],
        steps: [S("Как са " + leg + " и " + hyp + "?", leg + " = " + hyp + " : 2", x + " е половината от " + 2 * x + "."), S("Кой ъгъл е 30°?", "∢" + n[1] + " = 30°", "Ъгълът срещу катета, равен на половината хипотенуза."), S("Колко е другият?", "∢" + n[0] + " = 90° − 30° = 60°", "")] };
    }
    var iso = Math.random() < 0.5, al = iso ? 45 : 30, W = byAng(al, 30), flip = Math.random() < 0.5; if (flip) W = byAng(30, al); W.H = [W.C[0], 0]; var a = flip ? 30 : al, b = flip ? al : 30, c = 180 - a - b, e = flip ? "BH = CH" : "AH = CH", s1 = flip ? "AC" : "BC", s2 = flip ? "BC" : "AC";
    return { key: "h" + iso + flip + x, fig: geo(W, { poly: ["ABC"], seg: [["CH", RED]], right: ["CHB"], at: { H: [0, 18] } }), q: "CH е височина, CH = " + cm(x) + ", " + s1 + " = " + cm(2 * x) + (iso ? " и " + e : " и " + s2 + " = " + cm(2 * x)) + ".", ask: "Намери ъглите на △ABC.", fields: [F("∢A", a, "°"), F("∢B", b, "°"), F("∢C", c, "°")], check: false,
      why: "CH = " + s1 + " : 2 ⇒ ъгълът срещу CH е 30°: ∢" + (flip ? "A" : "B") + " = 30°. " + (iso ? e + " ⇒ ∢" + (flip ? "B" : "A") + " = 45°" : "CH = " + s2 + " : 2 ⇒ ∢" + (flip ? "B" : "A") + " = 30°") + ". ∢C = 180° − " + a + "° − " + b + "° = " + c + "°.", hints: ["Сравни CH с " + s1 + ".", iso ? "Правоъгълен триъгълник с равни катети — какви са острите му ъгли?" : "Сравни CH и с " + s2 + "."],
      steps: [S("Колко е ∢" + (flip ? "A" : "B") + "?", "CH = " + s1 + " : 2 ⇒ 30°", "Катет, равен на половината хипотенуза."), S("Колко е ∢" + (flip ? "B" : "A") + "?", iso ? e + " ⇒ 45°" : "CH = " + s2 + " : 2 ⇒ 30°", iso ? "Правоъгълен и равнобедрен триъгълник." : "По същата причина."), S("Колко е ∢C?", "180° − " + a + "° − " + b + "° = " + c + "°", "")] };
  }
  // 5. С ъглополовяща (задача 3, зад. 9)
  function genBis(lv) {
    var y = ri(3, 15) + (lv === 2 ? pick([0, 0.5]) : 0);
    if (lv === 2 && Math.random() < 0.4) {
      y = ri(3, 12); var s3 = Math.sqrt(3), W = { A: [0, 0], B: [s3, 0], C: [0, 1], D: [0.75 * s3, 0.75] }; W.O = [s3 / 2, 0.5];
      return { key: "z" + y, fig: geo(W, { seg: [["AB"], ["AC"], ["BC"], ["AD", BLU], ["BD", BLU]], right: ["BAC", "ADB"], ang: [["ACB", ORG], ["ABD", ORG]], at: { O: [0, 22] } }), q: "∢BAC = ∢ADB = 90°, ∢ACB = ∢ABD = 60°. BC = " + 4 * y + " cm, O е пресечната точка на AD и BC.", ask: "Намери AO и AD.", fields: [F("AO", 2 * y), F("AD", 3 * y)], check: false,
        why: "△AOC е с ъгли 60° ⇒ AO = OC. ∢OAB = ∢OBA = 30° ⇒ AO = OB. Значи AO = OB = BC : 2 = " + 2 * y + " cm. В △ODB ∢OBD = 60° − 30° = 30° ⇒ OD = OB : 2 = " + y + " cm. AD = " + 3 * y + " cm.", hints: ["∢ABC = 30°, ∢BAD = 30°. Какъв е △AOB? А △AOC?", "В △ODB: ∢OBD = 30°."],
        steps: [S("Какъв е △AOB?", "∢OAB = ∢OBA = 30° ⇒ AO = OB", "90° − 60° = 30° в △ABC и в △ABD."), S("Какъв е △AOC?", "равностранен ⇒ AO = OC", "∢OAC = 90° − 30° = 60°, ∢C = 60°."), S("Колко е AO?", "BC : 2 = " + 2 * y + " cm", "BO = AO = OC."), S("Колко е OD?", "OD = OB : 2 = " + y + " cm", "∢OBD = 60° − 30° = 30°, OD е срещу него."), S("Колко е AD?", 2 * y + " + " + y + " = " + 3 * y + " cm", "AD = AO + OD.")] };
    }
    var P = byAng(30, 90); P.L = [2 / 3, 0]; var k = pick(lv === 1 ? ["ab", "bl"] : ["ab", "al", "dif"]), rat = lv === 2 || Math.random() < 0.4;
    var g = rat ? "Ъглите ∢A, ∢C и ∢B на △ABC се отнасят както 1 : 2 : 3. " : "В △ABC ∢A = 30°, ∢B = 90°. ", given = { ab: "AB = " + cm(3 * y), bl: "BL = " + cm(y), al: "AL = " + cm(2 * y), dif: "AL е с " + cm(y) + " по-голяма от BL" }[k];
    var F2 = { ab: [F("AL", 2 * y), F("BL", y)], bl: [F("AL", 2 * y), F("AB", 3 * y)], al: [F("BL", y), F("AB", 3 * y)], dif: [F("BL", y), F("AB", 3 * y)] }[k], ask = { ab: "Намери AL и BL.", bl: "Намери AL и AB.", al: "Намери BL и AB.", dif: "Намери BL и AB." }[k];
    return { key: k + rat + y, fig: geo(P, { poly: ["ABC"], seg: [["CL", RED]], right: ["ABC"], ang: [["ACL", ORG, null, 30], ["LCB", ORG, null, 30]], at: { L: [0, 18] } }), q: g + "CL е ъглополовяща, " + given + ".", ask: ask, fields: F2, check: false,
      why: (rat ? "x + 2x + 3x = 180° ⇒ ∢A = 30°, ∢C = 60°, ∢B = 90°. " : "∢C = 60°. ") + "∢ACL = ∢LCB = 30°. ∢A = ∢ACL ⇒ AL = CL. В △BCL BL е срещу 30° ⇒ CL = 2 · BL. Значи AL = 2 · BL, AB = 3 · BL. BL = " + cm(y) + ", AL = " + cm(2 * y) + ", AB = " + cm(3 * y) + ".", hints: [rat ? "Първо намери ъглите: x + 2x + 3x = 180°." : "Колко е ∢C? А половината му?", "Какъв е △ALC? Коя страна е срещу 30° в △BCL?", "Ако BL = y, то AL = 2y и AB = 3y."],
      steps: [S("Колко са ъглите?", "∢A = 30°,  ∢C = 60°,  ∢B = 90°", rat ? "6x = 180° ⇒ x = 30°." : "Острите ъгли имат сбор 90°."), S("Какъв е △ALC?", "∢ACL = 30° = ∢A ⇒ AL = CL", "CL разполовява 60°."), S("Какво знаем за BL?", "CL = 2 · BL", "BL е срещу ∢LCB = 30° в правоъгълния △BCL."), S("Как изразяваме отсечките с BL = y?", "AL = 2y,  AB = 3y", ""), S("Реши.", "BL = " + cm(y) + ",  AL = " + cm(2 * y) + ",\nAB = " + cm(3 * y), "")] };
  }
  var MG = { genLeg: genLeg, genEq: genEq, genIso: genIso, genAng: genAng, genBis: genBis, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 91", title: "Правоъгълен триъгълник с ъгъл 30°", color: "#2F6FDB",
    introRule: "В правоъгълен триъгълник с ъгъл <b>30°</b> катетът <b>срещу</b> този ъгъл е равен на <b>половината от хипотенузата</b>. И обратно: ако катет е половината от хипотенузата, ъгълът срещу него е 30°. Такъв триъгълник се получава, когато разрежем равностранен по медианата.",
    levels: [["основно", "един правоъгълен триъгълник"], ["като в учебника", "ъгъл 60°, уравнение, повече стъпки"]],
    cards: [{ title: "Катет и хипотенуза", n: 4, kind: "inputs", gen: "genLeg", rule: "Катетът срещу 30° = хипотенузата : 2." },
      { title: "В равностранен", n: 3, kind: "inputs", gen: "genEq", rule: "Медианата в равностранния триъгълник дели 60° на две по 30°." },
      { title: "Равнобедрен със 120°", n: 3, kind: "inputs", gen: "genIso", rule: "Ъглите при основата са по 30°." },
      { title: "Намери ъглите", n: 3, kind: "inputs", gen: "genAng", rule: "Катет = половината хипотенуза ⇒ срещу него е 30°." },
      { title: "С ъглополовяща", n: 3, kind: "inputs", gen: "genBis", rule: "Намери ъглите, после търси равнобедрен триъгълник и катет срещу 30°." }],
    printLead: "Намери търсеното.", print: sheet([genLeg, genEq, genIso, genAng, genBis], 10) };
