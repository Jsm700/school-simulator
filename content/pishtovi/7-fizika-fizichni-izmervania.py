# Пищов: Физични измервания — осемте уреда, как се чете скала, коя единица
from phy import *
def draw(cx):
    y = title(cx, "ФИЗИКА", "Физични измервания") + 4; w = (CW - 18) / 4; h = 98
    D = [("обем V", "m³", "мензура"), ("маса m", "kg", "везни"), ("температура t", "°C", "термометър"), ("път s", "m", "ролетка"), ("време t", "s", "часовник"), ("сила F", "N", "силомер"), ("ток I", "A", "амперметър"), ("напрежение U", "V", "волтметър")]
    for i, (a, u, n) in enumerate(D):
        x, yy = M + (i % 4) * (w + 6), y + (i // 4) * (h + 6); c, m = x + w / 2, yy + 46; box(cx, x, yy, w, h, INK, .02); T(cx, a, c, yy + 13, 9.6 if len(a) < 13 else 9, INK, "c"); T(cx, n, c, yy + h - 7, 9.2, MUTED, "c"); G = (.72, .87, .96); T(cx, u, x + w - 6, yy + h - 21, 13, OK, "r"); c -= 6
        if i == 0: cx.new_path(); cx.rectangle(c - 10, m - 4, 20, 28); fill(cx, (.45, .70, .92)); seg(cx, [(c - 14, m - 26), (c - 10, m - 23), (c - 10, m + 24), (c + 10, m + 24), (c + 10, m - 26)], INK, 1.5); [seg(cx, [(c + 10 - (7 if j % 2 == 0 else 4), m + 18 - j * 6), (c + 10, m + 18 - j * 6)], INK, 1) for j in range(7)]
        if i == 1: film(cx, c, m + 24, .20, lambda k: K.scale_bal(k, 0, 0, 1, 0)) if False else (seg(cx, [(c, m + 22), (c, m - 18)], INK, 2.4), seg(cx, [(c - 22, m - 14), (c + 22, m - 14)], INK, 2.2), seg(cx, [(c - 12, m + 23), (c + 12, m + 23)], INK, 3), [(seg(cx, [(c + d * 22, m - 14), (c + d * 22 - 9, m + 6), (c + d * 22 + 9, m + 6), (c + d * 22, m - 14)], INK, .9), seg(cx, [(c + d * 22 - 11, m + 7), (c + d * 22 + 11, m + 7)], ACCENT, 3)) for d in (-1, 1)])
        if i == 2: cx.new_path(); rrect(cx, c - 4.5, m - 26, 9, 44, 4.5); fill(cx, WHITE, 1, INK, 1.4); seg(cx, [(c, m + 18), (c, m - 6)], BAD, 3.4); dot(cx, c, m + 20, 8, INK); dot(cx, c, m + 20, 6.6, BAD); [seg(cx, [(c + 6, m - 20 + j * 6), (c + (12 if j % 2 == 0 else 9), m - 20 + j * 6)], INK, 1) for j in range(6)]
        if i == 3: cx.new_path(); rrect(cx, c - 24, m - 16, 30, 32, 8); fill(cx, ENERGY, 1, INK, 1.5); dot(cx, c - 9, m, 7, INK); cx.new_path(); cx.rectangle(c + 6, m + 8, 28, 7); fill(cx, WHITE, 1, INK, 1.2); [seg(cx, [(c + 10 + j * 5, m + 8), (c + 10 + j * 5, m + 11.5)], INK, .9) for j in range(5)]
        if i == 4: film(cx, c, m + 3, .55, lambda k: K.watch(k, 0, 0, 1, .3, ""))
        if i == 5:
            cx.new_path(); rrect(cx, c - 7, m - 24, 14, 32, 4); fill(cx, G, 1, INK, 1.4); seg(cx, [(c, m - 24), (c, m - 30)], INK, 1.6); seg(cx, [(c + (-3 if j % 2 else 3), m - 20 + j * 3) for j in range(6)], BAD, 1.4); seg(cx, [(c, m + 8), (c, m + 15)], INK, 1.6); cx.new_path(); cx.rectangle(c - 8, m + 15, 16, 11); fill(cx, (.62, .64, .70), 1, INK, 1.2)
        if i > 5: l = "AV"[i - 6]; col = ACCENT if l == "A" else VIOLET; cx.new_path(); rrect(cx, c - 22, m - 24, 44, 44, 7); fill(cx, WHITE, 1, col, 2); cx.new_path(); cx.arc(c, m + 6, 20, math.pi * 1.15, math.pi * 1.85); cx.set_source_rgb(*INK); cx.set_line_width(1.1); cx.stroke(); seg(cx, [(c, m + 6), (c + 8, m - 11)], BAD, 1.6); T(cx, l, c, m + 17, 11, col, "c")
    y += 2 * h + 14; H = 150; box(cx, M, y, CW, H, OK, .05, lw=1.5); T(cx, "Как се чете скала", M + 10, y + 17, 12, OK); x0, x1, yy = M + 30, M + CW - 34, y + 62; seg(cx, [(x0, yy), (x1, yy)], INK, 2)
    for i in range(11): xx = lerp(x0, x1, i / 10); b = i % 5 == 0; seg(cx, [(xx, yy), (xx, yy - (16 if b else 9))], INK, 1.8 if b else 1.1); b and T(cx, f"{i * 20}", xx, yy - 20, 11.5, INK, "c")
    T(cx, "mA", x1 + 14, yy + 3, 10.5); xx = lerp(x0, x1, .7); arrow(cx, xx, yy + 24, xx, yy + 3, BAD, 2.4, None, 9); T(cx, "I = 140 mA", xx, yy + 37, 12, BAD, "c"); a, b = lerp(x0, x1, 0), lerp(x0, x1, .5); seg(cx, [(a, yy + 7), (a, yy + 12), (b, yy + 12), (b, yy + 7)], OK, 1.3); T(cx, "5 равни части", (a + b) / 2, yy + 24, 9.6, OK, "c")
    T(cx, "Едно деление = (100 − 0) : 5 = 20 mA", M + 10, y + H - 28, 11); T(cx, "Гледай скалата точно насреща. Измерваното да е в обхвата на уреда.", M + 10, y + H - 11, 9.6, MUTED); y += H + 8
    H = 82; box(cx, M, y, CW, H, INK, .02); T(cx, "Пресмяташ? Първо в основни единици", M + 10, y + 17, 11.5)
    for i, (p, q) in enumerate((("cm", "m"), ("min", "s"), ("mA", "A"), ("mV", "V"))): xx = M + 14 + i * 46 * 2; T(cx, p, xx, y + 37, 12, BAD); wq = text_w(cx, p, 12); arrow(cx, xx + wq + 4, y + 33, xx + wq + 20, y + 33, INK, 1.4, None, 6); T(cx, q, xx + wq + 25, y + 37, 12, OK)
    T(cx, "75 m за 1 min:", M + 14, y + 65, 11); T(cx, "v =", M + 104, y + 65, 12); frac(cx, "75 m", "60 s", M + 145, y + 61, 11); T(cx, "= 1,25 m/s", M + 168, y + 65, 12, OK); T(cx, "а не 75 m/s", M + 262, y + 65, 11, BAD); seg(cx, [(M + 262 + text_w(cx, "а не ", 11), y + 61.5), (M + 325, y + 61.5)], BAD, 1.2); y += H + 7
    T(cx, "Винаги пиши и единицата:  I = 200 mA, не „I = 200“.", M, y + 9, 10.5); return y + 12
assert 75 / 60 == 1.25
run("7-fizika-fizichni-izmervania", draw)
