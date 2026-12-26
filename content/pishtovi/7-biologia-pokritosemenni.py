# Пищов: Покритосеменни — от плодник към плод (череша); двойното оплождане; двусемеделни срещу едносемеделни
from bio2 import *
def draw(cx):
    y = title(cx, "БИОЛОГИЯ", "Цветни растения", "Най-голямата група. Само те имат истински плодове.") + 4; H = 122; box(cx, M, y, CW, H, BAD, .04, lw=1.7); T(cx, "От цвят до плод", M + 10, y + 19, 12.6, BAD); Q = y + 64
    for i, X in enumerate((M + 50, M + 172, M + 306)):
        if i == 0: [E(cx, *pol((X, Q), 90 + k * 72, 17), 12, 9, (1, .84, .90), 90 + k * 72) for k in range(5)]; dot(cx, X, Q, 6, INK); dot(cx, X, Q, 5, (.60, .78, .36)); [dot(cx, *pol((X, Q), 54 + k * 72, 13), 2.4, (.86, .62, .04)) for k in range(5)]
        if i == 1: S(cx, [(X - 4, Q - 34), (X - 4, Q - 8), (X - 17, Q + 8), (X, Q + 26), (X + 17, Q + 8), (X + 4, Q - 8), (X + 4, Q - 34)], (.66, .82, .48), t=.8); E(cx, X, Q + 9, 7, 8, WHITE); [dot(cx, X + d, Q - 36, 2.4, (.86, .62, .04)) for d in (-4, 1, 5)]
        if i == 2: S(cx, [(X + 1, Q - 14), (X + 5, Q - 30), (X + 16, Q - 40)], None, False, GR2, 2.4); dot(cx, X, Q + 4, 21, INK); dot(cx, X, Q + 4, 19.6, BAD); dot(cx, X, Q + 4, 9, INK); dot(cx, X, Q + 4, 7.8, (.86, .70, .46))
        i < 2 and arrow(cx, X + 36, Q, X + 78, Q, INK, 2, None, 8)
    T(cx, "опрашване", M + 111, Q - 9, 9.8, INK, "c"); T(cx, "оплождане", M + 232, Q - 9, 9.8, INK, "c"); T(cx, "семепъпката", M + 200, y + 42, 0.1, WHITE) if False else None; T(cx, "цвят", M + 50, y + 108, 11, INK, "c"); T(cx, "плодник със семепъпка", M + 172, y + 108, 10.4, GR2, "c"); T(cx, "плод със семе", M + 306, y + 108, 11, BAD, "c"); y += H + 9
    H = 100; box(cx, M, y, CW, H, VIOLET, .05, lw=1.7); T(cx, "Двойно оплождане: два спермия, две работи", M + 10, y + 19, 12.4, VIOLET)
    for i, (a, b, c, d) in enumerate((("яйцеклетка", "зигота", "ЗАРОДИШ", GR2), ("централна клетка", "", "ХРАНА за него", (.66, .48, 0)))): q = y + 44 + i * 32; S(cx, [(M + 20, q), (M + 28, q - 5), (M + 36, q)], None, False, BLUE, 0.1) if False else None; dot(cx, M + 22, q - 4, 5, INK); dot(cx, M + 22, q - 4, 4, BLUE); T(cx, "+", M + 34, q, 13); dot(cx, M + 56, q - 4, 9, INK); dot(cx, M + 56, q - 4, 7.8, (1, .82, .86) if i == 0 else (1, .92, .66)); T(cx, a, M + 72, q, 11); arrow(cx, M + 182, q - 4, M + 208, q - 4, INK, 1.8, None, 7); T(cx, (b + ", после " if b else "") + c, M + 216, q, 11.4, d)
    y += H + 9; H = 206; box(cx, M, y, CW, H, INK, .02); a, b = M + 148, M + 296; T(cx, "ДВУсемеделни", a, y + 19, 12.2, GR2, "c"); T(cx, "ЕДНОсемеделни", b, y + 19, 12.2, ACCENT, "c"); R = ("семе", "корен", "лист", "стъбло", "цвят")
    for i, n in enumerate(R):
        q = y + 44 + i * 36; seg(cx, [(M + 8, q - 18), (M + CW - 8, q - 18)], mix(INK, WHITE, .8), .8); T(cx, n, M + 12, q + 4, 11.4, MUTED); da, db = a - 34, b - 34
        if i == 0: [E(cx, da + s * 6, q, 6, 11, (.90, .80, .58)) for s in (-1, 1)]; E(cx, db, q, 8, 12, ENERGY)
        if i == 1: seg(cx, [(da, q - 14), (da, q + 14)], BR, 3); [seg(cx, [(da, q - 8 + k * 6), (da + s * 11, q - 3 + k * 6)], BR, 1.2) for k in range(4) for s in (-1, 1)]; [S(cx, [(db, q - 14), (db + d * 7, q), (db + d * 11, q + 14)], None, False, BR, 1.6) for d in (-1.2, -.6, 0, .6, 1.2)]
        if i == 2: leaf(cx, da, q + 15, 31, 90, (.60, .80, .46), .36, False); seg(cx, [(da, q + 15), (da, q - 12)], GR2, 1.2); [seg(cx, [(da, q + 9 - k * 6), (da + s * 7, q + 4 - k * 6)], GR2, .9) for k in range(3) for s in (-1, 1)]; leaf(cx, db, q + 15, 31, 90, (.60, .80, .46), .24, False); [seg(cx, [(db + d, q + 9), (db + d * .7, q - 9)], GR2, .8) for d in (-3, 0, 3)]
        if i == 3: r = random.Random(7); [(dot(cx, X, q, 15.6, INK), dot(cx, X, q, 14.4, (.90, .95, .84))) for X in (da, db)]; [dot(cx, *pol((da, q), k * 45, 10), 2.5, BAD) for k in range(8)]; [dot(cx, db + u * math.cos(v), q + u * math.sin(v), 2.2, BAD) for u, v in [(12 * math.sqrt((k + .5) / 13), k * 2.4) for k in range(13)]]
        if i == 4: [E(cx, *pol((da, q), 90 + k * 72, 9), 7, 5, (1, .72, .82), 90 + k * 72, INK, 1) for k in range(5)]; dot(cx, da, q, 4, ENERGY); [E(cx, *pol((db, q), 90 + k * 120, 9), 8, 5.4, (.72, .62, .94), 90 + k * 120, INK, 1) for k in range(3)]; dot(cx, db, q, 4, ENERGY)
        t = (("два семедела", "един семедел"), ("осев", "брадест"), ("мрежовиден", "успореден"), ("в пръстен", "пръснати"), ("по 4 или 5", "по 3"))[i]; T(cx, t[0], da + 24, q + 4, 10.8); T(cx, t[1], db + 24, q + 4, 10.8)
    y += H + 9; H = 28; box(cx, M, y, CW, H, OK, .07, lw=1.4); T(cx, "Ярък цвят, нектар и аромат = покана за насекомите опрашители.", M + 10, y + 18.5, 10.8); return y + H
run("7-biologia-pokritosemenni", draw)
