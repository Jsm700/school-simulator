# Рисунки за „Последователно свързване“: елха с гирлянда, истинска крушка, уреди със стрелка, искра, учени, тунели, стълб на напрежението, броячи
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, "..", "7-bel-uslovno"))
from engine import *
import art
from art import SKIN

def _o(cx, k, lw=2.5):
    cx.set_source_rgba(*INK, k); cx.set_line_width(lw); cx.stroke()
def _f(cx, col, k, lw=2.5):
    cx.set_source_rgba(*col, k); cx.fill_preserve(); _o(cx, k, lw)

BULBC = [(0.95, 0.30, 0.25), (0.98, 0.80, 0.20), (0.30, 0.65, 0.95), (0.40, 0.85, 0.45), (0.85, 0.45, 0.90)]

def xmas_tree(cx, x, y, h, k, t, on=1.0, broken_i=-1, kb=0.0):
    """елха с гирлянда; (x, y) = върха; on 0..1 — светят ли; broken_i — коя крушка пуква (kb = момента)"""
    if k <= 0: return []
    w = h * 0.75
    cx.new_path(); cx.rectangle(x - h * 0.05, y + h, h * 0.1, h * 0.12); cx.set_source_rgba(0.45, 0.30, 0.18, k); cx.fill()
    for i in range(4):
        ty = y + i * h * 0.22; bw = w * (0.30 + i * 0.22) / 2; by = ty + h * 0.34
        cx.new_path(); cx.move_to(x, ty); cx.line_to(x + bw, by); cx.line_to(x - bw, by); cx.close_path()
        cx.set_source_rgba(*mix((0.15, 0.50, 0.28), (0.10, 0.38, 0.20), i / 3), k); cx.fill()
    # звезда
    cx.new_path()
    for i in range(10):
        r = h * (0.06 if i % 2 == 0 else 0.025); a = -math.pi / 2 + i * math.pi / 5
        cx.line_to(x + r * math.cos(a), y - h * 0.02 + r * math.sin(a))
    cx.close_path(); cx.set_source_rgba(0.98, 0.80, 0.15, k); cx.fill()
    # гирлянда: 3 дъги
    pts = []
    for j, (u0, v0, u1, v1) in enumerate(((-0.12, 0.22, 0.16, 0.30), (0.20, 0.42, -0.26, 0.55), (-0.32, 0.70, 0.36, 0.86))):
        x0, y0, x1, y1 = x + u0 * w, y + v0 * h, x + u1 * w, y + v1 * h
        cx.new_path(); cx.move_to(x0, y0); cx.curve_to(lerp(x0, x1, 0.3), lerp(y0, y1, 0.3) + 18, lerp(x0, x1, 0.7), lerp(y0, y1, 0.7) + 18, x1, y1)
        cx.set_source_rgba(0.12, 0.30, 0.15, k); cx.set_line_width(2.5); cx.stroke()
        for i in range(6):
            u = (i + 0.5) / 6; px = lerp(x0, x1, u); py = lerp(y0, y1, u) + 18 * 4 * u * (1 - u) * 0.75 + 6
            pts.append((px, py))
    for i, (px, py) in enumerate(pts):
        c = BULBC[i % 5]; lit = on * (0.75 + 0.25 * math.sin(t * 3 + i * 1.7))
        if i == broken_i and kb > 0: lit = 0
        if lit > 0:
            g = cairo.RadialGradient(px, py, 2, px, py, 22); g.add_color_stop_rgba(0, *c, 0.55 * lit * k); g.add_color_stop_rgba(1, *c, 0)
            cx.new_path(); cx.arc(px, py, 22, 0, 2 * math.pi); cx.set_source(g); cx.fill()
        cx.new_path(); cx.save(); cx.translate(px, py); cx.scale(1, 1.35); cx.arc(0, 0, 6.5, 0, 2 * math.pi); cx.restore()
        cx.set_source_rgba(*mix((0.55, 0.55, 0.60), c, lit), k); cx.fill()
        cx.new_path(); cx.rectangle(px - 3, py - 13, 6, 5); cx.set_source_rgba(0.35, 0.35, 0.38, k); cx.fill()
    if 0 <= broken_i < len(pts) and kb > 0:
        spark(cx, pts[broken_i][0], pts[broken_i][1], kb, t, 1.4)
    return pts

def spark(cx, x, y, f, t, s=1.0):
    """искра „пук!“ и димче; f = 0..1 от момента на изгарянето"""
    if f <= 0: return
    if f < 0.6:
        a = 1 - f / 0.6
        for i in range(8):
            an = i * math.pi / 4 + 0.3; r0 = 8 * s; r1 = (20 + 30 * f) * s
            cx.new_path(); cx.move_to(x + r0 * math.cos(an), y + r0 * math.sin(an)); cx.line_to(x + r1 * math.cos(an), y + r1 * math.sin(an))
            cx.set_source_rgba(1.0, 0.75, 0.10, a); cx.set_line_width(4 * s); cx.stroke()
        text(cx, "пук!", x + 30 * s, y - 30 * s, 26 * s, (0.90, 0.40, 0.10), a, "c")
    for i in range(3):
        u = min(1, f * 1.2 + i * 0.1)
        cx.new_path(); cx.arc(x + (i - 1) * 8 * s + 10 * u * s, y - 20 * s - 50 * u * s, (8 + 10 * u) * s, 0, 2 * math.pi)
        cx.set_source_rgba(0.55, 0.55, 0.58, 0.45 * (1 - u)); cx.fill()

def real_bulb(cx, x, y, s, k, glow=0.0, broken=0.0):
    """крушка с нишка и фасунга; (x, y) = центъра на стъклото"""
    if k <= 0: return
    if glow > 0:
        g = cairo.RadialGradient(x, y, 5, x, y, 90 * s); g.add_color_stop_rgba(0, 1, 0.9, 0.4, 0.7 * glow * k); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0)
        cx.new_path(); cx.arc(x, y, 90 * s, 0, 2 * math.pi); cx.set_source(g); cx.fill()
    cx.new_path(); cx.arc(x, y, 34 * s, math.pi * 0.72, math.pi * 2.28); cx.line_to(x + 14 * s, y + 46 * s); cx.line_to(x - 14 * s, y + 46 * s); cx.close_path()
    cx.set_source_rgba(*mix((0.95, 0.97, 1.0), (1.0, 0.95, 0.65), glow), 0.9 * k); cx.fill_preserve(); _o(cx, k, 2.5)
    cx.new_path(); rrect(cx, x - 15 * s, y + 46 * s, 30 * s, 26 * s, 4 * s); _f(cx, (0.70, 0.72, 0.76), k, 2)
    for i in range(3): cx.new_path(); cx.move_to(x - 15 * s, y + (52 + i * 7) * s); cx.line_to(x + 15 * s, y + (54 + i * 7) * s); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(1.5); cx.stroke()
    # нишка
    fc = mix((0.35, 0.35, 0.38), (1.0, 0.65, 0.10), glow)
    cx.new_path(); cx.move_to(x - 8 * s, y + 40 * s); cx.line_to(x - 10 * s, y); cx.move_to(x + 8 * s, y + 40 * s); cx.line_to(x + 10 * s, y)
    cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(1.5); cx.stroke()
    if broken <= 0:
        cx.new_path(); cx.move_to(x - 10 * s, y)
        for i in range(1, 9): cx.line_to(x - 10 * s + i * 2.5 * s, y + (-5 if i % 2 else 0) * s)
        cx.set_source_rgba(*fc, k); cx.set_line_width(2.5); cx.stroke()
    else:
        g = 5 * broken * s
        cx.new_path(); cx.move_to(x - 10 * s, y); cx.line_to(x - 2 * s - g, y - 6 * s * broken); cx.move_to(x + 10 * s, y); cx.line_to(x + 2 * s + g, y - 6 * s * broken)
        cx.set_source_rgba(0.35, 0.35, 0.38, k); cx.set_line_width(2.5); cx.stroke()

def dial(cx, x, y, k, letter="A", frac=0.0, val="", col=(0.85, 0.40, 0.15), s=1.0):
    """уред със стрелка; frac 0..1 — отклонението"""
    if k <= 0: return
    w, h = 96 * s, 76 * s
    cx.new_path(); rrect(cx, x - w / 2, y - h / 2, w, h, 12 * s); _f(cx, (0.98, 0.97, 0.94), k)
    cx.new_path(); cx.arc(x, y + h * 0.32, h * 0.62, math.pi * 1.18, math.pi * 1.82); cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(2); cx.stroke()
    for i in range(6):
        a = math.pi * (1.18 + 0.64 * i / 5); r0, r1 = h * 0.56, h * 0.64
        cx.new_path(); cx.move_to(x + r0 * math.cos(a), y + h * 0.32 + r0 * math.sin(a)); cx.line_to(x + r1 * math.cos(a), y + h * 0.32 + r1 * math.sin(a)); cx.stroke()
    a = math.pi * (1.18 + 0.64 * frac)
    cx.new_path(); cx.move_to(x, y + h * 0.32); cx.line_to(x + h * 0.6 * math.cos(a), y + h * 0.32 + h * 0.6 * math.sin(a)); cx.set_source_rgba(0.85, 0.15, 0.15, k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); cx.arc(x, y + h * 0.32, 4 * s, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.fill()
    text(cx, letter, x + w / 2 - 14 * s, y + h / 2 - 8 * s, 20 * s, col, k, "c")
    if val:
        cx.new_path(); rrect(cx, x - 50 * s, y + h / 2 + 6 * s, 100 * s, 34 * s, 8); cx.set_source_rgba(0.12, 0.14, 0.12, k); cx.fill()
        text(cx, val, x, y + h / 2 + 31 * s, 22 * s, (0.45, 1, 0.45), k, "c")

def scientist(cx, x, y, s, k, coat, beard=False, flip=False, arms=None):
    st = dict(hair=(0.85, 0.85, 0.85), shirt=coat, pants=(0.20, 0.18, 0.18), kind="grandpa" if beard else "dad")
    art.person(cx, x, y, s, k, st, "smile", arms=arms, flip=flip)
    cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s)
    # бяла яка (жабо)
    cx.new_path(); cx.move_to(-14, -128); cx.line_to(0, -100); cx.line_to(14, -128); cx.close_path(); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    if beard:
        cx.new_path(); cx.move_to(-28, -160); cx.curve_to(-26, -110, 26, -110, 28, -160); cx.close_path(); cx.set_source_rgba(0.88, 0.88, 0.88, k); cx.fill()
    else:  # перука
        for sx in (-1, 1):
            for j in range(3): cx.new_path(); cx.arc(sx * 42, -180 + j * 16, 10, 0, 2 * math.pi); cx.set_source_rgba(0.92, 0.92, 0.92, k); cx.fill()
    cx.restore()

def scroll(cx, x, y, w, h, k, lines):
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y, w, h, 6); _f(cx, (0.98, 0.94, 0.82), k, 2)
    for yy in (y, y + h):
        cx.new_path(); rrect(cx, x - 8, yy - 8, w + 16, 16, 8); _f(cx, (0.85, 0.74, 0.52), k, 2)
    for i, (s, col) in enumerate(lines): text(cx, s, x + w / 2, y + 40 + i * 32, 24, col, k, "c")

def tunnels(cx, x, y, w, k, t):
    """еднолентов път през два тунела, колички минават през двата"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y, w, 120, 14); cx.set_source_rgba(0.80, 0.90, 0.75, k); cx.fill()
    cx.new_path(); cx.rectangle(x + 8, y + 72, w - 16, 26); cx.set_source_rgba(0.40, 0.40, 0.42, k); cx.fill()
    for i in range(6): cx.new_path(); cx.rectangle(x + 16 + i * (w - 32) / 6, y + 84, 14, 3); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    cars = []
    for i in range(4):
        u = ((t * 0.15) + i / 4) % 1; cx2 = x + 8 + u * (w - 16)
        cx.new_path(); rrect(cx, cx2 - 12, y + 74, 24, 14, 4); cx.set_source_rgba(*BULBC[i], k); cx.fill()
    for tx in (x + w * 0.32, x + w * 0.70):
        cx.new_path(); cx.move_to(tx - 46, y + 100); cx.curve_to(tx - 40, y + 20, tx + 40, y + 20, tx + 46, y + 100); cx.close_path(); _f(cx, (0.55, 0.48, 0.42), k, 2)
        cx.new_path(); cx.move_to(tx - 18, y + 98); cx.line_to(tx - 18, y + 80); cx.arc(tx, y + 80, 18, math.pi, 2 * math.pi); cx.line_to(tx + 18, y + 98); cx.close_path(); cx.set_source_rgba(0.12, 0.10, 0.10, k); cx.fill()
    text(cx, "един път — два тунела", x + w / 2, y + 116, 16, MUTED, k, "c")

def vbar(cx, x, y0, h, total, parts, k, ks):
    """стълб на напрежението: total (V), parts = [(V, цвят, етикет)] — ks 0..1 колко са разделени"""
    if k <= 0: return
    w = 70
    cx.new_path(); rrect(cx, x - w / 2, y0, w, h, 10); cx.set_source_rgba(0.20, 0.35, 0.65, k * (1 - ks)); cx.fill()
    text(cx, f"{total}", x, y0 + h / 2 + 8, 20 if len(str(total)) > 3 else 26, (1, 1, 1), k * (1 - ks), "c")
    if ks > 0:
        yy = y0; e = ease(ks)
        for i, (v, col, lab) in enumerate(parts):
            hh = h * v / (float(str(total).replace(",", ".").split()[0]) if str(total).strip() else sum(p[0] for p in parts)); off = (1 - e) * (i * 2 - 1) * 40
            cx.new_path(); rrect(cx, x - w / 2 + off, yy + 4 * e * i, w, hh - 4, 10); cx.set_source_rgba(*col, ks * k); cx.fill()
            text(cx, lab, x + off, yy + hh / 2 + 10 + 4 * e * i, 24, (1, 1, 1), ks * k, "c")
            yy += hh
    text(cx, "V", x, y0 - 12, 22, MUTED, k, "c")

def counter(cx, x, y, n, k, label):
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 50, y - 24, 100, 48, 10); cx.set_source_rgba(0.12, 0.14, 0.12, k); cx.fill()
    text(cx, str(n), x, y + 12, 30, (0.45, 1, 0.45), k, "c")
    text(cx, label, x, y + 48, 18, MUTED, k, "c")

def eater(cx, x, y, k, t, mouth=0.0):
    """лампа с уста, която „яде“ ток"""
    if k <= 0: return
    real_bulb(cx, x, y, 1.3, k, 0.6)
    if mouth > 0:
        m = 0.5 + 0.5 * math.sin(t * 10)
        cx.new_path(); cx.move_to(x - 28, y + 8); cx.arc(x - 28, y + 8, 18, -0.6 * m * mouth, 0.6 * m * mouth); cx.close_path(); cx.set_source_rgba(0.55, 0.15, 0.15, k); cx.fill()
        for sx in (-12, 12): cx.new_path(); cx.arc(x + sx, y - 16, 4, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.fill()

def rays(cx, x, y, k, t, r0=60):
    if k <= 0: return
    for i in range(10):
        a = i * math.pi / 5 + 0.2; f = (t * 0.8 + i * 0.13) % 1
        cx.new_path(); cx.move_to(x + (r0 + 20 * f) * math.cos(a), y + (r0 + 20 * f) * math.sin(a)); cx.line_to(x + (r0 + 40 + 20 * f) * math.cos(a), y + (r0 + 40 + 20 * f) * math.sin(a))
        cx.set_source_rgba(0.98, 0.75, 0.15, k * (1 - f)); cx.set_line_width(4); cx.stroke()

def resistor(cx, x, y, w, k):
    cx.new_path(); cx.move_to(x - w / 2, y)
    for i in range(1, 8): cx.line_to(x - w / 2 + i * w / 8, y + (-10 if i % 2 else 10))
    cx.line_to(x + w / 2, y); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
