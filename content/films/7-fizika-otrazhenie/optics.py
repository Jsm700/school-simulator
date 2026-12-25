# Рисунки за „Отражение на светлината“. Герой: момчето от art.py. Лъчи: ray() от light.py.
import math, os, sys
_D = os.path.dirname(os.path.abspath(__file__))
for _p in ("7-bel-uslovno", "7-fizika-svetlina", "7-fizika-tok"): sys.path.append(os.path.join(_D, "..", _p))
from engine import *
from light import put, circ, glow, tag, ray, cross, tick, moon, star, earth, space_panel, eyeicon, pop, BEAM, WOOD, SPACE, TAU
import light, art
from tok import sign

WALL = (0.93, 0.89, 0.80); GLASS = (0.78, 0.90, 0.97); FRAME = (0.45, 0.32, 0.22)
CIN = (0.80, 0.45, 0.0); COUT = (0.86, 0.32, 0.20); EQ = OK
UP = -math.pi / 2

def go(t, t0, d=1.0): return ease((t - t0) / d)

def mirror_h(cx, x0, x1, y, k):
    """хоризонтално огледало: лъскава ивица и щрихи отдолу"""
    if k <= 0: return
    cx.new_path(); cx.rectangle(x0, y, x1 - x0, 12); cx.set_source_rgba(*GLASS, k); cx.fill()
    cx.new_path(); cx.rectangle(x0, y, x1 - x0, 4); cx.set_source_rgba(0.35, 0.50, 0.70, k); cx.fill()
    cx.set_line_width(2.5); cx.set_source_rgba(0.35, 0.50, 0.70, 0.6 * k); x = x0 + 6
    while x < x1 - 8: cx.new_path(); cx.move_to(x + 10, y + 14); cx.line_to(x, y + 25); cx.stroke(); x += 18

def mirror_s(cx, x, y, L, deg, k, side=1):
    """късо огледало под ъгъл; side = от коя страна са щрихите"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(math.radians(deg)); cx.scale(1, side); mirror_h(cx, -L / 2, L / 2, 0, k); cx.restore()

def perp(cx, x, y, L, k, f=1.0, box_=True, col=INK):
    if k <= 0: return
    cx.set_line_cap(1); cx.set_source_rgba(*col, k); cx.set_line_width(5); cx.new_path(); cx.move_to(x, y); cx.line_to(x, y - L * f); cx.stroke()
    if box_ and f >= 1: cx.set_line_width(3); cx.new_path(); cx.move_to(x, y - 20); cx.line_to(x + 20, y - 20); cx.line_to(x + 20, y); cx.stroke()

def wedge(cx, x, y, a0, a1, r, col, k, lw=8, fill=0.18, gap=0.05):
    """сектор между два ъгъла (радиани, cairo); gap — пролука откъм a0"""
    if k <= 0: return
    s = 1 if a1 > a0 else -1; a0 += s * gap; p, q = min(a0, a1), max(a0, a1); q = p + (q - p) * min(1, k)
    cx.new_path(); cx.move_to(x, y); cx.arc(x, y, r, p, q); cx.close_path(); cx.set_source_rgba(*col, fill * k); cx.fill()
    cx.set_line_cap(0); cx.new_path(); cx.arc(x, y, r, p, q); cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.stroke()

def dirp(x, y, a, r): return x + r * math.cos(a), y + r * math.sin(a)

def sym(cx, s, sub, x, y, size, col, k):
    """α с долен индекс"""
    if k <= 0: return 0
    w = text(cx, s, x, y, size, col, k); return w + text(cx, sub, x + w + 2, y + size * 0.22, size * 0.6, col, k) + 2

# ---------- стаята с лампата ----------
def lamp(cx, k, on):
    """настолна лампа, основата в (0,0)"""
    cx.new_path(); rrect(cx, -46, -12, 92, 12, 6); cx.set_source_rgba(*INK, k); cx.fill()
    cx.set_line_cap(1); cx.set_source_rgba(*INK, k); cx.set_line_width(8); cx.new_path(); cx.move_to(0, -10); cx.line_to(-26, -90); cx.line_to(26, -160); cx.stroke()
    if on > 0: glow(cx, 58, -140, 20, (1, 0.90, 0.45), k * on, 6, 0.10)
    circ(cx, 56, -143, 17, mix((0.6, 0.6, 0.6), (1, 0.93, 0.55), on), k)
    cx.new_path(); cx.move_to(12, -186); cx.line_to(62, -196); cx.line_to(98, -136); cx.line_to(18, -118); cx.close_path(); cx.set_source_rgba(0.85, 0.30, 0.25, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()

def wall_mirror(cx, x, y, w, h, k, face=1.0):
    """огледало на стената; в него — лицето на момчето"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 12, y - 12, w + 24, h + 24, 18); cx.set_source_rgba(*FRAME, k); cx.fill()
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 10); cx.clip(); cx.set_source_rgba(*GLASS, k); cx.paint()
    if face > 0: art.person(cx, x + w / 2, y + h * 0.5 + 168 * h / 190, h / 190, face * k, legs=False)
    for d in (0, 26): cx.new_path(); cx.move_to(x + 14 + d, y + 52); cx.line_to(x + 52 + d, y + 14); cx.set_source_rgba(1, 1, 1, 0.55 * k); cx.set_line_width(6); cx.stroke()
    cx.restore()

def room(cx, light_, k=1):
    cx.new_path(); cx.rectangle(0, 106, W, 614); cx.set_source_rgba(*WALL, k); cx.fill()
    cx.new_path(); cx.rectangle(0, 610, W, 110); cx.set_source_rgba(0.78, 0.62, 0.45, k); cx.fill()
    # маса, лампа, книга, момче
    art.person(cx, 520, 500, 1.35, k, arms={"r": dict(hand=(66, -30)), "l": dict(hand=(-52, -34))}, look=(-0.6, 0.6), legs=False)
    cx.new_path(); cx.rectangle(150, 470, 640, 24); cx.set_source_rgba(*WOOD, k); cx.fill()
    for x in (170, 750): cx.new_path(); cx.rectangle(x, 494, 22, 170); cx.set_source_rgba(*mix(WOOD, INK, 0.2), k); cx.fill()
    put(cx, 250, 470, k, lamp, light_)
    art.book(cx, 420, 416, 140, k)
    circ(cx, 520 + 66 * 1.35, 462, 13, art.SKIN, k, INK, 2.5)
    if light_ > 0:   # светлото петно от лампата
        cx.new_path(); cx.move_to(290, 340); cx.line_to(345, 325); cx.line_to(560, 470); cx.line_to(255, 470); cx.close_path(); cx.set_source_rgba(1, 0.92, 0.5, 0.30 * light_ * k); cx.fill()

def dark(cx, d):
    if d > 0: cx.new_path(); cx.rectangle(0, 106, W, 614); cx.set_source_rgba(0.03, 0.04, 0.10, 0.93 * d); cx.fill()

def fullmoon(cx, k, r=60):
    glow(cx, 0, 0, r, (1, 1, 0.9), 0.6 * k, 3, 0.07); circ(cx, 0, 0, r, (0.86, 0.86, 0.80), k)
    for a, b, c in ((-0.35, -0.25, 0.18), (0.32, 0.3, 0.14), (-0.1, 0.45, 0.1), (0.25, -0.4, 0.11), (0.55, -0.05, 0.08), (-0.5, 0.25, 0.09)): circ(cx, a * r, b * r, c * r, (0.66, 0.66, 0.62), 0.8 * k)

def paper_face(cx, k, w=96, h=112):
    """лист хартия, в който няма лице; горе вляво в (0,0)"""
    cx.new_path(); rrect(cx, 0, 0, w, h, 6); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*MUTED, k); cx.set_line_width(3); cx.stroke()
    text(cx, "?", w / 2, h * 0.72, 64, (0.80, 0.80, 0.82), k, "c")

# ---------- асфалт ----------
import random as _rnd
_g = _rnd.Random(7); _R = [(_g.random(), _g.random(), _g.random()) for i in range(900)]
def asphalt(cx, k, w=300, h=150, line=True):
    """парче стар път, горе вляво в (0,0)"""
    cx.save(); cx.new_path(); rrect(cx, 0, 0, w, h, 14); cx.clip(); cx.set_source_rgba(0.36, 0.36, 0.37, k); cx.paint()
    for a, b, c in _R[:int(w * h / 110)]: circ(cx, a * w, b * h, 1.2 + 2 * c, (0.52, 0.52, 0.52) if c > 0.5 else (0.24, 0.24, 0.25), 0.8 * k)
    if line:
        for i in range(4): cx.new_path(); cx.rectangle(20 + i * w / 3.4, h / 2 - 7, w / 6, 14); cx.set_source_rgba(0.92, 0.90, 0.82, 0.9 * k); cx.fill()
    cx.restore()

# ---------- оптичен кръг ----------
def disc(cx, x, y, R, k):
    if k <= 0: return
    circ(cx, x, y, R + 26, (1, 1, 1), k, INK, 3)
    for d in range(-90, 91, 5):
        a = UP + math.radians(d); r0 = R - (16 if d % 10 == 0 else 8); (xa, ya), (xb, yb) = dirp(x, y, a, r0), dirp(x, y, a, R)
        cx.new_path(); cx.move_to(xa, ya); cx.line_to(xb, yb); cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(2.5 if d % 10 == 0 else 1.2); cx.stroke()
        if d % 20 == 0 and abs(d) < 85: xt, yt = dirp(x, y, a, R + 11); text(cx, str(abs(d)), xt, yt + 5, 14, MUTED, k, "c")
    mirror_h(cx, x - 90, x + 90, y, k); perp(cx, x, y, R - 22, 0.35 * k, 1, False)

# ---------- море, кораб, подводница ----------
SEA = (0.17, 0.42, 0.66); DEEP = (0.09, 0.26, 0.46)
def ship(cx, k, s=1.0):
    cx.save(); cx.scale(s, s)
    cx.new_path(); cx.move_to(-95, -6); cx.line_to(100, -6); cx.line_to(74, 36); cx.line_to(-72, 36); cx.close_path(); cx.set_source_rgba(0.75, 0.22, 0.20, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); cx.rectangle(-50, -46, 90, 40); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    for i in range(3): circ(cx, -30 + i * 26, -26, 7, (0.45, 0.70, 0.90), k, INK, 2)
    cx.new_path(); cx.rectangle(-22, -86, 26, 40); cx.set_source_rgba(0.95, 0.72, 0.20, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    for i, (x, y, r) in enumerate(((-4, -100, 10), (12, -116, 14), (36, -128, 18))): circ(cx, x, y, r, (0.75, 0.78, 0.82), 0.8 * k)
    cx.restore()

def sub(cx, k):
    """подводница в разрез; център на корпуса (700, 588)"""
    if k <= 0: return
    cx.new_path(); cx.move_to(1050, 588); cx.line_to(1130, 520); cx.line_to(1130, 656); cx.close_path(); cx.set_source_rgba(0.55, 0.60, 0.68, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); rrect(cx, 330, 478, 760, 224, 108); cx.set_source_rgba(0.95, 0.75, 0.22, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke()
    cx.new_path(); rrect(cx, 352, 498, 716, 184, 88); cx.set_source_rgba(0.98, 0.95, 0.86, k); cx.fill()
    cx.new_path(); cx.rectangle(430, 668, 560, 8); cx.set_source_rgba(0.55, 0.60, 0.68, k); cx.fill()
    for i in range(3): circ(cx, 850 + i * 70, 570, 22, SEA, k, INK, 4)

def captain_cap(cx, x, y, s, k):
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); cx.move_to(-44, 0); cx.curve_to(-50, -40, 50, -40, 44, 0); cx.close_path(); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); rrect(cx, -46, -8, 92, 14, 6); cx.set_source_rgba(0.12, 0.18, 0.35, k); cx.fill(); circ(cx, 0, -14, 8, ENERGY, k); cx.restore()

def scope(cx, k, x=520, y0=262, y1=580):
    """тръбата на перископа с двете огледала"""
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 30, y0 - 32, 60, y1 - y0 + 64); cx.set_source_rgba(0.80, 0.86, 0.92, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke()
    for xx, yy in ((x - 30, y0), (x + 30, y1)): cx.new_path(); cx.rectangle(xx - 3, yy - 19, 6, 38); cx.set_source_rgba(0.98, 0.97, 0.90, k); cx.fill()
    mirror_s(cx, x, y0, 56, 45, k, -1); mirror_s(cx, x, y1, 56, 45, k, 1)

# ---------- лунна пътека ----------
def glints(cx, x, my, y0, y1, w, k):
    """w 0..1 — вятър: късчетата се разпръскват от образа на Луната нагоре и надолу"""
    if k <= 0 or w <= 0: return
    for i, (a, b, c) in enumerate(_R[:420]):
        ty = y0 + 6 + b * (y1 - y0 - 12); y = lerp(my + (b - 0.5) * 60, ty, w); de = (y - y0) / (y1 - y0)
        wx = (30 + 60 * w) * (0.6 + 1.1 * de); u = (a + _R[i + 420][0]) - 1
        cx.save(); cx.translate(x + u * wx, y); cx.scale(4 + de * 11, 1.4 + de * 2.2); cx.new_path(); cx.arc(0, 0, 1, 0, TAU); cx.restore()
        cx.set_source_rgba(1, 0.96, 0.78, k * (0.35 + 0.6 * c)); cx.fill()
