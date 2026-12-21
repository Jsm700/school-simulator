  // Урок 21 „Умножение на многочлен с многочлен“ (стр. 42–43)
  function lin(lv, v) { v = v || "x"; return A.norm([T(lv === 1 ? 1 : pick([1, 1, 2, 3]), v)[0], T(nz(-7, 7))[0]]); }
  function lin2(lv) { return lv === 1 ? lin(lv) : pick([lin(lv), A.norm([T(1, "x")[0], T(nz(-3, 3), "y")[0]])]); }
  // произведение като „формула“: текст, вярно разкриване, типични грешки
  function prod(p, q) {
    var e = mul(p, q), fl = add(mul([p[0]], [q[0]]), mul(p.slice(1), q.slice(1)));
    var bad = [fl]; if (p.length === 2 && q.length === 2) { var c1 = mul([p[0]], [q[1]]), c2 = mul([p[1]], [q[0]]); bad.push(add(mul([p[0]], [q[0]]), sc(c1, -1), c2, mul([p[1]], [q[1]]))); }
    bad = bad.filter(function (b) { return !eq(b, e); });
    return { text: "(" + str(p) + ")(" + str(q) + ")", exp: e, bad: bad, note: "Всеки член на първата скоба се умножава по всеки член на втората." };
  }
  function stepsPQ(p, q) { var terms = []; p.forEach(function (a) { q.forEach(function (b) { terms.push(mul([a], [b])[0]); }); });
    return [S("Умножи ВСЕКИ член на първата скоба по ВСЕКИ член на втората.", A.raw(terms), "При 2 и 2 члена — 4 произведения; при 2 и 3 — 6."), S("Събери подобните.", str(A.norm(terms)), "")]; }
  // 1. Кой е резултатът?
  function genMul(lv) {
    var p = lin(lv), q = lin2(lv), f = prod(p, q), w = f.bad.map(str), sgn = add(mul([p[0]], [q[0]]), sc(mul(p.slice(1), q.slice(1)), -1), mul([p[0]], q.slice(1)), mul(p.slice(1), [q[0]]));
    if (!eq(sgn, f.exp)) w.push(str(sgn)); w.push(str(add(f.exp, T(1, "x"))));
    return Q(f.text, f.text + " = ?", str(f.exp), shuffle(w), f.text + " = " + str(f.exp) + ".", { ask: "Умножи.", wrong: "Не е това. Четири произведения: първи по първи, първи по втори, втори по първи, втори по втори.", steps: stepsPQ(p, q) });
  }
  // 2. Попълни
  function genFill(lv) {
    var p = lin(lv), q = lv === 1 ? lin(lv) : A.norm([T(1, "x2")[0], T(nz(-6, 6), "x")[0], T(nz(-9, 9))[0]]), f = prod(p, q);
    return cf(f.exp, lv === 1 ? ["x2", "x1", ""] : ["x3", "x2", "x1", ""], { key: f.text, q: f.text + " = ?", why: f.text + " = " + str(f.exp) + ".", hints: ["Всеки член на първата скоба по всеки член на втората.", "Събери подобните."], steps: stepsPQ(p, q) });
  }
  // 3. Опрости
  function genSimp(lv) {
    var p = lin(1), q = lin(1), r = ri(0, 2), P;
    var kk = ri(2, 12);
    if (r === 0) P = [{ s: 1, f: prod(A.norm([T(1, "x2")[0], T(nz(-4, 4), "x")[0]]), lin(1)) }, { s: pick([1, -1]), f: { text: m1(T(kk, "x")), exp: T(kk, "x"), plain: 1 } }];
    else if (r === 1) P = [{ s: 1, f: prod(p, q) }, { s: -1, k: T(1, "x"), f: { text: "(" + str(lin(1)) + ")", exp: lin(1) } }];
    else P = [{ s: 1, f: prod(lin(lv), lin(lv)) }, { s: -1, f: prod(lin(1), lin(1)) }];
    var v = A.value(P), q0 = A.expr(P), c = A.chain(P, "none");
    return cf(v, ["x3", "x2", "x1", ""], { key: q0, q: q0 + " = ?", why: c.lines.join(" ").replace(/ = =/g, " ="), hints: ["Разкрий всяко произведение.", "Минус пред скоба сменя всички знаци в нея."],
      steps: [S("Умножи скобите.", c.lines[1].slice(2), "Всеки член по всеки член."), S("Махни скобите.", c.lines[2].slice(2), ""), S("Събери подобните.", c.lines[3].slice(2), "")] });
  }
  // 4. Парцелът
  function genPlot(lv) {
    var d = pick([5, 10, 12, 20]), a = pick([2, 3, 5]), up = lv === 2 && Math.random() < 0.5; // up: ширината +a, дължината −a
    var S1 = "x(x + " + d + ")", S2 = up ? "(x + " + a + ")(x + " + (d - a) + ")" : "(x " + M + " " + a + ")(x + " + (d + a) + ")";
    var e2 = up ? mul(add(T(1, "x"), T(a)), add(T(1, "x"), T(d - a))) : mul(add(T(1, "x"), T(-a)), add(T(1, "x"), T(d + a))), dv = A.cval(sub(e2, mul(T(1, "x"), add(T(1, "x"), T(d)))));
    return { key: "p" + d + a + up, prob: "Парцел-правоъгълник: дължината е с " + d + " m по-голяма от ширината x. " + (up ? "Увеличили ширината с " + a + " m и намалили дължината с " + a + " m." : "Намалили ширината с " + a + " m и увеличили дължината с " + a + " m."),
      q: "S₁ = " + S1 + ",   S₂ = " + S2, ask: "Колко е S₂ − S₁ (в m²)?", fields: [{ label: "S₂ − S₁ =", val: dv, after: "m²" }], check: false, noEqCheck: true,
      why: "S₂ = " + str(e2) + ", S₁ = x² + " + d + "x. S₂ − S₁ = " + num(dv) + " m² — " + (dv < 0 ? "парцелът е станал по-малък с " + num(-dv) + " m²." : "по-голям с " + dv + " m²."), hints: ["Разкрий S₂.", "Извади S₁ — x² и x ще се унищожат."],
      steps: [S("Разкрий S₂.", str(e2), "Всеки член по всеки."), S("Извади S₁ = x² + " + d + "x.", num(dv), "Не зависи от x — промяната е еднаква за всеки парцел.")] };
  }
  // 5. Хвани грешката
  function genCatch(lv) { var P = [{ s: 1, f: prod(lin(lv), lin(lv)) }, { s: pick([1, -1]), f: prod(lin(1), lin(1)) }]; return lines(A.chain(P)); }

  var MG = { genMul: genMul, genFill: genFill, genSimp: genSimp, genPlot: genPlot, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = {
    eyebrow: "Урок 21", title: "Умножение на многочлен с многочлен", color: "#D0461F",
    introRule: "<b>Всеки член</b> на единия многочлен се умножава с <b>всеки член</b> на другия и произведенията се събират: (x + 5)(x + 2) = x² + 2x + 5x + 10 = x² + 7x + 10.",
    levels: [["основно", "(x + a)(x + b)"], ["като в учебника", "коефициенти, x + y, по тричлен"]],
    cards: [
      { title: "Умножи", n: 4, kind: "quiz", gen: "genMul", rule: "2 × 2 члена = 4 произведения. Не пропускай средните!" },
      { title: "Попълни", n: 3, kind: "inputs", gen: "genFill", rule: "Всеки по всеки, после събери подобните." },
      { title: "Опрости", n: 3, kind: "inputs", gen: "genSimp", rule: "Умножи скобите, махни ги (внимавай с минуса), събери подобните." },
      { title: "Парцелът", n: 3, kind: "inputs", gen: "genPlot", rule: "Изрази двете лица с x и ги извади." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Липсващ член при умножението; знак след минус пред скоба." }
    ],
    printLead: "Умножи и приведи в нормален вид.",
    print: printFrom([genMul, genFill, genSimp, genPlot])
  };
