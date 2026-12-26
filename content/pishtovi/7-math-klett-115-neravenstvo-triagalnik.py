# Пищов: Неравенство на триъгълника — напряко през тревата; кога дъгите се срещат; третата страна на оста
from geo import *
assert 4 + 4 < 9 and 9 + 9 + 4 == 22
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Неравенство на триъгълника", "Направо е винаги по-късо, отколкото през ъгъла.") + 4; H = 139; box(cx, M, y, CW, H, INK, .02); A, B, C = (M + 34, y + 104), (M + 214, y + 104), (M + 122, y + 30); poly(cx, (A, B, C), OK, .16, 1); import random; R = random.Random(4)
    for k in range(34): u, v = sorted((R.random(), R.random())); p = (A[0] * u + B[0] * (v - u) + C[0] * (1 - v), A[1] * u + B[1] * (v - u) + C[1] * (1 - v)); p[1] < A[1] - 12 and seg(cx, [(p[0] - 2, p[1] - 5), p, (p[0] + 2, p[1] - 5)], mix(OK, WHITE, .35), .9)
    seg(cx, [A, C, B], BLUE, 4, [8, 5]); seg(cx, [A, B], BAD, 4.4); [pt(cx, p, s, dx, dy, 14) for p, s, dx, dy in ((A, "A", -11, 0), (B, "B", 11, 0), (C, "C", 0, -9))]; T(cx, "напряко", mid(A, B)[0], A[1] + 17, 11, BAD, "c"); T(cx, "по алеята", M + 48, y + 52, 10.4, BLUE, "c"); x = M + 240; T(cx, "AB < AC + CB", x, y + 48, 16, INK); T(cx, "всяка страна е под", x, y + 72, 11); T(cx, "сбора на другите две", x, y + 87, 11); T(cx, "и под половината P", x, y + 108, 10.4, MUTED); y += H + 10
    w = (CW - 10) / 2; H = 118
    for i, (a, b, c, col, t) in enumerate(((4, 5, 7, OK, "4 + 5 = 9 > 7"), (3, 3, 8, BAD, "3 + 3 = 6 < 8"))):
        x = M + i * (w + 10); box(cx, x, y, w, H, col, .05, lw=1.6); u = 134 / c if c == 8 else 128 / 7; P, Q = (x + w / 2 - c * u / 2, y + 74), (x + w / 2 + c * u / 2, y + 74); seg(cx, [P, Q], INK, 3); T(cx, str(c), x + w / 2, y + 88, 12, INK, "c")
        arcp(cx, P, a * u, 0, 80 if i else 58, BLUE, 1.5, [4, 3]); arcp(cx, Q, b * u, 180, 100 if i else 134, ACCENT, 1.5, [4, 3])
        if i == 0: X = (a * a - b * b + c * c) / (2 * c); R_ = (P[0] + X * u, P[1] - math.sqrt(a * a - X * X) * u); seg(cx, [P, R_], BLUE, 3); seg(cx, [Q, R_], ACCENT, 3); dot(cx, *R_, 3.6, INK)
        else: seg(cx, [P, pol(P, 22, a * u)], BLUE, 3); seg(cx, [Q, pol(Q, 158, b * u)], ACCENT, 3)
        T(cx, t, x + 10, y + 108, 11.6, col); T(cx, ("става", "не се среща")[i], x + w - 8, y + 108, 10.4, col, "r")
    y += H + 10; H = 110; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Две страни са 5 и 8. Колко може да е третата?", M + 10, y + 19, 11.8, VIOLET); X = axis(cx, M + 14, M + CW - 14, y + 56, 0, 15, [(3, "3", VIOLET), (13, "13", VIOLET)]); seg(cx, [(X(3) + 5, y + 56), (X(13) - 5, y + 56)], OK, 5); [dot(cx, X(k), y + 56, 3.2, WHITE) for k in (3, 13)]; T(cx, "8 − 5", X(3), y + 44, 11, INK, "c"); T(cx, "8 + 5", X(13), y + 44, 11, INK, "c"); T(cx, "по-голяма от разликата, по-малка от сбора:   3 < c < 13", M + CW / 2, y + 98, 11.4, OK, "c"); y += H + 10
    H = 92; head_box(cx, y, H, "Решена задача: равнобедрен със страни 4 и 9", BLUE, z=11.6); T(cx, "4, 4, 9:  4 + 4 = 8 < 9", M + 12, y + 44, 13); T(cx, "няма такъв", M + CW - 12, y + 44, 12.5, BAD, "r"); T(cx, "9, 9, 4:  4 + 9 = 13 > 9", M + 12, y + 68, 13); T(cx, "P = 9 + 9 + 4 = 22", M + CW - 12, y + 68, 14, OK, "r"); T(cx, "проверявай само най-голямата страна срещу сбора на другите две", M + CW / 2, y + 86, 9.2, MUTED, "c"); return y + H
run("7-math-klett-115-neravenstvo-triagalnik", draw)
