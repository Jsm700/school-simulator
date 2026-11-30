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
        { label: "Разкрий скобата", pre: cx(e.k), blank: -km, post: plus(e.n) + " = " + cx(e.j) + plus(e.R),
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

  var MG = { genCase: genCase, genHalf: genHalf, genCatch: genCatch, genCheck: genCheck, genSolo: genSolo,
    parse: parse, same: same, num: num, frac: frac };
  if (typeof module !== "undefined" && module.exports) module.exports = MG; else root.MG = MG;
})(this);
