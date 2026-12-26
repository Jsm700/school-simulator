# Пищов: Многочлен по едночлен — градина 3x на (2x + 5): лицето на цялото = сбор от двете лехи; дъгите; и обратно
from common import *
same(lambda x: 3*x*(2*x + 5), lambda x: 6*x**2 + 15*x); same(lambda x: -5*(3*x - 4), lambda x: -15*x + 20); same(lambda x, y: x*(x - 5*y), lambda x, y: x*x - 5*x*y, 2); same(lambda x: -2*x*(x**2 - 3*x + 1), lambda x: -2*x**3 + 6*x**2 - 2*x); assert 7*98 + 7*2 == 700
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Умножение на многочлен с едночлен", "Едночленът умножава всеки член в скобата.", 16) + 4; H = 184; box(cx, M, y, CW, H, INK, .02); x0, x1, x2, a, b = M + 58, M + 214, M + 322, y + 42, y + 132
    for p, q, c, s, up in ((x0, x1, OK, "6x²", True), (x1, x2, ACCENT, "15x", False)):
        cx.save(); cx.rectangle(p, a, q - p, b - a); cx.clip_preserve(); cx.set_source_rgb(*mix(c, WHITE, .82)); cx.fill(); hatch(cx, p, a, q - p, b - a, mix(c, WHITE, .55), 9, .8, up); cx.restore(); cx.new_path(); cx.rectangle(p, a, q - p, b - a); cx.set_source_rgb(*INK); cx.set_line_width(1.8); cx.stroke(); tile(cx, s, (p + q) / 2 - 30, (a + b) / 2 - 16, 60, 32, WHITE, 22, .95, c)
    for p, q, s, c in ((x0, x1, "2x", OK), (x1, x2, "5", ACCENT)): seg(cx, [(p + 3, a - 8), (q - 3, a - 8)], c, 1.6); [seg(cx, [(k, a - 12), (k, a - 4)], c, 1.6) for k in (p + 3, q - 3)]; T(cx, s, (p + q) / 2, a - 14, 15, c, "c")
    seg(cx, [(x0 - 9, a + 2), (x0 - 9, b - 2)], VIOLET, 1.6); [seg(cx, [(x0 - 13, k), (x0 - 5, k)], VIOLET, 1.6) for k in (a + 2, b - 2)]; T(cx, "3x", x0 - 18, (a + b) / 2 + 5, 16, VIOLET, "r"); T(cx, "3x · (2x + 5) = 6x² + 15x", M + CW / 2, b + 25, 17, INK, "c"); T(cx, "лицето на цялото = сборът от двете части", M + CW / 2, b + 43, 10, MUTED, "c"); y += H + 10
    H = 132; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача: пази знаците", M + 10, y + 18, 12, VIOLET); z = 20; q = y + 74; x = M + 74; pos = []
    for s, c in (("−2x", BAD), (" · (", INK), ("x²", BLUE), (" ", INK), ("− 3x", BLUE), (" ", INK), ("+ 1", BLUE), (")", INK)): w = T(cx, s, x, q, z, c); pos.append(x + w / 2); x += w
    for i, h in ((2, 16), (4, 25), (6, 34)): hop(cx, pos[0], pos[i], q - 18, h - 4, BAD, 1.4, 5.5)
    T(cx, "= −2x³ + 6x² − 2x", M + CW / 2, y + 102, 18, OK, "c"); T(cx, "минус по минус дава плюс: −2x · (−3x) = +6x²", M + CW / 2, y + 121, 10.2, INK, "c"); y += H + 10
    H = 104; box(cx, M, y, CW, H, BLUE, .04, lw=1.4); T(cx, "И наобратно: извади общото отпред", M + 10, y + 18, 12, BLUE); T(cx, "x² − 5xy = x(x − 5y)", M + CW / 2, y + 44, 17, INK, "c"); seg(cx, [(M + 10, y + 56), (M + CW - 10, y + 56)], LINE, 1); T(cx, "Помага и наум:", M + 12, y + 78, 10.5, MUTED); T(cx, "7 · 98 + 7 · 2 = 7 · (98 + 2) = 700", M + CW - 12, y + 78, 13.5, INK, "r"); T(cx, "едното и същото равенство, четено отдясно наляво", M + CW / 2, y + 96, 9.5, MUTED, "c"); y += H + 10
    return warn(cx, y, "Не спирай след първия член: −5(3x − 4) = −15x + 20, а не −15x − 4.")
run("7-math-klett-19-mnogochlen-po-ednochlen", draw)
