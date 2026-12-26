# Филмче „Признаване на Независимостта на България“ (история 7 кл., Булвест, урок 18) — ТЕМПО: натрупване, по едно движение, малко текст
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl
# Паузите са точно тези от lines.py (gap=0). Картата е схема с границите от 1908 г.: Източна Румелия е в България, Кърджалийско и Родопите — не.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from tarnovo import *
from europe import GROUPS, EG, U, KARD, BG1885, TRANSYL, SEA, GRAYL
from bgmap import path
import geo
from shapely.geometry import Polygon
sys.path.append(os.path.join(HERE, "..", "7-fizika-tok")); sys.path.append(os.path.join(HERE, "..", "7-fizika-svetlina"))
from tok import sign
from light import tick

SUBJ, TITLE = "История и цивилизации · 7. клас", "Независимостта на България"
AUD = os.environ.get("AUD") or os.path.join(HERE, "audio_v2")
at, W_ = make_sync(LINES, AUD)
YR = {"p": None, "k": 0}
def head(cx, s=""):
    header(cx, SUBJ, TITLE, ""); 
    if YR["p"] is None: text(cx, s, W - 48, 84, 22, MUTED, 1, "r")
    else: yearline(cx, YR["p"], YR["k"])
def yr(fn, p0, p1, new=False):
    """лентата с години над сцената: маркерът минава от p0 до p1 в началото на сцената"""
    def f(cx, t, T): YR.update(p=lerp(p0, p1, go(t, .5, 1.1)), k=ap(t, .3) if new else 1); fn(cx, t, T); YR["p"] = None
    return f
def clip(cx): cx.rectangle(0, 106, W, 614); cx.clip()
def cross(cx, x, y, r, k, lw=13):
    if k <= 0: return
    e = ease(k); line(cx, [(x - r, y - r), (x - r + 2 * r * min(1, 2 * e), y - r + 2 * r * min(1, 2 * e))], BAD, 1, lw)
    if e > .5: line(cx, [(x + r, y - r), (x + r - 2 * r * (2 * e - 1), y - r + 2 * r * (2 * e - 1))], BAD, 1, lw)

def arrow(cx, x1, y1, x2, y2, k, color=ACCENT, lw=7):
    """стрелка с голям връх (тази от engine е твърде малка при дебела линия)"""
    if k <= 0.03: return
    x2, y2 = lerp(x1, x2, k), lerp(y1, y2, k); a = math.atan2(y2 - y1, x2 - x1); h = 3.2 * lw; bx, by = x2 - h * .8 * math.cos(a), y2 - h * .8 * math.sin(a)
    line(cx, [(x1, y1), (bx, by)], color, 1, lw); poly(cx, [(x2, y2), (x2 - h * math.cos(a - .5), y2 - h * math.sin(a - .5)), (x2 - h * math.cos(a + .5), y2 - h * math.sin(a + .5))], color)

# ---------- карта ----------
BOS = EG["Bosnia and Herz."]; SANDJ = U("Serbia", "Montenegro").intersection(Polygon([(18.95, 43.35), (19.6, 43.6), (20.25, 43.3), (20.85, 43.05), (20.6, 42.7), (19.9, 42.7), (19.3, 43.0)]))
REG = {"BG": BG1885, "OT": GROUPS["OT"].union(KARD).union(SANDJ), "BOS": BOS, "AH": GROUPS["AH"].difference(BOS), "SR": GROUPS["SR"].difference(SANDJ), "GR": GROUPS["GR"], "RO": EG["Romania"].difference(TRANSYL)}
AHC, BOSC = (0.80, 0.78, 0.52), (0.93, 0.80, 0.70)
class Map:
    def __init__(s, *pr):
        s.P = geo.make_proj(*pr); s.R = {k: s.g(v) for k, v in REG.items()}; s.B = [s.g(v) for v in EG.values()]; s.c = {}
    def g(s, v):
        out = []
        for p in (v.geoms if hasattr(v, "geoms") else [v]):
            if p.is_empty or p.geom_type != "Polygon": continue
            for r in [p.exterior, *p.interiors]: out.append([s.P(x, y) for x, y in r.coords])
        return out
    def reg(s, cx, key, col, k=1, out=WHITE, lw=2):
        if k <= 0: return
        cx.save(); clip(cx); cx.set_fill_rule(1); path(cx, s.R[key]); cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(*out, k); cx.set_line_width(lw); cx.stroke(); cx.restore()
    def base(s, cx, cols):
        key = tuple(sorted(cols.items()))
        if key not in s.c:
            sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); clip(c); c.set_source_rgb(*SEA); c.paint(); c.set_fill_rule(1)
            for p in s.B: path(c, p); c.set_source_rgb(*GRAYL); c.fill_preserve(); c.set_source_rgb(*GRAYL); c.set_line_width(1); c.stroke()
            for k, col in cols.items(): s.reg(c, k, col)
            text(c, "схема, граници от 1908 г.", 1262, 706, 16, MUTED, 1, "r"); s.c[key] = sf
        cx.set_source_surface(s.c[key]); cx.paint()
    def city(s, cx, lon, lat, name, k, side="r", size=22):
        if k <= 0: return
        x, y = s.P(lon, lat); circ(cx, x, y, 7, INK, k, WHITE, 2.5); w = text_w(cx, name, size); tx = x + 14 if side == "r" else x - 14 - w
        rect(cx, tx - 5, y - size * .8, w + 10, size * 1.2, WHITE, .82 * k, r=6); text(cx, name, tx, y + size * .25, size, INK, k)
M1 = Map(25.6, 42.05, 600, 425, 6100); M2 = Map(20.4, 43.6, 800, 455, 2650)
C1 = {"RO": (.90, .88, .80), "SR": (.88, .84, .78), "GR": (.84, .87, .90), "OT": OTTC, "BG": BGC}
C2 = {**C1, "AH": AHC, "BOS": OTTC}
SOF, IST = (23.32, 42.70), (28.98, 41.01)

# ---------- 1. Увод ----------
def scene_open(cx, t, T):
    head(cx); w = lambda x, n=1: W_(T, "a0", x, n); cx.save(); clip(cx); dayhill(cx); clouds(cx, t, 0, W, [(.1, 170, 1.1, 10), (.5, 210, .8, 7), (.85, 150, 1.0, 9)])
    pop(cx, 400, 520, 1, tarnovo, False, 1.5, sc=1.35); rect(cx, 0, 505, W, 220, (.60, .74, .46)); kp = w("празнуваме")
    for x in (90, 720): pv.flagpole(cx, x, 270, 510, 1); pv.flag(cx, x + 3, 274, 104, 66, "bg", 1, t)
    for i in range(8): bustle(cx, 60 + i * 104, 590, .8, i, ap(t, kp - .5 + .05 * i), t if t > kp + .2 else 0)
    cx.restore(); pop(cx, 1030, 270, ap(t, w("двайсет") - .1), calendar, "СЕПТЕМВРИ", 22, sc=.95); tag(cx, "Ден на Независимостта", 1030, 410, ap(t, w("независимостта")), BLUE, 28)
    k = go(t, w("обявена") - .3, .6)
    if k > 0:
        y0 = lerp(740, 492, k); rect(cx, 0, y0, W, 260, PAPER); line(cx, [(0, y0), (W, y0)], INK, 1, 3); y = y0 + 150; kk = ap(t, w("осма") - .3); circ(cx, 1060, y, 15, ACCENT, kk, INK, 3); text(cx, "1908", 1060, y - 34, 62, ACCENT, kk, "c"); text(cx, "независима", 1060, y + 58, 28, ACCENT, kk, "c")
        kk = ap(t, w("свободна")); circ(cx, 220, y, 15, OK, kk, INK, 3); text(cx, "1878", 220, y - 34, 62, OK, kk, "c"); text(cx, "свободна", 220, y + 58, 28, OK, kk, "c")
        kl = go(t, w("трийсет") - .3, .9); line(cx, [(244, y), (244 + 792 * kl, y)], MUTED, min(1, 4 * kl), 7) if kl > 0 else None; tag(cx, "30 години", 640, y - 28, ap(t, w("години") + .1), INK, 36)
        q = ap(t, w("липсвало")); text(cx, "?", 640, y + 66, 62 + 4 * math.sin(t * 2.4), BAD, q, "c")
    k = ap(t, T["a1"][0] - .3, .5)
    if k > 0:
        rect(cx, 0, 106, W, 614, PAPER, k)
        for x, w, fn, s, a in ((250, "от какво", None, "Какво я държи?", ()), (640, "точния", clocki, "Кога?", (max(0, t - W_(T, "a1", "точния")) * 1.4,)), (1030, "струва", sack, "Колко струва?", ())):
            q = ap(t, W_(T, "a1", w))
            if fn is None: chain(cx, (110, 330), (390, 330), go(t, W_(T, "a1", w), .9), 0, 26, 19); pop(cx, 250, 372, ap(t, W_(T, "a1", w) + .7), padlock, sc=1.7)
            else: pop(cx, x, 350, q, fn, *a, sc=2.0 if fn is clocki else 1.75)
            text(cx, s, x, 540, 36, INK, q, "c")

# ---------- 2. Мит или факт ----------
SEQ = list(range(22, 31)) + list(range(1, 6))
def panels(cx, t, lk, rk, fl=None):
    for x in (40, 450):
        cx.save(); cx.new_path(); rrect(cx, x, 126, 392, 564, 22); cx.clip(); vgrad(cx, 126, 690, (.62, .82, .97), (.94, .97, .99), x, 392); clouds(cx, t + x, x, x + 392, [(.15, 455, .8, 11), (.62, 520, .6, 8)], .85); rect(cx, x, 648, 392, 50, (.62, .78, .48)); 
        if x == 40: pop(cx, 236, 652, 1, tarnovo, sc=.76)
        else: pop(cx, 646, 652, 1, eiffel, sc=.72)
        cx.restore()
    if fl is None or fl <= 0: pop(cx, 236, 262, lk, calendar, "СЕПТЕМВРИ", 22, sc=1.02)
    else:
        i = min(12, int(fl * 13)); f = fl * 13 - i; pop(cx, 236, 262, 1, calendar, "СЕПТЕМВРИ" if i < 9 or (i == 8 and f < .5) else "ОКТОМВРИ", SEQ[i], sc=1.02, flip=min(1, f), nxt=SEQ[i + 1], col=RED if i < 9 else BLUE)
    pop(cx, 646, 262, rk, calendar, "ОКТОМВРИ", 5, sc=1.02, col=BLUE)
    tag(cx, "Търново", 236, 418, lk, INK, 26); tag(cx, "Париж", 646, 418, rk, INK, 26)
def myth(cx, t, T, m):
    head(cx, "Мит или факт?"); panels(cx, t, ap(t, W_(T, m, "двайсет")), ap(t, W_(T, m, "пети") - .2))
    text(cx, "2 дни?", 1060, 190, 54, INK, ap(t, W_(T, m, "два различни")), "c")
    tm, tf = (T[m][0] + 12.55, T[m][0] + 13.75) if m == "m2q" else (W_(T, m, "мит"), W_(T, m, "факт"))  # m2q: по тишините в звука
    sign(cx, 955, 660, ap(t, tm), "МИТ", BAD, 1.05); sign(cx, 1165, 660, ap(t, tf), "ФАКТ", OK, 1.05)
def quest(cx, t, a):
    k = ap(t, a)
    if k > 0: circ(cx, 1060, 300, 70, VIOLET, .15 * k); text(cx, "?", 1060, 339, 110 + 8 * math.sin(max(0, t - a) * 2.2), VIOLET, k, "c")
def scene_myth(cx, t, T): myth(cx, t, T, "m1"); quest(cx, t, W_(T, "m1", "запомни"))
def scene_fact(cx, t, T):
    if t < T["m2"][0] - .25: myth(cx, t, T, "m2q"); quest(cx, t, W_(T, "m2q", "въпроса")); return
    head(cx, "Мит или факт?"); a = W_(T, "m2", "изостава") - .1; fl = max(0, min(1, (t - a) / 2.6)); panels(cx, t, 1, 1, fl)
    sign(cx, 955, 660, 1, "МИТ", BAD, 1.05); sign(cx, 1165, 660, 1, "ФАКТ", OK, 1.05)
    tick(cx, 955, 420, 26, ap(t, W_(T, "m2", "мит"))); tick(cx, 1165, 420, 26, ap(t, W_(T, "m2", "факт")))
    k = ap(t, W_(T, "m2", "денят")); text(cx, "1 ден", 1060, 200, 46, INK, k, "c"); k = ap(t, W_(T, "m2", "датите")); text(cx, "2 дати", 1060, 258, 46, INK, k, "c")
    tag(cx, "стар календар", 236, 660, ap(t, W_(T, "m2", "стария")), RED, 26); k = ap(t, a + .2); text(cx, "+13 дни", 1060, 330, 50, BAD, k, "c")
    if fl >= 1: tag(cx, "=", 441, 262, ap(t, a + 2.8), OK, 54)

# ---------- 3. Веригата ----------
def icons3(cx, ks):
    for (lo, la), fn, k in zip(((23.45, 43.15), (25.15, 43.0), (26.95, 43.0)), (crown, parliament, soldier_i), ks): x, y = M1.P(lo, la); pop(cx, x, y, k, fn, sc=.95 if fn is not soldier_i else 1.0)
def sultan(cx, x, y, s, k): fez_head(cx, x, y, s, k, beard=True, arms={"r": dict(hand=(20, -58)), "l": dict(hand=(-20, -58))}); pv.icon(cx, "crescent", x, y - 96 * s, k, 1.1 * s)
def scene_vassal(cx, t, T):
    head(cx, "Веригата"); M1.base(cx, C1); boat(cx, 1010 + 3.2 * t, 330, t, 1.0); w = lambda s: W_(T, "b1", s)
    icons3(cx, [ap(t, w("княз")), ap(t, w("парламент")), ap(t, w("армия"))])
    pop(cx, 150, 400, ap(t, w("берлинския")), paper, "БЕРЛИНСКИ|ДОГОВОР", "1878", sc=.95)
    k = ap(t, w("подчинена") - .7); ix, iy = M1.P(*IST); sultan(cx, ix + 70, iy + 85, .78, k); tag(cx, "Цариград", ix + 70, iy + 122, k, INK, 24)
    p1 = M1.P(25.1, 42.38); chain(cx, (ix + 25, iy + 20), p1, go(t, w("подчинена") - .2, 1.1), 0, 34, 15); pop(cx, p1[0], p1[1], ap(t, w("султана") + .2), padlock, sc=1.25)
    tag(cx, "васална зависимост", 420, 660, ap(t, w("васална")), BAD, 38)

# ---------- 4. У дома ----------
def desk(cx, x, y):
    rect(cx, x - 84, y - 64, 168, 14, WOOD, 1, INK, 2.5, 4); rect(cx, x - 74, y - 50, 148, 62, mix(WOOD, INK, .12), 1, INK, 2.5); rect(cx, x - 58, y - 78, 52, 14, WHITE, 1, INK, 2); line(cx, [(x + 40, y - 64), (x + 54, y - 104)], INK, 1, 3); rect(cx, x + 30, y - 78, 18, 14, BLUE, 1, INK, 2, 3)
def clerk(cx, x, y, i, col, k=1, step=0.0, up=False, flip=False, mad=False):
    st = [SUIT((.3, .2, .12), (.42, .40, .38)), SUIT((.12, .1, .08), (.34, .36, .42)), SUIT((.6, .42, .2), (.44, .38, .32))][i % 3]
    art.person(cx, x, y - 5 * abs(math.sin(step)), .84, k, st, "sulk" if up or mad else "smile", legs=up, flip=flip); circ(cx, x + (17 if not flip else -17), y - 80 - 5 * abs(math.sin(step)), 11, col, k, WHITE, 2.5)
def chest(cx, op=0.0):
    """държавната хазна"""
    cx.save(); cx.translate(0, -52); cx.rotate(0); poly(cx, [(-92, 0), (-92, -34 - 26 * op), (92, -34 - 26 * op), (92, 0)], mix(WOOD, INK, .18), 1, INK, 3); cx.restore()
    if op > .1: [coin(cx, -66 + n * 22, -58 - 9 * (n % 2), 1, 16) for n in range(7)]
    rect(cx, -96, -52, 192, 96, WOOD, 1, INK, 3, 6); [rect(cx, x, -52, 12, 96, GOLD, 1, INK, 2) for x in (-74, 62)]; rect(cx, -16, -46, 32, 30, GOLD, 1, INK, 2.5, 5); circ(cx, 0, -31, 5, INK)
def post(cx): rect(cx, -52, -34, 104, 68, (.99, .96, .87), 1, INK, 2.5, 5); text(cx, "служба", 0, 6, 22, INK, 1, "c"); circ(cx, 34, 20, 9, ACCENT, 1, INK, 1.5)
def scene_office(cx, t, T):
    head(cx, "Вкъщи"); w = lambda s, n=1: W_(T, "c1", s, n)
    rect(cx, 0, 106, W, 470, (.95, .90, .80)); rect(cx, 0, 560, W, 160, (.76, .62, .46)); rect(cx, 0, 552, W, 10, WOOD)
    A, B = BLUE, ACCENT; ch = go(t, w("сменят") - .2, .6); rect(cx, 330, 135, 180, 110, WHITE, 1, INK, 3, 8)
    cx.save(); cx.translate(420, 190); cx.scale(max(.03, abs(math.cos(ch * math.pi))), 1); circ(cx, 0, 0, 38, A if ch < .5 else B, 1, INK, 3); pv.star(cx, 0, 0, 22, WHITE, 1); cx.restore(); text(cx, "партия на власт", 420, 280, 24, INK, 1, "c")
    rect(cx, 700, 135, 74, 150, WOOD, 1, INK, 3, 8); circ(cx, 737, 176, 27, WHITE, 1, INK, 2.5); line(cx, [(737, 176), (737, 157)], INK, 1, 3); line(cx, [(737, 176), (751, 181)], INK, 1, 3); an = .32 * math.sin(t * 3.1); line(cx, [(737, 210), (737 + 48 * math.sin(an), 210 + 48 * math.cos(an))], GOLD, 1, 3); circ(cx, 737 + 48 * math.sin(an), 210 + 48 * math.cos(an), 9, GOLD, 1, INK, 2)
    out = go(t, w("често") - .1, 1.6); inn = go(t, w("раздава") - .7, 1.4)
    for i, x in enumerate((150, 420, 690)):
        if out < 1: clerk(cx, x - (x + 160) * out, 545 if out <= 0 else 575, i, A, 1, out * 26, up=out > 0, flip=False, mad=t > w("вътре"))
        if inn > 0: clerk(cx, lerp(-120 - (2 - i) * 150, x, inn), 575 if inn < 1 else 545, i + 1, B, 1, (1 - inn) * 26, up=False)
        desk(cx, x, 640)
    fa = 1 - ap(t, w("партия") - .8, .5); chain(cx, (1290, 440), (850, 175), 1, 0, 46, 20, fa); faded(cx, fa, lambda: pop(cx, 846, 185, 1, padlock, sc=1.5))
    for i, x in enumerate((150, 420, 690)): # „вътре не е спокойно“: караница
        k = ap(t, w("вътре") + i * .45) * (1 - ap(t, w("сменят") - .4, .3))
        if k > 0: y = 330 + 4 * math.sin(t * 5 + i * 2); poly(cx, [(x + 40, y + 34), (x + 24, y + 62), (x + 62, y + 32)], WHITE, k, INK, 2.5); rect(cx, x + 14, y - 32, 88, 68, WHITE, k, INK, 2.5, 18); text(cx, "!?" if i % 2 else "!!", x + 58, y + 18, 46, BAD, k, "c")
    # партията раздава служби, а хората ѝ се обогатяват
    X3 = (150, 420, 690); kb = ap(t, w("партия") - .2); st = SUIT((.25, .18, .12), (.24, .24, .30)); tp, tr = w("раздава"), w("обогатяват")
    hand = {"l": dict(hand=(-78, -120))} if t > tp - .3 else None
    art.person(cx, 960, 600, 1.12, kb, st, "smile", arms=hand, look=(-3, 0)); facial(cx, 960, 600, 1.12, kb, st["hair"], False); tophat(cx, 960, 600, 1.12, kb); circ(cx, 984, 506, 13, B, kb, WHITE, 2.5); tag(cx, "партията", 960, 332, kb, B, 28)
    for i in range(3):
        f = go(t, tp - .1 + i * .4, 1.0); land = ap(t, tp + 1.2 + i * .4, .4)
        if 0 < f and land < 1: faded(cx, 1 - land, lambda: pop(cx, lerp(880, X3[i], f), lerp(470, 500, f) - 120 * math.sin(math.pi * f), 1, post))
    kc = ap(t, tr - 1.0); pop(cx, 1170, 640, kc, chest, go(t, tr - .5, .4)); text(cx, "държавна хазна", 1166, 712, 23, INK, kc, "c")
    for i in range(3):
        got = sum(1 for n in range(5) if t > tr + .95 + n * .30 + i * .1)
        for n in range(got): coin(cx, X3[i] - 6, 570 - n * 9, 1, 17)
        for n in range(5):
            f = (t - tr + .05 - n * .30 - i * .1) / 1.0
            if 0 < f < 1: coin(cx, lerp(1170, X3[i] - 6, f), lerp(570, 566, f) - (150 + 40 * i) * math.sin(math.pi * f), 1, 17)
    tag(cx, "партизанщина", 420, 335, ap(t, w("партизанщина")), BAD, 36)

# ---------- 5. Театърът ----------
def whistle(cx, x, y, t, k, i):
    if k <= 0: return
    for j in range(3): r = 20 + 15 * j + 5 * math.sin(t * 9 + i); cx.new_path(); cx.arc(x, y, r, math.pi * .82, math.pi * 1.18); cx.set_source_rgba(*BAD, k * (1 - .25 * j)); cx.set_line_width(5); cx.set_line_cap(1); cx.stroke()
def scene_theatre(cx, t, T):
    head(cx, "1907"); w = lambda s: W_(T, "c2", s); vgrad(cx, 106, 600, (.33, .36, .62), (.96, .74, .56)); clouds(cx, t, 0, W, [(.1, 210, 1.2, 14), (.45, 160, .9, 10), (.9, 230, 1.3, 12)], .45, (1, .86, .80)); rect(cx, 0, 590, W, 130, (.74, .70, .66))
    for i in range(14): line(cx, [(i * 100 - 20, 720), (i * 92 + 40, 592)], (.64, .60, .57), 1, 2)
    pop(cx, 640, 585, 1, theatre, sc=1.0); tag(cx, "Народен театър", 640, 160, ap(t, w("театър") - .6), INK, 30)
    for i in range(6):
        k = ap(t, w("студентите") + i * .13); x = 900 + (i % 3) * 118 + (i // 3) * 50; y = 640 + (i // 3) * 62
        wk = ap(t, w("освиркват")); art.person(cx, x, y, .88, k, STUD[i % 3], "open" if wk > 0 else "frown", legs=False, flip=True, look=(3, 0), arms={"r": dict(hand=(18, -146))} if wk > 0 else None); whistle(cx, x - 40, y - 132, t, wk, i)
    k = go(t, w("княз") - .3, 1.3)
    if k > 0: tophatx = lerp(-80, 330, k); st = abs(math.sin(k * 14)) * 6 * (k < 1); ferdinand(cx, tophatx, 604 - st, 1.10, 1, expr="frown" if k >= 1 else "neutral", look=(3, 0), crownk=.85)

# ---------- 6. Моментът ----------
def scene_moment(cx, t, T):
    head(cx, "Моментът"); M2.base(cx, C2); boat(cx, 640 + 1.6 * t, 640, t, .8); d1 = lambda s: W_(T, "d1", s); d2 = lambda s: W_(T, "d2", s)
    k = go(t, d2("иска") - .1, 1.0); M2.reg(cx, "BOS", AHC, .9 * k); M2.reg(cx, "BOS", AHC, 0)
    for (lo, la), s in (((24.9, 42.65), "България"), ((15.9, 47.4), "Австро-Унгария"), ((14.3, 42.75), "Босна и Херцеговина")):
        kk = {"България": 1, "Австро-Унгария": ap(t, d2("австро")), "Босна и Херцеговина": ap(t, d2("босна"))}[s]; x, y = M2.P(lo, la); tag(cx, s, x, y, kk, INK, 21); (line(cx, [(x + 40, y - 24), M2.P(17.2, 44.0)], INK, kk, 3) if s[:2] == "Бо" else None)
    if k > 0: a, b = M2.P(16.6, 46.85), M2.P(17.7, 44.8); arrow(cx, *a, *b, k, BAD, 9)
    # Малинов и чекмеджето
    rect(cx, 24, 126, 356, 566, PAPER, 1, INK, 3, 20); kp = ap(t, d1("правителство")); malinov(cx, 200, 466, 1.2, kp, legs=False, look=(-3, 0) if t > d1("тайно") else (0, 0), arms={"r": dict(hand=(50, -66)), "l": dict(hand=(-50, -66))})
    tag(cx, "1908", 88, 176, ap(t, d1("осма") - .2), ACCENT, 34)
    op = go(t, d1("тайно") - .5, .5) - go(t, d1("чака") + .5, .5); pk = go(t, d1("тайно"), .9); ks = 1 if t > d1("правителство") else 0
    if kp > 0:
        rect(cx, 52, 392, 300, 22, WOOD, kp, INK, 3, 5); rect(cx, 66, 414, 272, 236, mix(WOOD, INK, .15), kp, INK, 3)
        rect(cx, 86, 436, 232, 66, (.10, .08, .06), kp)
        if pk > 0 and op > 0.02:
            cx.save(); cx.rectangle(60, 110, 300, 336 + 60); cx.clip(); rect(cx, 142, lerp(330, 470, pk), 120, 76, (.99, .96, .87), 1, (.55, .42, .25), 2.5, 4); text(cx, "Независимост", 202, lerp(330, 470, pk) + 34, 16, INK, 1, "c"); cx.restore()
        dy = 34 * op; rect(cx, 80, 436 + dy, 244, 70, mix(WOOD, WHITE, .10), kp, INK, 3, 5); circ(cx, 202, 471 + dy, 8, GOLD, kp, INK, 2)
        rect(cx, 80, 530, 244, 96, mix(WOOD, WHITE, .10), kp, INK, 3, 5); circ(cx, 202, 578, 8, GOLD, kp, INK, 2)
        pop(cx, 202, 474, ap(t, d1("чака") + 1.0), padlock, sc=1.0)
    kd = ap(t, d1("решава") - .1) * (1 - ap(t, T["d2"][0] - .5, .4))
    if kd > 0: art.dream(cx, 420, 132, 300, 170, (290, 250), kd, ACCENT); chain(cx, (470, 185), (670, 185), 1, max(0, min(1, (t - d1("скъса")) / 1.2)), 22, 15, kd)
    # Цариград
    ix, iy = M2.P(*IST); kb = d2("избухва"); M2.reg(cx, "OT", (.62, .24, .22), .55 * go(t, kb - .1, .7)); k = ap(t, d2("османската")); sultan(cx, ix + 10, iy + 100, .92, k)
    lose = go(t, d2("губи") - .1, 1.0); pop(cx, ix + 10, iy - 160 + 14 * lose, k, crown, sc=lerp(1.05, .5, lose)); 
    b = (t - kb) / 1.0
    if 0 < b < 1:
        for i in range(12): a = i * TAU / 12; r0, r1 = 60 + 90 * b, 85 + 130 * b; line(cx, [(ix + r0 * math.cos(a), iy + r0 * math.sin(a)), (ix + r1 * math.cos(a), iy + r1 * math.sin(a))], ENERGY, 1 - b, 8)
    tag(cx, "юли: Младотурска революция", ix - 45, iy + 140, ap(t, d2("младотурската")), BAD, 24)

# ---------- 7. Масата ----------
AMB = [SUIT((.75, .60, .35), (.22, .34, .30)), SUIT((.28, .18, .12), (.26, .28, .44)), SUIT((.55, .55, .55), (.36, .22, .26))]
def portrait(cx): rect(cx, -62, -78, 124, 150, GOLD, 1, INK, 3, 6); rect(cx, -50, -66, 100, 126, (.30, .40, .42), 1, INK, 2); cx.save(); cx.rectangle(-50, -66, 100, 126); cx.clip(); fez_head(cx, 0, 92, .62, 1, beard=True); cx.restore()
def envelope(cx): rect(cx, -58, -38, 116, 76, (1, .98, .92), 1, INK, 3, 5); line(cx, [(-56, -35), (0, 6), (56, -35)], INK, 1, 3); circ(cx, 0, 8, 11, RED, 1, INK, 2)
def dinner(cx, t, kh, ka, kc, kt=1):
    """масата: kh = Тевфик паша, ka = [3 посланици], kc = празният стол"""
    for i, x in enumerate((330, 490, 650)): chair(cx, x, 560)
    chair(cx, 810, 560, 1 if kc <= 0 else 0); chair(cx, 810, 560, kc, True)
    for i, x in enumerate((330, 490, 650)): art.person(cx, x, 566, .98, ka[i], AMB[i], "smile", legs=False, look=(2 - i * 2, 0)); facial(cx, x, 566, .98, ka[i], AMB[i]["hair"], i == 2)
    fez_head(cx, 140, 556, 1.02, kh, legs=True, arms={"r": dict(hand=(78, -128))}, expr="smile", look=(3, 0))
    poly(cx, [(232, 548), (902, 548), (940, 604), (194, 604)], (.97, .94, .88), 1, INK, 3); rect(cx, 194, 604, 746, 60, (.88, .83, .74), 1, INK, 3); 
    for x in (330, 490, 650, 810): plate(cx, x, 574)
    for x in (410, 730): candles(cx, x, 578, t + x)
def scene_dinner(cx, t, T):
    head(cx, "Поводите"); w = lambda s, n=1: W_(T, "e1", s, n); rect(cx, 0, 106, W, 520, (.30, .20, .30)); rect(cx, 0, 626, W, 94, (.38, .22, .18))
    for x in range(20, 1000, 118): cx.new_path(); cx.arc(x + 59, 210, 50, math.pi, TAU); cx.line_to(x + 109, 420); cx.line_to(x + 9, 420); cx.close_path(); fillp(cx, (.37, .26, .37), 1)
    rect(cx, 1000, 106, 280, 614, (.12, .14, .28)); rect(cx, 984, 106, 20, 614, WOOD, 1, INK, 3)
    pop(cx, 490, 250, ap(t, w("султанът")), portrait, sc=1.05); k = go(t, w("рожден") - .1, .9)
    for i in range(int(24 * k)): x = 60 + i * 38; circ(cx, x, 128 + 14 * math.sin(i * math.pi / 4) ** 2, 9, (GOLD, RED, OK)[i % 3], 1, INK, 1.5)
    dinner(cx, t, ap(t, w("тевфик") - .3), [ap(t, w("посланици") - .3 + i * .28) for i in range(3)], ap(t, w("остава") - .2))
    kg = ap(t, w("българският")); st = SUIT((.20, .14, .10), (.24, .36, .52)); art.person(cx, 1140, 590, 1.1, kg, st, "neutral", look=(-3, 0)); facial(cx, 1140, 590, 1.1, kg, st["hair"], False); tag(cx, "Гешов", 1140, 300, ap(t, w("гешов")), BLUE, 32)
    k = ap(t, w("без покана") - .1); pop(cx, 1140, 208, k, envelope, sc=.95); cross(cx, 1140, 208, 42, ap(t, w("покана") + .1), 11); tag(cx, "повод 1", 490, 690, ap(t, w("повод")), BAD, 32); tag(cx, "Цариград", 840, 200, ap(t, w("цариград")), INK, 28)

# ---------- 8. Железницата ----------
def railman(cx, x, y, s, k, step=0.0, flip=False):
    st = dict(hair=(.2, .14, .1), shirt=(.20, .34, .52), pants=(.18, .20, .28), kind="dad"); yy = y - 6 * abs(math.sin(step)); art.person(cx, x, yy, s, k, st, "smile", flip=flip); facial(cx, x, yy, s, k, st["hair"], False); pv.cap(cx, x, yy, s, k, (.16, .24, .40), flip)
def scene_rail(cx, t, T):
    """чия е железницата, кой стачкува и срещу кого. Времената са по тишините в e2.wav (s = началото на репликата)"""
    head(cx, "Поводите"); s = T["e2"][0]; q = lambda d, l=.35: ap(t, s + d, l); cx.save(); clip(cx); dayhill(cx)
    ts, tg = s + 12.0, s + 19.9; dist = 95 * min(max(0, t), ts); b = max(0, min(1, (t - ts) / 1.2)); dist += 95 * 1.2 * (b - b * b / 2); g = max(0, t - tg); dist += 24 * g * g if g < 2.5 else 150 + 120 * (g - 2.5); mv = max(1 - b, min(1, g / .6))
    for n in range(8):
        h = (150, 210, 180, 230)[n % 4]; c = (.58, .54, .60, .52)[n % 4]; x = (n * 370 - dist * .35) % 2960 - 700
        cx.new_path(); cx.move_to(x - 330, 560); cx.curve_to(x - 150, 560 - h * 1.3, x + 150, 560 - h * 1.3, x + 330, 560); cx.close_path(); fillp(cx, (c * .8, c * 1.25, c * .75), 1)
    clouds(cx, t, 380, W, [(.2, 330, .9, 8)], .8); rect(cx, 0, 552, W, 170, (.70, .80, .52)); rails(cx, -40 - dist % 34, W + 40, 612)
    # семафорът: червено, когато влаковете спират
    kr = q(15.8); green = g > 0; rect(cx, 1192, 452, 9, 156, STEEL, 1, INK, 2) if mv < 1 or b > 0 and g < 1.2 else None
    if b > 0 and g < 1.2: rect(cx, 1176, 420, 42, 74, INK, 1, INK, 2, 10); circ(cx, 1197, 440, 13, BAD if kr > 0 and not green else (.35, .15, .15), 1); circ(cx, 1197, 473, 13, (.20, .80, .40) if green else (.12, .30, .18), 1); glow(cx, 1197, 440, 60, (1, .2, .1), .5 * kr if not green else 0)
    x = 560; smoke(cx, x + 92, 440, t, .9 * mv + .06, sp=.6 + .5 * mv); kc, kb = q(9.9), q(23.0)
    for i in range(2):
        cx.save(); cx.translate(x - 292 - i * 292, 612); wagon(cx, dist, (.55, .22, .20))
        if kc > 0:
            fl = max(.03, abs(math.cos(kb * math.pi))); cx.translate(0, -56); cx.scale(1, fl * min(1, kc)); own = kb > .5; rect(cx, -112, -18, 224, 36, OK if own else (1, .98, .92), 1, INK, 2.5, 6); text(cx, "БЪЛГАРИЯ" if own else "ЧУЖДА КОМПАНИЯ", 0, 8, 22 if own else 20, WHITE if own else BAD, 1, "c")
        cx.restore()
    cx.save(); cx.translate(x, 612); loco(cx, dist); cx.restore()
    if kb > .5: pv.flagpole(cx, x - 128, 360, 442, 1); pv.flag(cx, x - 125, 364, 92, 58, "bg", ap(t, s + 23.2), t)
    # работниците на компанията
    WR = dict(hair=(.45, .28, .15), shirt=(.62, .24, .20), pants=(.30, .24, .24), kind="dad"); drv = 1 - q(12.1, .3)
    def cab(st, k, capc):
        if k <= 0: return
        cx.save(); cx.translate(x - 83, 612); cx.rectangle(-27, -146, 54, 42); cx.clip(); art.person(cx, 0, -40, .5, k, st, "smile", legs=False); facial(cx, 0, -40, .5, k, st["hair"], False); pv.cap(cx, 0, -40, .5, k, capc); cx.restore()
    cab(WR, drv, (.42, .14, .12)); off = go(t, s + 18.6, 1.1)
    for i in range(3):
        k = q(12.3 + i * .25)
        if k > 0 and off < 1:
            xx = 790 + i * 120 + 620 * off + (18 if i else -8); y = 600 - (5 * abs(math.sin(t * 4 + i)) if b >= 1 and off <= 0 else 0) - 6 * abs(math.sin(off * 20)) * (off > 0); art.person(cx, xx, y, .72, k, WR, "open" if off <= 0 else "neutral", arms={"r": dict(hand=(62, -205))} if off <= 0 else None); facial(cx, xx, y, .72, k, WR["hair"], False); pv.cap(cx, xx, y, .72, k, (.42, .14, .12))
    k = q(13.3) * (1 - q(18.4, .3))
    if k > 0: yy = 4 * math.sin(t * 4); rect(cx, 905, 440 + yy, 8, 60, WOOD, k, INK, 2); rect(cx, 740, 366 + yy, 380, 62, WHITE, k, INK, 3, 8); text(cx, "По-високи заплати!", 930, 408 + yy, 34, BAD, k, "c")
    # българските железничари
    for i in range(2):
        k = go(t, s + 17.5 + i * .3, 1.7); gone = ap(t, s + 19.4 + i * .1, .3)
        if 0 < k and gone < 1: railman(cx, lerp(-90 - i * 40, 470 - i * 90, k), 604, .84, 1 - gone, (1 - k) * 22)
    BR = dict(hair=(.2, .14, .1), shirt=(.20, .34, .52), pants=(.2, .2, .3), kind="dad"); cab(BR, q(19.6, .3), (.16, .24, .40)); cx.restore()
    # султанът дава линията на компанията
    kp = q(8.3)
    if kp > 0:
        rect(cx, 856, 122, 398, 226, PAPER, kp, INK, 3, 18); cx.save(); cx.new_path(); rrect(cx, 858, 124, 394, 222, 17); cx.clip(); m = go(t, s + 9.2, 1.0); CM = SUIT((.55, .40, .22), (.30, .26, .40))
        sultan(cx, 940, 312, .70, kp); km = q(9.7); art.person(cx, 1160, 312, .70, km, CM, "smile" if t < s + 12 else "sulk", legs=False, look=(-3, 0)); facial(cx, 1160, 312, .70, km, CM["hair"], False); tophat(cx, 1160, 312, .70, km); cx.restore()
        if t > s + 8.9: cx.save(); cx.translate(lerp(985, 1092, m), 250 - 30 * math.sin(math.pi * m)); cx.scale(.36, .36); paper(cx, "линията", "", w=170, h=130, tsize=34); cx.restore()
        tag(cx, "чужда компания", 1130, 336, q(10.2), BAD, 23); cross(cx, 1092, 250, 26, q(23.6, .5), 9)
    rect(cx, 30, 126, 330, 190, (.30, .20, .30), 1, INK, 3, 16); cx.save(); cx.new_path(); rrect(cx, 32, 128, 326, 186, 15); cx.clip(); cx.translate(10, 62); cx.scale(.355, .355); dinner(cx, t, 1, [1, 1, 1], 1); cx.restore()
    tag(cx, "повод 1", 195, 300, 1, BAD, 22); tag(cx, "повод 2", 470, 180, q(.7), BAD, 32); tag(cx, "стачка", 680, 180, q(12.8), ACCENT, 38); ke = go(t, s + 21.3, .5); line(cx, [(606, 170), (606 + 148 * ke, 170)], INK, 1, 7) if ke > 0 else None
    tag(cx, "Южна България", 330, 690, q(3.9), INK, 28); tag(cx, "наша земя", 560, 690, q(5.7), OK, 28); k = q(7.4); tag(cx, "не наша железница", 830, 690, k * (1 - q(23.0)), BAD, 28); tag(cx, "наша железница", 830, 690, q(23.4), OK, 28)

# ---------- 9. Нощният влак ----------
def ship(cx, t):
    poly(cx, [(-190, -30), (180, -30), (150, 20), (-160, 20)], (.92, .92, .94), 1, INK, 3); rect(cx, -170, -10, 330, 8, RED); rect(cx, -110, -72, 190, 42, WHITE, 1, INK, 3, 5); 
    for i in range(6): circ(cx, -90 + i * 30, -51, 8, (1, .85, .45), 1, INK, 2)
    rect(cx, -20, -128, 30, 56, (.16, .22, .42), 1, INK, 3); rect(cx, -20, -114, 30, 10, GOLD); line(cx, [(120, -30), (120, -140)], INK, 1, 4); pv.flag(cx, 122, -138, 46, 30, "bg", 1, t)
def lantern(cx, x, y, t): glow(cx, x, y, 72, (1, .82, .40), .55); rect(cx, x - 9, y - 12, 18, 24, (1, .86, .45), 1, INK, 2.5, 4); line(cx, [(x - 6, y - 13), (x, y - 22), (x + 6, y - 13)], INK, 1, 2.5)
def meeting(cx, t, T):
    """Фердинанд при императора: двореца, договорката"""
    head(cx); w = lambda s: W_(T, "f1", s); rect(cx, 0, 106, W, 470, (.88, .82, .70)); rect(cx, 0, 576, W, 144, (.60, .42, .30))
    for x in (120, 420, 860, 1160): rect(cx, x - 66, 150, 132, 300, (.60, .76, .90), 1, (.80, .64, .30), 10, 8); clouds_in(cx, x, t); poly(cx, [(x - 84, 138), (x - 26, 138), (x - 70, 470), (x - 84, 470)], (.62, .16, .18), 1, INK, 2.5); poly(cx, [(x + 84, 138), (x + 26, 138), (x + 70, 470), (x + 84, 470)], (.62, .16, .18), 1, INK, 2.5)
    line(cx, [(640, 106), (640, 170)], GOLD, 1, 5); [flame(cx, 640 + dx, 208, t + dx, .8) for dx in (-60, -20, 20, 60)]; line(cx, [(570, 208), (710, 208)], GOLD, 1, 8)
    ka = ap(t, w("императора") - .3); kh = go(t, w("действат") - .4, .6); kf = go(t, .3, 1.2); hx = lerp(40, 92, kh); hy = lerp(-22, -88, kh)
    franz(cx, 762, 580, 1.25, ka, arms={"r": dict(hand=(hx, hy))}, flip=True); ferdinand(cx, lerp(-100, 518, kf), 580 - 6 * abs(math.sin(kf * 18)) * (kf < 1), 1.25, 1, arms={"r": dict(hand=(hx, hy))}, look=(3, 0), crownk=.8)
    tag(cx, "Австро-Унгария", 640, 690, ap(t, w("австро")), INK, 32); tag(cx, "тайно", 640, 272, ap(t, w("тайно")), BAD, 38); tag(cx, "Франц Йосиф", 940, 420, ka, BLUE, 26)
def clouds_in(cx, x, t): cx.save(); cx.rectangle(x - 60, 156, 120, 288); cx.clip(); clouds(cx, t + x, x - 60, x + 60, [(.3, 250, .7, 6)], .9); cx.restore()
def scene_night(cx, t, T):
    tb = W_(T, "f1", "после") - .25; fx = ap(t, tb, .5)
    if fx < 1: meeting(cx, t, T)
    if fx > 0: faded(cx, fx, lambda: night(cx, t, T))
def night(cx, t, T):
    head(cx, "Пътят"); w = lambda s: W_(T, "f1", s); cx.save(); clip(cx); ts = w("тръгва") - .2; T1 = T["f1"][1] + 1.0 - ts; f = max(0, min(1, (t - ts) / T1)); e = f * f * (3 - 2 * f); cam = 1720 * e
    nightsky(cx); circ(cx, 1060 - cam * .04, 196, 38, (1, .96, .80)); glow(cx, 1060 - cam * .04, 196, 130, (1, .96, .80), .28)
    for i in range(9): x = i * 420 - cam * .35; h = 150 + 60 * math.sin(i * 2.1); cx.new_path(); cx.move_to(x - 330, 600); cx.curve_to(x - 140, 600 - h * 1.3, x + 140, 600 - h * 1.3, x + 330, 600); cx.close_path(); fillp(cx, (.13, .17, .33), 1)
    cx.translate(-cam, 0); tx = 2760
    glow(cx, tx, 470, 360, (1, .78, .45), .30); pop(cx, tx, 588, 1, tarnovo, True, 1.25, sc=1.5)
    rect(cx, 470, 580, 3200, 150, (.12, .20, .20)); vgrad(cx, 560, 720, (.16, .27, .48), (.08, .14, .30), -20, 500)
    for i in range(6): y = 590 + i * 22; line(cx, [(20 + i * 50 + 12 * math.sin(t + i), y), (130 + i * 50 + 12 * math.sin(t + i), y)], (.45, .58, .80), .6, 3)
    text(cx, "Дунав", 96, 690, 28, (.75, .84, .98), 1); poly(cx, [(470, 575), (520, 560), (520, 720), (440, 720)], (.26, .26, .30), 1, INK, 2)
    sx = lerp(-230, 235, go(t, w("после") - .2, 3.0)); cx.save(); cx.translate(sx, 578 + 3 * math.sin(t * 1.6)); ship(cx, t); cx.restore(); smoke(cx, sx - 5, 445, t, .5, True)
    # гарата в Русе
    rect(cx, 560, 400, 230, 184, (.55, .42, .36), 1, INK, 3); poly(cx, [(540, 402), (580, 352), (770, 352), (810, 402)], (.36, .18, .18), 1, INK, 3); rect(cx, 610, 416, 130, 34, WHITE, 1, INK, 2, 5); text(cx, "РУСЕ", 675, 443, 27, INK, 1, "c")
    for x in (580, 730): rect(cx, x, 474, 40, 52, (1, .84, .45), 1, INK, 2.5)
    rect(cx, 652, 484, 46, 100, WOOD, 1, INK, 2.5); rails(cx, 820, 3700, 640); rect(cx, 500, 584, 340, 12, (.45, .45, .50), 1, INK, 2)
    X = 1330 + 1080 * e; 
    for i in range(2): cx.save(); cx.translate(X - 292 * (i + 1) + 0, 640); wagon(cx, X, light=True, royal=i == 0); cx.restore()
    cx.save(); cx.translate(X, 640); loco(cx, X, 1); cx.restore(); smoke(cx, X + 92, 468, t, .35 + .6 * (f > 0), True)
    brd = 1 - ap(t, ts - .15, .4)
    for i, x in enumerate((870, 960, 1050)):
        k = ap(t, w("министрите") + i * .2) * brd
        if k > 0:
            st = SUIT((.2, .15, .1), (.28, .28, .34)); 
            if i == 0: malinov(cx, x, 610, .82, k, flip=True, arms={"r": dict(hand=(66, -92))})
            else: art.person(cx, x, 610, .82, k, st, "smile", flip=True, arms={"r": dict(hand=(66, -92))}); facial(cx, x, 610, .82, k, st["hair"], i == 1, True)
            tophat(cx, x, 610, .82, k); faded(cx, k, lambda: lantern(cx, x - 56, 548, t))
    k = go(t, w("русе") - .2, 1.6); 
    if k > 0 and brd > 0: ferdinand(cx, lerp(330, 760, k), 604 - 26 * (1 - k) - 5 * abs(math.sin(k * 16)) * (k < 1), .84, brd * min(1, k * 8), look=(3, 0))
    cx.restore(); k = ap(t, w("столица") - .1); tag(cx, "Търново, старата столица", 420, 190, k, ACCENT, 34)

# ---------- 10. Търново ----------
def scene_church(cx, t, T):
    head(cx, "22 септември 1908 г."); w = lambda s: W_(T, "g1", s); vgrad(cx, 106, 720, (.42, .30, .24), (.66, .50, .36))
    for i, x in enumerate((-40, 215, 470, 725, 980, 1235)):
        cx.new_path(); cx.arc(x + 127, 330, 96, math.pi, TAU); cx.line_to(x + 223, 610); cx.line_to(x + 31, 610); cx.close_path(); fillp(cx, (.30, .22, .20), 1, (.24, .16, .12), 3)
        if i in (0, 1, 3, 4): # стенописи
            for dx in (-38, 38): circ(cx, x + 127 + dx, 398, 26, (.88, .68, .25)); circ(cx, x + 127 + dx, 400, 15, (.80, .62, .48)); cx.new_path(); cx.move_to(x + 97 + dx, 520); cx.curve_to(x + 99 + dx, 405, x + 155 + dx, 405, x + 157 + dx, 520); cx.close_path(); fillp(cx, ((.52, .22, .20), (.22, .32, .46), (.28, .40, .30))[(i + (dx > 0)) % 3], .85)
    for x in (215, 470, 725, 980): rect(cx, x - 18, 322, 36, 292, STONE, 1, INK, 3); rect(cx, x - 30, 302, 60, 24, mix(STONE, WHITE, .3), 1, INK, 3, 4); rect(cx, x - 28, 598, 56, 22, mix(STONE, WHITE, .3), 1, INK, 3, 4)
    rect(cx, 0, 614, W, 106, (.46, .34, .26)); rect(cx, 455, 596, 370, 34, (.62, .16, .16), 1, INK, 3, 4)
    glow(cx, 640, 440, 330, (1, .82, .45), .35)
    for i, x in enumerate((390, 430, 850, 890)): rect(cx, x - 4, 560 - (i % 2) * 18, 8, 62 + (i % 2) * 18, GOLD, 1, INK, 2); flame(cx, x, 560 - (i % 2) * 18, t + i, 1.15)
    kf = ap(t, w("фердинанд")); tc = W_(T, "g1", "князът") + .9; ck = go(t, tc, .5)
    ferdinand(cx, 640, 566, 1.32, kf, arms={"r": dict(hand=(36, -78)), "l": dict(hand=(-36, -78))}, expr="open" if w("прочита") < t < w("манифеста") + 2.0 else "neutral", look=(0, 3) if t < tc else (0, 0), crownk=.95 * (1 - .25 * math.sin(math.pi * ck)), royal=ck > .5)
    kp = ap(t, w("прочита") - .3); pop(cx, 640, 470, kp, paper, "МАНИФЕСТ", "", w=160, h=120, tsize=21, sc=1.02)
    for x, i in ((130, 0), (240, 1), (1040, 2), (1150, 3)): kk = ap(t, w("църквата") + .15 * i); art.person(cx, x, 640, .92, kk, SUIT(((.2, .15, .1), (.5, .5, .5), (.35, .22, .12), (.12, .1, .08))[i], ((.28, .28, .34), (.34, .30, .28), (.24, .30, .38), (.36, .28, .24))[i]), "smile", legs=False, look=(3 if x < 640 else -3, 0)); facial(cx, x, 640, .92, kk, ((.2, .15, .1), (.5, .5, .5), (.35, .22, .12), (.12, .1, .08))[i], i % 2 == 1)
    # веригата горе
    b = max(0, min(1, (t - w("манифеста") - .55) / 1.3)); fa = 1 - ap(t, w("манифеста") + 2.4, .5)
    chain(cx, (150, 168), (1130, 168), 1, b, 38, 17, fa); faded(cx, fa, lambda: (pv.icon(cx, "crescent", 112, 168, 1, 2.1), pop(cx, 1172, 172, 1, crown, sc=.8)))
    k1 = ap(t, w("княжеството")); k2 = ap(t, w("царство") - .15)
    if k1 > 0: tag(cx, "княжество", 430, 190, k1, MUTED, 38); cross(cx, 430, 178, 26, ap(t, w("царство") - .35), 9); arrow(cx, 575, 178, 690, 178, go(t, w("царство") - .4, .4), INK, 7)
    tag(cx, "ЦАРСТВО", 845, 190, k2, BAD, 44)
def scene_hill(cx, t, T):
    head(cx, "Царевец"); w = lambda s: W_(T, "g2", s); cx.save(); clip(cx); dayhill(cx)
    pop(cx, 640, 560, 1, tarnovo, False, 1.6, sc=1.75); rect(cx, 0, 540, W, 190, (.60, .74, .46)); rect(cx, 520, 520, 240, 50, STONE, 1, INK, 3, 5)
    malinov(cx, 640, 470, 1.05, 1, expr="open", arms={"r": dict(hand=(34, -80)), "l": dict(hand=(-34, -80))}); pop(cx, 640, 396, 1, paper, "МАНИФЕСТ", "", w=160, h=112, tsize=21, sc=.78)
    ch = ap(t, w("народа") + .5)
    for r, y in enumerate((640, 716)):
        for i in range(12): x = 40 + i * 112 + r * 52; k = ap(t, w("народа") - .5 + .04 * i); bustle(cx, x, y, .82, i + r, k, t if ch > 0 else 0)
    for x in (150, 1105): kk = ap(t, w("царевец")); pv.flagpole(cx, x, 300, 560, kk); pv.flag(cx, x + 3, 304, 104, 66, "bg", kk, t)
    cx.restore()

# ---------- 11. Сметката ----------
RUS = SUIT((.45, .30, .16), (.24, .40, .34))
def ledger(cx, sk, ck):
    rect(cx, -120, -92, 240, 184, (.99, .96, .87), 1, (.55, .42, .25), 3, 8); text(cx, "стар дълг", 0, -54, 28, INK, 1, "c"); rect(cx, -96, -40, 192, 3, INK); text(cx, "125 милиона", 0, 14, 31, INK, 1, "c")
    for i in range(3): rect(cx, -90, 40 + i * 15, 180 - 40 * (i == 2), 5, (.72, .62, .46))
    if sk > 0: line(cx, [(-108, 10), (-108 + 216 * sk, 10 - 14 * sk)], BAD, 1, 10)
def stamp(cx): 
    cx.rotate(-.14); cx.new_path(); rrect(cx, -235, -78, 470, 156, 20); cx.set_source_rgb(1, 1, 1); cx.fill_preserve(); cx.set_source_rgb(*OK); cx.set_line_width(9); cx.stroke(); text(cx, "ПРИЗНАТА", 0, 8, 66, OK, 1, "c"); text(cx, "април 1909", 0, 54, 34, OK, 1, "c")
def scene_bill(cx, t, T):
    YR["p"] = lerp(YR["p"], 3, go(t, W_(T, "h3", "април") - .3, .8))
    head(cx, "Сметката"); a = lambda s, n=1: W_(T, "h1", s, n); b = lambda s, n=1: W_(T, "h2", s, n)
    vgrad(cx, 106, 720, (.93, .90, .84), PAPER); rect(cx, 0, 640, W, 80, (.80, .74, .64)); line(cx, [(0, 640), (W, 640)], (.62, .55, .45), 1, 3)
    sultan(cx, 150, 622, 1.2, 1); tag(cx, "Османска империя", 172, 684, 1, INK, 24); malinov(cx, 1130, 622, 1.2, 1, legs=False, look=(-2, 0)); tag(cx, "България", 1130, 684, 1, INK, 24)
    kg = 1 - ap(t, a("с независимостта") - .2, .5); fl = [("Русия", 400, 250), ("Германия", 640, 205), ("Великобритания", 885, 250), ("Франция", 480, 340), ("Италия", 800, 340)]
    if kg > 0:
        for i, (nm, x, y) in enumerate(fl): faded(cx, kg, lambda: tag(cx, nm, x, y, ap(t, a("другите") + i * .18), BLUE, 28))
        faded(cx, kg, lambda: text(cx, "признаваме ли я?", 640, 480, 46, INK, ap(t, a("признаят") - .2), "c"))
    km = go(t, a("железницата") + .8, 1.1); kl = ap(t, a("железницата") - .1); pop(cx, lerp(150, 1130, km), 330 - 70 * math.sin(math.pi * km), kl, lambda c: (loco(c, km * 300),), sc=.72)
    if km >= 1: smoke(cx, 1196, 202, t, ap(t, a("железницата") + 2.0) * .9, sp=.45)
    ks = ap(t, a("данък") - .5); xs = ap(t, a("южна") + .5, .6); pop(cx, 330, 330, ks * (1 - .0 * xs), sack, "", sc=.95); text(cx, "годишен данък", 330, 236, 26, INK, ks, "c"); cross(cx, 330, 325, 44, xs, 12)
    tn, td = a("огромна"), a("сваля"); k = ap(t, tn - .1); dr = go(t, td + .3, 1.6); v = 650 if dr <= 0 else 5 * round(lerp(650, 125, dr) / 5); tw = b("тогава")
    if k > 0:
        cx.save(); cx.translate(420, 505); s = back(k); cx.scale(s, s); text(cx, str(v), 0, 0, lerp(132, 104, dr), BAD, 1, "c"); text(cx, "милиона иска", 0, 44, 30, INK, 1, "c"); cx.restore()
    k = ap(t, a("осемдесет") - .1); 
    if k > 0: cx.save(); cx.translate(860, 505); cx.scale(back(k), back(k)); text(cx, "82", 0, 0, 104, OK, 1, "c"); text(cx, "милиона дава", 0, 44, 30, INK, 1, "c"); cx.restore()
    text(cx, "≠", 640, 495, 84, MUTED, ap(t, a("осемдесет") + .7) * (1 - ap(t, b("дълг") + .5)), "c")
    k = ap(t, b("русия") - .2); art.person(cx, 600, 372, .98, k, RUS, "smile", legs=False); facial(cx, 600, 372, .98, k, RUS["hair"], True); tag(cx, "Русия", 600, 392, k, INK, 26)
    pop(cx, 800, 235, ap(t, b("зачерква") - .3), ledger, go(t, b("сто") - .1, .8), 0, sc=.95); tick(cx, 262, 470, 24, ap(t, b("дълг") + .5))
    kp = b("изплаща")
    if t > kp - .2:
        for i in range(9):
            f = ((t - kp) * .5 - i * .11); 
            if f > 0: f = f % 1.15; 
            if 0 < f < 1: coin(cx, lerp(1060, 660, f), lerp(470, 330, f) - 90 * math.sin(math.pi * f), 1, 17)
    tag(cx, "82 милиона · 75 години", 860, 604, ap(t, b("осемдесет") - .2), OK, 27)
    k = go(t, W_(T, "h3", "призната") - .15, .3)
    if k > 0: cx.save(); cx.translate(640, 440); s = lerp(2.0, 1.12, k); cx.scale(s, s); faded(cx, min(1, 2 * k), lambda: stamp(cx)); cx.restore()

# ---------- 12. Спри и реши ----------
def c_man(cx): pop(cx, 0, 0, 1, paper, "МАНИФЕСТ", "", w=170, h=130)
def c_rev(cx): cx.save(); cx.scale(.92, .92); cx.new_path(); cx.rectangle(-140, -86, 280, 160); cx.clip(); pv.flag(cx, -96, -76, 190, 118, "ot", 1, 0); fez_head(cx, -52, 108, .74, 1, SUIT((.15, .1, .08), (.36, .38, .30)), "open", arms={"l": dict(hand=(-46, -205))}); fez_head(cx, 54, 108, .74, 1, SUIT((.3, .2, .12), (.30, .34, .40)), "open", arms={"r": dict(hand=(46, -205))}); cx.restore()
def c_ber(cx): pop(cx, 0, 0, 1, paper, "БЕРЛИНСКИ|ДОГОВОР", "", w=180, h=146, seal=BLUE, tsize=22)
def c_ok(cx): cx.save(); cx.scale(.50, .50); cx.rotate(-.05); cx.new_path(); rrect(cx, -235, -78, 470, 156, 20); cx.set_source_rgb(1, 1, 1); cx.fill_preserve(); cx.set_source_rgb(*OK); cx.set_line_width(12); cx.stroke(); text(cx, "ПРИЗНАТА", 0, 24, 74, OK, 1, "c"); cx.restore()
CARDS = [(c_man, "манифестът в Търново", "манифестът", 2, "22 септември 1908"), (c_rev, "Младотурска революция", "младотурската", 1, "юли 1908"), (c_ber, "Берлински договор", "берлинският", 0, "1878"), (c_ok, "признаване", "признаването", 3, "април 1909")]
def scene_you(cx, t, T):
    head(cx, "Спри и реши"); c0, c1 = T["s1"][1], T["s2"][0]; X = lambda i: 172 + i * 312
    for i in range(4):
        k = ap(t, W_(T, "s1", "подреди") + .1 * i); cx.set_source_rgba(*MUTED, .7 * k); cx.set_line_width(3); cx.set_dash([12, 8]); cx.new_path(); rrect(cx, X(i) - 142, 432, 284, 200, 18); cx.stroke(); cx.set_dash([]); text(cx, str(i + 1), X(i), 562, 80, (.80, .78, .74), k, "c")
    for i, (fn, s, wd, slot, dt) in enumerate(CARDS):
        k = ap(t, W_(T, "s1", wd)); m = go(t, W_(T, "s2", wd) - .1, .8); x, y = lerp(X(i), X(slot), m), lerp(236, 532, m)
        if k <= 0: continue
        cx.save(); cx.translate(x, y); cx.scale(back(k), back(k)); rect(cx, -142, -100, 284, 200, WHITE, 1, OK if m >= 1 else INK, 5 if m >= 1 else 3, 18); cx.save(); cx.translate(0, -20); fn(cx); cx.restore(); rect(cx, -139, 60, 278, 37, WHITE, .94, r=15); text(cx, s, 0, 86, 21 if len(s) < 21 else 20, INK, 1, "c"); cx.restore()
        text(cx, dt, X(slot), 676, 28, OK, ap(t, W_(T, "s2", wd) + .7), "c")
    kc = ap(t, W_(T, "s1", "спри")) * (1 - ap(t, c1 - .2, .4)); countdown(cx, t, c0, c1, kc, 640, 384, 34)

# ---------- 13. Край ----------
def mini_table(cx, t):
    cx.new_path(); rrect(cx, -300, -170, 600, 340, 24); cx.save(); cx.clip(); rect(cx, -300, -170, 600, 340, (.30, .20, .30)); cx.translate(-318, -262); cx.scale(.62, .62); dinner(cx, t, 1, [1, 1, 1], 1); cx.restore(); cx.new_path(); rrect(cx, -300, -170, 600, 340, 24); cx.set_source_rgb(*INK); cx.set_line_width(5); cx.stroke()
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); M1.base(cx, C1); boat(cx, 1010 + 3.2 * t, 330, t, 1.0); kb = max(0, min(1, (t - w("независима") + .1) / 1.3)); M1.reg(cx, "BG", (.30, .70, .42), go(t, w("независима") + .5, .8), WHITE, 3)
    icons3(cx, [ap(t, w("управлява")), ap(t, w("управлява") + .3), ap(t, w("управлява") + .6)])
    ix, iy = M1.P(*IST); k = ap(t, w("васална") - .3); sultan(cx, ix + 70, iy + 85, .78, k); p1 = M1.P(25.1, 42.38); chain(cx, (ix + 25, iy + 20), p1, go(t, w("васална") - .1, .9), kb, 34, 15); q = ap(t, w("васална") + .7); 
    if q > 0 and kb < 1: pop(cx, p1[0], p1[1] + 130 * kb * kb, q * (1 - ap(t, w("независима") + .7, .4)), padlock, max(0, min(1, kb * 3)), sc=1.25)
    tag(cx, "1908", 160, 230, ap(t, w("осма") - .2), ACCENT, 52); tag(cx, "независима", 160, 306, ap(t, w("независима")), OK, 32)
    tag(cx, "1909", 160, 430, ap(t, w("девета") - .2), ACCENT, 52); tag(cx, "призната", 160, 506, ap(t, w("признава") - .1), OK, 32); k = ap(t, w("признава")); 
    if k > 0: x, y = M1.P(23.35, 42.72); pv.flagpole(cx, x, y - 120 * k, y, k); pv.flag(cx, x + 3, y - 116 * k, 96, 60, "bg", k, t)
    k = ap(t, T["x2"][0] - .35, .5)
    if k > 0:
        rect(cx, 0, 106, W, 614, PAPER, k); text(cx, "Твой ред!", 640, 196, 70, VIOLET, ap(t, T["x2"][0]), "c"); pop(cx, 640, 418, ap(t, W_(T, "x2", "реши") - .1), mini_table, t); tag(cx, "раздел „Оживи урока“", 640, 662, ap(t, W_(T, "x2", "поканиш")), INK, 32)

SCENES = [(["a0", "a1"], scene_open), (["m1"], scene_myth), (["b1"], yr(scene_vassal, 0, 0, True)), (["c1"], yr(scene_office, 0, 1)), (["c2"], yr(scene_theatre, 1, 1)), (["d1", "d2"], yr(scene_moment, 1, 2)),
          (["e1"], yr(scene_dinner, 2, 2.1)), (["e2"], yr(scene_rail, 2.1, 2.2)), (["f1"], yr(scene_night, 2.2, 2.3)), (["g1"], yr(scene_church, 2.3, 2.4)), (["g2"], yr(scene_hill, 2.4, 2.4)), (["h1", "h2", "h3"], yr(scene_bill, 2.4, 2.7)),
          (["s1", "s2"], scene_you), (["m2q", "m2"], scene_fact), (["x1", "x2"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, AUD, gap=0); total += 1.0; print("дължина", round(total, 1), "s"); wav = os.path.join(AUD, "_all.wav")
    if len(sys.argv) > 1 and sys.argv[1] == "tl": [print(i, "%d:%04.1f" % (a // 60, a % 60)) for i, a, _ in tl]
    elif len(sys.argv) > 1: os.makedirs("/tmp/frames", exist_ok=True); render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else: render(SCENES, tl, total, wav, os.path.join(HERE, "film.mp4")); print("готово")
