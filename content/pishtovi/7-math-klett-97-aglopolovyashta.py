# Пищов: Ъглополовяща — топка, която опира и двете стени; в триъгълника трите ъглополовящи намират центъра на топката
from geo import *
assert 180 - (180 - 60) / 2 == 120
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Ъглополовяща на ъгъл", "Всяка нейна точка е еднакво далеч от двете рамене.") + 4; H = 190; box(cx, M, y, CW, H, INK, .02); O = (M + 24, y + 96); t = 24; L = 186; a, b = pol(O, t, L), pol(O, -t, L); ang(cx, O, a, pol(O, 0, 9), 40, ACCENT, bg=.35); ang(cx, O, pol(O, 0, 9), b, 36, ACCENT, bg=.35)
    for d, c in ((72, BLUE), (148, OK)):
        P = (O[0] + d, O[1]); r = d * math.sin(math.radians(t)); cx.new_path(); cx.arc(*P, r, 0, TAU); fill(cx, mix(c, WHITE, .78), 1, INK, 1.2)
        for k in (a, b): F = foot(P, O, k); seg(cx, [P, F], c, 2.8); rght(cx, F, P, O, 7); tick(cx, P, F, 1 if d == 72 else 2)
        dot(cx, *P, 3.6, INK)
    seg(cx, [O, a], INK, 2.6); seg(cx, [O, b], INK, 2.6); seg(cx, [O, (O[0] + L + 6, O[1])], VIOLET, 2, [7, 4]); x = M + CW - 12; T(cx, "Топката в ъгъла", x, y + 36, 11.4, INK, "r"); T(cx, "опира и двете стени.", x, y + 51, 11.4, INK, "r"); T(cx, "Центърът ѝ е", x, y + 118, 11.4, VIOLET, "r"); T(cx, "на ъглополовящата.", x, y + 133, 11.4, VIOLET, "r"); T(cx, "и обратно: еднакво далеч ли е точката от раменете, тя е на ъглополовящата", M + CW / 2, y + H - 9, 9.4, INK, "c"); y += H + 10
    H = 178; box(cx, M, y, CW, H, OK, .04, lw=1.5); T(cx, "В триъгълника: трите се срещат в една точка", M + 10, y + 19, 12, OK); A, B, C = (M + 22, y + 158), (M + 212, y + 158), (M + 84, y + 40); la, lb, lc = dist(B, C), dist(A, C), dist(A, B); s = la + lb + lc; I = tuple((la * A[k] + lb * B[k] + lc * C[k]) / s for k in (0, 1)); r = dist(I, foot(I, A, B)); poly(cx, (A, B, C), OK, .06, 2.2); cx.new_path(); cx.arc(*I, r, 0, TAU); fill(cx, mix(ENERGY, WHITE, .7), 1, INK, 1.3); [seg(cx, [V, I], VIOLET, 1.8, [6, 4]) for V in (A, B, C)]
    for p, q in ((A, B), (B, C), (C, A)): F = foot(I, p, q); seg(cx, [I, F], BAD, 2.4); rght(cx, F, I, p, 6)
    for V, U, W, c, n in ((A, B, C, BLUE, 1), (B, A, C, ACCENT, 2), (C, A, B, MUTED, 3)): ang(cx, V, U, I, 17, c, n=n); ang(cx, V, I, W, 14, c, n=n)
    dot(cx, *I, 3.6, INK); [T(cx, k, p[0] + dx, p[1] + dy, 12.5, INK, "c") for k, p, dx, dy in (("A", A, -8, 7), ("B", B, 9, 7), ("C", C, 0, -6), ("O", I, 9, -8))]; x = M + 232; T(cx, "O е еднакво далеч", x, y + 72, 11.6); T(cx, "от трите страни.", x, y + 88, 11.6); T(cx, "Стигат две", x, y + 116, 11.6, VIOLET); T(cx, "ъглополовящи: третата", x, y + 131, 10.6, VIOLET); T(cx, "сама минава през O.", x, y + 145, 10.6, VIOLET); y += H + 10
    H = 102; head_box(cx, y, H, "Решена задача: ∢C = 60°. Колко е ∢AOB?", BLUE); T(cx, "α + β = 180° − 60° = 120°", M + 12, y + 42, 13); ml(cx, "{α|2} + {β|2} = 60°", M + 12, y + 67, 13); T(cx, "∢AOB = 180° − 60° = 120°", M + 12, y + 93, 15, OK); y += H
    return y
run("7-math-klett-97-aglopolovyashta", draw)
