# Рисунки за пищовите по литература: сцена в рамка, небе, хълмове, река, сняг, къща, цитат, хора от филмчетата
from common import *
films("7-bel-uslovno", "7-istoria-saedinenie", "7-istoria-nezavisimost"); import art, plovdiv as pv, tarnovo as N, random
OLD = dict(hair=(.62, .60, .58), shirt=(.52, .42, .32), pants=(.30, .28, .28), kind="grandpa"); HASH = dict(hair=(.16, .12, .10), shirt=(.46, .38, .30), pants=(.28, .25, .24), kind="dad"); YOUNG = dict(hair=(.30, .20, .12), shirt=(.24, .36, .52), pants=(.22, .22, .28), kind="boy"); TEACH = dict(hair=(.20, .15, .12), shirt=(.20, .22, .30), pants=(.20, .22, .30), kind="dad"); MOM = dict(hair=(.40, .26, .18), shirt=(.55, .22, .24), pants=(.55, .22, .24), kind="lady")
SNOW = (.95, .97, 1); NIGHT = (.12, .15, .32); RD = (.70, .16, .14); WOOD = (.55, .36, .20)
class scene:
    """with scene(cx, y, H, горе, долу) — рамка със заоблени ъгли, небе и клип"""
    def __init__(s, cx, y, H, c0, c1, x=None, w=None): s.a = (cx, y, H, c0, c1, M if x is None else x, w or CW)
    def __enter__(s): cx, y, H, c0, c1, x, w = s.a; cx.save(); cx.new_path(); rrect(cx, x, y, w, H, 8); cx.clip(); grad(cx, x, y, w, H, c0, c1)
    def __exit__(s, *e): cx, y, H, _, _, x, w = s.a; cx.restore(); cx.new_path(); rrect(cx, x, y, w, H, 8); cx.set_source_rgb(*INK); cx.set_line_width(1.3); cx.stroke()
def grad(cx, x, y, w, h, c0, c1): g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1); cx.new_path(); cx.rectangle(x, y, w, h); cx.set_source(g); cx.fill()
def hill(cx, pts, col, bottom, out=INK):
    """плавен хълм през точките, запълнен до bottom"""
    cx.new_path(); cx.move_to(*pts[0]); [cx.curve_to((a[0] + b[0]) / 2, a[1], (a[0] + b[0]) / 2, b[1], *b) for a, b in zip(pts, pts[1:])]; cx.line_to(pts[-1][0], bottom); cx.line_to(pts[0][0], bottom); cx.close_path(); fill(cx, col, 1, out, 1.1) if out else fill(cx, col)
def peaks(cx, pts, col, bottom): cx.new_path(); [cx.line_to(*p) for p in pts]; cx.line_to(pts[-1][0], bottom); cx.line_to(pts[0][0], bottom); cx.close_path(); fill(cx, col, 1, INK, 1.1)
def person(cx, x, y, s, st, expr="neutral", **k): film(cx, x, y, s, lambda c: art.person(c, 0, 0, 1, 1, st, expr, **k))
def chet(cx, x, y, s, **k): film(cx, x, y, s, lambda c: pv.chetnik(c, 0, 0, 1, 1, **k))
def house(cx, x, y, s=1, lit=False, wall=(.95, .90, .80), snow=False):
    q = lambda a, b: (x + a * s, y - b * s); P = lambda pts, c: (cx.new_path(), [cx.line_to(*q(*p)) for p in pts], cx.close_path(), fill(cx, c, 1, INK, 1.1)); P(((-18, 0), (18, 0), (18, 22), (-18, 22)), wall); P(((-23, 22), (23, 22), (13, 37), (-13, 37)), SNOW if snow else (.72, .32, .22)); P(((-13, 7), (-4, 7), (-4, 16), (-13, 16)), (1, .84, .36) if lit else (.62, .72, .82)); P(((4, 0), (12, 0), (12, 14), (4, 14)), WOOD)
def flakes(cx, x, y, w, h, n=40, seed=1, col=WHITE): r = random.Random(seed); [dot(cx, x + r.random() * w, y + r.random() * h, .8 + r.random(), col) for _ in range(n)]
def flagp(cx, x, y, h, kind="bg", s=1): seg(cx, [(x, y), (x, y - h)], WOOD, 2.6); pv.flag(cx, x + 1, y - h + 1, 38 * s, 24 * s, kind, 1, 0)
def sabre(cx, x, y, a, s=1): cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(s, s); cx.new_path(); cx.move_to(0, 0); cx.curve_to(18, -5, 38, -5, 56, 5); cx.curve_to(38, -1, 18, 0, 0, 5); cx.close_path(); fill(cx, (.86, .88, .92), 1, INK, 1.1); cx.new_path(); cx.rectangle(-13, -1, 13, 6); fill(cx, WOOD, 1, INK, 1.1); seg(cx, [(0, -5), (0, 10)], (.80, .62, .20), 3); cx.restore()
def rifle(cx, x, y, a, s=1): cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(s, s); cx.new_path(); [cx.line_to(*p) for p in ((0, 0), (22, -3), (52, -3), (52, 2), (24, 3), (2, 11))]; cx.close_path(); fill(cx, WOOD, 1, INK, 1.1); seg(cx, [(28, -4), (76, -4)], (.35, .36, .40), 2.8); cx.restore()
def tag(cx, s, x, y, z=10.4, col=INK, align="c", bg=WHITE): w = text_w(cx, s, z); x0 = x - w / 2 if align == "c" else x - w if align == "r" else x; cx.new_path(); rrect(cx, x0 - 4, y - z * .95, w + 8, z * 1.36, 4); fill(cx, bg, .93); T(cx, s, x0, y, z, col)
def quote(cx, x, y, w, s, who="", c=VIOLET, z=11.2):
    """цитат в каре; връща долния край"""
    ls = wrap(cx, s, w - 30, z); h = 13 + len(ls) * z * 1.32 + (11 if who else 0); box(cx, x, y, w, h, c, .06, lw=1.2); cx.new_path(); rrect(cx, x, y, 5, h, 2); fill(cx, c); [T(cx, l, x + 16, y + z + 6 + i * z * 1.32, z) for i, l in enumerate(ls)]; who and T(cx, who, x + w - 10, y + h - 7, 9, MUTED, "r"); return y + h
def timeline(cx, x0, x1, y, items, c=BLUE, z=9.2):
    """[(0..1, година, ред 1, ред 2)] по линия"""
    arrow(cx, x0, y, x1, y, INK, 1.8, None, 7)
    for p, yr, *t in items: X = lerp(x0, x1 - 12, p); dot(cx, X, y, 4.8, INK); dot(cx, X, y, 3.4, c); T(cx, yr, X, y - 9, 11.4, c, "c"); [T(cx, s, X, y + 15 + i * z * 1.2, z, INK, "c") for i, s in enumerate(t)]
