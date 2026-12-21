# Рисунки за „Past continuous и past simple“: героиня (момиче), кухня, хол, улица, предмети, иконки.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "7-bel-uslovno"))
from engine import *
import art
from art import person, say, _seg, _circle, SKIN

GIRL = dict(hair=(0.42, 0.22, 0.10), shirt=(0.55, 0.78, 0.96), pants=(0.24, 0.30, 0.52), kind="girl")
SAUCE = (0.82, 0.28, 0.14); PC = (0.20, 0.45, 0.85); PS = (0.88, 0.42, 0.12); CONJ = (0.50, 0.25, 0.80)
WOOD = (0.72, 0.52, 0.32); WOOD_D = (0.52, 0.36, 0.22)

# ---------- коса за момиче (разширение на art) ----------
_hb, _hf = art._hair_back, art._hair_front
def _girl_back(cx, st, k):
    if st["kind"] != "girl": return _hb(cx, st, k)
    hx, hy = 0, -168
    cx.new_path(); cx.arc(hx, hy, 46, math.pi * 0.9, math.pi * 2.1)
    cx.line_to(hx + 48, hy + 52); cx.curve_to(hx + 30, hy + 62, hx - 30, hy + 62, hx - 48, hy + 52); cx.close_path()
    cx.set_source_rgba(*st["hair"], k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
def _girl_front(cx, st, k):
    if st["kind"] != "girl": return _hf(cx, st, k)
    hx, hy = 0, -168
    cx.new_path(); cx.arc(hx, hy - 2, 42, math.pi * 1.0, math.pi * 2.0)
    cx.line_to(hx + 40, hy - 4); cx.curve_to(hx + 26, hy - 22, hx + 6, hy - 22, hx - 4, hy - 30)
    cx.curve_to(hx - 16, hy - 18, hx - 32, hy - 16, hx - 42, hy - 2); cx.close_path()
    cx.set_source_rgba(*st["hair"], k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    # шнола
    cx.new_path(); cx.set_source_rgba(0.95, 0.35, 0.55, k); cx.arc(hx + 30, hy - 26, 7, 0, 2 * math.pi); cx.fill()
art._hair_back, art._hair_front = _girl_back, _girl_front

def girl(cx, x, y, s, k, expr="smile", arms=None, look=(0, 0), legs=True, stain=0.0, tilt=0):
    if k <= 0: return
    person(cx, x, y, s, k, GIRL, expr, arms, look, legs, False, tilt)
    if stain > 0:
        cx.save(); cx.translate(x, y); cx.scale(s, s)
        cx.new_path(); cx.set_source_rgba(*SAUCE, stain * k)
        for dx, dy, r in ((6, -78, 11), (-4, -70, 7), (15, -68, 5), (2, -90, 4)): cx.new_path(); cx.arc(dx, dy, r, 0, 2 * math.pi); cx.fill()
        cx.restore()

def walk_legs(cx, x, y, s, k, ph, st=GIRL):
    """краката при ходене; ph — фаза (радиани)"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    for sx, p in ((-1, ph), (1, ph + math.pi)):
        sw = math.sin(p); fx = sx * 15 + sw * 30; fy = 82 - max(0, math.cos(p)) * 12
        _seg(cx, [(sx * 15, -6), (fx, fy)], st["pants"], k, 17)
        cx.new_path(); cx.save(); cx.translate(fx + 6, fy + 6); cx.scale(1.6, 1); cx.arc(0, 0, 9, 0, 2 * math.pi); cx.restore()
        cx.set_source_rgba(*INK, k); cx.fill()
    cx.restore()

# ---------- сцена (рамка с фон) ----------
def stage_in(cx, x, y, w, h, k, wall=(0.98, 0.93, 0.80), floor=(0.80, 0.66, 0.50), fy=None):
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 22); cx.clip()
    cx.set_source_rgba(*wall, k); cx.paint()
    if fy is not None:
        cx.new_path(); cx.rectangle(x, fy, w, y + h - fy); cx.set_source_rgba(*floor, k); cx.fill()
        cx.new_path(); cx.rectangle(x, fy - 4, w, 6); cx.set_source_rgba(*WOOD_D, 0.5 * k); cx.fill()
def stage_out(cx, x, y, w, h, k):
    cx.restore()
    cx.new_path(); rrect(cx, x, y, w, h, 22); cx.set_source_rgba(*INK, 0.25 * k); cx.set_line_width(3); cx.stroke()

def wallpaper(cx, x, y, w, h, k, col=(0.93, 0.85, 0.68)):
    for i in range(int(w / 60) + 1):
        for j in range(int(h / 60) + 1):
            cx.new_path(); cx.set_source_rgba(*col, k); cx.arc(x + 30 + i * 60 + (j % 2) * 30, y + 30 + j * 60, 4, 0, 2 * math.pi); cx.fill()

def wclock(cx, x, y, r, k, minute):
    if k <= 0: return
    _circle(cx, x, y, r + 5, WOOD_D, k, 0); _circle(cx, x, y, r, (1, 1, 1), k, 2)
    for i in range(12):
        a = i * math.pi / 6; cx.new_path(); cx.set_source_rgba(*INK, k); cx.arc(x + 0.8 * r * math.cos(a), y + 0.8 * r * math.sin(a), 2, 0, 2 * math.pi); cx.fill()
    am = minute / 60 * 2 * math.pi - math.pi / 2; ah = (7 + minute / 60) / 12 * 2 * math.pi - math.pi / 2
    cx.set_line_cap(1); cx.set_source_rgba(*INK, k)
    cx.set_line_width(4); cx.new_path(); cx.move_to(x, y); cx.line_to(x + 0.5 * r * math.cos(ah), y + 0.5 * r * math.sin(ah)); cx.stroke()
    cx.set_line_width(3); cx.new_path(); cx.move_to(x, y); cx.line_to(x + 0.75 * r * math.cos(am), y + 0.75 * r * math.sin(am)); cx.stroke()

def lamp(cx, x, y0, y, k, on=1.0):
    if k <= 0: return
    cx.new_path(); cx.move_to(x, y0); cx.line_to(x, y); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
    if on > 0:
        g = cairo.RadialGradient(x, y + 20, 5, x, y + 20, 160); g.add_color_stop_rgba(0, 1, 0.93, 0.6, 0.45 * on * k); g.add_color_stop_rgba(1, 1, 0.93, 0.6, 0)
        cx.new_path(); cx.arc(x, y + 20, 160, 0, 2 * math.pi); cx.set_source(g); cx.fill()
    cx.new_path(); cx.move_to(x - 40, y + 30); cx.line_to(x - 14, y); cx.line_to(x + 14, y); cx.line_to(x + 40, y + 30); cx.close_path()
    cx.set_source_rgba(0.95, 0.55, 0.25, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()

def window(cx, x, y, w, h, k, night=False):
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 6, y - 6, w + 12, h + 12); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    g = cairo.LinearGradient(0, y, 0, y + h)
    if night: g.add_color_stop_rgba(0, 0.10, 0.12, 0.30, k); g.add_color_stop_rgba(1, 0.30, 0.25, 0.45, k)
    else: g.add_color_stop_rgba(0, 0.95, 0.60, 0.35, k); g.add_color_stop_rgba(1, 0.60, 0.40, 0.55, k)
    cx.new_path(); cx.rectangle(x, y, w, h); cx.set_source(g); cx.fill()
    if night:
        for sx, sy in ((0.2, 0.25), (0.7, 0.15), (0.5, 0.5), (0.85, 0.6)): cx.new_path(); cx.set_source_rgba(1, 1, 0.85, k); cx.arc(x + sx * w, y + sy * h, 2, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(6)
    cx.new_path(); cx.move_to(x + w / 2, y); cx.line_to(x + w / 2, y + h); cx.move_to(x, y + h / 2); cx.line_to(x + w, y + h / 2); cx.stroke()

def table(cx, x, y, w, k, cloth=(0.92, 0.35, 0.35)):
    """y = плот; покривка на карета"""
    if k <= 0: return
    for lx in (x + 30, x + w - 30):
        cx.new_path(); cx.rectangle(lx - 8, y, 16, 140); cx.set_source_rgba(*WOOD_D, k); cx.fill()
    cx.new_path(); cx.rectangle(x, y - 4, w, 46); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    cx.save(); cx.new_path(); cx.rectangle(x, y - 4, w, 46); cx.clip()
    for i in range(int(w / 24) + 2):
        cx.new_path(); cx.rectangle(x + i * 24, y - 4, 12, 46); cx.set_source_rgba(*cloth, 0.55 * k); cx.fill()
    for j in range(3):
        cx.new_path(); cx.rectangle(x, y - 4 + j * 24, w, 12); cx.set_source_rgba(*cloth, 0.35 * k); cx.fill()
    cx.restore()
    cx.new_path(); cx.rectangle(x, y - 4, w, 46); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()

def plate(cx, x, y, s, k, sauce=1.0, steam_t=None):
    if k <= 0: return
    cx.save(); cx.translate(x, y)
    cx.new_path(); cx.save(); cx.scale(s, s * 0.32); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()
    cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()
    # спагети
    cx.set_line_width(3); cx.set_source_rgba(0.98, 0.85, 0.45, k)
    for i in range(7):
        cx.new_path(); a = i * 0.9
        cx.move_to(-0.55 * s + i * 0.15 * s, -0.05 * s); cx.curve_to(-0.3 * s + i * 0.1 * s, -0.25 * s, 0.1 * s - i * 0.05 * s, 0.1 * s, 0.5 * s - i * 0.12 * s, -0.08 * s); cx.stroke()
    if sauce > 0:
        cx.new_path(); cx.save(); cx.scale(0.32 * s, 0.11 * s); cx.arc(0, -0.6, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*SAUCE, sauce * k); cx.fill()
    if steam_t is not None:
        cx.set_line_width(3); cx.set_line_cap(1)
        for i, dx in enumerate((-0.25, 0.05, 0.3)):
            ph = steam_t * 1.5 + i * 1.3; a = 0.5 + 0.5 * math.sin(ph)
            cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.8 * a * k)
            for j in range(12):
                yy = -0.25 * s - j * 5; xx = dx * s + 6 * math.sin(j * 0.6 + ph)
                (cx.move_to if j == 0 else cx.line_to)(xx, yy)
            cx.set_source_rgba(0.6, 0.6, 0.65, 0.55 * a * k); cx.stroke()
    cx.restore()

def fork(cx, x, y, k, ang=-1.2, s=1.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(ang); cx.scale(s, s)
    cx.set_source_rgba(0.55, 0.58, 0.62, k); cx.set_line_width(4); cx.set_line_cap(1)
    cx.new_path(); cx.move_to(-10, 0); cx.line_to(30, 0); cx.stroke()
    cx.set_line_width(2)
    for d in (-5, 0, 5): cx.new_path(); cx.move_to(30, d * 0.8); cx.line_to(44, d); cx.stroke()
    cx.new_path(); cx.set_source_rgba(0.98, 0.85, 0.45, k); cx.arc(42, 0, 5, 0, 2 * math.pi); cx.fill()
    cx.restore()

def drop(cx, x, y, r, k, col=SAUCE):
    if k <= 0: return
    cx.new_path(); cx.move_to(x, y - r * 1.8); cx.curve_to(x + r, y - r * 0.6, x + r, y + r, x, y + r); cx.curve_to(x - r, y + r, x - r, y - r * 0.6, x, y - r * 1.8)
    cx.set_source_rgba(*col, k); cx.fill()

def splat(cx, x, y, k, s="Пляс!", col=SAUCE, size=34):
    if k <= 0: return
    cx.save(); cx.translate(x, y); r = 52 * (0.6 + 0.4 * k)
    cx.new_path()
    for i in range(24):
        a = i * math.pi / 12; rr = r * (1 if i % 2 == 0 else 0.68); cx.line_to(rr * 1.4 * math.cos(a), rr * math.sin(a))
    cx.close_path(); cx.set_source_rgba(1, 0.95, 0.55, k); cx.fill_preserve(); cx.set_source_rgba(*col, k); cx.set_line_width(3); cx.stroke()
    cx.restore(); text(cx, s, x, y + size * 0.35, size, col, k, "c")

def glass(cx, x, y, k, tilt=0.0, water=1.0):
    """y = дъното; tilt в радиани (въртене около долния ляв/десен ъгъл)"""
    if k <= 0: return
    cx.save(); cx.translate(x + (22 if tilt > 0 else -22), y); cx.rotate(tilt); cx.translate(-(22 if tilt > 0 else -22), 0)
    cx.new_path(); cx.move_to(-22, -70); cx.line_to(-18, 0); cx.line_to(18, 0); cx.line_to(22, -70); cx.close_path()
    cx.set_source_rgba(0.85, 0.93, 1, 0.6 * k); cx.fill()
    if water > 0:
        cx.new_path(); cx.move_to(-20.5, -45 * water); cx.line_to(-18, 0); cx.line_to(18, 0); cx.line_to(20.5, -45 * water); cx.close_path()
        cx.set_source_rgba(0.35, 0.65, 0.95, 0.75 * k); cx.fill()
    cx.new_path(); cx.move_to(-22, -70); cx.line_to(-18, 0); cx.line_to(18, 0); cx.line_to(22, -70)
    cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.move_to(-12, -60); cx.line_to(-10, -12); cx.set_source_rgba(1, 1, 1, 0.8 * k); cx.set_line_width(3); cx.stroke()
    cx.restore()

def puddle(cx, x, y, w, k):
    if k <= 0: return
    cx.new_path(); cx.save(); cx.translate(x, y); cx.scale(w * k, 10); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()
    cx.set_source_rgba(0.35, 0.65, 0.95, 0.6 * k); cx.fill()

def rag(cx, x, y, k):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(-0.3)
    cx.new_path(); rrect(cx, -22, -14, 44, 28, 6); cx.set_source_rgba(0.98, 0.85, 0.25, k); cx.fill_preserve()
    cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(2); cx.stroke()
    for d in (-8, 0, 8): cx.new_path(); cx.move_to(d - 6, -10); cx.line_to(d + 6, 10); cx.set_source_rgba(0.85, 0.65, 0.1, k); cx.stroke()
    cx.restore()

def bubbles(cx, x, y, t, k, n=6):
    if k <= 0: return
    for i in range(n):
        ph = (t * 0.7 + i / n) % 1; bx = x + 40 * math.sin(i * 2.1 + t) ; by = y - ph * 80; r = 4 + (i % 3) * 3
        a = k * (1 - ph)
        cx.new_path(); cx.arc(bx, by, r, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, 0.6 * a); cx.fill_preserve()
        cx.set_source_rgba(0.45, 0.70, 0.95, a); cx.set_line_width(1.5); cx.stroke()

# ---------- хол ----------
def sofa(cx, x, y, w, k, col=(0.36, 0.55, 0.45)):
    """y = седалката"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y - 120, w, 130, 26); cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); rrect(cx, x - 20, y - 10, w + 40, 70, 20); cx.set_source_rgba(*mix(col, (0, 0, 0), 0.12), k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.stroke()
    for sx in (x - 30, x + w - 10):
        cx.new_path(); rrect(cx, sx, y - 60, 40, 110, 18); cx.set_source_rgba(*mix(col, (0, 0, 0), 0.2), k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.stroke()

def sofa_front(cx, x, y, w, k, col=(0.36, 0.55, 0.45)):
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 20, y - 10, w + 40, 70, 20); cx.set_source_rgba(*mix(col, (0, 0, 0), 0.12), k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2.5); cx.stroke()
    for sx in (x - 30, x + w - 10):
        cx.new_path(); rrect(cx, sx, y - 60, 40, 110, 18); cx.set_source_rgba(*mix(col, (0, 0, 0), 0.2), k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.stroke()

def tv(cx, x, y, w, h, k, on=1.0, t=0.0):
    """x, y = горен ляв ъгъл на екрана"""
    if k <= 0: return
    cx.new_path(); cx.rectangle(x + w / 2 - 40, y + h + 10, 80, 10); cx.set_source_rgba(*INK, k); cx.fill()
    cx.new_path(); cx.rectangle(x + w / 2 - 8, y + h, 16, 14); cx.fill()
    cx.new_path(); rrect(cx, x - 10, y - 10, w + 20, h + 20, 10); cx.set_source_rgba(0.15, 0.16, 0.20, k); cx.fill()
    cx.new_path(); cx.rectangle(x, y, w, h); cx.set_source_rgba(0.10, 0.11, 0.14, k); cx.fill()
    if on > 0:
        cx.save(); cx.new_path(); cx.rectangle(x, y, w, h); cx.clip()
        cx.set_source_rgba(0.45, 0.75, 0.98, on * k); cx.paint()
        cx.new_path(); cx.rectangle(x, y + h * 0.72, w, h); cx.set_source_rgba(0.35, 0.75, 0.35, on * k); cx.fill()
        sx = x + w * (0.15 + 0.7 * ((t * 0.12) % 1))
        cx.new_path(); cx.arc(x + w * 0.8, y + h * 0.25, h * 0.12, 0, 2 * math.pi); cx.set_source_rgba(1, 0.85, 0.2, on * k); cx.fill()
        # подскачащо зайче-топка
        by = y + h * 0.72 - abs(math.sin(t * 3.2)) * h * 0.35
        cx.new_path(); cx.arc(sx, by - 14, 14, 0, 2 * math.pi); cx.set_source_rgba(0.95, 0.35, 0.45, on * k); cx.fill()
        for d in (-6, 6): cx.new_path(); cx.arc(sx + d, by - 16, 3, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, on * k); cx.fill()
        cx.restore()
    cx.new_path(); cx.move_to(x + 8, y + 8); cx.line_to(x + 30, y + 8); cx.set_source_rgba(1, 1, 1, 0.25 * k); cx.set_line_width(3); cx.stroke()

def side_table(cx, x, y, k):
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 45, y, 90, 10); cx.set_source_rgba(*WOOD_D, k); cx.fill()
    cx.new_path(); cx.rectangle(x - 6, y, 12, 90); cx.fill()
    cx.new_path(); cx.rectangle(x - 30, y + 86, 60, 8); cx.fill()

def phone(cx, x, y, k, ring=0.0, t=0.0):
    """x, y = долният център; ring 0..1"""
    if k <= 0: return
    sh = math.sin(t * 60) * 3 * ring
    cx.save(); cx.translate(x + sh, y)
    cx.new_path(); rrect(cx, -16, -56, 32, 56, 6); cx.set_source_rgba(0.15, 0.16, 0.2, k); cx.fill()
    cx.new_path(); rrect(cx, -12, -50, 24, 42, 3); cx.set_source_rgba(*mix((0.25, 0.27, 0.32), (0.45, 0.90, 0.55), ring), k); cx.fill()
    if ring > 0:
        cx.new_path(); cx.arc(0, -30, 6, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, ring * k); cx.fill()
    cx.restore()
    if ring > 0:
        cx.set_line_width(3); cx.set_line_cap(1)
        for i in range(3):
            a = ring * k * (0.5 + 0.5 * math.sin(t * 10 - i))
            for sgn in (-1, 1):
                cx.new_path(); cx.arc(x, y - 30, 26 + i * 12, (0 if sgn > 0 else math.pi) - 0.5, (0 if sgn > 0 else math.pi) + 0.5)
                cx.set_source_rgba(*PS, a); cx.stroke()

def remote(cx, x, y, k, press=0.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(-0.5)
    cx.new_path(); rrect(cx, -8, -26, 16, 52, 5); cx.set_source_rgba(0.2, 0.2, 0.25, k); cx.fill()
    cx.new_path(); cx.arc(0, -16, 4, 0, 2 * math.pi); cx.set_source_rgba(0.95, 0.3, 0.3, k); cx.fill()
    cx.restore()
    if press > 0:
        cx.set_line_width(2.5); cx.set_source_rgba(0.95, 0.3, 0.3, press * k)
        for i in range(3): cx.new_path(); cx.arc(x + 10, y - 30, 10 + i * 9, -1.3, -0.2); cx.stroke()

# ---------- врата, огледало ----------
def door(cx, x, y, w, h, k, open_=0.0):
    """x, y = горен ляв ъгъл на рамката"""
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 10, y - 10, w + 20, h + 10); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, 0.20, 0.22, 0.40, k); g.add_color_stop_rgba(1, 0.35, 0.30, 0.45, k)
    cx.new_path(); cx.rectangle(x, y, w, h); cx.set_source(g); cx.fill()
    for sx, sy in ((0.25, 0.15), (0.7, 0.3), (0.5, 0.08)): cx.new_path(); cx.set_source_rgba(1, 1, 0.85, k); cx.arc(x + sx * w, y + sy * h, 2, 0, 2 * math.pi); cx.fill()
    dw = w * (1 - 0.82 * open_)
    cx.new_path(); cx.rectangle(x, y, dw, h); cx.set_source_rgba(*mix(WOOD, (1, 1, 1), 0.1 * open_), k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()
    for j in range(2):
        cx.new_path(); cx.rectangle(x + dw * 0.15, y + 20 + j * h * 0.48, dw * 0.7, h * 0.4); cx.set_source_rgba(*WOOD_D, 0.6 * k); cx.set_line_width(2); cx.stroke()
    cx.new_path(); cx.arc(x + dw * 0.85, y + h * 0.52, 6, 0, 2 * math.pi); cx.set_source_rgba(0.95, 0.8, 0.3, k); cx.fill()

def mirror_frame(cx, x, y, rx, ry, k):
    cx.new_path(); cx.save(); cx.translate(x, y); cx.scale(rx + 12, ry + 12); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()
    cx.set_source_rgba(*WOOD, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()
    cx.new_path(); cx.save(); cx.translate(x, y); cx.scale(rx, ry); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()
    cx.set_source_rgba(0.86, 0.93, 0.98, k); cx.fill()

def mirror_clip(cx, x, y, rx, ry):
    cx.save(); cx.new_path(); cx.save(); cx.translate(x, y); cx.scale(rx, ry); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.clip()

def mirror_shine(cx, x, y, rx, ry, k):
    cx.restore()
    cx.set_line_width(5); cx.set_line_cap(1); cx.set_source_rgba(1, 1, 1, 0.6 * k)
    for d in (0, 22): cx.new_path(); cx.move_to(x - rx * 0.6 + d, y - ry * 0.3); cx.line_to(x - rx * 0.3 + d, y - ry * 0.6); cx.stroke()

# ---------- улица ----------
def night_sky(cx, x, y, w, h, k):
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, 0.12, 0.14, 0.32, k); g.add_color_stop_rgba(1, 0.42, 0.32, 0.50, k)
    cx.new_path(); cx.rectangle(x, y, w, h); cx.set_source(g); cx.fill()
    for i in range(14):
        sx = x + (i * 97) % w; sy = y + 20 + (i * 53) % 120
        cx.new_path(); cx.set_source_rgba(1, 1, 0.85, 0.8 * k); cx.arc(sx, sy, 1.8, 0, 2 * math.pi); cx.fill()
    cx.new_path(); cx.arc(x + w - 120, y + 60, 26, 0, 2 * math.pi); cx.set_source_rgba(1, 0.97, 0.80, k); cx.fill()
    cx.new_path(); cx.arc(x + w - 108, y + 52, 24, 0, 2 * math.pi); cx.set_source_rgba(0.14, 0.16, 0.34, k); cx.fill()

def houses(cx, x0, yb, k, off=0.0, w=1100):
    cols = [(0.30, 0.28, 0.45), (0.36, 0.32, 0.50), (0.28, 0.30, 0.48)]
    for i in range(-1, 9):
        hx = x0 + ((i * 150 - off) % 1500) - 150; hh = 110 + (i * 37) % 60
        cx.new_path(); cx.rectangle(hx, yb - hh, 120, hh); cx.set_source_rgba(*cols[i % 3], k); cx.fill()
        cx.new_path(); cx.move_to(hx - 8, yb - hh); cx.line_to(hx + 60, yb - hh - 40); cx.line_to(hx + 128, yb - hh); cx.close_path(); cx.set_source_rgba(*mix(cols[i % 3], (0, 0, 0), 0.25), k); cx.fill()
        for wx in (22, 74):
            cx.new_path(); cx.rectangle(hx + wx, yb - hh + 24, 24, 26); cx.set_source_rgba(1, 0.88, 0.45, (0.9 if (i + wx) % 3 else 0.25) * k); cx.fill()

def street_lamp(cx, x, yb, k):
    g = cairo.RadialGradient(x + 30, yb - 220, 5, x + 30, yb - 220, 170); g.add_color_stop_rgba(0, 1, 0.92, 0.55, 0.55 * k); g.add_color_stop_rgba(1, 1, 0.92, 0.55, 0)
    cx.new_path(); cx.arc(x + 30, yb - 220, 170, 0, 2 * math.pi); cx.set_source(g); cx.fill()
    cx.new_path(); cx.rectangle(x - 4, yb - 230, 8, 230); cx.set_source_rgba(0.15, 0.15, 0.2, k); cx.fill()
    cx.new_path(); cx.move_to(x, yb - 230); cx.curve_to(x, yb - 250, x + 30, yb - 250, x + 30, yb - 232); cx.set_source_rgba(0.15, 0.15, 0.2, k); cx.set_line_width(6); cx.stroke()
    cx.new_path(); cx.arc(x + 30, yb - 224, 9, 0, 2 * math.pi); cx.set_source_rgba(1, 0.95, 0.65, k); cx.fill()

def bush(cx, x, yb, k, shake=0.0):
    if k <= 0: return
    for dx, dy, r in ((-60, -40, 45), (0, -62, 55), (60, -40, 45), (-30, -20, 40), (35, -18, 40)):
        cx.new_path(); cx.arc(x + dx + shake * math.sin(dx), yb + dy, r, 0, 2 * math.pi); cx.set_source_rgba(0.15, 0.38, 0.25, k); cx.fill()
    for dx, dy in ((-40, -70), (20, -90), (55, -50)):
        cx.new_path(); cx.arc(x + dx, yb + dy, 14, 0, 2 * math.pi); cx.set_source_rgba(0.22, 0.48, 0.32, k); cx.fill()

def eyes_glow(cx, x, y, k, blink=1.0):
    if k <= 0: return
    for dx in (-12, 12):
        g = cairo.RadialGradient(x + dx, y, 1, x + dx, y, 14); g.add_color_stop_rgba(0, 1, 0.95, 0.4, k); g.add_color_stop_rgba(1, 1, 0.95, 0.4, 0)
        cx.new_path(); cx.arc(x + dx, y, 14, 0, 2 * math.pi); cx.set_source(g); cx.fill()
        cx.new_path(); cx.save(); cx.translate(x + dx, y); cx.scale(5, 5 * blink + 0.3); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(1, 0.95, 0.5, k); cx.fill()

FOX = (0.92, 0.47, 0.15)
def fox(cx, x, y, s, k, flip=False):
    """x, y = долу в средата (лапите); гледа наляво"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s)
    def blob(pts, col):
        cx.new_path(); cx.move_to(*pts[0])
        for i in range(1, len(pts) - 2, 3): cx.curve_to(*pts[i], *pts[i + 1], *pts[i + 2])
        cx.close_path(); cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    # опашка
    blob([(40, -50), (90, -60), (130, -110), (110, -140), (100, -100), (80, -70), (45, -62)], FOX)
    cx.new_path(); cx.arc(112, -130, 12, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    # крака
    for lx in (-30, -12, 20, 36): _seg(cx, [(lx, -40), (lx, 0)], FOX, k, 9)
    for lx in (-30, -12, 20, 36): cx.new_path(); cx.arc(lx, 0, 6, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.fill()
    # тяло
    cx.new_path(); cx.save(); cx.translate(5, -55); cx.scale(52, 26); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()
    cx.set_source_rgba(*FOX, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    # глава
    cx.new_path(); cx.move_to(-40, -95); cx.line_to(-30, -130); cx.line_to(-18, -102); cx.line_to(-2, -128); cx.line_to(2, -90)
    cx.line_to(-30, -58); cx.line_to(-82, -70); cx.close_path()
    cx.set_source_rgba(*FOX, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    cx.new_path(); cx.move_to(-82, -70); cx.line_to(-50, -72); cx.line_to(-30, -58); cx.close_path(); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    cx.new_path(); cx.arc(-82, -71, 5, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.fill()
    cx.new_path(); cx.arc(-32, -92, 5, 0, 2 * math.pi); cx.fill()
    cx.new_path(); cx.arc(-30, -94, 1.8, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.fill()
    cx.restore()

# ---------- иконки и знаци ----------
def hourglass(cx, x, y, k, s=1.0, col=CONJ, t=0.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); cx.move_to(-14, -20); cx.line_to(14, -20); cx.line_to(2, 0); cx.line_to(14, 20); cx.line_to(-14, 20); cx.line_to(-2, 0); cx.close_path()
    cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*col, k); cx.set_line_width(3); cx.stroke()
    f = (t * 0.25) % 1
    cx.new_path(); cx.move_to(-10 * (1 - f), -16 + 14 * f); cx.line_to(10 * (1 - f), -16 + 14 * f); cx.line_to(0, -1); cx.close_path(); cx.set_source_rgba(0.95, 0.75, 0.3, k); cx.fill()
    cx.new_path(); cx.move_to(-12 * f, 18); cx.line_to(12 * f, 18); cx.line_to(0, 18 - 14 * f); cx.close_path(); cx.fill()
    cx.new_path(); cx.move_to(0, 0); cx.line_to(0, 18); cx.set_line_width(1.5); cx.stroke()
    for yy in (-22, 22): cx.new_path(); cx.rectangle(-18, yy - 2, 36, 4); cx.set_source_rgba(*col, k); cx.fill()
    cx.restore()

def bell(cx, x, y, k, s=1.0, col=CONJ, t=0.0, swing=0.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.rotate(swing * 0.35 * math.sin(t * 18))
    cx.new_path(); cx.move_to(-18, 10); cx.curve_to(-16, -6, -14, -20, 0, -22); cx.curve_to(14, -20, 16, -6, 18, 10); cx.line_to(22, 14); cx.line_to(-22, 14); cx.close_path()
    cx.set_source_rgba(0.98, 0.80, 0.25, k); cx.fill_preserve(); cx.set_source_rgba(*col, k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); cx.arc(0, 18, 5, 0, 2 * math.pi); cx.set_source_rgba(*col, k); cx.fill()
    cx.new_path(); cx.arc(0, -25, 4, 0, 2 * math.pi); cx.fill()
    cx.restore()

def tag(cx, word, x, y, k, icon, t=0.0, size=34):
    """табелка: иконка + дума (when/while/as)"""
    if k <= 0: return
    w = text_w(cx, word, size) + 90; h = 62
    cx.new_path(); rrect(cx, x - w / 2, y - h / 2, w, h, 31); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve()
    cx.set_source_rgba(*CONJ, k); cx.set_line_width(3.5); cx.stroke()
    icon(cx, x - w / 2 + 34, y, k, 0.85, CONJ, t)
    text(cx, word, x - w / 2 + 64, y + size * 0.36, size, CONJ, k)

def ing_arrow(cx, x, y, r, k, t, col=PC):
    if k <= 0: return
    a0 = t * 3
    cx.new_path(); cx.arc(x, y, r, a0, a0 + 1.6 * math.pi); cx.set_source_rgba(*col, k); cx.set_line_width(5); cx.set_line_cap(1); cx.stroke()
    a = a0 + 1.6 * math.pi; px, py = x + r * math.cos(a), y + r * math.sin(a); d = a + math.pi / 2
    cx.new_path(); cx.move_to(px + 10 * math.cos(d), py + 10 * math.sin(d)); cx.line_to(px + 9 * math.cos(d + 2.2), py + 9 * math.sin(d + 2.2)); cx.line_to(px + 9 * math.cos(d - 2.2), py + 9 * math.sin(d - 2.2)); cx.close_path(); cx.fill()

def corners(cx, x, y, w, h, k, col=(1, 1, 1), L=40):
    """визьор на фотоапарат"""
    if k <= 0: return
    cx.set_source_rgba(*col, k); cx.set_line_width(6); cx.set_line_cap(1)
    for px, py, sx, sy in ((x, y, 1, 1), (x + w, y, -1, 1), (x, y + h, 1, -1), (x + w, y + h, -1, -1)):
        cx.new_path(); cx.move_to(px + sx * L, py); cx.line_to(px, py); cx.line_to(px, py + sy * L); cx.stroke()
    cx.new_path(); cx.arc(x + w - 50, y + 40, 9, 0, 2 * math.pi); cx.set_source_rgba(0.95, 0.2, 0.2, k); cx.fill()

def crack(cx, x, y, k, col=PS):
    if k <= 0: return
    cx.set_source_rgba(*PAPER, k); cx.set_line_width(5)
    cx.new_path(); cx.move_to(x - 2, y - 20); cx.line_to(x + 6, y - 6); cx.line_to(x - 5, y + 4); cx.line_to(x + 4, y + 20); cx.stroke()

def numcircle(cx, n, x, y, k, col=PS):
    if k <= 0: return
    cx.new_path(); cx.arc(x, y, 22, 0, 2 * math.pi); cx.set_source_rgba(*col, k); cx.fill()
    text(cx, str(n), x, y + 10, 28, (1, 1, 1), k, "c")

def bang(cx, s, x, y, k, col=BAD, size=48):
    if k <= 0: return
    text(cx, s, x, y, size * (0.7 + 0.3 * k), col, k, "c")
