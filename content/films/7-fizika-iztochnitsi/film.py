# Филмче „Източници на електрично напрежение“ (физика 7 кл., Клет, урок 8, стр. 24–25)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from lines import LINES
from myth import scene_myth, scene_reveal

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Източници на електрично напрежение"
WHITE = (1, 1, 1); ENERGY_C = (0.98, 0.78, 0.20); ZINC = (0.70, 0.72, 0.76); GRAPH = (0.18, 0.18, 0.20); MIXC = (0.55, 0.40, 0.25)
C_GEN, C_BAT = (0.20, 0.50, 0.85), (0.85, 0.40, 0.15)
C_SER, C_PAR = (0.20, 0.60, 0.35), (0.55, 0.30, 0.80)

def _plain(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()
TXT = {lid: _plain(s) for lid, s, _ in LINES}
def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def W(T, k, word, n=1):
    s = TXT[k]; i = -1
    for _ in range(n): i = s.find(_plain(word), i + 1)
    assert i >= 0, (k, word)
    return at(T, k, i / len(s))
from seg_common import make_W
_W, _WB = W, make_W(LINES, {"b3": [(0.07, 3.74, "Енергията тръгва по електропроводи с много високо напрежение."), (4.14, 5.75, "Преди да стигне до дома ти,"), (6.15, 7.91, "напрежението се понижава"), (8.20, 11.09, "и в контакта е двеста и трийсет волта.")]})
def W(T, k, word, n=1): return (_WB if k == "b3" else _W)(T, k, word, n)
def ap(t, t0, d=0.45): return fade(t, t0, d)
def ctext(cx, s, x, y, size, col, k): text(cx, s, x, y, size, col, k, "c")
def card(cx, x, y, w, h, col, k, fill=0.08):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, fill * k); rrect(cx, x, y, w, h, 16); cx.fill()
    cx.set_source_rgba(*col, 0.65 * k); cx.set_line_width(3); rrect(cx, x, y, w, h, 16); cx.stroke()

# ---------- рисунки ----------
def cell(cx, x, y, k, w=120, h=46, label="1,5 V", vertical=False, flip=False):
    """батерия-цилиндър: + е малкото копче; хоризонтално копчето е вдясно (flip → вляво), вертикално — отгоре"""
    if k <= 0: return
    cx.save(); cx.translate(x, y)
    if vertical: cx.rotate(-math.pi / 2)
    if flip: cx.scale(-1, 1)
    cx.new_path(); cx.set_source_rgba(0.20, 0.35, 0.65, k); rrect(cx, -w / 2, -h / 2, w * 0.62, h, 8); cx.fill()
    cx.set_source_rgba(0.85, 0.40, 0.15, k); rrect(cx, -w / 2 + w * 0.55, -h / 2, w * 0.45 - 6, h, 8); cx.fill()
    cx.set_source_rgba(0.75, 0.75, 0.78, k); cx.rectangle(w / 2 - 6, -h * 0.2, 8, h * 0.4); cx.fill()
    cx.restore()
    if vertical:
        text(cx, "+", x, y - w / 2 - 8, 24, BAD, k, "c"); text(cx, "−", x, y + w / 2 + 26, 26, BLUE, k, "c")
        if label: text(cx, label, x + h / 2 + 8, y + 8, 20, INK, k)
    else:
        sx = 1 if not flip else -1
        text(cx, "+", x + sx * (w / 2 + 14), y + 8, 24, BAD, k, "c"); text(cx, "−", x - sx * (w / 2 + 14), y + 9, 26, BLUE, k, "c")
        if label: text(cx, label, x, y - h / 2 - 10, 20, INK, k, "c")

def lamp(cx, x, y, k, glow=0.0, r=30):
    if k <= 0: return
    if glow > 0:
        for i in range(6, 0, -1):
            cx.new_path(); cx.set_source_rgba(*ENERGY_C, 0.08 * glow * k); cx.arc(x, y, r + i * 12 * glow, 0, 2 * math.pi); cx.fill()
    cx.new_path(); cx.set_source_rgba(*mix((1, 1, 1), (1, 0.93, 0.55), glow), k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    d = r * 0.7; cx.move_to(x - d, y - d); cx.line_to(x + d, y + d); cx.move_to(x + d, y - d); cx.line_to(x - d, y + d); cx.stroke()

def meter(cx, x, y, k, val="", col=VIOLET, r=34):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    text(cx, "V", x, y + 12, 32, col, k, "c")
    if val:
        cx.new_path(); cx.set_source_rgba(0.12, 0.14, 0.12, k); rrect(cx, x - 60, y + r + 10, 120, 44, 8); cx.fill()
        text(cx, val, x, y + r + 42, 28, (0.45, 1, 0.45), k, "c")

def wire(cx, pts, k, col=INK, lw=4):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.set_line_join(1); cx.move_to(*pts[0])
    for p in pts[1:]: cx.line_to(*p)
    cx.stroke()

def flashlight(cx, x, y, k, n=2, glow=0.0, s=1.0):
    if k <= 0: return
    L = 150 * n * s
    cx.new_path(); cx.set_source_rgba(0.80, 0.82, 0.86, 0.6 * k); rrect(cx, x - 20, y - 40 * s, L + 40, 80 * s, 20); cx.fill()
    cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); rrect(cx, x - 20, y - 40 * s, L + 40, 80 * s, 20); cx.stroke()
    for i in range(n): cell(cx, x + 75 * s + i * 150 * s, y, k, 130 * s, 50 * s, "1,5 V")
    hx = x + L + 20
    cx.new_path(); cx.set_source_rgba(0.70, 0.72, 0.76, k); cx.move_to(hx, y - 40 * s); cx.line_to(hx + 70 * s, y - 75 * s); cx.line_to(hx + 70 * s, y + 75 * s); cx.line_to(hx, y + 40 * s); cx.close_path(); cx.fill()
    if glow > 0:
        cx.new_path(); cx.set_source_rgba(*ENERGY_C, 0.35 * glow * k); cx.move_to(hx + 70 * s, y - 75 * s); cx.line_to(hx + 300 * s, y - 150 * s); cx.line_to(hx + 300 * s, y + 150 * s); cx.line_to(hx + 70 * s, y + 75 * s); cx.close_path(); cx.fill()

def turbine(cx, x, y, k, ang, s=1.0, tower=True):
    if k <= 0: return
    if tower:
        cx.new_path(); cx.set_source_rgba(0.85, 0.86, 0.88, k); cx.move_to(x - 8 * s, y); cx.line_to(x - 14 * s, y + 220 * s); cx.line_to(x + 14 * s, y + 220 * s); cx.line_to(x + 8 * s, y); cx.close_path(); cx.fill()
        cx.set_source_rgba(*INK, 0.3 * k); cx.set_line_width(2); cx.stroke()
    for i in range(3):
        a = ang + i * 2 * math.pi / 3
        cx.save(); cx.translate(x, y); cx.rotate(a); cx.new_path(); cx.set_source_rgba(0.95, 0.96, 0.97, k)
        cx.move_to(0, -6 * s); cx.curve_to(40 * s, -16 * s, 100 * s, -8 * s, 120 * s, 0); cx.curve_to(100 * s, 8 * s, 40 * s, 10 * s, 0, 6 * s); cx.close_path(); cx.fill_preserve()
        cx.set_source_rgba(*INK, 0.45 * k); cx.set_line_width(2); cx.stroke(); cx.restore()
    cx.new_path(); cx.set_source_rgba(*C_GEN, k); cx.arc(x, y, 12 * s, 0, 2 * math.pi); cx.fill()

def generator(cx, x, y, k, ang, s=1.0):
    """статор (сив пръстен) и въртящ се ротор (магнит N/S)"""
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.75, 0.76, 0.80, k); cx.arc(x, y, 110 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*PAPER, k); cx.arc(x, y, 80 * s, 0, 2 * math.pi); cx.fill()
    cx.save(); cx.translate(x, y); cx.rotate(ang)
    cx.new_path(); cx.set_source_rgba(0.85, 0.25, 0.22, k); rrect(cx, -70 * s, -22 * s, 70 * s, 44 * s, 8); cx.fill()
    cx.set_source_rgba(0.20, 0.40, 0.80, k); rrect(cx, 0, -22 * s, 70 * s, 44 * s, 8); cx.fill()
    text(cx, "N", -38 * s, 10 * s, 26 * s, WHITE, k, "c"); text(cx, "S", 38 * s, 10 * s, 26 * s, WHITE, k, "c")
    cx.restore()
    cx.new_path(); cx.set_source_rgba(*INK, k); cx.arc(x, y, 8 * s, 0, 2 * math.pi); cx.fill()

def flame(cx, x, y, s, k):
    if k <= 0: return
    for col, sc in (((0.95, 0.45, 0.10), 1.0), ((0.99, 0.80, 0.20), 0.6)):
        cx.new_path(); cx.set_source_rgba(*col, k); cx.move_to(x, y - 0.55 * s * sc)
        cx.curve_to(x + 0.45 * s * sc, y - 0.1 * s * sc, x + 0.35 * s * sc, y + 0.4 * s * sc, x, y + 0.4 * s * sc)
        cx.curve_to(x - 0.35 * s * sc, y + 0.4 * s * sc, x - 0.45 * s * sc, y - 0.1 * s * sc, x, y - 0.55 * s * sc); cx.fill()

def dam(cx, x, y, s, k, t):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.55, 0.75, 0.95, k); cx.rectangle(x - 0.5 * s, y - 0.3 * s, 0.45 * s, 0.7 * s); cx.fill()
    cx.set_source_rgba(0.70, 0.70, 0.72, k); cx.move_to(x - 0.05 * s, y - 0.4 * s); cx.line_to(x + 0.1 * s, y - 0.4 * s); cx.line_to(x + 0.2 * s, y + 0.4 * s); cx.line_to(x - 0.05 * s, y + 0.4 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.35, 0.60, 0.90, k); cx.set_line_width(5)
    for i in range(3):
        f = ((t * 0.8 + i / 3) % 1)
        cx.new_path(); cx.arc(x + 0.2 * s + 0.25 * s * f, y + 0.25 * s + 0.1 * s * f, 6, 0, 2 * math.pi); cx.fill()

def pylon(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.40, 0.42, 0.46, k); cx.set_line_width(3)
    cx.move_to(x - 0.25 * s, y + 0.5 * s); cx.line_to(x, y - 0.5 * s); cx.line_to(x + 0.25 * s, y + 0.5 * s)
    cx.move_to(x - 0.35 * s, y - 0.3 * s); cx.line_to(x + 0.35 * s, y - 0.3 * s); cx.move_to(x - 0.25 * s, y - 0.1 * s); cx.line_to(x + 0.25 * s, y - 0.1 * s)
    cx.move_to(x - 0.15 * s, y + 0.15 * s); cx.line_to(x + 0.15 * s, y - 0.15 * s); cx.move_to(x + 0.15 * s, y + 0.15 * s); cx.line_to(x - 0.15 * s, y - 0.15 * s); cx.stroke()

def house(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.95, 0.90, 0.80, k); cx.rectangle(x - 0.45 * s, y - 0.1 * s, 0.9 * s, 0.6 * s); cx.fill()
    cx.set_source_rgba(0.70, 0.30, 0.25, k); cx.move_to(x - 0.55 * s, y - 0.1 * s); cx.line_to(x, y - 0.5 * s); cx.line_to(x + 0.55 * s, y - 0.1 * s); cx.close_path(); cx.fill()
    # контакт
    cx.set_source_rgba(1, 1, 1, k); cx.arc(x, y + 0.22 * s, 0.16 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.arc(x, y + 0.22 * s, 0.16 * s, 0, 2 * math.pi); cx.stroke()
    cx.arc(x - 0.06 * s, y + 0.22 * s, 0.025 * s, 0, 2 * math.pi); cx.fill(); cx.new_path(); cx.arc(x + 0.06 * s, y + 0.22 * s, 0.025 * s, 0, 2 * math.pi); cx.fill()

def transformer(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.55, 0.58, 0.55, k); rrect(cx, x - 0.4 * s, y - 0.3 * s, 0.8 * s, 0.7 * s, 6); cx.fill()
    cx.set_source_rgba(0.95, 0.80, 0.10, k); cx.move_to(x, y - 0.15 * s); cx.line_to(x - 0.1 * s, y + 0.05 * s); cx.line_to(x + 0.03 * s, y + 0.05 * s); cx.line_to(x - 0.05 * s, y + 0.25 * s)
    cx.line_to(x + 0.12 * s, y - 0.02 * s); cx.line_to(x, y - 0.02 * s); cx.close_path(); cx.fill()

def battery_cut(cx, x, y, s, k, kl):
    """разрез на сух елемент: цинков цилиндър, смес, графитна пръчка"""
    if k <= 0: return
    w, h = 0.6 * s, 1.1 * s
    cx.new_path(); cx.set_source_rgba(*ZINC, k); rrect(cx, x - w / 2, y - h / 2, w, h, 10); cx.fill()
    cx.set_source_rgba(*MIXC, k); rrect(cx, x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 28, 8); cx.fill()
    cx.set_source_rgba(*GRAPH, k); rrect(cx, x - 12, y - h / 2 - 10, 24, h - 30, 6); cx.fill()
    cx.set_source_rgba(0.80, 0.80, 0.82, k); cx.rectangle(x - 18, y - h / 2 - 22, 36, 14); cx.fill()
    for i, (s_, yy, w_) in enumerate((("графитна пръчка (+)", y - h / 2 + 20, "графитната"), ("смес", y + 0.1 * h, None), ("цинков цилиндър (−)", y + h / 2 - 30, "цинковият"))):
        kk = kl[i]
        if kk <= 0: continue
        cx.new_path(); cx.set_source_rgba(*INK, kk); cx.set_line_width(2)
        x0 = x + (0 if i == 0 else (w / 2 - 25 if i == 1 else w / 2 - 6)); cx.move_to(x0, yy); cx.line_to(x + w / 2 + 60, yy); cx.stroke()
        text(cx, s_, x + w / 2 + 70, yy + 8, 24, (BAD if i == 0 else (BLUE if i == 2 else MUTED)), kk)

def car_batt(cx, x, y, s, k, n=6, lit=-1):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.20, 0.22, 0.26, k); rrect(cx, x - 0.5 * s, y - 0.3 * s, s, 0.6 * s, 10); cx.fill()
    for i in range(n):
        cx.new_path(); cx.set_source_rgba(*(ENERGY_C if i == lit else (0.45, 0.48, 0.55)), k)
        rrect(cx, x - 0.46 * s + i * 0.92 * s / n + 3, y - 0.24 * s, 0.92 * s / n - 6, 0.48 * s, 6); cx.fill()
    cx.set_source_rgba(*BAD, k); cx.rectangle(x - 0.4 * s, y - 0.38 * s, 0.1 * s, 0.08 * s); cx.fill()
    cx.set_source_rgba(*BLUE, k); cx.rectangle(x + 0.3 * s, y - 0.38 * s, 0.1 * s, 0.08 * s); cx.fill()

def phone(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.20, 0.22, 0.28, k); rrect(cx, x - 0.25 * s, y - 0.48 * s, 0.5 * s, 0.96 * s, 10); cx.fill()
    cx.set_source_rgba(0.55, 0.80, 0.98, k); cx.rectangle(x - 0.2 * s, y - 0.4 * s, 0.4 * s, 0.76 * s); cx.fill()

def laptop(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.25, 0.27, 0.32, k); rrect(cx, x - 0.4 * s, y - 0.45 * s, 0.8 * s, 0.55 * s, 6); cx.fill()
    cx.set_source_rgba(0.55, 0.80, 0.98, k); cx.rectangle(x - 0.35 * s, y - 0.4 * s, 0.7 * s, 0.45 * s); cx.fill()
    cx.set_source_rgba(0.55, 0.57, 0.62, k); cx.move_to(x - 0.5 * s, y + 0.2 * s); cx.line_to(x + 0.5 * s, y + 0.2 * s); cx.line_to(x + 0.42 * s, y + 0.1 * s); cx.line_to(x - 0.42 * s, y + 0.1 * s); cx.close_path(); cx.fill()

def car(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.85, 0.25, 0.22, k); rrect(cx, x - 0.5 * s, y - 0.08 * s, s, 0.3 * s, 0.08 * s); cx.fill()
    cx.move_to(x - 0.3 * s, y - 0.06 * s); cx.line_to(x - 0.18 * s, y - 0.3 * s); cx.line_to(x + 0.2 * s, y - 0.3 * s); cx.line_to(x + 0.32 * s, y - 0.06 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.80, 0.90, 0.97, k); cx.move_to(x - 0.22 * s, y - 0.08 * s); cx.line_to(x - 0.14 * s, y - 0.25 * s); cx.line_to(x + 0.16 * s, y - 0.25 * s); cx.line_to(x + 0.24 * s, y - 0.08 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.15, 0.15, 0.18, k)
    for dx in (-0.28, 0.28): cx.new_path(); cx.arc(x + dx * s, y + 0.22 * s, 0.12 * s, 0, 2 * math.pi); cx.fill()

def bolt(cx, x, y, s, k, col=ENERGY_C):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.move_to(x + 0.1 * s, y - 0.5 * s); cx.line_to(x - 0.25 * s, y + 0.05 * s); cx.line_to(x, y + 0.05 * s)
    cx.line_to(x - 0.1 * s, y + 0.5 * s); cx.line_to(x + 0.25 * s, y - 0.08 * s); cx.line_to(x, y - 0.08 * s); cx.close_path(); cx.fill()

def flask(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.55, 0.80, 0.45, k); cx.move_to(x - 0.12 * s, y - 0.45 * s); cx.line_to(x - 0.12 * s, y - 0.1 * s); cx.line_to(x - 0.4 * s, y + 0.4 * s)
    cx.line_to(x + 0.4 * s, y + 0.4 * s); cx.line_to(x + 0.12 * s, y - 0.1 * s); cx.line_to(x + 0.12 * s, y - 0.45 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(1, 1, 1, 0.7 * k)
    for dx, dy, r in ((-0.1, 0.25, 0.05), (0.08, 0.15, 0.04), (0.15, 0.3, 0.03)): cx.new_path(); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); cx.fill()

def flowarrow(cx, x0, x1, y, k, col=ACCENT):
    if k > 0: arrow(cx, x0, y, x0 + (x1 - x0) * k, y, k, col, 6)

def countdown(cx, t, c0, c1, kr, Xc, Yc, R=36):
    if kr <= 0: return
    cx.new_path(); cx.set_source_rgba(*LINE, kr); cx.set_line_width(8); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
    if t >= c0:
        f = min(1, (t - c0) / (c1 - c0))
        cx.new_path(); cx.set_source_rgba(*VIOLET, kr); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
        text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 12, 32, VIOLET, kr, "c")

def defbox(cx, s, y, k, col=BLUE, size=27):
    if k <= 0: return
    lines = wrap(cx, s, 1040, size); h = 34 + len(lines) * (size + 10)
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); rrect(cx, 100, y, 1080, h, 18); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); rrect(cx, 100, y, 1080, h, 18); cx.stroke()
    for i, ln in enumerate(lines): text(cx, ln, 640, y + 22 + size + i * (size + 10), size, INK, k, "c")

# ---------- сцени ----------
def fridge(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.92, 0.94, 0.96, k); rrect(cx, x - 0.3 * s, y - 0.5 * s, 0.6 * s, s, 10); cx.fill()
    cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(3); rrect(cx, x - 0.3 * s, y - 0.5 * s, 0.6 * s, s, 10); cx.stroke()
    cx.move_to(x - 0.3 * s, y - 0.15 * s); cx.line_to(x + 0.3 * s, y - 0.15 * s); cx.stroke()
    cx.set_line_width(6); cx.move_to(x + 0.2 * s, y - 0.4 * s); cx.line_to(x + 0.2 * s, y - 0.25 * s); cx.move_to(x + 0.2 * s, y - 0.05 * s); cx.line_to(x + 0.2 * s, y + 0.15 * s); cx.stroke()

def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    ctext(cx, "Колко неща около теб работят с ток?", 640, 175, 32, INK, ap(t, W(T, "a0", "огледай")))
    off = ap(t, W(T, "a0", "изчезне"))
    items = [("лампата", lambda k: lamp(cx, 230, 330, k, k * (1 - off))), ("хладилникът", lambda k: fridge(cx, 500, 330, 200, k)),
             ("телефонът", lambda k: phone(cx, 770, 330, 180, k)), ("колата", lambda k: car(cx, 1040, 340, 220, k))]
    for w, fn in items:
        kk = ap(t, W(T, "a0", w)); fn(kk * (1 - 0.6 * off))
    ctext(cx, "без ток светът спира", 640, 490, 30, BAD, off * (1 - ap(t, W(T, "a0", "източник"))))
    kq = ap(t, W(T, "a0", "източник"))
    ctext(cx, "Откъде идва токът?", 640, 500, 40, VIOLET, kq)
    ctext(cx, "източник на напрежение", 640, 560, 30, ACCENT, kq)
    kp = ap(t, W(T, "a0", "днес"))
    for i, (w, s_) in enumerate((("какви", "какви са"), ("работят", "как работят"), ("свързваме", "как се свързват"))):
        kk = ap(t, W(T, "a0", w)); text(cx, "• " + s_, 380 + i * 230, 640, 26, INK, kk * kp)

def scene_intro(cx, t, T):
    header(cx, SUBJ, TITLE, "Откъде идва напрежението")
    if t < T["a2"][0] - 0.2:
        kf = ap(t, W(T, "a1", "фенерчето")); flashlight(cx, 120, 330, kf, 2, kf * 0.9, 0.8)
        ks = ap(t, W(T, "a1", "контакта")); house(cx, 900, 360, 260, ks)
        if ks > 0: wire(cx, [(900, 417), (900, 470), (1120, 470), (1120, 330)], ks, INK, 3)
        lamp(cx, 1120, 300, ks, ks)
        ctext(cx, "източник на напрежение", 640, 620, 34, ACCENT, ap(t, W(T, "a1", "източник")))
        return
    kg = ap(t, W(T, "a2", "генератори")); kb = ap(t, W(T, "a2", "батерии"))
    ctext(cx, "Източници на електрично напрежение", 640, 175, 32, INK, ap(t, T["a2"][0]))
    card(cx, 140, 230, 460, 400, C_GEN, kg); ctext(cx, "генератори", 370, 285, 34, C_GEN, kg); generator(cx, 370, 450, kg, t * 2, 1.0)
    card(cx, 680, 230, 460, 400, C_BAT, kb); ctext(cx, "батерии", 910, 285, 34, C_BAT, kb)
    for i in range(3): cell(cx, 910, 380 + i * 80, kb, 170, 54, "")

def scene_gen(cx, t, T):
    header(cx, SUBJ, TITLE, "Електрически генератори")
    if t < T["b2"][0] - 0.2:
        kr = ap(t, W(T, "b1", "ротор"))
        spin = ap(t, W(T, "b1", "върти"), 1.0)
        ang = 0 if spin == 0 else (t - W(T, "b1", "върти")) * 3.0 * spin
        generator(cx, 380, 420, ap(t, T["b1"][0]), ang, 1.4)
        text(cx, "ротор", 560, 300, 32, BAD, kr); arrow(cx, 555, 310, 450, 390, kr, BAD, 4)
        text(cx, "движеща се част", 560, 340, 24, MUTED, kr)
        ke = ap(t, W(T, "b1", "превръща"))
        if ke > 0:
            text(cx, "движение", 720, 520, 28, INK, ke); flowarrow(cx, 870, 960, 510, ke); bolt(cx, 1010, 505, 80, ke)
            text(cx, "електрична енергия", 820, 590, 28, ACCENT, ap(t, W(T, "b1", "електрична")))
        return
    if t < T["b3"][0] - 0.2:
        ctext(cx, "Генератори в електроцентралите", 640, 175, 30, C_GEN, ap(t, W(T, "b2", "генератори")))
        kw = ap(t, W(T, "b2", "вятъра")); kv = ap(t, W(T, "b2", "водата")); kg = ap(t, W(T, "b2", "горивата"))
        card(cx, 90, 220, 340, 420, C_GEN, kw); turbine(cx, 260, 340, kw, t * 2.2, 0.9); ctext(cx, "вятър", 260, 610, 28, INK, kw)
        card(cx, 470, 220, 340, 420, C_GEN, kv); dam(cx, 640, 420, 260, kv, t); ctext(cx, "вода", 640, 580, 28, INK, kv); ctext(cx, "ВЕЦ", 640, 612, 22, MUTED, kv)
        card(cx, 850, 220, 340, 420, C_GEN, kg); flame(cx, 1020, 420, 180, kg); ctext(cx, "горива", 1020, 580, 28, INK, kg); ctext(cx, "ТЕЦ", 1020, 612, 22, MUTED, kg)
        return
    # b3: път до дома
    k = ap(t, T["b3"][0])
    generator(cx, 150, 400, k, t * 3, 0.55); ctext(cx, "централа", 150, 500, 22, MUTED, k)
    kp = ap(t, W(T, "b3", "електропроводи"))
    for i in range(4): pylon(cx, 330 + i * 140, 380, 140, kp)
    if kp > 0:
        cx.new_path(); cx.set_source_rgba(*INK, kp); cx.set_line_width(2)
        for yy in (338, 366):
            cx.move_to(210, 400 if yy == 338 else 404)
            for i in range(4): cx.curve_to(330 + i * 140 - 70, yy + 18, 330 + i * 140 - 30, yy + 10, 330 + i * 140, yy)
            cx.stroke()
        ctext(cx, "много високо напрежение", 540, 270, 26, BAD, ap(t, W(T, "b3", "високо")))
    kt = ap(t, W(T, "b3", "понижава"))
    transformer(cx, 900, 400, 110, kt); ctext(cx, "понижава се", 900, 500, 24, OK, kt)
    if kt > 0: wire(cx, [(800, 366), (860, 380)], kt, INK, 2); wire(cx, [(945, 400), (1030, 420)], kt, INK, 2)
    kh = ap(t, W(T, "b3", "контакта")); house(cx, 1110, 420, 190, kh)
    ctext(cx, "230 V", 1110, 580, 44, ACCENT, ap(t, W(T, "b3", "двеста")))

def scene_bat(cx, t, T):
    header(cx, SUBJ, TITLE, "Батерии")
    if t < T["c3"][0] - 0.2:
        k = ap(t, T["c1"][0])
        kl = [ap(t, W(T, "c2", "графитната")), ap(t, W(T, "c2", "графитната") + 0.6), ap(t, W(T, "c2", "цинковият"))]
        battery_cut(cx, 300, 420, 360, k, kl)
        text(cx, "няма движещи се части", 640, 200, 28, MUTED, ap(t, W(T, "c1", "няма")))
        kc = ap(t, W(T, "c1", "химични"))
        if kc > 0:
            flask(cx, 700, 300, 80, kc); text(cx, "химична енергия", 600, 370, 24, OK, kc)
            ke = ap(t, W(T, "c1", "превръща")); flowarrow(cx, 860, 960, 300, ke); bolt(cx, 1010, 300, 80, ke); text(cx, "електрична", 960, 370, 24, ACCENT, ke)
        kv = ap(t, W(T, "c2", "напрежението"))
        meter(cx, 1040, 560, kv, "1,5 V")
        return
    ctext(cx, "Акумулатори — зареждат се много пъти", 640, 175, 30, C_BAT, ap(t, W(T, "c3", "акумулаторите")))
    kx = ap(t, W(T, "c3", "изтощават"))
    cell(cx, 220, 300, kx, 160, 56, ""); ctext(cx, "изтощава се → нова", 220, 380, 22, MUTED, kx)
    for x, w, fn in ((520, "колата", car), (790, "телефона", phone), (1060, "лаптопа", laptop)):
        kk = ap(t, W(T, "c3", w)); fn(cx, x, 300, 160, kk)
    kz = ap(t, W(T, "c3", "зареждане"))
    if kz > 0:
        bolt(cx, 440, 530, 80, kz); text(cx, "зареждане", 380, 610, 24, ACCENT, kz)
        flowarrow(cx, 520, 700, 530, ap(t, W(T, "c3", "обратна")), OK); flask(cx, 760, 530, 80, ap(t, W(T, "c3", "химична")))
        text(cx, "обратна посока", 520, 600, 22, MUTED, ap(t, W(T, "c3", "обратна")))
        text(cx, "електрична → химична", 820, 545, 26, OK, ap(t, W(T, "c3", "химична")))

def series_row(cx, x, y, n, k, kmeter=0.0, val=""):
    """n батерии една след друга (+ към −), волтметър под тях"""
    w = 150
    for i in range(n): cell(cx, x + i * (w + 30), y, k, w, 52)
    x0 = x - w / 2 - 20; x1 = x + (n - 1) * (w + 30) + w / 2 + 20
    for i in range(n - 1): wire(cx, [(x + i * (w + 30) + w / 2 + 2, y), (x + (i + 1) * (w + 30) - w / 2 - 2, y)], k, BAD, 5)
    if kmeter > 0:
        wire(cx, [(x0, y), (x0 - 20, y), (x0 - 20, y + 140), ((x0 + x1) / 2 - 34, y + 140)], kmeter)
        wire(cx, [(x1, y), (x1 + 20, y), (x1 + 20, y + 140), ((x0 + x1) / 2 + 34, y + 140)], kmeter)
        meter(cx, (x0 + x1) / 2, y + 140, kmeter, val)

def parallel_col(cx, x, y, n, k, kmeter=0.0, val="", lampk=0.0, glow=0.0, t=0.0, dots=0.0):
    """n вертикални батерии една до друга; горните (+) и долните (−) полюси — на обща шина"""
    dx = 120; xs = [x + i * dx for i in range(n)]
    for xx in xs: cell(cx, xx, y, k, 130, 50, "", vertical=True)
    top, bot = y - 95, y + 95
    if k > 0:
        wire(cx, [(xs[0], top), (xs[-1], top)], k, BAD, 5); wire(cx, [(xs[0], bot), (xs[-1], bot)], k, BLUE, 5)
        for xx in xs: wire(cx, [(xx, top), (xx, y - 68)], k, BAD, 5); wire(cx, [(xx, bot), (xx, y + 68)], k, BLUE, 5)
    xr = xs[-1] + 200
    if kmeter > 0:
        wire(cx, [(xs[-1], top), (xr, top), (xr, y - 34)], kmeter); wire(cx, [(xs[-1], bot), (xr, bot), (xr, y + 34)], kmeter)
        meter(cx, xr, y, kmeter, val)
    if lampk > 0:
        wire(cx, [(xs[-1], top), (xr, top), (xr, y - 30)], lampk); wire(cx, [(xs[-1], bot), (xr, bot), (xr, y + 30)], lampk)
        lamp(cx, xr, y, lampk, glow)
        if dots > 0:
            for i, xx in enumerate(xs):
                f = (t * 0.7 + i * 0.13) % 1
                cx.new_path(); cx.set_source_rgba(*ENERGY_C, dots); cx.arc(xx, lerp(y - 70, top, f), 8, 0, 2 * math.pi); cx.fill()
                cx.new_path(); cx.arc(lerp(xx, xr, f), top, 8, 0, 2 * math.pi); cx.fill()
    return xr

def scene_series(cx, t, T):
    header(cx, SUBJ, TITLE, "Последователно свързване")
    if t < T["d2"][0] - 0.2:
        k = ap(t, T["d1"][0])
        ctext(cx, "Фенерчето иска 3 V", 640, 175, 32, INK, ap(t, W(T, "d1", "три")))
        cell(cx, 640, 270, ap(t, W(T, "d1", "една батерия")), 170, 56, "1,5 V")
        kt = ap(t, W(T, "d1", "свързваме"))
        flashlight(cx, 330, 470, kt, 2, ap(t, W(T, "d1", "последователно")), 1.0)
        kpl = ap(t, W(T, "d1", "плюсът"))
        if kpl > 0:
            x = 330 + 150 + 4
            cx.new_path(); cx.set_source_rgba(*BAD, kpl); cx.set_line_width(4); cx.arc(x, 470, 34, 0, 2 * math.pi); cx.stroke()
            text(cx, "+ към −", x, 590, 28, BAD, kpl, "c")
        ctext(cx, "последователно свързване", 640, 670, 32, C_SER, ap(t, W(T, "d1", "последователно")))
        return
    defbox(cx, "При последователно свързване на източници напрежението е сума от напреженията на отделните източници.", 130, ap(t, W(T, "d2", "запиши")), C_SER, 26)
    k2 = ap(t, W(T, "d2", "един и половина плюс"))
    k3 = ap(t, W(T, "d2", "три батерии"))
    if k3 == 0:
        series_row(cx, 470, 360, 2, k2, k2, "3 V")
        eq(cx, [("1,5 V + 1,5 V = 3 V", {"a": ap(t, W(T, "d2", "прави"))})], 640, 640, 36, t)
    else:
        series_row(cx, 330, 360, 3, k3, k3, "4,5 V")
        eq(cx, [("1,5 V + 1,5 V + 1,5 V = 4,5 V", {"a": ap(t, W(T, "d2", "четири"))})], 640, 640, 36, t)

def scene_parallel(cx, t, T):
    header(cx, SUBJ, TITLE, "Успоредно свързване")
    if t < T["e2"][0] - 0.2:
        k = ap(t, W(T, "e1", "успоредно"))
        parallel_col(cx, 400, 400, 3, k)
        kp = ap(t, W(T, "e1", "плюс с плюс")); km = ap(t, W(T, "e1", "минус с минус"))
        text(cx, "плюс с плюс", 780, 310, 30, BAD, kp); text(cx, "минус с минус", 780, 500, 30, BLUE, km)
        ctext(cx, "еднаквите полюси се съединяват", 640, 640, 30, C_PAR, ap(t, W(T, "e1", "еднаквите")))
        return
    if t < T["e3"][0] - 0.2:
        defbox(cx, "При успоредно свързване на еднакви източници напрежението е равно на напрежението на един източник.", 130, ap(t, W(T, "e2", "запиши")), C_PAR, 26)
        kk = ap(t, W(T, "e2", "три батерии"))
        parallel_col(cx, 330, 440, 3, kk, kk, "1,5 V")
        text(cx, "пак 1,5 V", 900, 450, 36, C_PAR, ap(t, W(T, "e2", "пак")))
        return
    kq = ap(t, W(T, "e3", "ползата"))
    ctext(cx, "Каква е ползата?", 640, 175, 34, INK, kq)
    kd = ap(t, W(T, "e3", "всички"))
    parallel_col(cx, 330, 420, 3, 1, 0, "", 1, kd, t, kd)
    text(cx, "токът идва от всички батерии", 830, 380, 26, C_PAR, kd)
    text(cx, "работят по-дълго", 830, 440, 30, OK, ap(t, W(T, "e3", "по-дълго")))

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2)
    text(cx, "Някой е решил така:", 140, 175, 26, MUTED, k)
    parallel_col(cx, 220, 380, 3, k, k, "?" if t < T["i2"][0] else "1,5 V")
    eq(cx, [("3 · 1,5 V = 4,5 V", {"strike": ap(t, at(T, "i2", 0.02))})], 940, 300, 40, t)
    k2 = ap(t, T["i2"][0])
    if k2 > 0:
        ctext(cx, "Грешно!", 940, 400, 60, BAD, k2)
        ctext(cx, "Събират се само", 940, 470, 28, OK, ap(t, W(T, "i2", "само")))
        ctext(cx, "при последователно.", 940, 505, 28, OK, ap(t, W(T, "i2", "последователно")))
        ctext(cx, "Успоредно: 1,5 V", 940, 570, 32, OK, ap(t, W(T, "i2", "при успоредно")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    k = ap(t, W(T, "s1", "акумулаторът"))
    car_batt(cx, 640, 350, 440, k, 6, -1 if t < T["s2"][0] else int((t - T["s2"][0]) * 2) % 6)
    for i in range(6): ctext(cx, str(i + 1), 640 - 440 * 0.46 + i * 440 * 0.92 / 6 + 440 * 0.92 / 12, 362, 30, WHITE, ap(t, W(T, "s1", "шест")))
    ctext(cx, "6 еднакви клетки, последователно", 640, 175, 28, INK, ap(t, W(T, "s1", "шест")))
    ctext(cx, "12 V", 640, 540, 44, ACCENT, ap(t, W(T, "s1", "дванайсет")))
    ctext(cx, "Колко волта дава една клетка?", 640, 595, 32, VIOLET, ap(t, W(T, "s1", "колко")))
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1170, 600)
    ka = ap(t, T["s2"][0])
    if ka > 0:
        eq(cx, [("§12 V|6", {"a": ka}), (" = 2 V", {"a": ap(t, W(T, "s2", "два"))})], 640, 675, 36, t)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("Източници", "генератори и батерии", C_GEN, "генератори"), ("Последователно", "напреженията се събират", C_SER, "последователно"),
            ("Успоредно", "същото напрежение, работят по-дълго", C_PAR, "успоредно")]
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, "x1", w))
        cx.new_path(); cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 160, 170 + i * 100, 960, 80, 16); cx.fill()
        text(cx, a, 200, 222 + i * 100, 32, col, kk); text(cx, b, 1080, 222 + i * 100, 26, INK, kk, "r")
    ctext(cx, "Сега е твой ред!", 640, 620, 64, VIOLET, ap(t, W(T, "x1", "сега")))

SCENES = [(["a0"], scene_overture), (["a1", "a2"], scene_intro), (["m1"], scene_myth), (["b1", "b2", "b3"], scene_gen), (["c1", "c2", "c3"], scene_bat), (["d1", "d2"], scene_series),
          (["e1", "e2", "e3"], scene_parallel), (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["m2"], scene_reveal), (["x1"], scene_end)]

if __name__ == "__main__":
    if os.environ.get("FAKE"):
        tl, t0 = [], 0.8
        for lid, s, extra in LINES: d = len(s) * 0.065; tl.append((lid, t0, t0 + d)); t0 += d + 0.6 + extra
        total = t0
    else:
        tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        if sys.argv[1] == "tl":
            for x in tl: print(x[0], "%d:%02d" % (x[1] // 60, x[1] % 60))
        else: render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
