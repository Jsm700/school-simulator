# Рисунки за „Глаголни времена“: кухня, торта (на парчета), телефон, ябълка, лентата на времето, въстанието, класната стая
import math, os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_D, "..", "7-bel-uslovno"))
from engine import *
from film_common import *
import art
TAU = 2 * math.pi; W, H = 1280, 720
CREAM = (1, .97, .90); PINK = (.95, .55, .62); CHOC = (.45, .27, .17); WALL = (.99, .93, .80); WOOD = (.72, .52, .32)
KID = dict(art.BOY, hair=(.80, .52, .20), shirt=(.93, .55, .20), pants=(.25, .42, .62))
MOM = dict(art.LADY, hair=(.35, .20, .12), shirt=(.26, .52, .60), pants=(.26, .52, .60))
SIS = dict(art.LADY, hair=(.60, .30, .12), shirt=(.86, .36, .52), pants=(.86, .36, .52))

def P(cx, pts, col, k=1, out=INK, lw=3, close=True):
    cx.new_path(); cx.move_to(*pts[0]); [cx.line_to(*p) for p in pts[1:]]
    if close: cx.close_path()
    if col: cx.set_source_rgba(*col, k); cx.fill_preserve()
    if out: cx.set_source_rgba(*out, k); cx.set_line_width(lw); cx.set_line_join(1); cx.set_line_cap(1); cx.stroke()
    cx.new_path()
def C(cx, x, y, r, col, k=1, out=INK, lw=3, sy=1):
    cx.new_path(); cx.save(); cx.translate(x, y); cx.scale(1, sy); cx.arc(0, 0, r, 0, TAU); cx.restore()
    if col: cx.set_source_rgba(*col, k); cx.fill_preserve()
    if out: cx.set_source_rgba(*out, k); cx.set_line_width(lw); cx.stroke()
    cx.new_path()
def R(cx, x, y, w, h, col, k=1, out=INK, lw=3, r=0):
    cx.new_path(); rrect(cx, x, y, w, h, r) if r else cx.rectangle(x, y, w, h)
    if col: cx.set_source_rgba(*col, k); cx.fill_preserve()
    if out: cx.set_source_rgba(*out, k); cx.set_line_width(lw); cx.stroke()
    cx.new_path()
def pop(t, t0, d=.45): return ap(t, t0, d)
def back(k): return k * (1 + .18 * math.sin(math.pi * k))
def pill(cx, s, x, y, col, k, size=28, fill=True):
    if k <= 0: return 0
    w = text_w(cx, s, size) + size * 1.1; h = size * 1.55
    cx.save(); cx.translate(x, y); z = .8 + .2 * back(k); cx.scale(z, z)
    R(cx, -w / 2, -h / 2, w, h, col if fill else WHITE, k, col, 3, h / 2); text(cx, s, 0, size * .35, size, WHITE if fill else col, k, "c"); cx.restore(); return w
def scaled(cx, x, y, s, fn): cx.save(); cx.translate(x, y); cx.scale(s, s); fn(); cx.restore()
def group(cx, k, fn):
    if k <= 0: return
    if k >= 1: fn(); return
    cx.push_group(); fn(); cx.pop_group_to_source(); cx.paint_with_alpha(k)

# ---------- торта ----------
def plate(cx, x, y, w, k=1, crumbs=False):
    C(cx, x, y, w / 2, WHITE, k, INK, 3, .20); C(cx, x, y - 2, w * .36, (.93, .95, .98), k, (.75, .79, .85), 2, .17)
    if crumbs:
        for dx, dy in ((-.18, -.01), (-.06, .02), (.08, -.015), (.17, .012), (.01, -.03)): C(cx, x + dx * w, y + dy * w, w * .014 + 1.5, CHOC, k, None)
def cake(cx, x, y, w, k=1, left=1.0, candles=True, t=0):
    """торта върху чиния; left = останалата част (от ляво); (x, y) = средата на чинията"""
    plate(cx, x, y, w * 1.35, k, left < .98)
    if left <= .02: return
    h = w * .46; x0, x1 = x - w / 2, x - w / 2 + w * left; b = y - 3
    cx.save(); cx.new_path(); cx.rectangle(x0 - 6, b - h * 2.4, x1 - x0 + 6 + (8 if left > .98 else 0), h * 2.9); cx.clip()
    C(cx, x, b, w / 2, CHOC, k, INK, 3, .17); R(cx, x0, b - h, w, h, (.98, .86, .62), k, None); R(cx, x0, b - h * .62, w, h * .16, PINK, k, None); R(cx, x0, b - h * .28, w, h * .12, CHOC, k, None)
    for s in (x0, x0 + w): P(cx, [(s, b), (s, b - h)], None, k, INK, 3, False)
    C(cx, x, b - h, w / 2, CREAM, k, INK, 3, .17)
    for i in range(7): C(cx, x0 + w * (i + .5) / 7, b - h + w * .085 * math.sin(math.pi * (i + .5) / 7) + 5, w * .062, PINK, k, None)
    if candles:
        for i, dx in enumerate((-.26, -.09, .09, .26)):
            cxx = x + dx * w; R(cx, cxx - 3, b - h - w * .22, 6, w * .2, (BLUE, OK, VIOLET, ACCENT)[i], k, None); C(cx, cxx, b - h - w * .26, w * .028, (1, .76, .2), k, None, 0, 1.6)
    cx.restore()
    if left < .98: P(cx, [(x1, b + 3), (x1, b - h)], None, k, INK, 3, False)
def ghost(cx, x, y, w, k, col=VIOLET):
    if k <= 0: return
    h = w * .46; cx.set_dash([11, 9]); R(cx, x - w / 2, y - h, w, h, None, k, col, 4, 10); cx.set_dash([]); text(cx, "?", x, y - h * .18, w * .38, col, k, "c")
def slice_(cx, x, y, s, k, dashed=False):
    f = lambda a: tuple((x + p * s, y + q * s) for p, q in a)
    if dashed: cx.set_dash([10, 8])
    P(cx, f([(-50, 0), (50, 0), (50, -48), (-50, -48)]), (.98, .86, .62), k * (.55 if dashed else 1)); cx.set_dash([])
    R(cx, x - 48 * s, y - 30 * s, 96 * s, 8 * s, PINK, k, None); P(cx, f([(-50, -48), (50, -48), (34, -66), (-20, -66)]), CREAM, k); C(cx, x + 8 * s, y - 72 * s, 9 * s, (.86, .16, .22), k, INK, 2)
def apple(cx, x, y, r, k):
    C(cx, x - r * .32, y, r * .74, (.86, .20, .20), k); C(cx, x + r * .32, y, r * .74, (.86, .20, .20), k); R(cx, x - r * .4, y - r * .5, r * .8, r * 1.0, (.86, .20, .20), k, None)
    P(cx, [(x, y - r * .6), (x + r * .12, y - r * 1.15)], None, k, CHOC, 5, False); C(cx, x + r * .42, y - r * 1.0, r * .26, OK, k, INK, 2, .55)
def phone(cx, x, y, s, k, ring=0, t=0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.rotate(.10 * math.sin(t * 38) * ring)
    R(cx, -46, -20, 92, 58, BAD, k, INK, 3, 12); C(cx, 0, 10, 18, WHITE, k); [C(cx, 11 * math.cos(i * TAU / 6), 10 + 11 * math.sin(i * TAU / 6), 2.4, INK, k, None) for i in range(6)]
    R(cx, -58, -44, 116, 20, BAD, k, INK, 3, 10); R(cx, -60, -42, 26, 28, BAD, k, INK, 3, 8); R(cx, 34, -42, 26, 28, BAD, k, INK, 3, 8); cx.restore()
    if ring > 0:
        for sx in (-1, 1):
            for j in (0, 1):
                cx.new_path(); a0 = 0 if sx > 0 else math.pi; cx.arc(x, y - 8 * s, (76 + 18 * j) * s, a0 - .45, a0 + .45); cx.set_source_rgba(*BAD, ring * k * (.9 - .35 * j)); cx.set_line_width(5); cx.stroke()

# ---------- хора ----------
def kid(cx, x, y, s, k=1, expr="smile", cream=True, **kw):
    art.person(cx, x, y, s, k, KID, expr, **kw)
    if cream: C(cx, x + 1 * s, y - 160 * s, 6.5 * s, CREAM, k, INK, 2)
def kitchen(cx, door=0.0):
    R(cx, 0, 106, W, 470, WALL, 1, None)
    for i in range(0, W, 64): R(cx, i, 106, 3, 470, (.96, .88, .72), 1, None)
    R(cx, 0, 576, W, 144, (.80, .64, .46), 1, None); R(cx, 0, 572, W, 8, (.62, .45, .30), 1, None)
    for i in range(0, W, 160): P(cx, [(i, 580), (i - 60, 720)], None, 1, (.70, .54, .37), 3, False)
    art.window(cx, 520, 160, 190, 150, 1)
    for sx in (-1, 1): P(cx, [(615 + sx * 104, 150), (615 + sx * 40, 150), (615 + sx * 78, 320), (615 + sx * 104, 320)], (.86, .36, .34), .9)
    # врата
    R(cx, 60, 190, 170, 386, (.30, .24, .22), 1, INK, 4); w = lerp(170, 46, door); R(cx, 60, 190, w, 386, (.62, .42, .27), 1, INK, 4)
    if w > 80: C(cx, 60 + w - 20, 390, 7, ENERGY)
def table(cx, x0=440, x1=860, y=486):
    for x in (x0 + 26, x1 - 44): R(cx, x, y + 20, 18, 170, (.56, .38, .24))
    R(cx, x0, y, x1 - x0, 24, WOOD, 1, INK, 3, 8); P(cx, [(x0 + 30, y + 2), (x1 - 30, y + 2), (x1 - 50, y + 44), (x0 + 50, y + 44)], (.92, .95, 1), 1, INK, 2)

# ---------- лентата на времето ----------
NOW = 905; LY = 640
TENSE = {  # ключ: (форма, x, цвят, име)
 "pred": ("бях изял", 108, (.36, .30, .62), "минало предварително"), "nesv": ("ядях", 262, (.16, .50, .72), "минало несвършено"),
 "sv": ("изядох", 412, (.78, .22, .20), "минало свършено"), "bmin": ("щях да оставя", 598, (.70, .42, .08), "бъдеще в миналото"),
 "neop": ("изял съм", 794, (.45, .22, .62), "минало неопределено"), "seg": ("ям", NOW, (.10, .52, .34), "сегашно"), "bad": ("ще ям", 1110, (.10, .40, .80), "бъдеще")}
def strip(cx, ks, y=LY, k=1, hot=None, size=24, names=1):
    """натрупващата се лента: ks = {ключ: 0..1}"""
    R(cx, 0, y - 66, W, 146, (.98, .97, .94), .96 * k, None); R(cx, 0, y - 66, W, 3, LINE, k, None)
    P(cx, [(40, y), (1226, y)], None, k, INK, 6, False); P(cx, [(1244, y), (1220, y - 12), (1220, y + 12)], INK, k)
    text(cx, "минало", 40, y + 60, 20, MUTED, k * names); text(cx, "бъдеще", 1240, y + 60, 20, MUTED, k * names, "r")
    C(cx, NOW, y, 13, WHITE, k, INK, 5); text(cx, "сега", NOW, y + 60, 24, INK, k * names, "c")
    for key, (s, x, col, nm) in TENSE.items():
        q = ks.get(key, 0) * k
        if q <= 0: continue
        z = 1.0 + (.16 if hot == key else 0)
        if key == "nesv":
            cx.set_line_cap(1); P(cx, [(x - 58, y), (x + 58 * 1, y)], None, q, col, 15, False)
        elif key == "bmin": cx.set_dash([4, 14]); P(cx, [(x - 40, y - 1), (x + 48, y - 1)], None, q, col, 12, False); cx.set_dash([])
        else: C(cx, x, y, 11, col, q, INK, 3)
        pill(cx, s, x, y - 36, col, q, size * z)

# ---------- Априлското въстание ----------
def uprising(cx, x, y, w, h, t, col, fire=-1):
    """col 0 = стара снимка (неподвижна), 1 = оживяла; fire = секунди след изстрела"""
    cx.save(); cx.new_path(); cx.rectangle(x, y, w, h); cx.clip(); cx.translate(x, y); cx.scale(w / 900, h / 480)
    g = lambda c: mix((lambda v: (min(1, v * 1.02 + .07), v * .90 + .05, v * .70 + .03))(.3 * c[0] + .59 * c[1] + .11 * c[2]), c, col); mv = t * col
    R(cx, 0, 0, 900, 480, g((.62, .82, .95)), 1, None)
    for i, (a, b, r) in enumerate(((120, 80, 26), (520, 60, 30), (800, 110, 22))):
        for d in (-1, 0, 1): C(cx, a + d * r + 10 * mv, b, r * (1.15 if d == 0 else .85), g((.97, .98, 1)), 1, None)
    P(cx, [(0, 300), (130, 170), (260, 260), (430, 120), (610, 270), (760, 160), (900, 260), (900, 480), (0, 480)], g((.38, .56, .52)), 1, None)
    P(cx, [(0, 330), (200, 280), (460, 330), (700, 285), (900, 330), (900, 480), (0, 480)], g((.46, .66, .34)), 1, g((.26, .42, .20)))
    for hx, hy in ((560, 262), (650, 250), (742, 268)):      # къщи
        R(cx, hx, hy, 66, 52, g((.96, .93, .86)), 1, g(INK), 3); R(cx, hx + 24, hy + 22, 18, 30, g((.45, .28, .17)), 1, g(INK), 2); P(cx, [(hx - 10, hy), (hx + 33, hy - 32), (hx + 76, hy)], g((.74, .30, .22)), 1, g(INK))
    R(cx, 480, 170, 46, 150, g((.94, .90, .82)), 1, g(INK), 3); P(cx, [(470, 170), (503, 120), (536, 170)], g((.74, .30, .22)), 1, g(INK)); cx.save(); cx.translate(503, 186); cx.rotate(.35 * math.sin(mv * 7)); P(cx, [(-10, 26), (-7, 4), (7, 4), (10, 26)], g((.86, .66, .20)), 1, g(INK)); cx.restore()
    # черешово топче
    kick = 14 * math.exp(-fire * 5) if fire >= 0 else 0
    cx.save(); cx.translate(585 - kick, 392); cx.rotate(-.16); R(cx, -20, -22, 176, 42, g((.55, .30, .16)), 1, g(INK), 4, 12); [R(cx, -6 + i * 38, -24, 11, 46, g((.42, .43, .48)), 1, g(INK), 2, 3) for i in range(5)]; cx.restore()
    for wx in (600, 690): C(cx, wx - kick, 424, 34, g((.62, .43, .26)), 1, g(INK), 5); C(cx, wx - kick, 424, 9, g((.42, .43, .48)), 1, g(INK)); [P(cx, [(wx - kick, 424), (wx - kick + 30 * math.cos(i * TAU / 6 - kick * .05), 424 + 30 * math.sin(i * TAU / 6 - kick * .05))], None, 1, g(INK), 3, False) for i in range(6)]
    if fire >= 0:
        for i in range(7): a = fire * 60 + 10; q = max(0, 1 - fire / 3.2); C(cx, 765 + a * (.5 + .16 * i), 352 - a * .10 * (i - 2), 16 + a * .22 + 3 * i, g((.93, .93, .95)), .85 * q, None)
        if fire < .22: P(cx, [(745, 362), (800, 330), (790, 352), (840, 356), (792, 366), (806, 390)], (1, .72, .2), 1, None)
    # четници
    sway = 4 * math.sin(mv * 3)
    for i, (px, st) in enumerate(((170, (.40, .28, .20)), (345, (.28, .34, .46)))):
        q = dict(hair=g((.16, .10, .07)), shirt=g(st), pants=g((.30, .24, .20)), kind="dad"); sk = art.SKIN; art.SKIN = g(sk)
        arm = {"r": dict(hand=(64, -66))} if i == 0 else {"r": dict(hand=(44, -30))}
        art.person(cx, px, 330, .98, 1, q, "open" if i == 0 else "neutral", arms=arm); art.SKIN = sk
        C(cx, px, 330 - 204, 34, g((.20, .14, .10)), 1, g(INK), 3, .55); R(cx, px - 31, 330 - 206, 62, 15, g((.20, .14, .10)), 1, g(INK), 2, 5); C(cx, px, 330 - 200, 5, g((.90, .72, .22)), 1, None)
        R(cx, px - 36, 330 - 40, 72, 15, g((.72, .20, .18)), 1, g(INK), 2)
    fx = 170 + 66; P(cx, [(fx, 420), (fx, 8)], None, 1, g(INK), 9, False); P(cx, [(fx, 420), (fx, 8)], None, 1, g((.62, .43, .26)), 5, False)
    cx.new_path(); cx.move_to(fx, 12)
    for i in range(1, 9): cx.line_to(fx + 17 * i, 12 + 7 * math.sin(i * .9 - mv * 5) * i / 8)
    for i in range(8, -1, -1): cx.line_to(fx + 17 * i, 98 + 7 * math.sin(i * .9 - mv * 5) * i / 8)
    cx.close_path(); cx.set_source_rgba(*g((.13, .50, .27)), 1); cx.fill_preserve(); cx.set_source_rgba(*g(INK), 1); cx.set_line_width(3); cx.stroke()
    cx.restore(); R(cx, x, y, w, h, None, 1, INK, 4)
def frame_photo(cx, x, y, w, h): R(cx, x - 16, y - 16, w + 32, h + 32, WHITE, 1, INK, 3, 6)

def classroom(cx, x, y, w, h, t, walk):
    """вицът: Иванчо влиза в клас; walk 0..1"""
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 18); cx.clip(); cx.translate(x, y); cx.scale(w / 520, h / 420)
    R(cx, 0, 0, 520, 420, (.86, .93, .96), 1, None); R(cx, 0, 330, 520, 90, (.78, .62, .44), 1, None); R(cx, 210, 50, 250, 130, (.16, .36, .28), 1, WOOD, 9); text(cx, "7. клас", 290, 128, 36, WHITE, .9, "c")
    R(cx, 24, 90, 116, 240, (.32, .26, .24), 1, INK, 4)
    art.person(cx, 400, 300, .80, 1, art.LADY, "neutral" if walk < .9 else "open", flip=True, arms={"r": dict(hand=(48, -96))})
    kx = lerp(74, 220, walk); st = 6 * abs(math.sin(walk * 14)) if walk < 1 else 0; art.person(cx, kx, 318 - st, .66, 1, art.FRIEND, "happy", arms={"r": dict(hand=(72, -192))}); R(cx, 24, 90, 26, 240, (.62, .42, .27), 1, INK, 4); cx.restore(); R(cx, x, y, w, h, None, 1, INK, 4, 18)
def lens(cx, x, y, r, k, fill=(.80, .90, 1)):
    if k <= 0: return
    a = .8; P(cx, [(x + r * math.cos(a), y + r * math.sin(a)), (x + r * 2.0 * math.cos(a), y + r * 2.0 * math.sin(a))], None, k, INK, r * .34, False); P(cx, [(x + r * 1.15 * math.cos(a), y + r * 1.15 * math.sin(a)), (x + r * 1.97 * math.cos(a), y + r * 1.97 * math.sin(a))], None, k, WOOD, r * .22, False)
    C(cx, x, y, r, fill, .25 * k, None); C(cx, x, y, r, None, k, INK, r * .16); C(cx, x, y, r, None, k, (.86, .88, .92), r * .07)
