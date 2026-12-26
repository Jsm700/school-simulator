# Пищов: (ax + b)(cx + d) = 0 — двете врати към нулата; капанът „деля на x“; разлагане
from common import *
for x in (3, -4): assert (2 * x - 6) * (x + 4) == 0
for x in (0, 5): assert x * (x - 5) == 0
for x in (0, 4): assert 3 * x * x - 12 * x == 0
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Уравнението (ax + b)(cx + d) = 0") + 3; h = 50; box(cx, M, y, CW, h, OK, .09, lw=1.6); T(cx, "A · B = 0", M + 16, y + 33, 24); arrow(cx, M + 136, y + 25, M + 160, y + 25, INK, 2); T(cx, "A = 0", M + 172, y + 33, 20, BLUE); T(cx, "или", M + 238, y + 32, 14); T(cx, "B = 0", M + 270, y + 33, 20, VIOLET); y += h + 8
    H = 232; box(cx, M, y, CW, H, INK, .02); X = M + CW / 2; w1 = T(cx, "", 0, 0); a, b, c = "(2x − 6)", "(x + 4)", " = 0"; s = 24; W = sum(text_w(cx, q, s) for q in (a, b, c)); x = X - W / 2; xa = x + text_w(cx, a, s) / 2; x += T(cx, a, x, y + 36, s, BLUE); xb = x + text_w(cx, b, s) / 2; x += T(cx, b, x, y + 36, s, VIOLET); T(cx, c, x, y + 36, s)
    for q, px, col, l in ((xa, M + 96, BLUE, ("2x − 6 = 0", "2x = 6", "x = 3")), (xb, M + CW - 96, VIOLET, ("x + 4 = 0", "x = −4"))):
        arrow(cx, q, y + 46, px, y + 74, col, 2.4, None if col == BLUE else [5, 3], 9); cx.new_path(); cx.move_to(px - 70, y + 184); cx.line_to(px - 70, y + 112); cx.curve_to(px - 70, y + 66, px + 70, y + 66, px + 70, y + 112); cx.line_to(px + 70, y + 184); cx.close_path(); fill(cx, mix(col, WHITE, .88), 1, col, 2); [T(cx, t, px, y + 112 + i * 27 + (13 if len(l) == 2 else 0), 21 if i == len(l) - 1 else 16, col if i == len(l) - 1 else INK, "c") for i, t in enumerate(l)]
    T(cx, "или", X, y + 134, 17, INK, "c"); AX = axis(cx, M + 40, M + CW - 40, y + 206, -6, 6, [(-4, "−4", VIOLET), (3, "3", BLUE)]); y += H + 8
    h = 84; box(cx, M, y, CW, h, BAD, .06, lw=1.4); T(cx, "Внимавай!", M + 10, y + 17, 11.5, BAD); T(cx, "Не дели на x, губиш корен.", M + 78, y + 17, 11); T(cx, "x(x − 5) = 0", M + 14, y + 53, 16)
    arrow(cx, M + 116, y + 48, M + 142, y + 36, BAD, 1.8); T(cx, "делим на x:  x = 5", M + 150, y + 41, 12, BAD); T(cx, "а x = 0 изчезна", M + 262, y + 41, 9.8, MUTED); arrow(cx, M + 116, y + 53, M + 142, y + 66, OK, 1.8); T(cx, "x = 0  или  x = 5", M + 150, y + 72, 14, OK); y += h + 8
    h = 112; box(cx, M, y, CW, h, VIOLET, .05, lw=1.4); T(cx, "Не е произведение? Първо разложи:", M + 10, y + 17, 11.5, VIOLET)
    for i, (p, q, r, n) in enumerate((("3x² − 12x = 0", "3x(x − 4) = 0", "x = 0 или x = 4", "общ множител"), ("4x² − 9 = 0", "(2x − 3)(2x + 3) = 0", "x = ±{3|2}", "формула"), ("(x − 3)² = 0", "(x − 3)(x − 3) = 0", "x = 3", "двоен корен"))): yy = y + 42 + i * 25; T(cx, p, M + 12, yy, 11.5); arrow(cx, M + 98, yy - 4, M + 112, yy - 4, INK, 1.3, None, 5); T(cx, q, M + 118, yy, 11.5); arrow(cx, M + 240, yy - 4, M + 254, yy - 4, INK, 1.3, None, 5); ml(cx, r, M + 260, yy, 11.5, OK); T(cx, n, M + CW - 10, yy + (0 if i else 11), 8.6, MUTED, "r")
    return y + h
run("7-math-klett-44-proizvedenie", draw)
