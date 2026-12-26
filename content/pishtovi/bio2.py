# Биология, част 2: дървета, шишарки, медуза, полип, червеи, паяк, рак
from bio import *
def spruce(cx, x, y, h, col=GR2): area(cx, (x - h * .04, y - h * .16, h * .08, h * .16), BR, None, 0, 1.1); [(cx.new_path(), [cx.line_to(*p) for p in ((x - h * w, y - h * a), (x, y - h * b), (x + h * w, y - h * a))], cx.close_path(), fill(cx, col, 1, INK, 1.2)) for a, b, w in ((.12, .56, .27), (.36, .78, .21), (.60, 1.0, .15))]
def pine(cx, x, y, h, col=GR): S(cx, [(x, y), (x + h * .03, y - h * .35), (x - h * .01, y - h * .7)], None, False, INK, h * .08 + 2); S(cx, [(x, y), (x + h * .03, y - h * .35), (x - h * .01, y - h * .7)], None, False, (.76, .48, .28), h * .08); [E(cx, x + a * h, y - b * h, r * h, r * h * .62, col) for a, b, r in ((-.17, .62, .15), (.18, .66, .15), (0, .82, .19))]
def cone(cx, x, y, w, h, col=BR, down=False):
    s = -1 if down else 1; P = [(x, y - s * h / 2), (x + w * .38, y - s * h * .2), (x + w * .5, y + s * h * .2), (x + w * .25, y + s * h * .48), (x - w * .25, y + s * h * .48), (x - w * .5, y + s * h * .2), (x - w * .38, y - s * h * .2)]; S(cx, P, col, t=.9)
    for i in range(4): q = y + s * h * (-.18 + i * .18); k = w * (.24, .36, .40, .30)[i]; S(cx, [(x - k, q), (x - k / 2, q + s * h * .08), (x, q), (x + k / 2, q + s * h * .08), (x + k, q)], None, False, INK, .9, t=1)
def tree(cx, x, y, h, col=GR): area(cx, (x - h * .05, y - h * .4, h * .1, h * .4), BR, None, 0, 1.1); S(cx, blob((x, y - h * .66), h * .33, 11, .10, 3), col, t=1)
def jelly(cx, x, y, r, col=(.80, .76, .94)):
    for i in range(9): X = x - r * .84 + i * r * .21; S(cx, [(X + 3 * math.sin(k * 1.3 + i), y + r * .15 + k * r * .16) for k in range(7)], None, False, MUTED, 1.2)
    for d in (-.22, .22): S(cx, [(x + d * r + 4 * math.sin(k + d * 9), y + k * r * .16) for k in range(9)], None, False, (.62, .52, .82), 4)
    cx.new_path(); cx.move_to(x - r, y + r * .16); cx.curve_to(x - r, y - r * 1.05, x + r, y - r * 1.05, x + r, y + r * .16); cx.curve_to(x + r * .5, y + r * .02, x - r * .5, y + r * .02, x - r, y + r * .16); fill(cx, col, .92, INK, 1.5)
def polyp(cx, x, y, h, col=(.96, .74, .50), n=6):
    for i in range(n): d = lerp(-1, 1, i / (n - 1)); S(cx, [(x + d * h * .10, y - h * .62), (x + d * h * .32, y - h * (.86 - abs(d) * .14)), (x + d * h * .5, y - h * (.80 - abs(d) * .2) + 3 * math.sin(i * 2))], None, False, INK, 4.4); S(cx, [(x + d * h * .10, y - h * .62), (x + d * h * .32, y - h * (.86 - abs(d) * .14)), (x + d * h * .5, y - h * (.80 - abs(d) * .2) + 3 * math.sin(i * 2))], None, False, col, 2.6)
    S(cx, [(x - h * .16, y), (x - h * .10, y - h * .3), (x - h * .13, y - h * .62), (x, y - h * .70), (x + h * .13, y - h * .62), (x + h * .10, y - h * .3), (x + h * .16, y)], col, t=.8)
def worm(cx, P, w, col, rings=0):
    S(cx, P, None, False, INK, w + 2.6); S(cx, P, None, False, col, w)
    if rings:
        for i in range(1, rings): t = i / rings * (len(P) - 1); k = min(int(t), len(P) - 2); a, b = P[k], P[k + 1]; u = t - k; q = (lerp(a[0], b[0], u), lerp(a[1], b[1], u)); d = math.hypot(b[0] - a[0], b[1] - a[1]); n = (-(b[1] - a[1]) / d * w * .42, (b[0] - a[0]) / d * w * .42); seg(cx, [(q[0] - n[0], q[1] - n[1]), (q[0] + n[0], q[1] + n[1])], mix(col, INK, .45), 1)
def spider(cx, x, y, s=1, col=(.62, .46, .30)):
    for d in (-1, 1): [seg(cx, [(x + d * 8 * s, y + (i - 1.5) * 4 * s), (x + d * 25 * s, y + ((i - 1.5) * 13 - 9) * s), (x + d * 38 * s, y + ((i - 1.5) * 17 + 5) * s)], INK, 1.9 * s) for i in range(4)]
    E(cx, x, y + 21 * s, 14 * s, 17 * s, col); E(cx, x, y, 10 * s, 9 * s, mix(col, INK, .25)); [seg(cx, [(x + a * s, y + b * s), (x + c * s, y + d * s)], WHITE, 2.6 * s) for a, b, c, d in ((0, 9, 0, 31), (-8, 17, 8, 17))]; [dot(cx, x + a * s, y - 5 * s, 1.3 * s, WHITE) for a in (-4, -1.4, 1.4, 4)]
def cray(cx, x, y, s=1, col=(.80, .36, .22)):
    """рак отгоре, главата е вляво"""
    for d in (-1, 1): S(cx, [(x - 34 * s, y + d * 4 * s), (x - 60 * s, y + d * 12 * s), (x - 84 * s, y + d * 34 * s)], None, False, INK, 1.2); S(cx, [(x - 34 * s, y + d * 2 * s), (x - 52 * s, y + d * 4 * s)], None, False, INK, 1.2); [seg(cx, [(x + (-14 + i * 10) * s, y + d * 11 * s), (x + (-20 + i * 11) * s, y + d * 25 * s), (x + (-26 + i * 13) * s, y + d * 31 * s)], INK, 2 * s) for i in range(4)]; seg(cx, [(x - 24 * s, y + d * 11 * s), (x - 42 * s, y + d * 26 * s), (x - 56 * s, y + d * 23 * s)], INK, 6.4 * s); seg(cx, [(x - 24 * s, y + d * 11 * s), (x - 42 * s, y + d * 26 * s), (x - 56 * s, y + d * 23 * s)], col, 4 * s); S(cx, [(x - 54 * s, y + d * 23 * s), (x - 62 * s, y + d * 32 * s), (x - 84 * s, y + d * 28 * s), (x - 68 * s, y + d * 23 * s), (x - 84 * s, y + d * 18 * s), (x - 64 * s, y + d * 14 * s)], col, t=.7)
    for i in range(6): E(cx, x + (26 + i * 9) * s, y, 7 * s, (12 - i * .8) * s, col)
    [E(cx, x + 82 * s, y + d * 6 * s, 9 * s, 4.6 * s, col, -d * 22) for d in (-1, 0, 1)]; S(cx, [(x - 40 * s, y), (x - 26 * s, y - 10 * s), (x, y - 14 * s), (x + 24 * s, y - 12 * s), (x + 26 * s, y), (x + 24 * s, y + 12 * s), (x, y + 14 * s), (x - 26 * s, y + 10 * s)], col, t=.9); S(cx, [(x - 2 * s, y - 13 * s), (x - 7 * s, y), (x - 2 * s, y + 13 * s)], None, False, INK, 1); [dot(cx, x - 31 * s, y + d * 6 * s, 2.4 * s, INK) for d in (-1, 1)]
def beetle(cx, x, y, s=1, col=BAD): [seg(cx, [(x + d * 6 * s, y + a * s), (x + d * 17 * s, y + (a * 1.4 - 2) * s), (x + d * 20 * s, y + (a * 1.6 + 5) * s)], INK, 1.6) for d in (-1, 1) for a in (-6, 2, 10)]; E(cx, x, y + 5 * s, 11 * s, 14 * s, col); E(cx, x, y - 10 * s, 8 * s, 5 * s, INK); seg(cx, [(x, y - 8 * s), (x, y + 19 * s)], INK, 1.2); [S(cx, [(x + d * 3 * s, y - 14 * s), (x + d * 7 * s, y - 20 * s), (x + d * 12 * s, y - 21 * s)], None, False, INK, 1.2) for d in (-1, 1)]
def tick(cx, X, Q, c=OK): dot(cx, X, Q - 4, 6, c); seg(cx, [(X - 3, Q - 4), (X - .5, Q - 1.4), (X + 3.4, Q - 7)], WHITE, 1.5)
def nope(cx, x, y): w = text_w(cx, "НЕ Е ВЯРНО", 9) + 12; rrect(cx, x, y - 11, w, 15, 4); fill(cx, BAD, 1, BAD, .5); T(cx, "НЕ Е ВЯРНО", x + 6, y, 9, WHITE); return w
