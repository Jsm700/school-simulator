# Рисунки за „Царство Гъби“: горски разрез (гъба отгоре, мицел в почвата), видове гъби, хляб, тесто, мая, клетки, бръмбар, заек, хифи, спори
import math, os, random, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_D, "..", "7-bel-uslovno"))
from engine import *
import art

CAP = (0.56, 0.32, 0.16); CAP_HI = (0.72, 0.46, 0.24); STEM = (0.95, 0.90, 0.78); STEM_NET = (0.82, 0.74, 0.58)
SOIL = (0.47, 0.34, 0.24); SOIL_D = (0.36, 0.26, 0.18); GRASS = (0.38, 0.62, 0.30); MOSS = (0.30, 0.52, 0.26)
HYPHA = (0.97, 0.96, 0.90); NUC = (0.55, 0.38, 0.68); CYTO = (0.98, 0.94, 0.80); CHITIN = (0.62, 0.42, 0.20)
GLYCO = (0.90, 0.55, 0.22); LEAFG = (0.30, 0.62, 0.30); MOLD = (0.38, 0.58, 0.42); FUN = (0.55, 0.35, 0.70)
OUT = INK

def _zero(L):
    return any(n in L and isinstance(L[n], (int, float)) and L[n] <= 0.01 for n in ('s', 'r', 'w', 'rx'))

def _o(cx, k, lw=2.5, col=OUT):
    cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.stroke()

def _fill(cx, col, k, out=2.5):
    cx.set_source_rgba(*col, k)
    if out: cx.fill_preserve(); _o(cx, k, out)
    else: cx.fill()

def circle(cx, x, y, r, col, k, out=2.5):
    if k <= 0 or _zero(locals()): return
    cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); _fill(cx, col, k, out)

def ellipse(cx, x, y, rx, ry, col, k, out=2.5, rot=0.0):
    if k <= 0 or _zero(locals()): return
    cx.new_path(); cx.save(); cx.translate(x, y); cx.rotate(rot); cx.scale(rx, ry); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); _fill(cx, col, k, out)

def pop(k):
    """еластично появяване 0..1 → мащаб (с лек отскок)"""
    if k <= 0: return 0.0
    if k >= 1: return 1.0
    c = 1.70158; k -= 1
    return k * k * ((c + 1) * k + c) + 1

def scaled(cx, x, y, s):
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.translate(-x, -y)

# ---------- фон: гора ----------
GROUND = 470

def sky(cx, k=1.0, y1=GROUND, warm=0.0):
    g = cairo.LinearGradient(0, 106, 0, y1)
    g.add_color_stop_rgba(0, *mix((0.72, 0.86, 0.95), (0.98, 0.86, 0.66), warm), k); g.add_color_stop_rgba(1, *mix((0.92, 0.96, 0.90), (0.99, 0.94, 0.82), warm), k)
    cx.new_path(); cx.rectangle(0, 106, 1280, y1 - 106); cx.set_source(g); cx.fill()

def far_trees(cx, y, k, col=(0.58, 0.72, 0.55), seed=3, n=14):
    rnd = random.Random(seed)
    for i in range(n):
        x = i * 1280 / (n - 1) + rnd.uniform(-30, 30); h = rnd.uniform(140, 230); w = h * 0.38
        cx.new_path(); cx.move_to(x, y - h); cx.line_to(x + w / 2, y); cx.line_to(x - w / 2, y); cx.close_path()
        cx.set_source_rgba(*col, k); cx.fill()

def tree(cx, x, y, s, k, col=(0.32, 0.58, 0.30)):
    if k <= 0 or _zero(locals()): return
    cx.new_path(); cx.move_to(x - 0.07 * s, y); cx.line_to(x - 0.05 * s, y - 0.55 * s); cx.line_to(x + 0.05 * s, y - 0.55 * s); cx.line_to(x + 0.07 * s, y); cx.close_path()
    _fill(cx, (0.48, 0.32, 0.20), k)
    for dx, dy, r in ((-0.18, -0.62, 0.22), (0.18, -0.64, 0.22), (0, -0.82, 0.27), (0, -0.6, 0.2)):
        circle(cx, x + dx * s, y + dy * s, r * s, col, k, 0)
    for dx, dy, r in ((-0.18, -0.62, 0.22), (0.18, -0.64, 0.22), (0, -0.82, 0.27)):
        cx.new_path(); cx.arc(x + dx * s, y + dy * s, r * s, math.pi * 0.9, math.pi * 2.1); _o(cx, k * 0.5, 2.5)

def grass_line(cx, y, k, x0=0, x1=1280, col=GRASS, seed=1):
    if k <= 0 or _zero(locals()): return
    cx.new_path(); cx.rectangle(x0, y - 6, x1 - x0, 12); cx.set_source_rgba(*col, k); cx.fill()
    rnd = random.Random(seed); cx.set_line_width(3); cx.set_line_cap(1)
    x = x0
    while x < x1:
        h = rnd.uniform(8, 20); cx.move_to(x, y); cx.line_to(x + rnd.uniform(-5, 5), y - h); x += rnd.uniform(6, 14)
    cx.set_source_rgba(*mix(col, (0.2, 0.4, 0.2), 0.3), k); cx.stroke()

def soil(cx, y, k, x0=0, x1=1280, y1=720, seed=2, clear=0.0):
    """разрез на почвата; clear = 0..1 почвата изсветлява (да се види мицелът)"""
    if k <= 0 or _zero(locals()): return
    col = mix(SOIL, (0.62, 0.50, 0.38), clear)
    cx.new_path(); cx.rectangle(x0, y, x1 - x0, y1 - y); cx.set_source_rgba(*col, k); cx.fill()
    rnd = random.Random(seed)
    for i in range(int((x1 - x0) * (y1 - y) / 2200)):
        px, py = rnd.uniform(x0, x1), rnd.uniform(y + 10, y1); r = rnd.uniform(2, 7)
        cx.new_path(); cx.arc(px, py, r, 0, 2 * math.pi); cx.set_source_rgba(*mix(SOIL_D, col, 0.3 + 0.5 * clear), k * 0.7); cx.fill()
    for i in range(5):  # камъчета
        px, py = rnd.uniform(x0 + 40, x1 - 40), rnd.uniform(y + 60, y1 - 20)
        ellipse(cx, px, py, rnd.uniform(14, 26), rnd.uniform(9, 14), mix((0.62, 0.60, 0.56), col, 0.3 * clear), k * (1 - 0.5 * clear), 0)

def moss(cx, x, y, w, k):
    if k <= 0 or _zero(locals()): return
    rnd = random.Random(int(x))
    for i in range(int(w / 14)):
        circle(cx, x - w / 2 + i * 14 + rnd.uniform(-3, 3), y - rnd.uniform(0, 6), rnd.uniform(8, 13), mix(MOSS, GRASS, rnd.random()), k, 0)

# ---------- гъби ----------
def boletus(cx, x, y, s, k, gills=0.0, squash=1.0, wave=0.0):
    """манатарка: (x, y) — основата на пънчето; gills — поглед отдолу; wave — маха с шапката"""
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100 * squash)
    # пънче (дебело, с мрежа)
    cx.new_path(); cx.move_to(-22, 0); cx.curve_to(-38, -20, -30, -48, -16, -62); cx.line_to(16, -62); cx.curve_to(30, -48, 38, -20, 22, 0); cx.close_path()
    _fill(cx, STEM, k)
    cx.set_source_rgba(*STEM_NET, k * 0.8); cx.set_line_width(1.5)
    for i in range(5):
        cx.move_to(-20 + i * 9, -6); cx.curve_to(-22 + i * 9, -25, -14 + i * 7, -45, -12 + i * 6, -58); cx.stroke()
    cx.save(); cx.translate(0, -60); cx.rotate(0.18 * math.sin(wave))
    # шапка
    cx.new_path(); cx.move_to(-56, 2); cx.curve_to(-60, -40, -20, -58, 0, -58); cx.curve_to(20, -58, 60, -40, 56, 2); cx.curve_to(30, 10, -30, 10, -56, 2); cx.close_path()
    _fill(cx, CAP, k)
    cx.new_path(); cx.move_to(-38, -22); cx.curve_to(-30, -40, -10, -48, 8, -48); cx.set_source_rgba(*CAP_HI, k); cx.set_line_width(7); cx.set_line_cap(1); cx.stroke()
    if gills > 0:  # тръбички/ламели отдолу
        cx.new_path(); cx.move_to(-54, 2); cx.curve_to(-30, 14, 30, 14, 54, 2); cx.curve_to(30, -2, -30, -2, -54, 2); cx.close_path(); _fill(cx, (0.88, 0.80, 0.52), k * gills, 2)
        cx.set_source_rgba(*(0.60, 0.48, 0.25), k * gills); cx.set_line_width(1.2)
        for i in range(13): xx = -48 + i * 8; cx.move_to(xx, 3); cx.line_to(xx * 0.3, 8); cx.stroke()
    cx.restore(); cx.restore()

def amanita(cx, x, y, s, k):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.move_to(-10, 0); cx.line_to(-8, -70); cx.line_to(8, -70); cx.line_to(10, 0); cx.close_path(); _fill(cx, (0.98, 0.97, 0.92), k)
    cx.new_path(); cx.move_to(-14, -46); cx.curve_to(-6, -40, 6, -40, 14, -46); cx.line_to(10, -40); cx.curve_to(4, -36, -4, -36, -10, -40); cx.close_path(); _fill(cx, (0.98, 0.97, 0.92), k, 1.5)
    cx.new_path(); cx.move_to(-52, -66); cx.curve_to(-50, -110, 50, -110, 52, -66); cx.curve_to(20, -60, -20, -60, -52, -66); cx.close_path(); _fill(cx, (0.86, 0.15, 0.12), k)
    for dx, dy, r in ((-28, -82, 6), (-6, -96, 7), (20, -86, 6), (34, -74, 4), (-38, -70, 4), (4, -76, 5)): circle(cx, dx, dy, r, (1, 1, 1), k, 0)
    cx.restore()

def chanterelle(cx, x, y, s, k):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.move_to(-10, 0); cx.curve_to(-12, -30, -40, -55, -48, -70); cx.curve_to(-20, -80, 20, -80, 48, -70); cx.curve_to(40, -55, 12, -30, 10, 0); cx.close_path(); _fill(cx, (0.97, 0.72, 0.18), k)
    cx.set_source_rgba(0.80, 0.52, 0.10, k); cx.set_line_width(1.5)
    for i in range(6): cx.move_to(-30 + i * 12, -68); cx.line_to(-4 + i * 2, -20); cx.stroke()
    cx.restore()

def parasol(cx, x, y, s, k):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.move_to(-6, 0); cx.line_to(-4, -120); cx.line_to(4, -120); cx.line_to(6, 0); cx.close_path(); _fill(cx, (0.92, 0.86, 0.74), k)
    ellipse(cx, 0, -4, 12, 6, (0.92, 0.86, 0.74), k, 2)
    cx.new_path(); cx.move_to(-62, -112); cx.curve_to(-40, -150, 40, -150, 62, -112); cx.curve_to(30, -106, -30, -106, -62, -112); cx.close_path(); _fill(cx, (0.90, 0.82, 0.68), k)
    circle(cx, 0, -138, 10, (0.55, 0.40, 0.25), k, 0)
    rnd = random.Random(4)
    for i in range(14):
        a = rnd.uniform(-2.6, -0.5); r = rnd.uniform(20, 50); cx.new_path(); cx.arc(r * math.cos(a), -112 + r * math.sin(a) * 0.55, 3, 0, 2 * math.pi); cx.set_source_rgba(0.55, 0.40, 0.25, k); cx.fill()
    cx.restore()

def puffball(cx, x, y, s, k):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.move_to(-30, 0); cx.curve_to(-50, -40, -30, -80, 0, -80); cx.curve_to(30, -80, 50, -40, 30, 0); cx.close_path(); _fill(cx, (0.96, 0.94, 0.88), k)
    for dx, dy in ((-12, -60), (8, -66), (18, -44), (-20, -36), (2, -40)): circle(cx, dx, dy, 3, (0.80, 0.76, 0.66), k, 0)
    cx.restore()

def mold_tuft(cx, x, y, s, k, t=0.0):
    """плесен под лупа: нишки със спорови главички"""
    if k <= 0 or _zero(locals()): return
    rnd = random.Random(int(x * 7 + y))
    for i in range(7):
        a = -math.pi / 2 + rnd.uniform(-0.7, 0.7); L = s * rnd.uniform(0.6, 1.0) * k
        ex, ey = x + L * math.cos(a), y + L * math.sin(a)
        cx.new_path(); cx.move_to(x + rnd.uniform(-8, 8), y); cx.curve_to(x, y - L * 0.4, ex, ey + L * 0.3, ex, ey); _o(cx, k, 2, (0.75, 0.80, 0.72))
        circle(cx, ex, ey, s * 0.07 * k, mix(MOLD, (0.25, 0.35, 0.30), rnd.random()), k, 0)

# ---------- храна и бит ----------
def bread(cx, x, y, s, k, mold=0.0):
    """филия хляб; mold 0..1 — плесента расте от няколко центъра"""
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.move_to(-50, 40); cx.line_to(-50, -20); cx.curve_to(-62, -30, -60, -62, -30, -62); cx.curve_to(-15, -78, 15, -78, 30, -62); cx.curve_to(60, -62, 62, -30, 50, -20); cx.line_to(50, 40); cx.close_path()
    _fill(cx, (0.78, 0.52, 0.26), k)
    cx.new_path(); cx.move_to(-42, 33); cx.line_to(-42, -18); cx.curve_to(-52, -26, -50, -52, -28, -52); cx.curve_to(-14, -66, 14, -66, 28, -52); cx.curve_to(50, -52, 52, -26, 42, -18); cx.line_to(42, 33); cx.close_path()
    cx.set_source_rgba(0.98, 0.91, 0.74, k); cx.fill()
    rnd = random.Random(7)
    for i in range(18): circle(cx, rnd.uniform(-36, 36), rnd.uniform(-48, 26), rnd.uniform(1.5, 3), (0.88, 0.78, 0.58), k, 0)
    if mold > 0:
        for cxy, ph in (((-18, -20), 0.0), ((20, 10), 0.25), ((-10, 22), 0.45), ((22, -38), 0.6)):
            g = max(0.0, min(1.0, (mold - ph) / 0.5))
            if g <= 0: continue
            R = 24 * g
            for j in range(22):
                a = j * 2.4; r = R * math.sqrt((j + 1) / 22)
                circle(cx, cxy[0] + r * math.cos(a), cxy[1] + r * math.sin(a), 4 + 3 * g, mix((0.55, 0.70, 0.55), (0.25, 0.42, 0.32), (j % 3) / 2), k * min(1, g * 2), 0)
            circle(cx, cxy[0], cxy[1], R * 0.4, (0.90, 0.95, 0.90), k * 0.6 * g, 0)
    cx.restore()

def dough_bowl(cx, x, y, s, k, rise=0.0, t=0.0):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    h = 20 + 40 * rise
    cx.new_path(); cx.move_to(-56, -8); cx.curve_to(-60, -8 - h, 60, -8 - h, 56, -8); cx.close_path(); _fill(cx, (0.99, 0.94, 0.80), k)
    for i in range(int(6 * rise)):
        bx = -30 + i * 12; by = -14 - h * 0.4 - 6 * math.sin(i * 2.1)
        cx.new_path(); cx.arc(bx, by, 3 + 2 * math.sin(t * 3 + i) ** 2, 0, 2 * math.pi); _o(cx, k * 0.6, 1.5, (0.80, 0.70, 0.50))
    cx.new_path(); cx.move_to(-64, -10); cx.line_to(64, -10); cx.curve_to(58, 30, 30, 40, 0, 40); cx.curve_to(-30, 40, -58, 30, -64, -10); cx.close_path(); _fill(cx, (0.35, 0.55, 0.78), k)
    cx.new_path(); cx.move_to(-50, 8); cx.curve_to(-20, 18, 20, 18, 50, 8); _o(cx, k * 0.5, 3, (1, 1, 1))
    cx.restore()

def yeast(cx, x, y, r, k, bud=0.0, sep=0.0, nuc=True):
    """дрождева клетка; bud — пъпка расте, sep — отделя се"""
    if k <= 0 or _zero(locals()): return
    if bud > 0:
        bx = x + r * (0.85 + 0.45 * bud + 0.9 * sep); by = y - r * (0.35 + 0.2 * sep); br = r * (0.18 + 0.42 * bud)
        if sep < 0.6:
            cx.new_path(); cx.move_to(x + r * 0.7, y - r * 0.55); cx.line_to(bx, by - br * 0.7); cx.line_to(bx, by + br * 0.7); cx.line_to(x + r * 0.8, y + r * 0.1); cx.close_path()
            cx.set_source_rgba(0.97, 0.90, 0.66, k * (1 - sep / 0.6)); cx.fill()
        ellipse(cx, bx, by, br, br * 0.92, (0.97, 0.90, 0.66), k, 2.5)
        if bud > 0.6: circle(cx, bx - br * 0.1, by, br * 0.28, NUC, k * (bud - 0.6) / 0.4, 0)
    ellipse(cx, x, y, r, r * 0.88, (0.97, 0.90, 0.66), k, 2.5)
    if nuc: circle(cx, x - r * 0.2, y + r * 0.05, r * 0.26, NUC, k, 0)
    circle(cx, x + r * 0.3, y + r * 0.3, r * 0.16, (0.72, 0.86, 0.96), k, 0)

# ---------- хора и животни ----------
SCI = dict(hair=(0.85, 0.85, 0.85), shirt=(0.30, 0.30, 0.38), pants=(0.25, 0.25, 0.30), kind="grandpa")
KID = art.BOY

def magnifier(cx, x, y, s, k, rot=-0.6):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.rotate(rot); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.rectangle(-6, 30, 12, 60); _fill(cx, (0.45, 0.30, 0.18), k)
    cx.new_path(); cx.arc(0, 0, 32, 0, 2 * math.pi); cx.set_source_rgba(0.85, 0.95, 1.0, 0.5 * k); cx.fill_preserve(); _o(cx, k, 6, (0.35, 0.35, 0.40))
    cx.new_path(); cx.arc(-8, -8, 18, math.pi * 1.1, math.pi * 1.5); _o(cx, k * 0.8, 3, (1, 1, 1))
    cx.restore()

def herbarium(cx, x, y, w, k, label="РАСТЕНИЯ"):
    if k <= 0 or _zero(locals()): return
    h = w * 0.72
    cx.new_path(); rrect(cx, x - w / 2, y - h / 2, w, h, 8); _fill(cx, (0.45, 0.55, 0.35), k)
    cx.new_path(); rrect(cx, x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20, 6); cx.set_source_rgba(0.97, 0.95, 0.88, k); cx.fill()
    text(cx, label, x, y - h / 2 + 22 + w * 0.09, w * 0.085, (0.25, 0.45, 0.25), k, "c")

def stamp(cx, x, y, s, k, word="НЕ!", col=BAD):
    if k <= 0 or _zero(locals()): return
    sc = 1 + 1.2 * (1 - ease(min(1, k * 1.6)))
    cx.save(); cx.translate(x, y); cx.rotate(-0.25); cx.scale(sc * s / 100, sc * s / 100)
    a = min(1, k * 1.6)
    cx.new_path(); rrect(cx, -70, -40, 140, 80, 12); _o(cx, a, 8, col)
    text(cx, word, 0, 18, 52, col, a, "c")
    cx.restore()

def microscope(cx, x, y, s, k):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); rrect(cx, -40, 30, 80, 16, 6); _fill(cx, (0.30, 0.34, 0.42), k)
    cx.new_path(); cx.move_to(10, 30); cx.curve_to(40, 0, 40, -40, 10, -60); _o(cx, k, 12, (0.30, 0.34, 0.42))
    cx.new_path(); rrect(cx, -30, 0, 50, 8, 3); _fill(cx, (0.55, 0.58, 0.64), k)
    cx.save(); cx.translate(-5, -40); cx.rotate(-0.4); cx.new_path(); rrect(cx, -10, -40, 20, 60, 5); _fill(cx, (0.20, 0.45, 0.75), k); cx.restore()
    cx.restore()

def castle(cx, x, y, s, k, col, crown=0.0):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    for dx in (-40, 40):
        cx.new_path(); cx.rectangle(dx - 16, -90, 32, 90); _fill(cx, mix(col, (1, 1, 1), 0.25), k)
        for j in range(3): cx.new_path(); cx.rectangle(dx - 16 + j * 12, -100, 8, 10); _fill(cx, mix(col, (1, 1, 1), 0.25), k, 2)
    cx.new_path(); cx.rectangle(-30, -70, 60, 70); _fill(cx, col, k)
    for j in range(4): cx.new_path(); cx.rectangle(-30 + j * 16, -80, 9, 10); _fill(cx, col, k, 2)
    cx.new_path(); cx.move_to(-12, 0); cx.line_to(-12, -26); cx.arc(0, -26, 12, math.pi, 0); cx.line_to(12, 0); cx.close_path(); _fill(cx, (0.30, 0.22, 0.15), k, 2)
    if crown > 0:
        cx.save(); cx.translate(0, -125 + 8 * (1 - crown)); cx.scale(crown, crown)
        cx.new_path(); cx.move_to(-26, 10); cx.line_to(-30, -18); cx.line_to(-14, -4); cx.line_to(0, -24); cx.line_to(14, -4); cx.line_to(30, -18); cx.line_to(26, 10); cx.close_path(); _fill(cx, ENERGY, k)
        cx.restore()
    cx.restore()

def rabbit(cx, x, y, s, k, hop=0.0, flip=False):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y - abs(math.sin(hop)) * 30 * s / 100); cx.scale((-1 if flip else 1) * s / 100, s / 100)
    col = (0.80, 0.72, 0.62)
    circle(cx, -38, -26, 10, (1, 1, 1), k)
    ellipse(cx, -6, -30, 40, 28, col, k)
    ellipse(cx, 22, -50, 8, 30, col, k, 2.5, 0.25); ellipse(cx, 34, -50, 8, 30, col, k, 2.5, 0.45)
    ellipse(cx, 22, -50, 3.5, 20, (0.95, 0.75, 0.75), k, 0, 0.25)
    circle(cx, 30, -34, 18, col, k)
    circle(cx, 36, -38, 3.5, OUT, k, 0); circle(cx, 47, -30, 3, (0.85, 0.45, 0.50), k, 0)
    ellipse(cx, 18, -4, 12, 5, col, k, 2); ellipse(cx, -24, -4, 18, 7, col, k, 2)
    cx.restore()

def beetle(cx, x, y, s, k, shine=0.0, walk=0.0, rot=0.0):
    """бръмбар отгоре; shine — черупката свети (хитин)"""
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.rotate(rot); cx.scale(s / 100, s / 100)
    cx.set_line_cap(1)
    for sg in (-1, 1):  # крака
        for i, (ay, ln) in enumerate(((-18, 0.2), (2, 0.0), (22, -0.25))):
            w = 0.25 * math.sin(walk + i * 2 + (sg > 0) * math.pi)
            a = sg * (0.4 + ln) + w
            cx.new_path(); cx.move_to(sg * 20, ay); px, py = sg * 46, ay + 10 * math.sin(a) - 8; cx.line_to(px, py); cx.line_to(px + sg * 16, py + 16); _o(cx, k, 5)
        cx.new_path(); cx.move_to(sg * 6, -52); cx.curve_to(sg * 12, -70, sg * 26, -74, sg * 32, -82); _o(cx, k, 3)
    ellipse(cx, 0, -44, 16, 12, (0.12, 0.14, 0.16), k)
    ellipse(cx, 0, -26, 24, 12, (0.14, 0.20, 0.18), k)
    sh = mix((0.12, 0.38, 0.30), CHITIN, shine)
    for sg in (-1, 1):
        cx.new_path(); cx.move_to(0, -16); cx.curve_to(sg * 38, -16, sg * 40, 40, 0, 52); cx.close_path(); _fill(cx, sh, k)
    cx.new_path(); cx.move_to(-14, -6); cx.curve_to(-22, 4, -22, 24, -16, 34); _o(cx, k * 0.6, 5, (1, 1, 1))
    if shine > 0:
        for sg in (-1, 1):
            cx.new_path(); cx.move_to(0, -16); cx.curve_to(sg * 38, -16, sg * 40, 40, 0, 52); cx.close_path(); _o(cx, k * shine * 0.7, 4, ENERGY)
    cx.restore()

def fish(cx, x, y, s, k, spots=0.0):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.move_to(40, 0); cx.line_to(70, -22); cx.line_to(68, 22); cx.close_path(); _fill(cx, (0.45, 0.62, 0.78), k)
    cx.new_path(); cx.move_to(-60, 0); cx.curve_to(-40, -34, 20, -36, 46, 0); cx.curve_to(20, 36, -40, 34, -60, 0); cx.close_path(); _fill(cx, (0.55, 0.72, 0.86), k)
    circle(cx, -36, -6, 6, (1, 1, 1), k, 1.5); circle(cx, -35, -6, 3, OUT, k, 0)
    cx.new_path(); cx.move_to(-10, -26); cx.curve_to(-14, -8, -14, 8, -10, 26); _o(cx, k * 0.5, 2)
    if spots > 0:
        for dx, dy, r in ((4, -10, 10), (24, 6, 8), (-6, 14, 7), (16, -18, 6)):
            for j in range(6): circle(cx, dx + 0.6 * r * math.cos(j), dy + 0.6 * r * math.sin(j), r * 0.45 * spots, (0.97, 0.97, 0.95), k * spots, 0)
    cx.restore()

def foot(cx, x, y, s, k, spots=0.0):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.move_to(-20, -90); cx.line_to(-24, -20); cx.curve_to(-30, 10, -10, 26, 30, 24); cx.curve_to(70, 22, 74, 4, 60, -4); cx.curve_to(40, -10, 20, -20, 18, -90); cx.close_path(); _fill(cx, art.SKIN, k)
    for i, (dx, r) in enumerate(((60, 7), (48, 6), (38, 5.5), (29, 5), (21, 4.5))): circle(cx, dx, -6 + i * 1.5 - 2, r, art.SKIN, k, 2)
    if spots > 0:
        for dx, dy in ((40, -8), (52, -10), (30, 2), (46, 4)): circle(cx, dx, dy, 4.5 * spots, (0.85, 0.82, 0.55), k * spots, 0)
    cx.restore()

def hand_basket(cx, x, y, s, k, pick=0.0):
    """ръка, която откъсва гъба, и кошничка"""
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.scale(s / 100, s / 100)
    cx.new_path(); cx.move_to(-60, -10); cx.curve_to(-60, -80, 60, -80, 60, -10); _o(cx, k, 8, (0.55, 0.38, 0.20))
    cx.new_path(); cx.move_to(-64, -10); cx.line_to(64, -10); cx.line_to(50, 50); cx.line_to(-50, 50); cx.close_path(); _fill(cx, (0.78, 0.58, 0.32), k)
    cx.set_source_rgba(0.55, 0.38, 0.20, k); cx.set_line_width(2)
    for i in range(4): cx.move_to(-60 + i * 2, 4 + i * 12); cx.line_to(60 - i * 2, 4 + i * 12); cx.stroke()
    cx.restore()

def leaf(cx, x, y, s, k, rot=0.0, col=(0.72, 0.50, 0.20), spots=0.0, crumble=0.0, spark=0.0):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.rotate(rot)
    if crumble > 0:
        rnd = random.Random(int(x))
        for i in range(10):
            a = rnd.uniform(0, 6.28); d = crumble * rnd.uniform(10, 40)
            circle(cx, math.cos(a) * d * s / 100, math.sin(a) * d * s / 100 + crumble * 20, s * 0.05, col, k * (1 - crumble), 0)
        k *= 1 - crumble
    if k > 0:
        cx.new_path(); cx.move_to(-0.5 * s, 0); cx.curve_to(-0.2 * s, -0.35 * s, 0.3 * s, -0.3 * s, 0.5 * s, 0); cx.curve_to(0.3 * s, 0.3 * s, -0.2 * s, 0.35 * s, -0.5 * s, 0); _fill(cx, col, k, 2)
        cx.new_path(); cx.move_to(-0.6 * s, 0); cx.line_to(0.45 * s, 0); _o(cx, k * 0.5, 2)
        if spots > 0:
            for dx, dy in ((-0.15, -0.08), (0.15, 0.07), (0.05, -0.14), (-0.28, 0.08), (0.28, -0.06)):
                circle(cx, dx * s, dy * s, 0.055 * s, (0.75, 0.42, 0.12), spots * k, 0); circle(cx, dx * s, dy * s, 0.025 * s, (0.45, 0.22, 0.05), spots * k, 0)
    cx.restore()
    if spark > 0:
        for i in range(5):
            a = i * 1.26 + spark * 2; d = 0.45 * s
            star(cx, x + d * math.cos(a), y + d * math.sin(a) * 0.6, 9 * spark, ENERGY, k * spark)

def star(cx, x, y, r, col, k):
    if k <= 0 or r <= 0: return
    cx.new_path()
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.35; a = i * math.pi / 4 - math.pi / 2
        (cx.move_to if i == 0 else cx.line_to)(x + rr * math.cos(a), y + rr * math.sin(a))
    cx.close_path(); cx.set_source_rgba(*col, k); cx.fill()

def log(cx, x, y, w, k, rot=0.0, crumble=0.0):
    """паднал дънер / пън"""
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.rotate(rot)
    h = w * 0.28
    cx.new_path(); rrect(cx, -w / 2, -h / 2, w, h, h / 2); _fill(cx, (0.50, 0.34, 0.22), k)
    cx.set_source_rgba(0.38, 0.25, 0.15, k); cx.set_line_width(2)
    for i in range(4): cx.move_to(-w / 2 + h / 2 + i * w / 5, -h / 2 + 6); cx.line_to(-w / 2 + h / 2 + i * w / 5 + w / 8, -h / 2 + 6); cx.stroke()
    ellipse(cx, w / 2 - h / 4, 0, h / 4, h / 2 - 2, (0.85, 0.70, 0.48), k, 2.5)
    cx.new_path(); cx.arc(w / 2 - h / 4, 0, h / 5, 0, 2 * math.pi); _o(cx, k * 0.5, 1.5)
    if crumble > 0:
        cx.new_path(); cx.rectangle(-w / 2 - 4, -h / 2 - 4, (w + 8) * crumble, h + 8); cx.set_source_rgba(*SOIL, k * 0.85); cx.fill()
    cx.restore()

def cloud(cx, x, y, s, k, rain=0.0, t=0.0):
    if k <= 0 or _zero(locals()): return
    if rain > 0:
        cx.set_line_width(3); cx.set_line_cap(1)
        for i in range(14):
            dx = -0.5 * s + (i * 0.077 * s); f = (t * 1.6 + i * 0.37) % 1
            yy = y + 0.2 * s + f * 1.4 * s
            cx.move_to(x + dx - f * 8, yy); cx.line_to(x + dx - f * 8 - 4, yy + 16); cx.set_source_rgba(0.35, 0.60, 0.95, rain * k * (1 - f * 0.6)); cx.stroke()
    for dx, dy, r in ((-0.3, 0.05, 0.22), (0, -0.1, 0.3), (0.3, 0.05, 0.22), (0.1, 0.1, 0.2), (-0.15, 0.12, 0.18)):
        circle(cx, x + dx * s, y + dy * s, r * s, (0.88, 0.90, 0.94), k, 0)

def sun(cx, x, y, s, k, t=0.0):
    if k <= 0 or _zero(locals()): return
    cx.save(); cx.translate(x, y); cx.rotate(t * 0.3)
    cx.set_line_cap(1)
    for i in range(10):
        a = i * math.pi / 5; cx.move_to(0.38 * s * math.cos(a), 0.38 * s * math.sin(a)); cx.line_to(0.52 * s * math.cos(a), 0.52 * s * math.sin(a))
    cx.set_source_rgba(0.98, 0.72, 0.12, k); cx.set_line_width(0.06 * s); cx.stroke()
    cx.restore()
    circle(cx, x, y, 0.3 * s, (0.99, 0.80, 0.20), k, 0)

def thermo(cx, x, y, s, k, lvl=0.0):
    if k <= 0 or _zero(locals()): return
    cx.new_path(); rrect(cx, x - 0.07 * s, y - 0.5 * s, 0.14 * s, 0.6 * s, 0.07 * s); _fill(cx, (1, 1, 1), k)
    circle(cx, x, y + 0.14 * s, 0.13 * s, BAD, k)
    cx.new_path(); cx.rectangle(x - 0.035 * s, y + 0.05 * s - lvl * 0.48 * s, 0.07 * s, lvl * 0.48 * s + 0.05 * s); cx.set_source_rgba(*BAD, k); cx.fill()

def potato(cx, x, y, s, k, grains=0.0):
    if k <= 0 or _zero(locals()): return
    ellipse(cx, x, y, 0.55 * s, 0.38 * s, (0.82, 0.66, 0.40), k, 2.5, -0.15)
    ellipse(cx, x + 0.05 * s, y, 0.42 * s, 0.27 * s, (0.98, 0.94, 0.78), k, 0, -0.15)
    if grains > 0:
        rnd = random.Random(3)
        for i in range(16): ellipse(cx, x + rnd.uniform(-0.3, 0.35) * s, y + rnd.uniform(-0.18, 0.18) * s, 0.045 * s, 0.035 * s, (0.92, 0.92, 0.98), k * grains, 1.2)

def no_mouth(cx, x, y, s, k):
    """нарисувана уста (задрасква се отвън)"""
    if k <= 0 or _zero(locals()): return
    cx.new_path(); cx.move_to(x - 0.3 * s, y); cx.curve_to(x - 0.15 * s, y + 0.25 * s, x + 0.15 * s, y + 0.25 * s, x + 0.3 * s, y); cx.close_path(); _fill(cx, (0.70, 0.20, 0.20), k, 2)

def cross(cx, x, y, r, k, col=BAD, lw=9):
    if k <= 0 or _zero(locals()): return
    cx.set_line_cap(1); cx.set_source_rgba(*col, 1)
    f1 = min(1, k * 2); f2 = max(0, k * 2 - 1); cx.set_line_width(lw)
    cx.move_to(x - r, y - r); cx.line_to(x - r + 2 * r * f1, y - r + 2 * r * f1); cx.stroke()
    if f2 > 0: cx.move_to(x + r, y - r); cx.line_to(x + r - 2 * r * f2, y - r + 2 * r * f2); cx.stroke()

def balance(cx, x, y, s, k, tilt=0.0):
    """везна; tilt > 0 → дясното блюдо по-ниско. Връща (лява, дясна) точка на блюдата"""
    if k <= 0: return (x - s, y), (x + s, y)
    cx.new_path(); cx.move_to(x, y - 0.1 * s); cx.line_to(x, y + 0.9 * s); _o(cx, k, 8, (0.45, 0.40, 0.35))
    cx.new_path(); rrect(cx, x - 0.3 * s, y + 0.86 * s, 0.6 * s, 0.1 * s, 6); _fill(cx, (0.45, 0.40, 0.35), k)
    a = 0.22 * tilt; dx, dy = s * math.cos(a), s * math.sin(a)
    cx.new_path(); cx.move_to(x - dx, y - dy); cx.line_to(x + dx, y + dy); _o(cx, k, 7, (0.45, 0.40, 0.35))
    circle(cx, x, y, 0.07 * s, ENERGY, k)
    pts = []
    for sg in (-1, 1):
        px, py = x + sg * dx, y + sg * dy
        cx.new_path(); cx.move_to(px, py); cx.line_to(px - 0.25 * s, py + 0.35 * s); cx.move_to(px, py); cx.line_to(px + 0.25 * s, py + 0.35 * s); _o(cx, k, 2)
        cx.new_path(); cx.move_to(px - 0.32 * s, py + 0.35 * s); cx.curve_to(px - 0.2 * s, py + 0.5 * s, px + 0.2 * s, py + 0.5 * s, px + 0.32 * s, py + 0.35 * s); cx.close_path(); _fill(cx, (0.85, 0.72, 0.35), k)
        pts.append((px, py + 0.35 * s))
    return pts[0], pts[1]

# ---------- клетки ----------
def blob_path(cx, x, y, rx, ry, seed=1, wob=0.06, t=0.0):
    rnd = random.Random(seed); ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    cx.new_path(); n = 60
    for i in range(n + 1):
        a = i / n * 2 * math.pi
        f = 1 + wob * (math.sin(3 * a + ph[0] + t) + 0.6 * math.sin(5 * a + ph[1]) + 0.4 * math.sin(2 * a + ph[2] - t * 0.7))
        (cx.move_to if i == 0 else cx.line_to)(x + rx * f * math.cos(a), y + ry * f * math.sin(a))
    cx.close_path()

def fungal_cell(cx, x, y, rx, ry, k, t=0.0, nuc=1.0, vac=1.0, wall=1.0, chitin=0.0, glyco=0.0, glow=0.0):
    if k <= 0 or _zero(locals()): return
    if wall > 0:
        blob_path(cx, x, y, rx + 16, ry + 16, 2, 0.04, t * 0.5)
        cx.set_source_rgba(*mix((0.80, 0.72, 0.55), CHITIN, chitin), k * wall); cx.fill_preserve(); _o(cx, k * wall)
        if glow > 0: blob_path(cx, x, y, rx + 22, ry + 22, 2, 0.04, t * 0.5); _o(cx, k * glow, 6, ENERGY)
        if chitin > 0:  # хитинови влакънца
            cx.set_source_rgba(0.45, 0.28, 0.12, k * chitin * 0.6); cx.set_line_width(1.5)
            for i in range(40):
                a = i / 40 * 2 * math.pi; r1x, r1y = rx + 3, ry + 3; r2x, r2y = rx + 13, ry + 13
                cx.move_to(x + r1x * math.cos(a), y + r1y * math.sin(a)); cx.line_to(x + r2x * math.cos(a + 0.06), y + r2y * math.sin(a + 0.06)); cx.stroke()
    blob_path(cx, x, y, rx, ry, 2, 0.04, t * 0.5); cx.set_source_rgba(*CYTO, k); cx.fill_preserve(); _o(cx, k, 2)
    for dx, dy, r in ((0.35, -0.3, 0.22), (0.42, 0.32, 0.15), (-0.45, 0.4, 0.12)):
        if vac > 0: blob_path(cx, x + dx * rx, y + dy * ry, r * ry * vac, r * ry * vac * 0.9, 5, 0.08, t); cx.set_source_rgba(0.70, 0.86, 0.97, k * vac); cx.fill_preserve(); _o(cx, k * vac, 1.5, (0.35, 0.55, 0.75))
    if nuc > 0:
        circle(cx, x - 0.18 * rx, y - 0.05 * ry, 0.26 * ry * nuc, NUC, k * min(1, nuc), 2)
        circle(cx, x - 0.15 * rx, y - 0.08 * ry, 0.08 * ry * nuc, (0.38, 0.22, 0.50), k * min(1, nuc), 0)
    if glyco > 0:
        rnd = random.Random(5)
        for i in range(int(40 * glyco)):
            a = rnd.uniform(0, 6.28); r = math.sqrt(rnd.random()) * 0.8
            gx, gy = x + r * rx * math.cos(a), y + r * ry * math.sin(a)
            if abs(gx - (x - 0.18 * rx)) < 0.3 * ry and abs(gy - y) < 0.3 * ry: continue
            circle(cx, gx, gy, 5, GLYCO, k, 1)

def plant_cell(cx, x, y, w, h, k, t=0.0):
    """растителна клетка: правоъгълна, зелени хлоропласти, стена от целулозни влакна"""
    if k <= 0 or _zero(locals()): return
    cx.new_path(); rrect(cx, x - w / 2 - 12, y - h / 2 - 12, w + 24, h + 24, 16); _fill(cx, (0.70, 0.86, 0.55), k)
    cx.set_source_rgba(0.40, 0.62, 0.30, k * 0.8); cx.set_line_width(1.5)
    for i in range(int((w + h) / 9)):
        f = i / ((w + h) / 9)
        cx.move_to(x - w / 2 - 12 + f * (w + 24), y - h / 2 - 12); cx.line_to(x - w / 2 - 12 + f * (w + 24) + 14, y - h / 2); cx.stroke()
        cx.move_to(x - w / 2 - 12 + f * (w + 24), y + h / 2); cx.line_to(x - w / 2 - 12 + f * (w + 24) + 14, y + h / 2 + 12); cx.stroke()
    cx.new_path(); rrect(cx, x - w / 2, y - h / 2, w, h, 10); _fill(cx, (0.94, 0.98, 0.86), k, 2)
    rnd = random.Random(8)
    for i in range(8): ellipse(cx, x + rnd.uniform(-0.38, 0.38) * w, y + rnd.uniform(-0.35, 0.35) * h, 13, 8, (0.25, 0.65, 0.28), k, 1.5, rnd.uniform(0, 3))
    circle(cx, x - 0.2 * w, y, 0.16 * h, NUC, k, 2)

# ---------- мицел ----------
_MYC = {}
def _myc_segs(key, x, y, spread, depth, seed, down=True, aspect=1.0):
    if key in _MYC: return _MYC[key]
    rnd = random.Random(seed); segs = []
    def br(x0, y0, a, L, d, t0):
        if d > depth or L < 6: return
        x1, y1 = x0 + L * math.cos(a), y0 + L * math.sin(a) * aspect
        t1 = t0 + L / spread
        segs.append((x0, y0, x1, y1, d, t0, t1))
        n = 2 if d < depth - 1 else rnd.choice((1, 2))
        for j in range(n):
            br(x1, y1, a + rnd.uniform(-0.8, 0.8) + (0.45 if j else -0.45), L * rnd.uniform(0.62, 0.86), d + 1, t1)
    if down == "all":
        for i in range(7):
            br(x, y, i * 2 * math.pi / 7 + rnd.uniform(-0.2, 0.2), spread * rnd.uniform(0.22, 0.3), 0, 0)
    else:
        base = math.pi / 2 if down else -math.pi / 2
        for i in range(7 if down else 5):
            a = base + (i - (3 if down else 2)) * (0.42 if down else 0.9) + rnd.uniform(-0.15, 0.15)
            br(x, y, a, spread * rnd.uniform(0.28, 0.36), 0, 0)
    mx = max(s[6] for s in segs)
    segs = [(a, b, c, d_, e, f / mx, g / mx) for a, b, c, d_, e, f, g in segs]
    _MYC[key] = segs; return segs

def mycelium(cx, x, y, spread, k, grow=1.0, depth=6, seed=11, col=HYPHA, lw=5, down=True, aspect=1.0, glow=0.0, septa=0.0, flow=None):
    """разклонен мицел от (x, y). grow 0..1 — расте от центъра. flow = t → светещи частици (поемане на храна)"""
    if k <= 0 or _zero(locals()): return
    segs = _myc_segs((x, y, spread, depth, seed, down, aspect), x, y, spread, depth, seed, down, aspect)
    cx.set_line_cap(1)
    for x0, y0, x1, y1, d, t0, t1 in segs:
        if grow <= t0: continue
        f = min(1, (grow - t0) / max(1e-6, t1 - t0)); ex, ey = lerp(x0, x1, f), lerp(y0, y1, f)
        w = max(1.5, lw - d * 0.6)
        if glow > 0:
            cx.move_to(x0, y0); cx.line_to(ex, ey); cx.set_source_rgba(*ENERGY, k * glow * 0.45); cx.set_line_width(w + 8); cx.stroke()
        cx.move_to(x0, y0); cx.line_to(ex, ey); cx.set_source_rgba(*mix(OUT, col, 0.55), k); cx.set_line_width(w + 2); cx.stroke()
        cx.move_to(x0, y0); cx.line_to(ex, ey); cx.set_source_rgba(*col, k); cx.set_line_width(w); cx.stroke()
        if septa > 0 and f >= 1 and d < 5:
            a = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(a) * (w + 2) / 2, math.cos(a) * (w + 2) / 2
            mx, my = (x0 + x1) / 2, (y0 + y1) / 2
            cx.move_to(mx - nx, my - ny); cx.line_to(mx + nx, my + ny); cx.set_source_rgba(*OUT, k * septa * 0.7); cx.set_line_width(1.5); cx.stroke()
        if flow is not None and f >= 1:
            ph = (flow * 0.8 + (x0 * 0.013 + y0 * 0.007)) % 1
            fx, fy = lerp(x1, x0, ph), lerp(y1, y0, ph)
            circle(cx, fx, fy, 3.2, OK, k * 0.9, 0)

def nutrients(cx, x, y, rx, ry, k, t, n=30, col=OK, seed=1):
    """частици, които се стичат от околността към (x, y)"""
    if k <= 0 or _zero(locals()): return
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 6.28); ph = (t * 0.45 + rnd.random()) % 1
        r = 1 - ph
        px, py = x + math.cos(a) * rx * (0.35 + 0.65 * r), y + math.sin(a) * ry * (0.35 + 0.65 * r)
        circle(cx, px, py, 4 + 2 * rnd.random(), col, k * min(1, ph * 3) * (1 - max(0, ph - 0.8) * 5), 0)

def hypha_tube(cx, x0, y, L, h, k, t=0.0, septa=0.0, n=6, flow=1.0, lid=None, cell_glow=0.0):
    """уедрена хифа: тръбичка с течаща цитоплазма и ядра. septa 0..1 — стените падат една след друга"""
    if k <= 0 or _zero(locals()): return
    cx.new_path(); rrect(cx, x0 - 10, y - h / 2 - 10, L + 20, h + 20, h / 2 + 10); _fill(cx, (0.84, 0.74, 0.54), k)
    cx.new_path(); rrect(cx, x0, y - h / 2, L, h, h / 2); cx.set_source_rgba(*CYTO, k); cx.fill()
    if cell_glow > 0:
        cx.new_path(); rrect(cx, x0 - 16, y - h / 2 - 16, L + 32, h + 32, h / 2 + 16); _o(cx, k * cell_glow, 6, ENERGY)
    rnd = random.Random(int(L + h))
    cx.save(); cx.new_path(); rrect(cx, x0, y - h / 2, L, h, h / 2); cx.clip()
    for i in range(int(L / 9)):  # течаща цитоплазма
        px = x0 + ((rnd.uniform(0, L) + t * 40 * flow) % L); py = y + rnd.uniform(-0.38, 0.38) * h
        circle(cx, px, py, rnd.uniform(1.5, 3.2), (0.86, 0.78, 0.55), k * 0.9, 0)
    cx.restore()
    for i in range(n):
        if septa > 0:
            xx = x0 + (i + 0.5) * L / n + 5 * math.sin(t * 1.5 + i)
        else:
            xx = x0 + ((i + 0.5) * L / n + t * 25 * flow + 30 * math.sin(t * 0.8 + i * 1.7)) % L
        yy = y + 0.12 * h * math.cos(t + i * 1.7)
        circle(cx, xx, yy, h * 0.17, NUC, k, 2)
    if septa > 0:
        for i in range(1, n):
            f = ease((septa * (n - 1) - (i - 1)) / 1.0)
            if f <= 0: continue
            xx = x0 + i * L / n
            cx.new_path(); cx.rectangle(xx - 5, y - h / 2, 10, h * f); _fill(cx, (0.84, 0.74, 0.54), k, 2)

def spores(cx, x, y, k, t, n=40, wind=0.0, seed=9, spread=1.0, col=(0.50, 0.33, 0.16), fall=200):
    """спори, които се сипят от (x, y), вятърът ги носи надясно"""
    if k <= 0 or _zero(locals()): return
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * 0.35 + rnd.random()) % 1
        px = x + rnd.uniform(-50, 50) * spread + ph * wind * rnd.uniform(0.5, 1.2) + 12 * math.sin(t * 2 + i)
        py = y + ph * fall * rnd.uniform(0.6, 1.0) - ph * ph * wind * 0.25
        circle(cx, px, py, 3.2, col, k * (1 - ph) * min(1, ph * 6), 0)

def eyepiece(cx, x, y, r, k):
    """кръгъл окуляр; връща контекста с clip — затвори с cx.restore()"""
    cx.save()
    cx.new_path(); cx.arc(x, y, r + 14, 0, 2 * math.pi); cx.set_source_rgba(0.20, 0.22, 0.28, k); cx.fill()
    cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.set_source_rgba(0.99, 0.99, 0.96, k); cx.fill_preserve(); cx.clip()

def tag(cx, s, x, y, k, col=INK, size=24, bg=(1, 1, 1)):
    """надпис на бяло балонче"""
    if k <= 0 or _zero(locals()): return
    w = text_w(cx, s, size) + 28; h = size + 18
    cx.new_path(); rrect(cx, x - w / 2, y - h / 2, w, h, h / 2); cx.set_source_rgba(*bg, 0.94 * k); cx.fill_preserve(); cx.set_source_rgba(*col, k); cx.set_line_width(2.5); cx.stroke()
    text(cx, s, x, y + size * 0.36, size, col, k, "c")
