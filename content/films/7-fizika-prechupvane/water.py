# Рисунки за „Пречупване на светлината“. Всички ъгли се СМЯТАТ (sin въздух = 1,33 · sin вода), колата се кара от модел с две колела.
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__))
for _p in ("7-fizika-otrazhenie", "7-fizika-svetlina", "7-fizika-tok", "7-bel-uslovno", "7-istoria-nezavisimost", "7-geografia-frantsia", "7-geografia-shvetsia"): sys.path.append(os.path.join(_D, "..", _p))
from tarnovo import *
from film_common import countdown
import light, art
from tok import sign
from light import tick
from sweden import phone
N = 1.33; CRIT = math.asin(1 / N)
AIRC, W0, W1 = (.90, .96, 1.0), (.55, .80, .94), (.20, .50, .76); RAY = (.96, .62, .05); RAYD = (.86, .36, .10); PERP = (.25, .28, .40)
A1, A2 = (.86, .36, .10), (.35, .12, .62); SAND = (.93, .80, .52)
def to_water(a): return math.asin(math.sin(a) / N)
def to_air(a): s = N * math.sin(a); return math.asin(s) if s < 1 else None
rad = math.radians
def pol(x, y, a, r): return x + r * math.cos(a), y + r * math.sin(a)

def plen(p): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:]))
def cut(p, L):
    out = [p[0]]
    for a, b in zip(p, p[1:]):
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        if L >= d: out.append(b); L -= d
        else: u = L / d if d else 0; out.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u))); break
    return out
def beam(cx, p, f=1.0, t=0.0, col=RAY, lw=7, k=1.0, head=True, flow=True):
    """лъч по начупена линия; f = докъде е стигнал; по него текат светли частици"""
    if f <= 0 or k <= 0: return
    q = cut(p, plen(p) * min(1, f)); line(cx, q, col, .20 * k, lw * 3); line(cx, q, col, k, lw)
    if flow:
        cx.set_dash([10, 34], -t * 120); line(cx, q, (1, .97, .75), .95 * k, lw * .45); cx.set_dash([])
    if head and len(q) > 1:
        (x0, y0), (x1, y1) = q[-2], q[-1]; a = math.atan2(y1 - y0, x1 - x0); h = lw * 3.1
        poly(cx, [(x1 + 5 * math.cos(a), y1 + 5 * math.sin(a)), (x1 - h * math.cos(a - .45), y1 - h * math.sin(a - .45)), (x1 - h * math.cos(a + .45), y1 - h * math.sin(a + .45))], col, k)
def mid(cx, a, b, u, col=RAY, s=20):
    """връх на стрелка по средата на отсечка"""
    x, y = lerp(a[0], b[0], u), lerp(a[1], b[1], u); q = math.atan2(b[1] - a[1], b[0] - a[0]); poly(cx, [(x + s * .6 * math.cos(q), y + s * .6 * math.sin(q)), (x - s * math.cos(q - .5), y - s * math.sin(q - .5)), (x - s * math.cos(q + .5), y - s * math.sin(q + .5))], col)
def dash(cx, pts, col=PERP, k=1.0, lw=4, d=(14, 10), off=0):
    if k <= 0: return
    cx.set_dash(list(d), off); line(cx, pts, col, k, lw); cx.set_dash([])
def wedge(cx, x, y, a0, a1, r, col, k, fill=.22):
    if k <= 0: return
    a1 = lerp(a0, a1, ease(min(1, k))); p, q = min(a0, a1), max(a0, a1); cx.new_path(); cx.move_to(x, y); cx.arc(x, y, r, p, q); cx.close_path(); cx.set_source_rgba(*col, fill); cx.fill(); cx.set_line_cap(0); cx.new_path(); cx.arc(x, y, r, p, q); cx.set_source_rgba(*col, 1); cx.set_line_width(6); cx.stroke()
def lab(cx, s, x, y, k, col=INK, size=26, al="c"):
    if k <= 0: return
    w = text_w(cx, s, size); X = x - w / 2 if al == "c" else x if al == "l" else x - w; rect(cx, X - 9, y - size * .86, w + 18, size * 1.24, WHITE, .86 * k, r=9); text(cx, s, X, y, size, col, k)

# ---------- вода ----------
def sea(cx, y, t, x0=0, x1=W, y1=720, c0=W0, c1=W1, ripple=True, bub=9):
    vgrad(cx, y, y1, c0, c1, x0, x1 - x0); line(cx, [(x0, y), (x1, y)], (.14, .42, .66), 1, 4); r = random.Random(int(y + x0))
    for i in range(bub):
        x = x0 + 30 + r.random() * (x1 - x0 - 60); s = 14 + 12 * r.random(); h = y1 - y - 24
        f = (t * s / h + r.random()) % 1; circ(cx, x + 5 * math.sin(t * 1.3 + i), y1 - 10 - f * h, 3 + 4 * r.random(), WHITE, .30 * min(1, 6 * (1 - f)), WHITE, 1.5)
    if ripple:
        for i in range(int((x1 - x0) / 90)): x = x0 + 20 + (i * 97 + 14 * t) % (x1 - x0 - 60); line(cx, [(x, y + 12 + 6 * (i % 3)), (x + 26, y + 12 + 6 * (i % 3))], WHITE, .45, 3)
def air(cx, y, x0=0, x1=W): vgrad(cx, 106, y, (.74, .88, .98), (.95, .98, 1), x0, x1 - x0)

# ---------- чаша и молив ----------
def seen(d, a):
    """къде вижда далечно око (ъгъл a във въздуха) точка на дълбочина d: (дълбочина на образа, изместване към окото)"""
    b = to_water(a); q = d * math.cos(a) ** 3 / (N * math.cos(b) ** 3); return q, d * math.tan(b) - q * math.tan(a)
def pencil(cx, p0, p1, w=26, k=1.0, tip=True, top=True, col=(.98, .76, .20)):
    """молив от p0 (гумата) до p1 (върха)"""
    if k <= 0: return
    L = math.hypot(p1[0] - p0[0], p1[1] - p0[1]); a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); cx.save(); cx.translate(*p0); cx.rotate(a); T = 46 if tip else 0
    if top: rect(cx, -26, -w / 2, 22, w, (.95, .55, .60), k, INK, 3, 5); rect(cx, -8, -w / 2, 14, w, (.72, .74, .78), k, INK, 3)
    rect(cx, 0 if not top else 4, -w / 2, L - T, w, col, k, INK, 3); rect(cx, 5, -w / 6, L - T - 6, w / 3, mix(col, WHITE, .35), k)
    if tip: poly(cx, [(L - T, -w / 2), (L, 0), (L - T, w / 2)], (.96, .84, .66), k, INK, 3); poly(cx, [(L - 15, -w * .16), (L, 0), (L - 15, w * .16)], INK, k)
    cx.restore()
GX, GB, GH, GW, WL = 640, 668, 420, 330, 330      # чаша: център, дъно, височина, ширина, ниво на водата (от дъното)
def glass_back(cx, t, wat=True):
    rect(cx, GX - GW / 2, GB - GH, GW, GH, (.90, .96, 1), .45)
    if wat:
        cx.save(); cx.rectangle(GX - GW / 2 + 7, GB - WL, GW - 14, WL - 9); cx.clip(); vgrad(cx, GB - WL, GB, (.66, .86, .97), (.38, .68, .90), GX - GW / 2, GW); r = random.Random(3)
        for i in range(8): f = (t * .09 + r.random()) % 1; circ(cx, GX - 140 + 280 * r.random(), GB - 14 - f * (WL - 30), 3 + 3 * r.random(), WHITE, .3, WHITE, 1.5)
        cx.restore()
def glass_front(cx, wat=True):
    if wat: rect(cx, GX - GW / 2 + 7, GB - WL, GW - 14, WL - 9, (.55, .80, .96), .20); line(cx, [(GX - GW / 2 + 5, GB - WL), (GX + GW / 2 - 5, GB - WL)], (.14, .42, .66), 1, 5)
    line(cx, [(GX - GW / 2, GB - GH), (GX - GW / 2, GB), (GX + GW / 2, GB), (GX + GW / 2, GB - GH)], (.35, .50, .66), 1, 9); line(cx, [(GX - GW / 2 + 22, GB - GH + 30), (GX - GW / 2 + 22, GB - 60)], WHITE, .75, 9)

# ---------- колата: ос с две колела, в пясъка всяко колело върви N пъти по-бавно ----------
def _drive(deg, y0=-250, w=74, dt=.5):
    th = rad(deg); x, y = 0.0, float(y0); out = [(x, y, th)]
    while y < 235 and len(out) < 9000:
        dx, dy = math.sin(th), math.cos(th); R, L = y - dx * w / 2, y + dx * w / 2      # напречно на посоката
        vr, vl = (1 / N if R > 0 else 1), (1 / N if L > 0 else 1); x += dx * (vr + vl) / 2 * dt; y += dy * (vr + vl) / 2 * dt; th += (vl - vr) / w * dt; out.append((x, y, th))
    return out
def carpath():
    global _CP
    try: return _CP
    except NameError: pass
    _CP = _drive(50); return _CP
def topcar(cx, a, col=(.86, .24, .20), dust=0.0):
    """кола отгоре; a = ъгъл от надолу (0 = право надолу); предницата е напред"""
    cx.save(); cx.rotate(-a); 
    for sx in (-1, 1):
        for y in (-62, 0): rect(cx, sx * 37 - 9, y - 17, 18, 34, (.14, .15, .18), 1, INK, 2, 5)
    cx.new_path(); rrect(cx, -36, -92, 72, 122, 20); fillp(cx, col, 1, INK, 3); rect(cx, -27, -30, 54, 24, (.72, .88, .97), 1, INK, 2.5, 6); rect(cx, -27, -78, 54, 14, (.72, .88, .97), 1, INK, 2.5, 5); rect(cx, -27, -62, 54, 30, mix(col, WHITE, .18), 1, None, 0, 6)
    for sx in (-1, 1): rect(cx, sx * 24 - 8, 22, 16, 8, (1, .95, .6), 1, INK, 2, 3)
    cx.restore()

# ---------- око ----------
def eye(cx, x, y, k, s=1.0, a=0.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(a); light.eyeicon(cx, k, s); cx.restore()
def rays_to_eye(px, py, ys, ex, ey, spread=9):
    """два лъча от точка (px,py) под водата до зеницата; връща [(излиза x, …)] и образа (пресечката на продълженията)"""
    def hit(x_eye):
        lo, hi = px, x_eye
        for _ in range(60):
            m = (lo + hi) / 2; sw = (m - px) / math.hypot(m - px, py - ys); sa = (x_eye - m) / math.hypot(x_eye - m, ys - ey)
            if N * sw < sa: lo = m
            else: hi = m
        return (lo + hi) / 2
    a, b = hit(ex - spread), hit(ex + spread); m1, m2 = (ys - ey) / (a - ex + spread), (ys - ey) / (b - ex - spread); x = (m1 * a - m2 * b) / (m1 - m2); return a, b, (x, ys + m1 * (x - a))
def lampw(cx, x, y, a, k=1.0, s=.8):
    """фенерче, муцуната в (x, y), сочи по ъгъл a (cairo)"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(s, s); light.flashlight(cx, k); cx.restore()

# ---------- оптично влакно: лъчът се проследява с истинско отражение в стените ----------
def fiber(h=46):
    global _FB
    try: return _FB
    except NameError: pass
    C = []; n = 900
    for i in range(n + 1): u = i / n; C.append((60 + 1160 * u, 330 + 120 * math.sin(u * 2 * math.pi) * (1 - .25 * u)))
    U, D = [], []
    for i, (x, y) in enumerate(C): a, b = C[max(0, i - 1)], C[min(n, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]); nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d; U.append((x - nx * h / 2, y - ny * h / 2)); D.append((x + nx * h / 2, y + ny * h / 2))
    x, y = C[2]; ang = math.atan2(C[6][1] - C[0][1], C[6][0] - C[0][0]) + rad(24); P = [(x, y)]; inc = []; last = None
    for _ in range(60):
        dx, dy = math.cos(ang), math.sin(ang); best = None
        for w, S in enumerate((U, D)):
            for i in range(0, n, 3):
                (ax, ay), (bx, by) = S[i], S[i + 3]; ex, ey = bx - ax, by - ay; q = dx * ey - dy * ex
                if abs(q) < 1e-9: continue
                s = ((ax - x) * ey - (ay - y) * ex) / q; v = ((ax - x) * dy - (ay - y) * dx) / q
                if s > .5 and -1e-6 <= v <= 1 + 1e-6 and (best is None or s < best[0]): best = (s, ex, ey)
        if best is None or x + dx * best[0] > C[-1][0]: P.append((x + dx * 60, y + dy * 60)); break
        s, ex, ey = best; x += dx * s; y += dy * s; P.append((x, y)); L = math.hypot(ex, ey); ex, ey = ex / L, ey / L; c = dx * ex + dy * ey; inc.append(math.degrees(math.acos(min(1, abs(dx * -ey + dy * ex))))); rx, ry = 2 * c * ex - dx, 2 * c * ey - dy; ang = math.atan2(ry, rx)
    _FB = (C, U, D, P, inc); return _FB
def arrow(cx, x1, y1, x2, y2, k, color=ACCENT, lw=7):
    if k <= .03: return
    x2, y2 = lerp(x1, x2, k), lerp(y1, y2, k); a = math.atan2(y2 - y1, x2 - x1); h = 3.2 * lw; line(cx, [(x1, y1), (x2 - h * .8 * math.cos(a), y2 - h * .8 * math.sin(a))], color, 1, lw); poly(cx, [(x2, y2), (x2 - h * math.cos(a - .5), y2 - h * math.sin(a - .5)), (x2 - h * math.cos(a + .5), y2 - h * math.sin(a + .5))], color)
