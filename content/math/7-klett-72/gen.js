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
  // Урок 72 „Сбор на ъглите в триъгълник“ (стр. 130–131)
  function genThird(lv) {
    var a = ri(20, 110) + (lv === 2 ? pick([0, 0.25, 0.5]) : 0), b = ri(15, 150 - a) + (lv === 2 ? pick([0, 0.5, 0.75]) : 0), c = 180 - a - b; if (c <= 0) return genThird(lv);
    return { key: "t" + a + b, q: "В △ABC ∢A = " + dm(a) + ", ∢B = " + dm(b) + ".", ask: "Намери ∢C.", fields: DM(c, "∢C ="), check: false, why: "∢C = 180° − (" + dm(a) + " + " + dm(b) + ") = " + dm(c) + ".", hints: ["Сборът на ъглите в триъгълник е 180°.", "180° = 179°60′."] };
  }
  function genExists(lv) {
    var a = ri(20, 100), b = ri(20, 100), ok = Math.random() < 0.5, c = ok ? 180 - a - b : 180 - a - b + pick([-6, 4, 10]);
    if (c <= 0) return genExists(lv); var v = shuffle([a, b, c]);
    return Q("e" + v, "Има ли триъгълник с ъгли " + v.join("°, ") + "°?", ok ? "да" : "не", ["да", "не", "само ако е равнобедрен"], "Сборът е " + (a + b + c) + "°" + (ok ? " = 180° — има." : " ≠ 180° — няма."));
  }
  function genRatio(lv) {
    var r = pick([[2, 3, 4], [1, 2, 3], [2, 3, 5], [1, 1, 2], [3, 4, 5], [1, 2, 6], [2, 7, 9], [3, 7, 8], [4, 5, 9]]), p = 180 / (r[0] + r[1] + r[2]); if (!Number.isInteger(p)) return genRatio(lv);
    return { key: "r" + r, q: "Ъглите на △ABC се отнасят както " + r.join(" : ") + ".", ask: "Намери ъглите.", fields: r.map(function (k, i) { return { label: "∢" + "ABC"[i] + " =", val: k * p, after: "°" }; }), check: false,
      why: "Нека една част е α: " + r[0] + "α + " + r[1] + "α + " + r[2] + "α = 180° ⇒ " + (r[0] + r[1] + r[2]) + "α = 180° ⇒ α = " + p + "°. Ъглите: " + r.map(function (k) { return k * p + "°"; }).join(", ") + ".",
      hints: ["Означи една част с α: ъглите са " + r[0] + "α, " + r[1] + "α, " + r[2] + "α.", "Сборът им е 180°."],
      steps: [S("Как изразяваме ъглите?", r[0] + "α, " + r[1] + "α, " + r[2] + "α", "„Отнасят се както“ значи — толкова равни части."), S("Какво уравнение получаваме?", (r[0] + r[1] + r[2]) + "α = 180°", "Сбор на ъглите в триъгълник."), S("Колко е една част?", "α = " + p + "°", ""), S("Колко са ъглите?", r.map(function (k) { return k * p + "°"; }).join(", "), "")] };
  }
  function genRight(lv) {
    var a = ri(10, 80) + (lv === 2 ? pick([0, 0.4, 0.6]) : 0);
    if (lv === 2 && Math.random() < 0.5) return { key: "h" + a, fig: triFig([40, 180], [320, 180], [110, 40], G.ln(110, 40, 110, 180, "#D0461F", 2, true) + G.tx(96, 196, "H", "#D0461F")), q: "В △ABC ∢ACB = 90°, ∢CAB = " + dm(a) + ", CH е височина.", ask: "Намери ∢ABC, ∢BCH и ∢ACH.",
      fields: DM(90 - a, "∢ABC =").concat(DM(a, "∢BCH =")).concat(DM(90 - a, "∢ACH =")), check: false, why: "∢ABC = 90° − " + dm(a) + "; в △BCH: ∢BCH = 90° − ∢ABC = " + dm(a) + "; в △ACH: ∢ACH = 90° − " + dm(a) + " = " + dm(90 - a) + ".",
      hints: ["В правоъгълен триъгълник острите ъгли имат сбор 90°.", "△BCH и △ACH също са правоъгълни (при H)."] };
    return { key: "r" + a, q: "Единият остър ъгъл на правоъгълен триъгълник е " + dm(a) + ".", ask: "Колко е другият?", fields: DM(90 - a, "="), check: false, why: "Сборът на острите ъгли в правоъгълен триъгълник е 90°: 90° − " + dm(a) + " = " + dm(90 - a) + ".", hints: ["Следствие 1: острите ъгли — общо 90°."] };
  }
  function genCond(lv) {
    var b = ri(20, 50), a = b + 30, c = 180 - a - b; if (c <= 0 || c === b) return genCond(lv);
    var k = pick(["a30", "c3"]);
    if (k === "c3") { var x = ri(15, 40); if (5 * x >= 180) return genCond(lv); var bb = 180 - 4 * x; if (bb <= 0) return genCond(lv);
      return { key: "c" + x, q: "В △ABC ∢A = x, ∢C = 3x, а ∢B = " + bb + "°.", ask: "Намери ∢A и ∢C.", fields: [{ label: "∢A =", val: x, after: "°" }, { label: "∢C =", val: 3 * x, after: "°" }], check: false, why: "x + 3x + " + bb + "° = 180° ⇒ 4x = " + (180 - bb) + "° ⇒ x = " + x + "°.", hints: ["Сборът на трите е 180°."],
        steps: [S("Какво уравнение получаваме?", "x + 3x + " + bb + "° = 180°", "Сбор на ъглите."), S("Реши.", "4x = " + 4 * x + "° ⇒ x = " + x + "°", ""), S("Колко е ∢C?", "3 · " + x + "° = " + 3 * x + "°", "")] }; }
    return { key: "a" + b, q: "В △ABC ∢A е с 30° по-голям от ∢B, а ∢C = " + c + "°.", ask: "Намери ∢A и ∢B.", fields: [{ label: "∢A =", val: a, after: "°" }, { label: "∢B =", val: b, after: "°" }], check: false, why: "Нека ∢B = x, ∢A = x + 30°: x + x + 30° + " + c + "° = 180° ⇒ x = " + b + "°.", hints: ["∢B = x, ∢A = x + 30°."],
      steps: [S("Как изразяваме ъглите?", "∢B = x,  ∢A = x + 30°", ""), S("Уравнението?", "2x + 30° + " + c + "° = 180°", ""), S("Реши.", "x = " + b + "°,  ∢A = " + a + "°", "")] };
  }
  var MG = { genThird: genThird, genExists: genExists, genRatio: genRatio, genRight: genRight, genCond: genCond, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 72", title: "Сбор на ъглите в триъгълник", color: "#2F6FDB",
    introRule: "<b>Сборът на ъглите в триъгълник е 180°.</b> В правоъгълен триъгълник острите ъгли имат сбор <b>90°</b>. В триъгълник има най-много един прав или тъп ъгъл.",
    levels: [["основно", "цели градуси"], ["като в учебника", "с минути и височина"]],
    cards: [{ title: "Третият ъгъл", n: 4, kind: "inputs", gen: "genThird", rule: "∢C = 180° − (∢A + ∢B)." },
      { title: "Има ли такъв?", n: 3, kind: "quiz", gen: "genExists", rule: "Събери — трябва точно 180°." },
      { title: "Правоъгълен", n: 3, kind: "inputs", gen: "genRight", rule: "Острите ъгли — общо 90°." },
      { title: "Отношение", n: 3, kind: "inputs", gen: "genRatio", rule: "Една част = 180° : (сбора на частите)." },
      { title: "С условие", n: 3, kind: "inputs", gen: "genCond", rule: "Означи с x, сбор 180°, реши." }],
    printLead: "Намери ъглите.", print: function (lv) { var o = [], g = [genThird, genRatio, genRight, genCond]; for (var i = 0; i < 8; i++) { var t = g[i % 4](lv); o.push({ q: t.q + " " + t.ask, a: t.why }); } return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
