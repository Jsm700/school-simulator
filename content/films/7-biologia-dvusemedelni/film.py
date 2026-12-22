# Филмче „Многообразие на двусемеделните растения“ (7 кл., биология, Клет, урок 20, стр. 50–53)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES
from myth import scene_myth, scene_reveal

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Многообразие на двусемеделните растения"
GREEN = (0.30, 0.56, 0.16); DGREEN = (0.18, 0.40, 0.10); LGREEN = (0.62, 0.80, 0.36)
BROWN = (0.52, 0.34, 0.18); SOIL = (0.62, 0.47, 0.32); CREAM = (0.97, 0.92, 0.78)
YEL = (0.98, 0.78, 0.10); ORANGE = (0.95, 0.55, 0.12); PINK = (0.95, 0.62, 0.74); RED = (0.82, 0.16, 0.16)
WHITE = (1, 1, 1)

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)

# ---------- рисунки ----------
def ell(cx, x, y, rx, ry, rot=0.0):
    cx.save(); cx.translate(x, y); cx.rotate(rot); cx.scale(rx, ry); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()

def fill(cx, col, a=1.0): cx.set_source_rgba(*col, a); cx.fill()

def fill_stroke(cx, col, a, lc=None, lw=2):
    cx.set_source_rgba(*col, a); cx.fill_preserve(); cx.set_source_rgba(*(lc or mix(col, INK, 0.35)), a); cx.set_line_width(lw); cx.stroke()

def label(cx, s, x, y, tx, ty, k, col=INK, size=24, align="c"):
    if k <= 0: return
    # чертичката тръгва от ръба на надписа, не през думата
    w = text_w(cx, s, size); x0 = x - {"c": w / 2, "r": w, "l": 0}[align]; top, bot = y - size * 0.8, y + size * 0.3
    if x0 - 60 <= tx <= x0 + w + 60: sx, sy = max(x0 + 8, min(x0 + w - 8, tx)), (top - 3 if ty < y else bot + 3)
    else: sx, sy = (x0 - 7 if tx < x0 else x0 + w + 7), (top + bot) / 2
    cx.set_source_rgba(*MUTED, k); cx.set_line_width(2); cx.move_to(sx, sy); cx.line_to(tx, ty); cx.stroke()
    cx.arc(tx, ty, 4, 0, 2 * math.pi); cx.fill()
    text(cx, s, x, y, size, col, k, align)

def leaf(cx, x, y, L, ang, k, col=GREEN):
    if k <= 0: return
    ell(cx, x + math.cos(ang) * L / 2, y + math.sin(ang) * L / 2, L / 2, L / 5, ang); fill_stroke(cx, col, k)

def stem(cx, pts, k, col=GREEN, lw=6):
    if k <= 0: return
    cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx.move_to(*pts[0])
    for p in pts[1:]: cx.line_to(*p)
    cx.stroke()

def daisy(cx, x, y, R, ray, disc, k, n=22, ray_len=1.0, disc_r=0.38, rot=0.0):
    if k <= 0: return
    for i in range(n):
        a = rot + i * 2 * math.pi / n
        rl = R * 0.5 * ray_len
        ell(cx, x + math.cos(a) * (R * disc_r + rl * 0.9), y + math.sin(a) * (R * disc_r + rl * 0.9), rl, R * 0.11, a); fill_stroke(cx, ray, k, lw=1.2)
    cx.new_path(); cx.arc(x, y, R * disc_r, 0, 2 * math.pi); fill_stroke(cx, disc, k)

def rose5(cx, x, y, R, col, k, stamens=True):
    if k <= 0: return
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        cx.new_path(); cx.arc(x + math.cos(a) * R * 0.55, y + math.sin(a) * R * 0.55, R * 0.48, 0, 2 * math.pi); fill_stroke(cx, col, k, lw=1.5)
    cx.new_path(); cx.arc(x, y, R * 0.28, 0, 2 * math.pi); fill(cx, (0.85, 0.85, 0.35), k)
    if stamens:
        for i in range(24):
            a = i * 2 * math.pi / 24; r1, r2 = R * 0.12, R * (0.34 + 0.06 * (i % 2))
            cx.set_source_rgba(*ORANGE, k); cx.set_line_width(1.5); cx.move_to(x + math.cos(a) * r1, y + math.sin(a) * r1); cx.line_to(x + math.cos(a) * r2, y + math.sin(a) * r2); cx.stroke()
            cx.new_path(); cx.arc(x + math.cos(a) * r2, y + math.sin(a) * r2, R * 0.035, 0, 2 * math.pi); fill(cx, YEL, k)

def bee(cx, x, y, s, k):
    if k <= 0: return
    ell(cx, x - s * 0.1, y - s * 0.55, s * 0.45, s * 0.28, -0.4); fill(cx, (0.85, 0.92, 1.0), 0.85 * k)
    ell(cx, x + s * 0.2, y - s * 0.55, s * 0.45, s * 0.28, 0.4); fill(cx, (0.85, 0.92, 1.0), 0.85 * k)
    ell(cx, x, y, s * 0.7, s * 0.42); fill_stroke(cx, YEL, k, INK)
    for dx in (-0.2, 0.15):
        cx.set_source_rgba(*INK, k); cx.rectangle(x + dx * s, y - s * 0.4, s * 0.14, s * 0.8); cx.fill()
    cx.new_path(); cx.arc(x + s * 0.72, y, s * 0.22, 0, 2 * math.pi); fill(cx, INK, k)

def bean(cx, x, y, k, split=0.0, coat=1.0, s=1.0):
    """фасулено зърно, разделящо се на два семедела"""
    if k <= 0: return
    for side in (-1, 1):
        cx.save(); cx.translate(x + side * split * 70 * s, y)
        cx.new_path(); cx.rectangle(0 if side > 0 else -200 * s, -200 * s, 200 * s, 400 * s); cx.clip()
        ell(cx, 0, 0, 95 * s, 140 * s); fill_stroke(cx, CREAM, k, BROWN, 3)
        cx.restore()
    if coat > 0 and split < 0.05:
        ell(cx, x, y, 97 * s, 142 * s); cx.set_source_rgba(*mix(PINK, BROWN, 0.55), k * coat); cx.fill()
        ell(cx, x - 70 * s, y, 14 * s, 26 * s); fill(cx, CREAM, k * coat)  # пъпче
    if split > 0.2:  # зародиш
        kk = k * min(1, (split - 0.2) * 3)
        cx.save(); cx.translate(x - split * 70 * s, y)
        ell(cx, -40 * s, -20 * s, 14 * s, 30 * s, 0.3); fill(cx, (0.95, 0.85, 0.55), kk)
        leaf(cx, -42 * s, -48 * s, 26 * s, -1.9, kk, LGREEN); cx.restore()

def corn(cx, x, y, k, s=1.0):
    if k <= 0: return
    cx.new_path(); cx.move_to(x, y + 110 * s); cx.curve_to(x - 95 * s, y + 40 * s, x - 90 * s, y - 100 * s, x, y - 110 * s)
    cx.curve_to(x + 90 * s, y - 100 * s, x + 95 * s, y + 40 * s, x, y + 110 * s); cx.close_path(); fill_stroke(cx, YEL, k, ORANGE, 3)
    ell(cx, x, y + 35 * s, 30 * s, 55 * s); fill(cx, (1.0, 0.92, 0.6), k)

def pea_flower(cx, x, y, R, k, nums=0.0, t=0.0, t0=0.0):
    if k <= 0: return
    for i in range(5):  # чашка
        a = math.pi / 2 + (i - 2) * 0.35
        cx.new_path(); cx.move_to(x, y + R * 0.3); cx.line_to(x + math.cos(a) * R * 0.6 - 8, y + R * 0.3 + math.sin(a) * R * 0.35); cx.line_to(x + math.cos(a) * R * 0.6 + 8, y + R * 0.3 + math.sin(a) * R * 0.35); cx.close_path(); fill(cx, GREEN, k)
    ell(cx, x, y - R * 0.45, R * 0.75, R * 0.6); fill_stroke(cx, (0.96, 0.85, 0.95), k, (0.7, 0.45, 0.7))   # флагче
    ell(cx, x - R * 0.42, y + R * 0.05, R * 0.32, R * 0.42, 0.5); fill_stroke(cx, (0.88, 0.62, 0.88), k, (0.6, 0.35, 0.6))  # крилце
    ell(cx, x + R * 0.42, y + R * 0.05, R * 0.32, R * 0.42, -0.5); fill_stroke(cx, (0.88, 0.62, 0.88), k, (0.6, 0.35, 0.6))
    ell(cx, x, y + R * 0.18, R * 0.2, R * 0.38); fill_stroke(cx, (0.98, 0.95, 0.98), k, (0.6, 0.35, 0.6))  # лодчица

def pod(cx, x, y, L, k, open_k=1.0, peas=6):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(-0.12)
    cx.new_path(); cx.move_to(-L / 2, 0); cx.curve_to(-L / 3, -L * 0.2, L / 3, -L * 0.2, L / 2, -L * 0.03); cx.curve_to(L / 3, L * 0.16, -L / 3, L * 0.16, -L / 2, 0); cx.close_path()
    fill_stroke(cx, LGREEN, k, DGREEN, 3)
    if open_k > 0:
        for i in range(peas):
            px = -L * 0.36 + i * L * 0.72 / (peas - 1)
            cx.new_path(); cx.arc(px, -L * 0.02, L * 0.055, 0, 2 * math.pi); fill_stroke(cx, GREEN, k * open_k, DGREEN, 1.5)
    cx.restore()

def apple_tree(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(*BROWN, k); cx.rectangle(x - 12 * s, y - 90 * s, 24 * s, 90 * s); cx.fill()
    for dx, dy, r in ((0, -150, 75), (-55, -120, 55), (55, -120, 55), (0, -195, 50)):
        cx.new_path(); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); fill(cx, GREEN, k)
    for dx, dy in ((-40, -130), (30, -170), (50, -110), (-10, -100), (-60, -170)):
        cx.new_path(); cx.arc(x + dx * s, y + dy * s, 11 * s, 0, 2 * math.pi); fill(cx, RED, k)

def rosehip_bush(cx, x, y, s, k):
    if k <= 0: return
    for a in (-1.2, -1.5, -1.9, -1.0, -2.1):
        x2, y2 = x + math.cos(a) * 140 * s, y + math.sin(a) * 140 * s
        stem(cx, [(x, y), (x2, y2)], k, BROWN, 4)
        for f in (0.45, 0.7, 0.95): leaf(cx, x + math.cos(a) * 140 * s * f, y + math.sin(a) * 140 * s * f, 28 * s, a + 0.9, k)
        ell(cx, x2, y2, 11 * s, 15 * s, a + math.pi / 2); fill(cx, RED, k)
    rose5(cx, x - 30 * s, y - 115 * s, 24 * s, PINK, k, stamens=False)

def strawberry(cx, x, y, s, k):
    if k <= 0: return
    for a in (-2.2, -1.57, -0.9):
        stem(cx, [(x, y), (x + math.cos(a) * 60 * s, y + math.sin(a) * 60 * s)], k, GREEN, 3)
        for da in (-0.5, 0, 0.5): leaf(cx, x + math.cos(a) * 60 * s, y + math.sin(a) * 60 * s, 30 * s, a + da, k)
    cx.new_path(); cx.move_to(x + 30 * s, y - 20 * s); cx.curve_to(x + 5 * s, y - 15 * s, x - 5 * s, y + 20 * s, x + 30 * s, y + 35 * s)
    cx.curve_to(x + 65 * s, y + 20 * s, x + 55 * s, y - 15 * s, x + 30 * s, y - 20 * s); fill(cx, RED, k)
    rose5(cx, x - 40 * s, y - 25 * s, 16 * s, WHITE, k, stamens=False)

def seed_semka(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.move_to(x, y - 50 * s); cx.curve_to(x + 30 * s, y - 40 * s, x + 28 * s, y + 30 * s, x, y + 50 * s)
    cx.curve_to(x - 28 * s, y + 30 * s, x - 30 * s, y - 40 * s, x, y - 50 * s); fill_stroke(cx, (0.15, 0.15, 0.18), k, INK)
    for dx in (-12, 0, 12):
        cx.set_source_rgba(0.85, 0.85, 0.85, k); cx.set_line_width(2); cx.move_to(x + dx * s, y - 38 * s); cx.line_to(x + dx * 0.6 * s, y + 38 * s); cx.stroke()

def sunflower(cx, x, y, R, k, zoom=0.0, t=0.0):
    """zoom 0..1: дискът се „разпада“ на тръбести цветчета"""
    if k <= 0: return
    daisy(cx, x, y, R, YEL, (0.42, 0.26, 0.12), k, n=30, ray_len=1.0, disc_r=0.55)
    if zoom > 0:
        r0 = R * 0.55; ga = math.pi * (3 - math.sqrt(5)); N = 260
        for i in range(N):
            rr = r0 * math.sqrt((i + 0.5) / N) * 0.97; a = i * ga
            cx.new_path(); cx.arc(x + math.cos(a) * rr, y + math.sin(a) * rr, r0 * 0.045, 0, 2 * math.pi)
            fill(cx, mix((0.55, 0.33, 0.12), ORANGE, 0.35 + 0.3 * math.sin(i)), zoom * k)

def tube_floret(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(*ORANGE, k); rrect(cx, x - 10 * s, y - 60 * s, 20 * s, 80 * s, 8 * s); cx.fill()
    for i in range(5):
        a = -math.pi / 2 + (i - 2) * 0.35
        ell(cx, x + math.cos(a) * 14 * s, y - 62 * s + math.sin(a) * 6 * s, 6 * s, 10 * s, a + math.pi / 2); fill(cx, YEL, k)
    seed_semka(cx, x, y + 50 * s, 0.6 * s, k)

def ray_floret(cx, x, y, s, k):
    if k <= 0: return
    ell(cx, x, y - 50 * s, 18 * s, 60 * s); fill_stroke(cx, YEL, k, ORANGE, 2)
    cx.set_source_rgba(*mix(YEL, ORANGE, 0.5), k); rrect(cx, x - 6 * s, y + 5 * s, 12 * s, 30 * s, 5 * s); cx.fill()

def soil_scene(cx, t, k, nod, n2, enrich):
    if k <= 0: return
    cx.set_source_rgba(0.86, 0.93, 0.99, k); cx.rectangle(80, 120, 1120, 300); cx.fill()   # въздух
    cx.set_source_rgba(*SOIL, k); cx.rectangle(80, 420, 1120, 280); cx.fill()            # почва
    stem(cx, [(640, 420), (640, 190)], k, GREEN, 8)
    for yy, side in ((340, -1), (300, 1), (250, -1), (220, 1)): leaf(cx, 640, yy, 70, -math.pi / 2 + side * 1.0, k)
    roots = [[(640, 420), (600, 500), (560, 590), (520, 660)], [(640, 420), (690, 510), (740, 600), (790, 670)],
             [(640, 420), (640, 530), (640, 650)], [(600, 500), (520, 530), (440, 560)], [(690, 510), (780, 530), (860, 560)]]
    for r in roots: stem(cx, r, k, (0.93, 0.88, 0.75), 5)
    pts = [(585, 530), (545, 610), (705, 540), (755, 630), (640, 590), (500, 545), (820, 548)]
    for i, (px, py) in enumerate(pts):
        kk = nod * min(1, max(0, nod * 7 - i))
        cx.new_path(); cx.arc(px, py, 13, 0, 2 * math.pi); fill_stroke(cx, (0.98, 0.84, 0.78), kk, BROWN, 2)
    if n2 > 0:  # азотът от въздуха → към грудките
        for i in range(7):
            ph = (t * 0.25 + i / 7) % 1
            sx, sy = 160 + i * 150, 160 + (i % 3) * 40
            ex, ey = pts[i % len(pts)]
            xx, yy = lerp(sx, ex, ph), lerp(sy, ey, ph)
            text(cx, "N₂", xx, yy, 24, BLUE, n2 * (1 - max(0, ph - 0.85) / 0.15), "c")
    if enrich > 0:
        for i in range(70):
            px = 100 + (i * 157) % 1080; py = 440 + (i * 97) % 250
            cx.new_path(); cx.arc(px, py, 4, 0, 2 * math.pi); fill(cx, BLUE, 0.7 * enrich * min(1, max(0, enrich * 70 - i) / 3))

def card(cx, x, y, w, h, k, col=LINE, fillc=WHITE):
    if k <= 0: return
    cx.set_source_rgba(*fillc, k); rrect(cx, x, y, w, h, 18); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(3); rrect(cx, x, y, w, h, 18); cx.stroke()

def pause_icon(cx, x, y, s, a):
    cx.set_source_rgba(*VIOLET, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()

def plant_icon(cx, name, x, y, k):
    if name == "люцерна":
        stem(cx, [(x, y + 60), (x, y - 20)], k, GREEN, 4)
        for dy in (40, 10, -15): leaf(cx, x, y + dy, 26, -2.4, k); leaf(cx, x, y + dy, 26, -0.7, k)
        for i in range(6): ell(cx, x + (i % 2) * 10 - 5, y - 30 - i * 7, 8, 6); fill(cx, (0.55, 0.35, 0.85), k)
    elif name == "дюля":
        stem(cx, [(x - 50, y - 45), (x + 40, y - 55)], k, BROWN, 4); leaf(cx, x + 20, y - 52, 40, -0.9, k)
        cx.new_path(); cx.arc(x, y + 10, 42, 0, 2 * math.pi); fill_stroke(cx, (0.96, 0.85, 0.25), k, ORANGE)
        cx.new_path(); cx.arc(x - 10, y - 25, 22, 0, 2 * math.pi); fill(cx, (0.96, 0.85, 0.25), k)
    elif name == "лайка":
        stem(cx, [(x, y + 60), (x, y)], k, GREEN, 3); daisy(cx, x, y - 10, 46, WHITE, YEL, k, n=18, disc_r=0.33)
    elif name == "глухарче":
        stem(cx, [(x, y + 60), (x, y)], k, GREEN, 4); daisy(cx, x, y - 10, 46, YEL, mix(YEL, ORANGE, 0.3), k, n=34, ray_len=1.1, disc_r=0.22)
        daisy(cx, x, y - 10, 30, YEL, mix(YEL, ORANGE, 0.4), k, n=24, ray_len=1.0, disc_r=0.2, rot=0.1)

# ---------- 1. Семеделите ----------
def scene_seed(cx, t, T):
    header(cx, SUBJ, TITLE, "Два семедела")
    k = ap(t, 0.2)
    coat = 1 - ap(t, at(T, "a1", 0.45), 0.8); split = ap(t, at(T, "a1", 0.6), 1.2)
    X = 400 if t < T["a2"][0] else lerp(400, 330, ap(t, T["a2"][0], 0.8))
    bean(cx, X, 390, k, split, coat)
    text(cx, "фасул", X, 600, 30, BROWN, k * (1 - split), "c")
    ks = ap(t, at(T, "a1", 0.85))
    label(cx, "семедел", X - 160 - 60 * split, 200, X - 90 - 60 * split, 330, ks, DGREEN, 26)
    label(cx, "семедел", X + 160 + 60 * split, 200, X + 90 + 60 * split, 330, ks, DGREEN, 26)
    k2 = ap(t, at(T, "a2", 0.05))
    if k2 > 0:
        text(cx, "2 семедела", X, 620, 34, DGREEN, k2, "c")
        corn(cx, 940, 390, ap(t, at(T, "a2", 0.35)), 1.0)
        text(cx, "царевица — 1 семедел", 940, 620, 34, ORANGE, ap(t, at(T, "a2", 0.45)), "c")
    k3 = ap(t, at(T, "a2", 0.75))
    if k3 > 0:
        for i, (s, col) in enumerate((("Бобови", (0.55, 0.35, 0.85)), ("Розоцветни", RED), ("Сложноцветни", ORANGE))):
            cx.set_source_rgba(*col, 0.14 * k3); rrect(cx, 190 + i * 320, 650, 260, 50, 14); cx.fill()
            text(cx, s, 320 + i * 320, 685, 28, col, k3, "c")

# ---------- 2. Бобови: храна, цвят, боб ----------
def scene_fab(cx, t, T):
    header(cx, SUBJ, TITLE, "Семейство Бобови")
    k1 = ap(t, 0.2) * (1 - ap(t, T["b2"][0] - 0.2, 0.4))
    if k1 > 0:
        food = ["фасул", "грах", "леща", "соя", "нахут", "фъстък"]
        for i, s in enumerate(food):
            kk = ap(t, at(T, "b1", 0.2 + 0.06 * i)) * k1 / max(k1, 1e-6) * k1
            X = 190 + i * 180
            pod(cx, X, 270, 120, kk, 1, 4 + i % 3); text(cx, s, X, 350, 28, INK, kk, "c")
        text(cx, "храна за хората", 640, 410, 30, MUTED, ap(t, at(T, "b1", 0.55)) * k1, "c")
        for i, s in enumerate(("детелина", "люцерна")):
            kk = ap(t, at(T, "b1", 0.78 + 0.08 * i)) * k1
            X = 470 + i * 340; plant_icon(cx, "люцерна", X, 520, kk); text(cx, s, X, 630, 28, INK, kk, "c")
        text(cx, "храна за животните", 640, 685, 26, MUTED, ap(t, at(T, "b1", 0.9)) * k1, "c")
    if t > T["b2"][0] - 0.3:
        k2 = ap(t, T["b2"][0] - 0.2)
        stem(cx, [(400, 680), (400, 420)], k2, GREEN, 6); leaf(cx, 400, 560, 90, -2.6, k2); leaf(cx, 400, 520, 90, -0.5, k2)
        pea_flower(cx, 400, 360, 140, k2)
        rows = [("5 сраснали чашелистчета", "b2", 0.12, GREEN), ("5 различни венчелистчета", "b2", 0.3, (0.6, 0.35, 0.6)),
                ("10 тичинки, 1 плодник", "b2", 0.5, ORANGE), ("опрашват го насекоми", "b2", 0.78, MUTED)]
        for i, (s, lid, f, col) in enumerate(rows): text(cx, s, 680, 230 + i * 62, 32, col, ap(t, at(T, lid, f)))
        k3 = ap(t, at(T, "b3", 0.15))
        if k3 > 0:
            arrow(cx, 760, 500, 820, 540, k3, DGREEN); pod(cx, 960, 580, 300, k3, ap(t, at(T, "b3", 0.5)), 7)
            text(cx, "плод — боб", 960, 680, 32, DGREEN, k3, "c")

# ---------- 3. Грудки и азот ----------
def scene_roots(cx, t, T):
    header(cx, SUBJ, TITLE, "Грудки по корените")
    k = ap(t, 0.2)
    soil_scene(cx, t, k, ap(t, at(T, "b4", 0.3), 1.5), ap(t, at(T, "b4", 0.6)) * (1 - ap(t, at(T, "b5", 0.35))), ap(t, at(T, "b5", 0.05), 2.0))
    k1 = ap(t, at(T, "b4", 0.35)) * (1 - ap(t, T["b5"][0], 0.4))
    if k1 > 0:
        card(cx, 900, 440, 280, 200, k1, BROWN)
        cx.new_path(); cx.arc(1040, 540, 70, 0, 2 * math.pi); fill_stroke(cx, (0.98, 0.84, 0.78), k1, BROWN)
        for i in range(14):
            a = i * 2.4; r = 15 + (i * 7) % 45
            ell(cx, 1040 + math.cos(a) * r, 540 + math.sin(a) * r, 9, 4, a); fill(cx, VIOLET, k1)
        text(cx, "бактерии", 1040, 630, 24, VIOLET, k1, "c")
        cx.set_source_rgba(*MUTED, k1); cx.set_line_width(2); cx.move_to(900, 540); cx.line_to(835, 548); cx.stroke()
    text(cx, "улавят азота (N₂) от въздуха", 340, 170, 30, BLUE, ap(t, at(T, "b4", 0.7)) * (1 - ap(t, T["b5"][0], 0.4)), "c")
    k2 = ap(t, at(T, "b5", 0.1))
    if k2 > 0:
        cx.set_source_rgba(*WHITE, 0.9 * k2); rrect(cx, 820, 150, 360, 120, 18); cx.fill()
        text(cx, "азот в почвата", 1000, 200, 32, BLUE, k2, "c"); text(cx, "→ по-плодородна", 1000, 245, 28, DGREEN, k2, "c")
        k3 = ap(t, at(T, "b5", 0.55))
        cx.set_source_rgba(*WHITE, 0.9 * k3); rrect(cx, 100, 150, 440, 120, 18); cx.fill()
        text(cx, "люцерна → после пшеница", 320, 220, 26, INK, k3, "c")

# ---------- 4. Розоцветни ----------
def scene_ros(cx, t, T):
    header(cx, SUBJ, TITLE, "Семейство Розоцветни")
    k1 = 1 - ap(t, T["c2"][0] - 0.2, 0.4)
    if k1 > 0:
        for i, (fn, s, sub, f) in enumerate(((apple_tree, "ябълка", "дърво", 0.25), (rosehip_bush, "шипка", "храст", 0.42), (strawberry, "ягода", "трева", 0.6))):
            kk = ap(t, at(T, "c1", f)) * k1; X = 250 + i * 390
            fn(cx, X, 520, 1.25 if i == 0 else 1.3, kk)
            text(cx, s, X, 590, 34, INK, kk, "c"); text(cx, sub, X, 630, 26, MUTED, kk, "c")
        kb = ap(t, at(T, "c1", 0.82)) * k1
        if kb > 0:
            cx.set_source_rgba(*RED, 0.12 * kb); rrect(cx, 340, 650, 600, 56, 16); cx.fill()
            text(cx, "едно семейство!", 640, 688, 32, RED, kb, "c")
    if t > T["c2"][0] - 0.3:
        k2 = ap(t, T["c2"][0] - 0.2)
        rose5(cx, 400, 400, 190, (0.99, 0.80, 0.86), k2)
        rows = [("5 свободни венчелистчета", 0.22, RED), ("много тичинки и плодници", 0.38, ORANGE), ("аромат и нектар", 0.6, MUTED)]
        for i, (s, f, col) in enumerate(rows): text(cx, s, 680, 260 + i * 62, 32, col, ap(t, at(T, "c2", f)))
        kb = ap(t, at(T, "c2", 0.75))
        if kb > 0:
            ph = min(1, (t - at(T, "c2", 0.75)) / 2.5)
            bee(cx, lerp(690, 470, ease(ph)), lerp(150, 330, ease(ph)) + 8 * math.sin(t * 6), 40, kb)
            text(cx, "пчелите опрашват", 860, 470, 28, VIOLET, kb)
        k3 = ap(t, at(T, "c3", 0.05))
        if k3 > 0:
            names = ["круша", "слива", "череша", "праскова", "дюля", "малина", "къпина", "роза"]
            for i, s in enumerate(names):
                kk = ap(t, at(T, "c3", 0.08 + 0.08 * i))
                cx.set_source_rgba(*RED, 0.10 * kk); rrect(cx, 120 + (i % 4) * 270, 600 + (i // 4) * 56, 240, 46, 12); cx.fill()
                text(cx, s, 240 + (i % 4) * 270, 633 + (i // 4) * 56, 26, RED, kk, "c")

# ---------- 5. Слънчогледът ----------
def scene_sun(cx, t, T):
    header(cx, SUBJ, TITLE, "Семейство Сложноцветни")
    k = ap(t, 0.2)
    kd1 = ap(t, at(T, "d1", 0.3)) * (1 - ap(t, T["d2"][0], 0.4))
    if kd1 > 0:
        text(cx, "около 25 000 вида", 640, 300, 56, ORANGE, kd1, "c")
        text(cx, "най-добре приспособени за опрашване от насекоми", 640, 380, 30, MUTED, ap(t, at(T, "d1", 0.55)) * kd1, "c")
    if t > T["d2"][0] - 0.3:
        kk = ap(t, T["d2"][0] - 0.2)
        z = ap(t, at(T, "d3", 0.1), 1.5)
        X = lerp(640, 390, ap(t, at(T, "d3", 0.35), 1.0)); R = lerp(150, 165, z)
        if z < 1:
            stem(cx, [(X, 720), (X, 400)], kk * (1 - z), GREEN, 12); leaf(cx, X, 600, 120, -2.7, kk * (1 - z)); leaf(cx, X, 560, 120, -0.4, kk * (1 - z))
        sunflower(cx, X, lerp(370, 420, z), R, kk, z)
        kq = ap(t, at(T, "d2", 0.3)) * (1 - ap(t, T["d3"][0], 0.4))
        if kq > 0:
            cx.set_source_rgba(*VIOLET, kq); rrect(cx, 880, 240, 330, 90, 20); cx.fill()
            text(cx, "Едно цвете ли е?", 1045, 297, 32, WHITE, kq, "c")
        k3 = ap(t, at(T, "d3", 0.4))
        if k3 > 0:
            text(cx, "кошничка", 390, 690, 40, ORANGE, k3, "c")
            tube_floret(cx, 900, 330, 1.2, ap(t, at(T, "d3", 0.55))); text(cx, "тръбесто", 900, 470, 28, ORANGE, ap(t, at(T, "d3", 0.55)), "c")
            ray_floret(cx, 1100, 330, 1.2, ap(t, at(T, "d3", 0.68))); text(cx, "езичесто", 1100, 470, 28, ORANGE, ap(t, at(T, "d3", 0.68)), "c")
            text(cx, "всяко е отделно цветче", 1000, 175, 28, INK, ap(t, at(T, "d3", 0.85)), "c")
        k4 = ap(t, at(T, "d4", 0.2))
        if k4 > 0:
            arrow(cx, 900, 488, 900, 562, k4, DGREEN, 3)
            seed_semka(cx, 900, 625, 1.0, k4); text(cx, "плод — семка", 1060, 640, 32, DGREEN, k4, "c")

# ---------- 6. Глухарче и други ----------
def scene_dand(cx, t, T):
    header(cx, SUBJ, TITLE, "Семейство Сложноцветни")
    k = ap(t, 0.2) * (1 - ap(t, T["d6"][0], 0.4))
    if k > 0:
        X = 420
        stem(cx, [(X, 700), (X, 470)], k, GREEN, 8)
        brk = ap(t, at(T, "d5", 0.6))
        daisy(cx, X, 330 - 30 * brk, 150, YEL, mix(YEL, ORANGE, 0.3), k, n=40, ray_len=1.1, disc_r=0.2)
        daisy(cx, X, 330 - 30 * brk, 95, YEL, mix(YEL, ORANGE, 0.4), k, n=30, ray_len=1.0, disc_r=0.2, rot=0.1)
        stem(cx, [(X, 470 - 30 * brk), (X, 300 - 30 * brk)], k * brk, GREEN, 8)
        if brk > 0:
            for i in range(3):
                ph = ((t - at(T, "d5", 0.65)) * 0.7 + i / 3) % 1
                if t > at(T, "d5", 0.65): ell(cx, X + 3, 476 + ph * 120, 6, 9); fill(cx, WHITE, brk * (1 - ph))
            text(cx, "млечен сок", 560, 540, 30, MUTED, brk)
        text(cx, "само езичести цветчета", 880, 300, 32, ORANGE, ap(t, at(T, "d5", 0.3)), "c")
    if t > T["d6"][0] - 0.3:
        items = [("лайка", WHITE, YEL, 18, 0.33, "лечебно"), ("подбел", YEL, YEL, 40, 0.25, "лечебно"), ("невен", ORANGE, ORANGE, 22, 0.3, "декоративно"),
                 ("паричка", (1, 0.9, 0.95), YEL, 34, 0.3, "декоративно"), ("хризантема", (0.95, 0.6, 0.7), (0.9, 0.5, 0.6), 34, 0.2, "декоративно")]
        for i, (s, ray, disc, n, dr, use) in enumerate(items):
            kk = ap(t, at(T, "d6", 0.12 + 0.13 * i)); X = 170 + i * 235
            daisy(cx, X, 360, 90, ray, disc, kk, n=n, disc_r=dr)
            text(cx, s, X, 500, 30, INK, kk, "c"); text(cx, use, X, 540, 24, DGREEN if use == "лечебно" else VIOLET, kk, "c")

# ---------- 7. Грешката ----------
def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2)
    card(cx, 140, 160, 1000, 170, k, LINE, (1, 1, 0.97))
    text(cx, "Някой е написал:", 180, 210, 26, MUTED, k)
    ks = ap(t, at(T, "e2", 0.02))
    eq(cx, [("Слънчогледът е един голям цвят с много венчелистчета.", {"strike": ks})], 640, 285, 32, t)
    k2 = ap(t, at(T, "e2", 0.0))
    if k2 > 0:
        text(cx, "Грешно!", 640, 400, 60, BAD, k2, "c")
        sunflower(cx, 330, 580, 75, ap(t, at(T, "e2", 0.25)), 1.0)
        text(cx, "кошничка от много цветчета", 780, 540, 32, OK, ap(t, at(T, "e2", 0.3)), "c")
        text(cx, "по края — езичести цветчета", 780, 600, 30, ORANGE, ap(t, at(T, "e2", 0.6)), "c")
        check(cx, 500, 520, 30, ap(t, at(T, "e2", 0.35)))

# ---------- 8. Спри и помисли ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    c0, c1 = T["s1"][1], T["s2"][0]
    names = ["люцерна", "дюля", "лайка", "глухарче"]
    fam = [0, 1, 2, 2]; famn = [("Бобови", (0.55, 0.35, 0.85)), ("Розоцветни", RED), ("Сложноцветни", ORANGE)]
    ans = [ap(t, at(T, "s2", f), 0.8) for f in (0.05, 0.35, 0.6, 0.65)]
    if t > c1 - 0.3:
        for j, (s, col) in enumerate(famn):
            kk = ap(t, c1 - 0.2)
            cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 90 + j * 375, 430, 350, 260, 20); cx.fill()
            text(cx, s, 265 + j * 375, 475, 32, col, kk, "c")
    slots = {0: [(265, 600)], 1: [(640, 600)], 2: [(920, 600), (1110, 600)]}
    used = {0: 0, 1: 0, 2: 0}
    for i, s in enumerate(names):
        kk = ap(t, at(T, "s1", 0.15 + 0.08 * i))
        sx, sy = 200 + i * 290, 270
        tx, ty = slots[fam[i]][used[fam[i]]]; used[fam[i]] += 1
        a = ans[i]; X = lerp(sx, tx, ease(a)); Y = lerp(sy, ty - 20, ease(a)); sc = lerp(1, 0.75, a)
        cx.save(); cx.translate(X, Y); cx.scale(sc, sc)
        card(cx, -110, -110, 220, 230, kk); plant_icon(cx, s, 0, -10, kk); text(cx, s, 0, 100, 28, INK, kk, "c")
        cx.restore()
    kr = ap(t, at(T, "s1", 0.6)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        text(cx, "Към кое семейство е всяко?", 640, 500, 36, INK, kr, "c")
        pause_icon(cx, 380, 560, 34, kr); text(cx, "Спри филмчето и помисли", 430, 590, 28, VIOLET, kr)
        Xc, Yc, R = 980, 580, 40
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(9); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 13, 36, VIOLET, kr, "c")

# ---------- 9. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    cols = [("Бобови", (0.55, 0.35, 0.85), ["грудки по корените", "10 тичинки", "плод боб"], 0.08),
            ("Розоцветни", RED, ["5 свободни венчелистчета", "много тичинки", "дърво, храст, трева"], 0.3),
            ("Сложноцветни", ORANGE, ["цветчета в кошнички", "тръбести и езичести", "плод семка"], 0.55)]
    for j, (s, col, rows, f) in enumerate(cols):
        kk = ap(t, at(T, "x1", f)); X = 90 + j * 375
        cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, X, 140, 350, 300, 20); cx.fill()
        text(cx, s, X + 175, 190, 34, col, kk, "c")
        for i, r in enumerate(rows): text(cx, r, X + 175, 255 + i * 60, 25, INK, ap(t, at(T, "x1", f + 0.05 + 0.04 * i)), "c")
    text(cx, "Сега е твой ред!", 640, 540, 72, VIOLET, ap(t, at(T, "x1", 0.88)), "c")
    text(cx, "След края: бутонът „Опит на живо“", 640, 620, 28, BLUE, ap(t, at(T, "x1", 0.93)), "c")

SCENES = [(["a1", "a2"], scene_seed), (["m1"], scene_myth), (["b1", "b2", "b3"], scene_fab), (["b4", "b5"], scene_roots), (["c1", "c2", "c3"], scene_ros),
          (["d1", "d2", "d3", "d4"], scene_sun), (["d5", "d6"], scene_dand), (["e1", "e2"], scene_err), (["s1", "s2"], scene_you), (["m2"], scene_reveal), (["x1"], scene_end)]

if __name__ == "__main__":
    if os.environ.get("FAKE"):  # преглед без глас: всяка реплика ~ 0,07 s на знак
        tl, t0 = [], 0.8
        for lid, s, extra in LINES: d = len(s) * 0.07; tl.append((lid, t0, t0 + d)); t0 += d + 1.2 + extra
        total = t0
    else:
        tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
