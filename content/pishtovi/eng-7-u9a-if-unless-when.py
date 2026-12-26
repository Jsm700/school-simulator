# Пищов: if / unless / when / as soon as — парти с изненада: четири врати; сегашно след всички; представки
from eng import *
def draw(cx):
    y = ttl(cx, "If she's here, we'll invite her", "Партито изненада и четири малки думи.", 19); h = 119
    for i, (n, b, c, L, t) in enumerate((("IF", "може да стане, може и не", ACCENT, ("I'll call you *if*", "I*'m* late."), "Ще звънна, ако закъснея."), ("WHEN", "сигурно ще стане", OK, ("I'll call you *when*", "I *get* home."), "Ще звънна, като се прибера."), ("UNLESS", "освен ако НЕ", BAD, ("He'll be here at four", "*unless* he *gets* lost."), "Ще дойде, освен ако не се изгуби."), ("AS SOON AS", "веднага щом", BLUE, ("He'll see it *as soon as*", "he *walks* in."), "Ще я види веднага щом влезе."))):
        x = (M, X2)[i % 2]; yy = y + (i // 2) * (h + 8); hd(cx, yy, h, None, c, .07, x=x, w=W2); T(cx, n, x + 10, yy + 24, 16, c); T(cx, b, x + 10, yy + 39, 9.8, MUTED); [R(cx, s, x + 10, yy + 70 + k * 15, 11.8, c) for k, s in enumerate(L)]; T(cx, t, x + 10, yy + 107, 9.6, MUTED); q = (x + W2 - 28, yy + 32)
        if i == 0: T(cx, "?", q[0], q[1] + 12, 36, c, "c")
        if i == 1: house(cx, q[0] - 14, q[1] - 6, 28, 24, c)
        if i == 2: S(cx, [(q[0] - 16, q[1] + 18), (q[0] - 4, q[1] + 4), (q[0] - 14, q[1] - 6), (q[0] + 4, q[1] - 14), (q[0] + 14, q[1] - 2), (q[0] + 4, q[1] + 8), (q[0] + 16, q[1] + 18)], None, False, c, 2.6)
        if i == 3: S(cx, [(q[0] + 6, q[1] - 20), (q[0] - 10, q[1] + 3), (q[0] + 1, q[1] + 2), (q[0] - 5, q[1] + 22), (q[0] + 12, q[1] - 5), (q[0] + 2, q[1] - 4), (q[0] + 12, q[1] - 20)], ENERGY, t=0, lw=1.2)
    y += 2 * h + 17; H = 52; hd(cx, y, H, None, VIOLET); R(cx, "*unless* he gets lost   =   *if* he *doesn't* get lost", M + CW / 2, y + 24, 13, BAD, "c"); T(cx, "unless вече носи „не“ в себе си", M + CW / 2, y + 42, 10, MUTED, "c"); y += H + 9
    H = 70; hd(cx, y, H, None, BAD); T(cx, "След четирите думи: сегашно, без will", M + 12, y + 22, 12.8, BAD); wrong(cx, M + 12, y + 43, "when school will break up", 11); R(cx, "*when* school *breaks up*", M + 12, y + 61, 12, OK); T(cx, "когато училището свърши", M + 176, y + 61, 10, MUTED); y += H + 9
    H = 92; hd(cx, y, H, "Обърни думата наопаки", BLUE); [(T(cx, p, M + 12 + (i % 3) * 124, y + 44 + (i // 3) * 32, 15, RED), T(cx, a, M + 12 + (i % 3) * 124 + text_w(cx, p, 15) + 1, y + 44 + (i // 3) * 32, 10.8), T(cx, b, M + 12 + (i % 3) * 124, y + 55 + (i // 3) * 32, 9, MUTED)) for i, (p, a, b) in enumerate((("un", "healthy", "нездравословен"), ("im", "possible", "невъзможен"), ("in", "convenient", "неудобен"), ("un", "tidy", "разхвърлян"), ("im", "patient", "нетърпелив"), ("in", "experienced", "неопитен")))]; return y + H
run("eng-7-u9a-if-unless-when", draw)
