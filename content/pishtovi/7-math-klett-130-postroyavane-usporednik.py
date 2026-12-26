# Пищов: Построяване на успоредник — първо триъгълник, после четвъртият връх; три случая в кадри
from quad import *
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Построяване на успоредник", "Първо триъгълник. После намираш липсващия връх.") + 4; H = 236; box(cx, M, y, CW, H, INK, .02); T(cx, "Дадени: AB, AD и ъгълът между тях", M + 10, y + 19, 12.4, BLUE); w = (CW - 26) / 2; a, b, t = 78, 54, 62
    for i, s in enumerate(("Отсечка AB и ъгъл при A", "Дъга от A с радиус AD: точка D", "Дъги: от B с AD и от D с AB", "Срещат се в C. Готово.")):
        x = M + 8 + (i % 2) * (w + 10); yy = y + 28 + (i // 2) * 102; box(cx, x, yy, w, 98, BLUE, .03, 6, 1); dot(cx, x + 12, yy + 12, 8, BLUE); T(cx, str(i + 1), x + 12, yy + 16, 11, WHITE, "c"); T(cx, s, x + 24, yy + 15.5, 8.7); A, B, C, D = para4(x + 30, yy + 82, a, b, t)
        ang(cx, A, B, D, 15, ACCENT, bg=.4)
        if i == 3: poly(cx, (A, B, C, D), OK, .15, 2.2)
        else: seg(cx, [A, B], INK, 2.4); seg(cx, [A, pol(A, t, b + (12 if i < 1 else 0))], INK, 1.8)
        if i == 1: arcp(cx, A, b, t - 22, t + 22, ACCENT, 1.8)
        if i >= 2: arcp(cx, B, b, t - 20, t + 20, ACCENT, 1.8); arcp(cx, D, a, -16, 16, VIOLET, 1.8, [4, 3])
        pt(cx, A, "A", -8, 6, 11.5); pt(cx, B, "B", 8, 6, 11.5); i >= 1 and pt(cx, D, "D", -9, -2, 11.5); i >= 2 and pt(cx, C, "C", 11, -3, 11.5, BAD)
    y += H + 10; H = 142; box(cx, M, y, CW, H, VIOLET, .04, lw=1.5); T(cx, "Дадени: AB и двата диагонала", M + 10, y + 19, 12.4, VIOLET); A, B = (M + 26, y + 124), (M + 136, y + 124); u, v = 78, 56; X = (u * u - v * v + 110**2) / 220; O = (A[0] + X, A[1] - math.sqrt(u * u - X * X)); C, D = (2 * O[0] - A[0], 2 * O[1] - A[1]), (2 * O[0] - B[0], 2 * O[1] - B[1]); assert D[1] > y + 20
    area(cx, (A, B, O), VIOLET, True, .8, 1.6); poly(cx, (A, B, C, D), VIOLET, .04, 1.4); seg(cx, [O, C], BAD, 2, [5, 4]); seg(cx, [O, D], BAD, 2, [5, 4]); [tick(cx, *k) for k in ((A, O, 1), (O, C, 1), (B, O, 2), (O, D, 2))]; pt(cx, O); T(cx, "O", O[0] + 13, O[1] + 4, 12, INK, "c"); [T(cx, s, p[0] + dx, p[1] + dy, 12, INK, "c") for s, p, dx, dy in (("A", A, -8, 6), ("B", B, 9, 6), ("C", C, 9, 0), ("D", D, -8, 0))]
    [T(cx, s, M + 206, y + 46 + i * 20, z, c) for i, (s, z, c) in enumerate((("1. △ABO по три страни:", 11, INK), ("AB, половин AC, половин BD", 10.2, MUTED), ("2. Удължи AO и BO", 11, INK), ("още толкова", 11, INK), ("3. Това са C и D", 11, OK)))]; y += H + 10
    H = 74; head_box(cx, y, H, "Има ли решение?", BAD); T(cx, "AB = 8, AC = 10, BD = 4:   половините са 5 и 2.", M + 12, y + 40, 11.4); T(cx, "5 + 2 = 7 < 8,  триъгълник ABO няма, значи няма и успоредник.", M + 12, y + 60, 10.8, BAD); assert 5 + 2 < 8; return y + H
run("7-math-klett-130-postroyavane-usporednik", draw)
