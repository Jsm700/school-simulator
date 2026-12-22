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

def with_question(myth, reveal, k1, k2, q0, q1, m0, d1=60):
    """В края първо се вижда пак въпросът (картината и табелите от m1), после разкритието.
    q0–q1 = твърдението в m2_q.wav, m0 = началото му в m1.wav, d1 = дължина на m1.wav (само ако сцената мери по дял от репликата)"""
    def scene(cx, t, T):
        t0 = T[k2][0]; f = ease(max(0, min(1, (t - t0 - q1 - 0.10) / 0.40)))
        if f > 0: reveal(cx, t, T)
        if f < 1:
            a = t0 + q0 - m0; cx.push_group(); myth(cx, t, {k1: (a, a + d1)}); cx.pop_group_to_source(); cx.paint_with_alpha(1 - f)
    return scene

def shift(seg, off, keep=1):
    """времената от старата m2 → m2_q: първите keep изречения си стоят, останалите се отместват"""
    return seg[:keep] + [(a + off, b + off, s) for a, b, s in seg[keep:]]
