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
  // Урок 106 „Линейно неравенство с едно неизвестно“ (стр. 54–55)
  var MUL = function (k, p) { return (k === 1 ? "" : k) + "(" + str(p) + ")"; };
  function fits(t, d) { return !t.all && !t.none && nice(t.val, d) && Math.abs(t.val) <= 25; }
  // 1. Без скоби (зад. 1 б, в; задача 1 а)
  function genLin(lv) {
    for (;;) { var o = pick(OPS), a = nz(-9, 9), b = nz(-20, 20), c = lv === 1 ? 0 : ri(-6, 6), d = ri(-20, 20), l = X(a, b), r = X(c, d), rev = Math.random() < 0.3, q = (a < 0 || rev ? num(b) + sgn(a) + (Math.abs(a) === 1 ? "" : Math.abs(a)) + "x" : str(l)) + " " + o + " " + str(r), t = lin(q, l, r, o); if (a !== c && fits(t, lv === 1 ? 1 : 9) && !(lv === 2 && Number.isInteger(t.val) && Math.random() < 0.5)) { t.steps = t.steps.filter(function (s) { return s.f !== str(l) + " " + o + " " + str(r); }); if (t.steps.length < 2) t.steps.unshift(S("Какво искаме да получим?", "само x от едната страна", "Решенията се записват като x > a, x < a, x ≥ a или x ≤ a.")); t.why = t.why.replace(" ⇔ " + str(l) + " " + o + " " + str(r) + " ⇔", " ⇔"); return t; } }
  }
  // 2. Със скоби (зад. 1, задача 2 а и 4 а)
  function genBr(lv) {
    for (;;) { var o = pick(OPS), p = ri(2, 6), a = nz(-7, 7), r = ri(2, 5), b = nz(-7, 7), c = ri(-15, 15), t, l, R1, q;
      if (Math.random() < 0.5) { l = sc(X(1, a), p); R1 = sc(X(Math.random() < 0.5 ? -1 : 1, b), r); q = MUL(p, X(1, a)) + " " + o + " " + r + "(" + (co(R1, 1) < 0 ? num(b) + " " + M + " x" : lt(1, b)) + ")"; }
      else { var m = lv === 2 ? ri(1, 3) : 1; l = sub(sc(X(m, a), p), sc(X(1, b), r)); R1 = T(c); q = MUL(p, X(m, a)) + " " + M + " " + MUL(r, X(1, b)) + " " + o + " " + num(c); }
      if (!co(sub(l, R1), 1)) continue; t = lin(q, l, R1, o); if (fits(t, lv === 1 ? 1 : 7)) return t; }
  }
  // 3. С дроби (задача 2 б и 4 б, зад. 1 ж–к)
  function genFr(lv) {
    for (;;) { var o = pick(OPS), pq0 = pick([[2, 3], [3, 2], [2, 4], [4, 2], [3, 6], [2, 5], [3, 4], [5, 2]]), p = pq0[0], r = pq0[1], m = p * r / L.gcd(p, r), a = lv === 1 ? 1 : ri(1, 3), b = nz(-7, 7), c = lv === 1 ? 1 : ri(1, 4), d = nz(-7, 7), e = lv === 1 ? ri(-3, 3) : ri(-3, 5), pl = lv === 1 && Math.random() < 0.6, s = pl ? 1 : -1;
      var q = "(" + lt(a, b) + ")/" + p + (pl ? " + " : " " + M + " ") + "(" + lt(c, d) + ")/" + r + " " + o + " " + num(e), l = add(sc(X(a, b), m / p), sc(X(c, d), s * m / r)), mid = MUL(m / p, X(a, b)) + (pl ? " + " : " " + M + " ") + MUL(m / r, X(c, d)) + " " + o + " " + num(m * e); if (!co(l, 1)) continue;
      var t = lin(q, l, T(m * e), o, { pre: [S("С кое число да умножим, за да махнем знаменателите?", mid, "Умножаваме двете страни с " + m + " — общото кратно на " + p + " и " + r + ". Положително е, знакът остава.")] }); t.hints.unshift("Умножи двете страни с " + m + "."); if (fits(t, lv === 1 ? 2 : 7)) return t; }
  }
  // 4. Всяко число или няма решение (задача 1 б, в; 3; зад. 3 и 4)
  function genSpec(lv) {
    var o = pick(OPS), k = ri(2, 6), a = nz(-6, 6), b = nz(-15, 15), m = pick(lv === 1 ? [0, 1, 1, 3] : [1, 2, 2, 4, 3]), t;
    if (m === 0) { var c = ri(-6, 6), d = ri(-6, 6); if (c === d) d++; return lin((c ? "x" + sgn(c) + Math.abs(c) : "x") + " " + o + " " + (d ? "x" + sgn(d) + Math.abs(d) : "x"), X(1, c), X(1, d), o); }
    if (m === 1) return lin(MUL(k, X(1, a)) + " " + o + " " + lt(k, b), sc(X(1, a), k), X(k, b), o);
    if (m === 2) return lin("(x" + sgn(a) + Math.abs(a) + ")² " + o + " x(x" + sgn(a) + 2 * Math.abs(a) + ")" + sgn(b) + Math.abs(b), add(T(1, "x2"), X(2 * a, a * a)), add(T(1, "x2"), X(2 * a, b)), o);
    if (m === 4) return spec4(ri(2, 4), k, a, b, o);
    for (;;) { t = genBr(1); if (t.val) return t; }
  }
  function spec4(n, k, a, b, o) { var e = nz(-4, 4); return lin(n + "(" + lt(k, a) + ") " + o + " " + k + "(" + lt(n, e) + ")" + sgn(b) + Math.abs(b), sc(X(k, a), n), add(sc(X(n, e), k), T(b)), o); }
  // 5. Хвани грешката
  function genCatch(lv) {
    for (;;) { var o = pick(OPS), a = ri(2, 6), b = nz(-6, 6), c = ri(2, 7), d = nz(-6, 6), e = lv === 1 ? 0 : ri(-9, 9), K = a - c, C = a * b - c * d, kind = pick(["br", "mv", "fl", "fl"]); if (!K || !C || Math.abs(K) === 1) continue;
      var ln = function (ks, cs, N, sg2) { return [MUL(a, X(1, b)) + " " + M + " " + MUL(c, X(1, d)) + " " + o + " " + num(e), "⇔ " + a + "x" + sgn(a * b) + Math.abs(a * b) + " " + M + " " + c + "x" + sgn(ks) + Math.abs(ks) + " " + o + " " + num(e), "⇔ " + str(X(K, cs)) + " " + o + " " + num(e), "⇔ " + cx(K) + " " + o + " " + num(N), "⇔ x " + sg2 + " " + dt(N / K)]; };
      var so = K < 0 ? flip(o) : o, good = ln(-c * d, C, e - C, so), bad, ls, why;
      if (kind === "br") { var C2 = a * b + c * d; if (!C2) continue; ls = ln(c * d, C2, e - C2, so); bad = 1; why = "Минусът пред скобата се отнася и за втория член: " + M + c + " · " + (d < 0 ? "(" + num(d) + ")" : d) + " = " + num(-c * d) + "."; if (!nice((e - C2) / K, 7)) continue; }
      if (kind === "mv") { ls = ln(-c * d, C, e + C, so); bad = 3; why = num(C) + " се прехвърля с противоположен знак: " + cx(K) + " " + o + " " + num(e - C) + "."; if (!nice((e + C) / K, 7)) continue; }
      if (kind === "fl") { ls = ln(-c * d, C, e - C, flip(so)); bad = 4; why = K < 0 ? "Делим с " + num(K) + " — отрицателно число, знакът трябва да се обърне." : "Делим с " + K + " — положително число, знакът не се обръща."; }
      if (!nice((e - C) / K, 7)) continue;
      return { key: ls.join("|"), lines: ls, bad: bad, why: "Ред " + (bad + 1) + " е грешен. " + why + " Верният ред е: " + good[bad].slice(2) + ".", steps: [S("Разкрий скобите.", good[1].slice(2), "Пази знаците при минус пред скоба."), S("Направи приведение.", good[2].slice(2), ""), S("Прехвърли числото.", good[3].slice(2), "С противоположен знак."), S("Раздели на " + num(K) + ".", good[4].slice(2), K < 0 ? "Отрицателно число — знакът се обръща." : "Положително число — знакът остава."), S("Къде е разликата?", "Ред " + (bad + 1), why)] }; }
  }
  var MG = { genLin: genLin, genBr: genBr, genFr: genFr, genSpec: genSpec, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 106", title: "Линейно неравенство с едно неизвестно", color: "#7A8F00",
    introRule: "Свеждаме до вида <b>ax > b</b>. При <b>a > 0</b> делим и знакът остава. При <b>a < 0</b> делим и <b>обръщаме знака</b>. При <b>a = 0</b> x изчезва: остава 0 > b. Ако е вярно — <b>всяко число</b> е решение, ако не е — <b>няма решение</b>. Дроби махаме, като умножим с общото кратно.",
    levels: [["основно", "цели граници"], ["като в учебника", "дробни граници, скоби, формули"]],
    cards: [{ title: "Без скоби", n: 4, kind: "ineq", gen: "genLin", rule: "x вляво, числата вдясно. После дели." },
      { title: "Със скоби", n: 3, kind: "ineq", gen: "genBr", rule: "Минус пред скоба сменя знаците на всички членове вътре." },
      { title: "С дроби", n: 3, kind: "ineq", gen: "genFr", rule: "Умножи двете страни с общото кратно на знаменателите." },
      { title: "Всяко число или нито едно", n: 4, kind: "ineq", gen: "genSpec", rule: "Ако x изчезне, провери вярно ли е останалото." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Скоби, прехвърляне, делене — къде е сгрешено?" }],
    printLead: "Реши неравенствата.", print: printFrom([genLin, genBr, genFr, genSpec]) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
