# Филмче „Многообразие на гъбите“ (биология 7 кл., Клет/Анубис, стр. 63–64) — води една филия хляб
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-biologia-mnogoobrazie-gabi/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from mnogo import *
SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Многообразие на гъбите"
at, W_ = make_sync(LINES, os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
def bg(cx, a, b, y1=720): vgrad(cx, 106, y1, a, b)
def arr(cx, x1, y1, x2, y2, k, col=ACCENT, lw=7):
    if k <= 0: return
    a = math.atan2(y2 - y1, x2 - x1); x, y = lerp(x1, x2, k), lerp(y1, y2, k); line(cx, [(x1, y1), (x - 14 * math.cos(a), y - 14 * math.sin(a))], col, 1, lw)
    poly(cx, [(x, y), (x - 26 * math.cos(a - .5), y - 26 * math.sin(a - .5)), (x - 26 * math.cos(a + .5), y - 26 * math.sin(a + .5))], col)
def inset(cx, i, t, k=1):
    """филията от увода: свети мястото, за което говорим"""
    if k <= 0: return
    lit = [0, 0, 0]; lit[i] = 1; circ(cx, 128, 214, 86, WHITE, .85 * k, INK, 3); slice_(cx, 128, 226, 112, k, lit, 0, math.sin(t * 3))

# ---------- 1. Филията ----------
def scene_open(cx, t, T):
    head(cx); w = lambda s, n=1: W_(T, "a0", s, n); v = lambda s, n=1: W_(T, "a1", s, n); bg(cx, (.99, .94, .84), (.98, .88, .72)); rect(cx, 0, 600, W, 120, (.74, .52, .34)); rect(cx, 0, 600, W, 9, (.56, .37, .23)); ell(cx, 640, 612, 270, 34, WHITE, 1, INK, 3)
    ks = [ap(t, w("пухкава") - 1.0), ap(t, w("друга")), ap(t, w("трета"))]; al = ap(t, w("три гъби"))
    slice_(cx, 640, 474, 330, ap(t, w("погледни"), .6), ks, 0, al * math.sin(t * 5) if t < T["a0"][1] else 0)
    for i, (X, Y, fn, s, kt, c) in enumerate(((210, 262, lambda c: crumb(c, t), "пухкав", w("пухкава"), OK), (1070, 262, lambda c: fuzzview(c, t), "развален", w("развали"), (.30, .48, .60)), (210, 548, lambda c: (c.set_source_rgb(.80, .90, .96), c.paint(), c.translate(-14, 118), c.scale(.86, .86), rye(c, 1, stem=30, n=8)), "отровен", w("отровен"), PURPLE))):
        k = ks[i]
        if k > 0: a, b = spot(640, 474, 330, i); line(cx, [(a, b), (lerp(a, X, k), lerp(b, Y, k))], INK, .75, 4)
        disc(cx, X, Y, 108, ap(t, (w("пухкава") - .8, w("друга") + .2, w("трета") + .2)[i]), fn); tag(cx, s, X, Y + 128, ap(t, kt), c, 28)
    tag(cx, "3 групи гъби", 640, 178, ap(t, v("трите")), VIOLET, 44)
    def wood(c): vgrad(c, -110, 40, SKYT, SKYB, -110, 220); [F.tree(c, x, 42, 130, 1) for x in (-80, 84)]; F.soil(c, 40, 1, -110, 110, 110); F.grass_line(c, 40, 1, -110, 110); F.boletus(c, 0, 48, 118, 1)
    k = ap(t, v("гората") - .1); disc(cx, 1070, 548, 108, k, wood); tag(cx, "добра ли е?", 1070, 676, ap(t, v("доказателство")), ACCENT, 28)

# ---------- 2. Мит или факт ----------
def folk(cx, x, y, s, i): art.person(cx, x, y, s, 1, (art.BOY, art.LADY, art.GRANDPA, art.FRIEND, art.DAD, CROWD[0])[i % 6], "smile")
def mythpic(cx, t, T, m):
    head(cx, "Мит или факт?"); bg(cx, (.88, .93, .98), (.96, .97, .99)); rect(cx, 0, 640, W, 80, (.80, .70, .56)); rect(cx, 0, 640, W, 7, (.60, .48, .34)); w = lambda s, n=1: W_(T, m, s, n); p = w("пеницилинът")
    pop(cx, 640, 324, ap(t, p - .1), vial, sc=1.45); tag(cx, "пеницилин", 640, 470, ap(t, p + .2), INK, 30)
    for i in range(6): pop(cx, 424 + i * 65, 618, ap(t, w("милиони") - .2 + .1 * i), lambda c, i=i: folk(c, 0, -30, .40, i))
    km = ap(t, w("развален") - .2); pop(cx, 220, 340, km, melon, max(0, min(1, (t - w("плесен") + .2) / .8)) if t > w("развален") - .2 else 1, sc=1.25); tag(cx, "развален пъпеш", 220, 512, km, INK, 28)
    k0 = ap(t, w("плесен") - .1); k1 = 1 - ap(t, w("развален") - .3, .3)
    if k1 > 0: pop(cx, 240, 330, k0 * k1, lambda c: moldspot(c, 0, 0, 52, 1, 9))
    tag(cx, "плесен", 420, 252, k0, GREENM, 28); arr(cx, 386, 326, 546, 326, k0, GREENM, 9)
    sign(cx, 925, 660, ap(t, w("мит")), "МИТ", BAD, 1.12); sign(cx, 1148, 660, ap(t, w("факт")), "ФАКТ", OK, 1.12); k = ap(t, (w("запомни") if m == "m1" else w("факт") - .5))
    circ(cx, 1036, 262, 84, VIOLET, .15 * k); text(cx, "?", 1036, 308, 130, VIOLET, k, "c")
def scene_myth(cx, t, T): mythpic(cx, t, T, "m1")
def scene_fact(cx, t, T):
    w = lambda s, n=1: W_(T, "m2", s, n); f1 = w("факт", 2); z = w("по време") - .3
    if t < z: mythpic(cx, t, T, "m2"); tick(cx, 1148, 402, 38, ap(t, f1), OK, 15); return
    head(cx, "Факт!"); bg(cx, (.88, .93, .98), (.97, .97, .98)); fm = go(t, w("намират") - .5, .8); gx = lerp(330, 218, fm); gs = lerp(1.0, .62, fm); gy = lerp(410, 300, fm)
    cx.save(); cx.translate(gx, gy); cx.scale(gs, gs); globe(cx); q = GP(-89.6, 40.7); hx, hy = q[0], q[1]
    for i, (lo, la) in enumerate(((-3, 40), (10, 8), (-60, -12), (25, 60), (-100, 20), (-35, -8), (5, 50))):
        a = GP(lo, la); u = max(0, min(1, (t - w("търсят") - i * .24) / 1.5))
        if u <= 0: continue
        mx, my = (a[0] + hx) / 2, (a[1] + hy) / 2 - 60; pts = []
        for j in range(21): s = j / 20 * u; pts.append(((1 - s) ** 2 * a[0] + 2 * s * (1 - s) * mx + s * s * hx, (1 - s) ** 2 * a[1] + 2 * s * (1 - s) * my + s * s * hy))
        line(cx, pts, ACCENT, .8, 4); circ(cx, a[0], a[1], 6, ACCENT, 1, WHITE, 2); cx.save(); cx.translate(*pts[-1]); dish(cx, r=20) if u < 1 else None; cx.restore()
    circ(cx, hx, hy, 12, BAD, ap(t, w("америка")), WHITE, 3.5); cx.restore(); tag(cx, "Втората световна война", 330, 160, ap(t, w("втората")) * (1 - fm), INK, 28); tag(cx, "Америка", gx + hx * gs - 20, gy + hy * gs - 26, ap(t, w("америка")), BAD, 26 - 4 * fm)
    k = ap(t, w("учени") - .1); lx = lerp(800, 560, fm); 
    if k > 0:
        cx.save(); cx.push_group(); rect(cx, 640, 560, 560, 18, WOOD, 1, INK, 3); [rect(cx, x, 578, 16, 100, WOOD, 1, INK, 2.5) for x in (670, 1154)]
        for i, st in enumerate((dict(art.LADY, shirt=(.96, .97, .99), pants=(.96, .97, .99)), dict(art.GRANDPA, shirt=(.96, .97, .99)))): art.person(cx, 760 + i * 300, 548, .92, 1, st, "smile", legs=False, arms={"r": dict(hand=(66, -60))} if i == 0 else {"l": dict(hand=(-66, -60))})
        rect(cx, 640, 560, 560, 18, WOOD, 1, INK, 3); F.microscope(cx, 910, 506, 118, 1); [pop(cx, 690 + i * 62 + (260 if i > 2 else 0), 546, ap(t, w("плесен", 2) - .2 + .1 * i), dish) for i in range(6)]; cx.pop_group_to_source(); cx.paint_with_alpha(k * (1 - ap(t, w("намират") - .5, .5))); cx.restore()
        tag(cx, "повече пеницилин", 910, 250, ap(t, w("повече")) * (1 - ap(t, w("намират") - .5, .3)), OK, 34)
    k = ap(t, w("намират") + .1, .6)
    if k > 0:
        pop(cx, 680, 430, k, stall, sc=1.05); [pop(cx, 520 + i * 107, 384, ap(t, w("пъпеш", 2) - .2 if i == 2 else w("намират") + .5 + .12 * i), melon, 1 if i == 2 else 0, sc=.42) for i in range(4)]; r = ap(t, w("пъпеш", 2) + .4)
        cx.new_path(); cx.arc(734, 384, 66, 0, TAU * r); cx.set_source_rgba(*ACCENT, min(1, r * 3)); cx.set_line_width(7); cx.stroke(); tag(cx, "в собствения си град", 680, 184, ap(t, w("собствения")), BAD, 30)
        kd = w("потомци"); pass
        for i in range(3): pop(cx, 640 + i * 100, 622, ap(t, kd - .3 + .3 * i), dish, sc=1.1); arr(cx, 680 + i * 100, 622, 704 + i * 100 + (40 if i == 2 else 0), 622, ap(t, kd + .3 * i), GREENM, 6)
        tag(cx, "потомци", 740, 684, ap(t, kd), GREENM, 26); [pop(cx, 1010 + i * 100, 590, ap(t, w("прави пеницилин") + .15 * i), vial, sc=.86) for i in range(3)]; tag(cx, "и днес", 1110, 684, ap(t, w("днес")), OK, 32)
    tag(cx, "ФАКТ!", 1110, 180, 1, OK, 50)

# ---------- 3. Мухъл ----------
def scene_mold(cx, t, T):
    head(cx, "Мухълови гъби" if t > W_(T, "b1", "мухъловите") else ""); w = lambda s, n=1: W_(T, "b1", s, n); v = lambda s, n=1: W_(T, "b2", s, n); c0 = T["b2"][0] - .45
    if t < c0 + .5:
        bg(cx, (.96, .94, .88), (.93, .88, .78)); rect(cx, 0, 640, W, 80, (.74, .52, .34)); rect(cx, 0, 640, W, 8, (.56, .37, .23)); m = max(0, min(1, (t - w("след няколко") - .3) / 2.4)); X, Y, S = 290, 490, 300
        slice_(cx, X, Y, S, 1, (0, 1 - ap(t, w("след няколко"), .8), 0), m, math.sin(t * 3)); k = ap(t, w("наилонов") - .2, .7)
        if k > 0:
            cx.save(); cx.translate(0, -240 * (1 - k)); cx.new_path(); cx.move_to(72, 632); cx.line_to(84, 280); cx.curve_to(150, 262, 210, 262, 252, 232); cx.line_to(240, 176); cx.line_to(340, 176); cx.line_to(328, 232); cx.curve_to(370, 262, 430, 262, 496, 280); cx.line_to(508, 632); cx.close_path(); cx.set_source_rgba(.70, .85, .96, .30 * k); cx.fill_preserve(); cx.set_source_rgba(.36, .52, .68, k); cx.set_line_width(4); cx.stroke()
            [line(cx, p, WHITE, .85 * k, 8) for p in ([(108, 330), (100, 520)], [(470, 330), (478, 440)])]; rect(cx, 246, 222, 88, 14, ACCENT, k, INK, 2.5, 6); cx.restore()
        k = ap(t, w("под микроскопа")); a, b = spot(X, Y, S, 1)
        if k > 0: line(cx, [(a, b), (lerp(a, 930, k), lerp(b, 312, k))], INK, .7, 4)
        for i in range(4): pop(cx, 560, 250 + i * 74, ap(t, w("няколко") + .22 * i), lambda c, i=i: (rect(c, -31, -30, 62, 62, WHITE, 1, INK, 3, 8), rect(c, -31, -30, 62, 17, ACCENT, 1, INK, 2.5, 6), text(c, str(i + 1), 0, 25, 34, INK, 1, "c")))
        tag(cx, "мухъл", 290, 690, ap(t, w("мухъл")), INK, 34)
        scope(cx, 930, 306, 168, k, "mucor", t); tag(cx, "хифи без стени", 930, 520, ap(t, w("без напречни")), BLUE, 32)
        k = ap(t, w("дълъг") - .1); pop(cx, 930, 620, k, lambda c: corridor(c, 560, 120, False, t, max(0, min(1, (t - w("тунел")) / 3))))
    k = ap(t, c0, .5)
    if k <= 0: return
    cx.save(); cx.push_group(); cx.rectangle(0, 106, W, 614); cx.clip(); bg(cx, (.80, .89, .96), (.96, .97, .97)); rect(cx, 0, 612, 740, 108, (.96, .86, .64), 1, INK, 3); r = random.Random(6); [ell(cx, r.uniform(20, 720), r.uniform(640, 712), r.uniform(8, 20), r.uniform(5, 11), (.88, .74, .50)) for i in range(26)]
    pts = [(i * 30, 610 + 7 * math.sin(i * .9)) for i in range(25)]; line(cx, pts, (.55, .60, .64), 1, 17); line(cx, pts, WHITE, 1, 12)
    up, ba, sp, dk, fl = v("издигат"), v("малки"), v("узряват"), v("почерняват"), v("въздухът"); dark = ap(t, dk - .1, 1.1); bu = ap(t, fl, 1.2)
    for i, (x, h) in enumerate(STALKS): sporang(cx, x, 612, h, (t - up + .3 - i * .12) / 1.1, ap(t, ba - .1 + i * .1), ap(t, sp - .2), dark, bu)
    if fl < t < fl + 5:
        for i in range(3): u = ((t - fl) * .42 + i * .33) % 1; x = -200 + 1300 * u; line(cx, [(x + j * 12, 180 + i * 62 + 9 * math.sin(j * .5)) for j in range(16)], WHITE, .9 * math.sin(math.pi * u), 5)
    lab(cx, "спорангии", 640, 196, ap(t, v("спорангии")), 292, 262, INK, 32); lab(cx, "спори", 640, 262, ap(t, v("спорите")), 505, 288, ACCENT, 28)
    kn = ap(t, v("нова") - 1.2); slice_(cx, 1060, 560, 300, kn, (0, 0, 0), max(0, min(.75, (t - v("започва")) / 1.8)))
    if t > fl:
        r = random.Random(12)
        for i in range(90):
            x, h = STALKS[i % 5]; y = 612 - h - 24; u = max(0, min(1, (t - fl - .3 - r.random() * 1.6) / 3.0)); on = i % 3 == 0; X, Y = (1060 + r.uniform(-120, 120), 560 + r.uniform(-140, 70)) if on else (r.uniform(700, 1500), r.uniform(120, 700)); a, b = r.uniform(-26, 26), r.uniform(-26, 26); hh = r.uniform(60, 170)
            if u <= 0: continue
            circ(cx, lerp(x + a, X, u), lerp(y + b, Y, u * u) - hh * math.sin(math.pi * u), 4.6, (.12, .11, .14), 1 if on else 1 - max(0, u - .8) * 5)
    cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

# ---------- 4. Торбести ----------
def scene_asco(cx, t, T):
    head(cx, "Торбести гъби"); w = lambda s, n=1: W_(T, "c1", s, n); v = lambda s, n=1: W_(T, "c2", s, n); c0 = T["c2"][0] - .45
    if t < c0 + .5:
        bg(cx, (.99, .95, .86), (.97, .90, .76)); rect(cx, 0, 640, W, 80, (.74, .52, .34)); rect(cx, 0, 640, W, 8, (.56, .37, .23)); inset(cx, 0, t); tag(cx, "торбести гъби", 420, 176, ap(t, w("торбестите")), VIOLET, 36)
        k = ap(t, w("някои")); co = ap(t, w("отделят")); su = w("захари"); scope(cx, 680, 384, 178, k, "yeast", t, 0, ap(t, w("дрождите"), 1.2)); tag(cx, "1 клетка", 680, 610, ap(t, w("една клетка")), BLUE, 32)
        lab(cx, "дрожди", 960, 200, ap(t, w("дрождите")), 742, 322, INK, 30); pop(cx, 1130, 250, ap(t, w("мая") - .3), yeastpack, sc=1.0)
        for i in range(6):
            a = ap(t, su - .3 + .1 * i); u = go(t, su + .5 + .12 * i, 1.0); xy = ((610, 340), (690, 300), (670, 440), (780, 430), (600, 480), (730, 380))[i]; k1 = a * (1 - ap(t, su + 1.4 + .12 * i, .3))
            pop(cx, lerp(440 + (i % 3) * 38, xy[0], u), lerp(250 + (i // 3) * 40, xy[1], u), k1, sugar)
        tag(cx, "захари", 478, 344, a * (1 - ap(t, su + 1.9, .4)), INK, 26); rise = go(t, w("надуват") - .3, 1.8); F.dough_bowl(cx, 250, 560, 235, ap(t, w("тестото") - .2), rise * 1.15, 0)
        if co > 0:
            r = random.Random(3)
            for i in range(16): u = ((t - w("отделят")) * .3 + i / 16) % 1; x = 680 + r.uniform(-110, 110); circ(cx, x + 8 * math.sin(6 * u + i), 430 - 300 * u, 8 + 7 * r.random(), WHITE, .9 * co * math.sin(math.pi * u), (.45, .62, .80), 2.5)
            tag(cx, "въглероден диоксид", 1050, 392, ap(t, w("въглероден")), (.30, .50, .72), 27)
        if rise > 0: r = random.Random(9); [circ(cx, 250 + r.uniform(-84, 84), 520 - r.uniform(0, 58) * rise, r.uniform(6, 13), WHITE, .85 * rise, (.78, .62, .36), 2.5) for i in range(13)]
        pop(cx, 1090, 580, ap(t, w("хлябът") - .1), loaf, sc=1.05); tag(cx, "пухкав", 1090, 476, ap(t, w("пухкав")), OK, 32)
    k = ap(t, c0, .5)
    if k <= 0: return
    cx.save(); cx.push_group(); bg(cx, (.94, .95, .98), (.90, .92, .96)); scope(cx, 270, 306, 164, ap(t, c0 + .3), "asco", t); tag(cx, "стени", 270, 514, ap(t, v("стени")), BLUE, 32)
    pop(cx, 270, 620, ap(t, v("коридор") - .1), lambda c: corridor(c, 470, 126, True, t)); tag(cx, "плесени", 800, 176, ap(t, v("плесените")), INK, 36)
    for x, wd, fn, s in ((620, "лимони", lemon, 1.12), (850, "зърно", grainpile, 1.15), (1090, "книги", oldbook, 1.15)): pop(cx, x, 290, ap(t, v(wd) - .15), fn, max(0, min(1, (t - v(wd) - .2) / .8)), sc=s)
    ka = ap(t, v("антибиотици") - .1); pop(cx, 610, 540, ap(t, v("получават")), vial, sc=1.05); pop(cx, 750, 566, ka, pillbox, sc=1.05); tag(cx, "антибиотици", 670, 684, ka, OK, 32); kb = ap(t, v("спират") - .9); st = ap(t, v("спират") + .1); u = go(t, v("спират") - .9, 1.2)
    for i in range(5): x, y = 1010 + (i % 3) * 100 + (45 if i > 2 else 0), 480 + (i // 3) * 92; cx.save(); cx.translate(x + 90 * (1 - u), y); cx.scale(-.86, .86); faded(cx, kb, lambda: bacterium(cx, t, mix((.42, .70, .40), (.66, .68, .70), st), st)); cx.restore()
    if st > 0: cx.new_path(); cx.arc(1020, 530, 150, math.pi * .68, math.pi * 1.32); cx.set_source_rgba(*OK, st); cx.set_line_width(13); cx.set_line_cap(1); cx.stroke()
    tag(cx, "бактерии", 1120, 684, ap(t, v("бактериите")), (.40, .46, .44), 28); cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

# ---------- 5. Мораво рогче ----------
def scene_ergot(cx, t, T):
    head(cx, "Гъба паразит"); w = lambda s, n=1: W_(T, "d1", s, n); v = lambda s, n=1: W_(T, "d2", s, n); c0 = T["d2"][0] - .45
    if t < c0 + .5:
        cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); bg(cx, SKYT, SKYB); clouds(cx, 0, 0, W, [(.62, 170, .8, 0), (.9, 240, .7, 0)]); field(cx, 600); inset(cx, 2, t); tag(cx, "торбеста гъба паразит", 384, 160, ap(t, w("торбеста")), VIOLET, 27)
        k = ap(t, w("класа") - .3, .7); g = max(0, min(1, (t - w("израства")) / 1.7)); X, Y, S = 648, 640, 1.5
        if k > 0: cx.save(); cx.translate(X, Y + 460 * (1 - ease(k))); cx.scale(S, S); rye(cx, g, ap(t, w("зърно")) * (1 - ap(t, w("израства"), .4))); cx.restore()
        tag(cx, "ръж", 440, 560, ap(t, w("ръжта")), (.55, .40, .12), 32); lab(cx, "зърно", 860, 440, ap(t, w("зърно")) * (1 - ap(t, w("тъмно") - .4, .3)), X + GR[0] * S + 50, Y + GR[1] * S, INK, 30)
        kn = ap(t, w("мораво") - .1); kk = go(t, w("тъмно") - .4, .6); line(cx, [(860, 350), (lerp(860, 806, kk), 366)], HORN, kk, 4); tag(cx, "мораво рогче", 1010, lerp(250, 356, kk), kn, HORN, 42)
        k = ap(t, w("отрова") - .1); pop(cx, 970, 492, k, lambda c: (poly(c, [(0, -62), (68, 54), (-68, 54)], ENERGY, 1, INK, 5), rect(c, -6, -24, 12, 44, INK, 1, None, 0, 5), circ(c, 0, 36, 7.5, INK))); tag(cx, "отрова", 970, 596, k, BAD, 34); cx.restore()
    k = ap(t, c0, .5)
    if k <= 0: return
    cx.save(); cx.push_group(); cx.rectangle(0, 106, W, 614); cx.clip(); bg(cx, (.97, .90, .76), (.99, .96, .88), 430); rect(cx, 0, 412, W, 308, (.72, .66, .40)); tag(cx, "преди векове", 150, 158, ap(t, v("преди") + .2), (.55, .36, .16), 28)
    pop(cx, 150, 416, ap(t, c0 + .2), windmill, t, sc=.98)
    for i in range(3): pop(cx, 268 + i * 40, 408, ap(t, v("хората") - .2 + .12 * i), lambda c, i=i: rye(c, 1 if i == 1 else 0, stem=16, n=6, leaf=False), sc=.55)
    k1 = ap(t, v("мелели") + .4); arr(cx, 392, 350, 446, 350, k1, WOOD); pop(cx, 526, 352, k1, flour, sc=1.05); k2 = ap(t, v("такъв")); arr(cx, 614, 350, 668, 350, k2, WOOD); pop(cx, 782, 372, k2, lambda c: (loaf(c), specks(c, 20, 96, 42, 5, 5)), sc=.80)
    pop(cx, 1010, 240, ap(t, v("виело") - .1), spiral, -t * 2 if t < v("днес") else -v("днес") * 2, sc=1.05); tag(cx, "вие им се свят", 1010, 334, ap(t, v("свят")), VIOLET, 25); pop(cx, 1170, 240, ap(t, v("гърчове") - .1), lambda c: [line(c, [(-46 + 23 * j, y + (-15 if j % 2 else 15)) for j in range(5)], BAD, 1, 8) for y in (-24, 20)]); tag(cx, "гърчове", 1176, 334, ap(t, v("гърчове")), BAD, 25); text(cx, "защо?", 1086, 400, 40, INK, ap(t, v("защо")), "c")
    kd = ap(t, v("днес") - .3, .6)
    if kd > 0:
        y0 = 442 + 280 * (1 - ease(kd)); rect(cx, 0, y0, W, 290, (.88, .94, .97)); rect(cx, 0, y0, W, 4, INK); tag(cx, "днес", 86, y0 + 48, 1, OK, 32); Y = y0 + 190; q = t - v("днес")
        rect(cx, 40, Y, 960, 20, (.30, .34, .42), 1, INK, 3, 10); [circ(cx, 60 + i * 92, Y + 28, 12, STEEL, 1, INK, 2.5) for i in range(11)]
        for i in range(30):
            x = -340 + i * 46 + 170 * q; bad = i % 5 == 3
            if x > 985 or x < 50: continue
            up = max(0, min(1, (x - 500) / 60)) if bad else 0
            if bad and up > 0:
                if up >= 1: continue
                cx.save(); cx.translate(x, Y - 6 - 96 * up); cx.rotate(1.0); cx.scale(.40, .40); horn(cx, 1); cx.restore()
            elif bad: cx.save(); cx.translate(x - 14, Y - 4); cx.rotate(1.0); cx.scale(.40, .40); horn(cx, 1); cx.restore()
            else: ell(cx, x, Y - 9, 17, 9, RYE, 1, INK, 2.2)
        poly(cx, [(488, Y - 92), (596, Y - 92), (572, Y - 132), (512, Y - 132)], STEEL, 1, INK, 3); rect(cx, 524, Y - 166, 36, 36, STEEL, 1, INK, 3); tag(cx, "почиства се", 400, Y - 116, ap(t, v("почиства")), INK, 28)
        kp = ap(t, v("проверява") - .1); F.magnifier(cx, 800, Y - 30, 130, kp); tag(cx, "проверява се", 830, Y - 116, kp, INK, 28); pop(cx, 1120, Y - 20, kp, loaf, sc=.80); tick(cx, 1190, Y - 100, 30, ap(t, v("проверява") + .4), OK, 13)
    cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

# ---------- 6. Базидиеви ----------
def rustleaf(cx, k):
    cx.new_path(); cx.move_to(-190, 40); cx.curve_to(-90, -66, 90, -72, 200, -34); cx.curve_to(110, 44, -70, 70, -190, 40); cx.close_path(); fillp(cx, (.46, .70, .34), 1, INK, 3.5); [line(cx, [(-176 + 6 * j, 34 + (j - 2) * 3), (0, (j - 2) * 17 - 2), (182, -30 + (j - 2) * 2)], (.34, .56, .26), 1, 2.5) for j in range(5)]; r = random.Random(5)
    for i in range(26):
        x = r.uniform(-140, 150); y = -8 - x * .08 + r.uniform(-34, 34) * (1 - abs(x) / 230); a = max(0, min(1, k * 2 - i / 26)); ell(cx, x, y, 11 * a, 6.5 * a, (.86, .42, .12), 1, (.55, .24, .06), 2, -.2)
def scene_basid(cx, t, T):
    head(cx, "Базидиеви гъби"); w = lambda s, n=1: W_(T, "e1", s, n); v = lambda s, n=1: W_(T, "e2", s, n); c0 = T["e2"][0] - .45
    if t < c0 + .5:
        bg(cx, (.93, .96, .90), (.98, .97, .90)); mk = ap(t, w("две")); scope(cx, 300, 372, 196, ap(t, w("третата")), "bas", t, mk); tag(cx, "базидиеви гъби", 300, 164, ap(t, w("базидиевите")), VIOLET, 34); tag(cx, "стени", 170, 624, ap(t, w("стени")), BLUE, 32); tag(cx, "2 ядра", 400, 624, mk, ACCENT, 38)
        tag(cx, "паразити по житните", 900, 164, ap(t, w("паразити")), INK, 30); pop(cx, 800, 340, ap(t, w("ръждите") - .4), rustleaf, max(0, (t - w("петна") + .1) / 1.2), sc=1.05); tag(cx, "ръжди", 760, 470, ap(t, w("ръждите")), (.78, .36, .10), 34)
        k = ap(t, w("главните") - .3); pop(cx, 1130, 560, k, lambda c: rye(c, 0, 0, max(0, min(1, (t - w("пълнят")) / 1.2)), stem=110, leaf=False), sc=1.05); tag(cx, "главни", 966, 560, ap(t, w("главните")), (.20, .18, .18), 34)
        if t > w("спори"): r = random.Random(2); [circ(cx, 1130 + r.uniform(-90, 90) * min(1, t - w("спори")), 420 + r.uniform(-130, 130), 4, (.13, .11, .11)) for i in range(30)]
    k = ap(t, c0, .5)
    if k <= 0: return
    cx.save(); cx.push_group(); cx.rectangle(0, 106, W, 614); cx.clip(); G = 452; F.sky(cx, 1, G); F.far_trees(cx, G, 1); [F.tree(cx, x, G, s, 1) for x, s in ((90, 330), (1200, 350), (1010, 250))]; cl = ap(t, v("мицел"), .8); F.soil(cx, G, 1, 0, W, 720, 2, .6 * cl)
    gr = max(0, min(1, (t - v("мицел") + .1) / 2.2)); F.mycelium(cx, 640, G + 4, 250, 1, gr, 6, 11, F.HYPHA, 7) if gr > 0 else None; [F.mycelium(cx, x, G + 4, 150, 1, gr, 5, sd, F.HYPHA, 5) for x, sd in ((370, 5), (890, 8))] if gr > 0 else None
    F.grass_line(cx, G, 1); kb = ap(t, v("базидиеви") - .1); F.boletus(cx, 640, G + 4, 250 * max(.02, back(kb)), 1) if kb > 0 else None
    for i, (x, s) in enumerate(((370, 120), (890, 135))): kk = ap(t, v("базидиеви") + .3 + .2 * i); F.boletus(cx, x, G + 4, s * max(.02, back(kk)), 1) if kk > 0 else None
    lab(cx, "шапка", 860, 196, ap(t, v("шапката")), 720, 226, INK, 30); lab(cx, "пънче", 880, 270, ap(t, v("пънчето")), 690, 380, INK, 30); k = ap(t, v("плодното"))
    if k > 0: line(cx, [(486, 160), (468, 160), (468, 160 + 286 * k), (486, 160 + 286 * k)], OK, 1, 8); tag(cx, "плодно тяло", 330, 256, k, OK, 34)
    tag(cx, "мицел", 1010, 610, ap(t, v("мицел")), VIOLET, 38); scope(cx, 1150, 210, 78, ap(t, v("мицел") + .5), "bas", t); cx.pop_group_to_source(); cx.paint_with_alpha(ap(t, c0, .5)); cx.restore()

# ---------- 7. Двойници ----------
def scene_twins(cx, t, T):
    head(cx, "Двойници"); w = lambda s, n=1: W_(T, "f1", s, n); v = lambda s, n=1: W_(T, "f2", s, n); u = lambda s, n=1: W_(T, "f3", s, n); c0 = T["f2"][0] - .45; c1 = T["f3"][0] - .45
    if t < c0 + .5:
        cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); bg(cx, (.58, .78, .90), (.82, .92, .86), 560); F.far_trees(cx, 560, 1, (.44, .64, .48)); ground(cx, 556); kv = ap(t, w("калъфче") - .5, .7)
        if kv > 0: ell(cx, 950, 610, 130 * kv, 86 * kv, (.78, .66, .52)); F.grass_line(cx, 556, 1, 800, 1100)
        a = ap(t, w("ядливи") - .1); b = ap(t, w("отровен") - .1); S = 1.78; age = ap(t, w("кафява") - .5, 1.0); pop(cx, 350, 556, a, pechurka, age, sc=S); pop(cx, 950, 556, b, muhomorka, kv, sc=S)
        k = ap(t, w("двоиник")); arr(cx, 640, 400, 560, 400, k, INK); arr(cx, 640, 400, 720, 400, k, INK); tag(cx, "двойници", 640, 352, k, INK, 32)
        tag(cx, "печурка", 350, 166, ap(t, w("печурката")), INK, 38); tag(cx, "ядлива", 112, 250, ap(t, w("ядлива")), OK, 34); tag(cx, "бяла мухоморка", 950, 166, ap(t, w("бялата")), INK, 38); tag(cx, "смъртоносна", 1138, 486, ap(t, w("смъртоносна")), BAD, 32)
        kr = ap(t, w("розова") - .1); lab(cx, "розова", 120, 400, kr, 250, 366, (.80, .34, .42), 30); tag(cx, "после кафява", 128, 464, ap(t, w("кафява") - .1), BROWN, 27); lab(cx, "бяла", 1180, 400, ap(t, w("бяла,") - .1), 1046, 366, (.40, .46, .54), 32); lab(cx, "бяло калъфче", 706, 664, ap(t, w("калъфче") - .1), 880, 616, BAD, 32); cx.restore()
    k = ap(t, c0, .5)
    if k > 0 and t < c1 + .5:
        cx.save(); cx.push_group(); bg(cx, (.99, .93, .88), (.97, .90, .84)); tag(cx, "2 опасни заблуди", 640, 158, ap(t, v("две опасни")), BAD, 34)
        for i, (x0, wd, l1, l2, tr) in enumerate(((50, "отровните", "„Отровните гъби", "миришат лошо“", "ухаят"), (660, "червеите", "„Червеите не ядат", "отровните гъби“", "ядат ги"))):
            kk = ap(t, v("първата" if i == 0 else "втората"))
            if kk <= 0: continue
            cx.save(); cx.translate(0, 30 * (1 - kk)); rect(cx, x0, 186, 570, 516, WHITE, kk, INK, 3.5, 24); q = ap(t, v(wd) - .15); text(cx, l1, x0 + 285, 240, 36, INK, q, "c"); text(cx, l2, x0 + 285, 284, 36, INK, q, "c"); notrue(cx, x0 + 285, 344, ap(t, v(wd) - .2, .3))
            g = ap(t, v(tr) - .5 if i == 0 else v(tr) - .1)
            if i == 0:
                cx.save(); cx.new_path(); rrect(cx, x0 + 3, 392, 564, 307, 22); cx.clip(); rect(cx, x0, 392, 570, 310, (.80, .91, .86), g); ground(cx, 668, x0, 570, 60) if g > .5 else None; pop(cx, x0 + 285, 668, g, muhomorka, 0, sc=1.12)
                for j in range(4):
                    e = ap(t, v("ухаят") + .15 * j)
                    if e > 0: X = x0 + (84, 158, 412, 486)[j]; line(cx, [(X + 10 * math.sin(m * .55 + t * 1.5), 560 - m * 8 * e) for m in range(13)], (.93, .50, .66), .9, 6); pop(cx, X, 602, e, flower, ((.96, .66, .76), (.72, .62, .92), (.98, .80, .50), (.96, .66, .76))[j], sc=1.5)
                cx.restore()
            else:
                cx.save(); cx.new_path(); rrect(cx, x0 + 3, 392, 564, 307, 22); cx.clip(); rect(cx, x0, 392, 570, 310, (.80, .91, .86), g); ground(cx, 668, x0, 570, 60) if g > .5 else None; pop(cx, x0 + 285, 668, g, muhomorka, 0, sc=1.12); bt = max(0, t - v("ядат ги"))
                for j, (dx, dy, R) in enumerate(((-52, 484, 13), (18, 462, 16), (62, 500, 12), (-14, 506, 10), (0, 600, 9))): e = ap(bt, .25 * j + .1); circ(cx, x0 + 285 + dx, dy, R * e, (.55, .42, .32), 1, INK, 2.5)
                for j, (dx, dy, fl) in enumerate(((-138, 498, 1), (150, 478, -1), (-120, 640, 1))): e = ap(bt, .1 + .25 * j, .6); cx.save(); cx.translate(x0 + 285 + dx - fl * 90 * (1 - e), dy); cx.scale(fl * 1.05, 1.05); faded(cx, e, lambda: worm(cx, t, abs(math.sin(t * 6)))); cx.restore()
                cx.restore()
            cx.restore()
        cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()
    k = ap(t, c1, .5)
    if k <= 0: return
    cx.save(); cx.push_group(); cx.rectangle(0, 106, W, 614); cx.clip(); bg(cx, (.66, .84, .94), (.90, .95, .88), 580); F.far_trees(cx, 580, 1, (.52, .70, .54)); ground(cx, 576); S = 1.75; ell(cx, 300, 626, 118, 76, (.78, .66, .52)); F.grass_line(cx, 576, 1, 160, 440); cx.save(); cx.translate(300, 576); cx.scale(S, S); muhomorka(cx, 1); cx.restore()
    one = ap(t, u("един")); m = u("няколко"); BL = (("шапка: бяла", 580, 208, 420, 262), ("пластинки: бели", 610, 306, 436, 374), ("пръстенче", 600, 412, 352, 468), ("основа: с калъфче", 580, 640, 374, 640))
    for i, (s, x, y, a, b) in enumerate(BL): e = one if i == 0 else ap(t, m - .1 + .3 * (i - 1)); lab(cx, s, x, y, e, a, b, INK, 30)
    tag(cx, "бяла мухоморка: смъртоносна", 300, 152, ap(t, c1 + .3), BAD, 30); text(cx, "?", 752, 226, 60, BAD, ap(t, u("не стига")) * (1 - ap(t, m, .3)), "c")
    kp = ap(t, u("с човек") - .2, .6)
    if kp > 0: cx.save(); cx.translate(0, 26 * (1 - kp)); art.person(cx, 1130, 508, 1.02, kp, dict(hair=(.80, .80, .80), shirt=(.30, .48, .34), pants=(.35, .33, .30), kind="grandpa"), "smile", arms={"l": dict(hand=(-70, -96))}); cx.restore()
    kb = ap(t, u("бере") - .2); 
    if kb > 0: art.person(cx, 900, 536, .82, kb, art.BOY, "smile", arms={"r": dict(hand=(62, -36))}); pop(cx, 1000, 548, kb, basket, sc=.46)
    k2 = ap(t, u("само")); pop(cx, 990, 214, k2, lambda c: (rect(c, -218, -52, 436, 104, BAD, 1, WHITE, 7, 20), text(c, "Не бери сам", 0, 21, 60, WHITE, 1, "c"))); tag(cx, "познава гъбите", 1110, 660, ap(t, u("познава", 2)), OK, 30); cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

# ---------- 8. Спри и помисли ----------
def scene_you(cx, t, T):
    head(cx, "Сега ти"); w = lambda s, n=1: W_(T, "s1", s, n); v = lambda s, n=1: W_(T, "s2", s, n); bg(cx, (.94, .92, .98), (.97, .96, .99)); c0, c1 = T["s1"][1], T["s2"][0]; X3 = (230, 640, 1050); k0 = [w("първата"), w("втората"), w("третата")]
    for i, kd in enumerate(("yeast", "mucor", "bas")): k = ap(t, k0[i] - .1); scope(cx, X3[i], 318, 160, k, kd, t if t < c0 else c0); pop(cx, X3[i] - 150, 172, k, lambda c, i=i: (circ(c, 0, 0, 32, VIOLET, 1, WHITE, 4), text(c, str(i + 1), 0, 14, 40, WHITE, 1, "c")))
    kn = ap(t, w("коя от") - .1); cols = {"мухълова": BLUE, "торбеста": ACCENT, "базидиева": OK}
    for i, (nm, sl, wd) in enumerate((("мухълова", 1, "мухъл"), ("торбеста", 0, "торбеста"), ("базидиева", 2, "базидиева"))): m = go(t, v(wd) - .2, .7); tag(cx, nm, lerp(230 + i * 270, X3[sl], m), lerp(640, 556, m), kn, cols[nm], 36); tick(cx, X3[sl] + 146, 470, 26, ap(t, v(wd) + .5), OK, 12)
    tag(cx, "дрожда", 230, 632, ap(t, v("дрожда")), INK, 30); countdown(cx, t, c0, c1, ap(t, w("спри")) * (1 - ap(t, c1 - .2, .4)), 1110, 626, 50)

# ---------- 10. Да повторим ----------
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); x2 = lambda s, n=1: W_(T, "x2", s, n); c2 = T["x2"][0] - .4; bg(cx, (.94, .95, .98), (.97, .97, .98)); g = ap(t, w("в гората") - .3, .6)
    scope(cx, 200, 280, 122, ap(t, w("мухъловите") - .1), "mucor", t); tag(cx, "мухълови", 200, 452, ap(t, w("мухъловите")), BLUE, 32); tag(cx, "без стени", 200, 504, ap(t, w("без напречни")), INK, 26)
    scope(cx, 530, 280, 122, ap(t, w("една клетка") - .1), "yeast", t); scope(cx, 762, 280, 122 * .98, ap(t, w("или") + .1), "asco", t); tag(cx, "торбести", 646, 452, ap(t, w("торбестите")), ACCENT, 32); tag(cx, "1 клетка", 530, 504, ap(t, w("една клетка")), INK, 26); tag(cx, "стени", 762, 504, ap(t, w("или с")), INK, 26)
    scope(cx, 1090, 280, 122, ap(t, w("базидиевите") - .1), "bas", t, ap(t, w("две"))); tag(cx, "базидиеви", 1090, 452, ap(t, w("базидиевите")), OK, 32); tag(cx, "стени и 2 ядра", 1090, 504, ap(t, w("стени", 3)), INK, 26)
    if g > 0: cx.save(); cx.rectangle(0, 528, W, 192); cx.clip(); cx.push_group(); vgrad(cx, 528, 680, (.62, .82, .92), (.88, .94, .88)); F.far_trees(cx, 690, 1, (.50, .70, .54)); ground(cx, 686); [(cx.save(), cx.translate(x, 688), cx.scale(.68, .68), fn(cx), cx.restore()) for x, fn in ((210, lambda c: pechurka(c, .3)), (400, lambda c: muhomorka(c, 0)))]; cx.pop_group_to_source(); cx.paint_with_alpha(g); cx.restore(); tag(cx, "1 белег не стига", 830, 630, ap(t, w("един белег")), BAD, 42)
    k = ap(t, c2, .5)
    if k > 0:
        cx.save(); cx.push_group(); cx.rectangle(0, 106, W, 614); cx.clip(); bg(cx, (.58, .78, .90), (.86, .94, .88), 600); F.far_trees(cx, 600, 1, (.44, .64, .48)); [F.tree(cx, x, 600, 330, 1) for x in (60, 1225)]; ground(cx, 596); a = ap(t, x2("две")); [pop(cx, x, 598, ap(t, x2("две") + d), fn, sc=1.55) for x, d, fn in ((290, 0, lambda c: pechurka(c, .35)), (990, .25, lambda c: muhomorka(c, 0)))]
        kb = ap(t, x2("кошницата") - .5); pop(cx, 640, 560, kb, basket, sc=1.15); text(cx, "?", 640, 420, 120, VIOLET, ap(t, x2("коя")), "c"); tag(cx, "раздел „Оживи урока“", 640, 180, ap(t, x2("твои")), VIOLET, 42); cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

SCENES = [(["a0", "a1"], scene_open), (["m1"], scene_myth), (["b1", "b2"], scene_mold), (["c1", "c2"], scene_asco), (["d1", "d2"], scene_ergot), (["e1", "e2"], scene_basid), (["f1", "f2", "f3"], scene_twins), (["s1", "s2"], scene_you), (["m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
