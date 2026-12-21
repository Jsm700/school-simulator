# Филмче „Швеция“ (география 7 кл., Анубис)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
# Картата: geo.py + countries-50m.json от 7-geografia-politicheska-karta (Natural Earth). Езерата са схематични елипси.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE); sys.path.append(os.path.join(HERE, "..", "7-geografia-politicheska-karta"))
from engine import *
from film_common import *
from lines import LINES
import geo

SUBJ, TITLE = "География и икономика · 7. клас", "Швеция"
at, W = make_sync(LINES)
SEA = (0.83, 0.90, 0.96); GRAYL = (0.90, 0.89, 0.86); SWE = (0.98, 0.80, 0.30); LAKE = (0.62, 0.80, 0.95)
FOREST = (0.25, 0.55, 0.30); ORE = (0.55, 0.35, 0.30); TECH = (0.20, 0.45, 0.85)

P = geo.make_proj(17.5, 61.0, 440, 420, 2050)
NAMES = ["Sweden", "Norway", "Finland", "Denmark", "Estonia", "Latvia", "Lithuania", "Russia", "Germany", "Poland", "Belarus", "Netherlands", "United Kingdom", "Iceland"]
PATHS = {}
for n in NAMES:
    if n not in geo.COUNTRIES: continue
    polys = []
    for poly in geo.COUNTRIES[n]:
        for r in poly:
            pts = [P(lo, la) for lo, la in r if -10 < lo < 45 and 50 < la < 75]
            if len(pts) > 2: polys.append(pts)
    PATHS[n] = polys

def draw_map(cx, colf):
    cx.save(); cx.rectangle(0, 106, 880, 614); cx.clip()
    cx.set_source_rgb(*SEA); cx.paint()
    for n, polys in PATHS.items():
        cx.new_path()
        for pts in polys:
            cx.move_to(*pts[0])
            for p in pts[1:]: cx.line_to(*p)
            cx.close_path()
        cx.set_source_rgb(*colf(n)); cx.fill_preserve(); cx.set_source_rgba(1, 1, 1, 0.9); cx.set_line_width(1.2); cx.stroke()
    cx.restore()

def base(cx, k_swe=1.0):
    draw_map(cx, lambda n: mix(GRAYL, SWE, k_swe) if n == "Sweden" else GRAYL)
    text(cx, "схема", 870, 705, 15, MUTED, 0.8, "r")

def maplabel(cx, lon, lat, s, k, size=20, col=INK):
    if k <= 0: return
    x, y = P(lon, lat); w = text_w(cx, s, size)
    cx.set_source_rgba(1, 1, 1, 0.8 * k); rrect(cx, x - w / 2 - 6, y - size * 0.85, w + 12, size * 1.15, 6); cx.fill()
    text(cx, s, x, y, size, col, k, "c")

def pin(cx, lon, lat, s, k, col=BAD, side="r", size=20):
    if k <= 0: return
    x, y = P(lon, lat); r = 7 + 5 * (1 - k)
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); cx.arc(x, y, r + 2.5, 0, 2 * math.pi); cx.fill()
    cx.new_path(); cx.set_source_rgba(*col, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    if s:
        w = text_w(cx, s, size); tx = x + 14 if side == "r" else x - 14 - w
        cx.set_source_rgba(1, 1, 1, 0.8 * k); rrect(cx, tx - 5, y - size * 0.75, w + 10, size * 1.1, 6); cx.fill()
        text(cx, s, tx, y + size * 0.3, size, INK, k)

def panel(cx, x, y, w, h, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.94 * k); rrect(cx, x, y, w, h, 18); cx.fill()

def lake(cx, lon, lat, rx, ry, ang, k):
    if k <= 0: return
    x, y = P(lon, lat); cx.save(); cx.translate(x, y); cx.rotate(ang); cx.scale(rx, ry)
    cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*LAKE, k); cx.fill()

import sweden as sw
import art
from sweden import tree, ore, chair, bolt, crown, mast

# глобусче за увертюрата
GX, GY, GR = 250, 535, 88
P2 = geo.make_proj(16, 58, GX, GY, GR * 2.6)
from shapely.geometry import Polygon as _P0, box as _box
def _gp(names):
    out = []
    B = _box(-25, 40, 60, 75)
    for n in names:
        for poly in geo.COUNTRIES.get(n, []):
            if len(poly[0]) < 4: continue
            g = _P0(poly[0]).buffer(0).intersection(B)
            for gg in (g.geoms if hasattr(g, "geoms") else [g]):
                if gg.is_empty or gg.geom_type != "Polygon": continue
                out.append([P2(lo, la) for lo, la in gg.exterior.coords])
    return out
G_ALL = _gp(["Norway", "Finland", "Denmark", "Estonia", "Latvia", "Lithuania", "Russia", "Germany", "Poland", "Belarus", "Netherlands", "United Kingdom", "Ireland",
             "France", "Spain", "Portugal", "Italy", "Austria", "Switzerland", "Czechia", "Slovakia", "Hungary", "Romania", "Ukraine", "Bulgaria", "Serbia", "Croatia",
             "Bosnia and Herz.", "Greece", "Turkey", "Belgium", "Iceland", "Moldova", "Slovenia", "Macedonia", "Albania", "Montenegro", "Kosovo"])
G_SWE = _gp(["Sweden"])

# силует на България (за „4 пъти“)
def _bg_shape():
    pts = max((r for poly in geo.COUNTRIES["Bulgaria"] for r in poly), key=len)
    PB = geo.make_proj(25.3, 42.7, 0, 0, 1)
    xy = [PB(lo, la) for lo, la in pts]; xs = [p[0] for p in xy]; ys = [p[1] for p in xy]
    w = max(xs) - min(xs); cxm = (max(xs) + min(xs)) / 2; cym = (max(ys) + min(ys)) / 2
    return [((x - cxm) / w, (y - cym) / w) for x, y in xy]
BGS = _bg_shape()
def bg_sil(cx, x, y, w, k, col=FREE if "FREE" in globals() else (0.55, 0.80, 0.52)):
    if k <= 0: return
    cx.new_path()
    for px, py in BGS: cx.line_to(x + px * w, y + py * w)
    cx.close_path(); cx.set_source_rgba(0.55, 0.80, 0.52, k); cx.fill_preserve(); cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(1.5); cx.stroke()

def icard(cx, x, y, w, h, k):
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y, w, h, 20); cx.set_source_rgba(1, 1, 1, 0.92 * k); cx.fill_preserve(); cx.set_source_rgba(*LINE, k); cx.set_line_width(3); cx.stroke()

def trees_on_map(cx, t, t0, n=46, spread=0.06, k=1.0):
    rnd = random.Random(11); out = 0
    while out < n:
        la = 56.5 + rnd.random() * 12.5; lo = 11.5 + rnd.random() * 13.0
        if not _in_swe(lo, la): continue
        x, y = P(lo, la); tree(cx, x, y + 8, 26, k * ap(t, t0 + spread * out, 0.4)); out += 1

import random
from shapely.geometry import Polygon as _Poly, Point as _Pt
from shapely.ops import unary_union as _uu
_SWE = _uu([_Poly(r[0]).buffer(0) for r in geo.COUNTRIES["Sweden"] if len(r[0]) > 3]).buffer(-0.35)
def _in_swe(lo, la): return _SWE.contains(_Pt(lo, la))

def stockholm(cx, x, y, w, h, k, t, kb=1.0):
    """схематичен Стокхолм: острови, мостове, цветни фасади"""
    if k <= 0: return
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 14); cx.clip()
    cx.set_source_rgba(0.55, 0.75, 0.95, k); cx.paint()
    cx.new_path(); cx.rectangle(x, y, w * 0.38, h); cx.set_source_rgba(0.62, 0.82, 0.90, k); cx.fill()      # Меларен (сладка вода)
    isl = [(0.17, 0.55, 0.12, 0.20), (0.47, 0.52, 0.13, 0.17), (0.76, 0.28, 0.13, 0.13), (0.78, 0.76, 0.13, 0.14), (0.47, 0.14, 0.16, 0.09), (0.47, 0.90, 0.17, 0.09)]
    for i, (u, v, rw, rh) in enumerate(isl):
        cx.new_path(); cx.save(); cx.translate(x + u * w, y + v * h); cx.scale(rw * w, rh * h); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore()
        cx.set_source_rgba(0.88, 0.86, 0.72, k); cx.fill_preserve(); cx.set_source_rgba(0.70, 0.68, 0.55, k); cx.set_line_width(2); cx.stroke()
    def edge(i, j):
        u, v, rw, rh = isl[i]; u2, v2 = isl[j][:2]; a = math.atan2((v2 - v) * h, (u2 - u) * w)
        return x + u * w + 0.92 * rw * w * math.cos(a), y + v * h + 0.92 * rh * h * math.sin(a)
    for (a, b2) in ((0, 1), (1, 2), (1, 3), (1, 4), (1, 5)):
        p0 = edge(a, b2); p1 = edge(b2, a)
        cx.new_path(); cx.move_to(*p0); cx.line_to(*p1); cx.set_source_rgba(0.45, 0.38, 0.32, k * kb); cx.set_line_width(6); cx.stroke()
    # фасади (стария град на средния остров)
    cols = [(0.90, 0.55, 0.25), (0.95, 0.80, 0.35), (0.80, 0.30, 0.25), (0.95, 0.65, 0.50), (0.60, 0.45, 0.30)]
    bx = x + 0.50 * w - 50; by = y + 0.50 * h + 8
    for i, c in enumerate(cols):
        hh = 34 + 8 * (i % 2); cx.new_path(); cx.rectangle(bx + i * 20, by - hh, 20, hh); cx.set_source_rgba(*c, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(1.5); cx.stroke()
        cx.new_path(); cx.move_to(bx + i * 20, by - hh); cx.line_to(bx + i * 20 + 10, by - hh - 10); cx.line_to(bx + i * 20 + 20, by - hh); cx.close_path(); cx.set_source_rgba(0.35, 0.25, 0.22, k); cx.fill()
        for j in range(2): cx.new_path(); cx.rectangle(bx + i * 20 + 6, by - hh + 8 + j * 12, 8, 6); cx.set_source_rgba(1, 1, 1, 0.9 * k); cx.fill()
    cx.new_path(); cx.move_to(bx + 50, by - 44); cx.line_to(bx + 55, by - 74); cx.line_to(bx + 60, by - 44); cx.close_path(); cx.set_source_rgba(0.30, 0.50, 0.40, k); cx.fill()   # кула
    cx.restore()

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    ksw = ap(t, W(T, "a0", "шведско"))
    items = [("мебелите", "мебели"), ("колите", "коли"), ("телефонните", "мрежи")]
    for i, (w, lab) in enumerate(items):
        kk = ap(t, W(T, "a0", w)); x0 = 90 + i * 380; y0 = 126
        if kk <= 0: continue
        sc = 0.9 + 0.1 * ease(min(1, (t - W(T, "a0", w)) / 0.4))
        icard(cx, x0, y0, 330, 250, kk)
        cx.save(); cx.translate(x0 + 165, y0 + 210); cx.scale(sc, sc); cx.translate(-(x0 + 165), -(y0 + 210))
        if i == 0: sw.armchair(cx, x0 + 150, y0 + 210, 1.1, kk)
        elif i == 1: sw.car(cx, x0 + 165, y0 + 200, 1.35, kk)
        else: sw.phone(cx, x0 + 165, y0 + 150, 0.9, kk, t)
        cx.restore()
        text(cx, lab, x0 + 165, y0 + 238, 22, MUTED, kk, "c")
        if ksw > 0:
            cx.save(); cx.translate(x0 + 290, y0 + 26); cx.rotate(0.25 - 0.25 * ease(ksw)); cx.scale(lerp(1.6, 1, ease(ksw)), lerp(1.6, 1, ease(ksw)))
            sw.swe_flag(cx, -26, -16, 52, ap(t, W(T, "a0", "шведско") + 0.2 * i, 0.3)); cx.restore()
    kg = ap(t, W(T, "a0", "десет"))
    sw.globe(cx, GX, GY, GR, kg, P2, G_SWE, G_ALL)
    if kg > 0:
        for i in range(10): sw.person_icon(cx, 380 + (i % 5) * 30, 520 + (i // 5) * 42, 34, ap(t, W(T, "a0", "десет") + 0.06 * i), [(0.20, 0.55, 0.62), (0.85, 0.45, 0.25), (0.45, 0.35, 0.65), (0.30, 0.55, 0.35), (0.80, 0.30, 0.35)][i % 5])
        text(cx, "≈ 10 млн", 445, 600, 26, INK, kg, "c")
    kn = ap(t, W(T, "a0", "север"))
    if kn > 0:
        arrow(cx, GX + 70, GY - 20, GX + 30, GY - 70, kn, BAD, 4); text(cx, "далеч на север", GX + 80, GY - 64, 20, BAD, kn)
    kq = ap(t, W(T, "a0", "богата"))
    if kq > 0:
        for i, ln in enumerate(("Как една северна страна", "е станала толкова богата?")): text(cx, ln, 900, 500 + i * 38, 30, INK, kq, "c")
        for i in range(5):
            f = (t * 0.7 + i * 0.2) % 1; sw.coin(cx, 760 + i * 70, 470 - 30 * math.sin(f * math.pi), 14, kq * 0.9)
    tp = [("къде е", "къде"), ("стопанството", "стопанството"), ("как живеят", "живеят")]
    for i, (lab, w) in enumerate(tp):
        kk = ap(t, W(T, "a0", w)); x = 640 + 260 + i * 120 - 260
        x = 560 + i * 230; y = 660
        if kk <= 0: continue
        if i == 0:
            cx.new_path(); cx.arc(x, y - 20, 11, math.pi, 2 * math.pi); cx.line_to(x, y); cx.close_path(); cx.set_source_rgba(*BAD, kk); cx.fill()
        elif i == 1: sw.coin(cx, x, y - 12, 12, kk)
        else: sw.house(cx, x, y, 30, kk)
        text(cx, lab, x + 22, y - 4, 26, INK, kk)

MOUNT = [(12.2, 59.6), (12.5, 61.2), (12.8, 62.7), (13.8, 64.4), (15.6, 65.9), (17.6, 67.6), (19.4, 68.6)]
def scene_pos(cx, t, T):
    header(cx, SUBJ, TITLE, "Къде е Швеция")
    ks = ap(t, W(T, "b1", "швеция"), 0.8)
    base(cx, ks)
    if ks > 0:
        x, y = P(16.0, 63.3); sw.swe_flag(cx, x, y - 64, 54, ks, True, t)
    maplabel(cx, 15.4, 60.4, "ШВЕЦИЯ", ks, 26, INK)
    km = ap(t, W(T, "b1", "планини"))
    for i, (lo, la) in enumerate(MOUNT):
        x, y = P(lo, la); sw.mountains(cx, [(x - 6, y)], ap(t, W(T, "b1", "планини") + 0.12 * i, 0.3), 1.0)
    maplabel(cx, 9.0, 64.9, "Скандинавски планини", km, 18, (0.45, 0.32, 0.20))
    maplabel(cx, 6.2, 62.6, "Скандинавски полуостров", ap(t, W(T, "b1", "полуостров")), 17, MUTED)
    maplabel(cx, 9.0, 61.0, "Норвегия", ap(t, W(T, "b1", "норвегия")), 20)
    maplabel(cx, 26.5, 64.0, "Финландия", ap(t, W(T, "b1", "финландия")), 20)
    kb = ap(t, W(T, "b1", "балтийско"))
    for lo, la in ((19.0, 56.0), (20.5, 58.0)): x, y = P(lo, la); sw.waves(cx, x, y, kb, t)
    maplabel(cx, 19.6, 57.1, "Балтийско море", kb, 20, BLUE)
    kz = ap(t, W(T, "b1", "ботническият"))
    for lo, la in ((20.0, 61.6), (21.5, 63.6)): x, y = P(lo, la); sw.waves(cx, x - 20, y, kz, t, 2)
    maplabel(cx, 26.5, 61.4, "Ботнически залив", kz, 18, BLUE)
    if kz > 0: x0, y0 = P(25.0, 61.6); x1, y1 = P(20.6, 62.5); arrow(cx, x0 - 40, y0 - 8, x1, y1, kz, BLUE, 3)
    kb2 = ap(t, T["b2"][0])
    if kb2 > 0:
        panel(cx, 900, 150, 350, 470, kb2)
        text(cx, "най-голямата", 1075, 196, 28, INK, kb2, "c"); text(cx, "скандинавска държава", 1075, 228, 22, MUTED, kb2, "c")
        # Швеция до 4 Българии (схема)
        k4 = ap(t, W(T, "b2", "четири"))
        for i in range(4):
            kk = ap(t, W(T, "b2", "четири") + 0.35 * i, 0.3); bx = 1000 + (i % 2) * 150; by = 300 + (i // 2) * 100
            sc = 1 + 0.3 * max(0.0, 1 - (t - W(T, "b2", "четири") - 0.35 * i) / 0.3) if kk > 0 else 1
            bg_sil(cx, bx, by, 130 * sc, kk)
            text(cx, str(i + 1), bx, by + 8, 22, (1, 1, 1), kk, "c")
        text(cx, "≈ 4 × България", 1075, 520, 30, OK, k4, "c"); text(cx, "≈ 450 000 км²", 1075, 560, 22, MUTED, k4, "c")

def scene_nature(cx, t, T):
    header(cx, SUBJ, TITLE, "Природа")
    base(cx)
    kp = ap(t, W(T, "c1", "полярния"))
    if kp > 0:
        pts = [P(lo, 66.56) for lo in range(4, 36)]
        cx.set_source_rgba(*BLUE, kp); cx.set_line_width(3); cx.set_dash([10, 6]); cx.move_to(*pts[0])
        for p in pts[1:]: cx.line_to(*p)
        cx.stroke(); cx.set_dash([]); maplabel(cx, 26.0, 66.9, "Полярен кръг", kp, 18, BLUE)
    if t < T["c2"][0] - 0.2:
        kd = ap(t, W(T, "c1", "полярен ден")); kn = ap(t, W(T, "c1", "полярна нощ"))
        panel(cx, 900, 140, 350, 520, max(kd, kn))
        sw.sky_day(cx, 915, 155, 320, 220, kd, t); text(cx, "лято: полярен ден", 1075, 400, 24, INK, kd, "c"); text(cx, "слънцето не залязва", 1075, 426, 18, MUTED, kd, "c")
        sw.sky_night(cx, 915, 445, 320, 170, kn, t); text(cx, "зима: полярна нощ", 1075, 645, 24, INK, kn, "c")
        return
    kl = ap(t, W(T, "c2", "езера"))
    rnd = random.Random(4); n = 0
    while n < 70:
        la = 55.8 + rnd.random() * 13; lo = 11.5 + rnd.random() * 13
        if not _in_swe(lo, la): continue
        lake(cx, lo, la, 2 + rnd.random() * 5, 1.5 + rnd.random() * 3, rnd.random() * 3, ap(t, W(T, "c2", "езера") + 0.02 * n, 0.3)); n += 1
    for lo, la, rx, ry, a in ((13.4, 58.9, 22, 12, -0.4), (14.5, 58.2, 6, 18, 0.2), (16.5, 59.4, 14, 5, 0)): lake(cx, lo, la, rx, ry, a, kl)
    kr = ap(t, W(T, "c2", "реки"), 1.2)
    if kr > 0:
        for (lo0, la0, lo1, la1) in ((16.0, 67.5, 22.0, 65.7), (14.0, 66.0, 19.5, 63.8), (13.5, 64.0, 17.4, 62.4), (13.0, 62.0, 17.2, 60.7), (17.5, 68.0, 23.5, 66.0)):
            x0, y0 = P(lo0, la0); x1, y1 = P(lo1, la1); cx.new_path(); cx.move_to(x0, y0)
            for j in range(1, 21):
                u = j / 20 * kr; cx.line_to(lerp(x0, x1, u) + 6 * math.sin(u * 9), lerp(y0, y1, u))
            cx.set_source_rgba(*BLUE, 1); cx.set_line_width(3); cx.stroke()
    kf = ap(t, W(T, "c2", "горите"))
    trees_on_map(cx, t, W(T, "c2", "горите"), 46, 0.03)
    if kl > 0:
        panel(cx, 900, 170, 350, 330, max(kl, kf))
        lake_k = kl; cx.new_path(); cx.save(); cx.translate(940, 220); cx.scale(22, 12); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*LAKE, lake_k); cx.fill()
        text(cx, "хиляди езера", 980, 230, 26, BLUE, kl)
        if kr > 0:
            cx.new_path(); cx.move_to(925, 290)
            for j in range(1, 11): cx.line_to(925 + j * 3, 290 - j * 2.5 + 5 * math.sin(j))
            cx.set_source_rgba(*BLUE, kr); cx.set_line_width(4); cx.stroke()
        text(cx, "пълноводни реки", 980, 290, 24, BLUE, kr)
        tree(cx, 940, 372, 40, kf); text(cx, "гори: над половината", 980, 350, 24, FOREST, kf); text(cx, "от територията", 980, 380, 22, FOREST, kf)
        # кръгче половина+
        if kf > 0:
            a1 = -math.pi / 2 + 2 * math.pi * 0.62 * ease(kf)
            cx.new_path(); cx.arc(1075, 448, 34, 0, 2 * math.pi); cx.set_source_rgba(0.9, 0.9, 0.88, kf); cx.fill()
            cx.new_path(); cx.move_to(1075, 448); cx.arc(1075, 448, 34, -math.pi / 2, a1); cx.close_path(); cx.set_source_rgba(*FOREST, kf); cx.fill()
            text(cx, "> ½", 1130, 458, 24, FOREST, kf)

def scene_people(cx, t, T):
    header(cx, SUBJ, TITLE, "Население и столица")
    base(cx)
    kp = ap(t, W(T, "d1", "населението")); km = ease(ap(t, W(T, "d1", "повечето"), 2.0))
    if kp > 0:
        rnd = random.Random(3); n = 0
        cols = [(0.20, 0.55, 0.62), (0.85, 0.45, 0.25), (0.45, 0.35, 0.65), (0.30, 0.55, 0.35), (0.80, 0.30, 0.35)]
        while n < 60:
            la0 = 56 + rnd.random() * 12; lo0 = 12 + rnd.random() * 11
            if not _in_swe(lo0, la0): continue
            la1 = 55.8 + (rnd.random() ** 1.5) * 4.5; lo1 = 12.8 + rnd.random() * 5.5
            if not _in_swe(lo1, la1): lo1, la1 = 15.0 + rnd.random() * 2, 57 + rnd.random() * 2
            stay = rnd.random() < 0.15
            lo, la = (lo0, la0) if stay else (lerp(lo0, lo1, km), lerp(la0, la1, km))
            x, y = P(lo, la); sw.person_icon(cx, x, y + 6, 22, ap(t, W(T, "d1", "населението") + 0.01 * n), cols[n % 5]); n += 1
        panel(cx, 900, 150, 350, 140, kp)
        for i in range(10): sw.person_icon(cx, 935 + i * 31, 215, 30, ap(t, W(T, "d1", "населението") + 0.05 * i), cols[i % 5])
        text(cx, "≈ 10 милиона", 1075, 250, 28, INK, kp, "c"); text(cx, "повечето — на топлия юг", 1075, 278, 20, BAD, ap(t, W(T, "d1", "повечето")), "c")
    ks = ap(t, T["d2"][0])
    lake(cx, 16.8, 59.45, 22, 5, 0, ap(t, W(T, "d2", "меларен")))
    pin(cx, 18.07, 59.33, "Стокхолм", ks, BAD, "r", 24)
    if ks > 0:
        panel(cx, 900, 310, 350, 330, ks)
        stockholm(cx, 915, 325, 320, 230, ap(t, W(T, "d2", "острови")), t, ap(t, W(T, "d2", "острови") + 0.8))
        km2 = ap(t, W(T, "d2", "меларен")); kbm = ap(t, W(T, "d2", "балтийско"))
        if km2 > 0:
            cx.new_path(); rrect(cx, 922, 520, 92, 26, 6); cx.set_source_rgba(1, 1, 1, 0.85 * km2); cx.fill(); text(cx, "Меларен", 968, 539, 17, BLUE, km2, "c")
        if kbm > 0:
            cx.new_path(); rrect(cx, 1100, 520, 128, 26, 6); cx.set_source_rgba(1, 1, 1, 0.85 * kbm); cx.fill(); text(cx, "Балтийско море", 1164, 539, 17, BLUE, kbm, "c")
        text(cx, "Стокхолм — върху много острови", 1075, 588, 20, INK, ap(t, W(T, "d2", "острови")), "c")
        if km2 > 0: arrow(cx, 1000, 610, 1150, 610, kbm, BLUE, 3)

def scene_gov(cx, t, T):
    header(cx, SUBJ, TITLE, "Управление")
    ctext(cx, "конституционна монархия", 640, 165, 38, VIOLET, ap(t, W(T, "e1", "конституционна")))
    kc = ap(t, W(T, "e1", "кралят")); kd = ap(t, W(T, "e1", "решенията")); kp = ap(t, W(T, "e1", "парламент"))
    # кралят
    if kc > 0:
        cx.new_path(); rrect(cx, 100, 200, 340, 360, 22); cx.set_source_rgba(0.98, 0.94, 0.82, 0.8 * kc); cx.fill()
        sw.king(cx, 270, 470, 0.95, kc)
        cx.new_path(); rrect(cx, 150, 470, 240, 40, 8); cx.set_source_rgba(0.55, 0.12, 0.18, kc); cx.fill()
        text(cx, "кралят", 270, 498, 24, (1, 1, 1), kc, "c"); text(cx, "държавен глава", 270, 540, 22, MUTED, kc, "c")
    # парламентът и правителството — решенията
    if kd > 0 or kp > 0:
        kk = max(kd, kp)
        cx.new_path(); rrect(cx, 500, 200, 680, 400, 22); cx.set_source_rgba(0.90, 0.95, 1.0, 0.8 * kk); cx.fill()
        sw.parliament(cx, 760, 440, 340, kk, ap(t, W(T, "e1", "избраният"), 0.6), t)
        text(cx, "избран парламент", 760, 560, 24, INK, kp, "c")
        # правителството
        kg = ap(t, W(T, "e1", "правителството"))
        if kg > 0:
            cx.new_path(); rrect(cx, 990, 380, 160, 22, 6); cx.set_source_rgba(*WOOD if False else (0.62, 0.43, 0.26), kg); cx.fill()
            for i in range(3): art.person(cx, 1020 + i * 50, 400, 0.32, kg, dict(hair=(0.3, 0.2, 0.15), shirt=[(0.25, 0.30, 0.45), (0.45, 0.30, 0.40), (0.25, 0.40, 0.35)][i], pants=(0.2, 0.2, 0.25), kind="dad" if i != 1 else "lady"), "neutral", legs=False)
            text(cx, "правителство", 1070, 440, 22, INK, kg, "c")
        # печат „решения“
        if kd > 0:
            f = ease(ap(t, W(T, "e1", "решенията") + 0.2, 0.5)); sc = lerp(1.8, 1, f)
            cx.save(); cx.translate(1060, 270); cx.rotate(-0.15); cx.scale(sc, sc)
            cx.new_path(); rrect(cx, -95, -30, 190, 60, 10); cx.set_source_rgba(*OK, 0.12 * kd); cx.fill_preserve(); cx.set_source_rgba(*OK, kd); cx.set_line_width(4); cx.stroke()
            text(cx, "РЕШЕНИЯТА", 0, 10, 28, OK, kd, "c"); cx.restore()
    # ЕС
    ke = ap(t, W(T, "e1", "европейския")); k95 = ap(t, W(T, "e1", "хиляда"))
    if k95 > 0:
        cx.new_path(); rrect(cx, 260, 615, 760, 90, 18); cx.set_source_rgba(1, 1, 1, 0.92 * k95); cx.fill()
        sw.eu_ring(cx, 360, 660, 32, k95, ap(t, W(T, "e1", "европейския"), 1.2), t)
        text(cx, "1995", 470, 674, 40, (0.10, 0.25, 0.65), k95); text(cx, "член на Европейския съюз", 590, 672, 28, INK, ke)

def scene_econ(cx, t, T):
    header(cx, SUBJ, TITLE, "Стопанство")
    base(cx)
    kf = ap(t, W(T, "f1", "горите"))
    trees_on_map(cx, t, W(T, "f1", "горите"), 34, 0.02)
    kk = ap(t, W(T, "f2", "кируна"))
    if kk > 0: x, y = P(20.2, 67.85); sw.mine(cx, x + 10, y + 46, 34, kk); ore(cx, x + 50, y + 40, 30, kk)
    pin(cx, 20.2, 67.85, "Кируна", kk, (0.55, 0.35, 0.30), "r", 20)
    kt = ap(t, T["f3"][0])
    techs = [(12.6, 57.9, "автомобили"), (15.0, 58.3, "камиони"), (18.0, 59.4, "телекомуникационна"), (14.3, 56.9, "мебели")]
    for i, (lo, la, w) in enumerate(techs):
        x, y = P(lo, la); kk2 = ap(t, W(T, "f3", w))
        if i == 0: sw.car(cx, x, y + 10, 0.28, kk2)
        elif i == 1: sw.truck(cx, x, y + 10, 0.26, kk2)
        elif i == 2: sw.mast(cx, x, y + 14, 34, kk2, t)
        else: chair(cx, x, y, 34, kk2)
    kh = ap(t, W(T, "f3", "реките"))
    for i, (lo, la) in enumerate(((19.6, 66.4), (17.0, 64.4), (15.6, 62.8))):
        x, y = P(lo, la); bolt(cx, x, y, 30, ap(t, W(T, "f3", "реките") + 0.2 * i))
    # каре с нарисуваните вериги
    rows = [("1. гори", (0.20, 0.52, 0.30), kf), ("2. желязна руда", (0.55, 0.35, 0.30), ap(t, W(T, "f2", "руда"))),
            ("3. високи технологии", (0.20, 0.45, 0.85), kt), ("ток от реките", BLUE, kh)]
    for i, (a, col, k) in enumerate(rows):
        if k <= 0: continue
        y0 = 120 + i * 148; panel(cx, 895, y0, 365, 140, k); text(cx, a, 912, y0 + 30, 22, col, k)
        cy = y0 + 110
        if i == 0:
            tree(cx, 935, cy, 60, k); kl = ap(t, W(T, "f1", "дървесината")); arrow(cx, 960, cy - 25, 985, cy - 25, kl, MUTED, 2); sw.logs(cx, 1020, cy - 20, 50, kl)
            kp1, km1, kh1 = ap(t, W(T, "f1", "хартия")), ap(t, W(T, "f1", "мебели")), ap(t, W(T, "f1", "къщи"))
            arrow(cx, 1060, cy - 25, 1085, cy - 25, kp1, MUTED, 2)
            sw.paper(cx, 1110, cy - 25, 44, kp1); chair(cx, 1165, cy - 18, 46, km1); sw.house(cx, 1225, cy, 52, kh1)
        elif i == 1:
            sw.mine(cx, 950, cy, 40, k); f = ((t - W(T, "f2", "руда")) * 0.25) % 1
            cx.new_path(); cx.move_to(930, cy + 2); cx.line_to(1150, cy + 2); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
            for j in range(3): sw.wagon(cx, 990 + j * 40 + 60 * f, cy, 36, k)
            sw.ship(cx, 1210, cy - 4, 40, ap(t, W(T, "f2", "изнася"))); text(cx, "износ", 1210, cy - 42, 16, MUTED, ap(t, W(T, "f2", "изнася")), "c")
        elif i == 2:
            sw.car(cx, 960, cy, 0.42, ap(t, W(T, "f3", "автомобили"))); sw.truck(cx, 1060, cy, 0.4, ap(t, W(T, "f3", "камиони")))
            sw.mast(cx, 1150, cy, 52, ap(t, W(T, "f3", "телекомуникационна")), t); chair(cx, 1215, cy - 20, 44, ap(t, W(T, "f3", "мебели")))
        else:
            sw.dam(cx, 1000, cy, 60, k, t); text(cx, "водноелектрически", 1160, cy - 40, 17, INK, k, "c"); text(cx, "централи", 1160, cy - 16, 17, INK, k, "c")

def scene_model(cx, t, T):
    header(cx, SUBJ, TITLE, "Скандинавски модел")
    ctext(cx, "висок жизнен стандарт", 640, 160, 34, OK, ap(t, W(T, "g1", "жизнен")))
    kd = ap(t, W(T, "g1", "данъците")); ks = ap(t, W(T, "g1", "държавата"))
    SX, SY = 640, 380
    # работещи хора → монети → държавата
    for i, (st, x) in enumerate(((art.BOY, 110), (art.LADY, 215), (art.DAD, 320))):
        art.person(cx, x, 380, 0.55, ap(t, W(T, "g1", "данъците") - 0.6 + 0.15 * i), st, "smile")
    if kd > 0:
        text(cx, "високи данъци", 215, 450, 26, BAD, kd, "c")
        for j in range(9):
            f = ((t - W(T, "g1", "данъците")) * 0.6 + j / 9) % 1
            x0, y0 = 215 + 60 * math.sin(j * 2.1), 230
            sw.coin(cx, lerp(x0, SX - 120, f), lerp(y0, SY - 110, f) - 50 * math.sin(f * math.pi), 13, kd * min(1, f * 6, (1 - f) * 6))
    if ks > 0:
        sw.parliament(cx, SX, SY, 220, ks, 0.0, t, False)
        cx.new_path(); rrect(cx, SX - 70, SY + 6, 140, 34, 8); cx.set_source_rgba(*SBLUE if False else (0.0, 0.42, 0.66), ks); cx.fill()
        text(cx, "държавата", SX, SY + 30, 22, (1, 1, 1), ks, "c")
    # от държавата → към хората
    targets = [("образование", 250, 640, "безплатно образование"), ("здравеопазване", 520, 650, "добро здравеопазване"),
               ("децата", 790, 650, "грижа за децата"), ("възрастните", 1070, 640, "и за възрастните")]
    for i, (w, x, y, lab) in enumerate(targets):
        kk = ap(t, W(T, "g1", w))
        if kk <= 0: continue
        for j in range(4):
            f = ((t - W(T, "g1", w)) * 0.7 + j / 4) % 1
            sw.coin(cx, lerp(SX, x, f), lerp(SY + 50, y - 110, f), 11, kk * min(1, f * 6, (1 - f) * 6))
        if i == 0: sw.school(cx, x, y - 20, 110, kk)
        elif i == 1: sw.hospital(cx, x, y - 20, 100, kk)
        elif i == 2: sw.kindergarten(cx, x, y - 25, 110, kk)
        else: sw.pensioner(cx, x, y - 62, 0.42, kk)
        text(cx, lab, x, y + 12, 20, INK, kk, "c"); check(cx, x - text_w(cx, lab, 20) / 2 - 18, y + 4, 11, kk)
    kn = ap(t, W(T, "g1", "нарича"))
    if kn > 0:
        cx.new_path(); rrect(cx, 840, 200, 400, 120, 18); cx.set_source_rgba(1, 1, 1, 0.92 * kn); cx.fill_preserve(); cx.set_source_rgba(*VIOLET, kn); cx.set_line_width(4); cx.stroke()
        text(cx, "СКАНДИНАВСКИ", 1040, 250, 32, VIOLET, kn, "c"); text(cx, "МОДЕЛ", 1040, 292, 32, VIOLET, kn, "c")

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    c0, c1 = T["s1"][1], T["s2"][0]
    base(cx)
    kg = ap(t, W(T, "s2", "горите")); kr = ap(t, W(T, "s2", "руда")); kt = ap(t, W(T, "s2", "технологии"))
    pulse = 0.5 + 0.5 * math.sin(t * 6)
    trees_on_map(cx, t, T["s1"][0] - 1, 34, 0.0)
    x, y = P(20.2, 67.85); sw.mine(cx, x + 10, y + 46, 34, 1); ore(cx, x + 50, y + 40, 30, 1)
    pin(cx, 20.2, 67.85, "Кируна", 1, (0.55, 0.35, 0.30), "r", 20)
    if kg > 0:
        for lo, la in ((15.5, 64.0), (14.0, 61.5)):
            x, y = P(lo, la); cx.new_path(); cx.arc(x, y, 60 + 8 * pulse, 0, 2 * math.pi); cx.set_source_rgba(0.20, 0.52, 0.30, kg * (0.5 + 0.5 * pulse)); cx.set_line_width(5); cx.stroke()
    if kr > 0:
        x, y = P(20.2, 67.85); cx.new_path(); cx.arc(x + 25, y + 25, 50 + 8 * pulse, 0, 2 * math.pi); cx.set_source_rgba(0.55, 0.35, 0.30, kr * (0.5 + 0.5 * pulse)); cx.set_line_width(5); cx.stroke()
    panel(cx, 895, 140, 365, 520, 1)
    for i, ln in enumerate(("Кои две природни", "богатства са в основата", "на шведската", "промишленост?")): text(cx, ln, 1077, 195 + i * 36, 27, INK, ap(t, W(T, "s1", "кои")), "c")
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1077, 430, 44)
    tree(cx, 960, 420, 70, kg); text(cx, "гори", 960, 460, 24, (0.20, 0.52, 0.30), kg, "c")
    ore(cx, 1190, 395, 60, kr); text(cx, "желязна руда", 1190, 460, 22, (0.55, 0.35, 0.30), kr, "c")
    if kt > 0:
        cx.new_path(); rrect(cx, 915, 500, 325, 140, 14); cx.set_source_rgba(0.20, 0.45, 0.85, 0.08 * kt); cx.fill()
        sw.car(cx, 990, 585, 0.45, kt); sw.mast(cx, 1100, 590, 60, kt, t); chair(cx, 1180, 565, 44, kt)
        text(cx, "→ високи технологии", 1077, 625, 22, (0.20, 0.45, 0.85), kt, "c")

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("Положение", "Скандинавски п-в, столица Стокхолм", (0.75, 0.55, 0.0), "скандинавска"), ("Управление", "конституционна монархия", VIOLET, "монархия"),
            ("Стопанство", "гори, желязна руда, технологии", OK, "стопанството")]
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, "x1", w)); y = 160 + i * 130; h = 110
        cx.new_path(); cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 290, y, 880, h, 18); cx.fill()
        cy = y + h / 2
        if i == 0: sw.swe_flag(cx, 155, cy - 22, 70, kk)
        elif i == 1: sw.crown(cx, 190, cy, 80, kk)
        else: tree(cx, 140, cy + 30, 56, kk); ore(cx, 195, cy + 12, 34, kk); sw.car(cx, 245, cy + 30, 0.3, kk)
        text(cx, a, 320, cy + 11, 30, col, kk); text(cx, b, 1140, cy + 9, 25, INK, kk, "r")
    ctext(cx, "Сега е твой ред!", 640, 640, 56, VIOLET, ap(t, W(T, "x1", "сега")))

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_pos), (["c1", "c2"], scene_nature), (["d1", "d2"], scene_people), (["e1"], scene_gov),
          (["f1", "f2", "f3"], scene_econ), (["g1"], scene_model), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
