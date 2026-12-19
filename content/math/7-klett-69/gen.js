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
  // построения: следващата стъпка
  function nextStep(key, name, st, why) {
    return function (lv) {
      var k = ri(0, st.length - 1), done = st.slice(0, k);
      var q = "Построяваме: " + name + "." + (done.length ? " Вече сме направили: " + done.map(function (s, i) { return (i + 1) + ") " + s; }).join("; ") + "." : "");
      return Q(key + k, q + " Коя е стъпка " + (k + 1) + "?", st[k], st.filter(function (s, i) { return i !== k; }).concat(EXTRA), why);
    };
  }
  var EXTRA = ["мерим с транспортир", "отмерваме с линийката 5 cm", "чертаем окръжност с произволен център"];
  // Урок 69 „Построения с линийка и пергел“ (стр. 124–125)
  var SEG = ["чертаем окръжност k(O; AB) — център O и радиус AB", "пресечната точка на k с лъча Op⁻ е C — тогава OC = AB"];
  var ANG = ["окръжност k(B; r) с център върха B", "k пресича рамото BA⁻ в M", "k пресича рамото BC⁻ в N", "окръжност k₁(O; r) със същия радиус", "k₁ пресича Op⁻ в P", "окръжност k₂(P; MN) — радиус MN", "k₁ и k₂ се пресичат в Q", "лъчът OQ⁻ — ∢pOq = ∢ABC"];
  var SUM = ["построяваме ∢pOl = α", "от лъча Ol⁻ навън построяваме ∢lOq = β", "∢pOq = α + β"];
  var DIF = ["построяваме ∢pOl = α", "от лъча Ol⁻ навътре, към Op⁻, построяваме ∢lOq = β", "∢pOq = α − β"];
  function genTools(lv) {
    var F = [["С кои инструменти правим основните построения?", "линийка без мерни единици и пергел", ["линийка с деления и транспортир", "само транспортир", "триъгълник и транспортир"], "В геометрията построение е само с линийка без деления и пергел."],
      ["Какво можем да построим с линийката?", "права през две дадени точки", ["отсечка с дадена дължина в cm", "ъгъл от 30°", "окръжност"], "Линийката е без деления — само права (лъч, отсечка) през две точки."],
      ["Какво можем да построим с пергела?", "окръжност с даден център и радиус, равен на дадена отсечка", ["права през две точки", "ъгъл от 60°", "успоредна права"], "Пергелът пренася дължина — отсечка, равна на дадена."],
      ["Защо при построяване на ъгъл ни трябва MN?", "за да отмерим същия „отвор“ на новия ъгъл", ["за да измерим ъгъла в градуси", "за да начертаем ъглополовящата", "не ни трябва"], "Равните хорди MN и PQ в окръжности с равен радиус дават равни ъгли (ще го докажем с еднаквите триъгълници)."]];
    var f = pick(F); return Q("t" + f[0], f[0], f[1], f[2], f[3]);
  }
  var MG = { genTools: genTools, genSeg: nextStep("s", "отсечка OC, равна на отсечката AB, върху лъча Op⁻", SEG, "Пергелът пренася дължината AB."),
    genAng: nextStep("a", "∢pOq, равен на ∢ABC", ANG, "Пренасяме „отвора“ MN на ъгъла с пергела."),
    genSum: nextStep("u", "ъгъл, равен на α + β", SUM, "Първо α, после β до него, извън α."), genDif: nextStep("d", "ъгъл, равен на α − β (α > β)", DIF, "Първо α, после β от общото рамо навътре."), shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 69", title: "Построения с линийка и пергел", color: "#2F6FDB",
    introRule: "Построяваме само с <b>линийка без деления</b> (права през две точки) и <b>пергел</b> (окръжност с даден център и радиус). Основни задачи: отсечка = дадена; ъгъл = даден; сбор и разлика на два ъгъла.",
    levels: [["основно", ""], ["като в учебника", ""]],
    cards: [{ title: "Инструментите", n: 3, kind: "quiz", gen: "genTools", rule: "Линийка — права. Пергел — окръжност." },
      { title: "Отсечка = дадена", n: 2, kind: "quiz", gen: "genSeg", rule: "Окръжност с радиус AB около началото на лъча." },
      { title: "Ъгъл = даден", n: 4, kind: "quiz", gen: "genAng", rule: "Окръжност около върха → MN → същата окръжност около O → радиус MN." },
      { title: "Сбор и разлика", n: 4, kind: "quiz", gen: "genSum", rule: "Сбор: β навън от α. Разлика: β навътре." }],
    printLead: "Опиши стъпките.", print: function () { return [{ q: "Построй ъгъл, равен на даден ∢ABC.", a: ANG.join("; ") }, { q: "Построй отсечка OC = AB.", a: SEG.join("; ") }, { q: "Построй α + β.", a: SUM.join("; ") }, { q: "Построй α − β.", a: DIF.join("; ") }]; } };
  MG.genSum = (function (s, d) { return function (lv) { return Math.random() < 0.5 ? s(lv) : d(lv); }; })(MG.genSum, MG.genDif);
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
