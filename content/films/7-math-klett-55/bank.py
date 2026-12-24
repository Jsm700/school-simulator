# Рисунки за „Задачи от капитал“: монети и купчини, банка в разрез, касичка, календар, къща, кола, кръг на годината, кърпа, етикети
import math, os, sys
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "7-bel-uslovno"))
from engine import *
import art

GOLD = (0.96, 0.76, 0.22); GOLD_D = (0.80, 0.56, 0.10); GOLD_L = (1.0, 0.90, 0.55)
HOT = (0.95, 0.52, 0.22); HOT_D = (0.74, 0.32, 0.10); HOT_L = (1.0, 0.76, 0.52)      # лихвата — винаги в този цвят
STONE = (0.93, 0.90, 0.84); STONE_D = (0.80, 0.76, 0.68); ROOM = (0.99, 0.96, 0.88); WHITE = (1, 1, 1)
BOY = art.BOY; DAD = art.DAD; LADY = art.LADY
GIRL = dict(hair=(0.42, 0.22, 0.12), shirt=(0.88, 0.40, 0.52), pants=(0.88, 0.40, 0.52), kind="lady")

def back(k):
    """изскачане: малко над 1 и обратно"""
    k = max(0.0, min(1.0, k)); c = 1.4; return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2

def pop(cx, x, y, k, fn):
    """рисува fn() в координати около (x, y), изскачайки"""
    if k <= 0.01: return
    s = max(0.02, back(k)); cx.save(); cx.translate(x, y); cx.scale(s, s); fn(); cx.restore(); cx.new_path()

def _fs(cx, fill, k=1.0, lw=3, line=INK):
    cx.set_source_rgba(*fill, k); cx.fill_preserve(); cx.set_source_rgba(*line, k); cx.set_line_width(lw); cx.stroke()

def _ell(cx, x, y, rx, ry):
    cx.new_path(); cx.save(); cx.translate(x, y); cx.scale(rx, ry); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()

def shadow(cx, x, y, w, k=1.0):
    _ell(cx, x, y, w / 2, w * 0.045 + 3); cx.set_source_rgba(*INK, 0.10 * k); cx.fill()

# ---------- пари ----------
def stack(cx, x, y, n, r=26, th=9, hot=False, k=1.0):
    """колонка от n монети; (x, y) = средата долу; връща y на горната монета"""
    if k <= 0 or n <= 0: return y
    c, d, l = (HOT, HOT_D, HOT_L) if hot else (GOLD, GOLD_D, GOLD_L); ry = r * 0.34
    for i in range(n):
        yb, yt = y - i * th, y - (i + 1) * th
        cx.new_path(); cx.save(); cx.translate(x, yb); cx.scale(r, ry); cx.arc(0, 0, 1, 0, math.pi); cx.restore()
        cx.line_to(x - r, yt); cx.save(); cx.translate(x, yt); cx.scale(r, ry); cx.arc_negative(0, 0, 1, math.pi, 0); cx.restore(); cx.close_path()
        _fs(cx, c if i % 2 else mix(c, d, 0.25), k, 2)
        _ell(cx, x, yt, r, ry); _fs(cx, l, k, 2)
    _ell(cx, x, y - n * th, r * 0.66, ry * 0.62); cx.set_source_rgba(*d, 0.8 * k); cx.set_line_width(2); cx.stroke()
    return y - n * th

def coin(cx, x, y, r, k=1.0, label="€", hot=False, ghost=False):
    """монета с лице към нас"""
    if k <= 0: return
    c, d, l = (HOT, HOT_D, HOT_L) if hot else (GOLD, GOLD_D, GOLD_L)
    cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi)
    if ghost:
        cx.set_source_rgba(*c, 0.15 * k); cx.fill_preserve(); cx.set_dash([8, 6]); cx.set_source_rgba(*d, 0.9 * k); cx.set_line_width(3); cx.stroke(); cx.set_dash([])
    else:
        _fs(cx, c, k, 3); cx.new_path(); cx.arc(x, y, r * 0.80, 0, 2 * math.pi); cx.set_source_rgba(*l, k); cx.set_line_width(r * 0.07 + 1); cx.stroke()
    sz = r * (1.15 if len(label) == 1 else 0.62); text(cx, label, x, y + sz * 0.36, sz, mix(d, INK, 0.45), k, "c")

def pile(cx, x, y, k=1.0, n=10, h=5, r=26, th=9, hot=None):
    """купчина от n колонки в два реда; (x, y) = средата долу. hot = [поява] — оранжева монета (лихва) върху всяка колонка, една след друга"""
    f = (n + 1) // 2; b = n - f; dx = r * 2 + 4
    for row, m, yy in ((1, b, y - r * 0.75), (0, f, y)):
        for i in range(m):
            xx = x + (i - (m - 1) / 2) * dx; kk = 0 if hot is None else hot[i if row == 0 else f + i]
            stack(cx, xx, yy, h, r, th, k=k)
            if kk > 0.01: stack(cx, xx, yy - h * th - (1 - ease(kk)) * 40, 1, r, th, hot=True, k=k * min(1, kk * 2))
    return y - r * 0.75 - h * th - r * 0.34

def price(cx, s, x, y, k, size=30, col=INK):
    """надпис с тънка бяла подложка, без рамка"""
    if k <= 0: return
    w = text_w(cx, s, size); cx.set_source_rgba(1, 1, 1, 0.85 * k); rrect(cx, x - w / 2 - 10, y - size * 0.86, w + 20, size * 1.18, 9); cx.fill(); text(cx, s, x, y, size, col, k, "c")

def ksub(cx, a, sub, x, y, size, col, k, align="l"):
    """K с долен индекс; връща ширината"""
    w1, w2 = text_w(cx, a, size), text_w(cx, sub, size * 0.6); w = w1 + w2 + 1
    if align == "c": x -= w / 2
    text(cx, a, x, y, size, col, k); text(cx, sub, x + w1 + 1, y + size * 0.18, size * 0.6, col, k); return w

def tag(cx, x, y, k, a, sub="", col=BLUE, to=None, size=34, hit=0.0):
    """етикет с дупчица и връвчица; (x, y) = средата"""
    if k <= 0.01: return
    if to:
        cx.new_path(); cx.move_to(x - 40, y); cx.curve_to(x - 60, y + 6, to[0] + 10, to[1] - 14, *to); cx.set_source_rgba(*INK, 0.7 * k); cx.set_line_width(2.5); cx.stroke()
    def d():
        cx.scale(1 + 0.25 * hit, 1 + 0.25 * hit); w = text_w(cx, a, size) + (text_w(cx, sub, size * 0.6) if sub else 0); hw = w / 2 + 14
        cx.new_path(); cx.move_to(-hw - 22, 0); cx.line_to(-hw - 2, -28); cx.line_to(hw + 6, -28); cx.line_to(hw + 6, 28); cx.line_to(-hw - 2, 28); cx.close_path(); _fs(cx, col, 1, 3)
        cx.new_path(); cx.arc(-hw - 6, 0, 5, 0, 2 * math.pi); _fs(cx, WHITE, 1, 2)
        ksub(cx, a, sub, 4, size * 0.33, size, WHITE, 1, "c") if sub else text(cx, a, 4, size * 0.33, size, WHITE, 1, "c")
    pop(cx, x, y, k, d)

def fly(t, t0, d, p0, p1, h=90):
    """точка по дъга; връща (x, y, k)"""
    k = ease((t - t0) / d); return lerp(p0[0], p1[0], k), lerp(p0[1], p1[1], k) - h * 4 * k * (1 - k), k

# ---------- банката в разрез ----------
def bank(cx, x, y, s, k, safe=0.0):
    """(x, y) = средата долу; ширина ≈ 360·s, височина ≈ 330·s. safe — поява на отворения празен сейф"""
    def d():
        cx.scale(s, s); shadow(cx, 0, 4, 400)
        for i, w in enumerate((380, 350)): cx.new_path(); cx.rectangle(-w / 2, -14 - i * 14, w, 14); _fs(cx, STONE_D, 1, 3)
        cx.new_path(); cx.rectangle(-150, -220, 300, 192); _fs(cx, ROOM, 1, 3)                       # стаята (разрезът)
        cx.set_source_rgba(*STONE_D, 0.55); cx.rectangle(-150, -46, 300, 18); cx.fill()
        cx.set_source_rgba(*LINE, 1); cx.set_line_width(2)
        for i in range(1, 6): cx.move_to(-150 + i * 50, -218); cx.line_to(-150 + i * 50, -48)
        cx.stroke()
        for sx in (-1, 1):                                                                            # колони
            xx = sx * 160; cx.new_path(); cx.rectangle(xx - 14, -210, 28, 172); _fs(cx, STONE, 1, 3)
            for dx in (-5, 4): cx.new_path(); cx.move_to(xx + dx, -204); cx.line_to(xx + dx, -44); cx.set_source_rgba(*STONE_D, 1); cx.set_line_width(3); cx.stroke()
            for yy in (-220, -40): cx.new_path(); cx.rectangle(xx - 20, yy, 40, 12); _fs(cx, STONE_D, 1, 3)
        cx.new_path(); cx.rectangle(-188, -244, 376, 24); _fs(cx, STONE, 1, 3)
        cx.new_path(); cx.move_to(-198, -244); cx.line_to(0, -326); cx.line_to(198, -244); cx.close_path(); _fs(cx, STONE, 1, 3)
        coin(cx, 0, -272, 23)
        if safe > 0.01:
            cx.save(); cx.translate(92, -46); q = max(0.02, back(safe)); cx.scale(q, q)
            cx.new_path(); rrect(cx, -42, -84, 84, 84, 8); _fs(cx, (0.55, 0.60, 0.68), 1, 3)
            cx.new_path(); rrect(cx, -32, -74, 64, 64, 5); _fs(cx, (0.20, 0.24, 0.32), 1, 2)
            cx.new_path(); cx.move_to(-32, -40); cx.line_to(32, -40); cx.set_source_rgba(0.45, 0.5, 0.58, 1); cx.set_line_width(4); cx.stroke()
            cx.new_path(); cx.move_to(-42, -84); cx.line_to(-74, -74); cx.line_to(-74, 8); cx.line_to(-42, 0); cx.close_path(); _fs(cx, (0.68, 0.73, 0.80), 1, 3)   # вратата
            _ell(cx, -58, -36, 9, 11); _fs(cx, (0.85, 0.88, 0.92), 1, 2.5); cx.restore()
    pop(cx, x, y, k, d)

def pig(cx, x, y, s, k):
    """касичка прасенце; (x, y) = средата долу"""
    P, PD = (0.98, 0.70, 0.74), (0.90, 0.52, 0.60)
    def d():
        cx.scale(s, s); shadow(cx, 0, 2, 190)
        for lx in (-52, -20, 26, 56): cx.new_path(); rrect(cx, lx - 12, -34, 24, 34, 6); _fs(cx, PD, 1, 3)
        cx.new_path(); cx.move_to(-88, -74); cx.curve_to(-112, -92, -100, -112, -92, -98); cx.curve_to(-86, -86, -106, -80, -112, -98); cx.set_source_rgba(*PD, 1); cx.set_line_width(6); cx.stroke()
        _ell(cx, 0, -80, 92, 62); _fs(cx, P, 1, 3)
        cx.new_path(); cx.move_to(38, -134); cx.line_to(52, -162); cx.line_to(74, -122); cx.close_path(); _fs(cx, PD, 1, 3)
        _ell(cx, 94, -82, 18, 24); _fs(cx, PD, 1, 3)
        for yy in (-90, -74): _ell(cx, 97, yy, 3.5, 4.5); cx.set_source_rgba(*INK, 1); cx.fill()
        _ell(cx, 58, -98, 6, 7); cx.set_source_rgba(*INK, 1); cx.fill(); _ell(cx, 60, -100, 2, 2.4); cx.set_source_rgba(1, 1, 1, 1); cx.fill()
        cx.new_path(); cx.arc(62, -68, 14, 0.15 * math.pi, 0.75 * math.pi); cx.set_source_rgba(*INK, 1); cx.set_line_width(3); cx.stroke()
        cx.new_path(); rrect(cx, -30, -145, 44, 9, 4); cx.set_source_rgba(*INK, 0.85); cx.fill()
        cx.new_path(); cx.arc(-10, -80, 66, 1.12 * math.pi, 1.38 * math.pi); cx.set_source_rgba(1, 1, 1, 0.55); cx.set_line_width(8); cx.set_line_cap(1); cx.stroke()
    pop(cx, x, y, k, d)

def calendar(cx, x, y, s, k, flip=0.0, a="днес", b="+1"):
    """календар, който прелиства „днес“ → „+1 година“ (без години, филмът да не остарява); (x, y) = средата"""
    def page(txt):
        cx.new_path(); rrect(cx, -62, -50, 124, 108, 10); _fs(cx, WHITE, 1, 3)
        cx.new_path(); cx.rectangle(-62, -44, 124, 24); cx.set_source_rgba(*BAD, 1); cx.fill()
        if txt == "+1": text(cx, txt, 0, 18, 40, INK, 1, "c"); text(cx, "година", 0, 46, 26, INK, 1, "c")
        else: text(cx, txt, 0, 28, 36, INK, 1, "c")
    def d():
        cx.scale(s, s); page(b if flip > 0 else a)
        if 0 < flip < 1:
            cx.save(); cx.translate(0, -50); q = 1 - ease(flip); cx.scale(1, max(0.03, q)); cx.translate(0, 50); page(a); cx.restore()
        for dx in (-34, 34): cx.new_path(); rrect(cx, dx - 5, -64, 10, 26, 5); _fs(cx, (0.75, 0.78, 0.82), 1, 2.5)
    pop(cx, x, y, k, d)

def house(cx, x, y, s, k):
    def d():
        cx.scale(s, s); shadow(cx, 0, 2, 210)
        cx.new_path(); cx.rectangle(44, -196, 24, 60); _fs(cx, (0.70, 0.36, 0.28), 1, 3)
        cx.new_path(); cx.rectangle(-84, -110, 168, 110); _fs(cx, (0.99, 0.90, 0.70), 1, 3)
        cx.new_path(); cx.move_to(-104, -108); cx.line_to(0, -194); cx.line_to(104, -108); cx.close_path(); _fs(cx, (0.82, 0.30, 0.24), 1, 3)
        cx.new_path(); cx.rectangle(-20, -66, 40, 66); _fs(cx, (0.52, 0.34, 0.20), 1, 3); cx.new_path(); cx.arc(11, -32, 3.5, 0, 2 * math.pi); cx.set_source_rgba(*GOLD, 1); cx.fill()
        for dx in (-54, 54):
            cx.new_path(); cx.rectangle(dx - 17, -84, 34, 34); _fs(cx, (0.70, 0.87, 0.97), 1, 3); cx.new_path(); cx.move_to(dx, -84); cx.line_to(dx, -50); cx.move_to(dx - 17, -67); cx.line_to(dx + 17, -67); cx.set_source_rgba(*INK, 1); cx.set_line_width(2); cx.stroke()
    pop(cx, x, y, k, d)

def car(cx, x, y, s, k):
    def d():
        cx.scale(s, s); shadow(cx, 0, 2, 200)
        cx.new_path(); cx.move_to(-92, -22); cx.line_to(-92, -48); cx.curve_to(-90, -60, -66, -60, -56, -62); cx.line_to(-34, -94); cx.curve_to(-30, -100, 26, -100, 32, -94); cx.line_to(54, -62); cx.curve_to(84, -60, 94, -52, 94, -40); cx.line_to(94, -22); cx.close_path(); _fs(cx, (0.20, 0.55, 0.78), 1, 3)
        for p in (((-42, -64), (-26, -88), (-4, -88), (-4, -64)), ((6, -64), (6, -88), (24, -88), (40, -64))):
            cx.new_path(); cx.move_to(*p[0]); [cx.line_to(*q) for q in p[1:]]; cx.close_path(); _fs(cx, (0.82, 0.93, 0.99), 1, 2.5)
        for dx in (-52, 54): cx.new_path(); cx.arc(dx, -20, 20, 0, 2 * math.pi); _fs(cx, (0.18, 0.2, 0.26), 1, 3); cx.new_path(); cx.arc(dx, -20, 9, 0, 2 * math.pi); _fs(cx, (0.82, 0.85, 0.9), 1, 2)
        _ell(cx, 88, -44, 6, 8); _fs(cx, GOLD_L, 1, 2)
    pop(cx, x, y, k, d)

# ---------- кръгът на годината ----------
def year(cx, x, y, R, k, lit=(), col=BLUE, nums=True, ghost=None):
    """12 месеца; lit = [(от, до, поява)] в месеци; ghost = (от, до, поява) — само с пунктир"""
    def d():
        cx.new_path(); cx.arc(0, 0, R, 0, 2 * math.pi); _fs(cx, WHITE, 1, 4)
        for a, b, q in lit:
            if q <= 0: continue
            a0 = -math.pi / 2 + a * math.pi / 6; a1 = a0 + (b - a) * math.pi / 6 * ease(q)
            cx.new_path(); cx.move_to(0, 0); cx.arc(0, 0, R - 2, a0, a1); cx.close_path(); cx.set_source_rgba(*col, 0.42); cx.fill()
        if ghost and ghost[2] > 0:
            a0, a1 = (-math.pi / 2 + m * math.pi / 6 for m in ghost[:2]); cx.new_path(); cx.move_to(0, 0); cx.arc(0, 0, R - 6, a0, a1); cx.close_path(); cx.set_source_rgba(*HOT, 0.16 * ghost[2]); cx.fill_preserve(); cx.set_dash([9, 7]); cx.set_source_rgba(*HOT_D, ghost[2]); cx.set_line_width(3); cx.stroke(); cx.set_dash([])
        for i in range(12):
            a = -math.pi / 2 + i * math.pi / 6; q = i % 3 == 0
            cx.new_path(); cx.move_to((0 if q else R * 0.62) * math.cos(a), (0 if q else R * 0.62) * math.sin(a)); cx.line_to(R * math.cos(a), R * math.sin(a)); cx.set_source_rgba(*INK, 0.55 if q else 0.25); cx.set_line_width(2.5); cx.stroke()
            if nums: b = a + math.pi / 12; text(cx, str(i + 1), R * 0.80 * math.cos(b), R * 0.80 * math.sin(b) + R * 0.055, R * 0.15, INK, 0.8, "c")
        cx.new_path(); cx.arc(0, 0, R, 0, 2 * math.pi); cx.set_source_rgba(*INK, 1); cx.set_line_width(4); cx.stroke()
    pop(cx, x, y, k, d)

# ---------- кърпата, която крие началната сума ----------
def cloth(cx, x, y, w, h, k, label="?", lift=0.0, label2=None, sw=0.0):
    """(x, y) = средата долу; lift 0→1 вдига кърпата и тя изчезва; label2 сменя надписа с sw 0→1"""
    if lift >= 1: return
    a = 1 - ease(max(0, lift * 1.6 - 0.6))
    def d():
        cx.translate(0, -105 * ease(lift)); cx.push_group()
        cx.new_path(); cx.move_to(-w / 2, -6); cx.curve_to(-w * 0.50, -h * 0.55, -w * 0.42, -h, -w * 0.18, -h); cx.curve_to(-w * 0.05, -h * 1.06, w * 0.08, -h * 1.06, w * 0.20, -h); cx.curve_to(w * 0.42, -h, w * 0.50, -h * 0.55, w / 2, -6)
        n = 6
        for i in range(n): x0 = w / 2 - i * w / n; cx.curve_to(x0 - w / n * 0.3, 12, x0 - w / n * 0.7, 12, x0 - w / n, -6)
        cx.close_path(); _fs(cx, VIOLET, 1, 3.5)
        cx.set_line_cap(1)
        for fx in (-0.33, -0.17, 0.17, 0.33): cx.new_path(); cx.move_to(w * fx, -4); cx.curve_to(w * fx, -h * 0.3, w * fx * 0.95, -h * 0.4, w * fx * 0.8, -h * 0.58); cx.set_source_rgba(*mix(VIOLET, INK, 0.45), 0.6); cx.set_line_width(4); cx.stroke()
        if label2 is None: text(cx, label, 0, -h * 0.36, h * 0.55, WHITE, 1, "c")
        else: text(cx, label, 0, -h * 0.36, h * 0.55, WHITE, 1 - min(1, sw * 2), "c"); text(cx, label2, 0, -h * 0.36, h * 0.62, WHITE, max(0, sw * 2 - 1), "c")
        cx.pop_group_to_source(); cx.paint_with_alpha(a)
    pop(cx, x, y, k, d)

def bigarrow(cx, x0, x1, y, k, col, w=34):
    """дебела стрелка между x0 и x1"""
    if k <= 0.01: return
    x1 = lerp(x0, x1, ease(k)); s = 1 if x1 >= x0 else -1
    if abs(x1 - x0) < 34: return
    cx.new_path(); cx.move_to(x0, y - w * 0.28); cx.line_to(x1 - s * 32, y - w * 0.28); cx.line_to(x1 - s * 32, y - w * 0.7); cx.line_to(x1, y); cx.line_to(x1 - s * 32, y + w * 0.7); cx.line_to(x1 - s * 32, y + w * 0.28); cx.line_to(x0, y + w * 0.28); cx.close_path(); _fs(cx, col, 1, 3)

def cross(cx, x, y, r, k, lw=11):
    if k <= 0: return
    cx.set_line_cap(1); cx.set_source_rgba(*BAD, 1); cx.set_line_width(lw)
    a = min(1, k * 2); cx.new_path(); cx.move_to(x - r, y - r); cx.line_to(lerp(x - r, x + r, a), lerp(y - r, y + r, a)); cx.stroke()
    if k > 0.5: b = k * 2 - 1; cx.new_path(); cx.move_to(x + r, y - r); cx.line_to(lerp(x + r, x - r, b), lerp(y - r, y + r, b)); cx.stroke()

def tablet(cx, x, y, w, h, k, steps=(), icon=None):
    """таблет с „Опит на живо“: задача и стъпки, които се отварят една по една"""
    def d():
        cx.new_path(); rrect(cx, -w / 2, -h / 2, w, h, 20); _fs(cx, (0.20, 0.24, 0.32), 1, 3); cx.new_path(); rrect(cx, -w / 2 + 14, -h / 2 + 14, w - 28, h - 28, 10); _fs(cx, PAPER, 1, 2)
        (icon or (lambda: coin(cx, -w / 2 + 48, -h / 2 + 52, 18)))(); cx.set_source_rgba(*INK, 0.55)
        for i, q in enumerate((0.62, 0.42)): rrect(cx, -w / 2 + 78, -h / 2 + 38 + i * 18, (w - 110) * q, 9, 4); cx.fill()
        for i, q in enumerate(steps):
            if q <= 0: continue
            yy = -h / 2 + 88 + i * 42; cx.new_path(); cx.arc(-w / 2 + 48, yy + 10, 13, 0, 2 * math.pi); cx.set_source_rgba(*OK, q); cx.fill(); text(cx, str(i + 1), -w / 2 + 48, yy + 17, 19, WHITE, q, "c")
            cx.set_source_rgba(*OK, 0.45 * q); rrect(cx, -w / 2 + 74, yy + 4, (w - 116) * (0.75, 0.55, 0.88)[i % 3] * ease(q), 12, 5); cx.fill()
    pop(cx, x, y, k, d)
