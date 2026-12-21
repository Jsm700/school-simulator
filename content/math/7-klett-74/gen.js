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
  // Урок 74 „Външен ъгъл на триъгълник“ (стр. 133)
  var PA = [40, 180], PB = [320, 180], PC = [130, 40];
  // триъгълник с продължена страна при върха v; надписи lab = {A:…, B:…, C:…, ext:…}
  function extFig(v, lab) {
    lab = lab || {}; var e = "", C0 = G.C;
    if (v === "A") e = G.ln(PA[0], PA[1], 5, 180, C0.r, 3, true) + G.tx(28, 166, lab.ext || "α′", C0.r, 18);
    if (v === "B") e = G.ln(PB[0], PB[1], 356, 180, C0.r, 3, true) + G.tx(342, 166, lab.ext || "β′", C0.r, 18);
    if (v === "C") { var dx = (PC[0] - PA[0]) * 0.32, dy = (PC[1] - PA[1]) * 0.32; e = G.ln(PC[0], PC[1], PC[0] + dx, PC[1] + dy, C0.r, 3, true) + G.tx(PC[0] + 32, PC[1] - 4, lab.ext || "γ′", C0.r, 18); }
    if (lab.A) e += G.tx(PA[0] + 40, PA[1] - 10, lab.A, C0.b, 17);
    if (lab.B) e += G.tx(PB[0] - 42, PB[1] - 10, lab.B, C0.b, 17);
    if (lab.C) e += G.tx(PC[0] + 2, PC[1] + 36, lab.C, C0.b, 17);
    return triFig(PA, PB, PC, e);
  }
  function ang(lv) { return lv === 1 ? ri(25, 80) : ri(25, 80) + pick([0, 0.5, 0.25, 0.75]); }
  // 1. Външният ъгъл
  function genExt(lv) {
    var v = pick(["A", "B", "C"]), o = ["A", "B", "C"].filter(function (x) { return x !== v; }), a = ang(lv), b = ang(lv); if (a + b >= 170) return genExt(lv);
    var lab = {}; lab[o[0]] = dm(a); lab[o[1]] = dm(b); lab.ext = "?";
    return { key: "e" + v + a + b, fig: extFig(v, lab), q: "∢" + o[0] + " = " + dm(a) + ", ∢" + o[1] + " = " + dm(b) + ".", ask: "Колко е външният ъгъл при връх " + v + "?", fields: DM(a + b, "="), check: false,
      why: "Външният ъгъл е равен на сбора на двата вътрешни, които НЕ са му съседни: " + dm(a) + " + " + dm(b) + " = " + dm(a + b) + ".", hints: ["Кои два вътрешни ъгъла не са съседни на външния при " + v + "?", "Събери ги."],
      steps: [S("Кои вътрешни ъгли не са съседни на външния?", "∢" + o[0] + " и ∢" + o[1], "Съседният е ∢" + v + "."), S("Приложи теоремата.", dm(a) + " + " + dm(b) + " = " + dm(a + b), "Външен ъгъл = сбор на двата несъседни вътрешни.")] };
  }
  // 2. Външен ъгъл и един вътрешен
  function genFrom(lv) {
    var e = lv === 1 ? ri(95, 160) : ri(95, 160) + pick([0, 0.5]), b = ri(20, Math.floor(e) - 15);
    var lab = { B: dm(b), ext: dm(e) };
    return { key: "f" + e + b, fig: extFig("A", lab), q: "∢ABC = " + dm(b) + ", външният ъгъл при A е " + dm(e) + ".", ask: "Намери ∢BAC и ∢ACB.", fields: DM(180 - e, "∢BAC =").concat(DM(e - b, "∢ACB =")), check: false,
      why: "∢BAC = 180° − " + dm(e) + " = " + dm(180 - e) + " (съседни). ∢ACB = " + dm(e) + " − " + dm(b) + " = " + dm(e - b) + " (външният е сбор на ∢B и ∢C).", hints: ["Външният и съседният вътрешен са съседни ъгли — сбор 180°.", "Външният при A = ∢B + ∢C."],
      steps: [S("Колко е вътрешният ъгъл при A?", "180° − " + dm(e) + " = " + dm(180 - e), "Съседни ъгли."), S("Колко е ∢C?", dm(e) + " − " + dm(b) + " = " + dm(e - b), "Външният при A = ∢B + ∢C.")] };
  }
  // 3. С условие: външен при B, ∢C е с d по-голям от ∢A
  function genCond(lv) {
    var e = ri(100, 150), d = ri(5, 40); if ((e - d) % 2) d++; var a = (e - d) / 2, c = a + d; if (a < 10) return genCond(lv);
    return { key: "c" + e + d, fig: extFig("B", { ext: e + "°" }), q: "Външният ъгъл при B е " + e + "°, а ∢ACB е с " + d + "° по-голям от ∢CAB.", ask: "Намери ъглите на триъгълника.", fields: [{ label: "∢A =", val: a, after: "°" }, { label: "∢B =", val: 180 - e, after: "°" }, { label: "∢C =", val: c, after: "°" }], check: false,
      why: "∢A + ∢C = " + e + "°, ∢C = ∢A + " + d + "° ⇒ 2∢A + " + d + "° = " + e + "° ⇒ ∢A = " + a + "°, ∢C = " + c + "°. ∢B = 180° − " + e + "° = " + (180 - e) + "°.",
      hints: ["Външният при B = ∢A + ∢C.", "Означи ∢A = x, тогава ∢C = x + " + d + "°."],
      steps: [S("Какво уравнение дава теоремата?", "x + (x + " + d + "°) = " + e + "°", "∢A = x, ∢C = x + " + d + "°."), S("Реши.", "2x = " + (e - d) + "° ⇒ x = " + a + "°", ""), S("Останалите ъгли.", "∢C = " + c + "°,  ∢B = 180° − " + e + "° = " + (180 - e) + "°", "")] };
  }
  // 4. Трите външни ъгъла
  function genThree(lv) {
    if (lv === 2 && Math.random() < 0.5) { var r = pick([[5, 6, 7], [4, 5, 6], [3, 4, 5], [7, 8, 9], [5, 7, 8]]), s = r[0] + r[1] + r[2], p = 360 / s; if (!Number.isInteger(p)) return genThree(lv);
      var ex = r.map(function (k) { return k * p; });
      return { key: "r" + r, q: "Външните ъгли α′, β′, γ′ на △ABC се отнасят както " + r.join(" : ") + ".", ask: "Намери вътрешните ъгли α, β, γ.", fields: ex.map(function (x, i) { return { label: "αβγ"[i] + " =", val: 180 - x, after: "°" }; }), check: false,
        why: "α′ + β′ + γ′ = 360°: една част = 360° : " + s + " = " + p + "°. Външните: " + ex.join("°, ") + "°. Вътрешните: " + ex.map(function (x) { return 180 - x; }).join("°, ") + "°.", hints: ["Сборът на трите външни ъгъла е 360°.", "Вътрешен = 180° − съседния външен."],
        steps: [S("Колко е една част?", "360° : " + s + " = " + p + "°", "Сборът на външните ъгли е 360°."), S("Външните ъгли:", ex.join("°, ") + "°", ""), S("Вътрешните (съседни → 180°):", ex.map(function (x) { return 180 - x; }).join("°, ") + "°", "")] }; }
    var e1 = ri(100, 160), e2 = ri(100, 160), e3 = 360 - e1 - e2; if (e3 <= 0 || e3 >= 180) return genThree(lv);
    return { key: "t" + e1 + e2, q: "Два от външните ъгли на триъгълник са " + e1 + "° и " + e2 + "°.", ask: "Колко е третият външен ъгъл?", fields: [{ label: "=", val: e3, after: "°" }], check: false,
      why: "Сборът на трите външни ъгъла (по един при връх) е 360°: 360° − " + e1 + "° − " + e2 + "° = " + e3 + "°.", hints: ["α′ + β′ + γ′ = 2 · 180° = 360°."],
      steps: [S("Колко е сборът на външните ъгли?", "360°", "α′ + β′ + γ′ = (β + γ) + (α + γ) + (α + β) = 2 · 180°."), S("Третият:", "360° − " + e1 + "° − " + e2 + "° = " + e3 + "°", "")] };
  }
  // 5. Кое не е възможно?
  function genNot(lv) {
    var e = ri(100, 140), bad = e + ri(0, Math.min(30, 170 - e)), good = [], i = 0;
    while (good.length < 3 && i++ < 50) { var g = ri(15, e - 10); if (good.indexOf(g) < 0) good.push(g); }
    var ans = "∢CAB = " + bad + "°";
    return Q("n" + e + bad, "Външният ъгъл при C е " + e + "°.", ans, good.map(function (g) { return "∢CAB = " + g + "°"; }),
      "Външният ъгъл е по-голям от всеки несъседен вътрешен: ∢CAB < " + e + "°. Значи ∢CAB = " + bad + "° е невъзможно.",
      { fig: extFig("C", { ext: e + "°" }), ask: "Кое от следните НЕ е възможно?", wrong: "Това е възможно. Външният ъгъл е по-голям от всеки вътрешен ъгъл, който не му е съседен.",
        steps: [S("Какво казва следствието?", "Външният ъгъл > всеки несъседен вътрешен", "Защото е техен сбор."), S("Кое нарушава това?", ans + " ≥ " + e + "°", "")] });
  }

  var MG = { genExt: genExt, genFrom: genFrom, genCond: genCond, genThree: genThree, genNot: genNot, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 74", title: "Външен ъгъл на триъгълник", color: "#2F6FDB",
    introRule: "<b>Външен ъгъл</b> — съседен на вътрешен ъгъл на триъгълника. <b>Теорема:</b> външният ъгъл е равен на <b>сбора на двата вътрешни, които не са му съседни</b>: β′ = α + γ. <b>Следствие:</b> той е по-голям от всеки от тях. Сборът на трите външни ъгъла е <b>360°</b>.",
    levels: [["основно", "цели градуси"], ["като в учебника", "с минути, отношения на външни ъгли"]],
    cards: [{ title: "Външният ъгъл", n: 4, kind: "inputs", gen: "genExt", rule: "Външен = сбор на двата несъседни вътрешни." },
      { title: "Обратно", n: 3, kind: "inputs", gen: "genFrom", rule: "Външен + съседен вътрешен = 180°. Външен − единия несъседен = другия." },
      { title: "С условие", n: 3, kind: "inputs", gen: "genCond", rule: "Означи с x, използвай теоремата, реши." },
      { title: "Трите външни", n: 3, kind: "inputs", gen: "genThree", rule: "α′ + β′ + γ′ = 360°." },
      { title: "Възможно ли е?", n: 3, kind: "quiz", gen: "genNot", rule: "Външният ъгъл е по-голям от всеки несъседен вътрешен." }],
    printLead: "Намери ъглите.", print: function (lv) { var o = [], g = [genExt, genFrom, genCond, genThree]; for (var i = 0; i < 8; i++) { var t = g[i % 4](lv); o.push({ q: t.q + " " + t.ask, a: t.why }); } return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
