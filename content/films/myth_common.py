# Общото за сцените „Мит или факт?“ в готовите филмчета: синхрон по изречения, табелите, отметката
import math, os, sys
_D = os.path.dirname(os.path.abspath(__file__))
for _p in ("7-fizika-tok", "7-fizika-svetlina"): sys.path.append(os.path.join(_D, _p))
from engine import *
from film_common import _plain, ap
from tok import sign, qmark, put
from light import tick, circ, glow

def seg_sync(SEG):
    """SEG = {реплика: [(начало, край, изречение), …]} от silencedetect → S(T, реплика, номер, дума)"""
    def S(T, k, i, word=None, n=1):
        a, b, s = SEG[k][i]; f = 0
        if word:
            p = _plain(s); j = -1
            for _ in range(n): j = p.find(_plain(word), j + 1)
            assert j >= 0, word
            f = j / len(p)
        return T[k][0] + a + (b - a) * f
    return S

def ask_signs(cx, t, t0, x1=860, x2=1100, y=700, s=1.0):
    """двете табели изскачат на „мит“ и „факт“"""
    sign(cx, x1, y, ap(t, t0 - 0.1), "МИТ", BAD, s); sign(cx, x2, y, ap(t, t0 + 0.8), "ФАКТ", OK, s)

def reveal_signs(cx, t, tr, fact, x1, x2, y, s=0.72):
    """вярната табела подскача и получава отметка, другата изчезва"""
    k = ap(t, tr, 0.35); b = max(0, min(1, (t - tr) / 0.5)); up = 0.16 * math.sin(math.pi * b)
    for x, w, col, win in ((x1, "МИТ", BAD, not fact), (x2, "ФАКТ", OK, fact)):
        if win: sign(cx, x, y, 1, w, col, s + up); tick(cx, x + 100 * s + 28, y - 115 * s, 20, ap(t, tr + 0.3))
        elif k < 1: cx.push_group(); sign(cx, x, y, 1, w, col, s); cx.pop_group_to_source(); cx.paint_with_alpha(1 - k)
