(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var G = typeof module !== "undefined" && module.exports ? require("../common/glib.js") : root.GL;
  var M = L.M, ri = L.ri, pick = L.pick, num = L.num, shuffle = L.shuffle;
  function S(q, f, w) { return { q: q, f: f, w: w }; }
  function two(right, c) { var o = []; c.forEach(function (v) { if (v !== right && o.indexOf(v) < 0 && o.length < 3) o.push(v); }); return o; }
  function dm(v) { var m = Math.round(v * 60), d = Math.floor(m / 60); m -= d * 60; return d + "°" + (m ? m + "′" : ""); }   // градуси с минути
  function DM(v, lab) { var m = Math.round(v * 60), d = Math.floor(m / 60); return [{ label: lab || "", val: d, after: "°" }, { label: "", val: m - d * 60, after: "′" }]; }
  function Q(key, q, ans, wrong, why, extra) { var t = { key: key, q: q, opts: [ans].concat(two(ans, wrong)), ans: ans, why: why }; for (var k in extra || {}) t[k] = extra[k]; return t; }
  function triFig(A, B, Cc, extra) {   // A, B, C = [x, y]; extra = SVG
    var s = '<polygon points="' + [A, B, Cc].map(function (p) { return p.join(","); }).join(" ") + '" fill="#FFF3E8" stroke="#17233B" stroke-width="3"/>' + (extra || "");
    s += G.tx(A[0] - 14, A[1] + 20, "A") + G.tx(B[0] + 14, B[1] + 20, "B") + G.tx(Cc[0], Cc[1] - 12, "C");
    return G.svg(360, 210, s);
  }
  // Урок 71 „Триъгълник“ (стр. 128–129)
  function genSides(lv) {
    var t = pick(["равностранен", "равнобедрен", "разностранен"]), a = ri(3, 12), s = t === "равностранен" ? [a, a, a] : t === "равнобедрен" ? [a, a, ri(2, 2 * a - 1)] : null;
    if (t === "равнобедрен" && s[2] === a) s[2] = a + 1;
    if (!s) { var b = a + ri(1, 4), c = b + ri(1, a - 1 > 0 ? a - 1 : 1); s = [a, b, c]; if (c >= a + b || c === b) return genSides(lv); }
    s = shuffle(s); return Q("s" + s, "Триъгълник със страни " + s.join(" cm, ") + " cm е…", t, ["равностранен", "равнобедрен", "разностранен", "правоъгълен"], "Три равни страни — равностранен; две равни — равнобедрен; всички различни — разностранен.");
  }
  function genAngles(lv) {
    var t = pick(["остроъгълен", "правоъгълен", "тъпоъгълен"]), a, b, c;
    if (t === "правоъгълен") { a = 90; b = ri(10, 80); } else if (t === "тъпоъгълен") { a = ri(91, 150); b = ri(5, 180 - a - 5); } else { a = ri(50, 89); b = ri(181 - 90 - a + 1, 89); if (180 - a - b >= 90 || 180 - a - b <= 0) return genAngles(lv); }
    c = 180 - a - b; var v = shuffle([a, b, c]);
    return Q("a" + v, "Ъглите на триъгълник са " + v.join("°, ") + "°. Той е…", t, ["остроъгълен", "правоъгълен", "тъпоъгълен", "равностранен"], "Има ли прав ъгъл — правоъгълен; тъп — тъпоъгълен; всички остри — остроъгълен.");
  }
  function genPer(lv) {
    var c = pick(["eq", "iso", "isoP", "seq"]);
    if (c === "eq") { var a = ri(3, 20); return { key: "e" + a, q: "Периметърът на равностранен триъгълник е " + 3 * a + " cm.", ask: "Колко е страната му?", fields: [{ label: "a =", val: a, after: "cm" }], check: false, why: "P = 3a ⇒ a = " + 3 * a + " : 3 = " + a + " cm.", hints: ["Трите страни са равни: P = 3a."] }; }
    if (c === "iso") { var o = ri(3, 12), b = ri(Math.ceil(o / 2) + 1, 15); return { key: "i" + o + b, q: "Основата на равнобедрен триъгълник е " + o + " cm, а бедрото — " + b + " cm.", ask: "Колко е периметърът?", fields: [{ label: "P =", val: o + 2 * b, after: "cm" }], check: false, why: "P = основа + 2 · бедро = " + o + " + 2 · " + b + " = " + (o + 2 * b) + " cm.", hints: ["Двете бедра са равни."] }; }
    if (c === "isoP") { var k = pick([2, 3, 4, 6]), o2 = ri(2, 6), P = o2 + k * o2, bb = k * o2 / 2; if (!Number.isInteger(bb) || bb * 2 <= o2) return genPer(lv);
      return { key: "p" + k + o2, q: "Периметърът на равнобедрен триъгълник е " + P + " cm, а сборът от бедрата му е " + k + " пъти по-голям от основата.", ask: "Намери основата и бедрото.", fields: [{ label: "основа:", val: o2, after: "cm" }, { label: "бедро:", val: bb, after: "cm" }], check: false,
        why: "Нека основата е x. Бедрата заедно са " + k + "x ⇒ x + " + k + "x = " + P + " ⇒ x = " + o2 + " cm; бедро = " + k * o2 + " : 2 = " + bb + " cm.", hints: ["Нека основата е x. Колко са двете бедра заедно?", "x + " + k + "x = " + P + "."],
        steps: [S("Какво означаваме с x?", "x cm — основата", ""), S("Колко са двете бедра заедно?", k + "x", "По условие."), S("Какво уравнение получаваме?", "x + " + k + "x = " + P, "Периметър = основа + бедра."), S("Реши.", "x = " + o2 + ";  бедро = " + k * o2 + " : 2 = " + bb, "Двете бедра са равни.")] }; }
    var n = ri(3, 12); return { key: "q" + n, q: "Периметърът на триъгълник е " + (3 * n + 3) + " cm, а страните му са три последователни естествени числа.", ask: "Намери най-малката и най-голямата страна.", fields: [{ label: "най-малка:", val: n, after: "cm" }, { label: "най-голяма:", val: n + 2, after: "cm" }], check: false,
      why: "x + (x + 1) + (x + 2) = " + (3 * n + 3) + " ⇒ 3x = " + 3 * n + " ⇒ x = " + n + ". Страните: " + n + ", " + (n + 1) + ", " + (n + 2) + " cm.", hints: ["Последователни числа: x, x + 1, x + 2."],
      steps: [S("Как изразяваме страните?", "x, x + 1, x + 2", "Последователните естествени числа се различават с 1."), S("Уравнението?", "3x + 3 = " + (3 * n + 3), ""), S("Реши.", "x = " + n, "")] };
  }
  function genMed(lv) {
    var bm = ri(4, 15), bc = ri(bm + 1, bm + 12), cm = ri(Math.max(3, bc - bm + 1), bc + bm - 1), pabc = 2 * bm + 2 * bc, cmv = cm;
    return { key: "m" + pabc + "_" + cm, q: "В равнобедрения △ABC (AC = BC) CM е медиана. Периметърът на △ABC е " + pabc + " cm, а на △BMC — " + (pabc / 2 + cm) + " cm.", ask: "Колко е CM?",
      fields: [{ label: "CM =", val: cmv, after: "cm" }], check: false,
      why: "AM = MB ⇒ P(ABC) = 2BM + 2BC = " + pabc + " ⇒ BM + BC = " + pabc / 2 + ". P(BMC) = BM + BC + CM ⇒ CM = " + (pabc / 2 + cm) + " − " + pabc / 2 + " = " + cmv + " cm.",
      hints: ["Медианата дели AB наполовина: AB = 2BM.", "P(ABC) = 2BM + 2BC — значи BM + BC е половината."],
      steps: [S("Какво прави медианата CM?", "AM = MB", "Медианата свързва върха със средата на срещуположната страна."), S("Как да запишем P(ABC)?", "AB + AC + BC = 2BM + 2BC = " + pabc, "AC = BC и AB = 2BM."), S("Колко е BM + BC?", pabc + " : 2 = " + pabc / 2, ""), S("Колко е CM?", "CM = P(BMC) − (BM + BC) = " + (pabc / 2 + cm) + " − " + pabc / 2 + " = " + cmv, "")] };
  }
  function genDefs(lv) {
    var F = [["Отсечката от връх до средата на срещуположната страна е…", "медиана", ["височина", "ъглополовяща", "бедро"], "Медианата свързва връх със средата на срещуположната страна."],
      ["Отсечката от връх, перпендикулярна на правата на срещуположната страна, е…", "височина", ["медиана", "ъглополовяща", "основа"], "Височината е перпендикулярът от върха към правата на срещуположната страна."],
      ["Отсечката от връх, която лежи на ъглополовящата на ъгъла при този връх, е…", "ъглополовяща", ["медиана", "височина", "хипотенуза"], "Ъглополовящата на триъгълника."],
      ["Страната срещу правия ъгъл в правоъгълен триъгълник е…", "хипотенуза", ["катет", "основа", "бедро"], "Страните при правия ъгъл са катети, а срещу него — хипотенуза."],
      ["Медианата CM разделя △ABC на два триъгълника с…", "равни лица", ["равни периметри", "равни ъгли", "прав ъгъл"], "S(AMC) = ½·AM·CH = ½·MB·CH = S(BMC)."],
      ["Къде е петата на височината от тъпия ъгъл в тъпоъгълен триъгълник?", "върху срещуположната страна", ["извън триъгълника", "във върха", "на средата"], "Височините от острите ъгли на тъпоъгълен триъгълник падат извън него, а от тъпия — върху страната."]];
    var f = pick(F); return Q("d" + f[0], f[0], f[1], f[2], f[3]);
  }
  var MG = { genSides: genSides, genAngles: genAngles, genPer: genPer, genMed: genMed, genDefs: genDefs, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 71", title: "Триъгълник", color: "#2F6FDB",
    introRule: "По страни: <b>равностранен</b>, <b>равнобедрен</b>, <b>разностранен</b>. По ъгли: <b>остро-</b>, <b>право-</b>, <b>тъпоъгълен</b>. P = a + b + c. Медиана → средата на страната; височина → перпендикуляр; ъглополовяща → дели ъгъла.",
    levels: [["основно", "видове, периметър"], ["като в учебника", "и медиана, последователни страни"]],
    cards: [{ title: "Видове по страни", n: 3, kind: "quiz", gen: "genSides", rule: "Колко равни страни има?" },
      { title: "Видове по ъгли", n: 3, kind: "quiz", gen: "genAngles", rule: "Има ли прав или тъп ъгъл?" },
      { title: "Периметър", n: 4, kind: "inputs", gen: "genPer", rule: "P = a + b + c. Равнобедрен: основа + 2 · бедро." },
      { title: "Медиана, височина, ъглополовяща", n: 4, kind: "quiz", gen: "genDefs", rule: "Медиана — средата. Височина — перпендикуляр. Ъглополовяща — дели ъгъла." },
      { title: "Задача с медиана", n: 2, kind: "inputs", gen: "genMed", rule: "Медианата дели страната наполовина." }],
    printLead: "Реши.", print: function (lv) { var o = []; for (var i = 0; i < 6; i++) { var t = i % 2 ? genMed(lv) : genPer(lv); o.push({ q: t.q + " " + t.ask, a: t.why }); } return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
