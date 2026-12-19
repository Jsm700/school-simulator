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
  // Урок 60 „Въведение в геометрията. Точка, права и отсечка“ (стр. 106–108)
  var SYM = [["точката A лежи на правата a", "A ∈ a", ["A ∉ a", "a ∈ A", "A ∥ a"]], ["точката M не лежи на правата a", "M ∉ a", ["M ∈ a", "M ∥ a", "a ∉ M"]],
    ["правите a и b са успоредни", "a ∥ b", ["a ∩ b = P", "a ∈ b", "a ⊥ b"]], ["правите a и b се пресичат в точката P", "a ∩ b = P", ["a ∥ b", "P ∉ a", "a ∩ b = ∅"]],
    ["отсечките AB и CD са равни", "AB = CD", ["AB ∥ CD", "AB ∩ CD", "A = C"]], ["точката C е среда на отсечката AB", "AC = CB", ["AC = AB", "C ∉ AB", "AB = CB"]]];
  function genSym(lv) { var s = pick(SYM); return Q("s" + s[1], "Как записваме: „" + s[0] + "“?", s[1], s[2], "∈ — лежи на; ∉ — не лежи на; ∥ — успоредни; ∩ — пресичат се; = — равни."); }
  var DEF = [["Колко прави минават през две различни точки?", "точно една", ["две", "безброй много", "нито една"], "Основно свойство на правите: през две различни точки минава точно една права."],
    ["Две прави имат две общи точки. Какво следва?", "съвпадат", ["успоредни са", "пресичат се в две точки", "няма такива прави"], "През две точки минава само една права — значи правите съвпадат."],
    ["Как се наричат две прави без обща точка?", "успоредни", ["пресичащи се", "перпендикулярни", "равни"], "Правите a и b без обща точка са успоредни: a ∥ b."],
    ["Какво е разстоянието между точките A и B?", "дължината на отсечката AB", ["правата AB", "сборът AB + BA", "точката по средата"], "Разстоянието между A и B е дължината на отсечката AB."],
    ["Точката C е вътрешна за отсечката AB. Вярно ли е, че AB = AC + CB?", "да, винаги", ["само ако C е среда", "не", "само ако AC = CB"], "Основно свойство на сбора на отсечки: ако C е между A и B, AB = AC + CB."],
    ["Коя точка е среда на отсечката AB?", "тази, която я разделя на две равни части", ["всяка вътрешна точка", "краят B", "всяка точка от правата AB"], "Средата C на AB: AC = CB."]];
  function genDef(lv) { var d = pick(DEF); return Q("d" + d[0], d[0], d[1], d[2], d[3]); }
  function genSeg(lv) {
    var a = ri(2, lv === 1 ? 9 : 15), b = ri(2, lv === 1 ? 9 : 15); if (lv === 2) { a += pick([0, 0.5]); b += pick([0, 0.5]); }
    var c = a + b, t = pick(["AC", "AB", "BC"]), sc = 440 / c, f = G.lineFig([["A", 40], ["B", 40 + a * sc], ["C", 40 + c * sc]]);
    var giv = t === "AC" ? "AB = " + num(a) + " cm, BC = " + num(b) + " cm" : t === "AB" ? "AC = " + num(c) + " cm, BC = " + num(b) + " cm" : "AC = " + num(c) + " cm, AB = " + num(a) + " cm";
    var v = t === "AC" ? c : t === "AB" ? a : b;
    return { key: "g" + t + a + b, fig: f, q: "B е между A и C;  " + giv, fields: [{ label: t + " =", val: v, after: "cm" }], check: false,
      why: t === "AC" ? "AC = AB + BC = " + num(a) + " + " + num(b) + " = " + num(c) + " cm." : t + " = AC − " + (t === "AB" ? "BC" : "AB") + " = " + num(c) + " − " + num(t === "AB" ? b : a) + " = " + num(v) + " cm.",
      hints: ["Щом B е между A и C, то AC = AB + BC.", "Ако търсиш част, извади другата част от цялото."] };
  }
  function genMid(lv) {
    var ab = 2 * ri(3, 9) + (lv === 2 ? 1 : 0), bc = 2 * ri(1, 4), cs = lv === 1 ? 1 : pick([1, 2]);
    if (cs === 2 && bc >= ab) bc = ab - 3; if (bc <= 0) return genMid(lv);
    var ac = cs === 1 ? ab + bc : ab - bc, am = ab / 2, an = ac / 2, mn = Math.abs(an - am);
    return { key: "m" + ab + bc + cs, q: "A, B, C лежат на една права, AB = " + ab + " cm, BC = " + bc + " cm, " + (cs === 1 ? "B е между A и C" : "C е между A и B") + ". M и N са среди на AB и AC.", ask: "Намери AC, AM, AN и MN.",
      fields: [{ label: "AC =", val: ac, after: "cm" }, { label: "AM =", val: am, after: "cm" }, { label: "AN =", val: an, after: "cm" }, { label: "MN =", val: mn, after: "cm" }], check: false,
      why: "AC = " + (cs === 1 ? ab + " + " + bc : ab + " − " + bc) + " = " + ac + "; AM = " + num(am) + "; AN = " + num(an) + "; MN = " + (an > am ? "AN − AM" : "AM − AN") + " = " + num(mn) + " cm.",
      hints: ["Нарисувай точките в правилния ред.", "Средата дели отсечката наполовина.", "M и N са на един лъч от A — MN е разлика."],
      steps: [S("Как са подредени точките?", cs === 1 ? "A — B — C" : "A — C — B", ""), S("Колко е AC?", "AC = " + (cs === 1 ? "AB + BC" : "AB − BC") + " = " + ac + " cm", "Основно свойство на сбора на отсечки."),
        S("Колко са AM и AN?", "AM = " + ab + " : 2 = " + num(am) + ";  AN = " + ac + " : 2 = " + num(an), "M и N са среди."), S("Колко е MN?", "MN = " + num(Math.max(am, an)) + " − " + num(Math.min(am, an)) + " = " + num(mn) + " cm", "M и N лежат на един и същ лъч от A, затова MN е разлика.")] };
  }
  function genBetween(lv) {
    var a = ri(2, 9), b = ri(2, 9), names = shuffle([["AB", "BC", "AC", "B"], ["AC", "CB", "AB", "C"], ["BA", "AC", "BC", "A"]])[0];
    return Q("b" + a + b + names[3], "A, B, C лежат на една права: " + names[0] + " = " + a + " cm, " + names[1] + " = " + b + " cm, " + names[2] + " = " + (a + b) + " cm. Коя точка е между другите две?", "точката " + names[3],
      ["точката A", "точката B", "точката C"], names[2] + " = " + names[0] + " + " + names[1] + " — значи " + names[3] + " е вътрешна за " + names[2] + ".");
  }
  var MG = { genSym: genSym, genDef: genDef, genSeg: genSeg, genMid: genMid, genBetween: genBetween, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 60", title: "Точка, права и отсечка", color: "#2F6FDB",
    introRule: "През две различни точки минава <b>точно една права</b>. Ако C е вътрешна за AB, то <b>AB = AC + CB</b>. Средата дели отсечката на две равни части.",
    levels: [["основно", "означения, сбор на отсечки"], ["като в учебника", "и дробни дължини, среди в два случая"]],
    cards: [{ title: "Означения", n: 4, kind: "quiz", gen: "genSym", rule: "∈ лежи на · ∉ не лежи на · ∥ успоредни · ∩ пресичат се." },
      { title: "Основни свойства", n: 4, kind: "quiz", gen: "genDef", rule: "През две точки — точно една права. Без обща точка — успоредни." },
      { title: "Сбор на отсечки", n: 4, kind: "inputs", gen: "genSeg", rule: "B между A и C ⇒ AC = AB + BC." },
      { title: "Коя е по средата?", n: 3, kind: "quiz", gen: "genBetween", rule: "Най-дългата отсечка е сборът на другите две. Точката, която не е неин край, е вътрешна." },
      { title: "Среди на отсечки", n: 3, kind: "inputs", gen: "genMid", rule: "Нарисувай реда на точките. Средата: половината. После разлика." }],
    printLead: "Нарисувай и пресметни.", print: function (lv) { var o = []; for (var i = 0; i < 6; i++) { var t = i % 2 ? genMid(lv) : genSeg(lv); o.push({ q: t.q + (t.ask ? " " + t.ask : ""), a: t.why }); } return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
