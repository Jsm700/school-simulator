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
  // Урок 138 „Уравнения“ — годишен преговор (стр. 106–107)
  function b1(a, k) { return "(" + lt(k || 1, a) + ")"; }
  function lcm(a, b) { return a * b / L.gcd(a, b); }
  function FX(i, v) { return { label: "x" + (i === null ? "" : "₁₂₃₄".charAt(i)) + " =", val: v }; }
  function roots(vs) { vs = vs.slice().sort(function (a, b) { return a - b; }); return vs.map(function (v, i) { return "x" + "₁₂₃₄".charAt(i) + " = " + dt(v); }).join(", "); }
  // член: {s, p — многочлен, t — текст, d — знаменател}
  function side(ts) { return ts.map(function (z, i) { return (i ? (z.s < 0 ? " − " : " + ") : (z.s < 0 ? M : "")) + z.t + (z.d > 1 ? "/" + z.d : ""); }).join("") || "0"; }
  function sideM(ts, m) { return ts.map(function (z, i) { var k = m / (z.d || 1), t = z.simple ? m1(sc(z.p, k)) : (k === 1 ? "" : k) + z.t; return (i ? (z.s < 0 ? " − " : " + ") : (z.s < 0 ? M : "")) + t; }).join("") || "0"; }
  function val(ts, m) { return add.apply(null, [T(0)].concat(ts.map(function (z) { return sc(z.p, z.s * m / (z.d || 1)); }))); }
  function mono(c, e) { return { s: c < 0 ? -1 : 1, p: T(Math.abs(c), e), t: m1(T(Math.abs(c), e)), d: 1, simple: true }; }
  function sq(k, a, s, d) { return { s: s, p: pw(X(k, a), 2), t: b1(a, k) + "²", d: d || 1 }; }
  function pr(k, a, l, b, s, d) { return { s: s, p: mul(X(k, a), X(l, b)), t: b1(a, k) + b1(b, l), d: d || 1 }; }
  // 1. Свеждащи се до линейни (задача 1, зад. 1)
  function genLin(lv) {
    for (;;) {
      var a = nz(-5, 5), b = nz(-5, 5), c = nz(-5, 5), e = nz(-9, 9), l, r, k = ri(0, 2);
      if (lv === 1) { if (k === 0) { l = [sq(1, a, 1), mono(e, "")]; r = [sq(1, b, 1)]; } if (k === 1) { l = [sq(1, a, 1), pr(1, Math.abs(b), 1, -Math.abs(b), -1)]; r = [mono(e, "")]; } if (k === 2) { l = [pr(1, a, 1, b, 1)]; r = [mono(1, "x2"), mono(e, "")]; } }
      else { if (k === 0) { l = [mono(nz(-2, 2), "x"), sq(1, a, 1, 2)]; r = [sq(2, b, 1, 4), pr(1, c, 1, nz(-4, 4), -1, 2)]; } if (k === 1) { l = [sq(1, a, 1, 2), pr(1, Math.abs(b), 1, -Math.abs(b), -1, 3)]; r = [{ s: 1, p: T(1, "x2"), t: "x²", d: 6 }, mono(e, "")]; } if (k === 2) { l = [sq(1, a, 1, 3), mono(e, "")]; r = [pr(1, b, 1, c, 1, 2), { s: -1, p: T(1, "x2"), t: "x²", d: 6 }]; } }
      var m = l.concat(r).reduce(function (z, t) { return lcm(z, t.d || 1); }, 1), D = sub(val(l, m), val(r, m)); if (co(D, 2)) throw new Error("x²"); var K = co(D, 1), N = -co(D, 0), x = N / K; if (!K || !nice(x, lv === 1 ? 2 : 8) || Math.abs(x) > 15) continue;
      var q = side(l) + " = " + side(r), st = []; if (m > 1) st.push(S("С кое число умножаваме, за да махнем знаменателите?", "с " + m + ":\n" + sideM(l, m) + " = " + sideM(r, m), "Общото кратно на знаменателите. Умножава се ВСЕКИ член."));
      st.push(S("Разкрий скобите.", str(val(l, m)) + " = " + str(val(r, m)), "Приложи формулите."), S("Прехвърли x вляво, числата — вдясно.", cx(K) + " = " + num(N), "x² се унищожава.")); if (K !== 1) st.push(S("Намери x.", "x = " + dt(x), "Делим на " + num(K) + "."));
      return { key: q, q: q, ask: "Реши уравнението. (Дроб пиши така: 5/8.)", fields: [FX(null, x)], why: q + " ⇔ " + st.map(function (z) { return z.f.replace(/^с \d+:\n/, ""); }).join(" ⇔ ") + ".", hints: [m > 1 ? "Умножи всички членове с " + m + "." : "Разкрий скобите с формулите.", "x² се съкращава."], steps: st };
    }
  }
  // 2. С модул (задача 2, зад. 3)
  function genMod(lv) {
    for (;;) {
      var a = nz(-7, 7), k = lv === 1 ? 1 : ri(1, 3), c, q, tot, st, mt1 = "|" + lt(k, a) + "|", t = lv === 1 ? 0 : pick([0, 1, 1, 2]);
      if (t === 0) { var p = ri(2, 5) * pick([1, -1]), h = nz(-9, 9); c = pick([1, 2, 3, 4, 5, 6, 7, -1, -2, -3]); if (c < 0 && Math.random() < 0.4) continue; q = p > 0 ? p + mt1 + sgn(h) + Math.abs(h) + " = " + num(p * c + h) : num(h) + " − " + -p + mt1 + " = " + num(p * c + h); st = [S("Остави модула сам.", num(p) + mt1 + " = " + num(p * c), ""), S("Раздели на " + num(p) + ".", mt1 + " = " + num(c), "")]; }
      if (t === 1) { var n1 = ri(2, 5), n2 = ri(2, 3), n3 = pick([1, -1]), w = ri(1, 3); k = 1; mt1 = "|" + lt(1, a) + "|"; tot = n1 + n3 * n2 * w; c = pick([1, 2, 3, 4, 5, 6, 8]); if (!tot || Math.abs(tot) === 1 && Math.random() < 0.7) continue; q = n1 + mt1 + (n3 > 0 ? " + " : " − ") + (w === 1 ? "" : w) + "|" + lt(n2, n2 * a) + "| = " + num(tot * c); st = [S("Как са свързани модулите?", "|" + lt(n2, n2 * a) + "| = |" + n2 + "(" + lt(1, a) + ")| = " + n2 + mt1, "|a · b| = |a| · |b|"), S("Приведи.", (tot === 1 ? "" : tot === -1 ? M : num(tot)) + mt1 + " = " + num(tot * c), ""), S("Раздели.", mt1 + " = " + c, "")]; }
      if (t === 2) { var n = ri(1, 6); c = ri(1, 7); q = "|x² + " + n + "| − " + mt1 + " = x²" + (n - c ? sgn(n - c) + Math.abs(n - c) : ""); st = [S("Можем ли да махнем първия модул?", "x² + " + n + " > 0 ⇒ |x² + " + n + "| = x² + " + n, "Квадратът никога не е отрицателен."), S("Опрости.", "x² + " + n + " − " + mt1 + " = x²" + (n - c ? sgn(n - c) + Math.abs(n - c) : "") + "\n⇔ " + mt1 + " = " + c, "")]; }
      var o = { key: q, q: q, ask: "Реши уравнението.", allowNone: true, hints: ["Остави модула сам от едната страна.", "|A| = c има два корена при c > 0 и няма при c < 0."] };
      if (c < 0) { o.none = true; o.fields = [FX(0, 0), FX(1, 0)]; o.steps = st.concat([S("Възможно ли е?", "не ⇒ няма решение", "Модулът не може да е отрицателен.")]); o.why = q + " ⇔ " + mt1 + " = " + num(c) + ". Модулът не е отрицателен ⇒ няма решение."; return o; }
      var x1 = (c - a) / k, x2 = (-c - a) / k; if (!nice(x1, 3) || !nice(x2, 3)) continue; o.fields = [FX(0, x1), FX(1, x2)]; o.anyOrder = true;
      o.steps = st.concat([S("Кои два случая има?", lt(k, a) + " = " + c + " или " + lt(k, a) + " = " + num(-c), ""), S("Реши ги.", "x₁ = " + dt(x1) + ", x₂ = " + dt(x2), "")]); o.why = q + " ⇔ " + mt1 + " = " + c + " ⇔ " + lt(k, a) + " = " + c + " или " + lt(k, a) + " = " + num(-c) + " ⇒ x₁ = " + dt(x1) + ", x₂ = " + dt(x2) + "."; return o;
    }
  }
  // 3. Чрез разлагане (задача 3, зад. 2 и 4)
  function genProd(lv) {
    for (;;) {
      var k = pick(lv === 1 ? [0, 0, 1, 2] : [2, 3, 4, 5]), a = nz(-6, 6), b = nz(-6, 6), q, rs, st, z = T(1, "x");
      if (k === 0) { if (a === b || a === -b) continue; rs = [a, b]; q = str(mul(X(1, -a), X(1, -b))) + " = 0"; st = [S("Разложи на множители.", b1(-a) + b1(-b) + " = 0", "Търсим числа с произведение " + num(a * b) + " и сбор " + num(-a - b) + ".")]; }
      if (k === 1) { var c = ri(1, 7); if (c === Math.abs(a)) continue; rs = [a + c, a - c]; q = b1(-a) + "² = " + c * c; st = [S("Прехвърли и разложи.", b1(-a) + "² − " + c + "² = 0\n⇔ " + b1(-a - c) + b1(-a + c) + " = 0", "Разлика от квадрати.")]; }
      if (k === 2) { var m = ri(2, 4); if (a === b || a === -b) continue; rs = [a, b]; var P = mul(X(1, -a), X(1, -b)); q = str(sc(add(T(1, "x2"), T(-a - b, "x")), m)) + " = " + num(-m * a * b); st = [S("Прехвърли всичко вляво и раздели на " + m + ".", str(P) + " = 0", ""), S("Разложи на множители.", b1(-a) + b1(-b) + " = 0", "")]; }
      if (k === 3) { b = Math.abs(b); if (Math.abs(a) === b) continue; rs = [a, b, -b]; q = str(mul(X(1, -a), X(1, -b), X(1, b))) + " = 0"; st = [S("Групирай.", "x²" + b1(-a) + " − " + b * b + b1(-a) + " = 0", ""), S("Изнеси общата скоба.", b1(-a) + "(x² − " + b * b + ") = 0", ""), S("Разлика от квадрати.", b1(-a) + b1(-b) + b1(b) + " = 0", "")]; }
      if (k === 4) { var n = pick([2, 4, 5, -2, -4]), s = ri(1, 5); rs = [s, s + 1 / n]; q = s + " − x" + (n > 0 ? " + " : " − ") + Math.abs(n) + "(x − " + s + ")² = 0"; st = [S("Коя обща скоба се появява?", s + " − x = −(x − " + s + ")", ""), S("Изнеси я.", "(x − " + s + ")(" + num(n) + "(x − " + s + ") − 1) = 0", ""), S("Разкрий втората скоба.", "(x − " + s + ")(" + lt(n, -n * s - 1) + ") = 0", "")]; }
      if (k === 5) { var u = ri(1, 4), v = ri(1, 5); if (u === v) continue; rs = [u, v, -u, -v]; q = (u + v) * (u + v) + "x² = (x² + " + u * v + ")²"; st = [S("Прехвърли и приложи a² − b².", "(" + (u + v) + "x + x² + " + u * v + ")(" + (u + v) + "x − x² − " + u * v + ") = 0", ""), S("Разложи първата скоба.", "x² + " + (u + v) + "x + " + u * v + " = " + b1(Math.min(u, v)) + b1(Math.max(u, v)), ""), S("Разложи втората.", "−(x² − " + (u + v) + "x + " + u * v + ") = −" + b1(-Math.min(u, v)) + b1(-Math.max(u, v)), "")]; }
      st.push(S("Кога произведението е 0?", roots(rs), "Поне един множител е 0."));
      return { key: q, q: q, ask: "Намери всички корени.", fields: rs.map(function (r, i) { return FX(i, r); }), anyOrder: true, why: q + " ⇔ " + st[k === 5 ? 0 : st.length - 2].f.split("\n⇔ ").pop() + " ⇒ " + roots(rs) + ".", hints: ["Прехвърли всичко вляво и разложи на множители.", "A · B = 0, когато A = 0 или B = 0."], steps: st };
    }
  }
  // 4. Текстови задачи (задача 4, зад. 5–9)
  function FT(l, v, a) { return { label: l + " =", val: Math.round(v * 1000) / 1000, after: a || "" }; }
  function W(key, q, ask, fields, why, hints, steps) { return { key: key, q: q, ask: ask, fields: fields, check: false, noEqCheck: true, why: why, hints: hints, steps: steps }; }
  function genWord(lv) {
    for (;;) {
      var k = pick(lv === 1 ? [0, 1, 4] : [0, 1, 2, 3, 4, 5]);
      if (k === 0) { var h = ri(2, 6), d = ri(1, 6), n = ri(2, 4), e = ri(1, 4), H = h + e, x = h * d / (n * H - 2 * h); if (n * H <= 2 * h || !nice(x, 2) || x < 1) continue; return W("t" + [h, d, n, e], "Основите на трапец се различават с " + d + " cm, а височината му е " + h + " cm. Триъгълник има страна " + n + " пъти по-голяма от малката основа и височина към нея " + H + " cm. Лицата им са равни.", "Намери основите на трапеца.", [FT("малката", x, "cm"), FT("голямата", x + d, "cm")], h + "(2x + " + d + ")/2 = " + n + "x · " + H + "/2 ⇔ " + 2 * h + "x + " + h * d + " = " + n * H + "x ⇒ x = " + num(x) + " cm, голямата е " + num(x + d) + " cm.", ["Малката основа е x, голямата — x + " + d + ".", "Приравни двете лица."], [S("Колко е лицето на трапеца?", h + "(x + x + " + d + ")/2 = " + h + "(2x + " + d + ")/2", "S = (a + b) · h : 2"), S("А на триъгълника?", n + "x · " + H + "/2 = " + n * H + "x/2", ""), S("Приравни ги и умножи с 2.", 2 * h + "x + " + h * d + " = " + n * H + "x", ""), S("Реши.", "x = " + num(x) + " cm; голямата основа е " + num(x + d) + " cm", "")]); }
      if (k === 1) { var w = pick([[15, 50, 10], [30, 50, 20], [16, 60, 10], [12, 20, 10], [14, 75, 8], [10, 25, 8], [24, 20, 20], [25, 25, 20], [18, 80, 10]]), t = ri(1, w[2] - 1), dn = 100 * t / w[2]; if (!nice(dn, 2)) continue; return W("w" + w + t, "Един работник свършва работа за " + w[0] + " h, а друг за същото време — " + w[1] + "% от нея. Работили са заедно " + t + " h.", "Колко процента от работата са свършили и още колко часа им трябват?", [FT("свършено", dn, "%"), FT("още", w[2] - t, "h")], "За 1 h заедно: 1/" + w[0] + " + " + num(w[1] / 100) + "/" + w[0] + " = " + num(1 + w[1] / 100) + "/" + w[0] + " = 1/" + w[2] + ". За " + t + " h — " + t + "/" + w[2] + " = " + num(dn) + "%. Остават " + w[2] + " − " + t + " = " + (w[2] - t) + " h.", ["Каква част от работата свършва всеки за 1 час?"], [S("Каква част свършват заедно за 1 h?", num(1 + w[1] / 100) + "/" + w[0] + " = 1/" + w[2], "Първият — 1/" + w[0] + ", вторият — " + num(w[1] / 100) + "/" + w[0] + "."), S("А за " + t + " h?", t + "/" + w[2] + " = " + num(dn) + "%", ""), S("За колко часа е цялата работа?", w[2] + " h", ""), S("Колко остава?", w[2] + " − " + t + " = " + (w[2] - t) + " h", "")]); }
      if (k === 2) { var v1 = pick([0.5, 1, 1.5]), v2 = pick([1, 2]), r1 = pick([[3, 2], [4, 1]]), r2 = pick([[3, 1], [1, 1]]), g = pick([4, 5, 9]), c1 = v1 * r1[1] / 5, c2 = v2 * r2[1] / (r2[0] + r2[1]), c = c1 + c2, tt = c * (g + 1), ad = tt - v1 - v2; if (ad <= 0) continue; return W("m" + [v1, v2, r1, r2, g], "В едната бутилка има " + num(v1) + " L сок, вода и концентрат са " + r1.join(" : ") + ". В другата има " + num(v2) + " L, вода и концентрат са " + r2.join(" : ") + ". Смесваме ги и доливаме вода, докато отношението стане " + g + " : 1.", "Колко литра е сместа накрая и колко вода сме долели?", [FT("сместа", tt, "L"), FT("вода", ad, "L")], "Концентратът е " + num(c1) + " + " + num(c2) + " = " + num(c) + " L. Той е 1 от " + (g + 1) + " части ⇒ сместа е " + (g + 1) + " · " + num(c) + " = " + num(tt) + " L. Долята вода: " + num(tt) + " − " + num(v1 + v2) + " = " + num(ad) + " L.", ["Концентратът не се променя при доливане на вода."], [S("Колко е концентратът в първата?", num(v1) + " · " + r1[1] + "/5 = " + num(c1) + " L", ""), S("А във втората?", num(v2) + " · " + r2[1] + "/" + (r2[0] + r2[1]) + " = " + num(c2) + " L", ""), S("Каква част от сместа е концентрат накрая?", "1/" + (g + 1) + " ⇒ " + num(c) + " · " + (g + 1) + " = " + num(tt) + " L", "Общо концентрат: " + num(c) + " L."), S("Колко вода е долята?", num(tt) + " − " + num(v1 + v2) + " = " + num(ad) + " L", "")]); }
      if (k === 3) { var y = pick([4, 8, 4.8]), Pm = (y === 4.8 ? 10000 : 1000) * ri(1, 9), f = 1 + y / 400, fin = Math.round(Pm * f * f * 100) / 100; return W("d" + y + Pm, "Внесена е сума на срочен влог за 3 месеца при годишна лихва " + num(y) + "%. Лихвата се прибавя към влога. След 6 месеца сумата е " + num(fin) + " €.", "Колко евро са внесени? (Може с калкулатор.)", [FT("сума", Pm, "€")], "За 3 месеца лихвата е " + num(y) + "% : 4 = " + num(y / 4) + "%. x · " + num(f) + " · " + num(f) + " = " + num(fin) + " ⇒ x = " + num(fin) + " : " + num(f * f) + " = " + Pm + " €.", ["Колко процента е лихвата за 3 месеца?", "За 6 месеца има два периода."], [S("Колко е лихвата за 3 месеца?", num(y) + "% : 4 = " + num(y / 4) + "%", "3 месеца са четвърт година."), S("Колко става x след 6 месеца?", "x · " + num(f) + " · " + num(f) + " = " + num(f * f) + "x", "Два периода по 3 месеца."), S("Реши.", "x = " + num(fin) + " : " + num(f * f) + " = " + Pm + " €", "")]); }
      if (k === 4) { var a = ri(6, 16), b = ri(4, a - 1), j = ri(2, 5), pc = b * j / (a - b), Ln = a * pc; if (!Number.isInteger(pc) || pc < 3 || Ln > 300) continue; var cs = []; for (var i = 5; i <= 40; i++) if (Ln % i === 0 && i !== a && i !== b && Ln / i > 1) cs.push(i); if (!cs.length) continue; var z = pick(cs); return W("l" + [a, b, j, z], "Лента се разрязва на еднакви парчета по " + a + " cm. С " + j + " разреза повече се получават парчета по " + b + " cm.", "Колко е дълга лентата и с колко разреза се получават парчета по " + z + " cm?", [FT("дължина", Ln, "cm"), FT("разрези", Ln / z - 1)], "При x разреза парчетата са x + 1. " + a + "(x + 1) = " + b + "(x + 1 + " + j + ") ⇒ x + 1 = " + pc + ". Лентата е " + a + " · " + pc + " = " + Ln + " cm. " + Ln + " : " + z + " = " + Ln / z + " парчета ⇒ " + (Ln / z - 1) + " разреза.", ["При x разреза парчетата са x + 1."], [S("Колко парчета дават x разреза?", "x + 1", "Един разрез дава две парчета."), S("Запиши уравнение.", a + "(x + 1) = " + b + "(x + " + (1 + j) + ")", "Лентата е една и съща."), S("Реши.", (a - b === 1 ? "" : a - b) + "x = " + (b * (1 + j) - a) + " ⇒ x = " + (pc - 1) + ", лентата е " + Ln + " cm", ""), S("Колко разреза трябват за " + z + " cm?", Ln + " : " + z + " = " + Ln / z + " парчета ⇒ " + (Ln / z - 1) + " разреза", "")]); }
      var tm = ri(3, 12) * 2, wt = ri(1, 4) * 5, rs = ri(10, 40), t0 = tm + tm / 2 + wt, D = 2 * t0 + rs; return W("b" + [tm, wt, rs], "От A за B тръгва автобус с 60 km/h. След " + tm + " min той среща кола, която идва от B със 120 km/h. Колата стига до A, престоява " + wt + " min, тръгва обратно и настига автобуса на " + rs + " km от B.", "След колко минути от тръгването на автобуса колата тръгва обратно и колко е разстоянието от A до B?", [FT("след", t0, "min"), FT("AB", D, "km")], "Автобусът минава 1 km за минута, колата — 2 km. Срещат се на " + tm + " km от A, колата стига до A за " + tm / 2 + " min и тръгва обратно в минута " + tm + " + " + tm / 2 + " + " + wt + " = " + t0 + ". За x min: 2x = " + t0 + " + x ⇒ x = " + t0 + ". Настига го на " + 2 * t0 + " km от A ⇒ AB = " + 2 * t0 + " + " + rs + " = " + D + " km.", ["60 km/h е 1 km за минута.", "Когато колата тръгне, автобусът е на " + t0 + " km от A."], [S("На колко km от A се срещат?", tm + " km", "Автобусът минава 1 km за минута."), S("Кога колата тръгва обратно?", tm + " + " + tm / 2 + " + " + wt + " = " + t0 + " min", "До A пътува " + tm / 2 + " min."), S("След колко минути го настига?", "2x = " + t0 + " + x ⇒ x = " + t0 + " min", ""), S("Колко е AB?", "2 · " + t0 + " + " + rs + " = " + D + " km", "")]);
    }
  }
  // 5. Хвани грешката
  function genErr(lv) {
    for (;;) {
      var k = pick(lv === 1 ? [0, 1, 1, 2] : [0, 0, 1, 2]), ls, bad, why, ok, a = nz(-6, 6), b = nz(-6, 6), qs;
      if (k === 0) { var pq0 = pick([[2, 3], [3, 2], [2, 5], [4, 2], [3, 4]]), p = pq0[0], r = pq0[1], m = lcm(p, r), c = nz(-4, 4), K = m / p - m / r, N = m * c - a * m / p + b * m / r, x = N / K, u = m / p, v = m / r, mu = function (z) { return z === 1 ? "" : z; }; if (!Number.isInteger(x) || Math.abs(x) > 40 || v === 1) continue;
        ok = [b1(a) + "/" + p + " − " + b1(b) + "/" + r + " = " + num(c), mu(u) + b1(a) + " − " + mu(v) + b1(b) + " = " + num(m * c), A.raw([T(u, "x")[0], T(u * a)[0], T(-v, "x")[0], T(-v * b)[0]]) + " = " + num(m * c), cx(K) + " = " + num(N), "x = " + num(x)]; ls = ok.slice(); bad = pick(K === 1 ? [1, 2] : [1, 2, 4]);
        if (bad === 1) { ls[1] = ls[1].replace(/ = .*$/, " = " + num(c)); why = "И дясната страна се умножава с " + m + "."; } if (bad === 2) { ls[2] = A.raw([T(u, "x")[0], T(u * a)[0], T(-v, "x")[0], T(v * b)[0]]) + " = " + num(m * c); why = "Минусът пред скобата сменя знака и на втория член."; } if (bad === 4) { ls[4] = "x = " + num(x === 0 ? 1 : -x); why = "Провери знака при делението на " + num(K) + "."; } qs = ["Кое е уравнението?", "Умножи с " + m + ".", "Разкрий скобите.", "Приведи.", "Намери x."]; }
      if (k === 1) { var c2 = ri(1, 9), h = nz(-6, 6), n = ri(2, 4); ok = [n + "|" + lt(1, a) + "|" + sgn(h) + Math.abs(h) + " = " + num(n * c2 + h), n + "|" + lt(1, a) + "| = " + n * c2, "|" + lt(1, a) + "| = " + c2, lt(1, a) + " = " + c2 + " или " + lt(1, a) + " = " + num(-c2), "x₁ = " + num(c2 - a) + ", x₂ = " + num(-c2 - a)]; ls = ok.slice(); bad = pick([1, 3, 4]); if (bad === 1) { ls[1] = n + "|" + lt(1, a) + "| = " + num(n * c2 + 2 * h); why = "При прехвърляне числото сменя знака си."; } if (bad === 3) { ls[3] = lt(1, a) + " = " + c2; why = "Пропуснат е случаят, в който изразът в модула е " + num(-c2) + "."; } if (bad === 4) { ls[4] = "x₁ = " + num(c2 - a) + ", x₂ = " + num(-c2 + a); why = "Във втория случай числото " + num(a) + " не е прехвърлено с обратен знак."; } qs = ["Кое е уравнението?", "Прехвърли числото.", "Раздели на " + n + ".", "Кои са двата случая?", "Реши ги."]; }
      if (k === 2) { var d = ri(2, 7), e = nz(-6, 6); if (e === -d || e === d) continue; ok = ["x² " + (e < 0 ? "+" : "−") + " " + (Math.abs(e) === 1 ? "" : Math.abs(e)) + "x = " + d + "(x" + sgn(-e) + Math.abs(e) + ")", "x" + b1(-e) + " = " + d + b1(-e), "x" + b1(-e) + " − " + d + b1(-e) + " = 0", b1(-e) + b1(-d) + " = 0", "x₁ = " + num(e) + ", x₂ = " + d]; ls = ok.slice(); bad = pick([3, 4, 2]); if (bad === 2) { ls = [ok[0], ok[1], "x = " + d]; why = "Делено е на " + b1(-e) + ", а този израз може да е 0. Губи се коренът x = " + num(e) + "."; } if (bad === 3) { ls[3] = b1(-e) + b1(d) + " = 0"; why = "След изнасяне на " + b1(-e) + " остава x − " + d + "."; } if (bad === 4) { ls[4] = "x₁ = " + num(-e) + ", x₂ = " + -d; ls[4] = ls[4].replace("-", M); why = "Скобата е 0, когато x е равно на числото с обратен знак."; } qs = ["Кое е уравнението?", "Изнеси x вляво.", "Прехвърли всичко вляво.", "Изнеси общата скоба.", "Намери корените."]; }
      if (ls[bad] === ok[bad]) continue;
      return { key: ls.join("|"), lines: ls, bad: bad, why: "Ред " + (bad + 1) + " е грешен. " + why + " Вярно е: " + ok[bad] + ".", steps: ok.map(function (l, i) { return S(qs[i], l, ""); }).concat([S("Къде е разликата с редовете в задачата?", "Ред " + (bad + 1), why)]) };
    }
  }
  var MG = { genLin: genLin, genMod: genMod, genProd: genProd, genWord: genWord, genErr: genErr, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 138 · Преговор", title: "Уравнения", color: "#E8743B",
    introRule: "<b>ax = b:</b> при a ≠ 0 има един корен x = b/a; при a = 0 и b = 0 — всяко число; при a = 0 и b ≠ 0 — няма. <b>|A| = c:</b> при c > 0 има два случая, при c < 0 няма решение. <b>A · B = 0</b>, когато A = 0 или B = 0 — затова разлагаме на множители.",
    levels: [["основно", "по една стъпка"], ["като в учебника", "дроби, няколко модула, кубични, текстови"]],
    cards: [{ title: "Свеждат се до линейни", n: 3, kind: "inputs", gen: "genLin", rule: "Махни знаменателите, разкрий скобите." }, { title: "С модул", n: 3, kind: "inputs", gen: "genMod", rule: "Остави модула сам, после — два случая." }, { title: "Чрез разлагане", n: 3, kind: "inputs", gen: "genProd", rule: "Всичко вляво, вдясно 0." },
      { title: "Текстови задачи", n: 3, kind: "inputs", gen: "genWord", rule: "Избери x и опиши всичко чрез него." }, { title: "Хвани грешката", n: 3, kind: "lines", gen: "genErr", rule: "Провери всеки преход." }],
    printLead: "Реши.", print: function (lv) { return printFrom([genLin, genMod, genProd, genWord])(lv); } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
