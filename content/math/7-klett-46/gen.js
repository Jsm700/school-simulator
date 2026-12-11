// 7. клас (Клет), урок 46 „Уравнението |ax + b| = c“ (стр. 82–83)
(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var M = L.M, ri = L.ri, pick = L.pick, nz = L.nz, num = L.num, rtext = L.rtext, lin = L.lin, plus = L.plus;
  function ab(s) { return "|" + s + "|"; }
  // корени на |ax + b| = c (c > 0)
  function roots(a, b, c) { return [(c - b) / a, (-c - b) / a]; }
  function nice(v, lv) { return lv === 2 ? Math.abs(v * 6 - Math.round(v * 6)) < 1e-9 : Number.isInteger(v); }
  function eqPick(lv) {
    for (;;) {
      var a = lv === 1 ? pick([1, 1, 1, 2, -1, 3]) : pick([1, 2, 3, 4, -2, -3, 5]), b = nz(-12, 12), c = ri(1, 12);
      var r = roots(a, b, c);
      if (nice(r[0], lv) && nice(r[1], lv)) return { a: a, b: b, c: c, r: r, e: lin(a, b) };
    }
  }

  // ---------- 1. Модулът ----------
  function genAbs(lv) {
    var t = pick(lv === 1 ? ["prod", "diff", "prod"] : ["dec", "dec", "prod"]), A, txt;
    if (t === "prod") { var p = ri(2, 6), q = ri(2, 6), s = ri(2, 6); A = p * q - s * s; txt = p + " · " + q + " " + M + " " + s + "²"; }
    else if (t === "diff") { var u = ri(2, 30), v = ri(2, 30); A = u - v; txt = u + " " + M + " " + v; }
    else { var p2 = ri(2, 5), q2 = ri(2, 5) + 0.5, s2 = ri(2, 4); A = p2 * q2 - s2 * s2; txt = p2 + " · " + num(q2) + " " + M + " " + s2 + "²"; }
    return { key: txt, q: "A = " + txt, ask: "Колко е |A|? Първо пресметни A.", fields: [{ label: "|A| =", val: Math.abs(A) }],
      why: "A = " + num(A) + ", значи |A| = " + num(Math.abs(A)) + ". Модулът е разстоянието до 0 — никога не е отрицателен.",
      hints: ["Пресметни A: първо степента, после умножението, накрая изваждането.", "A = " + num(A) + ". Модулът премахва минуса."] };
  }

  // ---------- 2. Кой случай? ----------
  var CASES = ["два корена", "един корен", "няма решение"];
  function genCase(lv) {
    var a = pick([1, 2, 3, -1]), b = nz(-9, 9), e = lin(a, b), c, shown;
    var r = Math.random();
    c = r < 0.4 ? ri(1, 12) : r < 0.65 ? 0 : -ri(1, 12);
    shown = num(c);
    if (lv === 2) {
      var form = pick(["pow", "move", "plain"]);
      if (form === "pow") {
        if (c > 0) { var k = pick([2, 3]); c = k * k; shown = "(" + M + k + ")²"; }
        else if (c < 0) { var k2 = pick([2, 3]); c = -k2 * k2; shown = M + k2 + "²"; }
        else shown = "5 " + M + " 5";
      } else if (form === "move") {
        var m = ri(1, 9); return mk(ab(e) + " + " + m + " = " + num(c + m), c, "Първо остави модула сам: " + ab(e) + " = " + num(c + m) + " " + M + " " + m + " = " + num(c) + ".");
      }
    }
    return mk(ab(e) + " = " + shown, c, shown !== num(c) ? shown + " = " + num(c) + "." : "");
    function mk(q, c, pre) {
      var ans = c > 0 ? CASES[0] : c === 0 ? CASES[1] : CASES[2];
      var why = (pre ? pre + " " : "") + (c > 0 ? "c > 0: изразът е " + num(c) + " или " + M + num(c) + " — два корена." : c === 0 ? "c = 0: изразът трябва да е 0 — един корен." : "c < 0: модулът не може да е отрицателен — няма решение.");
      return { key: q, q: q, ask: "Колко корена има?", opts: CASES.slice(), ans: ans, why: why, wrong: "Не е това. Виж числото отдясно: положително, нула или отрицателно?" };
    }
  }

  // ---------- 3. Реши (полета) ----------
  function solveTask(lv) {
    var r = Math.random();
    if (lv === 2 && r < 0.45) { // k|ax + b| + m = n  или  p|x − d| + q|d − x| = s
      if (Math.random() < 0.5) {
        var E = eqPick(lv), k = pick([2, 3, 4]), m = nz(-9, 9), n = k * E.c + m;
        return pack(num(k) + ab(E.e) + plus(m) + " = " + num(n), E, ["Остави модула сам: " + num(k) + ab(E.e) + " = " + num(n - m) + ", после раздели на " + k + ": " + ab(E.e) + " = " + E.c + "."]);
      }
      var d = nz(-6, 6), p = ri(2, 4), q = ri(1, 3), e2 = ri(1, 4);
      var E2 = { a: 1, b: -d, c: e2, r: [d + e2, d - e2], e: "x" + plus(-d) };
      return pack(p + ab("x" + plus(-d)) + " + " + (q === 1 ? "" : q) + ab(num(d) + " " + M + " x").replace("|−", "|" + M) + " = " + (p + q) * e2, E2,
        ["|a − b| = |b − a|, значи " + ab(num(d) + " " + M + " x") + " = " + ab("x" + plus(-d)) + ".", "Събери: " + (p + q) + ab("x" + plus(-d)) + " = " + (p + q) * e2 + ", значи " + ab("x" + plus(-d)) + " = " + e2 + "."]);
    }
    var F = eqPick(lv);
    if (Math.random() < 0.25) { // c = 0 или c < 0
      if (Math.random() < 0.5) {
        var a0 = pick([1, 2, 3]), x0 = nz(-8, 8);
        return { key: ab(lin(a0, -a0 * x0)) + " = 0", q: ab(lin(a0, -a0 * x0)) + " = 0", fields: [{ label: "x =", val: x0 }], allowNone: true,
          why: "c = 0 → " + lin(a0, -a0 * x0) + " = 0 → x = " + num(x0) + ". Един корен.", hints: ["Модулът е 0 само когато изразът вътре е 0."] };
      }
      var cn = -ri(1, 9);
      return { key: ab(F.e) + " = " + num(cn), q: ab(F.e) + " = " + num(cn), fields: [{ label: "x₁ =", val: 0 }, { label: "x₂ =", val: 0 }], allowNone: true, none: true,
        why: "Модулът никога не е отрицателен, а отдясно е " + num(cn) + ". Няма решение.", hints: ["Може ли модул да е равен на отрицателно число?"] };
    }
    return pack(ab(F.e) + " = " + F.c, F, []);
    function pack(q, E, pre) {
      return { key: q, q: q, fields: [{ label: "x₁ =", val: E.r[0] }, { label: "x₂ =", val: E.r[1] }], anyOrder: true, allowNone: true,
        why: (pre.length ? pre.join(" ") + " " : "") + E.e + " = " + E.c + " или " + E.e + " = " + M + E.c + " → x = " + rtext(E.r[0]) + " или x = " + rtext(E.r[1]) + ".",
        hints: pre.concat([E.e + " = " + E.c + "  или  " + E.e + " = " + M + E.c]) };
    }
  }
  function genSolve(lv) { return solveTask(lv); }

  // ---------- 4. Хвани грешката ----------
  function genCatch(lv) {
    var F = eqPick(1), err = pick(lv === 2 ? ["only", "sign", "neg", "swap"] : ["only", "sign", "neg"]);
    var L1 = ab(F.e) + " = " + F.c, L2 = F.e + " = " + F.c + "  или  " + F.e + " = " + M + F.c, L3 = "x = " + rtext(F.r[0]) + "  или  x = " + rtext(F.r[1]), bad, why;
    if (err === "only") { L2 = F.e + " = " + F.c; L3 = "x = " + rtext(F.r[0]); bad = 1; why = "Ред 2: забравен е вторият случай " + F.e + " = " + M + F.c + ". При c > 0 корените са два."; }
    else if (err === "sign") { var w = (F.c + F.b) / F.a; if (Math.abs(w - F.r[0]) < 1e-9) return genCatch(lv); L3 = "x = " + rtext(w) + "  или  x = " + rtext(F.r[1]); bad = 2; why = "Ред 3: от " + F.e + " = " + F.c + " излиза x = " + rtext(F.r[0]) + " (числото минава отсреща със сменен знак)."; }
    else if (err === "neg") { L1 = ab(F.e) + " = " + M + F.c; bad = 1; why = "Ред 2: модулът не може да е " + M + F.c + ". Уравнението няма решение — не се разделя на два случая."; }
    else {
      var d = nz(-6, 6), p = ri(2, 4), q = ri(1, p - 1), e = ri(1, 4);
      L1 = p + ab("x" + plus(-d)) + " + " + (q === 1 ? "" : q) + ab(num(d) + " " + M + " x") + " = " + (p + q) * e;
      L2 = p + ab("x" + plus(-d)) + " " + M + " " + (q === 1 ? "" : q) + ab("x" + plus(-d)) + " = " + (p + q) * e;
      L3 = ab("x" + plus(-d)) + " = " + rtext((p + q) * e / (p - q)); bad = 1;
      why = "Ред 2: |a − b| = |b − a| — модулите са равни, не противоположни. Вярно: " + (p + q) + ab("x" + plus(-d)) + " = " + (p + q) * e + ".";
    }
    return { key: L1 + err, lines: [L1, L2, L3], bad: bad, why: why };
  }

  // ---------- 5. Сама ----------
  function genSolo(lv) {
    if (lv === 1 || Math.random() < 0.35) { var t = solveTask(lv); t.hints = t.hints.slice(-1); return t; }
    for (;;) { // |x − p| = |r x + q|
      var p = nz(-8, 8), r = pick([2, 3, -2, -3]), q = nz(-9, 9);
      var x1 = (q + p) / (1 - r), x2 = (p - q) / (1 + r); // x − p = rx + q  или  x − p = −(rx + q)
      if (!isFinite(x1) || !isFinite(x2) || Math.abs(x1 - x2) < 1e-9 || !nice(x1, 2) || !nice(x2, 2)) continue;
      var R = lin(r, q);
      return { key: ab("x" + plus(-p)) + R, q: ab("x" + plus(-p)) + " = " + ab(R), fields: [{ label: "x₁ =", val: x1 }, { label: "x₂ =", val: x2 }], anyOrder: true, allowNone: true,
        why: "Модулите са равни, когато числата са равни или противоположни: x" + plus(-p) + " = " + R + " → x = " + rtext(x1) + ";  x" + plus(-p) + " = " + M + "(" + R + ") → x = " + rtext(x2) + ".",
        hints: ["Две числа имат равни модули, когато са равни или противоположни.", "x" + plus(-p) + " = " + R + "   или   x" + plus(-p) + " = " + M + "(" + R + ")"] };
    }
  }

  var MG = { genAbs: genAbs, genCase: genCase, genSolve: genSolve, genCatch: genCatch, genSolo: genSolo, shuffle: L.shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 46", title: "Уравнението |ax + b| = c", color: "#D0461F",
    introRule: "<b>|a| ≥ 0</b> винаги. При <b>c &gt; 0</b>: |ax + b| = c ⇔ ax + b = c или ax + b = −c (два корена). При <b>c = 0</b>: ax + b = 0 (един корен). При <b>c &lt; 0</b>: няма решение.",
    levels: [["основно", "|ax + b| = c и кой случай е"], ["като в учебника", "модулът не е сам, |a − b| = |b − a|, |…| = |…|"]],
    cards: [
      { title: "Модулът", n: 4, kind: "inputs", gen: "genAbs", rule: "|a| = a, ако a ≥ 0;  |a| = −a, ако a &lt; 0. Модулът е разстоянието до 0." },
      { title: "Колко корена?", n: 6, kind: "quiz", gen: "genCase", rule: "Гледай числото отдясно: <b>c &gt; 0</b> → два корена · <b>c = 0</b> → един · <b>c &lt; 0</b> → няма решение.", rule2: "Първо остави модула <b>сам</b> и пресметни дясната страна. Чак тогава гледай знака." },
      { title: "Реши", n: 4, kind: "inputs", gen: "genSolve", rule: "c &gt; 0 → две линейни уравнения: ax + b = c и ax + b = −c. Ако няма решение — натисни „∅ Няма решение“.", rule2: "Първо остави модула сам. Помни: |a − b| = |b − a|." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Някой е решил уравнението. В един ред има грешка — цъкни го." },
      { title: "Сама", n: 3, kind: "inputs", gen: "genSolo", rule: "Целият път е твой. Корен-дроб пиши така: −3/2.", rule2: "|A| = |B| ⇔ A = B или A = −B." }
    ],
    printLead: "Реши уравненията. Ако няма решение — напиши го.",
    print: function (lv, G) {
      var out = [], seen = {};
      while (out.length < 10) {
        var t = out.length < 6 ? genSolve(lv) : genSolo(lv); if (seen[t.q]) continue; seen[t.q] = 1;
        out.push({ q: t.q, a: t.q + "   →   " + (t.none ? "няма решение" : t.fields.map(function (f) { return "x = " + rtext(f.val); }).join(";  ")) });
      }
      return out;
    }
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
