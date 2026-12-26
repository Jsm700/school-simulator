# Рисунки за „Независимостта“: верига, календари, Търново, Айфеловата кула, училище, Народният театър, канцелария, маса, влак, Русе, църквата, Царевец, пари
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_D, "..")); sys.path.append(os.path.join(_D, "..", "7-istoria-saedinenie"))
from engine import *
from film_common import ap, ctext
import plovdiv as pv
import art
TAU = 2 * math.pi
RED, GOLD, SKIN = pv.RED, pv.GOLD, art.SKIN
NIGHT = (0.07, 0.10, 0.22); STEEL = (0.42, 0.46, 0.54); WOOD = (0.50, 0.32, 0.18); STONE = (0.78, 0.72, 0.62); BRICK = (0.72, 0.36, 0.26); WHITE = (1, 1, 1)
OTTC = (0.93, 0.60, 0.50); BGC = (0.45, 0.72, 0.45)

FERD = dict(hair=(0.36, 0.25, 0.15), shirt=(0.16, 0.22, 0.42), pants=(0.16, 0.22, 0.42), kind="dad")
MALI = dict(hair=(0.13, 0.10, 0.08), shirt=(0.20, 0.21, 0.26), pants=(0.20, 0.21, 0.26), kind="dad")
SUIT = lambda h, s: dict(hair=h, shirt=s, pants=mix(s, INK, 0.4), kind="dad")
TURK = dict(hair=(0.18, 0.13, 0.10), shirt=(0.36, 0.14, 0.16), pants=(0.2, 0.2, 0.25), kind="dad")
STUD = [dict(hair=(0.30, 0.18, 0.10), shirt=(0.22, 0.30, 0.45), pants=(0.2, 0.2, 0.25), kind="boy"), dict(hair=(0.65, 0.45, 0.20), shirt=(0.30, 0.34, 0.32), pants=(0.2, 0.2, 0.25), kind="boy2"),
        dict(hair=(0.12, 0.09, 0.07), shirt=(0.40, 0.26, 0.22), pants=(0.2, 0.2, 0.25), kind="boy")]
CROWD = [dict(hair=(0.45, 0.25, 0.12), shirt=(0.75, 0.25, 0.22), pants=(0.3, 0.2, 0.2), kind="lady"), dict(hair=(0.2, 0.15, 0.1), shirt=(0.93, 0.90, 0.82), pants=(0.36, 0.25, 0.16), kind="boy"),
         dict(hair=(0.8, 0.8, 0.8), shirt=(0.45, 0.36, 0.28), pants=(0.3, 0.25, 0.2), kind="grandpa"), dict(hair=(0.25, 0.15, 0.1), shirt=(0.25, 0.42, 0.55), pants=(0.3, 0.3, 0.3), kind="boy2")]

def go(t, t0, d=0.8): return ease((t - t0) / d)
def fillp(cx, col, k=1, out=None, lw=2.5):
    cx.set_source_rgba(*col, k)
    if out is None: cx.fill()
    else: cx.fill_preserve(); cx.set_source_rgba(*out, k); cx.set_line_width(lw); cx.stroke()
def rect(cx, x, y, w, h, col, k=1, out=None, lw=2.5, r=0):
    if k <= 0 or w <= 0 or h <= 0: return
    cx.new_path(); rrect(cx, x, y, w, h, r) if r else cx.rectangle(x, y, w, h); fillp(cx, col, k, out, lw)
def poly(cx, pts, col, k=1, out=None, lw=2.5):
    if k <= 0: return
    cx.new_path()
    for p in pts: cx.line_to(*p)
    cx.close_path(); cx.set_line_join(1); fillp(cx, col, k, out, lw)
def circ(cx, x, y, r, col, k=1, out=None, lw=2.5):
    if k <= 0 or r <= 0.05: return
    cx.new_path(); cx.arc(x, y, r, 0, TAU); fillp(cx, col, k, out, lw)
def line(cx, pts, col, k=1, lw=4):
    if k <= 0: return
    cx.new_path(); cx.set_line_cap(1); cx.set_line_join(1)
    for p in pts: cx.line_to(*p)
    cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.stroke()
def back(k): k = max(0, min(1, k)); return 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2
def pop(cx, x, y, k, fn, *a, sc=1.0, **kw):
    """fn(cx, *a) рисува около (0,0); изскача с леко подскачане"""
    if k <= 0.02: return
    s = sc * max(0.02, back(k)); cx.save(); cx.translate(x, y); cx.scale(s, s); fn(cx, *a, **kw); cx.restore()
def faded(cx, a, fn):
    if a <= 0: return
    if a >= 1: fn(); return
    cx.push_group(); fn(); cx.pop_group_to_source(); cx.paint_with_alpha(a)
def tag(cx, s, x, y, k, col=INK, size=30):
    if k <= 0: return
    w = text_w(cx, s, size) + 34; h = size * 1.55
    cx.save(); cx.translate(x, y - size * 0.34); sc = max(0.02, back(k)); cx.scale(sc, sc)
    rect(cx, -w / 2, -h / 2, w, h, col, min(1, 2 * k), r=h / 2); text(cx, s, 0, size * 0.34, size, WHITE, min(1, 2 * k), "c"); cx.restore()
def glow(cx, x, y, r, col, k):
    if k <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *col, k); g.add_color_stop_rgba(1, *col, 0); cx.set_source(g); cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.fill()
def vgrad(cx, y0, y1, c0, c1, x=0, w=W):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1); cx.set_source(g); cx.new_path(); cx.rectangle(x, y0, w, y1 - y0); cx.fill()

# ---------- верига ----------
def chain(cx, p0, p1, k, brk=0.0, sag=40, size=13, alpha=1.0):
    """k = докъде е изтеглена; brk = 0..1 скъсване по средата (половинките увисват)"""
    if k <= 0 or alpha <= 0: return
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); n = max(4, int(L / (size * 1.55))); b = max(0, min(1, brk)); e = b * b * (3 - 2 * b)
    def pos(u):
        x, y = lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u) + sag * 4 * u * (1 - u)
        if e > 0:
            a, d = (p0, u) if u < 0.5 else (p1, 1 - u); hx, hy = a[0] + 8 * math.sin(6 * d) * e, a[1] + d * L * 0.9
            x, y = lerp(x, hx, e), lerp(y, hy, e)
        return x, y
    for i in range(n):
        u = (i + 0.5) / n
        if u > k: break
        x, y = pos(u); x2, y2 = pos(min(1, u + 0.004) if u < 0.5 or u > 0.51 else u + 0.004); an = math.atan2(y2 - y, x2 - x)
        cx.save(); cx.translate(x, y); cx.rotate(an); cx.scale(1, 0.62 if i % 2 else 0.30); cx.new_path(); cx.arc(0, 0, size, 0, TAU); cx.restore()
        cx.set_source_rgba(*INK, alpha); cx.set_line_width(size * 0.62); cx.stroke_preserve(); cx.set_source_rgba(*STEEL, alpha); cx.set_line_width(size * 0.36); cx.stroke()
    if 0 < b < 0.6:
        mx, my = pos(0.499)
        for i in range(8):
            a = i * TAU / 8; r0, r1 = 14 + 60 * b, 30 + 95 * b; line(cx, [(mx + r0 * math.cos(a), my + r0 * math.sin(a)), (mx + r1 * math.cos(a), my + r1 * math.sin(a))], ENERGY, 1 - b / 0.6, 6)
def padlock(cx, open_=0.0):
    cx.new_path(); cx.save(); cx.translate(-14 * open_, -14 - 10 * open_); cx.rotate(-0.5 * open_); cx.arc(0, 0, 14, math.pi, TAU); cx.restore(); cx.set_source_rgb(*INK); cx.set_line_width(9); cx.stroke_preserve(); cx.set_source_rgb(*STEEL); cx.set_line_width(5); cx.stroke()
    rect(cx, -22, -14, 44, 36, GOLD, 1, INK, 3, 6); circ(cx, 0, 1, 5, INK); rect(cx, -2, 2, 4, 10, INK)

# ---------- малки предмети ----------
def crown(cx, royal=False):
    pts = [(-46, 24), (-50, -16), (-26, 4), (0, -30), (26, 4), (50, -16), (46, 24)]
    if royal:
        for sg in (-1, 1):
            cx.new_path(); cx.move_to(sg * 48, -14); cx.curve_to(sg * 52, -62, sg * 14, -66, 0, -52); cx.set_source_rgb(*INK); cx.set_line_width(13); cx.stroke_preserve(); cx.set_source_rgb(*GOLD); cx.set_line_width(8); cx.stroke()
        rect(cx, -3, -84, 7, 28, GOLD, 1, INK, 2); rect(cx, -11, -76, 23, 7, GOLD, 1, INK, 2)
    poly(cx, pts, GOLD, 1, INK, 3); rect(cx, -48, 20, 96, 15, RED, 1, INK, 3, 5)
    for x, y in ((-50, -18), (0, -33), (50, -18)): circ(cx, x, y, 6, RED if not royal else BLUE, 1, INK, 2)
    for x in (-28, 0, 28): circ(cx, x, 27, 4, WHITE)
def parliament(cx):
    rect(cx, -62, -14, 124, 46, (0.95, 0.92, 0.84), 1, INK, 3); poly(cx, [(-34, -14), (0, -42), (34, -14)], (0.95, 0.92, 0.84), 1, INK, 3); rect(cx, -68, 32, 136, 8, INK)
    for x in (-50, -34, 26, 42): rect(cx, x, -2, 9, 18, (0.45, 0.62, 0.78), 1, INK, 1.5)
    for x in (-20, -6, 8): rect(cx, x, -10, 9, 42, WHITE, 1, INK, 1.5)
    rect(cx, -2, -74, 4, 34, INK); 
    for i, c in enumerate(((1, 1, 1), (0, .59, .43), (.84, .15, .12))): rect(cx, 2, -74 + i * 7, 30, 7, c)
    cx.new_path(); cx.rectangle(2, -74, 30, 21); cx.set_source_rgb(*INK); cx.set_line_width(1.2); cx.stroke()
def soldier_i(cx): pv.soldier(cx, 0, 32, 0.52, 1)
def coin(cx, x, y, k=1, r=15):
    cx.save(); cx.translate(x, y); cx.scale(1, 0.62); circ(cx, 0, 5, r, (0.70, 0.50, 0.08), k, INK, 1.8); circ(cx, 0, 0, r, GOLD, k, INK, 1.8); cx.restore()
def coins(cx, n=5, cols=1, r=17):
    for c in range(cols):
        for i in range(n): coin(cx, (c - (cols - 1) / 2) * r * 2.15, -i * r * 0.5, 1, r)
def sack(cx, s=""):
    cx.new_path(); cx.move_to(-16, -46); cx.curve_to(-70, -10, -66, 44, 0, 44); cx.curve_to(66, 44, 70, -10, 16, -46); cx.close_path(); fillp(cx, (0.80, 0.66, 0.42), 1, INK, 3)
    poly(cx, [(-22, -66), (22, -66), (14, -46), (-14, -46)], (0.80, 0.66, 0.42), 1, INK, 3); line(cx, [(-17, -47), (17, -47)], RED, 1, 7)
    if s: text(cx, s, 0, 16, 23, INK, 1, "c")
def clocki(cx, a=0.0):
    circ(cx, 0, 0, 46, WHITE, 1, INK, 5)
    for i in range(12): b = i * TAU / 12; line(cx, [(36 * math.cos(b), 36 * math.sin(b)), (41 * math.cos(b), 41 * math.sin(b))], INK, 1, 3)
    line(cx, [(0, 0), (22 * math.sin(a / 12), -22 * math.cos(a / 12))], INK, 1, 6); line(cx, [(0, 0), (33 * math.sin(a), -33 * math.cos(a))], ACCENT, 1, 4); circ(cx, 0, 0, 5, INK)
def paper(cx, title, sub="", seal=RED, w=190, h=236, tcol=INK, tsize=25):
    rect(cx, -w / 2, -h / 2, w, h, (0.99, 0.96, 0.87), 1, (0.55, 0.42, 0.25), 3, 6)
    ls = title.split("|")
    for i, s in enumerate(ls): text(cx, s, 0, -h / 2 + 44 + i * (tsize + 4), tsize, tcol, 1, "c")
    y = -h / 2 + 44 + len(ls) * (tsize + 4)
    for i in range(3): rect(cx, -w / 2 + 26, y - 10 + i * 15, w - 52 - (30 if i == 2 else 0), 4, (0.72, 0.62, 0.46))
    if sub: text(cx, sub, -w / 2 + 22, h / 2 - 22, 28, tcol)
    circ(cx, w / 2 - 36, h / 2 - 36, 20, seal, 1, INK, 2); pv.star(cx, w / 2 - 36, h / 2 - 36, 10, (1, .9, .8), 1)
def calendar(cx, month, day, cap="", flip=0.0, nxt=None, col=RED):
    """стенен календар; flip 0..1 = листът се вдига, отдолу е nxt"""
    def leaf(d): rect(cx, -88, -52, 176, 150, WHITE, 1, INK, 3, 10); text(cx, str(d), 0, 66, 118, INK, 1, "c")
    rect(cx, -84, -44, 176, 150, (0.80, 0.78, 0.74), 1, INK, 2, 10); leaf(nxt if nxt is not None else day)
    if nxt is not None and flip < 1:
        cx.save(); cx.translate(0, -52); cx.scale(1, max(0.03, 1 - flip)); cx.translate(0, 52); leaf(day); cx.restore()
    rect(cx, -88, -96, 176, 54, col, 1, INK, 3, 10); text(cx, month, 0, -60, 24, WHITE, 1, "c")
    for x in (-50, 50): rect(cx, x - 5, -110, 10, 26, STEEL, 1, INK, 2, 5)
def fez_head(cx, x, y, s, k, st=TURK, expr="neutral", beard=False, legs=False, look=(0, 0), arms=None):
    art.person(cx, x, y, s, k, st, expr, legs=legs, look=look, arms=arms); facial(cx, x, y, s, k, st["hair"], beard); pv.fez(cx, x, y, s, k)
def facial(cx, x, y, s, k, col, beard=True, flip=False):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s)
    if beard:
        cx.new_path(); cx.move_to(-27, -152); cx.curve_to(-26, -132, -14, -112, 0, -108); cx.curve_to(14, -112, 26, -132, 27, -152); cx.curve_to(14, -141, -14, -141, -27, -152); cx.close_path(); fillp(cx, col, k, INK, 2)
    cx.new_path(); cx.move_to(-22, -150); cx.curve_to(-10, -163, 10, -163, 22, -150); cx.curve_to(8, -153, -8, -153, -22, -150); cx.close_path(); fillp(cx, col, k, INK, 1.5)
    cx.restore()
def ferdinand(cx, x, y, s, k, arms=None, legs=True, expr="neutral", look=(0, 0), flip=False, crownk=0.0, royal=False):
    if k <= 0: return
    art.person(cx, x, y, s, k, FERD, expr, legs=legs, arms=arms, look=look, flip=flip); facial(cx, x, y, s, k, FERD["hair"], True, flip)
    cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s)
    for sx in (-1, 1): rect(cx, sx * 35 - 17, -130, 34, 12, GOLD, k, INK, 1.5, 4)
    line(cx, [(-24, -122), (26, -30)], (0.80, 0.20, 0.18), k, 11)
    for i in range(4): circ(cx, 0, -96 + i * 24, 3.6, GOLD, k)
    pv.star(cx, 20, -84, 11, GOLD, k)
    if crownk > 0: cx.translate(0, -222); cx.scale(0.86 * crownk, 0.86 * crownk); crown(cx, royal)
    cx.restore()
def malinov(cx, x, y, s, k, arms=None, legs=True, expr="neutral", look=(0, 0), flip=False):
    if k <= 0: return
    art.person(cx, x, y, s, k, MALI, expr, legs=legs, arms=arms, look=look, flip=flip); facial(cx, x, y, s, k, MALI["hair"], True, flip)
    cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s); poly(cx, [(-13, -126), (13, -126), (0, -86)], WHITE, k); poly(cx, [(-5, -122), (5, -122), (3, -92), (0, -88), (-3, -92)], (0.45, 0.10, 0.14), k); cx.restore()
def tophat(cx, x, y, s, k, flip=False):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); rect(cx, -30, -262, 60, 62, (0.10, 0.10, 0.13), k, INK, 2, 4); rect(cx, -30, -214, 60, 9, (0.45, 0.12, 0.14), k); rect(cx, -50, -204, 100, 9, (0.10, 0.10, 0.13), k, INK, 2, 4); cx.restore()

# ---------- сгради ----------
def school(cx, t):
    rect(cx, -330, -210, 660, 230, (0.96, 0.86, 0.62), 1, INK, 3); poly(cx, [(-356, -206), (-300, -276), (300, -276), (356, -206)], BRICK, 1, INK, 3)
    rect(cx, -92, -262, 184, 282, (0.98, 0.92, 0.74), 1, INK, 3); poly(cx, [(-110, -258), (0, -330), (110, -258)], BRICK, 1, INK, 3)
    for x in (-290, -210, -140, 100, 170, 250):
        for y in (-180, -86): rect(cx, x - 8, y, 50, 62, (0.60, 0.76, 0.88), 1, INK, 2.5); line(cx, [(x + 17, y), (x + 17, y + 62)], INK, 1, 2)
    rect(cx, -78, -232, 156, 38, WHITE, 1, INK, 2, 6); text(cx, "УЧИЛИЩЕ", 0, -204, 25, INK, 1, "c")
    rect(cx, -50, -120, 100, 140, WOOD, 1, INK, 3); line(cx, [(0, -120), (0, 20)], INK, 1, 3)
    for x in (-9, 9): circ(cx, x, -46, 4.5, GOLD, 1, INK, 1.5)
    pv.flagpole(cx, 0, -420, -326, 1); pv.flag(cx, 3, -416, 96, 60, "bg", 1, t)
    rect(cx, -400, 20, 800, 10, (0.55, 0.50, 0.42))
def theatre(cx):
    B = (0.80, 0.34, 0.26); C = (0.98, 0.95, 0.88)
    rect(cx, -310, -210, 620, 220, B, 1, INK, 3)
    for sg in (-1, 1):
        rect(cx, sg * 250 - 62, -272, 124, 282, B, 1, INK, 3); rect(cx, sg * 250 - 68, -286, 136, 18, C, 1, INK, 2.5)
        poly(cx, [(sg * 250 - 50, -286), (sg * 250 - 34, -330), (sg * 250 + 34, -330), (sg * 250 + 50, -286)], (0.35, 0.50, 0.44), 1, INK, 2.5)
        pv.star(cx, sg * 250, -346, 15, GOLD, 1)
        for y in (-240, -130): cx.new_path(); cx.arc(sg * 250, y + 26, 22, math.pi, TAU); cx.line_to(sg * 250 + 22, y + 76); cx.line_to(sg * 250 - 22, y + 76); cx.close_path(); fillp(cx, (1.0, 0.86, 0.50), 1, INK, 2.5)
    rect(cx, -180, -196, 360, 206, (0.42, 0.16, 0.14), 1, INK, 2.5)
    for x in (-105, 0, 105): cx.new_path(); cx.arc(x, -60, 28, math.pi, TAU); cx.line_to(x + 28, 10); cx.line_to(x - 28, 10); cx.close_path(); fillp(cx, (1.0, 0.86, 0.50), 1, INK, 2.5)
    for i in range(6): x = -165 + i * 66; rect(cx, x - 10, -186, 20, 190, C, 1, INK, 2); rect(cx, x - 15, -194, 30, 10, C, 1, INK, 2); rect(cx, x - 15, -2, 30, 12, C, 1, INK, 2)
    rect(cx, -192, -214, 384, 22, C, 1, INK, 2.5); poly(cx, [(-200, -214), (0, -300), (200, -214)], (0.92, 0.80, 0.52), 1, INK, 3)
    circ(cx, 0, -242, 17, GOLD, 1, INK, 2)
    for sg in (-1, 1):
        for i in range(3): circ(cx, sg * (38 + i * 34), -232 + i * 3, 9 - i, GOLD, 1, INK, 1.5)
    for i in range(3): rect(cx, -205 - i * 14, 10 + i * 10, 410 + i * 28, 10, (0.86, 0.82, 0.74), 1, INK, 1.5)
def eiffel(cx, col=(0.38, 0.30, 0.24)):
    cx.new_path(); cx.move_to(-92, 0); cx.curve_to(-46, -90, -22, -190, -7, -330); cx.line_to(7, -330); cx.curve_to(22, -190, 46, -90, 92, 0); cx.line_to(56, 0); cx.curve_to(44, -58, -44, -58, -56, 0); cx.close_path(); fillp(cx, col, 1, INK, 2.5)
    for y, w in ((-72, 56), (-165, 31)): rect(cx, -w, y - 6, 2 * w, 13, mix(col, WHITE, 0.25), 1, INK, 2)
    for a, b, wa, wb in ((-80, -158, 44, 26), (-172, -245, 22, 12), (-250, -318, 11, 5)):
        line(cx, [(-wa * .6, a), (wb * .6, b)], mix(col, WHITE, .35), 1, 2.5); line(cx, [(wa * .6, a), (-wb * .6, b)], mix(col, WHITE, .35), 1, 2.5)
    rect(cx, -2, -356, 4, 28, INK)
def tarnovo(cx, night=False, wide=1.0):
    """хълмът Царевец с крепостните стени (руини, без днешната кула) и къщите над Янтра"""
    hill = (0.16, 0.24, 0.30) if night else (0.52, 0.68, 0.42); wall = (0.40, 0.40, 0.48) if night else STONE; win = (1.0, 0.85, 0.45)
    cx.new_path(); cx.move_to(-230 * wide, 0); cx.curve_to(-170 * wide, -90, -120, -168, -10, -170); cx.curve_to(90, -172, 170 * wide, -80, 235 * wide, 0); cx.close_path(); fillp(cx, hill, 1, INK, 2.5)
    def seg(x0, y0, x1, y1, h):
        n = max(2, int(abs(x1 - x0) / 15)); poly(cx, [(x0, y0), (x0, y0 - h), (x1, y1 - h), (x1, y1)], wall, 1, INK, 2)
        for i in range(n): x = lerp(x0, x1, (i + 0.2) / n); y = lerp(y0, y1, (i + .2) / n) - h; rect(cx, x, y - 8, (x1 - x0) / n * 0.55, 9, wall, 1, INK, 1.5)
    seg(-122, -112, -40, -152, 34); seg(-40, -152, 58, -158, 34); seg(58, -158, 128, -104, 34)
    for x, y, h in ((-126, -106, 66), (54, -148, 76)): rect(cx, x - 17, y - h, 36, h, wall, 1, INK, 2); [rect(cx, x - 17 + i * 14, y - h - 9, 9, 10, wall, 1, INK, 1.5) for i in range(3)]; rect(cx, x - 3, y - h + 22, 8, 18, INK)
    r = random.Random(4)
    for i in range(11):
        x = -205 + i * 38; y = -14 - 34 * math.sin(i * 0.3 + .2) + (8 if i % 2 else -6); w = 32; h = 27
        rect(cx, x, y - h, w, h, (0.30, 0.31, 0.42) if night else (0.97, 0.94, 0.87), 1, INK, 1.8); poly(cx, [(x - 5, y - h), (x + w / 2, y - h - 17), (x + w + 5, y - h)], mix(BRICK, NIGHT, .5) if night else BRICK, 1, INK, 1.8)
        for dx in (6, 19): rect(cx, x + dx, y - h + 8, 7, 9, win if night else (0.45, 0.62, 0.78), 1, INK, 1)

# ---------- влак ----------
def wheel(cx, x, y, r, a, col=(0.62, 0.16, 0.14)):
    circ(cx, x, y, r, (0.16, 0.17, 0.20), 1, INK, 2); circ(cx, x, y, r * 0.78, col)
    for i in range(4): b = a + i * math.pi / 4; line(cx, [(x - r * .74 * math.cos(b), y - r * .74 * math.sin(b)), (x + r * .74 * math.cos(b), y + r * .74 * math.sin(b))], (0.16, 0.17, 0.20), 1, r * .13)
    circ(cx, x, y, r * .2, (0.16, 0.17, 0.20))
def loco(cx, dist=0.0, light=0.0):
    """локомотив, гледа надясно; (0,0) = релсата под средата"""
    G = (0.13, 0.32, 0.25)
    if light > 0:
        g = cairo.LinearGradient(140, 0, 470, 0); g.add_color_stop_rgba(0, 1, .92, .6, .55 * light); g.add_color_stop_rgba(1, 1, .92, .6, 0); cx.new_path(); cx.move_to(136, -92); cx.line_to(470, -140); cx.line_to(470, 0); cx.close_path(); cx.set_source(g); cx.fill()
    rect(cx, -128, -46, 262, 14, (0.62, 0.16, 0.14), 1, INK, 2.5)
    rect(cx, -40, -112, 162, 66, G, 1, INK, 3, 12); 
    for x in (-8, 38, 84): rect(cx, x, -112, 7, 66, GOLD, 1, INK, 1)
    rect(cx, 118, -108, 14, 58, (0.16, 0.17, 0.20), 1, INK, 2.5, 4); circ(cx, 137, -92, 9, (1, .93, .6), 1, INK, 2.5)
    poly(cx, [(82, -112), (76, -160), (108, -160), (102, -112)], (0.16, 0.17, 0.20), 1, INK, 2.5); rect(cx, 70, -168, 44, 11, (0.16, 0.17, 0.20), 1, INK, 2.5, 4)
    cx.new_path(); cx.arc(28, -112, 18, math.pi, TAU); cx.close_path(); fillp(cx, GOLD, 1, INK, 2.5)
    rect(cx, -126, -164, 88, 118, G, 1, INK, 3, 6); rect(cx, -110, -146, 54, 42, (1.0, .88, .55) if light else (.78, .88, .94), 1, INK, 2.5, 5); rect(cx, -138, -174, 112, 13, (0.16, 0.17, 0.20), 1, INK, 2.5, 5)
    poly(cx, [(134, -40), (164, -4), (134, -4)], (0.62, 0.16, 0.14), 1, INK, 2.5)
    a = dist / 28
    for x in (-86, -24): wheel(cx, x, -28, 28, a)
    for x in (52, 98): wheel(cx, x, -19, 19, dist / 19)
    px, py = 15 * math.cos(a), 15 * math.sin(a); line(cx, [(-86 + px, -28 + py), (-24 + px, -28 + py)], (0.75, 0.77, 0.82), 1, 7)
def wagon(cx, dist=0.0, col=(0.16, 0.22, 0.42), light=False, royal=False):
    rect(cx, -132, -140, 264, 100, col, 1, INK, 3, 8); rect(cx, -140, -152, 280, 15, (0.30, 0.31, 0.36), 1, INK, 2.5, 7); rect(cx, -132, -70, 264, 7, GOLD)
    for i in range(5): rect(cx, -114 + i * 48, -124, 36, 40, (1.0, .88, .55) if light else (.78, .88, .94), 1, INK, 2.5, 4)
    if royal: cx.save(); cx.translate(0, -54); cx.scale(.26, .26); crown(cx); cx.restore()
    line(cx, [(-150, -30), (-132, -30)], INK, 1, 6)
    for x in (-88, -46, 46, 88): wheel(cx, x, -18, 18, dist / 18, (0.45, 0.47, 0.52))
def smoke(cx, x, y, t, k, night=False, sp=1.0):
    """пара от комина (спрямо света; x,y = коминът)"""
    if k <= 0: return
    c = (0.62, 0.66, 0.78) if night else (0.93, 0.93, 0.95)
    for i in range(8):
        f = ((t * 0.55 + i / 8) % 1); circ(cx, x - f * 170 * sp, y - f * 95 - 6 * math.sin(i * 2), 9 + 27 * f, c, k * 0.85 * (1 - f) * min(1, f * 6))
def rails(cx, x0, x1, y):
    for x in range(int(x0), int(x1), 34): rect(cx, x, y + 4, 20, 9, WOOD, 1, INK, 1.2)
    rect(cx, x0, y, x1 - x0, 6, STEEL); line(cx, [(x0, y), (x1, y)], INK, 1, 1.5)

# ---------- масата ----------
def plate(cx, x, y): cx.save(); cx.translate(x, y); cx.scale(1, .32); circ(cx, 0, 0, 40, WHITE, 1, INK, 2); circ(cx, 0, 0, 27, (0.93, 0.93, 0.95)); cx.restore()
def candles(cx, x, y, t):
    rect(cx, x - 5, y - 58, 10, 58, GOLD, 1, INK, 2); line(cx, [(x - 34, y - 48), (x - 34, y - 40), (x + 34, y - 40), (x + 34, y - 48)], INK, 1, 8); line(cx, [(x - 34, y - 48), (x - 34, y - 40), (x + 34, y - 40), (x + 34, y - 48)], GOLD, 1, 5); rect(cx, x - 20, y - 6, 40, 8, GOLD, 1, INK, 2, 3)
    for i, dx in enumerate((-34, 0, 34)): flame(cx, x + dx, y - (48 if dx else 58), t + i, 1.0)
def flame(cx, x, y, t, s=1.0, wax=30):
    rect(cx, x - 5 * s, y - wax * s, 10 * s, wax * s, (0.98, 0.95, 0.86), 1, INK, 1.5); h = 1 + 0.10 * math.sin(t * 5.3) + 0.06 * math.sin(t * 11)
    glow(cx, x, y - (wax + 12) * s, 46 * s, (1, .80, .35), .45)
    cx.save(); cx.translate(x, y - wax * s); cx.scale(s, s * h); cx.new_path(); cx.move_to(0, -26); cx.curve_to(10, -12, 9, 0, 0, 0); cx.curve_to(-9, 0, -10, -12, 0, -26); cx.close_path(); fillp(cx, (1.0, .72, .18), 1, (0.90, .45, .10), 1.5); cx.restore()
def chair(cx, x, y, k=1, dash=False):
    if dash:
        cx.new_path(); rrect(cx, x - 52, y - 190, 104, 190, 18); cx.set_source_rgba(*GOLD, .22 * k); cx.fill_preserve(); cx.set_source_rgba(*(0.85, 0.55, 0.0), k); cx.set_line_width(5); cx.set_dash([14, 9]); cx.stroke(); cx.set_dash([])
    else: rect(cx, x - 52, y - 190, 104, 190, (0.52, 0.18, 0.18), k, INK, 3, 18); rect(cx, x - 38, y - 174, 76, 150, (0.68, 0.28, 0.26), k, None, 0, 12)

# ---------- пейзажи ----------
def nightsky(cx, y1=560, x0=0, w=W, seed=3):
    vgrad(cx, 106, y1, (0.05, 0.07, 0.18), (0.24, 0.26, 0.46), x0, w); r = random.Random(seed)
    for _ in range(int(w / 22)): circ(cx, x0 + r.random() * w, 112 + r.random() * (y1 - 260), .8 + 1.5 * r.random(), WHITE, .35 + .5 * r.random())
def dayhill(cx):
    vgrad(cx, 106, 560, (0.60, 0.80, 0.96), (0.93, 0.96, 0.98))
def bustle(cx, x, y, s, i, k=1, cheer=0.0, back_=False):
    st = CROWD[i % 4]; a = {"r": dict(hand=(62, -205))} if cheer > 0 and i % 2 == 0 else ({"l": dict(hand=(-60, -200))} if cheer > 0 else None)
    art.person(cx, x, y - 6 * abs(math.sin(cheer * 5 + i)) * (1 if cheer > 0 else 0), s, k, st, "open" if cheer > 0 else "smile", legs=False, arms=a, look=(3 if i % 2 else 2, -3))

# ---------- бавно движение, за да не застива кадърът ----------
def cloud(cx, x, y, s=1.0, k=.9, col=WHITE):
    cx.push_group()
    for dx, dy, r in ((-34, 4, 20), (-8, -8, 28), (24, 0, 23), (44, 8, 15)): circ(cx, x + dx * s, y + dy * s, r * s, col)
    rect(cx, x - 44 * s, y + 4 * s, 92 * s, 19 * s, col, 1, None, 0, 9 * s); cx.pop_group_to_source(); cx.paint_with_alpha(k)
def clouds(cx, t, x0, x1, items, k=.9, col=WHITE):
    """items = [(начало 0..1, y, мащаб, px/s)]"""
    w = x1 - x0 + 160
    for f, y, s, v in items: cloud(cx, x0 - 80 + (f * w + t * v) % w, y, s, k, col)
def boat(cx, x, y, t, s=1.0, flip=False):
    cx.save(); cx.translate(x, y + 2 * math.sin(t * 1.5)); cx.scale(-s if flip else s, s)
    poly(cx, [(-26, 0), (28, 0), (18, 12), (-19, 12)], WOOD, 1, INK, 2); line(cx, [(0, 0), (0, -38)], INK, 1, 2.5); poly(cx, [(3, -37), (3, -5), (24, -5)], WHITE, 1, INK, 2); poly(cx, [(-3, -32), (-3, -5), (-19, -5)], WHITE, 1, INK, 2); cx.restore()

# ---------- v2: императорът, лента с години ----------
def franz(cx, x, y, s, k, arms=None, flip=False, look=(0, 0)):
    if k <= 0: return
    st = dict(hair=(.93, .93, .93), shirt=(.62, .72, .86), pants=(.62, .16, .18), kind="dad"); art.person(cx, x, y, s, k, st, "smile", arms=arms, flip=flip, look=look)
    cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s)
    circ(cx, 0, -196, 29, SKIN, k)
    for sg in (-1, 1): cx.new_path(); cx.move_to(sg * 41, -186); cx.curve_to(sg * 52, -160, sg * 40, -128, sg * 14, -132); cx.curve_to(sg * 22, -146, sg * 26, -160, sg * 30, -180); cx.close_path(); fillp(cx, (.93, .93, .93), k, INK, 2)
    for sx in (-1, 1): rect(cx, sx * 35 - 17, -130, 34, 12, GOLD, k, INK, 1.5, 4)
    line(cx, [(24, -122), (-26, -30)], RED, k, 11); line(cx, [(24, -122), (-26, -30)], WHITE, k, 4); pv.star(cx, -20, -76, 11, GOLD, k); cx.restore(); facial(cx, x, y, s, k, (.93, .93, .93), False, flip)
YEARS = ["1878", "1907", "1908", "1909"]
def yearline(cx, pos, k=1.0, x0=650, x1=1190, y=36):
    if k <= 0: return
    X = lambda p: x0 + (x1 - x0) * p / 3
    line(cx, [(X(0), y), (X(3), y)], LINE, k, 6); line(cx, [(X(0), y), (X(pos), y)], ACCENT, k, 6)
    for i, s in enumerate(YEARS):
        on = pos >= i - .02; near = max(0, 1 - 2.2 * abs(pos - i)) if pos >= i - .5 else 0; circ(cx, X(i), y, 8, ACCENT if on else LINE, k, WHITE, 2.5); text(cx, s, X(i), y + 31, 18 + 5 * near, INK if on else (.68, .69, .73), k, "c")
    circ(cx, X(pos), y, 12, GOLD, k, INK, 3)
