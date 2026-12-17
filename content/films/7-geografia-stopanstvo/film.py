# Филмче „Стопанство на Европа и на Балканския полуостров“ (география 7 кл., Анубис/Клет, уроци 26–27, стр. 52–55)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; FAKE=1 — преглед без глас
import math, os, sys, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "7-geografia-politicheska-karta")); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from lines import LINES
import geo

SUBJ, TITLE = "География и икономика · 7. клас", "Стопанство на Европа и на Балканите"
SEA = (0.83, 0.90, 0.96); GRAYL = (0.88, 0.87, 0.84); WHITE = (1, 1, 1)
GOLD = (0.98, 0.80, 0.25); RED = (0.85, 0.25, 0.22); BROWN = (0.55, 0.38, 0.22); DARK = (0.25, 0.25, 0.28)
C_DOB = (0.20, 0.58, 0.30); C_PRE = (0.85, 0.45, 0.10); C_OBS = (0.20, 0.45, 0.85)   # трите групи дейности

EU = ["Austria", "Belgium", "Bulgaria", "Croatia", "Cyprus", "Czechia", "Denmark", "Estonia", "Finland", "France", "Germany", "Greece", "Hungary", "Ireland", "Italy",
      "Latvia", "Lithuania", "Luxembourg", "Malta", "Netherlands", "Poland", "Portugal", "Romania", "Slovakia", "Slovenia", "Spain", "Sweden"]
EUROPE = EU + ["United Kingdom", "Norway", "Iceland", "Switzerland", "Liechtenstein", "Andorra", "Monaco", "San Marino", "Vatican", "Albania", "Montenegro", "Serbia",
               "Kosovo", "Bosnia and Herz.", "Macedonia", "Moldova", "Ukraine", "Belarus", "Russia", "Turkey"]
BACK = ["Morocco", "Algeria", "Tunisia", "Libya", "Egypt", "Syria", "Iraq", "Iran", "Kazakhstan", "Georgia", "Armenia", "Azerbaijan", "Lebanon", "Israel", "Jordan",
        "Saudi Arabia", "N. Cyprus", "Greenland", "Palestine", "Uzbekistan", "Turkmenistan", "Kuwait"]
EAST = ["Russia", "Ukraine", "Belarus", "Moldova"]
BALK = ["Slovenia", "Croatia", "Bosnia and Herz.", "Serbia", "Montenegro", "Kosovo", "Macedonia", "Albania", "Greece", "Bulgaria", "Romania"]
LAND = (0.93, 0.90, 0.82)

P = geo.make_proj(15, 52, 470, 400, 880)
PATHS = {}
for n in EUROPE + BACK:
    if n not in geo.COUNTRIES: continue
    polys = []
    for poly in geo.COUNTRIES[n]:
        for r in poly:
            pts = [P(lo, la) for lo, la in r if -40 < lo < 75 and 20 < la < 82]
            if len(pts) > 2: polys.append(pts)
    PATHS[n] = polys

# ---------- синхрон по думи: при = дял от репликата, когато се казва думата ----------
def _plain(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()
TXT = {lid: _plain(s) for lid, s, _ in LINES}
def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def W(T, k, word, n=1):
    """момент, в който се казва думата (n-тото срещане)"""
    s = TXT[k]; i = -1
    for _ in range(n): i = s.find(_plain(word), i + 1)
    assert i >= 0, (k, word)
    return at(T, k, i / len(s))
def ap(t, t0, d=0.45): return fade(t, t0, d)

# ---------- камера и карта ----------
CAM_EU = (1.0, 470, 400)
_bx, _by = P(22.0, 42.6); CAM_BK = (3.0, _bx - 60 / 3.0, _by)
SCR = (470, 410)
def cam_lerp(a, b, k): return tuple(lerp(x, y, ease(k)) for x, y in zip(a, b))
def to_scr(cam, x, y): z, cx0, cy0 = cam; return SCR[0] + (x - cx0) * z, SCR[1] + (y - cy0) * z
def S(cam, lon, lat): return to_scr(cam, *P(lon, lat))

def draw_map(cx, cam, colf, lw=1.2, clipw=1280, clip=None):
    z, cx0, cy0 = cam
    cx.save(); cx.rectangle(*(clip or (0, 106, clipw, 614))); cx.clip()
    cx.set_source_rgb(*SEA); cx.paint()
    cx.translate(SCR[0], SCR[1]); cx.scale(z, z); cx.translate(-cx0, -cy0)
    for n, polys in PATHS.items():
        col = colf(n)
        cx.new_path()
        for pts in polys:
            cx.move_to(*pts[0])
            for p in pts[1:]: cx.line_to(*p)
            cx.close_path()
        cx.set_source_rgb(*col); cx.fill_preserve()
        cx.set_source_rgba(1, 1, 1, 0.9); cx.set_line_width(lw / z); cx.stroke()
    cx.restore()

def panel(cx, x, y, w, h, k):
    if k <= 0: return
    cx.set_source_rgba(1, 1, 1, 0.93 * k); rrect(cx, x, y, w, h, 18); cx.fill()

def maplabel(cx, cam, lon, lat, s, k, size=20, col=INK):
    if k <= 0: return
    x, y = S(cam, lon, lat); w = text_w(cx, s, size)
    cx.set_source_rgba(1, 1, 1, 0.8 * k); rrect(cx, x - w / 2 - 6, y - size * 0.85, w + 12, size * 1.15, 6); cx.fill()
    text(cx, s, x, y, size, col, k, "c")

def pin(cx, cam, lon, lat, s, k, col=RED, side="r", size=19):
    if k <= 0: return
    x, y = S(cam, lon, lat); r = 7 + 5 * (1 - k)
    cx.set_source_rgba(*WHITE, k); cx.arc(x, y, r + 2.5, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    if s:
        w = text_w(cx, s, size); tx = x + 14 if side == "r" else x - 14 - w
        cx.set_source_rgba(1, 1, 1, 0.8 * k); rrect(cx, tx - 5, y - size * 0.75, w + 10, size * 1.1, 6); cx.fill()
        text(cx, s, tx, y + size * 0.3, size, INK, k)

def legend(cx, items, x, y, k_list, size=22):
    for i, ((col, s), k) in enumerate(zip(items, k_list)):
        if k <= 0: continue
        cx.set_source_rgba(*col, k); rrect(cx, x, y + i * 42, 28, 28, 6); cx.fill()
        text(cx, s, x + 40, y + i * 42 + 22, size, INK, k)

def plain(n): return LAND if n in EUROPE else GRAYL

# ---------- малки рисунки ----------
def _lw(cx, w): cx.set_line_width(w); cx.set_line_cap(1); cx.set_line_join(1)

def ic_wheat(cx, x, y, s, k=1):
    cx.set_source_rgba(0.80, 0.62, 0.15, k); _lw(cx, s * 0.06)
    for dx in (-0.25, 0, 0.25):
        cx.move_to(x + dx * s, y + 0.5 * s); cx.curve_to(x + dx * s, y, x + dx * s * 0.6, y - 0.2 * s, x + dx * s * 0.5, y - 0.45 * s); cx.stroke()
        for j in range(4):
            yy = y - 0.4 * s + j * 0.13 * s; xx = x + dx * s * (0.5 + 0.1 * j)
            for sg in (-1, 1):
                cx.save(); cx.translate(xx + sg * 0.05 * s, yy); cx.rotate(sg * 0.6); cx.scale(0.05 * s, 0.1 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def ic_coal(cx, x, y, s, k=1):
    cx.set_source_rgba(*BROWN, k); cx.move_to(x - 0.5 * s, y + 0.45 * s); cx.line_to(x - 0.5 * s, y - 0.1 * s); cx.line_to(x - 0.15 * s, y - 0.1 * s)
    cx.line_to(x - 0.15 * s, y - 0.5 * s); cx.line_to(x + 0.15 * s, y - 0.5 * s); cx.line_to(x + 0.15 * s, y - 0.1 * s); cx.line_to(x + 0.5 * s, y - 0.1 * s); cx.line_to(x + 0.5 * s, y + 0.45 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.12, 0.12, 0.14, k)
    for dx, dy, r in ((-0.2, 0.3, 0.17), (0.08, 0.28, 0.2), (0.32, 0.33, 0.13), (-0.05, 0.12, 0.14)):
        cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); cx.fill()

def ic_fish(cx, x, y, s, k=1):
    cx.set_source_rgba(0.25, 0.55, 0.80, k); cx.save(); cx.translate(x - 0.08 * s, y); cx.scale(0.38 * s, 0.2 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    cx.move_to(x + 0.22 * s, y); cx.line_to(x + 0.5 * s, y - 0.22 * s); cx.line_to(x + 0.5 * s, y + 0.22 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(1, 1, 1, k); cx.arc(x - 0.3 * s, y - 0.04 * s, 0.04 * s, 0, 2 * math.pi); cx.fill()

def ic_factory(cx, x, y, s, k=1):
    cx.set_source_rgba(0.45, 0.47, 0.52, k)
    cx.rectangle(x + 0.18 * s, y - 0.55 * s, 0.14 * s, 0.6 * s); cx.fill()
    cx.move_to(x - 0.5 * s, y + 0.45 * s); cx.line_to(x - 0.5 * s, y - 0.05 * s); cx.line_to(x - 0.2 * s, y - 0.25 * s); cx.line_to(x - 0.2 * s, y - 0.05 * s)
    cx.line_to(x + 0.1 * s, y - 0.25 * s); cx.line_to(x + 0.1 * s, y - 0.05 * s); cx.line_to(x + 0.5 * s, y - 0.05 * s); cx.line_to(x + 0.5 * s, y + 0.45 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.98, 0.85, 0.35, k)
    for dx in (-0.35, -0.1, 0.15, 0.35): cx.rectangle(x + dx * s - 0.05 * s, y + 0.1 * s, 0.1 * s, 0.12 * s); cx.fill()
    cx.set_source_rgba(0.75, 0.75, 0.78, 0.7 * k)
    for i in range(3): cx.arc(x + (0.3 + 0.08 * i) * s, y - (0.65 + 0.12 * i) * s, (0.07 + 0.03 * i) * s, 0, 2 * math.pi); cx.fill()

def ic_bread(cx, x, y, s, k=1):
    cx.set_source_rgba(0.82, 0.58, 0.28, k); cx.save(); cx.translate(x, y + 0.08 * s); cx.scale(0.48 * s, 0.28 * s); cx.arc(0, 0, 1, math.pi, 2 * math.pi); cx.restore()
    cx.line_to(x + 0.48 * s, y + 0.25 * s); cx.line_to(x - 0.48 * s, y + 0.25 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.95, 0.82, 0.58, k); _lw(cx, 0.04 * s)
    for dx in (-0.2, 0, 0.2): cx.move_to(x + dx * s - 0.06 * s, y - 0.08 * s); cx.line_to(x + dx * s + 0.06 * s, y + 0.02 * s); cx.stroke()

def ic_car(cx, x, y, s, k=1, col=(0.85, 0.25, 0.22)):
    cx.set_source_rgba(*col, k); rrect(cx, x - 0.5 * s, y - 0.08 * s, s, 0.3 * s, 0.08 * s); cx.fill()
    cx.move_to(x - 0.3 * s, y - 0.06 * s); cx.line_to(x - 0.18 * s, y - 0.3 * s); cx.line_to(x + 0.2 * s, y - 0.3 * s); cx.line_to(x + 0.32 * s, y - 0.06 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.80, 0.90, 0.97, k); cx.move_to(x - 0.22 * s, y - 0.08 * s); cx.line_to(x - 0.14 * s, y - 0.25 * s); cx.line_to(x + 0.16 * s, y - 0.25 * s); cx.line_to(x + 0.24 * s, y - 0.08 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.15, 0.15, 0.18, k)
    for dx in (-0.28, 0.28): cx.arc(x + dx * s, y + 0.22 * s, 0.12 * s, 0, 2 * math.pi); cx.fill()

def ic_plane(cx, x, y, s, k=1):
    cx.set_source_rgba(0.35, 0.45, 0.60, k); cx.save(); cx.translate(x, y); cx.rotate(-0.35)
    rrect(cx, -0.5 * s, -0.07 * s, s, 0.14 * s, 0.07 * s); cx.fill()
    cx.move_to(-0.05 * s, 0); cx.line_to(0.12 * s, -0.42 * s); cx.line_to(0.22 * s, -0.42 * s); cx.line_to(0.15 * s, 0); cx.close_path(); cx.fill()
    cx.move_to(-0.05 * s, 0); cx.line_to(0.12 * s, 0.42 * s); cx.line_to(0.22 * s, 0.42 * s); cx.line_to(0.15 * s, 0); cx.close_path(); cx.fill()
    cx.move_to(-0.42 * s, 0); cx.line_to(-0.5 * s, -0.2 * s); cx.line_to(-0.4 * s, -0.2 * s); cx.line_to(-0.3 * s, 0); cx.close_path(); cx.fill()
    cx.restore()

def ic_train(cx, x, y, s, k=1):
    cx.set_source_rgba(0.20, 0.45, 0.85, k); cx.move_to(x - 0.5 * s, y + 0.2 * s); cx.line_to(x - 0.5 * s, y - 0.2 * s); cx.line_to(x + 0.2 * s, y - 0.2 * s)
    cx.curve_to(x + 0.45 * s, y - 0.2 * s, x + 0.55 * s, y + 0.05 * s, x + 0.55 * s, y + 0.2 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.85, 0.93, 1, k)
    for dx in (-0.4, -0.2, 0.0): cx.rectangle(x + dx * s, y - 0.12 * s, 0.14 * s, 0.12 * s); cx.fill()
    cx.set_source_rgba(0.2, 0.2, 0.22, k); _lw(cx, 0.04 * s); cx.move_to(x - 0.55 * s, y + 0.3 * s); cx.line_to(x + 0.6 * s, y + 0.3 * s); cx.stroke()

def ic_shop(cx, x, y, s, k=1):
    cx.set_source_rgba(0.96, 0.93, 0.86, k); cx.rectangle(x - 0.42 * s, y - 0.1 * s, 0.84 * s, 0.55 * s); cx.fill()
    for i in range(6):
        cx.set_source_rgba(*((0.20, 0.45, 0.85) if i % 2 == 0 else (1, 1, 1)), k)
        cx.move_to(x - 0.5 * s + i * s / 6, y - 0.1 * s); cx.line_to(x - 0.5 * s + (i + 1) * s / 6, y - 0.1 * s); cx.line_to(x - 0.5 * s + (i + 1) * s / 6 - 0.03 * s, y - 0.35 * s)
        cx.line_to(x - 0.5 * s + i * s / 6 - 0.03 * s, y - 0.35 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.45, 0.30, 0.18, k); cx.rectangle(x - 0.1 * s, y + 0.15 * s, 0.2 * s, 0.3 * s); cx.fill()
    cx.set_source_rgba(0.80, 0.90, 0.97, k); cx.rectangle(x - 0.35 * s, y + 0.02 * s, 0.18 * s, 0.18 * s); cx.fill(); cx.rectangle(x + 0.17 * s, y + 0.02 * s, 0.18 * s, 0.18 * s); cx.fill()

def ic_ship(cx, x, y, s, k=1):
    cx.set_source_rgba(0.20, 0.30, 0.45, k); cx.move_to(x - 0.5 * s, y); cx.line_to(x + 0.5 * s, y); cx.line_to(x + 0.38 * s, y + 0.22 * s); cx.line_to(x - 0.4 * s, y + 0.22 * s); cx.close_path(); cx.fill()
    for i, c in enumerate(((0.85, 0.25, 0.22), (0.98, 0.80, 0.25), (0.20, 0.58, 0.30))):
        cx.set_source_rgba(*c, k); cx.rectangle(x - 0.35 * s + i * 0.22 * s, y - 0.2 * s, 0.2 * s, 0.2 * s); cx.fill()

def ic_bank(cx, x, y, s, k=1):
    cx.set_source_rgba(0.55, 0.55, 0.60, k); cx.move_to(x - 0.5 * s, y - 0.2 * s); cx.line_to(x, y - 0.5 * s); cx.line_to(x + 0.5 * s, y - 0.2 * s); cx.close_path(); cx.fill()
    cx.rectangle(x - 0.45 * s, y + 0.32 * s, 0.9 * s, 0.12 * s); cx.fill()
    for dx in (-0.33, -0.11, 0.11, 0.33): cx.rectangle(x + dx * s - 0.05 * s, y - 0.15 * s, 0.1 * s, 0.45 * s); cx.fill()

def ic_oil(cx, x, y, s, k=1):
    cx.set_source_rgba(0.15, 0.15, 0.18, k); cx.move_to(x, y - 0.5 * s); cx.curve_to(x + 0.35 * s, y - 0.05 * s, x + 0.35 * s, y + 0.4 * s, x, y + 0.4 * s)
    cx.curve_to(x - 0.35 * s, y + 0.4 * s, x - 0.35 * s, y - 0.05 * s, x, y - 0.5 * s); cx.fill()

def ic_gas(cx, x, y, s, k=1):
    cx.set_source_rgba(0.25, 0.55, 0.95, k); cx.move_to(x, y - 0.5 * s); cx.curve_to(x + 0.45 * s, y - 0.1 * s, x + 0.35 * s, y + 0.45 * s, x, y + 0.42 * s)
    cx.curve_to(x - 0.35 * s, y + 0.45 * s, x - 0.45 * s, y - 0.1 * s, x, y - 0.5 * s); cx.fill()
    cx.set_source_rgba(0.75, 0.88, 1, k); cx.move_to(x, y - 0.05 * s); cx.curve_to(x + 0.18 * s, y + 0.15 * s, x + 0.12 * s, y + 0.35 * s, x, y + 0.33 * s); cx.curve_to(x - 0.12 * s, y + 0.35 * s, x - 0.18 * s, y + 0.15 * s, x, y - 0.05 * s); cx.fill()

def ic_atom(cx, x, y, s, k=1, col=(0.95, 0.55, 0.10)):
    cx.set_source_rgba(*col, k); _lw(cx, 0.06 * s)
    for a in (0, math.pi / 3, -math.pi / 3):
        cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(0.45 * s, 0.17 * s); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.stroke()
    cx.arc(x, y, 0.08 * s, 0, 2 * math.pi); cx.fill()

def ic_wave(cx, x, y, s, k=1):
    cx.set_source_rgba(0.20, 0.50, 0.85, k); _lw(cx, 0.08 * s)
    for j in (-0.15, 0.15):
        cx.move_to(x - 0.45 * s, y + j * s)
        for i in range(4): cx.rel_curve_to(0.11 * s, -0.15 * s, 0.11 * s, 0.15 * s, 0.225 * s, 0)
        cx.stroke()

def ic_sun(cx, x, y, s, k=1):
    cx.set_source_rgba(0.98, 0.70, 0.15, k); cx.arc(x, y, 0.22 * s, 0, 2 * math.pi); cx.fill(); _lw(cx, 0.06 * s)
    for i in range(8):
        a = i * math.pi / 4; cx.move_to(x + 0.3 * s * math.cos(a), y + 0.3 * s * math.sin(a)); cx.line_to(x + 0.45 * s * math.cos(a), y + 0.45 * s * math.sin(a)); cx.stroke()

def ic_person(cx, x, y, s, k=1, col=(0.35, 0.45, 0.60)):
    cx.set_source_rgba(0.95, 0.80, 0.65, k); cx.arc(x, y - 0.3 * s, 0.15 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); cx.move_to(x - 0.25 * s, y + 0.45 * s); cx.curve_to(x - 0.25 * s, y - 0.12 * s, x + 0.25 * s, y - 0.12 * s, x + 0.25 * s, y + 0.45 * s); cx.close_path(); cx.fill()

def ic_leaf(cx, x, y, s, k=1):
    cx.set_source_rgba(0.30, 0.65, 0.30, k); cx.move_to(x - 0.4 * s, y + 0.4 * s); cx.curve_to(x - 0.4 * s, y - 0.3 * s, x + 0.1 * s, y - 0.45 * s, x + 0.45 * s, y - 0.45 * s)
    cx.curve_to(x + 0.45 * s, y + 0.05 * s, x + 0.1 * s, y + 0.45 * s, x - 0.4 * s, y + 0.4 * s); cx.fill()
    cx.set_source_rgba(0.85, 0.95, 0.80, k); _lw(cx, 0.04 * s); cx.move_to(x - 0.38 * s, y + 0.38 * s); cx.line_to(x + 0.3 * s, y - 0.3 * s); cx.stroke()

def ic_gear(cx, x, y, s, k=1, col=(0.45, 0.47, 0.52)):
    cx.set_source_rgba(*col, k); cx.save(); cx.translate(x, y)
    for i in range(8):
        cx.save(); cx.rotate(i * math.pi / 4); cx.rectangle(-0.07 * s, -0.48 * s, 0.14 * s, 0.2 * s); cx.restore(); cx.fill()
    cx.arc(0, 0, 0.33 * s, 0, 2 * math.pi); cx.fill(); cx.set_source_rgba(*PAPER, k); cx.arc(0, 0, 0.13 * s, 0, 2 * math.pi); cx.fill(); cx.restore()

def ic_eu(cx, x, y, s, k=1):
    cx.set_source_rgba(0.15, 0.30, 0.70, k); rrect(cx, x - 0.5 * s, y - 0.35 * s, s, 0.7 * s, 0.06 * s); cx.fill()
    cx.set_source_rgba(0.98, 0.85, 0.15, k)
    for i in range(12):
        a = i * math.pi / 6; cx.arc(x + 0.23 * s * math.cos(a), y + 0.23 * s * math.sin(a), 0.035 * s, 0, 2 * math.pi); cx.fill()

def ic_grape(cx, x, y, s, k=1):
    cx.set_source_rgba(0.45, 0.20, 0.50, k)
    for r, row in enumerate((3, 2, 2, 1)):
        for j in range(row): cx.arc(x + (j - (row - 1) / 2) * 0.2 * s, y - 0.15 * s + r * 0.17 * s, 0.1 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(0.30, 0.60, 0.25, k); cx.save(); cx.translate(x + 0.15 * s, y - 0.33 * s); cx.scale(0.18 * s, 0.09 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def ic_olive(cx, x, y, s, k=1):
    cx.set_source_rgba(0.40, 0.55, 0.25, k); _lw(cx, 0.04 * s); cx.move_to(x - 0.45 * s, y + 0.2 * s); cx.curve_to(x - 0.1 * s, y, x + 0.1 * s, y - 0.1 * s, x + 0.45 * s, y - 0.3 * s); cx.stroke()
    for f, sg in ((0.25, -1), (0.5, 1), (0.75, -1)):
        px = x - 0.45 * s + 0.9 * s * f; py = y + 0.2 * s - 0.5 * s * f
        cx.save(); cx.translate(px, py + sg * 0.08 * s); cx.rotate(-0.5); cx.scale(0.13 * s, 0.05 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    cx.set_source_rgba(0.30, 0.35, 0.15, k); cx.arc(x, y + 0.12 * s, 0.09 * s, 0, 2 * math.pi); cx.fill(); cx.arc(x + 0.18 * s, y + 0.02 * s, 0.08 * s, 0, 2 * math.pi); cx.fill()

def ic_apple(cx, x, y, s, k=1):
    cx.set_source_rgba(0.85, 0.20, 0.18, k); cx.arc(x - 0.12 * s, y + 0.05 * s, 0.28 * s, 0, 2 * math.pi); cx.fill(); cx.arc(x + 0.12 * s, y + 0.05 * s, 0.28 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(0.30, 0.60, 0.25, k); cx.save(); cx.translate(x + 0.12 * s, y - 0.32 * s); cx.rotate(-0.4); cx.scale(0.14 * s, 0.06 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def ic_sunflower(cx, x, y, s, k=1):
    cx.set_source_rgba(0.98, 0.78, 0.10, k)
    for i in range(12):
        a = i * math.pi / 6; cx.save(); cx.translate(x + 0.27 * s * math.cos(a), y + 0.27 * s * math.sin(a)); cx.rotate(a); cx.scale(0.17 * s, 0.07 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    cx.set_source_rgba(0.40, 0.25, 0.10, k); cx.arc(x, y, 0.18 * s, 0, 2 * math.pi); cx.fill()

def ic_corn(cx, x, y, s, k=1):
    cx.set_source_rgba(0.98, 0.80, 0.20, k); cx.save(); cx.translate(x, y); cx.rotate(0.3); cx.scale(0.16 * s, 0.42 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    cx.set_source_rgba(0.35, 0.65, 0.25, k); cx.move_to(x - 0.05 * s, y + 0.45 * s); cx.curve_to(x - 0.35 * s, y + 0.1 * s, x - 0.3 * s, y - 0.2 * s, x - 0.25 * s, y - 0.3 * s); cx.curve_to(x - 0.1 * s, y + 0.05 * s, x, y + 0.3 * s, x + 0.08 * s, y + 0.45 * s); cx.close_path(); cx.fill()

def ic_beet(cx, x, y, s, k=1):
    cx.set_source_rgba(0.95, 0.92, 0.85, k); cx.move_to(x - 0.25 * s, y - 0.1 * s); cx.curve_to(x - 0.25 * s, y + 0.2 * s, x, y + 0.5 * s, x, y + 0.5 * s); cx.curve_to(x, y + 0.5 * s, x + 0.25 * s, y + 0.2 * s, x + 0.25 * s, y - 0.1 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.35, 0.65, 0.25, k)
    for a in (-0.5, 0, 0.5):
        cx.save(); cx.translate(x + a * 0.25 * s, y - 0.3 * s); cx.rotate(a); cx.scale(0.09 * s, 0.22 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def ic_tobacco(cx, x, y, s, k=1):
    cx.set_source_rgba(0.55, 0.60, 0.22, k)
    for a in (-0.6, 0.6, 0):
        cx.save(); cx.translate(x, y + 0.1 * s); cx.rotate(a); cx.scale(0.14 * s, 0.38 * s); cx.arc(0, -0.6, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def ic_citrus(cx, x, y, s, k=1):
    cx.set_source_rgba(0.98, 0.60, 0.10, k); cx.arc(x - 0.1 * s, y + 0.05 * s, 0.26 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(0.98, 0.88, 0.25, k); cx.save(); cx.translate(x + 0.22 * s, y + 0.1 * s); cx.scale(0.2 * s, 0.15 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def ic_cow(cx, x, y, s, k=1):
    cx.set_source_rgba(0.98, 0.98, 0.96, k); rrect(cx, x - 0.4 * s, y - 0.15 * s, 0.65 * s, 0.32 * s, 0.1 * s); cx.fill()
    cx.set_source_rgba(0.15, 0.15, 0.17, k); cx.arc(x - 0.15 * s, y - 0.02 * s, 0.09 * s, 0, 2 * math.pi); cx.fill(); cx.arc(x + 0.1 * s, y + 0.05 * s, 0.07 * s, 0, 2 * math.pi); cx.fill()
    _lw(cx, 0.06 * s)
    for dx in (-0.33, -0.2, 0.1, 0.2): cx.move_to(x + dx * s, y + 0.15 * s); cx.line_to(x + dx * s, y + 0.38 * s); cx.stroke()
    cx.set_source_rgba(0.98, 0.98, 0.96, k); rrect(cx, x + 0.2 * s, y - 0.3 * s, 0.25 * s, 0.2 * s, 0.07 * s); cx.fill()
    cx.set_source_rgba(0.95, 0.70, 0.70, k); rrect(cx, x + 0.35 * s, y - 0.22 * s, 0.12 * s, 0.12 * s, 0.04 * s); cx.fill()
    cx.set_source_rgba(0.3, 0.3, 0.3, k); _lw(cx, 0.015 * s); rrect(cx, x - 0.4 * s, y - 0.15 * s, 0.65 * s, 0.32 * s, 0.1 * s); cx.stroke()

def ic_pig(cx, x, y, s, k=1):
    cx.set_source_rgba(0.96, 0.70, 0.72, k); cx.save(); cx.translate(x - 0.05 * s, y); cx.scale(0.38 * s, 0.22 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    cx.arc(x + 0.32 * s, y - 0.05 * s, 0.14 * s, 0, 2 * math.pi); cx.fill(); _lw(cx, 0.08 * s)
    for dx in (-0.3, -0.12, 0.1, 0.22): cx.move_to(x + dx * s, y + 0.15 * s); cx.line_to(x + dx * s, y + 0.32 * s); cx.stroke()
    cx.set_source_rgba(0.85, 0.50, 0.55, k); cx.save(); cx.translate(x + 0.45 * s, y - 0.03 * s); cx.scale(0.05 * s, 0.07 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def ic_sheep(cx, x, y, s, k=1):
    cx.set_source_rgba(0.97, 0.96, 0.92, k)
    for dx, dy in ((-0.25, 0), (-0.08, -0.1), (0.1, -0.08), (0.2, 0.05), (-0.05, 0.08), (-0.25, 0.1)): cx.arc(x + dx * s, y + dy * s, 0.15 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(0.6, 0.6, 0.6, k); _lw(cx, 0.015 * s)
    for dx, dy in ((-0.25, 0), (-0.08, -0.1), (0.1, -0.08), (0.2, 0.05)): cx.new_path(); cx.arc(x + dx * s, y + dy * s, 0.15 * s, 3.3, 6.0); cx.stroke()
    cx.set_source_rgba(0.20, 0.20, 0.22, k); cx.save(); cx.translate(x + 0.38 * s, y - 0.05 * s); cx.scale(0.1 * s, 0.13 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    _lw(cx, 0.06 * s)
    for dx in (-0.25, -0.1, 0.08, 0.2): cx.move_to(x + dx * s, y + 0.2 * s); cx.line_to(x + dx * s, y + 0.35 * s); cx.stroke()

def ic_loco(cx, x, y, s, k=1):
    cx.set_source_rgba(0.20, 0.30, 0.35, k); cx.rectangle(x - 0.45 * s, y - 0.12 * s, 0.6 * s, 0.3 * s); cx.fill(); cx.rectangle(x + 0.1 * s, y - 0.35 * s, 0.32 * s, 0.53 * s); cx.fill()
    cx.rectangle(x - 0.35 * s, y - 0.35 * s, 0.1 * s, 0.25 * s); cx.fill()
    cx.set_source_rgba(0.85, 0.93, 1, k); cx.rectangle(x + 0.17 * s, y - 0.28 * s, 0.18 * s, 0.14 * s); cx.fill()
    cx.set_source_rgba(0.85, 0.25, 0.22, k)
    for dx in (-0.3, -0.05, 0.25): cx.arc(x + dx * s, y + 0.25 * s, 0.12 * s, 0, 2 * math.pi); cx.fill()

def ic_pills(cx, x, y, s, k=1):
    cx.save(); cx.translate(x, y); cx.rotate(-0.6)
    cx.set_source_rgba(0.85, 0.25, 0.22, k); rrect(cx, -0.4 * s, -0.12 * s, 0.4 * s, 0.24 * s, 0.12 * s); cx.fill()
    cx.set_source_rgba(0.95, 0.95, 0.95, k); rrect(cx, -0.02 * s, -0.12 * s, 0.4 * s, 0.24 * s, 0.12 * s); cx.fill()
    cx.restore()

def ic_phone(cx, x, y, s, k=1):
    cx.set_source_rgba(0.20, 0.22, 0.28, k); rrect(cx, x - 0.22 * s, y - 0.45 * s, 0.44 * s, 0.9 * s, 0.08 * s); cx.fill()
    cx.set_source_rgba(0.55, 0.80, 0.98, k); cx.rectangle(x - 0.17 * s, y - 0.37 * s, 0.34 * s, 0.68 * s); cx.fill()

def ic_ore(cx, x, y, s, k=1):
    cx.set_source_rgba(0.55, 0.45, 0.40, k); cx.move_to(x - 0.45 * s, y + 0.3 * s); cx.line_to(x - 0.3 * s, y - 0.2 * s); cx.line_to(x + 0.1 * s, y - 0.35 * s); cx.line_to(x + 0.45 * s, y - 0.05 * s); cx.line_to(x + 0.3 * s, y + 0.35 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.80, 0.55, 0.30, k)
    for dx, dy in ((-0.15, 0), (0.12, -0.1), (0.15, 0.15)): cx.arc(x + dx * s, y + dy * s, 0.07 * s, 0, 2 * math.pi); cx.fill()

def ic_banana(cx, x, y, s, k=1):
    cx.set_source_rgba(0.98, 0.85, 0.20, k); cx.move_to(x - 0.45 * s, y - 0.25 * s); cx.curve_to(x - 0.3 * s, y + 0.4 * s, x + 0.3 * s, y + 0.4 * s, x + 0.45 * s, y - 0.25 * s)
    cx.curve_to(x + 0.2 * s, y + 0.15 * s, x - 0.2 * s, y + 0.15 * s, x - 0.45 * s, y - 0.25 * s); cx.fill()

ICON = {"wheat": ic_wheat, "coal": ic_coal, "fish": ic_fish, "factory": ic_factory, "bread": ic_bread, "car": ic_car, "plane": ic_plane, "train": ic_train,
        "shop": ic_shop, "ship": ic_ship, "bank": ic_bank, "oil": ic_oil, "gas": ic_gas, "atom": ic_atom, "wave": ic_wave, "sun": ic_sun, "person": ic_person,
        "leaf": ic_leaf, "gear": ic_gear, "eu": ic_eu, "grape": ic_grape, "olive": ic_olive, "apple": ic_apple, "sunflower": ic_sunflower, "corn": ic_corn,
        "beet": ic_beet, "tobacco": ic_tobacco, "citrus": ic_citrus, "cow": ic_cow, "pig": ic_pig, "sheep": ic_sheep, "loco": ic_loco, "pills": ic_pills,
        "phone": ic_phone, "ore": ic_ore, "banana": ic_banana}
def icon(cx, name, x, y, s, k):
    if k <= 0: return
    cx.save(); cx.new_path(); cx.translate(x, y); sc = 0.7 + 0.3 * k; cx.scale(sc, sc); cx.translate(-x, -y)
    ICON[name](cx, x, y, s, k); cx.restore()

def card(cx, x, y, w, h, col, k, fill=0.10):
    if k <= 0: return
    cx.set_source_rgba(*col, fill * k); rrect(cx, x, y, w, h, 16); cx.fill()
    cx.set_source_rgba(*col, 0.6 * k); cx.set_line_width(3); rrect(cx, x, y, w, h, 16); cx.stroke()

# ---------- сцени ----------
def scene_intro(cx, t, T):
    header(cx, SUBJ, TITLE, "Какво е стопанство")
    # a1: тогава и сега
    out = 1 - ap(t, T["a2"][0] - 0.3, 0.5)
    if out > 0:
        k1 = ap(t, W(T, "a1", "преди")) * out; k2 = ap(t, W(T, "a1", "днес")) * out
        card(cx, 110, 150, 500, 460, C_DOB, k1); card(cx, 670, 150, 500, 460, C_OBS, k2)
        text(cx, "преди 200 години", 360, 205, 32, C_DOB, k1, "c")
        if k1 > 0:
            cx.set_source_rgba(0.85, 0.80, 0.55, k1); cx.rectangle(130, 420, 460, 170); cx.fill()
            for i in range(5): icon(cx, "wheat", 170 + i * 95, 470, 90, k1)
            for i in range(3): icon(cx, "person", 210 + i * 150, 330, 110, k1, )
        text(cx, "на полето", 360, 580, 28, INK, k1, "c")
        text(cx, "днес", 920, 205, 32, C_OBS, k2, "c")
        for i, (nm, w) in enumerate((("phone", "офиси"), ("shop", "магазини"), ("bank", "банки"), ("plane", "туризъм"))):
            kk = ap(t, W(T, "a1", w[:5])) * out
            xx, yy = 810 + (i % 2) * 220, 320 + (i // 2) * 170
            icon(cx, nm, xx, yy, 100, kk); text(cx, w, xx, yy + 80, 24, INK, kk, "c")
        text(cx, "Какво се е променило?", 640, 680, 30, VIOLET, ap(t, W(T, "a1", "какво")) * out, "c")
    # a2–a3: трите групи
    kin = ap(t, T["a2"][0] - 0.2)
    if kin > 0:
        text(cx, "стопанство = производство на стоки и услуги", 640, 165, 28, INK, ap(t, W(T, "a2", "стопанство")), "c")
        cols = [(C_DOB, "добивни", ["wheat", "coal", "fish"], ["зърно", "въглища", "риба"]),
                (C_PRE, "преработващи", ["bread", "gear", "car"], ["хляб", "метали", "автомобили"]),
                (C_OBS, "обслужващи", ["train", "shop", "plane"], ["транспорт", "търговия", "туризъм"])]
        words = ["добивни", "преработващи", "обслужващи"]
        for i, (col, name, ics, lbl) in enumerate(cols):
            kk = ap(t, W(T, "a2", words[i]))
            x = 100 + i * 370
            card(cx, x, 200, 340, 470, col, kk)
            text(cx, name, x + 170, 250, 34, col, kk, "c")
            for j in range(3):
                kj = ap(t, W(T, "a3", lbl[j])) if True else 0
                icon(cx, ics[j], x + 80, 330 + j * 115, 80, kj); text(cx, lbl[j], x + 150, 342 + j * 115, 26, INK, kj)

def scene_factors(cx, t, T):
    header(cx, SUBJ, TITLE, "От какво зависи стопанството")
    kb2 = ap(t, T["b2"][0] - 0.1); kb3 = ap(t, T["b3"][0] - 0.2)
    kno = ap(t, W(T, "b2", "достатъчно"))
    def col(n):
        if n not in EUROPE: return GRAYL
        c = LAND
        if kno > 0 and n in ("Russia", "Norway", "United Kingdom"): c = mix(c, (0.35, 0.35, 0.40), kno * (1 - kb3))
        return c
    draw_map(cx, CAM_EU, col, clipw=870)
    # b1: природа
    k_o = ap(t, W(T, "b1", "излаз")) * (1 - kb2)
    if k_o > 0:
        for lo, la in ((-14, 50), (-12, 42), (3, 60), (8, 36)):
            x, y = S(CAM_EU, lo, la); ic_wave(cx, x, y, 60, k_o)
        maplabel(cx, CAM_EU, -18, 46, "Световният океан", k_o, 20, BLUE)
    panel(cx, 890, 140, 360, 540, 1)
    if kb2 == 0:
        text(cx, "Природа", 1070, 190, 32, C_DOB, ap(t, W(T, "b1", "природата")), "c")
        for i, (nm, w, s) in enumerate((("wave", "излаз", "излаз към океана"), ("wave", "води", "много води"), ("leaf", "гори", "гори"),
                                        ("wheat", "почви", "плодородни почви"), ("sun", "туризъм", "красиви места"))):
            kk = ap(t, W(T, "b1", w)); icon(cx, nm, 940, 250 + i * 80, 50, kk); text(cx, s, 985, 260 + i * 80, 24, INK, kk)
    elif kb3 == 0:
        text(cx, "Горивата", 1070, 190, 32, BAD, kb2, "c")
        for i, (nm, w, s) in enumerate((("coal", "въглищата", "въглища"), ("oil", "нефтът", "нефт"), ("gas", "природният", "природен газ"))):
            kk = ap(t, W(T, "b2", w)); icon(cx, nm, 950, 250 + i * 70, 50, kk); text(cx, s, 995, 262 + i * 70, 24, INK, kk)
            if kk > 0:
                kx = ap(t, W(T, "b2", "изчерпани"))
                if kx > 0: cx.set_source_rgba(*BAD, kx); cx.set_line_width(4); cx.move_to(990, 253 + i * 70); cx.line_to(990 + 180 * kx, 253 + i * 70); cx.stroke()
        text(cx, "изчерпани", 1070, 470, 28, BAD, ap(t, W(T, "b2", "изчерпани")), "c")
        text(cx, "внос на нефт и газ", 1070, 540, 24, ACCENT, ap(t, W(T, "b2", "внасят")), "c")
        text(cx, "свой нефт: Русия,", 1070, 600, 22, INK, kno, "c"); text(cx, "Норвегия, Великобритания", 1070, 630, 22, INK, kno, "c")
        # стрелки на вноса
        ka = ap(t, W(T, "b2", "близкия"), 0.8); kr = ap(t, W(T, "b2", "русия"), 0.8)
        x1, y1 = S(CAM_EU, 44, 32); x2, y2 = S(CAM_EU, 20, 44)
        arrow(cx, x1, y1, x2, y2, ka, ACCENT, 7); maplabel(cx, CAM_EU, 44, 30.5, "Близкият изток", ka, 20, ACCENT)
        x1, y1 = S(CAM_EU, 48, 56); x2, y2 = S(CAM_EU, 24, 51)
        arrow(cx, x1, y1, x2, y2, kr, ACCENT, 7); maplabel(cx, CAM_EU, 50, 58, "Русия", kr, 20, ACCENT)
        for lo, la in ((3, 58), (-2.5, 55), (40, 60)):
            kk = kno * (1 - kb3)
            if kk > 0: x, y = S(CAM_EU, lo, la); ic_oil(cx, x, y, 34, kk)
    else:
        text(cx, "Хората и още", 1070, 190, 30, VIOLET, kb3, "c")
        for i, (nm, w, s) in enumerate((("person", "високообразовани", "високообразовани"), ("person", "застарява", "застаряване"),
                                        ("eu", "европейският", "Европейският съюз"), ("leaf", "грижата", "грижа за природата"), ("gear", "технологии", "нови технологии"))):
            kk = ap(t, W(T, "b3", w)); icon(cx, nm, 940, 250 + i * 80, 52, kk); text(cx, s, 985, 262 + i * 80, 23, BAD if w == "застарява" else INK, kk)

def scene_develop(cx, t, T):
    header(cx, SUBJ, TITLE, "Развитие на стопанството")
    k2 = ap(t, T["c2"][0] - 0.2)
    if k2 == 0:
        # c1: класиране във времето
        rows = [("края на XIX век", [("Европа", 1.0, BLUE)], "деветнайсети"),
                ("средата на XX век", [("Северна Америка", 1.0, GRAYL), ("Източна Азия", 0.85, GRAYL), ("Европа", 0.7, BLUE)], "двайсети")]
        for i, (lbl, bars, w) in enumerate(rows):
            kk = ap(t, W(T, "c1", w)); y0 = 160 + i * 160
            text(cx, lbl, 90, y0 + 30, 26, MUTED, kk)
            for j, (nm, v, c) in enumerate(bars):
                kj = ap(t, W(T, "c1", nm.split()[0].lower())) if i == 1 else kk
                bw = 520 * v * kj; yy = y0 + 45 + j * 34
                cx.set_source_rgba(*(c if c != GRAYL else (0.65, 0.68, 0.72)), kj); rrect(cx, 90, yy, max(bw, 1), 26, 8); cx.fill()
                text(cx, ("1. " if j == 0 else "%d. " % (j + 1)) + nm, 100, yy + 21, 19, WHITE, kj)
        kt = ap(t, W(T, "c1", "днес"))
        TOP = {"Germany": "германия", "United Kingdom": "великобритания", "France": "франция", "Italy": "италия"}
        global SCR
        old = SCR; SCR = (985, 420)
        if kt > 0:
            cx.save(); cx.push_group()
            draw_map(cx, (0.6, 470, 390), lambda n: mix(LAND, BLUE, ap(t, W(T, "c1", TOP[n]))) if n in TOP else plain(n), lw=0.8, clip=(730, 175, 510, 450))
            cx.pop_group_to_source(); cx.paint_with_alpha(kt); cx.restore()
        SCR = old
        text(cx, "най-развити днес:", 985, 160, 24, INK, kt, "c")
        names = ["Германия", "Великобритания", "Франция", "Италия"]
        for i, s in enumerate(names):
            kk = ap(t, W(T, "c1", s.lower())); text(cx, s, 760 + (i % 2) * 250, 650 + (i // 2) * 32, 22, BLUE, kk)
    else:
        LEAD = (0.35, 0.60, 0.90); TR = (0.95, 0.65, 0.35)
        kl = ap(t, W(T, "c2", "северна")); ke = ap(t, W(T, "c2", "източна"))
        def col(n):
            if n not in EUROPE: return GRAYL
            if n in EAST: return mix(LAND, TR, ke)
            if n in BALK and n not in EU: return LAND
            if n == "Turkey": return LAND
            return mix(LAND, LEAD, kl)
        draw_map(cx, CAM_EU, col, clipw=870)
        panel(cx, 890, 160, 360, 420, 1)
        text(cx, "Северна, Западна,", 1070, 215, 24, LEAD, kl, "c"); text(cx, "Централна и Южна Европа", 1070, 245, 24, LEAD, kl, "c")
        text(cx, "водят преработващите", 1070, 290, 22, INK, ap(t, W(T, "c2", "преработващите")), "c")
        text(cx, "високи доходи", 1070, 325, 22, OK, ap(t, W(T, "c2", "високи")), "c")
        text(cx, "Източна Европа", 1070, 420, 26, TR, ke, "c")
        text(cx, "страни в преход", 1070, 460, 22, INK, ap(t, W(T, "c2", "преход")), "c")
        text(cx, "по-ниски доходи", 1070, 495, 22, BAD, ap(t, W(T, "c2", "по-ниски")), "c")

def scene_dobivni(cx, t, T):
    header(cx, SUBJ, TITLE, "Добивни дейности")
    if t < T["d2"][0] - 0.2:
        text(cx, "Земеделие", 640, 170, 36, C_DOB, ap(t, 0.3), "c")
        crops = [("wheat", "пшеница"), ("wheat", "ръж"), ("corn", "царевица"), ("wheat", "ечемик"), ("sunflower", "слънчоглед"),
                 ("beet", "цвекло"), ("grape", "лозя"), ("olive", "маслини"), ("apple", "ябълки")]
        for i, (nm, w) in enumerate(crops):
            kk = ap(t, W(T, "d1", w)); x, y = 190 + (i % 5) * 225, 290 + (i // 5) * 210
            card(cx, x - 95, y - 85, 190, 180, C_DOB, kk, 0.06)
            icon(cx, nm, x, y - 10, 100, kk); text(cx, "захарно цвекло" if w == "цвекло" else w, x, y + 75, 22, INK, kk, "c")
        return
    if t < T["d3"][0] - 0.2:
        COW = ["Germany", "Denmark", "France", "Netherlands"]; SH = ["United Kingdom", "Ireland"]
        def col(n):
            if n not in EUROPE: return GRAYL
            if n in COW: return mix(LAND, (0.55, 0.78, 0.45), ap(t, W(T, "d2", {"Germany": "германия", "Denmark": "дания", "France": "франция", "Netherlands": "нидерландия"}[n])))
            if n in SH: return mix(LAND, (0.75, 0.70, 0.90), ap(t, W(T, "d2", "великобритания" if n == "United Kingdom" else "ирландия")))
            return LAND
        draw_map(cx, CAM_EU, col, clipw=870)
        kc = ap(t, W(T, "d2", "говеда")); ks = ap(t, W(T, "d2", "овце")); kf = ap(t, W(T, "d2", "риба"))
        for lo, la, nm, k in ((10, 51, "cow", kc), (2.5, 47, "pig", kc), (-1.5, 53, "sheep", ks), (-8, 53, "sheep", ks)):
            x, y = S(CAM_EU, lo, la); icon(cx, nm, x, y, 52, k)
        for lo, la in ((3, 56), (18, 42.5), (-10, 44), (19, 57)):
            x, y = S(CAM_EU, lo, la); icon(cx, "fish", x, y, 44, kf)
        panel(cx, 890, 160, 360, 420, 1)
        icon(cx, "cow", 1010, 225, 70, kc); icon(cx, "pig", 1120, 230, 60, kc); text(cx, "говеда и свине", 1070, 285, 24, INK, kc, "c")
        text(cx, "Германия, Дания,", 1070, 315, 21, MUTED, kc, "c"); text(cx, "Франция, Нидерландия", 1070, 341, 21, MUTED, kc, "c")
        icon(cx, "sheep", 960, 390, 66, ks); text(cx, "овце", 1020, 398, 24, INK, ks); text(cx, "Великобритания, Ирландия", 1070, 440, 21, MUTED, ks, "c")
        icon(cx, "fish", 960, 515, 60, kf); text(cx, "риболов", 1020, 523, 24, INK, kf)
        return
    # d3: горива
    COAL = {"Russia": 0, "Poland": 0, "Ukraine": 0}; OIL = ["Russia", "United Kingdom", "Norway"]; GAS = ["Russia", "Netherlands", "Norway", "Romania"]
    st = [ap(t, W(T, "d3", "въглища")), ap(t, W(T, "d3", "нефт")), ap(t, W(T, "d3", "газ"))]
    phase = 0 if t < W(T, "d3", "нефт") - 0.2 else (1 if t < W(T, "d3", "газ") - 0.2 else 2)
    sets = [list(COAL), OIL, GAS]; cols = [BROWN, (0.45, 0.45, 0.50), (0.25, 0.55, 0.95)]
    nm_bg = {"Russia": "русия", "Poland": "полша", "Ukraine": "украйна", "United Kingdom": "великобритания", "Norway": "норвегия", "Netherlands": "нидерландия", "Romania": "румъния"}
    def col(n):
        if n not in EUROPE: return GRAYL
        if n in sets[phase]:
            seg = ["въглища", "нефт", "газ"][phase]
            s0 = TXT["d3"].find(seg); s1 = TXT["d3"].find(nm_bg[n], s0)
            return mix(LAND, mix(cols[phase], WHITE, 0.35), ap(t, at(T, "d3", s1 / len(TXT["d3"]))))
        return LAND
    draw_map(cx, CAM_EU, col, clipw=870)
    panel(cx, 890, 160, 360, 420, 1)
    text(cx, "Горива", 1070, 210, 32, INK, ap(t, 0.3), "c")
    for i, (nm, s, sub) in enumerate((("coal", "въглища", "Русия, Полша, Украйна"), ("oil", "нефт", "Русия, Великобритания, Норвегия"), ("gas", "природен газ", "Русия, Нидерландия, Норвегия, Румъния"))):
        kk = st[i]; hi = 1.0 if i == phase else 0.45
        icon(cx, nm, 940, 280 + i * 100, 56, kk * hi); text(cx, s, 985, 290 + i * 100, 26, INK, kk * hi)
        for j, ln in enumerate(wrap(cx, sub, 250, 18)): text(cx, ln, 985, 318 + i * 100 + j * 22, 18, MUTED, kk * hi)

def scene_prerab(cx, t, T):
    header(cx, SUBJ, TITLE, "Преработващи дейности")
    LEAD = {"Germany": "германия", "France": "франция", "Russia": "русия", "United Kingdom": "великобритания", "Italy": "италия", "Sweden": "швеция"}
    draw_map(cx, CAM_EU, lambda n: mix(LAND, mix(C_PRE, WHITE, 0.3), ap(t, W(T, "e1", LEAD[n]))) if n in LEAD else plain(n), clipw=870)
    panel(cx, 890, 140, 360, 540, 1)
    icon(cx, "factory", 1070, 230, 110, ap(t, W(T, "e1", "машинното")))
    text(cx, "машинно производство", 1070, 320, 22, INK, ap(t, W(T, "e1", "машинното")), "c")
    text(cx, "световен център за:", 1070, 370, 22, MUTED, ap(t, W(T, "e1", "световен")), "c")
    for i, (nm, w) in enumerate((("plane", "самолети"), ("car", "автомобили"), ("loco", "локомотиви"), ("ship", "кораби"))):
        kk = ap(t, W(T, "e1", w)); x, y = 980 + (i % 2) * 180, 440 + (i // 2) * 120
        icon(cx, nm, x, y, 80, kk); text(cx, w, x, y + 60, 20, INK, kk, "c")

def scene_obsl(cx, t, T):
    header(cx, SUBJ, TITLE, "Обслужващи дейности")
    if t < T["f2"][0] - 0.2:
        draw_map(cx, CAM_EU, plain, clipw=870)
        for lo, la, s, w, side in ((2.35, 48.86, "Париж", "париж", "l"), (8.68, 50.11, "Франкфурт", "франкфурт", "r"), (9.19, 45.46, "Милано", "милано", "r"), (-0.13, 51.51, "Лондон", "лондон", "l")):
            kk = ap(t, W(T, "f1", w)); pin(cx, CAM_EU, lo, la, s, kk, C_OBS, side)
            if kk > 0: x, y = S(CAM_EU, lo, la); icon(cx, "plane", x + (34 if side == "r" else -34), y - 34, 36, kk)
        panel(cx, 890, 140, 360, 540, 1)
        text(cx, "Транспорт", 1070, 190, 32, C_OBS, ap(t, W(T, "f1", "транспортът")), "c")
        for i, (nm, w) in enumerate((("train", "железопътен"), ("car", "автомобилен"), ("plane", "въздушен"), ("ship", "речен"), ("ship", "морски"), ("gas", "тръбопроводен"))):
            kk = ap(t, W(T, "f1", w)); icon(cx, nm, 950, 245 + i * 62, 48, kk); text(cx, w, 995, 255 + i * 62, 24, INK, kk)
        text(cx, "най-големите летища", 1070, 650, 20, MUTED, ap(t, W(T, "f1", "летища")), "c")
        return
    # f2: търговия
    k = ap(t, W(T, "f2", "търгува"))
    text(cx, "Търговия", 640, 165, 36, C_OBS, k, "c")
    kp = ap(t, W(T, "f2", "седемнайсет"), 1.0)
    X, Y, R = 640, 330, 120
    if k > 0:
        cx.set_source_rgba(0.80, 0.82, 0.86, k); cx.arc(X, Y, R, 0, 2 * math.pi); cx.fill()
        if kp > 0:
            cx.set_source_rgba(*C_OBS, 1); cx.move_to(X, Y); cx.arc(X, Y, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.17 * kp); cx.close_path(); cx.fill()
        text(cx, "световната търговия", X, Y + R + 40, 22, MUTED, k, "c")
        text(cx, "≈ 17 %", X + 215, Y - 40, 44, C_OBS, kp, "c"); text(cx, "Европа", X + 215, Y - 5, 22, C_OBS, kp, "c")
    ke = ap(t, W(T, "f2", "изнася")); ki = ap(t, W(T, "f2", "внася"))
    card(cx, 90, 520, 520, 170, OK, ke); text(cx, "износ →", 120, 560, 26, OK, ke)
    for i, (nm, w) in enumerate((("gear", "машини"), ("phone", "електроника"), ("pills", "лекарства"), ("bread", "храни"))):
        kk = ap(t, W(T, "f2", w)); icon(cx, nm, 160 + i * 125, 620, 56, kk); text(cx, w, 160 + i * 125, 675, 18, INK, kk, "c")
    card(cx, 670, 520, 520, 170, ACCENT, ki); text(cx, "← внос", 700, 560, 26, ACCENT, ki)
    for i, (nm, w) in enumerate((("oil", "нефт"), ("gas", "газ"), ("ore", "руди"), ("banana", "плодове"))):
        kk = ap(t, W(T, "f2", w, 1 if w != "плодове" else 1)); icon(cx, nm, 740 + i * 125, 620, 56, kk); text(cx, "тропически плодове" if w == "плодове" else w, 740 + i * 125, 675, 18 if w != "плодове" else 15, INK, kk, "c")

def scene_problems(cx, t, T):
    header(cx, SUBJ, TITLE, "Проблеми")
    items = [("person", "застаряващото", "застаряващо население"), ("oil", "вноса", "внос на горива"), ("factory", "замърсяването", "замърсяване"),
             ("gear", "разликите", "разлики между страните"), ("plane", "заминават", "младите заминават")]
    for i, (nm, w, s) in enumerate(items):
        kk = ap(t, W(T, "g1", w)); x, y = 120 + (i % 3) * 360, 170 + (i // 3) * 250
        if i >= 3: x += 180
        card(cx, x, y, 320, 210, BAD, kk, 0.07); icon(cx, nm, x + 160, y + 85, 100, kk); text(cx, s, x + 160, y + 180, 22, INK, kk, "c")

BALN = {"Slovenia": (14.8, 46.15, "Словения"), "Croatia": (16.0, 45.4, "Хърватия"), "Bosnia and Herz.": (17.8, 44.2, "Босна и Х."), "Serbia": (20.9, 44.0, "Сърбия"),
        "Montenegro": (19.3, 42.8, "Ч. гора"), "Macedonia": (21.7, 41.6, "С. Македония"), "Albania": (20.0, 40.9, "Албания"), "Kosovo": (20.9, 42.55, "Косово"),
        "Greece": (22.0, 39.4, "Гърция"), "Bulgaria": (25.3, 42.75, "България"), "Romania": (24.8, 45.9, "Румъния")}
def scene_balkans(cx, t, T):
    header(cx, SUBJ, TITLE, "Балканският полуостров")
    z = ap(t, at(T, "h1", 0.05), 1.6); cam = cam_lerp(CAM_EU, CAM_BK, z)
    kw = ap(t, W(T, "h1", "най-слабо")) * (1 - ap(t, T["h2"][0] - 0.2))
    keu = ap(t, W(T, "h1", "приемането")) * (1 - ap(t, T["h2"][0] - 0.2))
    def col(n):
        if n not in EUROPE: return GRAYL
        if n in BALK:
            c = mix(LAND, (0.95, 0.75, 0.55), kw)
            if keu > 0 and n in EU: c = mix(c, (0.45, 0.62, 0.92), keu)
            return c
        return mix(LAND, GRAYL, z)
    draw_map(cx, cam, col, clipw=870)
    for n, (lo, la, s) in BALN.items(): maplabel(cx, cam, lo, la, s, z * 0.85, 15, MUTED)
    panel(cx, 890, 140, 360, 540, 1)
    if t < T["h2"][0] - 0.2:
        text(cx, "едни от най-слабо", 1070, 200, 26, BAD, kw, "c"); text(cx, "развитите в Европа", 1070, 232, 26, BAD, kw, "c")
        text(cx, "Защо?", 1070, 300, 24, MUTED, ap(t, W(T, "h1", "причината")), "c")
        text(cx, "дълъг преход", 1070, 340, 24, INK, ap(t, W(T, "h1", "преход")), "c"); text(cx, "криза в края на XX в.", 1070, 375, 24, INK, ap(t, W(T, "h1", "кризата")), "c")
        icon(cx, "eu", 990, 470, 70, keu); text(cx, "помага", 1035, 462, 24, OK, keu); text(cx, "членството в ЕС", 1035, 492, 22, OK, keu)
    elif t < T["h3"][0] - 0.2:
        text(cx, "Земеделие", 1070, 190, 30, C_DOB, ap(t, T["h2"][0]), "c")
        for i, (nm, w) in enumerate((("wheat", "пшеница"), ("sunflower", "слънчоглед"), ("corn", "царевица"), ("tobacco", "тютюн"), ("grape", "лозя"))):
            kk = ap(t, W(T, "h2", w)); icon(cx, nm, 950, 245 + i * 64, 48, kk); text(cx, w, 995, 255 + i * 64, 24, INK, kk)
        ko = ap(t, W(T, "h2", "маслини")); kc = ap(t, W(T, "h2", "цитрусови"))
        icon(cx, "olive", 950, 585, 50, ko); icon(cx, "citrus", 1000, 585, 44, kc); text(cx, "Гърция, Албания", 1030, 595, 20, MUTED, ko)
        for lo, la, nm, w in ((26.0, 44.2, "wheat", "пшеница"), (27.5, 43.6, "sunflower", "слънчоглед"), (21.0, 45.3, "corn", "царевица"), (24.5, 41.6, "tobacco", "тютюн"), (25.5, 42.2, "grape", "лозя")):
            x, y = S(cam, lo, la); icon(cx, nm, x, y, 40, ap(t, W(T, "h2", w)))
        for lo, la in ((22.4, 38.2), (20.2, 40.3)):
            x, y = S(cam, lo, la); icon(cx, "olive", x, y, 40, ko); icon(cx, "citrus", x + 30, y + 8, 30, kc)
    elif t < T["h4"][0] - 0.2:
        text(cx, "Електроенергия", 1070, 190, 30, ACCENT, ap(t, T["h3"][0]), "c")
        kk1 = ap(t, W(T, "h3", "козлодуй")); kk2 = ap(t, W(T, "h3", "черна")); kk3 = ap(t, W(T, "h3", "железни"))
        icon(cx, "atom", 950, 270, 60, ap(t, W(T, "h3", "ядрените"))); text(cx, "АЕЦ", 995, 280, 28, ACCENT, ap(t, W(T, "h3", "ядрените")))
        text(cx, "Козлодуй (България)", 950, 330, 22, INK, kk1); text(cx, "Черна вода (Румъния)", 950, 365, 22, INK, kk2)
        icon(cx, "wave", 950, 450, 60, kk3); text(cx, "ВЕЦ", 995, 460, 28, BLUE, kk3)
        text(cx, "Железни врата (Дунав)", 950, 510, 22, INK, kk3)
        for lo, la, s, k, side in ((23.77, 43.75, "Козлодуй", kk1, "l"), (28.05, 44.33, "Черна вода", kk2, "r"), (22.5, 44.67, "Железни врата", kk3, "l")):
            pin(cx, cam, lo, la, s, k, ACCENT if s != "Железни врата" else BLUE, side, 17)
    else:
        text(cx, "Туризъм", 1070, 190, 30, VIOLET, ap(t, T["h4"][0]), "c")
        tour = [(18.09, 42.65, "Дубровник", "дубровник", "l"), (18.84, 42.29, "Будва", "будва", "l"), (19.9, 39.6, "Корфу", "корфу", "l"),
                (25.43, 36.40, "Санторини", "санторини", "r"), (28.04, 43.28, "Златни пясъци", "златни", "r"), (28.1, 43.36, "Албена", "албена", "r")]
        for i, (lo, la, s, w, side) in enumerate(tour):
            kk = ap(t, W(T, "h4", w)); text(cx, s, 940, 240 + i * 34, 22, INK, kk)
            if s != "Албена": pin(cx, cam, lo, la, s, kk, VIOLET, side, 16)
        text(cx, "Пристанища", 1070, 490, 28, BLUE, ap(t, W(T, "h4", "пристанища")), "c")
        ports = [(23.64, 37.94, "Пирея", "пирея", "r"), (27.91, 43.20, "Варна", "варна", "l"), (28.63, 44.17, "Констанца", "констанца", "r")]
        for i, (lo, la, s, w, side) in enumerate(ports):
            kk = ap(t, W(T, "h4", w)); text(cx, s, 940 + i * 105, 530, 20, INK, kk)
            if kk > 0:
                x, y = S(cam, lo, la); icon(cx, "ship", x + (30 if side == "r" else -30), y + 22, 36, kk)
        kd = ap(t, W(T, "h4", "дунав"))
        if kd > 0:
            cx.save(); cx.set_source_rgba(0.15, 0.45, 0.90, kd); cx.set_line_width(6); cx.set_line_cap(1); cx.set_line_join(1)
            pts = [(19.0, 45.2), (20.4, 44.85), (21.4, 44.75), (22.5, 44.67), (22.9, 43.9), (23.8, 43.78), (25.4, 43.65), (26.0, 43.9), (27.3, 44.1), (28.0, 44.3), (28.1, 45.3), (29.6, 45.2)]
            for i, (lo, la) in enumerate(pts):
                x, y = S(cam, lo, la); (cx.move_to if i == 0 else cx.line_to)(x, y)
            cx.stroke(); cx.restore()
            text(cx, "Дунав – търговска река", 1070, 600, 22, BLUE, kd, "c")

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2)
    cx.set_source_rgba(1, 1, 0.97, k); rrect(cx, 110, 170, 1060, 170, 18); cx.fill()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(3); rrect(cx, 110, 170, 1060, 170, 18); cx.stroke()
    text(cx, "Някой е написал:", 150, 220, 26, MUTED, k)
    eq(cx, [("Европа има много нефт и газ и не внася горива.", {"strike": ap(t, at(T, "i2", 0.02))})], 640, 295, 34, t)
    k2 = ap(t, T["i2"][0])
    if k2 > 0:
        text(cx, "Грешно!", 640, 420, 64, BAD, k2, "c")
        text(cx, "Горивата в Европа са до голяма степен изчерпани.", 640, 500, 30, OK, ap(t, W(T, "i2", "изчерпани")), "c")
        text(cx, "Внасят нефт и газ от Близкия изток и Русия.", 640, 550, 30, OK, ap(t, W(T, "i2", "внасят")), "c")
        check(cx, 180, 485, 28, ap(t, W(T, "i2", "изчерпани") + 0.3))

ITEMS = [("wheat", "пшеница", 0), ("car", "автомобили", 1), ("sun", "туризъм", 2), ("coal", "въглища", 0), ("train", "ж.п. транспорт", 2), ("bread", "хляб", 1)]
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    c0, c1 = T["s1"][1], T["s2"][0]
    heads = [(C_DOB, "добивни"), (C_PRE, "преработващи"), (C_OBS, "обслужващи")]
    for i, (col, s) in enumerate(heads):
        kk = ap(t, at(T, "s1", 0.12 + 0.03 * i)); card(cx, 80 + i * 380, 330, 360, 330, col, kk); text(cx, s, 260 + i * 380, 380, 30, col, kk, "c")
    ans = {0: W(T, "s2", "добивни"), 1: W(T, "s2", "преработващи"), 2: W(T, "s2", "обслужващи")}
    cnt = [0, 0, 0]
    words = ["пшеница", "автомобили", "туризъм", "добив", "железопътен", "хляб"]
    for i, (nm, s, g) in enumerate(ITEMS):
        kk = ap(t, W(T, "s1", words[i]))
        x0, y0 = 115 + i * 180, 220
        slot = cnt[g]; cnt[g] += 1
        x1, y1 = 80 + g * 380 + 95 + slot * 170, 470 + 0
        wn = {"пшеница": "пшеницата", "въглища": "въглищата", "автомобили": "автомобилите", "хляб": "хлябът", "туризъм": "туризмът", "ж.п. транспорт": "железопътният"}[s]
        m = ap(t, W(T, "s2", wn), 0.8)
        x, y = lerp(x0, x1, ease(m)), lerp(y0, y1, ease(m))
        icon(cx, nm, x, y - 20, 70, kk); text(cx, s, x, y + 50, 19, INK, kk, "c")
    kr = ap(t, at(T, "s1", 0.85)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0 and t >= c0 - 0.5:
        Xc, Yc, R = 1180, 160, 30
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(7); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 10, 26, VIOLET, kr, "c")
        text(cx, "Спри и помисли", 1130, 168, 22, VIOLET, kr, "r")

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("Добивни", "земеделие, горива, риболов", C_DOB, "добивни"), ("Преработващи", "метали, машини, храни", C_PRE, "преработващи"),
            ("Обслужващи", "транспорт, търговия, туризъм", C_OBS, "обслужващи"), ("Европа", "силно развита, внася горива", BLUE, "европа"),
            ("Балканите", "догонват останалите", OK, "балканите")]
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, "x1", w))
        cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 200, 140 + i * 82, 880, 68, 16); cx.fill()
        text(cx, a, 240, 184 + i * 82, 30, col, kk); text(cx, b, 1040, 184 + i * 82, 24, INK, kk, "r")
    text(cx, "Сега е твой ред!", 640, 640, 64, VIOLET, ap(t, W(T, "x1", "сега")), "c")

SCENES = [(["a1", "a2", "a3"], scene_intro), (["b1", "b2", "b3"], scene_factors), (["c1", "c2"], scene_develop), (["d1", "d2", "d3"], scene_dobivni),
          (["e1"], scene_prerab), (["f1", "f2"], scene_obsl), (["g1"], scene_problems), (["h1", "h2", "h3", "h4"], scene_balkans),
          (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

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
