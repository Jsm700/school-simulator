# Пищов: Лещи — събирателна и разсейвателна с точния ход, диоптърът, семето леща
from phy2 import *
assert 1 / .5 == 2 and 1 / .25 == 4 and 1 / .1 == 10
def draw(cx):
    y = title(cx, "ФИЗИКА", "Лещи", "Дебела в средата събира. Тънка в средата разсейва.") + 4; w = (CW - 9) / 2; H = 178
    for i, (n, c) in enumerate((("Събирателна", BLUE), ("Разсейвателна", ACCENT))):
        x = M + i * (w + 9); box(cx, x, y, w, H, c, .04, lw=1.7); T(cx, n, x + w / 2, y + 19, 13, c, "c"); L = (x + (66 if i == 0 else 92), y + 86); f = 76; F = (L[0] + (f if i == 0 else -62), L[1]); seg(cx, [(x + 6, L[1]), (x + w - 6, L[1])], MUTED, 1, [6, 3, 1.5, 3]); (conv if i == 0 else div)(cx, *L, 52)
        for d in (-38, -19, 19, 38):
            p = (L[0], L[1] + d); ray(cx, [(x + 8, p[1]), p], RAYC, 1.8, .5)
            if i == 0: ray(cx, [p, (F[0] + 34, F[1] - d * 34 / f)], RAYC, 1.8, .4)
            else: k = d / 62; ray(cx, [p, (x + w - 12, L[1] + d + k * (x + w - 12 - L[0]))] if abs(d) < 30 else [p, (L[0] + 34, L[1] + d + k * 34)], RAYC, 1.8, .6); seg(cx, [p, F], RAYC, 1.1, [3, 3])
        dot(cx, *F, 3.6, BAD); T(cx, "F", F[0], F[1] + 17, 14, BAD, "c")
        if i == 0: seg(cx, [(L[0], y + 146), (F[0], y + 146)], VIOLET, 1.6); [seg(cx, [(q, y + 141), (q, y + 151)], VIOLET, 1.6) for q in (L[0], F[0])]; T(cx, "f", (L[0] + F[0]) / 2, y + 141, 13, VIOLET, "c"); T(cx, "изпъкнала", x + w / 2, y + 168, 11, MUTED, "c")
        else: T(cx, "вдлъбната; през F минават", x + w / 2, y + 156, 10, MUTED, "c"); T(cx, "само продълженията", x + w / 2, y + 169, 10, MUTED, "c")
    y += H + 9; H = 156; box(cx, M, y, CW, H, VIOLET, .05, lw=1.7); T(cx, "Оптична сила", M + 10, y + 19, 12.4, VIOLET); ml(cx, "P = {1|f}", M + 16, y + 58, 26, VIOLET); T(cx, "f винаги в МЕТРИ", M + 122, y + 46, 12.4, BAD); T(cx, "единица: диоптър (D)", M + 122, y + 65, 11)
    for i, (f, m, p) in enumerate((("50 cm", "0,5 m", "2 D"), ("25 cm", "0,25 m", "4 D"), ("10 cm", "0,1 m", "10 D"))): q = y + 92 + i * 21; T(cx, "f = " + f, M + 16, q, 12); T(cx, "=  " + m, M + 92, q, 12, MUTED); T(cx, "P = " + p, M + 172, q, 13, OK); conv(cx, M + 268, q - 5, 9, 2.2 + i * 1.8)
    T(cx, "по-малко f,", M + CW - 12, y + 104, 10.4, INK, "r"); T(cx, "по-силна леща", M + CW - 12, y + 118, 10.4, INK, "r"); y += H + 9; H = 82
    box(cx, M, y, w, H, OK, .05, lw=1.5); T(cx, "Откъде идва името", M + 10, y + 19, 11.6, OK); [(cx.save(), cx.translate(a, b), cx.rotate(r), cx.scale(1, .55), cx.new_path(), cx.arc(0, 0, 13, 0, TAU), cx.restore(), fill(cx, (.66, .60, .28), 1, INK, 1.3)) for a, b, r in ((M + 30, y + 44, .3), (M + 54, y + 58, -.4), (M + 30, y + 66, .1))]; T(cx, "от семето на", M + 80, y + 46, 10.4); T(cx, "растението леща", M + 80, y + 60, 10.4)
    x = M + w + 9; box(cx, x, y, w, H, BLUE, .05, lw=1.5); T(cx, "Къде ги има", x + 10, y + 19, 11.6, BLUE); rays_list(cx, ("очила, фотоапарат,", "микроскоп, бинокъл,", "телескоп, твоето око"), x + 10, y + 39, 16, 10.8); y += H + 9
    return warn(cx, y, "f = 50 cm и P = 1 : 50 е грешка. Първо метри: 1 : 0,5 = 2 D. Лъчът се чупи два пъти: на влизане и на излизане.")
run("7-fizika-leshti", draw)
