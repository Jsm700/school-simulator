# Филмче „Многообразие на едносемеделните растения“ (7 кл., биология, Клет, урок 21)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES
from myth import scene_myth, scene_reveal

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Многообразие на едносемеделните растения"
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
    if x0 <= tx <= x0 + w: sx, sy = tx, (top - 3 if ty < y else bot + 3)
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


WHEAT = (0.88, 0.70, 0.30); DWHEAT = (0.70, 0.52, 0.18); TULIP = (0.90, 0.20, 0.25); KREM = (0.65, 0.35, 0.80)

def tulip(cx, x, y, s, k, col=TULIP, stemlen=1.0):
    if k <= 0: return
    stem(cx, [(x, y + 150 * s * stemlen), (x, y)], k, GREEN, 6 * s)
    ell(cx, x - 22 * s, y + 90 * s, 14 * s, 55 * s, 0.35); fill_stroke(cx, GREEN, k)
    ell(cx, x + 22 * s, y + 100 * s, 14 * s, 50 * s, -0.35); fill_stroke(cx, GREEN, k)
    for dx, rot in ((-16, 0.25), (16, -0.25), (0, 0)):
        ell(cx, x + dx * s, y - 25 * s, 20 * s, 40 * s, rot); fill_stroke(cx, col if dx else mix(col, WHITE, 0.15), k)

def lily(cx, x, y, s, k):
    if k <= 0: return
    stem(cx, [(x, y + 150 * s), (x, y)], k, GREEN, 5 * s)
    for i in range(3): leaf(cx, x, y + (40 + 35 * i) * s, 50 * s, -2.6 if i % 2 else -0.5, k)
    for i in range(6):
        a = -math.pi / 2 + (i - 2.5) * 0.42
        ell(cx, x + math.cos(a) * 32 * s, y - 10 * s + math.sin(a) * 32 * s, 34 * s, 11 * s, a); fill_stroke(cx, WHITE, k, MUTED)
    for i in range(6):
        a = -math.pi / 2 + (i - 2.5) * 0.25; cx.set_source_rgba(*YEL, k)
        cx.arc(x + math.cos(a) * 45 * s, y - 10 * s + math.sin(a) * 45 * s, 4 * s, 0, 2 * math.pi); cx.fill()

def ear(cx, x, y, s, k, awns=0.0, col=WHEAT):
    """клас: зърна по оста, awns — дължина на осилите"""
    if k <= 0: return
    stem(cx, [(x, y + 160 * s), (x, y)], k, mix(col, GREEN, 0.3), 4 * s)
    for i in range(9):
        yy = y - i * 12 * s
        for sd in (-1, 1):
            ell(cx, x + sd * 8 * s, yy, 6 * s, 10 * s, sd * 0.4); fill_stroke(cx, col, k, DWHEAT, 1)
            if awns > 0:
                cx.set_source_rgba(*DWHEAT, k); cx.set_line_width(1.2); cx.move_to(x + sd * 10 * s, yy - 6 * s); cx.line_to(x + sd * (14 + 10 * awns) * s, yy - (14 + 40 * awns) * s); cx.stroke()

def rice(cx, x, y, s, k):
    if k <= 0: return
    stem(cx, [(x, y + 160 * s), (x, y)], k, GREEN, 4 * s)
    for j in range(5):
        cx.set_source_rgba(*mix(GREEN, WHEAT, 0.6), k); cx.set_line_width(2); cx.move_to(x, y)
        ex, ey = x + (j - 2) * 14 * s + 30 * s, y + (20 + j * 10) * s; cx.curve_to(x + 10 * s, y - 30 * s, ex, ey - 40 * s, ex, ey); cx.stroke()
        for q in range(4): ell(cx, lerp(x + 10 * s, ex, (q + 1) / 4), lerp(y - 15 * s, ey, (q + 1) / 4), 4 * s, 7 * s); fill(cx, WHEAT, k)

def corn_plant(cx, x, y, s, k, labels=0.0):
    if k <= 0: return
    stem(cx, [(x, y + 220 * s), (x, y - 120 * s)], k, GREEN, 9 * s)
    for i, (dy, a) in enumerate(((150, -2.5), (90, -0.6), (30, -2.6), (-30, -0.55))): leaf(cx, x, y + dy * s, 110 * s, a, k, LGREEN)
    for j in range(5):  # метлица
        cx.set_source_rgba(*WHEAT, k); cx.set_line_width(3 * s); cx.move_to(x, y - 120 * s)
        cx.line_to(x + (j - 2) * 22 * s, y - (170 + 15 * (j % 2)) * s); cx.stroke()
    ell(cx, x + 26 * s, y + 40 * s, 18 * s, 50 * s, -0.3); fill_stroke(cx, LGREEN, k)  # кочан
    for j in range(6):
        cx.set_source_rgba(0.72, 0.45, 0.25, k); cx.set_line_width(1.5); cx.move_to(x + 36 * s, y - 2 * s)
        cx.line_to(x + (44 + j * 6) * s, y - (40 + j * 4) * s); cx.stroke()

def stalk(cx, x, y, h, k, show=0.0):
    """житно стъбло с възли; show — разрез"""
    if k <= 0: return
    cx.set_source_rgba(*mix(GREEN, WHEAT, 0.4), k); rrect(cx, x - 14, y - h, 28, h, 8); cx.fill()
    for i in range(1, 4):
        yy = y - h * i / 4; cx.set_source_rgba(*DGREEN, k); rrect(cx, x - 18, yy - 7, 36, 14, 6); cx.fill()
    if show > 0:
        cx.set_source_rgba(*PAPER, show * k); rrect(cx, x - 8, y - h * 3 / 4 + 10, 16, h / 4 - 20, 6); cx.fill()

def leafvein(cx, x, y, k, kind):
    if k <= 0: return
    if kind == "par":
        ell(cx, x, y, 40, 120); fill_stroke(cx, LGREEN, k, GREEN, 3)
        cx.set_source_rgba(*DGREEN, k); cx.set_line_width(2)
        for dx in (-24, -12, 0, 12, 24):
            cx.move_to(x + dx * 0.3, y + 115); cx.curve_to(x + dx, y + 40, x + dx, y - 40, x + dx * 0.2, y - 115); cx.stroke()
    else:
        ell(cx, x, y, 70, 105); fill_stroke(cx, LGREEN, k, GREEN, 3)
        cx.set_source_rgba(*DGREEN, k); cx.set_line_width(3); cx.move_to(x, y + 100); cx.line_to(x, y - 100); cx.stroke(); cx.set_line_width(2)
        for i in range(5):
            yy = y + 70 - i * 35
            for sd in (-1, 1):
                cx.move_to(x, yy); cx.line_to(x + sd * 50, yy - 30); cx.stroke()
                cx.move_to(x + sd * 25, yy - 15); cx.line_to(x + sd * 40, yy + 5); cx.stroke()

def plant_icon(cx, name, x, y, k):
    if name == "лале": tulip(cx, x, y - 30, 0.55, k)
    elif name == "бял крем": lily(cx, x, y - 30, 0.55, k)
    elif name == "пшеница": ear(cx, x, y - 20, 0.55, k)
    elif name == "ръж": ear(cx, x, y - 20, 0.55, k, 1.0, mix(WHEAT, GREEN, 0.25))
    elif name == "ориз": rice(cx, x - 10, y - 40, 0.55, k)
    elif name == "царевица": corn_plant(cx, x, y - 10, 0.3, k)

# ---------- 1. Един семедел ----------
def scene_seed(cx, t, T):
    header(cx, SUBJ, TITLE, "Един семедел")
    k = ap(t, 0.2) * (1 - ap(t, T["a2"][0], 0.4))
    if k > 0:
        bean(cx, 380, 330, k, split=ap(t, at(T, "a1", 0.15), 1.0), coat=0, s=0.9)
        text(cx, "фасул: 2 семедела", 380, 540, 30, MUTED, k, "c")
        corn(cx, 900, 330, ap(t, at(T, "a1", 0.35)) * k, s=1.0)
        text(cx, "царевица: 1 семедел", 900, 540, 30, ACCENT, ap(t, at(T, "a1", 0.4)) * k, "c")
        text(cx, "едносемеделни", 900, 620, 44, GREEN, ap(t, at(T, "a1", 0.8)) * k, "c")
    if t > T["a2"][0]:
        k2 = ap(t, T["a2"][0] + 0.1) * (1 - ap(t, T["a3"][0], 0.4))
        text(cx, "≈ 1/4 от цветните растения", 640, 200, 36, INK, k2, "c")
        for i, s in enumerate(("палми", "орхидеи", "банани")): text(cx, s, 340 + i * 300, 290, 32, MUTED, ap(t, at(T, "a2", 0.35 + 0.08 * i)) * k2, "c")
        for i, (s, col) in enumerate((("Кремови", KREM), ("Житни", DWHEAT))):
            kk = ap(t, at(T, "a2", 0.75 + 0.08 * i)) * k2; X = 260 + i * 460
            card(cx, X, 360, 300, 260, kk, col)
            text(cx, s, X + 150, 410, 36, col, kk, "c")
            (tulip if i == 0 else ear)(cx, X + 150, 470, 0.5, kk)
    if t > T["a3"][0]:
        k3 = ap(t, T["a3"][0] + 0.1)
        leafvein(cx, 400, 340, ap(t, at(T, "a3", 0.15)) * k3, "net"); text(cx, "шипка — мрежа", 400, 510, 30, MUTED, ap(t, at(T, "a3", 0.2)) * k3, "c")
        leafvein(cx, 880, 340, ap(t, at(T, "a3", 0.4)) * k3, "par"); text(cx, "лале — успоредни жилки", 880, 510, 30, GREEN, ap(t, at(T, "a3", 0.45)) * k3, "c")
        cx.set_source_rgba(*GREEN, 0.12 * ap(t, at(T, "a3", 0.8))); rrect(cx, 240, 560, 800, 80, 18); cx.fill()
        text(cx, "успоредно жилкуване = едносемеделно", 640, 612, 32, GREEN, ap(t, at(T, "a3", 0.8)), "c")

# ---------- 2. Кремови ----------
def scene_krem(cx, t, T):
    header(cx, SUBJ, TITLE, "Семейство Кремови")
    k = ap(t, 0.2)
    if t < T["b2"][0]:
        text(cx, "≈ 700 вида · Северно полукълбо · многогодишни треви", 640, 190, 28, INK, ap(t, at(T, "b1", 0.1)), "c")
        tulip(cx, 380, 300, 1.0, ap(t, at(T, "b1", 0.4)), stemlen=1.0)
        kb = ap(t, at(T, "b1", 0.65))
        if kb > 0:  # луковица
            cx.set_source_rgba(*SOIL, 0.35 * kb); cx.rectangle(240, 470, 280, 140); cx.fill()
            ell(cx, 380, 510, 45, 40); fill_stroke(cx, (0.85, 0.70, 0.50), kb, BROWN, 3)
            for j in range(5): cx.set_source_rgba(*BROWN, kb); cx.set_line_width(2); cx.move_to(360 + j * 10, 548); cx.line_to(350 + j * 12, 590); cx.stroke()
            label(cx, "луковица", 620, 520, 425, 510, kb, BROWN, 28, "l")
        lily(cx, 900, 320, 1.0, ap(t, at(T, "b1", 0.3))); text(cx, "бял крем", 900, 520, 28, MUTED, ap(t, at(T, "b1", 0.3)), "c")
    else:
        # цвят на лалето отблизо
        X, Y = 420, 380
        for i in range(6):
            a = i * math.pi / 3
            ell(cx, X + math.cos(a) * 95, Y + math.sin(a) * 95, 95, 45, a); fill_stroke(cx, TULIP, ap(t, at(T, "b2", 0.1)))
        kt = ap(t, at(T, "b2", 0.3))
        for i in range(6):
            a = i * math.pi / 3 + 0.5; cx.set_source_rgba(*INK, kt); cx.set_line_width(3)
            cx.move_to(X, Y); cx.line_to(X + math.cos(a) * 55, Y + math.sin(a) * 55); cx.stroke(); ell(cx, X + math.cos(a) * 58, Y + math.sin(a) * 58, 9, 5, a); fill(cx, (0.3, 0.2, 0.15), kt)
        kp = ap(t, at(T, "b2", 0.45))
        cx.new_path(); cx.arc(X, Y, 22, 0, 2 * math.pi); fill_stroke(cx, LGREEN, kp, GREEN, 3)
        for i in range(3): a = i * 2 * math.pi / 3 - math.pi / 2; ell(cx, X + math.cos(a) * 18, Y + math.sin(a) * 18, 10, 6, a); fill(cx, YEL, kp)
        rows = [("6 листчета", 0.1), ("6 тичинки", 0.3), ("1 плодник, триделно близалце", 0.45), ("плод — кутийка", 0.75)]
        for i, (s, f) in enumerate(rows): text(cx, s, 700, 250 + i * 70, 32, INK if i < 3 else ACCENT, ap(t, at(T, "b2", f)))
        kk = ap(t, at(T, "b2", 0.78))
        if kk > 0:
            ell(cx, 1050, 590, 30, 50); fill_stroke(cx, (0.70, 0.62, 0.35), kk, BROWN, 3)
            for j in (-1, 0, 1): cx.set_source_rgba(*BROWN, kk); cx.set_line_width(2); cx.move_to(1050 + j * 14, 545); cx.line_to(1050 + j * 14, 635); cx.stroke()

# ---------- 3. Житни ----------
def scene_zhitni(cx, t, T):
    header(cx, SUBJ, TITLE, "Семейство Житни")
    if t < T["c2"][0]:
        text(cx, "≈ 11 000 вида", 640, 200, 44, DWHEAT, ap(t, at(T, "c1", 0.1)), "c")
        k = ap(t, at(T, "c1", 0.35))
        if k > 0:
            cx.set_source_rgba(*LGREEN, 0.5 * k); cx.rectangle(140, 450, 1000, 160); cx.fill()
            for i in range(60):
                x = 150 + i * 16.5; h = 60 + 30 * math.sin(i * 1.7) + 10 * math.sin(t * 2 + i)
                cx.set_source_rgba(*mix(GREEN, WHEAT, 0.5 + 0.3 * math.sin(i)), k); cx.set_line_width(3); cx.move_to(x, 460); cx.line_to(x + 8 * math.sin(t * 1.5 + i * 0.3), 460 - h); cx.stroke()
            text(cx, "≈ 1/5 от растителността: степи, прерии, савани", 640, 330, 30, INK, ap(t, at(T, "c1", 0.6)), "c")
        return
    if t < T["c3"][0]:
        k = ap(t, at(T, "c2", 0.05))
        stalk(cx, 330, 610, 400, k, ap(t, at(T, "c2", 0.3)))
        label(cx, "възел", 160, 320, 310, 310, ap(t, at(T, "c2", 0.35)), DGREEN, 26)
        label(cx, "кухо", 520, 260, 338, 280, ap(t, at(T, "c2", 0.3)), INK, 26)
        label(cx, "междувъзлие", 160, 450, 316, 430, ap(t, at(T, "c2", 0.45)), INK, 26)
        kl = ap(t, at(T, "c2", 0.6))
        if kl > 0:
            ell(cx, 380, 320, 120, 14, -0.9); fill_stroke(cx, GREEN, kl)
            label(cx, "дълъг тесен лист обхваща стъблото", 760, 300, 400, 300, kl, GREEN, 26, "l")
        ke = ap(t, at(T, "c2", 0.85))
        if ke > 0:
            ear(cx, 960, 430, 1.0, ke); label(cx, "плод — зърно", 690, 440, 944, 420, ke, DWHEAT, 30, "l")
        return
    if t < T["c4"][0]:
        k = ap(t, at(T, "c3", 0.05))
        ear(cx, 400, 340, 1.4, k)
        for j in range(4):
            ky = ap(t, at(T, "c3", 0.45 + 0.05 * j))
            cx.set_source_rgba(*DWHEAT, ky); cx.set_line_width(2); cx.move_to(420, 250 + j * 40); cx.line_to(470, 270 + j * 40); cx.stroke()
            ell(cx, 470, 278 + j * 40, 6, 9); fill(cx, (0.55, 0.40, 0.15), ky)
        kw = ap(t, at(T, "c3", 0.3))
        for j in range(12):
            ph = (t * 160 + j * 70) % 520
            cx.set_source_rgba(*WHEAT, kw); cx.arc(480 + ph, 250 + (j % 5) * 50 + 15 * math.sin(t * 3 + j), 4, 0, 2 * math.pi); cx.fill()
        for i in range(3):
            cx.set_source_rgba(*BLUE, 0.5 * kw); cx.set_line_width(3); cx.move_to(560, 220 + i * 60)
            cx.curve_to(640, 200 + i * 60, 700, 240 + i * 60, 760, 220 + i * 60); cx.stroke()
        kp = ap(t, at(T, "c3", 0.75))
        if kp > 0:
            for j in range(9):
                a = -0.6 + j * 0.15; cx.set_source_rgba(1, 1, 1, kp); cx.set_line_width(3); cx.move_to(1000, 400); cx.line_to(1000 + 80 * math.cos(a), 400 + 80 * math.sin(a)); cx.stroke()
                cx.set_source_rgba(*MUTED, kp); cx.set_line_width(1.5); cx.move_to(1000, 400); cx.line_to(1000 + 80 * math.cos(a), 400 + 80 * math.sin(a)); cx.stroke()
            text(cx, "близалца като перца", 1000, 520, 26, INK, kp, "c")
        text(cx, "опрашване от вятъра", 640, 640, 36, BLUE, ap(t, at(T, "c3", 0.35)), "c")
        text(cx, "тичинки на дълги дръжки", 400, 600, 22, MUTED, ap(t, at(T, "c3", 0.55)), "c")
        return
    k = ap(t, at(T, "c4", 0.05))
    ear(cx, 260, 330, 1.2, k); text(cx, "пшеница — клас", 260, 560, 28, INK, k, "c")
    ear(cx, 520, 330, 1.2, ap(t, at(T, "c4", 0.15)), 1.0, mix(WHEAT, GREEN, 0.25)); text(cx, "ръж — клас", 520, 560, 28, INK, ap(t, at(T, "c4", 0.15)), "c")
    kc = ap(t, at(T, "c4", 0.4))
    corn_plant(cx, 920, 360, 1.0, kc)
    label(cx, "метлица с тичинки", 1130, 200, 925, 215, ap(t, at(T, "c4", 0.5)), DWHEAT, 24, "c")
    label(cx, "кочан; „косми“ = близалца", 1100, 520, 975, 330, ap(t, at(T, "c4", 0.7)), (0.72, 0.45, 0.25), 24, "c")

# ---------- 4. Значение ----------
def scene_use(cx, t, T):
    header(cx, SUBJ, TITLE, "Житните хранят човечеството")
    items = [("пшеница", 0.15), ("ориз", 0.22), ("царевица", 0.29), ("ечемик", 0.36), ("овес", 0.43)]
    for i, (s, f) in enumerate(items):
        kk = ap(t, at(T, "d1", f)); X = 170 + i * 235
        card(cx, X - 100, 170, 200, 250, kk)
        if s == "ориз": rice(cx, X - 10, 230, 0.6, kk)
        elif s == "царевица": corn_plant(cx, X, 260, 0.3, kk)
        else: ear(cx, X, 250, 0.6, kk, 0.8 if s == "ечемик" else 0, WHEAT if s != "овес" else mix(WHEAT, WHITE, 0.3))
        text(cx, s, X, 400, 26, INK, kk, "c")
    text(cx, "захарна тръстика → захар", 400, 520, 30, ACCENT, ap(t, at(T, "d1", 0.65)), "c")
    text(cx, "бамбук → мебели, къщи", 900, 520, 30, ACCENT, ap(t, at(T, "d1", 0.82)), "c")

# ---------- 5. Грешка ----------
def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай")
    k = ap(t, at(T, "m1", 0.1))
    text(cx, "Някой е написал:", 640, 200, 28, MUTED, k, "c")
    text(cx, "„Житните се опрашват от пчели,", 640, 270, 36, BAD if t > at(T, "m1", 0.8) else INK, k, "c")
    text(cx, "защото имат красиви цветове.“", 640, 320, 36, BAD if t > at(T, "m1", 0.8) else INK, k, "c")
    text(cx, "Грешно!", 640, 400, 44, BAD, ap(t, at(T, "m1", 0.85)), "c")
    k2 = ap(t, at(T, "m2", 0.1))
    if k2 > 0:
        cx.set_source_rgba(*OK, 0.12 * k2); rrect(cx, 190, 450, 900, 160, 20); cx.fill()
        text(cx, "дребни цветове без ярки венчелистчета", 640, 510, 30, INK, k2, "c")
        text(cx, "→ опрашва ги вятърът", 640, 570, 36, OK, ap(t, at(T, "m2", 0.6)), "c")

# ---------- 6. Спри и помисли ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    c0, c1 = T["s1"][1], T["s2"][0]
    names = ["лале", "пшеница", "бял крем", "ориз", "царевица", "ръж"]
    fam = [0, 1, 0, 1, 1, 1]; famn = [("Кремови", KREM), ("Житни", DWHEAT)]
    order = {"лале": 0.05, "бял крем": 0.2, "пшеница": 0.45, "ориз": 0.55, "царевица": 0.65, "ръж": 0.78}
    if t > c1 - 0.3:
        for j, (s, col) in enumerate(famn):
            kk = ap(t, c1 - 0.2); X = 70 + j * 400; W = 360 if j == 0 else 780
            cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, X if j == 0 else 450, 420, W, 280, 20); cx.fill()
            text(cx, s, (X + 180) if j == 0 else 840, 465, 32, col, kk, "c")
    slots = {0: [(160, 590), (340, 590)], 1: [(540, 590), (720, 590), (900, 590), (1080, 590)]}
    used = {0: 0, 1: 0}
    for i, s in enumerate(names):
        kk = ap(t, at(T, "s1", 0.15 + 0.06 * i))
        sx, sy = 140 + i * 200, 270
        tx, ty = slots[fam[i]][used[fam[i]]]; used[fam[i]] += 1
        a = ap(t, at(T, "s2", order[s]), 0.8); X = lerp(sx, tx, ease(a)); Y = lerp(sy, ty - 20, ease(a)); sc = lerp(0.9, 0.7, a)
        cx.save(); cx.translate(X, Y); cx.scale(sc, sc)
        card(cx, -90, -110, 180, 230, kk); plant_icon(cx, s, 0, -10, kk); text(cx, s, 0, 100, 26, INK, kk, "c")
        cx.restore()
    kr = ap(t, at(T, "s1", 0.6)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        text(cx, "Кремови или Житни?", 640, 480, 36, INK, kr, "c")
        pause_icon(cx, 380, 540, 34, kr); text(cx, "Спри филмчето и опитай сам", 430, 570, 28, VIOLET, kr)
        Xc, Yc, R = 980, 560, 40
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(9); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 13, 36, VIOLET, kr, "c")

# ---------- 7. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    text(cx, "1 семедел · успоредно жилкуване", 640, 175, 32, GREEN, ap(t, at(T, "x1", 0.08)), "c")
    cols = [("Кремови", KREM, ["луковица или коренище", "6 листчета, 6 тичинки", "плод кутийка"], 0.3),
            ("Житни", DWHEAT, ["кухо стъбло с възли", "опрашване от вятъра", "плод зърно"], 0.55)]
    for j, (s, col, rows, f) in enumerate(cols):
        kk = ap(t, at(T, "x1", f)); X = 180 + j * 480
        cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, X, 215, 440, 260, 20); cx.fill()
        text(cx, s, X + 220, 265, 34, col, kk, "c")
        for i, r in enumerate(rows): text(cx, r, X + 220, 330 + i * 52, 26, INK, ap(t, at(T, "x1", f + 0.05 + 0.04 * i)), "c")
    text(cx, "Сега е твой ред!", 640, 560, 66, VIOLET, ap(t, at(T, "x1", 0.88)), "c")
    text(cx, "След края: бутонът „Опит на живо“", 640, 630, 28, BLUE, ap(t, at(T, "x1", 0.93)), "c")

SCENES = [(["a1", "a2", "a3"], scene_seed), (["mf1"], scene_myth), (["b1", "b2"], scene_krem), (["c1", "c2", "c3", "c4"], scene_zhitni),
          (["d1"], scene_use), (["m1", "m2"], scene_err), (["s1", "s2"], scene_you), (["mf2"], scene_reveal), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
