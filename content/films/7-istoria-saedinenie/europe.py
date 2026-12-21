# Схема на Европа през 1885 г. (днешните граници от Natural Earth, прегрупирани грубо по държавите от 1885 г.) — за сцената „Великите сили“
from bgmap import *
import geo
from shapely.geometry import box

PE = geo.make_proj(19, 51, 410, 400, 1150)
EU_ALL = ["Russia", "Belarus", "Ukraine", "Lithuania", "Latvia", "Estonia", "Finland", "Moldova", "Poland", "Germany", "Austria", "Hungary", "Czechia", "Slovakia",
          "Slovenia", "Croatia", "Bosnia and Herz.", "Serbia", "Kosovo", "Montenegro", "Albania", "Macedonia", "Greece", "Bulgaria", "Romania", "Turkey", "France",
          "United Kingdom", "Ireland", "Italy", "Spain", "Portugal", "Belgium", "Netherlands", "Luxembourg", "Switzerland", "Denmark", "Norway", "Sweden",
          "Liechtenstein", "Cyprus", "N. Cyprus", "Georgia", "Armenia", "Azerbaijan", "Kazakhstan", "Syria", "Iraq", "Iran", "Morocco", "Algeria", "Tunisia", "Libya", "Egypt"]
EG = {n: cgeom(n) for n in EU_ALL if n in geo.COUNTRIES}
def U(*ns): return unary_union([EG[n] for n in ns if n in EG])

POL_RU = EG["Poland"].intersection(box(18.6, 50.25, 24.5, 53.9))
POL_AH = EG["Poland"].intersection(box(14, 48, 25, 50.25))
POL_DE = EG["Poland"].difference(POL_RU).difference(POL_AH)
TRANSYL = EG["Romania"].intersection(Polygon([(20.2, 48.3), (24.9, 48.3), (26.6, 47.6), (25.9, 45.6), (24.5, 45.5), (22.6, 44.6), (20.2, 45.6)]))
VOJV = EG["Serbia"].intersection(box(18.8, 44.78, 21.6, 46.3))
BUK_GAL = EG["Ukraine"].intersection(Polygon([(22.0, 51.0), (25.8, 50.0), (26.7, 48.3), (24.9, 47.7), (22.0, 48.2)]))

KARD = BG.intersection(THR).intersection(Polygon([(24.85, 42.3), (26.3, 42.3), (26.3, 41.2), (24.85, 41.2)])).difference(RUM)
BG85 = PRINC.union(RUM).union(KARD)
OTT85 = U("Turkey", "Albania", "Kosovo").union(MACG).union(THRG).difference(KARD).difference(BG85)
GRE85 = EG["Greece"].difference(MACG).difference(THRG)
SRB85 = EG["Serbia"].difference(VOJV)
GROUPS = {
    "RU": U("Russia", "Belarus", "Ukraine", "Lithuania", "Latvia", "Estonia", "Finland", "Moldova").union(POL_RU).difference(BUK_GAL),
    "UK": U("United Kingdom", "Ireland"),
    "FR": U("France"),
    "DE": U("Germany").union(POL_DE),
    "AH": U("Austria", "Hungary", "Czechia", "Slovakia", "Slovenia", "Croatia", "Bosnia and Herz.").union(POL_AH).union(TRANSYL).union(VOJV).union(BUK_GAL),
    "IT": U("Italy"),
    "OT": OTT85, "GR": GRE85, "SR": SRB85, "BG": BG85,
}
def pe_geom(g):
    out = []
    for p in (g.geoms if hasattr(g, "geoms") else [g]):
        if p.is_empty or p.geom_type != "Polygon": continue
        out.append([PE(x, y) for x, y in p.exterior.coords])
        for r in p.interiors: out.append([PE(x, y) for x, y in r.coords])
    return out
EP = {k: pe_geom(v) for k, v in GROUPS.items()}
EP_ALL = {n: pe_geom(g) for n, g in EG.items()}

def eu_base(cx, clip=True, lw=1.0):
    cx.save()
    if clip: cx.rectangle(0, 106, 1280, 614); cx.clip()
    cx.set_source_rgb(*SEA); cx.paint(); cx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    for n, polys in EP_ALL.items():
        path(cx, polys); cx.set_source_rgb(*GRAYL); cx.fill_preserve(); cx.set_source_rgba(1, 1, 1, 0.9); cx.set_line_width(lw); cx.stroke()
    cx.restore()

def eu_region(cx, key, col, k, lw=1.4, clip=True, out=(1, 1, 1)):
    if k <= 0: return
    cx.save()
    if clip: cx.rectangle(0, 106, 1280, 614); cx.clip()
    cx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    path(cx, EP[key]); cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(*out, k); cx.set_line_width(lw); cx.stroke()
    cx.restore()

def eu_label(cx, lon, lat, s, k, size=20, col=INK):
    if k <= 0: return
    x, y = PE(lon, lat); w = text_w(cx, s, size)
    cx.set_source_rgba(1, 1, 1, 0.8 * k); rrect(cx, x - w / 2 - 6, y - size * 0.85, w + 12, size * 1.15, 6); cx.fill()
    text(cx, s, x, y, size, col, k, "c")
