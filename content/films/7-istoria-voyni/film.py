# Филмче „Войни за национално обединение (1912–1918)“ (история 7 кл., Булвест, урок 19). Нишката е картата: една основа, границите се сменят само след казано събитие
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-istoria-voyni/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from voyni import *
from voyni import card, panel
SUBJ, TITLE = "История и цивилизации · 7. клас", "Войни за национално обединение"
at, W_ = make_sync(LINES, os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
def clip(cx): cx.new_path(); cx.rectangle(0, 106, W, 614); cx.clip()
def quest(cx, x, y, size, t, k, col=VIOLET): text(cx, "?", x, y, size + 5 * math.sin(t * 2.2), col, k, "c")
def layer(cx, k, fn):
    if k <= 0: return
    cx.push_group(); fn(); cx.pop_group_to_source(); cx.paint_with_alpha(min(1, k))
ODR, LOZ, IST, DP = (26.556, 41.677), (27.225, 41.735), (28.98, 41.01), (21.93, 41.05)

# ---------- 1. Увод ----------
def scene_open(cx, t, T):
    head(cx); w = lambda s, n=1: W_(T, "a0", s, n); v = lambda s, n=1: W_(T, "a1", s, n); cx.save(); clip(cx); j = ap(t, w("губи") - .1, .8); hx = ap(t, w("губи") - .1); bmap(cx, (OCC, 1), (J13, 0)); panel(cx); states(cx, 1); city(cx, "Цариград", *IST, ap(t, w("цариград") - .3), "l")
    hatch(cx, ("MVE", "MGE", "ETH"), hx); arr(cx, (26.3, 42.2), (28.35, 41.2), go(t, w("армията") - .1, 1.5), (.16, .48, .28), 11, -.10) if hx < 1 else None
    flip = ap(t, w("само два") + .2); k = ap(t, w("май") - .1); pop(cx, 1064, 220, k * (1 - flip), card, "МАЙ", "1913"); pop(cx, 1064, 220, flip, card, "ЮЛИ", "1913"); kv = ap(t, w("победител") - .1); pv.flagpole(cx, 990, 330, 520, kv * (1 - flip)); pv.flag(cx, 993, 334, 150, 92, "bg", kv * (1 - flip), t); tag(cx, "победител", 1064, 590, kv * (1 - flip), OK, 42); tag(cx, "губи", 1064, 380, ap(t, w("губи")), BAD, 46); quest(cx, 1064, 610, 190, t, ap(t, w("как") - .1)); m = ap(t, T["a1"][0] - .4, .6)
    def three():
        rect(cx, 0, 106, W, 614, PAPER)
        for i, (x, y1, s, s2) in enumerate(((230, "1912–1913", "Първа", "балканска"), (640, "1913", "Междусъюзническа", ""), (1050, "1915–1918", "Първа", "световна"))):
            k = ap(t, v("три войни") - .1 + .55 * i)
            if k > .02: cx.save(); cx.translate(x, 270); cx.scale(back(k), back(k)); rect(cx, -185, -130, 370, 260, WHITE, 1, INK, 4, 24); pv.icon(cx, "sabres", 0, -72, 1, 2.5); text(cx, y1, 0, 22, 44, ACCENT, 1, "c"); text(cx, s, 0, 68, 34, INK, 1, "c"); text(cx, s2, 0, 106, 34, INK, 1, "c"); cx.restore()
        for i, x in enumerate((435, 845)): k = ap(t, v("две решения") - .1 + .5 * i); circ(cx, x, 540, 62 * back(k), VIOLET, .16 * k, VIOLET, 4); quest(cx, x, 570, 86, t, k); text(cx, "решение", x, 650, 30, VIOLET, k, "c")
        k = ap(t, v("скъпо") - .3); pop(cx, 640, 552, k, sack, sc=1.1); text(cx, "скъпо", 640, 650, 34, BAD, k, "c")
    layer(cx, m, three); cx.restore()

# ---------- 2. Мит или факт ----------
def airfield(cx, t, sk=((.52, .74, .94), (.93, .97, 1))): vgrad(cx, 106, 640, *sk); clouds(cx, t, 0, W, [(.10, 190, 1.4, 16), (.45, 300, 1.0, 11), (.80, 170, 1.6, 19)])
def mythpic(cx, t, T, m):
    head(cx, "Мит или факт?"); cx.save(); clip(cx); w = lambda s, n=1: W_(T, m, s, n); airfield(cx, t); rect(cx, 0, 610, W, 110, (.60, .76, .46)); k = go(t, w("българия") - .2, 1.6) if m == "m1" else 1; cx.save(); cx.translate(lerp(-300, 420, k), 330 + 7 * math.sin(t * 1.3)); cx.rotate(-.05); cx.scale(1.35, 1.35); biplane(cx, t); cx.restore()
    text(cx, "първа в света?", 420, 560, 54, INK, ap(t, w("първата") - .1), "c"); k1 = 1 if m == "m2" else ap(t, w("мит")); k2 = 1 if m == "m2" else ap(t, w("факт")); sign(cx, 955, 690, k1, "МИТ", BAD, 1.05); sign(cx, 1168, 690, k2, "ФАКТ", OK, 1.05); cx.restore()
def scene_myth(cx, t, T): mythpic(cx, t, T, "m1")

# ---------- 3. Балканският съюз ----------
def dispute(cx, t, k, lab=1.0):
    if k <= 0: return
    area(cx, ("MVD",), (.92, .62, 0), k, 5, .55, [12, 7]); x, y = P(21.15, 41.78); quest(cx, x, y + 22, 58, t, k, INK)
    if lab > 0: line(cx, [(222, 322), (x + 10, y - 40)], INK, lab, 3); tag(cx, "спорна зона", 226, 312, lab, (.80, .50, 0), 28)
def folk(cx, lon, lat, col, k, n=5, sd=1, sp=(60, 30)):
    r = random.Random(sd); x, y = P(lon, lat)
    for i in range(n): q = ap(k * n * .45, i * .45); a, b = x + sp[0] * (r.random() - .5) * 2, y + sp[1] * (r.random() - .5) * 2; circ(cx, a, b, 7, col, q, INK, 1.5); poly(cx, [(a - 9, b + 19), (a - 6, b + 7), (a + 6, b + 7), (a + 9, b + 19)], col, q, INK, 1.5)
def scene_union(cx, t, T):
    w = lambda s, n=1: W_(T, "b1", s, n); v = lambda s, n=1: W_(T, "b2", s, n); head(cx, "Кой какво иска" if t < T["b2"][0] else "Балканският съюз"); cx.save(); clip(cx); bmap(cx, (S12, 1)); panel(cx); G_, SC, GC, MC = (.16, .55, .28), (.35, .38, .75), (.12, .50, .72), (.55, .30, .62); ke = ap(t, w("османската") - .1)
    name(cx, "Османска империя", 21.6, 40.75, ke, 23, (.55, .16, .10), dx=-20); city(cx, "Цариград", *IST, ke, "l"); name(cx, "България", 25.0, 42.72, 1); kf = 1 - .75 * ap(t, v("една част") - .5)
    folk(cx, 22.2, 41.45, G_, go(t, w("македония") - .3, 1.0) * 1, 7, 3, (70, 34)); folk(cx, 25.9, 41.55, G_, go(t, w("тракия") - .2, 1.0), 7, 5, (90, 30)); wn = ap(t, w("иска") - .1) * (1 - ap(t, w("сърбия") - .3)); arr(cx, (23.4, 42.35), (22.4, 41.75), wn, G_, 9); arr(cx, (25.6, 42.3), (25.9, 41.75), wn, G_, 9)
    for s, lo, la, wd, c, fo, dx in (("Сърбия", 21.15, 43.85, "сърбия", SC, (21.15, 42.5), 0), ("Гърция", 22.3, 39.75, "гърция", GC, (20.7, 39.75), 0), ("Черна гора", 19.3, 42.75, "черна", MC, (20.45, 43.12), 50)): k = ap(t, w(wd) - .1); name(cx, s, lo, la, k, 23 if dx == 0 else 20, INK, dx=dx); folk(cx, *fo, c, go(t, w(wd) + .4, .7) * 1, 3 if s != "Гърция" else 4, 7, (34, 16))
    text(cx, "сънародници", 1064, 190, 34, INK, ap(t, w("българи") - .1) * (1 - ap(t, T["b2"][0] - .2)), "c"); kp = 1 - ap(t, T["b2"][0] - .2)
    for i, (s, c, wd) in enumerate((("българи", G_, "македония"), ("сърби", SC, "сърбия"), ("гърци", GC, "гърция"), ("черногорци", MC, "черна"))): k = ap(t, w(wd) - .1) * kp; y = 270 + 84 * i; circ(cx, 940, y - 14, 14, c, k, INK, 2); poly(cx, [(922, y + 24), (928, y), (952, y), (958, y + 24)], c, k, INK, 2); text(cx, s, 984, y + 12, 34, INK, k)
    pop(cx, 1064, 220, ap(t, v("дванайста") - .5), card, "СЪЮЗ", "1912", (.16, .48, .28)); C4 = [P(23.9, 42.95), P(21.75, 43.45), P(20.0, 42.98), P(22.6, 40.0)]
    ks = [go(t, v("съюзяват") - .3 + .3 * i, .5) for i in range(4)]; fade_ = 1 - ap(t, v("една част") - .5); 
    for i, (a, b) in enumerate(((0, 1), (1, 2), (0, 3))): [line(cx, [C4[a], (lerp(C4[a][0], C4[b][0], ks[i]), lerp(C4[a][1], C4[b][1], ks[i]))], c, fade_, l) for c, l in ((INK, 13), (GOLD, 8))] if ks[i] > 0 else None
    for i, q in enumerate(C4): circ(cx, *q, 15, GOLD, fade_ * ap(t, v("съюзяват") - .3 + .25 * i), INK, 3)
    tag(cx, "Балкански съюз", 1064, 360, ap(t, v("балканският") - .1), (.16, .48, .28), 36); dispute(cx, t, ap(t, v("една част") - .1), ap(t, v("спорна") - .1)); k = ap(t, v("решението") - .1); pop(cx, 1064, 480, k, clocki, max(0, t - v("решението")) * 1.4, sc=1.3); tag(cx, "след войната", 1064, 610, ap(t, v("след войната") - .1), ACCENT, 36); cx.restore()

# ---------- 4. Първата балканска ----------
def scene_first(cx, t, T):
    w = lambda s, n=1: W_(T, "c1", s, n); v = lambda s, n=1: W_(T, "c2", s, n); head(cx, "Първата балканска война"); cx.save(); clip(cx); c2 = T["c2"][0] - .4; tl_ = v("май") - .6
    if t < c2 or t > tl_ - .1:
        lon = ap(t, v("губи") - .1, .9) if t > c2 else 0; bmap(cx, (S12, 1), (LON, lon)); panel(cx); states(cx); dispute(cx, t, 1, 0); city(cx, "Цариград", *IST, 1, "l")
        if t < c2:
            G_ = (.16, .48, .28); pop(cx, 1064, 236, ap(t, w("пети") - .1), calendar, "ОКТОМВРИ", 5, sc=.86); text(cx, "1912", 1064, 368, 44, INK, ap(t, w("дванайста") - .2), "c"); k0 = w("шестстотин") - .1
            for i in range(6): pv.soldier(cx, 904 + 64 * i, 560, .56, ap(t, k0 + .13 * i))
            text(cx, "600 000 войници", 1064, 666, 37, G_, ap(t, k0), "c"); arr(cx, (26.9, 42.62), (27.2, 41.95), go(t, w("тракия") - .3, 1.0), G_, 10); city(cx, "Лозенград", *LOZ, ap(t, w("лозенград") - .1)); x, y = P(*LOZ); tick(cx, x + 66, y - 30, 15, ap(t, w("лозенград") + .5)); arr(cx, (25.6, 42.5), (26.2, 41.95), go(t, w("обграждат") - .4, .8), G_, 10); city(cx, "Одрин", *ODR, ap(t, w("одрин") - .2), "l"); x, y = P(*ODR); g = go(t, w("обграждат") + .3, 1.0)
            if g > 0: cx.new_path(); cx.arc(x, y, 27, -1.6, -1.6 + TAU * g); cx.set_source_rgb(*G_); cx.set_line_width(7); cx.set_dash([13, 7]); cx.stroke(); cx.set_dash([])
        else: city(cx, "Одрин", *ODR, 1, "l"); pop(cx, 1064, 320, ap(t, v("лондон") - .4), paper, "ЛОНДОНСКИ|МИР", "1913", BLUE, sc=1.15); tag(cx, "май 1913", 1064, 560, ap(t, v("май") - .1), BLUE, 38)
    k = ap(t, c2, .5) * (1 - ap(t, tl_, .5))
    def fort():
        vgrad(cx, 106, 600, (.60, .72, .86), (.95, .93, .86)); clouds(cx, t, 0, W, [(.2, 180, 1.2, 9), (.7, 220, 1.0, 7)]); cx.new_path(); cx.move_to(0, 560); cx.curve_to(300, 540, 500, 490, 760, 500); cx.curve_to(980, 500, 1120, 500, 1280, 520); cx.line_to(1280, 720); cx.line_to(0, 720); cx.close_path(); fillp(cx, (.66, .74, .48)); f = go(t, v("щурм") + .1, 1.0); pop(cx, 800, 530, 1, fortress, t, f, sc=1.0)
        a = go(t, v("щурм") - 1.2, 1.6); troops(cx, lerp(-420, 60, a), 612, 7, 1, t, a * 16 if a < 1 else 0, .74, 66, 1 if t > v("щурм") + .6 else 0); tag(cx, "Одрин: крепост", 800, 640, ap(t, v("крепост") - .3), INK, 36); pop(cx, 180, 250, ap(t, v("тринайсти") - .1), calendar, "МАРТ", 13, sc=.95); tag(cx, "щурм", 400, 250, ap(t, v("щурм") - .1), BAD, 46)
    layer(cx, k, fort); cx.restore()

# ---------- 5. Междусъюзническата ----------
def arrows(cx, t, w, v, L):
    G_ = (.16, .48, .28)
    att = go(t, w("нападне") - .2, .9); arr(cx, (22.75, 42.2), (21.75, 42.0), att, G_, 11); arr(cx, (23.75, 41.15), (23.0, 40.75), att, G_, 11); city(cx, "Одрин", *ODR, 1, "l") if L[2] <= 0 else None
    kr, ko = go(t, w("румъния") - .2, .9), go(t, w("османската") - .2, .9); arr(cx, (26.2, 44.5), (25.2, 43.35), kr, BAD, 11, .1); arr(cx, (27.4, 44.3), (27.4, 43.5), kr, BAD, 11); arr(cx, (28.6, 41.2), (27.0, 41.6), ko, BAD, 11, .1); al = go(t, v("всички") - .4, .8); arr(cx, (21.7, 43.1), (22.9, 42.85), al, BAD, 11); arr(cx, (23.2, 40.45), (23.6, 41.3), al, BAD, 11)
def scene_second(cx, t, T):
    u, w, v = (lambda s, n=1: W_(T, "d1", s, n)), (lambda s, n=1: W_(T, "d2", s, n)), (lambda s, n=1: W_(T, "d3", s, n)); d2, d3 = T["d2"][0] - .4, T["d3"][0] - .4; head(cx, "Спорът избухва" if t < d2 else "Междусъюзническата война"); cx.save(); clip(cx); G_ = (.16, .48, .28)
    bmap(cx, (LON, 1), (O1, ap(t, u("тракия") - .4)), (O2, ap(t, u("сръбските") - .1)), (OCC, ap(t, u("гръцките") - .1))); panel(cx); L = [ap(t, v("губи голяма") + .3), ap(t, v("южна") - .1), ap(t, v("източна") - .1)]; dispute(cx, t, 1 - L[0], 1 - ap(t, d2)); hatch(cx, ("MVD", "MVC", "MVE", "MGE"), L[0]); hatch(cx, ("SDOB",), L[1]); hatch(cx, ("ETH",), L[2]); states(cx, 1)
    if t < d2:
        for lo, la, k in ((26.0, 41.45, ap(t, u("българите") - .1)), (26.9, 41.4, ap(t, u("българите") + .2))): x, y = P(lo, la); pv.soldier(cx, x, y + 14, .30, k)
        for lo, la, c, wd in ((21.9, 41.75, (.42, .45, .74), "сръбските"), (22.5, 40.7, (.25, .55, .78), "гръцките")): x, y = P(lo, la); coat(cx, x, y + 16, .32, ap(t, u(wd) - .1), c, "kepi")
        for i, (c, s, wd) in enumerate(((LIB, "българската армия", "българите"), (SRC, "сръбската", "сръбските"), (GRC, "гръцката", "гръцките"))): k = ap(t, u(wd) - .1); rect(cx, 900, 178 + 66 * i, 44, 36, c, k, INK, 2.5, 6); text(cx, s, 960, 206 + 66 * i, 30, INK, k)
        text(cx, "не отстъпват", 1064, 430, 38, BAD, ap(t, u("не искат") - .1), "c"); k = ap(t, u("избухва") - .15); burst(cx, 1064, 560, 104, k); text(cx, "СПОР", 1064, 575, 44, INK, k, "c"); cx.restore(); return
    layer(cx, 1 - L[0], lambda: arrows(cx, t, w, v, L)); tag(cx, "от всички страни", 1064, 400, ap(t, v("всички") - .2) * (1 - ap(t, v("подписва") - .4, .3)), BAD, 34) if t > d3 else None
    if t < d3:
        pop(cx, 985, 226, ap(t, w("шестнайсти") - .1), calendar, "ЮНИ", 16, sc=.72); text(cx, "1913", 1150, 246, 46, INK, ap(t, w("шестнайсти") - .1), "c"); ferdinand(cx, 1064, 560, 1.05, ap(t, w("цар") - .1), arms={"l": dict(hand=(-82, -118), finger=180)} if t > w("заповядва") - .2 else None, look=(-5, 0), crownk=.8); tag(cx, "Фердинанд", 1064, 686, ap(t, w("фердинанд") - .1), INK, 30); cx.restore(); return
    kp = ap(t, v("подписва") - .1); pop(cx, 1064, 246, kp, paper, "БУКУРЕЩКИ|ДОГОВОР", "1913", sc=.90)
    for i, s in enumerate(("Македония (голяма част)", "Южна Добруджа", "Източна Тракия")): text(cx, "–", 890, 420 + 48 * i, 34, BAD, L[i]); text(cx, s, 912, 420 + 48 * i, 25, INK, L[i])
    text(cx, "(с отделен договор)", 912, 548, 21, MUTED, L[2])
    kk = ap(t, v("тази") - .4); area(cx, ("PIR", "ZP3", "WTB", "WTG"), G_, kk, 4); name(cx, "Пиринският край", 23.35, 42.0, kk, 20, G_); name(cx, "Западна Тракия", 25.15, 41.3, kk, 20, G_); tag(cx, "първа национална", 1064, 602, ap(t, v("първа") - .1), BAD, 34); tag(cx, "катастрофа", 1064, 662, ap(t, v("катастрофа") - .1), BAD, 34); cx.restore()

# ---------- 6. Първата световна ----------
BGP = None
def bgshape(cx, x, y, sc):
    global BGP
    if BGP is None: BGP = reg(("BG0", "ZP12", "ZP3", "PIR", "WTB", "WTG"))
    cx.save(); cx.translate(x, y); cx.scale(sc, sc); cx.translate(-P(25.0, 42.45)[0], -P(25.0, 42.45)[1]); cx.set_fill_rule(1); bm.path(cx, BGP); cx.set_source_rgb(*BGG); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(4 / sc); cx.set_line_join(1); cx.stroke(); cx.restore()
def scene_ww(cx, t, T):
    w = lambda s, n=1: W_(T, "e1", s, n); v = lambda s, n=1: W_(T, "e2", s, n); e2 = T["e2"][0] - .4; head(cx, "Първата световна война"); cx.save(); clip(cx)
    if t < e2:
        rect(cx, 0, 106, W, 614, (.95, .93, .87)); kd = ap(t, w("двете") - .1); off = w("обещават") - .2; pull = 9 * math.sin((t - w("привлекат")) * 2.4) * ap(t, w("привлекат") - .1); ge = go(t, off + .5, .9); X = 640 + pull - 34 * ge
        text(cx, "1914", 640, 176, 54, ACCENT, ap(t, w("година") - .1), "c"); r1, r2 = (275, 492), (1005, 492)
        if kd > 0: line(cx, [r1, (X - 150, 420)], (.62, .46, .28), kd, 9); line(cx, [r2, (X + 150, 420)], (.62, .46, .28), kd, 9)
        bgshape(cx, X, 400, .72); text(cx, "България", X, 412, 32, WHITE, 1, "c"); kn = ap(t, w("неутралитет") - .1); 
        if kn > 0: cx.save(); cx.translate(X, 400); cx.scale(1.35, 1); cx.new_path(); cx.arc(0, 0, 168, 0, TAU); cx.restore(); cx.set_source_rgba(*BLUE, kn * (1 - .6 * ge)); cx.set_line_width(6); cx.set_dash([18, 12]); cx.stroke(); cx.set_dash([])
        tag(cx, "неутралитет", 640, 236, kn, BLUE, 40); text(cx, "не участва", 640, 640, 36, BLUE, ap(t, w("не участва") - .1), "c"); coat(cx, 210, 570, .95, kd, (.46, .52, .46), "spike", False, {"r": dict(hand=(68, -82))}); coat(cx, 1070, 570, .95, kd, (.36, .48, .74), "kepi", True, {"r": dict(hand=(68, -82))})
        tag(cx, "Съглашението", 1070, 700, kd, (.24, .36, .66), 32); kc = ap(t, w("централни") - .1); tag(cx, "Германия", 210, 700, ap(t, w("германия") - .1) * (1 - kc), (.32, .38, .32), 32); tag(cx, "Централни сили", 210, 700, kc, (.32, .38, .32), 32)
        ko = ap(t, w("искат") - .1); pop(cx, 1070, 212, ko, paper, "ОБЕЩАНИЕ", "земи", BLUE, 170, 170, INK, 23, sc=.85); pop(cx, 210, 212, ko, paper, "ОБЕЩАНИЕ", "земи", RED, 170, 170, INK, 23, sc=lerp(.85, 1.12, ap(t, w("повече") - .1))); text(cx, "повече!", 386, 236, 38, BAD, ap(t, w("повече") - .1), "c"); cx.restore(); return
    bmap(cx, (J13, 1)); panel(cx); states(cx, 1); G_ = (.16, .48, .28); area(cx, ("BG0", "ZP12", "ZP3", "PIR", "WTB", "WTG"), G_, ap(t, v("тръгва") - .1), 5); yr = 1915 + sum(t > v("три години") + .28 * i for i in range(3)); pop(cx, 1064, 214, ap(t, v("петнайста") - .5), card, "ГОДИНА", str(yr), (.32, .38, .32), sc=.95)
    kb = v("печели") - .1; kfr = go(t, v("войната") - .1, 1.2); F = [(20.75, 40.9), (21.35, 40.95), DP, (22.35, 41.13), (22.75, 41.22), (23.35, 41.15), (23.55, 40.95), (23.85, 40.72)]; Q = [P(*p) for p in F]; n = max(2, int(kfr * len(Q))); brk = ap(t, v("пробива") - .1); 
    if kfr > 0: line(cx, Q[:n], WHITE, 1, 13); line(cx, Q[:n], (.16, .20, .30), 1, 7)
    for i, (s, lo, la, sd) in enumerate((("Ниш", 21.9, 43.32, "l"), ("Тутракан", 26.61, 44.05, "l"), ("Дойран", 22.75, 41.22, "r"))): k = ap(t, kb + .35 * i); x, y = P(lo, la); city(cx, s, lo, la, k, sd); pop(cx, x + (22 if sd == "l" else -4), y - 26, k, pv.icon, "sabres", 0, 0, 1, 1.2)
    text(cx, "много победи", 1064, 344, 32, G_, ap(t, kb), "c"); kh = ap(t, v("храната") - .1); kd = ap(t, v("дрехите") - .1)
    if kh > 0: cx.save(); cx.translate(970, 430); cx.new_path(); cx.arc(0, -8, 58, 0, math.pi); cx.close_path(); fillp(cx, (.72, .74, .78), kh, INK, 3); cx.save(); cx.scale(1, .28); circ(cx, 0, -28, 58, (.42, .44, .50), kh, INK, 3); cx.restore(); cx.restore(); text(cx, "празно", 970, 526, 26, INK, kh, "c")
    if kd > 0:
        poly(cx, [(1120, 366), (1168, 366), (1170, 430), (1222, 452), (1222, 480), (1118, 480)], (.48, .34, .22), kd, INK, 3); [circ(cx, x, y, 10, PAPER, kd, INK, 2) for x, y in ((1142, 400), (1198, 462))]; line(cx, [(1150, 480), (1160, 462), (1170, 480), (1182, 464)], INK, kd, 4); text(cx, "скъсано", 1166, 526, 26, INK, kd, "c")
    x, y = P(*DP); burst(cx, x, y, 32, brk); arr(cx, (22.0, 40.35), (21.85, 41.62), go(t, v("пробива") - .1, .9), (.30, .36, .52), 11); kp = ap(t, v("добро") - .1); line(cx, [(x, y + 6), (150, 632)], INK, kp, 3); tag(cx, "Добро поле", 130, 654, kp, BAD, 28); tag(cx, "септември 1918", 1064, 596, ap(t, v("септември") - .1), INK, 31); k = ap(t, v("иска примирие") - .1)
    if k > 0: tag(cx, "примирие", 1110, 662, k, BLUE, 34); pv.flagpole(cx, 910, 624, 690, k); rect(cx, 913, 624, 66, 40, WHITE, k, INK, 2.5)
    cx.restore()

# ---------- 7. Ньой ----------
def scene_neuilly(cx, t, T):
    w = lambda s, n=1: W_(T, "f1", s, n); v = lambda s, n=1: W_(T, "f2", s, n); f2 = T["f2"][0] - .4; head(cx, "Договорът в Ньой" if t > w("следващата") - .4 else "Нов цар"); cx.save(); clip(cx)
    if t < f2:
        ny = ap(t, w("следващата") - .5, .5)
        if ny < 1:
            vgrad(cx, 106, 600, (.62, .30, .28), (.46, .20, .20)); rect(cx, 0, 590, W, 130, (.72, .56, .40)); [rect(cx, x, 106, 34, 490, (.93, .87, .74), 1, INK, 2.5) for x in (60, 1186)]; rect(cx, 540, 250, 200, 340, (.52, .14, .16), 1, GOLD, 6, 26); g = go(t, w("предава") - .2, 1.3); away = go(t, w("отказва") - .1, 1.0); ferdinand(cx, 400 - 40 * away, 612, 1.35, 1, look=(5, 0), arms={"r": dict(hand=(82, -120))} if g < 1 else None); kb = ap(t, w("сина") - 1.2)
            art.person(cx, 880, 612, 1.35, kb, BORIS, "neutral", look=(-5, 0)); [rect(cx, 880 + sx * 47 - 22, 438, 44, 14, GOLD, kb, INK, 2, 4) for sx in (-1, 1)]; pop(cx, lerp(500, 880, g), lerp(430, 322, g) - 90 * math.sin(math.pi * g), 1, crown, sc=1.05); tag(cx, "Фердинанд", 360, 690, 1, INK, 32); tag(cx, "Борис", 880, 690, ap(t, w("борис") - .1), INK, 32); tag(cx, "1918", 640, 180, ap(t, w("отказва") - .1), ACCENT, 38)
        def paris():
            vgrad(cx, 106, 600, (.70, .80, .90), (.95, .93, .88)); clouds(cx, t, 0, W, [(.3, 200, 1.2, 9), (.8, 180, 1.0, 7)]); rect(cx, 0, 580, W, 140, (.78, .70, .60)); pop(cx, 1090, 582, 1, eiffel, sc=1.0); tag(cx, "Ньой, край Париж", 1040, 640, ap(t, w("ньой") - .1), INK, 30); tag(cx, "1919", 200, 190, ap(t, w("следващата") - .1), ACCENT, 46); ks = ap(t, w("александър") - .1); stamb(cx, 420, 520, 1.45, ks, {"r": dict(hand=(70, -44))}, (6, 6)); rect(cx, 210, 510, 620, 30, WOOD, 1, INK, 3, 6); rect(cx, 240, 540, 560, 130, mix(WOOD, INK, .18), 1, INK, 3); tag(cx, "Стамболийски", 420, 620, ks, INK, 32)
            kp = ap(t, w("подписва") - .1); pop(cx, 655, 368, kp, paper, "МИРЕН|ДОГОВОР", "Ньой", sc=1.15); tag(cx, "условия на победителите", 800, 190, ap(t, w("наложени") - .1), BAD, 38)
        layer(cx, ny, paris); cx.restore(); return
    k1 = ap(t, v("излаза") - .3); k2 = [ap(t, T["f2"][0] + 1.55 + .45 * i) for i in range(2)]; bmap(cx, (J13, 1)); panel(cx); states(cx, 1); hatch(cx, ("WTG",), k1); hatch(cx, ("ZP12",), k2[0]); hatch(cx, ("ZP3",), k2[1]); name(cx, "Бяло море", 25.1, 40.35, ap(t, v("бяло") - .1), 25, (.12, .38, .62)); name(cx, "Западна Тракия", 25.7, 41.62, k1, 20, BAD); name(cx, "Западни покрайнини", 22.6, 43.42, k2[0], 20, BAD); name(cx, "Струмица", 22.55, 41.72, k2[1], 20, BAD)
    k = ap(t, v("няма") - .1); text(cx, "Ньойски договор, 1919", 1064, 166, 29, ACCENT, 1, "c"); pv.soldier(cx, 940, 278, .42, k); text(cx, "малка армия", 1000, 262, 32, INK, k); k = ap(t, v("огромни") - .1); pop(cx, 940, 372, k, sack, sc=.66); text(cx, "огромни суми", 1000, 384, 32, INK, k); q = v("бежанци"); k = ap(t, v("двеста") - .7); f = go(t, v("двеста") - .7, 1.6)
    if k > 0:
        cx.save(); cx.new_path(); cx.rectangle(871, 416, 386, 170); cx.clip(); cx.translate(lerp(640, 1052, f), 546); cx.scale(.60, .60); refugee(cx, min(t, v("двеста") + 1.0)); [art.person(cx, x, -34, .62, 1, CROWD[i], "neutral", look=(4, 0)) for i, x in ((0, -210), (2, -275))]; cx.restore(); line(cx, [(890, 548), (1240, 548)], (.60, .52, .38), k, 5)
        text(cx, "над 250 000 бежанци", 1064, 590, 32, INK, k, "c")
    tag(cx, "втора национална", 1064, 638, ap(t, v("втората") - .1), BAD, 28); tag(cx, "катастрофа", 1064, 684, ap(t, v("катастрофа") - .1), BAD, 28); cx.restore()

# ---------- 8. Сега ти ----------
def scene_you(cx, t, T):
    w = lambda s, n=1: W_(T, "s1", s, n); v = lambda s, n=1: W_(T, "s2", s, n); head(cx, "Сега ти"); cx.save(); clip(cx); rect(cx, 0, 106, W, 614, PAPER); c0, c1 = T["s1"][1], T["s2"][0]; text(cx, "Кое води до първата национална катастрофа?", 640, 160, 36, INK, ap(t, w("кое") - .1), "c"); ans = ap(t, c1 - .1); k1, k2 = ap(t, w("съюзът") - .1), ap(t, w("нападението") - .1); win = ap(t, v("печели") - .1); sola = v("сама") - .2
    for x, k, s, hot in ((335, k1, "съюзът", 0), (945, k2, "нападението", ans)):
        if k <= .02: continue
        cx.save(); cx.translate(x, 380); cx.scale(back(k), back(k)); rect(cx, -265, -185, 530, 370, WHITE, 1, mix(INK, BAD, hot), 4 + 6 * hot, 26)
        if x < 640:
            for i, (dx, s_, c) in enumerate(((-186, "България", (.16, .48, .28)), (-62, "Сърбия", (.42, .45, .74)), (62, "Гърция", (.25, .55, .78)), (186, "Черна гора", (.55, .30, .62)))): coat(cx, dx, 40, .62, 1, c, "kepi", False, {"r": dict(hand=(100, -60)), "l": dict(hand=(-100, -60))}); text(cx, s_, dx, 126, 21, INK, 1, "c")
        else:
            bs = go(t, sola, .7); cx.save(); cx.new_path(); rrect(cx, -262, -182, 524, 364, 24); cx.clip(); bgshape(cx, 0, -20, .55); text(cx, "България", 0, -8, 26, WHITE, 1, "c"); g = go(t, w("нападението") + .3, .8); fo = 1 - bs
            if fo > 0: layer(cx, fo, lambda: (arr(cx, (-120, -10), (-225, -10), g, (.16, .48, .28), 12, 0, False), arr(cx, (-70, 40), (-120, 135), g, (.16, .48, .28), 12, 0, False)))
            for a, b, s_, tx, ty in (((-235, -30), (-140, -25), "Сърбия", -205, -56), ((-80, 160), (-50, 75), "Гърция", -140, 160), ((0, -170), (0, -110), "Румъния", 66, -146), ((225, 120), (130, 60), "Османска империя", 160, 162)): arr(cx, a, b, bs, BAD, 11, 0, False); text(cx, s_, tx, ty, 20, INK, bs, "c")
            cx.restore()
        cx.restore(); text(cx, s, x, 618, 44, mix(INK, BAD, hot), k, "c")
    tag(cx, "победа в Първата балканска", 335, 682, win, OK, 28); tag(cx, "сама срещу всички съседи", 945, 682, ap(t, sola + .5), BAD, 28); countdown(cx, t, c0, c1, ap(t, w("спри")) * (1 - ap(t, c1 - .2, .4)), 640, 640, 44); quest(cx, 640, 420, 96, t, ap(t, w("спри")) * (1 - ans)); cx.restore()

# ---------- 9. Разкритието ----------
_LP = None
def libya(cx, k):
    """вмъкната картичка: Италия → Либия"""
    global _LP
    pr = geo.make_proj(14.5, 36.5, 0, 0, 640)
    if _LP is None: _LP = {n: _gg(EG[n], pr) for n in ("Italy", "Libya", "Tunisia", "Algeria", "Egypt", "Greece", "Albania", "Croatia", "France", "Slovenia", "Austria", "Bosnia and Herz.", "Montenegro", "Switzerland", "Turkey", "Serbia", "Macedonia", "Bulgaria") if n in EG}
    cx.save(); cx.new_path(); rrect(cx, -170, -150, 340, 300, 20); cx.clip(); rect(cx, -170, -150, 340, 300, bm.SEA); cx.set_fill_rule(1)
    for n, g in _LP.items(): bm.path(cx, g); cx.set_source_rgb(*{"Italy": (.52, .76, .50), "Libya": (.95, .80, .48)}.get(n, bm.GRAYL)); cx.fill_preserve(); cx.set_source_rgb(1, 1, 1); cx.set_line_width(1.5); cx.stroke()
    a, b = pr(14.2, 37.6), pr(13.6, 31.6); arr(cx, a, b, k, BAD, 9, 0, False); text(cx, "Италия", *[p + d for p, d in zip(pr(13.0, 42.6), (-4, 0))], 24, INK, 1, "c"); text(cx, "Либия", *pr(16.5, 28.0), 28, INK, 1, "c"); cx.restore(); cx.new_path(); rrect(cx, -170, -150, 340, 300, 20); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke()
from voyni import _g as _gg
def scene_fact(cx, t, T):
    w = lambda s, n=1: W_(T, "m2", s, n); f = w("мит", 2) - .05
    if t < f: mythpic(cx, t, T, "m2"); return
    it, od = w("първи са") - .4, w("само година") - .4; head(cx, "Мит!"); cx.save(); clip(cx)
    if t < it + .6:
        airfield(cx, t); rect(cx, 0, 610, W, 110, (.60, .76, .46)); cx.save(); cx.translate(420, 330 + 7 * math.sin(t * 1.3)); cx.rotate(-.05); cx.scale(1.35, 1.35); biplane(cx, t); cx.restore(); text(cx, "първа в света", 420, 540, 54, INK, 1, "c"); k = ap(t, f); cx.save(); cx.translate(420, 594); cx.rotate(-.04); tag(cx, "НЕ Е ВЯРНО", 0, 0, k, BAD, 40); cx.restore(); b = max(0, min(1, (t - f) / .5)); sign(cx, 955, 690, 1, "МИТ", BAD, 1.05 + .16 * math.sin(math.pi * b)); sign(cx, 1168, 690, 1 - ap(t, f, .35), "ФАКТ", OK, 1.05); tag(cx, "но с много истина", 1060, 400, ap(t, w("много") - .1), VIOLET, 34)
    def desert():
        vgrad(cx, 106, 600, (.58, .78, .94), (1, .93, .78)); clouds(cx, t, 0, W, [(.6, 170, .9, 8)]); 
        for y, c in ((560, (.95, .82, .56)), (612, (.90, .74, .46))): cx.new_path(); cx.move_to(0, y); cx.curve_to(260, y - 60, 480, y + 40, 760, y - 10); cx.curve_to(960, y - 46, 1120, y + 20, 1280, y - 20); cx.line_to(1280, 720); cx.line_to(0, 720); cx.close_path(); fillp(cx, c)
        for x, y, s in ((150, 600, 1), (250, 640, 1.2)): line(cx, [(x, y), (x + 10 * s, y - 90 * s)], (.55, .38, .22), 1, 11 * s); [line(cx, [(x + 10 * s, y - 90 * s), (x + 10 * s + 34 * s * math.cos(a), y - 90 * s + 22 * s * math.sin(a) - 6), (x + 10 * s + 56 * s * math.cos(a), y - 90 * s + 40 * s * math.sin(a) + 10)], (.24, .52, .28), 1, 8) for a in (-2.9, -2.2, -1.2, -.4, .3, 2.8)]
        a = go(t, w("италианците") - .5, 1.6); cx.save(); cx.translate(lerp(-300, 430, a) + 3 * (t - it), 300 + 6 * math.sin(t * 1.4)); cx.scale(1.3, 1.3); taube(cx, t); cx.restore(); pop(cx, 1060, 300, ap(t, w("италианците") - .1), libya, go(t, w("либия") - .3, .9)); tag(cx, "1911", 1060, 520, ap(t, w("единайста") - .3), ACCENT, 46); tag(cx, "първи: италианците", 590, 510, ap(t, w("италианците") + .3), INK, 38)
    def odrin():
        airfield(cx, t, ((.50, .68, .88), (.96, .94, .88))); rect(cx, 0, 612, W, 108, (.66, .74, .48)); cx.save(); cx.translate(250, 612); cx.scale(.52, .52); fortress(cx, t, 0); cx.restore(); tag(cx, "Одрин", 250, 668, ap(t, w("одрин") - .1), INK, 32); rails(cx, 560, 1280, 640); pop(cx, 1000, 640, ap(t, w("железопътната") - 2.6), station); a = go(t, od + .3, 2.0); X, Y = lerp(-320, 680, a) + 9 * max(0, t - od - 2.3), 270 + 6 * math.sin(t * 1.4); cx.save(); cx.translate(X, Y); cx.rotate(-.03); cx.scale(1.2, 1.2); biplane(cx, t); cx.restore()
        tag(cx, "1912", 1130, 190, ap(t, w("само година") + .3), ACCENT, 46); tag(cx, "Радул Милков", 210, 170, ap(t, w("радул") - .1), INK, 30); tag(cx, "Продан Таракчиев", 240, 226, ap(t, w("продан") - .1), INK, 30); th = w("хвърлят") - .1
        for i, x1 in enumerate((815, 1215)):
            q = (t - th - .55 * i) / 1.25
            if 0 < q < 1: x0 = 720 + 20 * i; grenade(cx, lerp(x0, x1, q), lerp(330, 632, q * q), 5 * q)
            puff(cx, x1, 632, (q - 1) / 1.1)
        tag(cx, "гарата", 1000, 696, ap(t, w("гара") - .1), INK, 30); tag(cx, "първи в Европа", 682, 440, ap(t, w("първата бомбардировка") - .1) if t > w("гара") else 0, OK, 50)
    layer(cx, ap(t, it, .5) * (1 - ap(t, od + .5, .1)), desert); layer(cx, ap(t, od, .5), odrin); cx.restore()

# ---------- 10. Край ----------
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); v = lambda s, n=1: W_(T, "x2", s, n); x2 = T["x2"][0]; cx.save(); clip(cx); rect(cx, 0, 106, W, 614, PAPER);
    for i, (x0, wd, y, st, h, e, col, s) in enumerate(((30, "българия", "1912–1913", OCC, (), "печелят", OK, "победа"), (440, "после", "1913", OCC, ("MVD", "MVC", "MVE", "MGE", "SDOB", "ETH"), "губи.", BAD, "губи"), (850, "в първата световна", "1915–1918", J13, ("WTG", "ZP12", "ZP3"), "губи отново", BAD, "губи отново"))):
        k = ap(t, w(wd) - .1 if wd != "българия" else w("българия") - .1)
        if k <= .02: continue
        ke = ap(t, (w("губи", 1) if e == "губи." else w(e)) - .1)
        def one():
            cx.save(); cx.new_path(); rrect(cx, x0, 190, 400, 330, 22); cx.clip(); cx.translate(x0, 190); cx.scale(.52, .52); cx.translate(-60, -106); cx.set_source_surface(surf(st), 0, 0); cx.paint(); hatch(cx, h, ke) if h else None; area(cx, ("MVD",), (.92, .62, 0), ap(t, w("македония") - .1) if i == 1 else 0, 7, .5); cx.restore()
            cx.new_path(); rrect(cx, x0, 190, 400, 330, 22); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); text(cx, y, x0 + 200, 168, 40, ACCENT, 1, "c")
        layer(cx, k, one); tag(cx, s, x0 + 200, 570, ke, col, 34)
    for i, x in enumerate((640, 1050)): tag(cx, ("първа", "втора")[i] + " катастрофа", x, 646, ap(t, w("двете") - .1 + .4 * i), (.45, .10, .10), 32)
    def last():
        rect(cx, 0, 106, W, 614, (.93, .90, .82)); rect(cx, 0, 560, W, 160, WOOD, 1, INK, 3); z = v("вземи") - .1
        for i, x in enumerate((330, 640, 950)): pop(cx, x, 420, ap(t, z + .25 * i), paper, "РЕШЕНИЕ", str(i + 1), VIOLET, 210, 250, INK, 28); quest(cx, x, 470, 90, t, ap(t, z + .25 * i))
        text(cx, "Твой ред!", 640, 214, 84, VIOLET, ap(t, v("твой") - .1), "c"); tag(cx, "раздел „Оживи урока“", 640, 650, ap(t, v("решения") - .1), VIOLET, 38)
    layer(cx, ap(t, x2 - .4, .5), last); cx.restore()

SCENES = [(["a0", "a1"], scene_open), (["m1"], scene_myth), (["b1", "b2"], scene_union), (["c1", "c2"], scene_first), (["d1", "d2", "d3"], scene_second), (["e1", "e2"], scene_ww), (["f1", "f2"], scene_neuilly), (["s1", "s2"], scene_you), (["m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
