# Пищов: Многочлен по многочлен — правоъгълник (x + 5) на (x + 2) от четири части; таблица за знаците
from common import *
same(lambda x: (x + 5)*(x + 2), lambda x: x*x + 7*x + 10); same(lambda x: (2*x - 3)*(x**2 - 4*x + 5), lambda x: 2*x**3 - 11*x**2 + 22*x - 15)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Умножение на многочлен с многочлен", "Всеки с всеки, после събери подобните.", 16) + 4; H = 222; box(cx, M, y, CW, H, INK, .02); X = (M + 46, M + 142, M + 212); Y = (y + 34, y + 122, y + 160)
    for i, (c, s, z) in enumerate(((BLUE, "x²", 24), (ACCENT, "5x", 18), (ACCENT, "2x", 16), (OK, "10", 16))):
        a, b, p, q = X[i % 2], X[i % 2 + 1], Y[i // 2], Y[i // 2 + 1]; cx.save(); cx.rectangle(a, p, b - a, q - p); cx.clip_preserve(); cx.set_source_rgb(*mix(c, WHITE, .78)); cx.fill(); c is ACCENT and hatch(cx, a, p, b - a, q - p, mix(c, WHITE, .5), 8); cx.restore(); cx.new_path(); cx.rectangle(a, p, b - a, q - p); cx.set_source_rgb(*INK); cx.set_line_width(1.6); cx.stroke()
        if c is ACCENT: tile(cx, "", (a + b) / 2 - 17, (p + q) / 2 - 12, 34, 24, WHITE, 10, .95)
        T(cx, s, (a + b) / 2, (p + q) / 2 + z * .36, z, INK, "c")
    T(cx, "x", (X[0] + X[1]) / 2, Y[0] - 8, 15, BLUE, "c"); T(cx, "5", (X[1] + X[2]) / 2, Y[0] - 8, 15, BLUE, "c"); T(cx, "x", X[0] - 12, (Y[0] + Y[1]) / 2 + 5, 15, VIOLET, "r"); T(cx, "2", X[0] - 12, (Y[1] + Y[2]) / 2 + 5, 15, VIOLET, "r")
    r = M + 232; T(cx, "4 части", r, y + 52, 12, INK); T(cx, "x² + 2x + 5x + 10", r, y + 74, 13.5); T(cx, "щрихованите", r, y + 102, 10.5, ACCENT); T(cx, "са подобни:", r, y + 115, 10.5, ACCENT); T(cx, "2x + 5x = 7x", r, y + 135, 13.5, ACCENT); T(cx, "(x + 5)(x + 2) = x² + 7x + 10", M + CW / 2, y + 190, 18, INK, "c"); T(cx, "2 члена по 2 члена: 4 произведения", M + CW / 2, y + 210, 10, MUTED, "c"); y += H + 10
    H = 212; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача: с таблица няма изпуснат член", M + 10, y + 18, 11.5, VIOLET); T(cx, "(2x − 3)(x² − 4x + 5)", M + CW / 2, y + 40, 16, INK, "c"); C = (M + 34, M + 104, M + 184, M + 264); w = (70, 80, 80, 76); R = (y + 52, y + 78, y + 108); hh = (26, 30, 30)
    for j in range(3):
        for i in range(4):
            s = (("·", "x²", "−4x", "+5"), ("2x", "2x³", "−8x²", "+10x"), ("−3", "−3x²", "+12x", "−15"))[j][i]; g = i + j if i and j else 0; c = {0: MUTED, 2: WHITE, 3: ACCENT, 4: BLUE, 5: WHITE}[g]; cx.new_path(); cx.rectangle(C[i], R[j], w[i], hh[j]); fill(cx, mix(c, WHITE, .82), 1, INK, 1)
            if g == 3: cx.save(); cx.rectangle(C[i], R[j], w[i], hh[j]); cx.clip(); hatch(cx, C[i], R[j], w[i], hh[j], mix(ACCENT, WHITE, .65), 7); cx.restore()
            T(cx, s, C[i] + w[i] / 2, R[j] + hh[j] / 2 + 6, 15, VIOLET if g == 0 else INK, "c")
    T(cx, "−8x² − 3x² = −11x²", M + CW * .27, y + 160, 12.5, ACCENT, "c"); T(cx, "10x + 12x = 22x", M + CW * .75, y + 160, 12.5, BLUE, "c"); T(cx, "= 2x³ − 11x² + 22x − 15", M + CW / 2, y + 184, 17.5, OK, "c"); T(cx, "подобните стоят по диагонал", M + CW / 2, y + 202, 10, MUTED, "c"); y += H + 10
    return warn(cx, y, "Всеки член се умножава заедно със знака си: −3 · (−4x) = +12x.")
run("7-math-klett-21-mnogochlen-po-mnogochlen", draw)
