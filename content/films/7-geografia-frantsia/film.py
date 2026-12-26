# Филмче „Франция“ (география 7 кл., Анубис, стр. 59) — пътуване с влак: картата стои вляво, влакът минава по спирките, вдясно е прозорецът му
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-geografia-frantsia/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from frantsia import *
SUBJ, TITLE = "География и икономика · 7. клас", "Франция"
at, W_ = make_sync(LINES, os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
A = lambda t, T, k, w, n=1, d=.45, dt=0.0: ap(t, W_(T, k, w, n) + dt, d)
S = STOP
def trip(t, pts):
    """pts = [(секунда, място по линията)] → къде е влакът; движи се плавно"""
    if t <= pts[0][0]: return pts[0][1]
    for (a, p), (b, q) in zip(pts, pts[1:]):
        if t < b: u = (t - a) / (b - a); return lerp(p, q, u * .5 + ease(u) * .5)
    return pts[-1][1]
def spd(t, a, b, v=140):
    """изминат път, когато влакът потегля в a и спира в b"""
    return v * (b - a) * ease(max(0, min(1, (t - a) / (b - a)))) if b > a else 0
def seen(cx, upto):
    """каквото вече е научено, остава на картата"""
    x, y = MP(2.35, 48.86)
    if upto >= 1: dot(cx, 2.35, 48.86, "Париж", 1, 48, -10)
    if upto >= 2:
        for lo, la in ((1.9, 49.95), (2.9, 50.0)): x, y = MP(lo, la); [wheat(cx, x + i * 7, y + 22, 1, 0, .52) for i in range(4)]
        x, y = MP(-.55, 45.55); pop(cx, x + 14, y - 4, 1, grapes, sc=.52)
        x, y = MP(-2.4, 48.3); pop(cx, x, y + 16, 1, cow, sc=.32)
    if upto >= 3:
        for r in RANGES: ranges(cx, r, 1.6)
        for r in RIVERS: river(cx, r, 1, False)
    if upto >= 4: dot(cx, 5.37, 43.3, "Марсилия", 1, 0, 30, 20)
    if upto >= 5: dot(cx, 1.44, 43.6, "Тулуза", 1, -48, 6, 20); x, y = MP(1.44, 43.6); pop(cx, x + 34, y - 26, 1, plane, sc=.16)

# ---------- 1. Увод: влакът лети ----------
def c_mount(cx): cx.save(); cx.translate(0, 62); cx.scale(.44, .44); alpsv(cx); cx.restore()
def c_vine(cx): [vine(cx, x, 66, 1, 0, .98) for x in (-50, 50)]
def c_plane(cx): cx.save(); cx.scale(.44, .44); cx.rotate(-.12); plane(cx); cx.restore()
def c_city(cx): cx.save(); cx.translate(0, 66); cx.scale(.38, .38); eiffel(cx); cx.restore(); [rect(cx, x, 66 - h, 30, h, (.96, .88, .72), 1, INK, 2) for x, h in ((-96, 54), (-64, 72), (38, 66), (70, 48))]
def scene_open(cx, t, T):
    head(cx, ""); w = lambda s, n=1: W_(T, "a0", s, n); cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); d = 330 * t
    vgrad(cx, 106, 520, (.45, .72, .95), (.95, .97, .98)); clouds(cx, -t * 3, 0, W, [(.1, 200, 1.0, 9), (.45, 158, .7, 7), (.8, 232, .9, 10)])
    cx.save(); cx.translate(0, 0); cx.scale(W / WW, 1); hillsb(cx, d * .08, 540, 150, (.62, .76, .66), 5, 1); hillsb(cx, d * .2, 556, 96, (.48, .70, .42), 6, 4); cx.restore(); rect(cx, 0, 552, W, 170, (.62, .77, .42))
    for i in range(9): x = (i * 190 - d * .55) % 1710 - 160; rect(cx, x - 4, 530, 9, 36, WOOD, 1, INK, 1.5); circ(cx, x, 514, 25, (.30, .56, .30), 1, INK, 2)
    x = lerp(-420, 760, go(t, .3, 2.6)) + 10 * math.sin(t * .8); track(cx, 0, W, 640, d); cx.save(); cx.translate(x, 640); cx.scale(1.12, 1.12); tgv(cx, d, 4, True); cx.restore()
    for i in range(6): y = 566 + i * 13; x1 = (i * 317 - d * 1.5) % 1600 - 200; line(cx, [(x1, y), (x1 + 90, y)], WHITE, .5 * ap(t, w("лети")), 3)
    k = A(t, T, "a0", "билет", dt=-.1); out = ap(t, w("планини") - .5, .4)
    def ticket(cx): cx.rotate(-.05); rect(cx, -170, -62, 340, 124, (1, .97, .88), 1, INK, 3, 12); line(cx, [(84, -58), (84, 58)], MUTED, 1, 2); tricolor(cx, -152, -40, 62, 42, 1, 0); text(cx, "БИЛЕТ", -78, -8, 40, INK); text(cx, "за влак", -78, 28, 24, MUTED); text(cx, "7.", 127, 12, 44, ACCENT, 1, "c")
    pop(cx, 260, 220 - 10 * out, k * (1 - out), ticket); tag(cx, "300 км/ч", 660, 236, A(t, T, "a0", "триста") * (1 - out), ACCENT, 54)
    k = A(t, T, "a0", "франция") * (1 - out)
    if k > 0: cx.save(); cx.translate(1040, 236); cx.scale(.24 * k, .24 * k); cx.translate(-MP(2.5, 46.6)[0], -MP(2.5, 46.6)[1]); pth(cx, rings(METRO), MP); cx.set_source_rgb(*FRC); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(12); cx.stroke(); cx.restore()
    for i, (fn, wd) in enumerate(((c_mount, "планини"), (c_vine, "лозя"), (c_plane, "самолети"), (c_city, "голям град"))):
        k = A(t, T, "a0", wd, dt=-.1); m = go(t, w("повече от") - .9, .8); xx, yy, s = lerp(182 + i * 305, 120 + i * 172, m), lerp(250, 188, m), lerp(1, .55, m)
        def crd(cx, fn=fn): rect(cx, -134, -94, 268, 188, WHITE, 1, INK, 3, 18); cx.save(); cx.new_path(); rrect(cx, -132, -92, 264, 184, 17); cx.clip(); vgrad(cx, -92, 92, (.74, .88, .97), (.97, .98, .98), -132, 264); rect(cx, -132, 64, 264, 30, (.66, .80, .48)); fn(cx); cx.restore()
        pop(cx, xx, yy, k, crd, sc=s)
    k = A(t, T, "a0", "сто мили", dt=-.1); tag(cx, "> 100 милиона туристи", 1000, 196, k, FR, 34)
    for i in range(9): tourist(cx, 1210 - i * 78, 470, .56, i, ap(t, w("сто мили") + .15 * i), t)
    cx.restore()

# ---------- 2. Мит или факт ----------
def mythpic(cx, t, T, m):
    head(cx, "Мит или факт?"); rect(cx, 0, 106, W, 614, (.86, .93, .97)); w = lambda s, n=1: W_(T, m, s, n); f0 = w("франция"); b0 = w("бразилия")
    rect(cx, 0, 636, W, 84, (.70, .82, .52)); d = 200 * t; track(cx, 0, W, 686, 0); x = (t * 120 + (500 if m == "m2" else 100)) % 2300 - 200; cx.save(); cx.translate(x, 686); cx.scale(.62, .62); tgv(cx, x * 1.6, 2, True); cx.restore()
    k = ap(t, f0 - .1)
    if k > 0: cx.save(); cx.translate(250, 330); s = .62 * back(k); cx.scale(s, s); cx.translate(-MP(2.5, 46.6)[0], -MP(2.5, 46.6)[1]); pth(cx, rings(METRO), MP); cx.set_source_rgb(*FRC); cx.fill_preserve(); cx.set_source_rgb(*OK); cx.set_line_width(6); cx.stroke(); cx.restore(); tag(cx, "Франция", 250, 340, k, INK, 32)
    k = ap(t, b0 - .1); pop(cx, 682, 340, k, brazil, sc=1.12); tag(cx, "Бразилия", 690, 334, k, INK, 32)
    k = ap(t, w("граница") - .1); g = 6 * math.sin(t * 2)
    if k > 0:
        cx.set_dash([18, 12], -t * 14); line(cx, [(474, 190), (474, 190 + 300 * k)], FR, 1, 9); cx.set_dash([]); tag(cx, "граница", 474, 560, k, FR, 28)
    sign(cx, 930, 640, ap(t, w("мит")), "МИТ", BAD, 1.05); sign(cx, 1150, 640, ap(t, w("факт")), "ФАКТ", OK, 1.05)
    k = ap(t, w("запомни") if m == "m1" else b0 + .5)
    if k > 0: circ(cx, 1044, 250, 82, VIOLET, .15 * k); text(cx, "?", 1044, 294, 128 + g, VIOLET, k, "c")
def scene_myth(cx, t, T): mythpic(cx, t, T, "m1")
def scene_fact(cx, t, T):
    m0 = T["m2"][0]; f1 = m0 + 7.95; z0 = m0 + 8.7
    if t < z0 - .3:
        mythpic(cx, t, T, "m2"); tick(cx, 1150, 376, 34, ap(t, f1), OK, 14); return
    head(cx, "Факт!"); z = max(0, min(1, (t - z0) / 3.0)); jb = m0 + 13.55; P = atlantic(cx, z, go(t, jb, 1.2), t, .5 + .5 * math.sin(t * 2.5)); q = lambda lo, la: P([[lo, la]])[0]
    k = ap(t, z0 + 2.7); x, y = q(-53.1, 3.9); mlabel(cx, "Френска Гвиана", x, y, k, OK, 27); x, y = q(-53.2, 1.0); mlabel(cx, "Бразилия", x, y, k, INK, 26); x, y = q(-51.6, 5.6); mlabel(cx, "Атлантически океан", x - 40, y, k, BLUE, 20)
    mlabel(cx, "Франция", *q(2.4, 46.6), 1 - ap(t, z0 + .7, .4), INK, 26); mlabel(cx, "Южна Америка", 330, 590, ap(t, z0 + 1.0) * (1 - ap(t, z0 + 2.3, .3)), INK, 28)
    def view(cx):
        k = ap(t, jb - .25, .6)
        v_paris(cx, t)
        if k > 0: cx.save(); cx.new_path(); cx.rectangle(0, WH * (1 - k), WW, WH * k); cx.clip(); jungle(cx, t); cx.restore()
    window(cx, view); k = ap(t, m0 + 11.2); pop(cx, 750, 560, k * (1 - ap(t, jb - .3, .3)), lambda c: tricolor(c, 0, -50, 120, 80, 1, t)); kj = ap(t, jb + .4)
    if kj > 0:
        for x, fl in ((806, "fr"), (1110, "br")):
            pv.flagpole(cx, x, 470, 640, kj)
            if fl == "fr": tricolor(cx, x + 3, 474, 104, 68, kj, t)
            else: rect(cx, x + 3, 474, 104, 68, (.05, .58, .28), kj, INK, 2); poly(cx, [(x + 11, 508), (x + 55, 480), (x + 99, 508), (x + 55, 536)], (1, .86, .10), kj); circ(cx, x + 55, 508, 16, (.06, .18, .50), kj)
    tag(cx, "ФАКТ!", 956, 196, 1, OK, 44)

# ---------- 3. Париж ----------
def scene_paris(cx, t, T):
    head(cx, "Париж"); w = lambda s, n=1: W_(T, "b1", s, n); v = lambda s, n=1: W_(T, "b2", s, n); basemap(cx)
    big = go(t, w("най") - .1) * (1 - .55 * ap(t, w("на запад")))
    france_glow(cx, big); river(cx, "Сена", go(t, w("сена") - .3, 1.2)); mlabel(cx, "най-голямата", *MP(2.6, 46.75), ap(t, w("голямата")), OK, 27); mlabel(cx, "в Западна Европа", *MP(2.6, 46.0), ap(t, w("западна")), OK, 21)
    dot(cx, 2.35, 48.86, "Париж", ap(t, w("париж") - .1), 48, -12, 25)
    mlabel(cx, "Атлантически", *MP(-3.4, 45.35), ap(t, w("атланти")), BLUE, 21); mlabel(cx, "океан", *MP(-3.4, 44.75), ap(t, w("океан")), BLUE, 21); mlabel(cx, "Средиземно море", *MP(5.2, 42.35), ap(t, w("средизе")), BLUE, 21)
    mlabel(cx, "Ла Манш", *MP(-1.6, 50.0), ap(t, w("ла манш")), BLUE, 21); mlabel(cx, "Великобритания", *MP(-1.3, 51.35), ap(t, w("великобр")), INK, 21); x, y = MP(-3.2, 43.95); boat(cx, x + 8 * math.sin(t * .4), y + 20, t, .8)
    route(cx, trip(t, [(T["b2"][0] + 4, S["paris"]), (T["b2"][1] + 2.2, S["paris"] + .028)]))
    def view(cx):
        v_paris(cx, t, ap(t, v("градове"), .8)); president(cx, ap(t, v("президент") - .2, .6), t) if False else None
    window(cx, view)
    k = ap(t, v("президент") - .25, .6)
    if k > 0: cx.save(); cx.new_path(); rrect(cx, WX + 17, WY + 17, WW - 34, WH - 34, 38); cx.clip(); cx.translate(WX + 170, WY + 516); president(cx, k, t); cx.restore()
    tag(cx, "президент", WX + 170, WY + 554, ap(t, v("президент")), INK, 26); k0 = v("пет")
    for i in range(5):
        k = ap(t, k0 - .2 + i * .13); pop(cx, WX + 330 + i * 50, WY + 262, k, lambda c, i=i: (rect(c, -21, -22, 42, 46, WHITE, 1, INK, 2.5, 6), rect(c, -21, -22, 42, 13, FR, 1, INK, 2, 5), text(c, str(i + 1), 0, 17, 24, INK, 1, "c")))
    tag(cx, "5 години", WX + 430, WY + 222, ap(t, k0 - .1), FR, 26)
    tag(cx, "67 милиона души", WX + 416, WY + 344, ap(t, v("шейсет")), VIOLET, 28)
    for i in range(6): k = ap(t, v("шейсет") + .1 * i); cx.save(); cx.new_path(); rrect(cx, WX + 17, WY + 17, WW - 34, WH - 34, 38); cx.clip(); bustle(cx, WX + 316 + i * 48, WY + 570, .62, i, k); cx.restore()

# ---------- 4. Равнините ----------
def scene_plain(cx, t, T):
    head(cx, "Равнините"); w = lambda s, n=1: W_(T, "c1", s, n); v = lambda s, n=1: W_(T, "c2", s, n); basemap(cx); river(cx, "Сена", 1, False)
    kp = ap(t, w("равнини") - .4, .8)
    for lo, la, a, b in ((2.2, 49.7, 92, 40), (-.2, 47.6, 96, 62), (-.2, 44.9, 58, 64)): x, y = MP(lo, la); cx.save(); cx.translate(x, y); cx.scale(a, b); cx.new_path(); cx.arc(0, 0, 1, 0, TAU); cx.restore(); cx.set_source_rgba(.98, .92, .50, .62 * kp); cx.fill()
    seen(cx, 1)
    mlabel(cx, "равнини", *MP(-1.5, 47.55), kp, (.52, .40, .04), 22); kw = ap(t, w("влажен") - .5)
    for i in range(3):
        if kw > 0: x, y = MP(-4.6, 48.1 - i * 1.15); f = (t * .35 + i * .3) % 1; arrow(cx, x + 34 * f - 24, y + 14, x + 34 * f + 40, y + 14, kw, BLUE, 7)
    for i in range(4): k = ap(t, w("пшеница") - .2 + .12 * i); x, y = MP(1.9 + i * .32, 49.98); wheat(cx, x, y + 24, k, t, .6)
    x, y = MP(-.55, 45.55); pop(cx, x + 14, y - 4, ap(t, w("лозя") - .1), grapes, sc=.52); x, y = MP(-2.4, 48.3); pop(cx, x, y + 16, ap(t, v("стада")), cow, t, sc=.32)
    x, y = MP(.6, 46.6); pop(cx, x, y + 26, ap(t, w("царевица")), corn, 0, 0, 1, t, .5)
    route(cx, trip(t, [(0, S["paris"] + .028), (w("на север", 2), S["north"]), (w("по на юг"), S["west"]), (T["c1"][1], S["vine"] - .02), (T["c2"][1] + 2.2, S["vine"] + .03)]))
    c0 = T["c2"][0] - .35
    def view(cx):
        dist = 60 * t; sky(cx, t, v=16); kr = ap(t, w("влажен") - .3) * (1 - ap(t, w("на север", 2) - .2, .6)); 
        if kr > 0: cloud(cx, 150 + 14 * t, 128, 1.7, kr, (.62, .68, .78)); [line(cx, [(90 + 14 * t + i * 24, 166 + (t * 130 + i * 37) % 130), (84 + 14 * t + i * 24, 182 + (t * 130 + i * 37) % 130)], BLUE, .7 * kr, 4) for i in range(7)]
        art.sun(cx, 500, 96, 38, 1, t) if hasattr(art, "sun") else None
        hillsb(cx, dist * .12, 330, 52, (.56, .74, .50), 5, 2); rect(cx, 0, 322, WW, 260, (.66, .80, .46))
        if t < c0:
            kk = ap(t, w("пшеница") - .25, .9); rect(cx, 0, 322, WW, 72, (.94, .80, .38), kk); [wheat(cx, (i * 21 - dist * .3) % 640 - 20, 386 + (i % 3) * 5, kk, t, .95) for i in range(31)] if kk > 0 else None
            kk = ap(t, w("царевица") - .1, .8); rect(cx, 0, 396, WW, 82, (.52, .68, .34), kk); [corn(cx, (i * 53 - dist * .6) % 640 - 20, 476, kk, t, .84) for i in range(12)] if kk > 0 else None
            kk = ap(t, w("лозя") - .1, .7); rect(cx, 0, 478, WW, 100, (.70, .56, .38), kk); [vine(cx, (i * 118 - dist * 1.0) % 708 - 54, 570, kk, t, 1.0) for i in range(6)] if kk > 0 else None
        else:
            for i in range(26): x = (i * 71 - dist * .6 * 0 + 13 * (i % 5)) % 620; y = 350 + (i * 53) % 210; line(cx, [(x, y), (x + 4, y - 11)], (.40, .62, .28), 1, 3); line(cx, [(x + 6, y), (x + 9, y - 9)], (.40, .62, .28), 1, 3)
            for i, (x, y, s, dl) in enumerate(((430, 404, .78, .1), (170, 424, .86, 0), (330, 520, 1.18, .5))): g = go(t, v("пасат") - .5 + dl if False else c0 + .2 + dl, 2.2); cx.save(); cx.translate(lerp(-160, x, g) + 3 * t % 40 * 0, y); cx.scale(s, s); cow(cx, t + i, t if g < 1 else 0, *((((.60, .36, .22), (.96, .95, .92)),)[0] if i == 1 else ())); cx.restore()
    window(cx, view)
    k = ap(t, w("вино") - .2) * (1 - ap(t, c0 - .1, .3))
    if k > 0:
        m = ap(t, w("втора") - .1); mi = ap(t, w("италия") - .1); rect(cx, WX + 40, WY + 36, 520, 226, WHITE, .93 * k, INK, 3, 20)
        cx.save(); cx.translate(WX + 170, WY + 168); cx.scale(back(k), back(k)); bottle(cx); cx.restore(); tricolor(cx, WX + 64, WY + 60, 60, 40, k, t); pop(cx, WX + 262, WY + 160, m, medal, 2, SILV, sc=1.25)
        if mi > 0: [rect(cx, WX + 400 + i * 24, WY + 60, 24, 44, c, mi) for i, c in enumerate(((0, .57, .27), WHITE, (.81, .17, .22)))]; rect(cx, WX + 400, WY + 60, 72, 44, WHITE, 0, None); pop(cx, WX + 436, WY + 166, mi, medal, 1, GOLD, sc=1.0); text(cx, "Италия", WX + 436, WY + 246, 26, INK, mi, "c"); cx.new_path(); cx.rectangle(WX + 400, WY + 60, 72, 44); cx.set_source_rgba(*INK, mi); cx.set_line_width(2); cx.stroke()
    k = ap(t, v("първа") - .15)
    if k > 0: pop(cx, WX + 118, WY + 166, k, medal, 1, GOLD, sc=1.35); tag(cx, "по говеда", WX + 118, WY + 254, k, INK, 26)
    for i, (x, kd) in enumerate(((290, 0), (440, 1))): pop(cx, WX + x, WY + 180, ap(t, v("сирена") - .15 + .2 * i), cheese, kd, sc=1.15)

# ---------- 5. Планини и реки ----------
def scene_mount(cx, t, T):
    head(cx, "Планини и реки"); w = lambda s, n=1: W_(T, "d1", s, n); v = lambda s, n=1: W_(T, "d2", s, n); basemap(cx); seen(cx, 2)
    ks = (ap(t, w("централния") - .2, 1.0) * 1.6, ap(t, w("алпите") - .3, 1.0) * 1.6, ap(t, w("пирине") - .3, 1.0) * 1.6)
    for r, k in zip(("massif", "alps", "pyr"), (w("централния"), w("алпите"), w("пирине"))): ranges(cx, r, max(0, (t - k + .2)))
    for n, wd in (("Сена", "сена"), ("Лоара", "лоара"), ("Гарона", "гарона"), ("Рона", "рона")): river(cx, n, go(t, W_(T, "d2", wd, 2 if n == "Рона" else 1) - .25, 1.0), False)
    mlabel(cx, "Централен масив", *MP(3.1, 44.05), ap(t, w("централния")), INK, 19) if t < v("гарона") - .4 else None; mlabel(cx, "Алпи", *MP(7.75, 45.35), ap(t, w("алпите")), INK, 21); mlabel(cx, "Пиренеи", *MP(-.5, 42.2), ap(t, w("пирине")), INK, 21); mlabel(cx, "Испания", *MP(-2.0, 41.5), ap(t, w("испания")), MUTED, 21)
    route(cx, trip(t, [(0, S["vine"] + .03), (w("алпите") - 1.5, S["massif"]), (w("пирине"), S["alps"] - .02), (T["d2"][1] + 2.2, S["alps"] + .05)]))
    for n, wd in (("Сена", "сена"), ("Лоара", "лоара"), ("Гарона", "гарона"), ("Рона", "рона")): mlabel(cx, n, *MP(*RIVERS[n][1]), ap(t, W_(T, "d2", wd, 2 if n == "Рона" else 1)), RIV, 21)
    def view(cx):
        sky(cx, t, (.42, .70, .95)); up = lambda k: 330 * (1 - ease(k))
        for fn, x, wd, s in ((alpsv, 404, "алпите", .98), (pyrv, 150, "пирине", .92)):
            k = ap(t, w(wd) - .3, 1.1)
            if k > 0: cx.save(); cx.translate(x, 420 + up(k)); cx.scale(s, s); fn(cx); cx.restore()
        rect(cx, 0, 414, WW, 170, (.56, .72, .42)); k = ap(t, w("централния") - .3, 1.1); m = go(t, w("алпите") - .9, 1.0); mm = go(t, w("пирине") - .9, .9)
        if k > 0: cx.save(); cx.translate(lerp(300, 230, m), lerp(420, 452, m) + up(k)); cx.scale(lerp(1.3, .82, m), lerp(1.3, .82, m)); massifv(cx); cx.restore()
        rect(cx, 0, 450, WW, 130, (.52, .70, .38)); k = go(t, v("четири") - .3, 1.4)
        if k > 0:
            cx.save(); cx.rectangle(0, 440, WW * k, 140); cx.clip(); cx.new_path(); cx.move_to(0, 476); cx.curve_to(180, 446, 300, 530, 600, 480); cx.line_to(600, 530); cx.curve_to(300, 580, 180, 496, 0, 532); cx.close_path(); fillp(cx, RIV, 1, INK, 2.5)
            for i in range(9): f = (t * .09 + i / 9) % 1; x = 600 * f; y = 503 + 27 * math.sin(f * 5.2 - 1.1) * (1 if f > .25 else .6); line(cx, [(x, y), (x + 30, y + 3)], WHITE, .7, 4)
            cx.restore()
        for i in range(7): x = (i * 104 - 26 * t) % 728 - 60; rect(cx, x - 4, 548, 8, 22, WOOD, 1, INK, 1.5); poly(cx, [(x - 24, 552), (x, 484), (x + 24, 552)], (.20, .46, .28), 1, INK, 2)
    window(cx, view); kk = ap(t, w("монблан") - .1); pv.flagpole(cx, WX + 430, WY + 88, WY + 128, kk); tag(cx, "Монблан", WX + 430, WY + 88, kk, FR, 30)
    tag(cx, "Централен масив", WX + 300 - 90 * go(t, w("алпите") - .9, 1.0), WY + lerp(226, 512, go(t, w("алпите") - .9, 1)), ap(t, w("централния")) * (1 - ap(t, v("четири") - .4, .3)), INK, 24); tag(cx, "Алпи", WX + 510, WY + 246, ap(t, w("алпите")), INK, 28); tag(cx, "Пиренеи", WX + 130, WY + 262, ap(t, w("пирине")), INK, 26)

# ---------- 6. Марсилия ----------
def scene_sea(cx, t, T):
    head(cx, "Средиземно море"); w = lambda s, n=1: W_(T, "e1", s, n); basemap(cx); seen(cx, 3); mlabel(cx, "Средиземно море", *MP(5.2, 41.75), ap(t, w("средизе")), BLUE, 22)
    route(cx, trip(t, [(0, S["alps"] + .05), (w("тук"), S["mars"] - .01), (w("най"), S["mars"]), (T["e1"][1] + 2.2, S["mars"] + .03)])); dot(cx, 5.37, 43.3, "Марсилия", ap(t, w("марсилия") - .1), 0, 34, 24);
    def view(cx):
        kh = ap(t, w("горещо") - .3, .8); vgrad(cx, 0, 420, mix((.50, .78, .97), (.34, .66, .96), kh), mix((.94, .97, .99), (1, .93, .76), kh), 0, WW); glow(cx, 500, 104, 190, (1, .84, .30), .7 * kh); art.sun(cx, 500, 104, 46 + 10 * kh, 1, t); clouds(cx, t, 0, WW, [(.15, 80, .7, 6)], .85 * (1 - .5 * kh))
        km = ap(t, w("марсилия") - .5, .8); water(cx, 372, WH, t, (.26, .62, .84), (.10, .40, .70))
        cx.new_path(); cx.move_to(-10, WH); cx.line_to(-10, 480); cx.curve_to(80, 470, 170, 510, 270, WH); cx.close_path(); fillp(cx, (.95, .86, .60), 1, INK, 2.5); tourist(cx, lerp(-60, 196, go(t, .4, 1.8)), 566, .62, 0, 1, t, t if t < 2.2 else 0)
        if km > 0: cx.save(); cx.translate(0, 230 * (1 - km)); cx.rectangle(0, 0, WW, 396 - 230 * (1 - km)); cx.clip(); marseille(cx, 392); cx.restore()
        rect(cx, 0, 388, WW, 14, (.82, .78, .70), km, INK, 2)
        kp = w("пристанище") - .7
        for i, (y, s, x1, sg) in enumerate(((456, .80, 420, 1), (528, 1.05, 360, 1))):
            g = go(t, kp + i * .3, 2.4)
            if g > 0: cx.save(); cx.translate(lerp(840, x1, g), y + 3 * math.sin(t + i)); cargo(cx, 10, s); cx.restore()
        ko = ap(t, w("маслини") - .3, .7); g = ease(ko)
        if ko > 0: cx.new_path(); cx.move_to(-10, WH); cx.line_to(-10, 480 + 120 * (1 - g)); cx.curve_to(80, 470 + 120 * (1 - g), 170, 510 + 120 * (1 - g), 230, WH); cx.close_path(); fillp(cx, (.78, .68, .44), 1, INK, 2.5); cx.save(); cx.translate(92, 512 + 260 * (1 - g)); olive_tree(cx, t, 1.25, 1); cx.restore()
        boat(cx, 470 - 4 * t, 420, t, .9, True)
    window(cx, view); tag(cx, "маслини", WX + 104, WY + 548, ap(t, w("маслини")), (.36, .46, .22), 26); tag(cx, "най-старият град", WX + 316, WY + 54, ap(t, w("старият")), INK, 28); tag(cx, "най-голямото пристанище", WX + 376, WY + 336, ap(t, w("пристанище") - .2), BLUE, 25)

# ---------- 7. Тулуза ----------
def scene_toul(cx, t, T):
    head(cx, "Тулуза"); w = lambda s, n=1: W_(T, "f1", s, n); basemap(cx); seen(cx, 4); route(cx, trip(t, [(0, S["mars"] + .03), (w("тулуза") + 2.4, S["toul"] - .01), (T["f1"][1] + 2.2, S["toul"] + .012)])); dot(cx, 1.44, 43.6, "Тулуза", ap(t, w("тулуза") - .1), -52, 6, 24)
    j = max(0, min(1, (t - w("сглобяват") + .5) / 2.6)) if "сглобяват" in "" else max(0, min(1, (t - w("зглобяват") + .4) / 2.5)); f0 = w("автомобили") - .8; fl = max(0, t - f0)
    def view(cx):
        rect(cx, 0, 0, WW, WH, (.88, .91, .94))
        for i in range(9): line(cx, [(i * 76 - 10, 0), (i * 76 + 28, 62)], STEEL, 1, 4); line(cx, [(i * 76 + 66, 0), (i * 76 + 28, 62)], STEEL, 1, 4)
        rect(cx, 0, 60, WW, 9, STEEL, 1, INK, 2); o = ease(min(1, fl / .8)); rect(cx, 40, 92, 520, 250, (.66, .84, .96), 1, INK, 3); cx.save(); cx.rectangle(42, 94, 516, 246); cx.clip(); clouds(cx, t, 40, 560, [(.2, 150, .7, 10), (.7, 210, .8, 12)], .95); rect(cx, 40, 306, 520, 40, (.62, .78, .46)); rect(cx, 40, 92, 260 * (1 - o), 250, (.74, .78, .84), 1, INK, 3); rect(cx, 560 - 260 * (1 - o), 92, 262, 250, (.74, .78, .84), 1, INK, 3); cx.restore()
        rect(cx, 0, 342, WW, 240, (.76, .79, .82)); line(cx, [(0, 342), (600, 342)], INK, 1, 3)
        u = max(0, (fl - .7) / 3.2); px = 300 + 520 * u * u; py = 262 - 200 * max(0, u - .2) ** 1.5; kp = ap(t, w("тулуза") + .3)
        if u < 1.2 and kp > 0:
            if fl < .7: [(rect(cx, x - 6, 296, 12, 48, ACCENT, 1, INK, 2), rect(cx, x - 22, 338, 44, 8, INK)) for x in (190, 380)]
            cx.save(); cx.translate(px, py); cx.rotate(-.16 * min(1, max(0, u - .15) * 4)); cx.scale(.98 * kp, .98 * kp); plane(cx, j, t); cx.restore()
        if j < 1 and fl <= 0:
            for x in (78, 522): art.person(cx, x, 452, .72, 1, dict(hair=(.3, .2, .1), shirt=(.95, .60, .15), pants=(.2, .3, .5), kind="dad"), "smile", legs=True, arms={("r" if x < 300 else "l"): dict(hand=((66 if x < 300 else -66), -206 + 5 * math.sin(t * 5)))}); circ(cx, x, 452 - .72 * 190, 0, INK); cx.new_path(); cx.arc(x, 452 - .72 * 206, 28, math.pi, TAU); cx.close_path(); fillp(cx, (1, .82, .15), 1, INK, 2.5)
        rect(cx, 0, 520, WW, 16, (.28, .30, .36), 1, INK, 2); [circ(cx, (i * 50 + 24 * t) % 650 - 25, 544, 10, STEEL, 1, INK, 2.5) for i in range(13)]
        for x, wd, fn in ((86, "автомобили", lambda c: car(c, 0, 0, .78, 1, FB)), (234, "кораби", lambda c: (c.translate(0, -12), cargo(c, 7, .44))), (350, "лекарства", lambda c: (c.translate(0, -26), pills(c))), (440, "парфюми", lambda c: (c.translate(0, -31), perfume(c))), (524, "козметика", lambda c: (c.translate(-22, -33), lipstick(c)))): pop(cx, x, 520, ap(t, w(wd) - .15), fn)
    window(cx, view); x, y = MP(1.44, 43.6); pop(cx, x + 34, y - 26, ap(t, w("самолети")), plane, sc=.16); k = ap(t, w("първите") - .1); tag(cx, "сред първите в света", WX + 440, WY + 402, k, FR, 24)

# ---------- 8. Токът ----------
def scene_power(cx, t, T):
    head(cx, "С какво върви влакът?"); w = lambda s, n=1: W_(T, "g1", s, n); cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); vgrad(cx, 106, 540, (.56, .79, .96), (.95, .97, .98)); clouds(cx, t, 0, W, [(.3, 160, .8, 7), (.62, 210, .7, 6), (.94, 150, .9, 8)]); rect(cx, 0, 530, W, 190, (.64, .79, .46))
    kq = ap(t, w("ток")); kn = ap(t, w("ядрени") - 1.2, 1.0); dy = 420 * (1 - ease(kn))
    if kn > 0: cx.save(); cx.translate(0, dy); cx.save(); cx.translate(180, 540); tower(cx, t, 1.05); cx.restore(); cx.save(); cx.translate(372, 540); tower(cx, t + 3, .92); cx.restore(); cx.save(); cx.translate(544, 542); cx.scale(1.05, 1.05); reactor(cx); cx.restore(); cx.restore(); tag(cx, "ядрена централа", 610, 322, ap(t, w("ядрени")), INK, 28)
    rect(cx, 0, 600, W, 120, (.58, .73, .40)); PX = (120, 480, 840, 1200)
    for x in PX: rect(cx, x - 5, 520, 10, 152, STEEL, 1, INK, 2); line(cx, [(x, 527), (x + 40, 527)], STEEL, 1, 6)
    for a in (-240, *PX): line(cx, [(a + 40, 530), (a + 400, 530)], INK, 1, 3.5)
    if kq > 0:
        for i in range(9): x = (i * 150 + 260 * t) % 1350 - 40; circ(cx, x, 530, 6 * kq, ENERGY, 1, INK, 1.5)
    g = go(t, .2, 2.2); x = lerp(-300, 720, g) + 14 * math.sin(t * .6); d = 260 * t; track(cx, 0, W, 672, d); cx.save(); cx.translate(x, 672); cx.scale(1.03, 1.03); tgv(cx, d, 3, True); cx.restore(); pop(cx, x - 74, 494, kq, bolt, 1.0)
    k = ap(t, w("две трети") - .6)
    if k > 0:
        X, Y, R = 950, 322, 118; rect(cx, 780, 150, 440, 336, WHITE, .92 * k, INK, 3, 22)
        for i in range(3):
            a0 = -math.pi / 2 + i * TAU / 3 + .04; a1 = a0 + TAU / 3 - .08; on = ap(t, w("две трети") + .3 * i) if i < 2 else 0; cx.new_path(); cx.move_to(X, Y); cx.arc(X, Y, R, a0, a1); cx.close_path(); fillp(cx, mix((.84, .84, .86), ENERGY, on), k, INK, 3)
        circ(cx, X, Y, 52, WHITE, k, INK, 3); cx.save(); cx.translate(X, Y); cx.scale(.86 * k + .01, .86 * k + .01); atom(cx, t, .9); cx.restore(); kf = ap(t, w("две трети")); text(cx, "2", 1146, 312, 72, INK, kf, "c"); rect(cx, 1116, 326, 60, 6, INK, kf); text(cx, "3", 1146, 394, 72, INK, kf, "c"); tag(cx, "от най-високите в света", 1000, 472, ap(t, w("най")), VIOLET, 25)
    cx.restore()

# ---------- 9. Спри и помисли ----------
def scene_you(cx, t, T):
    head(cx, "Спри и помисли"); w = lambda s, n=1: W_(T, "s1", s, n); v = lambda s, n=1: W_(T, "s2", s, n); c0, c1 = T["s1"][1], T["s2"][0]; ks = ap(t, w("швеция") - .3)
    for x0, sw in ((40, 0), (660, 1)):
        k = ks if sw else 1
        if k <= 0: continue
        cx.save(); cx.new_path(); rrect(cx, x0, 128, 580, 420, 24); cx.clip()
        if sw: vgrad(cx, 128, 420, (.62, .74, .86), (.92, .95, .97), x0, 580)
        else: vgrad(cx, 128, 420, (.44, .73, .97), (1, .95, .80), x0, 580)
        sy = v("слънцето"); up = ap(t, sy - .3, .8); art.sun(cx, x0 + 470, (300 if sw else 220 - 14 * up), 34 if sw else 42 + 12 * up, k, t); clouds(cx, t, x0, x0 + 580, [(.1, 200, .8, 8), (.6, 250, 1.0, 7), (.35, 176, .7, 9)] if sw else [(.1, 190, .7, 7)], .95)
        rect(cx, x0, 418, 580, 140, (.72, .80, .70) if sw else (.74, .66, .42))
        if sw:
            for i in range(6): xx = x0 + 60 + i * 96; rect(cx, xx - 5, 402, 10, 26, WOOD, 1, INK, 2); poly(cx, [(xx - 32, 410), (xx, 312 + 14 * (i % 2)), (xx + 32, 410)], (.22, .44, .34), 1, INK, 2.5)
            vine(cx, x0 + 290, 530, 1, t, .95, (.52, .70, .30), (.50, .62, .36), .62)
        else:
            for i in range(5): vine(cx, x0 + 66 + i * 112, 460, 1, t, .82)
            for i in range(5): vine(cx, x0 + 66 + i * 112, 542, 1, t, 1.0)
        cx.restore(); cx.new_path(); rrect(cx, x0, 128, 580, 420, 24); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke()
        if sw: rect(cx, x0 + 24, 148, 92, 58, (.0, .36, .64), k, INK, 2); rect(cx, x0 + 50, 148, 13, 58, GOLD, k); rect(cx, x0 + 24, 171, 92, 13, GOLD, k)
        else: tricolor(cx, x0 + 24, 148, 92, 58, 1, t)
        text(cx, "Швеция" if sw else "Франция", x0 + 132, 190, 34, INK, k)
    kq = ap(t, w("защо")) * (1 - ap(t, c1 - .2, .4)); text(cx, "Защо?", 520, 648, 58, VIOLET, kq, "c"); countdown(cx, t, c0, c1, ap(t, w("спри")) * (1 - ap(t, c1 - .2, .4)), 760, 630, 44)
    kl = ap(t, v("лятото") - .1)
    if kl > 0:
        for y, n, s in ((588, 5, "Франция"), (656, 3, "Швеция")):
            text(cx, s, 200, y + 12, 28, INK, kl, "r")
            for i in range(n): a = ap(t, v("лятото") + .14 * i); rect(cx, 220 + i * 92, y - 22, 86, 46, (1, .80, .24) if n == 5 else (.95, .88, .60), a, INK, 2.5, 10); art.sun(cx, 263 + i * 92, y, 9, a, t)
        text(cx, "лято", 712, 634, 30, ACCENT, kl)
    k = ap(t, v("гроздето") - .1); pop(cx, 900, 624, k, grapes, 1.0, (.46, .18, .52)); tick(cx, 972, 622, 20, ap(t, v("гроздето") + .3)); pop(cx, 1080, 624, k, grapes, 1.0, (.60, .76, .36)); kk = ap(t, v("успява"))
    if kk > 0: line(cx, [(1134, 604), (1172, 642)], BAD, kk, 9); line(cx, [(1172, 604), (1134, 642)], BAD, kk, 9)

# ---------- 11. Да повторим ----------
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); x2 = T["x2"][0]; basemap(cx)
    for lo, la, a, b in ((2.2, 49.7, 92, 40), (-.2, 47.6, 96, 62), (-.2, 44.9, 58, 64)): x, y = MP(lo, la); cx.save(); cx.translate(x, y); cx.scale(a, b); cx.new_path(); cx.arc(0, 0, 1, 0, TAU); cx.restore(); cx.set_source_rgba(.98, .92, .50, .62 * ap(t, w("равнини") - .1, .7)); cx.fill()
    for r in RANGES: ranges(cx, r, max(0, t - w("планини") + .1))
    ks = ap(t, w("два мор")); mlabel(cx, "Атлантически", *MP(-3.4, 45.35), ks, BLUE, 21); mlabel(cx, "океан", *MP(-3.4, 44.75), ks, BLUE, 21); mlabel(cx, "Средиземно море", *MP(5.4, 42.35), ap(t, w("два мор") + .4), BLUE, 21)
    for i, r in enumerate(RIVERS): river(cx, r, go(t, w("четири") - .1 + .22 * i, .9), False)
    route(cx, trip(t, [(0, 0), (x2 + 1.6, 1.0)])); [mlabel(cx, r, *MP(*RIVERS[r][1]), ap(t, w("четири") + .3 + .22 * i), RIV, 21) for i, r in enumerate(RIVERS)]; dot(cx, 2.35, 48.86, "Париж", 1, 48, -10)
    for i in range(4): x, y = MP(1.9 + i * .32, 49.98); wheat(cx, x, y + 24, ap(t, w("пшеница") + .08 * i), t, .6)
    x, y = MP(-.55, 45.55); pop(cx, x + 14, y - 4, ap(t, w("вино")), grapes, sc=.52); x, y = MP(1.44, 43.6); pop(cx, x + 30, y - 12, ap(t, w("самолети")), plane, sc=.17)
    k2 = ap(t, x2 - .3, .5)
    def view(cx):
        sky(cx, t); hillsb(cx, 10 * t, 400, 90, (.56, .74, .50), 5, 6); rect(cx, 0, 392, WW, 190, (.66, .80, .46))
        k = ap(t, w("ядрени") - .3, .8)
        if k > 0: cx.save(); cx.translate(0, 340 * (1 - ease(k))); cx.save(); cx.translate(420, 420); tower(cx, t, .78); cx.restore(); cx.save(); cx.translate(530, 420); tower(cx, t + 2, .68); cx.restore(); cx.restore()
        pop(cx, 84, 262, ap(t, w("пшеница")), lambda c: [wheat(c, -36 + i * 18, 60, 1, t, 2.0) for i in range(5)]); pop(cx, 196, 252, ap(t, w("вино")), bottle, sc=1.05); pop(cx, 330, 120, ap(t, w("самолети")), plane, sc=.52); pop(cx, 300, 280, ap(t, w("парфюми")), perfume, sc=1.1)
        rect(cx, 0, 470, WW, 110, (.80, .78, .74), 1, INK, 3); xx = -330 + 95 * t; track(cx, 0, WW, 476, 0); cx.save(); cx.translate(xx, 476); cx.scale(.55, .55); tgv(cx, xx * 1.8, 2, True); cx.restore()
        for i in range(7): g = go(t, w("туристи") - .8 + .12 * i, 1.0); tourist(cx, lerp(700, 70 + i * 78, g), 560, .62, i, 1 if g > 0 else 0, t, t if g < 1 else 0)
    window(cx, view); tag(cx, "№ 1 по туристи", WX + 300, WY + 414, ap(t, w("туристи") - .1), FR, 32)
    if k2 > 0:
        cx.save(); cx.new_path(); cx.rectangle(0, 106, W, 614); cx.clip(); cx.push_group(); vgrad(cx, 106, 560, (.62, .82, .97), (.96, .97, .98)); clouds(cx, t, 0, W, [(.1, 190, 1, 8), (.7, 160, .8, 9)]); cx.save(); cx.translate(1090, 560); cx.scale(1.15, 1.15); eiffel(cx); cx.restore(); rect(cx, 0, 556, W, 170, (.80, .78, .74), 1, INK, 3); x = lerp(-700, 560, go(t, x2 - .2, 1.7)); track(cx, 0, W, 690, 0); cx.save(); cx.translate(x, 690); cx.scale(1.15, 1.15); tgv(cx, x, 3); cx.restore()
        rect(cx, 296, 330, 14, 230, STEEL, 1, INK, 2.5); rect(cx, 850, 330, 14, 230, STEEL, 1, INK, 2.5); rect(cx, 230, 170, 700, 230, FB, 1, INK, 5, 24); rect(cx, 244, 184, 672, 202, FB, 1, WHITE, 5, 16); text(cx, "Крайна гара", 580, 250, 48, WHITE, ap(t, x2 - .1), "c"); text(cx, "Твой ред!", 580, 348, 78, GOLD, ap(t, W_(T, "x2", "твой") - .1), "c")
        tag(cx, "раздел „Оживи урока“", 580, 470, ap(t, W_(T, "x2", "твой") + .3), VIOLET, 34); cx.pop_group_to_source(); cx.paint_with_alpha(k2); cx.restore()

SCENES = [(["a0"], scene_open), (["m1"], scene_myth), (["b1", "b2"], scene_paris), (["c1", "c2"], scene_plain), (["d1", "d2"], scene_mount), (["e1"], scene_sea), (["f1"], scene_toul), (["g1"], scene_power), (["s1", "s2"], scene_you), (["m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
