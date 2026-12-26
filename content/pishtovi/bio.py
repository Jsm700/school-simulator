# Биология: гладки фигури и готови рисунки (клетки, едноклетъчни, растения)
from common import *
import random
GR, GR2, BR, SKY = (.36, .64, .30), (.20, .46, .22), (.56, .38, .22), (.80, .91, .98)
NUC, CYT = (.52, .36, .70), (.90, .94, .84)
def pol(o, a, r): return (o[0] + r * math.cos(math.radians(a)), o[1] - r * math.sin(math.radians(a)))
def E(cx, x, y, rx, ry, col, rot=0, out=INK, lw=1.3, a=1): cx.save(); cx.translate(x, y); cx.rotate(math.radians(-rot)); cx.scale(rx, ry); cx.new_path(); cx.arc(0, 0, 1, 0, TAU); cx.restore(); fill(cx, col, a, out, lw)
def S(cx, P, col=None, closed=True, out=INK, lw=1.4, a=1, t=.5):
    """гладка крива през точките (Catmull–Rom)"""
    n = len(P); g = (lambda i: P[i % n]) if closed else (lambda i: P[max(0, min(n - 1, i))]); cx.new_path(); cx.move_to(*P[0])
    for i in range(n if closed else n - 1): p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2); k = t / 3 * 1.0; cx.curve_to(p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k, p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k, *p2)
    if closed: cx.close_path()
    if col: fill(cx, col, a, out, lw)
    elif out: cx.set_source_rgb(*out); cx.set_line_width(lw); cx.set_line_cap(1); cx.stroke()
def L_(cx, L, x, y, st=15, z=10.6, c=INK, al="l"):
    for i, s in enumerate(L): T(cx, s[0] if isinstance(s, tuple) else s, x, y + i * st, z, s[1] if isinstance(s, tuple) else c, al)
def bx(cx, x, y, w, h, t, c, L=(), st=15, z=10.6, bg=.05): box(cx, x, y, w, h, c, bg, lw=1.6); T(cx, t, x + 10, y + 19, 12.2, c); L_(cx, L, x + 10, y + 37, st, z)
def pt(cx, s, x, y, tx, ty, c=INK, al="l", z=10): w = text_w(cx, s, z); sx = {"l": x - 3 if tx < x else x + w + 3, "r": x + 3 if tx > x else x - w - 3, "c": x}[al]; sy = y - 3.4 if al != "c" else (y + 3 if ty > y else y - 10); seg(cx, [(sx, sy), (tx, ty)], c, 1); dot(cx, tx, ty, 1.8, c); T(cx, s, x, y, z, c, al)
def blob(o, r, n, amp, seed=1, sx=1, sy=1): q = random.Random(seed); return [(o[0] + sx * (R := r * (1 + q.uniform(-amp, amp))) * math.cos(TAU * i / n), o[1] + sy * R * math.sin(TAU * i / n)) for i in range(n)]
def bact(cx, x, y, w, h, col, rot=0, fl=0):
    cx.save(); cx.translate(x, y); cx.rotate(math.radians(-rot))
    for i in range(fl): S(cx, [(-w / 2 - k * 4, (i - (fl - 1) / 2) * 4 + 2.4 * math.sin(k * 1.4 + i)) for k in range(7)], None, False, INK, 1)
    rrect(cx, -w / 2, -h / 2, w, h, h / 2); fill(cx, col, 1, INK, 1.4); cx.restore()
def leaf(cx, x, y, L, a, col=GR, w=.30, v=True): p = pol((x, y), a, L); q = pol((x, y), a + 90, L * w); r = pol((x, y), a - 90, L * w); m = ((x + p[0]) / 2, (y + p[1]) / 2); d1 = (q[0] - x, q[1] - y); cx.new_path(); cx.move_to(x, y); cx.curve_to(x + d1[0] * 1.2 + (p[0] - x) * .25, y + d1[1] * 1.2 + (p[1] - y) * .25, x + d1[0] * .9 + (p[0] - x) * .75, y + d1[1] * .9 + (p[1] - y) * .75, *p); cx.curve_to(x - d1[0] * .9 + (p[0] - x) * .75, y - d1[1] * .9 + (p[1] - y) * .75, x - d1[0] * 1.2 + (p[0] - x) * .25, y - d1[1] * 1.2 + (p[1] - y) * .25, x, y); fill(cx, col, 1, INK, 1.1); v and seg(cx, [(x, y), (lerp(x, p[0], .9), lerp(y, p[1], .9))], mix(col, WHITE, .55), 1)
def amoeba(cx, x, y, s=1, col=(.80, .86, .92)):
    P = [(x + a * s, y + b * s) for a, b in ((-52, -6), (-34, -18), (-22, -42), (-10, -22), (12, -26), (34, -46), (40, -20), (60, -8), (44, 8), (52, 32), (26, 22), (6, 40), (-6, 22), (-32, 34), (-32, 12))]; S(cx, P, col, t=.95); r = random.Random(1); [dot(cx, x + r.uniform(-30, 34) * s, y + r.uniform(-14, 16) * s, .9 * s, MUTED) for _ in range(26)]
def euglena(cx, x, y, s=1): P = [(x + a * s, y + b * s) for a, b in ((-58, 6), (-36, -10), (0, -17), (34, -13), (50, -4), (48, 6), (24, 15), (-14, 14), (-38, 9))]; S(cx, P, (.72, .86, .56), t=.95); [E(cx, x + a * s, y + b * s, 7 * s, 3.4 * s, GR, q) for a, b, q in ((-24, -3, 20), (-12, 7, -10), (2, -8, 10), (22, 7, 30), (-30, 5, 0))]; E(cx, x + 8 * s, y + 3 * s, 7 * s, 6 * s, NUC); dot(cx, x + 38 * s, y - 6 * s, 3 * s, BAD); S(cx, [(x + (48 + k * 5) * s, y + (-2 + 6 * math.sin(k * 1.2)) * s) for k in range(9)], None, False, INK, 1.4)
def slipper(cx, x, y, s=1):
    P = [(x + a * s, y + b * s) for a, b in ((-62, 0), (-46, -18), (-10, -25), (30, -22), (56, -10), (60, 4), (40, 18), (4, 20), (-30, 18), (-54, 12))]
    for i in range(46): a = TAU * i / 46; k = (x + 61 * s * math.cos(a), y + 23 * s * math.sin(a) - 2 * s); seg(cx, [(x + (k[0] - x) * .93, y + (k[1] - y) * .9), (x + (k[0] - x) * 1.09, y + (k[1] - y) * 1.22)], INK, .9)
    S(cx, P, (.86, .90, .96), t=.95); S(cx, [(x + a * s, y + b * s) for a, b in ((-16, 20), (-6, 8), (8, 4), (10, 8), (2, 14), (-2, 20))], (.70, .60, .74), True, INK, 1); E(cx, x - 14 * s, y - 6 * s, 12 * s, 7 * s, NUC, 10); dot(cx, x + 2 * s, y - 8 * s, 3.4 * s, (.34, .20, .50))
    for a in (-42, 40): dot(cx, x + a * s, y - 1 * s, 5 * s, WHITE); [seg(cx, [pol((x + a * s, y - s), k * 60, 6 * s), pol((x + a * s, y - s), k * 60, 10 * s)], BLUE, 1.1) for k in range(6)]; cx.new_path(); cx.arc(x + a * s, y - s, 4.6 * s, 0, TAU); cx.set_source_rgb(*BLUE); cx.set_line_width(1.2); cx.stroke()
def mush(cx, x, y, h, col=BAD): r = h * .5; S(cx, [(x - h * .12, y), (x - h * .09, y - h * .6), (x + h * .09, y - h * .6), (x + h * .12, y)], (.96, .93, .86), t=.6); cx.new_path(); cx.move_to(x - r, y - h * .5); cx.curve_to(x - r * .9, y - h * 1.15, x + r * .9, y - h * 1.15, x + r, y - h * .5); cx.close_path(); fill(cx, col, 1, INK, 1.3)
def fish(cx, x, y, L, col=BLUE, d=1): S(cx, [(x + a * L * d, y + b * L) for a, b in ((.5, 0), (.25, -.17), (-.1, -.16), (-.34, -.03), (-.5, -.15), (-.45, 0), (-.5, .15), (-.34, .03), (-.1, .16), (.25, .15))], col, t=.8); dot(cx, x + .34 * L * d, y - .04 * L, .03 * L + 1, WHITE); dot(cx, x + .34 * L * d, y - .04 * L, .018 * L + .6, INK)
