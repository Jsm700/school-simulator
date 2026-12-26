# Пищов: Цял израз — „машина“, в която влиза x и излиза число; сито цял / не е цял
from common import *
assert (-2)**2 - 3*(-2) + 1 == 11; same(lambda a: __import__("fractions").Fraction(3, 5) * (a - __import__("fractions").Fraction(5, 3)), lambda a: __import__("fractions").Fraction(3, 5) * a - 1)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Цял израз. Числена стойност", "Заместваш буквата с число и смяташ.") + 4
    H = 138; box(cx, M, y, CW, H, INK, .02); my = y + 72; x0, x1 = M + 92, M + CW - 92
    cx.new_path(); cx.move_to(x0 - 22, my - 34); cx.line_to(x0, my - 20); cx.line_to(x0, my + 20); cx.line_to(x0 - 22, my + 34); cx.close_path(); fill(cx, mix(BLUE, WHITE, .75), 1, INK, 1.2)
    cx.new_path(); cx.rectangle(x1, my - 13, 20, 26); fill(cx, mix(OK, WHITE, .75), 1, INK, 1.2); box(cx, x0, my - 42, x1 - x0, 84, VIOLET, .12, 10, 1.8); T(cx, "x² − 3x + 1", (x0 + x1) / 2, my - 14, 19, VIOLET, "c"); T(cx, "(−2)² − 3 · (−2) + 1", (x0 + x1) / 2, my + 10, 13.5, INK, "c"); T(cx, "4 + 6 + 1", (x0 + x1) / 2, my + 30, 13.5, INK, "c")
    for k in range(9): a = k * TAU / 9; seg(cx, [(x1 - 16 + 7 * math.cos(a), my - 42 + 7 * math.sin(a) - 0), (x1 - 16 + 10.5 * math.cos(a), my - 42 + 10.5 * math.sin(a))], INK, 2.6)
    dot(cx, x1 - 16, my - 42, 8, INK); dot(cx, x1 - 16, my - 42, 6.6, ENERGY); dot(cx, x1 - 16, my - 42, 2.2, INK)
    T(cx, "x = −2", M + 34, my - 10, 16, BLUE, "c"); arrow(cx, M + 14, my + 4, M + 62, my + 4, BLUE, 2.4, None, 9); arrow(cx, x1 + 24, my, x1 + 40, my, OK, 2.4, None, 9); T(cx, "11", x1 + 60, my + 9, 24, OK, "c"); T(cx, "числена стойност", M + CW - 8, my + 34, 9, OK, "r"); T(cx, "отрицателно число: винаги в скоби", M + CW / 2, y + H - 9, 10.5, BAD, "c"); y += H + 10
    h = 118; w = (CW - 10) / 2
    for i, (t, c, its, why) in enumerate((("Цял израз", OK, ("{x|2} + 5", "3a²b", "7"), "под чертата има само число"), ("Не е цял израз", BAD, ("{2|x}", "{a|b} + 1", "{5|x − 1}"), "има буква под чертата"))):
        x = M + i * (w + 10); box(cx, x, y, w, h, c, .05, lw=1.5, dash=None if i == 0 else [5, 3]); T(cx, t, x + w / 2, y + 19, 13, c, "c"); [ml(cx, s, x + w * (k + .5) / 3 + (4 if k == 0 else 0), y + 62, 17, INK, "c") for k, s in enumerate(its)]; T(cx, why, x + w / 2, y + h - 11, 10, INK, "c")
    y += h + 10; H = 100; box(cx, M, y, CW, H, BLUE, .04, lw=1.4); T(cx, "Първо опрости, после замествай", M + 10, y + 18, 12, BLUE); ml(cx, "{3|5} · (a − {5|3}) = {3|5} · a − {3|5} · {5|3} = {3|5}a − 1", M + CW / 2, y + 48, 15, INK, "c"); ml(cx, "при a = 10:   {3|5} · 10 − 1 = 6 − 1 = 5", M + CW / 2, y + 82, 13, OK, "c"); y += H + 10
    h = 66; box(cx, M, y, CW, h, BAD, .07, lw=1.4); T(cx, "Внимавай!", M + 10, y + 16, 11, BAD); T(cx, "(−2)² = 4", M + CW * .27, y + 42, 17, OK, "c"); T(cx, "−2² = −4", M + CW * .73, y + 42, 17, BAD, "c"); T(cx, "минусът е в скобите", M + CW * .27, y + 57, 9.5, INK, "c"); T(cx, "степенува се само двойката", M + CW * .73, y + 57, 9.5, INK, "c"); return y + h
run("7-math-klett-10-tsial-izraz", draw)
