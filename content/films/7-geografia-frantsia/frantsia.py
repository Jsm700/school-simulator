# Рисунки за „Франция“: скоростен влак, карта с релеф, реки и линия, гледка от прозореца, Париж, поле, крави, пристанище, сглобяване на самолет, ядрена централа
import math, os, sys, random
import numpy as np
_D = os.path.dirname(os.path.abspath(__file__))
for p in ("7-istoria-nezavisimost", "7-geografia-politicheska-karta", "7-geografia-shvetsia", "7-geografia-velikobritania", "7-fizika-tok", "7-fizika-svetlina"): sys.path.append(os.path.join(_D, "..", p))
from tarnovo import *
from film_common import countdown
import geo, art, plovdiv as pv
from sweden import car
from tok import sign
from light import tick
from shapely.geometry import Polygon, box as sbox
from shapely.ops import unary_union, linemerge
FB, FR = (0.10, 0.22, 0.55), (0.88, 0.18, 0.22)
SEA = (0.70, 0.85, 0.95); LANDG = (0.90, 0.88, 0.82); FRC = (0.66, 0.82, 0.55); GREEN = (0.36, 0.62, 0.30); GLASS = (0.72, 0.87, 0.96); RIV = (0.13, 0.45, 0.85)

def tricolor(cx, x, y, w, h, k=1, t=0.0):
    """развяващо се френско знаме"""
    if k <= 0: return
    wy = lambda u: .05 * w * math.sin(u * 5 - t * 4) * u
    for i, c in enumerate((FB, WHITE, FR)):
        u = [i / 3 + j / 18 for j in range(7)]; cx.new_path()
        for a in u: cx.line_to(x + a * w, y + wy(a))
        for a in u[::-1]: cx.line_to(x + a * w, y + h + wy(a))
        cx.close_path(); cx.set_source_rgba(*c, k); cx.fill()
    cx.new_path(); u = [j / 18 for j in range(19)]
    for a in u: cx.line_to(x + a * w, y + wy(a))
    for a in u[::-1]: cx.line_to(x + a * w, y + h + wy(a))
    cx.close_path(); cx.set_source_rgba(*INK, .8 * k); cx.set_line_width(2); cx.stroke()

# ---------- влакът ----------
def tgv(cx, dist=0.0, cars=2, panto=False):
    """скоростен влак, гледа надясно; (0,0) = релсата под средата на мотрисата"""
    SIL, DK = (0.90, 0.92, 0.95), (0.16, 0.24, 0.48)
    for i in range(cars, 0, -1):
        cx.save(); cx.translate(-i * 268 + 14, 0); rect(cx, -132, -92, 264, 72, SIL, 1, INK, 3, 9); rect(cx, -130, -76, 260, 28, DK)
        for j in range(6): rect(cx, -118 + j * 41, -72, 30, 20, GLASS, 1, None, 0, 4)
        rect(cx, -130, -36, 260, 7, ACCENT)
        for x in (-96, -66, 66, 96): wheel(cx, x, -12, 12, dist / 12, (.55, .58, .64))
        cx.restore()
    cx.new_path(); cx.move_to(-120, -92); cx.line_to(20, -92); cx.curve_to(78, -90, 128, -52, 150, -30); cx.curve_to(154, -22, 146, -18, 136, -18); cx.line_to(-120, -18); cx.close_path(); fillp(cx, SIL, 1, INK, 3)
    cx.save(); cx.new_path(); cx.move_to(-119, -91); cx.line_to(20, -91); cx.curve_to(77, -89, 126, -52, 149, -30); cx.line_to(140, -19); cx.line_to(-119, -19); cx.close_path(); cx.clip()
    rect(cx, -119, -76, 150, 28, DK); rect(cx, -119, -36, 270, 7, ACCENT); cx.restore()
    for j in range(3): rect(cx, -108 + j * 41, -72, 30, 20, GLASS, 1, None, 0, 4)
    poly(cx, [(44, -80), (66, -79), (98, -58), (62, -56)], (.10, .14, .24), 1, INK, 2); circ(cx, 131, -36, 6, (1, .95, .7), 1, INK, 2)
    for x in (-88, -56, 62, 94): wheel(cx, x, -12, 12, dist / 12, (.55, .58, .64))
    if panto: line(cx, [(-70, -92), (-40, -114), (-70, -136)], INK, 1, 5); line(cx, [(-92, -137), (-48, -137)], INK, 1, 5)
def track(cx, x0, x1, y, dist):
    cx.save(); cx.rectangle(x0, y - 10, x1 - x0, 40); cx.clip(); rails(cx, x0 - 34 - dist % 34, x1 + 34, y); cx.restore()

# ---------- картата ----------
def _P(name):
    out = []
    for p in geo.COUNTRIES[name]:
        g = Polygon(p[0], [r for r in p[1:]]).buffer(0)
        if not g.is_empty: out.append(g)
    return unary_union(out)
CL = sbox(-15, 35, 20, 60)
NEAR = [n for n in ("United Kingdom", "Ireland", "Spain", "Portugal", "Italy", "Switzerland", "Germany", "Belgium", "Netherlands", "Luxembourg", "Andorra", "Austria", "Denmark", "Morocco", "Algeria", "Tunisia", "Czechia", "Slovenia", "Croatia", "Poland", "Jersey", "Guernsey", "Isle of Man", "Liechtenstein", "Monaco", "Norway", "Sweden") if n in geo.COUNTRIES]
GF = {n: _P(n).intersection(CL) for n in NEAR}; FULL = _P("France"); METRO = FULL.intersection(CL)
def rings(g): return [list(r.coords) for p in (g.geoms if hasattr(g, "geoms") else [g]) if p.geom_type == "Polygon" for r in [p.exterior, *p.interiors]]
MX, MY, MW, MH = 24, 122, 612, 578     # каре на картата
MP = geo.make_proj(2.6, 46.45, MX + MW / 2 + 6, MY + MH / 2 + 8, 2620)
def pth(cx, rs, P):
    cx.new_path()
    for r in rs:
        for i, (a, b) in enumerate(r): (cx.move_to if i == 0 else cx.line_to)(*P(a, b))
        cx.close_path()
_c = {}
def basemap(cx):
    if "m" not in _c:
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); rrect(c, MX, MY, MW, MH, 22); c.clip(); c.set_source_rgb(*SEA); c.paint(); c.set_fill_rule(1)
        for g in GF.values():
            if not g.is_empty: pth(c, rings(g), MP); c.set_source_rgb(*LANDG); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(1.6); c.stroke()
        pth(c, rings(METRO), MP); c.set_source_rgb(*FRC); c.fill_preserve(); c.set_source_rgb(*WHITE); c.set_line_width(3); c.stroke(); _c["m"] = sf
    cx.set_source_surface(_c["m"]); cx.paint(); cx.new_path(); rrect(cx, MX, MY, MW, MH, 22); cx.set_source_rgb(*INK); cx.set_line_width(3); cx.stroke()
def france_glow(cx, k):
    if k > 0: pth(cx, rings(METRO), MP); cx.set_source_rgba(*GREEN, .45 * k); cx.fill_preserve(); cx.set_source_rgba(*OK, k); cx.set_line_width(5); cx.stroke()
RIVERS = {"Сена": ([(4.7, 47.5), (4.1, 48.3), (3.0, 48.4), (2.35, 48.86), (1.6, 49.1), (1.1, 49.44), (.2, 49.45)], (5.0, 48.2)),
          "Лоара": ([(4.2, 44.85), (4.1, 45.5), (4.05, 46.05), (3.2, 46.95), (2.9, 47.6), (1.9, 47.9), (.68, 47.39), (-.5, 47.42), (-1.55, 47.2), (-2.2, 47.27)], (-1.25, 46.75)),
          "Гарона": ([(.75, 42.85), (.7, 43.1), (1.44, 43.6), (.62, 44.2), (-.2, 44.6), (-.57, 44.84), (-.65, 45.1), (-1.05, 45.55)], (.95, 44.45)),
          "Рона": ([(6.15, 46.2), (5.75, 45.75), (5.2, 45.8), (4.84, 45.76), (4.83, 45.2), (4.89, 44.9), (4.7, 44.3), (4.8, 43.95), (4.6, 43.5), (4.75, 43.35)], (3.85, 44.0))}
def smooth(pts, n=8):
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for j in range(n):
            u = j / n; out.append(tuple(.5 * (2 * p1[a] + (p2[a] - p0[a]) * u + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * u * u + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * u ** 3) for a in (0, 1)))
    return out + [pts[-1]]
def part(pts, k):
    """първата част k от начупена линия"""
    d = [0]
    for a, b in zip(pts, pts[1:]): d.append(d[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    L = d[-1] * max(0, min(1, k)); out = [pts[0]]
    for i in range(1, len(pts)):
        if d[i] <= L: out.append(pts[i]); continue
        u = (L - d[i - 1]) / max(1e-9, d[i] - d[i - 1]); out.append((lerp(pts[i - 1][0], pts[i][0], u), lerp(pts[i - 1][1], pts[i][1], u))); break
    return out
def river(cx, name, k, lab=True):
    if k <= 0: return
    pts, l = RIVERS[name]; line(cx, part([MP(*p) for p in smooth(pts)], k), RIV, 1, 6)
    if lab: x, y = MP(*l); mlabel(cx, name, x, y, ap(k, .4, .5), RIV, 21)
def mlabel(cx, s, x, y, k, col=INK, size=22):
    if k <= 0: return
    w = text_w(cx, s, size); rect(cx, x - w / 2 - 7, y - size * .84, w + 14, size * 1.2, WHITE, .86 * k, r=7); text(cx, s, x, y, size, col, k, "c")
def dot(cx, lon, lat, s, k, dx=0, dy=-16, size=22):
    if k <= 0: return
    x, y = MP(lon, lat); circ(cx, x, y, 8 * back(k), FR, 1, WHITE, 3); mlabel(cx, s, x + dx, y + dy, k, INK, size)
def mount(cx, s=1.0, snow=True, col=(.62, .52, .42)):
    poly(cx, [(-30 * s, 0), (-6 * s, -42 * s), (4 * s, -28 * s), (12 * s, -36 * s), (34 * s, 0)], col, 1, INK, 2)
    if snow: poly(cx, [(-15 * s, -27 * s), (-6 * s, -42 * s), (2 * s, -30 * s), (-4 * s, -24 * s), (-9 * s, -28 * s)], WHITE, 1, INK, 1.2)
RANGES = {"massif": ([(2.6, 45.55), (3.3, 45.0), (2.5, 44.75)], .80, False, (.70, .66, .42)), "alps": ([(6.75, 45.85), (6.35, 45.05), (6.75, 44.35)], 1.15, True, (.58, .54, .54)), "pyr": ([(-.6, 42.85), (.7, 42.6), (2.0, 42.4)], .82, True, (.62, .50, .42))}
def ranges(cx, key, k):
    ps, s, sn, col = RANGES[key]
    for i, p in enumerate(ps): x, y = MP(*p); pop(cx, x, y + 12, ap(k, i * .25, .5), mount, s, sn, col)
ROUTE = [(2.35, 48.86), (2.6, 49.9), (1.0, 49.0), (.2, 47.9), (.3, 46.6), (-.3, 45.2), (1.4, 45.4), (3.0, 45.9), (4.8, 45.75), (5.55, 45.5), (4.95, 44.5), (5.37, 43.42), (3.9, 43.65), (2.4, 43.25), (1.44, 43.6), (1.3, 45.0), (1.9, 47.0), (2.35, 48.86)]
STOP = {"paris": 0, "north": .07, "west": .20, "vine": .335, "massif": .45, "alps": .565, "mars": .695, "toul": .835, "end": 1.0}
_R = [MP(*p) for p in smooth(ROUTE, 14)]; _DR = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.array(_R), axis=0).T))]); _DR = _DR / _DR[-1]
def rpos(p): p = max(0, min(1, p)); return float(np.interp(p, _DR, [a[0] for a in _R])), float(np.interp(p, _DR, [a[1] for a in _R]))
def nearp(lon, lat, a=0, b=1): x, y = MP(lon, lat); return min((math.hypot(q[0] - x, q[1] - y), d) for q, d in zip(_R, _DR) if a <= d <= b)[1]
STOP.update(north=nearp(2.6, 49.9), west=nearp(.2, 47.9, 0, .4), vine=nearp(-.3, 45.2, 0, .5), massif=nearp(3.0, 45.9), alps=nearp(5.55, 45.5), mars=nearp(5.37, 43.42), toul=nearp(1.44, 43.6, .5))
def route(cx, p, k=1):
    if k <= 0: return
    n = int(np.searchsorted(_DR, p)); done = _R[:n] + [rpos(p)]
    line(cx, done, WHITE, k, 9); line(cx, done, ACCENT, k, 5)
    n = 3
    for i in range(n, 0, -1): x, y = rpos(max(0, p - i * .0085)); circ(cx, x, y, 9, (.90, .92, .95), k, INK, 2)
    x, y = rpos(p); circ(cx, x, y, 13, ACCENT, k, INK, 3); circ(cx, x, y, 5, WHITE, k)

# ---------- прозорецът на влака ----------
WX, WY, WW, WH = 656, 122, 600, 578
def window(cx, fn):
    """fn рисува в 0..600 × 0..578 → гледката през прозореца"""
    cx.save(); cx.new_path(); rrect(cx, WX + 10, WY + 10, WW - 20, WH - 20, 46); cx.clip(); cx.translate(WX, WY); fn(cx); cx.restore()
    cx.new_path(); rrect(cx, WX + 9, WY + 9, WW - 18, WH - 18, 46); cx.set_source_rgb(*INK); cx.set_line_width(21); cx.stroke_preserve(); cx.set_source_rgb(.80, .83, .88); cx.set_line_width(15); cx.stroke()
def sky(cx, t, c0=(.52, .76, .95), c1=(.93, .97, .99), y1=420, v=9, k=.9):
    vgrad(cx, 0, y1, c0, c1, 0, WW); clouds(cx, t, 0, WW, [(.12, 96, .8, v), (.55, 60, .62, v * .7), (.86, 128, .9, v * 1.2)], k)
def hillsb(cx, dist, y, h, col, n=5, seed=1):
    r = random.Random(seed); L = n * 260
    for i in range(n):
        x = (i * 260 + r.random() * 80 - dist) % L - 260; hh = h * (.7 + .5 * r.random()); cx.new_path(); cx.move_to(x - 210, y); cx.curve_to(x - 90, y - hh * 1.3, x + 90, y - hh * 1.3, x + 210, y); cx.close_path(); fillp(cx, mix(col, WHITE, .10 * (i % 2)))

def house_row(cx, y, lit=0.0):
    """парижки сгради със сиви мансарди"""
    r = random.Random(7); x = -14
    while x < WW:
        w = 74 + r.randint(0, 30); h = 96 + r.randint(0, 44); rect(cx, x, y - h, w, h, mix((.97, .92, .80), (.90, .82, .68), r.random()), 1, INK, 2); poly(cx, [(x - 3, y - h), (x + 8, y - h - 30), (x + w - 8, y - h - 30), (x + w + 3, y - h)], (.42, .48, .58), 1, INK, 2); rect(cx, x + w * .6, y - h - 46, 12, 20, BRICK, 1, INK, 1.5)
        for a in range(int(w // 24)):
            for b in range(int(h // 34)): rect(cx, x + 9 + a * 24, y - h + 12 + b * 33, 12, 19, mix((.45, .60, .75), (1, .84, .42), lit * (r.random() > .25)), 1, INK, 1.3)
        x += w + 2
def bateau(cx, x, y, s=1.0):
    cx.save(); cx.translate(x, y); cx.scale(s, s); poly(cx, [(-92, 0), (98, 0), (78, 22), (-80, 22)], (.18, .26, .50), 1, INK, 2.5); rect(cx, -70, -28, 132, 28, GLASS, 1, INK, 2.5, 8); rect(cx, -76, -36, 144, 10, WHITE, 1, INK, 2, 4)
    for i in range(4): line(cx, [(-44 + i * 27, -26), (-44 + i * 27, -2)], INK, 1, 2)
    cx.restore()
def water(cx, y0, y1, t, c0=(.42, .68, .88), c1=(.25, .52, .78)):
    vgrad(cx, y0, y1, c0, c1, 0, WW); r = random.Random(5)
    for i in range(16): x = (r.random() * WW + t * 12 * (1 if i % 2 else -1)) % (WW + 60) - 30; y = y0 + 12 + r.random() * (y1 - y0 - 18); line(cx, [(x, y), (x + 26, y)], WHITE, .45, 3)
def v_paris(cx, t, lit=0.0, boatx=None):
    sky(cx, t); house_row(cx, 420, lit); cx.save(); cx.translate(300, 430); cx.scale(1.02, 1.02); eiffel(cx); cx.restore(); rect(cx, 0, 418, WW, 26, (.80, .76, .68), 1, INK, 2)
    for i in range(12): circ(cx, 20 + i * 52, 412, 15, (.36, .60, .34), 1, INK, 1.6)
    water(cx, 444, WH, t); bateau(cx, boatx if boatx is not None else (t * 24) % 900 - 130, 500, 1.0)

def president(cx, k, t):
    if k <= 0: return
    cx.save(); cx.translate(0, 260 * (1 - ease(k))); pv.flagpole(cx, -118, -262, 0, 1); tricolor(cx, -115, -258, 92, 62, 1, t)
    art.person(cx, 0, -6, 1.0, 1, SUIT((.55, .50, .46), (.15, .19, .32)), "open", legs=False, arms={"r": dict(hand=(64, -200))}); poly(cx, [(-13, -132), (13, -132), (0, -92)], WHITE); poly(cx, [(-5, -128), (5, -128), (3, -98), (0, -94), (-3, -98)], FR)
    poly(cx, [(-74, -72), (74, -72), (58, 60), (-58, 60)], (.60, .40, .24), 1, INK, 3); rect(cx, -82, -84, 164, 15, (.70, .48, .30), 1, INK, 3, 4)
    for i, c in enumerate((FB, WHITE, FR)): rect(cx, -24 + i * 16, -50, 16, 32, c)
    cx.restore()

# ---------- полето ----------
def wheat(cx, x, y, k, t, s=1.0):
    if k <= .02: return
    h = 46 * k * s; b = 3 * math.sin(t * 1.4 + x * .05); line(cx, [(x, y), (x + b, y - h)], (.80, .62, .18), 1, 3 * s)
    for i in range(4): circ(cx, x + b + (-4 if i % 2 else 4) * s, y - h + i * 5 * s, 4.2 * s, (.95, .77, .28), 1, (.70, .50, .12), 1)
def corn(cx, x, y, k, t, s=1.0):
    if k <= .02: return
    cx.save(); cx.translate(x, y); cx.scale(s * k, s * k); cx.rotate(.03 * math.sin(t * 1.2 + x)); line(cx, [(0, 0), (0, -104)], (.30, .56, .22), 1, 7)
    for sg, yy in ((-1, -20), (1, -36), (-1, -62), (1, -80)): cx.new_path(); cx.move_to(0, yy); cx.curve_to(sg * 20, yy - 34, sg * 38, yy - 22, sg * 44, yy + 4); cx.curve_to(sg * 28, yy - 12, sg * 14, yy - 8, 0, yy); cx.close_path(); fillp(cx, (.40, .68, .28), 1, INK, 1.6)
    cx.save(); cx.translate(11, -56); cx.rotate(.25); cx.scale(1, 2.1); circ(cx, 0, 0, 10, (1.0, .82, .22), 1); cx.restore(); cx.new_path(); cx.move_to(2, -36); cx.curve_to(20, -36, 22, -52, 20, -58); cx.curve_to(12, -50, 4, -48, 2, -36); fillp(cx, (.40, .68, .28), 1, INK, 1.4)
    for i in (-1, 0, 1): line(cx, [(0, -104), (i * 9, -122)], (.86, .70, .30), 1, 3)
    cx.restore()
def grapes(cx, s=1.0, col=(.46, .18, .52), n=4):
    cx.save(); cx.scale(s, s); cx.new_path(); cx.move_to(0, -26); cx.curve_to(-34, -52, -40, -20, -20, -12); cx.curve_to(-6, -8, 6, -8, 20, -12); cx.curve_to(40, -20, 34, -52, 0, -26); cx.close_path(); fillp(cx, (.36, .62, .26), 1, INK, 2); line(cx, [(0, -20), (4, -46)], WOOD, 1, 4)
    for r in range(n):
        for i in range(n - r): circ(cx, (i - (n - r - 1) / 2) * 15, -6 + r * 13, 8.6, mix(col, WHITE, .10 * ((i + r) % 2)), 1, INK, 1.4); circ(cx, (i - (n - r - 1) / 2) * 15 - 2.5, -9 + r * 13, 2.2, WHITE, .6)
    cx.restore()
def vine(cx, x, y, k, t, s=1.0, col=(.46, .18, .52), leaf=(.36, .62, .26), fruit=1.0):
    if k <= .02: return
    cx.save(); cx.translate(x, y); cx.scale(s * back(k), s * back(k)); rect(cx, -5, -96, 9, 96, WOOD, 1, INK, 2); cx.new_path(); cx.move_to(0, 0); cx.curve_to(-14, -30, 14, -50, 0, -80); cx.set_source_rgb(.36, .24, .14); cx.set_line_width(7); cx.stroke()
    for i, (dx, dy, r) in enumerate(((-34, -84, 21), (-10, -98, 24), (20, -94, 23), (42, -80, 19), (4, -76, 22))): circ(cx, dx + 1.5 * math.sin(t + i), dy, r, mix(leaf, WHITE, .08 * (i % 3)), 1, INK, 1.6)
    for dx in (-26, 24):
        cx.save(); cx.translate(dx, -52); cx.scale(.62 * max(.02, fruit), .62 * max(.02, fruit)); grapes(cx, 1, col); cx.restore()
    cx.restore()
def bottle(cx):
    cx.new_path(); cx.move_to(-22, 60); cx.line_to(-22, -8); cx.curve_to(-22, -28, -9, -26, -9, -46); cx.line_to(-9, -70); cx.line_to(9, -70); cx.line_to(9, -46); cx.curve_to(9, -26, 22, -28, 22, -8); cx.line_to(22, 60); cx.close_path(); fillp(cx, (.20, .34, .22), 1, INK, 3); rect(cx, -11, -78, 22, 24, FR, 1, INK, 2, 3); rect(cx, -20, 4, 40, 38, (.98, .94, .82), 1, INK, 1.8); cx.save(); cx.translate(0, 21); grapes(cx, .36); cx.restore()
def medal(cx, n, col=GOLD):
    poly(cx, [(-20, -58), (-2, -58), (10, -20), (-8, -20)], FB, 1, INK, 2); poly(cx, [(20, -58), (2, -58), (-10, -20), (8, -20)], FR, 1, INK, 2); circ(cx, 0, 6, 34, col, 1, INK, 3); circ(cx, 0, 6, 26, mix(col, WHITE, .35)); text(cx, str(n), 0, 20, 38, INK, 1, "c")
SILV = (.78, .80, .85)
def cow(cx, t=0.0, step=0.0, col=(.97, .96, .93), sp=(.42, .26, .18)):
    """крава, гледа надясно; (0,0) = земята"""
    sw = 7 * math.sin(step * 5)
    for x, a in ((-52, sw), (-36, -sw), (40, -sw), (56, sw)): poly(cx, [(x - 8, -46), (x + 8, -46), (x + 6 + a, 0), (x - 6 + a, 0)], mix(col, INK, .08), 1, INK, 2); rect(cx, x - 7 + a, -8, 14, 8, INK)
    cx.new_path(); cx.arc(-14, -38, 13, 0, math.pi); cx.close_path(); fillp(cx, (.96, .70, .70), 1, INK, 2)
    tw = 6 * math.sin(t * 2.2); cx.new_path(); cx.move_to(-72, -92); cx.curve_to(-92, -84, -90 + tw, -56, -86 + tw, -40); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); circ(cx, -86 + tw, -36, 6, sp, 1, INK, 1.5)
    cx.new_path(); rrect(cx, -76, -102, 146, 66, 26); fillp(cx, col, 1, INK, 3); cx.save(); cx.new_path(); rrect(cx, -74, -100, 142, 62, 25); cx.clip()
    for x, y, a, b in ((-48, -92, 28, 20), (8, -60, 25, 17), (50, -98, 21, 18)): cx.save(); cx.translate(x, y); cx.scale(a, b); cx.new_path(); cx.arc(0, 0, 1, 0, TAU); cx.restore(); cx.set_source_rgb(*sp); cx.fill()
    cx.restore(); g = 3 * math.sin(t * 1.1); cx.save(); cx.translate(82, -98 + g)
    for sg in (-1, 1): line(cx, [(sg * 12, -24), (sg * 19, -38)], (.90, .85, .70), 1, 6); cx.save(); cx.translate(sg * 26, -14); cx.rotate(sg * .35); cx.scale(1, .5); circ(cx, 0, 0, 13, sp, 1, INK, 2.5); cx.restore()
    cx.new_path(); rrect(cx, -20, -28, 40, 50, 16); fillp(cx, col, 1, INK, 2.8); cx.new_path(); rrect(cx, -21, 4, 42, 24, 12); fillp(cx, (.98, .78, .74), 1, INK, 2.5)
    for sg in (-1, 1): circ(cx, sg * 9, -10, 4, INK); circ(cx, sg * 8, 15, 2.6, INK)
    cx.restore()
def cheese(cx, kind=0):
    if kind == 0:
        poly(cx, [(-58, 0), (44, -40), (60, -8), (60, 26), (-58, 26)], (.98, .82, .34), 1, INK, 3); line(cx, [(-58, 0), (60, -8)], INK, 1, 2.5)
        for x, y, r in ((-24, 14, 6), (14, 10, 8), (42, 14, 5), (26, -20, 5)): circ(cx, x, y, r, (.88, .66, .20), 1, INK, 1.5)
    else:
        rect(cx, -52, -4, 104, 28, (.97, .94, .86), 1, INK, 3, 8); cx.save(); cx.translate(0, -4); cx.scale(1, .34); circ(cx, 0, 0, 52, (.99, .97, .91), 1, INK, 3); poly(cx, [(0, 0), (58, 18), (36, 58)], (.96, .84, .52), 1, INK, 2.5); cx.restore()

# ---------- планините от прозореца ----------
def massifv(cx):
    for x, h, w in ((-120, 108, 130), (0, 138, 150), (118, 98, 130)): cx.new_path(); cx.move_to(x - w, 0); cx.curve_to(x - w * .5, -h * .4, x - w * .32, -h, x - 18, -h); cx.curve_to(x - 8, -h + 13, x + 8, -h + 13, x + 18, -h); cx.curve_to(x + w * .32, -h, x + w * .5, -h * .4, x + w, 0); cx.close_path(); fillp(cx, (.50, .64, .38), 1, INK, 2.5)
def alpsv(cx):
    for pts, c in (([(-190, 0), (-118, -170), (-84, -130), (-30, -214), (40, 0)], (.56, .60, .72)), ([(-110, 0), (-8, -250), (26, -300), (60, -262), (96, -222), (190, 0)], (.46, .50, .64))): poly(cx, pts, c, 1, INK, 3)
    poly(cx, [(-46, -160), (-8, -250), (26, -300), (60, -262), (96, -222), (118, -170), (92, -188), (70, -160), (44, -190), (20, -158), (-6, -186), (-24, -152)], WHITE, 1, INK, 2); poly(cx, [(-138, -122), (-118, -170), (-84, -130), (-98, -112), (-116, -130)], WHITE, 1, INK, 2)
def pyrv(cx):
    poly(cx, [(-190, 0), (-150, -96), (-118, -76), (-74, -156), (-34, -98), (10, -148), (56, -84), (92, -112), (150, 0)], (.60, .50, .46), 1, INK, 3)
    for a in ([(-90, -126), (-74, -156), (-54, -127), (-72, -120)], [(-8, -127), (10, -148), (26, -126), (8, -120)]): poly(cx, a, WHITE, 1, INK, 2)

# ---------- морето ----------
def olive_tree(cx, t, s=1.0, k=1):
    cx.save(); cx.scale(s, s); cx.new_path(); cx.move_to(-16, 0); cx.curve_to(-4, -40, -22, -62, -30, -92); cx.line_to(-14, -96); cx.curve_to(-4, -76, 2, -72, 8, -100); cx.line_to(24, -96); cx.curve_to(16, -62, 14, -36, 20, 0); cx.close_path(); fillp(cx, (.52, .42, .32), 1, INK, 2.5)
    for i, (x, y, r) in enumerate(((-52, -112, 34), (-18, -140, 42), (28, -136, 40), (56, -106, 32), (4, -108, 36))): circ(cx, x + 1.6 * math.sin(t * 1.1 + i), y, r, mix((.52, .62, .42), WHITE, .07 * (i % 3)), 1, INK, 2)
    r = random.Random(3)
    for i in range(16): cx.save(); cx.translate(-70 + r.random() * 142, -168 + r.random() * 78); cx.scale(.72, 1); circ(cx, 0, 0, 6.5, (.30, .24, .36) if i % 3 else (.52, .60, .20), k, INK, 1.4); cx.restore()
    cx.restore()
def cargo(cx, n=7, s=1.0):
    cx.save(); cx.scale(s, s); poly(cx, [(-150, -26), (160, -26), (132, 14), (-136, 14)], (.62, .16, .16), 1, INK, 3); rect(cx, -140, -84, 46, 58, WHITE, 1, INK, 2.5, 4)
    for i in range(3): rect(cx, -134 + i * 13, -76, 9, 10, GLASS, 1, INK, 1.4)
    rect(cx, -128, -108, 16, 26, FB, 1, INK, 2); C = [ACCENT, (.25, .50, .78), (.40, .66, .40), GOLD, (.62, .30, .55)]
    for i in range(n): rect(cx, -84 + (i % 5) * 44, -46 - 20 * (i // 5), 42, 20, C[(i * 2 + i // 5) % 5], 1, INK, 2)
    cx.restore()
def marseille(cx, y):
    """стъпаловиден град над пристанището и църква на хълма"""
    cx.new_path(); cx.move_to(-20, y); cx.curve_to(60, y - 120, 190, y - 196, 300, y - 190); cx.curve_to(420, y - 184, 520, y - 90, 640, y - 60); cx.line_to(640, y); cx.close_path(); fillp(cx, (.80, .74, .54), 1, INK, 2.5)
    rect(cx, 262, y - 236, 74, 48, (.96, .92, .84), 1, INK, 2.5); rect(cx, 276, y - 298, 30, 66, (.96, .92, .84), 1, INK, 2.5)
    for i in range(4): rect(cx, 276, y - 298 + i * 16, 30, 7, (.62, .50, .44))
    poly(cx, [(276, y - 298), (291, y - 322), (306, y - 298)], GOLD, 1, INK, 2); r = random.Random(12)
    for row in range(4):
        for i in range(15 - row * 2):
            x = 14 + row * 44 + i * 40 + r.random() * 8; yy = y - 4 - row * 40 + abs(x - 300) * .10 * (row > 0); h = 36 + r.random() * 10; rect(cx, x, yy - h, 36, h, [(.98, .90, .74), (.96, .78, .60), (.99, .95, .86), (.92, .70, .54)][r.randint(0, 3)], 1, INK, 1.8); poly(cx, [(x - 3, yy - h), (x + 18, yy - h - 12), (x + 39, yy - h)], BRICK, 1, INK, 1.8); rect(cx, x + 7, yy - h + 9, 8, 12, (.35, .50, .62), 1, INK, 1); rect(cx, x + 21, yy - h + 9, 8, 12, (.35, .50, .62), 1, INK, 1)

# ---------- самолетът ----------
def plane(cx, j=1.0, t=0.0):
    """пътнически самолет, гледа надясно; j = 0..1 колко са се събрали частите"""
    e = 1 - ease(j); B = (.96, .97, .99)
    cx.save(); cx.translate(-150 * e, -120 * e); poly(cx, [(-214, -16), (-262, -104), (-222, -104), (-150, -20)], FB, 1, INK, 3); cx.restore()                                       # опашка
    cx.save(); cx.translate(-90 * e, 0); cx.new_path(); cx.move_to(-70, -26); cx.line_to(-196, -24); cx.curve_to(-246, -20, -250, -4, -232, 4); cx.line_to(-70, 32); cx.close_path(); fillp(cx, B, 1, INK, 3); [circ(cx, -184 + i * 25, -8, 6, GLASS, 1, INK, 1.6) for i in range(5)]; cx.restore()
    rect(cx, -72, -27, 172, 59, B, 1, INK, 3); [circ(cx, -58 + i * 25, -8, 6, GLASS, 1, INK, 1.6) for i in range(7)]
    cx.save(); cx.translate(110 * e, 0); cx.new_path(); cx.move_to(98, -27); cx.line_to(150, -26); cx.curve_to(196, -22, 218, -2, 214, 10); cx.curve_to(208, 26, 170, 32, 98, 32); cx.close_path(); fillp(cx, B, 1, INK, 3); poly(cx, [(160, -18), (184, -14), (196, -2), (164, -2)], (.20, .30, .46), 1, INK, 2); circ(cx, 118, -8, 6, GLASS, 1, INK, 1.6); cx.restore()
    if j > .98: rect(cx, -218, 10, 420, 5, FB)
    cx.save(); cx.translate(0, 150 * e); poly(cx, [(-10, 8), (58, 8), (-46, 92), (-84, 92)], (.80, .84, .90), 1, INK, 3); rect(cx, -16, 40, 66, 30, (.34, .40, .54), 1, INK, 2.5, 14); rect(cx, 38, 42, 13, 26, GLASS, 1, INK, 2, 6); cx.restore()
def perfume(cx):
    rect(cx, -30, -36, 60, 66, (.98, .78, .82), 1, INK, 3, 10); rect(cx, -30, -4, 60, 34, (.94, .56, .66), 1, INK, 2, 8); rect(cx, -11, -54, 22, 18, GOLD, 1, INK, 2.5, 3); rect(cx, -16, -70, 32, 18, (.30, .24, .36), 1, INK, 2.5, 5); cx.save(); cx.translate(0, 6); cx.scale(.5, .5); [circ(cx, 15 * math.cos(i * TAU / 5), 15 * math.sin(i * TAU / 5), 11, WHITE, .9) for i in range(5)]; circ(cx, 0, 0, 8, GOLD); cx.restore()
def lipstick(cx):
    rect(cx, -15, -2, 30, 34, (.22, .20, .30), 1, INK, 2.5, 4); rect(cx, -12, -20, 24, 20, GOLD, 1, INK, 2.5); poly(cx, [(-9, -20), (-9, -46), (2, -58), (9, -50), (9, -20)], FR, 1, INK, 2.5); rect(cx, 24, 4, 50, 28, (.98, .90, .84), 1, INK, 2.5, 6); rect(cx, 22, -7, 54, 14, (.55, .72, .82), 1, INK, 2.5, 5)
def pills(cx):
    rect(cx, -40, -50, 54, 76, ACCENT, 1, INK, 3, 9); rect(cx, -44, -66, 62, 20, WHITE, 1, INK, 3, 5); rect(cx, -40, -32, 54, 36, WHITE, 1, INK, 2); rect(cx, -17, -30, 8, 32, FR); rect(cx, -29, -18, 32, 8, FR); cx.save(); cx.translate(40, 12); cx.rotate(-.5); rect(cx, -26, -11, 52, 22, WHITE, 1, INK, 2.5, 11); rect(cx, -26, -11, 26, 22, (.30, .55, .88), 1, INK, 2.5, 9); cx.restore()

# ---------- ядрена централа ----------
def tower(cx, t, s=1.0, k=1.0):
    cx.save(); cx.scale(s, s)
    for i in range(7): f = (t * .13 + i / 7) % 1; circ(cx, 26 * math.sin(i * 2.4) + 60 * f, -262 - 120 * f, 26 + 38 * f, WHITE, .75 * k * (1 - f) * min(1, f * 7))
    cx.new_path(); cx.move_to(-92, 0); cx.curve_to(-60, -90, -50, -150, -64, -246); cx.line_to(64, -246); cx.curve_to(50, -150, 60, -90, 92, 0); cx.close_path(); fillp(cx, (.86, .86, .87), 1, INK, 3); cx.save(); cx.translate(0, -246); cx.scale(1, .16); circ(cx, 0, 0, 64, (.62, .64, .68), 1, INK, 3); cx.restore()
    for i in range(5): line(cx, [(-74 + i * 37, -6), (-66 + i * 33, -30)], STEEL, .7, 3)
    cx.restore()
def reactor(cx):
    rect(cx, -56, -86, 112, 86, (.93, .93, .94), 1, INK, 3); cx.new_path(); cx.arc(0, -86, 56, math.pi, TAU); cx.close_path(); fillp(cx, (.96, .96, .97), 1, INK, 3); rect(cx, 56, -52, 118, 52, (.80, .84, .90), 1, INK, 3); [rect(cx, 68 + i * 25, -40, 16, 18, GLASS, 1, INK, 1.5) for i in range(4)]; cx.save(); cx.translate(0, -78); atom(cx, 0, .55); cx.restore()
def atom(cx, a=0.0, s=1.0, col=VIOLET):
    cx.save(); cx.scale(s, s)
    for i in range(3):
        cx.save(); cx.rotate(i * math.pi / 3); cx.save(); cx.scale(1, .36); cx.new_path(); cx.arc(0, 0, 48, 0, TAU); cx.restore(); cx.set_source_rgb(*col); cx.set_line_width(4.5); cx.stroke(); b = a * 2 + i * 2; circ(cx, 48 * math.cos(b), 17 * math.sin(b), 6, ACCENT, 1, INK, 1.5); cx.restore()
    circ(cx, 0, 0, 11, FR, 1, INK, 2); cx.restore()
def pylon(cx, h=210):
    line(cx, [(-30, 0), (-7, -h), (7, -h), (30, 0)], STEEL, 1, 5)
    for i in range(4): y0, y1 = -h * i / 4, -h * (i + 1) / 4; a, b = 30 - 23 * i / 4, 30 - 23 * (i + 1) / 4; line(cx, [(-a, y0), (b, y1)], STEEL, 1, 3); line(cx, [(a, y0), (-b, y1)], STEEL, 1, 3)
    for y, w in ((-h * .95, 44), (-h * .76, 34)): line(cx, [(-w, y), (w, y)], STEEL, 1, 5); [circ(cx, x, y + 8, 5, FR, 1, INK, 1.4) for x in (-w, w)]
def bolt(cx, s=1.0): poly(cx, [(6 * s, -34 * s), (-18 * s, 4 * s), (-2 * s, 4 * s), (-8 * s, 34 * s), (18 * s, -8 * s), (2 * s, -8 * s)], ENERGY, 1, INK, 2.5)
def tourist(cx, x, y, s, i, k, t, walk=0.0):
    if k <= 0: return
    ST = [dict(hair=(.45, .25, .12), shirt=(.95, .60, .25), pants=(.3, .35, .5), kind="lady"), dict(hair=(.2, .15, .1), shirt=(.30, .62, .60), pants=(.36, .25, .16), kind="boy"), dict(hair=(.8, .8, .8), shirt=(.45, .55, .80), pants=(.3, .25, .2), kind="grandpa"), dict(hair=(.75, .55, .25), shirt=(.85, .35, .45), pants=(.3, .3, .3), kind="boy2")]
    art.person(cx, x, y - 5 * abs(math.sin(walk * 6 + i)), s, k, ST[i % 4], "smile", arms={"r": dict(hand=(62, -205))} if i % 3 == 0 else None); cx.save(); cx.translate(x - 44 * s, y); cx.scale(s, s); rect(cx, -22, -62, 44, 56, [ACCENT, FB, OK, VIOLET][i % 4], k, INK, 2.5, 7); line(cx, [(-9, -62), (-9, -78), (9, -78), (9, -62)], INK, k, 4); cx.restore()

# ---------- Франция ↔ Южна Америка ----------
GUI = FULL.intersection(sbox(-55, 1, -51, 7)); BRA = _P("Brazil"); BORDER = GUI.boundary.intersection(BRA.buffer(.03)); BORDER = linemerge(BORDER) if BORDER.geom_type != "LineString" else BORDER
def _worldrings():
    out = []
    for n in geo.COUNTRIES:
        if n in ("France", "Antarctica"): continue
        try: g = _P(n).intersection(sbox(-95, -45, 45, 72)).simplify(.12)
        except Exception: continue
        if not g.is_empty: out += [np.array(r) for r in rings(g) if len(r) > 3]
    return out
_W = {}
def wproj(lon0, lat0, scale, X, Y):
    l0, p0 = math.radians(lon0), math.radians(lat0)
    def P(a):
        a = np.radians(np.asarray(a, float).reshape(-1, 2)); l, p = a[:, 0] - l0, a[:, 1]; c = math.sin(p0) * np.sin(p) + math.cos(p0) * np.cos(p) * np.cos(l); k = np.sqrt(2 / np.maximum(.2, 1 + c)); return np.c_[X + scale * k * np.cos(p) * np.sin(l), Y - scale * k * (math.cos(p0) * np.sin(p) - math.sin(p0) * np.cos(p) * np.cos(l))]
    return P
def atlantic(cx, z, bk=0.0, t=0.0, flash=0.0):
    """z 0 = Франция, 1 = Френска Гвиана; по средата камерата е най-далеч"""
    if not _W: _W["w"] = _worldrings(); _W["f"] = [np.array(r) for r in rings(METRO.simplify(.04))]; _W["g"] = [np.array(r) for r in rings(GUI)]; _W["b"] = [np.array(g.coords) for g in (BORDER.geoms if hasattr(BORDER, "geoms") else [BORDER]) if g.length > .15]
    e = ease(z); lon, lat = lerp(2.6, -53.2, e), lerp(46.5, 3.3, e); far = math.log(520); s0, s1 = math.log(2350), math.log(4700); u = math.sin(math.pi * e) ** .8 if 0 < e < 1 else 0; sc = math.exp(lerp(lerp(s0, s1, e), far, u)); P = wproj(lon, lat, sc, 330, 412)
    cx.save(); cx.new_path(); rrect(cx, MX, MY, MW, MH, 22); cx.clip(); cx.set_source_rgb(*SEA); cx.paint()
    def dr(rs, col, out, lw):
        for r in rs:
            q = P(r)
            if q[:, 0].max() < 0 or q[:, 0].min() > 660 or q[:, 1].max() < 100 or q[:, 1].min() > 720: continue
            cx.new_path(); [cx.line_to(a, b) for a, b in q]; cx.close_path(); cx.set_source_rgb(*col); cx.fill_preserve(); cx.set_source_rgb(*out); cx.set_line_width(lw); cx.stroke()
    dr(_W["w"], LANDG, WHITE, 1.4); dr(_W["f"], FRC, OK, 3); dr(_W["g"], mix(FRC, GREEN, .5 + .3 * flash), OK, 3 + 2 * flash)
    for b in _W["b"]:
        if bk > 0: q = [tuple(a) for a in P(b)]; q = part(q, bk); line(cx, q, WHITE, 1, 15); line(cx, q, FR, 1, 9)
    cx.restore(); cx.new_path(); rrect(cx, MX, MY, MW, MH, 22); cx.set_source_rgb(*INK); cx.set_line_width(3); cx.stroke(); return P
_BZ = None
def brazil(cx):
    """силует, центриран в (0,0)"""
    global _BZ
    if _BZ is None: P = wproj(-53, -14, 285, 0, 0); _BZ = [P(r) for r in rings(BRA.simplify(.15)) if len(r) > 30]
    for q in _BZ: cx.new_path(); [cx.line_to(a, b) for a, b in q]; cx.close_path(); cx.set_source_rgb(.98, .82, .30); cx.fill_preserve(); cx.set_source_rgb(*OK); cx.set_line_width(4); cx.stroke()
def jungle(cx, t):
    vgrad(cx, 0, 330, (.66, .84, .80), (.90, .96, .86), 0, WW); r = random.Random(2)
    for i in range(26): x = r.random() * WW; y = 210 + r.random() * 70; circ(cx, x, y, 44 + 26 * r.random(), mix((.16, .44, .24), (.34, .60, .30), r.random()), 1, INK, 1.6)
    rect(cx, 0, 270, WW, 310, (.24, .50, .26)); poly(cx, [(262, 262), (322, 262), (470, WH), (120, WH)], (.62, .50, .32), 1, INK, 2.5)
    for i in range(9): f = ((t * .10 + i / 9) % 1); y = 262 + 316 * f * f; w = 14 + 60 * f; x = 292 + 60 * math.sin(i * 2.1) * f; line(cx, [(x - w / 2, y), (x + w / 2, y)], (.80, .70, .50), .8, 2 + 3 * f)
    for x, y, s in ((60, 470, 1.25), (156, 372, .8), (548, 480, 1.3), (440, 366, .85)):
        cx.save(); cx.translate(x, y); cx.scale(s, s); cx.new_path(); cx.move_to(-9, 60); cx.curve_to(-2, 0, -10, -60, 0, -128); cx.line_to(9, -128); cx.curve_to(4, -60, 12, 0, 13, 60); cx.close_path(); fillp(cx, WOOD, 1, INK, 2.5)
        for j in range(7): a = -math.pi * (.02 + j / 6 * .96) + .05 * math.sin(t * 1.3 + j); ex, ey = 86 * math.cos(a), -128 + 66 * math.sin(a) + 26; cx.new_path(); cx.move_to(4, -128); cx.curve_to(ex * .4, -128 + (ey + 128) * .9 - 26, ex * .8, ey - 26, ex, ey); cx.curve_to(ex * .7, ey - 8, ex * .4, -120 + (ey + 128) * .7, 4, -128); cx.close_path(); fillp(cx, mix((.18, .50, .22), (.40, .70, .30), j / 7), 1, INK, 1.8)
        cx.restore()
