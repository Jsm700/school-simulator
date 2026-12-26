# Английски: цветен текст (*дума*), реплики, думи с превод, грешни изречения, малки картинки
from hist import *
PINK = (.86, .28, .52)
def R(cx, s, x, y, z=11.4, c=RED, al="l", base=INK):
    """текст, в който *частта между звездички* е в цвят c"""
    P = s.split("*"); W = sum(text_w(cx, p, z) for p in P); x -= {"l": 0, "c": W / 2, "r": W}[al]
    for i, p in enumerate(P): p and T(cx, p, x, y, z, c if i % 2 else base); x += text_w(cx, p, z)
    return W
def EB(cx, x, y, en, bg, c=RED, z=11.4, al="l", dy=12.4): R(cx, en, x, y, z, c, al); T(cx, bg, x + (0 if al != "l" else 0), y + dy, z - 2, MUTED, al)
def flow(cx, y, W, c=BLUE, z=10, t="Думите", x=M, w=CW, st=19.4):
    """кутия с думи и превод; връща долния край"""
    L, x0, r = [], x + 24 + text_w(cx, t, 11.8), 0; xx = x0
    for a, b in W:
        k = text_w(cx, a, z) + text_w(cx, b, z - .8) + 22
        if xx + k > x + w - 6: xx = x + 10; r += 1
        L.append((xx, r, a, b, k)); xx += k + 1
    h = 12 + (r + 1) * st; box(cx, x, y, w, h, c, .05, lw=1.6); T(cx, t, x + 10, y + 19, 11.8, c)
    for xx, r, a, b, k in L: q = y + 19 + r * st; dot(cx, xx + 2.4, q - 3.4, 2.2, c); T(cx, a, xx + 8, q, z); T(cx, b, xx + 11 + text_w(cx, a, z), q, z - .8, MUTED)
    return y + h
def say(cx, x, y, w, L, c=BLUE, tail=1, z=10.6, h=None):
    h = h or len(L) * z * 1.42 + 11; S(cx, [(x + w / 2 + tail * w * .22, y + h - 2), (x + w / 2 + tail * w * .36, y + h + 11), (x + w / 2 + tail * w * .38, y + h - 2)], WHITE, t=0, lw=1.3); rrect(cx, x, y, w, h, 9); fill(cx, WHITE, 1, c, 1.5); [R(cx, s, x + w / 2, y + z * 1.42 * (i + 1) + 1, z, c, "c") for i, s in enumerate(L)]; return y + h
def wrong(cx, x, y, s, z=10.8): w = text_w(cx, s, z); T(cx, s, x, y, z, MUTED); seg(cx, [(x - 2, y - z * .33), (x + w + 2, y - z * .33)], BAD, 1.8); chip(cx, x + w + 8, y, "НЕ Е ВЯРНО", BAD, 8)
def blocks(cx, x, y, L, z=11, h=24, gap=4):
    """конструктор: (текст, цвят) като кубчета"""
    for s, c in L: w = text_w(cx, s, z) + 14; rrect(cx, x, y, w, h, 5); fill(cx, mix(c, WHITE, .72), 1, c, 1.6); T(cx, s, x + w / 2, y + h * .5 + z * .36, z, mix(c, INK, .25), "c"); x += w + gap
    return x
def cal(cx, x, y, s=1, t="", c=RED, marks=()): area(cx, (x, y, 40 * s, 38 * s), WHITE, None, 0, 1.3); area(cx, (x, y, 40 * s, 10 * s), c, None, 0, 1.3); T(cx, t, x + 20 * s, y + 8 * s, 7.4 * s, WHITE, "c"); [(cx.rectangle(x + (3.4 + (k % 7) * 5) * s, y + (13 + k // 7 * 6) * s, 3.8 * s, 4.4 * s), fill(cx, c if k in marks else (.86, .88, .92))) for k in range(28)]
def clk(cx, x, y, r, h=10, m=10, c=INK): dot(cx, x, y, r + 1.4, INK); dot(cx, x, y, r, WHITE); [seg(cx, [pol((x, y), a, r * .82), pol((x, y), a, r * .94)], INK, 1.2) for a in range(0, 360, 30)]; seg(cx, [(x, y), pol((x, y), 90 - (h % 12) * 30 - m / 2, r * .5)], c, 2.6); seg(cx, [(x, y), pol((x, y), 90 - m * 6, r * .76)], c, 1.8)
def cloud(cx, x, y, s=1, rain=0, c=(.80, .84, .90)): Q = ((-13, 0, 9), (0, -6, 12), (13, 0, 9.4), (0, 3, 9)); [dot(cx, x + a * s, y + b * s, (r + 1.3) * s, INK) for a, b, r in Q]; [dot(cx, x + a * s, y + b * s, r * s, c) for a, b, r in Q]; [seg(cx, [(x + (k * 8 - 14) * s, y + 14 * s + (k % 2) * 4), (x + (k * 8 - 17) * s, y + 23 * s + (k % 2) * 4)], BLUE, 2) for k in range(rain)]
def plane(cx, x, y, s=1, c=WHITE, a=0): cx.save(); cx.translate(x, y); cx.rotate(math.radians(a)); cx.scale(s, s); S(cx, [(-26, -2), (-32, -13), (-25, -13), (-17, -4), (14, -5), (25, 0), (14, 5), (-22, 5)], c, t=.6, lw=1.3); area(cx, [(-4, 1), (-15, 15), (-8, 15), (9, 1)], (.76, .82, .92), None, 0, 1.2); [area(cx, (-12 + k * 7, -3, 3.4, 3), SKY_, None, 0, .7) for k in range(4)]; cx.restore()
def smile(cx, x, y, r, m=1, c=ENERGY): dot(cx, x, y, r + 1.4, INK); dot(cx, x, y, r, c); [dot(cx, x + d * r * .36, y - r * .2, r * .11, INK) for d in (-1, 1)]; (S(cx, [(x - r * .45, y + r * (.38 - .14 * m)), (x, y + r * (.38 + .18 * m)), (x + r * .45, y + r * (.38 - .14 * m))], None, False, INK, 1.8) if m != 2 else (dot(cx, x, y + r * .4, r * .22, INK)))
def spider(cx, x, y, s=1): [S(cx, [(x, y), (x + d * (10 + k * 1.4) * s, y - (9 - k * 5) * s), (x + d * (15 + k) * s, y + (k * 6 - 6) * s)], None, False, INK, 1.6 * s + .3) for d in (-1, 1) for k in range(4)]; E(cx, x, y + 4 * s, 8 * s, 9 * s, (.30, .26, .34)); dot(cx, x, y - 6 * s, 5 * s, (.30, .26, .34)); [dot(cx, x + d * 2 * s, y - 7 * s, 1.5 * s, WHITE) for d in (-1, 1)]; seg(cx, [(x, y - 11 * s), (x, y - 30 * s)], MUTED, .9)
def gift(cx, x, y, s=1, c=RED): area(cx, (x - 13 * s, y - 18 * s, 26 * s, 18 * s), c, None, .1, 1.3); area(cx, (x - 15 * s, y - 23 * s, 30 * s, 6 * s), c, None, 0, 1.3); area(cx, (x - 2.4 * s, y - 23 * s, 4.8 * s, 23 * s), ENERGY, None, 0, .9); [S(cx, [(x, y - 23 * s), (x + d * 11 * s, y - 31 * s), (x + d * 9 * s, y - 23 * s)], ENERGY, t=.7, lw=1) for d in (-1, 1)]
def hd(cx, y, h, t, c, a=.05, z=12.6, x=M, w=CW, lw=1.8): box(cx, x, y, w, h, c, a, lw=lw); t and T(cx, t, x + 10, y + 20, z, c)
W2 = (CW - 9) / 2; X2 = M + W2 + 9
def ttl(cx, en, bg, z=0): return title(cx, "АНГЛИЙСКИ", en, bg, *((z,) if z else ())) + 4
