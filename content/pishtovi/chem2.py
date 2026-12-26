# Химия, част 2: атоми с цвят по елемент, молекули, чаша, епруветка, пламък, плочка от Периодичната система
from chem import *
import random, math
def pol(o, a, r): return (o[0] + r * math.cos(math.radians(a)), o[1] - r * math.sin(math.radians(a)))
C_ = {"H": (.95, .95, .97), "O": (.86, .24, .22), "N": (.22, .42, .84), "C": (.26, .28, .34), "Cl": (.40, .62, .14), "S": (.90, .72, .10), "Na": (.56, .42, .76), "K": (.46, .30, .70), "Li": (.72, .34, .50), "Ca": (.42, .60, .56), "Mg": (.40, .66, .44), "Al": (.60, .64, .72), "Fe": (.72, .42, .22), "Cu": (.80, .46, .26), "F": (.70, .78, .24), "Br": (.60, .22, .12), "I": (.40, .16, .48), "P": (.90, .50, .16), "Zn": (.52, .56, .66), "Rb": (.42, .24, .62), "Cs": (.76, .62, .22)}
def el(cx, x, y, s, r=12): ball(cx, x, y, r, C_[s], s, INK if s in ("H", "F") else WHITE)
def mol(cx, x, y, atoms, r=12):
    """atoms: (знак, dx, dy, мащаб) в единици r; по-задните първи"""
    for a in atoms: el(cx, x + a[1] * r, y + a[2] * r, a[0], r * (a[3] if len(a) > 3 else 1))
H2O = (("H", -1.25, .75, .68), ("H", 1.25, .75, .68), ("O", 0, 0)); HCL = (("Cl", .5, 0), ("H", -.95, 0, .68)); O2 = (("O", -.8, 0), ("O", .8, 0)); H2 = (("H", -.6, 0, .72), ("H", .6, 0, .72)); CL2 = (("Cl", -.85, 0), ("Cl", .85, 0)); CO2 = (("O", -1.6, 0), ("O", 1.6, 0), ("C", 0, 0)); NH3 = (("H", -1.3, .4, .68), ("H", 1.3, .4, .68), ("N", 0, 0), ("H", 0, 1.2, .68)); CH4 = (("H", -1.2, .6, .68), ("H", 1.2, .6, .68), ("H", 0, -1.4, .68), ("C", 0, 0), ("H", .1, 1.2, .68))
def cup(cx, x, y, w, h, lev, col, k=.35):
    """чаша: x, y = горен ляв ъгъл; lev = дял течност"""
    cx.new_path(); cx.rectangle(x + 2, y + h * (1 - lev), w - 4, h * lev - 2); fill(cx, mix(col, WHITE, k)); seg(cx, [(x - 3, y), (x + 1, y + 3), (x + 1, y + h), (x + w - 1, y + h), (x + w - 1, y + 3), (x + w + 3, y)], INK, 1.8)
def tube(cx, x, y, w, h, lev, col, k=.35):
    """епруветка с объл край; x = средата"""
    r = w / 2; f = lambda t: (cx.new_path(), cx.move_to(x - r, y + t), cx.line_to(x - r, y + h - r), cx.arc_negative(x, y + h - r, r, math.pi, 0), cx.line_to(x + r, y + t))
    f(h * (1 - lev)); cx.close_path(); fill(cx, mix(col, WHITE, k)); f(0); cx.set_source_rgb(*INK); cx.set_line_width(1.8); cx.stroke(); seg(cx, [(x - r - 3, y), (x + r + 3, y)], INK, 1.8)
def flame(cx, x, y, h, col, core=None):
    for k, c in ((1, col), (.52, core or mix(col, WHITE, .6))): a = h * k; cx.new_path(); cx.move_to(x, y - a); cx.curve_to(x + a * .42, y - a * .5, x + a * .30, y, x, y); cx.curve_to(x - a * .30, y, x - a * .42, y - a * .5, x, y - a); fill(cx, c)
def cell(cx, x, y, w, h, Z, s, n, A, c): box(cx, x, y, w, h, c, .16, 5, 1.4); T(cx, str(Z), x + 6, y + 14, w * .17, MUTED); T(cx, s, x + w / 2, y + h * .58, w * .42, c, "c"); T(cx, n, x + w / 2, y + h * .75, w * .155, INK, "c"); T(cx, str(A).replace(".", ","), x + w / 2, y + h * .92, w * .16, MUTED, "c")
AR = {"H": 1, "C": 12, "N": 14, "O": 16, "Na": 23, "Mg": 24, "Al": 27, "S": 32, "Cl": 35.5, "K": 39, "Ca": 40, "Fe": 56, "Cu": 64}
def Mr(f): return sum(AR[e] * n for e, n in _at_(f.translate(U)).items())
from chem import _at as _at_
