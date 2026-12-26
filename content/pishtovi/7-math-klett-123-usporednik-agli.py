# Пищов: Ъгли на успоредник — само две числа; шахматно подредени; ъгълът между височините
from quad import *
assert 4 * 20 == 80 and 5 * 20 == 100
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Успоредник: ъгли", "Четири ъгъла, но само две различни стойности.") + 4; H = 160; box(cx, M, y, CW, H, INK, .02); P = para4(M + 30, y + 132, 136, 104, 66); A, B, C, D = P; quad(cx, P, INK, .02, lw=2.4); ang(cx, A, B, D, 27, BLUE, "α", 14, bg=.35); ang(cx, C, D, B, 27, BLUE, "α", 14, bg=.35); ang(cx, B, A, C, 23, ACCENT, "β", 14, 2, bg=.35); ang(cx, D, A, C, 23, ACCENT, "β", 14, 2, bg=.35); x = M + CW - 12
    T(cx, "срещуположни: равни", x, y + 40, 11.4, INK, "r"); T(cx, "∢A = ∢C", x, y + 60, 15, BLUE, "r"); T(cx, "∢B = ∢D", x, y + 80, 15, ACCENT, "r"); T(cx, "на една страна:", x, y + 112, 11.4, INK, "r"); T(cx, "α + β = 180°", x, y + 134, 17, BAD, "r"); T(cx, "прилежащи: буквата П", x, y + 152, 9.6, MUTED, "r"); y += H + 10
    H = 46; box(cx, M, y, CW, H, OK, .05, lw=1.5); T(cx, "И обратно", M + 10, y + 17, 11.5, OK); T(cx, "Срещуположните ъгли са две по две равни?  Значи е успоредник.", M + 12, y + 36, 10.8); y += H + 10
    H = 98; head_box(cx, y, H, "Задача 1: ъглите се отнасят както 4 : 5", VIOLET)
    for i in range(9): area(cx, (M + 12 + i * 39, y + 28, 39, 18), BLUE if i < 4 else ACCENT, i < 4, .72, 1); lab(cx, "20°", M + 31.5 + i * 39, y + 37, 9.4)
    T(cx, "4x + 5x = 180°,   x = 20°", M + 12, y + 66, 13); T(cx, "80°, 100°, 80°, 100°", M + 12, y + 88, 16, OK); T(cx, "два съседни правят 180°", M + CW - 12, y + 66, 9.6, MUTED, "r"); y += H + 10
    H = 151; head_box(cx, y, H, "Задача 2: височините от тъпия ъгъл", BLUE); P = para4(M + 30, y + 128, 128, 94, 60); A, B, C, D = P; E, F = foot(D, A, B), foot(D, B, C); quad(cx, P, BLUE, .06, lw=1.8); seg(cx, [C, F], INK, 1.2, [3, 3]); seg(cx, [D, E], BAD, 2.6); seg(cx, [D, F], BAD, 2.6); rght(cx, E, B, D, 8); rght(cx, F, B, D, 8); ang(cx, D, E, F, 24, OK, "?", 13, bg=.4); ang(cx, A, B, D, 20, ACCENT, "60°", 10.5, k=1.6); ang(cx, B, A, C, 14, VIOLET, "", n=2); T(cx, "E", E[0], E[1] + 14, 12, INK, "c"); T(cx, "F", F[0] + 9, F[1] + 5, 12, INK, "c")
    [T(cx, s, M + 230, y + 46 + i * 20, z, c) for i, (s, z, c) in enumerate((("∢B = 180° − 60°", 11.4, VIOLET), ("= 120°", 11.4, VIOLET), ("В DEBF сборът е 360°:", 10.4, INK), ("360 − 90 − 90 − 120", 11, INK), ("∢EDF = 60°", 15, OK)))]; T(cx, "винаги е равен на острия ъгъл", M + CW - 10, y + 145, 9.4, MUTED, "r"); return y + H
run("7-math-klett-123-usporednik-agli", draw)
