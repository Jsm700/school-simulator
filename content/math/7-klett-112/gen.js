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
  // Урок 112 „Приложение на линейните неравенства“ (стр. 63–64). Сумите са в евро.
  function eur(v) { return v.toFixed(2).replace(".", ",") + " €"; }
  function hm(h) { var m = Math.round(h * 60), H = Math.floor(m / 60); m -= 60 * H; return (H ? H + " h" : "") + (H && m ? " " : "") + (m ? m + " min" : ""); }
  function word(t, key, iq, prob, first, after) { t.key = key; t.iq = iq; t.prob = prob; t.q = null; t.ask = "Запиши отговора като неравенство за x."; t.noSpecial = true; t.steps = [first].concat(t.steps.filter(function (z) { return z.f !== "само x от едната страна"; })); if (t.steps.length < 2) t.steps.push(S("Реши.", solT(t), "")); t.hints = [first.q, iq]; return t; }
  // 1. Геометрия (задача 1)
  function genGeo(lv) {
    var k = pick(lv === 1 ? ["tr", "rect", "tri"] : ["tr", "tr", "inc", "tri"]), o = pick(["<", ">"]), w = o === "<" ? "по-малко" : "по-голямо", x = ri(4, 14) + (lv === 2 ? pick([0, 0.5]) : 0), t, iq;
    if (k === "tr") { var a = ri(Math.ceil(x) + 2, 22), h = 2 * ri(2, 6), s = (a + x) * h / 2; iq = (h / 2) + "(" + a + " + x) " + o + " " + num(s); t = lin(iq, sc(X(1, a), h / 2), T(s), o); t.why = "S = (" + a + " + x) · " + h + " : 2 = " + h / 2 + "(" + a + " + x). " + iq + " ⇔ " + solT(t) + "."; return word(t, k + a + h + x + o, iq, "Голямата основа на трапец е " + a + " cm, височината е " + h + " cm, а малката основа е x cm. За кои x лицето е " + w + " от " + num(s) + " cm²?", S("Как изразяваме лицето чрез x?", iq, "Лице на трапец = (сбор на основите) · височината : 2."), "cm"); }
    if (k === "rect") { var b = ri(3, 12); iq = b + "x " + o + " " + num(b * x); t = lin(iq, X(b, 0), T(b * x), o); t.why = iq + " ⇔ " + solT(t) + "."; return word(t, k + b + x + o, iq, "Едната страна на правоъгълник е " + b + " m, другата е x m. За кои x лицето е " + w + " от " + num(b * x) + " m²?", S("Как изразяваме лицето чрез x?", iq, "Лице = произведението на страните."), "m"); }
    if (k === "tri") { var c = 2 * ri(2, 8); iq = c / 2 + "x " + o + " " + num(c * x / 2); t = lin(iq, X(c / 2, 0), T(c * x / 2), o); t.why = "S = " + c + " · x : 2 = " + c / 2 + "x. " + iq + " ⇔ " + solT(t) + "."; return word(t, k + c + x + o, iq, "Страната на триъгълник е " + c + " cm, а височината към нея е x cm. За кои x лицето е " + w + " от " + num(c * x / 2) + " cm²?", S("Как изразяваме лицето чрез x?", iq, "S = страна · височина : 2."), "cm"); }
    var d = ri(6, 20), e = ri(3, 10), p = pick([10, 20, 25, 30, 40, 50]), S0 = d * e, N = S0 * (100 + p) / 100; iq = e + "(" + d + " + x) ≥ " + num(N); t = lin(iq, sc(X(1, d), e), T(N), "≥"); if (!nice(t.val * 10)) return genGeo(lv); t.why = "Лицето е " + S0 + " cm², увеличено с " + p + "%: " + num(N) + " cm². " + iq + " ⇔ " + solT(t) + "."; return word(t, "inc" + d + e + p, iq, "Правоъгълник е с дължина " + d + " cm и ширина " + e + " cm. Увеличаваме дължината с x cm, а ширината остава. За кои x лицето се увеличава поне с " + p + "%?", S("Колко трябва да е новото лице?", iq, S0 + " · " + num((100 + p) / 100) + " = " + num(N) + "."), "cm");
  }
  // 2. Движение (задача 2, зад. 4 и 5)
  function genMove(lv) {
    var k = pick(lv === 1 ? ["hike", "train"] : ["boat", "boat", "hike", "train"]), Tm, a, b, x, m;
    if (k === "train") { a = 5 * ri(8, 16); b = a + 5 * ri(1, 4); var tt = ri(6, 18) / 5, r = ri(2, 9) * 5, D = (a + b) * tt + r; if (!Number.isInteger(D)) return genMove(lv);
      return { key: "t" + D + a + b, prob: "Два влака тръгват един срещу друг от градове на разстояние " + D + " km. Скоростите им са " + a + " km/h и " + b + " km/h.", ask: "След колко часа разстоянието между тях ще стане по-малко от " + r + " km?", fields: [{ label: "след повече от", val: tt, after: "h" }], check: false, why: "За x часа се приближават с " + (a + b) + "x km. " + D + " − " + (a + b) + "x < " + r + " ⇔ " + (a + b) + "x > " + (D - r) + " ⇔ x > " + num(tt) + ".", hints: ["С колко km се приближават за 1 час?", D + " − " + (a + b) + "x < " + r + "."], steps: [S("С колко се приближават за x часа?", a + "x + " + b + "x = " + (a + b) + "x", ""), S("Какво неравенство получаваме?", D + " − " + (a + b) + "x < " + r, "Остава разстоянието минус изминатото."), S("Прехвърли.", M + (a + b) + "x < " + num(r - D), ""), S("Раздели на " + M + (a + b) + ".", "x > " + num(tt), "Отрицателно число — знакът се обръща.")] }; }
    if (k === "hike") { var P = pick([[3, 5], [3, 6], [4, 6], [2, 3], [4, 12], [2, 6], [3, 2], [4, 5]]); a = Math.min(P[0], P[1]); b = Math.max(P[0], P[1]); } else { var V = pick([[20, 2], [15, 3], [10, 2], [25, 5], [16, 4], [20, 4], [12, 6], [30, 6]]); a = V[0] - V[1]; b = V[0] + V[1]; }
    Tm = pick(lv === 1 ? [2, 4] : [2, 3, 4, 5]); m = a * b / L.gcd(a, b); x = Tm * a * b / (a + b); if (!nice(x * 100)) return genMove(lv);
    var up = m / a, dn = m / b, txt = k === "hike" ? "Група туристи изкачва връх със скорост " + a + " km/h и слиза по същия път със скорост " + b + " km/h. Трябва да се върнат най-много след " + Tm + " h." : "Скоростта на катер в спокойна вода е " + V[0] + " km/h, а на течението — " + V[1] + " km/h. Туристите тръгват по течението и трябва да се върнат най-много след " + Tm + " h.";
    return { key: k + a + b + Tm, prob: txt, ask: "На какво най-голямо разстояние могат да се отдалечат?", fields: [{ label: "", val: A.fix(x), after: "km" }], check: false, why: "Времето е x/" + a + " + x/" + b + " ≤ " + Tm + ". Умножаваме с " + m + ": " + (up + dn) + "x ≤ " + m * Tm + " ⇒ x ≤ " + num(A.fix(x)) + ". Най-много " + num(A.fix(x)) + " km.", hints: [k === "boat" ? "По течението: " + b + " km/h, срещу него: " + a + " km/h." : "Време = път : скорост.", "x/" + a + " + x/" + b + " ≤ " + Tm + "."],
      steps: (k === "boat" ? [S("Какви са скоростите?", "по течението " + b + " km/h,\nсрещу течението " + a + " km/h", V[0] + " + " + V[1] + " и " + V[0] + " − " + V[1] + ".")] : []).concat([S("Какво неравенство получаваме за времето?", "x/" + a + " + x/" + b + " ≤ " + Tm, "Време = път : скорост, x е разстоянието."), S("Умножи с " + m + ".", (up === 1 ? "" : up) + "x + " + (dn === 1 ? "" : dn) + "x ≤ " + m * Tm, "Общото кратно на " + a + " и " + b + "."), S("Реши.", "x ≤ " + num(A.fix(x)), "")]) };
  }
  // 3. Работа (задача 3, зад. 3)
  function genWork(lv) {
    for (;;) { var a = ri(2, 12), b = ri(2, 15), s = pick(lv === 1 ? [["половината", 1, 2], ["цялата", 1, 1]] : [["75%", 3, 4], ["2/3", 2, 3], ["60%", 3, 5], ["половината", 1, 2], ["80%", 4, 5]]), h = s[1] / s[2] * a * b / (a + b), mn = Math.round(h * 60); if (a === b || Math.abs(h * 60 - mn) > 1e-9 || mn < 30) continue; if (lv === 1 && mn % 15) continue;
      var pool = Math.random() < 0.5, m = a * b / L.gcd(a, b), share = s[1] === s[2] ? "1" : s[1] + "/" + s[2], H = Math.floor(mn / 60), R0 = mn % 60, wt = s[0] === "2/3" ? "поне 2/3 от " : "поне " + s[0] + (s[0] === "цялата" ? "" : s[0] === "половината" ? " от " : " от ");
      var what = pool ? (s[0] === "цялата" ? "целия басейн" : wt + "басейна") : (s[0] === "цялата" ? "цялата работа" : wt + "работата");
      return { key: a + "_" + b + s[0] + pool, prob: pool ? "Една тръба пълни басейн за " + a + " h, а друга — за " + b + " h. Отворени са едновременно." : "Един работник свършва дадена работа за " + a + " h, а друг — за " + b + " h. Работят заедно.", ask: "Най-малко за колко време ще " + (pool ? "напълнят " : "свършат ") + what + "?", fields: [{ label: "", val: H, after: "h" }, { label: "", val: R0, after: "min" }], check: false,
        why: "За x часа: x/" + a + " + x/" + b + " ≥ " + share + ". Умножаваме с " + m + ": " + (m / a + m / b) + "x ≥ " + dt(m * s[1] / s[2]) + " ⇒ x ≥ " + (Number.isInteger(h) ? hm(h) : rtext(h) + " h = " + hm(h)) + ".", hints: ["Каква част свършва всеки за 1 час?", "x/" + a + " + x/" + b + " ≥ " + share + "."], steps: [S("Каква част става за 1 час?", "1/" + a + " и 1/" + b, "Цялото е 1."), S("Какво неравенство получаваме за x часа?", "x/" + a + " + x/" + b + " ≥ " + share, "„Поне“ значи ≥."), S("Умножи с " + m + ".", (m / a + m / b) + "x ≥ " + dt(m * s[1] / s[2]), ""), S("Реши и превърни в часове и минути.", "x ≥ " + rtext(h) + " ⇒ " + hm(h), "1 h = 60 min.")] }; }
  }
  // 4. Покупки (задача 4)
  function genShop(lv) {
    var IT = pick([["молив", "молива", "химикалки", "химикалка"], ["тетрадка", "тетрадки", "папки", "папка"], ["кроасан", "кроасана", "сока", "сок"], ["билет", "билета", "напитки", "напитка"]]), a = 5 * ri(6, 24) / 100, b = 5 * ri(8, 36) / 100, k = lv === 1 ? 1 : pick([2, 3]), one = A.fix(a + k * b), n = ri(2, 8), B = Math.ceil(one * n + one * pick([0.1, 0.3, 0.6])), mx = Math.floor(B / one + 1e-9); if (mx < 2 || mx > 9) return genShop(lv);
    var c1 = "Един" + (/а$/.test(IT[0]) ? "а" : "") + " " + IT[0] + " струва " + eur(a) + ", а " + (/а$/.test(IT[3]) ? "една " : "един ") + IT[3] + " — " + eur(b) + ". ";
    return { key: a + "_" + b + k + B, prob: c1 + "Мария има " + B + " € и иска да купи " + (k === 1 ? "по равен брой от двете" : k + " пъти повече " + (IT[2] === "сока" ? "сокове" : IT[2]) + ", отколкото " + { "молив": "моливи", "тетрадка": "тетрадки", "кроасан": "кроасани", "билет": "билети" }[IT[0]]) + ".", ask: "Най-много колко може да купи?", fields: [{ label: { "молив": "моливи:", "тетрадка": "тетрадки:", "кроасан": "кроасани:", "билет": "билети:" }[IT[0]], val: mx }, { label: IT[2] === "сока" ? "сокове:" : IT[2] + ":", val: k * mx }], check: false,
      why: "x от първото и " + (k === 1 ? "x" : k + "x") + " от второто: " + cx(a) + " + " + cx(A.fix(k * b)) + " ≤ " + B + " ⇔ " + cx(one) + " ≤ " + B + ". При x = " + mx + " сумата е " + eur(mx * one) + ", а при x = " + (mx + 1) + " — " + eur((mx + 1) * one) + ", вече повече от " + B + " €. Значи най-много " + mx + " и " + k * mx + ".", hints: ["Нека първите са x. Колко са вторите?", cx(one) + " ≤ " + B + ", а x е естествено число."],
      steps: [S("Как изразяваме броя?", "x и " + (k === 1 ? "x" : k + "x"), ""), S("Какво неравенство получаваме?", cx(a) + " + " + cx(A.fix(k * b)) + " ≤ " + B, "Сумата не бива да надвишава парите."), S("Направи приведение.", cx(one) + " ≤ " + B, ""), S("Кое е най-голямото естествено x?", "x = " + mx, mx + " · " + num(one) + " = " + num(A.fix(mx * one)) + ", а " + (mx + 1) + " · " + num(one) + " = " + num(A.fix((mx + 1) * one)) + ".")] };
  }
  // 5. Числа и точки (зад. 1, 2 и 9)
  function genNum(lv) {
    if (lv === 2 && Math.random() < 0.55) { var n = pick([10, 15, 20, 25, 30]), g = pick([3, 4, 5]), w = pick([1, 2]), p = pick([50, 60, 75, 80]), need = n * g * p / 100, r = (need + w * n) / (g + w), c = Math.ceil(r - 1e-9); if (c > n || !nice(need)) return genNum(lv);
      return { key: "c" + n + g + w + p, prob: "Състезание има " + n + " задачи. За всяка вярно решена се дават " + g + " точки, а за всяка сгрешена или нерешена се отнема" + (w === 1 ? " 1 точка" : "т " + w + " точки") + ". За втория кръг трябват поне " + p + "% от максималния брой точки.", ask: "Най-малко колко задачи трябва да се решат вярно?", fields: [{ label: "", val: c }], check: false, why: "Нужни са " + p + "% от " + n * g + " = " + num(need) + " точки. " + g + "x − " + (w === 1 ? "" : w) + "(" + n + " − x) ≥ " + num(need) + " ⇔ " + (g + w) + "x ≥ " + num(need + w * n) + " ⇒ x ≥ " + dt(r) + ". Най-малкото цяло е " + c + ".", hints: ["Вярно решени са x. Колко са останалите?", "Максимумът е " + n + " · " + g + " = " + n * g + " точки."], steps: [S("Колко точки трябват?", n * g + " · " + num(p / 100) + " = " + num(need), "Максимумът е " + n + " · " + g + " = " + n * g + "."), S("Какво неравенство получаваме?", g + "x " + M + " " + (w === 1 ? "" : w) + "(" + n + " " + M + " x) ≥ " + num(need), "x верни, " + n + " − x останали."), S("Разкрий скобите и прехвърли.", (g + w) + "x ≥ " + num(need + w * n), ""), S("Кое е най-малкото цяло x?", "x = " + c, "x ≥ " + dt(r) + ".")] }; }
    if (Math.random() < 0.5) { var k = ri(3, 9), a = ri(2, 15), m = ri(2, 8), N = k * m + a + ri(1, k), mx = Math.ceil((N - a) / k) - 1; return { key: "n" + k + a + N, prob: "Ако към произведението на едно число и " + k + " прибавим " + a + ", ще получим число, по-малко от " + N + ".", ask: "Кое е най-голямото естествено число, за което е вярно? Колко са всички такива естествени числа?", fields: [{ label: "най-голямо:", val: mx }, { label: "брой:", val: mx }], check: false, why: k + "x + " + a + " < " + N + " ⇔ " + k + "x < " + (N - a) + " ⇔ x < " + dt((N - a) / k) + ". Естествените числа са от 1 до " + mx + " — общо " + mx + ".", hints: [k + "x + " + a + " < " + N + ".", "Естествените числа почват от 1."], steps: [S("Какво неравенство получаваме?", k + "x + " + a + " < " + N, ""), S("Реши.", k + "x < " + (N - a) + " ⇔ x < " + dt((N - a) / k), ""), S("Кои естествени числа са решения?", "от 1 до " + mx + " — общо " + mx, "")] }; }
    var q = ri(2, 5), t0 = ri(3, 12) * (q + 1) + (lv === 2 ? ri(1, q) : 0), v = t0 / (q + 1); if (!nice(v * 10)) return genNum(lv);
    return { key: "s" + q + t0, prob: "В един склад има " + q + " пъти повече картофи, отколкото в друг. Общо са повече от " + t0 + " t.", ask: "Повече от колко тона има във всеки склад?", fields: [{ label: "по-малкият:", val: A.fix(v), after: "t" }, { label: "по-големият:", val: A.fix(q * v), after: "t" }], check: false, why: "x + " + q + "x > " + t0 + " ⇔ " + (q + 1) + "x > " + t0 + " ⇔ x > " + num(A.fix(v)) + ". Във втория са повече от " + q + " · " + num(A.fix(v)) + " = " + num(A.fix(q * v)) + " t.", hints: ["В единия са x, в другия — " + q + "x.", (q + 1) + "x > " + t0 + "."], steps: [S("Как изразяваме количествата?", "x и " + q + "x", ""), S("Какво неравенство получаваме?", "x + " + q + "x > " + t0, ""), S("Реши.", "x > " + num(A.fix(v)), ""), S("А другият склад?", q + "x > " + num(A.fix(q * v)), "Умножаваме с положително число.")] };
  }
  var MG = { genGeo: genGeo, genMove: genMove, genWork: genWork, genShop: genShop, genNum: genNum, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 112", title: "Приложение на линейните неравенства", color: "#7A8F00",
    introRule: "Както при уравненията: <b>означи търсеното с x</b>, изрази останалото и състави неравенство. „Поне“ и „не по-малко“ → <b>≥</b>; „най-много“ и „не повече“ → <b>≤</b>. Накрая провери какво е x: дължина и време са положителни, а броят на моливите е цяло число.",
    levels: [["основно", "едно действие, удобни числа"], ["като в учебника", "течение, проценти, цели стойности"]],
    cards: [{ title: "Геометрия", n: 3, kind: "ineq", gen: "genGeo", rule: "Изрази лицето с x и го сравни." },
      { title: "Движение", n: 2, kind: "inputs", gen: "genMove", rule: "Време = път : скорост. По течението скоростите се събират." },
      { title: "Работа", n: 2, kind: "inputs", gen: "genWork", rule: "За 1 час: 1/a от работата. „Поне“ значи ≥." },
      { title: "Покупки", n: 2, kind: "inputs", gen: "genShop", rule: "Сумата ≤ парите. Броят е естествено число." },
      { title: "Числа и точки", n: 3, kind: "inputs", gen: "genNum", rule: "Състави неравенство, реши, избери подходящите числа." }],
    printLead: "Реши задачите с неравенство.", print: printFrom([genGeo, genMove, genWork, genShop, genNum]) };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
