# Рисунки за „Швеция“: предмети, природа, Стокхолм, крал и парламент, стопанство, скандинавският модел
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, "..", "7-bel-uslovno"))
from engine import *
import art
from art import SKIN

SBLUE, SYEL = (0.0, 0.42, 0.66), (1.0, 0.80, 0.0)
WOOD, WOODD = (0.78, 0.58, 0.36), (0.55, 0.38, 0.22)
COIN = (0.98, 0.78, 0.18)

def _o(cx, k, lw=2.5):
    cx.set_source_rgba(*INK, k); cx.set_line_width(lw); cx.stroke()

def _f(cx, col, k, lw=2.5):
    cx.set_source_rgba(*col, k); cx.fill_preserve(); _o(cx, k, lw)

def swe_flag(cx, x, y, w, k, pole=False, t=0.0):
    """шведско знаме; (x, y) = горе вляво"""
    if k <= 0: return
    h = w * 0.62
    if pole:
        cx.new_path(); cx.move_to(x, y + h * 2.2); cx.line_to(x, y - 4); cx.set_source_rgba(0.35, 0.3, 0.25, k); cx.set_line_width(3); cx.stroke()
    def wy(u): return (3 * math.sin(u * 5 - t * 4) * u) if pole else 0
    n = 12
    cx.new_path()
    for j in range(n + 1): u = j / n; cx.line_to(x + u * w, y + wy(u))
    for j in range(n, -1, -1): u = j / n; cx.line_to(x + u * w, y + h + wy(u))
    cx.close_path(); cx.set_source_rgba(*SBLUE, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(1.2); cx.stroke()
    cx.new_path(); cx.rectangle(x + w * 0.31, y - 0.5 + wy(0.36), w * 0.13, h + 1); cx.set_source_rgba(*SYEL, k); cx.fill()
    cx.new_path(); n2 = 12
    for j in range(n2 + 1): u = j / n2; cx.line_to(x + u * w, y + h * 0.42 + wy(u))
    for j in range(n2, -1, -1): u = j / n2; cx.line_to(x + u * w, y + h * 0.58 + wy(u))
    cx.close_path(); cx.fill()

def armchair(cx, x, y, s, k):
    """кресло + лампа; (x, y) = пода в средата"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    for dx in (-48, 40): cx.new_path(); cx.rectangle(dx, -10, 8, 12); cx.set_source_rgba(*WOODD, k); cx.fill()
    cx.new_path(); rrect(cx, -52, -60, 104, 52, 14); _f(cx, (0.93, 0.70, 0.22), k)                 # седалка
    cx.new_path(); rrect(cx, -44, -120, 88, 70, 18); _f(cx, (0.96, 0.76, 0.30), k)                 # облегалка
    for sx in (-1, 1): cx.new_path(); rrect(cx, sx * 52 - 12, -78, 24, 64, 10); _f(cx, (0.88, 0.62, 0.18), k)
    cx.new_path(); rrect(cx, -30, -100, 60, 34, 10); _f(cx, (0.20, 0.55, 0.62), k)                 # възглавничка
    # лампа
    cx.new_path(); cx.move_to(88, 0); cx.line_to(88, -140); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke()
    cx.new_path(); cx.move_to(70, 0); cx.line_to(106, 0); cx.stroke()
    cx.new_path(); cx.move_to(68, -140); cx.line_to(108, -140); cx.line_to(98, -172); cx.line_to(78, -172); cx.close_path(); _f(cx, (0.98, 0.95, 0.85), k)
    cx.restore()

def car(cx, x, y, s, k, col=(0.20, 0.45, 0.85)):
    """комби отстрани; (x, y) = земята в средата"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); cx.move_to(-90, -18); cx.line_to(-90, -44); cx.line_to(-60, -48); cx.line_to(-34, -78); cx.line_to(60, -78); cx.line_to(78, -50); cx.line_to(92, -46); cx.line_to(92, -18); cx.close_path()
    _f(cx, col, k)
    for (a, b) in ((-30, 10), (16, 56)):
        cx.new_path(); cx.move_to(a, -50); cx.line_to(a + (6 if a < 0 else 0), -72); cx.line_to(b - (0 if b < 50 else 6), -72); cx.line_to(b, -50); cx.close_path(); _f(cx, (0.75, 0.88, 0.97), k, 2)
    cx.new_path(); cx.move_to(-32, -50); cx.line_to(-56, -48); cx.line_to(-34, -72); cx.close_path(); _f(cx, (0.75, 0.88, 0.97), k, 2)
    cx.new_path(); cx.rectangle(84, -40, 8, 8); cx.set_source_rgba(1, 0.9, 0.5, k); cx.fill()
    for wx in (-55, 58):
        cx.new_path(); cx.arc(wx, -16, 17, 0, 2 * math.pi); _f(cx, (0.18, 0.18, 0.2), k); cx.new_path(); cx.arc(wx, -16, 7, 0, 2 * math.pi); cx.set_source_rgba(0.8, 0.8, 0.82, k); cx.fill()
    cx.restore()

def truck(cx, x, y, s, k, col=(0.85, 0.35, 0.25)):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); rrect(cx, -95, -86, 120, 70, 6); _f(cx, (0.92, 0.92, 0.94), k)
    cx.new_path(); cx.move_to(30, -16); cx.line_to(30, -80); cx.line_to(70, -80); cx.line_to(92, -50); cx.line_to(92, -16); cx.close_path(); _f(cx, col, k)
    cx.new_path(); cx.move_to(40, -52); cx.line_to(40, -72); cx.line_to(66, -72); cx.line_to(82, -52); cx.close_path(); _f(cx, (0.75, 0.88, 0.97), k, 2)
    for wx in (-70, -40, 62): cx.new_path(); cx.arc(wx, -14, 15, 0, 2 * math.pi); _f(cx, (0.18, 0.18, 0.2), k)
    cx.restore()

def phone(cx, x, y, s, k, t=0.0):
    """смартфон с вълни на мрежата; (x, y) = центъра"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); rrect(cx, -40, -76, 80, 152, 14); _f(cx, (0.15, 0.16, 0.2), k)
    cx.new_path(); rrect(cx, -33, -64, 66, 124, 6); cx.set_source_rgba(0.55, 0.78, 0.98, k); cx.fill()
    for i in range(4): cx.new_path(); cx.rectangle(-22 + i * 12, 30 - i * 10, 8, 10 + i * 10); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    for i, r in enumerate((26, 44, 62)):
        ph = (t * 1.5 - i * 0.25) % 1
        cx.new_path(); cx.arc(0, -96, r, -math.pi * 0.8, -math.pi * 0.2); cx.set_source_rgba(0.20, 0.45, 0.85, k * (0.4 + 0.6 * (1 - ph))); cx.set_line_width(6); cx.stroke()
    cx.restore()

def mountains(cx, pts, k, s=1.0):
    for i, (x, y) in enumerate(pts):
        kk = k
        if kk <= 0: continue
        h = 26 * s; w = 20 * s
        cx.new_path(); cx.move_to(x - w, y + h * 0.35); cx.line_to(x, y - h * 0.65); cx.line_to(x + w, y + h * 0.35); cx.close_path(); _f(cx, (0.55, 0.45, 0.38), kk, 1.5)
        cx.new_path(); cx.move_to(x - w * 0.35, y - h * 0.3); cx.line_to(x, y - h * 0.65); cx.line_to(x + w * 0.35, y - h * 0.3); cx.close_path(); cx.set_source_rgba(1, 1, 1, kk); cx.fill()

def waves(cx, x, y, k, t, n=3, col=(0.30, 0.55, 0.85)):
    if k <= 0: return
    cx.set_line_width(3); cx.set_line_cap(1)
    for i in range(n):
        xx = x + i * 26 + 4 * math.sin(t * 2 + i)
        cx.new_path(); cx.arc(xx, y, 9, math.pi * 1.1, math.pi * 1.9); cx.set_source_rgba(*col, k); cx.stroke()

def sky_day(cx, x, y, w, h, k, t):
    """полярен ден: слънцето обикаля над хоризонта и не залязва"""
    if k <= 0: return
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 16); cx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, 0.55, 0.80, 0.98); g.add_color_stop_rgb(1, 0.90, 0.96, 1.0)
    cx.rectangle(x, y, w, h); cx.set_source(g); cx.paint_with_alpha(k)
    hz = y + h * 0.78
    a = t * 0.9; sx = x + w / 2 + w * 0.36 * math.cos(a); sy = y + h * 0.40 - h * 0.18 * math.sin(a)
    cx.new_path(); cx.save(); cx.translate(x + w / 2, y + h * 0.40); cx.scale(w * 0.36, h * 0.18); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()
    cx.set_source_rgba(0.95, 0.60, 0.10, 0.6 * k); cx.set_line_width(2); cx.set_dash([6, 6]); cx.stroke(); cx.set_dash([])
    cx.set_line_width(3)
    for i in range(10):
        an = i * math.pi / 5 + t; cx.new_path(); cx.move_to(sx + 22 * math.cos(an), sy + 22 * math.sin(an)); cx.line_to(sx + 30 * math.cos(an), sy + 30 * math.sin(an)); cx.set_source_rgba(0.98, 0.70, 0.10, k); cx.stroke()
    cx.new_path(); cx.arc(sx, sy, 17, 0, 2 * math.pi); cx.set_source_rgba(0.99, 0.80, 0.15, k); cx.fill()
    cx.new_path(); cx.move_to(x, hz);
    for i in range(9): cx.line_to(x + i * w / 8, hz - 10 * abs(math.sin(i * 1.3)))
    cx.line_to(x + w, y + h); cx.line_to(x, y + h); cx.close_path(); cx.set_source_rgba(0.35, 0.60, 0.38, k); cx.fill()
    cx.restore()

def sky_night(cx, x, y, w, h, k, t):
    """полярна нощ: тъмно, луна, звезди, северно сияние"""
    if k <= 0: return
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 16); cx.clip()
    cx.set_source_rgba(0.07, 0.09, 0.22, k); cx.paint()
    rnd = random.Random(5)
    for i in range(40):
        sx, sy = x + rnd.random() * w, y + rnd.random() * h * 0.7; tw = 0.5 + 0.5 * math.sin(t * 3 + i)
        cx.new_path(); cx.arc(sx, sy, 1.2 + rnd.random() * 1.3, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 0.9, k * (0.4 + 0.6 * tw)); cx.fill()
    for j, (col, off) in enumerate((((0.30, 0.95, 0.55), 0.0), ((0.45, 0.80, 0.95), 1.3))):
        for i in range(36):
            u = i / 35; xx = x + u * w; yy = y + h * (0.30 + 0.12 * math.sin(u * 5 + t * 0.8 + off)) + j * 14
            g = cairo.LinearGradient(xx, yy - 50, xx, yy + 10); g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(1, *col, 0.8 * k)
            cx.rectangle(xx, yy - 50, w / 35 + 1, 60); cx.set_source(g); cx.fill()
    mx, my = x + w * 0.80, y + h * 0.22
    cx.new_path(); cx.arc(mx, my, 18, 0, 2 * math.pi); cx.set_source_rgba(0.97, 0.95, 0.85, k); cx.fill()
    cx.new_path(); cx.arc(mx + 8, my - 5, 15, 0, 2 * math.pi); cx.set_source_rgba(0.07, 0.09, 0.22, k); cx.fill()
    cx.new_path(); cx.move_to(x, y + h * 0.82)
    for i in range(9): cx.line_to(x + i * w / 8, y + h * 0.82 - 10 * abs(math.sin(i * 1.7)))
    cx.line_to(x + w, y + h); cx.line_to(x, y + h); cx.close_path(); cx.set_source_rgba(0.85, 0.88, 0.95, k); cx.fill()   # сняг
    cx.restore()

def tree(cx, x, y, s, k, col=(0.20, 0.52, 0.30)):
    """елха; (x, y) = основата"""
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 0.06 * s, y - 0.12 * s, 0.12 * s, 0.14 * s); cx.set_source_rgba(*WOODD, k); cx.fill()
    for i, (w, yy) in enumerate(((0.36, -0.12), (0.28, -0.38), (0.20, -0.62))):
        cx.new_path(); cx.move_to(x - w * s, y + yy * s); cx.line_to(x, y + (yy - 0.38) * s); cx.line_to(x + w * s, y + yy * s); cx.close_path()
        cx.set_source_rgba(*mix(col, (0.15, 0.40, 0.22), i * 0.3), k); cx.fill()

def logs(cx, x, y, s, k):
    if k <= 0: return
    for i, (dx, dy) in enumerate(((-0.25, 0), (0.25, 0), (0, -0.42))):
        cx.new_path(); cx.rectangle(x + dx * s - 0.5 * s, y + dy * s - 0.2 * s, 0.75 * s, 0.4 * s); _f(cx, WOOD, k, 2)
        cx.new_path(); cx.arc(x + dx * s + 0.25 * s, y + dy * s, 0.2 * s, 0, 2 * math.pi); _f(cx, (0.92, 0.78, 0.55), k, 2)
        cx.new_path(); cx.arc(x + dx * s + 0.25 * s, y + dy * s, 0.08 * s, 0, 2 * math.pi); cx.set_source_rgba(*WOODD, k); cx.set_line_width(1.5); cx.stroke()

def paper(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 0.35 * s, y - 0.45 * s, 0.7 * s, 0.9 * s); _f(cx, (1, 1, 1), k, 2)
    for i in range(4): cx.new_path(); cx.rectangle(x - 0.25 * s, y - 0.3 * s + i * 0.18 * s, 0.5 * s, 0.04 * s); cx.set_source_rgba(*MUTED, 0.6 * k); cx.fill()

def chair(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 0.3 * s, y - 0.05 * s, 0.6 * s, 0.1 * s); _f(cx, WOOD, k, 1.5)
    cx.new_path(); cx.rectangle(x - 0.3 * s, y - 0.55 * s, 0.1 * s, 1.0 * s); _f(cx, WOOD, k, 1.5)
    cx.new_path(); cx.rectangle(x + 0.2 * s, y, 0.1 * s, 0.45 * s); _f(cx, WOOD, k, 1.5)

def house(cx, x, y, s, k, col=(0.78, 0.22, 0.18)):
    """червена шведска къщичка; (x, y) = основата"""
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 0.4 * s, y - 0.5 * s, 0.8 * s, 0.5 * s); _f(cx, col, k, 2)
    cx.new_path(); cx.move_to(x - 0.5 * s, y - 0.5 * s); cx.line_to(x, y - 0.85 * s); cx.line_to(x + 0.5 * s, y - 0.5 * s); cx.close_path(); _f(cx, (0.25, 0.22, 0.22), k, 2)
    cx.new_path(); cx.rectangle(x - 0.1 * s, y - 0.3 * s, 0.2 * s, 0.3 * s); _f(cx, (1, 1, 1), k, 1.5)

def mine(cx, x, y, s, k):
    """вход на мина в хълм; (x, y) = основата на входа"""
    if k <= 0: return
    cx.new_path(); cx.move_to(x - 1.1 * s, y); cx.curve_to(x - 0.6 * s, y - 0.9 * s, x + 0.5 * s, y - 0.9 * s, x + 1.0 * s, y); cx.close_path(); _f(cx, (0.55, 0.47, 0.42), k, 2)
    cx.new_path(); cx.move_to(x - 0.28 * s, y); cx.line_to(x - 0.28 * s, y - 0.3 * s); cx.arc(x, y - 0.3 * s, 0.28 * s, math.pi, 2 * math.pi); cx.line_to(x + 0.28 * s, y); cx.close_path(); _f(cx, (0.12, 0.10, 0.10), k, 2)
    cx.new_path(); cx.move_to(x - 0.32 * s, y); cx.line_to(x - 0.32 * s, y - 0.62 * s); cx.line_to(x + 0.32 * s, y - 0.62 * s); cx.line_to(x + 0.32 * s, y); cx.set_source_rgba(*WOODD, k); cx.set_line_width(0.07 * s); cx.stroke()

def wagon(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.move_to(x - 0.45 * s, y - 0.45 * s); cx.line_to(x + 0.45 * s, y - 0.45 * s); cx.line_to(x + 0.38 * s, y - 0.1 * s); cx.line_to(x - 0.38 * s, y - 0.1 * s); cx.close_path(); _f(cx, (0.45, 0.45, 0.5), k, 2)
    for dx in (-0.25, 0, 0.25): cx.new_path(); cx.arc(x + dx * s, y - 0.5 * s, 0.13 * s, math.pi, 2 * math.pi); cx.close_path(); cx.set_source_rgba(0.50, 0.30, 0.25, k); cx.fill()
    for dx in (-0.25, 0.25): cx.new_path(); cx.arc(x + dx * s, y - 0.05 * s, 0.09 * s, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.fill()

def ship(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.move_to(x - 0.8 * s, y - 0.3 * s); cx.line_to(x + 0.9 * s, y - 0.3 * s); cx.line_to(x + 0.65 * s, y + 0.05 * s); cx.line_to(x - 0.65 * s, y + 0.05 * s); cx.close_path(); _f(cx, (0.20, 0.30, 0.50), k, 2)
    cx.new_path(); cx.rectangle(x + 0.3 * s, y - 0.65 * s, 0.4 * s, 0.35 * s); _f(cx, (1, 1, 1), k, 2)
    for i in range(3): cx.new_path(); cx.arc(x - 0.5 * s + i * 0.22 * s, y - 0.4 * s, 0.11 * s, math.pi, 2 * math.pi); cx.close_path(); cx.set_source_rgba(0.50, 0.30, 0.25, k); cx.fill()

def mast(cx, x, y, s, k, t=0.0):
    """антена; (x, y) = основата"""
    if k <= 0: return
    cx.set_source_rgba(*INK, k); cx.set_line_width(3)
    cx.new_path(); cx.move_to(x - 0.22 * s, y); cx.line_to(x, y - 0.8 * s); cx.line_to(x + 0.22 * s, y); cx.stroke()
    cx.new_path(); cx.move_to(x - 0.14 * s, y - 0.3 * s); cx.line_to(x + 0.14 * s, y - 0.3 * s); cx.stroke()
    for i, r in enumerate((0.16, 0.30)):
        ph = (t * 1.5 - i * 0.3) % 1
        for sg in (-1, 1):
            cx.new_path(); cx.arc(x, y - 0.8 * s, r * s, (-0.3 if sg > 0 else math.pi - 0.3 * -1) - 0.0, (0.3 if sg > 0 else math.pi + 0.3)); cx.set_source_rgba(0.20, 0.45, 0.85, k * (0.5 + 0.5 * (1 - ph))); cx.stroke()

def dam(cx, x, y, s, k, t=0.0):
    """язовирна стена с мълния; (x, y) = основата"""
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 1.0 * s, y - 0.75 * s, 0.9 * s, 0.75 * s); cx.set_source_rgba(0.40, 0.65, 0.92, k); cx.fill()
    cx.new_path(); cx.move_to(x - 0.15 * s, y); cx.line_to(x - 0.05 * s, y - 0.85 * s); cx.line_to(x + 0.15 * s, y - 0.85 * s); cx.line_to(x + 0.3 * s, y); cx.close_path(); _f(cx, (0.78, 0.78, 0.80), k, 2)
    for i in range(3):
        ph = (t * 1.2 + i / 3) % 1; cx.new_path(); cx.move_to(x + 0.3 * s, y - 0.15 * s + i * 0.05 * s); cx.curve_to(x + 0.5 * s, y - 0.1 * s, x + 0.7 * s, y, x + 1.0 * s, y)
        cx.set_source_rgba(0.40, 0.65, 0.92, k * 0.8); cx.set_line_width(4); cx.stroke()
    bolt(cx, x + 0.6 * s, y - 0.55 * s, 0.6 * s, k)

def bolt(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path()
    for px, py in ((0.1, -0.5), (-0.25, 0.05), (0, 0.05), (-0.1, 0.5), (0.25, -0.1), (0, -0.1)): cx.line_to(x + px * s, y + py * s)
    cx.close_path(); _f(cx, (0.99, 0.80, 0.10), k, 1.5)

def ore(cx, x, y, s, k):
    if k <= 0: return
    for dx, dy, r in ((-0.2, 0.05, 0.2), (0.15, 0.08, 0.18), (0, -0.12, 0.2)):
        cx.new_path(); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); _f(cx, (0.55, 0.35, 0.30), k, 1.5)
        cx.new_path(); cx.arc(x + dx * s - 0.05 * s, y + dy * s - 0.05 * s, 0.05 * s, 0, 2 * math.pi); cx.set_source_rgba(0.80, 0.78, 0.76, k); cx.fill()

def crown(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path()
    for px, py in ((-0.5, 0.3), (-0.5, -0.2), (-0.25, 0.05), (0, -0.35), (0.25, 0.05), (0.5, -0.2), (0.5, 0.3)): cx.line_to(x + px * s, y + py * s)
    cx.close_path(); _f(cx, (0.95, 0.75, 0.15), k, 2)
    for px, py in ((-0.5, -0.2), (0, -0.35), (0.5, -0.2)): cx.new_path(); cx.arc(x + px * s, y + py * s, 0.06 * s, 0, 2 * math.pi); cx.set_source_rgba(0.80, 0.15, 0.15, k); cx.fill()

def king(cx, x, y, s, k):
    if k <= 0: return
    # мантия
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); cx.move_to(-40, -125); cx.curve_to(-70, -60, -80, 0, -76, 40); cx.line_to(76, 40); cx.curve_to(80, 0, 70, -60, 40, -125); cx.close_path(); _f(cx, (0.55, 0.12, 0.18), k)
    cx.new_path(); cx.rectangle(-76, 30, 152, 12); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    cx.restore()
    art.person(cx, x, y, s, k, dict(hair=(0.45, 0.35, 0.25), shirt=(0.16, 0.22, 0.42), pants=(0.16, 0.22, 0.42), kind="dad"), "smile", legs=False)
    crown(cx, x, y - 222 * s, 70 * s, k)

def parliament(cx, x, y, w, k, kv=0.0, t=0.0, voters=True):
    """сграда на парламента с хора, които гласуват; (x, y) = основата, w = широчина"""
    if k <= 0: return
    h = w * 0.42
    cx.new_path(); cx.rectangle(x - w / 2, y - h, w, h); _f(cx, (0.93, 0.90, 0.82), k)
    cx.new_path(); cx.move_to(x - w / 2 - 14, y - h); cx.line_to(x, y - h - w * 0.16); cx.line_to(x + w / 2 + 14, y - h); cx.close_path(); _f(cx, (0.85, 0.82, 0.74), k)
    cx.new_path(); cx.rectangle(x - w / 2 - 10, y - 10, w + 20, 10); _f(cx, (0.80, 0.77, 0.70), k, 2)
    n = 6
    for i in range(n):
        cx.new_path(); cx.rectangle(x - w / 2 + 14 + i * (w - 40) / (n - 1), y - h + 8, 12, h - 18); _f(cx, (0.97, 0.95, 0.90), k, 1.5)
    swe_flag(cx, x - 18, y - h - w * 0.16 - 40, 36, k, True, t)
    # гласуващи хора пред сградата
    for i in range(5 if voters else 0):
        px = x - w / 2 + 30 + i * (w - 60) / 4; up = kv * (0.6 + 0.4 * math.sin(t * 5 + i * 1.3))
        cx.new_path(); cx.arc(px, y + 34, 13, 0, 2 * math.pi); _f(cx, SKIN, k, 2)
        cx.new_path(); rrect(cx, px - 14, y + 48, 28, 34, 8); _f(cx, [(0.20, 0.55, 0.62), (0.85, 0.45, 0.25), (0.45, 0.35, 0.65), (0.30, 0.55, 0.35), (0.80, 0.30, 0.35)][i], k, 2)
        if kv > 0:
            hy = y + 50 - 40 * up; cx.new_path(); cx.move_to(px + 12, y + 56); cx.line_to(px + 22, hy); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
            cx.new_path(); cx.rectangle(px + 14, hy - 20, 18, 22); _f(cx, (1, 1, 1), k * kv, 1.5)
            cx.new_path(); cx.move_to(px + 17, hy - 9); cx.line_to(px + 22, hy - 4); cx.line_to(px + 29, hy - 15); cx.set_source_rgba(*OK, k * kv); cx.set_line_width(2); cx.stroke()

def eu_ring(cx, x, y, r, k, ksw=0.0, t=0.0):
    """кръгът от звезди на ЕС; шведското знаме влиза в него (ksw 0..1)"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x - r * 1.6, y - r * 1.15, r * 3.2, r * 2.3, 12); cx.set_source_rgba(0.10, 0.25, 0.65, k); cx.fill()
    for i in range(12):
        a = i * math.pi / 6 - math.pi / 2; sx, sy = x + r * math.cos(a), y + r * math.sin(a)
        cx.new_path()
        for j in range(10):
            rr = r * 0.13 if j % 2 == 0 else r * 0.055; aa = -math.pi / 2 + j * math.pi / 5
            cx.line_to(sx + rr * math.cos(aa), sy + rr * math.sin(aa))
        cx.close_path(); cx.set_source_rgba(1, 0.85, 0.10, k); cx.fill()
    if ksw > 0:
        e = ease(ksw); fx = lerp(x + r * 3.0, x - r * 0.42, e); fy = y - r * 0.26
        swe_flag(cx, fx, fy, r * 0.84, min(1, ksw * 2) * k)

def coin(cx, x, y, r, k):
    cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); _f(cx, COIN, k, 1.5)
    text(cx, "€", x, y + r * 0.45, r * 1.2, (0.70, 0.50, 0.05), k, "c")

def school(cx, x, y, s, k):
    cx.new_path(); cx.rectangle(x - 0.6 * s, y - 0.6 * s, 1.2 * s, 0.6 * s); _f(cx, (0.95, 0.85, 0.65), k, 2)
    cx.new_path(); cx.move_to(x - 0.7 * s, y - 0.6 * s); cx.line_to(x, y - 0.95 * s); cx.line_to(x + 0.7 * s, y - 0.6 * s); cx.close_path(); _f(cx, (0.75, 0.30, 0.22), k, 2)
    cx.new_path(); cx.arc(x, y - 0.74 * s, 0.1 * s, 0, 2 * math.pi); _f(cx, (1, 1, 1), k, 1.5)
    for dx in (-0.4, 0.25): cx.new_path(); cx.rectangle(x + dx * s, y - 0.45 * s, 0.18 * s, 0.18 * s); _f(cx, (0.55, 0.78, 0.98), k, 1.5)
    cx.new_path(); cx.rectangle(x - 0.1 * s, y - 0.3 * s, 0.2 * s, 0.3 * s); _f(cx, WOODD, k, 1.5)

def hospital(cx, x, y, s, k):
    cx.new_path(); cx.rectangle(x - 0.55 * s, y - 0.9 * s, 1.1 * s, 0.9 * s); _f(cx, (1, 1, 1), k, 2)
    cx.new_path(); cx.rectangle(x - 0.08 * s, y - 0.8 * s, 0.16 * s, 0.42 * s); cx.rectangle(x - 0.21 * s, y - 0.67 * s, 0.42 * s, 0.16 * s); cx.set_source_rgba(0.85, 0.20, 0.18, k); cx.fill()
    for dx in (-0.42, 0.24): cx.new_path(); cx.rectangle(x + dx * s, y - 0.3 * s, 0.18 * s, 0.18 * s); _f(cx, (0.55, 0.78, 0.98), k, 1.5)

def kindergarten(cx, x, y, s, k):
    for i, col in enumerate(((0.95, 0.40, 0.35), (0.35, 0.65, 0.95), (0.98, 0.78, 0.20))):
        bx = x - 0.5 * s + i * 0.34 * s; cx.new_path(); rrect(cx, bx, y - 0.32 * s, 0.3 * s, 0.3 * s, 0.04 * s); _f(cx, col, k, 1.5)
        text(cx, "АБВ"[i], bx + 0.15 * s, y - 0.1 * s, 0.22 * s, (1, 1, 1), k, "c")
    cx.new_path(); rrect(cx, x - 0.33 * s, y - 0.64 * s, 0.3 * s, 0.3 * s, 0.04 * s); _f(cx, (0.40, 0.75, 0.45), k, 1.5); text(cx, "Г", x - 0.18 * s, y - 0.42 * s, 0.22 * s, (1, 1, 1), k, "c")
    cx.new_path(); cx.arc(x + 0.3 * s, y - 0.55 * s, 0.16 * s, 0, 2 * math.pi); _f(cx, (0.95, 0.40, 0.65), k, 1.5)
    cx.new_path(); cx.move_to(x + 0.3 * s, y - 0.39 * s); cx.line_to(x + 0.33 * s, y - 0.02 * s); cx.set_source_rgba(*INK, k); cx.set_line_width(1.5); cx.stroke()

def pensioner(cx, x, y, s, k):
    art.person(cx, x, y, s, k, dict(hair=(0.82, 0.82, 0.82), shirt=(0.55, 0.45, 0.35), pants=(0.35, 0.33, 0.30), kind="grandpa"), "smile", arms={"r": dict(hand=(48, -40))})
    cx.new_path(); cx.move_to(x + 48 * s, y - 40 * s); cx.line_to(x + 56 * s, y + 90 * s); cx.set_source_rgba(*WOODD, k); cx.set_line_width(max(2, 7 * s)); cx.stroke()
    cx.new_path(); cx.arc(x + 40 * s, y - 42 * s, 9 * s, math.pi, 2 * math.pi); cx.stroke()

def state(cx, x, y, w, k, t=0.0):
    """сградата „държава“"""
    if k <= 0: return
    parliament(cx, x, y, w, k, 0.0, t)

def globe(cx, x, y, r, k, P2, polys_swe, polys_all):
    if k <= 0: return
    cx.save(); cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.clip()
    cx.set_source_rgba(0.75, 0.87, 0.97, k); cx.paint()
    for polys, col in ((polys_all, (0.78, 0.84, 0.70)), (polys_swe, (0.99, 0.72, 0.10))):
        cx.new_path()
        for pts in polys:
            cx.move_to(*pts[0])
            for p in pts[1:]: cx.line_to(*p)
            cx.close_path()
        cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(1, 1, 1, 0.8 * k); cx.set_line_width(0.8); cx.stroke()
    cx.restore()
    cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    g = cairo.RadialGradient(x - r * 0.4, y - r * 0.4, r * 0.1, x, y, r); g.add_color_stop_rgba(0, 1, 1, 1, 0.22 * k); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.set_source(g); cx.fill()

def person_icon(cx, x, y, s, k, col):
    cx.new_path(); cx.arc(x, y - 0.75 * s, 0.22 * s, 0, 2 * math.pi); cx.set_source_rgba(*SKIN, k); cx.fill()
    cx.new_path(); rrect(cx, x - 0.25 * s, y - 0.5 * s, 0.5 * s, 0.5 * s, 0.15 * s); cx.set_source_rgba(*col, k); cx.fill()
