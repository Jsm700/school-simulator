# Рисунки за „Многообразие на гъбите“: филията с трите места, трите мицела под микроскоп, спорангии, мая, ръж с мораво рогче, печурка и бяла мухоморка, пъпеш, глобус
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__))
for p in ("7-istoria-nezavisimost", "7-geografia-politicheska-karta", "7-biologia-gabi", "7-fizika-tok", "7-fizika-svetlina"): sys.path.append(os.path.join(_D, "..", p))
from tarnovo import *
from film_common import countdown
import forest as F
import geo, art
from tok import sign
from light import tick
WALL = (.80, .68, .46); CYTO = F.CYTO; NUC = F.NUC; HORN = (.27, .13, .32); PURPLE = (.42, .22, .50); RYE = (.90, .74, .38); RYE_D = (.72, .54, .22)
PINK = (.94, .62, .66); BROWN = (.42, .25, .17); SKYT, SKYB = (.62, .82, .95), (.94, .97, .94)

def ell(cx, x, y, a, b, col, k=1, out=None, lw=2.5, rot=0):
    if k <= 0 or a <= .05 or b <= .05: return
    cx.new_path(); cx.save(); cx.translate(x, y); cx.rotate(rot); cx.scale(a, b); cx.arc(0, 0, 1, 0, TAU); cx.restore(); fillp(cx, col, k, out, lw)
def lab(cx, s, x, y, k, tx=None, ty=None, col=INK, size=26):
    """надпис с тънка черта до мястото"""
    if k <= 0: return
    if tx is not None: line(cx, [(x, y - size * .34), (lerp(x, tx, k), lerp(y - size * .34, ty, k))], col, 1, 3); circ(cx, tx, ty, 5, col, k)
    tag(cx, s, x, y, k, col, size)

# ---------- филията ----------
SPOT = [(-25, -34), (20, -14), (-8, 20)]
def fuzz(cx, x, y, R, k, seed=1):
    """бял пух"""
    if k <= 0: return
    r = random.Random(seed); ell(cx, x, y, R * k, R * .85 * k, (.90, .92, .93), .9)
    for i in range(int(46)):
        a = r.uniform(0, TAU); q = R * k * math.sqrt(r.random()); L = R * .38 * k * r.uniform(.6, 1.1); px, py = x + q * math.cos(a), y + .85 * q * math.sin(a); b = a + r.uniform(-.8, .8)
        line(cx, [(px, py), (px + L * math.cos(b), py + L * .85 * math.sin(b))], (.60, .66, .70) if i % 3 == 0 else WHITE, 1, max(.6, R * .055))
def slice_(cx, x, y, s, k=1, lit=(0, 0, 0), mold=0.0, puls=0.0):
    """филия; lit = колко свети всяко от трите места"""
    if k <= 0: return
    q = max(.02, back(k)); F.bread(cx, x, y, s * q, 1); u = s * q / 100
    if mold > 0:
        for i, (px, py, R) in enumerate(((20, -14, 17), (-24, 10, 13), (-18, -36, 12), (22, 18, 10))): fuzz(cx, x + px * u, y + py * u, R * u, max(0, min(1, mold * 1.7 - i * .23)), i + 3)
    for (px, py), l, c in zip(SPOT, lit, ((1, .72, .20), (.45, .72, .95), (.62, .36, .74))):
        if l > 0: X, Y = x + px * u, y + py * u; glow(cx, X, Y, 26 * u, c, .85 * l); cx.new_path(); cx.arc(X, Y, (13 + 1.2 * puls) * u, 0, TAU); cx.set_source_rgba(*c, l); cx.set_line_width(max(3, 2 * u)); cx.stroke()
def spot(x, y, s, i): return x + SPOT[i][0] * s / 100, y + SPOT[i][1] * s / 100
def disc(cx, x, y, r, k, fn, bg=(.99, .98, .94), rim=INK):
    """кръгла картинка; fn рисува около (0,0), мащаб 1 при r=110"""
    if k <= 0: return
    q = max(.02, back(k)); cx.save(); cx.translate(x, y); cx.scale(q, q); cx.save(); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.clip(); cx.set_source_rgb(*bg); cx.paint(); cx.scale(r / 110, r / 110); fn(cx); cx.restore()
    cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.set_source_rgb(*rim); cx.set_line_width(6); cx.stroke(); cx.restore()
def crumb(cx, t):
    """пухкава среда: шупли и мехурчета"""
    r = random.Random(4); cx.set_source_rgb(.98, .90, .72); cx.paint()
    for i in range(34): ell(cx, r.uniform(-110, 110), r.uniform(-110, 110), r.uniform(6, 19), r.uniform(5, 14), (.90, .77, .54), 1, None, 0, r.uniform(0, 3))
    for i, (x, y, q) in enumerate(((-50, 40, 17), (20, -30, 22), (54, 46, 14), (-36, -52, 13))): circ(cx, x, y, q, (1, 1, 1), .75, (.70, .52, .26), 2.5)
def fuzzview(cx, t):
    cx.set_source_rgb(.84, .90, .95); cx.paint(); rect(cx, -120, 46, 240, 80, (.93, .82, .60))
    r = random.Random(2)
    for i in range(15):
        x = -98 + i * 14; h = r.uniform(60, 120); d = r.uniform(-22, 22); cx.new_path(); cx.move_to(x, 52); cx.curve_to(x, 52 - h * .4, x + d, 52 - h * .6, x + d, 52 - h); cx.set_source_rgb(.62, .68, .72); cx.set_line_width(6); cx.stroke_preserve(); cx.set_source_rgb(1, 1, 1); cx.set_line_width(3.5); cx.stroke()

# ---------- мицелите под микроскоп (навсякъде едни и същи) ----------
def tube(cx, kind, L, h, t=0.0, mark=0.0):
    """kind: mucor = без стени, много ядра; asco = стени, по едно ядро; bas = стени, по ДВЕ ядра"""
    rect(cx, -L / 2, -h / 2 - 9, L, h + 18, WALL, 1, INK, 2.5, h / 2 + 8); rect(cx, -L / 2 + 9, -h / 2, L - 18, h, CYTO, 1, None, 0, h / 2)
    r = random.Random(7)
    for i in range(int(L / 9)): circ(cx, r.uniform(-L / 2 + 20, L / 2 - 20), r.uniform(-.38, .38) * h, r.uniform(1.4, 2.8), (.86, .77, .52))
    if kind == "mucor":
        n = int(L / (h * .52)); [circ(cx, -L / 2 + (i + .5) * L / n + 5 * math.sin(t * .7 + i), h * .24 * math.sin(i * 2.4), h * .125, NUC, 1, INK, 1.8) for i in range(n)]; return
    st = h * 1.75; m = int(L / st / 2) + 1
    for i in range(-m, m + 1):
        a = i * st
        if abs(a) > L / 2: continue
        for d in ((0,) if kind == "asco" else (-.21 * h, .21 * h)): circ(cx, a + d, 0, h * .155, NUC, 1, INK, 2)
        if mark > 0 and kind == "bas": ell(cx, a, 0, .5 * h, .32 * h, ENERGY, .0); cx.new_path(); cx.save(); cx.translate(a, 0); cx.scale(.52 * h, .33 * h); cx.arc(0, 0, 1, 0, TAU); cx.restore(); cx.set_source_rgba(*ACCENT, mark); cx.set_line_width(4); cx.stroke()
        if a + st / 2 < L / 2: rect(cx, a + st / 2 - 5, -h / 2 - 1, 10, h + 2, WALL, 1, INK, 2)
def yeasts(cx, t=0.0, bud=1.0):
    for i, (x, y, q) in enumerate(((-48, -34, 27), (30, -52, 23), (-14, 28, 29), (58, 24, 25), (-66, 52, 20))):
        b = bud * (.95 if i in (0, 2, 3) else 0)
        if b > 0: ell(cx, x + q * 1.12, y - q * .5, q * .52 * b, q * .5 * b, (.97, .90, .66), 1, INK, 2.2)
        ell(cx, x, y, q, q * .92, (.97, .90, .66), 1, INK, 2.5); circ(cx, x - q * .2, y, q * .27, NUC, 1, INK, 1.5); circ(cx, x + q * .34, y + q * .3, q * .16, (.72, .86, .96))
def scope(cx, x, y, r, k, kind, t=0.0, mark=0.0, bud=1.0):
    """окуляр с един от мицелите"""
    def fn(c):
        glow(c, 0, 0, 150, (1, 1, 1), .8)
        if kind == "yeast": yeasts(c, t, bud)
        else: c.rotate(-.16); tube(c, kind, 330, 62, t, mark)
    disc(cx, x, y, r, k, fn, (.90, .95, .98))
    if k > 0: q = max(.02, back(k)); cx.new_path(); cx.arc(x, y, (r + 9) * q, 0, TAU); cx.set_source_rgb(.30, .34, .42); cx.set_line_width(12 * q); cx.stroke()
def corridor(cx, w, h, rooms, t=0.0, walk=None):
    """разрез: дълъг тунел без врати / коридор със стаи"""
    rect(cx, -w / 2, -h / 2, w, h, (.98, .93, .82), 1, INK, 3, 8); rect(cx, -w / 2 + 2, h / 2 - 16, w - 4, 14, (.72, .52, .34)); rect(cx, -w / 2 + 2, -h / 2 + 2, w - 4, 10, (.70, .74, .80))
    if rooms:
        n = 4
        for i in range(n): X = -w / 2 + (i + .5) * w / n; circ(cx, X, -h / 2 + 26, 7, ENERGY, 1, INK, 1.5); rect(cx, X - 20, h / 2 - 40, 40, 24, ((.45, .65, .85), (.85, .55, .45), (.50, .72, .50), (.75, .60, .85))[i], 1, INK, 2, 4)
        for i in range(1, n): X = -w / 2 + i * w / n; rect(cx, X - 7, -h / 2 + 2, 14, h - 18, BRICK, 1, INK, 2); rect(cx, X - 7, h / 2 - 62, 14, 46, WOOD, 1, INK, 2)
    else:
        for i in range(6): circ(cx, -w / 2 + (i + .5) * w / 6, -h / 2 + 24, 6, ENERGY, 1, INK, 1.5)
    if walk is not None: art.person(cx, lerp(-w / 2 + 34, w / 2 - 34, walk), h / 2 - 16 - 97 * .27, .27, 1, art.BOY, "smile")

# ---------- мухъл: спорангии ----------
STALKS = [(150, 250), (260, 320), (370, 230), (480, 300), (585, 245)]
def sporang(cx, x, y, h, up, ball, dots, dark, burst=0.0):
    if up <= 0: return
    e = ease(up); top = y - h * e; cx.new_path(); cx.move_to(x, y); cx.curve_to(x - 8, y - h * .4 * e, x + 8, y - h * .7 * e, x, top); cx.set_line_cap(1); cx.set_source_rgb(.55, .60, .64); cx.set_line_width(13); cx.stroke_preserve(); cx.set_source_rgb(*WHITE); cx.set_line_width(8.5); cx.stroke()
    if ball <= 0: return
    R = 34 * back(ball); circ(cx, x, top - R * .7, R, mix((.98, .98, .96), (.17, .16, .19), dark), 1 - .55 * burst, INK, 3)
    if dots > 0:
        r = random.Random(int(x))
        for i in range(20): a, q = r.uniform(0, TAU), R * .8 * math.sqrt(r.random()); circ(cx, x + q * math.cos(a), top - R * .7 + q * math.sin(a), 3.4 * dots, mix((.55, .50, .44), (.05, .05, .07), dark), 1 - burst)

# ---------- мая, хляб ----------
def yeastpack(cx): rect(cx, -62, -40, 124, 84, (.96, .88, .66), 1, INK, 3, 8); poly(cx, [(-62, -34), (-40, -58), (84, -58), (62, -34)], (1, .95, .80), 1, INK, 3); poly(cx, [(62, -34), (84, -58), (84, 22), (62, 44)], (.86, .76, .52), 1, INK, 3); rect(cx, -62, -16, 124, 38, ACCENT, 1, INK, 2); text(cx, "МАЯ", 0, 13, 29, WHITE, 1, "c")
def sugar(cx, s=1.0): rect(cx, -13 * s, -9 * s, 26 * s, 24 * s, WHITE, 1, INK, 2); poly(cx, [(-13 * s, -9 * s), (-5 * s, -18 * s), (21 * s, -18 * s), (13 * s, -9 * s)], (.95, .97, 1), 1, INK, 2); poly(cx, [(13 * s, -9 * s), (21 * s, -18 * s), (21 * s, 6 * s), (13 * s, 15 * s)], (.84, .88, .93), 1, INK, 2)
def loaf(cx):
    cx.new_path(); cx.move_to(-120, 50); cx.curve_to(-150, 0, -120, -70, -50, -72); cx.curve_to(0, -92, 80, -84, 110, -46); cx.curve_to(142, -16, 138, 30, 118, 50); cx.close_path(); fillp(cx, (.82, .55, .27), 1, INK, 3.5)
    for x in (-60, 0, 60): cx.new_path(); cx.move_to(x - 16, -50); cx.curve_to(x, -40, x + 14, -20, x + 16, 4); cx.set_source_rgb(.97, .84, .58); cx.set_line_width(9); cx.set_line_cap(1); cx.stroke()

# ---------- какво разваля плесента, лекарството ----------
GREENM = (.42, .60, .50)
def moldspot(cx, x, y, R, k, seed=1):
    if k <= 0: return
    r = random.Random(seed); circ(cx, x, y, R * k * 1.12, (.93, .95, .92), .95); circ(cx, x, y, R * k * .84, GREENM)
    for i in range(24): a, q = r.uniform(0, TAU), R * k * .8 * math.sqrt(r.random()); circ(cx, x + q * math.cos(a), y + q * math.sin(a), R * .1, mix(GREENM, (.22, .38, .32), r.random()))
def lemon(cx, m): ell(cx, 0, 0, 62, 46, (.99, .85, .22), 1, INK, 3); ell(cx, 64, 0, 13, 12, (.99, .85, .22), 1, INK, 3); ell(cx, 56, 0, 14, 20, (.99, .85, .22)); ell(cx, -20, -18, 20, 9, (1, .95, .60), 1, None, 0, -.4); moldspot(cx, 14, 6, 27, m, 2)
def grainpile(cx, m):
    r = random.Random(5); pts = [(x, 40 - 13 * j) for j in range(6) for x in range(-66 + 11 * j, 67 - 11 * j, 19)]
    for x, y in pts: ell(cx, x + r.uniform(-4, 4), y, 12, 7, RYE, 1, RYE_D, 2, r.uniform(-.6, .6))
    moldspot(cx, 8, 8, 25, m, 4)
def oldbook(cx, m): poly(cx, [(-62, -44), (44, -52), (62, 34), (-46, 46)], (.55, .30, .20), 1, INK, 3); poly(cx, [(-46, 46), (62, 34), (62, 48), (-44, 60)], (.95, .90, .76), 1, INK, 2.5); poly(cx, [(-42, -26), (28, -31), (31, -12), (-39, -6)], GOLD, 1, INK, 2); moldspot(cx, 22, 14, 21, m, 6); moldspot(cx, -30, 26, 13, m, 7)
def vial(cx, name="", liq=(.99, .88, .52)):
    rect(cx, -48, -50, 96, 118, (.92, .97, 1), 1, INK, 3.5, 14); rect(cx, -44, -8, 88, 72, liq, 1, None, 0, 11); rect(cx, -27, -72, 54, 24, (.86, .92, .96), 1, INK, 3); rect(cx, -34, -94, 68, 26, (.55, .60, .68), 1, INK, 3, 5); rect(cx, -48, 4, 96, 36, WHITE, 1, INK, 2); rect(cx, -5, 9, 10, 26, FRED); rect(cx, -13, 17, 26, 10, FRED)
FRED = (.86, .20, .24)
def pillbox(cx): rect(cx, -56, -34, 112, 76, WHITE, 1, INK, 3, 8); rect(cx, -56, -34, 112, 24, (.30, .56, .80), 1, INK, 3, 6); [(ell(cx, -30 + i * 30, 16, 12, 12, (.98, .74, .40), 1, INK, 2), line(cx, [(-38 + i * 30, 16), (-22 + i * 30, 16)], INK, 1, 2)) for i in range(3)]
def bacterium(cx, t, col=(.42, .70, .40), sad=0.0):
    for i in range(7): a = -.9 + i * .3; line(cx, [(-40 + i * 13, 18), (-44 + i * 13, 32 + 3 * math.sin(t * 5 * (1 - sad) + i))], col, 1, 3); line(cx, [(-40 + i * 13, -18), (-44 + i * 13, -32 - 3 * math.sin(t * 5 * (1 - sad) + i))], col, 1, 3)
    rect(cx, -50, -22, 100, 44, col, 1, INK, 3, 22); circ(cx, 18, -5, 5, INK); circ(cx, 34, -5, 5, INK); cx.new_path(); (cx.arc(26, 14, 7, math.pi, TAU) if sad > .5 else cx.arc(26, 5, 7, 0, math.pi)); cx.set_source_rgb(*INK); cx.set_line_width(2.5); cx.stroke()
def melon(cx, m=1.0):
    """развален пъпеш"""
    ell(cx, 0, 0, 122, 98, (.93, .76, .42), 1, INK, 4)
    cx.save(); cx.new_path(); cx.save(); cx.scale(120, 96); cx.arc(0, 0, 1, 0, TAU); cx.restore(); cx.clip()
    for a in (-100, -62, -22, 22, 62, 100): cx.new_path(); cx.move_to(a * .25, -100); cx.curve_to(a * 1.15, -50, a * 1.15, 50, a * .25, 100); cx.set_source_rgb(.72, .60, .32); cx.set_line_width(3.5); cx.stroke()
    r = random.Random(3)
    for i in range(42): x, y = r.uniform(-115, 115), r.uniform(-90, 90); line(cx, [(x, y), (x + r.uniform(-14, 14), y + r.uniform(-9, 9))], (.99, .90, .66), 1, 2.5)
    ell(cx, 60, 48, 36, 24, (.62, .42, .20), .55 * m); ell(cx, -70, 40, 22, 16, (.62, .42, .20), .5 * m); cx.restore()
    line(cx, [(0, -96), (-6, -122)], (.42, .50, .24), 1, 11); moldspot(cx, 14, -16, 42, m, 9); moldspot(cx, -56, -34, 23, m, 10); moldspot(cx, 64, 40, 20, m, 11)

# ---------- ръж ----------
def grain(cx, col=RYE, a=1.0): cx.new_path(); cx.move_to(0, 0); cx.curve_to(15, -10, 13, -38, 0, -50); cx.curve_to(-13, -38, -15, -10, 0, 0); fillp(cx, col, a, INK if a > .5 else None, 2.2)
def horn(cx, k):
    """мораво рогче"""
    if k <= 0: return
    e = max(.03, ease(k)); cx.save(); cx.scale(e, e); cx.new_path(); cx.move_to(-9, 2); cx.curve_to(-14, -44, 6, -90, 50, -116); cx.curve_to(62, -120, 64, -110, 56, -104); cx.curve_to(26, -78, 14, -40, 11, 2); cx.close_path(); fillp(cx, HORN, 1, INK, 2.5)
    for d in (0, 7): cx.new_path(); cx.move_to(-2 + d, -10); cx.curve_to(-4 + d, -46, 14 + d * .6, -80, 42 + d * .4, -104); cx.set_source_rgba(.60, .42, .66, .75); cx.set_line_width(2); cx.stroke()
    cx.restore()
def rye(cx, hk=0.0, ring=0.0, smut=0.0, stem=230, awn=1.0, n=8, leaf=True):
    """клас от ръж, (0,0) = долният край на класа. На мястото на едно зърно (вдясно) може да израсте рогче"""
    line(cx, [(0, 0), (0, stem)], INK, 1, 13); line(cx, [(0, 0), (0, stem)], (.72, .72, .36), 1, 8)
    if leaf and stem > 120: cx.new_path(); cx.move_to(0, stem * .72); cx.curve_to(-40, stem * .4, -110, stem * .42, -150, stem * .72); cx.curve_to(-100, stem * .52, -44, stem * .56, 0, stem * .86); cx.close_path(); fillp(cx, (.62, .70, .34), 1, INK, 2.5)
    for i in range(n):
        for sg in (-1, 1):
            y = -i * 31 - (15 if sg > 0 else 0); cx.save(); cx.translate(sg * 7, y); cx.rotate(sg * .5)
            line(cx, [(0, -44), (sg * -4, -44 - 74 * awn)], RYE_D, 1, 2.4)
            H = (i == 3 and sg == 1)
            if H and hk > 0: grain(cx, RYE, 1 - min(1, hk * 2.5)); horn(cx, hk)
            else: grain(cx, mix(RYE, (.13, .11, .11), smut * (1 if (i * 2 + (sg > 0)) % 4 != 1 else .15)))
            cx.restore()
            if H and ring > 0: cx.new_path(); cx.arc(sg * 7 + 12, y - 20, 34, 0, TAU); cx.set_source_rgba(*BAD, ring); cx.set_line_width(5); cx.stroke()
    cx.save(); cx.translate(0, -n * 31 + 8); line(cx, [(0, -44), (0, -44 - 74 * awn)], RYE_D, 1, 2.4); grain(cx, mix(RYE, (.13, .11, .11), smut)); cx.restore()
GR = (7 + 12, -3 * 31 - 15 - 20)   # мястото на рогчето спрямо основата на класа
def field(cx, y, k=1, x0=0, x1=W):
    rect(cx, x0, y, x1 - x0, 720 - y, (.90, .76, .42), k); r = random.Random(8)
    for i in range(int((x1 - x0) / 13)): x = x0 + i * 13 + r.uniform(-4, 4); h = r.uniform(20, 48); line(cx, [(x, y + 12), (x + 4, y - h)], (.78, .62, .28), k, 3); ell(cx, x + 5, y - h - 9, 4, 13, (.92, .76, .40), k, None, 0, .15)
def windmill(cx, t):
    poly(cx, [(-52, 0), (-34, -150), (34, -150), (52, 0)], (.90, .84, .72), 1, INK, 3.5); poly(cx, [(-44, -148), (0, -196), (44, -148)], BRICK, 1, INK, 3.5); rect(cx, -15, -44, 30, 44, WOOD, 1, INK, 2.5); rect(cx, -10, -112, 20, 24, (.62, .78, .90), 1, INK, 2.5); cx.save(); cx.translate(0, -150); cx.rotate(t * .7)
    for i in range(4): cx.rotate(TAU / 4); line(cx, [(0, 0), (0, -112)], WOOD, 1, 6); rect(cx, 3, -110, 25, 78, WHITE, 1, INK, 2.5); [line(cx, [(3, -110 + 19 * j), (28, -110 + 19 * j)], INK, .5, 1.5) for j in range(1, 4)]
    circ(cx, 0, 0, 9, STEEL, 1, INK, 2.5); cx.restore()
def specks(cx, n, a, b, seed=1, r0=4):
    r = random.Random(seed)
    for i in range(n): q, u = r.uniform(0, TAU), math.sqrt(r.random()); ell(cx, a * u * math.cos(q), b * u * math.sin(q), r0, r0 * .7, HORN)
def flour(cx): cx.new_path(); cx.move_to(-62, 60); cx.curve_to(-80, 0, -66, -36, -46, -46); cx.line_to(46, -46); cx.curve_to(66, -36, 80, 0, 62, 60); cx.close_path(); fillp(cx, (.86, .76, .58), 1, INK, 3.5); cx.new_path(); cx.move_to(-46, -46); cx.curve_to(-30, -88, 30, -88, 46, -46); cx.close_path(); fillp(cx, (.98, .97, .92), 1, INK, 3); cx.save(); cx.translate(0, -58); specks(cx, 12, 28, 10, 3, 3.6); cx.restore(); ell(cx, 0, 10, 26, 30, (.95, .89, .74), 1, INK, 2); cx.save(); cx.translate(0, 30); cx.scale(.42, .42); rye(cx, 1, stem=20, n=4, awn=.3); cx.restore()
def spiral(cx, a, col=VIOLET, r=46):
    cx.new_path()
    for i in range(120): u = i / 119; q = u * 3 * TAU + a; (cx.move_to if i == 0 else cx.line_to)(r * u * math.cos(q), r * u * math.sin(q))
    cx.set_source_rgb(*col); cx.set_line_width(7); cx.set_line_cap(1); cx.stroke()

# ---------- двете бели гъби ----------
def _cap(cx, gill, dome=(.99, .985, .97)):
    ell(cx, 0, -112, 86, 23, gill, 1, INK, 3); cx.save(); cx.new_path(); cx.save(); cx.translate(0, -112); cx.scale(85, 22); cx.arc(0, 0, 1, 0, TAU); cx.restore(); cx.clip()
    for i in range(46): a = i / 46 * TAU; line(cx, [(16 * math.cos(a), -114 + 4 * math.sin(a)), (88 * math.cos(a), -112 + 24 * math.sin(a))], mix(gill, INK, .28), 1, 1.6)
    cx.restore()
def _dome(cx): cx.new_path(); cx.move_to(-88, -112); cx.curve_to(-88, -186, -40, -204, 0, -204); cx.curve_to(40, -204, 88, -186, 88, -112); cx.curve_to(50, -136, -50, -136, -88, -112); cx.close_path(); fillp(cx, (.99, .985, .97), 1, INK, 3.5); cx.new_path(); cx.move_to(-62, -150); cx.curve_to(-50, -176, -30, -186, -8, -188); cx.set_source_rgb(.88, .89, .90); cx.set_line_width(7); cx.set_line_cap(1); cx.stroke()
def _ring(cx, y=-70): cx.new_path(); cx.move_to(-20, y - 6); cx.curve_to(-34, y + 8, -36, y + 14, -32, y + 18); cx.curve_to(-10, y + 26, 10, y + 26, 32, y + 18); cx.curve_to(36, y + 14, 34, y + 8, 20, y - 6); cx.close_path(); fillp(cx, WHITE, 1, INK, 2.5)
def _stem(cx, foot): cx.new_path(); cx.move_to(-17, -112); cx.line_to(-19, foot); cx.curve_to(-12, foot + 9, 12, foot + 9, 19, foot); cx.line_to(17, -112); cx.close_path(); fillp(cx, (.985, .98, .96), 1, INK, 3)
def pechurka(cx, age=0.0):
    """(0,0) = земята; под шапката: 0 розово → 1 кафяво; без калъфче"""
    _cap(cx, mix(PINK, BROWN, age)); _stem(cx, 12); _ring(cx); _dome(cx)
def muhomorka(cx, volva=1.0):
    """изцяло бяла; калъфчето е в почвата"""
    _cap(cx, (.985, .98, .96)); _stem(cx, lerp(12, 34, volva)); _ring(cx)
    if volva > 0:
        cx.new_path(); cx.move_to(-38, 2); cx.line_to(-28, -14); cx.line_to(-16, 2); cx.line_to(-3, -12); cx.line_to(10, 3); cx.line_to(24, -13); cx.line_to(38, 2); cx.curve_to(50, 46, 26, 62, 0, 62); cx.curve_to(-26, 62, -50, 46, -38, 2); cx.close_path(); fillp(cx, WHITE, volva, INK, 3.2)
        for x in (-20, 0, 20): line(cx, [(x * .9, 14), (x, 48)], (.80, .82, .85), volva, 2.5)
    _dome(cx)
def ground(cx, y, x0=0, w=W, h=None):
    h = h or 720 - y; cx.save(); cx.new_path(); cx.rectangle(x0, y - 24, w, h + 24); cx.clip(); F.soil(cx, y, 1, x0, x0 + w, y + h); F.grass_line(cx, y, 1, x0, x0 + w); cx.restore()
def basket(cx, back_=True):
    if back_: cx.new_path(); cx.move_to(-92, -8); cx.curve_to(-88, -136, 88, -136, 92, -8); cx.set_source_rgb(*INK); cx.set_line_width(15); cx.stroke_preserve(); cx.set_source_rgb(.62, .42, .22); cx.set_line_width(10); cx.stroke()
    poly(cx, [(-108, -10), (108, -10), (84, 84), (-84, 84)], (.80, .60, .34), 1, INK, 3.5)
    for j in range(1, 5): f = j / 5; line(cx, [(-106 + 22 * f, -10 + 94 * f), (106 - 22 * f, -10 + 94 * f)], (.56, .38, .20), 1, 2.5)
    for i in range(-5, 6): line(cx, [(i * 19, -8), (i * 15, 82)], (.56, .38, .20), 1, 2.5)
    rect(cx, -114, -20, 228, 20, (.70, .50, .27), 1, INK, 3, 9)
def worm(cx, t, bite=0.0):
    pts = [(-46 + i * 9.5, 7 * math.sin(i * .9 + t * 3)) for i in range(11)]; line(cx, pts, INK, 1, 23); line(cx, pts, (.96, .70, .62), 1, 17)
    x, y = pts[-1]; circ(cx, x + 3, y - 2, 14, (.96, .70, .62), 1, INK, 2.8); circ(cx, x + 6, y - 6, 3.2, INK); cx.new_path(); cx.arc(x + 9, y + 3, 4 + 2 * bite, 0, math.pi); cx.close_path(); cx.set_source_rgb(.60, .15, .15); cx.fill()
def flower(cx, col): [ell(cx, 13 * math.cos(i * TAU / 5), 13 * math.sin(i * TAU / 5), 9.5, 9.5, col, 1, INK, 1.8) for i in range(5)]; circ(cx, 0, 0, 7.5, ENERGY, 1, INK, 1.8)
def notrue(cx, x, y, k, s=1.0):
    """голям червен етикет „НЕ Е ВЯРНО“"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(-.05); q = max(.02, back(k)) * s; cx.scale(q, q); rect(cx, -178, -39, 356, 78, BAD, 1, WHITE, 6, 14); text(cx, "НЕ Е ВЯРНО", 0, 17, 49, WHITE, 1, "c"); cx.restore()

# ---------- глобус ----------
_G = {}
def ortho(lon0, lat0, R):
    l0, p0 = math.radians(lon0), math.radians(lat0)
    def P(lo, la):
        l, p = math.radians(lo) - l0, math.radians(la); c = math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l)
        x, y = math.cos(p) * math.sin(l), math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l)
        if c < 0: d = math.hypot(x, y) or 1; x, y = x / d, y / d
        return x * R, -y * R, c
    return P
GP = ortho(-48, 32, 215)
def globe(cx):
    if "g" not in _G:
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 450, 450); c = cairo.Context(s); c.translate(225, 225); circ(c, 0, 0, 215, (.62, .82, .95)); c.save(); c.new_path(); c.arc(0, 0, 215, 0, TAU); c.clip()
        for n, ps in geo.COUNTRIES.items():
            for p in ps:
                q = [GP(a, b) for a, b in p[0]]
                if max(z[2] for z in q) <= 0: continue
                c.new_path(); [c.line_to(z[0], z[1]) for z in q]; c.close_path(); c.set_source_rgb(*((.98, .80, .36) if n == "United States of America" else (.62, .78, .50))); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(1); c.stroke()
        c.restore(); c.new_path(); c.arc(0, 0, 215, 0, TAU); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke(); _G["g"] = s
    cx.set_source_surface(_G["g"], -225, -225); cx.paint()
def dish(cx, col=GREENM, r=30): ell(cx, 0, 5, r, r * .5, (.80, .87, .92), 1, INK, 2.5); ell(cx, 0, 0, r, r * .5, (.95, .98, 1), 1, INK, 2.5); ell(cx, 0, 0, r * .62, r * .3, col, 1); ell(cx, 0, 0, r * .3, r * .14, (.92, .95, .92), 1)
def stall(cx):
    rect(cx, -196, -190, 12, 270, WOOD, 1, INK, 2.5); rect(cx, 184, -190, 12, 270, WOOD, 1, INK, 2.5)
    for i in range(8): x = -216 + i * 54; cx.new_path(); cx.move_to(x, -190); cx.line_to(x + 54, -190); cx.line_to(x + 54, -146); cx.arc(x + 27, -146, 27, 0, math.pi); cx.close_path(); fillp(cx, FRED if i % 2 == 0 else WHITE, 1, INK, 2.5)
    rect(cx, -210, 4, 420, 80, (.76, .55, .33), 1, INK, 3.5); [line(cx, [(-208, 4 + j * 27), (208, 4 + j * 27)], (.55, .38, .20), 1, 2.5) for j in (1, 2)]
