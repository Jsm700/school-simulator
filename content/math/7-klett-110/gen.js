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
  function cx(k) { return k === 1 ? "x" : k === -1 ? M + "x" : dt(k) + "x"; }
  function dt(v) { return Math.abs(v * 100 - Math.round(v * 100)) < 1e-9 ? num(A.fix(v)) : rtext(v); }   // 8,5, но −3/7
  function solT(s) { return s.all ? "x е всяко число" : s.none ? "няма решение" : (s.v || "x") + " " + s.sign + " " + dt(s.val); }
  function sol(K, o, N) { K = A.fix(K); N = A.fix(N); if (K === 0) return holds(0, o, N) ? { all: true } : { none: true }; return { sign: K < 0 ? flip(o) : o, val: N / K }; }
  function nice(v, d) { for (var q = 1; q <= (d || 1); q++) if (Math.abs(v * q - Math.round(v * q)) < 1e-9) return true; return false; }
  // opt.pre — готови първи стъпки; opt.ask, opt.key
  function lin(q, l, r, o, opt) {
    opt = opt || {}; var D = sub(l, r), K = A.fix(co(D, 1)), N = A.fix(-co(D, 0)), s = sol(K, o, N), st = (opt.pre || []).slice(), ch = [q], e = str(l) + " " + o + " " + str(r); st.forEach(function (z) { ch.push(z.f); });
    if (co(D, 2)) throw new Error("x² " + q);
    if (e !== q) { st.push(S(/²|³/.test(q) ? "Приложи формулите и разкрий скобите." : "Разкрий скобите и направи приведение.", e, "Замяна с тъждествено равен израз.")); ch.push(e); }
    var g = (K === 0 ? "0 · x" : cx(K)) + " " + o + " " + dt(N); if (g !== e && g !== q) { st.push(S("Прехвърли членовете с x вляво, числата — вдясно.", g, "При прехвърляне всеки член сменя знака си.")); ch.push(g); }
    if (K === 0) st.push(S("Вярно ли е 0 " + o + " " + dt(N) + "?", s.all ? "да ⇒ всяко число е решение" : "не ⇒ няма решение", "0 · x = 0 за всяко x."));
    else if (K !== 1) st.push(S("Раздели двете страни на " + dt(K) + ". Какво става със знака?", solT(s), K < 0 ? "Делим с отрицателно число — знакът на неравенството се обръща." : "Делим с положително число — знакът остава същият."));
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
  // Урок 110 „Неравенства, свеждащи се до линейни“ (стр. 60–61)
  function b1(a) { return a ? "(x" + sgn(a) + Math.abs(a) + ")" : "x"; }
  function ok(t, d) { return t.all || t.none || nice(t.val, d) && Math.abs(t.val) <= 25; }
  // 1. С формулите (задача 1 и 2, зад. 1)
  function genForm(lv, frac) {
    for (;;) { var o = pick(OPS), a = nz(-6, 6), b = nz(-6, 6), c = ri(-12, 12), d = nz(-6, 6), k = pick(lv === 1 ? [0, 1] : [0, 1, 2, 3, 4]), l, r, q, X2 = T(1, "x2"), t, tail = c ? sgn(c) + Math.abs(c) : "";
      if (k === 0) { if (a === b) continue; l = add(X2, X(2 * a, a * a)); r = add(X2, X(2 * b, b * b + c)); q = b1(a) + "² " + o + " " + b1(b) + "²" + tail; }
      if (k === 1) { a = Math.abs(a); l = add(X2, T(-a * a)); r = add(X2, X(2 * b, b * b)); q = "(x " + M + " " + a + ")(x + " + a + ") " + o + " " + b1(b) + "²"; }
      if (k === 2) { if (a === d) continue; l = add(X2, X(a + d, a * d)); r = add(X2, X(2 * b, b * b)); q = b1(a) + b1(d) + " " + o + " " + b1(b) + "²"; }
      if (k === 3) { a = Math.abs(a); l = X(2 * b, b * b + a * a); r = T(c); q = b1(b) + "² " + M + " (x " + M + " " + a + ")(x + " + a + ") " + o + " " + num(c); }
      if (k === 4) { if (Math.random() < 0.5) continue; l = T(a * a); r = T(c + 10); q = b1(a) + "² " + M + " x" + b1(2 * a) + " " + o + " " + num(c + 10); }
      t = lin(q, l, r, o); if (ok(t, frac || (lv === 1 ? 2 : 4)) && !(lv === 1 && (t.all || t.none))) return t; }
  }
  // 2. Остава x² (задача 3)
  function genSq(lv) {
    if (lv === 1 && Math.random() < 0.34) return genForm(1);
    var o = pick(OPS), a = ri(2, 7), n, q, s1, R0, pos = o === ">" || o === "≥", rest;
    if (Math.random() < 0.5) { rest = -ri(1, 12); var c = rest - a * a + 1; q = "1 " + M + " (" + a + " " + M + " x)(x + " + a + ") " + o + " " + num(c); s1 = "1 " + M + " (" + a * a + " " + M + " x²) " + o + " " + num(c); R0 = "x² " + o + " " + num(rest); }
    else { a = nz(-5, 5); n = ri(1, 9); rest = -n - a * a; q = str(X(2 * a, -n)) + " " + flip(o) + " " + b1(a) + "²"; s1 = str(X(2 * a, -n)) + " " + flip(o) + " x²" + sgn(2 * a) + 2 * Math.abs(a) + "x + " + a * a; R0 = "x² " + o + " " + num(rest); }
    return { key: q, q: q, ask: "Реши неравенството.", all: pos || undefined, none: pos ? undefined : true, why: q + " ⇔ " + s1 + " ⇔ " + R0 + ". Квадратът на всяко число е ≥ 0 ⇒ " + (pos ? "x е всяко число." : "няма решение."), hints: ["Приложи формулата и направи приведение.", "Остава x². Може ли да е отрицателно?"],
      steps: [S("Приложи формулата.", s1, ""), S("Остави x² от едната страна.", R0, "Членовете с x се съкращават."), S("Възможно ли е?", pos ? "винаги ⇒ x е всяко число" : "никога ⇒ няма решение", "x² ≥ 0 за всяко x, а " + num(rest) + " е отрицателно.")] };
  }
  // 3. Произведение (задача 4, зад. 2)
  function genProd(lv) {
    var o = pick(OPS), p = ri(1, 9), q0 = nz(-9, 9), k = pick(lv === 1 ? [0, 0, 1] : [1, 2, 3, 4]), F1, F2, sg1 = 1, l2, a = 1, b = -q0;
    F1 = "(x² + " + p + ")"; F2 = "(" + lt(1, -q0) + ")";
    if (k === 1) { a = -1; b = Math.abs(q0); F2 = "(" + b + " " + M + " x)"; } if (k === 2) { sg1 = -1; F1 = "(" + M + pick([2, 3, 4]) + "x² " + M + " " + p + ")"; } if (k === 3) { a = ri(2, 5); b = nz(-9, 9); F1 = "(x⁴ + " + p + ")"; F2 = "(" + lt(a, b) + ")"; } if (k === 4) { a = ri(2, 4); b = nz(-9, 9); sg1 = -1; F1 = "(" + M + "x² " + M + " " + p + ")"; F2 = "(" + lt(a, b) + ")"; }
    if (!nice(b / a, 5)) return genProd(lv);
    var q = (Math.random() < 0.6 ? F1 + F2 : F2 + F1) + " " + o + " 0", o2 = sg1 < 0 ? flip(o) : o, t = lin(F2.slice(1, -1) + " " + o2 + " 0", X(a, b), [], o2), s0 = [S("Какъв знак има " + F1 + "?", sg1 > 0 ? "винаги положителен" : "винаги отрицателен", "Четната степен на всяко число е ≥ 0."), S("Какво следва за другия множител?", F2.slice(1, -1) + " " + o2 + " 0", sg1 > 0 ? "Делим с положително число — знакът остава." : "Делим с отрицателно число — знакът се обръща.")];
    t.key = t.iq = t.q = q; t.steps = s0.concat(t.steps.filter(function (z) { return z.f !== "само x от едната страна"; })); t.why = F1 + (sg1 > 0 ? " > 0" : " < 0") + " за всяко x ⇒ " + t.why; t.hints = ["Какъв знак има " + F1 + "?", sg1 > 0 ? "Раздели на него — знакът остава." : "Раздели на него — знакът се обръща."]; return t;
  }
  // 4. Цели решения (зад. 3–6)
  function genWhole(lv) {
    for (;;) { var t = genForm(lv === 1 ? 1 : pick([1, 2]), 6); if (t.all || t.none) continue; var up = t.sign === "<" || t.sign === "≤", incl = t.sign === "≤" || t.sign === "≥", v = t.val, I = Number.isInteger(v), e = up ? (I && !incl ? v - 1 : Math.floor(v)) : (I && !incl ? v + 1 : Math.ceil(v)), sum = null, ls = [], i;
      if (lv === 2 && Math.random() < 0.6) { if (up && e >= 2 && e <= 9) { for (i = 1; i <= e; i++) ls.push(i); } else if (!up && e <= -2 && e >= -9) { for (i = e; i <= -1; i++) ls.push(i); } else continue; sum = ls.reduce(function (x, y) { return x + y; }, 0); }
      var name = up ? "най-голямото цяло" : "най-малкото цяло", li = ls.map(num).join("; "), base = t.why.slice(0, -1) + ". ", st = t.steps.slice(), brd = I ? (incl ? num(v) + " влиза." : num(v) + " не влиза.") : "Границата не е цяло число.";
      if (sum === null) return { key: "w" + t.q, q: t.q, ask: "Намери " + name + " число, което е решение.", fields: [{ label: "x =", val: e }], check: false, noEqCheck: true, why: base + brd + " Търсеното число е " + num(e) + ".", hints: t.hints.concat([up ? "Кое е най-голямото цяло преди границата?" : "Кое е най-малкото цяло след границата?"]), steps: st.concat([S("Влиза ли границата?", brd, ""), S("Кое е търсеното число?", num(e), "")]) };
      return { key: "s" + t.q, q: t.q, ask: "Намери сбора на всички " + (up ? "естествени числа" : "цели отрицателни числа") + ", които са решения.", fields: [{ label: "=", val: sum }], check: false, noEqCheck: true, why: base + "Числата са " + li + ". Сборът е " + num(sum) + ".", hints: t.hints.concat([up ? "Естествените числа почват от 1." : "Най-голямото цяло отрицателно е −1."]), steps: st.concat([S("Кои " + (up ? "естествени" : "цели отрицателни") + " числа са решения?", li, brd), S("Колко е сборът?", num(sum), "")]) }; }
  }
  // 5. С параметър (задачи 5–7, зад. 7, 8, 10)
  function genPar(lv) {
    var o = pick(OPS), k = ri(2, 6), x0 = nz(-6, 6), c = nz(-9, 9), m = pick(lv === 1 ? [0, 0, 1] : [0, 1, 2, 2]), t, v, txt, iq;
    if (m === 0) { v = "b"; iq = num(k * x0) + " + b " + o + " 0"; t = lin(iq.replace("b", "x"), X(1, k * x0), [], o); txt = "Числото " + num(x0) + " е решение на неравенството " + k + "x + b " + o + " 0."; t.steps = [S("Замести x с " + num(x0) + ".", k + " · " + (x0 < 0 ? "(" + num(x0) + ")" : x0) + " + b " + o + " 0", "Решение значи: заместено, дава вярно неравенство."), S("Реши спрямо b.", iq + " ⇔ b " + o + " " + num(-k * x0), "")]; }
    if (m === 1) { v = "a"; if (Math.abs(x0) === 1) x0 *= 2; iq = num(x0) + "a" + sgn(c) + Math.abs(c) + " " + o + " 0"; t = lin(iq.replace("a", "x"), X(x0, c), [], o); if (!nice(t.val, 6)) return genPar(lv); txt = "Числото " + num(x0) + " е решение на неравенството ax" + sgn(c) + Math.abs(c) + " " + o + " 0."; t.steps = [S("Замести x с " + num(x0) + ".", iq, "Решение значи: заместено, дава вярно неравенство."), S("Прехвърли числото.", num(x0) + "a " + o + " " + num(-c), ""), S("Раздели на " + num(x0) + ".", "a " + t.sign + " " + dt(t.val), x0 < 0 ? "Отрицателно число — знакът се обръща." : "Положително число — знакът остава.")]; }
    if (m === 2) { v = "b"; o = pick([">", "<"]); iq = M + "b/" + k + " " + o + " " + num(x0); t = lin(M + "x/" + k + " " + o + " " + num(x0), X(-1 / k, 0), T(x0), o); t.val = -k * x0; t.sign = flip(o); txt = "Решението на уравнението " + k + "x + b = 0 е " + (o === ">" ? "по-голямо" : "по-малко") + " от " + num(x0) + "."; t.steps = [S("Колко е решението на уравнението?", "x = " + M + "b/" + k, k + "x = −b."), S("Какво неравенство получаваме?", iq, "По условие."), S("Умножи двете страни с " + num(-k) + ".", "b " + t.sign + " " + num(t.val), "Отрицателно число — знакът се обръща.")]; }
    t.key = txt; t.v = v; t.iq = iq; t.prob = txt; t.q = null; t.ask = "За кои стойности на " + v + "?"; t.why = (m === 2 ? "Решението е x = " + M + "b/" + k + ". " : "") + iq + " ⇔ " + v + " " + t.sign + " " + dt(t.val) + "."; t.hints = m === 2 ? ["Реши уравнението: изрази x чрез b.", "Умножаваш с отрицателно число — обърни знака."] : ["Замести x с " + num(x0) + ".", "Получава се неравенство за " + v + "."]; t.noSpecial = true; return t;
  }
  var MG = { genForm: genForm, genSq: genSq, genProd: genProd, genWhole: genWhole, genPar: genPar, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 110", title: "Неравенства, свеждащи се до линейни", color: "#7A8F00",
    introRule: "Прилагаме формулите и разкриваме скобите. Често <b>x² се съкращава</b> и остава линейно неравенство. Ако остане само x², помни: <b>x² ≥ 0 винаги</b>. Затова x² + 9 ≥ 0 е вярно за всяко x, а x² + 2 < 0 няма решение. Множител като <b>x² + 5</b> е винаги положителен — делим на него и знакът остава.",
    levels: [["основно", "едно действие, прости граници"], ["като в учебника", "отрицателен множител, сбор на решения, параметър"]],
    cards: [{ title: "С формулите", n: 3, kind: "ineq", gen: "genForm", rule: "Разкрий скобите — x² се съкращава." },
      { title: "Когато остане x²", n: 3, kind: "ineq", gen: "genSq", rule: "Квадратът никога не е отрицателен." },
      { title: "Произведение", n: 3, kind: "ineq", gen: "genProd", rule: "Единият множител има постоянен знак. Раздели на него." },
      { title: "Цели решения", n: 3, kind: "inputs", gen: "genWhole", rule: "Реши неравенството, после виж целите числа до границата." },
      { title: "Намери коефициента", n: 3, kind: "ineq", gen: "genPar", rule: "Замести известната стойност — получава се неравенство за коефициента." }],
    printLead: "Реши задачите.", print: printFrom([genForm, genSq, genProd, genWhole, genPar]) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
