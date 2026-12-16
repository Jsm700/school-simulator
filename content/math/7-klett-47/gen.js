// 7. клас (Клет), урок 47 „Уравнения, свеждащи се до линейни“ (стр. 84–85)
(function (root) {
  "use strict";
  var L = typeof module !== "undefined" && module.exports ? require("../common/mlib.js") : root.ML;
  var M = L.M, ri = L.ri, pick = L.pick, nz = L.nz, num = L.num, rtext = L.rtext, lin = L.lin, plus = L.plus, shuffle = L.shuffle;
  function sq(n) { return n * n; }
  function xk(k, p) { // k·x^p като текст: 4x², −x³
    var pw = p === 1 ? "x" : "x" + ["", "", "²", "³", "⁴"][p];
    return k === 1 ? pw : k === -1 ? M + pw : num(k) + pw;
  }
  function poly(terms) { // [[k, p], ...] → „x³ − 6x² + 9x“
    var s = "";
    terms.forEach(function (t) { var k = t[0], p = t[1]; if (k === 0) return;
      var body = p === 0 ? num(Math.abs(k)) : xk(Math.abs(k), p);
      s += s === "" ? (k < 0 ? M : "") + body : (k < 0 ? " " + M + " " : " + ") + body; });
    return s || "0";
  }
  function uniq(a) { var o = []; a.forEach(function (v) { if (!o.some(function (w) { return Math.abs(w - v) < 1e-9; })) o.push(v); }); return o; }
  function rootFields(rs) { rs = uniq(rs); return rs.map(function (r, i) { return { label: "x" + "₁₂₃₄"[i] + " =", val: r }; }); }

  // ---------- общ избор на уравнение (за карти 1 и 5) ----------
  function pickEq(lv) {
    var t = pick(lv === 1 ? ["cubic", "pow4", "common", "square"] : ["cubic", "pow4", "common", "square", "scaled", "complete", "cube"]);
    if (t === "cubic") { var k = ri(1, 7); return { kind: t, q: poly([[1, 3], [-sq(k), 1]]) + " = 0", f: "x(x" + plus(-k) + ")(x" + plus(k) + ") = 0", roots: [0, k, -k],
      wrongF: ["x(x" + plus(-k) + ")² = 0", "x²(x" + plus(-sq(k)) + ") = 0"], steps: ["Изнеси x: x(x² " + M + " " + sq(k) + ") = 0", "a² − b² = (a − b)(a + b)"] }; }
    if (t === "pow4") { var a = ri(1, 3); var c = Math.pow(a, 4); return { kind: t, q: c + " = x⁴", f: "(" + sq(a) + " " + M + " x²)(" + sq(a) + " + x²) = 0  →  (" + a + " " + M + " x)(" + a + " + x)(" + sq(a) + " + x²) = 0", roots: [a, -a],
      wrongF: ["(" + a + " " + M + " x)⁴ = 0", "(" + sq(a) + " " + M + " x²)² = 0"], steps: ["Всичко вляво: " + c + " " + M + " x⁴ = 0", sq(a) + "² " + M + " (x²)² — разлика на квадрати", "x² + " + sq(a) + " > 0 винаги — този множител не дава корен"] }; }
    if (t === "common") { var r = nz(-6, 6), d = r; while (d === r) d = nz(-6, 6); var m = d - r; // (x − r)² = m(x − r)
      return { kind: t, q: "(x" + plus(-r) + ")² = " + num(m) + "(x" + plus(-r) + ")", f: "(x" + plus(-r) + ")(x" + plus(-(r + m)) + ") = 0", roots: [r, r + m],
        wrongF: ["x" + plus(-r) + " = " + num(m) + "   (делим на x" + plus(-r) + ")", "(x" + plus(-r) + ")(x" + plus(-r + m) + ") = 0"], steps: ["Всичко вляво: (x" + plus(-r) + ")² " + M + " " + num(m) + "(x" + plus(-r) + ") = 0", "Изнеси общия множител (x" + plus(-r) + "): (x" + plus(-r) + ")(x" + plus(-r) + " " + M + " " + num(m).replace(M, "(" + M) + (m < 0 ? ")" : "") + ") = 0", "Не дели на (x" + plus(-r) + ") — губиш корен!"] }; }
    if (t === "square") { var r2 = nz(-6, 6); return { kind: t, q: poly([[1, 3], [-2 * r2, 2], [sq(r2), 1]]) + " = 0", f: "x(x" + plus(-r2) + ")² = 0", roots: [0, r2],
      wrongF: ["x(x" + plus(-r2) + ")(x" + plus(r2) + ") = 0", "x²(x" + plus(-r2) + ") = 0"], steps: ["Изнеси x: x(x²" + plus(-2 * r2).replace(/(\d+)$/, "$1x") + plus(sq(r2)) + ") = 0", "В скобата е точен квадрат: (x" + plus(-r2) + ")²"] }; }
    if (t === "scaled") { var p = ri(2, 9), q = ri(1, 9); if (L.gcd(p, q) !== 1) return pickEq(lv); // p²x³ = q²x
      return { kind: t, q: poly([[sq(p), 3]]) + " = " + xk(sq(q), 1), f: "x(" + p + "x " + M + " " + q + ")(" + p + "x + " + q + ") = 0", roots: [0, q / p, -q / p],
        wrongF: [p + "x " + M + " " + q + " = 0   (делим на x)", "x(" + p + "x " + M + " " + q + ")² = 0"], steps: ["Всичко вляво и изнеси x: x(" + sq(p) + "x² " + M + " " + sq(q) + ") = 0", "(" + p + "x)² − " + q + "² — разлика на квадрати"] }; }
    if (t === "complete") { var u = nz(-7, 7), v = u; while (v === u) v = nz(-7, 7); // (x − u)(x − v) = x² − (u+v)x + uv
      var B = -(u + v), C = u * v; if (B % 2) return pickEq(lv); var h = B / 2, k2 = sq(h) - C;
      return { kind: t, q: poly([[1, 2], [B, 1], [C, 0]]) + " = 0", f: "(x" + plus(-u) + ")(x" + plus(-v) + ") = 0", roots: [u, v],
        wrongF: ["(x" + plus(u) + ")(x" + plus(v) + ") = 0", "(x" + plus(h) + ")² = 0"], steps: ["Отдели точен квадрат: (x" + plus(h) + ")² " + M + " " + k2 + " = 0", "Разлика на квадрати: (x" + plus(h) + " " + M + " " + Math.sqrt(k2) + ")(x" + plus(h) + " + " + Math.sqrt(k2) + ") = 0"] }; }
    // cube: x³ − 1 = (x − 1)(5x − 7) тип: (x − 1)(x² + x + 1) = (x − 1)(ax + b)
    var a3 = pick([3, 4, 5, 6]), b3 = 1 - a3 + ri(-3, 3); // x² + x + 1 − a3 x − b3 = x² + (1 − a3)x + (1 − b3)
    var B3 = 1 - a3, C3 = 1 - b3; if (B3 * B3 - 4 * C3 >= 0) return pickEq(lv);
    return { kind: t, q: "x³ " + M + " 1 = (x " + M + " 1)(" + lin(a3, b3) + ")", f: "(x " + M + " 1)(" + poly([[1, 2], [B3, 1], [C3, 0]]) + ") = 0", roots: [1],
      wrongF: ["x² + x + 1 = " + lin(a3, b3) + "   (делим на x − 1)", "(x " + M + " 1)³ = (x " + M + " 1)(" + lin(a3, b3) + ")"],
      steps: ["x³ − 1 = (x − 1)(x² + x + 1)", "Изнеси (x − 1) — не дели!", "Вторият множител е точен квадрат + положително число → няма корен"] };
  }

  // ---------- 1. Разложи ----------
  function genFactor(lv) {
    var e = pickEq(lv);
    return { key: e.q, q: e.q, ask: "Кое е вярното разлагане?", opts: [e.f].concat(e.wrongF), ans: e.f,
      why: e.steps.join(". ") + ".", wrong: "Не е това. Прехвърли всичко от едната страна и разлагай — не дели на израз с x." };
  }

  // ---------- 2. Кои са корените? ----------
  function genRoots(lv) {
    var r1 = nz(-6, 6), r2 = r1; while (r2 === r1) r2 = nz(-6, 6);
    var fs = ["(x" + plus(-r1) + ")", "(x" + plus(-r2) + ")"], rs = [r1, r2], extra;
    if (Math.random() < 0.5) { fs.unshift("x"); rs.push(0); }
    var c = ri(1, 9), kind = pick(lv === 1 ? ["sq"] : ["sq", "shift"]);
    extra = kind === "sq" ? "(x² + " + c + ")" : "((x" + plus(-r1) + ")² + " + c + ")";
    fs.splice(ri(0, fs.length), 0, extra);
    var cand = uniq(rs.concat([-r1, -r2, c, -c, r1 + 1]).filter(function (v) { return v !== undefined; })).slice(0, 7);
    var chips = shuffle(cand).map(function (v) { return { t: num(v), ok: rs.some(function (w) { return w === v; }) }; });
    return { key: fs.join(""), q: fs.join("") + " = 0", ask: "Отбележи всички корени.", chips: chips,
      why: "Корени: " + uniq(rs).map(num).join(", ") + ". Множителят " + extra + " е винаги положителен — не дава корен.",
      wrong: "Всеки множител с x приравни на 0. Но квадрат + положително число никога не е 0." };
  }

  // ---------- 3. Точен квадрат ----------
  function genSquare(lv) {
    var b, c, h, k;
    if (lv === 1) { b = 2 * nz(-5, 5); h = b / 2; k = ri(1, 9); c = h * h + k; }
    else { b = Math.random() < 0.5 ? nz(-9, 9) : 2 * nz(-5, 5); h = b / 2; var q = Math.random() < 0.5 ? 4 : 1; k = ri(1, 12) / q; c = h * h + k; if (!Number.isInteger(c)) return genSquare(lv); }
    var Q = poly([[1, 2], [b, 1], [c, 0]]);
    return { key: Q, q: Q, ask: "Отдели точен квадрат:", check: false,
      fields: [{ label: "= (x " + (h < 0 ? M : "+"), val: Math.abs(h), after: ")²" }, { label: "+", val: k }],
      why: Q + " = (x " + (h < 0 ? M : "+") + " " + rtext(Math.abs(h)) + ")² + " + rtext(k) + ". Квадратът е ≥ 0, а " + rtext(k) + " > 0 — изразът е винаги положителен и уравнението " + Q + " = 0 няма решение.",
      hints: ["Числото в скобата е половината от коефициента пред x: " + rtext(Math.abs(b)) + " : 2.", "(x " + (h < 0 ? M : "+") + " " + rtext(Math.abs(h)) + ")² = x²" + plus(b).replace(/([\d,\/]+)$/, "$1x") + " + " + rtext(h * h) + ". Колко още трябва до " + c + "?"] };
  }

  // ---------- 4. Модул в модул ----------
  function genNested(lv) {
    for (;;) {
      var a = lv === 1 ? 1 : pick([1, 2, 2, 3]), b = nz(-6, 6), m = ri(1, 9), n = ri(1, 8);
      var inner = [m + n, m - n].filter(function (v) { return v >= 0; });
      var rs = []; inner.forEach(function (v) { rs.push((v - b) / a, (-v - b) / a); });
      rs = uniq(rs); if (!rs.every(function (r) { return Math.abs(r * 2 - Math.round(r * 2)) < 1e-9; })) continue;
      var E = lin(a, b), q = "||" + E + "| " + M + " " + m + "| = " + n;
      return { key: q, q: q, noEqCheck: true, fields: rootFields(rs), anyOrder: true,
        why: "|" + E + "| " + M + " " + m + " = " + n + " или = " + M + n + " → |" + E + "| = " + (m + n) + (m - n >= 0 ? " или |" + E + "| = " + (m - n) : " (а |" + E + "| = " + (m - n) + " няма решение)") + ". Корени: " + rs.map(rtext).join("; ") + ".",
        hints: ["Външният модул: |" + E + "| " + M + " " + m + " = " + n + "  или  |" + E + "| " + M + " " + m + " = " + M + n, "Значи |" + E + "| = " + (m + n) + "  или  |" + E + "| = " + (m - n) + (m - n < 0 ? " — второто няма решение!" : "")] };
    }
  }

  // ---------- 5. Сама ----------
  function genSolo(lv) {
    var e = pickEq(lv), rs = uniq(e.roots);
    return { key: e.q, q: e.q, fields: rootFields(rs), anyOrder: true, ask: "Корените са " + rs.length + ". Намери ги.", why: "Разлагане: " + e.f + ". Корени: " + rs.map(rtext).join("; ") + ".", hints: e.steps };
  }

  var MG = { genFactor: genFactor, genRoots: genRoots, genSquare: genSquare, genNested: genNested, genSolo: genSolo, shuffle: shuffle, parse: L.parse, pickEq: pickEq };
  var LESSON = {
    eyebrow: "Урок 47", title: "Уравнения, свеждащи се до линейни", color: "#D0461F", steps: true,
    introRule: "Прехвърли всичко от <b>едната страна</b>, <b>разложи</b> на множители, после „произведение = 0“. Никога не дели на израз с x. Квадрат + положително число <b>никога</b> не е 0.",
    levels: [["основно", "x³ − k²x, x⁴ = c, общ множител, точен квадрат"], ["като в учебника", "дроби в корените, отделяне на точен квадрат, x³ − 1"]],
    cards: [
      { title: "Разложи", n: 4, kind: "quiz", gen: "genFactor", rule: "Всичко на една страна → изнеси общ множител → формули: a² − b² = (a − b)(a + b), (a ± b)² = a² ± 2ab + b²." },
      { title: "Кои са корените?", n: 4, kind: "chips", gen: "genRoots", rule: "Всеки множител с x = 0 дава корен. Множител като x² + 4 или (x − 2)² + 4 е винаги положителен — от него няма корен." },
      { title: "Точен квадрат", n: 4, kind: "inputs", gen: "genSquare", rule: "x² + bx + c = (x + b/2)² + (c − (b/2)²). Ако второто число е положително — изразът никога не е 0." },
      { title: "Модул в модул", n: 3, kind: "inputs", gen: "genNested", rule: "Махаш модулите отвън навътре. Всеки модул с положително число отдясно дава два случая; с отрицателно — нито един." },
      { title: "Сама", n: 3, kind: "inputs", gen: "genSolo", rule: "Целият път е твой. Броят на корените е даден. Корен-дроб пиши така: 2/3." }
    ],
    printLead: "Реши уравненията, като ги сведеш до произведение = 0.",
    print: function (lv) {
      var out = [], seen = {};
      while (out.length < 10) {
        var e = out.length < 8 ? pickEq(lv) : null, t;
        if (e) { if (seen[e.q]) continue; seen[e.q] = 1; out.push({ q: e.q, a: e.q + "   →   " + e.f + ";   x = " + uniq(e.roots).map(rtext).join("; ") }); }
        else { t = genNested(lv); out.push({ q: t.q, a: t.q + "   →   x = " + t.fields.map(function (f) { return rtext(f.val); }).join("; ") }); }
      }
      return out;
    }
  };
  if (typeof module !== "undefined" && module.exports) module.exports = { MG: MG, LESSON: LESSON };
  else { root.MG = MG; root.LESSON = LESSON; }
})(this);
