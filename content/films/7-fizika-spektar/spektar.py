# Рисунки за „Спектър на светлината“. Лъчите в призмата и капката се СМЯТАТ (закон на Снелиус), само разликата между цветовете е увеличена, за да се вижда.
# Светлината се смесва с OPERATOR_ADD (червено + зелено = жълто), не като боя.
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__))
for _p in ("7-fizika-prechupvane", "7-fizika-svetlina", "7-fizika-tok", "7-bel-uslovno", "7-istoria-nezavisimost"): sys.path.append(os.path.join(_D, "..", _p))
from water import *
from water import N as _N
ADD, OVER = cairo.OPERATOR_ADD, cairo.OPERATOR_OVER
DARK, DARK2 = (.045, .055, .12), (.10, .12, .22)
NAMES = ("червено", "оранжево", "жълто", "зелено", "синьо", "виолетово")
SPEC = ((1, .13, .10), (1, .50, .05), (1, .92, .12), (.15, .82, .25), (.15, .42, 1), (.60, .22, .95))
LR, LG, LB = (1, 0, 0), (0, 1, 0), (0, 0, 1)
NR, NV = 1.42, 1.66

def spec(u):
    x = max(0, min(5, u * 6 - .5)); i = min(4, int(x)); return mix(SPEC[i], SPEC[i + 1], x - i)
def snell(d, n, q):
    """d = посока, n = нормала срещу лъча, q = n1/n2"""
    c = -(d[0] * n[0] + d[1] * n[1]); s = 1 - q * q * (1 - c * c); m = q * c - math.sqrt(max(0, s)); return q * d[0] + m * n[0], q * d[1] + m * n[1]
def rot(p, a): return p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)
def dark(cx): vgrad(cx, 106, 720, DARK2, DARK)
def glowline(cx, pts, col, k=1, lw=8):
    for a, m in ((.10, 4.2), (.18, 2.4), (1, 1)): line(cx, pts, col, a * k, lw * m)

# ---------- призма ----------
class Prism:
    def __init__(s, x, y, S, turn=0.0, f=.5, inc=50):
        s.x, s.y, s.S, s.a = x, y, S, rad(turn); h = S * math.sqrt(3) / 2; V = [(0, -h * 2 / 3), (-S / 2, h / 3), (S / 2, h / 3)]
        s.V = [(x + p[0], y + p[1]) for p in (rot(v, s.a) for v in V)]; A, B, C = s.V; s.P = (lerp(A[0], B[0], f), lerp(A[1], B[1], f))
        s.d = rot((1, 0), rad(30 - inc) + s.a); s.nl = rot((-math.cos(rad(30)), -.5), s.a); s.nr = rot((-math.cos(rad(30)), .5), s.a)
    def ray(s, u):
        """u: 0 червено … 1 виолетово → (точка на излизане, посока вътре, посока навън)"""
        n = lerp(NR, NV, u); d1 = snell(s.d, s.nl, 1 / n); A, C = s.V[0], s.V[2]; ex, ey = C[0] - A[0], C[1] - A[1]; q = d1[0] * ey - d1[1] * ex
        L = ((A[0] - s.P[0]) * ey - (A[1] - s.P[1]) * ex) / q; return (s.P[0] + d1[0] * L, s.P[1] + d1[1] * L), d1, snell(d1, s.nr, n)
    def back(s, L): return s.P[0] - s.d[0] * L, s.P[1] - s.d[1] * L
    def body(s, cx, k=1, lit=.0):
        if k <= 0: return
        poly(cx, s.V, (.62, .84, 1), (.20 + .1 * lit) * k); cx.new_path(); [cx.line_to(*v) for v in s.V]; cx.close_path(); cx.set_line_join(1); cx.set_source_rgba(.82, .94, 1, k); cx.set_line_width(5); cx.stroke()
        A, B, C = s.V; line(cx, [(lerp(A[0], B[0], .12) + 16, lerp(A[1], B[1], .12) + 14), (lerp(A[0], B[0], .34) + 16, lerp(A[1], B[1], .34) + 14)], WHITE, .55 * k, 5)
    def end(s, u, X): e, _, d = s.ray(u); m = (X - e[0]) / d[0]; return X, e[1] + d[1] * m
    def fan(s, cx, X, fi=1.0, fo=1.0, k=1.0, n=54):
        """ветрилото: вътре до fi, навън до fo (до вертикалата X)"""
        if fi <= 0 or k <= 0: return
        R = [s.ray(i / n) for i in range(n + 1)]; E_ = [s.end(i / n, X) for i in range(n + 1)]; p = s.P
        for i in range(n):
            c = spec((i + .5) / n); j = min(n, i + 2); a, b = R[i][0], R[j][0]
            poly(cx, [p, (lerp(p[0], a[0], fi), lerp(p[1], a[1], fi)), (lerp(p[0], b[0], fi), lerp(p[1], b[1], fi))], c, .95 * k)
            if fo > 0: poly(cx, [a, (lerp(a[0], E_[i][0], fo), lerp(a[1], E_[i][1], fo)), (lerp(b[0], E_[j][0], fo), lerp(b[1], E_[j][1], fo)), b], c, .92 * k)

# ---------- капка ----------
class Drop:
    def __init__(s, x, y, R, b=.86): s.x, s.y, s.R, s.b = x, y, R, b
    def path(s, u):
        """вход, задна стена, изход, посока навън"""
        n = lerp(1.29, 1.42, u); P = (-math.sqrt(1 - s.b ** 2), -s.b); d = snell((1, 0), P, 1 / n); out = [P]
        for i in range(2):
            m = -2 * (d[0] * P[0] + d[1] * P[1]); P = (P[0] + d[0] * m, P[1] + d[1] * m); out.append(P)
            if i == 0: c = d[0] * P[0] + d[1] * P[1]; d = (d[0] - 2 * c * P[0], d[1] - 2 * c * P[1])
        return [(s.x + s.R * p[0], s.y + s.R * p[1]) for p in out], snell(d, (-P[0], -P[1]), n)
    def through(s, u):
        """частта от светлината, която НЕ се отразява: (точка на задната стена, посока навън)"""
        n = lerp(1.29, 1.42, u); P = (-math.sqrt(1 - s.b ** 2), -s.b); d = snell((1, 0), P, 1 / n); m = -2 * (d[0] * P[0] + d[1] * P[1]); P = (P[0] + d[0] * m, P[1] + d[1] * m); return (s.x + s.R * P[0], s.y + s.R * P[1]), snell(d, (-P[0], -P[1]), n)
    def leak(s, cx, f, L=210, k=.34, n=24):
        """бледото лъчче, което излиза отзад"""
        if f <= 0: return
        cx.push_group()
        for i in range(n):
            (A, d), (B, e) = s.through(i / n), s.through(min(1, (i + 2) / n)); poly(cx, [A, (A[0] + d[0] * L * f, A[1] + d[1] * L * f), (B[0] + e[0] * L * f, B[1] + e[1] * L * f), B], spec((i + .5) / n))
        cx.pop_group_to_source(); cx.paint_with_alpha(k)
    def body(s, cx, k=1):
        g = cairo.RadialGradient(s.x - s.R * .3, s.y - s.R * .3, s.R * .1, s.x, s.y, s.R); g.add_color_stop_rgba(0, .60, .84, 1, .30 * k); g.add_color_stop_rgba(1, .25, .55, .90, .42 * k)
        cx.new_path(); cx.arc(s.x, s.y, s.R, 0, TAU); cx.set_source(g); cx.fill_preserve(); cx.set_source_rgba(.75, .92, 1, k); cx.set_line_width(5); cx.stroke()
        cx.new_path(); cx.arc(s.x, s.y, s.R * .86, math.pi * 1.03, math.pi * 1.22); cx.set_source_rgba(1, 1, 1, .6 * k); cx.set_line_width(8); cx.stroke()
    def fan(s, cx, f1, f2, f3, L, n=40):
        R = [s.path(i / n) for i in range(n + 1)]; at_ = lambda a, b, f: (lerp(a[0], b[0], f), lerp(a[1], b[1], f))
        for i in range(n):
            c = spec((i + .5) / n); j = min(n, i + 2); (A, d), (B, e) = R[i], R[j]
            poly(cx, [A[0], at_(A[0], A[1], f1), at_(B[0], B[1], f1)], c, .9 if f1 > 0 else 0)
            if f2 > 0: poly(cx, [A[1], at_(A[1], A[2], f2), at_(B[1], B[2], f2), B[1]], c, .9)
            if f3 > 0: poly(cx, [A[2], (A[2][0] + d[0] * L * f3, A[2][1] + d[1] * L * f3), (B[2][0] + e[0] * L * f3, B[2][1] + e[1] * L * f3), B[2]], c, .95)

# ---------- дъга ----------
def rainbow(cx, x, y, R, w, k=1.0, a0=math.pi, a1=TAU):
    """червеното е отвън; (x, y) = центърът на кръга"""
    if k <= 0: return
    g = cairo.RadialGradient(x, y, R - w, x, y, R); g.add_color_stop_rgba(0, *SPEC[5], 0)
    for i in range(6): g.add_color_stop_rgba((5.5 - i) / 6, *SPEC[i], .88 * k)
    g.add_color_stop_rgba(1, *SPEC[0], 0); cx.new_path(); cx.set_line_cap(0); cx.arc(x, y, R - w / 2, a0, a1); cx.set_source(g); cx.set_line_width(w); cx.stroke()
def cloud(cx, x, y, s, k=1, col=(.62, .68, .78)):
    if k <= 0: return
    cx.push_group(); [circ(cx, x + a * s, y + b * s, r * s, col) for a, b, r in ((-70, 6, 34), (-30, -16, 46), (22, -22, 52), (68, 2, 38), (0, 14, 40))]; cx.pop_group_to_source(); cx.paint_with_alpha(k)
def rain(cx, x0, x1, y0, y1, t, k, n=60, seed=1):
    if k <= 0: return
    r = random.Random(seed)
    for i in range(n): x, h = x0 + (x1 - x0) * r.random(), y1 - y0; y = y0 + (r.random() * h + t * 330) % h; line(cx, [(x, y), (x - 5, min(y1, y + 18))], (.45, .66, .92), .65 * k, 3)
def hills(cx, hy=560, k=1):
    cx.new_path(); cx.move_to(0, hy + 10); cx.curve_to(260, hy - 50, 460, hy + 24, 700, hy - 6); cx.curve_to(900, hy - 34, 1100, hy + 20, 1280, hy - 14); cx.line_to(1280, 720); cx.line_to(0, 720); cx.close_path()
    g = cairo.LinearGradient(0, hy, 0, 720); g.add_color_stop_rgba(0, .52, .76, .38, k); g.add_color_stop_rgba(1, .32, .58, .28, k); cx.set_source(g); cx.fill()
def sunny(cx, x, y, r, k=1): cx.save(); cx.translate(x, y); light.sun(cx, k, r); cx.restore() if k > 0 else cx.restore()

# ---------- прожектори и петна ----------
PAINT = {"R": (.92, .16, .13), "G": (.12, .70, .25), "B": (.16, .36, .92)}; LITE = {"R": LR, "G": LG, "B": LB}
def lampbody(cx, x, y, a, c, on=1.0, s=1.0):
    """сценичен прожектор; (x, y) = стъклото, a = накъде свети"""
    cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(s, s); poly(cx, [(0, -34), (0, 34), (-62, 24), (-84, 14), (-84, -14), (-62, -24)], (.22, .25, .34), 1, (.55, .60, .72), 3); line(cx, [(-40, -40), (-40, 40)], (.55, .60, .72), 1, 6); rect(cx, -4, -34, 12, 68, mix((.25, .27, .34), PAINT[c], .25 + .75 * on), 1, (.8, .85, .95), 2.5, 5); cx.restore()
def cone(cx, x, y, tx, ty, r, c, k):
    """сноп от (x, y) до петно с радиус r в (tx, ty), събира се като светлина"""
    if k <= 0: return
    a = math.atan2(ty - y, tx - x); nx, ny = -math.sin(a), math.cos(a); g = cairo.LinearGradient(x, y, tx, ty); g.add_color_stop_rgba(0, *LITE[c], .42 * k); g.add_color_stop_rgba(1, *LITE[c], .12 * k)
    cx.save(); cx.set_operator(ADD); cx.new_path(); cx.move_to(x + nx * 28, y + ny * 28); cx.line_to(tx + nx * r, ty + ny * r); cx.line_to(tx - nx * r, ty - ny * r); cx.line_to(x - nx * 28, y - ny * 28); cx.close_path(); cx.set_source(g); cx.fill(); cx.restore()
def spots(cx, L):
    """L = [(цвят, x, y, r, k)]: петната се събират отделно от фона и покриват стената, затова жълтото е чисто жълто"""
    L = [q for q in L if q[4] > 0 and q[3] > 1]
    if not L: return
    cx.push_group()
    for c, x, y, r, k in L:
        cx.set_operator(ADD); cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.set_source_rgba(*LITE[c], k); cx.fill()
    cx.set_operator(OVER); p = cx.pop_group(); cx.set_source(p); cx.paint()
def wtext(cx, s, x, y, size, k, col=WHITE, al="c"): text(cx, s, x, y, size, col, k, al)

# ---------- телефон с лимон ----------
SKY_, LEM = (.62, .80, .97), (1, .87, .06)
def lemonpath(cx, x, y, s):
    cx.save(); cx.translate(x, y); cx.rotate(-.35); cx.scale(s, s); cx.new_path(); cx.move_to(-92, 0); cx.curve_to(-80, -10, -74, -22, -64, -34); cx.curve_to(-30, -72, 34, -70, 64, -32); cx.curve_to(72, -20, 78, -10, 92, -4); cx.curve_to(96, 2, 94, 8, 90, 10); cx.curve_to(78, 12, 72, 24, 62, 36); cx.curve_to(30, 70, -34, 70, -66, 34); cx.curve_to(-74, 24, -80, 12, -92, 10); cx.close_path(); cx.restore()
def lemon(cx, x, y, s, k=1, leaf=True):
    if k <= .02: return
    if leaf: cx.save(); cx.translate(x + 84 * s, y - 40 * s); cx.rotate(-.7); cx.new_path(); cx.move_to(0, 0); cx.curve_to(20 * s, -30 * s, 60 * s, -26 * s, 76 * s, 0); cx.curve_to(56 * s, 20 * s, 20 * s, 20 * s, 0, 0); cx.set_source_rgba(.25, .66, .28, k); cx.fill(); cx.restore()
    lemonpath(cx, x, y, s); cx.set_source_rgba(*LEM, k); cx.fill()
def phone_(cx, x, y, s=1.0, lem=1.0):
    """екранът е 250×440 около (x, y)"""
    cx.save(); cx.translate(x, y); cx.scale(s, s); rect(cx, -143, -248, 286, 496, (.12, .13, .18), 1, (.45, .50, .60), 4, 36); cx.new_path(); rrect(cx, -125, -220, 250, 440, 16); cx.save(); cx.clip(); rect(cx, -125, -220, 250, 440, SKY_); lemon(cx, -6, 14, 1.0, lem); cx.restore(); rect(cx, -30, -238, 60, 8, (.35, .38, .46), 1, r=4); cx.restore()
def lens(cx, x, y, r, k=1.0, a=.8):
    if k <= 0: return
    c, s = math.cos(a), math.sin(a); line(cx, [(x + r * c, y + r * s), (x + (r + 74) * c, y + (r + 74) * s)], INK, k, 26); line(cx, [(x + (r + 8) * c, y + (r + 8) * s), (x + (r + 72) * c, y + (r + 72) * s)], (.72, .48, .28), k, 18)
    cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.set_source_rgba(*INK, k); cx.set_line_width(15); cx.stroke_preserve(); cx.set_source_rgba(.80, .84, .90, k); cx.set_line_width(8); cx.stroke()
def dots(cx, x, y, R, cell, edge, hi=None, k=1.0):
    """екранът под лупа: тройки червена/зелена/синя точица; вдясно от линията edge е лимонът, вляво фонът. hi = {"R": 0..1, …} колко светят"""
    cx.save(); cx.new_path(); cx.arc(x, y, R, 0, TAU); cx.clip(); rect(cx, x - R, y - R, 2 * R, 2 * R, (.03, .03, .05), k); w = cell / 3; n = int(R / cell) + 2; m = int(R / cell) + 2
    for j in range(-m, m + 1):
        for i in range(-n, n + 1):
            px, py = x + i * cell, y + j * cell; col = LEM if px + .28 * (py - y) > x + edge else SKY_
            if math.hypot(px - x, py - y) > R + cell: continue
            for q, c in enumerate("RGB"):
                v = (1, .92, 0)[q] if col is LEM else col[q]; h = 1 if hi is None else hi[c]; vis = mix((.10, .10, .13), PAINT[c] if v > .02 else (.10, .10, .13), v * h); rr = w * .42
                cx.new_path(); cx.arc(px + (q - 1) * w, py - cell * .22 , rr, math.pi, 0); cx.arc(px + (q - 1) * w, py + cell * .22, rr, 0, math.pi); cx.close_path(); cx.set_source_rgba(*vis, k); cx.fill()
    cx.restore()
def disc(cx, x, y, R, a, fill, blur):
    """картонен диск с три сектора; fill = {цвят: 0..1}, blur 0..1 → почти бял"""
    circ(cx, x, y, R, (.90, .84, .72), 1, INK, 5)
    for i, c in enumerate("RGB"):
        a0 = a - math.pi / 2 + i * TAU / 3; cx.new_path(); cx.move_to(x, y); cx.arc(x, y, (R - 3) * fill[c], a0, a0 + TAU / 3); cx.close_path(); cx.set_source_rgb(*PAINT[c]); cx.fill()
def newton(cx, x, y, s, k):
    """Нютон: дълга къдрава коса и тъмно палто"""
    if k <= 0: return
    st = dict(hair=(.62, .56, .50), shirt=(.40, .16, .18), pants=(.22, .18, .22), kind="boy"); H = (.70, .66, .62); cx.push_group(); cx.save(); cx.translate(x, y); cx.scale(s, s)
    for sx in (-1, 1): [circ(cx, sx * (40 + 7 * math.sin(i * 1.9)), -196 + 17 * i, 17, H, 1, (.45, .40, .38), 2) for i in range(6)]
    cx.restore(); art.person(cx, x, y, s, 1, st, "smile", arms={"r": dict(hand=(76, -120))}, look=(6, 0)); cx.save(); cx.translate(x, y); cx.scale(s, s)
    for i in range(7): b = math.pi * (1.08 + .84 * i / 6); circ(cx, 40 * math.cos(b), -170 + 40 * math.sin(b), 14, H, 1, (.45, .40, .38), 2)
    for sx in (-1, 1): [circ(cx, sx * (45 + 5 * math.sin(i * 1.9)), -178 + 17 * i, 14, H, 1, (.45, .40, .38), 2) for i in range(4)]
    poly(cx, [(-12, -126), (12, -126), (9, -92), (0, -84), (-9, -92)], WHITE, 1, INK, 2); cx.restore(); cx.pop_group_to_source(); cx.paint_with_alpha(k)
def booknote(cx, k, rows, y=636):
    """📌 бележка за неточност в учебника: спокойна лента най-долу, отделно от рисунката"""
    if k <= 0: return
    cx.push_group(); rect(cx, 70, y, 1140, 78, (1, .98, .90), 1, (.80, .66, .30), 3, 14); cx.save(); cx.translate(108, y + 34); cx.rotate(.5); line(cx, [(0, 6), (0, 30)], (.45, .48, .55), 1, 4); rect(cx, -13, 0, 26, 8, BAD, 1, INK, 2, 3); rect(cx, -8, -18, 16, 18, BAD, 1, INK, 2, 2); rect(cx, -12, -24, 24, 7, BAD, 1, INK, 2, 3); cx.restore()
    for i, s in enumerate(rows): text(cx, s, 146, y + 32 + 32 * i, 25, INK)
    cx.pop_group_to_source(); cx.paint_with_alpha(k)
