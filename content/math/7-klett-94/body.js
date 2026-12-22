  // Урок 94 „Медиана към хипотенузата в правоъгълен триъгълник“ (стр. 32–33)
  function rt(a) { var P = byAng(a, 90 - a); P.M = [0.5, 0]; return P; }   // ∢C = 90°, M — среда на AB
  function mFig(a, o) { var P = rt(a); o = o || {}; if (o.H) P.H = [P.C[0], 0]; return geo(P, { poly: ["ABC"], seg: [["CM", RED]].concat(o.H ? [["CH", BLU]] : []), right: (o.noR ? [] : ["ACB"]).concat(o.H ? ["CHB"] : []), tick: o.noT ? [] : [["AM", 1], ["MB", 1]], ang: o.ang || [], at: { M: [0, 18], H: [0, 18] }, h: 200 }); }
  var TH = "Медианата към хипотенузата е половината от нея.";
  // 1. Медиана и хипотенуза (теорема 1)
  function genMed(lv) {
    var x = ri(2, 15) + (lv === 2 ? pick([0.5, 0.2, 0.7]) : pick([0, 0, 0.5])), x2 = Math.round(20 * x) / 10, a = ri(28, 62), k = pick(lv === 1 ? ["c", "h"] : ["c", "s", "d"]);
    if (k === "c") return { key: "c" + x, fig: mFig(a), q: "∢ACB = 90°, CM е медиана, AB = " + cm(x2) + ".", ask: "Намери CM и AM.", fields: [F("CM", x), F("AM", x)], check: false, why: "CM = AB : 2 = " + num(x2) + " : 2 = " + cm(x) + ". AM също е половината от AB: " + cm(x) + ".", hints: ["AB е хипотенузата. CM е медиана към нея."],
      steps: [S("Коя страна е хипотенузата?", "AB", "Срещу правия ъгъл."), S("Колко е CM?", num(x2) + " : 2 = " + cm(x), TH), S("Колко е AM?", num(x2) + " : 2 = " + cm(x), "M е средата на AB.")] };
    if (k === "h") return { key: "h" + x, fig: mFig(a), q: "∢ACB = 90°, медианата CM = " + cm(x) + ".", ask: "Колко е хипотенузата AB?", fields: [F("AB", x2)], check: false, why: "CM = AB : 2 ⇒ AB = 2 · " + num(x) + " = " + cm(x2) + ".", hints: ["CM е половината от AB."], steps: [S("Как са CM и AB?", "CM = AB : 2", TH), S("Колко е AB?", "2 · " + num(x) + " = " + cm(x2), "")] };
    var s = k === "s", v = s ? Math.round(30 * x) / 10 : x;
    return { key: k + x, fig: mFig(a), q: "∢ACB = 90°, CM е медиана. " + (s ? "AB + CM = " + cm(v) : "AB е с " + cm(v) + " по-голяма от CM") + ".", ask: "Намери CM и AB.", fields: [F("CM", x), F("AB", x2)], check: false, why: "CM = x, AB = 2x ⇒ " + (s ? "3x = " + num(v) : "2x − x = " + num(v)) + " ⇒ x = " + num(x) + ". CM = " + cm(x) + ", AB = " + cm(x2) + ".", hints: ["Означи CM = x. Колко е AB?"],
      steps: [S("Как изразяваме отсечките?", "CM = x,  AB = 2x", TH), S("Какво уравнение получаваме?", (s ? "3x = " : "2x − x = ") + num(v) + " ⇒ x = " + num(x), "По условие."), S("Колко са отсечките?", "CM = " + cm(x) + ",  AB = " + cm(x2), "")] };
  }
  // 2. Периметрите на △AMC и △BMC (зад. 1, 3, 4) — [AC, BC, AB]
  var TR = [[6, 8, 10], [5, 12, 13], [8, 15, 17], [9, 12, 15], [12, 16, 20], [7, 24, 25], [15, 20, 25], [10, 24, 26], [3, 4, 5], [20, 21, 29]];
  function genPer(lv) {
    var t = pick(TR), sw = Math.random() < 0.5, b = sw ? t[1] : t[0], a = sw ? t[0] : t[1], c = t[2], al = Math.atan2(a, b) * 180 / Math.PI, p1 = c + b, p2 = c + a, f = mFig(al), s0 = S("Колко е CM?", "CM = AM = MB = " + c + " : 2 = " + num(c / 2) + " cm", TH);
    if (lv === 1) return { key: "p" + t + sw, fig: f, q: "∢ACB = 90°, M е средата на AB. AB = " + c + " cm, AC = " + b + " cm, BC = " + a + " cm.", ask: "Намери P(AMC) и P(BMC).", fields: [{ label: "P(AMC) =", val: p1, after: "cm" }, { label: "P(BMC) =", val: p2, after: "cm" }], check: false, why: "AM = CM = BM = " + num(c / 2) + " cm. P(AMC) = " + num(c / 2) + " + " + num(c / 2) + " + " + b + " = " + p1 + " cm. P(BMC) = " + num(c / 2) + " + " + num(c / 2) + " + " + a + " = " + p2 + " cm.", hints: ["Колко е CM?", "AM + CM = AB."],
      steps: [s0, S("Колко е P(AMC)?", num(c / 2) + " + " + num(c / 2) + " + " + b + " = " + p1 + " cm", "AM + CM + AC."), S("Колко е P(BMC)?", num(c / 2) + " + " + num(c / 2) + " + " + a + " = " + p2 + " cm", "BM + CM + BC.")] };
    if (Math.random() < 0.4) return { key: "g" + t + sw, fig: f, q: "∢ACB = 90°, M е средата на AB. Катетите са AC = " + b + " cm и BC = " + a + " cm.", ask: "Намери AB, P(AMC) и P(BMC).", fields: [F("AB", c), { label: "P(AMC) =", val: p1, after: "cm" }, { label: "P(BMC) =", val: p2, after: "cm" }], check: false, why: "AB² = " + b + "² + " + a + "² = " + c * c + " ⇒ AB = " + c + " cm. AM + CM = AB = " + c + " cm. P(AMC) = " + c + " + " + b + " = " + p1 + " cm, P(BMC) = " + c + " + " + a + " = " + p2 + " cm.", hints: ["Намери хипотенузата: AB² = AC² + BC².", "AM + CM = AB."],
      steps: [S("Колко е хипотенузата?", "AB² = " + b + "² + " + a + "² = " + c * c + " ⇒ AB = " + c + " cm", "Питагорова теорема."), s0, S("Колко е P(AMC)?", "AM + CM + AC = " + c + " + " + b + " = " + p1 + " cm", "AM + CM са две половини от AB."), S("Колко е P(BMC)?", "BM + CM + BC = " + c + " + " + a + " = " + p2 + " cm", "")] };
    var per = Math.random() < 0.5;
    return { key: "r" + t + sw + per, fig: f, q: "∢ACB = 90°, M е средата на AB, AB = " + c + " cm. P(AMC) = " + p1 + " cm, P(BMC) = " + p2 + " cm.", ask: per ? "Колко е периметърът на △ABC?" : "Намери катетите AC и BC.", fields: per ? [{ label: "P =", val: a + b + c, after: "cm" }] : [F("AC", b), F("BC", a)], check: false, why: "AM + CM = AB = " + c + " cm. AC = " + p1 + " − " + c + " = " + b + " cm, BC = " + p2 + " − " + c + " = " + a + " cm." + (per ? " P(ABC) = " + c + " + " + b + " + " + a + " = " + (a + b + c) + " cm." : ""), hints: ["Колко е AM + CM?", "AC = P(AMC) − (AM + CM)."],
      steps: [s0, S("Колко е AM + CM?", "AM + CM = " + c + " cm", "Две половини от AB."), S("Колко са катетите?", "AC = " + p1 + " − " + c + " = " + b + " cm,\nBC = " + p2 + " − " + c + " = " + a + " cm", "")].concat(per ? [S("Колко е P(ABC)?", c + " + " + b + " + " + a + " = " + (a + b + c) + " cm", "")] : []) };
  }
  // 3. Ъгли при медианата (задача 1)
  function genAng(lv) {
    var a = ri(22, 42);
    if (lv === 1) return { key: "a" + a, fig: mFig(a, { ang: [["BAC", ORG, a + "°"]] }), q: "∢ACB = 90°, CM е медиана, ∢BAC = " + a + "°.", ask: "Намери ∢ACM и ∢BMC.", fields: [F("∢ACM", a, "°"), F("∢BMC", 2 * a, "°")], check: false, why: "CM = AM ⇒ ∢ACM = ∢BAC = " + a + "°. ∢BMC е външен за △AMC: " + a + "° + " + a + "° = " + 2 * a + "°.", hints: ["CM = AM. Какъв е △AMC?", "∢BMC е външен ъгъл за △AMC."],
      steps: [S("Какъв е △AMC?", "равнобедрен: AM = CM", "CM = AB : 2 = AM."), S("Колко е ∢ACM?", "∢ACM = ∢BAC = " + a + "°", "Ъгли при основата AC."), S("Колко е ∢BMC?", a + "° + " + a + "° = " + 2 * a + "°", "Външен ъгъл за △AMC.")] };
    if (Math.random() < 0.5) return { key: "h" + a, fig: mFig(a, { H: 1, noT: 1, ang: [["BAC", ORG, a + "°"]] }), q: "∢ACB = 90°, CM е медиана, CH е височина, ∢BAC = " + a + "°.", ask: "Намери ∢ACM, ∢BCH и ∢MCH.", fields: [F("∢ACM", a, "°"), F("∢BCH", a, "°"), F("∢MCH", 90 - 2 * a, "°")], check: false, why: "AM = CM ⇒ ∢ACM = " + a + "°. ∢ABC = " + (90 - a) + "° ⇒ ∢BCH = 90° − " + (90 - a) + "° = " + a + "°. ∢MCH = 90° − " + a + "° − " + a + "° = " + (90 - 2 * a) + "°.", hints: ["△AMC е равнобедрен.", "△BCH е правоъгълен.", "Трите ъгъла при C дават 90°."],
      steps: [S("Колко е ∢ACM?", "∢ACM = ∢BAC = " + a + "°", "AM = CM."), S("Колко е ∢BCH?", "90° − " + (90 - a) + "° = " + a + "°", "∢ABC = 90° − " + a + "° = " + (90 - a) + "°, △BCH е правоъгълен."), S("Колко е ∢MCH?", "90° − " + a + "° − " + a + "° = " + (90 - 2 * a) + "°", "∢ACM + ∢MCH + ∢HCB = 90°.")] };
    return { key: "b" + a, fig: mFig(a, { ang: [["BMC", BLU, 2 * a + "°"]] }), q: "∢ACB = 90°, CM е медиана, ∢BMC = " + 2 * a + "°.", ask: "Намери острите ъгли на △ABC.", fields: [F("∢BAC", a, "°"), F("∢ABC", 90 - a, "°")], check: false, why: "MB = MC ⇒ ∢ABC = (180° − " + 2 * a + "°) : 2 = " + (90 - a) + "°. ∢BAC = 90° − " + (90 - a) + "° = " + a + "°.", hints: ["Какъв е △BMC?"],
      steps: [S("Какъв е △BMC?", "равнобедрен: MB = MC", TH), S("Колко е ∢ABC?", "(180° − " + 2 * a + "°) : 2 = " + (90 - a) + "°", "Ъгли при основата BC."), S("Колко е ∢BAC?", "90° − " + (90 - a) + "° = " + a + "°", "")] };
  }
  // 4. Прав ли е ъгълът? (теорема 2, зад. 5 и 6)
  function genRev(lv) {
    var b = ri(20, 70), x = ri(3, 12);
    if (lv === 2 && Math.random() < 0.45) {
      var y = ri(3, 14), l = pick(["AC", "BC"]), A = l === "AC" ? 60 : 30;
      return { key: "e" + y + l, fig: mFig(A), q: "∢ACB = 90°, медианата CM е равна на катета " + l + ". " + l + " = " + y + " cm.", ask: "Намери ∢A, ∢B и AB.", fields: [F("∢A", A, "°"), F("∢B", 90 - A, "°"), F("AB", 2 * y)], check: false, why: "CM = AB : 2 = " + (l === "AC" ? "AM" : "BM") + ", а CM = " + l + " ⇒ △" + (l === "AC" ? "AMC" : "BMC") + " е равностранен ⇒ ∢" + l[0] + " = 60°, другият е 30°. AB = 2 · " + y + " = " + 2 * y + " cm.", hints: ["CM = AM = BM = AB : 2.", "Какъв е △" + (l === "AC" ? "AMC" : "BMC") + "?"],
        steps: [S("Кои отсечки са равни?", "CM = AM = BM = " + l, "Медиана към хипотенузата и условието."), S("Какъв е △" + (l === "AC" ? "AMC" : "BMC") + "?", "равностранен ⇒ ∢" + l[0] + " = 60°", "Трите му страни са равни."), S("Колко е другият остър ъгъл?", "90° − 60° = 30°", ""), S("Колко е AB?", "2 · " + y + " = " + 2 * y + " cm", "AB = 2 · CM.")] };
    }
    if (Math.abs(b - 45) < 3) return genRev(lv); var nums = lv === 1 || Math.random() < 0.5;
    return { key: "r" + b + (nums ? x : "t"), fig: mFig(90 - b, { noR: 1, ang: [["ABC", BLU, b + "°"]] }), q: "M е средата на AB, " + (nums ? "AB = " + 2 * x + " cm, CM = " + x + " cm" : "AB = 2 · CM") + ", ∢ABC = " + b + "°.", ask: "Намери ∢ACB и ∢BAC.", fields: [F("∢ACB", 90, "°"), F("∢BAC", 90 - b, "°")], check: false, why: "Медианата CM е половината от AB ⇒ ъгълът срещу AB е прав: ∢ACB = 90°. ∢BAC = 90° − " + b + "° = " + (90 - b) + "°.", hints: ["Сравни CM с AB.", "Медиана = половината страна ⇒ срещу страната има прав ъгъл."],
      steps: [S("Как са CM и AB?", "CM = AB : 2", ""), S("Какво следва?", "∢ACB = 90°", "Ако медианата е половината от страната, ъгълът срещу страната е прав."), S("Колко е ∢BAC?", "90° − " + b + "° = " + (90 - b) + "°", "")] };
  }
  // 5. Ъгъл 15° (задача 2, зад. 7)
  function genF(lv) {
    var h = ri(1, 9) + (lv === 2 ? 0 : pick([0, 0, 0.5])), c = 4 * h, big = lv === 2 && Math.random() < 0.5, A = big ? 75 : 15, f = mFig(A, { H: 1, noT: 1, ang: [["BAC", ORG]] }), g = "∢ACB = 90°, ∢BAC = " + A + "°, CM е медиана, CH е височина. ";
    var pre = big ? [S("Колко е ∢ABC?", "90° − 75° = 15°", "Острите ъгли имат сбор 90°.")] : [], v = big ? "B" : "A", w = big ? "A" : "B", st = pre.concat([S("Колко е ∢" + w + "MC?", "15° + 15° = 30°", v + "M = CM ⇒ △" + v + "MC е равнобедрен, а ъгълът е външен за него."), S("Какво следва за CH?", "CH = CM : 2", "CH е срещу 30° в правоъгълния △MHC."), S("А спрямо AB?", "CM = AB : 2 ⇒ CH = AB : 4", TH)]);
    var why = "∢" + w + "MC = 30° ⇒ CH = CM : 2, а CM = AB : 2. Значи CH = AB : 4. ", hs = [(big ? "∢ABC = 15°. " : "") + "Колко е ∢" + w + "MC?", "CH е срещу 30° в △MHC."];
    if (lv === 1) return Math.random() < 0.6 ? { key: "a" + h, fig: f, q: g + "AB = " + cm(c) + ".", ask: "Намери CM и CH.", fields: [F("CM", 2 * h), F("CH", h)], check: false, why: why + "CM = " + cm(2 * h) + ", CH = " + cm(h) + ".", hints: hs, steps: st.concat([S("Колко са отсечките?", "CM = " + cm(2 * h) + ",  CH = " + cm(h), "")]) }
      : { key: "b" + h, fig: f, q: g + "CH = " + cm(h) + ".", ask: "Колко е AB?", fields: [F("AB", c)], check: false, why: why + "AB = 4 · " + num(h) + " = " + cm(c) + ".", hints: hs, steps: st.concat([S("Колко е AB?", "4 · " + num(h) + " = " + cm(c), "")]) };
    return { key: "s" + h + big, fig: f, q: g + "AB = " + c + " cm.", ask: "Намери CH и лицето на △ABC.", fields: [F("CH", h), F("S", c * h / 2, "cm²")], check: false, why: why + "CH = " + h + " cm. S = AB · CH : 2 = " + c + " · " + h + " : 2 = " + c * h / 2 + " cm².", hints: hs.concat(["S = AB · CH : 2."]), steps: st.concat([S("Колко е CH?", c + " : 4 = " + h + " cm", ""), S("Колко е лицето?", c + " · " + h + " : 2 = " + c * h / 2 + " cm²", "Страна по височината към нея, делено на 2.")]) };
  }
  var MG = { genMed: genMed, genPer: genPer, genAng: genAng, genRev: genRev, genF: genF, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 94", title: "Медиана към хипотенузата в правоъгълен триъгълник", color: "#2F6FDB",
    introRule: "В правоъгълен триъгълник <b>медианата към хипотенузата е половината от хипотенузата</b>: CM = AM = BM. Тя дели триъгълника на два <b>равнобедрени</b>. И обратно: ако медианата към една страна е половината от нея, ъгълът <b>срещу тази страна е 90°</b>.",
    levels: [["основно", "една стъпка, цели числа"], ["като в учебника", "уравнение, височина, лице"]],
    cards: [{ title: "Медиана и хипотенуза", n: 3, kind: "inputs", gen: "genMed", rule: "CM = AB : 2, когато ∢ACB = 90°." },
      { title: "Два периметъра", n: 3, kind: "inputs", gen: "genPer", rule: "AM + CM = AB. Остава само катетът." },
      { title: "Ъгли при медианата", n: 3, kind: "inputs", gen: "genAng", rule: "△AMC и △BMC са равнобедрени." },
      { title: "Прав ъгъл", n: 3, kind: "inputs", gen: "genRev", rule: "Медиана = половината страна ⇒ срещу страната има прав ъгъл." },
      { title: "Ъгъл 15°", n: 3, kind: "inputs", gen: "genF", rule: "При ъгъл 15° медианата прави с хипотенузата ъгъл 30°." }],
    printLead: "Намери търсеното.", print: sheet([genMed, genPer, genAng, genRev, genF], 10) };
