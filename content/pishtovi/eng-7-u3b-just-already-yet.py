# Пищов: just / already / yet — пътят на колета; къде сяда думата; реакции с лица
from eng import *
def draw(cx):
    y = ttl(cx, "just, already, yet", "Къде е подаръкът ми?"); H = 186; w = (CW - 14) / 3
    for i, (n, b, c, e, t) in enumerate((("JUST", "току-що", OK, ("I've *just* made it.",), "Току-що го направих."), ("ALREADY", "вече (по-рано)", BLUE, ("They've *already*", "sent the book."), "Вече пратиха книгата."), ("YET", "още не / вече?", BAD, ("It hasn't", "arrived *yet*."), "Още не е пристигнал."))):
        x = M + i * (w + 7); hd(cx, y, H, None, c, .07, x=x, w=w); T(cx, n, x + w / 2, y + 26, 17, c, "c"); T(cx, b, x + w / 2, y + 41, 10.4, MUTED, "c"); q = (x + w / 2, y + 104)
        if i == 0: gift(cx, q[0], q[1], 1.3, OK); [seg(cx, [pol((q[0], q[1] - 18), a, 34), pol((q[0], q[1] - 18), a, 43)], ENERGY, 2.6) for a in (20, 50, 130, 160)]
        if i == 1: area(cx, (q[0] - 38, q[1] - 34, 44, 28), BLUE, None, .1, 1.3); area(cx, [(q[0] + 6, q[1] - 26), (q[0] + 22, q[1] - 26), (q[0] + 30, q[1] - 16), (q[0] + 30, q[1] - 6), (q[0] + 6, q[1] - 6)], SKY_, None, 0, 1.3); [dot(cx, q[0] + d, q[1] - 4, 6, INK) or dot(cx, q[0] + d, q[1] - 4, 2.6, WHITE) for d in (-24, 18)]; [seg(cx, [(q[0] - 56, q[1] - 28 + k * 8), (q[0] - 44, q[1] - 28 + k * 8)], MUTED, 1.6) for k in range(3)]; gift(cx, q[0] - 16, q[1] - 10, .62)
        if i == 2: man(cx, q[0] - 22, q[1], 48, ACCENT); clk(cx, q[0] + 22, q[1] - 24, 17, 4, 0, BAD)
        [R(cx, s, x + w / 2, y + 129 + k * 15 + (8 if len(e) == 1 else 0), 11.4, c, "c") for k, s in enumerate(e)]; T(cx, t, x + w / 2, y + 170, 9.4, MUTED, "c")
    y += H + 9; H = 112; hd(cx, y, H, "Къде сяда думата?", VIOLET); q = blocks(cx, M + 12, y + 30, (("They", BLUE), ("have", RED)), 12); blocks(cx, blocks(cx, q, y + 26, (("just / already", OK),), 12.4, 32), y + 30, (("sent", RED), ("it.", MUTED)), 12); T(cx, "в СРЕДАТА", M + CW - 14, y + 47, 11.4, OK, "r"); blocks(cx, blocks(cx, M + 12, y + 72, (("Have", RED), ("you", BLUE), ("bought", RED), ("it", MUTED)), 12), y + 68, (("yet?", BAD),), 12.4, 32); T(cx, "в КРАЯ: ? и −", M + CW - 14, y + 89, 11.4, BAD, "r"); y += H + 9
    H = 116; hd(cx, y, H, "Как реагираш на новина", ACCENT)
    for i, (m, a, b, t, c) in enumerate(((1, "That's great!", "How amazing!", "радост", OK), (2, "No way!", "You're joking!", "изненада", BLUE), (-1, "What a pity!", "That's a shame!", "жалко", MUTED), (2, "What a", "nightmare!", "ужас", BAD))): x = M + 48 + i * 93; smile(cx, x, y + 46, 16, m, ENERGY if i < 2 else (.74, .82, .92) if i == 2 else (.96, .62, .52)); T(cx, a, x, y + 79, 10.6, c, "c"); T(cx, b, x, y + 92, 10.6, c, "c"); T(cx, t, x, y + 106, 9.6, MUTED, "c")
    y += H + 9; return flow(cx, y, (("bracelet", "гривна"), ("purse", "портмоне"), ("luckily", "за късмет"), ("unfortunately", "за жалост")), BLUE)
run("eng-7-u3b-just-already-yet", draw)
