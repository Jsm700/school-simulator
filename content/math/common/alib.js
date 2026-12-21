// Многочлени за алгебрата в 7. клас (браузър: window.AL; node: require). Едночлен = {c: число, v: {x: 2, y: 1}}, многочлен = масив от едночлени.
(function (root) {
  "use strict";
  var ML = typeof module !== "undefined" && module.exports ? require("./mlib.js") : root.ML;
  var M = ML.M, num = ML.num, ri = ML.ri, nz = ML.nz, pick = ML.pick, shuffle = ML.shuffle;
  var SUP = "⁰¹²³⁴⁵⁶⁷⁸⁹";
  function sup(n) { return n === 1 ? "" : String(n).split("").map(function (d) { return SUP[+d]; }).join(""); }
  function fix(c) { return Math.abs(c - Math.round(c)) < 1e-9 ? Math.round(c) : Math.round(c * 1e9) / 1e9; }
  function vkey(v) { return Object.keys(v).filter(function (k) { return v[k]; }).sort().map(function (k) { return k + v[k]; }).join(""); }
  function vstr(v) { return Object.keys(v).filter(function (k) { return v[k]; }).sort().map(function (k) { return k + sup(v[k]); }).join(""); }
  function deg(v) { var s = 0; for (var k in v) s += v[k]; return s; }
  var ORD = "abcdefghijklmnopqrstuvwxyz";
  function cmp(a, b) { for (var i = 0; i < ORD.length; i++) { var l = ORD[i], d = (b.v[l] || 0) - (a.v[l] || 0); if (d) return d; } return 0; }
  // нормален вид: събира подобните, маха нулите, подрежда
  function norm(terms) {
    var m = {}, o = [];
    terms.forEach(function (t) { var k = vkey(t.v); if (!m[k]) { m[k] = { c: 0, v: clean(t.v) }; o.push(m[k]); } m[k].c = fix(m[k].c + t.c); });
    return o.filter(function (t) { return Math.abs(t.c) > 1e-12; }).sort(cmp);
  }
  function clean(v) { var o = {}; for (var k in v) if (v[k]) o[k] = v[k]; return o; }
  // T(3, "x2y") → [{c: 3, v: {x: 2, y: 1}}];  T(5) → константа
  function T(c, s) { var v = {}; (s || "").replace(/([a-z])(\d*)/g, function (_, l, e) { v[l] = (v[l] || 0) + (e ? +e : 1); }); return [{ c: c, v: v }]; }
  function add() { var a = []; for (var i = 0; i < arguments.length; i++) a = a.concat(arguments[i]); return norm(a); }
  function sc(p, k) { return norm(p.map(function (t) { return { c: t.c * k, v: t.v }; })); }
  function neg(p) { return sc(p, -1); }
  function sub(p, q) { return add(p, neg(q)); }
  function mul() { var r = [{ c: 1, v: {} }]; for (var i = 0; i < arguments.length; i++) { var q = arguments[i], o = []; r.forEach(function (a) { q.forEach(function (b) { var v = {}, k; for (k in a.v) v[k] = a.v[k]; for (k in b.v) v[k] = (v[k] || 0) + b.v[k]; o.push({ c: a.c * b.c, v: v }); }); }); r = norm(o); } return r; }
  function pw(p, n) { var r = [{ c: 1, v: {} }]; for (var i = 0; i < n; i++) r = mul(r, p); return r; }
  function eq(p, q) { return sub(p, q).length === 0; }
  function isConst(p) { return p.length === 0 || (p.length === 1 && !vstr(p[0].v)); }
  function cval(p) { return p.length ? p[0].c : 0; }
  // стойност при дадени променливи: val(p, {x: 2})
  function val(p, env) { var s = 0; p.forEach(function (t) { var m = t.c; for (var k in t.v) m *= Math.pow(env[k], t.v[k]); s += m; }); return fix(s); }
  // текст на едночлен; first — дали е пръв (без „+“ отпред)
  function mt(t, first) {
    var a = Math.abs(t.c), vs = vstr(t.v), body = vs ? (a === 1 ? "" : num(a)) + vs : num(a);
    if (first) return (t.c < 0 ? M : "") + body;
    return (t.c < 0 ? " " + M + " " : " + ") + body;
  }
  function str(p) { if (!p.length) return "0"; return p.map(function (t, i) { return mt(t, i === 0); }).join(""); }
  // текст без подреждане (както е записан): терминте се подават в реда си
  function raw(terms) { var s = ""; terms.forEach(function (t, i) { s += mt(t, i === 0); }); return s || "0"; }
  function m1(p) { return mt(p[0], true); } // едночлен като текст
  function abs1(p) { return [{ c: Math.abs(p[0].c), v: p[0].v }]; }
  function wrapNeg(p) { return p[0].c < 0 ? "(" + m1(p) + ")" : m1(p); } // за степенуване: (−2x)²
  // „(A + B)“ в реда A, B
  function bin(A, B) { return "(" + raw([A[0], B[0]]) + ")"; }
  function binT(A, B) { return raw([A[0], B[0]]); }

  // ---------- формули: всяка има текст, вярно разкриване и типична грешка ----------
  // kind: sq (A + B)², dif (A + B)(A − B), cube (A + B)³, cub (A + B)(A² − AB + B²) = A³ + B³. Знакът е в B.
  function F(kind, A, B) {
    var f = { kind: kind, A: A, B: B };
    var mB = neg(B);
    if (kind === "sq") { f.text = bin(A, B) + "²"; f.exp = pw(add(A, B), 2); f.bad = [add(pw(A, 2), pw(B, 2)), add(pw(A, 2), mul(A, B), pw(B, 2))]; f.name = B[0].c < 0 ? "квадрат на разлика" : "квадрат на сбор";
      f.rule = "(a " + (B[0].c < 0 ? M : "+") + " b)² = a² " + (B[0].c < 0 ? M : "+") + " 2ab + b²"; }
    if (kind === "dif") { f.text = bin(A, B) + bin(A, mB); f.exp = sub(pw(A, 2), pw(B, 2)); f.bad = [add(pw(A, 2), pw(B, 2)), sub(add(pw(A, 2), pw(B, 2)), sc(mul(A, abs1(B)), 2))]; f.name = "произведение на сбор и разлика"; f.rule = "(a + b)(a − b) = a² − b²"; }
    if (kind === "cube") { f.text = bin(A, B) + "³"; f.exp = pw(add(A, B), 3); f.bad = [add(pw(A, 3), pw(B, 3)), add(pw(A, 3), mul(pw(A, 2), B), mul(A, pw(B, 2)), pw(B, 3))]; f.name = B[0].c < 0 ? "куб на разлика" : "куб на сбор";
      f.rule = B[0].c < 0 ? "(a − b)³ = a³ − 3a²b + 3ab² − b³" : "(a + b)³ = a³ + 3a²b + 3ab² + b³"; }
    if (kind === "cub") { var sq = [pw(A, 2)[0], mul(A, mB)[0], pw(B, 2)[0]]; f.text = bin(A, B) + "(" + raw(sq) + ")"; f.exp = add(pw(A, 3), pw(B, 3)); f.bad = [sub(pw(A, 3), pw(B, 3)), pw(add(A, B), 3)];
      f.name = B[0].c < 0 ? "разлика от кубове" : "сбор от кубове"; f.rule = B[0].c < 0 ? "(a − b)(a² + ab + b²) = a³ − b³" : "(a + b)(a² − ab + b²) = a³ + b³"; }
    // грешка „коефициентът не е повдигнат“: (3x)² = 3x²
    if (Math.abs(A[0].c) > 1 && (kind === "sq" || kind === "dif")) { var A1 = [{ c: A[0].c, v: pw(A, 2)[0].v }]; f.bad.push(kind === "sq" ? add(A1, sc(mul(A, B), 2), pw(B, 2)) : sub(A1, pw(B, 2))); }
    f.bad = f.bad.filter(function (b) { return !eq(b, f.exp); });
    return f;
  }
  // случаен едночлен за A или B: lv 1 — kx или число; lv 2 — и с две променливи, по-високи степени
  function rmono(lv, letter, opt) {
    opt = opt || {};
    var k = opt.k || (lv === 1 ? pick([1, 1, 2, 3, 4, 5]) : pick([1, 2, 3, 4, 5, 6, 7])), e = opt.e || (lv === 1 ? 1 : pick([1, 1, 2]));
    return T(k, letter ? letter + (e > 1 ? e : "") : "");
  }
  // поле за всеки коефициент на шаблон: tpl = ["x3","x2","x",""]
  function coefFields(p, tpl) {
    return tpl.map(function (s, i) { var t = T(1, s)[0], m = p.filter(function (u) { return vkey(u.v) === vkey(t.v); })[0];
      return { label: "", val: m ? m.c : 0, after: s ? vstr(t.v) : "" }; });
  }
  // шаблон от многочлен (всички степени на главната променлива до степента му), напр. x³ … 1
  function tplOf(p, x, n) { var o = []; for (var i = n; i >= 0; i--) o.push(i ? x + (i > 1 ? i : "") : ""); return o; }
  function uniqStr(arr) { var o = []; arr.forEach(function (s) { if (o.indexOf(s) < 0) o.push(s); }); return o; }


  // ---------- „хвани грешката“ при опростяване ----------
  // parts: [{s: +1/−1, k: едночлен или null, f: формула от F() или {text, exp, bad}}]
  function ptext(parts, fn) { return parts.map(function (P, i) { var t = (P.k ? (Math.abs(P.k[0].c) === 1 && !vstr(P.k[0].v) ? "" : m1(abs1(P.k))) : "") + fn(P, i);
    return (i === 0 ? (P.s < 0 ? M : "") : (P.s < 0 ? " " + M + " " : " + ")) + t; }).join(""); }
  function expr(parts) { return ptext(parts, function (P) { return P.f.text; }); }
  function value(parts) { return add.apply(null, parts.map(function (P) { return sc(mul(P.k || T(1), P.f.exp), P.s); })); }
  function chain(parts, kind, opts) {
    var exps = parts.map(function (P) { return P.f.exp; }), bad = -1, why = "";
    var cand = parts.map(function (P, i) { return i; }).filter(function (i) { return parts[i].f.bad && parts[i].f.bad.length; });
    var minus = parts.map(function (P, i) { return i; }).filter(function (i) { return parts[i].s < 0 && mul(parts[i].k || T(1), parts[i].f.exp).length > 1; });
    if (!kind) kind = pick(["formula", "formula", "sign", "combine"]);
    if (kind === "sign" && !minus.length) kind = "formula";
    if (kind === "formula" && !cand.length) kind = "combine";
    if (kind === "combine" && opts && opts.first) kind = "first";
    if (kind === "formula") { var i = pick(cand), P = parts[i]; exps = exps.slice(); exps[i] = pick(P.f.bad); bad = 1;
      why = "Грешката е в ред 2: " + P.f.text + " не е " + str(P.f.bad.indexOf(exps[i]) >= 0 ? exps[i] : exps[i]) + ". " + (P.f.note ? P.f.note + " " : P.f.rule ? "Формулата е " + P.f.rule + ". " : "") + "Вярно: " + P.f.text + " = " + str(P.f.exp) + "."; }
    var l1 = ptext(parts, function (P, i) { return P.f.plain && !P.k ? str(exps[i]) : "(" + str(exps[i]) + ")"; });
    var firsts = parts.map(function (P, i) { return i; }).filter(function (i) { return parts[i].k && parts[i].f.exp.length > 1; });
    if (kind === "first" && !firsts.length) kind = "sign";
    if (kind === "sign" && !minus.length) kind = "combine";
    var fi = kind === "first" ? pick(firsts) : -1;
    var terms = []; parts.forEach(function (P, i) { var e = i === fi ? exps[i].map(function (t, j) { return j === 0 ? mul(P.k, [t])[0] : t; }) : mul(P.k || T(1), exps[i]); e.forEach(function (t, j) { terms.push({ c: t.c * P.s, v: t.v, part: i, j: j }); }); });
    if (kind === "first") { why = "Грешката е в ред 3: " + m1(parts[fi].k) + " трябва да умножи ВСЕКИ член в скобата, не само първия."; }
    if (kind === "sign") { var mi = pick(minus); bad = 2; terms = terms.map(function (t) { return t.part === mi && t.j > 0 ? { c: -t.c, v: t.v } : t; });
      why = "Грешката е в ред 3: минусът пред скобата сменя знака на ВСИЧКИ членове в нея, а тук е сменен само на първия."; }
    var l2 = raw(terms), res = norm(terms);
    if (kind === "combine") { var r = res.slice(), q = ri(0, r.length - 1); if (!r.length) r = [{ c: 0, v: {} }];
      r[q] = { c: r[q].c + (Math.random() < 0.5 ? 1 : -1) * (Math.abs(r[q].c) > 2 ? 2 : 1), v: r[q].v }; res = norm(r); bad = 3;
      why = "Грешката е в ред 4: при събирането на подобните членове. Вярно: " + str(norm(terms)) + "."; }
    var lines = [expr(parts) + " =", "= " + l1, "= " + l2, "= " + str(res)];
    if (kind === "first") bad = 2;
    if (parts.every(function (P) { return P.f.poly; })) { lines.splice(1, 1); if (bad > 0) bad--; }
    why = why.replace(/ред \d/, "ред " + (bad + 1));
    return { lines: lines, bad: bad, why: why, key: lines.join("|"), res: res };
  }

  // едночлен, записан като произведение на множители със степени: [{m: едночлен, p: степен}]
  function fac(c, s, p) { return { m: T(c, s), p: p || 1 }; }
  function ftext(f, i) { var t = m1(f.m), simple = /^[a-z]$/.test(t) || /^\d+$/.test(t);
    if (f.p === 1) return i > 0 && f.m[0].c < 0 ? "(" + t + ")" : t; return (simple ? t : "(" + t + ")") + sup(f.p); }
  function ptxt(fs) { return fs.map(ftext).join(" · "); }
  function pval(fs) { return mul.apply(null, fs.map(function (f) { return pw(f.m, f.p); })); }
  function mdeg(p) { return p.length ? deg(p[0].v) : 0; }
  var AL = { T: T, add: add, sub: sub, mul: mul, sc: sc, neg: neg, pw: pw, eq: eq, norm: norm, str: str, raw: raw, mt: mt, m1: m1, abs1: abs1, wrapNeg: wrapNeg, bin: bin, binT: binT,
    F: F, rmono: rmono, coefFields: coefFields, tplOf: tplOf, val: val, isConst: isConst, cval: cval, vstr: vstr, vkey: vkey, sup: sup, uniqStr: uniqStr, fix: fix, expr: expr, value: value, chain: chain, ptext: ptext, fac: fac, ftext: ftext, ptxt: ptxt, pval: pval, mdeg: mdeg, deg: deg };
  if (typeof module !== "undefined" && module.exports) module.exports = AL; else root.AL = AL;
})(this);
