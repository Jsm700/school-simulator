# Карти за пищовите: държавите от content/films/7-geografia-politicheska-karta/countries-50m.json
from common import *
films("7-geografia-politicheska-karta")
import importlib.util as _iu   # не „import geo“: в тази папка има друг geo.py (геометрията)
_sp = _iu.spec_from_file_location("filmgeo", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../films/7-geografia-politicheska-karta/geo.py")); geo = _iu.module_from_spec(_sp); _sp.loader.exec_module(geo)
SEA = (.82, .91, .97); LANDG = (.91, .89, .84)
class Map:
    def __init__(s, x, y, w, h, lon0, lat0, scale, clip=(-26, 48, 33, 73)):
        s.b = (x, y, w, h); s.P = geo.make_proj(lon0, lat0, x + w / 2, y + h / 2, scale); s.R = {}; a, b, c, d = clip
        for n, polys in geo.COUNTRIES.items():
            rs = [[s.P(lo, la) for lo, la in r] for p in polys for r in p if any(a < lo < b and c < la < d for lo, la in r) and (n == "Russia" or all(a - 60 < lo < b + 60 for lo, la in r))]
            if rs: s.R.setdefault("Cyprus" if n == "N. Cyprus" else n, []).extend(rs)
        q = [s.P(lo, la) for lo, la in ((32.3, 46.3), (36.8, 46.3), (36.8, 44.2), (32.3, 44.2))]; bx = (min(p[0] for p in q), max(p[0] for p in q), min(p[1] for p in q), max(p[1] for p in q))   # Крим е Украйна (в данните е сложен към Русия)
        kr = [r for r in s.R.get("Russia", []) if all(bx[0] <= p[0] <= bx[1] and bx[2] <= p[1] <= bx[3] for p in r)]
        if kr: s.R["Russia"] = [r for r in s.R["Russia"] if r not in kr]; s.R.setdefault("Ukraine", []).extend(kr)
    def path(s, cx, n):
        cx.new_path()
        for r in s.R.get(n, []): [cx.line_to(*p) if i else cx.move_to(*p) for i, p in enumerate(r)]; cx.close_path()
    def draw(s, cx, col, r=8, lw=.5):
        """col(име) → цвят"""
        x, y, w, h = s.b; cx.save(); cx.new_path(); rrect(cx, x, y, w, h, r); cx.clip(); cx.set_source_rgb(*SEA); cx.paint(); cx.set_fill_rule(1)
        for n in s.R: s.path(cx, n); fill(cx, col(n) or LANDG, 1, WHITE, lw)
        cx.restore(); cx.set_fill_rule(0)
    def hatch(s, cx, n, col, step=4, up=True):
        x, y, w, h = s.b; cx.save(); cx.new_path(); cx.rectangle(x, y, w, h); cx.clip(); s.path(cx, n); cx.clip(); hatch(cx, x, y, w, h, col, step, .8, up); cx.restore()
    def frame(s, cx, r=8): cx.new_path(); rrect(cx, *s.b, r); cx.set_source_rgb(*INK); cx.set_line_width(1.1); cx.stroke()
    def label(s, cx, lon, lat, t, size=9, col=INK, bg=True):
        x, y = s.P(lon, lat); w = text_w(cx, t, size)
        if bg: cx.new_path(); rrect(cx, x - w / 2 - 2.5, y - size * .86, w + 5, size * 1.2, 2.5); fill(cx, WHITE, .86)
        T(cx, t, x, y, size, col, "c")
    def pin(s, cx, lon, lat, t, size=9.5, side="r", col=BAD, dy=0): x, y = s.P(lon, lat); dot(cx, x, y, 3.8, WHITE); dot(cx, x, y, 2.8, col); w = text_w(cx, t, size); X = x + 6 if side == "r" else x - 6 - w; cx.new_path(); rrect(cx, X - 2, y - size * .6 + dy, w + 4, size * 1.2, 2.5); fill(cx, WHITE, .86); T(cx, t, X, y + size * .32 + dy, size, col)
