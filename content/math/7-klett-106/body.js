  // Урок 106 „Линейно неравенство с едно неизвестно“ (стр. 54–55)
  var MUL = function (k, p) { return (k === 1 ? "" : k) + "(" + str(p) + ")"; };
  function fits(t, d) { return !t.all && !t.none && nice(t.val, d) && Math.abs(t.val) <= 25; }
  // 1. Без скоби (зад. 1 б, в; задача 1 а)
  function genLin(lv) {
    for (;;) { var o = pick(OPS), a = nz(-9, 9), b = nz(-20, 20), c = lv === 1 ? 0 : ri(-6, 6), d = ri(-20, 20), l = X(a, b), r = X(c, d), rev = Math.random() < 0.3, q = (a < 0 || rev ? num(b) + sgn(a) + (Math.abs(a) === 1 ? "" : Math.abs(a)) + "x" : str(l)) + " " + o + " " + str(r), t = lin(q, l, r, o); if (a !== c && fits(t, lv === 1 ? 1 : 9) && !(lv === 2 && Number.isInteger(t.val) && Math.random() < 0.5)) { t.steps = t.steps.filter(function (s) { return s.f !== str(l) + " " + o + " " + str(r); }); if (t.steps.length < 2) t.steps.unshift(S("Какво искаме да получим?", "само x от едната страна", "Решенията се записват като x > a, x < a, x ≥ a или x ≤ a.")); t.why = t.why.replace(" ⇔ " + str(l) + " " + o + " " + str(r) + " ⇔", " ⇔"); return t; } }
  }
  // 2. Със скоби (зад. 1, задача 2 а и 4 а)
  function genBr(lv) {
    for (;;) { var o = pick(OPS), p = ri(2, 6), a = nz(-7, 7), r = ri(2, 5), b = nz(-7, 7), c = ri(-15, 15), t, l, R1, q;
      if (Math.random() < 0.5) { l = sc(X(1, a), p); R1 = sc(X(Math.random() < 0.5 ? -1 : 1, b), r); q = MUL(p, X(1, a)) + " " + o + " " + r + "(" + (co(R1, 1) < 0 ? num(b) + " " + M + " x" : lt(1, b)) + ")"; }
      else { var m = lv === 2 ? ri(1, 3) : 1; l = sub(sc(X(m, a), p), sc(X(1, b), r)); R1 = T(c); q = MUL(p, X(m, a)) + " " + M + " " + MUL(r, X(1, b)) + " " + o + " " + num(c); }
      if (!co(sub(l, R1), 1)) continue; t = lin(q, l, R1, o); if (fits(t, lv === 1 ? 1 : 7)) return t; }
  }
  // 3. С дроби (задача 2 б и 4 б, зад. 1 ж–к)
  function genFr(lv) {
    for (;;) { var o = pick(OPS), pq0 = pick([[2, 3], [3, 2], [2, 4], [4, 2], [3, 6], [2, 5], [3, 4], [5, 2]]), p = pq0[0], r = pq0[1], m = p * r / L.gcd(p, r), a = lv === 1 ? 1 : ri(1, 3), b = nz(-7, 7), c = lv === 1 ? 1 : ri(1, 4), d = nz(-7, 7), e = lv === 1 ? ri(-3, 3) : ri(-3, 5), pl = lv === 1 && Math.random() < 0.6, s = pl ? 1 : -1;
      var q = "(" + lt(a, b) + ")/" + p + (pl ? " + " : " " + M + " ") + "(" + lt(c, d) + ")/" + r + " " + o + " " + num(e), l = add(sc(X(a, b), m / p), sc(X(c, d), s * m / r)), mid = MUL(m / p, X(a, b)) + (pl ? " + " : " " + M + " ") + MUL(m / r, X(c, d)) + " " + o + " " + num(m * e); if (!co(l, 1)) continue;
      var t = lin(q, l, T(m * e), o, { pre: [S("С кое число да умножим, за да махнем знаменателите?", mid, "Умножаваме двете страни с " + m + " — общото кратно на " + p + " и " + r + ". Положително е, знакът остава.")] }); t.hints.unshift("Умножи двете страни с " + m + "."); if (fits(t, lv === 1 ? 2 : 7)) return t; }
  }
  // 4. Всяко число или няма решение (задача 1 б, в; 3; зад. 3 и 4)
  function genSpec(lv) {
    var o = pick(OPS), k = ri(2, 6), a = nz(-6, 6), b = nz(-15, 15), m = pick(lv === 1 ? [0, 1, 1, 3] : [1, 2, 2, 4, 3]), t;
    if (m === 0) { var c = ri(-6, 6), d = ri(-6, 6); if (c === d) d++; return lin((c ? "x" + sgn(c) + Math.abs(c) : "x") + " " + o + " " + (d ? "x" + sgn(d) + Math.abs(d) : "x"), X(1, c), X(1, d), o); }
    if (m === 1) return lin(MUL(k, X(1, a)) + " " + o + " " + lt(k, b), sc(X(1, a), k), X(k, b), o);
    if (m === 2) return lin("(x" + sgn(a) + Math.abs(a) + ")² " + o + " x(x" + sgn(a) + 2 * Math.abs(a) + ")" + sgn(b) + Math.abs(b), add(T(1, "x2"), X(2 * a, a * a)), add(T(1, "x2"), X(2 * a, b)), o);
    if (m === 4) return spec4(ri(2, 4), k, a, b, o);
    for (;;) { t = genBr(1); if (t.val) return t; }
  }
  function spec4(n, k, a, b, o) { var e = nz(-4, 4); return lin(n + "(" + lt(k, a) + ") " + o + " " + k + "(" + lt(n, e) + ")" + sgn(b) + Math.abs(b), sc(X(k, a), n), add(sc(X(n, e), k), T(b)), o); }
  // 5. Хвани грешката
  function genCatch(lv) {
    for (;;) { var o = pick(OPS), a = ri(2, 6), b = nz(-6, 6), c = ri(2, 7), d = nz(-6, 6), e = lv === 1 ? 0 : ri(-9, 9), K = a - c, C = a * b - c * d, kind = pick(["br", "mv", "fl", "fl"]); if (!K || !C || Math.abs(K) === 1) continue;
      var ln = function (ks, cs, N, sg2) { return [MUL(a, X(1, b)) + " " + M + " " + MUL(c, X(1, d)) + " " + o + " " + num(e), "⇔ " + a + "x" + sgn(a * b) + Math.abs(a * b) + " " + M + " " + c + "x" + sgn(ks) + Math.abs(ks) + " " + o + " " + num(e), "⇔ " + str(X(K, cs)) + " " + o + " " + num(e), "⇔ " + cx(K) + " " + o + " " + num(N), "⇔ x " + sg2 + " " + dt(N / K)]; };
      var so = K < 0 ? flip(o) : o, good = ln(-c * d, C, e - C, so), bad, ls, why;
      if (kind === "br") { var C2 = a * b + c * d; if (!C2) continue; ls = ln(c * d, C2, e - C2, so); bad = 1; why = "Минусът пред скобата се отнася и за втория член: " + M + c + " · " + (d < 0 ? "(" + num(d) + ")" : d) + " = " + num(-c * d) + "."; if (!nice((e - C2) / K, 7)) continue; }
      if (kind === "mv") { ls = ln(-c * d, C, e + C, so); bad = 3; why = num(C) + " се прехвърля с противоположен знак: " + cx(K) + " " + o + " " + num(e - C) + "."; if (!nice((e + C) / K, 7)) continue; }
      if (kind === "fl") { ls = ln(-c * d, C, e - C, flip(so)); bad = 4; why = K < 0 ? "Делим с " + num(K) + " — отрицателно число, знакът трябва да се обърне." : "Делим с " + K + " — положително число, знакът не се обръща."; }
      if (!nice((e - C) / K, 7)) continue;
      return { key: ls.join("|"), lines: ls, bad: bad, why: "Ред " + (bad + 1) + " е грешен. " + why + " Верният ред е: " + good[bad].slice(2) + ".", steps: [S("Разкрий скобите.", good[1].slice(2), "Пази знаците при минус пред скоба."), S("Направи приведение.", good[2].slice(2), ""), S("Прехвърли числото.", good[3].slice(2), "С противоположен знак."), S("Раздели на " + num(K) + ".", good[4].slice(2), K < 0 ? "Отрицателно число — знакът се обръща." : "Положително число — знакът остава."), S("Къде е разликата?", "Ред " + (bad + 1), why)] }; }
  }
  var MG = { genLin: genLin, genBr: genBr, genFr: genFr, genSpec: genSpec, genCatch: genCatch, shuffle: shuffle, parse: L.parse };
  var LESSON = { eyebrow: "Урок 106", title: "Линейно неравенство с едно неизвестно", color: "#7A8F00",
    introRule: "Свеждаме до вида <b>ax > b</b>. При <b>a > 0</b> делим и знакът остава. При <b>a < 0</b> делим и <b>обръщаме знака</b>. При <b>a = 0</b> x изчезва: остава 0 > b. Ако е вярно — <b>всяко число</b> е решение, ако не е — <b>няма решение</b>. Дроби махаме, като умножим с общото кратно.",
    levels: [["основно", "цели граници"], ["като в учебника", "дробни граници, скоби, формули"]],
    cards: [{ title: "Без скоби", n: 4, kind: "ineq", gen: "genLin", rule: "x вляво, числата вдясно. После дели." },
      { title: "Със скоби", n: 3, kind: "ineq", gen: "genBr", rule: "Минус пред скоба сменя знаците на всички членове вътре." },
      { title: "С дроби", n: 3, kind: "ineq", gen: "genFr", rule: "Умножи двете страни с общото кратно на знаменателите." },
      { title: "Всяко число или нито едно", n: 4, kind: "ineq", gen: "genSpec", rule: "Ако x изчезне, провери вярно ли е останалото." },
      { title: "Хвани грешката", n: 3, kind: "lines", gen: "genCatch", rule: "Скоби, прехвърляне, делене — къде е сгрешено?" }],
    printLead: "Реши неравенствата.", print: printFrom([genLin, genBr, genFr, genSpec]) };
