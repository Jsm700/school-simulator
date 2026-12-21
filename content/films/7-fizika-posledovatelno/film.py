# Филмче „Последователно свързване на консуматори“ (физика 7 кл., Клет)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
import phys as ph
import art

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Последователно свързване на консуматори"
at, W = make_sync(LINES)
ENERGY_C = (0.98, 0.78, 0.20); C_SER = (0.20, 0.60, 0.35); AMP = (0.85, 0.40, 0.15)

# ---------- рисунки ----------
def cell(cx, x, y, k, w=130, h=48, label=""):
    """батерия хоризонтално, + вдясно"""
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.20, 0.35, 0.65, k); rrect(cx, x - w / 2, y - h / 2, w * 0.62, h, 8); cx.fill()
    cx.set_source_rgba(0.85, 0.40, 0.15, k); rrect(cx, x - w / 2 + w * 0.55, y - h / 2, w * 0.45 - 6, h, 8); cx.fill()
    cx.set_source_rgba(0.75, 0.75, 0.78, k); cx.rectangle(x + w / 2 - 6, y - h * 0.2, 8, h * 0.4); cx.fill()
    text(cx, "+", x + w / 2 + 16, y - 16, 26, BAD, k, "c"); text(cx, "−", x - w / 2 - 16, y - 16, 28, BLUE, k, "c")
    if label: text(cx, label, x, y + h / 2 + 30, 24, INK, k, "c")

def lamp(cx, x, y, k, glow=0.0, r=30, broken=0.0):
    if k <= 0: return
    if glow > 0:
        for i in range(6, 0, -1):
            cx.new_path(); cx.set_source_rgba(*ENERGY_C, 0.08 * glow * k); cx.arc(x, y, r + i * 12 * glow, 0, 2 * math.pi); cx.fill()
    cx.new_path(); cx.set_source_rgba(*mix((1, 1, 1), (1, 0.93, 0.55), glow), k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    d = r * 0.7
    if broken <= 0:
        cx.move_to(x - d, y - d); cx.line_to(x + d, y + d); cx.move_to(x + d, y - d); cx.line_to(x - d, y + d); cx.stroke()
    else:
        g = 7 * broken
        cx.move_to(x - d, y - d); cx.line_to(x - g, y - g); cx.move_to(x + g, y + g); cx.line_to(x + d, y + d)
        cx.move_to(x + d, y - d); cx.line_to(x + g, y - g); cx.move_to(x - g, y + g); cx.line_to(x - d, y + d); cx.stroke()
        text(cx, "изгоряла", x, y - r - 16, 20, BAD, k * broken, "c")

def meter(cx, x, y, k, letter="A", val="", col=AMP, r=26, vy=None):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    text(cx, letter, x, y + 10, 26, col, k, "c")
    if val:
        yy = (y + r + 8) if vy is None else vy
        cx.new_path(); cx.set_source_rgba(0.12, 0.14, 0.12, k); rrect(cx, x - 54, yy, 108, 38, 8); cx.fill()
        text(cx, val, x, yy + 28, 24, (0.45, 1, 0.45), k, "c")

def wire(cx, pts, k, col=INK, lw=4):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.set_line_join(1); cx.move_to(*pts[0])
    for p in pts[1:]: cx.line_to(*p)
    cx.stroke()

def along(pts, s):
    segs = [(a, b, math.hypot(b[0] - a[0], b[1] - a[1])) for a, b in zip(pts, pts[1:])]
    L = sum(d for _, _, d in segs); s = s % L
    for a, b, d in segs:
        if s <= d: f = s / d; return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        s -= d
    return pts[-1]

# веригата: батерия долу в средата, две лампи горе; Л1 е до плюса (вдясно), Л2 — вляво
X0, X1, Y0, Y1 = 330, 950, 270, 520
BX = 640; L1X, L2X = 800, 480
LOOP = [(BX + 65, Y1), (X1, Y1), (X1, Y0), (X0, Y0), (X0, Y1), (BX - 65, Y1)]   # посоката на тока: от + към −

def circuit(cx, t, k, glow1=0.0, glow2=0.0, broken=0.0, dots=0.0, electrons=0.0, speed=110, batt="6 V"):
    if k <= 0: return
    wire(cx, LOOP, k)
    cell(cx, BX, Y1, k, 130, 48, batt)
    lamp(cx, L1X, Y0, k, glow1, broken=broken); lamp(cx, L2X, Y0, k, glow2)
    text(cx, "Л1", L1X, Y0 + 62, 22, MUTED, k, "c"); text(cx, "Л2", L2X, Y0 + 62, 22, MUTED, k, "c")
    L = 2 * (X1 - X0) + 2 * (Y1 - Y0) - 130
    for col, kk, sgn in ((ENERGY_C, dots, 1), (BLUE, electrons, -1)):
        if kk <= 0: continue
        for i in range(14):
            x, y = along(LOOP, (sgn * t * speed + i * L / 14) % L)
            cx.new_path(); cx.set_source_rgba(*col, kk); cx.arc(x, y, 7, 0, 2 * math.pi); cx.fill()

def vmeter_over(cx, xa, xb, y, k, val):
    """волтметър над участъка xa..xb на горния проводник"""
    if k <= 0: return
    xm = (xa + xb) / 2; ym = y - 105
    wire(cx, [(xa, y), (xa, ym), (xm - 26, ym)], k, VIOLET, 3); wire(cx, [(xb, y), (xb, ym), (xm + 26, ym)], k, VIOLET, 3)
    meter(cx, xm, ym, k, "V", "", VIOLET)
    if val:
        cx.new_path(); cx.set_source_rgba(0.12, 0.14, 0.12, k); rrect(cx, xm + 34, ym - 20, 100, 38, 8); cx.fill()
        text(cx, val, xm + 84, ym + 8, 24, (0.45, 1, 0.45), k, "c")

# ---------- сцени ----------
def garland(cx, t, y, k, out=0.0, broken_i=-1):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.20, 0.45, 0.25, k); cx.set_line_width(3)
    cx.move_to(140, y)
    for i in range(10): cx.curve_to(140 + i * 100 + 30, y + 40, 140 + i * 100 + 70, y + 40, 240 + i * 100, y)
    cx.stroke()
    cols = [(0.95, 0.30, 0.25), (0.98, 0.80, 0.20), (0.30, 0.65, 0.95), (0.40, 0.85, 0.45)]
    for i in range(10):
        x = 190 + i * 100; yy = y + 30; c = cols[i % 4]
        on = (1 - out) * (0.7 + 0.3 * math.sin(t * 3 + i))
        if i == broken_i: on = 0
        if on > 0:
            cx.new_path(); cx.set_source_rgba(*c, 0.25 * on * k); cx.arc(x, yy + 14, 26, 0, 2 * math.pi); cx.fill()
        cx.new_path(); cx.set_source_rgba(*mix((0.75, 0.75, 0.78), c, on), k); cx.arc(x, yy + 14, 12, 0, 2 * math.pi); cx.fill()
        if i == broken_i and out > 0:
            cx.new_path(); cx.set_source_rgba(*BAD, k * out); cx.set_line_width(3); cx.move_to(x - 16, yy - 2); cx.line_to(x + 16, yy + 30); cx.move_to(x + 16, yy - 2); cx.line_to(x - 16, yy + 30); cx.stroke()

def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    kg = ap(t, W(T, "a0", "лампички")); tb = W(T, "a0", "изгори")
    kb = max(0.0, min(1.0, (t - tb) / 1.2)); out = ap(t, tb + 0.5, 0.25)
    if kg > 0:
        g = cairo.LinearGradient(0, 106, 0, 720); dark = out * 0.6
        g.add_color_stop_rgb(0, *mix((0.20, 0.22, 0.38), (0.08, 0.08, 0.14), dark)); g.add_color_stop_rgb(1, *mix((0.32, 0.30, 0.45), (0.12, 0.12, 0.18), dark))
        cx.save(); cx.new_path(); rrect(cx, 60, 125, 520, 560, 22); cx.clip(); cx.set_source(g); cx.paint_with_alpha(kg)
        rnd = random.Random(3)
        for i in range(30): cx.new_path(); cx.arc(70 + rnd.random() * 500, 140 + rnd.random() * 200, 1.5, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, 0.6 * kg); cx.fill()
        cx.new_path(); cx.rectangle(60, 610, 520, 80); cx.set_source_rgba(0.90, 0.92, 0.98, kg); cx.fill()
        ph.xmas_tree(cx, 320, 160, 430, kg, t, 1 - out, 7, kb)
        cx.restore()
    kq = ap(t, W(T, "a0", "защо"))
    if kq > 0:
        text(cx, "Изгоря една —", 900, 260, 36, INK, kq, "c"); text(cx, "угасват всички.", 900, 305, 36, INK, kq, "c"); text(cx, "Защо?", 900, 370, 48, ACCENT, kq, "c")
    tp = [("един след друг", "свързват"), ("токът", "тока"), ("напрежението", "напрежението")]
    for i, (lab, w) in enumerate(tp):
        kk = ap(t, W(T, "a0", w)); y = 470 + i * 64; x = 690
        if kk <= 0: continue
        if i == 0:
            for j in range(2): lamp(cx, x + 14 + j * 34, y - 8, kk, 0.6, 13)
            wire(cx, [(x - 6, y - 8), (x + 1, y - 8)], kk, INK, 3); wire(cx, [(x + 27, y - 8), (x + 35, y - 8)], kk, INK, 3)
        elif i == 1: arrow(cx, x - 6, y - 8, x + 66, y - 8, kk, ENERGY_C if False else (0.85, 0.60, 0.0), 5)
        else: meter(cx, x + 30, y - 8, kk, "V", "", VIOLET, 18)
        text(cx, lab, x + 90, y, 28, INK, kk)

def scene_dir(cx, t, T):
    header(cx, SUBJ, TITLE, "Посока на тока")
    ke = ap(t, W(T, "b1", "електроните")); kc = ap(t, W(T, "b2", "обратното"))
    kn = ap(t, W(T, "b2", "природата"))                       # отново и двете: природата и схемите
    ksc = ap(t, W(T, "b2", "прието")) * (1 - kn)
    kel = max(ke * (1 - kc), kn)                               # електроните се виждат пак при „природата“
    circuit(cx, t, ap(t, T["b1"][0]), 0.7, 0.7, 0, 0, 0, 110)
    if kel > 0:
        L = 2 * (X1 - X0) + 2 * (Y1 - Y0) - 130
        for i in range(14):
            x, y = along(LOOP, (-t * 110 + i * L / 14) % L)
            cx.new_path(); cx.arc(x, y, 10, 0, 2 * math.pi); cx.set_source_rgba(*BLUE, kel); cx.fill()
            text(cx, "−", x, y + 6, 18, (1, 1, 1), kel, "c")
    text(cx, "в природата: електроните от − към +", 640, 630, 28, BLUE, max(ke * (1 - ksc) * (1 - kc), kn), "c")
    if ksc > 0:
        cx.new_path(); rrect(cx, 360, 330, 560, 170, 18); cx.set_source_rgba(1, 1, 1, 0.92 * ksc); cx.fill()
        sh = ease(ap(t, W(T, "b2", "уговорка"), 0.8))
        ph.scientist(cx, 470, 485, 0.55, ksc, (0.45, 0.25, 0.20), False, False, {"r": dict(hand=(lerp(40, 92, sh), lerp(-22, -66, sh)))})
        ph.scientist(cx, 590, 485, 0.55, ksc, (0.20, 0.30, 0.45), True, True, {"r": dict(hand=(lerp(40, 92, sh), lerp(-22, -66, sh)))})
        ph.scroll(cx, 670, 350, 210, 130, ksc * ap(t, W(T, "b2", "условност")), [("условна посока", INK), ("в схемите:", INK), ("+ → −", (0.85, 0.20, 0.15))])
    if kc > 0:
        for (xa, ya, xb, yb) in ((X1 + 30, Y1 - 60, X1 + 30, Y0 + 70), (X1 - 60, Y0 - 40, X1 - 160, Y0 - 40), (X0 - 30, Y0 + 70, X0 - 30, Y1 - 60)):
            arrow(cx, xa, ya, xb, yb, kc, (0.85, 0.20, 0.15), 6)
        text(cx, "в схемите: + → −", X1 - 110, Y0 - 62, 22, (0.85, 0.20, 0.15), kc, "c")
    ctext(cx, "така се чертаят схемите и днес", 640, 680, 26, (0.85, 0.20, 0.15), ap(t, W(T, "b2", "днес")))

def scene_one(cx, t, T):
    header(cx, SUBJ, TITLE, "Само един път")
    if t < T["c2"][0] - 0.2:
        k = ap(t, T["c1"][0]); kd = ap(t, W(T, "c1", "излиза"))
        circuit(cx, t, k, 0.8 * kd, 0.8 * kd, 0, kd)
        for w, x in (("първата", L1X), ("втората", L2X)):
            kk = blink(t, W(T, "c1", w), 1.2)
            if kk > 0: cx.new_path(); cx.set_source_rgba(*ACCENT, kk); cx.set_line_width(5); cx.arc(x, Y0, 44, 0, 2 * math.pi); cx.stroke()
        ks = ap(t, W(T, "c1", "само"))
        ph.tunnels(cx, 990, 130, 270, ks, t)
        ctext(cx, "само един път", 640, 610, 32, C_SER, ks)
        ctext(cx, "последователно свързване", 640, 665, 32, C_SER, ap(t, W(T, "c1", "последователно")))
        return
    circuit(cx, t, 1, 0.8, 0.8, 0, 1)
    ka = ap(t, W(T, "c2", "амперметър")); th = W(T, "c2", "половин")
    for i, (w, x) in enumerate((("пред", 905), ("между", 640), ("след", 375))):
        kk = ap(t, W(T, "c2", w)) * ka
        fr = 0.5 * ease(ap(t, th - 0.5, 1.0))
        if kk > 0: ph.dial(cx, x, Y0 - 100, kk, "A", fr, "0,5 A" if t > th else "", AMP, 0.9)
        if kk > 0: wire(cx, [(x, Y0 - 66), (x, Y0 - 6)], kk, AMP, 2)
    ctext(cx, "един и същ ток навсякъде", 640, 610, 32, AMP, ap(t, W(T, "c2", "един и същ")))
    ctext(cx, "I = I₁ = I₂", 640, 665, 34, INK, ap(t, W(T, "c2", "тече")))

def scene_burn(cx, t, T):
    header(cx, SUBJ, TITLE, "Ако една лампа изгори")
    tb = W(T, "d1", "скъсва"); kb = ap(t, tb, 0.3); off = ap(t, W(T, "d1", "спира"), 0.5)
    kg = ap(t, W(T, "d1", "гирлянда"))
    circuit(cx, t, 1, 0.8 * (1 - kb), 0.8 * (1 - off), kb, 1 - kb)
    ph.spark(cx, L1X, Y0, max(0.0, min(1.0, (t - tb) / 1.5)), t, 1.2)
    kp = ap(t, W(T, "d1", "прекъсва"))
    if kp > 0:
        pulse = 0.5 + 0.5 * math.sin(t * 6); cx.new_path(); cx.arc(L1X, Y0, 50 + 6 * pulse, 0, 2 * math.pi); cx.set_source_rgba(*BAD, kp * (0.5 + 0.5 * pulse)); cx.set_line_width(5); cx.stroke()
    ctext(cx, "веригата е прекъсната", 640, 610, 30, BAD, kp)
    ctext(cx, "токът спира навсякъде", 640, 660, 30, BAD, off)
    if kg > 0:
        cx.new_path(); rrect(cx, 990, 130, 270, 330, 18); cx.set_source_rgba(0.16, 0.17, 0.26, kg); cx.fill()
        ph.xmas_tree(cx, 1125, 150, 270, kg, t, 0.0, -1, 0)
        text(cx, "цялата гирлянда гасне", 1125, 490, 22, INK, kg, "c")

def scene_volt(cx, t, T):
    header(cx, SUBJ, TITLE, "Напрежението се разпределя")
    if t < T["e2"][0] - 0.2:
        circuit(cx, t, 1, 0.9, 0.5, 0, 0, 0, 110, "")
        kb = ap(t, W(T, "e1", "батерията"))
        if kb > 0:
            wire(cx, [(BX - 65, Y1), (BX - 65, Y1 + 90)], kb, VIOLET, 3); wire(cx, [(BX + 65, Y1), (BX + 65, Y1 + 90)], kb, VIOLET, 3)
            ph.dial(cx, BX, Y1 + 120, kb, "V", 0.75 * ease(ap(t, W(T, "e1", "шест"), 0.8)), "", VIOLET, 0.8)
            cx.new_path(); cx.set_source_rgba(0.12, 0.14, 0.12, kb); rrect(cx, BX + 60, Y1 + 100, 90, 38, 8); cx.fill(); text(cx, "6 V", BX + 105, Y1 + 128, 24, (0.45, 1, 0.45), kb, "c")
        for xx, w, val, fr in ((L1X, "на първата", "4 V", 0.5), (L2X, "на втората", "2 V", 0.25)):
            kk = ap(t, W(T, "e1", w))
            if kk <= 0: continue
            xa, xb = xx - 60, xx + 60; ym = Y0 - 115
            wire(cx, [(xa, Y0), (xa, ym)], kk, VIOLET, 3); wire(cx, [(xb, Y0), (xb, ym)], kk, VIOLET, 3)
            ph.dial(cx, xx, ym, kk, "V", fr * ease(ap(t, W(T, "e1", w) + 0.3, 0.8)), val, VIOLET, 0.8)
        ks = ap(t, W(T, "e1", "четири плюс"), 1.0)
        ph.vbar(cx, 1130, 180, 360, "6 V", [(4, (0.85, 0.55, 0.15), "4 V"), (2, (0.40, 0.65, 0.35), "2 V")], ap(t, W(T, "e1", "батерията")), ks)
        kk = ap(t, W(T, "e1", "четири плюс"))
        if kk > 0:
            eq(cx, [("4 V", {"blink": W(T, "e1", "четири плюс")}), ("+", {}), ("2 V", {"blink": W(T, "e1", "плюс две")}), ("=", {}), ("6 V", {"blink": W(T, "e1", "прави")})], 930, 650, 34, t)
        return
    defbox(cx, "При последователно свързване общото напрежение се разпределя между консуматорите.", 140, ap(t, W(T, "e2", "запиши")), C_SER, 28)
    kf = ap(t, W(T, "e2", "главна"))
    eq(cx, [("U", {"a": kf}), ("=", {"a": kf}), ("U₁", {"a": ap(t, W(T, "e2", "у едно"))}), ("+", {"a": ap(t, W(T, "e2", "плюс"))}), ("U₂", {"a": ap(t, W(T, "e2", "у две"))})], 540, 400, 80, t)
    ctext(cx, "6 V = 4 V + 2 V", 540, 520, 34, MUTED, kf)
    ph.vbar(cx, 1000, 280, 330, "6 V", [(4, (0.85, 0.55, 0.15), "U₁"), (2, (0.40, 0.65, 0.35), "U₂")], kf, 1.0)
    text(cx, "U", 940, 450, 34, INK, kf, "c")

def scene_ex(cx, t, T):
    header(cx, SUBJ, TITLE, "Пример")
    k = ap(t, T["f1"][0])
    card(cx, 100, 140, 520, 470, AMP, k, 0.05); card(cx, 660, 140, 520, 470, BLUE, ap(t, T["f2"][0]), 0.05)
    ph.real_bulb(cx, 280, 215, 0.9, k, 0.8); text(cx, "Л1", 280, 305, 22, MUTED, k, "c")
    ph.resistor(cx, 430, 200, 80, ap(t, W(T, "f1", "осем")))
    text(cx, "R₁ = 8 Ω", 430, 245, 30, INK, ap(t, W(T, "f1", "осем")), "c")
    text(cx, "U₁ = 4 V", 430, 290, 30, VIOLET, ap(t, W(T, "f1", "четири волта")), "c")
    kc = ap(t, W(T, "f1", "токът е"))
    if kc > 0:
        x0, tw, _ = eq(cx, [("I", {"a": kc}), ("=", {"a": kc}), ("§4 V|8 Ω", {"a": kc, "blink": W(T, "f1", "разделени")})], 300, 450, 44, t)
        text(cx, "= 0,5 A", x0 + tw + 14, 465, 36, AMP, ap(t, W(T, "f1", "половин")))
    kh = ap(t, W(T, "f1", "половин"))
    if kh > 0: ph.dial(cx, 360, 545, kh, "A", 0.5, "", AMP, 0.6)
    k2 = ap(t, T["f2"][0])
    ph.real_bulb(cx, 840, 215, 0.9, k2, 0.45); text(cx, "Л2", 840, 305, 22, MUTED, k2, "c")
    text(cx, "I = 0,5 A", 990, 245, 30, AMP, ap(t, W(T, "f2", "същият")), "c")
    text(cx, "U₂ = 2 V", 990, 290, 30, VIOLET, ap(t, W(T, "f2", "два волта")), "c")
    kr = ap(t, W(T, "f2", "тогава"))
    if kr > 0:
        x0, tw, _ = eq(cx, [("R₂", {"a": kr}), ("=", {"a": kr}), ("§2 V|0,5 A", {"a": kr, "blink": W(T, "f2", "разделени")})], 850, 450, 44, t)
        text(cx, "= 4 Ω", x0 + tw + 14, 465, 36, BLUE, ap(t, W(T, "f2", "четири ома")))
        ph.resistor(cx, 920, 545, 80, ap(t, W(T, "f2", "четири ома")))
    # „половин ампер“ скача от Л1 към Л2
    js = ap(t, W(T, "f2", "същият"), 1.0)
    if 0 < js < 1:
        e = ease(js); x = lerp(470, 950, e); y = 465 - 200 * math.sin(e * math.pi)
        cx.new_path(); rrect(cx, x - 50, y - 26, 100, 36, 10); cx.set_source_rgba(*AMP, 0.15); cx.fill(); text(cx, "0,5 A", x, y, 24, AMP, 1, "c")

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2); kw = ap(t, T["i2"][0]); kx = ap(t, T["i2"][0], 0.6)
    text(cx, "Някои мислят така:", 140, 175, 26, MUTED, k * (1 - kw))
    wire(cx, [(120, 330), (1160, 330)], k)
    if kw < 1:
        a = k * (1 - kw)
        ph.eater(cx, 640, 310, a, t, 1.0)
        for i in range(10):
            u = ((t * 0.25) + i / 10) % 1; x = lerp(140, 1140, u); y = 330
            if 560 < x < 700: continue
            r = 9 if x < 600 else 6; n_ok = x < 600 or i % 2 == 0
            if n_ok: cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.set_source_rgba(*ENERGY_C, a); cx.fill()
        text(cx, "много ток", 330, 260, 24, AMP, a, "c"); text(cx, "по-малко ток?", 950, 260, 24, AMP, a, "c")
        text(cx, "„лампата изяжда част от тока“", 640, 460, 30, INK, a, "c")
    if kx > 0 and kw < 1:
        e = ease(kx); cx.set_source_rgba(*BAD, 1 - kw); cx.set_line_width(14); cx.set_line_cap(1)
        cx.new_path(); cx.move_to(560, 220); cx.line_to(lerp(560, 720, e), lerp(220, 420, e)); cx.stroke()
    if kw > 0:
        ctext(cx, "Грешно!", 640, 190, 56, BAD, kw * (1 - ap(t, W(T, "i2", "колкото"), 0.5)))
        ph.real_bulb(cx, 640, 300, 1.3, kw, 0.9)
        ph.rays(cx, 640, 300, ap(t, W(T, "i2", "енергията")), t, 70)
        L = 1000
        for i in range(12):
            x = (t * 110 + i * 1040 / 12) % 1040 + 120
            if 590 < x < 690: continue
            cx.new_path(); cx.arc(x, 330, 8, 0, 2 * math.pi); cx.set_source_rgba(*ENERGY_C, kw); cx.fill()
        kc = ap(t, W(T, "i2", "колкото"))
        n = int(max(0.0, t - W(T, "i2", "колкото")) * 3)
        ph.counter(cx, 400, 420, 100 + n, kc, "влизат"); ph.counter(cx, 880, 420, 100 + n, kc, "излизат")
        ctext(cx, "колкото влиза, толкова излиза", 640, 540, 30, OK, kc)
        ctext(cx, "изразходва се енергията, не токът", 640, 600, 30, INK, ap(t, W(T, "i2", "енергията")))
        text(cx, "светлина + топлина", 820, 200, 22, (0.85, 0.55, 0.05), ap(t, W(T, "i2", "енергията")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    circuit(cx, t, ap(t, T["s1"][0]), 0.8, 0.4, 0, 0, 0, 110, "4,5 V" if t > W(T, "s1", "четири") else "")
    vmeter_over(cx, L1X - 60, L1X + 60, Y0, ap(t, W(T, "s1", "на първата")), "3 V")
    vmeter_over(cx, L2X - 60, L2X + 60, Y0, ap(t, W(T, "s1", "колко")), "?" if t < c1 else "1,5 V")
    ka = ap(t, T["s2"][0])
    art.person(cx, 150, 620, 0.85, ap(t, T["s1"][0]), art.BOY, "think" if ka <= 0 else "open", look=(3, -3), arms={"r": dict(hand=(8, -128))} if ka <= 0 else {"r": dict(hand=(95, -120), finger=-10)})
    ph.vbar(cx, 1130, 170, 360, "4,5 V", [(3, (0.85, 0.55, 0.15), "3 V"), (1.5, (0.40, 0.65, 0.35), "1,5 V")], ap(t, W(T, "s1", "четири")), ap(t, T["s2"][0], 1.2))
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1000, 640)
    if ka > 0: eq(cx, [("4,5 V − 3 V = 1,5 V", {"a": ka})], 640, 650, 38, t)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("Пътят", "само един", C_SER, "пътят"), ("Токът", "един и същ навсякъде", AMP, "тече"),
            ("Една изгори", "спират всички", BAD, "изгори"), ("Напрежението", "U = U₁ + U₂", VIOLET, "напрежение")]
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, "x1", w)); y = 140 + i * 110; h = 96; cy = y + h / 2
        cx.new_path(); cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 260, y, 900, h, 16); cx.fill()
        if i == 0:
            wire(cx, [(110, cy), (240, cy)], kk, INK, 3); lamp(cx, 145, cy, kk, 0.6, 14); lamp(cx, 205, cy, kk, 0.6, 14)
        elif i == 1: ph.dial(cx, 175, cy - 6, kk, "A", 0.5, "", AMP, 0.75)
        elif i == 2: ph.real_bulb(cx, 175, cy - 14, 0.55, kk, 0, 1.0)
        else: ph.vbar(cx, 175, y + 10, 76, "", [(2, (0.85, 0.55, 0.15), ""), (1, (0.40, 0.65, 0.35), "")], kk, 1.0)
        text(cx, a, 290, cy + 10, 28, col, kk); text(cx, b, 1130, cy + 9, 26, INK, kk, "r")
    ctext(cx, "Сега е твой ред!", 640, 640, 56, VIOLET, ap(t, W(T, "x1", "сега")))

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_dir), (["c1", "c2"], scene_one), (["d1"], scene_burn), (["e1", "e2"], scene_volt),
          (["f1", "f2"], scene_ex), (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
