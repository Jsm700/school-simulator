# Филмче „Българският национален въпрос (1878–1919)“ (история 7 кл., Булвест/Клет, уроци 13–19)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; FAKE=1 — преглед без глас
# Историческите граници са схематични: днешните брегове/граници (Natural Earth), изрязани с ръчно начертани линии (shapely).
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES
import geo
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "История и цивилизации · 7. клас", "Българският национален въпрос"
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

LT = {lid: txt for lid, txt, _ in LINES}
class _FR(dict):
    def __missing__(self, lid):
        txt = LT[lid].replace("\u0300", "").replace("\u0301", "").replace("ѐ", "е").replace("ѝ", "и")
        d = {}
        class W(dict):
            def __missing__(s2, w): i = txt.find(w.replace("\u0300", "").replace("\u0301", "").replace("ѐ", "е").replace("ѝ", "и")); assert i >= 0, (lid, w); return max(0.0, i / len(txt) - 0.02)
        self[lid] = W(); return self[lid]
FR = _FR()

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)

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

# ---------- сцени ----------
def scene_intro(cx, t, T):
    header(cx, SUBJ, TITLE, "Мечтата")
    base_map(cx); note(cx)
    k = ap(t, at(T, "a1", 0.5), 1.0)
    panel(cx, 890, 140, 360, 160, ap(t, 0.3))
    text(cx, "Всички българи", 1070, 205, 30, INK, ap(t, 0.3), "c"); text(cx, "в една държава", 1070, 245, 30, BLUE, ap(t, at(T, "a1", 0.3)), "c")
    kss = ap(t, T["a2"][0], 1.2)
    region(cx, "SS", FREE, kss)
    if kss > 0:
        yearbox(cx, "март 1878", "Санстефански мирен договор", kss, OK, 320)
        for i, (lo, la, s) in enumerate(((25.2, 43.45, "Мизия"), (25.6, 42.2, "Тракия"), (21.6, 41.45, "Македония"))):
            label(cx, lo, la, s, ap(t, at(T, "a2", 0.55 + 0.12 * i)), 24, INK)
    k3 = ap(t, T["a3"][0] - 0.1)
    if k3 > 0:
        yearbox(cx, "юли 1878", "Берлински конгрес — Великите сили преразглеждат договора", k3, BAD, 490, 175)

def scene_berlin(cx, t, T):
    header(cx, SUBJ, TITLE, "Берлинският договор (1878)")
    base_map(cx); note(cx)
    region(cx, "SS", BAD, 1 - ap(t, at(T, "b1", 0.2), 0.8) * 0.65, dash=True)
    k1 = ap(t, at(T, "b1", 0.3), 0.8); k2 = ap(t, at(T, "b2", 0.15), 0.8); k3 = ap(t, at(T, "b3", 0.1), 0.8)
    region(cx, "PRINC", FREE, k1); region(cx, "RUM", HALF, k2)
    region(cx, "MAC", OTT, k3); region(cx, "THR", OTT, k3)
    label(cx, 25.1, 43.45, "Княжество България", k1, 22)
    label(cx, 25.6, 42.3, "Източна Румелия", k2, 22)
    label(cx, 21.6, 41.45, "Македония", k3, 22); label(cx, 26.4, 41.25, "Одринска Тракия", k3, 22)
    kp = ap(t, at(T, "b3", FR["b3"]["Поморавието"]), 0.6); kd = ap(t, at(T, "b3", FR["b3"]["Северна"]), 0.6)
    hatch(cx, "POMOR", LOST, kp); hatch(cx, "NDOB", LOST, kd)
    label(cx, 21.75, 43.0, "Поморавие → Сърбия", kp, 20, BAD); label(cx, 28.55, 44.75, "Сев. Добруджа → Румъния", kd, 20, BAD)
    legend(cx, [(FREE, "свободни", "fill"), (HALF, "полусвободни", "fill"), (OTT, "под османска власт", "fill")], [k1, k2, k3], 905, 160, bg=False)
    k4 = ap(t, T["b4"][0] - 0.1)
    if k4 > 0:
        panel(cx, 890, 330, 360, 250, k4)
        text(cx, "Национален въпрос", 1070, 380, 30, BAD, k4, "c")
        for i, s in enumerate(wrap(cx, "стремежът всички българи да бъдат обединени в една държава", 320, 24)):
            text(cx, s, 1070, 425 + i * 32, 24, INK, ap(t, at(T, "b4", 0.3)), "c")

def scene_resist(cx, t, T):
    header(cx, SUBJ, TITLE, "След Берлин")
    base_map(cx); note(cx)
    region(cx, "PRINC", FREE, 1); region(cx, "RUM", HALF, 1); region(cx, "MAC", OTT, 1); region(cx, "THR", OTT, 1)
    k1 = ap(t, at(T, "c1", 0.15))
    yearbox(cx, "1878", "комитети „Единство“", k1, BLUE, 140, 130)
    kk = ap(t, at(T, "c1", 0.45))
    dot(cx, 23.15, 41.80, "Кресна", kk, "l", 20, BAD, star=True); dot(cx, 23.47, 41.88, "Разлог", kk, "r", 20, BAD, star=True)
    if kk > 0: panel(cx, 890, 290, 360, 80, kk); text(cx, "Кресненско-Разложко въстание", 1070, 340, 21, BAD, kk, "c")
    k2 = ap(t, at(T, "c2", 0.1))
    if k2 > 0:
        panel(cx, 890, 390, 360, 200, k2)
        text(cx, "Българската екзархия", 1070, 435, 26, VIOLET, k2, "c")
        text(cx, "над 1200 училища", 1070, 480, 30, INK, ap(t, at(T, "c2", 0.6)), "c")
        text(cx, "в Македония и Тракия", 1070, 515, 22, MUTED, ap(t, at(T, "c2", 0.6)), "c")
        for i, (lo, la, s, sd) in enumerate(((22.94, 40.64, "Солун", "r"), (26.56, 41.68, "Одрин", "r"), (21.33, 41.03, "Битоля", "l"), (21.43, 42.0, "Скопие", "l"),
                                              (28.97, 41.01, "Цариград", "l"))):
            dot(cx, lo, la, s, ap(t, at(T, "c2", 0.2 + 0.1 * i)), sd, 19, VIOLET)

def scene_union(cx, t, T):
    header(cx, SUBJ, TITLE, "Съединението (1885)")
    base_map(cx); note(cx)
    region(cx, "MAC", OTT, 1); region(cx, "THR", OTT, 1)
    ku = ap(t, at(T, "d1", 0.55), 1.2)
    region(cx, "PRINC", FREE, 1); region(cx, "RUM", mix(HALF, FREE, ku), 1)
    dot(cx, 24.75, 42.15, "Пловдив", ap(t, at(T, "d1", 0.4)), "r", 22, OK)
    yearbox(cx, "6.IX.1885", "Съединение на Източна Румелия с Княжество България", ap(t, at(T, "d1", 0.25)), OK, 140, 180)
    ks = ap(t, at(T, "d1b", FR["d1b"]["Сърбия"])) * (1 - ap(t, at(T, "d2", 0.15)))
    label(cx, 21.3, 43.75, "Сърбия", ks, 24, BAD)
    k2 = ap(t, at(T, "d2", 0.15))
    dot(cx, 23.04, 42.85, "Сливница", k2, "l", 22, BAD, star=True)
    if k2 > 0:
        x0, y0 = P(21.9, 43.32); x1, y1 = P(22.9, 42.95); arrow(cx, x0, y0, x1, y1, ap(t, at(T, "d2", 0.1), 0.8), BAD, 5)
        panel(cx, 890, 340, 360, 110, k2); text(cx, "Сръбско-българска война", 1070, 385, 24, BAD, k2, "c")
        text(cx, "победа при Сливница", 1070, 422, 22, INK, k2, "c")
    k3 = ap(t, at(T, "d2", 0.6))
    if k3 > 0: panel(cx, 890, 470, 360, 90, k3); text(cx, "Топхански акт (1886)", 1070, 512, 24, OK, k3, "c"); text(cx, "признаване", 1070, 542, 20, MUTED, k3, "c")

def scene_mac(cx, t, T):
    header(cx, SUBJ, TITLE, "Македония и Одринско")
    base_map(cx); note(cx)
    region(cx, "BG1885", FREE, 1)
    region(cx, "MAC", OTT, 1); region(cx, "THR", OTT, 1)
    k1 = ap(t, at(T, "e1", 0.3))
    yearbox(cx, "1893", "революционна организация", k1, VIOLET, 140, 130)
    if k1 > 0:
        panel(cx, 890, 290, 360, 90, ap(t, at(T, "e1", 0.7)))
        text(cx, "Гоце Делчев · Даме Груев", 1070, 345, 23, INK, ap(t, at(T, "e1", 0.7)), "c")
    k2 = ap(t, at(T, "e2", 0.1))
    if k2 > 0:
        yearbox(cx, "1903", "Илинденско-Преображенско въстание", k2, BAD, 400, 160)
        dot(cx, 21.25, 41.37, "Крушево (Илинден)", ap(t, at(T, "e2", 0.2)), "r", 20, BAD, star=True)
        dot(cx, 27.55, 41.95, "Странджа (Преображение)", ap(t, at(T, "e2", 0.3)), "l", 20, BAD, star=True)
        kr = ap(t, at(T, "e2", 0.65), 0.8)
        if kr > 0:
            for i, (a, b) in enumerate(((22.0, 41.6), (25.0, 41.6))):
                x0, y0 = P(a, b); x1, y1 = P(a + 0.6 + 0.3 * i, b + 0.75); arrow(cx, x0, y0, x1, y1, kr, VIOLET, 5)
            label(cx, 23.5, 42.85, "бежанци", kr, 22, VIOLET)

def scene_indep(cx, t, T):
    header(cx, SUBJ, TITLE, "Независимостта (1908)")
    base_map(cx); note(cx)
    region(cx, "MAC", OTT, 1); region(cx, "THR", OTT, 1)
    kg = ap(t, at(T, "f1", 0.35), 1.0)
    region(cx, "BG1885", mix(FREE, (0.30, 0.66, 0.36), kg), 1)
    k0 = ap(t, at(T, "f0", 0.05)) * (1 - ap(t, T["f1"][0] - 0.2))
    if k0 > 0:
        panel(cx, 890, 140, 360, 250, k0)
        text(cx, "1878–1908", 1070, 200, 40, BLUE, k0, "c")
        for i, ln in enumerate(["своя армия и правителство,", "но формално зависимо", "от султана"]):
            text(cx, ln, 1070, 250 + i * 34, 24, INK if i == 0 else BAD, ap(t, at(T, "f0", 0.15 + 0.3 * i)), "c")
    dot(cx, 25.63, 43.08, "Търново", ap(t, at(T, "f1", 0.2)), "r", 22, OK)
    yearbox(cx, "22.IX.1908", "обявяване на независимостта", ap(t, at(T, "f1", 0.1)), OK, 140, 150)
    k2 = ap(t, at(T, "f1", 0.5))
    if k2 > 0:
        panel(cx, 890, 310, 360, 130, k2)
        text(cx, "Княжество", 1070, 360, 26, MUTED, k2, "c"); text(cx, "→ Царство България", 1070, 405, 28, OK, ap(t, at(T, "f1", 0.6)), "c")

def scene_balkan(cx, t, T):
    header(cx, SUBJ, TITLE, "Балканските войни (1912–1913)")
    base_map(cx); note(cx)
    LIGHT = (0.70, 0.88, 0.62)
    kt = ap(t, at(T, "g2", 0.1), 1.0)                                   # Тракия завзета
    kb = ap(t, at(T, "g3b", FR["g3b"]["Османската"]), 0.8)               # Одрин и Източна Тракия — обратно към империята
    def k4(w): return ap(t, at(T, "g4", FR["g4"][w]), 0.8) if t > T["g4"][0] - 0.3 else 0.0
    km, ks, kz = k4("Македония"), k4("Южна"), k4("Запазва")
    region(cx, "BG1885", FREE, 1)
    region(cx, "MAC", OTT, 1 - km)
    hatch(cx, "MAC", VIOLET, ap(t, at(T, "g3", 0.1)) * (1 - km))
    hatch(cx, "MACLOST", LOST, km)
    region(cx, "WTALL", mix(mix(OTT, LIGHT, kt), FREE, kz), 1)
    region(cx, "PIRZ", FREE, kz)
    region(cx, "ETHR", mix(mix(OTT, LIGHT, kt), OTT, kb), 1)
    hatch(cx, "SDOB", LOST, ks)
    kod = ap(t, at(T, "g2", 0.4))
    dot(cx, 26.56, 41.68, "Одрин", kod, "r", 22, mix(OK, BAD, kb), star=True)
    k1 = ap(t, at(T, "g1", 0.1)) * (1 - ap(t, at(T, "g2", 0.15)))
    if k1 > 0: yearbox(cx, "1912", "Балкански съюз: България, Сърбия, Гърция, Черна гора", k1, BLUE, 140, 170)
    k2 = kod * (1 - ap(t, T["g3"][0] - 0.3))
    if k2 > 0:
        yearbox(cx, "март 1913", "щурмът на Одрин", k2, OK, 140, 130)
        legend(cx, [(LIGHT, "Тракия — завзета от българската армия", "fill")], k2, 905, 310)
    k3 = ap(t, T["g3"][0] - 0.2) * (1 - ap(t, T["g4"][0] - 0.3))
    if k3 > 0:
        yearbox(cx, "юни–юли 1913", "Междусъюзническа война", k3, BAD, 140, 130)
        label(cx, 21.6, 41.45, "спорна Македония", k3 * (1 - kb), 22, VIOLET)
        legend(cx, [(VIOLET, "спорна Македония", "hatch"), (OTT, "Одрин и Източна Тракия — отново в Османската империя", "fill")],
               [k3, k3 * kb], 905, 310)
        # Ясен, 15.12: при изброяването на враговете — държавата светва, надпис и стрелка към България (символично)
        ENEMY = [("Сърбия", (21.15, 43.95), (205, 300), (300, 335)),
                 ("Гърция", (22.1, 39.95), (300, 605), (350, 535)),
                 ("Черна гора", (19.75, 42.45), (95, 395), (220, 405)),
                 ("Румъния", (24.9, 44.55), (565, 180), (565, 268)),
                 ("Османската", (28.35, 40.85), (735, 535), (660, 475))]
        for name, lab, a0, a1 in ENEMY:
            ke = ap(t, at(T, "g3", FR["g3"][name]), 0.5) * (1 - ap(t, T["g4"][0] - 0.3))
            if ke <= 0: continue
            cx.save(); cx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); cx.rectangle(0, 106, 1280, 614); cx.rectangle(885, 130, 370, 300); cx.clip()
            path(cx, ENG[name]); cx.set_source_rgba(*LOST, 0.22 * ke); cx.fill()
            cx.restore()
            cx.push_group(); arrow(cx, *a0, *a1, ap(t, at(T, "g3", FR["g3"][name]) + 0.2, 0.6), LOST, 7); cx.pop_group_to_source(); cx.paint_with_alpha(ke)
            label(cx, *lab, "Османска империя" if name == "Османската" else name, ke, 22, BAD)
    k5 = ap(t, T["g4"][0] - 0.3)
    if k5 > 0:
        yearbox(cx, "юли 1913", "Букурещки мир — първа национална катастрофа", k5, BAD, 140, 170)
        legend(cx, [(LOST, "загубена: по-голямата част от Македония", "hatch"), (LOST, "загубена: Южна Добруджа", "hatch"),
                    (FREE, "запазени: Пиринско и Тракия с излаз на Бяло море", "fill")], [km, ks, kz], 905, 340)

def scene_ww1(cx, t, T):
    header(cx, SUBJ, TITLE, "Първата световна война")
    base_map(cx); note(cx)
    k2 = ap(t, T["h2"][0] - 0.3)
    kw = ap(t, at(T, "h2", FR["h2"]["Западна Тракия"]), 0.8); kp = ap(t, at(T, "h2", FR["h2"]["Западните"]), 0.8)
    region(cx, "BG1919", FREE, 1)
    region(cx, "WTHR", FREE, 1 - kw); hatch(cx, "WTHR", LOST, kw)
    region(cx, "ZP", FREE, 1 - kp); hatch(cx, "ZP", LOST, kp)
    k1 = ap(t, at(T, "h1", 0.1)) * (1 - k2)
    if k1 > 0:
        yearbox(cx, "1915–1918", "с Германия и Австро-Унгария", k1, BLUE, 140, 140)
        dot(cx, 22.73, 41.18, "Дойран", ap(t, at(T, "h1", 0.55)), "l", 22, OK, star=True)
    if k2 > 0:
        yearbox(cx, "27.XI.1919", "Ньойски договор — втора национална катастрофа", k2, BAD, 140, 170)
        legend(cx, [(LOST, "Западните покрайнини — към Сърбия", "hatch"), (LOST, "Западна Тракия — без излаз на Бяло море", "hatch")], [kp, kw], 905, 340)

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай!")
    k = ap(t, at(T, "k1", 0.1))
    text(cx, "Някой е написал:", 640, 200, 30, MUTED, k, "c")
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, 150, 235, 980, 140, 20); cx.fill()
    ks = ap(t, at(T, "k2", 0.05), 0.6)
    text(cx, "Националният въпрос възниква", 640, 293, 36, mix(INK, BAD, ks), k, "c")
    text(cx, "със Санстефанския договор.", 640, 345, 36, mix(INK, BAD, ks), k, "c")
    if ks > 0:
        cx.set_source_rgba(*BAD, ks); cx.set_line_width(5)
        for yy in (282, 334): cx.move_to(270, yy); cx.line_to(270 + 740 * ks, yy - 3); cx.stroke()
        text(cx, "Грешно!", 640, 440, 52, BAD, ks, "c")
    k2 = ap(t, at(T, "k2", 0.35))
    if k2 > 0:
        cx.set_source_rgba(*OK, 0.12 * k2); rrect(cx, 150, 480, 980, 160, 20); cx.fill()
        text(cx, "Сан Стефано обединява българските земи.", 640, 540, 30, INK, k2, "c")
        text(cx, "Берлинският договор ги разкъсва → национален въпрос.", 640, 595, 30, OK, ap(t, at(T, "k2", 0.6)), "c")

EV = [("Берлинският договор", "1878", "Берлинският"), ("Съединението", "1885", "Съединѐнието"), ("Илинденско-Преображенското въстание", "1903", "Илѝнденско"),
      ("Независимостта", "1908", "независимостта")]
SHUF = [1, 3, 0, 2]   # кое събитие стои на всеки ред в лявата колона

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    c0, c1 = T["s1"][1], T["s2"][0]
    text(cx, "Подреди по време:", 60, 165, 30, INK, ap(t, 0.2))
    text(cx, "Разбъркани", 330, 205, 20, MUTED, ap(t, 0.2), "c"); text(cx, "По реда на времето", 930, 205, 20, MUTED, ap(t, at(T, "s1", 0.3)), "c")
    # празни места отдясно
    for i in range(4):
        y = 225 + i * 108; ks = ap(t, at(T, "s1", 0.3 + 0.05 * i))
        if ks <= 0: continue
        cx.set_source_rgba(*MUTED, 0.6 * ks); cx.set_line_width(2.5); cx.set_dash([10, 7]); rrect(cx, 660, y, 560, 88, 16); cx.stroke(); cx.set_dash([])
        cx.set_source_rgba(*MUTED, 0.5 * ks); cx.arc(634, y + 44, 20, 0, 2 * math.pi); cx.fill(); text(cx, str(i + 1), 634, y + 53, 24, WHITE, ks, "c")
    for slot, ei in enumerate(SHUF):
        ka = ap(t, at(T, "s1", 0.12 + 0.08 * slot))
        if ka <= 0: continue
        km = ap(t, at(T, "s2", FR["s2"][EV[ei][2]]), 0.8) if t > c1 - 0.5 else 0.0
        x = lerp(60, 660, km); y = lerp(225 + slot * 108, 225 + ei * 108, km); w = lerp(540, 560, km)
        cx.set_source_rgba(1, 1, 1, ka); rrect(cx, x, y, w, 88, 16); cx.fill()
        box(cx, x, y, w, 88, km, OK)
        for j, ln in enumerate(wrap(cx, EV[ei][0], w - 120, 25)): text(cx, ln, x + 26, y + (54 if len(wrap(cx, EV[ei][0], w - 120, 25)) == 1 else 38 + j * 30), 25, INK, ka)
        if km > 0.6:
            kk = (km - 0.6) / 0.4; text(cx, EV[ei][1], x + w - 22, y + 56, 32, OK, kk, "r")
            cx.set_source_rgba(*OK, kk); cx.arc(634, y + 44, 21, 0, 2 * math.pi); cx.fill(); text(cx, str(ei + 1), 634, y + 53, 24, WHITE, kk, "c")
    kr = ap(t, at(T, "s1", 0.6)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        Xc, Yc, R0 = 1180, 152, 26
        cx.set_source_rgba(*VIOLET, kr); rrect(cx, 905, 135, 9, 26, 3); cx.fill(); rrect(cx, 920, 135, 9, 26, 3); cx.fill()
        text(cx, "Спри и помисли", 940, 157, 22, VIOLET, kr)
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(6); cx.new_path(); cx.arc(Xc, Yc, R0, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / max(0.1, c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R0, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 9, 24, VIOLET, kr, "c")

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("1878 Берлин", "разкъсване → национален въпрос", BAD, 0.12), ("1885 Съединение", "успех", OK, 0.42), ("1908 Независимост", "успех", OK, 0.5),
            ("1913 и 1919", "две национални катастрофи", BAD, 0.68)]
    for i, (a, b, col, f) in enumerate(rows):
        kk = ap(t, at(T, "x1", f))
        cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 180, 150 + i * 90, 920, 74, 16); cx.fill()
        text(cx, a, 220, 197 + i * 90, 30, col, kk); text(cx, b, 1060, 197 + i * 90, 26, INK, kk, "r")
    text(cx, "Сега е твой ред!", 640, 600, 72, VIOLET, ap(t, at(T, "x1", 0.9)), "c")

SCENES = [(["a1", "a2", "a3"], scene_intro), (["b1", "b2", "b3", "b4"], scene_berlin), (["c1", "c2"], scene_resist), (["d1", "d1b", "d2"], scene_union),
          (["e1", "e2"], scene_mac), (["f0", "f1"], scene_indep), (["g1", "g2", "g3", "g3b", "g4"], scene_balkan), (["h1", "h2"], scene_ww1), (["k1", "k2"], scene_err),
          (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__":
    if os.environ.get("FAKE"):
        tl, t0 = [], 0.8
        for lid, s, extra in LINES: d = len(s) * 0.07; tl.append((lid, t0, t0 + d)); t0 += d + 1.2 + extra
        total = t0
    else:
        tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
