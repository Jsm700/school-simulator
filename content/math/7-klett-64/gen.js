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
  // Урок 64 „Ъгли, получени при пресичането на две прави с трета. Признак за успоредност“ (стр. 116–117)
  var ALL8 = [[1, "1"], [2, "2"], [3, "3"], [4, "4"], [5, "5"], [6, "6"], [7, "7"], [8, "8"]];
  function genName(lv) {
    var k = pick(lv === 1 ? ["кръстни", "съответни", "прилежащи"] : ["кръстни", "съответни", "прилежащи", "противоположни", "съседни"]), p = pick(PAIRS[k]);
    return Q("n" + p, "Как се наричат ∢" + p[0] + " и ∢" + p[1] + "?", k, ["кръстни", "съответни", "прилежащи", "противоположни", "съседни"],
      "Кръстни — от двете страни на c, единият при a, другият при b, „на кръст“. Съответни — от една страна на c, на едно и също място при a и при b. Прилежащи — от една страна на c, единият при a, другият при b, със сбор 180° при успоредни.", { fig: G.transFig(62, ALL8, true) });
  }
  function genIsPar(lv) {
    var k = pick(["кръстни", "съответни", "прилежащи"]), p = pick(PAIRS[k]), v = ri(35, 145), ok = Math.random() < 0.5, w;
    if (k === "прилежащи") w = ok ? 180 - v : 180 - v + pick([-10, 10, 20]); else w = ok ? v : v + pick([-10, 10, 20, -20]);
    if (w <= 0 || w >= 180 || v === 90) return genIsPar(lv);
    var ans = ok ? "да, a ∥ b" : "не, a и b не са успоредни";
    return Q("p" + p + v + w, "∢" + p[0] + " = " + v + "°, ∢" + p[1] + " = " + w + "°. Успоредни ли са a и b?", ans, ["да, a ∥ b", "не, a и b не са успоредни", "не може да се определи"],
      "∢" + p[0] + " и ∢" + p[1] + " са " + k + ". " + (k === "прилежащи" ? "Сборът им е " + (v + w) + "°" + (ok ? " = 180°" : " ≠ 180°") : (ok ? "Равни са" : "Не са равни")) + (ok ? " ⇒ a ∥ b." : " ⇒ a и b не са успоредни."),
      { fig: G.transFig(62, [[p[0], String(p[0])], [p[1], String(p[1])]], false) });
  }
  function genAlpha(lv) {
    for (;;) {
      var k = pick(["кръстни", "съответни", "прилежащи"]), pr = pick(PAIRS[k]), al = ri(10, 60), p1 = ri(1, 4), p2 = ri(1, 5), q1, q2;
      if (k === "прилежащи") { q1 = ri(-20, 40); var rest = 180 - (p1 * al + q1); q2 = rest - p2 * al; } else { q1 = ri(-20, 40); q2 = p1 * al + q1 - p2 * al; }
      if (p1 === p2 && k !== "прилежащи") continue;
      var A1 = p1 * al + q1, A2 = p2 * al + q2; if (A1 <= 5 || A2 <= 5 || A1 >= 175 || A2 >= 175 || Math.abs(q2) > 120) continue;
      function ex(p, q) { return (p === 1 ? "" : p) + "α" + (q > 0 ? " + " + q + "°" : q < 0 ? " − " + (-q) + "°" : ""); }
      var e1 = ex(p1, q1), e2 = ex(p2, q2), eq = k === "прилежащи" ? e1 + " + " + e2 + " = 180°" : e1 + " = " + e2;
      return { key: "al" + pr + al + p1 + q1, fig: G.transFig(62, [[pr[0], String(pr[0])], [pr[1], String(pr[1])]], false), q: "∢" + pr[0] + " = " + e1 + ",   ∢" + pr[1] + " = " + e2, ask: "При какво α правите a и b са успоредни?",
        fields: [{ label: "α =", val: al, after: "°" }], check: false, why: "∢" + pr[0] + " и ∢" + pr[1] + " са " + k + " ⇒ " + eq + " ⇒ α = " + al + "°.",
        hints: ["Какви са ∢" + pr[0] + " и ∢" + pr[1] + " — кръстни, съответни или прилежащи?", k === "прилежащи" ? "За прилежащи: сборът им трябва да е 180°." : "За " + k + ": трябва да са равни."],
        steps: [S("Какви са тези ъгли?", k, "По мястото им спрямо a, b и c."), S("Кога a ∥ b?", k === "прилежащи" ? "∢" + pr[0] + " + ∢" + pr[1] + " = 180°" : "∢" + pr[0] + " = ∢" + pr[1], "Признак за успоредност и теоремите 1 и 2."), S("Какво уравнение получаваме?", eq, ""), S("Реши го.", "α = " + al + "°", "Провери: ∢" + pr[0] + " = " + A1 + "°, ∢" + pr[1] + " = " + A2 + "°.")] };
    }
  }
  function genTheory(lv) {
    var F = [["Кога две прави, пресечени с трета, са успоредни?", "когато една двойка кръстни ъгли са равни", ["когато два съседни ъгъла са равни", "когато противоположните ъгли са равни", "винаги"], "Признак за успоредност на две прави."],
      ["Две прави са перпендикулярни на една и съща трета. Те са…", "успоредни", ["перпендикулярни", "пресичащи се", "съвпадащи"], "Следствие: ъглите са по 90°, кръстните са равни ⇒ успоредни."],
      ["Прилежащите ъгли имат сбор 180°. Какво следва?", "правите са успоредни", ["правите са перпендикулярни", "ъглите са прави", "нищо"], "Теорема 1."],
      ["Два съответни ъгъла са равни. Какво следва?", "правите са успоредни", ["правите се пресичат", "ъглите са прави", "нищо"], "Теорема 2."]];
    var f = pick(F); return Q("t" + f[0], f[0], f[1], f[2], f[3]);
  }
  var MG = { genName: genName, genIsPar: genIsPar, genAlpha: genAlpha, genTheory: genTheory, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 64", title: "Ъгли при пресичане на две прави с трета. Признак за успоредност", color: "#2F6FDB",
    introRule: "Правите a и b, пресечени с c, образуват 8 ъгъла: <b>кръстни</b>, <b>съответни</b> и <b>прилежащи</b>. a ∥ b, ако кръстните са равни, или съответните са равни, или прилежащите имат сбор 180°.",
    levels: [["основно", "кръстни, съответни, прилежащи"], ["като в учебника", "и съседни, противоположни"]],
    cards: [{ title: "Как се наричат?", n: 5, kind: "quiz", gen: "genName", rule: "При a: 1–4, при b: 5–8, по реда горе вдясно, горе вляво, долу вляво, долу вдясно." },
      { title: "Успоредни ли са?", n: 4, kind: "quiz", gen: "genIsPar", rule: "Кръстни или съответни — равни. Прилежащи — сбор 180°." },
      { title: "Намери α", n: 3, kind: "inputs", gen: "genAlpha", rule: "Определи вида на двойката → уравнение → α." },
      { title: "Признакът", n: 3, kind: "quiz", gen: "genTheory", rule: "Признак, теорема 1 (прилежащи), теорема 2 (съответни), следствие (две перпендикулярни на трета)." }],
    printLead: "Определи и пресметни.", print: function (lv) { var o = []; for (var i = 0; i < 6; i++) { var t = genAlpha(lv); o.push({ q: t.q + " " + t.ask, a: t.why }); } return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
