// Генератори на задачи за урок 43 „Уравнението ax + b = 0“ (Клет, 7 кл.)
// Работи и в браузъра (window.MG), и в node (module.exports) за тестове.
(function (root) {
  "use strict";
  var M = "−"; // истински минус

  function ri(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }
  function nz(a, b) { var v; do { v = ri(a, b); } while (v === 0); return v; }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a || 1; }

  // число → текст с истински минус
  function num(n) { return n < 0 ? M + Math.abs(n) : String(n); }
  // число в скоби, ако е отрицателно: −2 → "(−2)"
  function pn(n) { return n < 0 ? "(" + num(n) + ")" : String(n); }
  // дроб p/q → съкратен текст
  function frac(p, q) {
    if (q < 0) { p = -p; q = -q; }
    var g = gcd(p, q); p /= g; q /= g;
    return q === 1 ? num(p) : num(p) + "/" + q;
  }
  // коефициент пред x: 1→"x", −1→"−x"
  function cx(k) { return k === 1 ? "x" : k === -1 ? M + "x" : num(k) + "x"; }
  // поредица от членове [[коеф, "x" | ""], ...] → "3x − 5 + x"
  function expr(terms) {
    var out = "";
    terms.forEach(function (t, i) {
      var k = t[0], v = t[1];
      if (k === 0 && terms.length > 1) return;
      var body = v ? (Math.abs(k) === 1 ? v : Math.abs(k) + v) : String(Math.abs(k));
      if (out === "") out = (k < 0 ? M : "") + body;
      else out += (k < 0 ? " " + M + " " : " + ") + body;
    });
    return out || "0";
  }
  // " + 5" / " − 5" / "" — за добавяне на число след нещо
  function plus(n) { return n === 0 ? "" : (n < 0 ? " " + M + " " : " + ") + Math.abs(n); }

  // Разчитане на детски отговор: "−3", "-3", "3/2", "1,5", " 4 "
  function parse(s) {
    s = String(s || "").trim().replace(/−/g, "-").replace(/,/g, ".").replace(/\s+/g, "");
    if (/^x=/.test(s)) s = s.slice(2);
    var m = s.match(/^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/);
    if (m) { var d = parseFloat(m[2]); return d === 0 ? NaN : parseFloat(m[1]) / d; }
    if (/^-?\d+(\.\d+)?$/.test(s)) return parseFloat(s);
    return NaN;
  }
  function same(s, value) { var v = parse(s); return !isNaN(v) && Math.abs(v - value) < 1e-9; }

  // ---------- 1. Кой случай? ----------
  function genCase() {
    var kind = pick(["one", "one", "none", "all"]);
    var a, b, text, why, k, m;
    if (kind === "one") {
      a = nz(-9, 9); b = a * ri(-6, 6); if (Math.random() < 0.3) b = nz(-12, 12);
      text = cx(a) + " = " + num(b);
      why = "a ≠ 0, значи един корен: x = " + frac(b, a);
    } else {
      var form = pick(["zero", "same", "bracket"]);
      k = ri(2, 7); m = nz(-6, 6);
      b = kind === "none" ? nz(-15, 15) : 0;
      if (form === "zero") { text = "0\u00b7x = " + num(b); }
      else if (form === "same") { text = cx(k) + " " + M + " " + cx(k) + " = " + num(b); }
      else { // k(x + m) = kx + k·m + b
        text = num(k) + "(x" + plus(m) + ") = " + cx(k) + plus(k * m + b);
      }
      var tail = form === "zero" ? "" : "x-овете се унищожават и остава ";
      why = kind === "none"
        ? tail + "0\u00b7x = " + num(b) + " — 0 по което и да е число е 0, значи няма решение"
        : tail + "0\u00b7x = 0 — 0 по всяко число е 0, значи всяко число е решение";
      if (form === "zero") why = why.charAt(0).toUpperCase() + why.slice(1);
    }
    return { text: text, answer: kind, why: why };
  }

  // ---------- общ шаблон: k(x − m) + n = jx + R с корен r ----------
  function genKM() {
    var k, m, n, j, r, R;
    k = ri(2, 6); m = nz(-6, 6); n = nz(-9, 9); r = nz(-7, 7);
    do { j = ri(1, 9); } while (j === k);
    R = k * (r - m) + n - j * r;
    return { k: k, m: m, n: n, j: j, r: r, R: R };
  }
  function kmText(e) {
    var left = num(e.k) + "(x" + plus(-e.m) + ")" + plus(e.n);
    var right = cx(e.j) + plus(e.R);
    return left + " = " + right;
  }
  function kmLeft(e, x) { return e.k * (x - e.m) + e.n; }
  function kmRight(e, x) { return e.j * x + e.R; }

  // ---------- 2. Полурешено ----------
  function genHalf() {
    var e = genKM();
    var km = e.k * e.m;            // k·m (със знак)
    var coef = e.k - e.j;
    var rhs = e.R + km - e.n;
    // стъпка 1: kx − km + n = jx + R   (празно: числото след kx, със знак)
    return {
      eq: kmText(e),
      steps: [
        { label: "Разкрий скобата", signed: true, pre: cx(e.k), blank: -km, post: plus(e.n) + " = " + cx(e.j) + plus(e.R),
          hint: num(e.k) + " · " + pn(-e.m) + " = " + num(-km) },
        { label: "x вляво, числата вдясно", pre: "(", blank: coef, post: ")x = " + num(rhs),
          hint: num(e.k) + " " + M + " " + e.j + " = " + num(coef) },
        { label: "Раздели", pre: "x = ", blank: e.r, post: "",
          hint: "x = " + num(rhs) + "/" + pn(coef) + " = " + num(e.r) },
      ],
      root: e.r,
      check: "Проверка при x = " + num(e.r) + ":  лява " + num(kmLeft(e, e.r)) + ",  дясна " + num(kmRight(e, e.r)),
    };
  }

  // ---------- 3. Хвани грешката ----------
  // a(x + p) − (bx − q) = c
  function genCatch() {
    var a, b, p, q, r, c, err;
    a = ri(2, 6); do { b = ri(1, 5); } while (b === a); p = nz(-6, 6); q = ri(1, 9); r = nz(-6, 6);
    c = a * (r + p) - (b * r - q);
    err = pick(["sign", "move", "combine", "divide"]);
    var eq = num(a) + "(x" + plus(p) + ") " + M + " (" + cx(b) + " " + M + " " + q + ") = " + num(c);
    // ред 1: ax + ap − bx ± q
    var qTerm = err === "sign" ? -q : q;
    var L1 = expr([[a, "x"], [a * p, ""], [-b, "x"], [qTerm, ""]]) + " = " + num(c);
    // ред 2: (коеф)x = дясно
    var coef = err === "combine" ? a + b : a - b;
    if (coef === 1) return genCatch();
    var rhs = err === "move" ? c + a * p - qTerm : c - a * p - qTerm;
    var L2 = cx(coef) + " = " + num(rhs);
    // ред 3: x = дясно / коеф
    var L3 = err === "divide" ? "x = " + num(rhs - coef) : "x = " + frac(rhs, coef);
    if (err === "divide" && rhs - coef === rhs / coef) return genCatch(); // грешката случайно дава верния отговор
    var wrong = { sign: 1, move: 2, combine: 2, divide: 3 }[err];
    var why = {
      sign: "Минусът пред скобата сменя знака на ВСИЧКИ членове вътре: " + M + "(" + cx(b) + " " + M + " " + q + ") = " + M + cx(b) + " + " + q + ".",
      move: "Когато число мине от другата страна, сменя знака си: " + num(a * p) + " вляво става " + num(-a * p) + " вдясно.",
      combine: num(a) + "x " + M + " " + b + "x = " + cx(a - b) + ", не " + cx(a + b) + ".",
      divide: "От " + cx(coef) + " = " + num(rhs) + " се ДЕЛИ на " + num(coef) + ", не се изважда.",
    }[err];
    return { eq: eq, lines: [L1, L2, L3], wrong: wrong, why: why, root: r };
  }

  // ---------- 4. Провери корена ----------
  function genCheck() {
    var e = genKM();
    var good = Math.random() < 0.5;
    var x = good ? e.r : e.r + pick([-2, -1, 1, 2]);
    return { eq: kmText(e), x: x, left: kmLeft(e, x), right: kmRight(e, x), ok: kmLeft(e, x) === kmRight(e, x),
      lhs: num(e.k) + "(x" + plus(-e.m) + ")" + plus(e.n), rhs: cx(e.j) + plus(e.R) };
  }

  // ---------- 5. Сама ----------
  function genSolo() {
    var t = pick(["frac", "frac", "km", "special"]);
    if (t === "km") { var e = genKM(); return { eq: kmText(e), kind: "one", root: e.r,
      hints: ["Разкрий скобата: " + num(e.k) + "·x и " + num(e.k) + "·" + pn(-e.m) + ".", "После x вляво, числата вдясно — и не забравяй да смениш знака на това, което пренасяш."] }; }
    if (t === "special") {
      var k = ri(2, 6), m = nz(-6, 6), none = Math.random() < 0.5;
      var n = none ? k * m + nz(-5, 5) : k * m;
      // k(x + m) − kx = n  →  0·x = n − km
      return { eq: num(k) + "(x" + plus(m) + ") " + M + " " + cx(k) + " = " + num(n), kind: none ? "none" : "all",
        hints: ["Разкрий скобата и събери x-овете. Какво става с тях?"] };
    }
    // (x + a)/p + (x − b)/q = c, корен цяло число, c цяло
    var p, q, a, b, r, c, tries = 0;
    do {
      p = pick([2, 3, 4, 5, 6]); do { q = pick([2, 3, 4, 5, 6]); } while (q === p);
      r = nz(-8, 8); a = nz(-7, 7); b = nz(-7, 7); tries++;
    } while (((r + a) % p !== 0 || (r - b) % q !== 0) && tries < 500);
    if ((r + a) % p !== 0 || (r - b) % q !== 0) return genSolo();
    c = (r + a) / p + (r - b) / q;
    var L = p * q / gcd(p, q), k1 = L / p === 1 ? "" : String(L / p), k2 = L / q === 1 ? "" : String(L / q);
    return { eq: "(x" + plus(a) + ")/" + p + " + (x" + plus(-b) + ")/" + q + " = " + num(c), kind: "one", root: r,
      hints: ["НОК(" + p + "; " + q + ") = " + L + ". Допълнителни множители:\n" + L + " : " + p + " = " + (L / p) + ",   " + L + " : " + q + " = " + (L / q) + ",   за " + num(c) + " вдясно — " + L,
        "Привеждаш към общ знаменател " + L + ":\n{" + (k1 ? k1 + "(x" + plus(a) + ")" : "x" + plus(a)) + "}/" + L + " + {" + (k2 ? k2 + "(x" + plus(-b) + ")" : "x" + plus(-b)) + "}/" + L + " = " + num(L * c) + "/" + L,
        "Знаменателите са равни — махаш ги (умножаваш двете страни по " + L + "):\n" + k1 + "(x" + plus(a) + ") + " + k2 + "(x" + plus(-b) + ") = " + num(L * c) + "\nОттук е като в карта 2."],
      lcm: L, p: p, q: q, a: a, b: b, c: c };
  }


  // ================= НИВО 2 — като в учебника =================
  var SQ = "²";
  function bx(k, inner) { return (k === 1 ? "" : String(k)) + "(" + inner + ")"; } // 3(x + 2) / (x + 2)
  function xin(A) { return "x" + plus(A); }                                         // "x + A"

  // --- 1. Кой случай? (x² се унищожава или x изчезва след скобите)
  function genCase2() {
    var f = pick(["xx", "sq", "diff", "kk", "sqsq"]), a = nz(-6, 6), text, coef, cst, kind, steps;
    if (f === "xx") {        // x(x + a) − x² = b   →  a·x = b
      var b = a * ri(-5, 5); text = "x(" + xin(a) + ") " + M + " x" + SQ + " = " + num(b);
      coef = a; cst = b; steps = "x" + SQ + plus(a).replace(/(\d+)$/, "$1x") + " " + M + " x" + SQ + " = " + num(b);
    } else if (f === "sq") { // (x + a)² − x² = c   →  2a·x = c − a²
      var r = ri(-5, 5), c = 2 * a * r + a * a; text = "(" + xin(a) + ")" + SQ + " " + M + " x" + SQ + " = " + num(c);
      coef = 2 * a; cst = c - a * a; steps = "x" + SQ + plus(2 * a).replace(/(\d+)$/, "$1x") + plus(a * a) + " " + M + " x" + SQ + " = " + num(c);
    } else if (f === "sqsq") { // (x + a)² − (x − a)² = c  →  4a·x = c
      var r2 = ri(-4, 4), c2 = 4 * a * r2; text = "(" + xin(a) + ")" + SQ + " " + M + " (" + xin(-a) + ")" + SQ + " = " + num(c2);
      coef = 4 * a; cst = c2; steps = "(x" + SQ + plus(2 * a).replace(/(\d+)$/, "$1x") + plus(a * a) + ") " + M + " (x" + SQ + plus(-2 * a).replace(/(\d+)$/, "$1x") + plus(a * a) + ") = " + num(c2);
    } else if (f === "diff") { // (x + a)(x − a) − x² = n  →  0·x = n + a²
      var none = Math.random() < 0.5, n = none ? -a * a + nz(-6, 6) : -a * a;
      text = "(" + xin(a) + ")(" + xin(-a) + ") " + M + " x" + SQ + " = " + num(n);
      coef = 0; cst = n + a * a; steps = "x" + SQ + " " + M + " " + (a * a) + " " + M + " x" + SQ + " = " + num(n);
    } else {                   // k(x + m) − k(x − p) = c  →  0·x = c − k(m + p)
      var k = ri(2, 6), m = nz(-6, 6), p = nz(-6, 6), none2 = Math.random() < 0.5, c3 = k * (m + p) + (none2 ? nz(-6, 6) : 0);
      text = num(k) + "(" + xin(m) + ") " + M + " " + num(k) + "(" + xin(-p) + ") = " + num(c3);
      coef = 0; cst = c3 - k * (m + p); steps = cx(k) + plus(k * m) + " " + M + " " + cx(k) + plus(k * p) + " = " + num(c3);
    }
    kind = coef !== 0 ? "one" : (cst === 0 ? "all" : "none");
    var red = (coef === 0 ? "0·x" : cx(coef)) + " = " + num(cst);
    var why = "Разкрий скобите: " + steps + "  →  " + red + "  →  " +
      (kind === "one" ? "един корен: x = " + frac(cst, coef) : kind === "none" ? "няма решение" : "всяко число е решение");
    return { text: text, answer: kind, why: why };
  }

  // общ шаблон с дроби: (x + A)/p − (x + B)/q = c, цял корен r
  function genFr() {
    var p, q, A, B, r, t = 0;
    do {
      p = pick([2, 3, 4, 5, 6]); do { q = pick([2, 3, 4, 5, 6, 8]); } while (q === p);
      r = nz(-8, 8); A = nz(-7, 7); B = nz(-7, 7); t++;
    } while (((r + A) % p !== 0 || (r + B) % q !== 0) && t < 800);
    if ((r + A) % p !== 0 || (r + B) % q !== 0) return genFr();
    var L = p * q / gcd(p, q), k1 = L / p, k2 = L / q, c = (r + A) / p - (r + B) / q;
    return { p: p, q: q, A: A, B: B, r: r, L: L, k1: k1, k2: k2, c: c,
      eq: "(" + xin(A) + ")/" + p + " " + M + " (" + xin(B) + ")/" + q + " = " + num(c) };
  }

  // --- 2. Полурешено с дроби
  function genHalf2() {
    var e = genFr(), coef = e.k1 - e.k2, R = e.L * e.c - e.k1 * e.A + e.k2 * e.B;
    return {
      eq: e.eq,
      steps: [
        { label: "Общ знаменател", pre: "НОК(" + e.p + "; " + e.q + ") = ", blank: e.L, post: "",
          hint: "Най-малкото число, което се дели и на " + e.p + ", и на " + e.q + "." },
        { label: "Махни знаменателите (допълнителни множители " + e.k1 + " и " + e.k2 + ")",
          pre: bx(e.k1, xin(e.A)) + " " + M + " " + bx(e.k2, xin(e.B)) + " = ", blank: e.L * e.c, post: "",
          hint: "Числото вдясно също се умножава: " + num(e.c) + " · " + e.L + " = " + num(e.L * e.c) },
        { label: "Разкрий скобите (минусът пред втората сменя знаците вътре!) и събери x-овете",
          pre: "(", blank: coef, post: ")x = " + num(R),
          hint: e.k1 + " " + M + " " + e.k2 + " = " + num(coef) + ";  " + M + bx(e.k2, xin(e.B)) + " = " + M + cx(e.k2) + plus(-e.k2 * e.B) },
        { label: "Раздели", pre: "x = ", blank: e.r, post: "", hint: "x = " + num(R) + "/" + pn(coef) + " = " + num(e.r) },
      ],
      root: e.r,
      check: "Проверка при x = " + num(e.r) + ":  " + frac(e.r + e.A, e.p) + " " + M + " " + pn2(frac(e.r + e.B, e.q)) + " = " + num(e.c) + " ✓",
    };
  }
  function pn2(s) { return s.charAt(0) === M ? "(" + s + ")" : s; }

  // --- 3. Хвани грешката с дроби
  function genCatch2() {
    var e = genFr(), err = pick(["rhs", "mult", "sign", "move", "divide"]);
    var m1 = err === "mult" ? e.k2 : e.k1, m2 = err === "mult" ? e.k1 : e.k2;
    var R1 = err === "rhs" ? e.c : e.L * e.c;
    var L1 = bx(m1, xin(e.A)) + " " + M + " " + bx(m2, xin(e.B)) + " = " + num(R1);
    var c1 = m1 * e.A, c2 = err === "sign" ? m2 * e.B : -m2 * e.B, xc = m1 - m2;
    if (xc === 0 || xc === 1) return genCatch2(); // при 1·x двата последни реда биха изглеждали еднакво
    var L2 = expr([[m1, "x"], [c1, ""], [-m2, "x"], [c2, ""]]) + " = " + num(R1);
    var rhs = err === "move" ? R1 + c1 + c2 : R1 - c1 - c2;
    var L3 = cx(xc) + " = " + num(rhs);
    var L4 = err === "divide" ? "x = " + num(rhs - xc) : "x = " + frac(rhs, xc);
    if (err === "sign" && e.B === 0) return genCatch2();
    if (err === "move" && c1 + c2 === 0) return genCatch2();
    if (err === "divide" && rhs - xc === rhs / xc) return genCatch2();
    var fx = err === "divide" ? rhs - xc : rhs / xc;
    if (Math.abs(fx - e.r) < 1e-9) return genCatch2(); // грешката случайно дава верния корен
    var wrong = { rhs: 1, mult: 1, sign: 2, move: 3, divide: 4 }[err];
    var why = {
      rhs: "И числото вдясно се умножава по НОК: " + num(e.c) + " · " + e.L + " = " + num(e.L * e.c) + ".",
      mult: "Допълнителният множител е НОК : знаменателя — " + e.L + " : " + e.p + " = " + e.k1 + " за първата дроб и " + e.L + " : " + e.q + " = " + e.k2 + " за втората.",
      sign: "Минусът пред скобата сменя знака и на числото вътре: " + M + bx(e.k2, xin(e.B)) + " = " + M + cx(e.k2) + plus(-e.k2 * e.B) + ".",
      move: "Числата, които минават вдясно, сменят знака си.",
      divide: "От " + cx(xc) + " = " + num(rhs) + " се ДЕЛИ на " + num(xc) + ", не се изважда.",
    }[err];
    return { eq: e.eq, lines: [L1, L2, L3, L4], wrong: wrong, why: why, root: e.r };
  }

  // --- 4. Провери корена: (x − a)² − x(x + b) = kx + d
  function genCheck2() {
    var a, b, k, r;
    do { a = nz(-5, 5); b = nz(-6, 6); k = nz(-4, 4); } while (2 * a + b + k === 0);
    r = nz(-5, 5);
    var d = a * a - (2 * a + b) * r - k * r;
    var lhs = "(" + xin(-a) + ")" + SQ + " " + M + " x(" + xin(b) + ")", rhs = cx(k) + plus(d);
    var x = Math.random() < 0.5 ? r : r + pick([-2, -1, 1, 2]);
    var left = (x - a) * (x - a) - x * (x + b), right = k * x + d;
    return { eq: lhs + " = " + rhs, x: x, left: left, right: right, ok: left === right, lhs: lhs, rhs: rhs };
  }

  // --- 5. Сама
  function genSolo2() {
    var t = pick(["fr", "fr", "sq", "special"]);
    if (t === "fr") {
      var e = genFr();
      return { eq: e.eq, kind: "one", root: e.r, lcm: e.L, hints: [
        "НОК(" + e.p + "; " + e.q + ") = " + e.L + ". Допълнителни множители:\n" + e.L + " : " + e.p + " = " + e.k1 + ",   " + e.L + " : " + e.q + " = " + e.k2 + ",   за " + num(e.c) + " вдясно — " + e.L,
        "Привеждаш към общ знаменател и махаш знаменателите:\n" + bx(e.k1, xin(e.A)) + " " + M + " " + bx(e.k2, xin(e.B)) + " = " + num(e.L * e.c),
        "Внимавай с минуса пред втората скоба:\n" + M + bx(e.k2, xin(e.B)) + " = " + M + cx(e.k2) + plus(-e.k2 * e.B)] };
    }
    if (t === "sq") { // (x + a)² − (x − b)(x + b) = c
      var a = nz(-5, 5), b = nz(1, 5), r = nz(-5, 5), c = 2 * a * r + a * a + b * b;
      return { eq: "(" + xin(a) + ")" + SQ + " " + M + " (x " + M + " " + b + ")(x + " + b + ") = " + num(c), kind: "one", root: r, hints: [
        "(" + xin(a) + ")" + SQ + " = x" + SQ + plus(2 * a).replace(/(\d+)$/, "$1x") + plus(a * a) + "    (формула!)",
        "(x " + M + " " + b + ")(x + " + b + ") = x" + SQ + " " + M + " " + (b * b) + ",  а минусът пред нея обръща знаците: " + M + "x" + SQ + " + " + (b * b),
        "x" + SQ + " се унищожава — остава уравнение с x на първа степен."] };
    }
    var a2 = nz(-6, 6), none = Math.random() < 0.5, n = none ? -a2 * a2 + nz(-6, 6) : -a2 * a2;
    return { eq: "(" + xin(a2) + ")(" + xin(-a2) + ") " + M + " x" + SQ + " = " + num(n), kind: none ? "none" : "all",
      hints: ["(" + xin(a2) + ")(" + xin(-a2) + ") = x" + SQ + " " + M + " " + (a2 * a2) + "  — после x" + SQ + " се унищожава. Какво остава?"] };
  }

  var MG = { genCase: genCase, genHalf: genHalf, genCatch: genCatch, genCheck: genCheck, genSolo: genSolo,
    genCase2: genCase2, genHalf2: genHalf2, genCatch2: genCatch2, genCheck2: genCheck2, genSolo2: genSolo2,
    parse: parse, same: same, num: num, frac: frac };
  if (typeof module !== "undefined" && module.exports) module.exports = MG; else root.MG = MG;
})(this);
