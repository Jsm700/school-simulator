# Пищов: Правоъгълник — майсторът проверява вратата с ролетка: равни диагонали значи прави ъгли
from quad import *
assert (180 - 60) / 2 == 60
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Правоъгълник", "Успоредник с един прав ъгъл. Другите три идват сами.") + 4; H = 184; box(cx, M, y, CW, H, INK, .02); A = (M + 26, y + 146); P = para4(*A, 168, 108, 90); quad(cx, P, BLUE, .08, lw=2.6); O = diags(cx, P, BAD, VIOLET, 3); [rght(cx, P[i], P[i - 1], P[(i + 1) % 4], 11) for i in range(4)]; [tick(cx, O, p, 1, INK, s=5) for p in P]; pt(cx, O, "O", 0, -11, 13, INK, 4); x = M + CW - 12
    T(cx, "AC = BD", x, y + 46, 20, BAD, "r"); T(cx, "диагоналите са равни", x, y + 63, 10.4, INK, "r"); T(cx, "и се разполовяват", x, y + 77, 10.4, INK, "r"); T(cx, "AO = BO =", x, y + 106, 14, VIOLET, "r"); T(cx, "= CO = DO", x, y + 124, 14, VIOLET, "r"); T(cx, "четири равнобедрени", x, y + 144, 9.6, MUTED, "r"); T(cx, "триъгълника", x, y + 156, 9.6, MUTED, "r"); y += H + 10
    H = 136; box(cx, M, y, CW, H, OK, .04, lw=1.5); T(cx, "Как да позная правоъгълник", M + 10, y + 19, 12, OK); w = (CW - 28) / 3
    for i, (a, b) in enumerate((("успоредник", "и 1 прав ъгъл"), ("четириъгълник", "и 3 прави ъгъла"), ("успоредник и", "равни диагонали"))):
        x = M + 8 + i * (w + 6); box(cx, x, y + 28, w, 99, OK, .05, 6, 1); Q = para4(x + 20, y + 94, 74, 50, 90); quad(cx, Q, OK, .1, None); [rght(cx, Q[k], Q[k - 1], Q[(k + 1) % 4], 9, BAD, 1.8) for k in ((0,), (0, 1, 2), ())[i]]
        if i == 0: par(cx, Q[0], Q[1]); par(cx, Q[3], Q[2]); par(cx, Q[0], Q[3], 2); par(cx, Q[1], Q[2], 2)
        if i == 2: O = diags(cx, Q, BAD, BAD, 2); tick(cx, Q[0], Q[2], 2, INK, .3); tick(cx, Q[1], Q[3], 2, INK, .3)
        T(cx, a, x + w / 2, y + 107, 9.8, INK, "c"); T(cx, b, x + w / 2, y + 120, 9.8, OK, "c")
    y += H + 10; H = 136; head_box(cx, y, H, "Решена задача", VIOLET); T(cx, "Диагоналите сключват 60°, по-късата страна е 5 cm. Колко е AC?", M + 10, y + 37, 10.4); t = 120; A = (M + 28, y + 122); h = 66; a = h * math.sqrt(3); P = para4(*A, a, h, 90); A, B, C, D = P; O = mid(A, C); area(cx, (A, O, D), OK, True, .8, 1); quad(cx, P, VIOLET, .03, lw=1.8); diags(cx, P, INK, INK, 1.8); ang(cx, O, A, D, 14, ACCENT, "60°", 10, k=1.75); T(cx, "5", A[0] - 9, y + 92, 12.5, OK, "c"); pt(cx, O, "O", 10, 3, 11)
    [T(cx, s, M + 186, y + 58 + i * 21, z, c) for i, (s, z, c) in enumerate((("AO = DO и ∢AOD = 60°", 11.4, INK), ("△AOD е равностранен", 11.4, OK), ("AO = 5 cm", 12.5, INK), ("AC = 2 · 5 = 10 cm", 14.5, OK)))]; y += H + 10
    return y - 10
run("7-math-klett-125-pravoagalnik", draw)
