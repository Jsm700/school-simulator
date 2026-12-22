(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var A = typeof module !== "undefined" && module.exports ? require("../common/alib.js") : root.AL;
  var M = L.M, ri = L.ri, pick = L.pick, nz = L.nz, num = L.num, rtext = L.rtext, shuffle = L.shuffle;
  var T = A.T, add = A.add, sub = A.sub, mul = A.mul, sc = A.sc, pw = A.pw, str = A.str, F = A.F, eq = A.eq, m1 = A.m1, bin = A.bin;
  function S(q, f, w) { return { q: q, f: f, w: w }; }
  // избор: верният + до 3 различни грешни
  function Q(key, q, ans, wrong, why, extra) { var o = [ans]; wrong.forEach(function (v) { if (o.indexOf(v) < 0 && o.length < 4) o.push(v); }); var t = { key: key, q: q, opts: o, ans: ans, why: why }; for (var k in extra || {}) t[k] = extra[k]; return t; }
  var COEF = "Попълни коефициентите. Знака пиши в кутийката (−12); ако член липсва — 0.";
  function sgn(n) { return n < 0 ? " " + M + " " : " + "; }
  function grp(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, " "); } // 1006012008 → 1 006 012 008
  function cf(p, tpl, extra) { var t = { fields: A.coefFields(p, tpl), check: false, noEqCheck: true, ask: "Отговорът е от вида  " + tpl.map(function (s) { return "□" + A.vstr(T(1, s)[0].v); }).join(" + ") + ".  " + COEF }; for (var k in extra || {}) t[k] = extra[k]; return t; }
  // лист за печат от генераторите (без „хвани грешката“)
  function printFrom(gens) { return function (lv) { var out = [], seen = {};
    for (var i = 0; out.length < 10 && i < 400; i++) { var t = gens[out.length % gens.length](lv); if (!t || seen[t.key]) continue; seen[t.key] = 1;
      out.push({ q: (t.prob ? t.prob + " " : "") + (t.q || "") + (t.ask && t.ask.indexOf(COEF) < 0 ? "   " + t.ask : ""), a: (t.ans ? t.ans + ".  " : "") + (t.why || "") }); }
    return out; }; }
  function tplP(p) { return p.map(function (t) { return A.vkey(t.v); }); } // шаблон за полетата = членовете на p
  function lines(c, extra) { var t = { key: c.key, lines: c.lines, bad: c.bad, why: c.why }; for (var k in extra || {}) t[k] = extra[k]; return t; }
  // заместване: −49x + 8 при x = 1/7 → „−49 · 1/7 + 8“
  function subst(v, x, xs) { return v.map(function (t, i) { var vs = A.vstr(t.v), a = Math.abs(t.c), e = t.v[x] || 0;
    var body = vs ? (a === 1 ? "" : num(a) + " · ") + (xs.charAt(0) === "−" || /\//.test(xs) || e > 1 ? "(" + xs + ")" : xs) + (e > 1 ? A.sup(e) : "") : num(a);
    return (i === 0 ? (t.c < 0 ? M : "") : (t.c < 0 ? " " + M + " " : " + ")) + body; }).join("") || "0"; }
  function pq(m) { var t = m1(m); return /^[a-z]$/.test(t) || /^\d+$/.test(t) ? t : "(" + t + ")"; } // (2x), но x, 5
  // ── Неравенства (уроци 103+), след ahead.txt. OPS, flip, holds; lin(q, L, R, o) решава линейно неравенство L o R и дава задача за карта „ineq“ с подробно решение
  var OPS = ["<", "≤", ">", "≥"];
  function flip(o) { return { "<": ">", ">": "<", "≤": "≥", "≥": "≤" }[o]; }
  function holds(a, o, b) { return Math.abs(a - b) < 1e-9 ? o === "≤" || o === "≥" : o === "<" || o === "≤" ? a < b : a > b; }
  function lt(a, b) { return str(A.norm([T(a, "x")[0], T(b)[0]])); }           // ax + b
  function X(a, b) { return A.norm([T(a, "x")[0], T(b)[0]]); }
  function co(p, e) { var t = p.filter(function (u) { return (u.v.x || 0) === e; })[0]; return t ? t.c : 0; }
  function cx(k) { return k === 1 ? "x" : k === -1 ? M + "x" : rtext(k) + "x"; }
  function dt(v) { return Math.abs(v * 100 - Math.round(v * 100)) < 1e-9 ? num(A.fix(v)) : rtext(v); }   // 8,5, но −3/7
  function solT(s) { return s.all ? "x е всяко число" : s.none ? "няма решение" : (s.v || "x") + " " + s.sign + " " + dt(s.val); }
  function sol(K, o, N) { K = A.fix(K); N = A.fix(N); if (K === 0) return holds(0, o, N) ? { all: true } : { none: true }; return { sign: K < 0 ? flip(o) : o, val: N / K }; }
  function nice(v, d) { for (var q = 1; q <= (d || 1); q++) if (Math.abs(v * q - Math.round(v * q)) < 1e-9) return true; return false; }
  // opt.pre — готови първи стъпки; opt.ask, opt.key
  function lin(q, l, r, o, opt) {
    opt = opt || {}; var D = sub(l, r), K = A.fix(co(D, 1)), N = A.fix(-co(D, 0)), s = sol(K, o, N), st = (opt.pre || []).slice(), ch = [q], e = str(l) + " " + o + " " + str(r); st.forEach(function (z) { ch.push(z.f); });
    if (co(D, 2)) throw new Error("x² " + q);
    if (e !== q) { st.push(S(/²|³/.test(q) ? "Приложи формулите и разкрий скобите." : "Разкрий скобите и направи приведение.", e, "Замяна с тъждествено равен израз.")); ch.push(e); }
    var g = (K === 0 ? "0 · x" : cx(K)) + " " + o + " " + rtext(N); if (g !== e && g !== q) { st.push(S("Прехвърли членовете с x вляво, числата — вдясно.", g, "При прехвърляне всеки член сменя знака си.")); ch.push(g); }
    if (K === 0) st.push(S("Вярно ли е 0 " + o + " " + rtext(N) + "?", s.all ? "да ⇒ всяко число е решение" : "не ⇒ няма решение", "0 · x = 0 за всяко x."));
    else if (K !== 1) st.push(S("Раздели двете страни на " + rtext(K) + ". Какво става със знака?", solT(s), K < 0 ? "Делим с отрицателно число — знакът на неравенството се обръща." : "Делим с положително число — знакът остава същият."));
    if (st.length < 2) st.unshift(S("Какво искаме да получим?", "само x от едната страна", "Решенията се записват като x > a, x < a, x ≥ a или x ≤ a."));
    ch.push(solT(s)); var uni = ch.filter(function (z, i) { return i === 0 || z !== ch[i - 1]; });
    var t = { key: opt.key || q, q: q, ask: opt.ask || "Реши неравенството.", steps: st, why: uni.join(" ⇔ ").replace("⇔ x е всяко", "⇒ x е всяко").replace("⇔ няма", "⇒ няма") + ".", hints: [K < 0 ? "Внимавай накрая: делиш с отрицателно число." : "Събери членовете с x вляво, числата — вдясно.", K === 0 ? "x изчезва. Вярно ли е това, което остава?" : "Получава се " + g + "."] };
    for (var k in s) t[k] = s[k]; return t;
  }
  // лист за печат: и за „ineq“ (отговорът е в why)
  function chk(t) { t.check = false; return t; }
  // числова ос: lo/hi може да е null (безкрайност); lc/hc — затворен ли е краят
  function axis(lo, lc, hi, hc) {
    var x1 = lo === null ? 30 : 90, x2 = hi === null ? 310 : 250, y = 62, C = "#2F6FDB", top = 26, s = '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#17233B"/></marker></defs>';
    var d = "M" + x1 + " " + y + (lo === null || lc ? " L" + x1 + " " + top : " Q" + (x1 + 4) + " " + top + " " + (x1 + 40) + " " + top) + " L" + (hi === null || hc ? x2 + " " + top + " L" + x2 + " " + y : x2 - 40 + " " + top + " Q" + (x2 - 4) + " " + top + " " + x2 + " " + y) + "Z";
    s += '<path d="' + d + '" fill="' + C + '" fill-opacity="0.22"/><path d="' + (lo === null ? "M" + x1 + " " + top + d.slice(d.indexOf(" L" + (hi === null || hc ? x2 : x2 - 40) + " " + top)) : d).replace("Z", "").replace(hi === null ? " L" + x2 + " " + y : "@", "") + '" fill="none" stroke="' + C + '" stroke-width="3"/>';
    s += '<line x1="12" y1="' + y + '" x2="330" y2="' + y + '" stroke="#17233B" stroke-width="2.5" marker-end="url(#ah)"/>';
    [[lo, lc, x1], [hi, hc, x2]].forEach(function (e) { if (e[0] === null) return; s += '<circle cx="' + e[2] + '" cy="' + y + '" r="5.5" fill="' + (e[1] ? C : "#fff") + '" stroke="' + C + '" stroke-width="3"/><text x="' + e[2] + '" y="' + (y + 26) + '" font-size="18" text-anchor="middle" fill="#17233B">' + num(e[0]) + "</text>"; });
    return { html: '<svg viewBox="0 0 340 96" width="100%" style="max-width:340px;display:block;margin:0 auto" font-family="Nunito,Arial" font-weight="800">' + s + "</svg>" };
  }
  // Урок 104 „Еквивалентни неравенства“ (стр. 50–51)
  function par(t) { return t.charAt(0) === M ? "(" + t + ")" : t; }
  function two(lv) { var a, b; do { a = ri(-9, 9); b = ri(-9, 9); } while (a === b); if (lv === 2 && Math.random() < 0.4) a = A.fix(a + 0.5); return [a, a > b ? ">" : "<", b]; }
  // 1. Прибави (зад. 1 и 4)
  function genAdd(lv) {
    var x = two(lv);
    if (Math.random() < 0.45) { var y; do { y = two(lv); } while (y[1] !== x[1]); var l = A.fix(x[0] + y[0]), r = A.fix(x[2] + y[2]), T0 = function (z) { return num(z[0]) + " " + z[1] + " " + num(z[2]); };
      return { key: "s" + T0(x) + T0(y), q: T0(x) + "   и   " + T0(y), ask: "Събери ги почленно. Какво се получава?", fields: [{ label: "", val: l, after: x[1] }, { label: "", val: r }], check: false, why: num(x[0]) + " + " + par(num(y[0])) + " = " + num(l) + ", " + num(x[2]) + " + " + par(num(y[2])) + " = " + num(r) + " ⇒ " + num(l) + " " + x[1] + " " + num(r) + ".", hints: ["Лява с лява, дясна с дясна."], steps: [S("Еднопосочни ли са?", "да — и двете са със знак " + x[1], "Почленно се събират само еднопосочни неравенства."), S("Събери левите страни.", num(x[0]) + " + " + par(num(y[0])) + " = " + num(l), ""), S("Събери десните.", num(x[2]) + " + " + par(num(y[2])) + " = " + num(r), ""), S("Запиши.", num(l) + " " + x[1] + " " + num(r), "")] }; }
    var c = lv === 1 ? nz(-9, 9) : pick([3.5, -2.4, 0.25, -0.5, 1.2, -7.5]), L1 = A.fix(x[0] + c), R1 = A.fix(x[2] + c), cs = (c < 0 ? " " + M + " " : " + ") + num(Math.abs(c));
    return { key: "a" + x + c, q: num(x[0]) + " " + x[1] + " " + num(x[2]), ask: "Прибави " + num(c) + " към двете страни.", fields: [{ label: "", val: L1, after: x[1] }, { label: "", val: R1 }], check: false, why: num(x[0]) + cs + " " + x[1] + " " + num(x[2]) + cs + " ⇒ " + num(L1) + " " + x[1] + " " + num(R1) + ". Знакът не се променя.", hints: ["Едно и също число и вляво, и вдясно."], steps: [S("Какво става със знака?", "остава " + x[1], "Ако a > b, то a + c > b + c — за всяко c."), S("Лявата страна:", num(x[0]) + cs + " = " + num(L1), ""), S("Дясната страна:", num(x[2]) + cs + " = " + num(R1), "")] };
  }
  // 2. Умножи (зад. 2)
  function genMul(lv) {
    var x = two(1), c = lv === 1 ? nz(-6, 6) : pick([-2.4, 0.5, -0.5, -1.5, 2.5, -10, 0.1, -0.2]); if (Math.abs(c) === 1 && lv === 1) c *= 2; var l = A.fix(x[0] * c), r = A.fix(x[2] * c), o = c < 0 ? flip(x[1]) : x[1], w = function (a, s, b) { return num(a) + " " + s + " " + num(b); }, ans = w(l, o, r);
    return Q("m" + x + c, num(x[0]) + " " + x[1] + " " + num(x[2]), ans, shuffle([w(l, flip(o), r), l ? w(-l, o, r) : w(l + 1, o, r), r ? w(l, o, -r) : w(l, o, r - 1)]).sort(function (a) { return a === w(l, flip(o), r) ? -1 : 1; }), "Умножаваме с " + (c < 0 ? "отрицателно" : "положително") + " число ⇒ знакът " + (c < 0 ? "се обръща" : "остава") + ": " + ans + ".",
      { ask: "Умножи двете страни с " + num(c) + ".", wrong: "Провери знака на всяко произведение и посоката на неравенството.", steps: [S("Какво е числото " + num(c) + "?", c < 0 ? "отрицателно ⇒ знакът се обръща" : "положително ⇒ знакът остава", ""), S("Пресметни страните.", num(x[0]) + " · " + par(num(c)) + " = " + num(l) + ",\n" + num(x[2]) + " · " + par(num(c)) + " = " + num(r), ""), S("Запиши.", ans, "")] });
  }
  // израз k·v + m като текст
  function forms(lv) { var k = ri(2, 9), m = ri(1, 9), f = pick(lv === 1 ? [0, 1, 2, 3, 4] : [2, 3, 4, 5, 6, 7, 8]);
    return [[k, function (v) { return k + v; }], [-k, function (v) { return M + k + v; }], [1, function (v) { return v + (m % 2 ? " + " + m : " " + M + " " + m); }, 1], [k, function (v) { return k + v + (m % 2 ? " + " + m : " " + M + " " + m); }, 2], [-k, function (v) { return m + " " + M + " " + k + v; }, 2], [0.2, function (v) { return v + "/" + k; }], [-0.2, function (v) { return M + v + "/" + k + " + " + m; }, 2], [-2.5, function (v) { return M + num(k + 0.5) + v; }], [1, function (v) { return v + " + 3/4"; }, 1]][f]; }
  function whyF(f, rel) { return f[2] === 1 ? "Прибавяме едно и също число — знакът остава." : (f[0] > 0 ? "Умножаваме с положително число — знакът остава" : "Умножаваме с отрицателно число — знакът се обръща") + (f[2] ? ", а прибавянето не го променя." : "."); }
  // 3. Постави знака (зад. 5)
  function genSign(lv) {
    var f = forms(lv), s = pick([">", "<"]), o = f[0] < 0 ? flip(s) : s, l = f[1]("a"), r = f[1]("b");
    if (lv === 2 && Math.random() < 0.4) return Q("R" + l + o, "Знаем, че " + l + " " + o + " " + r + ".", "a " + s + " b", ["a > b", "a < b", "a = b"], whyF(f) + " Тук тръгваме обратно: " + l + " " + o + " " + r + " ⇒ a " + s + " b.", { ask: "Сравни a и b.", wrong: "Какъв е коефициентът пред a и b?", steps: [S("Какъв е коефициентът пред a и b?", f[0] < 0 ? "отрицателен" : "положителен", ""), S("Какво става със знака, когато разделим на него?", f[0] < 0 ? "обръща се" : "остава", ""), S("Какъв е изводът?", "a " + s + " b", "")] });
    var ans = l + " " + o + " " + r; return Q("S" + s + l, "Нека a " + s + " b.", ans, [l + " > " + r, l + " < " + r, l + " = " + r], whyF(f) + " " + ans + ".", { ask: "Сравни " + l + " и " + r + ".", wrong: "С какво число са умножени a и b — положително или отрицателно?", steps: [S("С какво умножаваме a и b?", f[2] === 1 ? "не умножаваме, само прибавяме" : f[0] < 0 ? "с отрицателно число" : "с положително число", ""), S("Какво става със знака?", o === s ? "остава " + s : "обръща се: " + o, whyF(f)), S("Запиши.", ans, "")] });
  }
  // 4. Кое НЕ е вярно (зад. 3)
  function genFalse(lv) {
    var s = pick([">", "<"]), used = {}, fs = []; for (var g = 0; fs.length < 4 && g < 200; g++) { var f = forms(lv), t = f[1]("a"); if (used[t]) continue; used[t] = 1; fs.push(f); }
    var bad = pick([0, 1, 2, 3]), op = fs.map(function (f, i) { var o = f[0] < 0 ? flip(s) : s; return f[1]("a") + " " + (i === bad ? flip(o) : o) + " " + f[1]("b"); }), B = fs[bad], right = B[1]("a") + " " + (B[0] < 0 ? flip(s) : s) + " " + B[1]("b");
    return Q("f" + s + op.join(), "Нека a " + s + " b.", op[bad], op.filter(function (_, i) { return i !== bad; }), whyF(B) + " Вярно е " + right + ".", { ask: "Кое от твърденията НЕ е вярно?", wrong: "Това е вярно. Търсим НЕвярното.", steps: [S("Кога знакът се обръща?", "само при умножение с отрицателно число", ""), S("Провери всяко.", fs.map(function (f) { return f[1]("a") + " " + (f[0] < 0 ? flip(s) : s) + " " + f[1]("b"); }).join("\n"), "Така изглеждат верните."), S("Кое е различно?", op[bad], "")] });
  }
  // 5. Хвани грешката (задача 2)
  function genCatch(lv) {
    var s = pick([">", "<"]), k = ri(2, 6) * (lv === 1 ? pick([1, -1]) : -1), m = ri(1, 9), n = m + ri(2, 8), o = k < 0 ? flip(s) : s; if (o === ">") { var z = m; m = n; n = z; }   // m o n
    var kt = function (v) { return (k < 0 ? M : "") + Math.abs(k) + v; }, Lr = ["a " + s + " b", "⇒ " + kt("a") + " " + o + " " + kt("b"), "⇒ " + kt("a") + " + " + m + " " + o + " " + kt("b") + " + " + m, m + " " + o + " " + n + " ⇒ " + kt("b") + " + " + m + " " + o + " " + kt("b") + " + " + n, "⇒ " + kt("a") + " + " + m + " " + o + " " + kt("b") + " + " + n];
    var e = pick([1, 2, 3]), f = flip(o), ls = Lr.slice(), why;
    if (e === 1) { ls[1] = "⇒ " + kt("a") + " " + f + " " + kt("b"); why = k < 0 ? "Умножаваме с " + num(k) + " — отрицателно число, знакът трябва да се обърне." : "Умножаваме с " + k + " — положително число, знакът не се обръща."; }
    if (e === 2) { ls[2] = "⇒ " + kt("a") + " + " + m + " " + f + " " + kt("b") + " + " + m; why = "Прибавянето на едно и също число не променя знака."; }
    if (e === 3) { ls[3] = m + " " + o + " " + n + " ⇒ " + kt("b") + " + " + m + " " + f + " " + kt("b") + " + " + n; why = m + " " + o + " " + n + ", а " + kt("b") + " е и вляво, и вдясно — знакът остава."; }
    return { key: Lr.join() + e, prob: "Дадено: a " + s + " b. Докажи, че " + Lr[4].slice(2) + ".", lines: ls, bad: e, why: "Ред " + (e + 1) + " е грешен. " + why + " Вярно е: " + Lr[e].replace(/^⇒ /, "") + ".",
      steps: [S("Умножи двете страни с " + num(k) + ".", Lr[1].slice(2), k < 0 ? "Отрицателно число — знакът се обръща." : "Положително число — знакът остава."), S("Прибави " + m + " към двете страни.", Lr[2].slice(2), "Знакът остава."), S("Как са " + m + " и " + n + "?", Lr[3], ""), S("Свържи двете неравенства.", Lr[4].slice(2), "Основно свойство."), S("Къде е разликата?", "Ред " + (e + 1), why)] };
  }
  var MG = { genAdd: genAdd, genMul: genMul, genSign: genSign, genFalse: genFalse, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 104", title: "Еквивалентни неравенства", color: "#7A8F00",
    introRule: "Към двете страни може да <b>прибавим едно и също число</b> — знакът остава. Ако ги умножим с <b>положително</b> число, знакът остава. Ако ги умножим с <b>отрицателно</b> — знакът <b>се обръща</b>. Еднопосочни неравенства може да събираме почленно, но <b>не и да ги изваждаме</b>.",
    levels: [["основно", "цели числа"], ["като в учебника", "десетични числа, дроби, обратни задачи"]],
    cards: [{ title: "Прибави", n: 3, kind: "inputs", gen: "genAdd", rule: "При събиране знакът не се променя." },
      { title: "Умножи", n: 4, kind: "quiz", gen: "genMul", rule: "С отрицателно число — обърни знака." },
      { title: "Постави знака", n: 4, kind: "quiz", gen: "genSign", rule: "Гледай коефициента пред a и b." },
      { title: "Кое НЕ е вярно?", n: 3, kind: "quiz", gen: "genFalse", rule: "Три са верни, едно не е." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Провери знака на всеки ред." }],
    printLead: "Запиши полученото неравенство.", print: printFrom([genAdd, genMul, genSign, genAdd]) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
