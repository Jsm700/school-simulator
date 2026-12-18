# Карта на българските земи (схема) — геометрията и функциите от 7-istoria-natsionalen-vapros/film.py, за други филмчета по история
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; FAKE=1 — преглед без глас
# Историческите граници са схематични: днешните брегове/граници (Natural Earth), изрязани с ръчно начертани линии (shapely).
import math, os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_D, "..")); sys.path.append(os.path.join(_D, "..", "7-istoria-natsionalen-vapros"))
from engine import *
import geo
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union

SEA = (0.83, 0.90, 0.96); GRAYL = (0.89, 0.88, 0.85); WHITE = (1, 1, 1)
FREE = (0.55, 0.80, 0.52); HALF = (0.98, 0.83, 0.40); OTT = (0.93, 0.60, 0.50); LOST = (0.85, 0.25, 0.22); GAIN = (0.40, 0.70, 0.95)

P = geo.make_proj(24.4, 42.25, 440, 420, 6100)

def cgeom(n):
    polys = []
    for poly in geo.COUNTRIES[n]:
        rings = [r for r in poly if len(r) > 3]
        if rings:
            g = Polygon(rings[0], rings[1:]).buffer(0)
            polys.append(g)
    return unary_union(polys)

NEIGH = ["Bulgaria", "Macedonia", "Greece", "Albania", "Serbia", "Kosovo", "Montenegro", "Turkey", "Romania", "Bosnia and Herz.", "Croatia",
         "Hungary", "Moldova", "Ukraine", "Italy", "Slovenia", "Cyprus", "N. Cyprus"]
G = {n: cgeom(n) for n in NEIGH if n in geo.COUNTRIES}
LAND = unary_union([G[n] for n in ("Bulgaria", "Macedonia", "Greece", "Albania", "Serbia", "Kosovo", "Turkey")])
BG = G["Bulgaria"]

# ръчни контури (дълж., шир.) — после се изрязват по сушата
NORTH = Polygon([(22.0, 44.6), (29.2, 44.6), (29.2, 42.72), (27.9, 42.72), (26.45, 42.85), (25.33, 42.76), (24.2, 42.72), (24.05, 42.45), (24.0, 42.1), (23.6, 42.15), (22.9, 42.05), (22.0, 42.05)])
SOUTH = Polygon([(24.05, 42.45), (24.2, 42.72), (25.33, 42.76), (26.45, 42.85), (27.9, 42.72), (29.2, 42.72), (29.2, 42.05), (28.2, 42.05), (27.4, 42.05), (26.4, 41.75),
                 (25.6, 41.85), (25.0, 41.9), (24.5, 41.95), (24.0, 42.1)])
MAC = Polygon([(20.3, 42.2), (21.3, 42.35), (22.4, 42.35), (23.0, 42.1), (23.6, 42.15), (24.0, 42.1), (24.5, 41.95), (24.75, 40.85), (24.75, 39.8), (22.3, 39.8), (21.0, 40.0),
               (20.2, 40.35), (20.3, 41.3)])
THR = Polygon([(24.5, 41.95), (25.0, 41.9), (25.6, 41.85), (26.4, 41.75), (27.4, 42.05), (28.2, 42.05), (28.05, 41.62), (26.07, 40.73), (25.6, 40.3), (24.75, 40.3), (24.75, 40.85)])
SS = Polygon([(22.6, 44.3), (27.3, 44.3), (29.2, 43.8), (29.2, 42.0), (28.0, 41.95), (26.6, 41.75), (26.1, 41.4), (25.5, 40.6), (24.4, 40.5), (23.9, 40.85), (23.3, 41.0),
              (22.8, 40.95), (22.4, 40.55), (22.0, 40.15), (21.0, 40.25), (20.55, 40.45), (20.4, 41.2), (20.5, 42.0), (21.2, 42.25), (21.8, 42.6), (22.0, 43.1), (22.3, 43.3),
              (22.5, 43.7), (22.65, 44.3)])
SDOB = Polygon([(26.6, 44.05), (26.6, 44.4), (29.2, 44.4), (29.2, 43.4), (28.17, 43.4)])

POMOR = Polygon([(21.45, 43.55), (22.75, 43.55), (22.75, 42.95), (22.45, 42.35), (21.55, 42.3), (21.45, 42.9)])
NDOB = Polygon([(27.27, 44.12), (27.9, 44.25), (27.92, 44.7), (27.95, 45.3), (28.3, 45.45), (29.0, 45.25), (29.9, 45.2), (29.9, 43.7), (28.58, 43.73)])
ZP12 = G["Serbia"].intersection(Polygon([(22.6, 43.2), (23.1, 43.2), (23.1, 42.85), (22.6, 42.85)])).union(
       G["Serbia"].intersection(Polygon([(22.3, 42.68), (22.75, 42.68), (22.75, 42.33), (22.3, 42.33)])))   # Царибродско, Босилеградско
ZP3 = G["Macedonia"].intersection(Polygon([(22.45, 41.62), (23.0, 41.62), (23.0, 41.3), (22.45, 41.3)]))       # Струмишко
ZP = ZP12.union(ZP3)
PRINC = BG.intersection(NORTH).union(ZP12)
RUM = BG.intersection(SOUTH)
THRBIG = Polygon([(24.5, 42.3), (28.5, 42.3), (28.2, 42.05), (28.05, 41.62), (26.07, 40.73), (25.6, 40.3), (24.75, 40.3), (24.75, 40.85), (24.0, 42.1)])
MACG = LAND.intersection(MAC).difference(PRINC).difference(RUM)
THRG = LAND.intersection(THR.union(THRBIG)).difference(PRINC).difference(RUM).difference(MACG)
SSG = LAND.intersection(SS)
POMORG = G["Serbia"].intersection(SSG).difference(ZP12)
NDOBG = G["Romania"].intersection(NDOB)
SDOBG = BG.intersection(SDOB)
PIRIN = BG.intersection(MAC)
MACLOST = MACG.intersection(SSG).difference(BG).difference(ZP3)
PIRZ = BG.intersection(MAC).union(ZP3)
BG_THR = BG.intersection(THR)                     # Кърджалийско и Родопите (в днешна България)
WTHR_GR = G["Greece"].intersection(THR)            # Западна Тракия (днес в Гърция)
ETHR_TR = G["Turkey"].intersection(THRG)           # Одринска Тракия до линията Мидия–Енос
WTALL = THRG.difference(ETHR_TR)                   # Западна Тракия + Кърджалийско
BG1885 = PRINC.union(RUM)
BG1913 = BG1885.union(PIRZ).union(WTALL).difference(SDOBG)
BG1919 = BG.difference(SDOBG)

def proj_geom(g):
    out = []
    gs = g.geoms if hasattr(g, "geoms") else [g]
    for p in gs:
        if p.is_empty or p.geom_type != "Polygon": continue
        out.append([P(x, y) for x, y in p.exterior.coords])
        for r in p.interiors: out.append([P(x, y) for x, y in r.coords])
    return out

GP = {n: proj_geom(g) for n, g in G.items()}
R = {k: proj_geom(v) for k, v in dict(ZP=ZP, PIRZ=PIRZ, WTALL=WTALL, POMOR=POMORG, NDOB=NDOBG, PRINC=PRINC, RUM=RUM, MAC=MACG, THR=THRG, SS=SSG, SDOB=SDOBG, MACLOST=MACLOST, PIRIN=PIRIN, BGTHR=BG_THR, WTHR=WTHR_GR, ETHR=ETHR_TR,
                                         BG1885=BG1885, BG1913=BG1913, BG1919=BG1919).items()}

# врагове в Междусъюзническата война — днешните държави без спорните земи (Македония, Тракия) и без България от 1913
_ENEMY_C = {"Сърбия": ["Serbia", "Kosovo"], "Гърция": ["Greece"], "Черна гора": ["Montenegro"], "Румъния": ["Romania"], "Османската": ["Turkey"]}
ENG = {k: proj_geom(unary_union([G[c] for c in v if c in G]).difference(MACG).difference(THRG).difference(BG1913)) for k, v in _ENEMY_C.items()}

def path(cx, polys):
    cx.new_path()
    for pts in polys:
        cx.move_to(*pts[0])
        for p in pts[1:]: cx.line_to(*p)
        cx.close_path()

def base_map(cx):
    cx.save(); cx.rectangle(0, 106, 1280, 614); cx.clip()
    cx.set_source_rgb(*SEA); cx.paint()
    cx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for n, polys in GP.items():
        path(cx, polys); cx.set_source_rgb(*GRAYL); cx.fill_preserve()
        cx.set_source_rgba(1, 1, 1, 0.9); cx.set_line_width(1.2); cx.stroke()
    cx.restore()

def region(cx, key, col, k, dash=False, outline=None):
    if k <= 0: return
    cx.save(); cx.rectangle(0, 106, 1280, 614); cx.clip(); cx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    path(cx, R[key])
    if not dash:
        cx.set_source_rgba(*col, 0.92 * k); cx.fill_preserve()
        cx.set_source_rgba(*(outline or (1, 1, 1)), k); cx.set_line_width(1.6); cx.stroke()
    else:
        cx.set_source_rgba(*col, 0.18 * k); cx.fill_preserve()
        cx.set_source_rgba(*col, k); cx.set_line_width(3.5); cx.set_dash([12, 8]); cx.stroke()
    cx.restore()

def hatch(cx, key, col, k):
    """щриховка — загубени/спорни земи"""
    if k <= 0: return
    cx.save(); cx.rectangle(0, 106, 1280, 614); cx.clip(); cx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    path(cx, R[key]); cx.clip()
    cx.set_source_rgba(*col, 0.25 * k); cx.paint()
    cx.set_source_rgba(*col, 0.85 * k); cx.set_line_width(3)
    for i in range(-800, 1400, 16): cx.move_to(i, 106); cx.line_to(i + 614, 720)
    cx.stroke(); cx.restore()

def panel(cx, x, y, w, h, k):
    if k <= 0: return
    cx.set_source_rgba(1, 1, 1, 0.94 * k); rrect(cx, x, y, w, h, 18); cx.fill()

def label(cx, lon, lat, s, k, size=22, col=INK):
    if k <= 0: return
    x, y = P(lon, lat); w = text_w(cx, s, size)
    cx.set_source_rgba(1, 1, 1, 0.78 * k); rrect(cx, x - w / 2 - 7, y - size * 0.85, w + 14, size * 1.15, 6); cx.fill()
    text(cx, s, x, y, size, col, k, "c")

def dot(cx, lon, lat, s, k, side="r", size=20, col=INK, star=False):
    if k <= 0: return
    x, y = P(lon, lat)
    if star:
        cx.save(); cx.translate(x, y); cx.set_source_rgba(*LOST, k); cx.new_path()
        for i in range(10):
            r = 13 if i % 2 == 0 else 5.5; a = -math.pi / 2 + i * math.pi / 5
            cx.line_to(r * math.cos(a), r * math.sin(a))
        cx.close_path(); cx.fill(); cx.restore()
    else:
        cx.set_source_rgba(*WHITE, k); cx.arc(x, y, 7, 0, 2 * math.pi); cx.fill()
        cx.set_source_rgba(*col, k); cx.arc(x, y, 4.5, 0, 2 * math.pi); cx.fill()
    if s:
        tx = x + 14 if side == "r" else x - 14
        w = text_w(cx, s, size); bx = tx if side == "r" else tx - w
        cx.set_source_rgba(1, 1, 1, 0.75 * k); rrect(cx, bx - 5, y - size * 0.75 + 6, w + 10, size * 1.1, 5); cx.fill()
        text(cx, s, tx, y + 7, size, col, k, "l" if side == "r" else "r")

def legend(cx, items, k, x=905, y=560, bg=True):
    ks = [k] * len(items) if not isinstance(k, list) else k
    if bg and max(ks) > 0:
        panel(cx, 890, y - 18, 360, len(items) * 56 + 20, max(ks))
    for i, (col, s, kind) in enumerate(items):
        kk = ks[i]
        if kk <= 0: continue
        yy = y + i * 56
        if kind == "dash":
            cx.set_source_rgba(*col, kk); cx.set_line_width(3.5); cx.set_dash([8, 5]); rrect(cx, x, yy, 30, 28, 6); cx.stroke(); cx.set_dash([])
        elif kind == "hatch":
            cx.save(); rrect(cx, x, yy, 30, 28, 6); cx.clip(); cx.set_source_rgba(*col, 0.3 * kk); cx.paint()
            cx.set_source_rgba(*col, kk); cx.set_line_width(3)
            for j in range(-30, 40, 8): cx.move_to(x + j, yy); cx.line_to(x + j + 28, yy + 28)
            cx.stroke(); cx.restore()
        elif kind == "star":
            cx.save(); cx.translate(x + 15, yy + 14); cx.set_source_rgba(*col, kk); cx.new_path()
            for j in range(10):
                r = 13 if j % 2 == 0 else 5.5; a = -math.pi / 2 + j * math.pi / 5
                cx.line_to(r * math.cos(a), r * math.sin(a))
            cx.close_path(); cx.fill(); cx.restore()
        else:
            cx.set_source_rgba(*col, kk); rrect(cx, x, yy, 30, 28, 6); cx.fill()
        ls = wrap(cx, s, 290, 19)
        for j, line in enumerate(ls[:2]): text(cx, line, x + 42, yy + 21 + j * 23 - (11 if len(ls) > 1 else 0), 19, INK, kk)

def yearbox(cx, year, sub, k, col=ACCENT, y=140, h=150):
    if k <= 0: return
    panel(cx, 890, y, 360, h, k)
    text(cx, year, 1070, y + 70, 46, col, k, "c")
    for i, s in enumerate(wrap(cx, sub, 320, 22)): text(cx, s, 1070, y + 104 + i * 28, 22, MUTED, k, "c")

def note(cx):
    text(cx, "схема", 870, 705, 15, MUTED, 0.8, "r")
