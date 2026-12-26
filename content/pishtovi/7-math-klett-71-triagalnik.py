# Пищов: Триъгълник — три еднакви триъгълника с височина, медиана, ъглополовяща; „семейство“ по страни и по ъгли
from geo import *
assert (7 + 5 + 8) / 2 == 10
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Триъгълник", "Три точки, които не лежат на една права.") + 4; w = (CW - 16) / 3; H = 158
    for i, (n, c, d) in enumerate((("височина", BLUE, "пада под прав ъгъл"), ("медиана", OK, "стига до средата"), ("ъглополовяща", ACCENT, "дели ъгъла на две"))):
        x = M + i * (w + 8); box(cx, x, y, w, H, c, .05, lw=1.5); T(cx, n, x + w / 2, y + 18, 12.5, c, "c"); A, B, C = (x + 12, y + 122), (x + w - 12, y + 122), (x + 34, y + 44); poly(cx, (A, B, C), INK, .03, 1.8)
        if i == 0: F = foot(C, A, B); rght(cx, F, B, C, 8, c, 1.6)
        if i == 1: F = mid(A, B); area(cx, (A, F, C), OK, True); area(cx, (F, B, C), OK, None, .9); tick(cx, A, F, 2, c); tick(cx, F, B, 2, c)
        if i == 2: k = dist(C, A) / (dist(C, A) + dist(C, B)); F = mid(A, B, k); ang(cx, C, A, F, 20, c); ang(cx, C, F, B, 17, c)
        seg(cx, [C, F], c, 2.8); dot(cx, *F, 3, c); T(cx, d, x + w / 2, y + 138, 9.6, INK, "c"); T(cx, ("h", "m: двете лица са равни", "l")[i], x + w / 2, y + 151, 9, c, "c"); T(cx, "C", C[0] - 9, C[1] + 1, 11, INK, "c")
    y += H + 9; H = 112; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Според страните", M + 10, y + 18, 12, VIOLET); by = y + 86
    for i, (n, P, t) in enumerate((("разностранен", ((0, 0), (86, 0), (22, 44)), (1, 2, 3)), ("равнобедрен", ((0, 0), (46, 0), (23, 58)), (0, 1, 1)), ("равностранен", ((0, 0), (62, 0), (31, 53.7)), (1, 1, 1)))):
        x0 = M + (24, 160, 274)[i]; Q = [(x0 + a, by - b) for a, b in P]; poly(cx, Q, VIOLET, .15); [k and tick(cx, Q[j], Q[(j + 1) % 3], k, INK) for j, k in enumerate((t[0], t[1], t[2]))]; m = (Q[0][0] + Q[1][0]) / 2; T(cx, n, m, by + 18, 10.6, VIOLET, "c"); i == 1 and (T(cx, "основа", m, by + 7, 7.8, MUTED, "c"), T(cx, "бедро", Q[1][0] + 12, by - 30, 8.6, MUTED))
    y += H + 9; H = 112; box(cx, M, y, CW, H, BLUE, .04, lw=1.4); T(cx, "Според ъглите", M + 10, y + 18, 12, BLUE); by = y + 86
    for i, (n, P) in enumerate((("остроъгълен", ((0, 0), (70, 0), (30, 56))), ("правоъгълен", ((0, 0), (76, 0), (0, 52))), ("тъпоъгълен", ((0, 0), (62, 0), (-26, 44))))):
        x0 = M + (28, 152, 294)[i]; Q = [(x0 + a, by - b) for a, b in P]; poly(cx, Q, BLUE, .13); m = (M + 62, M + 190, M + 312)[i]; T(cx, n, m, by + 18, 10.6, BLUE, "c"); i == 1 and (rght(cx, Q[0], Q[1], Q[2], 10, BAD, 1.8), T(cx, "катет", x0 + 34, by + 8, 8, MUTED, "c"), T(cx, "катет", x0 - 4, by - 22, 8, MUTED, "r"), T(cx, "хипотенуза", x0 + 44, by - 30, 9, BAD)); i == 2 and ang(cx, Q[0], Q[1], Q[2], 13, BAD, "", n=2); i == 0 and [ang(cx, Q[j], Q[(j + 1) % 3], Q[(j + 2) % 3], 10, OK) for j in range(3)]
    y += H + 9; H = 80; head_box(cx, y, H, "Периметър и полупериметър", OK); T(cx, "P = a + b + c", M + 12, y + 42, 14); ml(cx, "p = {a + b + c|2}", M + 12, y + 66, 13); T(cx, "a = 7, b = 5, c = 8 cm:", M + 168, y + 40, 11, MUTED); T(cx, "P = 20 cm,  p = 10 cm", M + 168, y + 62, 14.5, OK); return y + H
run("7-math-klett-71-triagalnik", draw)
