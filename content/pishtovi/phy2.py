# Рисунки за пищовите по физика: лампи, лъчи, лещи, огледала, космос
from geo import *
from phy import wire, batt, meter, res, bolt, E_, P_
RAYC = (.90, .58, .04); GLASS = (.66, .86, .97); SP = ((.88, .16, .14), (.96, .54, .08), (.98, .82, .12), (.16, .66, .30), (.16, .40, .86), (.52, .20, .74)); SPACE = (.07, .08, .20)
def bulb(cx, x, y, r, on=1.0, broken=False):
    """лампа с център на стъкленото кълбо (x, y)"""
    if on > 0 and not broken: g = cairo.RadialGradient(x, y, r * .6, x, y, r * (1.6 + on)); g.add_color_stop_rgba(0, 1, .84, .25, .75 * min(1, on)); g.add_color_stop_rgba(1, 1, .84, .25, 0); cx.set_source(g); cx.new_path(); cx.arc(x, y, r * (1.6 + on), 0, TAU); cx.fill()
    cx.new_path(); cx.rectangle(x - r * .45, y + r * .8, r * .9, r * .8); fill(cx, (.62, .64, .70), 1, INK, 1); dot(cx, x, y, r, INK); dot(cx, x, y, r - 1.2, mix((.90, .92, .95), (1, .88, .36), min(1, on)) if not broken else (.80, .81, .84)); P = [(x - r * .4, y + r * .7), (x - r * .4, y), (x - r * .15, y - r * .3), (x + r * .15, y), (x + r * .4, y - r * .3), (x + r * .4, y + r * .7)]
    if broken: seg(cx, P[:3], INK, 1.2); seg(cx, P[4:], INK, 1.2)
    else: seg(cx, P, (.80, .35, .05) if on > 0 else INK, 1.3)
def ray(cx, pts, col=RAYC, lw=1.8, at=.55, dash=None, s=6.5):
    """начупен лъч; стрелка по средата на всяка отсечка"""
    seg(cx, pts, col, lw, dash)
    if at: [head(cx, *mid(a, b, at), math.atan2(b[1] - a[1], b[0] - a[0]), col, s) for a, b in zip(pts, pts[1:]) if dist(a, b) > 16]
def conv(cx, x, y, h, w=9, c=GLASS):
    """събирателна леща, височина h (от средата нагоре)"""
    cx.new_path(); cx.move_to(x, y - h); cx.curve_to(x + w * 1.4, y - h * .4, x + w * 1.4, y + h * .4, x, y + h); cx.curve_to(x - w * 1.4, y + h * .4, x - w * 1.4, y - h * .4, x, y - h); fill(cx, c, .85, INK, 1.4)
def div(cx, x, y, h, w=9, c=GLASS):
    cx.new_path(); cx.move_to(x - w, y - h); cx.curve_to(x - w * .1, y - h * .4, x - w * .1, y + h * .4, x - w, y + h); cx.line_to(x + w, y + h); cx.curve_to(x + w * .1, y + h * .4, x + w * .1, y - h * .4, x + w, y - h); cx.close_path(); fill(cx, c, .85, INK, 1.4)
def cndl(cx, x, y, h, k=1.0, up=1):
    """свещ като предмет/образ: основата е на оста (x, y), h = височина с пламъка; up = −1 обърната"""
    q = lambda a, b: (x + a * h, y - up * b * h); cx.new_path(); [cx.line_to(*q(*p)) for p in ((-.12, 0), (.12, 0), (.12, .62), (-.12, .62))]; cx.close_path(); fill(cx, mix((.90, .30, .26), WHITE, 1 - k), 1, INK, 1); cx.new_path(); cx.move_to(*q(0, 1)); cx.curve_to(*q(.17, .80), *q(.12, .64), *q(0, .64)); cx.curve_to(*q(-.12, .64), *q(-.17, .80), *q(0, 1)); fill(cx, mix(ENERGY, WHITE, 1 - k), 1, INK, .9)
def eyeball(cx, x, y, s=1.0, flip=False):
    """малко око, гледа надясно (flip = наляво)"""
    f = -1 if flip else 1; cx.new_path(); cx.move_to(x + 13 * s * f, y); cx.curve_to(x + 4 * s * f, y - 11 * s, x - 9 * s * f, y - 11 * s, x - 13 * s * f, y); cx.curve_to(x - 9 * s * f, y + 11 * s, x + 4 * s * f, y + 11 * s, x + 13 * s * f, y); fill(cx, WHITE, 1, INK, 1.3); dot(cx, x + 5 * s * f, y, 5 * s, (.25, .50, .80)); dot(cx, x + 6.5 * s * f, y, 2.6 * s, INK)
def stars(cx, x, y, w, h, n=40, seed=2): r = random.Random(seed); [dot(cx, x + r.random() * w, y + r.random() * h, .5 + .9 * r.random(), WHITE) for _ in range(n)]
import random
def space(cx, y, H, x=None, w=None, n=50, seed=2): x = M if x is None else x; w = w or CW; cx.new_path(); rrect(cx, x, y, w, H, 8); fill(cx, SPACE, 1, INK, 1.2); stars(cx, x + 4, y + 4, w - 8, H - 8, n, seed)
def ball(cx, x, y, r, c, out=INK): g = cairo.RadialGradient(x - r * .35, y - r * .35, r * .1, x, y, r); g.add_color_stop_rgb(0, *mix(c, WHITE, .55)); g.add_color_stop_rgb(1, *mix(c, INK, .12)); cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.set_source(g); cx.fill_preserve(); cx.set_source_rgb(*out); cx.set_line_width(1.1); cx.stroke()
def rays_list(cx, L, x, y, dy=17, z=10.6, col=INK): [T(cx, s, x, y + i * dy, z, col) for i, s in enumerate(L)]
