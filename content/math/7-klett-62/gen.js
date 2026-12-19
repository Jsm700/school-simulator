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
  // Урок 62 „Съседни ъгли, противоположни ъгли. Перпендикулярни прави“ (стр. 112–114)
  function genKind(lv) {
    var v = pick([ri(5, 89), 90, ri(91, 179), 180]), k = v < 90 ? "остър" : v === 90 ? "прав" : v < 180 ? "тъп" : "изправен";
    return Q("k" + v, "Какъв е ъгъл от " + v + "°?", k, ["остър", "прав", "тъп", "изправен"], "Остър < 90°, прав = 90°, тъп между 90° и 180°, изправен = 180°.");
  }
  function genAdj(lv) {
    var a = lv === 1 ? ri(10, 170) : ri(10, 170) + pick([15, 20, 30, 40, 45]) / 60;
    var f = G.angFig([[0, "B"], [a, "C"], [180, "A"]], [[0, a, "α", G.C.a], [a, 180, "?", G.C.b]], { ox: 200, w: 400, oy: 160, h: 190 });
    return { key: "a" + a, fig: f, q: "α = " + dm(a), ask: "Колко е съседният ъгъл?", fields: DM(180 - a, "β ="), check: false, why: "Сборът на два съседни ъгъла е 180°: 180° − " + dm(a) + " = " + dm(180 - a) + ".", hints: ["α + β = 180°.", "180° = 179°60′."] };
  }
  function genVert(lv) {
    var a = ri(20, 160); if (a === 90) a = 70;
    var f = G.angFig([[0, ""], [a, ""], [180, ""], [180 + a, ""]], [[0, a, "1", G.C.a, 30], [a, 180, "2", G.C.b, 30], [180, 180 + a, "3", G.C.a, 30], [180 + a, 360, "4", G.C.b, 30]], { ox: 180, oy: 120, R: 110, w: 360, h: 240 });
    return { key: "v" + a, fig: f, q: "Две прави се пресичат. ∢1 = " + a + "°.", ask: "Намери ∢2, ∢3 и ∢4.", fields: [{ label: "∢2 =", val: 180 - a, after: "°" }, { label: "∢3 =", val: a, after: "°" }, { label: "∢4 =", val: 180 - a, after: "°" }], check: false,
      why: "∢2 е съседен на ∢1: 180° − " + a + "° = " + (180 - a) + "°. ∢3 е противоположен на ∢1 — равни. ∢4 е противоположен на ∢2.", hints: ["Съседните ъгли имат сбор 180°.", "Противоположните (връхните) ъгли са равни."] };
  }
  function genCond(lv) {
    var c = pick(lv === 1 ? ["d", "k"] : ["d", "k", "r"]), a, b, txt, eq;
    if (c === "d") { var d = 2 * ri(5, 60); a = (180 + d) / 2; b = (180 - d) / 2; txt = "единият е с " + d + "° по-голям от другия"; eq = "x + (x + " + d + "°) = 180° ⇒ x = " + b + "°"; }
    else if (c === "k") { var k = pick([2, 3, 4, 5, 8, 9]); b = 180 / (k + 1); a = k * b; txt = "единият е " + k + " пъти по-голям от другия"; eq = "x + " + k + "x = 180° ⇒ x = " + dm(b); }
    else { var r = pick([[2, 1], [3, 2], [5, 4], [7, 2], [4, 1], [7, 3]]); b = 180 * r[1] / (r[0] + r[1]); a = 180 * r[0] / (r[0] + r[1]); txt = "мерките им се отнасят както " + r[0] + " : " + r[1]; eq = r[0] + "x + " + r[1] + "x = 180° ⇒ x = " + dm(180 / (r[0] + r[1])); }
    return { key: "c" + c + a, q: "Ъглите α и β са съседни и " + txt + ".", ask: "Намери по-големия и по-малкия.", fields: DM(a, "по-голям:").concat(DM(b, "по-малък:")), check: false, why: "Съседни ⇒ сбор 180°. " + eq + ".",
      hints: ["Означи по-малкия с x.", "Сборът им е 180°."],
      steps: [S("Какво знаем за съседните ъгли?", "α + β = 180°", "Двата заедно правят изправен ъгъл."), S("Какво означаваме с x?", c === "r" ? "една част" : "по-малкия ъгъл", ""), S("Какво уравнение получаваме?", eq.split(" ⇒ ")[0], ""), S("Колко са ъглите?", dm(a) + " и " + dm(b), "Провери: сборът е 180°.")] };
  }
  function genFacts(lv) {
    var F = [["Сборът на два съседни ъгъла е…", "180°", ["90°", "360°", "равен на всеки от тях"], "Теорема 2."],
      ["Два противоположни ъгъла са…", "равни", ["със сбор 180°", "прави", "съседни"], "Теорема 3: противоположните ъгли са равни."],
      ["Ъгълът между ъглополовящите на два съседни ъгъла е…", "90°", ["180°", "45°", "колкото по-малкия"], "½α + ½β = ½ · 180° = 90°."],
      ["Две прави са перпендикулярни, когато…", "образуват прав ъгъл", ["са успоредни", "образуват тъп ъгъл", "нямат обща точка"], "a ⊥ b — при пресичането има прав ъгъл (тогава и четирите са прави)."],
      ["Ако един от ъглите при две пресичащи се прави е прав, другите три са…", "прави", ["остри", "тъпи", "два остри и един тъп"], "Съседните: 180° − 90° = 90°, противоположният е равен."],
      ["Ъгъл, по-голям от съседния си, е…", "тъп", ["остър", "прав", "изправен"], "Сборът е 180°, по-големият е над 90°."]];
    var f = pick(F); return Q("f" + f[0], f[0], f[1], f[2], f[3]);
  }
  var MG = { genKind: genKind, genAdj: genAdj, genVert: genVert, genCond: genCond, genFacts: genFacts, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 62", title: "Съседни и противоположни ъгли. Перпендикулярни прави", color: "#2F6FDB",
    introRule: "<b>Съседни</b> ъгли: общо рамо, другите рамена — противоположни лъчи; сборът им е <b>180°</b>. <b>Противоположните</b> (връхните) ъгли са <b>равни</b>. Прав ъгъл = 90°.",
    levels: [["основно", "цели градуси"], ["като в учебника", "с минути и отношения"]],
    cards: [{ title: "Видове ъгли", n: 4, kind: "quiz", gen: "genKind", rule: "Остър < 90° · прав = 90° · тъп > 90° · изправен = 180°." },
      { title: "Съседен ъгъл", n: 4, kind: "inputs", gen: "genAdj", rule: "β = 180° − α." },
      { title: "Две пресичащи се прави", n: 3, kind: "inputs", gen: "genVert", rule: "Съседните — сбор 180°, противоположните — равни." },
      { title: "Съседни с условие", n: 3, kind: "inputs", gen: "genCond", rule: "x за по-малкия (или за една част), сбор 180°." },
      { title: "Свойства", n: 4, kind: "quiz", gen: "genFacts", rule: "Теорема 1: изправен = 180°. Теорема 2: съседни — 180°. Теорема 3: противоположни — равни." }],
    printLead: "Пресметни ъглите.", print: function (lv) { var o = [], g = [genAdj, genVert, genCond]; for (var i = 0; i < 6; i++) { var t = g[i % 3](lv); o.push({ q: t.q + (t.ask ? " " + t.ask : ""), a: t.why }); } return o; } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
