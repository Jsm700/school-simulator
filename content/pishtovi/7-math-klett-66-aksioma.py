# Пищов: Аксиома за успоредните — през A минават безброй прави, само една не среща a; „да допуснем противното“ като задънена улица
from geo import *
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Аксиома за успоредните прави", "През точка извън права: само една успоредна.") + 4; H = 164; box(cx, M, y, CW, H, INK, .02); A = (M + 150, y + 56); ly = y + 126
    cx.save(); cx.rectangle(M + 4, y + 4, CW - 8, H - 8); cx.clip()
    for d in (-68, -44, -28, -17, 17, 28, 44, 68):
        a = math.radians(d); xx = A[0] + (ly - A[1]) / math.tan(-a) if d else 0; seg(cx, [pol(A, d, 400), pol(A, d + 180, 400)], (.72, .74, .80), 1.2, [5, 4]); M + 8 < xx < M + CW - 8 and dot(cx, xx, ly, 3.4, BAD)
    cx.restore(); seg(cx, [(M + 10, ly), (M + CW - 10, ly)], INK, 2.4); seg(cx, [(M + 10, A[1]), (M + CW - 10, A[1])], OK, 3); pt(cx, A, "A", 0, -10, 15, INK, 4); lab(cx, "a", M + CW - 22, ly - 10, 14); lab(cx, "b ∥ a", M + CW - 34, A[1] - 11, 14, OK); lab(cx, "всички останали я срещат някъде", M + CW / 2, ly + 23, 11, BAD); y += H + 10
    w = (CW - 10) / 2; H = 72
    for i, (t, c, a, b) in enumerate((("Аксиома", BLUE, "приема се без доказателство", "очевидната основа"), ("Теорема", VIOLET, "доказва се с разсъждения", "стъпва на аксиомите"))): x = M + i * (w + 10); box(cx, x, y, w, H, c, .06, lw=1.4); T(cx, t, x + w / 2, y + 24, 15, c, "c"); T(cx, a, x + w / 2, y + 43, 10, INK, "c"); T(cx, b, x + w / 2, y + 59, 10, MUTED, "c")
    y += H + 10; H = 96
    for i, (t, c) in enumerate((("Следствие 1", OK), ("Следствие 2", ACCENT))):
        x = M + i * (w + 10); box(cx, x, y, w, H, c, .05, lw=1.4); T(cx, t, x + 10, y + 17, 11, c); q = y + 32
        if i == 0: [(seg(cx, [(x + 14, q + k * 13), (x + w - 34, q + k * 13)], k == 1 and OK or INK, 2), T(cx, s, x + w - 22, q + 4 + k * 13, 12, k == 1 and OK or INK, "c")) for k, s in enumerate("acb")]; T(cx, "a ∥ c и b ∥ c,", x + 14, y + 76, 11); T(cx, "значи a ∥ b", x + 14, y + 90, 11, c)
        else: [(seg(cx, [(x + 14, q + k * 20), (x + w - 34, q + k * 20)], INK, 2), T(cx, s, x + w - 22, q + 4 + k * 20, 12, INK, "c")) for k, s in enumerate("ab")]; seg(cx, [(x + 90, y + 20), (x + 58, y + 64)], ACCENT, 2.2); [dot(cx, x + 90 - (k - y - 20) * 32 / 44, k, 3.2, BAD) for k in (q, q + 20)]; T(cx, "a ∥ b: пресечеш ли a,", x + 14, y + 76, 11); T(cx, "пресичаш и b", x + 14, y + 90, 11, c)
    y += H + 10; H = 128; head_box(cx, y, H, "Доказателство „от противното“ (за следствие 1)", BAD, z=11.5); L = (("Допускам, че", "a и b не са успоредни"), ("Тогава", "се пресичат в точка P"), ("През P има", "2 успоредни на c"), ("Невъзможно!", "аксиомата дава 1, значи a ∥ b"))
    for i, (a, b) in enumerate(L):
        bx = M + 10 + (i % 2) * 182; by = y + 28 + (i // 2) * 48; c = BAD if i == 3 else INK; box(cx, bx, by, 170, 38, c, .1 if i == 3 else .03, 7); T(cx, a, bx + 85, by + 16, 10.4, c, "c"); T(cx, b, bx + 85, by + 30, 10.8, c, "c")
    arrow(cx, M + 181, y + 47, M + 191, y + 47, INK, 1.8, None, 6); arrow(cx, M + 181, y + 95, M + 191, y + 95, INK, 1.8, None, 6); seg(cx, [(M + 277, y + 66), (M + 277, y + 71), (M + 95, y + 71)], INK, 1.8); arrow(cx, M + 95, y + 71, M + 95, y + 76, INK, 1.8, None, 5); return y + H
run("7-math-klett-66-aksioma", draw)
