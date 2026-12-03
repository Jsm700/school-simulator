// Генератори за 4. клас „Изваждане на многоцифрени числа“ (уроци 49–58, Ангелова и др.)
// Работи в браузъра (window.MG4) и в node (module.exports) за тестове.
(function (root) {
  "use strict";
  var NB = " ";
  function ri(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }

  // 54786 → "54 786"; 3618 → "3618" (както в учебника: интервал само от 5 цифри нагоре)
  function fmt(n) {
    var s = String(Math.abs(n));
    if (s.length >= 5) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, NB);
    return (n < 0 ? "−" : "") + s;
  }
  function parse(s) {
    s = String(s || "").replace(/[\s  .]/g, "").replace(/−/g, "-");
    return /^-?\d+$/.test(s) ? parseInt(s, 10) : NaN;
  }
  function digits(n, len) { var s = String(n); while (s.length < len) s = "0" + s; return s.split("").map(Number); }

  // брой преминавания (заеми) при a − b
  function borrows(a, b) {
    var c = 0, br = 0;
    while (a > 0 || b > 0) { var d = (a % 10) - br - (b % 10); if (d < 0) { c++; br = 1; } else br = 0; a = Math.floor(a / 10); b = Math.floor(b / 10); }
    return c;
  }
  // за всяка колона (от единиците): {top, bot, borrowIn, borrowOut, res}
  function columns(a, b) {
    var L = String(a).length, A = digits(a, L).reverse(), B = digits(b, L).reverse(), out = [], br = 0;
    for (var i = 0; i < L; i++) {
      var top = A[i] - br, need = top < B[i];
      out.push({ top: A[i], bot: B[i], borrowIn: br, borrowOut: need ? 1 : 0, res: (need ? top + 10 : top) - B[i] });
      br = need ? 1 : 0;
    }
    return out;
  }

  var RANKS = ["ед.", "дес.", "стот.", "хил.", "десетохил.", "стохил.", "млн."];
  var RANKS_FULL = ["Ед.", "Дес.", "Стот.", "Хил.", "Десето-хил.", "Сто-хил.", "Млн."];

  // ---------- 1. Разряди ----------
  function genPlace(lv) {
    var i = lv === 2 ? ri(2, 5) : ri(0, 3), a = ri(1, 9), t = lv === 2 ? pick(["join", "split", "take"]) : pick(["join", "join", "split"]);
    if (t === "join") return { text: "1 " + RANKS[i + 1] + " + " + a + " " + RANKS[i] + " = ☐ " + RANKS[i], ans: 10 + a,
      why: "1 " + RANKS[i + 1] + " = 10 " + RANKS[i] + ", значи 10 + " + a + " = " + (10 + a) + " " + RANKS[i] };
    if (t === "split") return { text: (10 + a) + " " + RANKS[i] + " = 1 " + RANKS[i + 1] + " + ☐ " + RANKS[i], ans: a,
      why: "10 " + RANKS[i] + " правят 1 " + RANKS[i + 1] + ", остават " + a + " " + RANKS[i] };
    var h = ri(2, 9); // заем: 7 хил. 4 стот. = 6 хил. ☐ стот.
    return { text: h + " " + RANKS[i + 1] + " " + a + " " + RANKS[i] + " = " + (h - 1) + " " + RANKS[i + 1] + " ☐ " + RANKS[i], ans: 10 + a,
      why: "Взимаме 1 " + RANKS[i + 1] + " = 10 " + RANKS[i] + ", значи " + a + " + 10 = " + (10 + a) + " " + RANKS[i] };
  }

  // ---------- общ генератор на изваждане ----------
  function genPair(lv) {
    for (var t = 0; t < 5000; t++) {
      var L = lv === 2 ? ri(4, 6) : ri(4, 6);
      var a = ri(Math.pow(10, L - 1), Math.pow(10, L) - 1);
      if (lv === 2 && Math.random() < 0.35) { // нули в умаляемото: 50 400, 7003…
        var s = String(a).split(""); for (var k = 1; k < s.length - 1; k++) if (Math.random() < 0.5) s[k] = "0"; a = parseInt(s.join(""), 10);
      }
      var Lb = Math.random() < 0.5 ? L : ri(3, L);
      var b = ri(Math.pow(10, Lb - 1), Math.pow(10, Lb) - 1);
      if (b >= a || a - b < Math.pow(10, L - 2)) continue;
      var n = borrows(a, b);
      if (lv === 1 ? n === 1 : n >= 2) return { a: a, b: b, r: a - b, n: n };
    }
    return genPair(lv);
  }

  // ---------- 2. Изваждане в колонка ----------
  function genColumn(lv) {
    var p = genPair(lv), cols = columns(p.a, p.b);
    var rl = String(p.r).length;
    cols.forEach(function (c, i) {
      c.name = RANKS[i]; c.full = RANKS_FULL[i]; c.need = i < rl;
      var top = c.top - c.borrowIn;
      c.hint = c.borrowIn
        ? (c.top === 0 && c.borrowOut ? "Тук е 0, а оттук вече взехме 1 → става 9 (взимаме и от следващия разряд). " : "Оттук взехме 1 → " + c.top + " − 1 = " + top + ". ")
        : "";
      if (c.top === 0 && c.borrowIn) { top = 9; } // 0 − 1 при заем става 9 (взели сме от следващия)
      c.hint += c.borrowOut && !(c.top === 0 && c.borrowIn)
        ? top + " − " + c.bot + " не може. Взимаме 1 " + RANKS[i + 1] + " → " + (top + 10) + " − " + c.bot + " = " + c.res + "."
        : (c.top === 0 && c.borrowIn ? "9 − " + c.bot + " = " + c.res + "." : top + " − " + c.bot + " = " + c.res + ".");
    });
    return { a: p.a, b: p.b, r: p.r, n: p.n, cols: cols, text: fmt(p.a) + " − " + fmt(p.b) };
  }

  // ---------- 3. Скрити цифри ----------
  function genHidden(lv) {
    var p = genPair(lv), L = String(p.a).length;
    var A = digits(p.a, L), B = digits(p.b, L), R = digits(p.r, L);
    var lb = String(p.b).length, lr = String(p.r).length;
    var cand = [];
    for (var c = 0; c < L; c++) { // c = индекс отляво; не крием водеща цифра
      var rowOpts = [];
      if (c > 0) rowOpts.push("a");
      if (c > L - lb) rowOpts.push("b");
      if (c > L - lr) rowOpts.push("r");
      if (rowOpts.length) cand.push([c, pick(rowOpts)]);
    }
    // по една скрита цифра на колона, 3 (ниво 1) или 4 (ниво 2) колони
    cand.sort(function () { return Math.random() - 0.5; });
    var k = Math.min(lv === 2 ? 4 : 3, cand.length), hide = cand.slice(0, k);
    return { a: p.a, b: p.b, r: p.r, L: L, A: A, B: B, R: R, hide: hide.map(function (h) { return { col: h[0], row: h[1] }; }) };
  }

  // ---------- 4. Неизвестно число ----------
  function genUnknown(lv) {
    var t = pick(["minuend", "subtrahend", "addend", "addend2"]), p = genPair(lv === 2 ? 2 : 1), a = p.a, b = p.b, c = p.r;
    var rhs = function (v) { // на ниво 2 дясната страна е израз
      if (lv !== 2 || v < 400) return fmt(v);
      if (Math.random() < 0.5) { var x = ri(100, Math.max(101, Math.floor(v / 2))); return fmt(v - x) + " + " + fmt(x); }
      var y = ri(100, 9999); return fmt(v + y) + " − " + fmt(y);
    };
    if (t === "minuend") return { text: "☐ − " + fmt(b) + " = " + rhs(c), ans: a,
      rule: "Неизвестното умаляемо = разликата + умалителя.", calc: fmt(c) + " + " + fmt(b) + " = " + fmt(a) };
    if (t === "subtrahend") return { text: fmt(a) + " − ☐ = " + rhs(c), ans: b,
      rule: "Неизвестният умалител = умаляемото − разликата.", calc: fmt(a) + " − " + fmt(c) + " = " + fmt(b) };
    if (t === "addend") return { text: "☐ + " + fmt(b) + " = " + rhs(a), ans: c,
      rule: "Неизвестното събираемо = сбора − другото събираемо.", calc: fmt(a) + " − " + fmt(b) + " = " + fmt(c) };
    return { text: fmt(b) + " + ☐ = " + rhs(a), ans: c,
      rule: "Неизвестното събираемо = сбора − другото събираемо.", calc: fmt(a) + " − " + fmt(b) + " = " + fmt(c) };
  }

  // ---------- 5. Провери със събиране ----------
  function genCheck(lv) {
    var p = genPair(lv), ok = Math.random() < 0.45, shown = p.r, err = "";
    if (!ok) {
      var cols = columns(p.a, p.b), choices = [];
      // грешка 1: забравен заем (не е намалена следващата цифра)
      var f = 0, br = 0, pw = 1;
      cols.forEach(function (c) { if (c.borrowIn) f += pw; pw *= 10; });
      if (f) choices.push(["forgot", p.r + f]);
      // грешка 2: „по-малката от по-голямата“ във всяка колона
      var g = 0; pw = 1; cols.forEach(function (c) { g += Math.abs(c.top - c.bot) * pw; pw *= 10; });
      if (g !== p.r) choices.push(["swap", g]);
      var ch = pick(choices); err = ch[0]; shown = ch[1];
      if (shown === p.r) { ok = true; err = ""; }
    }
    return { a: p.a, b: p.b, shown: shown, ok: ok, r: p.r, sum: shown + p.b, err: err,
      why: ok ? "Разликата + умалителя = умаляемото, значи е вярно."
        : err === "forgot" ? "Сборът не е умаляемото. Грешката: след като е взел 1 от следващия разряд, не го е намалил там."
        : "Сборът не е умаляемото. Грешката: в някои колони е извадил по-малката цифра от по-голямата, вместо да вземе 1 от съседа." };
  }

  var MG4 = { genPlace: genPlace, genColumn: genColumn, genHidden: genHidden, genUnknown: genUnknown, genCheck: genCheck,
    borrows: borrows, columns: columns, fmt: fmt, parse: parse, RANKS_FULL: RANKS_FULL };
  if (typeof module !== "undefined" && module.exports) module.exports = MG4; else root.MG4 = MG4;
})(this);
