# Филмче „Натриев хидроксид. Натриева основа“ (химия 7 кл., Булвест)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
# Формулите се показват само на екрана (гласът ги назовава с думи).
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
import chemdraw as cd
import art
from art import SKIN

SUBJ, TITLE = "Химия и опазване на околната среда · 7. клас", "Натриев хидроксид. Натриева основа"
at, W = make_sync(LINES)
GLASS = (0.80, 0.88, 0.95); WATER = (0.82, 0.92, 0.99)
VIOL = (0.55, 0.35, 0.70); LBLUE = (0.25, 0.40, 0.85); CRIM = (0.85, 0.10, 0.45); REDC = (0.88, 0.20, 0.20); UNIV = (0.40, 0.30, 0.80)
NA_C = (0.85, 0.55, 0.20); OH_C = (0.30, 0.55, 0.85)

def tube(cx, x, y, k, liquid=WATER, level=0.55, h=220, w=56, label=""):
    """епруветка, y = горният ръб"""
    if k <= 0: return
    cx.new_path(); cx.move_to(x - w / 2, y); cx.line_to(x - w / 2, y + h - w / 2); cx.arc_negative(x, y + h - w / 2, w / 2, math.pi, 0); cx.line_to(x + w / 2, y)
    cx.set_source_rgba(1, 1, 1, 0.6 * k); cx.fill_preserve()
    ly = y + h * (1 - level)
    cx.save(); cx.clip(); cx.set_source_rgba(*liquid, 0.9 * k); cx.rectangle(x - w, ly, 2 * w, h); cx.fill(); cx.restore()
    cx.new_path(); cx.move_to(x - w / 2, y); cx.line_to(x - w / 2, y + h - w / 2); cx.arc_negative(x, y + h - w / 2, w / 2, math.pi, 0); cx.line_to(x + w / 2, y)
    cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(3); cx.stroke()
    if label: ctext(cx, label, x, y + h + 40, 20, INK, k)

def beaker(cx, x, y, w, h, k, liquid=WATER, level=0.6):
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - w / 2, y + h * (1 - level), w, h * level); cx.set_source_rgba(*liquid, 0.9 * k); cx.fill()
    cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(3); cx.move_to(x - w / 2 - 8, y); cx.line_to(x - w / 2, y + 8); cx.line_to(x - w / 2, y + h); cx.line_to(x + w / 2, y + h); cx.line_to(x + w / 2, y); cx.stroke()

def granules(cx, x, y, k, n=26, spread=150, wet=0.0, seed=3):
    if k <= 0: return
    rnd = random.Random(seed)
    for i in range(n):
        gx = x + (rnd.random() - 0.5) * spread; gy = y + (rnd.random() - 0.5) * spread * 0.3; r = 8 + rnd.random() * 4
        cx.new_path(); cx.set_source_rgba(*mix((1, 1, 1), (0.86, 0.93, 0.98), wet), k); cx.arc(gx, gy, r, 0, 2 * math.pi); cx.fill_preserve()
        cx.set_source_rgba(*INK, 0.35 * k); cx.set_line_width(1.5); cx.stroke()
        if wet > 0:
            cx.new_path(); cx.set_source_rgba(0.5, 0.7, 0.95, 0.7 * wet * k); cx.arc(gx + r * 0.4, gy - r * 0.4, r * 0.3, 0, 2 * math.pi); cx.fill()

def dish(cx, x, y, w, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*GLASS, 0.7 * k); cx.save(); cx.translate(x, y); cx.scale(w / 2, 22); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def hazard(cx, x, y, s, k):
    """ромб с червен кант — знак за разяждащо вещество (схематично: капки върху ръка и плоскост)"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(math.pi / 4)
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, -s / 2, -s / 2, s, s, 6); cx.fill()
    cx.set_source_rgba(0.85, 0.10, 0.10, k); cx.set_line_width(s * 0.08); rrect(cx, -s / 2, -s / 2, s, s, 6); cx.stroke(); cx.restore()
    cx.set_source_rgba(*INK, k)
    for dx in (-0.18, 0.12):
        cx.new_path(); cx.arc(x + dx * s, y - 0.12 * s, 0.05 * s, 0, 2 * math.pi); cx.fill()
    cx.rectangle(x - 0.3 * s, y + 0.1 * s, 0.25 * s, 0.08 * s); cx.fill(); cx.rectangle(x + 0.05 * s, y + 0.1 * s, 0.25 * s, 0.08 * s); cx.fill()
    for dx in (-0.25, -0.08, 0.1, 0.25):
        cx.new_path(); cx.arc(x + dx * s, y + 0.25 * s, 0.025 * s, 0, 2 * math.pi); cx.fill()

def goggles(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.20, 0.45, 0.70, k); cx.set_line_width(5)
    for dx in (-0.22, 0.22): cx.new_path(); cx.arc(x + dx * s, y, 0.18 * s, 0, 2 * math.pi); cx.stroke()
    cx.move_to(x - 0.04 * s, y); cx.line_to(x + 0.04 * s, y); cx.stroke()

def glove(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.30, 0.65, 0.45, k); rrect(cx, x - 0.25 * s, y - 0.1 * s, 0.5 * s, 0.5 * s, 0.1 * s); cx.fill()
    for i in range(4): rrect(cx, x - 0.24 * s + i * 0.125 * s, y - 0.45 * s, 0.1 * s, 0.4 * s, 0.05 * s); cx.fill()

def soap(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.95, 0.80, 0.85, k); rrect(cx, x - 0.45 * s, y - 0.2 * s, 0.9 * s, 0.4 * s, 0.15 * s); cx.fill()
    for i, (dx, dy, r) in enumerate(((0.3, -0.35, 0.1), (0.45, -0.5, 0.07), (0.15, -0.55, 0.06))):
        cx.new_path(); cx.set_source_rgba(0.70, 0.80, 0.95, k); cx.set_line_width(2); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); cx.stroke()

def bottle(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.95, 0.70, 0.20, k); rrect(cx, x - 0.25 * s, y - 0.35 * s, 0.5 * s, 0.75 * s, 0.08 * s); cx.fill()
    cx.set_source_rgba(0.85, 0.20, 0.20, k); rrect(cx, x - 0.1 * s, y - 0.5 * s, 0.2 * s, 0.17 * s, 4); cx.fill()
    hazard(cx, x, y + 0.05 * s, 0.28 * s, k)

def factory(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.55, 0.57, 0.62, k)
    cx.move_to(x - 0.5 * s, y + 0.3 * s); cx.line_to(x - 0.5 * s, y - 0.1 * s); cx.line_to(x - 0.2 * s, y + 0.05 * s); cx.line_to(x - 0.2 * s, y - 0.1 * s); cx.line_to(x + 0.1 * s, y + 0.05 * s); cx.line_to(x + 0.1 * s, y - 0.5 * s)
    cx.line_to(x + 0.25 * s, y - 0.5 * s); cx.line_to(x + 0.25 * s, y - 0.1 * s); cx.line_to(x + 0.5 * s, y - 0.1 * s); cx.line_to(x + 0.5 * s, y + 0.3 * s); cx.close_path(); cx.fill()

def ion(cx, x, y, r, col, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    ctext(cx, s, x, y + r * 0.3, r * 0.8, WHITE, k)

def drop(cx, x, y, s, k, col=(0.75, 0.85, 0.95)):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.move_to(x, y - 0.5 * s); cx.curve_to(x + 0.4 * s, y, x + 0.35 * s, y + 0.4 * s, x, y + 0.4 * s); cx.curve_to(x - 0.35 * s, y + 0.4 * s, x - 0.4 * s, y, x, y - 0.5 * s); cx.fill()

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    kn = ap(t, W(T, "a0", "предишния"))
    if kn > 0:
        cx.new_path(); rrect(cx, 60, 125, 400, 300, 20); cx.set_source_rgba(1, 1, 1, 0.85 * kn); cx.fill()
        cd.sodium_in_water(cx, 260, 200, 230, 180, kn, t)
        text(cx, "Na + вода", 260, 162, 26, INK, kn, "c")
        ctext(cx, "2Na + 2H₂O → 2NaOH + H₂↑", 260, 412, 22, INK, ap(t, W(T, "a0", "реагираше")))
    kh = ap(t, W(T, "a0", "натриев хидроксид"))
    if kh > 0:
        eqs = "2Na + 2H₂O → 2NaOH + H₂↑"; x0 = 260 - text_w(cx, eqs, 22) / 2 + text_w(cx, "2Na + 2H₂O → ", 22); wn = text_w(cx, "2NaOH", 22)
        cx.new_path(); rrect(cx, x0 - 6, 388, wn + 12, 34, 10); cx.set_source_rgba(*BAD, kh); cx.set_line_width(4); cx.stroke()
        text(cx, "NaOH", 760, 210, 64, INK, kh, "c"); text(cx, "натриев хидроксид", 760, 255, 26, MUTED, kh, "c")
        arrow(cx, x0 + wn / 2 + 20, 386, 640, 225, ap(t, W(T, "a0", "натриев хидроксид"), 0.8), BAD, 4)
    items = [("сапун", "сапун"), ("канали", "препарат за канали"), ("заводи", "заводи")]
    for i, (w, lab) in enumerate(items):
        kk = ap(t, W(T, "a0", w)); x0 = 500 + i * 255; y0 = 300
        if kk <= 0: continue
        cx.new_path(); rrect(cx, x0, y0, 235, 230, 18); cx.set_source_rgba(1, 1, 1, 0.92 * kk); cx.fill_preserve(); cx.set_source_rgba(*LINE, kk); cx.set_line_width(3); cx.stroke()
        if i == 0: cd.soap2(cx, x0 + 117, y0 + 150, 1.2, kk, t)
        elif i == 1: cd.drain(cx, x0 + 117, y0 + 145, 0.95, kk, t, ap(t, W(T, "a0", "канали") + 0.3, 2.5))
        else: cd.factory2(cx, x0 + 117, y0 + 160, 1.0, kk, t)
        text(cx, lab, x0 + 117, y0 + 215, 20, INK, kk, "c")
    tp = [("какво е", "какво е"), ("защо внимателно", "внимателно"), ("как да го разпознаем", "разпознаем")]
    for i, (lab, w) in enumerate(tp):
        kk = ap(t, W(T, "a0", w)); x = 110 + i * 390; y = 640
        if kk <= 0: continue
        if i == 0: cd.magnifier(cx, x, y - 12, 44, kk)
        elif i == 1:
            for dx in (-10, 10): cx.new_path(); cx.arc(x + dx, y - 12, 9, 0, 2 * math.pi); cx.set_source_rgba(0.15, 0.40, 0.70, kk); cx.set_line_width(4); cx.stroke()
        else: tube(cx, x, y - 40, kk, CRIM, 0.5, 50, 18)
        text(cx, lab, x + 30, y - 2, 26, INK, kk)

def scene_props(cx, t, T):
    header(cx, SUBJ, TITLE, "Свойства")
    if t < T["b3"][0] - 0.2:
        k = ap(t, T["b1"][0]); wet = ap(t, W(T, "b2", "овлажняват"), 2.5)
        lid = 1 - ap(t, T["b1"][0] + 0.4, 0.6) + ap(t, W(T, "b2", "плътно"), 1.0)
        cd.jar(cx, 210, 230, 170, 220, k, min(1, max(0, lid)), "сода каустик")
        text(cx, "NaOH", 210, 520, 40, INK, k, "c")
        ctext(cx, "„сода каустик“", 210, 565, 26, ACCENT, ap(t, W(T, "b1", "сода")))
        # гранули и люспи на стъкълце
        kg = ap(t, W(T, "b1", "гранули"))
        dish(cx, 620, 470, 360, kg); granules(cx, 580, 452, kg, 24, 200, wet)
        kl = ap(t, W(T, "b1", "люспи"))
        rnd = random.Random(8)
        for i in range(7):
            x = 700 + rnd.random() * 70; y = 445 + rnd.random() * 18
            cx.save(); cx.translate(x, y); cx.rotate(rnd.random() * 3); cx.new_path(); cx.move_to(-12, -4); cx.line_to(10, -7); cx.line_to(13, 5); cx.line_to(-9, 7); cx.close_path()
            cx.set_source_rgba(*mix((1, 1, 1), (0.86, 0.93, 0.98), wet), kl); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.35 * kl); cx.set_line_width(1.5); cx.stroke(); cx.restore()
        text(cx, "бяло кристално вещество", 620, 540, 24, INK, ap(t, W(T, "b1", "бяло")), "c")
        text(cx, "гранули", 560, 575, 20, MUTED, kg, "c"); text(cx, "люспи", 735, 575, 20, MUTED, kl, "c")
        cd.cloud(cx, 620, 200, 130, ap(t, W(T, "b2", "въздуха") - 1.5), t, wet)
        text(cx, "влага от въздуха", 620, 150, 22, BLUE, ap(t, W(T, "b2", "влагата")), "c")
        kh = ap(t, W(T, "b2", "хигроскопично"))
        if kh > 0:
            sc = lerp(1.6, 1, ease(kh)); cx.save(); cx.translate(1020, 330); cx.rotate(-0.12); cx.scale(sc, sc)
            cx.new_path(); rrect(cx, -170, -38, 340, 76, 12); cx.set_source_rgba(*VIOLET, 0.1 * kh); cx.fill_preserve(); cx.set_source_rgba(*VIOLET, kh); cx.set_line_width(5); cx.stroke()
            text(cx, "ХИГРОСКОПИЧНО", 0, 12, 34, VIOLET, kh, "c"); cx.restore()
            text(cx, "поема влагата от въздуха", 1020, 410, 22, MUTED, kh, "c")
        kj = ap(t, W(T, "b2", "плътно"))
        if kj > 0: text(cx, "→ плътно затворен съд", 1020, 470, 26, INK, kj, "c"); check(cx, 1020, 520, 20, kj)
        return
    k = ap(t, T["b3"][0]); diss = ap(t, W(T, "b3", "разтваря"), 2.0)
    tube(cx, 420, 200, k, WATER, 0.6, 330, 110)
    rnd = random.Random(9)
    for i in range(8):
        gx = 395 + rnd.random() * 50; gy = lerp(160, 470, min(1, diss * 1.6)) + rnd.random() * 20
        r = 9 * (1 - ease(max(0.0, diss * 1.6 - 0.6)))
        if r > 0.5: cx.new_path(); cx.arc(gx, gy, r, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.35 * k); cx.set_line_width(1.5); cx.stroke()
    kh = ap(t, W(T, "b3", "затопля"))
    cd.thermometer(cx, 600, 230, 260, k, lerp(0.3, 0.85, ease(ap(t, W(T, "b3", "затопля"), 2.0))))
    cd.heat(cx, 420, 190, kh, t, 3, 28)
    text(cx, "разтваря се много добре", 690, 300, 28, INK, ap(t, W(T, "b3", "разтваря")))
    text(cx, "разтворът се затопля", 690, 360, 32, BAD, kh)
    kt = ap(t, W(T, "b3", "пипнеш"))
    if kt > 0:
        # ръка докосва епруветката
        hx = lerp(330, 360, ease(kt))
        for lw, c in ((30, INK), (25, SKIN)): cx.new_path(); cx.move_to(200, 470); cx.line_to(hx, 430); cx.set_source_rgba(*c, kt); cx.set_line_width(lw); cx.set_line_cap(1); cx.stroke()
        for j in range(4): cx.new_path(); cx.move_to(hx, 430 - 10 + j * 7); cx.line_to(hx + 18, 430 - 14 + j * 7); cx.set_source_rgba(*SKIN, kt); cx.set_line_width(8); cx.stroke()
        text(cx, "топло!", 690, 440, 40, (0.88, 0.40, 0.10), ap(t, W(T, "b3", "топла")))

def scene_base(cx, t, T):
    header(cx, SUBJ, TITLE, "Натриева основа")
    k = ap(t, T["c1"][0])
    cd.beaker2(cx, 210, 210, 220, 260, k, WATER, 0.6)
    cx.new_path(); rrect(cx, 130, 330, 160, 50, 8); cx.set_source_rgba(1, 1, 1, 0.9 * k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
    text(cx, "NaOH + вода", 210, 362, 20, INK, k, "c")
    ctext(cx, "= натриева основа", 210, 525, 30, BLUE, ap(t, W(T, "c1", "основа")))
    kr = ap(t, W(T, "c1", "разяжда"))
    text(cx, "разяжда:", 400, 200, 30, BAD, kr)
    for i, (w, lab) in enumerate((("кожата", "кожата"), ("тъканите", "тъканите"), ("хартията", "хартията"))):
        kk = ap(t, W(T, "c1", w)); x = 470 + i * 170; y = 300
        if kk <= 0: continue
        if i == 0:
            cx.new_path(); cx.move_to(x - 50, y + 40); cx.curve_to(x - 50, y - 30, x + 40, y - 30, x + 50, y + 40); cx.close_path(); cx.set_source_rgba(*SKIN, kk); cx.fill_preserve(); cx.set_source_rgba(*INK, kk); cx.set_line_width(2); cx.stroke()
            hole = ap(t, W(T, "c1", w) + 0.5, 1.0); cx.new_path(); cx.arc(x, y + 8, 14 * hole, 0, 2 * math.pi); cx.set_source_rgba(0.85, 0.30, 0.25, 0.7 * kk); cx.fill()
        else: cd.sheet(cx, x, y, 120, 110, kk, ap(t, W(T, "c1", w) + 0.5, 1.0), cloth=(i == 1))
        f = min(1, max(0, (t - W(T, "c1", w) + 0.6) / 0.6)); cd.drop(cx, x, lerp(y - 110, y, f), 30, kk * (1 - f) if f < 1 else 0, (0.75, 0.88, 0.98))
        text(cx, lab, x, y + 82, 22, INK, kk, "c")
    ks = ap(t, W(T, "c1", "знак"))
    if ks > 0:
        sc = lerp(1.5, 1, ease(ks)); cx.save(); cx.translate(510, 530); cx.scale(sc, sc); hazard(cx, 0, 0, 120, ks); cx.restore()
        text(cx, "разяждащо", 510, 640, 22, BAD, ks, "c")
    kg = ap(t, W(T, "c1", "очила")); kgl = ap(t, W(T, "c1", "ръкавици"))
    kl = ap(t, W(T, "c1", "лабораторията"))
    cd.labkid(cx, 960, 640, 0.95, kl, kg, kgl, "smile", {"r": dict(hand=(60, -60)), "l": dict(hand=(-60, -60))})
    text(cx, "очила", 1110, 450, 24, (0.15, 0.40, 0.70), kg); text(cx, "ръкавици", 1110, 490, 24, (0.20, 0.55, 0.35), kgl)

IND = [("лакмус", VIOL, LBLUE, "виолетов → син", "лакмус"), ("фенолфталеин", (0.95, 0.96, 0.98), CRIM, "безцветен → малиновочервен", "фенолфталеин"), ("универсален", (0.95, 0.85, 0.40), UNIV, "→ синьо-виолетов", "универсалният")]
def scene_ions(cx, t, T):
    header(cx, SUBJ, TITLE, "Йони и индикатори")
    if t < T["d2"][0] - 0.2:
        k = ap(t, T["d1"][0]); sp = ease(ap(t, W(T, "d1", "разпада"), 1.5))
        cd.beaker2(cx, 360, 190, 480, 420, k, WATER, 0.8)
        rnd = random.Random(2)
        for i in range(6):
            bx = 180 + (i % 3) * 170 + rnd.random() * 30; by = 330 + (i // 3) * 140 + rnd.random() * 30
            a = rnd.random() * 6.28; d = 50 * sp + 6 * math.sin(t * 2 + i) * sp
            nx, ny = bx - 24 - d * math.cos(a), by - d * math.sin(a); ox, oy = bx + 24 + d * math.cos(a), by + d * math.sin(a)
            ion(cx, nx, ny, 24, NA_C, "Na⁺", k); ion(cx, ox, oy, 24, OH_C, "OH⁻", k)
        ctext(cx, "NaOH → Na⁺ + OH⁻", 940, 300, 42, INK, ap(t, W(T, "d1", "разпада")))
        ion(cx, 770, 390, 22, NA_C, "Na⁺", ap(t, W(T, "d1", "положителен"))); text(cx, "положителен натриев йон", 805, 398, 22, NA_C, ap(t, W(T, "d1", "положителен")))
        ion(cx, 770, 445, 22, OH_C, "OH⁻", ap(t, W(T, "d1", "отрицателен"))); text(cx, "отрицателен хидроксиден йон", 805, 453, 22, OH_C, ap(t, W(T, "d1", "отрицателен")))
        kdis = ap(t, W(T, "d1", "дисоциация"))
        if kdis > 0:
            sc = lerp(1.5, 1, ease(kdis)); cx.save(); cx.translate(940, 560); cx.scale(sc, sc); ctext(cx, "дисоциация", 0, 0, 46, VIOLET, kdis); cx.restore()
        return
    ctext(cx, "OH⁻ променят цвета на индикаторите", 640, 165, 30, OH_C, ap(t, T["d2"][0]))
    for i, (name, c0, c1, s, w) in enumerate(IND):
        tw = W(T, "d2", w); kk = ap(t, tw); ch = ap(t, tw + 1.1, 1.0)
        x = 260 + i * 380
        # OH⁻ доплуват в епруветката
        for j in range(4):
            f = min(1, max(0, (t - tw - 0.2 - j * 0.15) / 1.0))
            if 0 < f:
                e = ease(f); px = lerp(x - 110 - j * 18, x - 15 + (j % 2) * 30, e); py = lerp(210, 400 + j * 20, e) - 60 * math.sin(e * math.pi)
                ion(cx, px, py, 13, OH_C, "", kk * (1 - 0.5 * f))
        tube(cx, x, 230, kk, mix(c0, c1, ch), 0.55, 260, 80)
        df = min(1, max(0, (t - tw - 0.4) / 0.7))
        cd.dropper(cx, x + 4, 205, 1.0, kk * (1 - ap(t, tw + 2.0, 0.4)), c0)
        if 0 < df < 1: cd.drop(cx, x + 4, lerp(215, 340, df), 16, kk, c0)
        ctext(cx, name, x, 545, 26, INK, kk); ctext(cx, s, x, 580, 22, mix(INK, c1, 0.6), ch * kk)
    ko = ap(t, W(T, "d2", "основна"))
    if ko > 0:
        cx.new_path(); rrect(cx, 440, 615, 400, 56, 14); cx.set_source_rgba(*UNIV, 0.12 * ko); cx.fill()
        ctext(cx, "основна среда", 640, 655, 32, UNIV, ko)

def scene_react(cx, t, T):
    header(cx, SUBJ, TITLE, "Реакции")
    if t < T["e2"][0] - 0.2:
        k = ap(t, T["e1"][0]); pk = ap(t, W(T, "e1", "малинова")); fade_c = ap(t, W(T, "e1", "изчезва"), 0.6)
        col = mix(mix(WATER, CRIM, pk), WATER, fade_c)
        tube(cx, 260, 230, k, col, 0.5 + 0.15 * ap(t, W(T, "e1", "добавяме"), 3), 300, 100)
        kd = ap(t, W(T, "e1", "добавяме")) * (1 - ap(t, W(T, "e1", "изчезва") + 0.5, 0.5))
        cd.dropper(cx, 262, 215, 0.85, kd, (0.95, 0.95, 0.98), "HCl")
        if kd > 0:
            f = (t * 1.1) % 1; cd.drop(cx, 262, lerp(215, 380, f), 18, kd * (1 - f), (0.85, 0.90, 0.98))
            text(cx, "капка по капка", 260, 175, 20, MUTED, kd, "c") if False else None
        ctext(cx, "+ фенолфталеин", 260, 590, 22, CRIM, pk)
        kz = ap(t, W(T, "e1", "изведнъж"))
        if kz > 0 and fade_c > 0:
            ctext(cx, "!", 360, 300, 70, ACCENT, kz * (1 - ap(t, W(T, "e1", "изведнъж") + 1.5, 0.4)))
        # поглед „отвътре“
        ke = ap(t, W(T, "e1", "неутрализирали"))
        if ke > 0:
            cx.new_path(); rrect(cx, 450, 140, 780, 470, 22); cx.set_source_rgba(1, 1, 1, 0.9 * ke); cx.fill()
            f = ease(ap(t, W(T, "e1", "неутрализирали") + 0.3, 1.6))
            # Na⁺ + Cl⁻ → сол ; H⁺ + OH⁻ → вода
            ion(cx, lerp(520, 640, f), 260, 28, NA_C, "Na⁺", ke); ion(cx, lerp(800, 690, f), 260, 28, (0.35, 0.70, 0.35), "Cl⁻", ke)
            ion(cx, lerp(520, 640, f), 420, 24, (0.90, 0.35, 0.30), "H⁺", ke); ion(cx, lerp(800, 690, f), 420, 28, OH_C, "OH⁻", ke)
            kp = ap(t, W(T, "e1", "натриев хлорид"))
            arrow(cx, 760, 260, 880, 260, kp, INK, 3); cd.salt_cube(cx, 960, 265, 36, kp); text(cx, "NaCl", 1040, 272, 28, INK, kp)
            cd.shaker(cx, 1150, 300, 70, ap(t, W(T, "e1", "готварска"))); text(cx, "готварска сол", 1100, 330, 20, MUTED, ap(t, W(T, "e1", "готварска")), "c")
            kw = ap(t, W(T, "e1", "и вода"))
            arrow(cx, 760, 420, 880, 420, kw, INK, 3); cd.drop(cx, 960, 425, 70, kw); text(cx, "H₂O", 1040, 432, 28, INK, kw)
            ctext(cx, "NaOH + HCl → NaCl + H₂O", 840, 560, 34, INK, ke)
        return
    if t < T["e3"][0] - 0.2:
        kz = ap(t, W(T, "e2", "запиши"))
        if kz > 0:
            cx.new_path(); rrect(cx, 130, 130, 1020, 90, 18); cx.set_source_rgba(1, 1, 1, kz); cx.fill_preserve(); cx.set_source_rgba(*OK, kz); cx.set_line_width(4); cx.stroke()
            text(cx, "НЕУТРАЛИЗАЦИЯ", 640, 170, 34, OK, ap(t, W(T, "e2", "неутрализация")), "c")
            text(cx, "основа + киселина → сол + вода", 640, 206, 24, INK, kz, "c")
        tilt = lerp(-1, 0, ease(ap(t, W(T, "e2", "получават"), 1.2)))
        cd.balance(cx, 640, 300, 190, ap(t, W(T, "e2", "основа")), tilt, "основа", (0.80, 0.85, 1.0), "киселина", (1.0, 0.82, 0.80))
        kr = ap(t, W(T, "e2", "сол"))
        cd.salt_cube(cx, 560, 640, 28, kr); text(cx, "сол", 610, 650, 28, INK, kr)
        cd.drop(cx, 720, 640, 56, ap(t, W(T, "e2", "вода"))); text(cx, "вода", 760, 650, 28, INK, ap(t, W(T, "e2", "вода")))
        return
    k = ap(t, T["e3"][0])
    ctext(cx, "2NaOH + CO₂ → Na₂CO₃ + H₂O", 640, 170, 34, INK, ap(t, W(T, "e3", "получават")))
    crust = ap(t, W(T, "e3", "карбонат"), 2.0)
    cd.beaker2(cx, 360, 330, 240, 240, k, WATER, 0.6, crust)
    text(cx, "отворен съд", 360, 610, 24, BAD, k, "c")
    cd.beaker2(cx, 900, 330, 240, 240, k, WATER, 0.6)
    cx.new_path(); rrect(cx, 770, 312, 260, 20, 6); cx.set_source_rgba(0.40, 0.30, 0.22, k); cx.fill()
    text(cx, "затворен съд", 900, 610, 24, OK, k, "c")
    kc = ap(t, W(T, "e3", "въглеродния"))
    for i in range(6):
        f = ((t - W(T, "e3", "въглеродния")) * 0.35 + i / 6) % 1
        if kc <= 0: break
        if i % 2 == 0:
            cd.co2(cx, 300 + i * 25 + 20 * math.sin(t + i), lerp(220, 440, f), 9, kc * min(1, (1 - f) * 4))
        else:
            yy = lerp(220, 300, f * 2) if f < 0.5 else lerp(300, 220, (f - 0.5) * 2)
            cd.co2(cx, 850 + i * 20 + 15 * math.sin(t + i), yy, 9, kc)
    kn = ap(t, W(T, "e3", "карбонат"))
    if kn > 0: text(cx, "Na₂CO₃ — бяла коричка", 360, 300, 20, INK, kn, "c")
    check(cx, 1060, 300, 22, ap(t, W(T, "e3", "затворен")))
    text(cx, "CO₂ от въздуха", 640, 250, 22, MUTED, kc, "c")

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, at(T, "i1", 0.3)); kw = ap(t, T["i2"][0])
    cd.labkid(cx, 170, 640, 0.95, k, 0, 0, "smile" if kw <= 0 else "open", {"r": dict(hand=(90, -70))})
    cd.notebook(cx, 520, 300, 460, 220, k, "В основа лакмусът става червен.", ap(t, T["i2"][0], 0.8))
    ctext(cx, "Грешно!", 520, 460, 56, BAD, kw)
    ka = ap(t, W(T, "i2", "киселина")); kb = ap(t, W(T, "i2", "в основа"))
    tube(cx, 880, 180, ka, REDC, 0.55, 260, 70); ctext(cx, "киселина", 880, 490, 24, REDC, ka); ctext(cx, "червен", 880, 520, 20, REDC, ka)
    tube(cx, 1100, 180, kb, LBLUE, 0.55, 260, 70); ctext(cx, "основа", 1100, 490, 24, LBLUE, kb); ctext(cx, "син", 1100, 520, 20, LBLUE, kb)
    kz = ap(t, W(T, "i2", "запомни"))
    cd.bulb(cx, 170, 395, 60, kz, t)
    if kz > 0:
        cx.new_path(); rrect(cx, 700, 580, 520, 70, 16); cx.set_source_rgba(*LBLUE, 0.12 * kz); cx.fill()
        ctext(cx, "основа → син лакмус", 960, 628, 32, LBLUE, kz)

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    k = ap(t, W(T, "s1", "епруветка"))
    ans = ap(t, W(T, "s2", "малиновочервен")); clear = ap(t, W(T, "s2", "обезцветява"), 1.0)
    col = mix(mix((0.93, 0.93, 0.95), CRIM, ans), WATER, clear)
    tube(cx, 330, 200, k, col, 0.55, 320, 100)
    cd.dropper(cx, 332, 190, 0.8, ap(t, W(T, "s2", "солната")) * (1 - ap(t, W(T, "s2", "сол и вода"), 0.4)), (0.95, 0.95, 0.98), "HCl")
    ctext(cx, "натриева основа + фенолфталеин", 330, 590, 22, INK, k)
    cd.labkid(cx, 1120, 615, 0.9, ap(t, 0.3), 1, 0, "think" if ans <= 0 else "open", {"r": dict(hand=(8, -128))} if ans <= 0 else None)
    text(cx, "1. Какъв е цветът?", 520, 260, 30, INK, ap(t, W(T, "s1", "цветът")))
    text(cx, "2. А ако добавим солна киселина?", 520, 320, 30, INK, ap(t, W(T, "s1", "добавим")))
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1150, 200)
    text(cx, "1. малиновочервен", 520, 420, 30, CRIM, ans)
    text(cx, "2. обезцветява се — неутрализация", 520, 480, 30, OK, clear)
    ks = ap(t, W(T, "s2", "сол"))
    cd.salt_cube(cx, 560, 560, 24, ks); text(cx, "сол", 600, 570, 26, INK, ks)
    cd.drop(cx, 700, 562, 46, ks); text(cx, "вода", 730, 570, 26, INK, ks)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("NaOH", "бяло, хигроскопично", INK, "бяло"), ("Натриева основа", "разяжда — очила и ръкавици", BAD, "разяжда"),
            ("Индикатори", "лакмус → син, фенолфталеин → малинов", LBLUE, "лакмуса"), ("С киселина", "сол + вода", OK, "киселина")]
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, "x1", w)); y = 140 + i * 110; h = 96; cy = y + h / 2
        cx.new_path(); cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 260, y, 900, h, 16); cx.fill()
        if i == 0: granules(cx, 175, cy + 10, kk, 10, 80, 0, 3)
        elif i == 1: hazard(cx, 175, cy, 62, kk)
        elif i == 2: tube(cx, 155, y + 8, kk, LBLUE, 0.55, 84, 26); tube(cx, 200, y + 8, kk, CRIM, 0.55, 84, 26)
        else: cd.salt_cube(cx, 155, cy, 20, kk); cd.drop(cx, 205, cy + 4, 40, kk)
        text(cx, a, 290, cy + 10, 28, col, kk); text(cx, b, 1130, cy + 9, 24, INK, kk, "r")
    ctext(cx, "Сега е твой ред!", 640, 640, 56, VIOLET, ap(t, W(T, "x1", "сега")))

SCENES = [(["a0"], scene_overture), (["b1", "b2", "b3"], scene_props), (["c1"], scene_base), (["d1", "d2"], scene_ions), (["e1", "e2", "e3"], scene_react),
          (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
