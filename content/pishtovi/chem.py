# Помощни за химия: проверка, че уравнението е изравнено, и писане на формули
from common import *
import re
U = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
import common as _c
_T, _tw = _c.T, _c.text_w
def text_w(cx, s, size, bold=True):
    return sum(_tw(cx, "+" if ch == "⁺" else "−", size * .72) if ch in "⁺⁻" else _tw(cx, ch, size) for ch in re.split("([⁺⁻])", s) if ch)
def T(cx, s, x, y, size=9.5, col=INK, align="l"):
    """като common.T, но зарядите ⁺ ⁻ се рисуват със същия шрифт (в Nunito ги няма)"""
    if not any(c in s for c in "⁺⁻"): return _T(cx, s, x, y, size, col, align)
    w = text_w(cx, s, size); x = x - w / 2 if align == "c" else x - w if align == "r" else x
    for p in re.split("([⁺⁻])", s):
        if p in ("⁺", "⁻") and p: x += _T(cx, "+" if p == "⁺" else "−", x, y - size * .30, size * .72, col)
        elif p: x += _T(cx, p, x, y, size, col)
    return w
def _at(f):
    out = {}
    for g, n in re.findall(r"\(([^)]*)\)(\d*)", f): [out.__setitem__(e, out.get(e, 0) + int(k or 1) * int(n or 1)) for e, k in re.findall(r"([A-Z][a-z]?)(\d*)", g)]
    for e, k in re.findall(r"([A-Z][a-z]?)(\d*)", re.sub(r"\([^)]*\)\d*", "", f)): out[e] = out.get(e, 0) + int(k or 1)
    return out
def ok(eq):
    """гърми, ако атомите вляво и вдясно не са равен брой; връща същия текст"""
    S = []
    for side in eq.translate(U).split("→"):
        c = {}
        for t in side.split("+"): m = re.match(r"\s*(\d*)\s*(\S+)", t); [c.__setitem__(e, c.get(e, 0) + n * int(m[1] or 1)) for e, n in _at(m[2]).items()]
        S.append(c)
    assert S[0] == S[1], (eq, S); return eq
def eq(cx, s, x, y, size=12, col=INK, align="l", col2=None):
    """уравнение с нарисувана стрелка"""
    a, b = [t.strip() for t in ok(s).split("→")]; wa, wb, g = text_w(cx, a, size), text_w(cx, b, size), size * 2.1; w = wa + g + wb; x = x - w / 2 if align == "c" else x - w if align == "r" else x
    T(cx, a, x, y, size, col); arrow(cx, x + wa + size * .4, y - size * .34, x + wa + g - size * .4, y - size * .34, INK, size * .11, None, size * .5); T(cx, b, x + wa + g, y, size, col2 or col); return x + w
def ball(cx, x, y, r, col, s, tc=WHITE): dot(cx, x, y, r, INK); dot(cx, x, y, r - 1, col); T(cx, s, x, y + r * .33, r * (1.05 if len(s) < 3 else .86), tc, "c")
