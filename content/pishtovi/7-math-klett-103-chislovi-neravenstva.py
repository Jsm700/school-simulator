# Пищов: Числови неравенства — по-голямото е по-надясно; три дървета за a > b > c; речник на думите
from geo import *
import fractions; assert fractions.Fraction(5, 7) - fractions.Fraction(2, 3) == fractions.Fraction(1, 21); same(lambda a: a*a + 1 - 2*a, lambda a: (a-1)**2)
def tree(cx, x, y, h, c): area(cx, (x - 4, y - h * .3, 8, h * .3), ACCENT, None, .3, 1.1); [area(cx, [(x - h * (.27 - k * .045), y - h * (.25 + k * .22)), (x + h * (.27 - k * .045), y - h * (.25 + k * .22)), (x, y - h * (.62 + k * .19))], c, None, .3, 1.1) for k in range(3)]
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Числови неравенства", "Кое е по-голямо, казва разликата.") + 4; H = 141; box(cx, M, y, CW, H, INK, .02); g = y + 116; seg(cx, [(M + 12, g), (M + 210, g)], INK, 2)
    for x, h, s, c in ((M + 44, 92, "a", OK), (M + 110, 66, "b", BLUE), (M + 172, 42, "c", ACCENT)): tree(cx, x, g, h, c); T(cx, s, x, g + 17, 15, c, "c")
    T(cx, "a > b  и  b > c", M + 224, y + 44, 15); T(cx, "значи", M + 224, y + 64, 11, MUTED); T(cx, "a > c", M + 224, y + 90, 22, OK); T(cx, "сравняваш през средния", M + 224, y + 110, 10.2, MUTED); T(cx, "острото на знака сочи по-малкото", M + CW - 12, y + H - 6, 9.6, MUTED, "r"); y += H + 9
    H = 104; box(cx, M, y, CW, H, BLUE, .04, lw=1.4); T(cx, "Извади ги и виж знака", M + 10, y + 19, 12, BLUE); X = axis(cx, M + 14, M + CW - 14, y + 60, -5, 5, [(-3, "b = −3", BLUE), (2, "a = 2", OK)]); hop(cx, X(-3), X(2), y + 55, 20, VIOLET, 2); T(cx, "+5", X(-.5), y + 32, 11.5, VIOLET, "c"); T(cx, "a − b = 2 − (−3) = 5 > 0,  значи  a > b", M + CW / 2, y + 95, 12.5, INK, "c"); y += H + 9
    H = 122; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Как се превеждат думите", M + 10, y + 19, 12, VIOLET)
    for i, (w1, w2, s, c, e) in enumerate((("по-голямо от", "повече от", ">", OK, 0), ("не по-малко от", "поне", "≥", OK, 1), ("по-малко от", "под", "<", ACCENT, 0), ("не по-голямо от", "най-много", "≤", ACCENT, 1))):
        x = M + 12 + (i // 2) * 180; yy = y + 32 + (i % 2) * 39; box(cx, x, yy, 171, 35, c, .06, 6, 1); T(cx, w1, x + 8, yy + 15, 11); T(cx, w2, x + 8, yy + 29, 9.6, MUTED); T(cx, s, x + 124, yy + 26, 21, c, "c"); dot(cx, x + 153, yy + 18, 6, INK); not e and dot(cx, x + 153, yy + 18, 4.4, WHITE)
    T(cx, "плътно кръгче: равното влиза (нестрого);  празно: не влиза (строго)", M + CW / 2, y + H - 5, 8.7, MUTED, "c"); y += H + 9
    H = 97; head_box(cx, y, H, "Решени задачи", OK); ml(cx, "{5|7} или {2|3}?   {15|21} − {14|21} = {1|21} > 0,  значи {5|7} > {2|3}", M + 12, y + 43, 13); T(cx, "a² + 1 или 2a?   a² + 1 − 2a = (a − 1)² ≥ 0", M + 12, y + 71, 12.4); T(cx, "значи  a² + 1 ≥ 2a  за всяко a", M + 12, y + 89, 12.4, OK); y += H; return y
run("7-math-klett-103-chislovi-neravenstva", draw)
