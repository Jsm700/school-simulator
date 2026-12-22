  // Урок 134 „Организиране и представяне на данни“ (стр. 98–99)
  var COL = ["#2F6FDB", "#E8743B", "#1E9E6A", "#8A4FD8"];
  var CTX = [["Любим спорт на учениците", "ученици", ["футбол", "волейбол", "плуване", "тенис"]], ["Как учениците идват на училище", "ученици", ["пеша", "с автобус", "с кола", "с колело"]], ["Прочетени книги по вид", "книги", ["приключенски", "фантастика", "исторически", "поезия"]], ["Продадени напитки", "напитки", ["вода", "сок", "чай", "айран"]], ["Домашни любимци в квартала", "любимци", ["кучета", "котки", "папагали", "хамстери"]]];
  function parts() { for (;;) { var a = ri(3, 10) * 5, b = ri(2, 8) * 5, c = ri(1, 6) * 5, d = 100 - a - b - c; if (d >= 5 && d % 5 === 0 && [a, b, c, d].filter(function (v, i, s) { return s.indexOf(v) === i; }).length === 4) return shuffle([a, b, c, d]); } }
  function tab(heads, rows) { return { html: '<table class="tbl"><tr>' + heads.map(function (h) { return "<th>" + h + "</th>"; }).join("") + "</tr>" + rows.map(function (r) { return "<tr>" + r.map(function (v) { return "<td>" + v + "</td>"; }).join("") + "</tr>"; }).join("") + "</table>" }; }
  function pie(vals, labs, shown) {   // vals — проценти
    var a = -90, s = "", X = 105, Y = 105, r = 88; vals.forEach(function (v, i) { var b = a + v * 3.6, p = function (d, q) { return (X + q * Math.cos(R(d))).toFixed(1) + " " + (Y + q * Math.sin(R(d))).toFixed(1); }, m = (a + b) / 2;
      s += '<path d="M' + X + " " + Y + " L" + p(a, r) + " A" + r + " " + r + " 0 " + (v > 50 ? 1 : 0) + " 1 " + p(b, r) + 'Z" fill="' + COL[i] + '" stroke="#fff" stroke-width="2.5"/>'; if (shown[i]) s += G.tx(X + 60 * Math.cos(R(m)), Y + 60 * Math.sin(R(m)) + 5, shown[i], "#fff", v < 8 ? 12 : 15); a = b; });
    labs.forEach(function (l, i) { var y = 48 + i * 32; s += '<rect x="212" y="' + (y - 13) + '" width="16" height="16" rx="4" fill="' + COL[i] + '"/>' + G.tx(236, y + 1, l, INK, 15, "start"); });
    return G.svg(360, 212, s);
  }
  function bars(vals, labs, step) {
    var top = Math.ceil(Math.max.apply(0, vals) / step) * step, n = top / step, H = 150, y0 = 175, s = ""; for (var i = 0; i <= n; i++) { var y = y0 - H * i / n; s += '<line x1="38" y1="' + y.toFixed(1) + '" x2="350" y2="' + y.toFixed(1) + '" stroke="' + (i ? "#D9DEE7" : INK) + '" stroke-width="' + (i ? 1.5 : 2.5) + '"/>' + G.tx(30, y + 5, i * step, "#6B7385", 13, "end"); }
    vals.forEach(function (v, k) { var h = H * v / top, x = 50 + k * 76; s += '<rect x="' + x + '" y="' + (y0 - h).toFixed(1) + '" width="50" height="' + h.toFixed(1) + '" rx="3" fill="#2F6FDB"/>' + G.tx(x + 25, y0 + 19, labs[k], INK, 12); }); return G.svg(360, 202, s);
  }
  function FP(l, v) { return { label: l + " =", val: v, after: "%" }; }
  function FN(l, v, a) { return { label: l + " =", val: v, after: a || "" }; }
  // 1. От брой към процент
  function genTab(lv) {
    var c = pick(CTX), p = parts(), N = pick(lv === 1 ? [20, 40, 100, 200] : [60, 80, 120, 160, 180, 240]), v = p.map(function (x) { return x * N / 100; }), i = ri(0, 3), j = (i + ri(1, 3)) % 4, L4 = c[2];
    if (lv === 1) return { key: L4[0] + p + N + i + j, fig: tab([c[0], "брой"], L4.map(function (l, k) { return [l, v[k]]; })), q: "В таблицата са данни за " + N + " " + c[1] + ".", ask: "Колко процента са „" + L4[i] + "“ и колко — „" + L4[j] + "“?", fields: [FP(L4[i], p[i]), FP(L4[j], p[j])], check: false, why: v[i] + " : " + N + " · 100 = " + p[i] + "%, " + v[j] + " : " + N + " · 100 = " + p[j] + "%.", hints: ["Раздели броя на общия брой и умножи по 100."], steps: [S("Как намираме процента?", "брой : общ брой · 100%", ""), S("Колко процента са „" + L4[i] + "“?", v[i] + " : " + N + " · 100 = " + p[i] + "%", ""), S("Колко процента са „" + L4[j] + "“?", v[j] + " : " + N + " · 100 = " + p[j] + "%", "")] };
    var o = v.map(function (x, k) { return k === i ? "?" : x; }), rest = v.filter(function (x, k) { return k !== i; });
    return { key: L4[0] + p + N + "x" + i, fig: tab([c[0], "брой"], L4.map(function (l, k) { return [l, o[k]]; }).concat([["общо", N]])), q: "В таблицата липсва едно число.", ask: "Намери го и пресметни колко процента от всички са „" + L4[i] + "“.", fields: [FN("брой", v[i]), FP("процент", p[i])], check: false, why: N + " − " + rest.join(" − ") + " = " + v[i] + ". " + v[i] + " : " + N + " · 100 = " + p[i] + "%.", hints: ["Извади другите три числа от общия брой."], steps: [S("Кое число липсва?", N + " − " + rest.join(" − ") + " = " + v[i], "Сборът е " + N + "."), S("Колко процента са?", v[i] + " : " + N + " · 100 = " + p[i] + "%", "")] };
  }
  // 2. От процент към брой
  function genPct(lv) {
    var c = pick(CTX), p = parts(), N = pick(lv === 1 ? [20, 40, 60, 100, 200] : [80, 120, 140, 160, 240, 300]), i = ri(0, 3), j = (i + ri(1, 3)) % 4, l = c[2], v = p[i] * N / 100, w = p[j] * N / 100, sh = p.map(function (x) { return x + "%"; });
    if (lv === 1) return { key: "a" + l[0] + p + N + i, fig: pie(p, l, sh), q: c[0] + ". Общият брой е " + N + ".", ask: "Колко на брой са „" + l[i] + "“ и колко — „" + l[j] + "“?", fields: [FN(l[i], v), FN(l[j], w)], check: false, why: p[i] + "% от " + N + " = " + num(p[i] / 100) + " · " + N + " = " + v + ". " + p[j] + "% от " + N + " = " + num(p[j] / 100) + " · " + N + " = " + w + ".", hints: ["p% от N е p : 100 · N."], steps: [S("Как намираме броя?", "процент : 100 · общ брой", ""), S("Колко са „" + l[i] + "“?", num(p[i] / 100) + " · " + N + " = " + v, ""), S("Колко са „" + l[j] + "“?", num(p[j] / 100) + " · " + N + " = " + w, "")] };
    return { key: "b" + l[0] + p + N + i, fig: pie(p, l, sh), q: c[0] + ". „" + l[i] + "“ са " + v + " на брой.", ask: "Колко са всички и колко са „" + l[j] + "“?", fields: [FN("всички", N), FN(l[j], w)], check: false, why: p[i] + "% са " + v + " ⇒ всички са " + v + " : " + num(p[i] / 100) + " = " + N + ". „" + l[j] + "“: " + num(p[j] / 100) + " · " + N + " = " + w + ".", hints: ["Първо намери общия брой."], steps: [S("Колко са всички?", v + " : " + num(p[i] / 100) + " = " + N, p[i] + "% от всички са " + v + "."), S("Колко са „" + l[j] + "“?", num(p[j] / 100) + " · " + N + " = " + w, "")] };
  }
  // 3. Ъгъл на сектор
  var EXP = ["храна", "сметки", "дрехи", "спестявания"];
  function genSec(lv) {
    var p = parts(), i = ri(0, 3);
    if (lv === 1) { var c = pick(CTX), l = c[2], rev = Math.random() < 0.4, g = Math.round(p[i] * 3.6), s1 = S("Колко градуса е 1%?", "360° : 100 = 3,6°", "Целият кръг е 100%.");
      if (rev) return { key: "r" + p[i], fig: pie(p, l, l.map(function (x, k) { return k === i ? g + "°" : ""; })), q: "Секторът „" + l[i] + "“ в кръговата диаграма е с ъгъл " + g + "°.", ask: "Колко процента са „" + l[i] + "“?", fields: [FP("процент", p[i])], check: false, why: g + " : 3,6 = " + p[i] + "%.", hints: ["1% е 3,6°."], steps: [s1, S("Колко процента са " + g + "°?", g + " : 3,6 = " + p[i] + "%", "")] };
      return { key: "a" + p[i], fig: pie(p, l, p.map(function (x) { return x + "%"; })), q: c[0] + ".", ask: "Колко градуса е ъгълът на сектора „" + l[i] + "“?", fields: [FN("ъгълът", g, "°")], check: false, why: "1% е 3,6° ⇒ " + p[i] + " · 3,6° = " + g + "°.", hints: ["Целият кръг е 360° — това са 100%."], steps: [s1, S("Колко градуса са " + p[i] + "%?", p[i] + " · 3,6° = " + g + "°", "")] }; }
    var N = ri(4, 16) * 200, gs = p.map(function (x) { return Math.round(x * 3.6); }), e = p[i] * N / 100;
    return { key: "e" + p + N + i, fig: pie(p, EXP, gs.map(function (x) { return x + "°"; })), q: "Семейство има месечен доход " + N + " €. Диаграмата показва как го разпределя.", ask: "Колко процента и колко евро са за „" + EXP[i] + "“?", fields: [FP("процент", p[i]), FN("сума", e, "€")], check: false, why: gs[i] + "° : 3,6° = " + p[i] + "%. " + num(p[i] / 100) + " · " + N + " = " + e + " €.", hints: ["1% е 3,6°.", "После намери толкова процента от " + N + " €."], steps: [S("Колко градуса е 1%?", "360° : 100 = 3,6°", ""), S("Колко процента са " + gs[i] + "°?", gs[i] + " : 3,6 = " + p[i] + "%", ""), S("Колко евро са?", num(p[i] / 100) + " · " + N + " = " + e + " €", "")] };
  }
  // 4. Правоъгълна диаграма
  var BC = [["Продадени билети", ["пон.", "вт.", "ср.", "чет."]], ["Ученици в кръжоците", ["шах", "танци", "хор", "роботика"]], ["Посетители в музея", ["май", "юни", "юли", "август"]]];
  function genBar(lv) {
    var c = pick(BC), st = pick([5, 10, 20]), v, sum, l = c[1]; do { v = [0, 0, 0, 0].map(function () { return ri(1, 7) * st; }); sum = v[0] + v[1] + v[2] + v[3]; } while (new Set(v).size < 4 || (lv === 2 && (sum % 4 || !Number.isInteger(100 * Math.max.apply(0, v) / sum)))); var mx = Math.max.apply(0, v), mn = Math.min.apply(0, v), f = bars(v, l, st), s0 = S("Какво четем от диаграмата?", l.map(function (x, i) { return x + " — " + v[i]; }).join(", "), "Едно деление е " + st + ".");
    if (lv === 1) return { key: c[0] + v, fig: f, q: c[0] + ".", ask: "Колко са общо и с колко най-голямото число е по-голямо от най-малкото?", fields: [FN("общо", sum), FN("разликата", mx - mn)], check: false, why: v.join(" + ") + " = " + sum + ". " + mx + " − " + mn + " = " + (mx - mn) + ".", hints: ["Прочети височината на всеки стълб."], steps: [s0, S("Колко са общо?", v.join(" + ") + " = " + sum, ""), S("Колко е разликата?", mx + " − " + mn + " = " + (mx - mn), "")] };
    var i = v.indexOf(mx), p = 100 * mx / sum;
    return { key: c[0] + v + "p", fig: f, q: c[0] + ".", ask: "Колко е средното аритметично и колко процента от всички са „" + l[i] + "“?", fields: [FN("средното", sum / 4), FP(l[i], p)], check: false, why: "Общо " + sum + ". Средно " + sum + " : 4 = " + sum / 4 + ". " + mx + " : " + sum + " · 100 = " + p + "%.", hints: ["Първо намери общия брой."], steps: [s0, S("Колко са общо?", v.join(" + ") + " = " + sum, ""), S("Колко е средното?", sum + " : 4 = " + sum / 4, ""), S("Колко процента са „" + l[i] + "“?", mx + " : " + sum + " · 100 = " + p + "%", "")] };
  }
  // 5. Кое твърдение е вярно?
  function genTrue(lv) {
    var c = pick(CTX), l = c[2], p = parts(), N = pick([40, 60, 80, 120, 200]), o = [0, 1, 2, 3].sort(function (a, b) { return p[b] - p[a]; }), good = [], bad = [], n = function (i) { return "„" + l[i] + "“"; };
    function add(t, ok, w) { (ok ? good : bad).push([t, w]); }
    for (var i = 0; i < 4; i++) { var j = (i + 1) % 4, w = p[i] + "%"; add(n(i) + " са повече от половината", p[i] > 50, w + (p[i] > 50 ? " > 50%" : " ≤ 50%")); add(n(i) + " са точно една четвърт", p[i] === 25, w + (p[i] === 25 ? " = 25%" : " ≠ 25%"));
      var k = pick([0, 5, -5]), q = Math.round((p[i] / 100 * N) + k * N / 100); add(n(i) + " са " + q + " на брой", k === 0, num(p[i] / 100) + " · " + N + " = " + num(p[i] / 100 * N)); add(n(i) + " и " + n(j) + " заедно са повече от половината", p[i] + p[j] > 50, p[i] + "% + " + p[j] + "% = " + (p[i] + p[j]) + "%");
      if (lv === 2) { var g = Math.round(p[i] * 3.6), z = pick([0, 18]); add("ъгълът на сектора " + n(i) + " е " + (g + z) + "°", z === 0, p[i] + " · 3,6° = " + g + "°"); } }
    add(n(o[0]) + " са най-много", true, p[o[0]] + "% е най-големият дял"); add(n(o[1]) + " са най-много", false, "най-големият дял е " + p[o[0]] + "%");
    var a = pick(good), b = shuffle(bad).slice(0, 2);
    return Q(p + a[0] + N + b[0][0], c[0] + " — общо " + N + " на брой.", a[0], b.map(function (x) { return x[0]; }), "Вярно е: " + a[0] + ", защото " + a[1] + ".", { fig: pie(p, l, p.map(function (x) { return x + "%"; })), ask: "Кое твърдение е вярно?", wrong: "Провери всяко твърдение с числата от диаграмата.", steps: b.map(function (x) { return S("Вярно ли е, че " + x[0] + "?", "не: " + x[1], ""); }).concat([S("Вярно ли е, че " + a[0] + "?", "да: " + a[1], "")]) });
  }
  var MG = { genTab: genTab, genPct: genPct, genSec: genSec, genBar: genBar, genTrue: genTrue, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 134", title: "Организиране и представяне на данни", color: "#2F6FDB",
    introRule: "Данните подреждаме в <b>таблица</b> и ги показваме с <b>диаграма</b>. Процентът е <b>брой : общ брой · 100</b>. В кръговата диаграма целият кръг е 100% = 360°, затова <b>1% е 3,6°</b>, а 25% са 90°. В правоъгълната диаграма числото е височината на стълба.",
    levels: [["основно", "четем и пресмятаме"], ["като в учебника", "липсващи данни, семеен бюджет, средно"]],
    cards: [{ title: "От брой към процент", n: 3, kind: "inputs", gen: "genTab", rule: "брой : общ брой · 100." }, { title: "От процент към брой", n: 3, kind: "inputs", gen: "genPct", rule: "процент : 100 · общ брой." }, { title: "Ъгъл на сектора", n: 3, kind: "inputs", gen: "genSec", rule: "1% = 3,6°." },
      { title: "Правоъгълна диаграма", n: 3, kind: "inputs", gen: "genBar", rule: "Първо виж колко е едно деление." }, { title: "Кое е вярно?", n: 3, kind: "quiz", gen: "genTrue", rule: "Провери всяко твърдение с числа." }],
    printLead: "Разчети данните и пресметни.", print: sheet([genTab, genPct, genSec, genBar], 8) };
