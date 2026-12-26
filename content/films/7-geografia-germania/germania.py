# Рисунки за „Германия“: карта с Рейн и 16-те провинции (границите: svg-maps, Victor Cazanave, CC BY 4.0), речен товарен кораб, профил от Алпите до морето,
# Дуисбург, мина и стоманолеярна → парк и музей, закрита писта върху насипище, износ и внос
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_D, "..", "7-geografia-frantsia"))
from frantsia import *
from frantsia import _P, _c
from provintsii import PROV
GK, GRD, GGO = (.13, .12, .13), (.84, .13, .16), (.98, .80, .18)
DEN = ["Denmark", "Poland", "Czechia", "Austria", "Switzerland", "France", "Luxembourg", "Belgium", "Netherlands"]
def ell(cx, x, y, a, b, col, k=1, out=None, lw=2.5):
    if k <= 0 or a <= .05 or b <= .05: return
    cx.new_path(); cx.save(); cx.translate(x, y); cx.scale(a, b); cx.arc(0, 0, 1, 0, TAU); cx.restore(); fillp(cx, col, k, out, lw)
def gflag(cx, x, y, w, h, t=0.0, k=1):
    if k <= 0: return
    wy = lambda u: .05 * w * math.sin(u * 5 - t * 3) * u; us = [j / 14 for j in range(15)]
    for i, c in enumerate((GK, GRD, GGO)): cx.new_path(); [cx.line_to(x + u * w, y + h * i / 3 + wy(u)) for u in us]; [cx.line_to(x + u * w, y + h * (i + 1) / 3 + wy(u)) for u in us[::-1]]; cx.close_path(); fillp(cx, c, k)
    cx.new_path(); [cx.line_to(x + u * w, y + wy(u)) for u in us]; [cx.line_to(x + u * w, y + h + wy(u)) for u in us[::-1]]; cx.close_path(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.2); cx.stroke()

# ---------- картата ----------
GCL = sbox(-3, 41, 28, 60); GER = _P("Germany"); NB = {}
for n in list(DEN) + ["Italy", "Slovenia", "Sweden", "Liechtenstein", "Croatia", "Hungary", "Slovakia", "United Kingdom", "Norway"]:
    if n in geo.COUNTRIES: NB[n] = _P(n).intersection(GCL)
P1 = geo.make_proj(10.0, 51.05, MX + MW / 2, MY + MH / 2 + 4, 3380)
def panel(cx): cx.new_path(); rrect(cx, MX, MY, MW, MH, 22); cx.set_source_rgb(*INK); cx.set_line_width(3); cx.stroke()
def gmap(cx, nb=0):
    """nb = 0..9 колко съседи са оцветени"""
    if "g" not in _c:
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); rrect(c, MX, MY, MW, MH, 22); c.clip(); c.set_source_rgb(*SEA); c.paint(); c.set_fill_rule(1)
        for g in NB.values(): pth(c, rings(g), P1); c.set_source_rgb(*LANDG); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(1.8); c.stroke()
        pth(c, rings(GER), P1); c.set_source_rgb(*FRC); c.fill_preserve(); c.set_source_rgb(*WHITE); c.set_line_width(3); c.stroke(); _c["g"] = sf
    cx.set_source_surface(_c["g"]); cx.paint()
    if nb > 0:
        cx.save(); cx.new_path(); rrect(cx, MX, MY, MW, MH, 22); cx.clip(); cx.set_fill_rule(1)
        for i, n in enumerate(DEN):
            k = max(0, min(1, nb - i))
            if k > 0: pth(cx, rings(NB[n]), P1); cx.set_source_rgba(.97, .83, .56, k); cx.fill_preserve(); cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(2); cx.stroke()
        cx.restore()
    panel(cx)
def gglow(cx, k):
    if k > 0: pth(cx, rings(GER), P1); cx.set_source_rgba(*GREEN, .40 * k); cx.fill_preserve(); cx.set_source_rgba(*OK, k); cx.set_line_width(5); cx.stroke()
RH = [P1(*p) for p in smooth([(8.75, 46.62), (9.35, 46.85), (9.52, 47.25), (9.35, 47.6), (8.7, 47.68), (8.1, 47.58), (7.6, 47.56), (7.58, 48.0), (7.82, 48.6), (8.25, 49.05), (8.45, 49.5), (8.3, 49.98), (7.75, 50.12), (7.6, 50.36), (7.0, 50.93), (6.76, 51.42), (6.2, 51.82), (5.6, 51.93), (4.8, 51.9), (4.1, 51.98), (3.6, 52.15)], 12)]
ELB = [P1(*p) for p in smooth([(15.55, 50.7), (15.0, 50.15), (14.4, 50.4), (14.15, 50.8), (13.73, 51.05), (12.8, 51.75), (11.75, 52.1), (11.95, 52.85), (11.0, 53.2), (10.0, 53.55), (9.3, 53.85), (8.7, 53.95), (8.1, 54.1)], 10)]
RUR = [P1(*p) for p in smooth([(8.4, 51.25), (7.9, 51.38), (7.45, 51.4), (7.05, 51.42), (6.74, 51.45)], 10)]
_rd = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(np.array(RH), axis=0).T))]); _rd = _rd / _rd[-1]
def rh(p): p = max(0, min(1, p)); return float(np.interp(p, _rd, [a[0] for a in RH])), float(np.interp(p, _rd, [a[1] for a in RH]))
def near(lon, lat): x, y = P1(lon, lat); return min((math.hypot(q[0] - x, q[1] - y), d) for q, d in zip(RH, _rd))[1]
BAS, KOB, KOL, DUI, SEAP = near(7.6, 47.56), near(7.6, 50.36), near(7.0, 50.93), near(6.76, 51.42), .985
def clipm(cx): cx.save(); cx.new_path(); rrect(cx, MX, MY, MW, MH, 22); cx.clip()
def rhine(cx, k=1, lw=7): clipm(cx); line(cx, part(RH, k), WHITE, .8, lw + 4); line(cx, part(RH, k), RIV, 1, lw); cx.restore()
def elbe(cx, k): 
    if k > 0: clipm(cx); line(cx, part(ELB, k), WHITE, .8, 10); line(cx, part(ELB, k), RIV, 1, 6); cx.restore()
def ruhr_(cx, k): line(cx, part(RUR, k), WHITE, .8, 9) if k > 0 else None; line(cx, part(RUR, k), (.05, .60, .72), 1, 5.5) if k > 0 else None
def flow(cx, pts, t, k=1, n=7):
    """капки, които текат по реката"""
    if k <= 0: return
    a = np.array(pts); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(a, axis=0).T))]); d = d / d[-1]
    for i in range(n): u = (t * .09 + i / n) % 1; circ(cx, float(np.interp(u, d, a[:, 0])), float(np.interp(u, d, a[:, 1])), 5.5, WHITE, k * min(1, 8 * u, 8 * (1 - u)), RIV, 2)
def marker(cx, p):
    """корабчето на картата и изминатият път"""
    pts = [rh(BAS + (p - BAS) * i / 40) for i in range(41)]
    if p > BAS: line(cx, pts, ACCENT, 1, 5)
    x, y = rh(p); cx.save(); cx.translate(x, y); circ(cx, 0, 0, 23, WHITE, 1, INK, 3); [rect(cx, -5 + i * 8, -6, 8, 8, CC[i], 1, INK, 1.2) for i in range(2)]; rect(cx, -14, -11, 8, 13, (.75, .86, .94), 1, INK, 1.5); poly(cx, [(-18, 2), (18, 2), (12, 11), (-14, 11)], (.16, .24, .38), 1, INK, 1.5); cx.restore()
def gdot(cx, lon, lat, s, k, dx=0, dy=-16, size=22, col=FR):
    if k <= 0: return
    x, y = P1(lon, lat); circ(cx, x, y, 8 * back(k), col, 1, WHITE, 3); mlabel(cx, s, x + dx, y + dy, k, INK, size)
GMT = {"alps": [(10.3, 47.35), (11.2, 47.3), (12.2, 47.4), (13.0, 47.45)], "sw": [(8.15, 48.0), (8.3, 48.55)], "th": [(10.55, 50.75), (11.1, 50.5)], "hz": [(10.6, 51.75)]}
def gmount(cx, key, k):
    al = key == "alps"
    for i, p in enumerate(GMT[key]): x, y = P1(*p); pop(cx, x, y + 14, ap(k, .18 * i, .45), mount, 1.05 if al else .72, al, (.58, .56, .60) if al else (.42, .62, .36))
def seenm(cx, n):
    """каквото вече е научено, остава на картата"""
    if n >= 1: [gmount(cx, k, 9) for k in GMT]
    if n >= 2: elbe(cx, 1)
    if n >= 3: ruhr_(cx, 1)
def view(cx, fn):
    """палубен прозорец вдясно: 600 × 578"""
    cx.save(); cx.new_path(); rrect(cx, WX + 8, WY, WW - 16, WH, 26); cx.clip(); cx.translate(WX, WY); fn(cx); cx.restore()
    cx.new_path(); rrect(cx, WX + 9, WY + 1, WW - 18, WH - 2, 26); cx.set_source_rgb(*INK); cx.set_line_width(16); cx.stroke_preserve(); cx.set_source_rgb(.97, .96, .93); cx.set_line_width(10.5); cx.stroke()

# ---------- корабът ----------
CC = [ACCENT, (.25, .50, .78), (.40, .66, .40), GOLD, (.62, .30, .55)]
def barge(cx, t=0.0, n=2):
    """речен товарен кораб, гледа надясно; (0,0) = водата под средата"""
    r = random.Random(3)
    for j in range(n):
        for i in range(7): rect(cx, -118 + i * 44, -46 - 25 * j - 6, 43, 24, CC[(i * 3 + j * 2) % 5], 1, INK, 2.2); [line(cx, [(-118 + i * 44 + a, -48 - 25 * j), (-118 + i * 44 + a, -33 - 25 * j)], INK, .25, 2) for a in (12, 22, 32)]
    rect(cx, -208, -96, 74, 74, WHITE, 1, INK, 3, 5); rect(cx, -214, -106, 86, 13, (.20, .34, .52), 1, INK, 2.5, 4); [rect(cx, -200 + i * 22, -84, 17, 20, GLASS, 1, INK, 2) for i in range(3)]; line(cx, [(-226, -28), (-226, -92)], INK, 1, 4); gflag(cx, -276, -92, 48, 30, t)
    cx.new_path(); cx.move_to(-238, -30); cx.line_to(236, -30); cx.curve_to(240, -8, 222, 8, 196, 14); cx.line_to(-222, 14); cx.curve_to(-236, 6, -240, -10, -238, -30); cx.close_path(); fillp(cx, (.16, .24, .38), 1, INK, 3); rect(cx, -232, -24, 462, 7, ACCENT); circ(cx, 200, -8, 6, WHITE, 1, INK, 2)
def wake(cx, x, y, t, s=1.0):
    for i in range(5): u = (t * .5 + i / 5) % 1; line(cx, [(x - 40 * s - 130 * u * s, y + 6 * i % 14), (x - 90 * s - 130 * u * s, y + 6 * i % 14)], WHITE, .8 * (1 - u), 4)
def castle(cx):
    for x, h, w in ((-46, 70, 26), (28, 96, 30)): rect(cx, x, -h, w, h, (.86, .78, .66), 1, INK, 2.5); poly(cx, [(x - 5, -h), (x + w / 2, -h - 30), (x + w + 5, -h)], (.36, .42, .54), 1, INK, 2.5)
    rect(cx, -22, -46, 52, 46, (.92, .85, .74), 1, INK, 2.5); [rect(cx, -20 + i * 14, -54, 8, 9, (.92, .85, .74), 1, INK, 2) for i in range(4)]; rect(cx, -4, -26, 16, 26, WOOD, 1, INK, 2); rect(cx, 38, -72, 9, 14, (.35, .45, .6), 1, INK, 1.5)
def fir(cx, h=60, c=(.20, .46, .30)): rect(cx, -4, -14, 8, 14, WOOD, 1, INK, 1.5); poly(cx, [(-h * .32, -10), (0, -h), (h * .32, -10)], c, 1, INK, 2)

# ---------- профилът: юг вляво, север вдясно; реките текат надясно ----------
PR = [(0, 150), (40, 96), (62, 124), (96, 70), (128, 128), (152, 110), (186, 236), (214, 262), (248, 224), (282, 212), (312, 250), (344, 226), (376, 262), (402, 292), (440, 344), (490, 372), (540, 388), (600, 396)]
RVP = [(118, 150), (150, 196), (186, 262), (224, 292), (290, 306), (350, 322), (402, 346), (450, 372), (500, 390), (528, 400)]
def profile(cx, t, al=1, mid=1, low=1, riv=0.0, sea=1, flw=0):
    """al, mid, low = появяване на Алпите, средните планини и низината"""
    vgrad(cx, 0, 420, (.54, .78, .96), (.95, .98, .99), 0, WW); clouds(cx, 0, 0, WW, [(.5, 70, .8, 0), (.84, 120, .7, 0)])
    if low > 0: poly(cx, [(380, 600), (380, 330 + 260 * (1 - ease(low))), (440, 352 + 230 * (1 - ease(low))), (600, 398 + 190 * (1 - ease(low))), (600, 600)], (.68, .82, .46), 1, INK, 3)
    if mid > 0:
        d = 340 * (1 - ease(mid)); cx.new_path(); cx.move_to(150, 600)
        for p in [(150, 300 + d), (186, 246 + d), (222, 222 + d), (262, 250 + d), (292, 214 + d), (330, 250 + d), (366, 226 + d), (404, 300 + d), (452, 372 + d), (470, 600)]: cx.line_to(*p)
        cx.close_path(); cx.set_line_join(1); fillp(cx, (.50, .68, .40), 1, INK, 3); r = random.Random(4)
        for i in range(17): x = 170 + i * 14; y = 330 + d + 24 * r.random() - 34 * math.sin((x - 160) * .02); cx.save(); cx.translate(x, y); fir(cx, 44 + 12 * r.random()); cx.restore()
    if al > 0: d = 420 * (1 - ease(al)); cx.save(); cx.translate(66, 420 + d); cx.scale(.98, 1.12); alpsv(cx); cx.restore(); poly(cx, [(0, 600), (0, 404 + d), (170, 404 + d), (246, 600)], (.44, .60, .38), 1, None)
    rect(cx, 0, 418, WW, 170, (.60, .76, .42))
    if sea > 0: rect(cx, 500, 410, 100, 180, (.28, .60, .86), sea); [line(cx, [(516 + (i % 2) * 34, 430 + i * 24), (540 + (i % 2) * 34, 430 + i * 24)], WHITE, .7 * sea, 3) for i in range(6)]
    if riv > 0:
        pts = smooth(DOWN, 10); q = part(pts, riv); line(cx, q, INK, 1, 23); line(cx, q, RIV, 1, 17)
        if riv > .99: flow(cx, pts, t * 1.6, 1, 9)
DOWN = [(104, 250), (128, 330), (172, 404), (240, 436), (320, 446), (400, 470), (470, 486), (520, 494)]

# ---------- Дуисбург, Рур ----------
def crane(cx, t, sw=0.0):
    line(cx, [(-34, 0), (-24, -150), (24, -150), (34, 0)], (.86, .42, .14), 1, 9); line(cx, [(-30, -60), (30, -60)], (.86, .42, .14), 1, 7); rect(cx, -118, -166, 250, 17, (.93, .52, .18), 1, INK, 2.5, 3); rect(cx, -16, -196, 40, 32, WHITE, 1, INK, 2.5, 4); x = lerp(-96, 108, .5 + .5 * math.sin(sw)); line(cx, [(x, -150), (x, -104)], INK, 1, 3); rect(cx, x - 23, -104, 46, 24, CC[1], 1, INK, 2.2)
def port(cx, t, bx):
    sky(cx, t, v=3); rect(cx, 0, 300, WW, 90, (.72, .80, .72)); [rect(cx, 16 + i * 74, 262 - 16 * (i % 3), 60, 130, ((.80, .70, .60), (.70, .76, .82), (.86, .78, .66))[i % 3], 1, INK, 2) for i in range(8)]; rect(cx, 0, 372, WW, 60, (.70, .70, .72), 1, INK, 3); r = random.Random(4)
    for i in range(9):
        for j in range(1 + (i * 7) % 3): rect(cx, 26 + i * 62, 372 - 26 * (j + 1), 58, 26, CC[(i + 2 * j) % 5], 1, INK, 2)
    for i, x in enumerate((165, 430)): cx.save(); cx.translate(x, 398); cx.scale(1.12, 1.12); crane(cx, t, t * .5 + i * 2); cx.restore()
    water(cx, 432, WH, t); cx.save(); cx.translate(bx, 516); cx.scale(.86, .86); barge(cx, t); cx.restore()
def headframe(cx, a):
    """миньорска кула с колело"""
    for x in (-40, 40): line(cx, [(x, 0), (x * .35, -188)], INK, 1, 14); line(cx, [(x, 0), (x * .35, -188)], (.62, .24, .18), 1, 9)
    line(cx, [(92, 0), (10, -180)], INK, 1, 13); line(cx, [(92, 0), (10, -180)], (.62, .24, .18), 1, 8); [line(cx, [(-40 + 8 * i, -50 * i - 30), (40 - 8 * i, -50 * i - 30)], (.62, .24, .18), 1, 6) for i in range(3)]
    circ(cx, 0, -196, 32, (.90, .90, .88), 1, INK, 4); [line(cx, [(0, -196), (30 * math.cos(a + i * TAU / 6), -196 + 30 * math.sin(a + i * TAU / 6))], INK, 1, 3) for i in range(6)]; circ(cx, 0, -196, 6, INK)
def coalcart(cx, k=1, stones=False):
    r = random.Random(3)
    for i in range(9): circ(cx, -26 + (i % 5) * 13, -40 - 9 * (i // 5), 9.5, (.62, .60, .57) if stones else (.12, .12, .14), k, INK, 1.8)
    poly(cx, [(-42, -36), (42, -36), (30, -10), (-30, -10)], STEEL, k, INK, 2.8); [circ(cx, x, -6, 8, (.30, .30, .34), k, INK, 2.5) for x in (-18, 18)]
def heap(cx, col=(.14, .14, .16), w=70, h=52):
    cx.new_path(); cx.move_to(-w, 0); cx.curve_to(-w * .5, -h * .7, -w * .2, -h, 0, -h); cx.curve_to(w * .2, -h, w * .5, -h * .7, w, 0); cx.close_path(); fillp(cx, col, 1, INK, 2.5); r = random.Random(2)
    for i in range(12): x = r.uniform(-.7, .7) * w; circ(cx, x, -r.uniform(.1, .8) * h * (1 - abs(x) / w), 4, mix(col, WHITE, .3))
def steelworks(cx, t, on=1.0):
    for x, h in ((96, 206), (140, 176)):
        if on > 0: [circ(cx, x + 40 * f + 6 * math.sin(i), -h - 14 - 110 * f, 13 + 24 * f, (.62, .62, .66), .7 * on * (1 - f)) for i in range(5) for f in [((t * .16 + i / 5) % 1)]]
        poly(cx, [(x - 15, 0), (x - 10, -h), (x + 10, -h), (x + 15, 0)], (.72, .38, .28), 1, INK, 2.8); [rect(cx, x - 11, -h + 8 + 34 * i, 22, 9, WHITE) for i in range(2)]
    rect(cx, -96, -118, 176, 118, (.56, .60, .68), 1, INK, 3); [poly(cx, [(-96 + i * 44, -118), (-96 + i * 44, -146), (-52 + i * 44, -118)], (.44, .48, .56), 1, INK, 2.5) for i in range(4)]
    rect(cx, -78, -94, 140, 94, mix((.34, .36, .42), (.20, .14, .14), on), 1, INK, 2.5)
    if on > 0:
        glow(cx, -8, -34, 90, (1, .60, .14), .8 * on); poly(cx, [(-58, -86), (-10, -86), (-18, -52), (-50, -52)], STEEL, 1, INK, 2.5); cx.new_path(); cx.move_to(-14, -78); cx.curve_to(10, -76, 16, -50, 16, -20); cx.set_source_rgba(1, .80, .24, on); cx.set_line_width(10 + 1.5 * math.sin(t * 9)); cx.stroke(); rect(cx, -12, -22, 56, 20, (1, .56, .14), on, INK, 2.5, 4)
def beams(cx): [(rect(cx, -56 + 7 * j, -18 * j - 16, 112, 17, mix(STEEL, WHITE, .25 + .1 * j), 1, INK, 2.5), line(cx, [(-50 + 7 * j, -18 * j - 7), (50 + 7 * j, -18 * j - 7)], INK, .5, 2)) for j in range(3)]
def digger(cx):
    rect(cx, -56, -26, 92, 26, (.25, .27, .32), 1, INK, 3, 13); [circ(cx, -42 + i * 21, -13, 7, STEEL, 1, INK, 2) for i in range(4)]; rect(cx, -48, -72, 74, 46, (.98, .74, .18), 1, INK, 3, 6); rect(cx, -8, -64, 28, 26, GLASS, 1, INK, 2.5); line(cx, [(24, -50), (66, -104), (98, -56)], INK, 1, 16); line(cx, [(24, -50), (66, -104), (98, -56)], (.98, .74, .18), 1, 10); poly(cx, [(82, -60), (112, -54), (106, -24), (84, -30)], STEEL, 1, INK, 2.8)
def lock2018(cx): rect(cx, -52, -20, 104, 78, GOLD, 1, INK, 4, 12); cx.new_path(); cx.arc(0, -20, 34, math.pi, TAU); cx.set_source_rgb(*INK); cx.set_line_width(18); cx.stroke(); cx.new_path(); cx.arc(0, -20, 34, math.pi, TAU); cx.set_source_rgb(*STEEL); cx.set_line_width(11); cx.stroke(); text(cx, "2018", 0, 32, 38, INK, 1, "c")
def ptree(cx, s=1.0, c=(.36, .62, .30)): cx.save(); cx.scale(s, s); rect(cx, -6, -46, 12, 46, WOOD, 1, INK, 2); [circ(cx, x, y, r, mix(c, WHITE, .06 * i), 1, INK, 2) for i, (x, y, r) in enumerate(((-20, -58, 22), (20, -60, 22), (0, -82, 27)))]; cx.restore()
def cyclist(cx, t): [(circ(cx, x, -17, 17, WHITE, .3, INK, 3.5), line(cx, [(x, -17), (x + 15 * math.cos(t * 5), -17 + 15 * math.sin(t * 5))], INK, 1, 1.5)) for x in (-27, 27)]; line(cx, [(-27, -17), (-6, -44), (20, -44), (27, -17)], FR, 1, 5); line(cx, [(-6, -44), (4, -18), (20, -44)], FR, 1, 5); art.person(cx, -4, -46, .38, 1, art.FRIEND, "smile", legs=False); line(cx, [(-4, -46), (12, -32), (4, -14)], (.3, .3, .35), 1, 8)

# ---------- писта върху насипище ----------
HP, HA = [(-60, 620), (70, 330), (150, 226), (236, 226), (820, 566), (900, 620)], math.atan2(330, 566)
def rocks(cx, k):
    if k <= 0: return
    if "r" not in _c:
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); c.new_path(); [c.line_to(*p) for p in HP]; c.close_path(); c.clip(); c.set_source_rgb(.44, .42, .42); c.paint(); r = random.Random(5)
        for y in range(230, 640, 25):
            for x in range(-60, 910, 33): a = r.uniform(12, 20); g = r.uniform(.50, .76); poly(c, [(x + r.uniform(-7, 7) + a * 1.05 * math.cos(q + .4), y + r.uniform(-3, 3) + a * .8 * math.sin(q + .4)) for q in (0, 1.1, 2.1, 3.1, 4.2, 5.3)], (g, g * .97, g * .93), 1, (.26, .25, .28), 2)
        _c["r"] = sf
    cx.set_source_surface(_c["r"]); cx.paint_with_alpha(k)
def hill(cx, grow=1.0, rk=0.0):
    if grow <= 0: return
    cx.save(); cx.translate(200, 620); cx.scale(lerp(.25, 1, grow), max(.01, grow)); cx.translate(-200, -620); poly(cx, HP, mix((.46, .62, .36), (.44, .42, .42), rk), 1, INK, 4); rocks(cx, rk)
    if rk < 1: r = random.Random(3); [line(cx, [(x, 612 - q * h), (x + 5, 602 - q * h)], (.32, .50, .26), 1 - rk, 3) for x in range(60, 780, 24) for q in [r.uniform(.05, .85)] for h in [max(0, 330 - max(0, x - 236) * .583)]]
    cx.new_path(); [cx.line_to(*p) for p in HP]; cx.close_path(); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); cx.restore()
def hall(cx, t, k=1.0):
    """закритата писта: разрез, вътре сняг и скиори"""
    if k <= 0: return
    cx.save(); cx.translate(0, -300 * (1 - ease(k))); cx.translate(196, 214); cx.rotate(HA); L = 690; rect(cx, -10, -96, L, 100, (.90, .94, .98), min(1, 2 * k), INK, 4, 10); cx.save(); cx.rectangle(-6, -92, L - 8, 92); cx.clip(); vgrad(cx, -92, 0, (.70, .84, .96), (.92, .97, 1), -10, L); [line(cx, [(i * 60 + 20, -92), (i * 60 + 20, -4)], (.60, .72, .84), 1, 3) for i in range(12)]; rect(cx, -10, -18, L, 22, WHITE); line(cx, [(-10, -18), (L, -18)], (.60, .72, .84), 1, 2)
    for i in range(3): u = (t * .11 + i / 3) % 1; skier(cx, 20 + u * (L - 60), -17, i, t)
    cx.restore(); rect(cx, -14, -106, L + 8, 14, (.24, .46, .72), 1, INK, 3, 5); cx.restore()
def skier(cx, x, y, i, t): cx.save(); cx.translate(x, y); cx.scale(.30, .30); line(cx, [(-70, 0), (74, 0), (88, -10)], (FR, GOLD, (.30, .20, .60))[i % 3], 1, 10); cx.translate(0, -92); art.person(cx, 0, 0, 1, 1, (art.BOY, art.FRIEND, art.LADY)[i % 3], "smile", arms={"r": dict(hand=(66, -50)), "l": dict(hand=(-60, -46))}); cx.restore()

# ---------- стоки ----------
def chip(cx): [line(cx, [(-44, y), (44, y)], STEEL, 1, 5) for y in (-20, -7, 7, 20)]; [line(cx, [(x, -44), (x, 44)], STEEL, 1, 5) for x in (-20, -7, 7, 20)]; rect(cx, -33, -33, 66, 66, (.14, .36, .28), 1, INK, 3, 6); rect(cx, -17, -17, 34, 34, GOLD, 1, INK, 2.5, 3)
def plastic(cx): poly(cx, [(-52, -26), (6, -26), (-2, 38), (-44, 38)], (.96, .44, .40), 1, INK, 3); cx.new_path(); cx.arc(-23, -26, 27, math.pi, TAU); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); rect(cx, -56, -32, 66, 11, (.98, .60, .54), 1, INK, 2.5, 5); rect(cx, 20, -18, 32, 56, (.62, .84, .96), 1, INK, 3, 8); rect(cx, 28, -34, 16, 17, (.62, .84, .96), 1, INK, 2.5); rect(cx, 25, -44, 22, 12, (.20, .44, .76), 1, INK, 2.5, 3); rect(cx, 20, 0, 32, 18, WHITE, 1, INK, 2)
def barrel(cx): rect(cx, -36, -48, 72, 96, (.20, .22, .27), 1, INK, 3.5, 10); [rect(cx, -39, y, 78, 8, (.38, .41, .48), 1, INK, 2, 3) for y in (-24, 16)]; cx.new_path(); cx.move_to(0, -14); cx.curve_to(16, 4, 12, 13, 0, 13); cx.curve_to(-12, 13, -16, 4, 0, -14); fillp(cx, GOLD, 1, INK, 2)
def gas(cx, t=0): 
    for s, c in ((1.0, (.22, .52, .92)), (.55, (.62, .86, 1))): cx.save(); cx.translate(0, 44); cx.scale(s, s * (1 + .03 * math.sin(t * 7))); cx.new_path(); cx.move_to(0, -96); cx.curve_to(14, -62, 46, -46, 40, -14); cx.curve_to(36, 6, 16, 6, 0, 6); cx.curve_to(-16, 6, -36, 6, -40, -14); cx.curve_to(-42, -40, -12, -52, 0, -96); fillp(cx, c, 1, INK if s == 1 else None, 3); cx.restore()
def factory(cx, t):
    for x in (40, 72): rect(cx, x, -118, 17, 60, BRICK, 1, INK, 2.5); [circ(cx, x + 8 + 30 * f, -126 - 60 * f, 7 + 13 * f, WHITE, .9 * (1 - f)) for i in range(3) for f in [((t * .22 + i / 3 + x * .01) % 1)]]
    for i in range(3): poly(cx, [(-96 + i * 46, -40), (-96 + i * 46, -80), (-50 + i * 46, -52), (-50 + i * 46, -40)], (.62, .68, .78), 1, INK, 2.8)
    rect(cx, -98, -52, 200, 52, (.88, .82, .72), 1, INK, 3); [rect(cx, -86 + i * 32, -40, 20, 16, (1, .86, .42), 1, INK, 2) for i in range(6)]; rect(cx, -12, -22, 26, 22, WOOD, 1, INK, 2)

# ---------- провинциите ----------
PC = [(.98, .78, .46), (.60, .80, .56), (.62, .78, .94), (.90, .62, .66)]
PCOL = dict(bw=0, by=1, he=2, rp=1, sl=2, nw=0, ni=1, th=0, sn=2, st=3, bb=0, mv=2, be=1, sh=0, hh=3, hb=2)
PORD = ["sh", "hh", "mv", "hb", "ni", "bb", "be", "st", "nw", "sn", "th", "he", "rp", "sl", "bw", "by"]
P2 = geo.make_proj(10.4, 51.2, 330, 414, 4050)
def provinces(cx, n=16.0, P=P2):
    """n = колко провинции вече са оцветени"""
    cx.save(); cx.set_fill_rule(1)
    for a, k in enumerate(["bb"] + [p for p in PORD if p != "bb"]):
        on = max(0, min(1, n - PORD.index(k))); pth(cx, PROV[k], P); cx.set_source_rgb(*mix((.88, .87, .82), PC[PCOL[k]], on)); cx.fill_preserve(); cx.set_source_rgb(*mix(WHITE, INK, .75 * on)); cx.set_line_width(2.6); cx.set_line_join(1); cx.stroke()
    cx.restore()
def gov(cx):
    """сграда на правителство"""
    rect(cx, -50, -8, 100, 10, STONE, 1, INK, 2.5); [rect(cx, -42 + i * 18, -44, 10, 36, WHITE, 1, INK, 2) for i in range(5)]; rect(cx, -48, -54, 96, 11, STONE, 1, INK, 2.5); poly(cx, [(-50, -54), (0, -82), (50, -54)], (.95, .90, .80), 1, INK, 2.8)
def dome(cx, t):
    rect(cx, -110, -70, 220, 70, (.90, .84, .72), 1, INK, 3.5); [rect(cx, -98 + i * 25, -54, 14, 34, (.45, .56, .68), 1, INK, 2) for i in range(8) if i not in (3, 4)]; [rect(cx, -26 + i * 14, -78, 8, 78, WHITE, 1, INK, 2) for i in range(4)]; poly(cx, [(-36, -78), (0, -100), (36, -78)], (.95, .90, .80), 1, INK, 3); cx.new_path(); cx.arc(0, -98, 38, math.pi, TAU); cx.close_path(); fillp(cx, GLASS, .9, INK, 3); [line(cx, [(0, -136), (x, -98)], INK, .6, 2) for x in (-20, 0, 20)]; line(cx, [(-96, -70), (-96, -124)], INK, 1, 3.5); gflag(cx, -94, -124, 44, 28, t)
CPART = [[(-250, -70), (-120, -160), (-20, -120), (-50, -10), (-170, 30)], [(-20, -120), (110, -170), (230, -90), (150, 0), (-50, -10)], [(-170, 30), (-50, -10), (-10, 130), (-110, 170), (-230, 120)], [(-50, -10), (150, 0), (240, 80), (120, 170), (-10, 130)]]
def blackboard(cx): rect(cx, -74, -52, 148, 92, (.18, .38, .30), 1, WOOD, 8, 4); text(cx, "2 + 3 = 5", 0, 4, 28, WHITE, 1, "c")
def shield(cx): cx.new_path(); cx.move_to(-46, -52); cx.curve_to(-20, -46, -8, -56, 0, -62); cx.curve_to(8, -56, 20, -46, 46, -52); cx.curve_to(50, 10, 26, 40, 0, 56); cx.curve_to(-26, 40, -50, 10, -46, -52); cx.close_path(); fillp(cx, (.36, .48, .36), 1, INK, 4); poly(cx, [(0, -36), (10, -10), (36, -10), (15, 6), (23, 32), (0, 16), (-23, 32), (-15, 6), (-36, -10), (-10, -10)], GOLD, 1, INK, 2)
def treaty(cx): rect(cx, -40, -54, 80, 108, (.99, .97, .90), 1, INK, 3, 4); [line(cx, [(-26, -36 + i * 14), (26, -36 + i * 14)], MUTED, .8, 3) for i in range(4)]; circ(cx, 16, 34, 11, FR, 1, INK, 2); line(cx, [(-28, 34), (-18, 26), (-12, 38), (-2, 28)], FB, 1, 3)
def cal(cx, t):
    rect(cx, -150, -130, 300, 280, WHITE, 1, INK, 5, 18); cx.save(); cx.new_path(); rrect(cx, -148, -128, 296, 276, 16); cx.clip(); rect(cx, -150, -130, 300, 70, FR); cx.restore(); text(cx, "лято", 0, -80, 42, WHITE, 1, "c"); [rect(cx, x - 6, -148, 12, 36, STEEL, 1, INK, 2.5, 5) for x in (-90, 90)]
    for i in range(20): rect(cx, -128 + (i % 5) * 53, -44 + (i // 5) * 46, 44, 37, (.95, .94, .90), 1, INK, 1.8, 6)
