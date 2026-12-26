# Пищов: Уравнения, свеждащи се до линейни — модул в модул като лук (бели се отвън навътре) и дървото на x⁴
from common import *
for x in (4.5, -3.5, 1.5, -.5): assert abs(abs(2 * x - 1) - 5) == 3
for x in (2, -2): assert x ** 4 == 16
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Уравнения, свеждащи се до линейни") + 3; H = 218; box(cx, M, y, CW, H, INK, .02); T(cx, "1. По-висока степен: разложи", M + 12, y + 19, 12.5, BLUE); X = M + CW / 2
    T(cx, "16 = x⁴", X, y + 46, 20, INK, "c"); arrow(cx, X, y + 53, X, y + 68, INK, 1.8); T(cx, "всичко вляво, разлика от квадрати", X + 12, y + 65, 9.4, MUTED); ty = y + 87; a, b, c, s = "(2 − x)", "(2 + x)", "(4 + x²)", 18; W = sum(text_w(cx, q, s) for q in (a, b, c, " = 0")); x = X - W / 2; xs = []
    for q, col in ((a, OK), (b, OK), (c, BAD), (" = 0", INK)): w = T(cx, q, x, ty, s, col); xs.append(x + w / 2); x += w
    for i, (q, px, col, l) in enumerate(((xs[0], M + 66, OK, "x = 2"), (xs[1], X - 4, OK, "x = −2"), (xs[2], M + CW - 72, BAD, "никога 0"))): arrow(cx, q, ty + 7, px, ty + 34, col, 2, None if i < 2 else [5, 3]); cx.new_path(); rrect(cx, px - 46, ty + 38, 92, 31, 8); fill(cx, mix(col, WHITE, .88), 1, col, 1.6); T(cx, l, px, ty + 59, 16 if i < 2 else 13, col, "c")
    T(cx, "4 + x² е поне 4", M + CW - 72, ty + 84, 9.6, BAD, "c"); T(cx, "Точен квадрат + положително число също никога не е 0:", M + 12, y + 185, 10); T(cx, "x² − 4x + 8 = (x − 2)² + 4 > 0", M + 12, y + 206, 14.5, VIOLET); y += H + 8
    H = 204; box(cx, M, y, CW, H, INK, .02); T(cx, "2. Модул в модул: бели отвън навътре", M + 12, y + 19, 12.5, VIOLET); cy = y + 116; O = M + 86
    for r, c in ((68, (.78, .66, .92)), (47, (.90, .82, .97)), (27, WHITE)): dot(cx, O, cy, r, INK); dot(cx, O, cy, r - 1.4, c)
    T(cx, "2x − 1", O, cy + 4, 11.5, INK, "c"); T(cx, "|2x − 1|", O, cy - 32, 10, INK, "c"); T(cx, "||2x − 1| − 5|", O, cy - 53, 9, INK, "c"); T(cx, "||2x − 1| − 5| = 3", M + 262, y + 46, 16, INK, "c")
    for i, (q, l, r) in enumerate(((M + 212, "|2x − 1| = 8", ((M + 184, "9", "4,5"), (M + 238, "−7", "−3,5"))), (M + 320, "|2x − 1| = 2", ((M + 292, "3", "1,5"), (M + 346, "−1", "−0,5"))))):
        c = (BLUE, OK)[i]; arrow(cx, M + 262 + (-18 if i == 0 else 18), y + 53, q, y + 74, c, 1.8, None if i == 0 else [5, 3], 6); T(cx, l, q, y + 90, 12.5, c, "c"); [(arrow(cx, q + (px - q) * .4, y + 97, px, y + 118, c, 1.5, None, 6), T(cx, "2x = " + e, px, y + 133, 10.6, INK, "c"), T(cx, "x = " + v, px, y + 156, 12.5, c, "c")) for px, e, v in r]
    T(cx, "четири корена", M + 266, y + 182, 11.5, OK, "c"); T(cx, "5 + 3 = 8   и   5 − 3 = 2", M + 266, y + 199, 9.6, MUTED, "c"); y += H + 8
    h = 66; box(cx, M, y, CW, h, BAD, .06, lw=1.4); T(cx, "Внимавай!", M + 10, y + 17, 11, BAD); T(cx, "Не дели на израз с x. Изнеси го пред скоби:", M + 78, y + 17, 10.4); T(cx, "x³ − 1 = (x − 1)(5x − 7)", M + 12, y + 45, 13); arrow(cx, M + 176, y + 41, M + 194, y + 41, INK, 1.6, None, 6); T(cx, "(x − 1)(x² − 4x + 8) = 0", M + 202, y + 45, 12.2); T(cx, "корен е само x = 1", M + 202, y + 60, 10.6, OK); assert all(abs((v ** 3 - 1) - (v - 1) * (5 * v - 7) - (v - 1) * (v * v - 4 * v + 8)) < 1e-9 for v in (-3, 0, 2, 7)); return y + h
run("7-math-klett-47-svezhdashti", draw)
