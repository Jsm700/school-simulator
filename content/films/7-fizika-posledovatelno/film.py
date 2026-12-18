# Филмче „Последователно свързване на консуматори“ (физика 7 кл., Клет)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES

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
    kg = ap(t, W(T, "a0", "лампички"))
    out = ap(t, W(T, "a0", "угасва"), 0.3)
    garland(cx, t, 200, kg, out, 3 if t > W(T, "a0", "изгори") else -1)
    ctext(cx, "Изгоря една — угасват всички. Защо?", 640, 380, 34, INK, ap(t, W(T, "a0", "защо")))
    items = ["един след друг", "токът", "напрежението"]
    topics(cx, t, items, 500, [ap(t, W(T, "a0", "свързват")), ap(t, W(T, "a0", "тока")), ap(t, W(T, "a0", "напрежението"))], INK, 30)

def scene_dir(cx, t, T):
    header(cx, SUBJ, TITLE, "Посока на тока")
    ke = ap(t, W(T, "b1", "електроните")); kc = ap(t, W(T, "b2", "договорили"))
    circuit(cx, t, ap(t, T["b1"][0]), 0.7, 0.7, 0, kc, ke * (1 - kc), 110)
    text(cx, "електроните: от − към +", 640, 640, 28, BLUE, ke * (1 - kc), "c")
    if kc > 0:
        text(cx, "посоката на тока: от + към −", 640, 640, 30, (0.75, 0.55, 0.0), kc, "c")
        for (xa, ya, xb, yb) in ((X1, Y1 - 60, X1, Y0 + 70), (X1 - 60, Y0 - 40, X1 - 160, Y0 - 40)):
            arrow(cx, xa + 30, ya, xb + 30, yb, kc, (0.85, 0.60, 0.0), 5) if xa == xb else arrow(cx, xa, ya, xb, yb, kc, (0.85, 0.60, 0.0), 5)
    ctext(cx, "така се чертае в схемите", 640, 680, 24, MUTED, ap(t, W(T, "b2", "схеми")))

def scene_one(cx, t, T):
    header(cx, SUBJ, TITLE, "Само един път")
    if t < T["c2"][0] - 0.2:
        k = ap(t, T["c1"][0]); kd = ap(t, W(T, "c1", "излиза"))
        circuit(cx, t, k, 0.8 * kd, 0.8 * kd, 0, kd)
        for w, x in (("първата", L1X), ("втората", L2X)):
            kk = blink(t, W(T, "c1", w), 1.2)
            if kk > 0: cx.new_path(); cx.set_source_rgba(*ACCENT, kk); cx.set_line_width(5); cx.arc(x, Y0, 44, 0, 2 * math.pi); cx.stroke()
        ctext(cx, "само един път", 640, 610, 32, C_SER, ap(t, W(T, "c1", "само")))
        ctext(cx, "последователно свързване", 640, 665, 32, C_SER, ap(t, W(T, "c1", "последователно")))
        return
    circuit(cx, t, 1, 0.8, 0.8, 0, 1)
    ka = ap(t, W(T, "c2", "амперметър"))
    for i, (w, x) in enumerate((("пред", 905), ("между", 640), ("след", 375))):
        kk = ap(t, W(T, "c2", w)) * ka
        meter(cx, x, Y0, kk, "A", "0,5 A" if t > W(T, "c2", "половин") else "", AMP, 26, Y0 - 80)
    ctext(cx, "един и същ ток навсякъде", 640, 610, 32, AMP, ap(t, W(T, "c2", "един и същ")))
    ctext(cx, "I = I₁ = I₂", 640, 665, 34, INK, ap(t, W(T, "c2", "тече")))

def scene_burn(cx, t, T):
    header(cx, SUBJ, TITLE, "Ако една лампа изгори")
    kb = ap(t, W(T, "d1", "скъсва"), 0.3); off = ap(t, W(T, "d1", "спира"), 0.5)
    circuit(cx, t, 1, 0.8 * (1 - kb), 0.8 * (1 - off), kb, 1 - kb)
    ctext(cx, "веригата е прекъсната", 640, 610, 30, BAD, ap(t, W(T, "d1", "прекъсва")))
    ctext(cx, "токът спира навсякъде", 640, 660, 30, BAD, off)
    kg = ap(t, W(T, "d1", "гирлянда"))
    if kg > 0:
        cx.new_path(); cx.set_source_rgba(*PAPER, 0.92 * kg); cx.rectangle(0, 108, 1280, 612); cx.fill()
        garland(cx, t, 300, kg, 1, 3); ctext(cx, "ето защо гасне цялата гирлянда", 640, 500, 32, INK, kg)

def scene_volt(cx, t, T):
    header(cx, SUBJ, TITLE, "Напрежението се разпределя")
    if t < T["e2"][0] - 0.2:
        circuit(cx, t, 1, 0.9, 0.5, 0, 0, 0, 110, "")
        kb = ap(t, W(T, "e1", "батерията"))
        if kb > 0:
            wire(cx, [(BX - 65, Y1), (BX - 65, Y1 + 80), (BX - 26, Y1 + 80)], kb, VIOLET, 3); wire(cx, [(BX + 65, Y1), (BX + 65, Y1 + 80), (BX + 26, Y1 + 80)], kb, VIOLET, 3)
            meter(cx, BX, Y1 + 80, kb, "V", "", VIOLET)
            cx.new_path(); cx.set_source_rgba(0.12, 0.14, 0.12, kb); rrect(cx, BX + 110, Y1 + 62, 100, 38, 8); cx.fill(); text(cx, "6 V", BX + 160, Y1 + 90, 24, (0.45, 1, 0.45), kb, "c")
        vmeter_over(cx, L1X - 60, L1X + 60, Y0, ap(t, W(T, "e1", "на първата")), "4 V")
        vmeter_over(cx, L2X - 60, L2X + 60, Y0, ap(t, W(T, "e1", "на втората")), "2 V")
        kk = ap(t, W(T, "e1", "четири плюс"))
        if kk > 0:
            eq(cx, [("4 V", {"blink": W(T, "e1", "четири плюс")}), ("+", {}), ("2 V", {"blink": W(T, "e1", "плюс две")}), ("=", {}), ("6 V", {"blink": W(T, "e1", "прави")})], 640, 690, 34, t)
        return
    defbox(cx, "При последователно свързване общото напрежение се разпределя между консуматорите.", 140, ap(t, W(T, "e2", "запиши")), C_SER, 28)
    kf = ap(t, W(T, "e2", "главна"))
    eq(cx, [("U", {"a": kf}), ("=", {"a": kf}), ("U₁", {"a": ap(t, W(T, "e2", "у едно"))}), ("+", {"a": ap(t, W(T, "e2", "плюс"))}), ("U₂", {"a": ap(t, W(T, "e2", "у две"))})], 640, 400, 80, t)
    ctext(cx, "6 V = 4 V + 2 V", 640, 520, 34, MUTED, kf)

def scene_ex(cx, t, T):
    header(cx, SUBJ, TITLE, "Пример")
    k = ap(t, T["f1"][0])
    card(cx, 100, 140, 520, 470, AMP, k, 0.05); card(cx, 660, 140, 520, 470, BLUE, ap(t, T["f2"][0]), 0.05)
    lamp(cx, 360, 220, k, 0.8); text(cx, "Л1", 360, 290, 24, MUTED, k, "c")
    text(cx, "R₁ = 8 Ω", 360, 345, 32, INK, ap(t, W(T, "f1", "осем")), "c")
    text(cx, "U₁ = 4 V", 360, 395, 32, INK, ap(t, W(T, "f1", "четири волта")), "c")
    kc = ap(t, W(T, "f1", "токът е"))
    if kc > 0:
        x0, tw, _ = eq(cx, [("I", {"a": kc}), ("=", {"a": kc}), ("§4 V|8 Ω", {"a": kc, "blink": W(T, "f1", "разделени")})], 330, 490, 44, t)
        text(cx, "= 0,5 A", x0 + tw + 14, 505, 36, AMP, ap(t, W(T, "f1", "половин")))
    k2 = ap(t, T["f2"][0])
    lamp(cx, 920, 220, k2, 0.5); text(cx, "Л2", 920, 290, 24, MUTED, k2, "c")
    text(cx, "I = 0,5 A", 920, 345, 32, AMP, ap(t, W(T, "f2", "същият")), "c")
    text(cx, "U₂ = 2 V", 920, 395, 32, INK, ap(t, W(T, "f2", "два волта")), "c")
    kr = ap(t, W(T, "f2", "тогава"))
    if kr > 0:
        x0, tw, _ = eq(cx, [("R₂", {"a": kr}), ("=", {"a": kr}), ("§2 V|0,5 A", {"a": kr, "blink": W(T, "f2", "разделени")})], 870, 490, 44, t)
        text(cx, "= 4 Ω", x0 + tw + 14, 505, 36, BLUE, ap(t, W(T, "f2", "четири ома")))
    arrow(cx, 600, 345, 830, 345, ap(t, W(T, "f2", "същият")), AMP, 4)

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2); kw = ap(t, T["i2"][0])
    text(cx, "Някои мислят така:", 140, 175, 26, MUTED, k)
    lamp(cx, 450, 330, k, 0.9); lamp(cx, 830, 330, k, 0.9 if kw > 0.5 else 0.3)
    wire(cx, [(150, 330), (420, 330)], k); wire(cx, [(480, 330), (800, 330)], k); wire(cx, [(860, 330), (1130, 330)], k)
    if kw < 1:
        a = k * (1 - kw)
        cx.set_source_rgba(*AMP, a); cx.set_line_width(14); cx.move_to(200, 280); cx.line_to(380, 280); cx.stroke()
        cx.set_line_width(5); cx.move_to(520, 280); cx.line_to(760, 280); cx.stroke()
        text(cx, "много ток", 290, 260, 22, AMP, a, "c"); text(cx, "по-малко ток?", 640, 260, 22, AMP, a, "c")
    if kw > 0:
        ctext(cx, "Грешно!", 640, 470, 60, BAD, kw)
        for x in (290, 640, 980):
            cx.set_source_rgba(*OK, kw); cx.set_line_width(9); cx.move_to(x - 80, 280); cx.line_to(x + 80, 280); cx.stroke()
            text(cx, "0,5 A", x, 262, 22, OK, kw, "c")
        ctext(cx, "колкото влиза, толкова излиза", 640, 540, 30, OK, ap(t, W(T, "i2", "колкото")))
        ctext(cx, "изразходва се енергията, не токът", 640, 600, 30, INK, ap(t, W(T, "i2", "енергията")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    circuit(cx, t, ap(t, T["s1"][0]), 0.8, 0.4, 0, 0, 0, 110, "4,5 V" if t > W(T, "s1", "четири") else "")
    vmeter_over(cx, L1X - 60, L1X + 60, Y0, ap(t, W(T, "s1", "на първата")), "3 V")
    vmeter_over(cx, L2X - 60, L2X + 60, Y0, ap(t, W(T, "s1", "колко")), "?" if t < c1 else "1,5 V")
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1170, 620)
    ka = ap(t, T["s2"][0])
    if ka > 0: eq(cx, [("4,5 V − 3 V = 1,5 V", {"a": ka})], 640, 650, 38, t)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Пътят", "само един", C_SER, "пътят"), ("Токът", "един и същ навсякъде", AMP, "тече"),
                          ("Една изгори", "спират всички", BAD, "изгори"), ("Напрежението", "U = U₁ + U₂", VIOLET, "напрежение")])

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_dir), (["c1", "c2"], scene_one), (["d1"], scene_burn), (["e1", "e2"], scene_volt),
          (["f1", "f2"], scene_ex), (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
