# Пищов: Две прави, пресечени с трета — буквите Z, F и П показват кръстни, съответни и прилежащи
from geo import *
assert 64 + 116 == 180
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Две прави, пресечени с трета", "Търси в чертежа трите букви: Z, F и П.") + 4; w = (CW - 16) / 3; H = 218; t = 62
    for i, (L, n, c, r1, r2) in enumerate((("Z", "кръстни", BLUE, "равни", "на кръст, вътре"), ("F", "съответни", OK, "равни", "на едно и също място"), ("П", "прилежащи", ACCENT, "сбор 180°", "от една страна на c"))):
        x = M + i * (w + 8); box(cx, x, y, w, H, c, .05, lw=1.6); T(cx, L, x + 20, y + 34, 28, c, "c"); T(cx, n, x + w - 8, y + 26, 12, c, "r"); P = (x + w / 2 + 12, y + 70); Q = (P[0] - 62 / math.tan(math.radians(t)), P[1] + 62); l = lambda V, a, b: ((V[0] + a, V[1]), (V[0] + b, V[1])); ca, cb = pol(P, t, 24), pol(Q, t + 180, 24)
        G = {"Z": [l(P, -44, 0)[0], P, Q, l(Q, 0, 44)[1]], "F": None, "П": [l(P, 0, 34)[1], P, Q, l(Q, 0, 60)[1]]}[L]; col = mix(c, WHITE, .45)
        if G: seg(cx, G, col, 7)
        else: seg(cx, [Q, pol(P, t + 180, 0), l(P, 0, 34)[1]], col, 7); seg(cx, [Q, l(Q, 0, 56)[1]], col, 7); seg(cx, [Q, cb], col, 7)
        [seg(cx, [(x + 8, V[1]), (x + w - 8, V[1])], INK, 1.8) for V in (P, Q)]; seg(cx, [ca, cb], INK, 1.8); R, S_ = (P[0] + 9, P[1]), (P[0] - 9, P[1]); R2 = (Q[0] + 9, Q[1])
        if L == "Z": ang(cx, P, S_, Q, 15, c, "", bg=.5); ang(cx, Q, R2, P, 15, c, "", bg=.5)
        if L == "F": ang(cx, P, R, cb, 15, c, "", bg=.5); ang(cx, Q, R2, cb, 15, c, "", bg=.5)
        if L == "П": ang(cx, P, R, Q, 13, c, "", bg=.5); ang(cx, Q, R2, P, 15, c, "", 11, 2, bg=.5)
        T(cx, "a", x + 11, P[1] - 5, 11, INK); T(cx, "b", x + 11, Q[1] - 5, 11, INK); T(cx, "c", ca[0] + 7, ca[1] + 6, 11, INK); T(cx, r1, x + w / 2, y + 182, 15, c, "c"); T(cx, "значи a ∥ b", x + w / 2, y + 199, 11, INK, "c"); T(cx, r2, x + w / 2, y + 212, 8.6, MUTED, "c")
    y += H + 10; H = 78; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Признак: стига една двойка", M + 10, y + 19, 12, VIOLET); para(cx, "Не е нужно да проверяваш всички 8 ъгъла. Намери една двойка, която излиза, и правите са успоредни.", M + 10, y + 38, 205, 10.2); x = M + 236; seg(cx, [(x, y + 20), (x + 124, y + 20)], INK, 2); seg(cx, [(x, y + 58), (x + 124, y + 58)], INK, 2); seg(cx, [(x + 22, y + 8), (x + 22, y + 70)], VIOLET, 2); [rght(cx, (x + 22, q), (x + 90, q), (x + 22, q - 9), 9, VIOLET, 1.5) for q in (y + 20, y + 58)]; T(cx, "a ⊥ c и b ⊥ c", x + 118, y + 35, 9.5, INK, "r"); T(cx, "значи a ∥ b", x + 118, y + 48, 9.5, VIOLET, "r"); y += H + 10
    H = 128; head_box(cx, y, H, "Решена задача: успоредни ли са a и b?", OK); P = (M + 82, y + 54); Q = (P[0] - 44 / math.tan(math.radians(t + 2)), P[1] + 44); [seg(cx, [(M + 14, V[1]), (M + 150, V[1])], INK, 2) for V in (P, Q)]; seg(cx, [pol(P, t + 2, 28), pol(Q, t + 182, 26)], INK, 2)
    ang(cx, P, (P[0] - 9, P[1]), pol(P, t + 2, 9), 15, ACCENT, "116°", 11.5); ang(cx, Q, (Q[0] + 9, Q[1]), P, 17, BLUE, "64°", 11.5, k=1.75); ang(cx, P, (P[0] - 9, P[1]), Q, 14, BLUE, "?", 12, 2); T(cx, "a", M + 144, P[1] - 6, 12); T(cx, "b", M + 144, Q[1] - 6, 12)
    for i, s in enumerate(("1. „?“ е съседен на 116°:", "    180° − 116° = 64°", "2. „?“ и 64° са кръстни (Z).", "3. Равни са, значи a ∥ b.")): T(cx, s, M + 172, y + 43 + i * 23, 12, OK if i == 3 else INK)
    y += H + 10; return warn(cx, y, "Не са ли успоредни правите, кръстните ъгли пак ги има, но не са равни.")
run("7-math-klett-64-priznak", draw)
