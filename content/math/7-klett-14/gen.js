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
  // Урок 14 „Умножение и степенуване на едночлени“ (стр. 32–33)
  var VS = [["x", "y"], ["a", "b"], ["x", "y", "z"], ["a", "b", "c"]];
  function rm(vs, c) { var s = ""; vs.forEach(function (v) { var e = ri(0, 3); if (e) s += v + (e > 1 ? e : ""); }); return T(c, s || vs[0] + "2"); }
  function vtxt(v) { return A.vstr(v) || "1"; }
  // 1. Умножи
  function genMul(lv) {
    var vs = pick(VS), a = rm(vs, nz(-6, 6)), b = rm(vs, lv === 1 ? ri(2, 6) : A.fix(nz(-5, 5) * pick([1, 1, 0.5, 0.2]))), p = mul(a, b), q = "(" + m1(a) + ")(" + m1(b) + ")", k = p[0];
    var ev = {}; for (var x in a[0].v) ev[x] = a[0].v[x]; for (x in b[0].v) ev[x] = (ev[x] || 1) * b[0].v[x];
    var w = [str([{ c: k.c, v: ev }]), str([{ c: A.fix(a[0].c + b[0].c), v: k.v }]), str([{ c: -k.c, v: k.v }])];
    return Q(q, q + " = ?", str(p), shuffle(w), q + " = " + num(a[0].c) + " · " + L.pn(b[0].c) + " · (буквите) = " + str(p) + ".",
      { ask: "Умножи.", wrong: "Не е това. Умножи коефициентите, а показателите на еднаквите букви СЪБЕРИ.", steps: [S("Умножи коефициентите.", num(a[0].c) + " · " + L.pn(b[0].c) + " = " + num(k.c), "Знакът: минус по плюс е минус."), S("Събери показателите на еднаквите букви.", vtxt(k.v), "aᵐ · aⁿ = aᵐ⁺ⁿ"), S("Резултатът:", str(p), "")] });
  }
  // 2. Степенувай
  function genPow(lv) {
    var vs = pick(VS).slice(0, lv === 1 ? 2 : 3), m = rm(vs, pick(lv === 1 ? [1, 2, 3, -2] : [2, 3, -2, -1, 0.5])), n = lv === 1 ? pick([2, 3]) : pick([2, 3, 4]); if (Math.abs(Math.pow(m[0].c, n)) > 100) n = 2;
    var r = pw(m, n), q = "(" + m1(m) + ")" + A.sup(n), ks = Object.keys(r[0].v).sort();
    var f = [{ label: "коефициент:", val: r[0].c }].concat(ks.map(function (v) { return { label: "показател на " + v + ":", val: r[0].v[v] }; }));
    return { key: q, q: q + " = ?", ask: "Попълни коефициента и показателите.", fields: f, check: false, noEqCheck: true, why: q + " = " + str(r) + ": коефициентът (" + num(m[0].c) + ")" + A.sup(n) + " = " + num(r[0].c) + ", показателите × " + n + ".",
      hints: ["Повдигни коефициента: (" + num(m[0].c) + ")" + A.sup(n) + ".", "Показателите се УМНОЖАВАТ по " + n + "."],
      steps: [S("Повдигни коефициента.", "(" + num(m[0].c) + ")" + A.sup(n) + " = " + num(r[0].c), m[0].c < 0 ? "Отрицателно на четна степен — плюс, на нечетна — минус." : ""), S("Умножи показателите по " + n + ".", vtxt(r[0].v), "(aᵐ)ⁿ = aᵐⁿ"), S("Резултатът:", str(r), "")] };
  }
  // 3. Раздели
  function genDiv(lv) {
    var vs = pick(VS).slice(0, 2), b = rm(vs, ri(1, 4)), qm = rm(vs, nz(-5, 5)), A0 = mul(b, qm), whole = lv === 1 || Math.random() < 0.6;
    if (!whole) { var big = {}, x; for (x in b[0].v) big[x] = b[0].v[x]; var v0 = vs[pick([0, 1])]; big[v0] = (A0[0].v[v0] || 0) + 1; b = [{ c: b[0].c, v: big }]; }
    var q = "(" + m1(A0) + ") : (" + m1(b) + ")", nm = {}, den = {}, c = A.fix(A0[0].c / b[0].c), ans, w;
    vs.forEach(function (v) { var d = (A0[0].v[v] || 0) - (b[0].v[v] || 0); if (d > 0) nm[v] = d; if (d < 0) den[v] = -d; });
    var sumv = {}; vs.forEach(function (v) { var e = (A0[0].v[v] || 0) + (b[0].v[v] || 0); if (e) sumv[v] = e; });
    if (whole) { ans = str([{ c: c, v: nm }]); w = [str([{ c: c, v: sumv }]), str([{ c: -c, v: nm }]), str([{ c: A.fix(A0[0].c - b[0].c), v: nm }])]; }
    else { var g = L.gcd(A0[0].c, b[0].c), pn = A0[0].c / g, qd = b[0].c / g; if (qd < 0) { pn = -pn; qd = -qd; }
      var nt = (Math.abs(pn) === 1 && A.vstr(nm) ? (pn < 0 ? M : "") : num(pn)) + A.vstr(nm), dt = (qd === 1 ? "" : qd) + A.vstr(den); ans = nt + "/" + (dt.length > 1 ? "(" + dt + ")" : dt);
      w = [str([{ c: c, v: nm }]), str([{ c: c, v: sumv }]), nt + "/" + (A.vstr(den).length > 1 ? "(" + A.vstr(den) + ")" : A.vstr(den)) === ans ? nt + "/" + (qd + 1) + A.vstr(den) : nt + "/" + (A.vstr(den).length > 1 ? "(" + A.vstr(den) + ")" : A.vstr(den))]; }
    return Q(q, q + " = ?", ans, w, q + " = " + ans + "." + (whole ? "" : " В знаменателя остава буква — резултатът не е едночлен (не е цял израз)."),
      { ask: "Раздели.", wrong: "Не е това. Раздели коефициентите и ИЗВАДИ показателите: aᵐ : aⁿ = aᵐ⁻ⁿ. Ако в делителя дадена буква е на по-висока степен — тя остава в знаменателя.",
        steps: [S("Раздели коефициентите.", num(A0[0].c) + " : " + num(b[0].c), "Съкрати, ако не се дели точно."), S("Извади показателите.", "aᵐ : aⁿ = aᵐ⁻ⁿ", whole ? "" : "Където в делителя показателят е по-голям, буквата остава долу."), S("Резултатът:", ans, "")] });
  }
  // 4. Опрости и пресметни
  function genVal(lv) {
    var x = nz(-2, 3), y = nz(-2, 2), c = nz(-3, 4), e1 = ri(1, 2), e2 = ri(1, 3), n = pick([2, 3]);
    var a = T(c, "x" + (e1 > 1 ? e1 : "")), b = T(1, "xy" + (e2 > 1 ? e2 : "")), r = mul(a, pw(b, n)), q = m1(a) + "(xy" + (e2 > 1 ? A.sup(e2) : "") + ")" + A.sup(n), v = A.val(r, { x: x, y: y });
    if (Math.abs(v) > 5000) return genVal(lv);
    return { key: q + x + y, q: q, ask: "Опрости и пресметни при x = " + num(x) + ", y = " + num(y) + ".", fields: [{ label: "=", val: v, wide: true }], check: false, noEqCheck: true,
      why: q + " = " + str(r) + ". При x = " + num(x) + ", y = " + num(y) + ": " + num(v) + ".", hints: ["Първо опрости: " + str(r) + ".", "Отрицателно число на четна степен е положително."],
      steps: [S("Опрости.", str(r), "Степенувай, после умножи."), S("Замести x = " + num(x) + ", y = " + num(y) + ".", num(v), "Отрицателно число на четна степен е положително.")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) {
    var vs = pick(VS).slice(0, 2), a = rm(vs, nz(-3, 4)), b = rm(vs, pick([2, 3, -2])), n = pick([2, 3]), r1 = pw(b, n), r = mul(a, r1), kind = pick(["coef", "exp", "add"]), L1 = str(r1), res = r, bad, why;
    var q = m1(a) + " · (" + m1(b) + ")" + A.sup(n);
    if (kind === "coef") { var w = [{ c: b[0].c * n, v: r1[0].v }]; L1 = str(w); res = mul(a, w); bad = 1; why = "Грешката е в ред 2: (" + num(b[0].c) + ")" + A.sup(n) + " = " + num(Math.pow(b[0].c, n)) + ", не " + num(b[0].c * n) + "."; }
    else if (kind === "exp") { var ev = {}; for (var x in b[0].v) ev[x] = b[0].v[x] + n; var w2 = [{ c: r1[0].c, v: ev }]; L1 = str(w2); res = mul(a, w2); bad = 1; why = "Грешката е в ред 2: при степен на степен показателите се умножават, не се събират."; }
    else { var mv = {}; for (var y in a[0].v) mv[y] = a[0].v[y]; for (y in r1[0].v) mv[y] = (mv[y] || 1) * r1[0].v[y]; res = [{ c: r[0].c, v: mv }]; bad = 2; why = "Грешката е в ред 3: при умножение показателите на еднаквите букви се събират. Вярно: " + str(r) + "."; }
    if (A.eq(res, r) && kind !== "exp") return genCatch(lv);
    return { key: q + kind, lines: [q + " =", "= " + m1(a) + " · " + (L1.charAt(0) === M ? "(" + L1 + ")" : L1), "= " + str(res)], bad: bad, why: why };
  }

  var MG = { genMul: genMul, genPow: genPow, genDiv: genDiv, genVal: genVal, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 14", title: "Умножение и степенуване на едночлени", color: "#D0461F",
    introRule: "<b>Умножение</b>: коефициентите се умножават, показателите на еднаквите букви се <b>събират</b>: (3x²y)(2xy³) = 6x³y⁴. <b>Степенуване</b>: (2x²yz⁴)³ = 8x⁶y³z¹² — показателите се <b>умножават</b>. <b>Деление</b>: показателите се <b>изваждат</b>; понякога резултатът не е едночлен.",
    levels: [["основно", "цели коефициенти, по две букви"], ["като в учебника", "три букви, дробни коефициенти, деление с остатък в знаменателя"]],
    cards: [
      { title: "Умножи", n: 4, kind: "quiz", gen: "genMul", rule: "Коефициент × коефициент; показателите на еднаквите букви — събери." },
      { title: "Степенувай", n: 3, kind: "inputs", gen: "genPow", rule: "Повдигни коефициента; показателите умножи по степента." },
      { title: "Раздели", n: 3, kind: "quiz", gen: "genDiv", rule: "Коефициент : коефициент; показателите — извади." },
      { title: "Опрости и пресметни", n: 3, kind: "inputs", gen: "genVal", rule: "Първо нормален вид, после замести." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "(−2x)³ = −8x³; (x²)³ = x⁶; x² · x³ = x⁵." }
    ],
    printLead: "Пресметни и приведи в нормален вид.",
    print: printFrom([genMul, genPow, genDiv, genVal])
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
