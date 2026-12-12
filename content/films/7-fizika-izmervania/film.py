# Филмче „Физични измервания“ (7 кл., физика, Клет, урок 4)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Физика и астрономия · 7. клас", "Физични измервания"
GREY = (0.70, 0.72, 0.76)

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)

def pause_icon(cx, x, y, s, a):
    cx.set_source_rgba(*VIOLET, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()



def prob_box(cx, s, k, y=118, h=104, size=21):
    if k <= 0: return
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, 80, y, 1120, h, 16); cx.fill()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(2); rrect(cx, 80, y, 1120, h, 16); cx.stroke()
    for i, ln in enumerate(wrap(cx, s, 1070, size)): text(cx, ln, 105, y + 30 + i * (size + 8), size, INK, k, bold=False)

def step(cx, n, s, y, k, col=VIOLET):
    if k <= 0: return
    cx.set_source_rgba(*col, k); cx.arc(110, y - 8, 17, 0, 2 * math.pi); cx.fill(); text(cx, str(n), 110, y, 22, (1, 1, 1), k, "c")
    text(cx, s, 140, y, 26, INK, k)

# ---------- 1. Четирите стъпки ----------
def scene_steps(cx, t, T):
    header(cx, SUBJ, TITLE, "Четирите стъпки")
    text(cx, "задача с думи  →  уравнение", 640, 175, 44, BLUE, ap(t, 0.2), "c")
    S = [("Неизвестното и ограничението за него", "i2", 0.1), ("Изрази останалото чрез него → уравнение", "i2", 0.55), ("Реши уравнението", "i3", 0.05), ("Провери ограничението и отговори на въпроса", "i3", 0.35)]
    for i, (s, lid, f) in enumerate(S):
        k = ap(t, at(T, lid, f))
        if k <= 0: continue
        y = 240 + i * 100
        cx.set_source_rgba(1, 1, 1, k); rrect(cx, 140, y, 1000, 80, 18); cx.fill()
        cx.set_source_rgba(*VIOLET, k); cx.set_line_width(3); rrect(cx, 140, y, 1000, 80, 18); cx.stroke()
        cx.arc(190, y + 40, 22, 0, 2 * math.pi); cx.fill(); text(cx, str(i + 1), 190, y + 50, 28, (1, 1, 1), k, "c")
        text(cx, s, 240, y + 52, 32, INK, k)

# ---------- 2. Митко и Тошко ----------
def scene_mitko(cx, t, T):
    header(cx, SUBJ, TITLE, "Решена задача")
    prob_box(cx, "Митко и Тошко събират пари. Парите на Тошко са 2/5 от парите на Митко. Ако Митко даде 6 € на Тошко, парите на Тошко ще станат 2/3 от парите на Митко. По колко е събрал всеки?", ap(t, 0.2))
    step(cx, 1, "x € — парите на Митко;  x > 6", 262, ap(t, at(T, "m2", 0.15)))
    k = ap(t, at(T, "m3", 0.1))
    if k > 0:
        X0, Y0, cw, rh = 300, 285, [190, 230, 280], 46
        cols = [("", "в началото", "след това")]
        rows = [("Митко", "x", "x − 6", "m3", 0.75, "m4", 0.1), ("Тошко", "2/5 x", "2/5 x + 6", "m3", 0.85, "m4", 0.5)]
        xs = [X0, X0 + cw[0], X0 + cw[0] + cw[1]]
        cx.set_source_rgba(*LINE, k); cx.set_line_width(2)
        for r in range(4): cx.move_to(X0, Y0 + r * rh); cx.line_to(X0 + sum(cw), Y0 + r * rh)
        for c in range(4): xx = X0 + sum(cw[:c]); cx.move_to(xx, Y0); cx.line_to(xx, Y0 + 3 * rh)
        cx.stroke()
        text(cx, "в началото", xs[1] + cw[1] / 2, Y0 + 31, 22, MUTED, k, "c"); text(cx, "след това", xs[2] + cw[2] / 2, Y0 + 31, 22, MUTED, k, "c")
        cells = {("Митко", 0): [("x", {"c": BLUE})], ("Митко", 1): [("x − 6", {"c": ACCENT})],
                 ("Тошко", 0): [("§2|5", {"c": BLUE}), ("x", {"c": BLUE})], ("Тошко", 1): [("§2|5", {"c": ACCENT}), ("x + 6", {"c": ACCENT})]}
        for i, (nm, a, b, l1, f1, l2, f2) in enumerate(rows):
            y = Y0 + (i + 1) * rh + 32
            text(cx, nm, xs[0] + cw[0] / 2, y, 24, INK, k, "c")
            eq(cx, A(cells[(nm, 0)], ap(t, at(T, l1, f1))), xs[1] + cw[1] / 2, y - 2, 26, t, gap=4)
            eq(cx, A(cells[(nm, 1)], ap(t, at(T, l2, f2))), xs[2] + cw[2] / 2, y - 2, 26, t, gap=4)
        step(cx, 2, "", 345, k)
    k = ap(t, at(T, "m5", 0.45))
    if k > 0:
        eq(cx, A([("§2|5", {}), ("x + 6", {}), ("=", {}), ("§2|3", {}), ("(x − 6)", {})], k), 640, 490, 40, t, gap=8)
    k = ap(t, at(T, "m6", 0.2))
    if k > 0:
        step(cx, 3, "· 15:   6x + 90 = 10x − 60   →   x = 37,5", 560, k)
    k = ap(t, at(T, "m7", 0.05))
    if k > 0:
        step(cx, 4, "37,5 > 6  ✓", 610, k, OK)
        kk = ap(t, at(T, "m7", 0.55))
        cx.set_source_rgba(*OK, 0.12 * kk); rrect(cx, 380, 625, 820, 62, 18); cx.fill()
        text(cx, "Митко: 37,5 €   ·   Тошко: 2/5 · 37,5 = 15 €", 790, 666, 28, OK, kk, "c")

# ---------- 3. Дара ----------
def scene_dara(cx, t, T):
    header(cx, SUBJ, TITLE, "Провери ограничението!")
    prob_box(cx, "Дара има няколко картички. Ако даде 6 на Вальо и после си купи 2 пъти повече, отколкото е имала в началото, ще има 6 картички. Колко картички е имала?", ap(t, 0.2), h=80)
    step(cx, 1, "x — картичките в началото;  x > 6", 250, ap(t, at(T, "d2", 0.05)))
    k = ap(t, at(T, "d2", 0.4))
    eq(cx, A(E("x − 6 + 2x  =  6"), k), 640, 320, 44, t)
    eq(cx, A(E("3x  =  12"), ap(t, at(T, "d2", 0.75))), 640, 380, 40, t)
    k = ap(t, at(T, "d2", 0.85))
    eq(cx, A([("x = 4", {"c": BLUE})], k), 640, 440, 46, t)
    k = ap(t, at(T, "d3", 0.05))
    if k > 0:
        eq(cx, A([("4 > 6", {"c": BAD}), ("?", {"c": BAD})], k), 640, 510, 48, t, gap=6)
        text(cx, "НЕ!", 820, 512, 48, BAD, ap(t, at(T, "d3", 0.15)), "c")
        kk = ap(t, at(T, "d3", 0.5))
        cx.set_source_rgba(*BAD, 0.12 * kk); rrect(cx, 240, 560, 800, 100, 20); cx.fill()
        text(cx, "Коренът не става — задачата няма решение.", 640, 605, 30, BAD, kk, "c")
        text(cx, "Дара е сгрешила сметката.", 640, 642, 24, INK, ap(t, at(T, "d3", 0.6)), "c")

# ---------- 4. Спри и реши ----------
def pause_icon(cx, x, y, s, a):
    cx.set_source_rgba(*VIOLET, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()


def wire(cx, pts, k, col=INK, lw=4):
    cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.move_to(*pts[0])
    for p in pts[1:]: cx.line_to(*p)
    cx.stroke()

def battery_v(cx, x, y, k, label="", lsize=26):
    """батерия на вертикален проводник при (x, y): дълга тънка (+) отгоре, къса дебела (−) отдолу"""
    cx.set_source_rgba(*PAPER, k); cx.rectangle(x - 40, y - 14, 80, 28); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.move_to(x - 34, y - 10); cx.line_to(x + 34, y - 10); cx.stroke()
    cx.set_line_width(10); cx.move_to(x - 17, y + 10); cx.line_to(x + 17, y + 10); cx.stroke()
    if label: text(cx, label, x - 50, y + 10, lsize, ACCENT, k, "r")

def lamp_v(cx, x, y, k, glow=0.0, r=30):
    if glow > 0:
        for i in range(6, 0, -1):
            cx.set_source_rgba(*ENERGY, 0.07 * glow * k); cx.arc(x, y, r + i * 14 * glow, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*mix((1, 1, 1), (1, 0.93, 0.55), glow), k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    d = r * 0.7; cx.move_to(x - d, y - d); cx.line_to(x + d, y + d); cx.move_to(x + d, y - d); cx.line_to(x - d, y + d); cx.stroke()

def meter(cx, x, y, k, letter="V", col=VIOLET, r=30):
    cx.set_source_rgba(1, 1, 1, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    text(cx, letter, x, y + 11, 32, col, k, "c")

def loop_pts(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]

def along(pts, s):
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; s %= sum(L)
    for i, l in enumerate(L):
        if s <= l: f = s / l; return (lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)), i, f
        s -= l
    return pts[0], 0, 0

def circuit(cx, t, x0, y0, x1, y1, k, volts="", glow=0.0, dots=0.0, speed=90, energy=True, lsize=26):
    """лява страна: батерия; дясна: лампа. Заряди по часовниковата стрелка: нагоре от батерията, надясно, надолу през лампата, назад."""
    if k <= 0: return
    my = (y0 + y1) / 2
    wire(cx, loop_pts(x0, y0, x1, y1), k)
    battery_v(cx, x0, my, k, volts, lsize); lamp_v(cx, x1, my, k, glow)
    if dots > 0:
        pts = [(x0, my - 14), (x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, my + 14)]
        L = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)); n = 14
        for j in range(n):
            (px, py), seg, f = along(pts, t * speed + j * L / n)
            full = seg in (0, 1) or (seg == 2 and py < my)  # с енергия: от батерията до лампата
            col = ENERGY if (full and energy) else (GREY if energy else BLUE)
            cx.set_source_rgba(*col, dots * k); cx.arc(px, py, 8, 0, 2 * math.pi); cx.fill()
            cx.set_source_rgba(*INK, 0.5 * dots * k); cx.set_line_width(1.5); cx.arc(px, py, 8, 0, 2 * math.pi); cx.stroke()

def defbox(cx, s, y, k, col=BLUE, size=27, h=None):
    if k <= 0: return
    lines = wrap(cx, s, 1040, size); h = h or 34 + len(lines) * (size + 10)
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, 100, y, 1080, h, 18); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); rrect(cx, 100, y, 1080, h, 18); cx.stroke()
    for i, ln in enumerate(lines): text(cx, ln, 640, y + 22 + size + i * (size + 10), size, INK, k, "c")


def countdown(cx, t, c0, c1, kr, Xc, Yc, R=40):
    cx.set_source_rgba(*LINE, kr); cx.set_line_width(9); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
    if t >= c0:
        f = min(1, (t - c0) / (c1 - c0))
        cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
        text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 13, 36, VIOLET, kr, "c")

def hscale(cx, x0, x1, y, lo, hi, major, parts, k, unit="", lsize=24):
    """хоризонтална скала: етикети на всеки major, parts части между тях"""
    if k <= 0: return None
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.move_to(x0, y); cx.line_to(x1, y); cx.stroke()
    step = major / parts; n = int(round((hi - lo) / step))
    for i in range(n + 1):
        v = lo + i * step; big = i % parts == 0
        cx.set_line_width(3 if big else 2); cx.move_to(X(v), y); cx.line_to(X(v), y - (30 if big else 16)); cx.stroke()
        if big: text(cx, f"{v:g}", X(v), y + 34, lsize, INK, k, "c")
    if unit: text(cx, unit, x1 + 20, y + 34, lsize, MUTED, k)
    return X

def gauge(cx, Xc, Yc, R, k, val, lo=0, hi=100, major=50, parts=5, unit="mA", needle=1.0):
    if k <= 0: return
    a0, a1 = math.radians(205), math.radians(335)
    A_ = lambda v: a0 + (v - lo) / (hi - lo) * (a1 - a0)
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, Xc - R - 50, Yc - R - 40, 2 * R + 100, R + 110, 24); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); rrect(cx, Xc - R - 50, Yc - R - 40, 2 * R + 100, R + 110, 24); cx.stroke()
    cx.new_path(); cx.arc(Xc, Yc, R, a0, a1); cx.stroke()
    step = major / parts; n = int(round((hi - lo) / step))
    for i in range(n + 1):
        v = lo + i * step; a = A_(v); big = i % parts == 0; L = 30 if big else 16
        cx.set_line_width(3 if big else 2); cx.move_to(Xc + R * math.cos(a), Yc + R * math.sin(a)); cx.line_to(Xc + (R - L) * math.cos(a), Yc + (R - L) * math.sin(a)); cx.stroke()
        if big: text(cx, f"{v:g}", Xc + (R - 58) * math.cos(a), Yc + (R - 58) * math.sin(a) + 9, 26, INK, k, "c")
    text(cx, unit, Xc, Yc + 40, 28, MUTED, k, "c")
    a = A_(lo + (val - lo) * needle)
    cx.set_source_rgba(*BAD, k); cx.set_line_width(4); cx.move_to(Xc, Yc); cx.line_to(Xc + (R - 6) * math.cos(a), Yc + (R - 6) * math.sin(a)); cx.stroke()
    cx.arc(Xc, Yc, 9, 0, 2 * math.pi); cx.fill()

# ---------- 1. Величини ----------
def scene_q(cx, t, T):
    header(cx, SUBJ, TITLE, "Величина · означение · единица · уред")
    k = ap(t, at(T, "a2", 0.05))
    if k <= 0:
        text(cx, "измерване  →  число + мерна единица", 640, 380, 40, BLUE, ap(t, at(T, "a1", 0.4)), "c"); return
    X0, Y0, cw, rh = 170, 170, [300, 180, 240, 220], 70
    cx.set_source_rgba(*LINE, k); cx.set_line_width(2)
    for r in range(6): cx.move_to(X0, Y0 + r * rh); cx.line_to(X0 + sum(cw), Y0 + r * rh)
    for c in range(5): xx = X0 + sum(cw[:c]); cx.move_to(xx, Y0); cx.line_to(xx, Y0 + 5 * rh)
    cx.stroke()
    for c, h in enumerate(["величина", "означение", "единица", "уред"]): text(cx, h, X0 + sum(cw[:c]) + cw[c] / 2, Y0 + 45, 24, MUTED, k, "c")
    rows = [("маса", "m", "kg", "везни", "a2", 0.35), ("време", "t", "s", "часовник", "a2", 0.75),
            ("сила на тока", "I", "A", "амперметър", "a3", 0.25), ("напрежение", "U", "V", "волтметър", "a3", 0.65)]
    for r, (a, b, c, d, lid, f) in enumerate(rows):
        kk = ap(t, at(T, lid, f))
        if kk <= 0: continue
        y = Y0 + (r + 1) * rh + 46; col = ACCENT if r >= 2 else INK
        for ci, (s, sz) in enumerate(((a, 28), (b, 34), (c, 34), (d, 28))):
            text(cx, s, X0 + sum(cw[:ci]) + cw[ci] / 2, y, sz, col if ci in (1, 2) else INK, kk, "c")

# ---------- 2. Единицата ----------
def scene_unit(cx, t, T):
    header(cx, SUBJ, TITLE, "Единицата — след числото")
    gauge(cx, 300, 390, 170, ap(t, 0.2), 200, 0, 300, 100, 5, "mA")
    k1 = ap(t, at(T, "b1", 0.55))
    text(cx, "I = 200 mA", 860, 330, 64, OK, k1, "c")
    if k1 > 0: check(cx, 1110, 315, 40, k1)
    k2 = ap(t, at(T, "b2", 0.05))
    text(cx, "I = 200", 860, 470, 64, BAD, k2, "c"); text(cx, "?", 1070, 475, 70, BAD, k2, "c")
    text(cx, "200 mA или 200 A? — 1000 пъти разлика", 860, 560, 26, MUTED, ap(t, at(T, "b2", 0.5)), "c")

# ---------- 3. Обхват и скално деление ----------
def scene_scale(cx, t, T):
    header(cx, SUBJ, TITLE, "Обхват и най-малко скално деление")
    k = ap(t, 0.2); x0, x1, y = 200, 1080, 330
    k4 = ap(t, at(T, "c4", 0.1), 1.2)
    if k4 > 0:  # стълбче
        X = lambda v: x0 + v / 50 * (x1 - x0)
        cx.set_source_rgba(*BAD, 0.85 * k); rrect(cx, x0 - 30, y - 60, (X(24) - x0 + 30) * k4, 20, 10); cx.fill()
    cx.set_source_rgba(*BAD, 0.85 * k); cx.arc(x0 - 40, y - 50, 22, 0, 2 * math.pi); cx.fill()
    X = hscale(cx, x0, x1, y, 0, 50, 10, 5, k, "°C")
    k1 = ap(t, at(T, "c1", 0.3)) * (1 - ap(t, T["c2"][0], 0.4))
    if k1 > 0:
        arrow(cx, 640, 430, x0, 430, k1, BLUE, 3); arrow(cx, 640, 430, x1, 430, k1, BLUE, 3)
        text(cx, "обхват: от 0 °C до 50 °C", 640, 480, 32, BLUE, k1, "c")
    k2 = ap(t, at(T, "c2", 0.5))
    if k2 > 0 and X:
        cx.set_source_rgba(*VIOLET, 0.15 * k2); cx.rectangle(X(10), y - 110, X(20) - X(10), 110); cx.fill()
        cx.set_source_rgba(*VIOLET, k2); cx.set_line_width(3); cx.arc(X(10), y + 25, 26, 0, 2 * math.pi); cx.stroke(); cx.arc(X(20), y + 25, 26, 0, 2 * math.pi); cx.stroke()
    k3 = ap(t, at(T, "c3", 0.1))
    if k3 > 0 and X:
        for i in range(5): text(cx, str(i + 1), (X(10 + 2 * i) + X(12 + 2 * i)) / 2, y - 120, 22, VIOLET, k3, "c")
        eq(cx, [("(20 − 10) : 5 =", {"a": ap(t, at(T, "c3", 0.4))}), ("2 °C", {"c": OK, "a": ap(t, at(T, "c3", 0.7))})], 640, 470, 40, t, gap=10)
        text(cx, "едно малко деление", 640, 515, 24, MUTED, ap(t, at(T, "c3", 0.8)), "c")
    k5 = ap(t, at(T, "c4", 0.6))
    if k5 > 0:
        cx.set_source_rgba(*OK, 0.12 * k5); rrect(cx, 340, 560, 600, 80, 18); cx.fill()
        text(cx, "20 + 2 · 2 = 24 °C", 640, 614, 40, OK, k5, "c")

# ---------- 4. Гледай насреща ----------
def eye(cx, x, y, k, col):
    cx.set_source_rgba(*col, k); cx.set_line_width(3)
    cx.move_to(x - 30, y); cx.curve_to(x - 10, y - 22, x + 10, y - 22, x + 30, y); cx.curve_to(x + 10, y + 22, x - 10, y + 22, x - 30, y); cx.stroke()
    cx.arc(x, y, 9, 0, 2 * math.pi); cx.fill()

def scene_eye(cx, t, T):
    header(cx, SUBJ, TITLE, "Гледай скалата точно насреща")
    k = ap(t, 0.2)
    # скала отгоре, стрелка малко пред нея
    hscale(cx, 340, 940, 300, 0, 10, 5, 5, k)
    X = lambda v: 340 + v / 10 * 600
    cx.set_source_rgba(*BAD, k); cx.set_line_width(5); cx.move_to(X(6), 320); cx.line_to(X(6), 200); cx.stroke()
    k1 = ap(t, at(T, "d1", 0.15))
    if k1 > 0:
        eye(cx, X(6), 600, k1, OK); cx.set_source_rgba(*OK, k1); cx.set_dash([8, 6]); cx.set_line_width(2); cx.move_to(X(6), 575); cx.line_to(X(6), 210); cx.stroke(); cx.set_dash([])
        check(cx, X(6) + 50, 600, 34, k1); text(cx, "насреща: 6", X(6) + 100, 612, 26, OK, k1)
    k2 = ap(t, at(T, "d1", 0.45))
    if k2 > 0:
        eye(cx, 160, 600, k2, BAD); cx.set_source_rgba(*BAD, k2); cx.set_dash([8, 6]); cx.set_line_width(2); cx.move_to(180, 585); cx.line_to(X(6) + 40, 240); cx.stroke(); cx.set_dash([])
        text(cx, "под ъгъл: грешно", 160, 660, 26, BAD, k2, "c")

# ---------- 5. Основни единици ----------
def scene_si(cx, t, T):
    header(cx, SUBJ, TITLE, "Смятай в основни единици")
    for i, (s, f) in enumerate((("cm → m", 0.35), ("min → s", 0.55), ("mA → A", 0.8))):
        text(cx, s, 260 + i * 380, 200, 40, BLUE, ap(t, at(T, "e1", f)), "c")
    k = ap(t, at(T, "e2", 0.05))
    if k > 0:
        text(cx, "75 m за 1 min.  v = ?", 640, 300, 40, INK, k, "c")
        kw = ap(t, at(T, "e2", 0.5))
        eq(cx, A([("v = 75 m/s", {"c": BAD, "strike": ap(t, at(T, "e2", 0.6))})], kw), 640, 380, 40, t)
        text(cx, "1 min = 60 s", 640, 450, 40, VIOLET, ap(t, at(T, "e2", 0.8)), "c")
    k3 = ap(t, at(T, "e3", 0.1))
    if k3 > 0:
        eq(cx, A([("v =", {}), ("§75 m|60 s", {}), ("=", {}), ("1,25 m/s", {"c": OK})], k3), 640, 560, 44, t, gap=12)
        box(cx, 390, 505, 500, 100, ap(t, at(T, "e3", 0.7)))

def A(toks, k): return [(s, dict(o, a=k * o.get("a", 1))) for s, o in toks]

# ---------- 6. Спри и отчети ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и отчети")
    c0, c1 = T["s1"][1], T["s2"][0]
    gauge(cx, 400, 420, 210, ap(t, 0.2), 80, 0, 100, 50, 5, "mA")
    kr = ap(t, at(T, "s1", 0.5)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        text(cx, "Колко показва?", 900, 300, 40, INK, kr, "c")
        pause_icon(cx, 780, 350, 34, kr); text(cx, "Спри и отчети", 830, 380, 28, VIOLET, kr)
        countdown(cx, t, c0, c1, kr, 900, 490)
    if t > c1 - 0.3:
        text(cx, "50 : 5 = 10 mA", 920, 280, 36, VIOLET, ap(t, at(T, "s2", 0.1)), "c")
        text(cx, "едно деление", 920, 318, 22, MUTED, ap(t, at(T, "s2", 0.15)), "c")
        text(cx, "50 + 3 · 10", 920, 400, 36, INK, ap(t, at(T, "s2", 0.5)), "c")
        k3 = ap(t, at(T, "s2", 0.75))
        cx.set_source_rgba(*OK, 0.12 * k3); rrect(cx, 760, 430, 320, 80, 18); cx.fill()
        text(cx, "I = 80 mA", 920, 485, 44, OK, k3, "c")

# ---------- 7. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("единицата — след числото", 0.08), ("обхват и най-малко деление", 0.25), ("гледай насреща", 0.45), ("смятай в основни единици", 0.6)]
    for i, (s, f) in enumerate(rows): text(cx, s, 640, 190 + i * 55, 30, INK, ap(t, at(T, "x1", f)), "c")
    text(cx, "Сега е твой ред!", 640, 470, 72, VIOLET, ap(t, at(T, "x1", 0.85)), "c")
    text(cx, "След края: бутонът „Опит на живо“", 640, 550, 28, BLUE, ap(t, at(T, "x1", 0.92)), "c")

SCENES = [(["a1", "a2", "a3"], scene_q), (["b1", "b2"], scene_unit), (["c1", "c2", "c3", "c4"], scene_scale),
          (["d1"], scene_eye), (["e1", "e2", "e3"], scene_si), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
