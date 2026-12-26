# Пищов: Вегетативни органи — цялото растение с трите органа; стъблата; жилкуване; прости/сложни
from bio import *
def draw(cx):
    y = title(cx, "БИОЛОГИЯ", "Вегетативни органи", "Корен, стъбло и лист: хранят и крепят растението.") + 4; H = 214; gy = y + 142; cx.new_path(); rrect(cx, M, y, CW, H, 8); cx.save(); cx.clip(); cx.set_source_rgb(.92, .97, 1); cx.paint(); cx.rectangle(M, gy, CW, H); cx.set_source_rgb(.80, .68, .52); cx.fill(); cx.restore(); box(cx, M, y, CW, H, INK, 0, lw=1.2); X = M + CW / 2; S(cx, [(X, gy), (X + 2, gy - 50), (X - 1, y + 28)], None, False, GR2, 5)
    [leaf(cx, X, y + b, L, a) for a, b, L in ((155, 114, 60), (25, 100, 60), (150, 74, 48), (32, 62, 44), (128, 40, 26), (56, 40, 26))]; leaf(cx, X - 1, y + 30, 14, 90, (.60, .80, .40), .34, False); S(cx, [(X, gy), (X + 2, gy + 30), (X - 2, gy + 64)], None, False, (.94, .86, .70), 5)
    for k in range(6): s = 1 if k % 2 else -1; q = gy + 8 + k * 9; S(cx, [(X, q), (X + s * 22, q + 6), (X + s * (46 - k * 4), q + 14)], None, False, (.94, .86, .70), 2.4); [seg(cx, [(X + s * (18 + j * 6), q + 5 + j * 1.6), (X + s * (18 + j * 6), q + 11 + j * 1.6)], (.96, .90, .78), .9) for j in range(4)]
    T(cx, "ЛИСТ", M + 10, y + 32, 14, GR2); L_(cx, ("фотосинтеза,", "дишане, отделяне,", "изпарява вода:", "транспирация"), M + 10, y + 47, 13, 10); T(cx, "СТЪБЛО", M + CW - 10, y + 32, 14, OK, "r"); L_(cx, ("свързва всички", "органи; расте с", "върхова пъпка"), M + CW - 10, y + 47, 13, 10, INK, "r"); pt(cx, "пъпка", X + 22, y + 15, X + 2, y + 20, OK); T(cx, "КОРЕН", M + 10, gy + 20, 14, (.42, .24, .06)); L_(cx, ("прикрепва, всмуква", "вода и минерални", "соли"), M + 10, gy + 34, 13, 10); arrow(cx, X + 70, gy + 52, X + 40, gy + 40, BLUE, 2, None, 6); T(cx, "вода + соли", X + 76, gy + 58, 10.6, BLUE); y += H + 9
    H = 108; box(cx, M, y, CW, H, OK, .05, lw=1.6); T(cx, "Стъбла", M + 10, y + 19, 12.2, OK); b = y + 82; W_ = (.72, .54, .36)
    for i, n in enumerate(("изправено", "пълзящо", "увивно", "катерливо")):
        X = M + 50 + i * 92
        if i == 0: seg(cx, [(X, b), (X, b - 50)], GR2, 3); [leaf(cx, X, b - 12 - k * 11, 17, 30 if k % 2 else 150) for k in range(4)]
        if i == 1: S(cx, [(X - 36, b - 2), (X - 10, b - 5), (X + 14, b - 2), (X + 36, b - 5)], None, False, GR2, 3); [leaf(cx, X - 28 + k * 18, b - 3, 16, 100 - k * 12) for k in range(4)]
        if i == 2: seg(cx, [(X, b), (X, b - 58)], W_, 6); S(cx, [(X + 7 * math.sin(k * 1.1), b - k * 4) for k in range(14)], None, False, GR2, 2.4); [leaf(cx, X + (7 if k % 2 else -7), b - 14 - k * 12, 14, 20 if k % 2 else 160) for k in range(4)]
        if i == 3: area(cx, (X + 8, b - 58, 14, 58), W_, None, .3, 1); S(cx, [(X - 6, b), (X - 2, b - 24), (X + 2, b - 52)], None, False, GR2, 2.6); [S(cx, [(X - 3 + k * 1.4, b - 14 - k * 13), (X + 3, b - 18 - k * 13), (X + 9, b - 15 - k * 13)], None, False, GR2, 1.2) for k in range(3)]; [leaf(cx, X - 3, b - 12 - k * 14, 17, 155) for k in range(3)]
        T(cx, n, X, y + 100, 10.8, INK, "c")
    y += H + 9; H = 142; box(cx, M, y, CW, H, GR2, .05, lw=1.6); T(cx, "Листът отблизо", M + 10, y + 19, 12.2, GR2); names = ("мрежовидно", "успоредно", "дъговидно")
    for i in range(3):
        X, Q = M + 40 + i * 70, y + 104; hw = (22, 9, 17)[i]; P = [(X, Q)] + [(X + hw * math.sin(math.pi * k / 8), Q - 72 * k / 8) for k in range(1, 8)] + [(X, Q - 72)] + [(X - hw * math.sin(math.pi * k / 8), Q - 72 * k / 8) for k in range(7, 0, -1)]; S(cx, P, (.60, .80, .46), t=.95); V = (.18, .38, .16)
        if i == 0: seg(cx, [(X, Q + 9), (X, Q - 66)], V, 1.6); [seg(cx, [(X, Q - 10 - k * 11), (X + s * (15 - abs(k - 2) * 2), Q - 20 - k * 11)], V, 1) for k in range(5) for s in (-1, 1)]; [seg(cx, [(X + s * 8, Q - 15 - k * 11), (X + s * 9, Q - 26 - k * 11)], V, .7) for k in range(4) for s in (-1, 1)]
        if i == 1: [S(cx, [(X + d * .5, Q - 4), (X + d, Q - 36), (X + d * .5, Q - 66)], None, False, V, 1) for d in (-6, -3, 0, 3, 6)]; seg(cx, [(X, Q), (X, Q + 9)], V, 1.6)
        if i == 2: [S(cx, [(X, Q - 2), (X + d, Q - 36), (X, Q - 68)], None, False, V, 1.1) for d in (-12, -6, 0, 6, 12)]; seg(cx, [(X, Q), (X, Q + 9)], V, 1.6)
        T(cx, names[i], X, y + 128, 9.8, INK, "c")
    X = M + 246; leaf(cx, X + 8, y + 98, 52, 80, GR, .34); T(cx, "прост", X + 12, y + 114, 10.4, INK, "c"); X = M + 324; seg(cx, [(X, y + 100), (X, y + 48)], GR2, 1.8); [leaf(cx, X, y + 88 - k * 13, 24, 20 if s > 0 else 160, GR, .26) for k in range(3) for s in (-1, 1)]; leaf(cx, X, y + 50, 22, 90, GR, .26); T(cx, "сложен", X, y + 114, 10.4, INK, "c"); T(cx, "петура + дръжка; без дръжка: приседнал", M + CW - 10, y + 19, 9.4, MUTED, "r"); return y + H
run("7-biologia-vegetativni-organi", draw)
