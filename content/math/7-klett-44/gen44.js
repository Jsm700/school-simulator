// Генератори за 7. клас (Клет), урок 44 „Уравнението (ax + b)(cx + d) = 0“
// Работи в браузъра (window.MG) и в node (module.exports) за тестове.
(function (root) {
  "use strict";
  var M = "−";
  function ri(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }
  function nz(a, b) { var v; do { v = ri(a, b); } while (v === 0); return v; }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a || 1; }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function num(n) { return n < 0 ? M + Math.abs(n) : String(n); }
  function frac(p, q) { if (q < 0) { p = -p; q = -q; } var g = gcd(p, q); p /= g; q /= g; return q === 1 ? num(p) : num(p) + "/" + q; }
  function cx(k) { return k === 1 ? "x" : k === -1 ? M + "x" : num(k) + "x"; }
  function plus(n) { return n === 0 ? "" : (n < 0 ? " " + M + " " : " + ") + Math.abs(n); }
  function parse(s) {
    s = String(s || "").trim().replace(/−/g, "-").replace(/,/g, ".").replace(/\s+/g, "");
    if (/^x\d?=/.test(s)) s = s.replace(/^x\d?=/, "");
    var m = s.match(/^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/);
    if (m) { var d = parseFloat(m[2]); return d === 0 ? NaN : parseFloat(m[1]) / d; }
    if (/^-?\d+(\.\d+)?$/.test(s)) return parseFloat(s);
    return NaN;
  }
  function same(s, value) { var v = parse(s); return !isNaN(v) && Math.abs(v - value) < 1e-9; }

  // линеен множител ax + b → {a, b, text, root:[p,q]}
  function lin(a, b) { return { a: a, b: b, text: cx(a) + plus(b), rp: -b, rq: a, root: -b / a, rootText: frac(-b, a) }; }
  // произведение като текст: x(x − 5), 2x(x + 3), (2x − 6)(x + 4)
  function prod(f, g) {
    var A = f.b === 0 ? cx(f.a) : "(" + f.text + ")";
    return A + "(" + g.text + ")";
  }
  function factor(lv, allowZero) {
    if (allowZero && Math.random() < 0.25) return lin(lv === 2 ? pick([1, 2, 3, -1]) : 1, 0);
    if (lv === 1) { var a = pick([1, 1, 1, 2, 3]), r = nz(-9, 9); return lin(a, -a * r); }
    var a2 = pick([2, 3, 4, 5, 2, 3, 4, 5, -2, -3]), b2;
    do { b2 = nz(-12, 12); } while (gcd(a2, b2) !== 1 && Math.random() < 0.7);
    return lin(a2, b2);
  }
  function pair(lv) {
    var f, g;
    do { f = factor(lv, true); g = factor(lv, false); } while (Math.abs(f.root - g.root) < 1e-9);
    if (Math.random() < 0.5 && f.b !== 0) { var t = f; f = g; g = t; }
    if (g.b === 0) { var t2 = f; f = g; g = t2; }
    return { f: f, g: g, eq: prod(f, g) + " = 0", roots: [f.root, g.root], rootsText: [f.rootText, g.rootText] };
  }

  // ---------- 1. Кога произведението е 0? ----------
  function genSplit(lv) {
    var p = pair(lv), f = p.f, g = p.g;
    var right = f.text + " = 0  или  " + g.text + " = 0";
    var opts = [right, f.text + " = 0  и  " + g.text + " = 0", f.text + " = " + (g.b === 0 && g.a === 1 ? M + "x" : M + "(" + g.text + ")")];
    if (f.b === 0) opts[2] = "само " + g.text + " = 0 (делим на " + cx(f.a) + ")";
    else opts[2] = f.text + " = 1  или  " + g.text + " = 1";
    return { eq: p.eq, opts: opts, ans: right,
      why: "Произведение е 0, когато поне един от множителите е 0. Затова: " + right + "." + (f.b === 0 ? " Не делим на " + cx(f.a) + " — така губим корена x = 0." : "") };
  }

  // ---------- 2. Полурешено ----------
  function genHalf(lv) {
    var p = pair(lv);
    return { eq: p.eq, f: p.f, g: p.g, roots: p.roots, rootsText: p.rootsText,
      check: "Корени: x = " + p.rootsText[0] + " и x = " + p.rootsText[1] };
  }

  // ---------- 3. Хвани грешката ----------
  function genCatch(lv) {
    for (var t = 0; t < 200; t++) {
      var p = pair(lv), f = p.f, g = p.g, err = pick(["sign", "copy", "divide", "mult"]);
      var L1 = p.eq, L2 = f.text + " = 0  или  " + g.text + " = 0", L3 = "x = " + f.rootText + "  или  x = " + g.rootText, bad, why;
      if (err === "divide") {
        if (f.b !== 0) continue;
        L2 = g.text + " = 0   (делим двете страни на " + cx(f.a) + ")"; L3 = "x = " + g.rootText; bad = 1;
        why = "Ред 2: не се дели на " + cx(f.a) + " — той може да е 0. Губи се коренът x = 0. Вярно: x = 0 или x = " + g.rootText + ".";
      } else if (err === "sign") {
        var h = f.b !== 0 ? f : g; if (h.b === 0 || h.root === 0) continue;
        L3 = h === f ? "x = " + frac(f.b, f.a) + "  или  x = " + g.rootText : "x = " + f.rootText + "  или  x = " + frac(g.b, g.a); bad = 2;
        why = "Ред 3: при " + h.text + " = 0 числото минава отсреща със сменен знак: x = " + h.rootText + ".";
      } else if (err === "copy") {
        var k = g; if (k.b === 0) continue;
        L2 = f.text + " = 0  или  " + cx(k.a) + plus(-k.b) + " = 0"; L3 = "x = " + f.rootText + "  или  x = " + frac(k.b, k.a); bad = 1;
        why = "Ред 2: вторият множител е преписан със сгрешен знак. Трябва " + k.text + " = 0, тоест x = " + k.rootText + ".";
      } else {
        var m = f.b !== 0 && Math.abs(f.a) > 1 ? f : g.b !== 0 && Math.abs(g.a) > 1 ? g : null; if (!m) continue;
        var wrong = num(-m.b * m.a);
        L3 = m === f ? "x = " + wrong + "  или  x = " + g.rootText : "x = " + f.rootText + "  или  x = " + wrong; bad = 2;
        why = "Ред 3: при " + m.text + " = 0 се дели на " + num(m.a) + ", а не се умножава: x = " + m.rootText + ".";
      }
      return { lines: [L1, L2, L3], bad: bad, why: why, eq: p.eq };
    }
  }

  // ---------- 4. Провери корена ----------
  function genCheck(lv) {
    var p = pair(lv), x, ints = p.roots.filter(function (r) { return Number.isInteger(r); });
    if (ints.length && Math.random() < 0.5) x = pick(ints);
    else { do { x = nz(-6, 6); } while (p.roots.some(function (r) { return Math.abs(r - x) < 1e-9; })); }
    var v1 = p.f.a * x + p.f.b, v2 = p.g.a * x + p.g.b;
    return { eq: p.eq, x: x, v1: v1, v2: v2, f: p.f, g: p.g, ok: v1 * v2 === 0,
      why: "x = " + num(x) + ": първият множител е " + num(v1) + ", вторият е " + num(v2) + ". Произведението е " + num(v1 * v2) + (v1 * v2 === 0 ? " — корен е." : " ≠ 0 — не е корен.") };
  }

  // ---------- 5. Сама ----------
  function genSolo(lv) {
    if (lv === 1 || Math.random() < 0.3) { var p = pair(lv); return { eq: p.eq, roots: p.roots, rootsText: p.rootsText, steps: [p.f.text + " = 0  или  " + p.g.text + " = 0"] }; }
    var t = pick(["sq", "common", "perfect", "sq"]);
    if (t === "sq") { // k²x² − m² = 0
      var k = pick([1, 1, 2, 3, 4, 5]), m; do { m = ri(1, 9); } while (gcd(k, m) !== 1);
      var a = k * k, c = m * m;
      return { eq: (a === 1 ? "" : a) + "x² " + M + " " + c + " = 0", roots: [m / k, -m / k], rootsText: [frac(m, k), frac(-m, k)],
        steps: ["(" + cx(k) + plus(-m) + ")(" + cx(k) + plus(m) + ") = 0   (a² − b² = (a − b)(a + b))", cx(k) + plus(-m) + " = 0  или  " + cx(k) + plus(m) + " = 0"] };
    }
    if (t === "common") { // ax² + bx = 0
      var a2 = pick([1, 2, 3, 4, 5]), b2; do { b2 = nz(-15, 15); } while (Math.abs(b2) === a2);
      var g = gcd(a2, b2), A = a2 / g, B = b2 / g;
      return { eq: (a2 === 1 ? "" : a2) + "x²" + plus(b2).replace(/(\d+)$/, "$1x") + " = 0", roots: [0, -b2 / a2], rootsText: ["0", frac(-b2, a2)],
        steps: [(g === 1 ? "" : g) + "x(" + cx(A) + plus(B) + ") = 0   (изнасяме общия множител)", "x = 0  или  " + cx(A) + plus(B) + " = 0"] };
    }
    var r = nz(-7, 7); // x² − 2rx + r² = 0
    return { eq: "x²" + plus(-2 * r).replace(/(\d+)$/, "$1x") + plus(r * r) + " = 0", roots: [r, r], rootsText: [num(r), num(r)], double: true,
      steps: ["(x" + plus(-r) + ")² = 0   (" + (r > 0 ? "(a − b)² = a² − 2ab + b²" : "(a + b)² = a² + 2ab + b²") + ")", "x" + plus(-r) + " = 0  — двата множителя са еднакви"] };
  }

  var MG = { genSplit: genSplit, genHalf: genHalf, genCatch: genCatch, genCheck: genCheck, genSolo: genSolo,
    parse: parse, same: same, num: num, frac: frac, shuffle: shuffle, lin: lin, prod: prod };
  if (typeof module !== "undefined" && module.exports) module.exports = MG; else root.MG = MG;
})(this);
