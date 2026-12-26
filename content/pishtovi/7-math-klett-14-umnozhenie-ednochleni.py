# Пищов: Умножение, степенуване, деление на едночлени — ленти от еднакви плочки, които се броят
from common import *
from fractions import Fraction as F
same(lambda x, y: 3*x**2*y * 2*x*y**3, lambda x, y: 6*x**3*y**4, 2); same(lambda x, y: (2*x**2*y)**3, lambda x, y: 8*x**6*y**3, 2); same(lambda x, y: F(12)*x**5*y**2/(-4*x**2*y), lambda x, y: -3*x**3*y, 2); same(lambda x, y, z: 2*x**3*y**4*z/(3*x**2*y**4*z**2), lambda x, y, z: 2*x/(3*z), 3)
def strip(cx, x, y, n, c, s=20, out=None):
    for i in range(n): tile(cx, "x", x + i * (s + 1), y, s, s, c, 12.5, .18); out and i < out and seg(cx, [(x + i * (s + 1) + 2, y + s - 2), (x + i * (s + 1) + s - 2, y + 2)], BAD, 2)
    return x + n * (s + 1)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Умножение и степенуване на едночлени", "Брой колко пъти е взета буквата.", 16) + 4
    R = (("Умножаваш", BLUE, "x³ · x² = x⁵", "3 + 2", "събери показателите"), ("Степенуваш", VIOLET, "(x²)³ = x⁶", "2 · 3", "умножи показателите"), ("Делиш", ACCENT, "x⁵ : x² = x³", "5 − 2", "извади показателите"))
    for i, (n, c, f, k, r) in enumerate(R):
        h = 84 if i < 2 else 96; box(cx, M, y, CW, h, c, .04, lw=1.4); T(cx, n, M + 10, y + 18, 12.5, c); T(cx, f, M + 10, y + 46, 19); T(cx, r, M + 10, y + 66, 10, c); x = M + 172
        if i == 0: e = strip(cx, x, y + 14, 3, BLUE); T(cx, "·", e + 7, y + 29, 16, INK, "c"); strip(cx, e + 15, y + 14, 2, ACCENT); strip(cx, x, y + 48, 3, BLUE); strip(cx, x + 63, y + 48, 2, ACCENT); T(cx, k + " = 5", M + CW - 12, y + 63, 13, c, "r")
        if i == 1:
            for j in range(3): box(cx, x + j * 58 - 4, y + 11, 50, 28, VIOLET, 0, 6, 1.2, [3, 2]); strip(cx, x + j * 58, y + 15, 2, BLUE)
            T(cx, "3 групи по 2", x, y + 63, 11); T(cx, k + " = 6", M + CW - 12, y + 63, 13, c, "r")
        if i == 2: strip(cx, x, y + 14, 5, BLUE, out=2); seg(cx, [(x - 4, y + 41), (x + 108, y + 41)], INK, 2); strip(cx, x, y + 47, 2, BLUE, out=2); T(cx, "съкращаваме", x, y + 84, 10, BAD); T(cx, k + " = 3", M + CW - 12, y + 63, 13, c, "r")
        y += h + 8
    H = 128; box(cx, M, y, CW, H, OK, .04, lw=1.4); T(cx, "Числата си имат своя сметка, всяка буква своя", M + 10, y + 18, 11.5, OK)
    for i, s in enumerate(("(3x²y) · (2xy³) = (3 · 2) · x²⁺¹ · y¹⁺³ = 6x³y⁴", "(2x²y)³ = 2³ · x⁶ · y³ = 8x⁶y³", "12x⁵y² : (−4x²y) = −3x³y")): T(cx, s, M + 14, y + 42 + i * 24, 14)
    ml(cx, "2x³y⁴z : 3x²y⁴z² = {2x|3z}", M + 14, y + 114, 13); T(cx, "вече не е едночлен", M + CW - 12, y + 113, 10, BAD, "r"); y += H + 8
    h = 62; box(cx, M, y, CW, h, BAD, .07, lw=1.4); T(cx, "Внимавай!", M + 10, y + 16, 11, BAD); T(cx, "(2x)³ = 8x³", M + CW * .27, y + 40, 16, OK, "c"); T(cx, "(2x)³ = 2x³", M + CW * .73, y + 40, 16, INK, "c"); seg(cx, [(M + CW * .73 - 48, y + 44), (M + CW * .73 + 48, y + 26)], BAD, 2.4); T(cx, "и числото се степенува", M + CW / 2, y + 55, 9.5, INK, "c"); return y + h
run("7-math-klett-14-umnozhenie-ednochleni", draw)
