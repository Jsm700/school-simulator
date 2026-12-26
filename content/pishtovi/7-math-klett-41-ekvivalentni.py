# Пищов: Еквивалентни уравнения — везни: три позволени хода; два комплекта корени на оста: еднакви / различни
from common import *
same(lambda x: (3*x+1)**2 - 9*x*(2+x), lambda x: -12*x + 1); assert -12 * -2 + 1 == 25
def scale(cx, x, y, L, R, c, w=78):
    seg(cx, [(x, y), (x, y + 12)], INK, 2.4); seg(cx, [(x - 11, y + 12), (x + 11, y + 12)], INK, 3); seg(cx, [(x - w * .62, y), (x + w * .62, y)], INK, 2.4); dot(cx, x, y, 3.6, ENERGY)
    for s, k in ((L, -1), (R, 1)): p = x + k * w * .62; seg(cx, [(p, y), (p - 15, y + 13), (p + 15, y + 13), (p, y)], INK, .8); seg(cx, [(p - 21, y + 13), (p + 21, y + 13)], INK, 2.6); T(cx, s, p, y - 7, 13, c, "c")
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Еквивалентни уравнения", "Различен запис, същите корени.") + 4; w = (CW - 10) / 2; H = 112
    for i, (t, c, a, b, ra, rb, n) in enumerate((("Еквивалентни", OK, "2x + 4 = 0", "2x = −4", (-2,), (-2,), "корените съвпадат: ⇔"), ("Не са еквивалентни", BAD, "|x| = 2", "2x = −4", (-2, 2), (-2,), "първото има и корен 2"))):
        x = M + i * (w + 10); box(cx, x, y, w, H, c, .04, lw=1.6); T(cx, t, x + w / 2, y + 18, 12, c, "c")
        for j, (s, r) in enumerate(((a, ra), (b, rb))): yy = y + 46 + j * 30; T(cx, s, x + 8, yy + 3, 12.5); X = axis(cx, x + 86, x + w - 6, yy, -3, 3, [(k, "", (BLUE, ACCENT)[j]) for k in r]); [T(cx, str(k).replace("-", "−"), X(k), yy - 8, 9.5, INK, "c") for k in r]
        T(cx, n, x + w / 2, y + H - 9, 10.3, c, "c")
    y += H + 10; H = 198; box(cx, M, y, CW, H, INK, .02); T(cx, "Три хода, при които корените не се менят", M + 10, y + 19, 12.5, INK)
    R = (("Опрости едната страна", "3x − x", "10", "2x", "10", BLUE), ("Прехвърли със сменен знак", "x + 7", "12", "x", "12 − 7", VIOLET), ("Умножи двете страни с число ≠ 0", "x : 4", "3", "x", "12", OK))
    for i, (t, a, b, d, e, c) in enumerate(R): q = y + 57 + i * 54; dot(cx, M + 17, q - 19, 8, c); T(cx, str(i + 1), M + 17, q - 15, 11, WHITE, "c"); T(cx, t, M + 30, q - 15, 9.8, c); scale(cx, M + 98, q + 11, a, b, INK); arrow(cx, M + 172, q + 14, M + 204, q + 14, c, 2.2, None, 8); scale(cx, M + 278, q + 11, d, e, INK)
    y += H + 10; H = 116; head_box(cx, y, H, "Решена задача", VIOLET); L = ("(3x + 1)² − 9x(2 + x) = 25", "9x² + 6x + 1 − 18x − 9x² = 25", "−12x + 1 = 25", "−12x = 24, значи x = −2")
    for i, s in enumerate(L): i and T(cx, "⇔", M + 24, y + 37 + i * 23, 14, VIOLET, "c"); T(cx, s, M + 42, y + 37 + i * 23, 15, OK if i == 3 else INK)
    [T(cx, s, M + CW - 12, y + 60 + i * 23, 9.5, MUTED, "r") for i, s in enumerate(("разкривам", "опростявам: ход 1", "ход 2 и ход 3"))]; y += H + 10
    return warn(cx, y, "Умножиш ли с 0, става 0 = 0: вярно за всяко x, а това са други корени.")
run("7-math-klett-41-ekvivalentni", draw)
