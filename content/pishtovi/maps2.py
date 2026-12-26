# Карти с релеф, реки и езера. Данни: Natural Earth (свободни), подготвени в karti/ (geodata.json, relief.jpg)
from maps import *
import json, functools
from PIL import Image as _Im
_K = os.path.join(os.path.dirname(os.path.abspath(__file__)), "karti"); GD = json.load(open(os.path.join(_K, "geodata.json")))
WAT = (.24, .52, .82); LOW, MID, HIGH = (.80, .89, .68), (.96, .90, .68), (.82, .60, .40)
# реките, които липсват в данните или са без име: нанесени по градовете, през които минават
HAND = {"Вит": [(24.25, 42.80), (24.26, 42.92), (24.32, 43.10), (24.50, 43.30), (24.62, 43.50), (24.75, 43.68)], "Осъм": [(24.68, 42.78), (24.71, 42.89), (24.71, 43.13), (24.95, 43.28), (25.14, 43.36), (25.00, 43.55), (24.85, 43.70)], "Лом": [(22.62, 43.48), (22.78, 43.60), (23.00, 43.66), (23.24, 43.83)], "Русенски Лом": [(26.40, 43.42), (26.22, 43.56), (26.05, 43.66), (25.95, 43.85)], "Велека": [(27.38, 42.02), (27.55, 42.05), (27.75, 42.08), (27.97, 42.07)], "Ропотамо": [(27.52, 42.22), (27.62, 42.30), (27.75, 42.31)], "Провадийска": [(27.10, 43.50), (27.35, 43.28), (27.45, 43.17), (27.62, 43.19)]}
BGR = {"Дунав": "Danube", "Искър": "Iskar", "Янтра": "Yantra", "Огоста": "Ogosta", "Камчия": "Kamchiya", "Марица": "Maritsa", "Тунджа": "Tundzha", "Арда": "Arda", "Струма": "Truma", "Места": "Nestos"}
class RMap(Map):
    """релефна карта; ten=True → подробни граници за Балканите"""
    def __init__(s, x, y, w, h, lon0, lat0, scale, clip=(-26, 67, 33, 73), ten=False):
        super().__init__(x, y, w, h, lon0, lat0, scale, clip); s.ten = ten
        if ten: s.R = {n: [[s.P(a, b) for a, b in r] for p in ps for r in p] for n, ps in GD["c10"].items()}
    def lands(s, cx, names=None): cx.new_path(); [[cx.line_to(*p) if i else cx.move_to(*p) for i, p in enumerate(r)] and None for n in (names or s.R) for r in s.R.get(n, [])]
    def _allpath(s, cx, names):
        cx.new_path()
        for n in names:
            for r in s.R.get(n, []): [cx.line_to(*p) if i else cx.move_to(*p) for i, p in enumerate(r)]; cx.close_path()
    def relief(s):
        import numpy as np
        from scipy.ndimage import map_coordinates, gaussian_filter
        x, y, w, h = s.b; q = 2.2; im = np.asarray(_Im.open(os.path.join(_K, "relief.jpg")).convert("RGB")).astype("f4"); W, H = int(w * q), int(h * q); N = 24
        # обратна проекция: по решетка от точки (lon, lat) → пиксели, после интерполация
        from scipy.interpolate import griddata
        lo0, la0 = s.c; sp = s.sp; g = [(a, b) for a in np.linspace(max(-26.9, lo0 - sp[0]), min(67.9, lo0 + sp[0]), 90) for b in np.linspace(max(33.1, la0 - sp[1]), min(72.9, la0 + sp[1]), 60)]
        P = np.array([s.P(a, b) for a, b in g]); X, Y = np.meshgrid(x + (np.arange(W) + .5) / q, y + (np.arange(H) + .5) / q); G = np.array(g); lon = griddata(P, G[:, 0], (X, Y), "linear"); lat = griddata(P, G[:, 1], (X, Y), "linear"); bad = np.isnan(lon); lon = np.nan_to_num(lon); lat = np.nan_to_num(lat, nan=50)
        c = [map_coordinates(im[..., k], [(73 - lat) * 30 - .5, (lon + 27) * 30 - .5], order=1, mode="nearest") for k in range(3)]; hi = np.clip((gaussian_filter(c[0] - c[1], 1.2 * q / 2) + 34) / 62, 0, 1); lum = (c[0] + c[1] + c[2]) / 3; base = np.where((c[0] - c[1])[..., None] > 0, 200, 166)[..., 0]; sh = np.clip(1 + (lum - gaussian_filter(lum, 9 * q)) / 150, .72, 1.22)
        out = np.zeros((H, W, 4), "u1"); a, b, d = (np.array(v) for v in (LOW, MID, HIGH)); t = hi[..., None]; col = np.where(t < .5, a + (b - a) * t * 2, b + (d - b) * (t * 2 - 1)) * sh[..., None]; col = np.clip(col * 255, 0, 255); col[bad] = 235; out[..., 0], out[..., 1], out[..., 2], out[..., 3] = col[..., 2], col[..., 1], col[..., 0], 255
        return cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, W, H, W * 4), q
    def base(s, cx, focus=None, dim=.62, r=8, relief=True, col=None, lw=.7, lakes=True, bcol=WHITE):
        x, y, w, h = s.b; cx.save(); cx.new_path(); rrect(cx, x, y, w, h, r); cx.clip(); cx.set_source_rgb(*SEA); cx.paint(); cx.set_fill_rule(1)
        if relief:
            sf, q = s.relief(); cx.save(); s._allpath(cx, s.R); cx.set_fill_rule(0); cx.clip(); cx.translate(x, y); cx.scale(1 / q, 1 / q); cx.set_source_surface(sf, 0, 0); cx.paint(); cx.restore(); cx.set_fill_rule(1)
        for n in s.R:
            c = col(n) if col else None
            if c: s.path(cx, n); fill(cx, c[:3], c[3] if len(c) > 3 else 1, None)
            elif not relief: s.path(cx, n); fill(cx, LANDG, 1, None)
            if focus and n not in focus: s.path(cx, n); fill(cx, (.93, .92, .88), dim, None)
        for n in s.R: s.path(cx, n); cx.set_source_rgb(*bcol); cx.set_line_width(lw); cx.stroke()
        if focus: [(s.path(cx, n), cx.set_source_rgb(*INK), cx.set_line_width(1.3), cx.set_line_join(1), cx.stroke()) for n in focus]
        if lakes:
            for n, ps in GD["lak10" if s.ten else "lak"].items():
                if n == "Caspian Sea": continue
                for p in ps: cx.new_path(); [cx.line_to(*s.P(a, b)) for a, b in p[0]]; cx.close_path(); fill(cx, WAT, .85)
        cx.restore(); cx.set_fill_rule(0)
    def clip(s, cx, names=None): cx.save(); cx.new_path(); rrect(cx, *s.b, 8); cx.clip(); names and (s._allpath(cx, names), cx.clip())
    def river(s, cx, n, w=1.3, col=WAT, only=None):
        s.clip(cx, only); L = [HAND[n]] if n in HAND else GD["riv10" if s.ten else "riv"].get(BGR.get(n, n) if s.ten else n, [])
        if not L: print("няма река", n)
        if n == "Марица": L = L[:1]   # вторият отрязък в данните е Тополница
        for r in L: S = [s.P(a, b) for a, b in r]; cx.new_path(); [cx.line_to(*p) for p in S]; cx.set_source_rgb(*col); cx.set_line_width(w); cx.set_line_cap(1); cx.set_line_join(1); cx.stroke()
        cx.restore()
    def zone(s, cx, pts, col, a=.45, only=("Bulgaria",), out=None, lw=1): s.clip(cx, only); cx.new_path(); [cx.line_to(*s.P(*p)) for p in pts]; cx.close_path(); fill(cx, col, a, out, lw); cx.restore()
    def line(s, cx, pts, col, w=2, dash=None, only=None): s.clip(cx, only); seg(cx, [s.P(*p) for p in pts], col, w, dash); cx.restore()
    def halo(s, cx, lon, lat, t, z=10, col=INK, al="c", rot=0, k=1.1, dx=0, dy=0, bg=WHITE): x, y = s.P(lon, lat); halo(cx, x + dx, y + dy, t, z, col, al, rot, k, bg)
    def peak(s, cx, lon, lat, t, z=9.2, al="l", col=(.42, .20, .08), dy=0): x, y = s.P(lon, lat); area(cx, [(x - 4.6, y + 3.4), (x, y - 5), (x + 4.6, y + 3.4)], col, None, 0, .8); halo(cx, x + {"l": 7, "r": -7, "c": 0}[al], y + (3.4 if al != "c" else -8) + dy, t, z, col, al)
    def town(s, cx, lon, lat, t, z=9.2, al="l", col=INK, r=2.6, dy=0, cap=False): x, y = s.P(lon, lat); dot(cx, x, y, r + 1.1, WHITE); dot(cx, x, y, r, BAD if cap else col); halo(cx, x + {"l": r + 4.5, "r": -r - 4.5, "c": 0}[al], y + (3.4 if al != "c" else -r - 4) + dy, t, z, col, al)
def halo(cx, x, y, t, z=10, col=INK, al="c", rot=0, k=1.1, bg=WHITE):
    cx.save(); cx.translate(x, y); cx.rotate(math.radians(-rot)); [T(cx, t, k * math.cos(a * TAU / 10), k * math.sin(a * TAU / 10), z, bg, al) for a in range(10)]; T(cx, t, 0, 0, z, col, al); cx.restore()
_i = Map.__init__
def _init(s, x, y, w, h, lon0, lat0, scale, clip=(-26, 48, 33, 73)): _i(s, x, y, w, h, lon0, lat0, scale, clip); s.c = (lon0, lat0); s.sp = (math.degrees(w / 2 / scale / math.cos(math.radians(min(lat0 + math.degrees(h / 2 / scale), 72)))) * 1.25 + 1, math.degrees(h / 2 / scale) * 1.3 + 1)
Map.__init__ = _init
def T3(cx, x, y, w, h, t, c, L=(), st=15, z=10.6, bg=.05): box(cx, x, y, w, h, c, bg, lw=1.6); T(cx, t, x + 10, y + 19, 12.2, c); [T(cx, s[0] if isinstance(s, tuple) else s, x + 10, y + 37 + i * st, z, s[1] if isinstance(s, tuple) else INK) for i, s in enumerate(L)]
def bar(cx, x, y, w, h, c, t=None, z=11): area(cx, (x, y, w, h), c, None, .25, 1.1); t and T(cx, t, x + w + 6, y + h / 2 + z * .36, z)
