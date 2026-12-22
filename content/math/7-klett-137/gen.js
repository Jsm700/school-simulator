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
  // Урок 137 „Цели изрази“ — годишен преговор (стр. 104–105)
  function r6(v) { return Math.round(v * 1e6) / 1e6; }
  // 1. Нормален едночлен (задача 1, зад. 1)
  function genMono(lv) {
    for (;;) {
      var V = pick([["x", "y"], ["a", "b"], ["m", "n"]]), u = V[0], w = V[1], e = function () { return (Math.random() < 0.8 ? u + ri(1, 3) : "") + (Math.random() < 0.7 ? w + ri(1, 3) : ""); }, c = function () { return lv === 1 ? nz(-5, 5) : pick([-3, -2, 2, 3, 4, -4, 0.5, -0.5, 0.25, -0.25, 2.25, 1.5]); };
      var fs = [A.fac(c(), e()), A.fac(c(), e()), A.fac(c(), e())]; if (lv === 2) { fs[1] = A.fac(pick([-2, 2, -0.5, 3, -1, 0.2]), e(), pick([2, 2, 3])); if (Math.random() < 0.5) fs.pop(); }
      if (fs.some(function (f) { return !A.vstr(f.m[0].v) || f.m[0].c === 1 && Math.random() < 0.7; })) continue;
      var p = A.pval(fs), k = p[0].c, s = A.mdeg(p); if (Math.abs(k) > 300 || Math.abs(k * 100 - Math.round(k * 100)) > 1e-9) continue;
      var q = A.ptxt(fs), ps = fs.map(function (f) { return pw(f.m, f.p); }), ex = Object.keys(p[0].v).map(function (z) { return p[0].v[z]; }), mid2 = ps.map(function (z, i) { return i && z[0].c < 0 ? "(" + m1(z) + ")" : m1(z); }).join(" · "), cs = ps.map(function (z, i) { return i ? L.pn(z[0].c) : num(z[0].c); }).join(" · ");
      return { key: q, q: q, ask: "Приведи в нормален вид. Колко са коефициентът k и степента s?", fields: [{ label: "k =", val: k }, { label: "s =", val: s }], check: false, noEqCheck: true, why: q + " = " + m1(p) + ". k = " + num(k) + ", s = " + ex.join(" + ") + " = " + s + ".", hints: [lv === 2 ? "Първо степенувай скобите." : "Умножи числата, после еднаквите букви.", "Степента е сборът на показателите."],
        steps: (mid2 !== q ? [S("Степенувай.", mid2, "Степенува се всеки множител, и коефициентът.")] : []).concat([S("Умножи коефициентите.", cs + " = " + num(k), ""), S("Умножи буквите.", A.vstr(p[0].v), "Показателите на еднаквите букви се събират."), S("Колко е степента?", "s = " + ex.join(" + ") + " = " + s, "")]) };
    }
  }
  // 2 и 5. Многочлен в нормален вид (задача 2, зад. 2)
  function partsFor(lv) {
    for (;;) {
      var x = pick(["x", "a", "y"]), X1 = T(1, x), n = function () { return T(nz(-5, 5)); }, ps, r;
      if (lv === 1) ps = [{ s: pick([1, 1, -1]), k: pick([null, T(2), T(3)]), f: F("sq", pick([X1, T(2, x)]), n()) }, { s: pick([1, -1]), k: pick([null, null, T(2), T(3)]), f: Math.random() < 0.5 ? F("sq", X1, n()) : F("dif", pick([X1, T(2, x)]), T(ri(1, 6))) }];
      else if (Math.random() < 0.45) ps = [{ s: pick([1, -1]), k: null, f: F("sq", X1, n()) }, { s: pick([1, -1]), k: T(ri(2, 5)), f: F("sq", pick([X1, T(2, x)]), n()) }, { s: pick([1, -1]), k: T(ri(2, 4)), f: F("dif", X1, T(ri(1, 5))) }];
      else { var b = pick([1, -1, 2, -2]); ps = [{ s: 1, k: null, f: F("cube", X1, T(b)) }, { s: pick([1, -1]), k: T(ri(2, 5), x), f: F("dif", X1, T(ri(1, 3))) }, { s: pick([1, -1]), k: T(ri(2, 4)), f: F("cub", X1, T(pick([1, -1, 2, -2]))) }]; }
      r = A.value(ps); if (r.length < 2 || r.some(function (t) { return Math.abs(t.c) > 150; })) continue;
      return { ps: ps, x: x, r: r, q: A.expr(ps) };
    }
  }
  function stepsP(o) {
    var sum = []; o.ps.forEach(function (P) { mul(P.k || T(1), P.f.exp).forEach(function (t) { sum.push({ c: t.c * P.s, v: t.v }); }); });
    return o.ps.map(function (P) { return S("Разкрий " + P.f.text + ".", str(P.f.exp), P.f.rule); }).concat([S("Умножи и разкрий скобите.", A.raw(sum), "Минус пред скоба сменя знака на всеки член в нея."), S("Събери подобните членове.", str(o.r), "")]);
  }
  function genPoly(lv) {
    var o = partsFor(lv), n = Math.max.apply(0, o.r.map(function (t) { return A.deg(t.v); })), st = stepsP(o);
    return cf(o.r, A.tplOf(o.r, o.x, n), { key: o.q, q: o.q, why: o.q + " = " + st[st.length - 2].f + " = " + str(o.r) + ".", hints: ["Приложи формулите за съкратено умножение.", "Внимавай с минуса пред скобата."], steps: st });
  }
  function genErr(lv) { var o = partsFor(lv), c = A.chain(o.ps); return lines(c, { steps: stepsP(o).concat([S("Къде е разликата?", "Ред " + (c.bad + 1), c.why)]) }); }
  // 3. Рационално пресмятане и стойност на израз (задача 3, зад. 3 и 5)
  function genCalc(lv) {
    var k = pick(lv === 1 ? [0, 1, 2] : [2, 3, 3, 4, 5, 5]), N, d, a, b, q, v, st, f;
    if (k === 0) { N = pick([10, 20, 30, 50, 100]); d = N > 20 ? pick([1, 2, -1, -2]) : pick([0.1, 0.2, -0.1, -0.2]); a = r6(N + d); v = r6(a * a); q = num(a) + "²"; st = [S("Представи числото.", num(a) + " = " + N + sgn(d) + num(Math.abs(d)), ""), S("Приложи формулата.", N + "²" + sgn(d) + "2 · " + N + " · " + num(Math.abs(d)) + " + " + num(Math.abs(d)) + "²", "(a ± b)² = a² ± 2ab + b²"), S("Пресметни.", num(N * N) + sgn(d) + num(r6(2 * N * Math.abs(d))) + " + " + num(r6(d * d)) + " = " + num(v), "")]; }
    if (k === 1) { N = pick([10, 20, 30, 50, 100]); d = N > 20 ? ri(1, 4) : pick([0.1, 0.2, 0.3, 0.4, 0.6]); a = r6(N + d); b = r6(N - d); v = r6(N * N - d * d); q = num(a) + " · " + num(b); st = [S("Представи числата.", "(" + N + " + " + num(d) + ")(" + N + " − " + num(d) + ")", ""), S("Приложи формулата.", N + "² − " + num(d) + "²", "(a + b)(a − b) = a² − b²"), S("Пресметни.", N * N + " − " + num(r6(d * d)) + " = " + num(v), "")]; }
    if (k === 2) { var D = pick([1, 2, 3, 5, 10]), pl = Math.random() < 0.4; b = ri(1, D * 10 - 1) / 10 + (pl ? 0 : pick([0, 1])); a = pl ? r6(D - b) : r6(D + b); if (a === b) return genCalc(lv); v = D * D; q = num(a) + "² " + (pl ? "+" : M) + " " + num(r6(2 * b)) + " · " + num(a) + " + " + num(b) + "²"; st = [S("Коя формула се крие?", num(a) + "² " + (pl ? "+" : M) + " 2 · " + num(b) + " · " + num(a) + " + " + num(b) + "²", num(r6(2 * b)) + " = 2 · " + num(b)), S("Сгъни.", "(" + num(a) + (pl ? " + " : " − ") + num(b) + ")²", ""), S("Пресметни.", D + "² = " + v, "")]; }
    if (k === 3) { var s = pick([2, 3, 4, 5, 10]), kf = pick([1, 2, 2]), mn = Math.random() < 0.5; b = pick([0.04, 0.4, 0.3, 0.02, 0.6, 1.2]); a = r6(mn ? s + b : s - b); v = s / kf; var kt = kf === 1 ? "" : "2 · ", sg = mn ? " − " : " + ", op = mn ? " + " : " − "; q = "(" + num(a) + "³" + sg + num(b) + "³)/(" + kt + num(a) + "²" + op + kt + num(a) + " · " + num(b) + " + " + kt + num(b) + "²)"; var br = "(" + num(a) + "²" + op + num(a) + " · " + num(b) + " + " + num(b) + "²)"; st = [S("Разложи числителя.", "(" + num(a) + sg + num(b) + ")" + br, mn ? "a³ − b³ = (a − b)(a² + ab + b²)" : "a³ + b³ = (a + b)(a² − ab + b²)"), S("Разложи знаменателя.", (kf === 1 ? "" : "2") + br, kf === 1 ? "" : "Изнасяме 2."), S("Съкрати.", kf === 1 ? num(a) + sg + num(b) + " = " + s : "(" + num(a) + sg + num(b) + ")/2 = " + s + "/2" + (s === 3 || s === 5 ? " = " + num(v) : " = " + v), "")]; }
    if (k === 4) { N = pick([10, 100]); d = pick([1, -1]); a = N + d; v = a * a * a; q = a + "³"; st = [S("Представи числото.", a + " = " + N + sgn(d) + "1", ""), S("Приложи формулата.", N + "³" + sgn(d) + "3 · " + N + "² + 3 · " + N + sgn(d) + "1", "(a ± b)³ = a³ ± 3a²b + 3ab² ± b³"), S("Пресметни.", grp(N * N * N) + sgn(d) + grp(3 * N * N) + " + " + 3 * N + sgn(d) + "1 = " + grp(v), "")]; }
    if (k === 5) { var n = ri(2, 5), m = ri(1, 3), t = pick([0.25, 0.5, -0.5, 0.2, -0.25, 1.5, -2, 3]), B = [{ s: 1, k: T(1, "a"), f: F("dif", T(1, "a"), T(n)) }, { s: -1, k: null, f: F("cub", T(1, "a"), T(-m)) }], R1 = A.value(B); q = A.expr(B); v = r6(A.val(R1, { a: t }));
      return { key: q + t, q: q, ask: "Намери стойността при a = " + num(t) + ".", fields: [{ label: "=", val: v }], check: false, noEqCheck: true, why: q + " = a³ − " + n * n + "a − a³ + " + m * m * m + " = " + str(R1) + ". При a = " + num(t) + ": " + subst(R1, "a", num(t)) + " = " + num(v) + ".", hints: ["Първо опрости израза, после замести.", "a³ се унищожава."], steps: [S("Разкрий първото произведение.", "a(a² − " + n * n + ") = a³ − " + n * n + "a", "(a + b)(a − b) = a² − b²"), S("А второто?", "a³ − " + m * m * m, "a³ − b³ = (a − b)(a² + ab + b²)"), S("Опрости.", str(R1), "a³ − a³ = 0"), S("Замести a = " + num(t) + ".", subst(R1, "a", num(t)) + " = " + num(v), "")] }; }
    return { key: q, q: q, ask: "Пресметни по рационален начин.", fields: [{ label: "=", val: v, wide: true }], check: false, noEqCheck: true, why: q + " = " + st.map(function (z) { return z.f; }).slice(k === 0 || k === 4 ? 1 : 0, k === 3 ? 0 : undefined).join(" = ") + (k === 3 ? num(v) + ". " + st[0].w + "; " + st[1].f + " се съкращава" : "") + ".", hints: ["Коя формула за съкратено умножение се крие тук?", st[0].f], steps: st };
  }
  // 4. Разлагане (задача 4, зад. 4). Множителите са многочлени; грешните отговори се проверяват, че не са равни на верния
  function ft(fs) { return fs.filter(function (p) { return p.length === 1; }).concat(fs.filter(function (p) { return p.length !== 1; })).map(function (p) { return p.length === 1 ? m1(p) : "(" + str(p) + ")"; }).join(""); }
  function genFac(lv) {
    var k = pick(lv === 1 ? [0, 3, 3, 4] : [0, 1, 2, 3, 5, 6]), x = T(1, "x"), y = T(1, "y"), q, g, bad, st, n = ri(2, 5), m = ri(2, 6);
    if (k === 0) { var u = sub(x, T(n, "y")), sg = pick([1, -1]); q = "(" + str(u) + ")²" + sgn(sg) + m + "x" + sgn(-sg) + m * n + "y"; g = [u, add(u, T(sg * m))]; bad = [[u, sub(u, T(sg * m))], [u, u, T(m)].slice(0, 2), [add(x, T(n, "y")), add(u, T(sg * m))]]; st = [S("Изнеси " + (sg > 0 ? "" : "−") + m + " от последните два члена.", "(" + str(u) + ")²" + sgn(sg) + m + "(" + str(u) + ")", "Появява се същата скоба."), S("Изнеси общата скоба.", ft(g), "")]; }
    if (k === 1) { var a = ri(2, 6), b = ri(2, 5), w = sub(x, T(n, "y")), bw = sc(w, b); q = a * a + " − " + b * b + "(" + str(w) + ")²"; g = [add(T(a), bw), sub(T(a), bw)]; bad = [[sub(T(a), bw), sub(T(a), bw)], [add(T(a), w), sub(T(a), w)], [add(T(a), bw), sub(T(a), sc(add(x, T(n, "y")), b))]]; st = [S("Представи като разлика от квадрати.", a + "² − (" + str(bw) + ")²", b * b + "(" + str(w) + ")² = (" + b + "(" + str(w) + "))²"), S("Приложи формулата.", "(" + a + " + (" + str(bw) + "))(" + a + " − (" + str(bw) + "))", "a² − b² = (a + b)(a − b)"), S("Разкрий вътрешните скоби.", ft(g), "Минусът сменя и двата знака.")]; }
    if (k === 2) { var p = ri(1, 4), r = ri(1, 3), h = add(T(p, "a"), T(r)), B = T(1, "b"), P = [T(p * p, "a2b"), T(2 * p * r, "ab"), T(r * r, "b"), T(-1, "b3")].map(function (z) { return z[0]; }); q = A.raw(P); g = [B, add(h, B), sub(h, B)]; bad = [[B, sub(h, B), sub(h, B)], [B, add(h, T(1, "b2")), sub(h, T(1, "b2"))], [B, h, sub(T(1), B)]]; st = [S("Изнеси b.", "b(" + A.raw([T(p * p, "a2")[0], T(2 * p * r, "a")[0], T(r * r)[0], T(-1, "b2")[0]]) + ")", ""), S("Сгъни точния квадрат.", "b((" + str(h) + ")² − b²)", "a² + 2ab + b² = (a + b)²"), S("Разлика от квадрати.", ft(g), "")]; }
    if (k === 3) { var c = nz(-7, 7), d = nz(-7, 7); if (c === -d || c === d) return genFac(lv); g = [add(x, T(c)), add(x, T(d))]; q = str(mul(g[0], g[1])); bad = [[sub(x, T(c)), sub(x, T(d))], [add(x, T(c)), sub(x, T(d))], [sub(x, T(c)), add(x, T(d))]]; st = [S("Кои две числа имат произведение " + num(c * d) + " и сбор " + num(c + d) + "?", num(c) + " и " + num(d), "x² + (a + b)x + ab = (x + a)(x + b)"), S("Запиши множителите.", ft(g), "")]; }
    if (k === 4) { var K = ri(2, 7), z = ri(2, 5); q = K + "x²y² − " + K * z * z + "y²"; g = [T(K, "y2"), add(x, T(z)), sub(x, T(z))]; bad = [[T(K, "y2"), sub(x, T(z)), sub(x, T(z))], [T(K, "y"), add(x, T(z)), sub(x, T(z))], [T(K, "y2"), add(x, T(z * z)), sub(x, T(z * z))]]; st = [S("Изнеси общия множител.", K + "y²(x² − " + z * z + ")", ""), S("Разлика от квадрати.", ft(g), z * z + " = " + z + "²")]; }
    if (k === 5) { var a1 = ri(2, 4), a2 = ri(2, 4), n1 = ri(2, 4), n2 = ri(1, 4), U = sub(T(n1, "a"), T(1, "b")), W = sub(T(n2, "a"), T(1, "b")), P1 = sc(U, a1), P2 = sc(W, a2), df = sub(P1, P2), sm = add(P1, P2); if (a1 === a2 || n1 === n2 || df.length < 1) return genFac(lv); q = a1 * a1 + "(" + str(U) + ")² − " + a2 * a2 + "(" + str(W) + ")²"; g = [df, sm]; bad = [df.length > 1 ? [df, df] : [sm, sm], [sub(sc(U, a1 * a1), sc(W, a2 * a2)), add(sc(U, a1 * a1), sc(W, a2 * a2))], [sm, sub(P2, P1)]]; if (df.length === 1 && sm.length === 1) return genFac(lv); st = [S("Представи като разлика от квадрати.", "(" + str(P1) + ")² − (" + str(P2) + ")²", "Внасяме " + a1 + " и " + a2 + " в скобите."), S("Приложи формулата.", "(" + str(P1) + " − (" + str(P2) + "))(" + str(P1) + " + " + str(P2) + ")", ""), S("Направи приведение.", ft(g), "")]; }
    if (k === 6) { var e = ri(2, 5); q = A.raw([T(e, "ax2"), T(-e * n, "ax"), T(-1, "bx"), T(n, "b"), T(-1, "x"), T(n)].map(function (t) { return t[0]; })); g = [sub(x, T(n)), sub(T(e, "ax"), T(1, "b"), T(1))]; g[1] = add(T(e, "ax"), T(-1, "b"), T(-1)); bad = [[g[0], add(T(e, "ax"), T(1, "b"), T(1))], [add(x, T(n)), g[1]], [g[0], add(T(e, "ax"), T(-1, "b"))]]; st = [S("Групирай по два члена.", e + "ax(x − " + n + ") − b(x − " + n + ") − (x − " + n + ")", "Всяка двойка дава скобата x − " + n + "."), S("Изнеси общата скоба.", ft(g), "Последната група оставя −1.")]; }
    var G0 = mul.apply(null, g), ans = ft(g), wr = bad.filter(function (f) { return !eq(mul.apply(null, f), G0); }).map(ft);
    return Q(q, q, ans, wr, q + " = " + st.map(function (z) { return z.f; }).slice(k === 3 ? 1 : 0).join(" = ") + ".", { ask: "Разложи на множители.", wrong: "Умножи обратно и сравни с дадения израз. Провери знаците.", steps: st, fac: g });
  }
  var MG = { genMono: genMono, genPoly: genPoly, genCalc: genCalc, genFac: genFac, genErr: genErr, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 137 · Преговор", title: "Цели изрази", color: "#2F6FDB",
    introRule: "<b>Формулите:</b> (a ± b)² = a² ± 2ab + b²;  a² − b² = (a − b)(a + b);  (a ± b)³ = a³ ± 3a²b + 3ab² ± b³;  a³ ± b³ = (a ± b)(a² ∓ ab + b²). Наляво разкриваме скоби, надясно <b>разлагаме</b>. Минус пред скоба сменя знака на <b>всеки</b> член.",
    levels: [["основно", "по една-две формули"], ["като в учебника", "три формули наведнъж, кубове, групиране"]],
    cards: [{ title: "Нормален едночлен", n: 3, kind: "inputs", gen: "genMono", rule: "k — числото отпред; s — сборът на показателите." }, { title: "Нормален многочлен", n: 3, kind: "inputs", gen: "genPoly", rule: "Формула → разкриване на скоби → подобни членове." }, { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genCalc", rule: "Търси формула, преди да смяташ." },
      { title: "Разложи на множители", n: 3, kind: "quiz", gen: "genFac", rule: "Общ множител → формула → групиране." }, { title: "Хвани грешката", n: 3, kind: "lines", gen: "genErr", rule: "Най-честите грешки: 2ab и минусът." }],
    printLead: "Опрости, пресметни или разложи.", print: function (lv) { return printFrom([genMono, genPoly, genCalc, genFac])(lv); } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
