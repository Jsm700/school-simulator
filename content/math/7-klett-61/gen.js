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
  // Урок 61 „Лъч и ъгъл“ (стр. 109–111)
  function ang(lv) { return lv === 1 ? ri(10, 170) : ri(10, 170) + pick([0, 15, 20, 30, 45, 40]) / 60; }
  function genConv(lv) {
    if (Math.random() < 0.5) { var d = ri(1, 9), m = pick([15, 20, 30, 45]); return { key: "c" + d + m, q: d + "°" + m + "′", ask: "Колко минути са това?", fields: [{ label: "", val: d * 60 + m, after: "′" }], check: false, why: "1° = 60′ ⇒ " + d + " · 60 + " + m + " = " + (d * 60 + m) + "′.", hints: ["1° = 60′."] }; }
    var t = ri(70, 400); if (t % 60 === 0) t += 7;
    return { key: "k" + t, q: t + "′", ask: "Колко градуса и минути са това?", fields: DM(t / 60, "="), check: false, why: t + " : 60 = " + Math.floor(t / 60) + " и остатък " + (t % 60) + " ⇒ " + dm(t / 60) + ".", hints: ["Раздели на 60. Частното са градусите, остатъкът — минутите."] };
  }
  function genSum(lv) {
    var a = ang(2), b = ang(2); if (a + b >= 180 || a <= b) return genSum(lv);
    return { key: "s" + a + b, q: "α = " + dm(a) + ",   β = " + dm(b), ask: "Намери α + β и α − β.", fields: DM(a + b, "α + β =").concat(DM(a - b, "α − β =")), check: false,
      why: "α + β = " + dm(a + b) + " (60′ = 1°);  α − β = " + dm(a - b) + " (ако минутите не стигат, вземи 1° = 60′).",
      hints: ["Събирай отделно градусите и минутите. 60′ и повече → 1°.", "При изваждане: ако минутите не стигат, превърни 1° в 60′."],
      steps: [S("Как събираме?", "градуси с градуси, минути с минути", ""), S("Колко е сборът?", "α + β = " + dm(a + b), "Ако минутите станат 60 или повече, 60′ = 1°."), S("Как изваждаме?", "α − β = " + dm(a - b), "Ако минутите на α са по-малко, взимаме 1° = 60′ от градусите.")] };
  }
  function genInner(lv) {
    var p = ri(15, 80), q = ri(15, 80); if (lv === 2) { p += pick([0, 0.5]); q += pick([0, 0.25, 0.5]); } var tot = p + q, t = pick(["AOB", "AOC", "COB"]);
    var f = G.angFig([[0, "A"], [p, "C"], [tot, "B"]], [[0, p, "", G.C.a], [p, tot, "", G.C.b]]);
    var giv = t === "AOB" ? "∢AOC = " + dm(p) + ", ∢COB = " + dm(q) : t === "AOC" ? "∢AOB = " + dm(tot) + ", ∢COB = " + dm(q) : "∢AOB = " + dm(tot) + ", ∢AOC = " + dm(p);
    var v = t === "AOB" ? tot : t === "AOC" ? p : q;
    return { key: "i" + t + p + q, fig: f, q: "OC е вътрешен за ∢AOB;  " + giv, fields: DM(v, "∢" + t + " ="), check: false, why: "∢AOB = ∢AOC + ∢COB ⇒ ∢" + t + " = " + dm(v) + ".", hints: ["Вътрешният лъч дели ъгъла на две части: ∢AOB = ∢AOC + ∢COB."] };
  }
  function genBis(lv) {
    var a = lv === 1 ? 2 * ri(10, 85) : ri(21, 175) + pick([0, 0.5, 1 / 3, 2 / 3]);
    var f = G.angFig([[0, "A"], [a / 2, "L", G.C.r], [a, "B"]], [[0, a / 2, "", G.C.a], [a / 2, a, "", G.C.a]]);
    return { key: "b" + a, fig: f, q: "OL е ъглополовяща на ∢AOB = " + dm(a), fields: DM(a / 2, "∢AOL ="), check: false, why: "Ъглополовящата дели ъгъла на два равни: " + dm(a) + " : 2 = " + dm(a / 2) + ".", hints: ["Раздели на 2. Ако градусите са нечетни, 1° = 60′."] };
  }
  function genBis2(lv) {
    var x = ri(20, 80), y = ri(20, 80); if (lv === 2) { x += 0.5; } var t = x + y;
    var f = G.angFig([[0, "A"], [x / 2, "M", G.C.r], [x, "C"], [x + y / 2, "L", G.C.r], [t, "B"]], [[x / 2, x + y / 2, "?", G.C.r]], { w: 360 });
    return { key: "q" + x + y, fig: f, q: "OC е вътрешен за ∢AOB = " + dm(t) + ". OM и OL са ъглополовящи на ∢AOC и ∢COB.", ask: "Намери ∢MOL.", fields: DM(t / 2, "∢MOL ="), check: false,
      why: "∢MOL = ½∢AOC + ½∢COB = ½(∢AOC + ∢COB) = ½∢AOB = " + dm(t / 2) + ".", hints: ["∢MOC = ½∢AOC и ∢COL = ½∢COB.", "Събери: ½(∢AOC + ∢COB) = ½∢AOB."],
      steps: [S("От какви части се състои ∢MOL?", "∢MOL = ∢MOC + ∢COL", "OC е между OM и OL."), S("Колко е всяка част?", "∢MOC = ½∢AOC,  ∢COL = ½∢COB", "Ъглополовящите делят наполовина."),
        S("Как да съберем, без да знаем частите?", "∢MOL = ½(∢AOC + ∢COB) = ½∢AOB", "Изнасяме ½ пред скоби."), S("Колко е?", "½ · " + dm(t) + " = " + dm(t / 2), "")] };
  }
  var MG = { genConv: genConv, genSum: genSum, genInner: genInner, genBis: genBis, genBis2: genBis2, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 61", title: "Лъч и ъгъл", color: "#2F6FDB",
    introRule: "<b>1° = 60′</b>, 1′ = 60″. Ако OC е вътрешен за ∢AOB, то <b>∢AOB = ∢AOC + ∢COB</b>. Ъглополовящата дели ъгъла на два равни ъгъла.",
    levels: [["основно", "цели градуси"], ["като в учебника", "с минути"]],
    cards: [{ title: "Градуси и минути", n: 4, kind: "inputs", gen: "genConv", rule: "1° = 60′. Минутите : 60 — частното са градуси." },
      { title: "Сбор и разлика", n: 3, kind: "inputs", gen: "genSum", rule: "Градуси с градуси, минути с минути. 60′ → 1°." },
      { title: "Вътрешен лъч", n: 4, kind: "inputs", gen: "genInner", rule: "∢AOB = ∢AOC + ∢COB." },
      { title: "Ъглополовяща", n: 3, kind: "inputs", gen: "genBis", rule: "Раздели на 2. Нечетен брой градуси: 1° = 60′." },
      { title: "Две ъглополовящи", n: 3, kind: "inputs", gen: "genBis2", rule: "∢MOL = ½∢AOC + ½∢COB = ½∢AOB." }],
    printLead: "Пресметни.", print: function (lv) { var o = [], g = [genConv, genSum, genInner, genBis, genBis2]; for (var i = 0; i < 8; i++) { var t = g[i % 5](lv); o.push({ q: t.q + (t.ask ? " " + t.ask : ""), a: t.why }); } return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
