# Пищов: Събиране и изваждане на многочлени — минусът пред скобата „минава“ през всеки член и му обръща знака
from common import *
same(lambda x: (5*x**2 - 3*x + 1) - (x**2 - 2*x + 3), lambda x: 4*x**2 - x - 2); same(lambda x: (2*x**2 + 3*x - 4) + (x**2 - 5*x + 1), lambda x: 3*x**2 - 2*x - 3)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Събиране и изваждане на многочлени", "Махни скобите, после събери подобните.", 16) + 4; H = 170; box(cx, M, y, CW, H, BAD, .035, lw=1.6); T(cx, "Минус пред скоба: всеки знак се обръща", M + 10, y + 19, 12.5, BAD)
    X = (M + 104, M + 190, M + 276); a, b = y + 70, y + 132; dot(cx, M + 36, a - 6, 17, INK); dot(cx, M + 36, a - 6, 15.4, BAD); seg(cx, [(M + 28, a - 6), (M + 44, a - 6)], WHITE, 4); T(cx, "(", M + 64, a + 4, 32, INK, "c"); T(cx, ")", M + 322, a + 4, 32, INK, "c")
    for x, u, v, c, i in zip(X, ("+x²", "−2x", "+3"), ("−x²", "+2x", "−3"), (VIOLET, BLUE, OK), range(3)):
        tile(cx, u, x - 32, a - 24, 64, 36, c, 19, .15); arrow(cx, x, a + 15, x, b - 28, BAD, 2.2, None, 8); tile(cx, v, x - 32, b - 24, 64, 36, c, 19, .3)
    T(cx, "=", M + 36, b + 2, 22, INK, "c"); T(cx, "−(x² − 2x + 3) = −x² + 2x − 3", M + CW / 2, y + H - 9, 12.5, INK, "c"); y += H + 10
    H = 58; box(cx, M, y, CW, H, OK, .05, lw=1.4); T(cx, "Плюс пред скоба: нищо не се сменя", M + 10, y + 18, 12, OK); T(cx, "+(x² − 5x + 1) = x² − 5x + 1", M + CW / 2, y + 43, 15, INK, "c"); y += H + 10
    H = 166; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача", M + 10, y + 18, 12, VIOLET); T(cx, "(5x² − 3x + 1) − (x² − 2x + 3)", M + CW / 2, y + 40, 15.5, INK, "c"); C = (M + 144, M + 210, M + 274)
    for j, c in enumerate((VIOLET, BLUE, OK)): cx.new_path(); rrect(cx, C[j] - 30, y + 50, 60, 104, 6); cx.set_source_rgba(*c, .12); cx.fill()
    for r, (n, row) in enumerate((("първият", ("5x²", "−3x", "+1")), ("вторият, обърнат", ("−x²", "+2x", "−3")), ("сборът", ("4x²", "−x", "−2")))): yy = y + 73 + r * 28 + (8 if r == 2 else 0); T(cx, n, M + 12, yy, 10.5, BAD if r == 1 else MUTED); [T(cx, s, C[j] + 22, yy, 18 if r == 2 else 16, OK if r == 2 else INK, "r") for j, s in enumerate(row)]
    seg(cx, [(M + 114, y + 110), (M + 304, y + 110)], INK, 1.6); T(cx, "подобните", M + CW - 10, y + 70, 9, MUTED, "r"); T(cx, "в колона", M + CW - 10, y + 81, 9, MUTED, "r"); y += H + 10
    h = 62; box(cx, M, y, CW, h, BAD, .07, lw=1.4); T(cx, "Внимавай!", M + 10, y + 16, 11, BAD); T(cx, "8 − (x − 3) = 8 − x − 3", M + 12, y + 41, 13.5); seg(cx, [(M + 10, y + 45), (M + 172, y + 28)], BAD, 2.2); T(cx, "8 − (x − 3) = 8 − x + 3", M + CW - 12, y + 41, 13.5, OK, "r"); same(lambda x: 8 - (x - 3), lambda x: 8 - x + 3); T(cx, "минусът стига до последния член в скобата", M + CW / 2, y + 56, 9.8, INK, "c"); return y + h
run("7-math-klett-17-sabirane-mnogochleni", draw)
