# Пищов: Многообразие на голосеменните — планината с поясите; смърч срещу ела; четирите семейства у нас
from bio2 import *
def draw(cx):
    y = title(cx, "БИОЛОГИЯ", "Иглолистните у нас", "Кой кой е в планинската гора.") + 4; H = 144; cx.save(); cx.new_path(); rrect(cx, M, y, CW, H, 8); cx.clip(); cx.set_source_rgb(.88, .95, 1); cx.paint(); S(cx, [(M - 20, y + H + 10), (M + 40, y + 104), (M + 120, y + 60), (M + 176, y + 16), (M + 236, y + 58), (M + 320, y + 108), (M + CW + 20, y + H + 10)], (.72, .80, .62), t=.8); S(cx, [(M + 150, y + 34), (M + 176, y + 16), (M + 204, y + 34), (M + 188, y + 30), (M + 176, y + 38), (M + 164, y + 30)], WHITE, t=.6, lw=.8)
    seg(cx, [(M, y + 86), (M + CW, y + 86)], BAD, 1.4, [5, 4]); [spruce(cx, M + 124 + i * 17, y + 82 - 14 * math.sin(math.pi * i / 6), 24) for i in range(7)]; [tree(cx, M + 74 + i * 24, y + 126 - (i % 2) * 6, 28, (.62, .70, .28)) for i in range(8)]; cx.restore(); box(cx, M, y, CW, H, INK, 0, lw=1.2); T(cx, "1000 m", M + 8, y + 81, 11, BAD); T(cx, "над тях: иглолистни", M + 8, y + 24, 11.4, GR2); T(cx, "дъбови и букови гори", M + 8, y + 138, 11.4, (.36, .40, .06)); T(cx, "ниско садим", M + CW - 8, y + 110, 9.8, INK, "r"); T(cx, "бял и черен бор", M + CW - 8, y + 123, 9.8, INK, "r"); y += H + 9
    H = 174; w = (CW - 9) / 2
    for i, (n, c, a, b, d) in enumerate((("Смърч", GR2, "четириръбести", "УВИСНАЛИ", "падат цели"), ("Ела", BLUE, "плоски, 2 бели ивици", "ИЗПРАВЕНИ", "разпадат се на дървото"))):
        x = M + i * (w + 9); box(cx, x, y, w, H, c, .05, lw=1.8); T(cx, n, x + 10, y + 22, 16, c); X, Q = x + w / 2, y + 66; S(cx, [(X - 70, Q - 8), (X, Q - 2), (X + 72, Q - 10)], None, False, BR, 4)
        for k in range(23):
            p = (X - 66 + k * 6, Q - 8 + 6 * math.sin(math.pi * k / 22))
            if i == 0: [seg(cx, [p, (p[0] + 5, p[1] + s * 11)], GR2, 1.7) for s in (-1, 1)]
            else: [seg(cx, [p, (p[0] + 2, p[1] + s * 11)], GR, 3.4) for s in (-1, 1)]; seg(cx, [(p[0] + .6, p[1] + 3), (p[0] + 1.8, p[1] + 10)], WHITE, .9)
        [cone(cx, X + d_, Q + (29 if i == 0 else -30), 16, 42, (.72, .46, .26) if i == 0 else (.44, .56, .40), i == 0) for d_ in (-34, 26)]
        T(cx, "игли:", x + 10, y + 128, 9.8, MUTED); T(cx, a, x + 40, y + 128, 11); T(cx, "шишарки:", x + 10, y + 146, 9.8, MUTED); T(cx, b, x + 62, y + 146, 11.4, c); T(cx, d, x + 62, y + 161, 9.2)
    y += H + 9; H = 118; box(cx, M, y, CW, H, VIOLET, .04, lw=1.6); T(cx, "Четири семейства у нас", M + 10, y + 19, 12.4, VIOLET)
    for i, (n, a, b) in enumerate((("Борови", "бор, смърч,", "ела"), ("Кипарисови", "хвойна,", "кипарис"), ("Тисови", "тис:", "рядък"), ("Ефедрови", "катерлива", "ефедра: рядка"))):
        X = M + 48 + i * 93; Q = y + 72
        if i == 0: pine(cx, X, Q, 44)
        if i == 1: S(cx, [(X, Q - 46), (X + 10, Q - 22), (X + 7, Q - 3), (X - 7, Q - 3), (X - 10, Q - 22)], GR2, t=.9); seg(cx, [(X, Q - 3), (X, Q + 2)], BR, 3)
        if i == 2: S(cx, [(X - 26, Q - 18), (X + 26, Q - 26)], None, False, BR, 2.4); [seg(cx, [(X - 24 + k * 5, Q - 18 - k * .8), (X - 22 + k * 5, Q - 18 - k * .8 + s * 10)], GR2, 2.4) for k in range(10) for s in (-1, 1)]; [dot(cx, X + a_, Q - 7, 5.6, INK) or dot(cx, X + a_, Q - 7, 4.6, BAD) for a_ in (-10, 12)]
        if i == 3: [S(cx, [(X + d, Q), (X + d * 1.6, Q - 20), (X + d * 1.3, Q - 42)], None, False, GR, 2.2) for d in (-12, -5, 3, 11)]; [dot(cx, X + a_, Q + b_, 3.6, BAD) for a_, b_ in ((-14, -26), (4, -30), (14, -18))]
        T(cx, n, X, y + 86, 11.6, VIOLET, "c"); T(cx, a, X, y + 99, 9.8, INK, "c"); T(cx, b, X, y + 111, 9.8, INK, "c")
    y += H + 9; H = 28; box(cx, M, y, CW, H, OK, .07, lw=1.4); T(cx, "Дървесината: строеж, мебели, хартия.  Голямата руска гора: ТАЙГА.", M + 10, y + 18.5, 10.4); return y + H
run("7-biologia-mnogoobrazie-golosemenni", draw)
