  // Урок 86 „Симетрала на отсечка“ (стр. 19–20)
  // 1. Точка от симетралата (зад. 1 и 2)
  function genPoint(lv) {
    var h = lv === 2 ? 0.5 : 0, k = pick(lv === 1 ? ["two", "two", "cent"] : ["cent", "per", "per2"]);
    if (k === "two") {
      var m = ri(3, 4), a = ri(m + 1, 8), b = ri(m + 1, 8); if (a === b) return genPoint(lv);
      var ya = Math.sqrt(a * a - m * m), yb = Math.sqrt(b * b - m * m), P = { A: [-m, 0], B: [m, 0], P: [0, ya], Q: [0, -yb], M: [0, 0] };
      return { key: "t" + a + "_" + b, fig: geo(P, { seg: [["PQ", RED], ["AB"], ["AP"], ["BQ"], ["BP", "#6B7385", true], ["AQ", "#6B7385", true]], tick: [["AM", 1], ["MB", 1]], right: ["PMB"], lab: [["AP", a + ""], ["BQ", b + ""]], at: { M: [-900, 0] }, h: 250 }), q: "P и Q лежат на симетралата на AB. AP = " + a + " cm, BQ = " + b + " cm.", ask: "Намери BP и AQ.", fields: [F("BP", a), F("AQ", b)], check: false,
        why: "Всяка точка от симетралата е на равни разстояния от A и B: BP = AP = " + a + " cm, AQ = BQ = " + b + " cm.", hints: ["Какво знаем за точка от симетралата?"],
        steps: [S("Какво знаем за всяка точка от симетралата?", "на равни разстояния е от краищата A и B", "Теорема за симетралата."), S("Приложи го за P.", "BP = AP = " + a + " cm", ""), S("А за Q?", "AQ = BQ = " + b + " cm", "")] };
    }
    if (k === "cent") {
      var r = ri(4, 14) + h, w = pick(["B", "C", "A"]), T = byAng(ri(50, 65), ri(50, 65)), C = T.C; T.O = [0.5, (C[0] * C[0] + C[1] * C[1] - C[0]) / (2 * C[1])];
      var M1 = [0.5, 0], N1 = mid(T.A, T.C); T.M = M1; T.N = N1; var o2 = ["A", "B", "C"].filter(function (x) { return x !== w; });
      return { key: "c" + r + w, fig: geo(T, { poly: ["ABC"], seg: [["OM", RED], ["ON", RED]], right: ["OMB", "ONC"], tick: [["AM", 1], ["MB", 1], ["AN", 2], ["NC", 2]], at: { O: [14, -12] } }), q: "Симетралите на AB и AC се пресичат в O. O" + w + " = " + cm(r) + ".", ask: "Намери O" + o2[0] + " и O" + o2[1] + ".", fields: [F("O" + o2[0], r), F("O" + o2[1], r)], check: false,
        why: "O е на симетралата на AB ⇒ OA = OB. O е на симетралата на AC ⇒ OA = OC. Значи OA = OB = OC = " + cm(r) + ".", hints: ["O е на симетралата на AB. Кои отсечки са равни?", "O е и на симетралата на AC."],
        steps: [S("Какво дава симетралата на AB?", "OA = OB", "O лежи на нея."), S("Какво дава симетралата на AC?", "OA = OC", "O лежи и на нея."), S("Какво следва?", "OA = OB = OC = " + cm(r), "")] };
    }
    var ab = ri(4, 12), x = ri(Math.ceil(ab / 2) + 1, 13) + h, Z = { A: [-ab / 2, 0], B: [ab / 2, 0], X: [0, Math.sqrt(x * x - ab * ab / 4)], M: [0, 0] }, p = ab + 2 * x, fg = geo(Z, { poly: ["ABX"], seg: [["XM", RED]], right: ["XMB"], tick: [["AM", 1], ["MB", 1]], at: { M: [0, 18] } });
    if (k === "per") return { key: "p" + ab + x, fig: fg, q: "X лежи на симетралата на AB. AM = " + cm(ab / 2) + ", AX = " + cm(x) + ".", ask: "Колко е периметърът на △ABX?", fields: [{ label: "P =", val: p, after: "cm" }], check: false, why: "BX = AX = " + cm(x) + ", AB = 2 · AM = " + cm(ab) + ". P = " + num(ab) + " + 2 · " + num(x) + " = " + cm(p) + ".", hints: ["Колко е BX?", "M е средата на AB."],
      steps: [S("Колко е BX?", "BX = AX = " + cm(x), "X е от симетралата."), S("Колко е AB?", "2 · " + num(ab / 2) + " = " + cm(ab), "Симетралата минава през средата M."), S("Колко е периметърът?", num(ab) + " + " + num(x) + " + " + num(x) + " = " + cm(p), "")] };
    return { key: "q" + ab + x, fig: fg, q: "X лежи на симетралата на AB. AB = " + ab + " cm, а периметърът на △ABX е " + cm(p) + ".", ask: "Намери AX и AM.", fields: [F("AX", x), F("AM", ab / 2)], check: false, why: "AX = BX ⇒ AX = (" + num(p) + " − " + ab + ") : 2 = " + cm(x) + ". AM = " + ab + " : 2 = " + cm(ab / 2) + ".", hints: ["Кои две страни са равни?", "AX + BX = P − AB."],
      steps: [S("Кои страни са равни?", "AX = BX", "X е от симетралата."), S("Колко е AX?", "(" + num(p) + " − " + ab + ") : 2 = " + cm(x), "AX + BX = P − AB."), S("Колко е AM?", ab + " : 2 = " + cm(ab / 2), "M е средата на AB.")] };
  }
  // 2. Периметри (задачата, зад. 8)
  function genPer(lv) {
    var ab = ri(5, 14), bc = ri(4, 11), ac = ri(bc + 1, Math.min(ab + bc - 1, 16)); if (lv === 2) ab += 0.5; if (ac + bc <= ab + 1 || ac * ac - bc * bc >= ab * ab * 0.95) return genPer(lv);
    var P = bySid(ab, bc, ac), x = ab / 2; P.M = [x, P.C[1] * x / P.C[0]]; P.N = [x, 0]; if (P.C[0] <= x) return genPer(lv);
    var p = ab + bc + ac, p2 = bc + ac, t = { fig: geo(P, { poly: ["ABC"], seg: [["MN", RED], ["BM", BLU]], right: ["MNB"], tick: [["AN", 1], ["NB", 1]], at: { M: [-12, -10], N: [0, 18] } }), check: false, hints: ["M е на симетралата на AB. Кои отсечки са равни?", "P(BCM) = BC + CM + MB = BC + CM + MA = BC + AC."] };
    var st = [S("Кои отсечки са равни?", "MB = MA", "M е от симетралата на AB."), S("Как да запишем P(BCM)?", "BC + CM + MB = BC + CM + MA = BC + AC", "CM + MA = AC."), S("С колко P(ABC) е по-голям?", "P(ABC) − P(BCM) = AB", "")];
    var k = pick(lv === 1 ? ["a", "b"] : ["b", "c", "d"]), Q0 = "Симетралата на AB пресича AC в M. ";
    if (k === "a") { t.key = "a" + ab + p; t.q = Q0 + "AB = " + cm(ab) + ", P(ABC) = " + cm(p) + "."; t.ask = "Колко е P(BCM)?"; t.fields = [{ label: "P(BCM) =", val: p2, after: "cm" }]; t.why = "MB = MA ⇒ P(BCM) = BC + AC = P(ABC) − AB = " + num(p) + " − " + num(ab) + " = " + cm(p2) + "."; t.steps = st.concat([S("Колко е P(BCM)?", num(p) + " − " + num(ab) + " = " + cm(p2), "")]); }
    if (k === "b") { t.key = "b" + ab + (lv === 1 ? "" : p); t.q = Q0 + (lv === 1 ? "Периметърът на △ABC е с " + cm(ab) + " по-голям от периметъра на △BCM." : "P(ABC) = " + cm(p) + ", P(BCM) = " + cm(p2) + "."); t.ask = "Колко е AB?"; t.fields = [F("AB", ab)]; t.why = "MB = MA ⇒ P(BCM) = BC + AC ⇒ P(ABC) − P(BCM) = AB = " + cm(ab) + "."; t.steps = st.concat([S("Колко е AB?", "AB = " + cm(ab), "")]); }
    if (k === "c") { t.key = "c" + ac + bc; t.q = Q0 + "AC = " + ac + " cm, BC = " + bc + " cm."; t.ask = "Колко е P(BCM)?"; t.fields = [{ label: "P(BCM) =", val: p2, after: "cm" }]; t.why = "MB = MA ⇒ P(BCM) = BC + CM + MA = BC + AC = " + bc + " + " + ac + " = " + p2 + " cm."; t.steps = st.slice(0, 2).concat([S("Колко е P(BCM)?", bc + " + " + ac + " = " + p2 + " cm", "")]); }
    if (k === "d") { t.key = "d" + ac + bc; t.q = Q0 + "P(BCM) = " + p2 + " cm, AC = " + ac + " cm."; t.ask = "Колко е BC?"; t.fields = [F("BC", bc)]; t.why = "MB = MA ⇒ P(BCM) = BC + AC ⇒ BC = " + p2 + " − " + ac + " = " + bc + " cm."; t.steps = st.slice(0, 2).concat([S("Колко е BC?", p2 + " − " + ac + " = " + bc + " cm", "")]); }
    return t;
  }
  // 3. Ъгли (зад. 6 и 7)
  function genAng(lv) {
    if (lv === 2 && Math.random() < 0.5) {
      var p = ri(12, 30), g = ri(50, 85), B = 90 - p, A = 180 - g - B; if (A < 28 || A > B - 8) return genAng(lv);
      var T = byAng(A, B); T.M = [0.5, 0]; T.N = [0.5, 0.5 * Math.tan(R(A))]; T.P = [0.5, 0.5 * Math.tan(R(B))];
      return { key: "p" + p + "_" + g, fig: geo(T, { poly: ["ABC"], seg: [["PM", RED], ["PC"], ["BN", BLU]], right: ["PMB"], tick: [["AM", 1], ["MB", 1]], ang: [["MPB", RED, p + "°"], ["ACB", ORG, g + "°", 18]], at: { M: [0, 18], N: [-14, -8] }, h: 280 }), q: "Симетралата на AB пресича AC в N, а правата BC — в P. ∢ACB = " + g + "°, ∢MPB = " + p + "°.", ask: "Намери ∢ABC и ∢ABN.", fields: [F("∢ABC", B, "°"), F("∢ABN", A, "°")], check: false,
        why: "В △MPB: ∢ABC = 90° − " + p + "° = " + B + "°. ∢BAC = 180° − " + g + "° − " + B + "° = " + A + "°. AN = BN ⇒ ∢ABN = ∢BAC = " + A + "°.", hints: ["△MPB е правоъгълен.", "Намери ∢BAC, после виж △ABN."],
        steps: [S("Колко е ∢ABC?", "90° − " + p + "° = " + B + "°", "△MPB е правоъгълен при M."), S("Колко е ∢BAC?", "180° − (" + g + "° + " + B + "°) = " + A + "°", "Сбор на ъглите в △ABC."), S("Какъв е △ABN?", "AN = BN ⇒ ∢ABN = ∢BAN = " + A + "°", "N е от симетралата на AB.")] };
    }
    var a = ri(60, 100), c = ri(40, 80), b = 180 - a - c; if (b < 22 || a - b < 12) return genAng(lv);
    var U = byAng(a, b); U.M = [0.5, 0]; U.N = [0.5, 0.5 * Math.tan(R(b))];
    var f = geo(U, { poly: ["ABC"], seg: [["MN", RED], ["AN", BLU]], right: ["NMB"], tick: [["AM", 1], ["MB", 1]], ang: [["ACB", ORG, c + "°"]], at: { M: [0, 18], N: [12, -12] }, h: 230 });
    return { key: "a" + a + "_" + c, fig: f, q: "Симетралата на AB пресича BC в N. ∢BAC = " + a + "°, ∢ACB = " + c + "°.", ask: lv === 1 ? "Намери ∢ABC и ∢CAN." : "Намери ∢CAN и ∢ANC.", fields: lv === 1 ? [F("∢ABC", b, "°"), F("∢CAN", a - b, "°")] : [F("∢CAN", a - b, "°"), F("∢ANC", 2 * b, "°")], check: false,
      why: "∢ABC = 180° − " + a + "° − " + c + "° = " + b + "°. AN = BN ⇒ ∢NAB = " + b + "°. ∢CAN = " + a + "° − " + b + "° = " + (a - b) + "°." + (lv === 2 ? " ∢ANC = " + b + "° + " + b + "° = " + 2 * b + "° (външен за △ABN)." : ""), hints: ["Първо намери ∢ABC.", "AN = BN — какъв е △ABN?"],
      steps: [S("Колко е ∢ABC?", "180° − (" + a + "° + " + c + "°) = " + b + "°", "Сбор на ъглите."), S("Колко е ∢NAB?", "∢NAB = ∢ABN = " + b + "°", "N е от симетралата ⇒ AN = BN."), S("Колко е ∢CAN?", a + "° − " + b + "° = " + (a - b) + "°", "∢CAN = ∢BAC − ∢NAB.")].concat(lv === 2 ? [S("Колко е ∢ANC?", b + "° + " + b + "° = " + 2 * b + "°", "Външен ъгъл за △ABN.")] : []) };
  }
  // 4. Симетралата разполовява ъгъла (зад. 4 и 5)
  function genHalf(lv) {
    var c = 2 * ri(15, 60), h = lv === 2 ? pick([0, 1]) : 0; c += h; var b = 90 - c / 2, P = byAng(b, b); P.M = [0.5, 0];
    if (lv === 2 && Math.random() < 0.6) {
      c = 2 * ri(18, 45); var d = 2 * ri(18, 60); b = 90 - c / 2; var e = 90 - d / 2; P = byAng(b, b); P.D = [0.5, -0.5 * Math.tan(R(e))];
      return { key: "d" + c + "_" + d, fig: geo(P, { poly: ["ADBC"], seg: [["AB"], ["CD", RED]], ang: [["ACB", ORG], ["ADB", BLU]], h: 270 }), q: "C и D лежат на симетралата на AB, от двете ѝ страни. ∢ACB = " + c + "°, ∢ADB = " + d + "°.", ask: "Намери ∢ACD и ∢CAD.", fields: [F("∢ACD", c / 2, "°"), F("∢CAD", b + e, "°")], check: false,
        why: "Симетралата разполовява ∢ACB: ∢ACD = " + c / 2 + "°. Също ∢ADC = " + d / 2 + "°. ∢CAD = 180° − " + c / 2 + "° − " + d / 2 + "° = " + (b + e) + "°.", hints: ["Какво прави CD с ∢ACB?", "После виж △ACD."],
        steps: [S("Колко е ∢ACD?", c + "° : 2 = " + c / 2 + "°", "AC = BC, симетралата разполовява ъгъла при C."), S("Колко е ∢ADC?", d + "° : 2 = " + d / 2 + "°", "По същата причина."), S("Колко е ∢CAD?", "180° − (" + c / 2 + "° + " + d / 2 + "°) = " + (b + e) + "°", "Сбор на ъглите в △ACD.")] };
    }
    return { key: "h" + c, fig: geo(P, { poly: ["ABC"], seg: [["CM", RED]], right: ["CMB"], tick: [["AM", 1], ["MB", 1]], ang: [["ACB", ORG]], at: { M: [0, 18] }, h: 220 }), q: "C лежи на симетралата на AB, M е средата на AB. ∢ACB = " + c + "°.", ask: "Намери ∢ACM и ∢BAC.", fields: lv === 1 ? [F("∢ACM", c / 2, "°"), F("∢BAC", b, "°")] : DM(c / 2, "∢ACM =").concat(DM(b, "∢BAC =")), check: false,
      why: "△AMC ≅ △BMC ⇒ ∢ACM = ∢BCM = " + dm(c / 2) + ". ∢BAC = 90° − " + dm(c / 2) + " = " + dm(b) + ".", hints: ["Сравни △AMC и △BMC.", "△AMC е правоъгълен."],
      steps: [S("Как са △AMC и △BMC?", "△AMC ≅ △BMC", "AM = MB, CM е обща, правите ъгли при M са равни."), S("Колко е ∢ACM?", c + "° : 2 = " + dm(c / 2), "∢ACM = ∢BCM."), S("Колко е ∢BAC?", "90° − " + dm(c / 2) + " = " + dm(b), "△AMC е правоъгълен.")] };
  }
  // 5. Хвани грешката
  function sFig(X) { return function () { var P = { A: [-1, 0], B: [1, 0], M: [0, 0] }; P[X] = [0, 1.4]; return geo(P, { seg: [["AB"], [X + "M", RED], ["A" + X], ["B" + X]], tick: [["AM", 1], ["MB", 1]].concat(X === "Y" ? [["AY", 2], ["BY", 2]] : []), right: X === "X" ? ["XMB"] : [], at: { M: [0, 18] }, h: 190 }); }; }
  var genProof = proof([
    { k: "x", prob: "X лежи на симетралата s на AB. Докажи, че AX = BX.", fig: sFig("X"), L: [["AM = BM и XM ⊥ AB", "Какво е симетрала?", "Перпендикулярна на AB през средата M."], ["∢AMX = ∢BMX = 90°", "Кои ъгли са равни?", "XM е перпендикулярна на AB."], ["XM = XM (обща)", "Коя страна е обща?", ""], ["⇒ △AMX ≅ △BMX (I признак)", "Какво следва?", "Две страни и ъгълът между тях."], ["⇒ AX = BX", "Кои страни са съответни?", "A ↔ B, X ↔ X."]],
      E: [[1, "∢MAX = ∢MBX = 90°", "Правите ъгли са при M, не при A и B."], [3, "⇒ △AMX ≅ △BMX (II признак)", "Имаме две страни и ъгъла между тях — това е I признак."], [4, "⇒ AX = MX", "На AX отговаря BX."]] },
    { k: "y", prob: "AY = BY. Докажи, че Y лежи на симетралата на AB.", fig: sFig("Y"), L: [["AY = BY", "Какво е дадено?", ""], ["⇒ ∢YAB = ∢YBA (при основата)", "Какво следва за ъглите?", "△ABY е равнобедрен с основа AB."], ["M е средата на AB: AM = BM", "Коя точка да вземем?", ""], ["⇒ △AMY ≅ △BMY (I признак)", "Какво следва?", "AY = BY, AM = BM и ъгълът между тях."], ["⇒ ∢AMY = ∢BMY = 90° (равни съседни)", "Колко са ъглите при M?", "Съседните имат сбор 180°, а са равни."], ["⇒ YM е симетралата на AB", "Какъв е изводът?", "Перпендикулярна е и минава през средата."]],
      E: [[1, "⇒ ∢YAB = ∢AYB (при основата)", "Ъглите при основата AB са при A и при B."], [4, "⇒ ∢AMY = ∢BMY = 90° (равни противоположни)", "∢AMY и ∢BMY са съседни — затова са по 90°."], [5, "⇒ YM е ъглополовящата на ∢YAB", "YM не минава през A. Тя е перпендикулярна на AB през средата ѝ."]] },
    { k: "o", prob: "Симетралите s на AB и m на AC се пресичат в O. Докажи, че O лежи на симетралата на BC.", fig: function () { var T = byAng(58, 64), C = T.C; T.O = [0.5, (C[0] * C[0] + C[1] * C[1] - C[0]) / (2 * C[1])]; return geo(T, { poly: ["ABC"], seg: [["OA", BLU], ["OB", BLU], ["OC", BLU]], at: { O: [18, 0] } }); },
      L: [["O лежи на s и на m", "Какво е дадено?", ""], ["O е на s ⇒ OA = OB", "Какво дава s?", "s е симетрала на AB."], ["O е на m ⇒ OA = OC", "Какво дава m?", "m е симетрала на AC."], ["⇒ OB = OC", "Какво следва?", "И двете са равни на OA."], ["⇒ O лежи на симетралата на BC", "Какъв е изводът?", "Точка на равни разстояния от B и C е на симетралата на BC."]],
      E: [[1, "O е на s ⇒ OA = OC", "s е симетрала на AB, значи дава OA = OB."], [3, "⇒ OB = BC", "OB = OA и OC = OA, значи OB = OC."], [4, "⇒ O е средата на BC", "OB = OC не значи, че O е на самата отсечка BC."]] }
  ]);
  var MG = { genPoint: genPoint, genPer: genPer, genAng: genAng, genHalf: genHalf, genProof: genProof, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 86", title: "Симетрала на отсечка", color: "#2F6FDB",
    introRule: "<b>Симетрала</b> на отсечка е правата, която е перпендикулярна на отсечката и минава през средата ѝ. Всяка точка от симетралата е <b>на равни разстояния от краищата</b> на отсечката. И обратно: точка на равни разстояния от краищата лежи на симетралата. В равнобедрен триъгълник височината и медианата към основата лежат на симетралата ѝ.",
    levels: [["основно", "равни отсечки, цели числа"], ["като в учебника", "периметри, ъгли с повече стъпки"]],
    cards: [{ title: "Точка от симетралата", n: 3, kind: "inputs", gen: "genPoint", rule: "Точка от симетралата на AB: равни разстояния до A и до B." },
      { title: "Периметри", n: 3, kind: "inputs", gen: "genPer", rule: "MB = MA, затова CM + MB = AC." },
      { title: "Ъгли", n: 3, kind: "inputs", gen: "genAng", rule: "Точката от симетралата прави равнобедрен триъгълник с A и B." },
      { title: "Половин ъгъл", n: 3, kind: "inputs", gen: "genHalf", rule: "Симетралата на AB разполовява ∢ACB, когато C е на нея." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genProof", rule: "Симетрала на коя отсечка? Кои разстояния са равни?" }],
    printLead: "Намери търсеното.", print: sheet([genPoint, genPer, genAng, genHalf], 8) };
