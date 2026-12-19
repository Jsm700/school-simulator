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
  // Урок 70 „Построяване на успоредни и перпендикулярни прави“ (стр. 126–127)
  var PAR = ["избираме точки B и C върху правата a", "построяваме ∢DAB = ∢CBA (кръстен на ∢CBA)", "правата b = AD е успоредна на a"];
  var PERP = ["окръжност k(B; r) с център точката B", "k пресича a в точките M и N", "окръжност k₁(M; r₁), r₁ > r", "окръжност k₂(N; r₁) със същия радиус", "k₁ и k₂ се пресичат в P и Q", "правата b = PQ е перпендикулярна на a"];
  function genWhy(lv) {
    var F = [["Защо построената права AD е успоредна на a?", "∢DAB и ∢CBA са равни кръстни ъгли", ["защото я начертахме с линийка", "защото AD ⊥ a", "защото A лежи на a"], "Признак за успоредност: равни кръстни ъгли ⇒ успоредни прави."],
      ["Защо за k₁ и k₂ взимаме радиус r₁ > r?", "за да се пресекат двете окръжности", ["за да е по-красиво", "за да мине правата през M", "не е задължително да се пресекат"], "Ако r₁ е твърде малък, окръжностите около M и N няма да имат общи точки."],
      ["Точката B лежи на правата a. Построението на перпендикуляр през B различно ли е?", "не, извършва се по същия начин", ["да, тогава не може", "трябват две точки извън a", "трябва транспортир"], "В учебника: и в двата случая — по същия начин."],
      ["Колко прави през точка A, нележаща на a, са успоредни на a?", "точно една", ["две", "безброй", "нито една"], "Аксиомата за успоредните прави — затова построението дава единствената такава права."],
      ["В трапец ABCD с основи AB и CD искаме височината CH. Какво построяваме?", "перпендикуляр от C към правата AB", ["успоредна на AB през C", "ъглополовящата на ∢C", "медиана от C"], "Височината е перпендикулярът от върха към срещуположната страна (основа)."]];
    var f = pick(F); return Q("w" + f[0], f[0], f[1], f[2], f[3]);
  }
  var MG = { genPar: nextStep("p", "права b през точка A (A ∉ a), успоредна на a", PAR, "Признакът за успоредност с кръстни ъгли."),
    genPerp: nextStep("q", "права b през точка B, перпендикулярна на a", PERP, "Двете точки P и Q са на равни разстояния от M и N, затова PQ ⊥ a."), genWhy: genWhy, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 70", title: "Построяване на успоредни и перпендикулярни прави", color: "#2F6FDB",
    introRule: "<b>Успоредна</b> през A: точки B и C на a, после ∢DAB = ∢CBA (кръстни) ⇒ AD ∥ a. <b>Перпендикулярна</b> през B: окръжност около B → M, N на a → две равни окръжности около M и N → P, Q ⇒ PQ ⊥ a.",
    levels: [["основно", ""], ["като в учебника", ""]],
    cards: [{ title: "Успоредна права", n: 3, kind: "quiz", gen: "genPar", rule: "Кръстните ъгли са равни ⇒ успоредни." },
      { title: "Перпендикулярна права", n: 4, kind: "quiz", gen: "genPerp", rule: "k(B; r) → M, N → k₁(M; r₁), k₂(N; r₁) → P, Q → PQ." },
      { title: "Защо работи?", n: 4, kind: "quiz", gen: "genWhy", rule: "Признак за успоредност; r₁ > r, за да се пресекат окръжностите." }],
    printLead: "Опиши стъпките.", print: function () { return [{ q: "Построй успоредна на a през A.", a: PAR.join("; ") }, { q: "Построй перпендикулярна на a през B.", a: PERP.join("; ") }]; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
