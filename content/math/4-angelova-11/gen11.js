// Генератори за 4. клас „Числата над 1000“ (уроци 11–18, Ангелова и др.)
// Работи в браузъра (window.MG11) и в node (module.exports) за тестове.
(function (root) {
  "use strict";
  var NB = " ";
  function ri(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(a) { return a[Math.floor(Math.random() * a.length)]; }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  // както в учебника: интервал между класовете от 5 цифри нагоре (4356, 23 415, 1 506 124)
  function fmt(n) { var s = String(n); if (s.length >= 5) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, NB); return s; }
  function parse(s) { s = String(s || "").replace(/[\s  .,]/g, ""); return /^\d+$/.test(s) ? parseInt(s, 10) : NaN; }

  // ---------- числа с думи ----------
  var U = ["", "едно", "две", "три", "четири", "пет", "шест", "седем", "осем", "девет"];
  var TEEN = ["десет", "единадесет", "дванадесет", "тринадесет", "четиринадесет", "петнадесет", "шестнадесет", "седемнадесет", "осемнадесет", "деветнадесет"];
  var TENS = ["", "", "двадесет", "тридесет", "четиридесет", "петдесет", "шестдесет", "седемдесет", "осемдесет", "деветдесет"];
  var HUND = ["", "сто", "двеста", "триста", "четиристотин", "петстотин", "шестстотин", "седемстотин", "осемстотин", "деветстотин"];
  // части на група 1–999; g: "n" (едно/две), "f" (една/две), "m" (един/два)
  function parts(v, g) {
    var h = Math.floor(v / 100), t = Math.floor(v / 10) % 10, u = v % 10, p = [];
    if (h) p.push(HUND[h]);
    if (t === 1) p.push(TEEN[u]);
    else {
      if (t) p.push(TENS[t]);
      if (u) p.push(u === 1 ? (g === "f" ? "една" : g === "m" ? "един" : "едно") : u === 2 ? (g === "m" ? "два" : "две") : U[u]);
    }
    return p;
  }
  function join(p) { return p.length > 1 ? p.slice(0, -1).join(" ") + " и " + p[p.length - 1] : p[0]; }
  function words(n) {
    if (n === 0) return "нула";
    var M = Math.floor(n / 1e6), K = Math.floor(n / 1000) % 1000, E = n % 1000, gr = [];
    if (M) gr.push({ p: parts(M, "m"), suf: M === 1 ? "" : " милиона", one: M === 1 ? "един милион" : null });
    if (K) gr.push({ p: parts(K, "f"), suf: K === 1 ? "" : " хиляди", one: K === 1 ? "хиляда" : null });
    if (E) gr.push({ p: parts(E, "n"), suf: "" });
    var out = gr.map(function (x) { return x.one || join(x.p) + x.suf; });
    // „и“ пред последната група, ако тя е проста (една част) и има по-висока група
    if (gr.length > 1 && gr[gr.length - 1].p.length === 1) out[out.length - 1] = "и " + out[out.length - 1];
    return out.join(" ");
  }

  var R = ["ед.", "дес.", "стот.", "хил.", "десетохил.", "стохил.", "млн.", "десетомлн.", "стомлн."];

  // ---------- 1. Сбор от разредни единици ----------
  function genExpand(lv) {
    var L = lv === 2 ? ri(6, 7) : ri(4, 6), n = ri(Math.pow(10, L - 1), Math.pow(10, L) - 1);
    var d = String(n).split("").reverse().map(Number);
    if (Math.random() < 0.4) d[ri(0, L - 2)] = 0; // празен разряд
    n = parseInt(d.slice().reverse().join(""), 10);
    var terms = []; for (var i = L - 1; i >= 0; i--) if (d[i]) terms.push([d[i], i]);
    var carry = false;
    if (lv === 2) { // един разряд с повече от 9 („+ 15 ед.“, „+ 12 дес.“)
      var low = terms.filter(function (t) { return t[1] < L - 1; });
      if (low.length) {
        var tt = pick(low), j = tt[1];
        var upIdx = terms.map(function (t) { return t[1]; }).indexOf(j + 1);
        if (upIdx >= 0 && terms[upIdx][0] > 1) { terms[upIdx][0] -= 1; tt[0] += 10; carry = true; }
      }
    }
    var text = terms.map(function (t) { return t[0] + " " + R[t[1]]; }).join(" + ");
    return { text: text, ans: n, carry: carry, why: text + " = " + fmt(n) + (carry ? ". Внимание: 10 от по-малкия разряд правят 1 от следващия." : "") };
  }

  // ---------- 2. Четене и писане ----------
  function genWords(lv) {
    var L = lv === 2 ? ri(5, 8) : ri(4, 6), n = ri(Math.pow(10, L - 1), Math.pow(10, L) - 1);
    var d = String(n).split(""); for (var k = 1; k < d.length; k++) if (Math.random() < 0.45) d[k] = "0"; n = parseInt(d.join(""), 10);
    if (lv === 2 && Math.random() < 0.5) return { mode: "type", text: words(n), ans: n };
    // разсейващи: размествания на нули и цифри (40 004 / 40 040 / 4 004)
    var s = String(n), opts = [n], tries = 0;
    while (opts.length < 3 && tries++ < 200) {
      var a = s.split(""), i = ri(0, a.length - 1), j = ri(0, a.length - 1), c = a[i]; a[i] = a[j]; a[j] = c;
      if (Math.random() < 0.3) { if (Math.random() < 0.5 && a.length > 4) a.splice(ri(1, a.length - 1), 1); else a.splice(ri(1, a.length - 1), 0, "0"); }
      if (a[0] === "0") continue; var m = parseInt(a.join(""), 10); if (m < 1000 || opts.indexOf(m) >= 0) continue; opts.push(m);
    }
    while (opts.length < 3) opts.push(n + ri(1, 9) * Math.pow(10, ri(0, 2)));
    return { mode: "choose", num: n, opts: opts.map(words), ans: words(n) };
  }

  // ---------- 3. Сравняване ----------
  function sign(a, b) { return a > b ? ">" : a < b ? "<" : "="; }
  function genCompare(lv) {
    var L = lv === 2 ? ri(5, 8) : ri(4, 6), a = ri(Math.pow(10, L - 1), Math.pow(10, L) - 1), b, t = Math.random();
    if (t < 0.12) b = a;
    else if (lv === 2 && t < 0.35) { var L2 = L + pick([-1, 1]); b = ri(Math.pow(10, L2 - 1), Math.pow(10, L2) - 1); }
    else { // същия брой цифри, разлика в един разряд по-надолу
      var s = String(a).split(""), k = ri(lv === 2 ? 1 : 0, s.length - 1), dd; do { dd = ri(0, 9); } while (String(dd) === s[k] || (k === 0 && dd === 0)); s[k] = String(dd);
      b = parseInt(s.join(""), 10);
    }
    var r = sign(a, b), why;
    if (a === b) why = "Числата са равни.";
    else if (String(a).length !== String(b).length) why = "Числото с повече цифри е по-голямо.";
    else { var sa = String(a), sb = String(b), i = 0; while (sa[i] === sb[i]) i++; var rk = R[sa.length - 1 - i];
      why = "Еднакъв брой цифри — сравняваме отляво. Първата разлика е при " + rk + ": " + sa[i] + " " + sign(+sa[i], +sb[i]) + " " + sb[i] + "."; }
    return { a: a, b: b, ans: r, why: why };
  }

  // ---------- 4. Подреждане ----------
  function genOrder(lv) {
    var L = lv === 2 ? ri(5, 7) : ri(4, 5), base = ri(Math.pow(10, L - 1), Math.pow(10, L) - 1), s = String(base), set = [base], tries = 0;
    var n = lv === 2 ? 5 : 4;
    while (set.length < n && tries++ < 500) {
      var a = s.split(""); // близки числа: смяна на 1–2 цифри, понякога с една цифра повече/по-малко
      var k = ri(0, a.length - 1); a[k] = String(ri(k === 0 ? 1 : 0, 9));
      if (Math.random() < 0.4) { var k2 = ri(1, a.length - 1); a[k2] = String(ri(0, 9)); }
      if (lv === 2 && Math.random() < 0.2) a.pop();
      var m = parseInt(a.join(""), 10); if (set.indexOf(m) < 0) set.push(m);
    }
    var asc = Math.random() < 0.5;
    var sorted = set.slice().sort(function (x, y) { return asc ? x - y : y - x; });
    return { nums: shuffle(set), sorted: sorted, asc: asc };
  }

  // ---------- 5. Съседи и цифри ----------
  function genNeighbor(lv) {
    var t = pick(["next", "prev", "max", "min", "max", "min"]);
    if (t === "next" || t === "prev") {
      var L = lv === 2 ? ri(5, 7) : ri(4, 6), n;
      // числа „на границата“: 39 999, 40 000, 100 000…
      var zeros = ri(2, L - 1), head = ri(1, Math.pow(10, L - zeros) - 1);
      n = head * Math.pow(10, zeros); if (t === "next") n -= 1; if (n < 1000) n = 1000 + ri(1, 8998);
      var ans = t === "next" ? n + 1 : n - 1;
      return { kind: t, text: t === "next" ? "Кое е следващото число след " + fmt(n) + "?" : "Кое е предходното число на " + fmt(n) + "?", ans: ans,
        why: (t === "next" ? fmt(n) + " + 1 = " : fmt(n) + " − 1 = ") + fmt(ans) + "." };
    }
    var k = lv === 2 ? ri(5, 6) : ri(4, 5), digs = shuffle([0, 1, 2, 3, 4, 5, 6, 7, 8, 9]).slice(0, k);
    if (digs.indexOf(0) < 0 && Math.random() < 0.6) digs[0] = 0;
    var desc = digs.slice().sort(function (a, b) { return b - a; }), asc = digs.slice().sort(function (a, b) { return a - b; });
    if (asc[0] === 0) { var nz = asc.findIndex(function (d) { return d > 0; }); var first = asc.splice(nz, 1)[0]; asc.unshift(first); }
    var mx = parseInt(desc.join(""), 10), mn = parseInt(asc.join(""), 10);
    return { kind: t, digits: shuffle(digs), text: (t === "max" ? "Най-голямото" : "Най-малкото") + " " + k + "-цифрено число, записано с всички тези цифри (всяка по веднъж):",
      ans: t === "max" ? mx : mn,
      why: t === "max" ? "Подреждаме цифрите от най-голямата към най-малката: " + fmt(mx) + "."
        : "Подреждаме от най-малката към най-голямата, но числото не може да започва с 0: " + fmt(mn) + "." };
  }

  var MG11 = { genExpand: genExpand, genWords: genWords, genCompare: genCompare, genOrder: genOrder, genNeighbor: genNeighbor, words: words, fmt: fmt, parse: parse, shuffle: shuffle };
  if (typeof module !== "undefined" && module.exports) module.exports = MG11; else root.MG11 = MG11;
})(this);
