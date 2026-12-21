# Рисунки за „Натриев хидроксид“: натрий във вода, мивка, буркан, облаче, термометър, хартия/плат с дупка, лаборант, капкомер, сол, везна, CO₂
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, "..", "7-bel-uslovno"))
from engine import *
import art
from art import SKIN

def _o(cx, k, lw=2.5):
    cx.set_source_rgba(*INK, k); cx.set_line_width(lw); cx.stroke()
def _f(cx, col, k, lw=2.5):
    cx.set_source_rgba(*col, k); cx.fill_preserve(); _o(cx, k, lw)

WATER = (0.82, 0.92, 0.99); GLASS = (0.86, 0.92, 0.97)

def beaker2(cx, x, y, w, h, k, liquid=WATER, level=0.6, crust=0.0):
    """чаша; (x, y) = горе в средата"""
    if k <= 0: return
    ly = y + h * (1 - level)
    cx.new_path(); cx.rectangle(x - w / 2, ly, w, y + h - ly); cx.set_source_rgba(*liquid, 0.9 * k); cx.fill()
    if crust > 0:
        rnd = random.Random(2)
        cx.new_path(); cx.rectangle(x - w / 2, ly - 6 * crust, w, 10 * crust); cx.set_source_rgba(0.97, 0.97, 0.97, k); cx.fill()
        for i in range(int(18 * crust)): cx.new_path(); cx.arc(x - w / 2 + rnd.random() * w, ly - 4 * crust + rnd.random() * 6, 3 + rnd.random() * 3, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    cx.new_path(); cx.move_to(x - w / 2 - 10, y); cx.line_to(x - w / 2, y + 10); cx.line_to(x - w / 2, y + h); cx.line_to(x + w / 2, y + h); cx.line_to(x + w / 2, y)
    cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(3); cx.stroke()
    for i in range(3): cx.new_path(); cx.move_to(x + w / 2 - 22, y + h * (0.3 + i * 0.2)); cx.line_to(x + w / 2 - 8, y + h * (0.3 + i * 0.2)); cx.set_source_rgba(*INK, 0.4 * k); cx.set_line_width(2); cx.stroke()

def sodium_in_water(cx, x, y, w, h, k, t):
    """парче натрий се върти по водата и съска"""
    if k <= 0: return
    beaker2(cx, x, y, w, h, k, WATER, 0.62)
    ly = y + h * 0.38
    a = t * 2.2; px = x + w * 0.28 * math.cos(a); py = ly - 4
    cx.new_path(); rrect(cx, px - 14, py - 9, 28, 14, 4); _f(cx, (0.75, 0.76, 0.80), k, 2)
    rnd = random.Random(int(t * 10))
    for i in range(6):
        f = ((t * 1.6 + i / 6) % 1); bx = px + (i - 3) * 5 - 20 * f * math.cos(a); by = py - 8 - f * 60
        cx.new_path(); cx.arc(bx, by, 3 + 3 * f, 0, 2 * math.pi); cx.set_source_rgba(0.55, 0.75, 0.95, k * (1 - f)); cx.set_line_width(2); cx.stroke()
    text(cx, "пш-ш-ш", px + 22, py - 34, 18, MUTED, k * (0.6 + 0.4 * math.sin(t * 8)))

def soap2(cx, x, y, s, k, t):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); rrect(cx, -60, -26, 120, 52, 20); _f(cx, (0.97, 0.78, 0.85), k)
    cx.new_path(); rrect(cx, -40, -14, 80, 10, 5); cx.set_source_rgba(1, 1, 1, 0.6 * k); cx.fill()
    for i in range(7):
        f = (t * 0.5 + i / 7) % 1; bx = -40 + i * 14 + 8 * math.sin(t * 2 + i); by = -36 - f * 70
        cx.new_path(); cx.arc(bx, by, 6 + 6 * (i % 3), 0, 2 * math.pi); cx.set_source_rgba(0.55, 0.70, 0.95, k * (1 - f)); cx.set_line_width(2); cx.stroke()
    cx.restore()

def drain(cx, x, y, s, k, t, kp):
    """мивка: запушена (вода стои), препаратът се изсипва → водата изтича"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); cx.move_to(-90, -40); cx.line_to(90, -40); cx.line_to(70, 40); cx.line_to(-70, 40); cx.close_path(); _f(cx, (0.85, 0.87, 0.90), k)
    lvl = 0.85 * (1 - ease(max(0.0, (kp - 0.5) * 2)))
    if lvl > 0.02:
        top = 40 - 70 * lvl
        cx.new_path(); cx.move_to(-70 - 20 * (40 - top) / 80, top); cx.line_to(70 + 20 * (40 - top) / 80, top); cx.line_to(70, 40); cx.line_to(-70, 40); cx.close_path()
        cx.set_source_rgba(0.55, 0.62, 0.55, 0.85 * k); cx.fill()
    if 0.3 < kp < 1:
        for i in range(3): cx.new_path(); cx.arc(0, 30, 8 + i * 9, t * 6 + i, t * 6 + i + 4); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()
    cx.new_path(); cx.arc(0, 34, 6, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.fill()
    # кранче
    cx.new_path(); cx.move_to(-70, -40); cx.line_to(-70, -100); cx.line_to(-30, -100); cx.line_to(-30, -86); cx.set_source_rgba(0.60, 0.62, 0.66, k); cx.set_line_width(9); cx.stroke()
    # шишето
    if kp > 0:
        a = -1.9 * ease(min(1, kp * 2))
        cx.save(); cx.translate(50, -110); cx.rotate(a)
        cx.new_path(); rrect(cx, -18, -30, 36, 56, 6); _f(cx, (0.95, 0.70, 0.20), k)
        cx.new_path(); cx.rectangle(-7, -44, 14, 14); _f(cx, (0.85, 0.20, 0.20), k)
        cx.restore()
        if 0.4 < kp < 0.9:
            cx.new_path(); cx.move_to(16, -105); cx.curve_to(10, -70, 5, -30, 2, 20); cx.set_source_rgba(0.95, 0.80, 0.30, k); cx.set_line_width(5); cx.stroke()
    cx.restore()

def factory2(cx, x, y, s, k, t):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    for i in range(3):
        sx = 30 + i * 0;
    for cxp in (20, 55):
        for j in range(4):
            f = (t * 0.4 + j / 4) % 1; cx.new_path(); cx.arc(cxp + 15 * f, -95 - f * 60, 10 + 12 * f, 0, 2 * math.pi); cx.set_source_rgba(0.80, 0.80, 0.82, k * (1 - f)); cx.fill()
    cx.new_path(); cx.move_to(-80, 40); cx.line_to(-80, -10); cx.line_to(-50, 10); cx.line_to(-50, -10); cx.line_to(-20, 10); cx.line_to(-20, -10); cx.line_to(10, 10); cx.line_to(10, -95); cx.line_to(30, -95); cx.line_to(30, -20)
    cx.line_to(45, -20); cx.line_to(45, -95); cx.line_to(65, -95); cx.line_to(65, -10); cx.line_to(80, -10); cx.line_to(80, 40); cx.close_path(); _f(cx, (0.60, 0.62, 0.68), k)
    for i in range(4): cx.new_path(); cx.rectangle(-70 + i * 22, 18, 12, 12); cx.set_source_rgba(0.98, 0.85, 0.40, k); cx.fill()
    cx.restore()

def jar(cx, x, y, w, h, k, lid=1.0, label="сода каустик", n=14):
    """буркан с гранули; lid 0 = капакът е над буркана, 1 = завинтен"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x - w / 2, y, w, h, 16); cx.set_source_rgba(*GLASS, 0.55 * k); cx.fill_preserve(); _o(cx, k, 2.5)
    rnd = random.Random(5)
    for i in range(n * 2):
        gx = x - w / 2 + 14 + rnd.random() * (w - 28); gy = y + h * 0.45 + rnd.random() * (h * 0.5 - 12)
        cx.new_path(); cx.arc(gx, gy, 6 + rnd.random() * 3, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.3 * k); cx.set_line_width(1.2); cx.stroke()
    cx.new_path(); rrect(cx, x - w / 2 + 10, y + h * 0.18, w - 20, h * 0.22, 6); _f(cx, (1, 1, 1), k, 2)
    text(cx, label, x, y + h * 0.33, 16, INK, k, "c")
    ly = lerp(y - 70, y - 18, ease(lid)); rot = (1 - lid) * 0.5
    cx.save(); cx.translate(x, ly + 12); cx.rotate(rot)
    cx.new_path(); rrect(cx, -w / 2 - 6, -12, w + 12, 24, 6); _f(cx, (0.80, 0.25, 0.22), k)
    for i in range(5): cx.new_path(); cx.move_to(-w / 2 + i * w / 4, -12); cx.line_to(-w / 2 + i * w / 4, 12); cx.set_source_rgba(*INK, 0.3 * k); cx.set_line_width(1.5); cx.stroke()
    cx.restore()

def cloud(cx, x, y, s, k, t, rain=0.0):
    if k <= 0: return
    for dx, dy, r in ((-0.5, 0.1, 0.35), (-0.1, -0.15, 0.45), (0.35, 0.05, 0.38)):
        cx.new_path(); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); cx.set_source_rgba(0.85, 0.90, 0.96, k); cx.fill()
    if rain > 0:
        for i in range(8):
            f = (t * 0.9 + i / 8) % 1; dx = (i - 3.5) * 0.18 * s
            drop(cx, x + dx, y + 0.4 * s + f * 1.4 * s, 0.14 * s, rain * k * (1 - f * 0.7))

def drop(cx, x, y, s, k, col=(0.45, 0.70, 0.98)):
    if k <= 0: return
    cx.new_path(); cx.move_to(x, y - 0.5 * s); cx.curve_to(x + 0.4 * s, y, x + 0.35 * s, y + 0.4 * s, x, y + 0.4 * s); cx.curve_to(x - 0.35 * s, y + 0.4 * s, x - 0.4 * s, y, x, y - 0.5 * s)
    cx.set_source_rgba(*col, k); cx.fill()

def thermometer(cx, x, y, h, k, lvl):
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 10, y, 20, h, 10); _f(cx, (1, 1, 1), k, 2)
    cx.new_path(); cx.arc(x, y + h + 8, 16, 0, 2 * math.pi); _f(cx, (0.88, 0.20, 0.18), k, 2)
    fh = (h - 14) * lvl; cx.new_path(); cx.rectangle(x - 5, y + h - fh, 10, fh + 6); cx.set_source_rgba(0.88, 0.20, 0.18, k); cx.fill()
    for i in range(5): cx.new_path(); cx.move_to(x + 10, y + 12 + i * (h - 20) / 4); cx.line_to(x + 18, y + 12 + i * (h - 20) / 4); cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(2); cx.stroke()

def heat(cx, x, y, k, t, n=3, gap=30):
    if k <= 0: return
    cx.set_line_width(4); cx.set_line_cap(1)
    for i in range(n):
        xx = x + (i - (n - 1) / 2) * gap; cx.new_path(); cx.move_to(xx, y)
        for j in range(6): cx.line_to(xx + (7 if j % 2 else -7), y - (j + 1) * 12 - ((t * 30) % 12))
        cx.set_source_rgba(0.88, 0.25, 0.20, 0.75 * k); cx.stroke()

def sheet(cx, x, y, w, h, k, hole=0.0, cloth=False):
    """лист хартия или парче плат с прогорена дупка"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(-0.05)
    cx.new_path(); cx.rectangle(-w / 2, -h / 2, w, h)
    if cloth:
        cx.set_source_rgba(0.45, 0.62, 0.85, k); cx.fill()
        for i in range(-6, 7):
            cx.new_path(); cx.move_to(i * w / 12, -h / 2); cx.line_to(i * w / 12, h / 2); cx.move_to(-w / 2, i * h / 12); cx.line_to(w / 2, i * h / 12)
            cx.set_source_rgba(1, 1, 1, 0.25 * k); cx.set_line_width(3); cx.stroke()
        cx.new_path(); cx.rectangle(-w / 2, -h / 2, w, h); _o(cx, k, 2)
    else:
        _f(cx, (1, 1, 1), k, 2)
        for i in range(5): cx.new_path(); cx.rectangle(-w / 2 + 12, -h / 2 + 18 + i * 16, w - 24, 3); cx.set_source_rgba(*MUTED, 0.5 * k); cx.fill()
    if hole > 0:
        r = (min(w, h) * 0.28) * hole
        cx.new_path()
        for i in range(16):
            a = i * math.pi / 8; rr = r * (0.85 + 0.25 * math.sin(i * 2.7))
            cx.line_to(rr * math.cos(a), rr * math.sin(a) + 6)
        cx.close_path(); cx.set_source_rgba(0.55, 0.35, 0.15, k); cx.set_line_width(6); cx.stroke_preserve()
        cx.set_source_rgba(*PAPER, k); cx.fill()
    cx.restore()

def labkid(cx, x, y, s, k, kg=0.0, kgl=0.0, expr="smile", arms=None):
    """момче в бяла престилка; kg — очилата (0 = над главата, 1 = на очите), kgl — ръкавиците"""
    st = dict(hair=(0.33, 0.20, 0.10), shirt=(0.97, 0.97, 0.97), pants=(0.22, 0.27, 0.42), kind="boy")
    art.person(cx, x, y, s, k, st, expr, arms=arms)
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    if kgl > 0:
        a = {"r": (40, -22), "l": (-40, -22)}
        for side, hp in (arms or {}).items(): a[side] = hp["hand"]
        for hx, hy in a.values():
            cx.new_path(); cx.arc(hx, hy, 12, 0, 2 * math.pi); cx.set_source_rgba(0.30, 0.70, 0.45, kgl * k); cx.fill_preserve(); cx.set_source_rgba(*INK, k * kgl); cx.set_line_width(2); cx.stroke()
    if kg > 0:
        gy = lerp(-235, -170, ease(kg))
        for dx in (-15, 15):
            cx.new_path(); cx.arc(dx, gy, 13, 0, 2 * math.pi); cx.set_source_rgba(0.75, 0.90, 1.0, 0.6 * k); cx.fill_preserve(); cx.set_source_rgba(0.15, 0.40, 0.70, k); cx.set_line_width(5); cx.stroke()
        cx.new_path(); cx.move_to(-41, gy); cx.line_to(-28, gy); cx.move_to(28, gy); cx.line_to(41, gy); cx.move_to(-2, gy); cx.line_to(2, gy); cx.set_source_rgba(0.15, 0.40, 0.70, k); cx.set_line_width(5); cx.stroke()
    cx.restore()

def dropper(cx, x, y, s, k, col=(0.95, 0.95, 0.98), label=""):
    """капкомер; (x, y) = върхът"""
    if k <= 0: return
    cx.new_path(); cx.move_to(x - 7 * s, y - 10 * s); cx.line_to(x - 3 * s, y); cx.line_to(x + 3 * s, y); cx.line_to(x + 7 * s, y - 10 * s); cx.line_to(x + 7 * s, y - 70 * s); cx.line_to(x - 7 * s, y - 70 * s); cx.close_path()
    _f(cx, (0.92, 0.96, 1.0), k, 2)
    cx.new_path(); cx.rectangle(x - 6 * s, y - 40 * s, 12 * s, 30 * s); cx.set_source_rgba(*col, 0.9 * k); cx.fill()
    cx.new_path(); rrect(cx, x - 13 * s, y - 104 * s, 26 * s, 38 * s, 12 * s); _f(cx, (0.85, 0.25, 0.25), k, 2)
    if label: text(cx, label, x + 22 * s, y - 70 * s, 20, INK, k)

def salt_cube(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.move_to(x - s, y - 0.4 * s); cx.line_to(x, y - 0.9 * s); cx.line_to(x + s, y - 0.4 * s); cx.line_to(x, y + 0.1 * s); cx.close_path(); _f(cx, (1, 1, 1), k, 2)
    cx.new_path(); cx.move_to(x - s, y - 0.4 * s); cx.line_to(x, y + 0.1 * s); cx.line_to(x, y + s); cx.line_to(x - s, y + 0.5 * s); cx.close_path(); _f(cx, (0.90, 0.92, 0.95), k, 2)
    cx.new_path(); cx.move_to(x + s, y - 0.4 * s); cx.line_to(x, y + 0.1 * s); cx.line_to(x, y + s); cx.line_to(x + s, y + 0.5 * s); cx.close_path(); _f(cx, (0.82, 0.85, 0.90), k, 2)

def shaker(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 0.4 * s, y - 0.9 * s, 0.8 * s, 0.9 * s, 0.15 * s); _f(cx, (1, 1, 1), k, 2)
    cx.new_path(); cx.arc(x, y - 0.9 * s, 0.4 * s, math.pi, 2 * math.pi); _f(cx, (0.75, 0.76, 0.80), k, 2)
    for dx in (-0.15, 0, 0.15): cx.new_path(); cx.arc(x + dx * s, y - 1.1 * s, 0.04 * s, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.fill()
    text(cx, "СОЛ", x, y - 0.35 * s, 0.28 * s, INK, k, "c")

def balance(cx, x, y, s, k, tilt, lab_l, col_l, lab_r, col_r):
    """везна; tilt -1..1 (0 = равновесие)"""
    if k <= 0: return
    a = tilt * 0.25
    cx.new_path(); cx.move_to(x, y); cx.line_to(x, y + 1.2 * s); cx.set_source_rgba(*INK, k); cx.set_line_width(6); cx.stroke()
    cx.new_path(); cx.move_to(x - 0.5 * s, y + 1.3 * s); cx.line_to(x + 0.5 * s, y + 1.3 * s); cx.set_line_width(8); cx.stroke()
    lx, ly = x - s * math.cos(a), y - s * math.sin(a); rx, ry = x + s * math.cos(a), y + s * math.sin(a)
    cx.new_path(); cx.move_to(lx, ly); cx.line_to(rx, ry); cx.set_line_width(6); cx.stroke()
    cx.new_path(); cx.arc(x, y, 9, 0, 2 * math.pi); _f(cx, (0.95, 0.75, 0.20), k, 2)
    for px, py, lab, col in ((lx, ly, lab_l, col_l), (rx, ry, lab_r, col_r)):
        cx.new_path(); cx.move_to(px, py); cx.line_to(px - 0.3 * s, py + 0.5 * s); cx.move_to(px, py); cx.line_to(px + 0.3 * s, py + 0.5 * s); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
        cx.new_path(); cx.move_to(px - 0.38 * s, py + 0.5 * s); cx.curve_to(px - 0.3 * s, py + 0.72 * s, px + 0.3 * s, py + 0.72 * s, px + 0.38 * s, py + 0.5 * s); cx.close_path(); _f(cx, col, k, 2)
        text(cx, lab, px, py + 0.95 * s, 26, INK, k, "c")

def co2(cx, x, y, r, k):
    if k <= 0: return
    for dx, col in ((-1.4, (0.88, 0.25, 0.22)), (1.4, (0.88, 0.25, 0.22)), (0, (0.25, 0.25, 0.28))):
        cx.new_path(); cx.arc(x + dx * r, y, r * (1.0 if dx == 0 else 0.85), 0, 2 * math.pi); _f(cx, col, k, 1.5)

def notebook(cx, x, y, w, h, k, s, kx=0.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(-0.04)
    cx.new_path(); rrect(cx, -w / 2, -h / 2, w, h, 8); _f(cx, (1, 1, 1), k, 2)
    for i in range(6): cx.new_path(); cx.move_to(-w / 2 + 10, -h / 2 + 30 + i * 26); cx.line_to(w / 2 - 10, -h / 2 + 30 + i * 26); cx.set_source_rgba(0.55, 0.70, 0.90, 0.6 * k); cx.set_line_width(1.5); cx.stroke()
    cx.new_path(); cx.move_to(-w / 2 + 30, -h / 2); cx.line_to(-w / 2 + 30, h / 2); cx.set_source_rgba(0.90, 0.40, 0.40, 0.7 * k); cx.stroke()
    ls = wrap(cx, s, w - 60, 22)
    for i, ln in enumerate(ls): text(cx, ln, -w / 2 + 40, -h / 2 + 50 + i * 26, 22, (0.15, 0.25, 0.55), k)
    if kx > 0:
        e = ease(kx); cx.set_source_rgba(0.88, 0.15, 0.15, k); cx.set_line_width(12); cx.set_line_cap(1)
        cx.new_path(); cx.move_to(-w * 0.35, -h * 0.35); cx.line_to(lerp(-w * 0.35, w * 0.35, min(1, e * 2)), lerp(-h * 0.35, h * 0.35, min(1, e * 2))); cx.stroke()
        if e > 0.5: cx.new_path(); cx.move_to(w * 0.35, -h * 0.35); cx.line_to(lerp(w * 0.35, -w * 0.35, (e - 0.5) * 2), lerp(-h * 0.35, h * 0.35, (e - 0.5) * 2)); cx.stroke()
    cx.restore()

def bulb(cx, x, y, s, k, t):
    if k <= 0: return
    for i in range(8):
        a = i * math.pi / 4; cx.new_path(); cx.move_to(x + 0.55 * s * math.cos(a), y + 0.55 * s * math.sin(a)); cx.line_to(x + 0.75 * s * math.cos(a), y + 0.75 * s * math.sin(a))
        cx.set_source_rgba(0.98, 0.80, 0.15, k * (0.6 + 0.4 * math.sin(t * 6))); cx.set_line_width(4); cx.stroke()
    cx.new_path(); cx.arc(x, y, 0.4 * s, 0, 2 * math.pi); _f(cx, (1.0, 0.92, 0.45), k, 2)
    cx.new_path(); cx.rectangle(x - 0.18 * s, y + 0.38 * s, 0.36 * s, 0.22 * s); _f(cx, (0.70, 0.72, 0.76), k, 2)

def magnifier(cx, x, y, s, k):
    cx.new_path(); cx.arc(x - 0.1 * s, y - 0.1 * s, 0.3 * s, 0, 2 * math.pi); _f(cx, (0.85, 0.93, 1.0), k, 3)
    cx.new_path(); cx.move_to(x + 0.12 * s, y + 0.12 * s); cx.line_to(x + 0.42 * s, y + 0.42 * s); cx.set_source_rgba(*INK, k); cx.set_line_width(6); cx.stroke()
