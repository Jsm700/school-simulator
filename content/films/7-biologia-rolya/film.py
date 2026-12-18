# Филмче „Роля на растенията в природата и значението им за човека“ (биология 7 кл., Клет, урок 23)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
# рисунките на растения от „Едносемеделни“ (ear, corn_plant, tulip, daisy, sunflower, leaf, stem, ell, fill …)
_src = open(os.path.join(HERE, "..", "7-biologia-ednosemedelni", "film.py")).read().split("# ---------- 1. Един семедел")[0]
_src = "\n".join(l for l in _src.splitlines() if not l.startswith(("from lines", "HERE", "SUBJ", "import", "sys.path", "def at(", "def ap(")))
exec(_src)
from film_common import card, ap   # общите имат предимство

SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Роля на растенията"
at, W = make_sync(LINES)
C_WILD, C_CULT = (0.30, 0.56, 0.16), (0.85, 0.50, 0.10)
O2C, CO2C = (0.25, 0.55, 0.95), (0.45, 0.45, 0.50)

# ---------- допълнителни рисунки ----------
def conifer(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*BROWN, k); cx.rectangle(x - 0.06 * s, y + 0.25 * s, 0.12 * s, 0.25 * s); cx.fill()
    for i in range(3):
        w = 0.45 - i * 0.1; yy = y + 0.3 * s - i * 0.25 * s
        cx.new_path(); cx.set_source_rgba(*DGREEN, k); cx.move_to(x - w * s, yy); cx.line_to(x, yy - 0.45 * s); cx.line_to(x + w * s, yy); cx.close_path(); cx.fill()

def deciduous(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*BROWN, k); cx.rectangle(x - 0.07 * s, y + 0.1 * s, 0.14 * s, 0.4 * s); cx.fill()
    for dx, dy, r in ((0, -0.1, 0.32), (-0.25, 0.05, 0.24), (0.25, 0.05, 0.24), (0, -0.35, 0.22)):
        cx.new_path(); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); fill(cx, GREEN, k)

def sun(cx, x, y, s, k, t=0.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.98, 0.78, 0.15, k); cx.arc(x, y, 0.25 * s, 0, 2 * math.pi); cx.fill(); cx.set_line_width(0.05 * s)
    for i in range(10):
        a = i * math.pi / 5 + t * 0.3
        cx.move_to(x + 0.33 * s * math.cos(a), y + 0.33 * s * math.sin(a)); cx.line_to(x + 0.48 * s * math.cos(a), y + 0.48 * s * math.sin(a)); cx.stroke()

def bread(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); ell(cx, x, y, 0.48 * s, 0.26 * s); fill(cx, (0.82, 0.58, 0.28), k)
    cx.set_source_rgba(0.95, 0.82, 0.58, k); cx.set_line_width(0.04 * s)
    for dx in (-0.2, 0, 0.2): cx.move_to(x + dx * s - 0.06 * s, y - 0.12 * s); cx.line_to(x + dx * s + 0.06 * s, y + 0.0 * s); cx.stroke()

def cup(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); cx.move_to(x - 0.3 * s, y - 0.2 * s); cx.line_to(x + 0.3 * s, y - 0.2 * s); cx.line_to(x + 0.22 * s, y + 0.3 * s); cx.line_to(x - 0.22 * s, y + 0.3 * s); cx.close_path(); cx.fill_preserve()
    cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()
    cx.set_source_rgba(0.75, 0.50, 0.15, k); cx.rectangle(x - 0.27 * s, y - 0.17 * s, 0.54 * s, 0.08 * s); cx.fill()
    cx.new_path(); cx.set_source_rgba(*INK, 0.5 * k); cx.arc(x + 0.33 * s, y, 0.1 * s, -1.4, 1.4); cx.stroke()

def shirt(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.35, 0.55, 0.85, k)
    cx.move_to(x - 0.15 * s, y - 0.4 * s); cx.line_to(x - 0.45 * s, y - 0.25 * s); cx.line_to(x - 0.35 * s, y - 0.05 * s); cx.line_to(x - 0.25 * s, y - 0.1 * s)
    cx.line_to(x - 0.25 * s, y + 0.4 * s); cx.line_to(x + 0.25 * s, y + 0.4 * s); cx.line_to(x + 0.25 * s, y - 0.1 * s); cx.line_to(x + 0.35 * s, y - 0.05 * s)
    cx.line_to(x + 0.45 * s, y - 0.25 * s); cx.line_to(x + 0.15 * s, y - 0.4 * s); cx.curve_to(x + 0.1 * s, y - 0.28 * s, x - 0.1 * s, y - 0.28 * s, x - 0.15 * s, y - 0.4 * s); cx.close_path(); cx.fill()

def book(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.85, 0.30, 0.25, k); rrect(cx, x - 0.32 * s, y - 0.42 * s, 0.64 * s, 0.84 * s, 6); cx.fill()
    cx.set_source_rgba(0.98, 0.96, 0.90, k); cx.rectangle(x - 0.26 * s, y - 0.36 * s, 0.52 * s, 0.72 * s); cx.fill()
    cx.set_source_rgba(*MUTED, k); cx.set_line_width(2)
    for i in range(5): cx.move_to(x - 0.2 * s, y - 0.25 * s + i * 0.12 * s); cx.line_to(x + 0.2 * s, y - 0.25 * s + i * 0.12 * s); cx.stroke()

def person(cx, x, y, s, k, col=(0.35, 0.45, 0.60)):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.95, 0.80, 0.65, k); cx.arc(x, y - 0.3 * s, 0.15 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); cx.move_to(x - 0.25 * s, y + 0.45 * s); cx.curve_to(x - 0.25 * s, y - 0.12 * s, x + 0.25 * s, y - 0.12 * s, x + 0.25 * s, y + 0.45 * s); cx.close_path(); cx.fill()

def cow(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.98, 0.98, 0.96, k); rrect(cx, x - 0.4 * s, y - 0.15 * s, 0.65 * s, 0.32 * s, 0.1 * s); cx.fill()
    cx.set_source_rgba(0.15, 0.15, 0.17, k); cx.arc(x - 0.15 * s, y - 0.02 * s, 0.09 * s, 0, 2 * math.pi); cx.fill()
    cx.set_line_width(0.06 * s)
    for dx in (-0.33, -0.2, 0.1, 0.2): cx.move_to(x + dx * s, y + 0.15 * s); cx.line_to(x + dx * s, y + 0.38 * s); cx.stroke()
    cx.set_source_rgba(0.98, 0.98, 0.96, k); rrect(cx, x + 0.2 * s, y - 0.3 * s, 0.25 * s, 0.2 * s, 0.07 * s); cx.fill()
    cx.set_source_rgba(0.3, 0.3, 0.3, k); cx.set_line_width(0.015 * s); rrect(cx, x - 0.4 * s, y - 0.15 * s, 0.65 * s, 0.32 * s, 0.1 * s); cx.stroke()

def grass(cx, x, y, s, k, n=7):
    if k <= 0: return
    cx.set_line_width(4); cx.set_line_cap(1)
    for i in range(n):
        dx = (i - n / 2) * 0.12 * s; h = (0.5 + 0.3 * ((i * 37) % 5) / 5) * s
        cx.new_path(); cx.set_source_rgba(*mix(GREEN, LGREEN, (i % 3) / 3), k); cx.move_to(x + dx, y); cx.curve_to(x + dx, y - h * 0.5, x + dx + 0.08 * s, y - h * 0.8, x + dx + 0.12 * s, y - h); cx.stroke()

def clover(cx, x, y, s, k):
    if k <= 0: return
    stem(cx, [(x, y + 0.4 * s), (x, y)], k, GREEN, 3)
    for a in (-0.6, 0.6, 1.57):
        cx.new_path(); cx.arc(x + 0.14 * s * math.cos(a + 3.14), y - 0.14 * s * math.sin(a), 0.11 * s, 0, 2 * math.pi); fill(cx, GREEN, k)
    cx.new_path(); cx.arc(x, y - 0.35 * s, 0.1 * s, 0, 2 * math.pi); fill(cx, (0.85, 0.45, 0.70), k)

def linden_leaf(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.move_to(x, y + 0.4 * s)
    cx.curve_to(x - 0.5 * s, y + 0.1 * s, x - 0.4 * s, y - 0.45 * s, x, y - 0.3 * s); cx.curve_to(x + 0.4 * s, y - 0.45 * s, x + 0.5 * s, y + 0.1 * s, x, y + 0.4 * s)
    fill(cx, GREEN, k); stem(cx, [(x, y + 0.4 * s), (x + 0.05 * s, y + 0.6 * s)], k, DGREEN, 3)

def log(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*BROWN, k); rrect(cx, x - 0.45 * s, y - 0.15 * s, 0.9 * s, 0.3 * s, 0.1 * s); cx.fill()
    cx.new_path(); ell(cx, x + 0.42 * s, y, 0.1 * s, 0.15 * s); fill(cx, (0.85, 0.70, 0.45), k)

def cotton(cx, x, y, s, k):
    if k <= 0: return
    stem(cx, [(x, y + 0.5 * s), (x, y + 0.05 * s)], k, BROWN, 4)
    for dx, dy in ((-0.12, -0.05), (0.12, -0.05), (0, -0.18), (0, 0.05)):
        cx.new_path(); cx.arc(x + dx * s, y + dy * s, 0.13 * s, 0, 2 * math.pi); fill(cx, (0.99, 0.99, 0.97), k)
    cx.set_source_rgba(*MUTED, 0.6 * k); cx.set_line_width(1.5); cx.arc(x, y - 0.05 * s, 0.25 * s, 0, 2 * math.pi); cx.stroke()

def flax(cx, x, y, s, k):
    if k <= 0: return
    stem(cx, [(x, y + 0.5 * s), (x, y - 0.1 * s)], k, GREEN, 3)
    for i in range(5):
        a = i * 2 * math.pi / 5
        cx.new_path(); ell(cx, x + 0.1 * s * math.cos(a), y - 0.2 * s + 0.1 * s * math.sin(a), 0.09 * s, 0.07 * s, a); fill(cx, (0.40, 0.55, 0.90), k)

def olive(cx, x, y, s, k):
    if k <= 0: return
    stem(cx, [(x - 0.4 * s, y + 0.2 * s), (x + 0.4 * s, y - 0.25 * s)], k, (0.40, 0.45, 0.25), 3)
    for f in (0.25, 0.5, 0.75): leaf(cx, x - 0.4 * s + 0.8 * s * f, y + 0.2 * s - 0.45 * s * f, 0.2 * s, -1.0 + (f - 0.5), k, (0.45, 0.55, 0.30))
    cx.new_path(); ell(cx, x, y + 0.12 * s, 0.08 * s, 0.11 * s); fill(cx, (0.30, 0.35, 0.15), k)
    cx.new_path(); ell(cx, x + 0.17 * s, y + 0.02 * s, 0.07 * s, 0.1 * s); fill(cx, (0.30, 0.35, 0.15), k)

def lavender(cx, x, y, s, k):
    if k <= 0: return
    for dx in (-0.12, 0, 0.12):
        stem(cx, [(x + dx * s, y + 0.5 * s), (x + dx * s * 1.4, y - 0.1 * s)], k, GREEN, 3)
        for j in range(6):
            cx.new_path(); ell(cx, x + dx * s * 1.4, y - 0.12 * s - j * 0.07 * s, 0.04 * s, 0.035 * s); fill(cx, (0.60, 0.45, 0.85), k)

def herb(cx, x, y, s, k):   # подправка — магданоз
    if k <= 0: return
    for a in (-0.5, 0, 0.5):
        stem(cx, [(x, y + 0.4 * s), (x + 0.3 * s * math.sin(a), y - 0.1 * s)], k, GREEN, 3)
        cx.new_path(); cx.arc(x + 0.3 * s * math.sin(a), y - 0.15 * s, 0.1 * s, 0, 2 * math.pi); fill(cx, GREEN, k)

def carrot(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.95, 0.55, 0.12, k); cx.move_to(x - 0.12 * s, y - 0.2 * s); cx.line_to(x + 0.12 * s, y - 0.2 * s); cx.line_to(x, y + 0.45 * s); cx.close_path(); cx.fill()
    for a in (-0.4, 0, 0.4): leaf(cx, x, y - 0.2 * s, 0.25 * s, -1.57 + a, k)

def nut(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); ell(cx, x, y, 0.22 * s, 0.26 * s); fill(cx, (0.70, 0.52, 0.30), k)
    cx.set_source_rgba(0.50, 0.35, 0.18, k); cx.set_line_width(2); cx.move_to(x, y - 0.26 * s); cx.line_to(x, y + 0.26 * s); cx.stroke()

def gas_arrow(cx, x0, y0, x1, y1, k, col, label):
    if k <= 0: return
    arrow(cx, x0, y0, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, k, col, 6)
    ctext(cx, label, (x0 + x1) / 2 + (30 if x1 > x0 else -30), (y0 + y1) / 2 - 16, 30, col, k)

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    items = [("хляб", bread, "хляб"), ("чай", cup, "чай"), ("тениска", shirt, "тениска"), ("хартия", book, "хартия")]
    for i, (lbl, fn, w) in enumerate(items):
        kk = ap(t, W(T, "a0", w)); x = 220 + i * 280
        fn(cx, x, 260, 120, kk); ctext(cx, lbl, x, 350, 24, INK, kk)
        kr = ap(t, W(T, "a0", "растения") + 0.2 * i)
        if kr > 0: arrow(cx, x, 380, lerp(x, 640, 0.7 * kr), lerp(380, 470, 0.7 * kr), kr, C_WILD, 4)
    kp = ap(t, W(T, "a0", "растения"))
    ear(cx, 600, 520, 0.6, kp); deciduous(cx, 700, 500, 120, kp)
    ctext(cx, "всичко идва от растенията", 640, 600, 28, C_WILD, kp)
    topics(cx, t, ["защо са нужни", "как ги използваме"], 670, [ap(t, W(T, "a0", "защо")), ap(t, W(T, "a0", "използва"))])

def scene_nature(cx, t, T):
    header(cx, SUBJ, TITLE, "Ролята в природата")
    if t < T["b2"][0] - 0.2:
        ks = ap(t, W(T, "b1", "слънчевата")); sun(cx, 200, 260, 160, ks, t)
        if ks > 0: arrow(cx, 280, 290, 400, 360, ks, (0.98, 0.78, 0.15), 5)
        kp = ap(t, T["b1"][0]); deciduous(cx, 500, 400, 200, kp)
        kf = ap(t, W(T, "b1", "хранителни")); ctext(cx, "хранителни вещества", 500, 560, 26, C_WILD, kf)
        ko = ap(t, W(T, "b1", "организми"))
        if ko > 0:
            arrow(cx, 640, 420, 760, 420, ko, INK, 4); cow(cx, 860, 420, 140, ko); arrow(cx, 950, 420, 1030, 420, ap(t, W(T, "b1", "ние")), INK, 4)
            person(cx, 1100, 410, 120, ap(t, W(T, "b1", "ние")))
            ctext(cx, "всички останали организми", 950, 520, 24, INK, ko)
        return
    if t < T["b3"][0] - 0.2:
        k = ap(t, T["b2"][0]); deciduous(cx, 640, 420, 260, k)
        gas_arrow(cx, 300, 300, 520, 380, ap(t, W(T, "b2", "въглеродния")), CO2C, "CO₂")
        ctext(cx, "въглероден диоксид", 330, 450, 24, CO2C, ap(t, W(T, "b2", "въглеродния")))
        gas_arrow(cx, 760, 380, 980, 300, ap(t, W(T, "b2", "кислород")), O2C, "O₂")
        ctext(cx, "кислород", 960, 450, 26, O2C, ap(t, W(T, "b2", "кислород")))
        person(cx, 1100, 560, 120, ap(t, W(T, "b2", "дишаме")))
        return
    # b3: гори
    kg = ap(t, W(T, "b3", "покриват"))
    if kg > 0:
        cx.new_path(); cx.set_source_rgba(0.88, 0.84, 0.72, kg); cx.arc(250, 380, 140, 0, 2 * math.pi); cx.fill()
        cx.new_path(); cx.set_source_rgba(*GREEN, kg); cx.move_to(250, 380); cx.arc(250, 380, 140, -math.pi / 2, -math.pi / 2 + 2 * math.pi / 3 * kg); cx.close_path(); cx.fill()
        ctext(cx, "≈ 1/3 от сушата — гори", 250, 570, 26, C_WILD, kg)
    kc = ap(t, W(T, "b3", "иглолистна")); kd = ap(t, W(T, "b3", "широколистна"))
    for x, fn, k, val, lbl, w in ((620, conifer, kc, 1.6, "иглолистна", "тон"), (930, deciduous, kd, 2.6, "широколистна", "два")):
        if k <= 0: continue
        for j in range(3): fn(cx, x - 60 + j * 60, 300, 80, k)
        ctext(cx, lbl, x, 390, 24, INK, k)
        kb = ap(t, W(T, "b3", w), 0.8); h = 70 * val * kb
        cx.new_path(); cx.set_source_rgba(*O2C, k); rrect(cx, x - 50, 620 - h, 100, max(h, 1), 8); cx.fill()
        ctext(cx, ("%.1f t O₂" % val).replace(".", ","), x, 610 - h, 26, O2C, kb)
    ctext(cx, "кислород от 10 декара (1 хектар) за 1 година", 780, 670, 22, MUTED, kc)

def scene_res(cx, t, T):
    header(cx, SUBJ, TITLE, "Растителни ресурси")
    if t < T["c2"][0] - 0.2:
        k = ap(t, W(T, "c1", "растителни"))
        defbox(cx, "Растителни ресурси — растенията, които човекът използва за храна, за дома, като суровини и за лекарства.", 140, k, C_WILD, 26)
        kw = ap(t, W(T, "c1", "диворастящи")); kc = ap(t, W(T, "c1", "културни"))
        if kw > 0: arrow(cx, 640, 300, 400, 420, kw, C_WILD, 5)
        if kc > 0: arrow(cx, 640, 300, 880, 420, kc, C_CULT, 5)
        card(cx, 230, 440, 340, 160, C_WILD, kw); ctext(cx, "диворастящи", 400, 530, 32, C_WILD, kw)
        card(cx, 710, 440, 340, 160, C_CULT, kc); ctext(cx, "културни", 880, 530, 32, C_CULT, kc)
        return
    if t < T["c3"][0] - 0.2:
        ctext(cx, "Диворастящи — взети наготово от природата", 640, 170, 30, C_WILD, ap(t, T["c2"][0]))
        items = [(lambda k: (stem(cx, [(220, 470), (220, 400)], k, GREEN, 3), daisy(cx, 220, 380, 50, WHITE, YEL, k, n=18, disc_r=0.33)), "лайка", "лайката"),
                 (lambda k: linden_leaf(cx, 480, 400, 150, k), "липа", "липата"), (lambda k: log(cx, 760, 420, 200, k), "дървесина", "дървесината"),
                 (lambda k: grass(cx, 1040, 470, 180, k, 9), "ливадни треви", "тревите")]
        for fn, lbl, w in items:
            kk = ap(t, W(T, "c2", w)); fn(kk)
        for x, lbl, w in ((220, "лайка", "лайката"), (480, "липа", "липата"), (760, "дървесина", "дървесината"), (1040, "ливадни треви", "тревите")):
            ctext(cx, lbl, x, 540, 26, INK, ap(t, W(T, "c2", w)))
        ctext(cx, "лечебни растения", 350, 610, 24, MUTED, ap(t, W(T, "c2", "лечебните")))
        return
    ctext(cx, "Културни — създадени от човека", 640, 170, 30, C_CULT, ap(t, T["c3"][0]))
    kf = ap(t, W(T, "c3", "пшеницата"))
    for i in range(9): ear(cx, 380 + i * 60, 450, 0.55, kf)
    person(cx, 1000, 420, 160, ap(t, W(T, "c3", "грижи")), (0.55, 0.40, 0.25))
    ctext(cx, "живеят само с грижите на човека", 640, 600, 28, INK, ap(t, W(T, "c3", "грижи")))

GROUPS = [("за храна и подправки", C_CULT), ("технически", (0.30, 0.45, 0.80)), ("лекарствени", (0.25, 0.60, 0.45)), ("декоративни", (0.85, 0.35, 0.55))]
def scene_groups(cx, t, T):
    header(cx, SUBJ, TITLE, "Групи културни растения")
    if t < T["d2"][0] - 0.2:
        ctext(cx, "1. За храна и подправки", 640, 170, 32, C_CULT, ap(t, W(T, "d1", "храна")))
        items = [(lambda x, k: ear(cx, x, 380, 0.6, k), "зърнени", "зърнени"), (lambda x, k: corn_plant(cx, x, 410, 0.32, k), "царевица", "царевицата"),
                 (lambda x, k: carrot(cx, x, 380, 140, k), "зеленчуци", "зеленчуци"), (lambda x, k: (cx.new_path(), cx.arc(x, 380, 45, 0, 2 * math.pi), fill(cx, RED, k)), "плодове", "плодове"),
                 (lambda x, k: nut(cx, x, 380, 160, k), "ядки", "ядки"), (lambda x, k: herb(cx, x, 380, 160, k), "подправки", "подправки")]
        for i, (fn, lbl, w) in enumerate(items):
            kk = ap(t, W(T, "d1", w)); x = 150 + i * 196
            fn(x, kk); ctext(cx, lbl, x, 520, 24, INK, kk)
        return
    if t < T["d3"][0] - 0.2:
        col = GROUPS[1][1]
        ctext(cx, "2. Технически — суровини за промишлеността", 640, 170, 30, col, ap(t, W(T, "d2", "техническите")))
        cols = [("влакнодайни", "влакнодайни", "плат", [(cotton, "памук", "памукът"), (flax, "лен", "ленът")]),
                ("маслодайни", "маслодайни", "олио", [(lambda cx_, x, y, s, k: sunflower(cx, x, y, 55, k), "слънчоглед", "слънчогледът"), (olive, "маслина", "маслината")]),
                ("етеричномаслени", "етеричномаслени", "ароматни масла", [(lambda cx_, x, y, s, k: rose5(cx, x, y, 45, RED, k), "роза", "розата"), (lavender, "лавандула", "лавандулата")])]
        for i, (title, w, prod, plants) in enumerate(cols):
            kk = ap(t, W(T, "d2", w)); x0 = 90 + i * 370
            card(cx, x0, 220, 340, 440, col, kk, 0.05); ctext(cx, title, x0 + 170, 265, 26, col, kk)
            for j, (fn, lbl, pw) in enumerate(plants):
                kp = ap(t, W(T, "d2", pw)); px = x0 + 90 + j * 160
                fn(cx, px, 380, 150, kp); ctext(cx, lbl, px, 500, 22, INK, kp)
            ctext(cx, "→ " + prod, x0 + 170, 600, 24, OK, ap(t, W(T, "d2", prod.split()[0], 1)))
        return
    k1 = ap(t, W(T, "d3", "лекарствени")); k2 = ap(t, W(T, "d3", "декоративни"))
    card(cx, 140, 200, 460, 400, GROUPS[2][1], k1, 0.05); ctext(cx, "3. Лекарствени", 370, 250, 30, GROUPS[2][1], k1)
    stem(cx, [(370, 500), (370, 400)], k1, GREEN, 3); daisy(cx, 370, 380, 60, WHITE, YEL, k1, n=18, disc_r=0.33); ctext(cx, "за лекарства", 370, 560, 24, INK, k1)
    card(cx, 680, 200, 460, 400, GROUPS[3][1], k2, 0.05); ctext(cx, "4. Декоративни", 910, 250, 30, GROUPS[3][1], k2)
    tulip(cx, 840, 400, 0.7, ap(t, W(T, "d3", "лалето"))); rose5(cx, 990, 400, 50, RED, ap(t, W(T, "d3", "розата")))
    ctext(cx, "за красота", 910, 560, 24, INK, k2)

def scene_meadow(cx, t, T):
    header(cx, SUBJ, TITLE, "Ливадите")
    k = ap(t, T["e1"][0])
    cx.new_path(); cx.set_source_rgba(*LGREEN, 0.5 * k); rrect(cx, 100, 420, 1080, 200, 30); cx.fill()
    kg = ap(t, W(T, "e1", "житни")); kb = ap(t, W(T, "e1", "бобови"))
    for i in range(6): grass(cx, 180 + i * 90, 560, 140, kg, 7)
    for i in range(4): clover(cx, 760 + i * 80, 520, 120, kb)
    ctext(cx, "житни треви", 400, 400, 26, C_WILD, kg); ctext(cx, "бобови треви", 880, 400, 26, (0.75, 0.35, 0.60), kb)
    kf = ap(t, W(T, "e1", "фураж"))
    ctext(cx, "фураж = храна за домашните животни", 640, 200, 30, INK, kf)
    for i in range(3): cow(cx, 420 + i * 220, 300, 130, ap(t, W(T, "e1", "животновъдството")))
    ctext(cx, "много ливади → развито животновъдство", 640, 670, 26, OK, ap(t, W(T, "e1", "животновъдството")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и разпредели")
    def ch(cx_, x, y, k): stem(cx, [(x, y + 40), (x, y)], k, GREEN, 3); daisy(cx, x, y - 8, 30, WHITE, YEL, k, n=16, disc_r=0.33)
    items = [(ch, "лайка", "лайка", 0, "лайката"), (lambda c, x, y, k: ear(cx, x, y, 0.45, k), "пшеница", "пшеница", 1, "пшеницата"),
             (lambda c, x, y, k: linden_leaf(cx, x, y, 90, k), "липа", "липа", 0, "липата"), (lambda c, x, y, k: sunflower(cx, x, y, 35, k), "слънчоглед", "слънчоглед", 1, "слънчогледът"),
             (lambda c, x, y, k: grass(cx, x, y + 30, 90, k, 7), "ливадна трева", "тревата", 0, "ливадната"), (lambda c, x, y, k: corn_plant(cx, x, y + 20, 0.2, k), "царевица", "царевица", 1, "царевицата")]
    sort_scene(cx, t, T, at, W, [(C_WILD, "диворастящи"), (C_CULT, "културни")], items, y0=290)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Растенията", "хранят всички и дават кислород", C_WILD, "хранят"), ("Ресурси", "диворастящи и културни", C_CULT, "ресурси"),
                          ("Културни", "храна, технически, лекарствени, декоративни", BLUE, "културните")])

SCENES = [(["a0"], scene_overture), (["b1", "b2", "b3"], scene_nature), (["c1", "c2", "c3"], scene_res), (["d1", "d2", "d3"], scene_groups),
          (["e1"], scene_meadow), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
