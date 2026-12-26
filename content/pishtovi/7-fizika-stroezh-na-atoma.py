# Пищов: Строеж на атома — опитът на Ръдърфорд, сметките Z, N, A и трите водорода
from phy2 import *
assert 238 - 92 == 146 and 235 - 92 == 143 and 23 - 11 == 12
def nuc(cx, x, y, p, n, r=6.5):
    k = p + n; pts = [(0, 0)] if k == 1 else [pol((0, 0), 90 + 360 * i / k, r * (1.02 if k == 2 else 1.18)) for i in range(k)]
    for i, (a, b) in enumerate(pts): ball(cx, x + a, y + b, r, P_ if i < p else (.66, .68, .74)); i < p and T(cx, "+", x + a, y + b + r * .5, r * 1.6, WHITE, "c")
def draw(cx):
    y = title(cx, "ФИЗИКА", "Строеж на атома и ядрото", "Почти празно пространство с нещо мъничко и тежко в средата.") + 4; H = 150; box(cx, M, y, CW, H, INK, .02); T(cx, "Опитът на Ръдърфорд, 1911 г.", M + 10, y + 19, 12); area(cx, (M + 12, y + 72, 44, 32), MUTED, None, .3, 1.5); T(cx, "α", M + 34, y + 94, 17, INK, "c"); fx = M + 166; area(cx, (fx, y + 30, 20, 112), ENERGY, None, .45, 1.4)
    [ball(cx, fx + 10, y + 41 + i * 23, 3.2, P_) for i in range(5)]
    for i in range(5): q = y + 54 + i * 17 - (0 if i < 2 else 0); arrow(cx, M + 60, lerp(y + 88, q, .3), fx + 122, q, BLUE, 1.6, None, 7) if i != 1 else (arrow(cx, M + 60, y + 86, fx + 6, y + 66, BAD, 1.8, None, 1), arrow(cx, fx + 6, y + 66, M + 84, y + 44, BAD, 2, None, 8))
    T(cx, "злато", fx + 26, y + 39, 9.6, INK); X = M + 288
    T(cx, "почти всички", X, y + 58, 10.6, BLUE); T(cx, "минават право:", X, y + 71, 10.6, BLUE); T(cx, "атомът е празен", X, y + 84, 9.4); T(cx, "1 на 10 000", X, y + 107, 10.6, BAD); T(cx, "се връща:", X, y + 120, 10.6, BAD); T(cx, "има плътно ядро", X, y + 133, 9.4); y += H + 9; H = 143; box(cx, M, y, CW, H, BLUE, .04, lw=1.5); O = (M + 86, y + 76)
    for r in (34, 60): cx.new_path(); cx.arc(*O, r, 0, TAU); cx.set_source_rgb(*MUTED); cx.set_line_width(1.1); cx.set_dash([4, 3]); cx.stroke(); cx.set_dash([])
    nuc(cx, *O, 3, 4, 5.6); [(ball(cx, *pol(O, a, r), 5, E_), T(cx, "−", pol(O, a, r)[0], pol(O, a, r)[1] + 3.4, 9, WHITE, "c")) for a, r in ((40, 34), (220, 34), (110, 60))]; X = M + 172
    for i, (c, n, q, s) in enumerate((((P_), "протон", "+", "в ядрото"), ((.66, .68, .74), "неутрон", "0", "в ядрото, без заряд"), (E_, "електрон", "−", "около ядрото, лек"))): yy = y + 26 + i * 27; ball(cx, X + 8, yy, 7.4, c); T(cx, q, X + 8, yy + 4, 11, WHITE, "c"); T(cx, n, X + 24, yy + 4, 12); T(cx, s, X + 92, yy + 4, 9.8, MUTED)
    T(cx, "протоните = електроните,", X, y + 110, 11); T(cx, "затова атомът е неутрален", X, y + 124, 11, OK); T(cx, "ядрото: над 99,9% от масата", X, y + 138, 9.8, MUTED); y += H + 9; w = (CW - 9) / 2; H = 101; box(cx, M, y, w, H, VIOLET, .06, lw=1.7); T(cx, "A = Z + N", M + w / 2, y + 31, 21, VIOLET, "c"); rays_list(cx, ("Z: протони (атомен номер)", "N: неутрони", "A: масово число"), M + 12, y + 53, 16, 10.6); T(cx, "N = A − Z", M + w - 12, y + 77, 14, OK, "r")
    x = M + w + 9; box(cx, x, y, w, H, OK, .05, lw=1.6); T(cx, "Решени задачи", x + 10, y + 19, 12, OK); [(T(cx, a, x + 10, y + 38 + i * 30, 11.6), T(cx, b, x + 10, y + 51 + i * 30, 11, OK)) for i, (a, b) in enumerate((("уран-238, Z = 92", "N = 238 − 92 = 146"), ("уран-235, Z = 92", "N = 235 − 92 = 143")))]; y += H + 9
    H = 69; box(cx, M, y, CW, H, ACCENT, .05, lw=1.5); T(cx, "Изотопи: еднакви протони, различни неутрони", M + 10, y + 19, 11.6, ACCENT); [(nuc(cx, M + 40 + i * 122, y + 47, 1, i, 8), T(cx, n, M + 62 + i * 122, y + 45, 11), T(cx, s, M + 62 + i * 122, y + 58, 9.2, MUTED)) for i, (n, s) in enumerate((("протий", "само протон"), ("деутерий", "1 неутрон"), ("тритий", "2 неутрона")))]; return y + H
run("7-fizika-stroezh-na-atoma", draw)
