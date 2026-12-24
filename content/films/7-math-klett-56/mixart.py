# Рисунки за „Задачи от смеси и сплави“: съдове с течност и точици вещество, преливане, кани с чаши, везна, щайга краставици, квадратчета по 1 kg
import math, os, sys
_D = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(_D, "..", "7-math-klett-55"))
from engine import *
from bank import art, pop, back, _fs, _ell, shadow, price, tag, tablet, bigarrow, cross, GIRL, BOY, HOT, HOT_D, GOLD, GOLD_D, GOLD_L, WHITE

WATER = (0.70, 0.86, 0.96); WATER_D = (0.25, 0.55, 0.82); SYRUP = (0.86, 0.27, 0.30); GLASS = (0.93, 0.97, 1.0); GREEN = (0.36, 0.62, 0.28)
def drink(p): return mix((0.97, 0.90, 0.88), SYRUP, p)

# ---------- съд ----------
def _vp(cx, w, h):
    r = min(14, w * 0.2); cx.new_path(); cx.move_to(-w / 2, -h); cx.line_to(-w / 2, -r); cx.arc_negative(-w / 2 + r, -r, r, math.pi, math.pi / 2); cx.line_to(w / 2 - r, 0); cx.arc_negative(w / 2 - r, -r, r, math.pi / 2, 0); cx.line_to(w / 2, -h)

def slots(n, w, level):
    """места на точиците, равномерно в течността"""
    if n <= 0 or level < 14: return []
    c = max(1, min(n, round(math.sqrt(n * w / level)))); r = math.ceil(n / c); out = []
    for i in range(n):
        a, b = i % c, i // c; m = n - b * c if (b + 1) * c > n else c
        out.append((-w / 2 + w * (a + 0.5) / m + 4 * math.sin(i * 2.4), -10 - (level - 20) * (b + 0.5) / r + 4 * math.cos(i * 3.1)))
    return out

def grain(cx, x, y, col=WHITE, r=7, k=1.0):
    if k <= 0: return
    cx.new_path(); cx.save(); cx.translate(x, y); cx.rotate(0.5); rrect(cx, -r, -r, 2 * r, 2 * r, 3); cx.restore(); _fs(cx, col, k, 2)

def vessel(cx, x, y, w, h, k, level=0, col=WATER, dots=(), dcol=WHITE, rot=0.0, lip=None, s=1.0, dash=False, band=0.0, bcol=HOT):
    """чаша без капак; (x, y) = средата на дъното; lip = (x, y) на десния горен ръб при наливане; band = оцветена част от течността (0–1) отдолу"""
    if k <= 0.01: return
    cx.save()
    if lip: cx.translate(*lip); cx.rotate(rot); cx.scale(s, s); cx.translate(-w / 2, h)
    else: q = max(0.02, back(k)); cx.translate(x, y); cx.scale(q, q)
    _vp(cx, w, h); cx.set_source_rgba(*GLASS, 0.75); cx.fill()
    if level > 0.5:
        cx.save(); _vp(cx, w, h); cx.close_path(); cx.clip(); cx.translate(w / 2, -h); cx.rotate(-rot)
        ys = max(0 if rot else -9e9, math.sin(rot) * (-w / 2) + math.cos(rot) * (h - level))
        cx.new_path(); cx.rectangle(-2000, ys, 4000, 3000); cx.set_source_rgb(*col); cx.fill()
        cx.rectangle(-2000, ys, 4000, 3); cx.set_source_rgba(*mix(col, INK, 0.45), 1); cx.fill()
        if band > 0: cx.rectangle(-2000, h - level * band, 4000, 3000); cx.set_source_rgb(*bcol); cx.fill()
        cx.restore()
        for a, b in dots: grain(cx, a, b, dcol)
    _vp(cx, w, h); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.set_line_cap(1); cx.set_line_join(1)
    if dash: cx.set_dash([10, 9])
    cx.stroke(); cx.set_dash([]); cx.restore(); cx.new_path()

def mixing(cx, t, FL, src, C, h, level, d=2.4, col=WATER, dcol=WHITE, ck=1.0, scale=0.85):
    """src = [(x, ширина, брой точици, начало на преливането, k), …]; C = (x, ширина). Нивото е едно и също → широчината = количеството."""
    X, WC = C; f, tot, land = 0.0, sum(a[1] for a in src), []; allp = slots(sum(a[2] for a in src), WC, level); P = (X - 30, FL - h - 22)
    U = [(t - a[3]) / d for a in src]
    lev = sum(ease((u - 0.36) / 0.40) * a[1] / tot for u, a in zip(U, src)) * level
    fl = []; base = 0
    for (x, w, n, t0, k), u in zip(src, U):
        for i in range(n):
            m = (u - 0.36 - 0.38 * i / max(1, n)) / 0.2; tx, ty = allp[base + i]
            if m >= 1: land.append((tx, min(-8, max(ty, -lev + 8))))
            elif m > 0: fl.append((lerp(P[0] + 8, X + tx, ease(m)), lerp(P[1], FL + ty, m * m)))
        base += n
    for u in U:
        if 0.38 < u < 0.80: cx.new_path(); cx.rectangle(P[0] - 1, P[1], 9, FL - lev - P[1]); cx.set_source_rgb(*mix(col, WATER_D if col == WATER else INK, 0.25)); cx.fill()
    vessel(cx, X, FL, WC, h, ck, lev, col, land, dcol)
    for (x, w, n, t0, k), u in sorted(zip(src, U), key=lambda a: 0 < a[1] < 1):      # който се движи, е най-отпред
        if u <= 0: vessel(cx, x, FL, w, h, k, level, col, slots(n, w, level), dcol); continue
        a = ease(u / 0.26) * (1 - ease((u - 0.80) / 0.20)); r = 1.78 * ease((u - 0.26) / 0.52) * (1 - ease((u - 0.80) / 0.16))
        if a <= 0: vessel(cx, x, FL, w, h, 1); continue
        lip = (lerp(x + w / 2, P[0], a), lerp(FL - h, P[1], a) - 60 * math.sin(math.pi * a) * (a < 1)); s = lerp(1, scale, a)
        left = [p for i, p in enumerate(slots(n, w, level)) if u < 0.36 + 0.38 * i / max(1, n)]
        vessel(cx, x, FL, w, h, 1, level if u < 0.79 else 0, col, left, dcol, r, lip, s)
    for p in fl: grain(cx, *p, dcol)
    return lev / level

# ---------- кана, разделена на чаши ----------
def jug(cx, x, y, cols, k, grid=0.0, sweet=(), kc=0.0, gap=0.0, cw=58, ch=54, rows=5, hit=0.0):
    """sweet = номера на чашите със сироп (от долния ред нагоре); gap = разделяне на две половини"""
    if k <= 0.01: return
    q = max(0.02, back(k)); w = cols * cw; H = rows * ch; cx.save(); cx.translate(x, y); cx.scale(q, q)
    parts = [(-w / 2, cols, 0)] if gap <= 0 else [(-w / 2 - gap / 2, cols // 2, 0), (gap / 2, cols // 2, cols // 2)]
    for i, (x0, c, off) in enumerate(parts):
        W1 = c * cw
        if i == len(parts) - 1:
            cx.new_path(); cx.move_to(x0 + W1 + 6, -H * 0.82); cx.curve_to(x0 + W1 + 74, -H * 0.86, x0 + W1 + 74, -H * 0.24, x0 + W1 + 6, -H * 0.24); cx.set_line_width(17); cx.set_source_rgb(*INK); cx.stroke_preserve(); cx.set_line_width(10); cx.set_source_rgb(*GLASS); cx.stroke()
        cx.new_path(); cx.move_to(x0 - (24 if i == 0 else 7), -H - 36); cx.line_to(x0 + W1 + 7, -H - 30); cx.line_to(x0 + W1 + 7, 0); cx.line_to(x0 - 7, 0); cx.line_to(x0 - 7, -H - 8); cx.close_path(); _fs(cx, GLASS, 1, 4)
        cx.rectangle(x0, -H, W1, H - 3); cx.set_source_rgb(*WATER); cx.fill()
        for r in range(rows):
            for j in range(c):
                n = r * cols + off + j; a, b = x0 + j * cw, -(r + 1) * ch
                if n in sweet: cx.new_path(); rrect(cx, a + 3, b + 3, cw - 6, ch - 6, 7); cx.set_source_rgba(*mix(SYRUP, WHITE, 0.35 * hit), kc); cx.fill()
                if grid > 0: cx.new_path(); rrect(cx, a + 3, b + 3, cw - 6, ch - 6, 7); cx.set_source_rgba(*INK, 0.75 * grid); cx.set_line_width(2.2); cx.stroke()
    cx.restore(); cx.new_path()

# ---------- предмети ----------
def heap(cx, x, y, w, k, col=WHITE):
    def d():
        h = w * 0.42; cx.new_path(); cx.move_to(-w / 2, 0); cx.curve_to(-w * 0.28, -h * 0.35, -w * 0.12, -h, 0, -h); cx.curve_to(w * 0.12, -h, w * 0.28, -h * 0.35, w / 2, 0); cx.close_path(); _fs(cx, col, 1, 3)
        for i in range(9): a = (i * 0.618) % 1 - 0.5; cx.new_path(); cx.rectangle(a * w * 0.62, -h * 0.45 * (1 - 1.5 * abs(a)) * (0.35 + (i * 0.37) % 0.65) - 4, 4, 4); cx.set_source_rgba(*INK, 0.35); cx.fill()
    pop(cx, x, y, k, d)

def drop(cx, x, y, r, k, col=SYRUP):
    def d(): cx.new_path(); cx.move_to(0, -1.7 * r); cx.curve_to(r * 0.3, -r, r, -r * 0.4, r, 0); cx.arc(0, 0, r, 0, math.pi); cx.curve_to(-r, -r * 0.4, -r * 0.3, -r, 0, -1.7 * r); cx.close_path(); _fs(cx, col, 1, 2.5)
    pop(cx, x, y, k, d)

def syrup(cx, x, y, s, k):
    def d():
        cx.scale(s, s); cx.new_path(); cx.move_to(-13, -150); cx.line_to(13, -150); cx.line_to(13, -118); cx.curve_to(38, -100, 38, -90, 38, -70); cx.line_to(38, 0); cx.line_to(-38, 0); cx.line_to(-38, -70); cx.curve_to(-38, -90, -38, -100, -13, -118); cx.close_path(); _fs(cx, SYRUP, 1, 3.5)
        cx.new_path(); rrect(cx, -18, -170, 36, 24, 5); _fs(cx, INK, 1, 2); cx.new_path(); rrect(cx, -30, -72, 60, 40, 5); _fs(cx, WHITE, 1, 2.5); text(cx, "сироп", 0, -46, 19, INK, 1, "c")
    pop(cx, x, y, k, d)

def medicine(cx, x, y, s, k):
    def d():
        cx.scale(s, s); cx.new_path(); rrect(cx, -36, -96, 72, 96, 12); _fs(cx, (0.72, 0.45, 0.20), 1, 3.5); cx.new_path(); rrect(cx, -24, -122, 48, 26, 5); _fs(cx, WHITE, 1, 3)
        cx.new_path(); rrect(cx, -28, -72, 56, 48, 5); _fs(cx, WHITE, 1, 2.5); cx.set_source_rgb(*OK); cx.rectangle(-5, -65, 10, 34); cx.fill(); cx.rectangle(-17, -53, 34, 10); cx.fill()
        cx.set_line_cap(1); cx.new_path(); cx.move_to(52, -12); cx.line_to(104, -40); cx.set_source_rgb(*INK); cx.set_line_width(9); cx.stroke_preserve(); cx.set_source_rgb(0.78, 0.81, 0.85); cx.set_line_width(4); cx.stroke(); _ell(cx, 58, -10, 21, 10); _fs(cx, (0.78, 0.81, 0.85), 1, 3)
    pop(cx, x, y, k, d)

def ring(cx, x, y, s, k):
    def d():
        cx.scale(s, s); cx.new_path(); cx.arc(0, -46, 38, 0, 2 * math.pi); cx.set_source_rgb(*INK); cx.set_line_width(20); cx.stroke_preserve(); cx.set_source_rgb(*GOLD); cx.set_line_width(14); cx.stroke()
        cx.new_path(); cx.arc(0, -46, 38, 3.6, 4.4); cx.set_source_rgb(*GOLD_L); cx.set_line_width(5); cx.stroke()
        cx.new_path(); cx.move_to(-20, -108); cx.line_to(-10, -120); cx.line_to(10, -120); cx.line_to(20, -108); cx.line_to(0, -84); cx.close_path(); _fs(cx, (0.62, 0.86, 0.95), 1, 3)
    pop(cx, x, y, k, d)

def cucumber(cx, x, y, L, a=0.0):
    cx.save(); cx.translate(x, y); cx.rotate(a); cx.new_path(); rrect(cx, -L / 2, -L * 0.15, L, L * 0.30, L * 0.15); _fs(cx, GREEN, 1, 3)
    cx.set_source_rgb(*mix(GREEN, WHITE, 0.45))
    for i in range(5): cx.new_path(); cx.arc(-L * 0.34 + i * L * 0.17, (-1) ** i * L * 0.045, 2.6, 0, 2 * math.pi); cx.fill()
    cx.restore()

def jar(cx, x, y, s, k, salt=0.0):
    def d():
        cx.scale(s, s); cx.new_path(); rrect(cx, -52, -126, 104, 126, 18); _fs(cx, (0.86, 0.94, 0.82), 1, 3.5)
        for a, b, r in ((-24, -44, 1.5), (4, -46, 1.65), (30, -44, 1.45)): cucumber(cx, a, b, 72, r)
        for a, b in ((-28, -100), (2, -102), (30, -98)): cx.new_path(); cx.arc(a, b, 13, 0, 2 * math.pi); _fs(cx, (0.90, 0.40, 0.20), 1, 2.5)
        cx.new_path(); rrect(cx, -48, -146, 96, 22, 6); _fs(cx, (0.80, 0.25, 0.22), 1, 3)
    pop(cx, x, y, k, d); heap(cx, x + 104 * s, y, 74 * s, salt)

def sun(cx, x, y, r, k, t=0.0):
    def d():
        cx.set_source_rgb(*ENERGY); cx.set_line_width(7); cx.set_line_cap(1)
        for i in range(10): a = i * math.pi / 5 + 0.15 * t; cx.new_path(); cx.move_to(math.cos(a) * r * 1.28, math.sin(a) * r * 1.28); cx.line_to(math.cos(a) * r * 1.62, math.sin(a) * r * 1.62); cx.stroke()
        cx.new_path(); cx.arc(0, 0, r, 0, 2 * math.pi); _fs(cx, (1.0, 0.80, 0.20), 1, 3)
    pop(cx, x, y, k, d)

def scale(cx, x, y, k, kg=None, label="", hide=0.0, lcol=INK):
    """везна с циферблат 0–100 kg; платформата е на y − 168; hide = табелка „?“ пред стрелката"""
    def d():
        cx.new_path(); cx.move_to(-92, -150); cx.line_to(92, -150); cx.line_to(122, 0); cx.line_to(-122, 0); cx.close_path(); _fs(cx, (0.78, 0.30, 0.26), 1, 3.5)
        cx.new_path(); rrect(cx, -160, -168, 320, 18, 7); _fs(cx, (0.80, 0.83, 0.87), 1, 3.5)
        cx.new_path(); cx.arc(0, -74, 62, 0, 2 * math.pi); _fs(cx, WHITE, 1, 3.5)
        for i in range(11):
            a = math.radians(-210 + 24 * i); r = 46 if i % 5 == 0 else 51; cx.new_path(); cx.move_to(math.cos(a) * r, -74 + math.sin(a) * r); cx.line_to(math.cos(a) * 57, -74 + math.sin(a) * 57); cx.set_source_rgb(*INK); cx.set_line_width(4 if i % 5 == 0 else 2); cx.stroke()
        a = math.radians(-210 + 2.4 * (kg or 0)); cx.new_path(); cx.move_to(0, -74); cx.line_to(math.cos(a) * 44, -74 + math.sin(a) * 44); cx.set_line_cap(1); cx.set_source_rgb(*BAD); cx.set_line_width(6); cx.stroke(); cx.new_path(); cx.arc(0, -74, 7, 0, 2 * math.pi); cx.set_source_rgb(*INK); cx.fill()
        if hide > 0:
            q = max(0.02, back(hide)); cx.save(); cx.translate(0, -74); cx.scale(q, q); cx.new_path(); cx.arc(0, 0, 68, 0, 2 * math.pi); _fs(cx, VIOLET, 1, 3.5); text(cx, "?", 0, 30, 84, WHITE, 1, "c"); cx.restore()
    pop(cx, x, y, k, d)
    if label: text(cx, label, x, y + 52, 46, lcol, k, "c")

def crate(cx, x, y, k, s=1.0):
    """щайга краставици; s = колко са едри (съхнат → малко по-дребни)"""
    def d():
        for i, (a, b, r) in enumerate(((-92, -88, 0.25), (-30, -98, -0.2), (36, -94, 0.18), (94, -86, -0.3), (-62, -114, -0.1), (4, -122, 0.12), (66, -112, -0.15))): cucumber(cx, a, b * lerp(0.86, 1, s), 84 * lerp(0.80, 1, s), r)
        for i in range(3): cx.new_path(); rrect(cx, -140, -84 + i * 29, 280, 24, 4); _fs(cx, (0.83, 0.65, 0.42), 1, 3)
        for a in (-130, 118): cx.new_path(); cx.rectangle(a, -90, 12, 88); _fs(cx, (0.68, 0.49, 0.29), 1, 2.5)
    pop(cx, x, y, k, d)

def hundred(cx, x, y, c, k, gone=0.0, dry=0.0, n0=50, up=60):
    """100 квадратчета по 1 kg; (x, y) = долният десен ъгъл; последните n0 се изпаряват с gone 0→1; dry = оцветяване на сухия килограм"""
    if k <= 0: return
    for i in range(100):
        r, j = i // 10, i % 10; a, b = x - (j + 1) * c, y - (r + 1) * c; ki = max(0, min(1, k * 1.6 - 0.06 * r))
        if ki <= 0: continue
        g = max(0, min(1, gone * 1.5 - 0.5 * (99 - i) / n0)) if i >= 100 - n0 else 0
        if g > 0: rrect(cx, a + 1.5, b + 1.5, c - 3, c - 3, 4); cx.set_source_rgba(*MUTED, 0.45); cx.set_line_width(1.3); cx.stroke()
        if g < 1:
            col = mix(WATER_D, HOT, dry) if i == 0 else WATER_D
            rrect(cx, a + 1.5, b + 1.5 - up * g, c - 3, c - 3, 4); cx.set_source_rgba(*mix(col, WHITE, 0.25 if i else 0.25 * (1 - dry)), ki * (1 - g)); cx.fill()
    if dry > 0: cx.new_path(); rrect(cx, x - c, y - c, c, c, 4); cx.set_source_rgba(*INK, dry); cx.set_line_width(3); cx.stroke()

def strike(cx, x0, y0, x1, y1, k, lw=9):
    """задраскване с една линия през целия израз"""
    if k <= 0: return
    cx.new_path(); cx.set_line_cap(1); cx.set_source_rgb(*BAD); cx.set_line_width(lw); cx.move_to(x0, y0); cx.line_to(lerp(x0, x1, ease(k)), lerp(y0, y1, ease(k))); cx.stroke()
