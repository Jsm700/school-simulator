# Рисунки за „Великобритания“: карта с четирите части, Лондон, парна машина, фабрика, разрез, Сити, платформа, ЕС.
# Всяка fn(cx, k, …) рисува с начало (0, 0) = средата на основата; слага се с put(). Нищо не мърда само.
import math, os, random, sys
_D = os.path.dirname(os.path.abspath(__file__))
for _p in ("7-bel-uslovno", "7-fizika-svetlina", "7-geografia-shvetsia", "7-geografia-politicheska-karta"): sys.path.append(os.path.join(_D, "..", _p))
from engine import *
import art, geo
from light import pop, put, circ, tag, tick, cross, thermo
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union

TAU = 2 * math.pi
RED = (0.80, 0.13, 0.17); NAVY = (0.05, 0.16, 0.42); BRICK = (0.72, 0.36, 0.27); STONE = (0.90, 0.82, 0.64); STONED = (0.78, 0.68, 0.48)
IRON = (0.38, 0.41, 0.47); STEEL = (0.68, 0.72, 0.78); COALC = (0.16, 0.16, 0.19); OREC = (0.68, 0.33, 0.22); BRASS = (0.88, 0.66, 0.25)
SEAC = (0.80, 0.89, 0.96); LANDG = (0.90, 0.89, 0.85); UKC = (0.96, 0.78, 0.38); WARM = (0.93, 0.40, 0.20); WOOD = (0.70, 0.49, 0.30); GLASS = (0.72, 0.87, 0.97)
SMOKE = (0.74, 0.74, 0.77); GRASS = (0.56, 0.76, 0.46); SOIL = (0.62, 0.48, 0.36)
ENG, SCO, WAL, NIR = (0.93, 0.50, 0.43), (0.42, 0.60, 0.88), (0.46, 0.74, 0.50), (0.70, 0.56, 0.86)

def go(t, t0, d=1.0): return ease((t - t0) / d)
def F(cx, col, k, lw=2.5):
    cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(lw); cx.set_line_join(1); cx.stroke()
def poly(cx, pts, col, k, lw=2.5):
    cx.new_path()
    for p in pts: cx.line_to(*p)
    cx.close_path()
    if lw: F(cx, col, k, lw)
    else: cx.set_source_rgba(*col, k); cx.fill()
def R(cx, x, y, w, h, col, k, lw=2.5, r=0):
    cx.new_path()
    if r: rrect(cx, x, y, w, h, r)
    else: cx.rectangle(x, y, w, h)
    if lw: F(cx, col, k, lw)
    else: cx.set_source_rgba(*col, k); cx.fill()
def L(cx, pts, col, k, lw=3, dash=None):
    cx.new_path(); cx.set_line_cap(1); cx.set_line_join(1)
    for p in pts: cx.line_to(*p)
    cx.set_source_rgba(*col, k); cx.set_line_width(lw)
    if dash: cx.set_dash(dash)
    cx.stroke(); cx.set_dash([])

# ---------- карта ----------
P = geo.make_proj(-3.6, 54.9, 400, 402, 3180)
def _g(name):
    return unary_union([Polygon(p[0]).buffer(0) for p in geo.COUNTRIES[name] if len(p[0]) > 3])
_view = box(-22, 46, 14, 63)
_uk = _g("United Kingdom").intersection(_view)
_sc = Polygon([(-9, 55.6), (-6.3, 55.4), (-5.6, 54.95), (-5.3, 54.5), (-4.4, 54.55), (-3.6, 54.8), (-3.05, 54.99), (-2.85, 55.1), (-2.6, 55.27), (-2.2, 55.44), (-2.33, 55.63), (-2.03, 55.81), (-1.5, 55.9), (1, 62), (-9, 62)])
_wa = Polygon([(-3.5, 53.6), (-3.1, 53.27), (-2.93, 53.15), (-2.85, 52.95), (-3.1, 52.88), (-3.08, 52.55), (-3.0, 52.38), (-3.1, 52.1), (-2.98, 51.9), (-2.67, 51.82), (-2.66, 51.6), (-2.9, 51.45), (-3.6, 51.35), (-5.7, 51.3), (-5.9, 53.7)])
_ni = unary_union([g for g in _uk.geoms if g.contains(Point(-6.6, 54.6))])
_rest = _uk.difference(_ni)
PARTS = {"sco": _rest.intersection(_sc), "wal": _rest.intersection(_wa), "nir": _ni}
PARTS["eng"] = _rest.difference(_sc).difference(_wa)
PCOL = dict(eng=ENG, sco=SCO, wal=WAL, nir=NIR)
def _px(g, clip=0.0):
    out = []
    for gg in (g.geoms if hasattr(g, "geoms") else [g]):
        if gg.geom_type == "Polygon" and gg.area > clip: out.append([P(*c) for c in gg.exterior.coords])
    return out
PXP = {k: _px(v, 0.002) for k, v in PARTS.items()}; PXUK = _px(_uk, 0.002)
PXO = []
for _n in ("Ireland", "France", "Belgium", "Netherlands", "Germany", "Denmark", "Norway", "Isle of Man", "Faeroe Is."):
    if _n in geo.COUNTRIES: PXO += _px(_g(_n).intersection(_view), 0.002)
_inl = _rest.buffer(-0.12)

def shape(cx, polys, col, k, lw=1.3, out=(1, 1, 1)):
    if k <= 0: return
    cx.new_path()
    for p in polys:
        cx.move_to(*p[0])
        for q in p[1:]: cx.line_to(*q)
        cx.close_path()
    cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(*out, k); cx.set_line_width(lw); cx.stroke()

def ukmap(cx, w, kuk=1.0, parts=None, x0=0):
    """карта в ивица x0..w; kuk — оцветяване на острова; parts = {част: k}"""
    cx.save(); cx.new_path(); cx.rectangle(x0, 106, w - x0, 614); cx.clip()
    cx.set_source_rgb(*SEAC); cx.paint()
    shape(cx, PXO, LANDG, 1); shape(cx, PXUK, mix(LANDG, UKC, kuk), 1)
    for n, k in (parts or {}).items(): shape(cx, PXP[n], PCOL[n], k)
    cx.restore()

def pin(cx, lon, lat, s, k, size=22, side="r", col=RED):
    if k <= 0: return
    x, y = P(lon, lat); sc = pop(k)
    circ(cx, x, y, 9 * sc, (1, 1, 1), k); circ(cx, x, y, 6.5 * sc, col, k)
    w = text_w(cx, s, size); tx = x + 26 + w / 2 if side == "r" else x - 26 - w / 2
    tag(cx, s, tx, y + size * 0.33, k, INK, size)

# ---------- знаме, Лондон ----------
def flag(cx, k, w=200):
    s = w / 60; cx.save(); cx.scale(s, s); cx.translate(-30, -15)
    cx.new_path(); cx.rectangle(0, 0, 60, 30); cx.clip(); cx.set_source_rgba(*NAVY, k); cx.paint()
    def dg(col, lw): 
        cx.set_line_cap(0); cx.new_path(); cx.move_to(0, 0); cx.line_to(60, 30); cx.move_to(60, 0); cx.line_to(0, 30); cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.stroke()
    dg((1, 1, 1), 6); cx.save(); cx.new_path()
    for a in (((60, 15), (60, 30)), ((30, 30), (0, 30)), ((0, 15), (0, 0)), ((30, 0), (60, 0))):
        cx.move_to(30, 15); cx.line_to(*a[0]); cx.line_to(*a[1]); cx.close_path()
    cx.clip(); dg(RED, 4); cx.restore()
    for col, lw in (((1, 1, 1), 10), (RED, 6)):
        cx.new_path(); cx.rectangle(30 - lw / 2, 0, lw, 30); cx.rectangle(0, 15 - lw / 2, 60, lw); cx.set_source_rgba(*col, k); cx.fill()
    cx.restore(); cx.new_path(); cx.rectangle(-w / 2, -w / 4, w, w / 2); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()

def teacup(cx, k):
    cx.new_path(); cx.save(); cx.scale(1, 0.22); cx.arc(0, 0, 92, 0, TAU); cx.restore(); F(cx, (1, 1, 1), k)
    cx.new_path(); cx.arc(56, -48, 22, 0, TAU); cx.set_source_rgba(*INK, k); cx.set_line_width(14); cx.stroke_preserve(); cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(9); cx.stroke()
    cx.new_path(); cx.move_to(-62, -82); cx.curve_to(-60, -30, -40, -6, -20, -4); cx.line_to(20, -4); cx.curve_to(40, -6, 60, -30, 62, -82); cx.close_path(); F(cx, (1, 1, 1), k)
    for i in range(5): circ(cx, -40 + i * 20, -46, 5, RED if i % 2 else NAVY, k)
    cx.new_path(); cx.save(); cx.translate(0, -82); cx.scale(1, 0.2); cx.arc(0, 0, 62, 0, TAU); cx.restore(); F(cx, (0.70, 0.38, 0.16), k)
    for dx in (-22, 0, 22):
        cx.new_path(); cx.move_to(dx, -104); cx.curve_to(dx - 14, -122, dx + 14, -134, dx, -154); cx.set_line_cap(1); cx.set_source_rgba(0.62, 0.62, 0.68, 0.7 * k); cx.set_line_width(5); cx.stroke()

def bus(cx, k):
    R(cx, -120, -142, 240, 122, RED, k, 3, 14)
    for yy in (-130, -78):
        for i in range(5): R(cx, -108 + i * 40, yy, 34, 28, GLASS, k, 2, 4)
    R(cx, 94, -130, 20, 28, GLASS, k, 2, 4); R(cx, 90, -80, 24, 56, GLASS, k, 2, 4)
    R(cx, -120, -96, 240, 11, (1, 1, 1), k, 0)
    circ(cx, 116, -34, 5, (1, 0.9, 0.5), k)
    for x in (-72, 62): circ(cx, x, -18, 19, (0.17, 0.17, 0.2), k, INK); circ(cx, x, -18, 8, STEEL, k)

def clocktower(cx, k):
    """висока ~330"""
    R(cx, -32, -240, 64, 240, STONE, k)
    for x in (-18, 0, 18): L(cx, [(x, -228), (x, -10)], STONED, k, 4)
    for y in (-60, -120, -180): R(cx, -36, y, 72, 7, STONED, k, 1.5)
    R(cx, -39, -306, 78, 72, STONE, k, 3)
    circ(cx, 0, -270, 27, (1, 1, 1), k, INK, 3)
    for i in range(12): a = i * TAU / 12; L(cx, [(21 * math.cos(a), -270 + 21 * math.sin(a)), (24 * math.cos(a), -270 + 24 * math.sin(a))], INK, k, 2)
    a5 = math.radians(150 - 90); L(cx, [(0, -270), (13 * math.cos(a5), -270 + 13 * math.sin(a5))], INK, k, 4); L(cx, [(0, -270), (0, -289)], INK, k, 3)
    R(cx, -34, -326, 68, 20, STONED, k)
    poly(cx, [(-36, -326), (0, -392), (36, -326)], (0.32, 0.42, 0.45), k); L(cx, [(0, -392), (0, -410)], BRASS, k, 4)

def westminster(cx, k, n=7, w=270):
    R(cx, -w / 2, -92, w, 92, STONE, k)
    st = w / n
    for i in range(n):
        x = -w / 2 + i * st
        for y in (-78, -40): R(cx, x + st * 0.28, y, st * 0.44, 28, (0.45, 0.55, 0.65), k, 1.5, 4)
    for i in range(n + 1):
        x = -w / 2 + i * st; R(cx, x - 4, -106, 8, 106, STONED, k, 1.5); poly(cx, [(x - 6, -106), (x, -126), (x + 6, -106)], STONED, k, 1.5)

def medal(cx, k, fn, lab):
    circ(cx, 0, 0, 56, (1, 1, 1), k, VIOLET, 4)
    cx.save(); cx.new_path(); cx.arc(0, 0, 53, 0, TAU); cx.clip(); fn(cx, k); cx.restore(); tag(cx, lab, 0, 88, k, INK, 23)

# ---------- време и хора ----------
def umbrella(cx, k, r=60, col=RED):
    """върхът на дръжката (ръката) в (0,0)"""
    L(cx, [(0, 8), (0, -92)], INK, k, 4)
    cx.new_path(); cx.arc(0, -70, r, math.pi, TAU)
    for i in range(3, -1, -1): cx.curve_to(-r + (i + 0.8) * r / 2, -82, -r + (i + 0.2) * r / 2, -82, -r + i * r / 2, -70)
    cx.close_path(); F(cx, col, k); L(cx, [(0, -70 - r), (0, -78 - r)], INK, k, 4)
    for s in (-1, 1): cx.new_path(); cx.move_to(0, -70 - r); cx.curve_to(s * r * 0.42, -70 - r * 0.8, s * r * 0.5, -90, s * r * 0.5, -72); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()

GENT = dict(hair=(0.45, 0.30, 0.18), shirt=(0.20, 0.24, 0.36), pants=(0.16, 0.17, 0.24), kind="dad")
def gent(cx, k, um=True):
    """британец с бомбе; краката в (0,0), висок ~200"""
    cx.save(); cx.scale(0.85, 0.85)
    art.person(cx, 0, -98, 1, k, GENT, "smile", arms={"r": dict(hand=(66, -100))})
    poly(cx, [(-9, -214), (0, -200), (9, -214), (9, -196), (0, -208 + 14), (-9, -196)], RED, k, 1.5)
    cx.new_path(); cx.arc(0, -300, 31, math.pi, TAU); cx.close_path(); F(cx, (0.14, 0.14, 0.18), k); R(cx, -50, -303, 100, 9, (0.14, 0.14, 0.18), k, 2, 4)
    if um: cx.save(); cx.translate(66, -200); cx.scale(1.5, 1.5); umbrella(cx, k, 74); cx.restore()
    cx.restore()

def cloud(cx, k, drops=1.0):
    for dx, dy, r in ((-58, 0, 32), (-18, -18, 42), (32, -12, 38), (66, 4, 27)): circ(cx, dx, dy, r, (0.62, 0.67, 0.76), k)
    R(cx, -62, 2, 130, 30, (0.62, 0.67, 0.76), k, 0, 14)
    for i in range(8):
        a = max(0, min(1, drops * 8 - i))
        x = -58 + (i % 4) * 38 + (i // 4) * 16; y = 50 + (i // 4) * 30
        if a > 0: L(cx, [(x, y), (x - 6, y + 17)], BLUE, a * k, 5)

def peak(cx, k, s=1.0):
    cx.save(); cx.scale(s, s); poly(cx, [(-20, 0), (0, -32), (20, 0)], (0.52, 0.46, 0.42), k, 1.8)
    poly(cx, [(-8, -19), (0, -32), (8, -19), (3, -16), (-2, -20)], (1, 1, 1), k, 0); cx.restore()

def relief(cx, k, w, h, ks, kn, kb):
    """разрез юг → север; горе вляво (0,0); ks — низината, kn — планините, kb — върхът"""
    cx.save(); cx.new_path(); rrect(cx, 0, 0, w, h, 18); cx.clip(); cx.set_source_rgba(0.86, 0.94, 0.99, k); cx.paint()
    if kn > 0:
        cx.save(); cx.translate(0, (1 - ease(kn)) * h * 0.6)
        for x, hh, ww in ((0.60, 0.26, 0.09), (0.94, 0.40, 0.11), (0.70, 0.42, 0.11), (0.82, 0.62, 0.13)):
            X, B, T_ = w * x, h * 0.80, h * (0.80 - hh)
            poly(cx, [(X - w * ww, B + 40), (X - w * ww, B), (X, T_), (X + w * ww, B), (X + w * ww, B + 40)], (0.55, 0.50, 0.46), k)
            d = 0.28; poly(cx, [(X - w * ww * d, T_ + h * hh * d), (X, T_), (X + w * ww * d, T_ + h * hh * d), (X + 4, T_ + h * hh * d * 0.75), (X - 5, T_ + h * hh * d * 1.05)], (1, 1, 1), k, 1.5)
        cx.restore()
    if ks > 0:
        cx.save(); cx.new_path(); cx.rectangle(0, 0, w * 0.56 * ks + (w * 0.44 if kn > 0 else 0), h); cx.clip()
        cx.new_path(); cx.move_to(0, h * 0.80); cx.curve_to(w * 0.2, h * 0.74, w * 0.35, h * 0.80, w * 0.56, h * 0.76); cx.line_to(w + 5, h * 0.74); cx.line_to(w + 5, h + 5); cx.line_to(-5, h + 5); cx.close_path(); F(cx, GRASS, k)
        for i in range(5): 
            x = 24 + i * 46; circ(cx, x, h * 0.80, 9, (0.35, 0.62, 0.36), k, INK, 1.5)
        cx.restore()
    cx.restore()
    if kb > 0:
        X, Y = w * 0.82, h * 0.18; L(cx, [(X, Y), (X, Y - 30 * kb)], INK, kb, 3); poly(cx, [(X, Y - 30 * kb), (X + 24 * kb, Y - 22 * kb), (X, Y - 14 * kb)], RED, kb, 1.5)

def tunnel(cx, k, w, h, f):
    """разрез под Ла Манш; горе вляво (0,0); f 0..1 — пътят на влака"""
    cx.save(); cx.new_path(); rrect(cx, 0, 0, w, h, 18); cx.clip(); cx.set_source_rgba(0.88, 0.95, 1.0, k); cx.paint()
    R(cx, 0, h * 0.30, w, h, (0.36, 0.62, 0.88), k, 0)
    cx.new_path(); cx.move_to(-5, h * 0.22); cx.line_to(w * 0.14, h * 0.22); cx.curve_to(w * 0.20, h * 0.55, w * 0.25, h * 0.58, w * 0.35, h * 0.58); cx.line_to(w * 0.65, h * 0.58); cx.curve_to(w * 0.75, h * 0.58, w * 0.80, h * 0.55, w * 0.86, h * 0.22); cx.line_to(w + 5, h * 0.22); cx.line_to(w + 5, h + 5); cx.line_to(-5, h + 5); cx.close_path(); F(cx, SOIL, k)
    R(cx, -5, h * 0.17, w * 0.15 + 5, h * 0.06, GRASS, k, 1.5); R(cx, w * 0.85, h * 0.17, w * 0.15 + 5, h * 0.06, GRASS, k, 1.5)
    ty = h * 0.71; R(cx, -10, ty, w + 20, h * 0.19, (0.22, 0.22, 0.27), k, 3); L(cx, [(0, ty + h * 0.17), (w, ty + h * 0.17)], STEEL, k, 3)
    x = lerp(-w * 0.45, w * 0.36, f)
    if f > 0:
        for i in range(4):
            c = x + i * w * 0.095; bw = w * 0.09
            if i < 3: R(cx, c, ty + 7, bw, h * 0.12, (0.95, 0.95, 0.97), k, 2, 4)
            else: cx.new_path(); cx.move_to(c, ty + 7); cx.line_to(c + bw * 0.5, ty + 7); cx.curve_to(c + bw, ty + 9, c + bw * 1.3, ty + h * 0.08, c + bw * 1.3, ty + 7 + h * 0.12); cx.line_to(c, ty + 7 + h * 0.12); cx.close_path(); F(cx, (0.95, 0.80, 0.20), k, 2)
            for j in range(2): R(cx, c + 6 + j * bw * 0.42, ty + 12, bw * 0.28, h * 0.045, (0.35, 0.60, 0.88), k, 1)
    put(cx, w * 0.5, h * 0.33, k, ship, sc=0.55)
    cx.restore(); cx.new_path(); rrect(cx, 0, 0, w, h, 18); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()

# ---------- управление ----------
def scroll(cx, k, stamp=0.0):
    R(cx, -40, -48, 80, 92, (1, 0.98, 0.90), k, 2.5)
    for y in (-50, 44): R(cx, -48, y - 6, 96, 13, (0.93, 0.87, 0.70), k, 2, 6)
    text(cx, "ЗАКОН", 0, -20, 17, INK, k, "c")
    for y in (-6, 6): L(cx, [(-26, y), (26, y)], MUTED, k, 2.5)
    if stamp > 0: s = lerp(1.8, 1, ease(stamp)); circ(cx, 14, 24, 13 * s, RED, stamp * k, INK, 2)

def cabinet(cx, k):
    """правителство на маса"""
    for i, (h, s) in enumerate((((0.25, 0.18, 0.12), (0.22, 0.32, 0.52)), ((0.60, 0.35, 0.18), (0.62, 0.25, 0.42)), ((0.55, 0.55, 0.58), (0.24, 0.42, 0.36)))):
        art.person(cx, -66 + 66 * i, -34, 0.5, k, dict(hair=h, shirt=s, pants=s, kind="lady" if i == 1 else "dad"), "smile", legs=False)
    R(cx, -112, -40, 224, 16, WOOD, k, 2.5, 5); R(cx, -98, -24, 196, 24, mix(WOOD, INK, 0.2), k)
    for x in (-66, 0, 66): R(cx, x - 14, -46, 28, 6, (1, 1, 1), k, 1.5)

# ---------- индустриална революция ----------
def handloom(cx, k):
    """тъкачка на ръчен стан"""
    art.person(cx, -52, -52, 0.62, k, dict(hair=(0.50, 0.28, 0.14), shirt=(0.55, 0.45, 0.62), pants=(0.45, 0.36, 0.52), kind="lady"), "smile", arms={"r": dict(hand=(78, -58)), "l": dict(hand=(58, -36))})
    for x in (0, 88): R(cx, x, -130, 9, 130, WOOD, k, 2)
    R(cx, -4, -136, 105, 9, WOOD, k, 2); R(cx, -4, -62, 105, 9, WOOD, k, 2)
    for i in range(9): L(cx, [(14 + i * 9, -126), (14 + i * 9, -62)], (0.95, 0.93, 0.86), k, 2.5)
    R(cx, 10, -54, 78, 36, (0.85, 0.42, 0.35), k, 2)

def powerloom(cx, k):
    R(cx, -62, -96, 124, 88, IRON, k, 3, 8); R(cx, -50, -84, 100, 34, (0.95, 0.93, 0.86), k, 2)
    for i in range(12): L(cx, [(-44 + i * 8, -82), (-44 + i * 8, -52)], (0.60, 0.62, 0.68), k, 2)
    R(cx, -50, -46, 100, 30, (0.85, 0.42, 0.35), k, 2)
    gear(cx, k, 25, 0, -58, -96); R(cx, -62, -8, 18, 8, IRON, k, 2); R(cx, 44, -8, 18, 8, IRON, k, 2)

def gear(cx, k, r=30, a=0.0, x=0, y=0, col=STEEL):
    cx.save(); cx.translate(x, y); cx.rotate(a); cx.new_path(); n = 10
    for i in range(n):
        for d, rr in ((-0.28, 0.8), (-0.18, 1), (0.18, 1), (0.28, 0.8)): b = (i + d) * TAU / n; cx.line_to(rr * r * math.cos(b), rr * r * math.sin(b))
    cx.close_path(); F(cx, col, k); circ(cx, 0, 0, r * 0.32, PAPER, k, INK, 2); cx.restore()

def factory(cx, k, smoke=1.0, col=BRICK, w=290):
    for i, (x, h) in enumerate(((-w * 0.36, 236), (-w * 0.08, 270), (w * 0.20, 220))):
        for j in range(5):
            a = max(0, min(1, smoke * 6 - j - i * 0.3)); circ(cx, x + 9 + j * 17 + 5, -h - 14 - j * 13, 13 + j * 5, SMOKE, 0.85 * a * k)
        poly(cx, [(x - 14, -90), (x - 10, -h), (x + 10, -h), (x + 14, -90)], mix(col, INK, 0.15), k); R(cx, x - 14, -h - 5, 28, 11, col, k, 2)
    n = 5; st = w / n
    poly(cx, [(-w / 2, 0), (-w / 2, -108)] + [q for i in range(n) for q in ((-w / 2 + i * st, -146), (-w / 2 + (i + 1) * st, -108))] + [(w / 2, 0)], col, k, 3)
    for r_ in range(2):
        for i in range(n * 2 - 1):
            if r_ == 1 and i == n - 1: continue
            R(cx, -w / 2 + 14 + (i + 0.5) * (w - 28) / (n * 2 - 1) - 8.5, -94 + r_ * 44, 17, 26, (1.0, 0.86, 0.48), k, 1.8)
    R(cx, -17, -46, 34, 46, mix(WOOD, INK, 0.35), k)

def engine(cx, k, a=0.0, fire=1.0):
    """парна машина (балансир, цилиндър, маховик); a — ъгъл на маховика; ширина −190…140"""
    s = 17 * math.sin(a)
    poly(cx, [(-176, -104), (-172, -196), (-154, -196), (-150, -104)], mix(BRICK, INK, 0.2), k)
    cx.new_path(); cx.arc(-140, -88, 46, math.pi, TAU); cx.close_path(); F(cx, BRASS, k, 3); R(cx, -194, -88, 108, 88, BRICK, k, 3)
    for j in range(3): L(cx, [(-192, -66 + j * 22), (-88, -66 + j * 22)], mix(BRICK, INK, 0.3), 0.6 * k, 1.5)
    cx.new_path(); cx.arc(-140, -26, 25, math.pi, TAU); cx.line_to(-115, -4); cx.line_to(-165, -4); cx.close_path(); F(cx, (0.15, 0.10, 0.10), k)
    if fire > 0: flame(cx, k * fire, -140, -5, 1.0)
    L(cx, [(-112, -122), (-80, -122), (-80, -74)], INK, k, 13); L(cx, [(-112, -122), (-80, -122), (-80, -74)], BRASS, k, 8)
    ly, ry = -166 - s, -166 + s
    L(cx, [(-62, ly), (-62, -60)], INK, k, 6); R(cx, -80, -78, 36, 78, STEEL, k, 3, 5); R(cx, -84, -82, 44, 9, IRON, k, 2)
    circ(cx, 92, -48, 46, INK, k); circ(cx, 92, -48, 42, RED, k); circ(cx, 92, -48, 33, PAPER, k, INK, 2)
    for i in range(6): b = a + i * TAU / 6; L(cx, [(92, -48), (92 + 34 * math.cos(b), -48 + 34 * math.sin(b))], RED, k, 6)
    qx, qy = 92 + 17 * math.cos(a), -48 + 17 * math.sin(a)
    circ(cx, 92, -48, 9, IRON, k, INK, 2); L(cx, [(80, ry), (qx, qy)], INK, k, 7); L(cx, [(80, ry), (qx, qy)], STEEL, k, 3); circ(cx, qx, qy, 5, BRASS, k, INK, 2)
    poly(cx, [(-10, 0), (2, -166), (16, -166), (28, 0)], IRON, k, 3)
    L(cx, [(-66, ly), (84, ry)], INK, k, 21); L(cx, [(-66, ly), (84, ry)], (0.25, 0.48, 0.36), k, 15); circ(cx, 9, -166, 8, BRASS, k, INK, 2)
    R(cx, -198, -4, 342, 9, mix(WOOD, INK, 0.25), k, 2)

def flame(cx, k, x=0, y=0, s=1.0, col=(0.98, 0.52, 0.12)):
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    for c, q in ((col, 1.0), ((1.0, 0.85, 0.30), 0.55)):
        cx.new_path(); cx.move_to(0, 0); cx.curve_to(-20 * q, -2, -18 * q, -20 * q, -6 * q, -28 * q); cx.curve_to(-6 * q, -34 * q, 0, -38 * q, 2 * q, -42 * q); cx.curve_to(4 * q, -30 * q, 20 * q, -22 * q, 15 * q, -8 * q); cx.curve_to(13 * q, -2, 6 * q, 0, 0, 0); cx.set_source_rgba(*c, k); cx.fill()
    cx.restore()

def lump(cx, k, col, s=1.0, seed=1):
    cx.save(); cx.scale(s, s); r = random.Random(seed); pts = [(26 * (0.8 + 0.3 * r.random()) * math.cos(i * TAU / 7), 22 * (0.8 + 0.3 * r.random()) * math.sin(i * TAU / 7)) for i in range(7)]
    poly(cx, pts, col, k, 2.5); L(cx, [pts[4], (-3, -3), pts[6]], mix(col, (1, 1, 1), 0.4), k, 2.5); L(cx, [(-3, -3), pts[2]], mix(col, (1, 1, 1), 0.25), k, 2); cx.restore()
def pile(cx, k, col, s=1.0):
    cx.save(); cx.scale(s, s)
    for i, (x, y) in enumerate(((-42, -18), (0, -20), (42, -18), (-21, -52), (22, -50), (0, -82))): cx.save(); cx.translate(x, y); lump(cx, k, col, 1, i + 3); cx.restore()
    cx.restore()

def furnace(cx, k, hot=0.0):
    """пещ за желязо"""
    poly(cx, [(-44, 0), (-30, -150), (30, -150), (44, 0)], (0.62, 0.58, 0.55), k, 3); R(cx, -36, -160, 72, 12, IRON, k)
    for j in range(4): L(cx, [(-41 + j * 3, -28 - j * 30), (41 - j * 3, -28 - j * 30)], (0.45, 0.42, 0.40), k, 2)
    cx.new_path(); cx.arc(0, -26, 20, math.pi, TAU); cx.line_to(20, 0); cx.line_to(-20, 0); cx.close_path(); F(cx, mix((0.18, 0.14, 0.14), (1.0, 0.50, 0.10), hot), k)
    if hot > 0: flame(cx, hot * k, 0, -160, 0.9)

def seam(cx, x, y, w, h, col, k, f, seed):
    """пласт, който се разкрива с f 0..1"""
    if k <= 0 or f <= 0: return
    r = random.Random(seed); cx.save(); cx.new_path(); cx.rectangle(x - 5, y - 30, (w + 10) * f, h + 60); cx.clip()
    top = [(x + i * w / 8, y + 14 * math.sin(i * 0.9 + seed) + (h * 0.5 if i in (0, 8) else 0)) for i in range(9)]
    bot = [(x + i * w / 8, y + h + 12 * math.sin(i * 1.1 + seed) - (h * 0.4 if i in (0, 8) else 0)) for i in range(8, -1, -1)]
    poly(cx, top + bot, col, k, 3)
    for i in range(16): cx.save(); cx.translate(x + w * (0.10 + 0.80 * ((i * 0.618) % 1)), y + h * (0.28 + 0.5 * r.random())); lump(cx, k, mix(col, (1, 1, 1), 0.12), 0.5, i); cx.restore()
    cx.restore()

def ship(cx, k, col=RED):
    poly(cx, [(-70, -26), (70, -26), (54, 0), (-56, 0)], (0.22, 0.26, 0.36), k); R(cx, -30, -48, 60, 22, (1, 1, 1), k, 2)
    for i in range(3): R(cx, -24 + i * 19, -42, 11, 9, GLASS, k, 1.5)
    R(cx, -8, -78, 16, 30, col, k); 
    for j in range(3): circ(cx, -10 - j * 14, -90 - j * 8, 8 + j * 3, SMOKE, 0.9 * k)

# ---------- днес ----------
def bank(cx, k):
    R(cx, -74, -92, 148, 84, (0.95, 0.93, 0.87), k)
    for i in range(4): R(cx, -62 + i * 36, -88, 15, 78, (1, 1, 1), k, 2)
    poly(cx, [(-86, -92), (0, -142), (86, -92)], (0.88, 0.84, 0.74), k, 3); circ(cx, 0, -109, 14, BRASS, k, INK, 2); text(cx, "£", 0, -102, 20, INK, k, "c")
    R(cx, -88, -10, 176, 10, (0.80, 0.76, 0.66), k)
def insured(cx, k):
    R(cx, -36, -48, 72, 48, (0.98, 0.90, 0.72), k); poly(cx, [(-46, -48), (0, -84), (46, -48)], BRICK, k); R(cx, -9, -28, 18, 28, WOOD, k, 2); R(cx, 16, -36, 14, 14, GLASS, k, 1.5); R(cx, -30, -36, 14, 14, GLASS, k, 1.5)
    cx.save(); cx.translate(0, -26); umbrella(cx, 0, 1) if False else None
    cx.new_path(); cx.arc(0, -56, 74, math.pi, TAU)
    for i in range(3, -1, -1): cx.curve_to(-74 + (i + 0.8) * 37, -70, -74 + (i + 0.2) * 37, -70, -74 + i * 37, -56)
    cx.close_path(); F(cx, BLUE, k, 3); L(cx, [(0, -130), (0, -140)], INK, k, 4); cx.restore()
def shop(cx, k):
    R(cx, -74, -100, 148, 100, (0.98, 0.95, 0.88), k); R(cx, -62, -58, 74, 44, GLASS, k); R(cx, 26, -60, 36, 60, WOOD, k)
    for i, c in enumerate((RED, BLUE, (0.95, 0.75, 0.2))): R(cx, -54 + i * 22, -34, 15, 19, c, k, 1.5)
    for i in range(8):
        x = -82 + i * 20.5; cx.new_path(); cx.move_to(x, -100); cx.line_to(x + 20.5, -100); cx.line_to(x + 20.5, -76); cx.arc(x + 10.25, -76, 10.25, 0, math.pi); cx.close_path(); F(cx, (1, 1, 1) if i % 2 else (0.20, 0.58, 0.42), k, 2)
    R(cx, -74, -126, 148, 26, (0.20, 0.58, 0.42), k)
def city(cx, k, f=1.0):
    """небостъргачи; f 0..1 — израстват един след друг"""
    bl = [(-112, 44, 120, 0), (-64, 50, 178, 1), (-8, 46, 150, 2), (44, 56, 206, 3), (104, 40, 132, 0)]
    for i, (x, w, h, ty) in enumerate(bl):
        g = max(0, min(1, f * 3 - i * 0.5)); 
        if g <= 0: continue
        h *= ease(g); c = ((0.40, 0.58, 0.78), (0.32, 0.50, 0.70), (0.52, 0.68, 0.82), (0.26, 0.44, 0.66))[ty]
        cx.new_path()
        if ty == 1: cx.move_to(x - w / 2, 0); cx.curve_to(x - w * 0.62, -h * 0.5, x - w * 0.4, -h * 0.9, x, -h); cx.curve_to(x + w * 0.4, -h * 0.9, x + w * 0.62, -h * 0.5, x + w / 2, 0)
        elif ty == 3: cx.move_to(x - w / 2, 0); cx.line_to(x - 5, -h); cx.line_to(x + 5, -h); cx.line_to(x + w / 2, 0)
        elif ty == 2: cx.move_to(x - w / 2, 0); cx.line_to(x - w / 2, -h * 0.85); cx.line_to(x + w / 2, -h); cx.line_to(x + w / 2, 0)
        else: cx.rectangle(x - w / 2, -h, w, h)
        cx.close_path(); F(cx, c, k); cx.new_path()
        n = int(h // 17)
        for j in range(1, n): 
            ww = w * 0.34 * (1 - j / n * (0.85 if ty in (1, 3) else 0)); L(cx, [(x - ww, -j * 17), (x + ww, -j * 17)], (0.85, 0.94, 1.0), 0.8 * k, 3)
def chip(cx, k):
    for i in range(5):
        for s in (-1, 1): d = -32 + i * 16; L(cx, [(d, s * 44), (d, s * 60)], BRASS, k, 6); L(cx, [(s * 44, d), (s * 60, d)], BRASS, k, 6)
    R(cx, -46, -46, 92, 92, (0.16, 0.36, 0.30), k, 3, 8); R(cx, -23, -23, 46, 46, (0.25, 0.27, 0.32), k, 2, 5); L(cx, [(-12, 0), (-3, 9), (13, -9)], (0.55, 0.95, 0.75), k, 5)
def jet(cx, k):
    poly(cx, [(-92, -20), (-114, -62), (-92, -62), (-62, -20)], RED, k)
    cx.new_path(); cx.move_to(-104, -14); cx.curve_to(-90, -32, -40, -32, 60, -30); cx.curve_to(92, -28, 112, -12, 114, -2); cx.curve_to(100, 8, 70, 10, 40, 10); cx.line_to(-50, 10); cx.curve_to(-80, 8, -96, -2, -104, -14); cx.close_path(); F(cx, (0.97, 0.97, 0.99), k, 3)
    for i in range(7): circ(cx, -50 + i * 18, -13, 5, (0.35, 0.60, 0.88), k, INK, 1.5)
    poly(cx, [(78, -26), (98, -16), (82, -14), (72, -14)], (0.35, 0.60, 0.88), k, 1.5)
    poly(cx, [(10, -2), (34, -2), (-30, 48), (-50, 48)], STEEL, k); R(cx, -8, 16, 34, 16, NAVY, k, 2, 7)
def meds(cx, k):
    R(cx, -46, -78, 60, 78, (0.95, 0.55, 0.20), k, 3, 9); R(cx, -50, -98, 68, 22, (1, 1, 1), k, 3, 5); R(cx, -46, -58, 60, 36, (1, 1, 1), k, 2)
    R(cx, -20, -55, 8, 30, RED, k, 0); R(cx, -31, -44, 30, 8, RED, k, 0)
    cx.save(); cx.translate(46, -15); cx.rotate(-0.5); R(cx, -26, -11, 52, 22, (1, 1, 1), k, 2.5, 11); cx.save(); cx.new_path(); cx.rectangle(-30, -15, 30, 30); cx.clip(); R(cx, -26, -11, 52, 22, BLUE, k, 2.5, 11); cx.restore(); cx.restore()
    circ(cx, 66, -48, 11, (0.98, 0.85, 0.35), k, INK, 2.5)
def rig(cx, k):
    for x in (-52, 44): R(cx, x, -60, 9, 100, IRON, k, 2)
    L(cx, [(-46, -50), (48, 30)], IRON, k, 4); L(cx, [(48, -50), (-46, 30)], IRON, k, 4)
    R(cx, -80, -78, 160, 20, (0.95, 0.75, 0.20), k, 3); R(cx, -70, -106, 44, 28, (1, 1, 1), k, 2)
    poly(cx, [(0, -78), (14, -156), (24, -156), (40, -78)], RED, k, 2.5)
    for j in range(3): L(cx, [(5 + j * 4, -100 - j * 20), (34 - j * 4, -100 - j * 20)], (1, 1, 1), k, 3)
    L(cx, [(74, -78), (92, -122)], INK, k, 5)
def oildrop(cx, k, s=1.0):
    cx.save(); cx.scale(s, s); cx.new_path(); cx.move_to(0, -40); cx.curve_to(8, -20, 24, -6, 24, 10); cx.arc(0, 10, 24, 0, math.pi); cx.curve_to(-24, -6, -8, -20, 0, -40); cx.close_path(); F(cx, COALC, k); cx.new_path(); cx.arc(-4, 10, 14, 1.8, 2.9); cx.set_source_rgba(1, 1, 1, 0.8 * k); cx.set_line_width(4); cx.stroke(); cx.restore()
def eu(cx, k, r=48):
    R(cx, -r * 1.7, -r * 1.3, r * 3.4, r * 2.6, (0.08, 0.22, 0.62), k, 2, 10)
    for i in range(12):
        a = i * TAU / 12; x, y = r * math.sin(a), -r * math.cos(a); cx.new_path()
        for j in range(10): q = (7.5 if j % 2 == 0 else 3); b = -math.pi / 2 + j * math.pi / 5; cx.line_to(x + q * math.cos(b), y + q * math.sin(b))
        cx.close_path(); cx.set_source_rgba(1, 0.85, 0.12, k); cx.fill()

# ---------- v2: причините за Индустриалната революция ----------
def _wig(cx, x, y, s, k, col, long_=True):
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    for sx in (-1, 1):
        for i, yy in enumerate((-186, -164, -142) + ((-120, -100) if long_ else ())): circ(cx, sx * (38 + (4 if i in (1, 2, 3) else 0)), yy, 17, col, k, INK, 2.5)
    cx.restore()
def apple(cx, k, r=9):
    circ(cx, 0, 0, r, RED, k, INK, 2); L(cx, [(0, -r), (3, -r - 6)], (0.40, 0.26, 0.15), k, 3)
def appletree(cx, k):
    poly(cx, [(-12, 0), (-8, -90), (8, -90), (13, 0)], (0.50, 0.34, 0.20), k)
    for dx, dy, r in ((-38, -104, 32), (36, -106, 32), (0, -134, 38), (-4, -96, 34)): circ(cx, dx, dy, r, (0.34, 0.62, 0.34), k, INK, 2.5)
    for dx, dy, r in ((-36, -104, 29), (34, -106, 29), (0, -132, 35), (-4, -98, 33)): circ(cx, dx, dy, r, (0.34, 0.62, 0.34), k)
    for x, y in ((-46, -112), (4, -148), (42, -118), (8, -104)): cx.save(); cx.translate(x, y); apple(cx, k, 7); cx.restore()
def newton(cx, k, fall=0.0, tree=1.0):
    """Нютон под ябълката; земята е y = 0; fall 0..1 — ябълката пада"""
    if tree > 0: cx.save(); cx.translate(62, 0); cx.scale(1.12, 1.12); appletree(cx, k * tree); cx.restore()
    if tree > 0: y = lerp(-104, -10, fall * fall); cx.save(); cx.translate(8, y); apple(cx, k * tree, 10); cx.restore()
    w = (0.86, 0.84, 0.80); _wig(cx, -72, -58, 0.62, k, w)
    art.person(cx, -72, -58, 0.62, k, dict(hair=w, shirt=(0.52, 0.20, 0.24), pants=(0.25, 0.22, 0.26), kind="dad"), "smile", arms={"r": dict(hand=(62, -92), finger=-20)}, look=(3, 0))
    R(cx, -80, -140, 16, 18, (1, 1, 1), k, 1.5, 3)
def watt(cx, k):
    w = (0.80, 0.80, 0.82); _wig(cx, 0, -55, 0.58, k, w, False)
    art.person(cx, 0, -55, 0.58, k, dict(hair=w, shirt=(0.24, 0.36, 0.34), pants=(0.62, 0.55, 0.42), kind="dad"), "smile", arms={"r": dict(hand=(66, -96), finger=-15)})
    R(cx, -7, -131, 14, 16, (1, 1, 1), k, 1.5, 3)
def sailship(cx, k):
    """търговски кораб с платна; водолинията е y = 0"""
    for x, h in ((-42, 104), (2, 122), (44, 98)):
        L(cx, [(x, -22), (x, -h)], (0.42, 0.28, 0.17), k, 5)
        for a, b, w in ((0.36, 0.66, 21), (0.70, 0.94, 15)):
            y0, y1 = -h * b, -h * a; cx.new_path(); cx.move_to(x - w * .8, y0); cx.line_to(x + w * .8, y0); cx.curve_to(x + w * 1.25, (y0 + y1) / 2, x + w * 1.1, y1, x + w, y1); cx.line_to(x - w, y1); cx.curve_to(x - w * .7, (y0 + y1) / 2, x - w * .8, y0, x - w * .8, y0); cx.close_path(); F(cx, (1, 0.98, 0.92), k, 2)
    cx.save(); cx.translate(2, -134); flag(cx, k, 24); cx.restore()
    cx.new_path(); cx.move_to(-78, -36); cx.line_to(-62, -26); cx.line_to(60, -26); cx.line_to(84, -40); cx.curve_to(74, -14, 62, 2, 46, 4); cx.line_to(-50, 4); cx.curve_to(-68, 0, -76, -16, -78, -36); cx.close_path(); F(cx, (0.55, 0.35, 0.20), k, 3)
    L(cx, [(-70, -16), (68, -16)], BRASS, k, 4)
def coin(cx, k, r=13): circ(cx, 0, 0, r, BRASS, k, INK, 2); text(cx, "£", 0, r * 0.45, r * 1.25, INK, k, "c")
def coins(cx, k, f=1.0):
    """купчинки монети, растат с f"""
    n = 0
    for x, h in ((-32, 3), (0, 6), (32, 4)):
        for i in range(h):
            a = max(0, min(1, f * 14 - n)); n += 1
            if a > 0: cx.new_path(); cx.save(); cx.translate(x, -6 - i * 9); cx.scale(1, 0.42); cx.arc(0, 0, 16, 0, TAU); cx.restore(); F(cx, BRASS, k * a, 2)
def goods(cx, k):
    """стоки от колониите: чувал и сандъци"""
    R(cx, -44, -34, 38, 34, WOOD, k, 2.5); L(cx, [(-42, -32), (-8, -2)], mix(WOOD, INK, .35), k, 2.5); R(cx, -34, -62, 32, 28, mix(WOOD, (1, 1, 1), .2), k, 2.5)
    cx.new_path(); cx.move_to(2, 0); cx.curve_to(-6, -26, 4, -38, 16, -40); cx.line_to(24, -40); cx.curve_to(38, -36, 46, -24, 38, 0); cx.close_path(); F(cx, (0.90, 0.82, 0.62), k, 2.5); L(cx, [(12, -39), (28, -39)], INK, k, 4)

# ---------- Мит или факт: Биг Бен ----------
def dial(cx, k, r):
    circ(cx, 0, 0, r, (1, 1, 1), k, INK, 3); cx.new_path(); cx.arc(0, 0, r * 0.86, 0, TAU); cx.set_source_rgba(*NAVY, k); cx.set_line_width(1.5); cx.stroke()
    for i in range(12): a = i * TAU / 12; L(cx, [(r * .70 * math.cos(a), r * .70 * math.sin(a)), (r * .84 * math.cos(a), r * .84 * math.sin(a))], INK, k, 2)
    a = math.radians(60); L(cx, [(0, 0), (r * .45 * math.cos(a), r * .45 * math.sin(a))], INK, k, 4); L(cx, [(0, 0), (0, -r * .66)], INK, k, 3); circ(cx, 0, 0, 3, INK, k)
def eliztower(cx, k):
    """Кулата на Елизабет с камбанарията над часовника; висока ~412; часовник (0,-236), камбанария (0,-296)"""
    R(cx, -44, -14, 88, 14, STONED, k); R(cx, -36, -194, 72, 180, STONE, k)
    for x in (-24, -8, 8, 24): L(cx, [(x, -184), (x, -22)], STONED, k, 3.5)
    for y in (-66, -110, -154): R(cx, -40, y, 80, 7, STONED, k, 1.5)
    R(cx, -44, -278, 88, 86, STONE, k, 3); R(cx, -36, -270, 72, 70, (0.93, 0.80, 0.48), k, 1.5); cx.save(); cx.translate(0, -235); dial(cx, k, 32); cx.restore()
    R(cx, -48, -284, 96, 8, STONED, k, 2); R(cx, -40, -322, 80, 38, STONE, k, 2.5)
    for x in (-27, -9, 9, 27): cx.new_path(); cx.arc(x, -306, 6.5, math.pi, TAU); cx.line_to(x + 6.5, -286); cx.line_to(x - 6.5, -286); cx.close_path(); F(cx, (0.24, 0.24, 0.30), k, 1.5)
    R(cx, -45, -328, 90, 7, STONED, k, 2); poly(cx, [(-42, -328), (-14, -368), (14, -368), (42, -328)], (0.32, 0.42, 0.45), k)
    R(cx, -13, -380, 26, 13, STONE, k, 2); poly(cx, [(-16, -380), (0, -408), (16, -380)], (0.32, 0.42, 0.45), k); L(cx, [(0, -408), (0, -420)], BRASS, k, 3)
def sign(cx, k, word, col):
    """дървена табела на кол; земята е y = 0"""
    R(cx, -9, -205, 18, 205, WOOD, k, 3)
    poly(cx, [(-96, -186), (-90, -112), (94, -106), (98, -190)], mix(WOOD, (1, 1, 1), 0.45), k, 3)
    for y0, y1 in ((-166, -168), (-140, -136)): L(cx, [(-84, y0), (88, y1)], WOOD, 0.55 * k, 2)
    for x, y in ((-80, -174), (82, -177), (-77, -124), (80, -119)): circ(cx, x, y, 3.5, INK, k)
    text(cx, word, 0, -133, 48, col, k, "c")
    for x, h in ((-20, 13), (-13, 19), (14, 17), (21, 11)): L(cx, [(x * .7, 0), (x, -h)], (0.30, 0.58, 0.32), k, 4)
def bellroom(cx, k, r, hit=0.0, waves=0.0):
    """камбанарията отвътре, кръг с радиус r; hit 0..1 — чукът към камбаната"""
    cx.save(); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.clip(); cx.set_source_rgba(0.86, 0.80, 0.70, k); cx.paint()
    for x in (-150, -50, 50, 150):
        cx.new_path(); cx.arc(x, -60, 36, math.pi, TAU); cx.line_to(x + 36, 110); cx.line_to(x - 36, 110); cx.close_path(); F(cx, (0.70, 0.86, 0.97), k, 2.5)
    R(cx, -r, 118, 2 * r, 90, mix(WOOD, INK, .15), k, 3)
    R(cx, -r, -146, 2 * r, 26, IRON, k, 3); R(cx, -16, -122, 32, 26, IRON, k, 3)
    cx.new_path(); cx.move_to(-34, -96); cx.curve_to(-62, -86, -60, -30, -72, 20); cx.curve_to(-78, 48, -94, 62, -108, 76); cx.line_to(108, 76); cx.curve_to(94, 62, 78, 48, 72, 20); cx.curve_to(60, -30, 62, -86, 34, -96); cx.close_path(); F(cx, (0.72, 0.53, 0.24), k, 4)
    for y, w in ((-62, 56), (30, 74), (52, 82)): L(cx, [(-w, y), (w, y)], (0.52, 0.36, 0.14), k, 3.5)
    cx.new_path(); cx.move_to(-36, -78); cx.curve_to(-46, -40, -44, 0, -54, 22); cx.set_source_rgba(1, 0.92, 0.66, 0.8 * k); cx.set_line_width(8); cx.stroke()
    cx.save(); cx.translate(146, -118); cx.rotate(lerp(0.0, 0.26, hit)); R(cx, -5, 0, 10, 150, IRON, k, 2.5); R(cx, -34, 140, 58, 34, STEEL, k, 3, 6); cx.restore()
    if waves > 0:
        for i in range(3):
            cx.new_path(); cx.arc(-70, 10, 62 + 24 * i, math.pi * 0.82, math.pi * 1.18); cx.set_source_rgba(*VIOLET, k * max(0, min(1, waves * 3 - i))); cx.set_line_width(6); cx.stroke()
    cx.restore(); circ(cx, 0, 0, r, (0, 0, 0), 0); cx.new_path(); cx.arc(0, 0, r, 0, TAU); cx.set_source_rgba(*VIOLET, k); cx.set_line_width(6); cx.stroke()
