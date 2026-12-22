# Рисунки за „Електричен ток“ (v4, стандарт ТЕМПО). Всяка функция рисува с непрозрачност k; движение има само там, където е подадено отвън.
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "7-fizika-svetlina"))
from engine import *
from light import pop, put, circ, glow, tag, ray, cross, tick, stopwatch, TAU

PROT, ELEC = (0.88, 0.30, 0.25), (0.20, 0.45, 0.88)
CU, CUD = (0.86, 0.55, 0.32), (0.62, 0.36, 0.18)
ION = (0.93, 0.70, 0.45)
CONV = (0.92, 0.58, 0.05)
AMPC = (0.85, 0.40, 0.15)
GLASS = (0.92, 0.95, 0.98)
WARM = (1.0, 0.86, 0.35)
WHITE = (1, 1, 1)

def zero(*v): return any(abs(x) < 1e-3 for x in v)

def run(t, wins, speed=1.0):
    """„часовник“ на движение: тече само в прозорците [(t_on, t_off)], с плавно тръгване и спиране"""
    s = 0.0
    for a, b in wins:
        if t <= a: continue
        e = min(t, b) - a
        r = 0.5
        if e < r: s += e * e / (2 * r)
        else: s += r / 2 + (e - r)
        if t > b:   # плавно спиране
            d = min(t - b, r); s += d - d * d / (2 * r)
    return s * speed

# ---------- заряди и атом ----------
def charge(cx, x, y, r, sign, k):
    if k <= 0 or r <= 0.5: return
    col = PROT if sign > 0 else ELEC
    circ(cx, x, y + r * 0.08, r, (0, 0, 0), 0.12 * k)
    circ(cx, x, y, r, col, k)
    circ(cx, x - r * 0.3, y - r * 0.32, r * 0.28, WHITE, 0.35 * k)
    cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(max(1.5, r * 0.16)); cx.set_line_cap(1)
    cx.new_path(); cx.move_to(x - r * 0.45, y); cx.line_to(x + r * 0.45, y); cx.stroke()
    if sign > 0: cx.new_path(); cx.move_to(x, y - r * 0.45); cx.line_to(x, y + r * 0.45); cx.stroke()

def atom(cx, x, y, s, k, spin=0.0, hi_p=0.0, hi_e=0.0):
    """ядро от протони (+) и неутрони, три орбити с по един електрон"""
    if k <= 0: return
    for i in range(3):
        cx.save(); cx.translate(x, y); cx.rotate(i * math.pi / 3); cx.scale(1, 0.36)
        cx.new_path(); cx.arc(0, 0, s, 0, TAU); cx.restore()
        cx.set_source_rgba(*INK, 0.28 * k); cx.set_line_width(2.5); cx.stroke()
    glow(cx, x, y, s * 0.2, PROT, hi_p * k, 5, 0.08)
    nuc = [(-0.07, -0.06, 1), (0.07, 0.05, 1), (0.07, -0.08, 0), (-0.07, 0.07, 0), (0.0, 0.0, 1), (0.0, -0.12, 0), (0.0, 0.12, 1)]
    for dx, dy, p in nuc:
        if p: charge(cx, x + dx * s, y + dy * s, 0.075 * s, 1, k)
        else: circ(cx, x + dx * s, y + dy * s, 0.075 * s, (0.62, 0.62, 0.66), k, (0.45, 0.45, 0.5), 2)
    for i in range(3):
        a = 0.9 + i * 2.2 + spin * (1.0 + 0.25 * i); rot = i * math.pi / 3
        ex, ey = s * math.cos(a), 0.36 * s * math.sin(a)
        px, py = x + ex * math.cos(rot) - ey * math.sin(rot), y + ex * math.sin(rot) + ey * math.cos(rot)
        glow(cx, px, py, 0.07 * s, ELEC, hi_e * k, 4, 0.1)
        charge(cx, px, py, 0.075 * s, -1, k)

def scale_bal(cx, x, y, k, tilt=0.0):
    """везна: + вляво, − вдясно, в равновесие"""
    if k <= 0: return
    cx.set_source_rgba(*INK, k); cx.set_line_width(6); cx.set_line_cap(1)
    cx.new_path(); cx.move_to(x, y - 90); cx.line_to(x, y + 40); cx.stroke()
    cx.new_path(); cx.move_to(x - 50, y + 46); cx.line_to(x + 50, y + 46); cx.stroke()
    circ(cx, x, y - 96, 10, ACCENT, k)
    a = tilt * 0.25
    lx, ly = x - 110 * math.cos(a), y - 90 - 110 * math.sin(a); rx, ry = x + 110 * math.cos(a), y - 90 + 110 * math.sin(a)
    cx.new_path(); cx.move_to(lx, ly); cx.line_to(rx, ry); cx.stroke()
    for (px, py), sg in (((lx, ly), 1), ((rx, ry), -1)):
        cx.set_line_width(2.5); cx.new_path(); cx.move_to(px, py); cx.line_to(px - 36, py + 60); cx.move_to(px, py); cx.line_to(px + 36, py + 60); cx.stroke()
        cx.new_path(); cx.move_to(px - 46, py + 60); cx.curve_to(px - 30, py + 84, px + 30, py + 84, px + 46, py + 60); cx.close_path()
        cx.set_source_rgba(*MUTED, k); cx.fill(); cx.set_source_rgba(*INK, k)
        charge(cx, px, py + 38, 20, sg, k)

# ---------- уреди ----------
def bulb(cx, x, y, k, on=0.0, s=1.0, flip=False):
    """крушка с цокъл надолу (flip — нагоре, виси от тавана); (x, y) = центърът на стъклото"""
    if k <= 0 or s <= 0.01: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    if flip: cx.rotate(math.pi)
    if on > 0: glow(cx, 0, 0, 46, WARM, on * k, 7, 0.07)
    cx.new_path(); cx.arc(0, 0, 40, math.pi * 0.78, math.pi * 0.22)
    cx.curve_to(24, 38, 18, 50, 18, 64); cx.line_to(-18, 64); cx.curve_to(-18, 50, -24, 38, -31, 25); cx.close_path()
    cx.set_source_rgba(*mix(GLASS, (1.0, 0.95, 0.62), on), k); cx.fill_preserve()
    cx.set_source_rgba(*INK, 0.75 * k); cx.set_line_width(3); cx.stroke()
    circ(cx, -16, -14, 9, WHITE, 0.7 * k)
    fc = mix((0.35, 0.33, 0.33), (1.0, 0.55, 0.05), on)
    cx.set_source_rgba(*fc, k); cx.set_line_width(3 if on < 0.5 else 4); cx.set_line_cap(1)
    cx.new_path(); cx.move_to(-10, 60); cx.line_to(-10, 8); cx.move_to(10, 60); cx.line_to(10, 8); cx.stroke()
    cx.new_path(); cx.move_to(-10, 8)
    for i in range(1, 7): cx.line_to(-10 + i * 20 / 6, 8 + (-7 if i % 2 else 0))
    cx.stroke()
    for i in range(3):
        cx.new_path(); rrect(cx, -19, 64 + i * 9, 38, 9, 3); cx.set_source_rgba(0.62, 0.64, 0.68, k); cx.fill()
    cx.new_path(); cx.arc(0, 94, 7, 0, math.pi); cx.set_source_rgba(*INK, k); cx.fill()
    cx.restore()

def battery(cx, x, y, k, s=1.0, lab=""):
    """батерия хоризонтално, + вдясно; (x, y) = центърът"""
    if k <= 0 or s <= 0.01: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    circ(cx, 0, 6, 0, (0, 0, 0), 0)
    cx.new_path(); rrect(cx, -80, -32, 150, 64, 14); cx.set_source_rgba(0.18, 0.20, 0.26, k); cx.fill()
    cx.new_path(); rrect(cx, 10, -32, 60, 64, 14); cx.set_source_rgba(*ACCENT, k); cx.fill()
    cx.new_path(); cx.rectangle(10, -32, 20, 64); cx.set_source_rgba(*ACCENT, k); cx.fill()
    cx.new_path(); rrect(cx, 70, -12, 14, 24, 4); cx.set_source_rgba(0.70, 0.72, 0.76, k); cx.fill()
    cx.new_path(); rrect(cx, -74, -26, 138, 10, 5); cx.set_source_rgba(1, 1, 1, 0.18 * k); cx.fill()
    text(cx, "+", 108, 10, 36, PROT, k, "c"); text(cx, "−", -106, 10, 40, ELEC, k, "c")
    if lab: text(cx, lab, -30, 11, 26, WHITE, k, "c")
    cx.restore()

def ammeter(cx, x, y, k, f=0.0, s=1.0, hot=0.0, hi_plus=0.0):
    """стрелкови амперметър; f = 0..1 положение на стрелката; буксите долу: − вляво, + вдясно"""
    if k <= 0 or s <= 0.01: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); rrect(cx, -84, -74, 168, 148, 22); cx.set_source_rgba(*mix((0.95, 0.95, 0.96), (1.0, 0.78, 0.7), hot), k); cx.fill_preserve()
    cx.set_source_rgba(*AMPC, k); cx.set_line_width(5); cx.stroke()
    a0, a1 = math.pi * 1.18, math.pi * 1.82
    cx.set_line_width(2.5); cx.set_source_rgba(*INK, 0.8 * k)
    cx.new_path(); cx.arc(0, 18, 62, a0, a1); cx.stroke()
    for i in range(11):
        a = a0 + (a1 - a0) * i / 10; L = 12 if i % 5 == 0 else 7
        cx.new_path(); cx.move_to(62 * math.cos(a), 18 + 62 * math.sin(a)); cx.line_to((62 - L) * math.cos(a), 18 + (62 - L) * math.sin(a)); cx.stroke()
    text(cx, "0", 62 * math.cos(a0) - 4, 18 + 62 * math.sin(a0) + 22, 14, MUTED, k, "c"); text(cx, "1", 62 * math.cos(a1) + 4, 18 + 62 * math.sin(a1) + 22, 14, MUTED, k, "c")
    text(cx, "A", 0, 40, 34, AMPC, k, "c")
    a = a0 + (a1 - a0) * max(0.0, min(1.06, f))
    cx.set_source_rgba(*BAD, k); cx.set_line_width(3.5); cx.set_line_cap(1)
    cx.new_path(); cx.move_to(0, 18); cx.line_to(58 * math.cos(a), 18 + 58 * math.sin(a)); cx.stroke()
    circ(cx, 0, 18, 6, INK, k)
    for bx, sg in ((-46, -1), (46, 1)):
        if sg > 0 and hi_plus > 0: glow(cx, bx, 84, 12, PROT, hi_plus * k, 5, 0.1)
        cx.new_path(); rrect(cx, bx - 13, 72, 26, 20, 5); cx.set_source_rgba(*(PROT if sg > 0 else (0.2, 0.2, 0.24)), k); cx.fill()
        text(cx, "+" if sg > 0 else "−", bx, 118, 24, PROT if sg > 0 else INK, k, "c")
    cx.restore()

def knife(cx, x, y, k, closed=1.0, s=1.0):
    """ключ: две клеми и лостче; (x, y) = средата; ляво — оста"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); rrect(cx, -60, 8, 120, 16, 6); cx.set_source_rgba(0.55, 0.40, 0.28, k); cx.fill()
    circ(cx, -40, 0, 8, INK, k); circ(cx, 40, 0, 8, INK, k)
    a = (1 - closed) * 0.75
    cx.set_source_rgba(*INK, k); cx.set_line_width(7); cx.set_line_cap(1)
    cx.new_path(); cx.move_to(-40, 0); cx.line_to(-40 + 84 * math.cos(a), -84 * math.sin(a)); cx.stroke()
    circ(cx, -40 + 92 * math.cos(a), -92 * math.sin(a), 8, BAD, k)
    cx.restore()

def wire(cx, pts, k, col=INK, lw=5, draw=1.0):
    """проводник по точки; draw = 0..1 изтегляне"""
    if k <= 0 or draw <= 0: return
    segs = list(zip(pts, pts[1:])); L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs); left = L * min(1, draw)
    cx.new_path(); cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.set_line_join(1); cx.set_line_cap(1); cx.move_to(*pts[0])
    for a, b in segs:
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if left >= d: cx.line_to(*b); left -= d
        else: f = left / d if d else 0; cx.line_to(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); break
    cx.stroke()

def plen(pts): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))
def along(pts, s):
    L = plen(pts); s %= L
    for a, b in zip(pts, pts[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if s <= d: f = s / d if d else 0; return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        s -= d
    return pts[-1]

def flow(cx, pts, pos, k, n=None, r=8, col=ELEC, gap=60, skip=None):
    """електрончета по пътя; pos — изминат път (px)"""
    if k <= 0: return
    L = plen(pts); n = n or max(1, int(L / gap))
    for i in range(n):
        s = (pos + i * L / n) % L
        x, y = along(pts, s)
        if skip and skip(x, y): continue
        charge(cx, x, y, r, -1, k)

def arrow_on(cx, pts, s, k, col=CONV, size=20):
    """стрелка-триъгълник на пътя в точка s (по посоката на пътя)"""
    if k <= 0: return
    x, y = along(pts, s); x2, y2 = along(pts, s + 2)
    a = math.atan2(y2 - y, x2 - x); sz = size * pop(k)
    cx.new_path(); cx.move_to(x + sz * math.cos(a), y + sz * math.sin(a))
    cx.line_to(x + sz * math.cos(a + 2.5), y + sz * math.sin(a + 2.5)); cx.line_to(x + sz * math.cos(a - 2.5), y + sz * math.sin(a - 2.5)); cx.close_path()
    cx.set_source_rgba(*col, k); cx.fill()

# ---------- медна жица в разрез ----------
def tube(cx, x0, x1, y, h, k, caps=True):
    if k <= 0: return
    cx.new_path(); rrect(cx, x0, y - h / 2, x1 - x0, h, h / 2 if caps else 6); cx.set_source_rgba(*CU, 0.32 * k); cx.fill_preserve()
    cx.set_source_rgba(*CUD, k); cx.set_line_width(4); cx.stroke()
    cx.new_path(); rrect(cx, x0 + 14, y - h / 2 + 8, x1 - x0 - 28, 10, 5); cx.set_source_rgba(1, 1, 1, 0.35 * k); cx.fill()

def lattice(cx, x0, x1, y, h, k, step=78):
    if k <= 0: return
    nx = int((x1 - x0 - 40) / step); rows = 2 if h < 120 else 3
    for i in range(nx + 1):
        for j in range(rows):
            px = x0 + 30 + i * step + (step / 2 if j % 2 else 0)
            if px > x1 - 24: continue
            py = y + (j - (rows - 1) / 2) * (h / (rows + 0.6))
            circ(cx, px, py, 11, ION, k, CUD, 2)
            cx.set_source_rgba(*CUD, k); cx.set_line_width(2)
            cx.new_path(); cx.move_to(px - 5, py); cx.line_to(px + 5, py); cx.move_to(px, py - 5); cx.line_to(px, py + 5); cx.stroke()

def free_e(cx, x0, x1, y, h, k, tc, drift, dir_k, n=26, r=9, seed=7):
    """свободните електрони: tc — часовник на хаотичното движение, drift — изминат път надясно, dir_k — 0 хаос … 1 насочено"""
    if k <= 0: return
    rnd = random.Random(seed); L = x1 - x0 - 2 * r - 20
    cx.save(); cx.new_path(); rrect(cx, x0 + 4, y - h / 2 + 4, x1 - x0 - 8, h - 8, h / 2); cx.clip()
    for i in range(n):
        bx = rnd.random() * L; by = (rnd.random() - 0.5) * (h - 3 * r)
        a = rnd.random() * TAU; w = 0.8 + rnd.random() * 0.9; amp = 55 + rnd.random() * 40
        ch = 1 - 0.75 * dir_k
        xx = bx + ch * amp * math.sin(tc * w + a) + drift
        yy = by + ch * (h * 0.28) * math.sin(tc * w * 1.3 + a * 1.7)
        yy = max(-(h / 2 - r - 6), min(h / 2 - r - 6, yy))
        charge(cx, x0 + 10 + r + (xx % L), y + yy, r, -1, k)
    cx.restore()

# ---------- предмети ----------
def phone(cx, x, y, k, fill=0.0, s=1.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); rrect(cx, -48, -90, 96, 180, 16); cx.set_source_rgba(0.15, 0.16, 0.2, k); cx.fill()
    cx.new_path(); rrect(cx, -40, -76, 80, 152, 8); cx.set_source_rgba(0.85, 0.92, 1.0, k); cx.fill()
    cx.new_path(); rrect(cx, -18, -40, 36, 70, 6); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); cx.rectangle(-7, -47, 14, 7); cx.fill()
    f = max(0, min(1, fill)); col = mix(BAD, OK, f)
    cx.new_path(); rrect(cx, -13, -35 + 60 * (1 - f), 26, 60 * f, 4); cx.set_source_rgba(*col, k); cx.fill()
    text(cx, "%d%%" % round(15 + 85 * f), 0, 56, 18, INK, k, "c")
    cx.restore()

def wall_switch(cx, x, y, k, on=0.0):
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 46, y - 62, 92, 124, 14); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); rrect(cx, x - 26, y - 40, 52, 80, 8); cx.set_source_rgba(0.93, 0.93, 0.95, k); cx.fill_preserve(); cx.set_source_rgba(*MUTED, k); cx.set_line_width(2); cx.stroke()
    yy = y - 20 + 40 * on
    cx.new_path(); rrect(cx, x - 22, yy - 16, 44, 32, 6); cx.set_source_rgba(*mix(MUTED, OK, on), k); cx.fill()

def finger(cx, x, y, k):
    """пръст отгоре, сочи надолу към (x, y)"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 17, y - 140, 34, 140, 17); cx.set_source_rgba(0.96, 0.78, 0.64, k); cx.fill_preserve()
    cx.set_source_rgba(0.75, 0.52, 0.40, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); rrect(cx, x - 10, y - 30, 20, 22, 8); cx.set_source_rgba(1, 0.92, 0.9, k); cx.fill()

def socket(cx, x, y, k):
    if k <= 0: return
    circ(cx, x, y, 40, WHITE, k, LINE, 3); circ(cx, x, y, 28, (0.94, 0.94, 0.96), k)
    circ(cx, x - 10, y, 5, INK, k); circ(cx, x + 10, y, 5, INK, k)

def bag(cx, x, y, k, lab="1 C", s=1.0):
    """торбичка заряд с електрончета"""
    if k <= 0 or s <= 0.01: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); cx.move_to(-22, -40); cx.curve_to(-62, -10, -62, 50, -10, 52); cx.line_to(10, 52); cx.curve_to(62, 50, 62, -10, 22, -40); cx.close_path()
    cx.set_source_rgba(0.80, 0.86, 0.98, k); cx.fill_preserve(); cx.set_source_rgba(*ELEC, k); cx.set_line_width(3.5); cx.stroke()
    cx.new_path(); rrect(cx, -26, -50, 52, 12, 6); cx.set_source_rgba(*ELEC, k); cx.fill()
    for dx, dy in ((-24, -6), (0, -18), (22, -4), (-12, 12), (14, 16)): charge(cx, dx, dy, 7, -1, k)
    text(cx, lab, 0, 46, 24, INK, k, "c")
    cx.restore()

def gate(cx, x, y, h, k, hi=0.0):
    """светещо напречно сечение (елипса) на жицата"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(0.32, 1); cx.new_path(); cx.arc(0, 0, h / 2 + 6, 0, TAU); cx.restore()
    cx.set_source_rgba(*ACCENT, (0.25 + 0.3 * hi) * k); cx.fill_preserve(); cx.set_source_rgba(*ACCENT, k); cx.set_line_width(4); cx.stroke()

def counter(cx, x, y, n, k, col=ELEC):
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 66, y - 34, 132, 54, 10); cx.set_source_rgba(0.12, 0.14, 0.16, k); cx.fill()
    text(cx, str(n), x, y + 6, 34, (0.45, 1.0, 0.5), k, "c")

def watch(cx, x, y, k, f=0.0, lab="1 s", r=34):
    """хронометър: f = 0..1 изтекла част"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); s = pop(k); cx.scale(s, s)
    circ(cx, 0, 0, r + 8, INK, k); circ(cx, 0, 0, r, WHITE, k)
    cx.new_path(); rrect(cx, -8, -r - 22, 16, 14, 4); cx.set_source_rgba(*INK, k); cx.fill()
    if f > 0:
        cx.new_path(); cx.move_to(0, 0); cx.arc(0, 0, r - 4, -math.pi / 2, -math.pi / 2 + TAU * min(1, f)); cx.close_path()
        cx.set_source_rgba(*ACCENT, 0.35 * k); cx.fill()
    a = -math.pi / 2 + TAU * min(1, f)
    cx.set_source_rgba(*BAD, k); cx.set_line_width(3); cx.new_path(); cx.move_to(0, 0); cx.line_to((r - 6) * math.cos(a), (r - 6) * math.sin(a)); cx.stroke()
    circ(cx, 0, 0, 4, INK, k)
    cx.restore()
    if lab: tag(cx, lab, x, y + r + 40, k, INK, 26)

def puff(cx, x, y, k, f):
    """пушек нагоре; f = 0..1"""
    if k <= 0 or f <= 0: return
    for i in range(5):
        g = max(0, min(1, f * 1.6 - i * 0.15))
        if g <= 0: continue
        circ(cx, x + (i % 2 * 2 - 1) * 14 * g, y - 30 - i * 26 * g, 14 + 10 * g, (0.45, 0.45, 0.5), 0.5 * k * (1 - 0.5 * g))

def stamp(cx, s, x, y, k, col=BAD, size=60, rot=-0.12):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(rot); sc = 1.8 - 0.8 * ease(k); cx.scale(sc, sc)
    w = text_w(cx, s, size) + 40
    cx.new_path(); rrect(cx, -w / 2, -size * 0.85, w, size * 1.3, 12); cx.set_source_rgba(*col, k); cx.set_line_width(6); cx.stroke()
    text(cx, s, 0, size * 0.3, size, col, k, "c")
    cx.restore()

def lens(cx, x, y, r, k):
    """лупа (кръг) с дръжка надолу вдясно"""
    if k <= 0: return
    cx.set_source_rgba(*INK, k); cx.set_line_width(8); cx.set_line_cap(1)
    cx.new_path(); cx.move_to(x + r * 0.72, y + r * 0.72); cx.line_to(x + r * 1.25, y + r * 1.25); cx.stroke()
    cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.set_line_width(6); cx.stroke()

def qmark(cx, x, y, k, col=VIOLET):
    if k <= 0: return
    circ(cx, x, y, 42, col, 0.15 * k); text(cx, "?", x, y + 22, 64, col, k, "c")

def gauge(cx, x, y, k, f=0.7):
    """иконка „колко силен“: три стълбчета"""
    if k <= 0: return
    for i, hh in enumerate((24, 44, 66)):
        cx.new_path(); rrect(cx, x - 40 + i * 28, y + 30 - hh, 22, hh, 5); cx.set_source_rgba(*(ELEC if i < 2 else ACCENT), k); cx.fill()

def frac(cx, num, den, x, y, size, col, k, kd=None):
    """дроб, центрирана в x; y = линията на дробта; връща ширината"""
    kd = k if kd is None else kd
    w = max(text_w(cx, num, size), text_w(cx, den, size)) + 20
    text(cx, num, x, y - size * 0.22, size, col, k, "c")
    if kd > 0:
        cx.new_path(); cx.set_source_rgba(*col, kd); cx.rectangle(x - w / 2 * ease(kd), y - 3, w * ease(kd), 6); cx.fill()
        text(cx, den, x, y + size * 0.95, size, col, kd, "c")
    return w

# ---------- Мит или факт ----------
WOOD = (0.62, 0.42, 0.24)
def sign(cx, x, y, k, word, col, s=1.0):
    """дървена табела на кол; (x, y) = земята"""
    if k <= 0 or s <= 0.01: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.new_path(); cx.rectangle(-9, -205, 18, 205); cx.set_source_rgba(*WOOD, k); cx.fill()
    cx.new_path(); cx.move_to(-96, -186); cx.line_to(-90, -112); cx.line_to(94, -106); cx.line_to(98, -190); cx.close_path()
    cx.set_source_rgba(*mix(WOOD, WHITE, 0.45), k); cx.fill_preserve(); cx.set_source_rgba(*WOOD, k); cx.set_line_width(3); cx.stroke()
    for xx, yy in ((-80, -174), (82, -177), (-77, -124), (80, -119)): circ(cx, xx, yy, 3.5, INK, k)
    text(cx, word, 0, -133, 48, col, k, "c")
    cx.restore()

def snail(cx, x, y, k, s=1.0, ph=0.0):
    """охлюв, гледа надясно; (x, y) = земята под него"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    st = 1 + 0.06 * math.sin(ph)
    cx.new_path(); cx.move_to(-60, 0); cx.curve_to(-60, -22, 40 * st, -26, 62 * st, -18); cx.curve_to(72 * st, -14, 70 * st, 0, 60 * st, 0); cx.close_path()
    cx.set_source_rgba(0.80, 0.86, 0.55, k); cx.fill_preserve(); cx.set_source_rgba(0.45, 0.55, 0.25, k); cx.set_line_width(3); cx.stroke()
    for dx in (54, 66):
        cx.set_source_rgba(0.45, 0.55, 0.25, k); cx.set_line_width(3); cx.new_path(); cx.move_to(dx * st, -18); cx.line_to(dx * st + 8, -48); cx.stroke()
        circ(cx, dx * st + 8, -50, 5, INK, k)
    circ(cx, -10, -40, 40, (0.78, 0.52, 0.30), k, (0.50, 0.30, 0.15), 3)
    cx.new_path()
    for i in range(60):
        a = i / 59 * TAU * 2.2; r = 34 * (1 - i / 66)
        (cx.move_to if i == 0 else cx.line_to)(-10 + r * math.cos(a), -40 + r * math.sin(a))
    cx.set_source_rgba(0.50, 0.30, 0.15, k); cx.set_line_width(3); cx.stroke()
    cx.restore()

def plunger(cx, x, y, h, k):
    """бутало, което влиза в тръбата отляво; x = челото му"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x - 22, y - h / 2 + 8, 22, h - 16, 6); cx.set_source_rgba(0.55, 0.58, 0.64, k); cx.fill()
    cx.new_path(); cx.rectangle(x - 150, y - 8, 130, 16); cx.set_source_rgba(0.55, 0.58, 0.64, k); cx.fill()
    cx.new_path(); rrect(cx, x - 170, y - 34, 20, 68, 8); cx.set_source_rgba(*INK, k); cx.fill()
