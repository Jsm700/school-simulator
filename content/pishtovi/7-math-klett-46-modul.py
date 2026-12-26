# Пищов: |ax + b| = c — модулът е разстояние до нулата: скачащата ос, трите случая, задачата |2x − 5| = 9
from common import *
for x in (7, -2): assert abs(2 * x - 5) == 9
for x in (3, -1): assert 3 * abs(x - 1) + 2 == 8
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Уравнението |ax + b| = c", "Модулът е разстоянието до 0. Никога не е отрицателен.") + 2; H = 116; box(cx, M, y, CW, H, INK, .02); y0 = y + 78; X = axis(cx, M + 16, M + CW - 16, y0, -5, 5, [(-3, "−3", VIOLET), (3, "3", BLUE), (0, "0", INK)], 1, 11)
    for v, c, d in ((3, BLUE, None), (-3, VIOLET, [5, 3])): cx.new_path(); cx.save(); cx.translate(X(v / 2), y0 - 5); cx.scale(abs(X(v) - X(0)) / 2, 34); cx.arc(0, 0, 1, math.pi, TAU); cx.restore(); cx.set_source_rgb(*c); cx.set_line_width(2.4); cx.set_dash(d or []); cx.stroke(); cx.set_dash([]); T(cx, "3 стъпки", X(v / 2), y0 - 18, 10.5, c, "c")
    T(cx, "|−3| = 3", M + 14, y + 24, 14, VIOLET); T(cx, "|3| = 3", M + CW - 14, y + 24, 14, BLUE, "r"); y += H + 8
    h = 118; w = (CW - 16) / 3
    for i, (t, c, a, b, r) in enumerate((("c > 0", OK, "ax + b = c", "или ax + b = −c", "обикновено 2 корена"), ("c = 0", BLUE, "ax + b = 0", "", "1 корен"), ("c < 0", BAD, "", "", "няма решение"))):
        x = M + i * (w + 8); box(cx, x, y, w, h, c, .07, lw=1.5); T(cx, t, x + w / 2, y + 23, 18, c, "c"); T(cx, a, x + w / 2, y + 45, 11.5, INK, "c"); T(cx, b, x + w / 2, y + 60, 11.5, INK, "c"); ay = y + 84; arrow(cx, x + 10, ay, x + w - 10, ay, INK, 1.3, None, 6); q = x + w / 2 - 3; seg(cx, [(q, ay - 4), (q, ay + 4)], INK, 1.2)
        if i == 0: [dot(cx, q + d, ay, 4.6, INK) or dot(cx, q + d, ay, 3.6, c) for d in (-28, 28)]
        if i == 1: dot(cx, q, ay, 5, INK); dot(cx, q, ay, 4, c)
        if i == 2: T(cx, "разстояние", x + w / 2, y + 46, 10.5, INK, "c"); T(cx, "под 0 няма", x + w / 2, y + 60, 10.5, INK, "c"); seg(cx, [(q - 9, ay - 9), (q + 9, ay + 9)], BAD, 2.2); seg(cx, [(q + 9, ay - 9), (q - 9, ay + 9)], BAD, 2.2)
        T(cx, r, x + w / 2, y + h - 9, 10.2, c, "c")
    y += h + 8; H = 146; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача", M + 10, y + 17, 12, VIOLET); T(cx, "|2x − 5| = 9", M + CW / 2, y + 36, 19, INK, "c")
    for i, (px, c, l) in enumerate(((M + 96, BLUE, ("2x − 5 = 9", "2x = 14", "x = 7")), (M + CW - 96, (.75, .20, .55), ("2x − 5 = −9", "2x = −4", "x = −2")))): arrow(cx, M + CW / 2 + (-34 if i == 0 else 34), y + 43, px + (34 if i == 0 else -34), y + 60, c, 2, None if i == 0 else [5, 3]); [T(cx, t, px, y + 74 + k * 19, 17 if k == 2 else 13, c if k == 2 else INK, "c") for k, t in enumerate(l)]
    T(cx, "Проверка: |14 − 5| = |9| = 9     |−4 − 5| = |−9| = 9", M + CW / 2, y + H - 9, 10.4, OK, "c"); y += H + 8
    h = 58; box(cx, M, y, CW, h, BAD, .06, lw=1.4); T(cx, "Внимавай!", M + 10, y + 16, 11, BAD); T(cx, "Не махай модула само с плюс.", M + 78, y + 16, 10.6); T(cx, "|x + 2| = 6:", M + 12, y + 42, 13); T(cx, "x = 4", M + 98, y + 42, 13); T(cx, "и  x = −8", M + 136, y + 42, 15, BAD); T(cx, "вторият случай се забравя", M + 218, y + 42, 9.6, MUTED); assert abs(4 + 2) == 6 == abs(-8 + 2); y += h + 14
    T(cx, "Модулът не е сам?  3|x − 1| + 2 = 8, първо |x − 1| = 2, после x = 3 или x = −1.", M, y, 9.2); return y + 3
run("7-math-klett-46-modul", draw)
