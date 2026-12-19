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
  // номерация на transFig: при a — 1 горе вдясно, 2 горе вляво, 3 долу вляво, 4 долу вдясно; при b — 5…8 по същия ред
  var PAIRS = { "кръстни": [[1, 7], [2, 8], [3, 5], [4, 6]], "съответни": [[1, 5], [2, 6], [3, 7], [4, 8]], "прилежащи": [[1, 8], [2, 7], [3, 6], [4, 5]], "противоположни": [[1, 3], [2, 4], [5, 7], [6, 8]], "съседни": [[1, 2], [2, 3], [3, 4], [1, 4], [5, 6], [6, 7], [7, 8], [5, 8]] };
  function angVal(i, t) { return (i % 2) ? t : 180 - t; }   // при a ∥ b: нечетните = t, четните = 180 − t
  function kindOf(i, j) { for (var k in PAIRS) for (var n = 0; n < PAIRS[k].length; n++) { var p = PAIRS[k][n]; if ((p[0] === i && p[1] === j) || (p[0] === j && p[1] === i)) return k; } return null; }
  // Урок 67 „Свойства на успоредните прави“ (стр. 121–122; упражнение 68)
  function genFind(lv) {
    var t = ri(30, 150); if (t === 90) t = 70; var g = ri(1, 8), want = shuffle([1, 2, 3, 4, 5, 6, 7, 8].filter(function (i) { return i !== g; })).slice(0, 3).sort();
    return { key: "f" + t + g + want, fig: G.transFig(Math.max(40, Math.min(140, t)), [[g, "∢" + g]].concat(want.map(function (i) { return [i, "?" + i]; })), true), q: "a ∥ b,   ∢" + g + " = " + angVal(g, t) + "°", ask: "Намери ∢" + want.join(", ∢") + ".",
      fields: want.map(function (i) { return { label: "∢" + i + " =", val: angVal(i, t), after: "°" }; }), check: false,
      why: want.map(function (i) { var k = kindOf(g, i); return "∢" + i + " = " + angVal(i, t) + "°" + (k ? " (" + k + " с ∢" + g + ")" : ""); }).join("; ") + ". При успоредни всички „нечетни“ са равни, а всеки „четен“ е 180° минус тях.",
      hints: ["Кръстните и съответните ъгли са равни.", "Съседните и прилежащите имат сбор 180°."] };
  }
  function genExpr(lv) {
    var r = pick([[1, 3], [1, 2], [1, 4], [2, 3], [1, 5], [4, 5]]), a = 180 * r[0] / (r[0] + r[1]); if (a !== Math.round(a)) return genExpr(lv);
    var b = 180 - a, k = pick(["прилежащи", "съседни"]);
    var cond = r[0] === 1 ? "β = " + r[1] + "α" : r[1] + "α = " + r[0] + "β";
    return { key: "e" + r + k, q: "a ∥ b, c ги пресича. α и β са " + k + " ъгли и " + cond + ".", ask: "Намери α и β.", fields: [{ label: "α =", val: a, after: "°" }, { label: "β =", val: b, after: "°" }], check: false,
      why: "α + β = 180° (" + k + (k === "прилежащи" ? ", a ∥ b" : "") + "); " + (r[0] === 1 ? "α + " + r[1] + "α = 180° ⇒ α = " + a + "°" : "α : β = " + r[0] + " : " + r[1] + " ⇒ " + (r[0] + r[1]) + " части = 180°, част = " + 180 / (r[0] + r[1]) + "°") + ", β = " + b + "°.",
      hints: ["Сборът им е 180°.", "Изрази β чрез α и замести."],
      steps: [S("Какво знаем за " + k + " ъгли" + (k === "прилежащи" ? " при успоредни прави" : "") + "?", "α + β = 180°", k === "прилежащи" ? "Следствие 2 от свойствата на успоредните прави." : "Теорема за съседните ъгли."), S("Изрази β чрез α.", r[0] === 1 ? "β = " + r[1] + "α" : "β = " + r[1] + "/" + r[0] + " α", ""), S("Реши.", "α = " + a + "°,  β = " + b + "°", "")] };
  }
  function genQuad(lv) {
    var a = ri(40, 140); if (a === 90) a = 75;
    if (lv === 1 || Math.random() < 0.5) return { key: "q" + a, q: "ABCD е успоредник (AB ∥ CD, AD ∥ BC), ∢A = " + a + "°.", ask: "Намери ∢B, ∢C и ∢D.", fields: [{ label: "∢B =", val: 180 - a, after: "°" }, { label: "∢C =", val: a, after: "°" }, { label: "∢D =", val: 180 - a, after: "°" }], check: false,
      why: "AD ∥ BC, AB ги пресича ⇒ ∢A и ∢B са прилежащи: ∢B = 180° − " + a + "° = " + (180 - a) + "°. Аналогично ∢C = 180° − ∢B = " + a + "°, ∢D = " + (180 - a) + "°.", hints: ["Два съседни ъгъла на успоредника са прилежащи при успоредни прави.", "Сборът им е 180°."] };
    var b = ri(40, 140); if (b === a) b += 10;
    return { key: "t" + a + b, q: "ABCD е трапец с основи AB и CD (AB ∥ CD), ∢A = " + a + "°, ∢B = " + b + "°.", ask: "Намери ∢D и ∢C.", fields: [{ label: "∢D =", val: 180 - a, after: "°" }, { label: "∢C =", val: 180 - b, after: "°" }], check: false,
      why: "AB ∥ CD: ∢A и ∢D са прилежащи (при пресичане с AD) ⇒ ∢D = " + (180 - a) + "°; ∢B и ∢C — при пресичане с BC ⇒ ∢C = " + (180 - b) + "°.", hints: ["AB ∥ CD, бедрата AD и BC ги пресичат.", "Ъглите при едно бедро имат сбор 180°."] };
  }
  function genProp(lv) {
    var F = [["a ∥ b, c ги пресича. Кръстните ъгли са…", "равни", ["със сбор 180°", "прави", "различни"], "Теорема: ако a ∥ b, кръстните ъгли са равни."],
      ["a ∥ b, c ги пресича. Прилежащите ъгли имат сбор…", "180°", ["90°", "360°", "0°"], "Следствие 2."], ["a ∥ b и c ⊥ a. Какво следва?", "c ⊥ b", ["c ∥ b", "c ∥ a", "нищо"], "Правата, перпендикулярна на едната от две успоредни, е перпендикулярна и на другата."],
      ["Каква е разликата между признака и свойството?", "признакът доказва, че правите са успоредни; свойството следва от това, че са", ["няма разлика", "признакът е аксиома", "свойството е определение"], "Признак: ъгли ⇒ успоредни. Свойство: успоредни ⇒ ъгли."]];
    var f = pick(F); return Q("p" + f[0], f[0], f[1], f[2], f[3]);
  }
  var MG = { genFind: genFind, genExpr: genExpr, genQuad: genQuad, genProp: genProp, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 67", title: "Свойства на успоредните прави", color: "#2F6FDB",
    introRule: "Ако <b>a ∥ b</b> и c ги пресича: <b>кръстните</b> ъгли са равни, <b>съответните</b> са равни, <b>прилежащите</b> имат сбор 180°. Права, перпендикулярна на едната, е перпендикулярна и на другата.",
    levels: [["основно", "ъгли при успоредни, успоредник"], ["като в учебника", "и трапец"]],
    cards: [{ title: "Свойствата", n: 3, kind: "quiz", gen: "genProp", rule: "Успоредни ⇒ кръстни = , съответни = , прилежащи — 180°." },
      { title: "Намери ъглите", n: 4, kind: "inputs", gen: "genFind", rule: "При успоредни има само две стойности: x и 180° − x." },
      { title: "С условие", n: 3, kind: "inputs", gen: "genExpr", rule: "Сбор 180° + условието → уравнение." },
      { title: "Успоредник и трапец", n: 3, kind: "inputs", gen: "genQuad", rule: "Ъглите при едната страна (бедро) между две успоредни — сбор 180°." }],
    printLead: "Пресметни ъглите.", print: function (lv) { var o = [], g = [genFind, genExpr, genQuad]; for (var i = 0; i < 6; i++) { var t = g[i % 3](lv); o.push({ q: t.q + " " + t.ask, a: t.why }); } return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
