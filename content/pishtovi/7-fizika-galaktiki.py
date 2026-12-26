# Пищов: Галактики — Млечният път отгоре с мястото на Слънцето; три вида; адресът ни във Вселената
from phy2 import *
def spiral(cx, x, y, R, n=900, seed=1, c=(.72, .82, 1), rot=0, flat=1.0, arms=2, tw=3.4):
    r = random.Random(seed)
    for i in range(n): k = r.random()**.75; a = (i % arms) * TAU / arms + k * tw + rot + r.gauss(0, .22 - .10 * k); q = k * R; dot(cx, x + q * math.cos(a), y + q * math.sin(a) * flat, .5 + .9 * r.random(), mix((1, .90, .66), c, min(1, k * 1.8)))
    g = cairo.RadialGradient(x, y, 0, x, y, R * .30); g.add_color_stop_rgba(0, 1, .96, .80, 1); g.add_color_stop_rgba(1, 1, .86, .56, 0); cx.save(); cx.translate(x, y); cx.scale(1, max(flat, .55)); cx.translate(-x, -y); cx.set_source(g); cx.new_path(); cx.arc(x, y, R * .30, 0, TAU); cx.fill(); cx.restore()
def draw(cx):
    y = title(cx, "ФИЗИКА", "Галактики", "Стотици милиарди звезди, които гравитацията държи заедно.") + 4; H = 194; space(cx, y, H, n=50, seed=7); O = (M + 112, y + 92); spiral(cx, *O, 82, 1700, 3, rot=.4, arms=4, tw=3.0); S = pol(O, -40, 44); dot(cx, *S, 4.6, INK); dot(cx, *S, 3.6, ENERGY); X = M + 222; seg(cx, [(S[0] + 5, S[1]), (X - 6, y + 122)], ENERGY, 1.2); T(cx, "ние сме тук", X, y + 126, 12, ENERGY); T(cx, "ръкав Орион", X, y + 140, 10, WHITE); T(cx, "25 000 св. г. от центъра", X, y + 153, 10, WHITE); T(cx, "Млечният път", X, y + 32, 14, WHITE); [T(cx, s, X, y + 52 + i * 15, 10.4, (.80, .87, 1)) for i, s in enumerate(("спирална галактика", "100–400 млрд. звезди", "ширина 100 000 св. г."))]; T(cx, "една обиколка на Слънцето: 230 млн. години", M + CW / 2, y + 188, 9.8, (.74, .80, .94), "c"); y += H + 9; H = 132; w = (CW - 16) / 3
    for i, (n, a, b) in enumerate((("спирална", "ръкави, много газ,", "раждат се звезди"), ("елиптична", "без ръкави, стара,", "почти без газ"), ("неправилна", "без форма, млада,", "много газ"))):
        x = M + i * (w + 8); space(cx, y, 78, x, w, 16, 3 + i); c = (x + w / 2, y + 39)
        if i == 0: spiral(cx, *c, 33, 420, 5, rot=1, tw=4.2)
        if i == 1: g = cairo.RadialGradient(*c, 0, *c, 38); [g.add_color_stop_rgba(k, *q) for k, q in ((0, (1, .95, .80, 1)), (.4, (1, .80, .50, .7)), (1, (1, .7, .4, 0)))]; cx.save(); cx.translate(*c); cx.scale(1, .66); cx.translate(-c[0], -c[1]); cx.set_source(g); cx.new_path(); cx.arc(*c, 38, 0, TAU); cx.fill(); cx.restore()
        if i == 2: r = random.Random(8); [dot(cx, c[0] + r.gauss(a_, s_), c[1] + r.gauss(b_, s_ * .7), .5 + r.random(), (.70, .84, 1) if k % 3 else (1, .70, .80)) for a_, b_, s_ in ((-13, 5, 8), (10, -7, 9), (17, 9, 6)) for k in range(95)]
        T(cx, n, x + w / 2, y + 96, 12.4, BLUE, "c"); T(cx, a, x + w / 2, y + 112, 9.8, INK, "c"); T(cx, b, x + w / 2, y + 125, 9.8, INK, "c")
    y += H + 5; H = 90; box(cx, M, y, CW, H, VIOLET, .05, lw=1.6); T(cx, "Нашият адрес, от малко към голямо", M + 10, y + 19, 12.2, VIOLET)
    for i, (a, b) in enumerate((("Земя", ""), ("Слънчева", "система"), ("Млечен", "път"), ("Местна", "група"), ("купове и", "свръхкупове"))): X = M + 38 + i * 74; rr = 13 + i * 3.6; dot(cx, X, y + 46, 3 + i * 3.2, mix(VIOLET, WHITE, .35 - i * .05)); T(cx, a, X, y + 74 + (0 if b else 6), 10, INK, "c"); b and T(cx, b, X, y + 86, 10, INK, "c"); i < 4 and arrow(cx, X + 14 + i * 2, y + 46, X + 58 - i * 3, y + 46, INK, 1.4, None, 5)
    y += H + 9; H = 52; box(cx, M, y, CW, H, INK, .04, lw=1.4); T(cx, "Андромеда: най-близката голяма, на 2,5 млн. св. г.", M + 12, y + 21, 11.2); T(cx, "В центъра на Млечния път: черна дупка, 4,3 млн. слънчеви маси.", M + 12, y + 40, 10.4); return y + H
run("7-fizika-galaktiki", draw)
