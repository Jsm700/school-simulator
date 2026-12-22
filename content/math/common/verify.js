// node verify.js <папка на урока> [брой]  — проверява генераторите на урок по общия шаблон
// • quiz: верният отговор е сред вариантите, вариантите са различни
// • inputs: ако q е уравнение с x — всеки корен го удовлетворява; при none — няма корен в мрежа от точки
// • lines: bad е валиден индекс
const path = require("path");
const dir = path.resolve(process.argv[2]); const N = +(process.argv[3] || 5000);
const { MG, LESSON } = require(path.join(dir, "gen.js"));
let bad = 0; const fail = (m) => { bad++; if (bad < 12) console.log("FAIL", JSON.stringify(m)); };
function toJs(s) {
  return s.replace(/−/g, "-").replace(/·/g, "*").replace(/,(\d)/g, ".$1").replace(/x²/g, "(x**2)").replace(/x³/g, "(x**3)").replace(/x⁴/g, "(x**4)")
    .replace(/\)²/g, ")**2").replace(/\)³/g, ")**3").replace(/(\d)²/g, "($1**2)")
    .replace(/\|([^|]*)\|/g, "Math.abs($1)").replace(/\|([^|]*)\|/g, "Math.abs($1)")
    .replace(/(\d|\))\s*(x|\(|Math)/g, "$1*$2").replace(/x\s*\(/g, "x*(").replace(/x\s*Math/g, "x*Math").replace(/(?<![*\d.])(\d+)\/(\d+)/g, "($1/$2)");
}
function sides(q) { const p = q.split(" = "); if (p.length !== 2 || !/x/.test(q)) return null; try { return [Function("x", "return " + toJs(p[0])), Function("x", "return " + toJs(p[1]))]; } catch (e) { return "ERR:" + toJs(q); } }
for (const lv of [1, 2]) for (const C of LESSON.cards) for (let i = 0; i < N; i++) {
  const t = MG[C.gen](lv);
  if (!t) { fail([C.gen, lv, "null"]); continue; }
  if (/-(79|[89]\d|1\d\d)$/.test(dir) && !(t.steps && t.steps.length >= 2)) fail([C.gen, lv, "няма подробно решение"]);
  if (C.kind === "quiz") { if (!t.opts.includes(t.ans) || new Set(t.opts).size !== t.opts.length) fail([C.gen, t.q, t.opts, t.ans]); }
  if (C.kind === "lines") { if (!(t.bad >= 0 && t.bad < t.lines.length)) fail([C.gen, t]); if (t.bad === 0 && !t.firstCanBeBad) fail([C.gen, "грешката е в ред 1, а той е заключен", t.key]); }
  if (C.kind === "chips") { if (!t.chips.some((c) => c.ok)) fail([C.gen, "no ok chip", t.q]); }
  if (C.kind === "ineq") {   // даденото неравенство (iq или q) срещу отговора в мрежа от точки и до самата граница
    const m = (t.iq || t.q).split(/ ([<>≤≥]) /), v = t.v || "x", ok = (a, o, b) => (Math.abs(a - b) < 1e-9 ? o === "≤" || o === "≥" : o === "<" || o === "≤" ? a < b : a > b);
    if (m.length !== 3) { fail([C.gen, "не е неравенство", t.iq || t.q]); continue; }
    let f; try { f = [m[0], m[2]].map((z) => Function("x", "return " + toJs(z.split(v).join("x")))); } catch (e) { fail([C.gen, "ERR", t.iq || t.q]); continue; }
    if (!t.all && !t.none && (typeof t.val !== "number" || isNaN(t.val) || !"<≤>≥".includes(t.sign))) { fail([C.gen, "val", t.q]); continue; }
    const pts = [t.val || 0, (t.val || 0) - 1e-3, (t.val || 0) + 1e-3]; for (let x = -30; x <= 30; x += 1.25) pts.push(x);
    for (const x of pts) { if (t.pos && x <= 0) continue; const g = ok(f[0](x), m[1], f[1](x)), w = t.all ? true : t.none ? false : ok(x, t.sign, t.val); if (g !== w) { fail([C.gen, "решение", t.iq || t.q, x, t.sign, t.val, t.all, t.none]); break; } }
  }
  if (C.kind === "inputs") {
    t.fields.forEach((f) => { if (typeof f.val !== "number" || isNaN(f.val)) fail([C.gen, "val", t.q, f]); });
    if (t.check === false || t.noEqCheck) continue;
    const f = sides(t.q || "");
    if (typeof f === "string") { fail([C.gen, f]); continue; }
    if (!f || t.noEqCheck) continue;
    if (t.none) { for (let x = -60; x <= 60; x += 1 / 12) if (Math.abs(f[0](x) - f[1](x)) < 1e-9) { fail([C.gen, "none but root", t.q, x]); break; } }
    else t.fields.forEach((fl) => { if (/^x/.test(fl.label || "x") && Math.abs(f[0](fl.val) - f[1](fl.val)) > 1e-6) fail([C.gen, "root", t.q, fl.val]); });
  }
}
console.log(path.basename(dir), "bad", bad);
const out = LESSON.print(2, MG); console.log(out.slice(0, 3).map((o) => o.a).join("\n"));
