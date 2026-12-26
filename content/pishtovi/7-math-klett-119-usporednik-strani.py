# Пищов: Успоредник — диагоналът го реже на два еднакви триъгълника; трите начина да го познаеш
from quad import *
assert 2 * (11 + 7) == 36 and 11 == 7 + 4
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Успоредник: страни", "Срещуположните страни са две по две успоредни.") + 4; H = 178; box(cx, M, y, CW, H, INK, .02); P = para4(M + 24, y + 140, 136, 100, 65); A, B, C, D = P; area(cx, (A, B, C), BLUE, True, .84, 1); area(cx, (A, C, D), ACCENT, None, .86, 1); quad(cx, P, INK, 0, lw=2.4); seg(cx, [A, C], VIOLET, 2.4, [6, 4]); par(cx, A, B, 1); par(cx, D, C, 1); par(cx, A, D, 2); par(cx, B, C, 2); ang(cx, A, B, C, 26, OK); ang(cx, C, A, D, 26, OK); ang(cx, A, C, D, 18, BAD, n=2); ang(cx, C, A, B, 18, BAD, n=2)
    T(cx, "a", mid(A, B)[0], A[1] + 17, 14, INK, "c"); T(cx, "b", A[0] + 4, y + 96, 14, INK, "c"); x = M + 236
    for i, (s, z, c) in enumerate((("AC е обща", 11.4, VIOLET), ("Z ъглите са равни", 11.4, OK), ("△ABC ≅ △CDA (II)", 11.4, INK), ("AB = CD", 16, BLUE), ("BC = AD", 16, BLUE), ("P = 2(a + b)", 14, INK))): T(cx, s, x, y + 32 + i * 23, z, c)
    y += H + 10; H = 150; box(cx, M, y, CW, H, OK, .04, lw=1.5); T(cx, "Как да позная, че е успоредник: стига едно", M + 10, y + 19, 12, OK); w = (CW - 28) / 3
    for i, (a, b) in enumerate((("две по две", "успоредни"), ("две по две", "равни"), ("една двойка: и", "успоредна, и равна"))):
        x = M + 8 + i * (w + 6); box(cx, x, y + 28, w, 113, OK, .05, 6, 1); Q = para4(x + 14, y + 104, 66, 56, 66); quad(cx, Q, OK, .1, None)
        if i == 0: par(cx, Q[0], Q[1], 1); par(cx, Q[3], Q[2], 1); par(cx, Q[0], Q[3], 2); par(cx, Q[1], Q[2], 2)
        if i == 1: tick(cx, Q[0], Q[1], 1); tick(cx, Q[3], Q[2], 1); tick(cx, Q[0], Q[3], 2); tick(cx, Q[1], Q[2], 2)
        if i == 2: [(seg(cx, [Q[p], Q[q]], BAD, 3.4), par(cx, Q[p], Q[q], 1, .68), tick(cx, Q[p], Q[q], 1, INK, .34)) for p, q in ((0, 1), (3, 2))]
        T(cx, a, x + w / 2, y + 122, 9.6, INK, "c"); T(cx, b, x + w / 2, y + 134, 9.6, OK, "c")
    y += H + 10; H = 86; head_box(cx, y, H, "Решена задача", VIOLET); T(cx, "P = 36 cm, едната страна е с 4 cm по-дълга.", M + 10, y + 37, 11.2); T(cx, "a + b = 18,   b + 4 + b = 18", M + 12, y + 57, 12.6); T(cx, "b = 7 cm,  a = 11 cm", M + 12, y + 77, 14, OK); y += H + 10
    return warn(cx, y, "Една двойка успоредни и ДРУГАТА двойка равни не стига: може да е трапец.")
run("7-math-klett-119-usporednik-strani", draw)
