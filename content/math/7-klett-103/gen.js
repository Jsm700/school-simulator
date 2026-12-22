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
  // Урок 103 „Числови неравенства. Свойства“ (стр. 48–49)
  function sg(a, b) { return Math.abs(a - b) < 1e-9 ? "=" : a > b ? ">" : "<"; }
  function par(t) { return t.charAt(0) === M ? "(" + t + ")" : t; }
  // 1. Сравни числата (зад. 1, задача 1 и 3)
  function genCmp(lv) {
    var k = pick(lv === 1 ? ["dec", "neg", "opp", "dec2", "int"] : ["neg", "frac", "nfrac", "pow", "frac"]), a, b, ta, tb, n = ri(1, 9), d = ri(1, 9), e = ri(1, 9);
    if (k === "int") { a = -ri(1, 15); b = -ri(1, 15); } if (k === "opp") { a = nz(-20, 20); b = -a; }
    if (k === "dec") { a = n + d / 10; b = n * 10 + d; } if (k === "dec2") { a = n + d / 100; b = n + d / 1000; }
    if (k === "neg") { a = -(n + d / 10); b = -(n + d / 10 + e / 100); if (Math.random() < 0.4) b = -(n + d / 100); }
    if (Math.random() < 0.5 && k !== "frac") { var z = a; a = b; b = z; } a = A.fix(a); b = A.fix(b); ta = num(a); tb = num(b);
    if (k === "frac" || k === "nfrac") { var q = pick([2, 4, 5]), p = ri(q + 1, 6 * q); if (p % q === 0) p++; a = p / q; b = A.fix(a + pick([0, 0, 0.25, -0.25, 0.1, -0.1])); ta = p + "/" + q; tb = num(b); if (k === "nfrac") { a = -a; b = -b; ta = M + ta; tb = num(b); } }
    if (k === "pow") { var P = pick([["3²", 9, "2³", 8], ["(−2)³", -8, "(−3)²", 9], ["|−7|", 7, "3", 3], ["−3²", -9, "(−3)²", 9], ["(−1)⁵", -1, "(−1)⁴", 1], ["|−4|", 4, "2²", 4], ["−|−5|", -5, "−4", -4], ["2⁴", 16, "4²", 16], ["(−2)⁴", 16, "−2⁴", -16], ["|−1,5|", 1.5, "−1,5", -1.5]]); ta = P[0]; a = P[1]; tb = P[2]; b = P[3]; }
    if (ta === tb) return genCmp(lv); var s = sg(a, b), D = A.fix(a - b), va = num(a), vb = num(b), pre = k === "pow" || /frac/.test(k) ? [S("Пресметни ги като десетични числа.", ta + " = " + va + (tb !== vb ? ",  " + tb + " = " + vb : ""), "")] : [];
    return Q("c" + ta + "|" + tb, "Сравни " + ta + " и " + tb + ".", ta + " " + s + " " + tb, ["<", "=", ">"].map(function (o) { return ta + " " + o + " " + tb; }), "Разликата е " + va + " " + M + " " + par(vb) + " = " + num(D) + (D === 0 ? " — числата са равни." : D > 0 ? " > 0 ⇒ първото е по-голямо." : " < 0 ⇒ първото е по-малко."),
      { ask: "Кой знак е верен?", wrong: "Извади второто от първото. Каква е разликата — положителна или отрицателна?", steps: pre.concat([S("Колко е разликата им?", va + " " + M + " " + par(vb) + " = " + num(D), "Ако a − b > 0, то a > b. Ако a − b < 0, то a < b."), S("Какъв е изводът?", ta + " " + s + " " + tb, a < 0 && b < 0 ? "От две отрицателни числа по-голямо е по-близкото до 0." : "")]) });
  }
  // 2. Сравни изразите (задача 2, зад. 2)
  function genExpr(lv) {
    var k = pick(lv === 1 ? ["br", "same"] : ["br", "swap", "half"]), a, b, c, d, A1, B1, va, vb, w;
    if (k === "br") { c = pick([2, 4, 5]); b = c * ri(1, 4); a = b + ri(1, 9); A1 = a + " " + M + " " + b + " : " + c; B1 = "(" + a + " " + M + " " + b + ") : " + c; va = a - b / c; vb = (a - b) / c; w = "Първо деленето, после изваждането. При B — първо скобите."; }
    if (k === "same") { a = ri(3, 9); b = ri(3, 9); c = ri(11, 40); d = c + nz(-9, 30); if (d < 1) return genExpr(lv); A1 = a + " · " + b + " " + M + " " + c; B1 = a + " · " + b + " " + M + " " + d; va = a * b - c; vb = a * b - d; w = "Изваждаме от едно и също число: колкото повече вадим, толкова по-малко остава."; }
    if (k === "swap") { a = ri(20, 40); b = ri(10, 19); c = ri(11, 99) / 10; A1 = a + " + " + b + " " + M + " " + num(c); B1 = a + " " + M + " " + b + " + " + num(c); va = a + b - c; vb = a - b + c; w = ""; }
    if (k === "half") { a = ri(5, 14); b = pick([0.5, 1.5, 2.5]); c = ri(5, 25); d = ri(5, 16); var e = pick([0.7, 0.6, 0.8]); A1 = a + " · " + num(b) + " " + M + " " + c; B1 = d + " · " + num(e) + " " + M + " " + ri(5, 12); vb = A.fix(d * e - +B1.split(M + " ")[1]); va = A.fix(a * b - c); w = ""; }
    va = A.fix(va); vb = A.fix(vb); var s = sg(va, vb);
    return Q(A1 + "|" + B1, "A = " + A1 + "\nB = " + B1, "A " + s + " B", ["A < B", "A = B", "A > B"], "A = " + num(va) + ", B = " + num(vb) + " ⇒ A " + s + " B.", { ask: "Сравни A и B.", wrong: "Пресметни двата израза. Внимавай с реда на действията.",
      steps: [S("Колко е A?", "A = " + A1 + " = " + num(va), w), S("Колко е B?", "B = " + B1 + " = " + num(vb), ""), S("Сравни ги.", "A " + M + " B = " + num(A.fix(va - vb)) + " ⇒ A " + s + " B", "")] });
  }
  // 3. Запиши с неравенство (зад. 4)
  function genWrite(lv) {
    var W = [["по-големи от", ">"], ["по-малки от", "<"], ["по-големи или равни на", "≥"], ["по-малки или равни на", "≤"], ["не по-малки от", "≥"], ["не по-големи от", "≤"]].concat(lv === 2 ? [["поне", "≥", 1], ["най-много", "≤", 1], ["не по-малки от", "≥"], ["не по-големи от", "≤"]] : []), w = pick(W), v = pick(["a", "b", "c", "m", "n", "x"]), c = nz(-20, 60) / (lv === 2 ? 10 : 1), C = num(c);
    var q = "Числата " + v + ", които са " + w[0] + " " + C + ".", ans = v + " " + w[1] + " " + C, ex = { "≥": "Самото " + C + " влиза, и всичко по-голямо: ", "≤": "Самото " + C + " влиза, и всичко по-малко: ", ">": C + " не влиза, само по-големите: ", "<": C + " не влиза, само по-малките: " }[w[1]] + ans + ".";
    return Q("w" + q, q, ans, shuffle(OPS.filter(function (o) { return o !== w[1]; }).map(function (o) { return v + " " + o + " " + C; })), ex, { ask: "Запиши с неравенство.", wrong: "Влиза ли самото число " + C + "? А по-малките от него?", steps: [S("Влиза ли самото число " + C + "?", w[1] === "≥" || w[1] === "≤" ? "да ⇒ знакът е ≥ или ≤" : "не ⇒ знакът е > или <", "„Не по-малко“ значи по-голямо или равно. „Не по-голямо“ — по-малко или равно."), S("По-големите или по-малките числа търсим?", ans, "")] });
  }
  // 4. Ако a > b… (задача 4, зад. 5 и 7)
  function genRel(lv) {
    var gt = Math.random() < 0.5, rel = gt ? "a > b" : "a < b";
    if (lv === 2 && Math.random() < 0.5) {
      var V = pick([["(−5,2)⁴", 1], ["−3²", -1], ["(1 − 9)³", -1], ["|−6|", 1], ["(−2)³", -1], ["(−7)²", 1], ["−|−4|", -1], ["0", 0], ["(3 − 5)²", 1], ["2 − 3²", -1], ["(−1)⁷", -1], ["−(−5)", 1]]), can = gt ? V[1] > 0 : V[1] < 0, sgT = V[1] > 0 ? "положително" : V[1] < 0 ? "отрицателно" : "нула";
      return Q("d" + rel + V[0], "Нека " + rel + ".", can ? "да, може" : "не, не може", ["да, може", "не, не може", "само ако a = 0"], "Щом " + rel + ", разликата a − b е " + (gt ? "положителна" : "отрицателна") + ". Числото " + V[0] + " е " + sgT + " ⇒ " + (can ? "може." : "не може."), { ask: "Може ли разликата a − b да е равна на " + V[0] + "?", wrong: "Какъв знак има a − b? А числото " + V[0] + "?", steps: [S("Какъв знак има a − b?", gt ? "a − b > 0" : "a − b < 0", "Защото " + rel + "."), S("Какъв знак има " + V[0] + "?", sgT, "Четна степен — положително. Нечетна степен на отрицателно — отрицателно."), S("Какъв е изводът?", can ? "може" : "не може", "")] });
    }
    var p = pick([0, 0, ri(1, 9), -ri(1, 9)]), r = pick([0, ri(1, 9), -ri(1, 9)]); if (lv === 1) { if (p) r = 0; } if (p === r) return genRel(lv); if (lv === 2) { p = A.fix(p / pick([1, 10])); r = A.fix(r / pick([1, 10])); }
    var l = "a" + (p ? sgn(p) + num(Math.abs(p)) : ""), R0 = "b" + (r ? sgn(r) + num(Math.abs(r)) : ""), d = p - r, s = gt ? (d >= 0 ? ">" : "?") : (d <= 0 ? "<" : "?"), non = "не може да се каже", ans = s === "?" ? non : l + " " + s + " " + R0, up = gt;
    var ex = s === "?" ? "Например при " + (gt ? "a = b + " : "a = b − ") + num(A.fix(Math.abs(d) / 2)) + " и при " + (gt ? "a = b + " : "a = b − ") + num(A.fix(Math.abs(d) * 2)) + " отговорите са различни." : [p ? (p > 0 ? l + " > a" : l + " < a") : "", rel, r ? (r > 0 ? "b < " + R0 : "b > " + R0) : ""].filter(Boolean).join(", ") + " ⇒ " + ans + ".";
    return Q("r" + rel + l + R0, "Нека " + rel + ".", ans, [l + " > " + R0, l + " < " + R0, non], ex, { ask: "Сравни " + l + " и " + R0 + ".", wrong: "Подреди ги на числовата ос. Сигурно ли е кое е по-надясно?", steps: [S("Как са " + (p ? l + " и a" : "a и b") + "?", p ? (p > 0 ? l + " > a" : l + " < a") : rel, ""), S("Как са " + (r ? "b и " + R0 : "a и b") + "?", r ? (r > 0 ? "b < " + R0 : "b > " + R0) : rel, ""), S("Какво следва?", ans, s === "?" ? "Неравенствата сочат в различни посоки. " + ex : "Ако a > b и b > c, то a > c.")] });
  }
  // 5. Цели числа (задача 5 и 6, зад. 6)
  function genInt(lv) {
    var k = pick(["neg", "pos", "non"]), c = ri(3, 12) + (lv === 2 ? pick([0.5, 0.2, 0.7]) : 0), st = lv === 1 ? pick([true, false]) : Math.random() < 0.5, o, lo, hi, w;
    if (k === "neg") { o = st ? ">" : "≥"; lo = Number.isInteger(c) ? (st ? -c + 1 : -c) : -Math.floor(c); hi = -1; w = "отрицателни"; c = -c; } else { o = st ? "<" : "≤"; hi = Number.isInteger(c) ? (st ? c - 1 : c) : Math.floor(c); lo = k === "pos" ? 1 : 0; w = k === "pos" ? "положителни" : "неотрицателни"; }
    var q = "Цели " + w + " числа, за които x " + o + " " + num(c) + ".", list = []; for (var i = lo; i <= hi; i++) list.push(num(i)); var L1 = list.length > 6 ? list.slice(0, 2).join("; ") + "; …; " + list[list.length - 1] : list.join("; ");
    return { key: q, q: q, ask: "Намери най-малкото, най-голямото и колко са.", fields: [{ label: "най-малко:", val: lo }, { label: "най-голямо:", val: hi }, { label: "брой:", val: hi - lo + 1 }], check: false, why: "Числата са " + L1 + " — общо " + (hi - lo + 1) + ".", hints: ["Начертай числовата ос. Влиза ли " + num(c) + "?", k === "non" ? "Неотрицателни — това са 0 и положителните." : k === "neg" ? "Най-голямото цяло отрицателно число е −1." : "Най-малкото цяло положително число е 1."],
      steps: [S("Влиза ли " + num(c) + "?", Number.isInteger(c) ? (st ? "не — неравенството е строго" : "да — неравенството е нестрого") : "не — не е цяло число", ""), S(k === "neg" ? "Кое е най-голямото цяло отрицателно?" : "От кое число почваме?", k === "neg" ? "−1" : String(lo), k === "non" ? "0 не е отрицателно — влиза." : ""), S("Изброй ги.", L1 + "\nобщо " + (hi - lo + 1), "")] };
  }
  var MG = { genCmp: genCmp, genExpr: genExpr, genWrite: genWrite, genRel: genRel, genInt: genInt, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 103", title: "Числови неравенства. Свойства", color: "#7A8F00",
    introRule: "Сравняваме числа по <b>разликата</b>: ако a − b > 0, то <b>a > b</b>; ако a − b < 0, то <b>a < b</b>. <b>Основно свойство:</b> ако a > b и b > c, то a > c. Знаците > и < са <b>строги</b>, а ≥ и ≤ — <b>нестроги</b>: при тях влиза и самото число.",
    levels: [["основно", "цели и десетични числа"], ["като в учебника", "дроби, степени, модул, знак на разликата"]],
    cards: [{ title: "Сравни числата", n: 4, kind: "quiz", gen: "genCmp", rule: "По-голямо е числото, което е по-надясно на числовата ос." },
      { title: "Сравни изразите", n: 3, kind: "quiz", gen: "genExpr", rule: "Първо скобите, после · и :, накрая + и −." },
      { title: "Запиши с неравенство", n: 4, kind: "quiz", gen: "genWrite", rule: "„Не по-малко от“ = ≥. „Не по-голямо от“ = ≤." },
      { title: "Ако знаем a и b", n: 3, kind: "quiz", gen: "genRel", rule: "Свържи неравенствата в една посока. Ако не се свързват — не може да се каже." },
      { title: "Цели числа", n: 3, kind: "inputs", gen: "genInt", rule: "Влиза ли границата? Къде спираме?" }],
    printLead: "Сравни или намери търсеното.", print: printFrom([genCmp, genExpr, genWrite, genRel, genInt]) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
