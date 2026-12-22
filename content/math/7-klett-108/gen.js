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
  // Урок 108 „Представяне решенията на линейно неравенство с интервали и графика“ (стр. 57–58)
  function iv(lo, lc, hi, hc) { return (lo === null ? "(−∞" : (lc ? "[" : "(") + dt(lo)) + "; " + (hi === null ? "+∞)" : dt(hi) + (hc ? "]" : ")")); }
  function inq(I) { return I[0] === null ? "x " + (I[3] ? "≤" : "<") + " " + dt(I[2]) : I[2] === null ? "x " + (I[1] ? "≥" : ">") + " " + dt(I[0]) : dt(I[0]) + " " + (I[1] ? "≤" : "<") + " x " + (I[3] ? "≤" : "<") + " " + dt(I[2]); }
  function I$(I) { return iv(I[0], I[1], I[2], I[3]); }
  function inI(I, x) { return (I[0] === null || holds(x, I[1] ? "≥" : ">", I[0])) && (I[2] === null || holds(x, I[3] ? "≤" : "<", I[2])); }
  function rnd(lv, fin) { var a = ri(-9, 8) + (lv === 2 ? pick([0, 0, 0.5, 0.2]) : 0), b = a + ri(2, 9), k = fin ? 2 : pick(lv === 1 ? [0, 1, 2] : [0, 1, 2, 2]), lc = Math.random() < 0.5, hc = Math.random() < 0.5; a = A.fix(a); b = A.fix(b); return k === 0 ? [null, false, b, hc] : k === 1 ? [a, lc, null, false] : [a, lc, b, hc]; }
  function wr(I) { var o = [], f = [I[0], !I[1], I[2], I[3]], g = [I[0], I[1], I[2], !I[3]], h = [I[0], !I[1], I[2], !I[3]]; if (I[0] === null) o = [g, [I[2], I[3], null, false], [I[2], !I[3], null, false]]; else if (I[2] === null) o = [f, [null, false, I[0], I[1]], [null, false, I[0], !I[1]]]; else o = [f, g, h]; return o; }
  function expl(I) { return [I[0] === null ? "наляво няма край — (−∞" : dt(I[0]) + (I[1] ? " влиза — скобата е [" : " не влиза — скобата е ("), I[2] === null ? "надясно няма край — +∞)" : dt(I[2]) + (I[3] ? " влиза — скобата е ]" : " не влиза — скобата е )")]; }
  function stp(I, txt) { var e = expl(I); return [S("Какво става в левия край?", e[0], "≤ и ≥ значат, че числото влиза."), S("А в десния?", e[1], "При безкрайност скобата винаги е кръгла."), S("Запиши.", txt, "")]; }
  // 1. Неравенство → интервал (задача 1 и 3, зад. 5)
  function genTo(lv) { var I = rnd(lv), rev = lv === 2 && Math.random() < 0.4, t = I$(I), q = inq(I), e = expl(I);
    if (rev) return Q("r" + t, "x ∈ " + t, q, wr(I).map(inq), "Квадратна скоба — числото влиза; кръгла — не влиза. " + t + " ⇔ " + q + ".", { ask: "Запиши го с неравенство.", wrong: "Квадратна скоба значи ≤ или ≥, кръгла — < или >.", steps: stp(I, q) });
    return Q("i" + t, q, t, wr(I).map(I$), "Ляв край: " + e[0] + ". Десен край: " + e[1] + ". Интервалът е " + t + ".", { ask: "Запиши решенията с интервал.", wrong: "Провери скобите: влиза ли крайното число? И накъде отиват решенията?", steps: stp(I, t) }); }
  // 2. Фигура → интервал (зад. 2)
  function genFig(lv) { var I = rnd(lv), t = I$(I), q = inq(I), as = lv === 2 && Math.random() < 0.5; return Q("f" + t + as, null, as ? q : t, wr(I).map(as ? inq : I$), "Плътна точка и права стена — числото влиза. Празна точка и извита линия — не влиза. " + (as ? q : t) + ".", { fig: axis(I[0], I[1], I[2], I[3]), ask: as ? "Кое неравенство е изобразено?" : "Кой интервал е изобразен?", wrong: "Плътната точка влиза, празната — не.", steps: stp(I, as ? q : t) }); }
  // 3. Принадлежи ли? (зад. 3 и 4)
  function genIn(lv) { var I = rnd(lv), c = [], add1 = function (x) { x = A.fix(x); if (c.indexOf(x) < 0) c.push(x); }; [I[0], I[2]].forEach(function (e) { if (e === null) return; add1(e); add1(e + 0.1); add1(e - 0.1); }); add1(0); add1(I[0] === null ? I[2] - 20 : I[2] === null ? I[0] + 20 : (I[0] + I[2]) / 2); add1(nz(-12, 12)); c = shuffle(c).slice(0, 7); if (I[0] !== null && c.indexOf(I[0]) < 0) c[0] = I[0]; if (I[2] !== null && c.indexOf(I[2]) < 0) c[1] = I[2]; var ch = c.map(function (x) { return { t: num(x), ok: inI(I, x) }; }), g = ch.filter(function (z) { return z.ok; }); if (!g.length) return genIn(lv); var t = I$(I);
    return { key: "n" + t + c, q: t, ask: "Отбележи всички числа, които принадлежат на интервала.", chips: ch, why: "Интервалът е " + inq(I) + ". В него са: " + g.map(function (z) { return z.t; }).join("; ") + ".", wrong: "Запиши интервала с неравенство и провери всяко число. Внимавай с краищата.", steps: [S("Запиши интервала с неравенство.", inq(I), "Квадратна скоба — краят влиза."), S("Провери краищата.", expl(I).join(";\n"), ""), S("Кои числа влизат?", g.map(function (z) { return z.t; }).join("; "), "")] }; }
  // 4. Реши и запиши с интервал (зад. 6)
  function genSolve(lv) { for (;;) { var o = pick(OPS), a = nz(-6, 6), b = lv === 1 ? pick([0, nz(-9, 9)]) : nz(-12, 12), d = ri(-20, 20), l = X(a, b), rev = Math.random() < 0.35, q = rev ? num(d) + " " + flip(o) + " " + str(l) : str(l) + " " + o + " " + num(d), t = lin(str(l) + " " + o + " " + num(d), l, T(d), o); if (Math.abs(a) === 1 && !b || !nice(t.val, lv === 1 ? 1 : 4) || t.val === 0) continue;
      var up = t.sign === ">" || t.sign === "≥", c = t.sign === "≥" || t.sign === "≤", I = up ? [t.val, c, null, false] : [null, false, t.val, c], v = I$(I), w = wr(I).map(I$), neg = I$(up ? [-t.val, c, null, false] : [null, false, -t.val, c]); w[2] = neg;
      return Q("s" + q, q, v, w, (rev ? q + " ⇔ " : "") + t.why.slice(0, -1) + " ⇔ x ∈ " + v + ".", { ask: "Кой интервал е решението?", wrong: "Реши неравенството. Дели ли с отрицателно число? Влиза ли границата?", steps: (rev ? [S("Прочети го отдясно наляво.", str(l) + " " + o + " " + num(d), "a < b е същото като b > a.")] : []).concat(t.steps.filter(function (z) { return z.f !== "само x от едната страна"; }), [S("Запиши с интервал.", "x ∈ " + v, expl(I).join("; ") + ".")]) }); } }
  // 5. Целите числа в интервала
  function genInt(lv) { var I = rnd(lv, true), lo = Math.ceil(I[0]), hi = Math.floor(I[2]); if (Number.isInteger(I[0]) && !I[1]) lo = I[0] + 1; if (Number.isInteger(I[2]) && !I[3]) hi = I[2] - 1; if (hi - lo < 1) return genInt(lv); var t = I$(I), ls = []; for (var i = lo; i <= hi; i++) ls.push(num(i));
    return { key: "z" + t, fig: axis(I[0], I[1], I[2], I[3]), q: t, ask: "Кое е най-малкото и кое — най-голямото цяло число в интервала? Колко са?", fields: [{ label: "най-малко:", val: lo }, { label: "най-голямо:", val: hi }, { label: "брой:", val: hi - lo + 1 }], check: false, why: "Целите числа са " + ls.join("; ") + " — общо " + ls.length + ".", hints: ["Влизат ли краищата? Гледай скобите.", "Изброй ги едно по едно, не забравяй 0."], steps: [S("Влизат ли краищата?", expl(I).join(";\n"), ""), S("Изброй целите числа.", ls.join("; "), ""), S("Колко са?", String(ls.length), "")] }; }
  var MG = { genTo: genTo, genFig: genFig, genIn: genIn, genSolve: genSolve, genInt: genInt, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 108", title: "Представяне решенията на линейно неравенство с интервали и графика", color: "#7A8F00",
    introRule: "Решенията записваме и с <b>интервал</b>: x > 3 е <b>(3; +∞)</b>, x ≥ 3 е <b>[3; +∞)</b>, x < 1 е <b>(−∞; 1)</b>. <b>Квадратна</b> скоба — числото влиза, <b>кръгла</b> — не влиза. При безкрайност скобата винаги е кръгла. −3 < x < 5 е отвореният интервал (−3; 5), а −3 ≤ x ≤ 5 — затвореният [−3; 5].",
    levels: [["основно", "цели краища"], ["като в учебника", "десетични и дробни краища, обратно записване"]],
    cards: [{ title: "Неравенство и интервал", n: 4, kind: "quiz", gen: "genTo", rule: "≤ и ≥ → квадратна скоба. < и > → кръгла." },
      { title: "Числова ос", n: 3, kind: "quiz", gen: "genFig", rule: "Плътна точка — влиза. Празна — не влиза." },
      { title: "Принадлежи ли?", n: 3, kind: "chips", gen: "genIn", rule: "Провери внимателно краищата." },
      { title: "Реши и запиши", n: 3, kind: "quiz", gen: "genSolve", rule: "Първо реши, после запиши с интервал." },
      { title: "Цели числа в интервал", n: 3, kind: "inputs", gen: "genInt", rule: "Скобите казват дали краят се брои." }],
    printLead: "Реши или запиши с интервал.", print: function (lv) { return printFrom([genTo, genSolve, genInt])(lv); } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
