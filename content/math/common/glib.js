// Геометрични рисунки за уроците 60+ (SVG). window.GL / require("../common/glib.js")
(function (root) {
  "use strict";
  var C = { ink: "#17233B", mut: "#6B7385", a: "#E8743B", b: "#2F6FDB", c: "#1E9E6A", d: "#8A4FD8", r: "#D0461F" };
  function svg(w, h, s) { return { html: '<svg viewBox="0 0 ' + w + " " + h + '" width="100%" style="max-width:' + w + 'px;display:block;margin:0 auto" font-family="Nunito,Arial" font-weight="800">' + s + "</svg>" }; }
  function ln(x1, y1, x2, y2, c, w, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke="' + (c || C.ink) + '" stroke-width="' + (w || 3) + '" stroke-linecap="round"' + (dash ? ' stroke-dasharray="6 6"' : "") + "/>"; }
  function tx(x, y, s, c, sz, anc) { return '<text x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" font-size="' + (sz || 20) + '" fill="' + (c || C.ink) + '" text-anchor="' + (anc || "middle") + '">' + s + "</text>"; }
  function dot(x, y, c) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="5" fill="' + (c || C.ink) + '"/>'; }
  function rad(d) { return d * Math.PI / 180; }
  // точки на права: pts = [[име, x]], segs = [[x1, x2, надпис]]
  function lineFig(pts, segs) {
    var s = ln(20, 60, 500, 60, C.mut, 2);
    (segs || []).forEach(function (g, i) { var y = 60 + (i % 2 ? 34 : -22); s += ln(g[0], y, g[1], y, C.b, 2) + tx((g[0] + g[1]) / 2, y + (i % 2 ? 20 : -6), g[2], C.b, 17); });
    pts.forEach(function (p) { s += dot(p[1], 60) + tx(p[1], 112, p[0], C.ink, 20); });
    return svg(520, 125, s);
  }
  // лъчи от O: rays = [[ъгъл°, име]], arcs = [[от°, до°, надпис, цвят]]
  function angFig(rays, arcs, opt) {
    opt = opt || {}; var ox = opt.ox || 160, oy = opt.oy || 170, R = opt.R || 140, s = "";
    (arcs || []).forEach(function (a, i) {
      var r = a[4] || (34 + i * 16), a1 = rad(a[0]), a2 = rad(a[1]), big = Math.abs(a[1] - a[0]) > 180 ? 1 : 0;
      s += '<path d="M' + (ox + r * Math.cos(a1)).toFixed(1) + " " + (oy - r * Math.sin(a1)).toFixed(1) + " A" + r + " " + r + " 0 " + big + " 0 " + (ox + r * Math.cos(a2)).toFixed(1) + " " + (oy - r * Math.sin(a2)).toFixed(1) + '" fill="none" stroke="' + (a[3] || C.a) + '" stroke-width="3"/>';
      if (a[2]) { var m = rad((a[0] + a[1]) / 2), rr = r + 18; s += tx(ox + rr * Math.cos(m), oy - rr * Math.sin(m) + 6, a[2], a[3] || C.a, 18); }
    });
    rays.forEach(function (q) { var a = rad(q[0]); s += ln(ox, oy, ox + R * Math.cos(a), oy - R * Math.sin(a), q[2]) + tx(ox + (R + 16) * Math.cos(a), oy - (R + 16) * Math.sin(a) + 7, q[1], C.ink, 20); });
    s += dot(ox, oy) + tx(ox - 14, oy + 22, opt.o || "O", C.ink, 20);
    return svg(opt.w || 340, opt.h || 220, s);
  }
  // две прави a, b, пресечени с c; номерира ъглите 1–8 (1–4 при a, 5–8 при b) по часовата стрелка от горе-дясно
  function transFig(tilt, marks, para) {
    var s = "", ya = 70, yb = 170, k = Math.tan(rad(90 - tilt)), xa = 260 + (120 - ya) / k * 0, cx1 = 230 + 50 / Math.tan(rad(tilt)), cx2 = 230 - 50 / Math.tan(rad(tilt));
    var dyb = para ? 0 : 18;
    s += ln(30, ya, 470, ya - (para ? 0 : 14)) + tx(480, ya - (para ? 0 : 14) + 6, "a", C.ink, 20) + ln(30, yb, 470, yb + dyb) + tx(480, yb + dyb + 6, "b", C.ink, 20);
    var dx = 120 / Math.tan(rad(tilt)); s += ln(230 + dx * 0.9, 20, 230 - dx * 0.9, 225, C.r) + tx(230 + dx * 0.9 + 12, 26, "c", C.r, 20);
    var P = [[cx1, ya], [cx2, yb]], md = [tilt / 2, (tilt + 180) / 2, 180 + tilt / 2, (540 + tilt) / 2], off = md.map(function (d) { return [28 * Math.cos(rad(d)), -28 * Math.sin(rad(d)) + 7]; });
    (marks || []).forEach(function (m) { var p = P[m[0] > 4 ? 1 : 0], o = off[(m[0] - 1) % 4]; s += tx(p[0] + o[0], p[1] + o[1], m[1], m[2] || C.a, 18); });
    return svg(500, 235, s);
  }
  var GL = { C: C, svg: svg, ln: ln, tx: tx, dot: dot, lineFig: lineFig, angFig: angFig, transFig: transFig };
  if (typeof module !== "undefined" && module.exports) module.exports = GL; else root.GL = GL;
})(this);
