# Пищов: Построения — комикс от четири кадъра: ъгъл, равен на даден, с пергела като главен герой
from geo import *
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Построения с линийка и пергел", "Без деления и без ъгломер. Пергелът помни разстоянието.") + 4; w = (CW - 10) / 2; H = 78
    box(cx, M, y, w, H, ENERGY, .1, lw=1.4); area(cx, (M + 12, y + 34, 74, 15), ENERGY, None, .45); seg(cx, [(M + 8, y + 32), (M + 92, y + 32)], INK, 2); pt(cx, (M + 24, y + 32), r=2.8); pt(cx, (M + 74, y + 32), r=2.8); T(cx, "линийка", M + 102, y + 33, 12); T(cx, "права през", M + 102, y + 48, 9.6, MUTED); T(cx, "две точки", M + 102, y + 60, 9.6, MUTED)
    x = M + w + 10; box(cx, x, y, w, H, BLUE, .06, lw=1.4); O = (x + 40, y + 60); compass(cx, O, (x + 70, y + 60), 38); arcp(cx, O, 30, -14, 34, BLUE, 1.6); T(cx, "пергел", x + 94, y + 33, 12); T(cx, "окръжност с", x + 94, y + 48, 9.6, MUTED); T(cx, "даден радиус", x + 94, y + 60, 9.6, MUTED); y += H + 10
    H = 66; box(cx, M, y, CW, H, OK, .05, lw=1.4); T(cx, "Отсечка, равна на дадена", M + 10, y + 18, 11.5, OK); a, b = (M + 24, y + 48), (M + 94, y + 48); seg(cx, [a, b], INK, 2.4); pt(cx, a, "A"); pt(cx, b, "B"); c = (M + 200, y + 48); d = (c[0] + 70, c[1]); arrow(cx, M + 114, y + 44, M + 146, y + 44, OK, 2); T(cx, "отвор AB", M + 130, y + 37, 9, MUTED, "c"); seg(cx, [(M + 176, y + 48), (M + 350, y + 48)], INK, 1.5); arcp(cx, c, 70, -14, 16, BLUE, 2); pt(cx, c, "C"); pt(cx, d, "D", 9, -7, 12, OK); T(cx, "CD = AB", M + CW - 12, y + 24, 12.5, OK, "r"); y += H + 10
    fw, fh = w, 124; al = 42; T_ = ("Дъга от B: точки M и N", "Същият отвор от лъча: M₁", "Мери MN с пергела", "Дъга MN от M₁: ъгълът е готов")
    H = 2 * fh + 40; box(cx, M, y, CW, H, INK, .02, lw=1.4); T(cx, "Ъгъл, равен на даден", M + 10, y + 18, 12.5, INK)
    for i in range(4):
        x = M + 6 + (i % 2) * (w + 4); yy = y + 26 + (i // 2) * (fh + 6); W = w - 5; box(cx, x, yy, W, fh, BLUE, .03, 6, 1); dot(cx, x + 13, yy + 13, 8.5, BLUE); T(cx, str(i + 1), x + 13, yy + 17, 11.5, WHITE, "c"); T(cx, T_[i], x + 26, yy + 16.5, 8.8); V = (x + 34, yy + 102); R = 62; Mm, N = pol(V, 0, R), pol(V, al, R)
        if i in (0, 2):
            seg(cx, [pol(V, 0, 112), V, pol(V, al, 88)], INK, 2); arcp(cx, V, R, -8, al + 10, BLUE, 2.2 if i == 0 else 1.2); pt(cx, V, "B", -9, 0); pt(cx, Mm, "M", 9, 13, 11); pt(cx, N, "N", -4, -8, 11)
            if i == 2: compass(cx, Mm, N, 32, ACCENT); seg(cx, [Mm, N], ACCENT, 1.6, [4, 3])
            else: T(cx, "даденият", x + W - 8, yy + 96, 8.6, MUTED, "r")
        else:
            seg(cx, [V, pol(V, 0, 112)], INK, 2); arcp(cx, V, R, -8, al + 12, BLUE, 2.2 if i == 1 else 1.2); pt(cx, V, "B₁", -11, 0); pt(cx, Mm, "M₁", 11, 13, 11)
            if i == 1: compass(cx, V, pol(V, 26, R), 30)
            else: d = dist(Mm, N); a0 = dirn(Mm, N); arcp(cx, Mm, d, a0 - 18, a0 + 18, ACCENT, 2.2); ang(cx, V, Mm, N, 22, OK, "=", 13, k=1.5); seg(cx, [V, pol(V, al, 88)], OK, 2.4); pt(cx, N, "N₁", 2, -10, 11, OK)
    y += H + 10; T(cx, "Два ъгъла се събират, като вторият се построи до първия, а се вадят,", M, y + 4, 9.8); T(cx, "като се построи вътре в него. С MN пренасяме „отвора“ на ъгъла.", M, y + 17, 9.8); return y + 19
run("7-math-klett-69-postroenia", draw)
