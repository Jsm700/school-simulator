# Рисунки за „Войни за национално обединение“: една карта-основа (контурите от 7-istoria-natsionalen-vapros) с области, които сменят собственика си; самолети, крепост, бежанци.
# Границите са схема. „Спорната зона“ е по договора от 1912 г.: на северозапад от линията Крива паланка – Охрид (Скопие, Куманово, Тетово, Дебър).
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__))
for _p in ("7-istoria-nezavisimost", "7-istoria-saedinenie", "7-istoria-natsionalen-vapros", "7-fizika-tok", "7-fizika-svetlina", "7-bel-uslovno"): sys.path.append(os.path.join(_D, "..", _p))
from tarnovo import *
from europe import EG, U, TRANSYL, VOJV
import bgmap as bm
import geo
from shapely.geometry import Polygon
from shapely.ops import unary_union
from tok import sign
from light import tick
BGG, LIB, ALLY = (.40, .70, .42), (.62, .84, .50), (.88, .88, .58)
OTT, SRC, GRC, ROC, MNC, ALC = (.93, .62, .52), (.70, .72, .90), (.58, .80, .92), (.96, .85, .52), (.80, .68, .84), (.86, .82, .74)
SEA, GRAY = bm.SEA, bm.GRAYL

MK, GRE, TRK = EG["Macedonia"], EG["Greece"], EG["Turkey"]
_z = Polygon([(22.38, 42.33), (20.72, 41.16), (20.2, 41.1), (20.2, 42.6), (22.38, 42.7)]); _e = Polygon([(22.05, 42.6), (22.05, 41.75), (22.3, 41.45), (22.35, 41.0), (23.3, 41.0), (23.3, 42.6)])
SANDJ = U("Serbia", "Montenegro").intersection(Polygon([(18.95, 43.35), (19.6, 43.6), (20.25, 43.3), (20.85, 43.05), (20.6, 42.7), (19.9, 42.7), (19.3, 43.0)]))
_mg = bm.MACG.intersection(GRE); _me = Polygon([(23.45, 41.6), (23.45, 41.05), (23.85, 40.75), (24.1, 40.6), (25.2, 40.6), (25.2, 41.8)])
_sd = EG["Bulgaria"].intersection(Polygon([(26.6, 44.05), (26.6, 44.5), (29.2, 44.5), (29.2, 43.28), (28.05, 43.34)]))      # линията Тутракан – Екрене
A = {"SDOB": _sd, "ZP12": bm.ZP12, "ZP3": bm.ZP3, "BG0": bm.BG1885.difference(_sd).difference(bm.ZP12), "PIR": bm.PIRIN.difference(bm.BG1885), "WTG": bm.WTALL.intersection(GRE), "ETH": bm.ETHR_TR}
A["WTB"] = EG["Bulgaria"].difference(unary_union([A["BG0"], A["SDOB"], A["PIR"]]))
A["MVD"] = MK.intersection(_z); A["MVE"] = MK.intersection(_e).difference(A["MVD"]).difference(A["ZP3"]); A["MVC"] = MK.difference(unary_union([A["MVD"], A["MVE"], A["ZP3"]]))
A["MGE"] = _mg.intersection(_me).difference(A["WTG"]); A["MGW"] = _mg.difference(A["MGE"]).difference(A["WTG"])
A["EPI"] = GRE.intersection(Polygon([(19.9, 39.0), (20.95, 39.05), (21.1, 39.5), (21.2, 39.8), (21.0, 40.1), (21.0, 40.6), (19.9, 40.3)])).difference(A["MGW"])
def _main(g): return max(g.geoms, key=lambda q: q.area) if hasattr(g, "geoms") else g
for _k in ("WTG", "MGE"): _m = _main(A[_k]); A["EPI"] = A["EPI"].union(A[_k].difference(_m)); A[_k] = _m      # островите (Тасос, Самотраки) не са български
A["KOS"] = EG["Kosovo"].union(SANDJ); A["ALB"] = EG["Albania"]; A["TR"] = TRK.difference(A["ETH"]); A["GR0"] = GRE.difference(unary_union([A[k] for k in ("MGE", "MGW", "WTG", "EPI")]))
A["SR0"] = EG["Serbia"].difference(VOJV).difference(SANDJ).difference(A["ZP12"]); A["MN0"] = EG["Montenegro"].difference(SANDJ); A["RO0"] = EG["Romania"].difference(TRANSYL)
_b = dict(BG0=BGG, SDOB=BGG, ZP12=BGG, TR=OTT, GR0=GRC, SR0=SRC, MN0=MNC, RO0=ROC)
for _k in ("WTB", "PIR"): _m = _main(A[_k]); A["BG0"] = A["BG0"].union(A[_k].difference(_m)); A[_k] = _m
_wide = ("ZP3", "PIR", "WTB", "WTG", "ETH", "MVE", "MVD", "MVC", "MGE", "MGW", "KOS", "EPI")
S12 = {**_b, **{k: OTT for k in _wide}, "ALB": OTT}                                                  # 1912: преди войните
LON = {**S12, **{k: ALLY for k in _wide}, "ALB": ALC}                                               # май 1913: взето от съюзниците, още неразделено
O1 = {**LON, **{k: LIB for k in ("ZP3", "PIR", "WTB", "WTG", "ETH", "MVE", "MGE")}}                  # какво държи българската армия
O2 = {**O1, "MVD": SRC, "MVC": SRC, "KOS": SRC}; OCC = {**O2, "MGW": GRC, "EPI": GRC}
J13 = {**OCC, **{k: BGG for k in ("ZP3", "PIR", "WTB", "WTG")}, "ETH": OTT, "SDOB": ROC, "MVE": SRC, "MGE": GRC}   # след Букурещ и Цариград, 1913
N19 = {**J13, "ZP3": SRC, "ZP12": SRC, "WTG": GRC}                                                # след Ньой
P = bm.P
def _g(v, pr=P):
    out = []
    for p in (v.geoms if hasattr(v, "geoms") else [v]):
        if p.is_empty or p.geom_type != "Polygon" or p.area < 2e-4: continue
        out += [[pr(x, y) for x, y in r.coords] for r in [p.exterior, *p.interiors]]
    return out
_C, _BASE = {}, None
def surf(st):
    """готов слой за дадено състояние: земите с един цвят са слети, вътрешни граници няма"""
    global _BASE
    k = id(st)
    if k in _C: return _C[k]
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); c.rectangle(0, 106, W, 614); c.clip(); c.set_source_rgb(*SEA); c.paint(); c.set_fill_rule(1)
    if _BASE is None: _BASE = [_g(v) for v in EG.values()]
    for p in _BASE: bm.path(c, p); c.set_source_rgb(*GRAY); c.fill_preserve(); c.set_line_width(1); c.stroke()
    by = {}
    for a, col in st.items(): by.setdefault(col, []).append(A[a].buffer(.02))
    for col, L in by.items(): bm.path(c, _g(unary_union(L))); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(2.2); c.stroke()
    text(c, "схема", 1262, 708, 16, MUTED, 1, "r"); _C[k] = sf; return sf
def bmap(cx, *seq):
    """seq = (състояние, k), …: следващото се прелива върху предишното"""
    for i, (st, k) in enumerate(seq):
        if k <= 0: continue
        cx.set_source_surface(surf(st), 0, 0); cx.paint() if i == 0 or k >= 1 else cx.paint_with_alpha(k)
def reg(keys): 
    k = "+".join(keys)
    if k not in _C: _C[k] = _g(unary_union([A[a].buffer(.02) for a in keys]))
    return _C[k]
def area(cx, keys, col, k, lw=4, fill=.0, d=None):
    if k <= 0: return
    cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); cx.set_fill_rule(1); bm.path(cx, reg(keys)); cx.set_source_rgba(*col, fill * k); cx.fill_preserve(); cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.set_line_join(1); cx.set_dash(d or []); cx.stroke(); cx.set_dash([]); cx.restore()
def hatch(cx, keys, k, col=BAD):
    """загубено: червена щриховка"""
    if k <= 0: return
    cx.push_group(); cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); cx.set_fill_rule(1); bm.path(cx, reg(keys)); cx.set_source_rgba(*col, .28); cx.fill_preserve(); cx.save(); cx.clip(); cx.set_source_rgb(*col); cx.set_line_width(4); cx.new_path()
    for i in range(-700, 1300, 17): cx.move_to(i, 720); cx.line_to(i + 614, 106)
    cx.stroke(); cx.restore(); bm.path(cx, reg(keys)); cx.set_source_rgb(*col); cx.set_line_width(3); cx.stroke(); cx.restore(); cx.pop_group_to_source(); cx.paint_with_alpha(k)
def name(cx, s, lon, lat, k, size=23, col=INK, dx=0, dy=0):
    if k <= 0: return
    x, y = P(lon, lat); x += dx; y += dy; w = text_w(cx, s, size); rect(cx, x - w / 2 - 8, y - size * .9, w + 16, size * 1.28, WHITE, .80 * k, r=7); text(cx, s, x, y, size, col, k, "c")
def city(cx, s, lon, lat, k, side="r", size=21):
    if k <= 0: return
    x, y = P(lon, lat); circ(cx, x, y, 7, INK, k, WHITE, 2.5); w = text_w(cx, s, size); tx = x + 14 if side == "r" else x - 14 - w; rect(cx, tx - 5, y - size * .8, w + 10, size * 1.2, WHITE, .85 * k, r=6); text(cx, s, tx, y + size * .28, size, INK, k)
def states(cx, k=1, ot=1, ro=1, mk=()):
    name(cx, "България", 25.0, 42.72, k); name(cx, "Сърбия", 21.15, 43.85, k); name(cx, "Гърция", 22.3, 39.75, k); name(cx, "Черна гора", 19.3, 42.75, k, 20, dx=50); name(cx, "Румъния", 25.4, 44.65, k * ro)
def arr(cx, a, b, k, col=BAD, lw=9, bend=0.0, geo_=True):
    """дебела стрелка; a, b = (дължина, ширина) или пиксели; bend = извивка"""
    if k <= .04: return
    p, q = (P(*a), P(*b)) if geo_ else (a, b); mx, my = (p[0] + q[0]) / 2 - (q[1] - p[1]) * bend, (p[1] + q[1]) / 2 + (q[0] - p[0]) * bend
    L = [((1 - u) ** 2 * p[0] + 2 * u * (1 - u) * mx + u * u * q[0], (1 - u) ** 2 * p[1] + 2 * u * (1 - u) * my + u * u * q[1]) for u in [k * i / 20 for i in range(21)]]; x, y = L[-1]; an = math.atan2(y - L[-4][1], x - L[-4][0]); h = 3 * lw
    for w_, c in ((lw + 5, WHITE), (lw, col)):
        line(cx, L[:-1], c, 1, w_); e = (w_ - lw) / 2; poly(cx, [(x + (h * .35 + e) * math.cos(an), y + (h * .35 + e) * math.sin(an)), (x - (h + e) * math.cos(an - .55), y - (h + e) * math.sin(an - .55)), (x - (h + e) * math.cos(an + .55), y - (h + e) * math.sin(an + .55))], c)
def burst(cx, x, y, r, k, col=(.98, .62, .12)):
    if k <= 0: return
    r *= back(k); L = [(x + (r if i % 2 else r * .55) * math.cos(i * TAU / 20), y + (r if i % 2 else r * .55) * math.sin(i * TAU / 20)) for i in range(20)]; poly(cx, L, col, min(1, 2 * k), INK, 3)
def card(cx, month, year, col=RED):
    """листче: месец и година"""
    rect(cx, -104, -70, 208, 140, WHITE, 1, INK, 3, 12); rect(cx, -104, -70, 208, 50, col, 1, INK, 3, 12); text(cx, month, 0, -36, 27, WHITE, 1, "c"); text(cx, year, 0, 44, 66, INK, 1, "c")
def panel(cx, k=1): rect(cx, 868, 122, 392, 574, WHITE, .93 * k, (.80, .78, .72), 3, 22)

# ---------- самолети ----------
def prop(cx, x, y, t, r=46):
    cx.save(); cx.translate(x, y); cx.scale(.16, 1); circ(cx, 0, 0, r, (.55, .60, .68), .45); cx.restore(); a = t * 23; line(cx, [(x, y - r * math.sin(a)), (x, y + r * math.sin(a))], WOOD, .9, 6); circ(cx, x, y, 6, INK)
def pilot(cx, x, y, goggles=True):
    rect(cx, x - 15, y + 8, 30, 26, (.42, .30, .20), 1, INK, 2, 8); circ(cx, x, y, 14, SKIN, 1, INK, 2); cx.new_path(); cx.arc(x, y - 1, 15, math.pi * .95, math.pi * 2.02); cx.close_path(); fillp(cx, (.42, .28, .16), 1, INK, 2); line(cx, [(x + 3, y), (x + 13, y)], INK, 1, 6)
def biplane(cx, t=0.0, fl="bg"):
    """биплан „Албатрос“, гледа надясно; двама души"""
    C_, E = (.93, .86, .68), (.62, .50, .32); poly(cx, [(-190, -6), (-150, -14), (80, -30), (118, -20), (122, 14), (90, 26), (-150, 8)], C_, 1, INK, 3); poly(cx, [(-196, -4), (-206, -52), (-170, -52), (-150, -12)], C_, 1, INK, 3); poly(cx, [(-212, -4), (-150, -10), (-146, 0), (-206, 6)], E, 1, INK, 2.5)
    [rect(cx, -200 + 9 * i, -50, 9, 34, c) for i, c in enumerate((WHITE, (0, .59, .43), (.84, .15, .12)))] if fl == "bg" else None
    pilot(cx, -10, -46); pilot(cx, 42, -50); rect(cx, -38, -32, 112, 12, C_, 1, INK, 2, 5); [line(cx, [(x, -112), (x - 6, 34)], E, 1, 6) for x in (-42, 12, 66)]; line(cx, [(-42, -110), (60, 34)], INK, .6, 2); line(cx, [(66, -110), (-48, 34)], INK, .6, 2)
    rect(cx, -78, -122, 178, 15, C_, 1, INK, 3, 7); rect(cx, -86, 28, 172, 14, C_, 1, INK, 3, 7); line(cx, [(-10, 42), (4, 72), (34, 42)], E, 1, 6); circ(cx, 4, 78, 19, (.20, .20, .24), 1, INK, 2); circ(cx, 4, 78, 9, (.75, .75, .78)); prop(cx, 126, -4, t)
def taube(cx, t=0.0):
    """моноплан с криле като на птица"""
    C_, E = (.95, .92, .82), (.62, .50, .32); poly(cx, [(-180, -4), (90, -22), (118, -14), (118, 12), (90, 20), (-150, 6)], C_, 1, INK, 3); poly(cx, [(-176, -4), (-226, -26), (-218, 2), (-226, 22), (-160, 6)], C_, 1, INK, 2.5); pilot(cx, 8, -42); rect(cx, -20, -28, 60, 10, C_, 1, INK, 2, 5)
    cx.new_path(); cx.move_to(74, -10); cx.curve_to(40, 26, -10, 60, -104, 78); cx.curve_to(-96, 58, -92, 44, -74, 30); cx.curve_to(-50, 14, -30, 0, -24, -10); cx.close_path(); fillp(cx, mix(C_, E, .18), 1, INK, 3); [line(cx, [(58 - 24 * i, 0 + 8 * i), (-10 - 20 * i, 22 + 10 * i)], E, .6, 2) for i in range(4)]
    line(cx, [(40, 14), (46, 60)], E, 1, 6); circ(cx, 46, 68, 17, (.20, .20, .24), 1, INK, 2); circ(cx, 46, 68, 8, (.75, .75, .78)); prop(cx, 124, 0, t)
def grenade(cx, x, y, a=0.0): cx.save(); cx.translate(x, y); cx.rotate(a); circ(cx, 0, 0, 11, (.24, .27, .25), 1, INK, 2.5); rect(cx, -4, -20, 8, 10, (.55, .57, .60), 1, INK, 2); cx.restore()
def puff(cx, x, y, k):
    if 0 < k < 1: [circ(cx, x + 40 * k * math.cos(i * 1.3), y - 24 * k - 16 * k * math.sin(i * 1.3), 9 + 24 * k, (.86, .82, .74), .9 * (1 - k)) for i in range(6)]
def station(cx):
    """железопътна гара; (0,0) = земята"""
    rect(cx, -150, -110, 300, 110, (.93, .84, .66), 1, INK, 3); poly(cx, [(-168, -110), (-120, -158), (120, -158), (168, -110)], (.70, .34, .26), 1, INK, 3); rect(cx, -46, -190, 92, 80, (.93, .84, .66), 1, INK, 3); poly(cx, [(-58, -190), (0, -228), (58, -190)], (.70, .34, .26), 1, INK, 3); circ(cx, 0, -160, 18, WHITE, 1, INK, 3); line(cx, [(0, -160), (0, -172)], INK, 1, 3); line(cx, [(0, -160), (9, -156)], INK, 1, 3)
    [rect(cx, x, -78, 26, 40, (.55, .72, .84), 1, INK, 2) for x in (-130, -90, 64, 104)]; rect(cx, -20, -78, 40, 78, (.45, .30, .20), 1, INK, 2.5)

# ---------- крепост, войници, бежанци ----------
def fortress(cx, t, fk):
    """Одрин: стени с кули, зад тях джамия с четири минарета; fk 0 → 1 = знамето се сменя"""
    S, D = (.80, .74, .62), (.62, .56, .46)
    for x in (-150, -84, 84, 150): rect(cx, x - 8, -330, 16, 200, (.90, .88, .82), 1, INK, 2.5); poly(cx, [(x - 10, -330), (x, -374), (x + 10, -330)], (.42, .50, .60), 1, INK, 2.5); rect(cx, x - 13, -286, 26, 8, D, 1, INK, 2)
    rect(cx, -70, -230, 140, 100, (.90, .88, .82), 1, INK, 3); cx.new_path(); cx.arc(0, -228, 66, math.pi, TAU); cx.close_path(); fillp(cx, (.42, .50, .60), 1, INK, 3)
    rect(cx, -330, -130, 660, 130, S, 1, INK, 3.5); [rect(cx, -326 + 44 * i, -152, 26, 24, S, 1, INK, 3) for i in range(15)]; r = random.Random(4); [rect(cx, -310 + 600 * r.random(), -112 + 90 * r.random(), 30, 12, D, .5, None, 0, 3) for _ in range(34)]
    for x in (-330, 330): rect(cx, x - 46, -190, 92, 190, mix(S, D, .25), 1, INK, 3.5); [rect(cx, x - 48 + 35 * i, -212, 24, 24, mix(S, D, .25), 1, INK, 3) for i in range(3)]; rect(cx, x - 8, -150, 16, 44, INK, 1, None, 0, 7)
    cx.new_path(); cx.arc(0, -60, 38, math.pi, TAU); cx.line_to(38, 0); cx.line_to(-38, 0); cx.close_path(); fillp(cx, (.40, .28, .18), 1, INK, 3.5)
    pv.flagpole(cx, 330, -330, -200, 1); y = -326 + 100 * (1 - abs(2 * fk - 1)) if 0 < fk < 1 else -326; pv.flag(cx, 333, y, 92, 56, "tr" if fk < .5 else "bg", 1, t)
def troops(cx, x, y, n, k, t, step=0.0, s=.62, gap=58, cheer=0.0):
    for i in range(n): pv.soldier(cx, x + gap * i, y + 14 * (i % 2), s, min(1, max(0, k * n - i)), step + i, cheer)
def refugee(cx, t):
    """каруца с покъщнина, волове и хора, вървят надясно; (0,0) = земята"""
    b = 2 * math.sin(t * 3)
    for dx in (44, 0): q = 120 + dx; rect(cx, q - 20, -92 + b, 130, 58, mix((.78, .62, .42), WHITE, .12 if dx else 0), 1, INK, 3, 24); circ(cx, q + 122, -88 + b, 25, (.78, .62, .42), 1, INK, 3); line(cx, [(q + 116, -110 + b), (q + 112, -132 + b), (q + 126, -142 + b)], (.95, .92, .84), 1, 6); circ(cx, q + 130, -92 + b, 3.5, INK); [line(cx, [(q + a, -36), (q + a + 9 * math.sin(t * 3 + a), 0)], (.62, .48, .32), 1, 11) for a in (0, 22, 82, 100)]
    line(cx, [(70, -52), (150, -58)], WOOD, 1, 8); rect(cx, -150, -84, 230, 36, WOOD, 1, INK, 3, 4); r = random.Random(2)
    for x, y, w, h, c in ((-140, -128, 80, 46, (.80, .66, .42)), (-66, -140, 62, 58, (.72, .28, .26)), (-2, -122, 70, 40, (.45, .55, .70)), (-104, -164, 66, 38, (.90, .86, .76))): rect(cx, x, y, w, h, c, 1, INK, 2.5, 12)
    for x in (-96, 34): circ(cx, x, -30, 32, (.42, .28, .16), 1, INK, 3); circ(cx, x, -30, 23, (.86, .78, .62)); [line(cx, [(x, -30), (x + 24 * math.cos(t * .9 + i * TAU / 8), -30 + 24 * math.sin(t * .9 + i * TAU / 8))], (.42, .28, .16), 1, 4) for i in range(8)]; circ(cx, x, -30, 6, INK)
STAMB = dict(hair=(.10, .08, .07), shirt=(.22, .20, .22), pants=(.20, .19, .22), kind="boy")
BORIS = dict(hair=(.22, .15, .10), shirt=(.24, .32, .28), pants=(.24, .30, .28), kind="boy")
def stamb(cx, x, y, s, k, arms=None, look=(0, 0), expr="neutral"):
    if k <= 0: return
    for i in range(7): b = math.pi * (1.02 + .96 * i / 6); circ(cx, x + s * 43 * math.cos(b), y + s * (-172 + 43 * math.sin(b)), 13 * s, STAMB["hair"], k)
    art.person(cx, x, y, s, k, STAMB, expr, arms=arms, look=look, legs=False)
    cx.save(); cx.translate(x, y); cx.scale(s, s); poly(cx, [(-13, -126), (13, -126), (0, -80)], WHITE, k); cx.new_path(); cx.move_to(-30, -156); cx.curve_to(-24, -148, -10, -152, 0, -160); cx.curve_to(10, -152, 24, -148, 30, -156); cx.curve_to(18, -166, 8, -168, 0, -164); cx.curve_to(-8, -168, -18, -166, -30, -156); cx.close_path(); fillp(cx, STAMB["hair"], k, INK, 1.5); cx.restore()
def coat(cx, x, y, s, k, col, hat, flip=False, arms=None):
    """войник от някоя от двете страни; hat: "spike" | "kepi" """
    if k <= 0: return
    art.person(cx, x, y, s, k, dict(hair=(.35, .24, .14), shirt=col, pants=mix(col, INK, .3), kind="boy"), "smile", arms=arms, look=(5, 0), flip=flip); cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s)
    if hat == "spike": cx.new_path(); cx.arc(0, -184, 45, math.pi, TAU); cx.close_path(); fillp(cx, (.22, .23, .26), k, INK, 2.5); rect(cx, -50, -188, 100, 9, GOLD, k, INK, 2, 4); poly(cx, [(-6, -228), (0, -258), (6, -228)], GOLD, k, INK, 2)
    else: rect(cx, -38, -222, 76, 36, col, k, INK, 2.5, 7); rect(cx, -38, -198, 76, 9, RED, k); line(cx, [(8, -188), (56, -181)], INK, k, 7)
    cx.restore()
