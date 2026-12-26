# Пищов: Колониални — от една клетка към волвокс с точните бройки; трите вида връзка; двете дървета
from bio import *
def ch(cx, x, y, r, a=90, col=(.52, .76, .40)): [S(cx, [pol((x, y), a + s * 14, r), pol((x, y), a + s * 34, r * 1.7), pol((x, y), a + s * 24, r * 2.3)], None, False, INK, .9) for s in (-1, 1)]; dot(cx, x, y, r + 1, INK); dot(cx, x, y, r, col); r > 4 and dot(cx, x + r * .3, y, r * .32, NUC)
def draw(cx):
    y = title(cx, "БИОЛОГИЯ", "Колониални организми", "Заедно е по-лесно: мостът към многоклетъчните.") + 4; H = 176; box(cx, M, y, CW, H, INK, .02); Y = y + 74
    ch(cx, M + 32, Y, 10); n = 0
    for i in range(4):
        for j in range(4): ch(cx, M + 88 + i * 13, Y - 20 + j * 13, 4.6, 45 + 90 * ((i > 1) + 0) if False else (135 if i < 2 else 45) if j < 2 else (225 if i < 2 else 315)); n += 1
    assert n == 16; X = M + 204; E(cx, X, Y, 34, 38, (.88, .95, .98), 0, MUTED, 1); m = 0
    for k, (cnt, r, dy) in enumerate(((4, 14, -28), (8, 26, -14), (8, 29, 0), (8, 26, 14), (4, 14, 28))):
        for i in range(cnt): a = TAU * (i + .5 * (k % 2)) / cnt; dot(cx, X + r * math.cos(a), Y + dy + 4 * math.sin(a), 3.9, INK); dot(cx, X + r * math.cos(a), Y + dy + 4 * math.sin(a), 3, (.52, .76, .40)); m += 1
    assert m == 32; X = M + 316; dot(cx, X, Y, 51, INK); dot(cx, X, Y, 49.6, (.86, .95, .90)); [dot(cx, X + 47 * math.sqrt((i + .5) / 240) * math.cos(i * 2.39996), Y + 47 * math.sqrt((i + .5) / 240) * math.sin(i * 2.39996), 1.5, GR2) for i in range(240)]; [dot(cx, X + a, Y + b, r + 1, INK) or dot(cx, X + a, Y + b, r, (.40, .66, .30)) for a, b, r in ((-16, 8, 10), (14, -10, 9), (12, 20, 8))]
    for X, a, b, c in ((M + 36, "хламидомонас", "1 клетка", INK), (M + 108, "гониум", "16 клетки", BLUE), (M + 204, "еудорина", "32 клетки", VIOLET), (M + 316, "волвокс", "много: два вида", OK)): T(cx, a, X, y + 144, 11 if X > M + 40 else 8.4, c, "c"); T(cx, b, X, y + 159, 10, INK, "c")
    T(cx, "все по-сложно →", M + CW - 12, y + 16, 9.4, MUTED, "r"); y += H + 9; H = 86; box(cx, M, y, CW, H, OK, .06, lw=1.7); T(cx, "Волвоксът вече си дели работата", M + 10, y + 19, 12.4, OK); dot(cx, M + 24, y + 42, 4, GR2); T(cx, "вегетативни клетки: хранят и движат колонията", M + 40, y + 46, 11); dot(cx, M + 24, y + 66, 9, INK); dot(cx, M + 24, y + 66, 8, (.40, .66, .30)); T(cx, "размножителни клетки: правят нови колонии", M + 40, y + 70, 11); y += H + 9
    H = 134; box(cx, M, y, CW, H, BLUE, .04, lw=1.6); T(cx, "Три начина да са заедно", M + 10, y + 19, 12.4, BLUE)
    for i, (a, b) in enumerate((("обща пихтия", "слабо свързани"), ("общо „стъбълце“", "като букет"), ("мостчета", "работят съвместно"))):
        X, Q = M + 64 + i * 123, y + 62
        if i == 0: S(cx, blob((X, Q), 32, 9, .10, 2, 1.3, .9), (.86, .94, .98), t=1, lw=1); [ch(cx, X + p, Q + q, 6, 90) for p, q in ((-20, 4), (0, 12), (20, 2), (0, -6))]
        if i == 1:
            for p, q in ((-26, -14), (-9, -22), (9, -22), (26, -14)): S(cx, [(X, Q + 32), (X + p * .3, Q + 10), (X + p, Q + q)], None, False, BR, 1.8); E(cx, X + p, Q + q, 6.4, 8, (.98, .80, .56))
        if i == 2: P = [(X + 32 * math.cos(TAU * k / 7), Q + 24 * math.sin(TAU * k / 7)) for k in range(7)]; [seg(cx, [P[k], P[(k + 1) % 7]], GR2, 2.6) for k in range(7)]; [dot(cx, *p, 7.4, INK) or dot(cx, *p, 6.4, (.52, .76, .40)) for p in P]
        T(cx, a, X, y + 111, 12, BLUE, "c"); T(cx, b, X, y + 125, 10, MUTED, "c")
    y += H + 9; H = 66; box(cx, M, y, CW, H, VIOLET, .06, lw=1.7); T(cx, "Откъде идват многоклетъчните", M + 10, y + 18, 11.6, VIOLET); [(T(cx, a, M + 12, y + 37 + i * 18, 11.2), arrow(cx, M + 196, y + 33 + i * 18, M + 222, y + 33 + i * 18, c, 2, None, 7), T(cx, b, M + 232, y + 37 + i * 18, 12, c)) for i, (a, b, c) in enumerate((("растителни камшичести", "растения", GR2), ("животински камшичести", "животни", BAD)))]; return y + H
run("7-biologia-kolonialni-organizmi", draw)
