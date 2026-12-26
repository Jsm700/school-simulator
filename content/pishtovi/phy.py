# Общи елементи за схемите по физика (в pt)
from common import *
films("7-fizika-tok", "7-fizika-posledovatelno")
import tok as K, phys as Q
E_, P_ = (.15, .39, .79), (.80, .22, .18); COP = (.96, .84, .70)
def wire(cx, pts, lw=1.8): seg(cx, pts, INK, lw)
def batt(cx, x, y, s=.34, lab="", flip=False): film(cx, x, y, s, lambda c: (c.scale(-1 if flip else 1, 1), K.battery(c, 0, 0, 1, 1, "")) ) if not flip else _bf(cx, x, y, s); lab and T(cx, lab, x + (-.0), y - 38 * s, 9.5, INK, "c")
def _bf(cx, x, y, s):
    """батерия с + вляво"""
    cx.new_path(); rrect(cx, x - 70 * s, y - 32 * s, 150 * s, 64 * s, 14 * s); fill(cx, (.18, .20, .26)); cx.new_path(); rrect(cx, x - 70 * s, y - 32 * s, 62 * s, 64 * s, 14 * s); fill(cx, ACCENT); cx.new_path(); rrect(cx, x - 84 * s, y - 12 * s, 14 * s, 24 * s, 3 * s); fill(cx, (.7, .72, .76)); T(cx, "+", x - 98 * s, y - 8, 12, P_, "c"); T(cx, "−", x + 92 * s, y - 8, 12, E_, "c")
def lamp(cx, x, y, s=.42, on=1, broken=0): film(cx, x, y, s, lambda c: Q.real_bulb(c, 0, 0, 1, 1, on, broken))
def meter(cx, x, y, l="A", r=13, col=None):
    col = col or (ACCENT if l == "A" else VIOLET); cx.new_path(); cx.arc(x, y, r, 0, TAU); fill(cx, WHITE, 1, col, 2.2); T(cx, l, x, y + r * .42, r * 1.25, col, "c")
def ch(cx, x, y, sign=-1, r=5): film(cx, x, y, 1, lambda c: K.charge(c, 0, 0, r, sign, 1))
def bolt(cx, x, y, s=1): cx.new_path(); [cx.line_to(x + a * s, y + b * s) for a, b in ((2, -9), (-5, 1), (-.5, 1), (-2, 9), (5, -2), (.5, -2))]; cx.close_path(); fill(cx, ENERGY, 1, INK, .8)
def res(cx, x, y, w=34, h=13): cx.new_path(); cx.rectangle(x - w / 2, y - h / 2, w, h); fill(cx, WHITE, 1, INK, 1.8)
def big(cx, y, h, col=OK): box(cx, M, y, CW, h, col, .09, lw=1.6)
