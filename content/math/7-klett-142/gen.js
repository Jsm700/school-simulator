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
  // Урок 142 „Неравенства“ — годишен преговор (стр. 114–115)
  function lcm(a, b) { return a * b / L.gcd(a, b); }
  function MU(k, t) { return (k === 1 ? "" : k) + "(" + t + ")"; }
  // 1. Реши (задача 1 и 3, зад. 1, 3, 4)
  function one(lv, d) {
    for (;;) {
      var o = pick(OPS), k = pick(lv === 1 ? [0, 1] : [0, 2, 3]), a = ri(1, 5), b = nz(-6, 6), c = ri(1, 5), e = nz(-6, 6), n = nz(-4, 4), t, q, l, r;
      if (k === 1) { var h = pick([0.5, 2, 3]); q = num(n) + " − " + num(h) + "(x" + sgn(b) + Math.abs(b) + ") " + o + " " + num(e); l = X(-h, n - h * b); r = T(e); t = lin(q, l, r, o); }
      if (k === 0) { var p = pick([2, 3, 4, 5]), s = pick([2, 3, 4, 6]); if (p === s || lv === 1 && (a > 2 || c > 2)) continue; var m = lcm(p, s); q = "(" + lt(a, b) + ")/" + p + sgn(n) + Math.abs(n) + " " + o + " (" + lt(c, e) + ")/" + s; l = sc(add(X(a, b), T(n * p)), m / p); r = sc(X(c, e), m / s); if (!co(sub(l, r), 1)) continue; t = lin(q, l, r, o, { pre: [S("С кое число умножаваме?", MU(m / p, lt(a, b)) + sgn(n) + Math.abs(n * m) + " " + o + " " + MU(m / s, lt(c, e)), "С " + m + " — общото кратно на " + p + " и " + s + ". Положително е ⇒ знакът остава.")] }); }
      if (k === 2) { var u = ri(1, 3), w = nz(-5, 5), z = nz(-6, 6), f = nz(-20, 20); q = "(" + lt(u, w) + ")² − " + (u === 1 ? "" : u) + "x(" + lt(u, z) + ") " + o + " " + num(f); l = sub(pw(X(u, w), 2), mul(T(u, "x"), X(u, z))); r = T(f); if (!co(l, 1)) continue; t = lin(q, l, r, o); }
      if (k === 3) { var g = ri(1, 3), j = nz(-4, 4), y = ri(-12, 12); q = "(" + lt(1, j) + ")² + (" + lt(g, 1) + ")(1 − " + (g === 1 ? "" : g) + "x) " + o + " " + num(y); if (g !== 1) { q = "(" + lt(g, j) + ")² + (1 + " + g + "x)(1 − " + g + "x) " + o + " " + num(y); l = add(pw(X(g, j), 2), mul(X(g, 1), X(-g, 1))); } else { q = "(" + lt(1, j) + ")² + (1 + x)(1 − x) " + o + " " + num(y); l = add(pw(X(1, j), 2), mul(X(1, 1), X(-1, 1))); } r = T(y); t = lin(q, l, r, o); }
      if (t.all || t.none || !nice(t.val, d) || Math.abs(t.val) > 25) continue; return t;
    }
  }
  function genSolve(lv) { return one(lv, lv === 1 ? 2 : 12); }
  // 2. Най-малкото/най-голямото цяло решение (задача 3, зад. 9 и 10)
  function genInt(lv) {
    var t; do { t = one(lv, lv === 1 ? 2 : 24); } while (Number.isInteger(t.val) && Math.random() < 0.7); var up = t.sign === ">" || t.sign === "≥", v = up ? Math.ceil(t.val) : Math.floor(t.val); if (Number.isInteger(t.val) && (t.sign === ">" || t.sign === "<")) v += up ? 1 : -1;
    var w = up ? "най-малкото" : "най-голямото"; v = v || 0;
    return { key: t.q, q: t.q, ask: "Намери " + w + " цяло число, което е решение.", fields: [{ label: "x =", val: v }], check: false, noEqCheck: true, why: t.why + " " + w.charAt(0).toUpperCase() + w.slice(1) + " цяло число е " + num(v) + ".", hints: ["Първо реши неравенството.", solT(t) + ". Влиза ли границата?"], steps: t.steps.filter(function (s) { return s.f !== "само x от едната страна"; }).concat([S("Кое е " + w + " цяло число?", num(v), solT(t) + (Number.isInteger(t.val) ? (/[≤≥]/.test(t.sign) ? " — границата влиза." : " — границата не влиза.") : "."))]) };
  }
  // 3. Свойства (зад. 5)
  function genProp(lv) {
    var k = ri(2, 11), c = ri(1, 9), inv = lv === 2 && Math.random() < 0.5, g = pick(["<", ">"]);
    var F1 = [["ka", k + "a", k + "b", 1, "Умножаваме с " + k + " > 0 — знакът остава."], ["-ka", M + k + "a", M + k + "b", -1, "Умножаваме с −" + k + " < 0 — знакът се обръща."], ["a-c", "a − " + c, "b − " + c, 1, "Вадим едно и също число — знакът остава."], ["a/k", "a/" + k, "b/" + k, 1, "Делим на положително число — знакът остава."], ["c-a", c + " − a", c + " − b", -1, "Умножаваме с −1 (знакът се обръща), после прибавяме " + c + "."]];
    var F2 = [["c-ka", c + " − " + k + "a", c + " − " + k + "b", -1, "Умножаваме с −" + k + " (знакът се обръща), после прибавяме " + c + "."], ["-ka+c", M + k + "a + " + c, M + k + "b + " + c, -1, "Умножаваме с −" + k + " (знакът се обръща), после прибавяме " + c + "."], ["ka+c", k + "a + " + c, k + "b + " + c, 1, "Умножаваме с " + k + " > 0 и прибавяме " + c + " — знакът остава."], ["-a/k", M + "a/" + k, M + "b/" + k, -1, "Делим на −" + k + " < 0 — знакът се обръща."]], f = pick(lv === 1 ? F1 : F2.concat([F1[1]])), rs = f[3] > 0 ? g : flip(g), q, ask, ans, st;
    if (inv) { q = f[1] + " " + rs + " " + f[2]; ask = "Сравни a и b."; ans = "a " + g + " b"; st = [S("Как се получава от a и b?", f[4], ""), S("Какво е било в началото?", ans, f[3] > 0 ? "Знакът не се е променял." : "Знакът се е обърнал веднъж.")]; return Q(f[0] + k + c + g, q, ans, ["a " + flip(g) + " b", "a = b"], f[4] + " Затова " + ans + ".", { ask: ask, wrong: "Дели или умножава ли се с отрицателно число?", steps: st }); }
    ans = f[1] + " " + rs + " " + f[2]; return Q(f[0] + k + c + g, "a " + g + " b", ans, [f[1] + " " + flip(rs) + " " + f[2], f[1] + " = " + f[2]], f[4] + " Затова " + ans + ".", { ask: "Кое е вярно за " + f[1] + " и " + f[2] + "?", wrong: "Умножава ли се с отрицателно число?", steps: [S("Какво правим с двете страни?", f[4], ""), S("Запиши.", ans, "")] });
  }
  // 4. Триъгълникът (зад. 8, 12, 13, 14)
  function perm(ans) { var n = ["AB", "BC", "AC"], o = []; [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].forEach(function (p) { var t = p.map(function (i) { return n[i]; }).join(" > "); if (t !== ans) o.push(t); }); return shuffle(o); }
  function genTri(lv) {
    var k = pick(lv === 1 ? [0, 1, 2] : [0, 1, 2, 3]);
    if (k === 0) { var good, bad = [], y; do { good = [ri(2, 7), ri(2, 7), ri(2, 9)]; y = good.slice().sort(function (a, b) { return a - b; }); } while (y[0] + y[1] <= y[2] || L.gcd(L.gcd(y[0], y[1]), y[2]) > 1); while (bad.length < 3) { var a = ri(1, 5), b = ri(1, 5), z = shuffle([a, b, a + b + ri(0, 2)]).join(" : "); if (bad.indexOf(z) < 0) bad.push(z); } var g = good.join(" : "); return Q("r" + g + bad, "Кое отношение може да е отношение на страните на триъгълник?", g, bad, g + ": " + y[0] + " + " + y[1] + " = " + (y[0] + y[1]) + " > " + y[2] + ". При другите сборът на двете по-малки не е по-голям от третата.", { wrong: "Събери двете по-малки числа и сравни с най-голямото.", steps: bad.map(function (s) { var v = s.split(" : ").map(Number).sort(function (a, b) { return a - b; }); return S("Става ли " + s + "?", "не: " + v[0] + " + " + v[1] + " = " + (v[0] + v[1]) + (v[0] + v[1] === v[2] ? " = " : " < ") + v[2], "Сборът на две страни е по-голям от третата."); }).concat([S("А " + g + "?", "да: " + y[0] + " + " + y[1] + " > " + y[2], "")]) }); }
    if (k === 1) { var m = ri(2, 4), n = ri(2, 6); if (m === n) return genTri(lv); var s = m < n ? "BC > AC > AB" : "BC > AB > AC"; return Q("a" + m + n, "В △ABC ∢A е " + m + " пъти по-голям от ∢B и " + n + " пъти по-голям от ∢C.", s, perm(s), "∢A е най-голям, " + (m < n ? "∢B > ∢C" : "∢C > ∢B") + ". Срещу по-голям ъгъл лежи по-голяма страна: " + s + ".", { ask: "Подреди страните.", wrong: "Коя страна е срещу ∢A?", steps: [S("Подреди ъглите.", m < n ? "∢A > ∢B > ∢C" : "∢A > ∢C > ∢B", "Колкото повече пъти е по-голям ∢A, толкова по-малък е другият."), S("Кои страни лежат срещу тях?", "срещу ∢A — BC, срещу ∢B — AC, срещу ∢C — AB", ""), S("Подреди страните.", s, "Срещу по-голям ъгъл — по-голяма страна.")] }); }
    var O = ["основата е по-голяма", "бедрото е по-голямо", "равни са", "има два случая"], t;
    if (k === 2) { var x = pick([60, ri(20, 88), ri(20, 88), ri(91, 140)]), ans = x === 60 ? O[2] : x > 90 ? O[0] : O[3], b2 = (180 - x) / 2, c2 = 180 - 2 * x, cmp = function (b, t) { return t > b ? O[0] : O[1]; }, w = x === 60 ? "Равнобедрен триъгълник с ъгъл 60° е равностранен." : x > 90 ? "Тъпият ъгъл е срещу основата ⇒ тя е най-голяма." : "Ако " + x + "° е при основата, срещу нея са " + c2 + "° ⇒ " + cmp(x, c2) + ". Ако е срещу основата, другите са по " + num(b2) + "° ⇒ " + cmp(b2, x) + "."; t = Q("i" + x, "Един от ъглите на равнобедрен триъгълник е " + x + "°.", ans, [], w, { ask: "Сравни основата и бедрото.", wrong: "Може ли този ъгъл да е при основата? А срещу нея?", steps: [S("Къде може да е ъгълът?", x > 90 ? "само срещу основата" : "при основата или срещу нея", x > 90 ? "Два тъпи ъгъла не може да има." : ""), S("Какво следва?", w, "Срещу по-голям ъгъл — по-голяма страна."), S("Какъв е отговорът?", ans, "")] }); t.opts = O; return t; }
    var j = ri(2, 6); t = Q("d" + j, "Една от страните на равнобедрен триъгълник е " + j + " пъти по-голяма от друга.", O[1], [], "Ако основата е " + j + "x, бедрата са x и x: x + x ≤ " + j + "x — няма такъв триъгълник. Значи бедрото е по-голямо.", { ask: "Сравни основата и бедрото.", wrong: "Провери неравенството на триъгълника и в двата случая.", steps: [S("Може ли основата да е " + j + "x, а бедрата x?", "не: x + x = 2x, а " + j + "x " + (j === 2 ? "= 2x" : "> 2x"), "Сборът на две страни трябва да е по-голям от третата."), S("А бедрата " + j + "x и основа x?", "да: " + j + "x + x > " + j + "x", ""), S("Какъв е изводът?", O[1], "")] }); t.opts = O; return t;
  }
  // 5. Текстови (задача 2, зад. 7 и 15)
  function FT(l, v, a) { return { label: l + " =", val: Math.round(v * 1000) / 1000, after: a || "" }; }
  function genWord(lv) {
    for (;;) {
      var k = pick(lv === 1 ? [0, 1] : [0, 2, 2]);
      if (k === 0) { var v = ri(8, 30), c = ri(1, 5), h = lv === 1 ? ri(1, 3) : pick([1.5, 2, 2.5, 3, 4]), x = h * (v * v - c * c) / (2 * v), p = v + c, r = v - c, m = lcm(p, r); if (!nice(x * 10) || m > 400) continue; return { key: "b" + [v, c, h], q: "Лодка има скорост в спокойна вода " + v + " km/h, а течението е " + c + " km/h. Туристите трябва да се върнат най-късно " + num(h) + " h след тръгването.", ask: "Колко са скоростите по и срещу течението и на какво най-голямо разстояние могат да се отдалечат?", fields: [FT("по", p, "km/h"), FT("срещу", r, "km/h"), FT("най-много", x, "km")], check: false, noEqCheck: true, why: "По течението " + p + " km/h, срещу — " + r + " km/h. x/" + p + " + x/" + r + " ≤ " + num(h) + " ⇔ " + (m / p + m / r) + "x ≤ " + num(m * h) + " ⇔ x ≤ " + num(x) + " km.", hints: ["Време = път : скорост.", "Сборът на двете времена е най-много " + num(h) + " h."], steps: [S("Колко са скоростите?", v + " + " + c + " = " + p + " km/h и " + v + " − " + c + " = " + r + " km/h", ""), S("Запиши неравенството за времето.", "x/" + p + " + x/" + r + " ≤ " + num(h), "Отиване + връщане."), S("Умножи с " + m + ".", (m / p + m / r) + "x ≤ " + num(m * h), ""), S("Реши.", "x ≤ " + num(x) + " km", "")] }; }
      if (k === 1) { var H = ri(3, 9), a = ri(H + 1, H + 8), s = a * H; return { key: "h" + H + a, q: "Ромб има височина " + H + " cm, а лицето му е по-малко или равно на " + s + " cm².", ask: "Между кои числа е страната му?", fields: [FT("най-малко", H, "cm"), FT("най-много", a, "cm")], check: false, noEqCheck: true, why: "S = a · h ⇒ " + H + "a ≤ " + s + " ⇒ a ≤ " + a + ". Височината не е по-голяма от страната ⇒ a ≥ " + H + ". Значи " + H + " ≤ a ≤ " + a + " cm.", hints: ["S = a · h.", "Може ли височината да е по-голяма от страната?"], steps: [S("Запиши неравенството за лицето.", H + "a ≤ " + s, "S = a · h"), S("Реши.", "a ≤ " + a, ""), S("Как са страната и височината?", "a ≥ " + H, "Перпендикулярът е най-късата отсечка до правата."), S("Запиши отговора.", H + " ≤ a ≤ " + a, "")] }; }
      var d = ri(1, 4) * 3, P = ri(10, 25) * 3, x1 = (P - d) / 3, x2 = (P - 2 * d) / 3; if (x1 <= d || x2 < 1) continue; return { key: "p" + d + "_" + P, q: "Една от страните на равнобедрен триъгълник е с " + d + " cm по-голяма от друга, а периметърът му е " + P + " cm.", ask: "Намери бедрото и в двата случая.", fields: [FT("основата е по-голяма: бедро", x1, "cm"), FT("бедрото е по-голямо: бедро", x2 + d, "cm")], check: false, noEqCheck: true, why: "Ако основата е по-голяма: x + x + x + " + d + " = " + P + " ⇒ x = " + x1 + "; страните са " + x1 + ", " + x1 + ", " + (x1 + d) + " cm. Ако бедрото е по-голямо: x + 2(x + " + d + ") = " + P + " ⇒ x = " + x2 + "; страните са " + (x2 + d) + ", " + (x2 + d) + ", " + x2 + " cm. И в двата случая има триъгълник.", hints: ["По-малката страна е x, по-голямата — x + " + d + ".", "Кое е x — бедрото или основата?"], steps: [S("Случай 1: основата е x + " + d + ".", "3x + " + d + " = " + P + " ⇒ бедрото е " + x1 + " cm", ""), S("Има ли такъв триъгълник?", x1 + " + " + x1 + " = " + 2 * x1 + " > " + (x1 + d) + " — да", "Неравенство на триъгълника."), S("Случай 2: бедрото е x + " + d + ".", "3x + " + 2 * d + " = " + P + " ⇒ x = " + x2 + ", бедрото е " + (x2 + d) + " cm", ""), S("Има ли такъв триъгълник?", (x2 + d) + " + " + x2 + " > " + (x2 + d) + " — да", "")] };
    }
  }
  var MG = { genSolve: genSolve, genInt: genInt, genProp: genProp, genTri: genTri, genWord: genWord, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 142 · Преговор", title: "Неравенства", color: "#7A8F00",
    introRule: "Решаваме като уравнение, но при умножение или деление с <b>отрицателно</b> число знакът се <b>обръща</b>. В триъгълника: срещу по-голяма страна лежи <b>по-голям ъгъл</b>, а сборът на две страни е <b>по-голям</b> от третата.",
    levels: [["основно", "линейни неравенства"], ["като в учебника", "с формули, два случая, лодка"]],
    cards: [{ title: "Реши неравенството", n: 3, kind: "ineq", gen: "genSolve", rule: "Делиш с отрицателно — обърни знака." }, { title: "Цяло решение", n: 3, kind: "inputs", gen: "genInt", rule: "Реши, после виж кое цяло число е най-близо." }, { title: "Свойства", n: 3, kind: "quiz", gen: "genProp", rule: "Само отрицателният множител обръща знака." },
      { title: "В триъгълника", n: 3, kind: "quiz", gen: "genTri", rule: "По-голяма страна — по-голям ъгъл." }, { title: "Текстови задачи", n: 3, kind: "inputs", gen: "genWord", rule: "„Най-късно“, „най-много“ → ≤." }],
    printLead: "Реши.", print: function (lv) { return printFrom([genSolve, genInt, genProp, genTri, genWord])(lv); } };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
