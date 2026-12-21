  // Урок 30 „Формули за съкратено умножение. Приложение“ (стр. 56–57)
  var KINDS = ["sq", "dif", "cube", "cub"];
  function rf(lv, x, kinds) { var k = pick(kinds || KINDS), a = lv === 1 ? 1 : pick([1, 1, 2]); return F(k, T(a, x), T(nz(-3, 3))); }
  function stepsChain(c) { return [S("Разкрий всяко произведение по формулата му.", c.lines[1].slice(2), "Пред всяка скоба гледай коя формула е: квадрат, куб, сбор по разлика или непълен квадрат."),
    S("Махни скобите.", c.lines[2].slice(2), "Минус пред скобата сменя знака на всички членове в нея."), S("Събери подобните.", c.lines[3].slice(2), "")]; }
  // 1. Нормален вид
  function genNormal(lv) {
    var P = [{ s: 1, f: rf(lv, "x") }, { s: pick([1, -1]), k: Math.random() < 0.4 ? T(ri(2, 3)) : null, f: rf(lv, "x") }], v = A.value(P), q = A.expr(P), c = A.chain(P, "none");
    return cf(v, ["x3", "x2", "x1", ""], { key: q, q: q + " = ?", why: c.lines.join(" ").replace(/ = =/g, " ="), hints: ["Всяка скоба е формула: (a ± b)², (a + b)(a − b), (a ± b)³ или (a ± b)(a² ∓ ab + b²).", "Минус пред скобата сменя знака на всички членове в нея."], steps: stepsChain(c) });
  }
  // 2. Опрости и пресметни: m·x(px − q)(px + q) − (rx − s)(r²x² + rsx + s²), кубовете се унищожават
  function genValue(lv) {
    for (;;) {
      var t = pick([[1, 1, 1], [2, 2, 2], [3, 3, 3], [8, 1, 2]]), m = t[0], p = t[1], r = t[2], q = ri(1, 7), s = nz(-3, 3);
      var P = [{ s: 1, k: T(m, "x"), f: F("dif", T(p, "x"), T(q)) }, { s: -1, f: F("cub", T(r, "x"), T(-s)) }], v = A.value(P);
      // v = −m·q²·x + s³ → избираме x, за да е числото хубаво
      var lin = -m * q * q, x = lv === 1 ? nz(-3, 3) : pick([1 / (m * q * q), 2 / (m * q * q), -1 / (m * q * q), 0.5, 0.1]), res = A.val(v, { x: x });
      if (!Number.isInteger(res) && lv === 1) continue;
      if (Math.abs(res * 100 - Math.round(res * 100)) > 1e-9) continue;
      var q0 = A.expr(P), c = A.chain(P, "none"), xs = x === 0.5 || x === 0.1 ? num(x) : rtext(x);
      return { key: q0, prob: "A = " + q0, q: "x = " + xs, ask: "Опрости и намери стойността на A.", fields: [{ label: "A =", val: res }], check: false, noEqCheck: true,
        why: "A = " + str(v) + ". При x = " + xs + ": A = " + num(res) + ".", hints: ["Първо опрости — кубовете ще се унищожат.", "A = " + str(v) + ". Сега замести x = " + xs + "."],
        steps: stepsChain(c).concat([S("Замести x = " + xs + ".", "A = " + subst(v, "x", xs) + " = " + num(res), "След опростяването заместването е лесно.")]) };
    }
  }
  // 3. Не зависи от x — колко е?
  function genConst(lv) {
    for (;;) {
      var p = ri(1, 5), q = ri(1, 5), r = ri(1, 4), s = ri(1, 3), x = T(1, "x"), P, k = ri(0, lv === 1 ? 1 : 2);
      if (k === 0) P = [{ s: 1, f: F("dif", x, T(p)) }, { s: -1, f: F("sq", x, T(-q)) }, { s: -1, f: { text: m1(T(2 * q, "x")), exp: T(2 * q, "x"), plain: 1 } }];
      else if (k === 1) P = [{ s: 1, f: F("cube", x, T(p)) }, { s: -1, f: F("cub", x, T(-s)) }, { s: -1, k: T(3 * p, "x"), f: { text: bin(x, T(p)), exp: add(x, T(p)) } }];
      else P = [{ s: 1, k: x, f: F("sq", T(r), T(-1, "x")) }, { s: -1, k: T(r, "x"), f: { text: bin(T(r), T(-2, "x")), exp: add(T(r), T(-2, "x")) } }, { s: 1, f: F("cub", T(s), T(-1, "x")) }];
      var v = A.value(P); if (!A.isConst(v)) continue;
      var q0 = A.expr(P), c = A.chain(P, "none");
      return { key: q0, prob: "Докажи, че стойността на израза не зависи от x:", q: q0, ask: "На колко е равен винаги?", fields: [{ label: "=", val: A.cval(v) }], check: false, noEqCheck: true,
        why: c.lines.join(" ").replace(/ = =/g, " =") + ". Няма x — стойността е " + num(A.cval(v)) + " при всяко x.", hints: ["Опрости докрай. Всички членове с x ще се унищожат."], steps: stepsChain(c) };
    }
  }
  // 4. Пресметни по рационален начин
  function genFrac(lv) {
    var a = ri(12, 60), b = ri(5, a - 3), k = ri(2, 5), r = lv === 1 ? ri(0, 1) : ri(0, 3), q, res, why, h;
    var cubes = a + "³ " + M + " " + b + "³", inc = a + "² + " + a + " · " + b + " + " + b + "²";
    if (r === 0) { q = "(" + a + " " + M + " " + b + ")(" + inc + ")/(" + k + "(" + cubes + "))"; res = 1 / k; why = "Числителят е (a − b)(a² + ab + b²) = a³ − b³ = " + cubes + ". Остава 1/" + k + "."; h = "(a − b)(a² + ab + b²) = a³ − b³"; }
    else if (r === 1) { q = "(" + cubes + ")/(" + inc + ")"; res = a - b; why = a + "³ " + M + " " + b + "³ = (" + a + " " + M + " " + b + ")(" + inc + "). Съкращаваме: остава " + a + " " + M + " " + b + " = " + res + "."; h = "a³ − b³ = (a − b)(a² + ab + b²)"; }
    else if (r === 2) { q = "(" + a + "³ + " + b + "³)/(" + a + " + " + b + ") + " + a + " · " + b; res = a * a + b * b; why = "(a³ + b³)/(a + b) = a² − ab + b². Плюс ab: a² + b² = " + a * a + " + " + b * b + " = " + res + "."; h = "a³ + b³ = (a + b)(a² − ab + b²)"; }
    else { q = "(" + a + "³ + " + b + "³)/(" + a + "² " + M + " " + a + " · " + b + " + " + b + "²) " + M + " " + b; res = a; why = a + "³ + " + b + "³ = (" + a + " + " + b + ")(" + a + "² − " + a + " · " + b + " + " + b + "²). Съкращаваме: " + a + " + " + b + " " + M + " " + b + " = " + a + "."; h = "a³ + b³ = (a + b)(a² − ab + b²)"; }
    return { key: q, q: q, ask: "Пресметни, без да повдигаш на степен.", fields: [{ label: "=", val: res }], check: false, noEqCheck: true, why: why, hints: [h],
      steps: [S("Коя формула се крие тук?", h, "Търси a³ − b³ или a² + ab + b²."), S("Приложи и съкрати.", why, "")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) { var P = [{ s: 1, f: rf(lv, "x") }, { s: -1, k: Math.random() < 0.5 ? T(2) : null, f: rf(lv, "x") }]; return lines(A.chain(P)); }

  var MG = { genNormal: genNormal, genValue: genValue, genConst: genConst, genFrac: genFrac, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 30", title: "Формули за съкратено умножение. Приложение", color: "#D0461F",
    introRule: "Петте формули: (a ± b)² = a² ± 2ab + b²;  (a + b)(a − b) = a² − b²;  (a ± b)³ = a³ ± 3a²b + 3ab² ± b³;  (a ± b)(a² ∓ ab + b²) = a³ ± b³. <b>Първо опрости, после замествай.</b>",
    levels: [["основно", "по две формули в израз, цели числа"], ["като в учебника", "коефициенти пред x, дробни стойности, по-дълги изрази"]],
    cards: [
      { title: "Нормален вид", n: 3, kind: "inputs", gen: "genNormal", rule: "Познай формулата на всяка скоба, разкрий, събери подобните." },
      { title: "Опрости и пресметни", n: 3, kind: "inputs", gen: "genValue", rule: "Не замествай веднага! Първо опрости — кубовете се унищожават и остава малко." },
      { title: "Не зависи от x", n: 3, kind: "inputs", gen: "genConst", rule: "Ако след опростяването не остане x — стойността е една и съща при всяко x." },
      { title: "Пресметни умно", n: 3, kind: "inputs", gen: "genFrac", rule: "Познай формулата в числата: 49³ − 31³ = (49 − 31)(49² + 49 · 31 + 31²)." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Най-честите грешки: (a − b)² = a² − b², забравени тройки в куба, знак след минус пред скоба." }
    ],
    printLead: "Опрости и пресметни.",
    print: printFrom([genNormal, genValue, genConst, genFrac])
  };
