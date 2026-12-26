# Пищов: ax + b = 0 — разклонението „гледай a, после b“ с числови оси + една решена задача с дроби
from common import *
from fractions import Fraction as Fr
x_ = Fr(4); assert (x_ + 2) / 3 - (x_ - 2) / 2 == 1
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Уравнението ax + b = 0") + 3; h = 46; box(cx, M, y, CW, h, OK, .09, lw=1.6); T(cx, "ax + b = 0", M + 14, y + 31, 22); arrow(cx, M + 140, y + 23, M + 168, y + 23, INK, 2); T(cx, "ax = −b", M + 178, y + 31, 22); T(cx, "a, b са числа,", M + CW - 12, y + 20, 9.6, MUTED, "r"); T(cx, "x се търси", M + CW - 12, y + 33, 9.6, MUTED, "r"); y += h + 8
    H = 262; box(cx, M, y, CW, H, INK, .02); X = M + CW / 2
    def q(x, yy, s, c): cx.new_path(); [cx.line_to(x + a, yy + b) for a, b in ((0, -21), (54, 0), (0, 21), (-54, 0))]; cx.close_path(); cx.set_line_join(1); fill(cx, mix(c, WHITE, .82), 1, INK, 1.4); T(cx, s, x, yy + 5, 14, c, "c")
    q(M + 122, y + 34, "a = 0 ?", VIOLET); seg(cx, [(M + 68, y + 34), (M + 62, y + 34), (M + 62, y + 82)], INK, 1.6); arrow(cx, M + 62, y + 62, M + 62, y + 90, INK, 1.6); T(cx, "не", M + 56, y + 58, 10.5, OK, "r"); seg(cx, [(M + 176, y + 34), (M + 254, y + 34)], INK, 1.6); arrow(cx, M + 254, y + 34, M + 254, y + 52, INK, 1.6); T(cx, "да", M + 206, y + 28, 10.5, BAD, "c"); q(M + 254, y + 74, "b = 0 ?", VIOLET)
    arrow(cx, M + 218, y + 88, M + 186, y + 124, INK, 1.6); T(cx, "не", M + 188, y + 104, 10.5, BAD, "r"); arrow(cx, M + 290, y + 88, M + 318, y + 124, INK, 1.6); T(cx, "да", M + 312, y + 104, 10.5, OK)
    for x, c, t, e, a in ((M + 62, OK, "един корен", "x = {−b|a}", 0), (M + 187, BAD, "няма решение", "0 · x = 5", 1), (M + 312, BLUE, "всяко число", "0 · x = 0", 2)):
        w = 116; yy = y + (92 if a == 0 else 126); hh = H - (yy - y) - 8; cx.new_path(); rrect(cx, x - w / 2, yy, w, hh, 8); fill(cx, mix(c, WHITE, .90), 1, c, 1.6); T(cx, t, x, yy + 19, 12.5, c, "c"); ml(cx, e, x, yy + (56 if a == 0 else 42), 17 if a == 0 else 14, INK, "c"); ay = y + H - 48; arrow(cx, x - 48, ay, x + 48, ay, INK, 1.3, None, 6); [seg(cx, [(x + k * 11, ay - 3), (x + k * 11, ay + 3)], INK, .9) for k in range(-3, 4)]
        if a == 0: dot(cx, x + 11, ay, 5, INK); dot(cx, x + 11, ay, 4, OK); T(cx, "1 точка", x, ay + 20, 9.4, MUTED, "c")
        if a == 1: seg(cx, [(x - 9, ay - 9), (x + 9, ay + 9)], BAD, 2.4); seg(cx, [(x + 9, ay - 9), (x - 9, ay + 9)], BAD, 2.4); T(cx, "x ∈ ∅", x, ay + 23, 11.5, BAD, "c")
        if a == 2: seg(cx, [(x - 46, ay), (x + 40, ay)], BLUE, 5); T(cx, "x ∈ ℚ", x, ay + 23, 11.5, BLUE, "c")
    y += H + 8; H = 160; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача", M + 10, y + 17, 12, VIOLET)
    for i, (e, t) in enumerate((("{x + 2|3} − {x − 2|2} = 1", "умножаваме по 6 (НОК на 3 и 2)"), ("2(x + 2) − 3(x − 2) = 6", "разкриваме скобите"), ("2x + 4 − 3x + 6 = 6", "минусът сменя и двата знака"), ("−x + 10 = 6", "събираме подобните"), ("−x = −4", "10 минава вдясно с минус"), ("x = 4", ""))): yy = y + (42 if i == 0 else 48 + i * 20); ml(cx, e, M + 14, yy, 13, OK if i == 5 else INK); arrow(cx, M + 178, yy - 4, M + 166, yy - 4, (.7, .7, .75), 1, None, 4) if t else None; T(cx, t, M + 186, yy, 9.6, MUTED)
    ml(cx, "Проверка: {6|3} − {2|2} = 2 − 1 = 1", M + 74, y + 149, 11, OK) ; y += H + 13; T(cx, "Ред: знаменатели, скоби, подобни, накрая проверка.", M, y, 10.4); return y + 4
run("7-math-klett-43-ax-b", draw)
