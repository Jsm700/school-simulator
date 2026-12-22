// Общи помощници за уроците по математика (браузър: window.ML; node: require)
(function (root) {
  "use strict";
  var M = "−";
  function ri(a, b) { return a + Math.floor(Math.random() * (b - a + 1)); }
  function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }
  function nz(a, b) { var v; do { v = ri(a, b); } while (v === 0); return v; }
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { var t = b; b = a % b; a = t; } return a || 1; }
  function shuffle(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function num(n) { if (!Number.isInteger(n)) n = Math.round(n * 1e6) / 1e6; return n < 0 ? M + String(Math.abs(n)).replace(".", ",") : String(n).replace(".", ","); }
  function pn(n) { return n < 0 ? "(" + num(n) + ")" : num(n); }
  function frac(p, q) { if (q < 0) { p = -p; q = -q; } var g = gcd(p, q); p /= g; q /= g; return q === 1 ? num(p) : num(p) + "/" + q; }
  // число → дроб като текст (за рационални с малък знаменател)
  function rtext(v) { for (var q = 1; q <= 60; q++) { var p = Math.round(v * q); if (Math.abs(p / q - v) < 1e-9) return frac(p, q); } return num(v); }
  function cx(k, v) { v = v || "x"; return k === 1 ? v : k === -1 ? M + v : num(k) + v; }
  function plus(n) { return n === 0 ? "" : (n < 0 ? " " + M + " " : " + ") + num(Math.abs(n)); }
  function lin(a, b, v) { return cx(a, v) + plus(b); }
  function parse(s) {
    s = String(s || "").trim().replace(/−/g, "-").replace(/,/g, ".").replace(/\s+/g, "");
    s = s.replace(/^[a-zA-Z]\d?=/, "").replace(/(km\/h|km|cm²|cm|°|′|h|min|лв\.?|години|г\.|мм|см|м|m)$/i, "");
    var m = s.match(/^(-?\d+(?:\.\d+)?)\/(-?\d+(?:\.\d+)?)$/);
    if (m) { var d = parseFloat(m[2]); return d === 0 ? NaN : parseFloat(m[1]) / d; }
    if (/^-?\d+(\.\d+)?$/.test(s)) return parseFloat(s);
    return NaN;
  }
  function same(s, v) { var x = parse(s); return !isNaN(x) && Math.abs(x - v) < 1e-9; }
  var ML = { M: M, ri: ri, pick: pick, nz: nz, gcd: gcd, shuffle: shuffle, num: num, pn: pn, frac: frac, rtext: rtext, cx: cx, plus: plus, lin: lin, parse: parse, same: same };
  if (typeof module !== "undefined" && module.exports) module.exports = ML; else root.ML = ML;
})(this);
