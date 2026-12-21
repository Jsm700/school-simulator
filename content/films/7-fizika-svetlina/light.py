# Рисунки за „Светлина“ (v2, стандарт ТЕМПО). Всяка функция рисува с непрозрачност k; нищо не мърда само (без трептене).
import math
from engine import *

SUNC = (0.98, 0.72, 0.15); GLOW = (1.0, 0.86, 0.35); BEAM = (1.0, 0.80, 0.20)
SPACE = (0.07, 0.09, 0.18); MOONC = (0.84, 0.84, 0.80); MOOND = (0.30, 0.31, 0.36)
HOT = (0.88, 0.32, 0.12); COLD = (0.22, 0.52, 0.90); LASER = (0.95, 0.15, 0.20)
SEA = (0.24, 0.50, 0.86); LAND = (0.30, 0.66, 0.36); WOOD = (0.62, 0.42, 0.26)
TAU = 2 * math.pi

def pop(k):
    """мащаб при влизане: 0.6 → 1.06 → 1"""
    if k >= 1: return 1.0
    e = ease(k); return 0.6 + 0.46 * e - 0.06 * max(0, (e - 0.8) / 0.2)

def put(cx, x, y, k, fn, *a, sc=1.0, **kw):
    """рисува fn(cx, k, ...) с начало (x, y) и „изскачане“ при влизане"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); s = pop(k) * sc; cx.scale(s, s); fn(cx, min(1, k * 1.5), *a, **kw); cx.restore()

def circ(cx, x, y, r, col, k, out=None, lw=3):
    cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.set_source_rgba(*col, k)
    if out: cx.fill_preserve(); cx.set_source_rgba(*out, k); cx.set_line_width(lw); cx.stroke()
    else: cx.fill()

def glow(cx, x, y, r, col, k, n=5, a=0.07):
    for i in range(n, 0, -1): circ(cx, x, y, r * (1 + 0.22 * i), col, a * k)

def tag(cx, s, x, y, k, col=INK, size=26, bg=True):
    """ключова дума върху бяла плочка"""
    if k <= 0: return
    w = text_w(cx, s, size)
    if bg:
        cx.new_path(); rrect(cx, x - w / 2 - 12, y - size * 0.95, w + 24, size * 1.35, 10); cx.set_source_rgba(1, 1, 1, 0.92 * k); cx.fill()
    text(cx, s, x, y, size, col, k, "c")

def ray(cx, x0, y0, x1, y1, f, k, col=BEAM, lw=5, head=True, glow_=True):
    """лъч, който се изтегля от (x0,y0) до (x1,y1) според f 0..1"""
    if k <= 0 or f <= 0: return
    f = min(1, f); xe, ye = lerp(x0, x1, f), lerp(y0, y1, f)
    cx.set_line_cap(1)
    if glow_:
        cx.new_path(); cx.move_to(x0, y0); cx.line_to(xe, ye); cx.set_source_rgba(*col, 0.22 * k); cx.set_line_width(lw * 3.2); cx.stroke()
    cx.new_path(); cx.move_to(x0, y0); cx.line_to(xe, ye); cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.stroke()
    if head:
        a = math.atan2(y1 - y0, x1 - x0); L = 6 + lw * 2.6
        cx.new_path(); cx.move_to(xe + 4 * math.cos(a), ye + 4 * math.sin(a))
        cx.line_to(xe - L * math.cos(a - 0.45), ye - L * math.sin(a - 0.45)); cx.line_to(xe - L * math.cos(a + 0.45), ye - L * math.sin(a + 0.45))
        cx.close_path(); cx.set_source_rgba(*col, k); cx.fill()

def cross(cx, x, y, r, k, col=BAD, lw=9):
    if k <= 0: return
    e = ease(k); cx.set_line_cap(1); cx.set_source_rgba(*col, min(1, 2 * k)); cx.set_line_width(lw)
    cx.new_path(); cx.move_to(x - r, y - r); cx.line_to(x - r + 2 * r * min(1, e * 2), y - r + 2 * r * min(1, e * 2)); cx.stroke()
    if e > 0.5:
        g = (e - 0.5) * 2; cx.new_path(); cx.move_to(x + r, y - r); cx.line_to(x + r - 2 * r * g, y - r + 2 * r * g); cx.stroke()

def tick(cx, x, y, r, k, col=OK, lw=9):
    if k <= 0: return
    e = ease(k); cx.set_line_cap(1); cx.set_line_join(1); cx.set_source_rgba(*col, min(1, 2 * k)); cx.set_line_width(lw)
    p = [(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)]
    cx.new_path(); cx.move_to(*p[0])
    if e < 0.4: g = e / 0.4; cx.line_to(lerp(p[0][0], p[1][0], g), lerp(p[0][1], p[1][1], g))
    else:
        g = (e - 0.4) / 0.6; cx.line_to(*p[1]); cx.line_to(lerp(p[1][0], p[2][0], g), lerp(p[1][1], p[2][1], g))
    cx.stroke()

# ---------- небесни тела ----------
def sun(cx, k, r=50):
    glow(cx, 0, 0, r, SUNC, k, 6, 0.06)
    cx.set_line_cap(1); cx.set_line_width(max(3, r * 0.09)); cx.set_source_rgba(*SUNC, k)
    for i in range(12):
        a = i * TAU / 12; cx.new_path(); cx.move_to((r + 8) * math.cos(a), (r + 8) * math.sin(a)); cx.line_to((r + r * 0.45) * math.cos(a), (r + r * 0.45) * math.sin(a)); cx.stroke()
    circ(cx, 0, 0, r, SUNC, k, (0.85, 0.50, 0.05), 3)
    circ(cx, -r * 0.3, -r * 0.3, r * 0.35, (1, 0.9, 0.5), 0.6 * k)

def star(cx, k, r=36, col=(1.0, 0.92, 0.45)):
    glow(cx, 0, 0, r * 0.6, col, k, 4, 0.08)
    cx.new_path()
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.42
        cx.line_to(rr * math.cos(a), rr * math.sin(a))
    cx.close_path(); cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(0.85, 0.6, 0.1, k); cx.set_line_width(2.5); cx.stroke()

def moon(cx, k, r=50, lit=1.0, side=-1, craters=True):
    """lit 0 — тъмна, 1 — осветена половина откъм side (-1 = лявата)"""
    circ(cx, 0, 0, r, mix(MOOND, (0.42, 0.43, 0.48), lit * 0.5), k)
    if lit > 0:
        if lit >= 0.999: glow(cx, 0, 0, r, (1, 1, 0.9), k * 0.6, 3, 0.07)
        cx.save(); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.clip()
        cx.new_path(); cx.rectangle(-r if side < 0 else 0, -r, r, 2 * r); cx.set_source_rgba(*MOONC, k * lit); cx.fill()
        cx.restore()
    if craters:
        for cxr, cyr, rr in ((-0.35, -0.25, 0.18), (0.3, 0.3, 0.14), (-0.1, 0.45, 0.1), (0.25, -0.4, 0.09)):
            circ(cx, cxr * r, cyr * r, rr * r, (0, 0, 0), 0.10 * k)
    cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()

def phase(cx, k, r, f):
    """фаза на Луната: f = 0.25 сърп, 0.5 половина, 1 пълна (осветена отдясно)"""
    circ(cx, 0, 0, r, MOOND, k)
    cx.new_path(); cx.arc(0, 0, r, -math.pi / 2, math.pi / 2); cx.close_path(); cx.set_source_rgba(*MOONC, k); cx.fill()
    w = r * abs(1 - 2 * f)
    if w > 0.5:
        cx.save(); cx.scale(w / r, 1); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.restore()
        cx.set_source_rgba(*(MOOND if f < 0.5 else MOONC), k); cx.fill()
    cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()

def planet(cx, k, r, col, stripes=False):
    circ(cx, 0, 0, r, col, k)
    if stripes:
        cx.save(); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.clip()
        for i, yy in enumerate((-0.55, -0.2, 0.15, 0.5)):
            cx.new_path(); cx.rectangle(-r, yy * r, 2 * r, r * 0.16); cx.set_source_rgba(0.62, 0.40, 0.25, 0.6 * k); cx.fill()
        cx.restore()
    cx.save(); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.clip()
    cx.new_path(); cx.rectangle(0, -r, r, 2 * r); cx.set_source_rgba(*SPACE, 0.72 * k); cx.fill(); cx.restore()
    cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()

def earth(cx, k, r=60):
    circ(cx, 0, 0, r, SEA, k)
    cx.save(); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.clip(); cx.set_source_rgba(*LAND, k)
    for pts in (((-0.7, -0.5), (-0.2, -0.75), (0.05, -0.35), (-0.25, 0.05), (-0.6, -0.05)),
                ((0.2, -0.1), (0.65, -0.3), (0.85, 0.2), (0.45, 0.65), (0.15, 0.35)),
                ((-0.55, 0.35), (-0.25, 0.4), (-0.35, 0.8), (-0.7, 0.65))):
        cx.new_path(); cx.move_to(pts[0][0] * r, pts[0][1] * r)
        for i in range(1, len(pts) + 1):
            p0, p1 = pts[i - 1], pts[i % len(pts)]
            cx.curve_to(p0[0] * r + 0.1 * r, p0[1] * r, p1[0] * r - 0.1 * r, p1[1] * r, p1[0] * r, p1[1] * r)
        cx.fill()
    circ(cx, -0.35 * r, -0.4 * r, 0.3 * r, (1, 1, 1), 0.15 * k)
    cx.restore()
    cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(2.5); cx.stroke()

def space_panel(cx, x, y, w, h, k, seed=3):
    """тъмно поле със звезди (звездите не трептят)"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y, w, h, 18); cx.set_source_rgba(*SPACE, k); cx.fill()
    import random; rnd = random.Random(seed)
    for _ in range(int(w * h / 4000)):
        circ(cx, x + 8 + rnd.random() * (w - 16), y + 8 + rnd.random() * (h - 16), rnd.choice((1, 1.4, 2)), (1, 1, 1), (0.35 + 0.5 * rnd.random()) * k)

# ---------- източници ----------
def candle(cx, k, h=110, rays=0.0):
    """свещ, основата в (0,0); rays — лъчи във всички посоки"""
    w = h * 0.32
    if rays > 0:
        for i in range(16):
            a = i * TAU / 16; ray(cx, 0, -h - 22, 0 + (h * 0.9) * math.cos(a), -h - 22 + (h * 0.9) * math.sin(a), rays, k, BEAM, 3, True, False)
    cx.new_path(); rrect(cx, -w / 2, -h, w, h, 6); cx.set_source_rgba(0.97, 0.94, 0.86, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.move_to(-w / 2, -h + 14); cx.curve_to(-w / 4, -h + 26, -w / 6, -h + 6, -w / 6, -h); cx.line_to(-w / 2, -h); cx.close_path(); cx.set_source_rgba(0.9, 0.86, 0.76, k); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.new_path(); cx.move_to(0, -h); cx.line_to(0, -h - 10); cx.stroke()
    glow(cx, 0, -h - 26, 18, GLOW, k, 5, 0.09)
    for col, s in (((1.0, 0.62, 0.10), 1.0), ((1.0, 0.92, 0.45), 0.55)):
        cx.new_path(); cx.move_to(0, -h - 6); cx.curve_to(16 * s, -h - 14 * s - 6, 8 * s, -h - 36 * s - 6, 0, -h - 50 * s - 6)
        cx.curve_to(-8 * s, -h - 36 * s - 6, -16 * s, -h - 14 * s - 6, 0, -h - 6); cx.set_source_rgba(*col, k); cx.fill()

def thermo(cx, k, level, col):
    """термометър, основата в (0,0); level 0..1"""
    cx.new_path(); rrect(cx, -12, -150, 24, 140, 12); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(2.5); cx.stroke()
    circ(cx, 0, 0, 20, col, k, INK, 2.5)
    hh = 10 + 125 * level; cx.new_path(); rrect(cx, -6, -hh, 12, hh, 6); cx.set_source_rgba(*col, k); cx.fill()
    for i in range(5): cx.new_path(); cx.rectangle(12, -40 - i * 24, 8, 2.5); cx.set_source_rgba(*INK, 0.5 * k); cx.fill()

def snowflake(cx, k, r=26):
    cx.set_line_cap(1); cx.set_source_rgba(*COLD, k); cx.set_line_width(4)
    for i in range(6):
        a = i * TAU / 6; ca, sa = math.cos(a), math.sin(a)
        cx.new_path(); cx.move_to(0, 0); cx.line_to(r * ca, r * sa); cx.stroke()
        for s in (-1, 1):
            b = a + s * 0.7; cx.new_path(); cx.move_to(0.6 * r * ca, 0.6 * r * sa); cx.line_to(0.6 * r * ca + 0.35 * r * math.cos(b), 0.6 * r * sa + 0.35 * r * math.sin(b)); cx.stroke()

def led(cx, k, s=1.0):
    """светодиод, основата в (0,0)"""
    cx.set_source_rgba(0.55, 0.57, 0.62, k); cx.set_line_width(5 * s)
    for xx, l in ((-12, 60), (12, 48)): cx.new_path(); cx.move_to(xx * s, 0); cx.line_to(xx * s, -l * s); cx.stroke()
    glow(cx, 0, -95 * s, 32 * s, (0.55, 0.85, 1.0), k, 5, 0.09)
    cx.new_path(); cx.move_to(-26 * s, -58 * s); cx.line_to(-26 * s, -95 * s); cx.arc(0, -95 * s, 26 * s, math.pi, 0); cx.line_to(26 * s, -58 * s); cx.close_path()
    cx.set_source_rgba(0.62, 0.88, 1.0, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); rrect(cx, -32 * s, -64 * s, 64 * s, 10 * s, 3); cx.set_source_rgba(0.45, 0.75, 0.95, k); cx.fill()
    circ(cx, -9 * s, -104 * s, 7 * s, (1, 1, 1), 0.8 * k)

def neon(cx, k, word="УЧКО", size=46):
    """неонова табела, център в (0,0)"""
    cx.new_path(); rrect(cx, -110, -50, 220, 90, 14); cx.set_source_rgba(0.12, 0.10, 0.20, k); cx.fill()
    font(cx, size, word); w = cx.text_extents(word)[4]
    for lw, a in ((16, 0.15), (9, 0.3), (4, 1.0)):
        cx.new_path(); cx.move_to(-w / 2, size * 0.35); cx.text_path(word)
        cx.set_source_rgba(1.0, 0.30, 0.65, a * k); cx.set_line_width(lw); cx.set_line_join(1); cx.stroke()
    cx.new_path(); cx.move_to(-w / 2, size * 0.35); cx.text_path(word); cx.set_source_rgba(1, 0.85, 0.95, k); cx.fill()
    cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2);
    for xx in (-70, 70): cx.new_path(); cx.move_to(xx, -50); cx.line_to(xx, -80); cx.stroke()

def laser(cx, k, beam=0.0, L=200, col=LASER):
    """лазерна показалка/апарат, муцуната в (0,0), сочи надясно"""
    cx.new_path(); rrect(cx, -120, -18, 120, 36, 10); cx.set_source_rgba(0.30, 0.32, 0.38, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.rectangle(-14, -12, 14, 24); cx.set_source_rgba(0.6, 0.62, 0.68, k); cx.fill()
    circ(cx, -85, 0, 6, (0.95, 0.3, 0.3), k)
    if beam > 0:
        ray(cx, 2, 0, 2 + L, 0, beam, k, col, 4, False, True)

def question(cx, k, size=70, col=(1, 1, 1)):
    text(cx, "?", 0, size * 0.35, size, col, k, "c")

# ---------- стая (увертюра) ----------
def room(cx, k, light):
    """стаята; light 0 — тъмно, 1 — светло"""
    cx.new_path(); cx.rectangle(0, 106, 1280, 614); cx.set_source_rgba(0.93, 0.89, 0.80, k); cx.fill()
    cx.new_path(); cx.rectangle(0, 600, 1280, 120); cx.set_source_rgba(0.78, 0.62, 0.45, k); cx.fill()
    # прозорец със слънце
    wx, wy, ww, wh = 140, 170, 300, 260
    cx.new_path(); cx.rectangle(wx, wy, ww, wh); cx.set_source_rgba(0.62, 0.84, 0.98, k); cx.fill()
    cx.save(); cx.rectangle(wx, wy, ww, wh); cx.clip(); put(cx, wx + 210, wy + 90, k, sun, 42)
    cx.new_path(); cx.rectangle(wx, wy + 190, ww, 70); cx.set_source_rgba(0.45, 0.72, 0.42, k); cx.fill(); cx.restore()
    cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(10); cx.new_path(); cx.rectangle(wx, wy, ww, wh); cx.stroke()
    cx.new_path(); cx.move_to(wx + ww / 2, wy); cx.line_to(wx + ww / 2, wy + wh); cx.move_to(wx, wy + wh / 2); cx.line_to(wx + ww, wy + wh / 2); cx.set_line_width(7); cx.stroke()
    # пердета
    for sx, x0 in ((1, wx - 40), (-1, wx + ww + 40)):
        cx.new_path(); cx.move_to(x0, wy - 20); cx.line_to(x0 + sx * 60, wy - 20); cx.curve_to(x0 + sx * 40, wy + 120, x0 + sx * 70, wy + 220, x0 + sx * 50, wy + wh + 20)
        cx.line_to(x0, wy + wh + 20); cx.close_path(); cx.set_source_rgba(0.85, 0.40, 0.35, k); cx.fill()
    # светлинни снопове от прозореца
    if light > 0:
        cx.new_path(); cx.move_to(wx + ww, wy + 10); cx.line_to(wx + ww, wy + wh); cx.line_to(900, 720); cx.line_to(1150, 720); cx.close_path()
        cx.set_source_rgba(1, 0.95, 0.6, 0.25 * light * k); cx.fill()
    # легло
    bx, by = 760, 600
    cx.new_path(); rrect(cx, bx - 20, by - 180, 30, 180, 6); cx.set_source_rgba(*WOOD, k); cx.fill()
    cx.new_path(); rrect(cx, bx, by - 90, 460, 70, 10); cx.set_source_rgba(*WOOD, k); cx.fill()
    cx.new_path(); rrect(cx, bx + 10, by - 120, 440, 40, 14); cx.set_source_rgba(0.98, 0.98, 1, k); cx.fill()
    cx.new_path(); rrect(cx, bx + 120, by - 130, 330, 52, 16); cx.set_source_rgba(0.30, 0.55, 0.85, k); cx.fill()
    cx.new_path(); rrect(cx, bx + 20, by - 150, 90, 40, 16); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.3 * k); cx.set_line_width(2); cx.stroke()
    # бюро с глобус
    cx.new_path(); cx.rectangle(480, 470, 220, 18); cx.set_source_rgba(*WOOD, k); cx.fill()
    for xx in (490, 680): cx.new_path(); cx.rectangle(xx, 488, 12, 112); cx.fill()
    cx.set_source_rgba(0.4, 0.4, 0.45, k); cx.set_line_width(4); cx.new_path(); cx.move_to(560, 470); cx.line_to(560, 455); cx.stroke()
    put(cx, 560, 420, k, earth, 34)
    cx.new_path(); rrect(cx, 610, 430, 60, 40, 4); cx.set_source_rgba(0.85, 0.30, 0.30, k); cx.fill()
    cx.new_path(); rrect(cx, 615, 412, 50, 18, 4); cx.set_source_rgba(0.30, 0.60, 0.40, k); cx.fill()
    # котка на килима
    cat(cx, 420, 640, k)
    # тъмнината
    d = 1 - light
    if d > 0: cx.new_path(); cx.rectangle(0, 106, 1280, 614); cx.set_source_rgba(0.04, 0.05, 0.12, 0.88 * d * k); cx.fill()

def cat(cx, x, y, k):
    c = (0.95, 0.62, 0.25)
    cx.save(); cx.translate(x, y)
    cx.new_path(); cx.save(); cx.scale(1.6, 1); cx.arc(0, -22, 30, 0, TAU); cx.restore(); cx.set_source_rgba(*c, k); cx.fill()
    circ(cx, 48, -50, 24, c, k)
    for sx in (36, 58):
        cx.new_path(); cx.move_to(sx - 9, -66); cx.line_to(sx, -84); cx.line_to(sx + 9, -66); cx.close_path(); cx.set_source_rgba(*c, k); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(2.5)
    for ex in (40, 56): cx.new_path(); cx.arc(ex, -52, 3.5, math.pi * 1.1, math.pi * 1.9); cx.stroke()
    cx.new_path(); cx.move_to(-45, -18); cx.curve_to(-85, -10, -85, -60, -60, -62); cx.set_source_rgba(*c, k); cx.set_line_width(10); cx.set_line_cap(1); cx.stroke()
    cx.restore()

# ---------- среди ----------
def block(cx, k, kind, w=230, h=120):
    """блок от въздух / вода / стъкло, център в (0,0)"""
    col = {"air": (0.80, 0.92, 1.0), "water": (0.35, 0.62, 0.92), "glass": (0.70, 0.92, 0.90)}[kind]
    a = {"air": 0.45, "water": 0.55, "glass": 0.6}[kind]
    cx.new_path(); rrect(cx, -w / 2, -h / 2, w, h, 12); cx.set_source_rgba(*col, a * k); cx.fill_preserve()
    cx.set_source_rgba(*mix(col, INK, 0.45), k); cx.set_line_width(3); cx.stroke()
    cx.save(); cx.new_path(); rrect(cx, -w / 2, -h / 2, w, h, 12); cx.clip()
    if kind == "water":
        cx.set_source_rgba(1, 1, 1, 0.6 * k); cx.set_line_width(3)
        for yy in (-30, 0, 30):
            cx.new_path(); cx.move_to(-w / 2, yy)
            for i in range(8): cx.curve_to(-w / 2 + i * w / 8 + w / 32, yy - 6, -w / 2 + i * w / 8 + 3 * w / 32, yy + 6, -w / 2 + (i + 1) * w / 8, yy)
            cx.stroke()
    elif kind == "glass":
        cx.set_source_rgba(1, 1, 1, 0.75 * k)
        for xx in (-w / 2 + 20, -w / 2 + 50): cx.new_path(); cx.move_to(xx, h / 2); cx.line_to(xx + 40, -h / 2); cx.line_to(xx + 52, -h / 2); cx.line_to(xx + 12, h / 2); cx.close_path(); cx.fill()
    else:
        cx.set_source_rgba(1, 1, 1, 0.9 * k); cx.set_line_width(3); cx.set_line_cap(1)
        for xx, yy in ((-60, -25), (10, 20), (60, -20)):
            cx.new_path(); cx.move_to(xx - 30, yy); cx.curve_to(xx, yy - 14, xx + 20, yy + 10, xx + 34, yy - 6); cx.stroke()
    cx.restore()

def jar(cx, k, waves=0.0, stop=0.0):
    """стъклен буркан с камбана (вакуум); waves — вълните излизат и спират в стъклото"""
    cx.new_path(); cx.move_to(-80, 70); cx.line_to(-80, -30); cx.curve_to(-80, -90, 80, -90, 80, -30); cx.line_to(80, 70); cx.close_path()
    cx.set_source_rgba(0.85, 0.95, 1.0, 0.45 * k); cx.fill_preserve(); cx.set_source_rgba(0.35, 0.55, 0.70, k); cx.set_line_width(3.5); cx.stroke()
    cx.new_path(); rrect(cx, -100, 70, 200, 16, 5); cx.set_source_rgba(0.35, 0.36, 0.42, k); cx.fill()
    # камбана
    cx.new_path(); cx.move_to(-28, 20); cx.curve_to(-26, -30, 26, -30, 28, 20); cx.close_path(); cx.set_source_rgba(0.95, 0.75, 0.20, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(2.5); cx.stroke()
    circ(cx, 0, 26, 7, (0.80, 0.55, 0.10), k)
    cx.set_source_rgba(*INK, 0.6 * k); cx.new_path(); cx.move_to(0, -24); cx.line_to(0, -55); cx.stroke()
    if waves > 0:
        for i in range(3):
            r = 38 + i * 12 * min(1, waves * 3 - i * 0.5) if waves * 3 > i * 0.5 else 0
            if r <= 0: continue
            for s in (-1, 1):
                cx.new_path(); cx.arc(0, 0, r, (-0.5 if s > 0 else math.pi - 0.5) + (0.0), (0.5 if s > 0 else math.pi + 0.5))
                cx.set_source_rgba(*VIOLET, k * 0.8); cx.set_line_width(4); cx.stroke()

# ---------- сянка ----------
def flashlight(cx, k):
    """фенерче, муцуната в (0,0), сочи надясно"""
    cx.new_path(); rrect(cx, -130, -16, 90, 32, 8); cx.set_source_rgba(0.20, 0.45, 0.80, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.move_to(-40, -16); cx.line_to(0, -30); cx.line_to(0, 30); cx.line_to(-40, 16); cx.close_path(); cx.set_source_rgba(0.25, 0.50, 0.85, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    cx.new_path(); cx.rectangle(-4, -30, 6, 60); cx.set_source_rgba(1, 0.95, 0.6, k); cx.fill()

def ball(cx, k, r=44):
    circ(cx, 0, 0, r, (0.90, 0.30, 0.25), k, INK, 2.5)
    cx.save(); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.clip()
    cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(6); cx.new_path(); cx.arc(-r * 1.4, 0, r * 1.2, -0.6, 0.6); cx.stroke(); cx.new_path(); cx.arc(r * 1.4, 0, r * 1.2, math.pi - 0.6, math.pi + 0.6); cx.stroke()
    cx.restore()

# ---------- скорост ----------
def cheetah(cx, k, s=1.0):
    c = (0.95, 0.72, 0.30); cx.save(); cx.scale(s, s)
    cx.set_line_cap(1); cx.set_source_rgba(*c, k); cx.set_line_width(9)
    for x0, x1 in ((-30, -58), (-20, 5), (25, 0), (32, 60)):
        cx.new_path(); cx.move_to(x0, 5); cx.line_to(x1, 32); cx.stroke()
    cx.new_path(); cx.move_to(-45, -8); cx.curve_to(-75, -20, -95, 10, -100, -15); cx.set_line_width(7); cx.stroke()
    cx.new_path(); cx.save(); cx.scale(1.9, 1); cx.arc(0, -5, 26, 0, TAU); cx.restore(); cx.fill()
    circ(cx, 58, -22, 16, c, k)
    cx.new_path(); cx.move_to(50, -36); cx.line_to(54, -46); cx.line_to(60, -36); cx.fill()
    for xx, yy in ((-25, -12), (-5, -18), (15, -10), (-15, 4), (8, 2), (30, -16)): circ(cx, xx, yy, 3.5, (0.35, 0.22, 0.10), k)
    circ(cx, 64, -25, 2.5, INK, k)
    cx.restore()

def car(cx, k, s=1.0):
    cx.save(); cx.scale(s, s)
    cx.new_path(); cx.move_to(-70, 10); cx.line_to(-70, -10); cx.line_to(-40, -14); cx.line_to(-20, -36); cx.line_to(25, -36); cx.line_to(48, -14); cx.line_to(72, -8); cx.line_to(72, 10); cx.close_path()
    cx.set_source_rgba(0.90, 0.25, 0.25, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.move_to(-14, -31); cx.line_to(20, -31); cx.line_to(38, -15); cx.line_to(-30, -15); cx.close_path(); cx.set_source_rgba(0.75, 0.90, 1.0, k); cx.fill()
    for xx in (-40, 42): circ(cx, xx, 12, 15, (0.15, 0.15, 0.18), k); circ(cx, xx, 12, 6, (0.7, 0.7, 0.75), k)
    cx.restore()

def plane(cx, k, s=1.0):
    cx.save(); cx.scale(s, s)
    cx.new_path(); cx.move_to(-10, -6); cx.line_to(-35, -50); cx.line_to(-18, -50); cx.line_to(25, -6); cx.close_path(); cx.set_source_rgba(0.55, 0.62, 0.72, k); cx.fill()
    cx.new_path(); cx.move_to(-80, -10); cx.line_to(-90, -38); cx.line_to(-74, -38); cx.line_to(-58, -10); cx.close_path(); cx.fill()
    cx.new_path(); cx.move_to(-85, -12); cx.curve_to(-40, -18, 40, -18, 70, -8); cx.curve_to(85, -2, 85, 6, 70, 8); cx.curve_to(40, 12, -40, 10, -85, 4); cx.close_path()
    cx.set_source_rgba(0.94, 0.95, 0.98, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    for i in range(6): circ(cx, -40 + i * 16, -4, 3.2, (0.3, 0.55, 0.85), k)
    cx.new_path(); cx.move_to(0, 4); cx.line_to(-30, 40); cx.line_to(-14, 40); cx.line_to(25, 4); cx.close_path(); cx.set_source_rgba(0.55, 0.62, 0.72, k); cx.fill()
    cx.restore()

def rocket(cx, k, s=1.0):
    cx.save(); cx.scale(s, s)
    for sy in (-1, 1):
        cx.new_path(); cx.move_to(-40, 8 * sy); cx.line_to(-60, 30 * sy); cx.line_to(-30, 14 * sy); cx.close_path(); cx.set_source_rgba(0.85, 0.25, 0.25, k); cx.fill()
    cx.new_path(); cx.move_to(-55, -16); cx.line_to(30, -16); cx.curve_to(60, -16, 75, -4, 80, 0); cx.curve_to(75, 4, 60, 16, 30, 16); cx.line_to(-55, 16); cx.close_path()
    cx.set_source_rgba(0.95, 0.95, 0.97, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    circ(cx, 20, 0, 8, (0.35, 0.65, 0.95), k, INK, 2)
    cx.new_path(); cx.move_to(-56, -10); cx.line_to(-90, 0); cx.line_to(-56, 10); cx.close_path(); cx.set_source_rgba(1.0, 0.60, 0.15, k); cx.fill()
    cx.restore()

def diamond(cx, k, s=1.0):
    cx.save(); cx.scale(s, s)
    top = [(-34, -12), (-20, -28), (20, -28), (34, -12)]
    cx.new_path(); cx.move_to(*top[0]); [cx.line_to(*p) for p in top[1:]]; cx.line_to(0, 34); cx.close_path()
    cx.set_source_rgba(0.75, 0.92, 1.0, k); cx.fill_preserve(); cx.set_source_rgba(0.20, 0.45, 0.70, k); cx.set_line_width(2.5); cx.set_line_join(1); cx.stroke()
    cx.new_path(); cx.move_to(-34, -12); cx.line_to(34, -12); cx.move_to(-20, -28); cx.line_to(-10, -12); cx.line_to(0, 34); cx.line_to(10, -12); cx.line_to(20, -28)
    cx.move_to(-10, -12); cx.line_to(0, -28); cx.line_to(10, -12); cx.stroke()
    cx.new_path(); cx.move_to(-28, -14); cx.line_to(-18, -26); cx.line_to(-12, -14); cx.close_path(); cx.set_source_rgba(1, 1, 1, 0.8 * k); cx.fill()
    cx.restore()

def drop(cx, k, s=1.0):
    cx.save(); cx.scale(s, s)
    cx.new_path(); cx.move_to(0, -32); cx.curve_to(10, -14, 24, 0, 24, 12); cx.arc(0, 12, 24, 0, math.pi); cx.curve_to(-24, 0, -10, -14, 0, -32); cx.close_path()
    cx.set_source_rgba(*SEA, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(2.5); cx.stroke()
    circ(cx, -8, 10, 5, (1, 1, 1), 0.7 * k); cx.restore()

def wind(cx, k, s=1.0):
    cx.save(); cx.scale(s, s); cx.set_line_cap(1); cx.set_source_rgba(0.45, 0.70, 0.90, k); cx.set_line_width(5)
    for yy, L in ((-14, 40), (0, 30), (14, 44)):
        cx.new_path(); cx.move_to(-30, yy); cx.line_to(-30 + L, yy); cx.arc_negative(-30 + L, yy - 7, 7, math.pi / 2, -math.pi / 2 - 1.2 if yy < 0 else -math.pi / 2); cx.stroke()
    cx.restore()

def pencil(cx, k, s=1.0):
    cx.save(); cx.scale(s, s); cx.rotate(-0.6)
    cx.new_path(); rrect(cx, -50, -10, 80, 20, 3); cx.set_source_rgba(1.0, 0.78, 0.20, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.move_to(30, -10); cx.line_to(52, 0); cx.line_to(30, 10); cx.close_path(); cx.set_source_rgba(0.96, 0.85, 0.65, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    circ(cx, 48, 0, 3.5, INK, k)
    cx.new_path(); rrect(cx, -62, -10, 14, 20, 3); cx.set_source_rgba(0.95, 0.55, 0.60, k); cx.fill()
    cx.restore()

def stopwatch(cx, k, r=34):
    circ(cx, 0, 4, r, (1, 1, 1), k, INK, 4)
    cx.new_path(); rrect(cx, -8, -r - 12, 16, 12, 3); cx.set_source_rgba(*INK, k); cx.fill()
    cx.set_line_cap(1); cx.set_line_width(4); cx.new_path(); cx.move_to(0, 4); cx.line_to(r * 0.5, 4 - r * 0.5); cx.stroke()
    circ(cx, 0, 4, 4, INK, k)

def eyeicon(cx, k, s=1.0):
    cx.save(); cx.scale(s, s)
    cx.new_path(); cx.move_to(-40, 0); cx.curve_to(-20, -28, 20, -28, 40, 0); cx.curve_to(20, 28, -20, 28, -40, 0); cx.close_path()
    cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    circ(cx, 0, 0, 14, (0.30, 0.55, 0.80), k); circ(cx, 0, 0, 6, INK, k); circ(cx, -4, -4, 3, (1, 1, 1), k)
    cx.restore()

# ---------- Луната: грешката и задачата ----------
def notebook(cx, k, w=440, h=300):
    """тетрадка, горе вляво в (0,0)"""
    cx.new_path(); rrect(cx, 6, 8, w, h, 10); cx.set_source_rgba(0, 0, 0, 0.12 * k); cx.fill()
    cx.new_path(); rrect(cx, 0, 0, w, h, 10); cx.set_source_rgba(1, 1, 0.98, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()
    for i in range(1, 9): cx.new_path(); cx.rectangle(14, i * h / 9, w - 28, 1.5); cx.set_source_rgba(0.55, 0.70, 0.90, 0.6 * k); cx.fill()
    cx.new_path(); cx.rectangle(56, 0, 2, h); cx.set_source_rgba(0.9, 0.4, 0.4, 0.7 * k); cx.fill()
    for i in range(6): circ(cx, 28, 26 + i * (h - 50) / 5, 7, PAPER, k, (0.6, 0.6, 0.6), 1.5)

def mirror(cx, k, s=1.0):
    """отражателят на Луната: панел с триъгълни призми на крачета"""
    cx.save(); cx.scale(s, s)
    cx.set_source_rgba(0.45, 0.45, 0.50, k); cx.set_line_width(4)
    for xx in (-40, 40): cx.new_path(); cx.move_to(xx, 10); cx.line_to(xx * 1.2, 40); cx.stroke()
    cx.new_path(); cx.save(); cx.translate(0, -10); cx.rotate(-0.25); rrect(cx, -60, -30, 120, 50, 4); cx.set_source_rgba(0.55, 0.58, 0.65, k); cx.fill()
    for i in range(5):
        for j in range(2):
            x0, y0 = -54 + i * 22, -26 + j * 22
            cx.new_path(); cx.rectangle(x0, y0, 20, 20); cx.set_source_rgba(0.75, 0.88, 1.0, k); cx.fill()
            cx.new_path(); cx.move_to(x0, y0); cx.line_to(x0 + 20, y0 + 20); cx.move_to(x0 + 20, y0); cx.line_to(x0, y0 + 20); cx.set_source_rgba(1, 1, 1, 0.8 * k); cx.set_line_width(1.2); cx.stroke()
    cx.restore(); cx.restore()

def scissors(cx, k, s=1.0, open_=0.3):
    cx.save(); cx.scale(s, s)
    for sg in (-1, 1):
        cx.save(); cx.rotate(sg * open_)
        cx.new_path(); cx.move_to(0, 0); cx.line_to(70, sg * 4); cx.line_to(70, 0); cx.close_path(); cx.set_source_rgba(0.75, 0.78, 0.82, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
        cx.new_path(); cx.arc(-26, sg * 10, 13, 0, TAU); cx.set_source_rgba(0.90, 0.30, 0.30, k); cx.set_line_width(7); cx.stroke()
        cx.restore()
    circ(cx, 0, 0, 4, INK, k); cx.restore()

def observatory(cx, k, s=1.0):
    """обсерватория с лазер; основата в (0,0)"""
    cx.save(); cx.scale(s, s)
    cx.new_path(); cx.rectangle(-50, -40, 100, 40); cx.set_source_rgba(0.92, 0.92, 0.95, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.arc(0, -40, 50, math.pi, 0); cx.close_path(); cx.set_source_rgba(0.82, 0.84, 0.90, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    cx.new_path(); cx.move_to(-8, -88); cx.line_to(14, -86); cx.line_to(10, -40); cx.line_to(-10, -40); cx.close_path(); cx.set_source_rgba(0.25, 0.27, 0.35, k); cx.fill()
    cx.new_path(); rrect(cx, -10, -30, 20, 30, 3); cx.set_source_rgba(0.55, 0.40, 0.25, k); cx.fill()
    cx.restore()
