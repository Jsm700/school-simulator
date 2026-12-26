# Общи инструменти за пищовите (A5): заглавие, текст, карета, стрелки, износ A5 + A4x2 + PNG. Рисунката и подредбата са отделни за всеки урок.
import math, os, sys, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); FILMS = os.path.join(HERE, "..", "films"); sys.path.insert(0, FILMS)
from engine import cairo, text, text_w, wrap, rrect, INK, MUTED, BAD, OK, ACCENT, BLUE, VIOLET, ENERGY, LINE, mix, lerp
A5W, A5H, M = 419.53, 595.28, 22; CW = A5W - 2 * M; WHITE = (1, 1, 1); TAU = 2 * math.pi
def films(*dirs):
    """папки с рисунки от филмчетата"""
    for d in dirs: sys.path.append(os.path.join(FILMS, d))
def film_of(d):
    """film.py от дадена папка (в почти всички папки модулът се казва еднакво)"""
    import importlib
    p = os.path.join(FILMS, d); [sys.modules.pop(m, None) for m in ("film", "lines", "myth")]; sys.path.insert(0, p); m = importlib.import_module("film"); sys.path.append(p); return m
import engine as _E
def _runs(s):
    """на парчета: само знаците, които Nunito няма (∥ ∢ ⊥ △ …), са с другия шрифт"""
    import itertools; ok = _E._nunito_chars(); return ["".join(g) for _, g in itertools.groupby(s, lambda c: ord(c) in ok or c == " ")]
def text_w(cx, s, size, bold=True): return sum(_E.text_w(cx, r, size, bold) for r in _runs(s))
def T(cx, s, x, y, size=9.5, col=INK, align="l"):
    w = text_w(cx, s, size); x -= w / 2 if align == "c" else w if align == "r" else 0
    for r in _runs(s): x += text(cx, r, x, y, size, col, 1, "l")
    return w
def para(cx, s, x, y, w, size=9.5, col=INK, lead=1.27, align="l"):
    """текст с пренасяне; връща y след последния ред"""
    for l in wrap(cx, s, w, size): T(cx, l, x + (w / 2 if align == "c" else 0), y, size, col, align); y += size * lead
    return y
def title(cx, subj, name, sub="", size=17):
    cx.set_source_rgb(1, 1, 1); cx.paint(); T(cx, f"{subj} · 7 КЛАС · ПИЩОВ", M, M + 7, 8.5, ACCENT); y = M + 27
    for l in wrap(cx, name, CW, size): T(cx, l, M, y, size); y += size * 1.15
    y -= 4
    return para(cx, sub, M, y + 3, CW, 9.5, MUTED) if sub else y
def fill(cx, col, a=1.0, out=None, lw=1.0):
    cx.set_source_rgba(*col, a)
    if out: cx.fill_preserve(); cx.set_source_rgb(*out); cx.set_line_width(lw); cx.stroke()
    else: cx.fill()
def box(cx, x, y, w, h, col=INK, bg=0.06, r=8, lw=1.1, dash=None):
    cx.new_path(); rrect(cx, x, y, w, h, r); cx.set_source_rgba(*col, bg); cx.fill_preserve(); cx.set_source_rgb(*col); cx.set_line_width(lw); cx.set_dash(dash or []); cx.stroke(); cx.set_dash([])
def seg(cx, pts, col=INK, lw=1.2, dash=None):
    cx.new_path(); cx.set_line_cap(1); cx.set_line_join(1); [cx.line_to(*p) for p in pts]; cx.set_source_rgb(*col); cx.set_line_width(lw); cx.set_dash(dash or []); cx.stroke(); cx.set_dash([])
def head(cx, x, y, a, col, s=7):
    cx.new_path(); cx.move_to(x, y); [cx.line_to(x - s * math.cos(a + d), y - s * math.sin(a + d)) for d in (-.42, .42)]; cx.close_path(); cx.set_source_rgb(*col); cx.fill()
def arrow(cx, x0, y0, x1, y1, col=INK, lw=1.6, dash=None, s=7, at=1.0):
    """at — къде по линията е върхът на стрелката (1 = в края)"""
    a = math.atan2(y1 - y0, x1 - x0); e = .7 * s if at == 1 else 0; seg(cx, [(x0, y0), (x1 - e * math.cos(a), y1 - e * math.sin(a))], col, lw, dash); head(cx, lerp(x0, x1, at), lerp(y0, y1, at), a, col, s)
def dot(cx, x, y, r, col=INK): cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.set_source_rgb(*col); cx.fill()
def hatch(cx, x, y, w, h, col, step=5, lw=.8, up=True):
    """щрихи в текущия clip — разликата да личи и черно-бяло"""
    cx.new_path(); n = int((w + h) / step) + 1
    for i in range(n): a = x - h + i * step; (cx.move_to(a, y + h), cx.line_to(a + h, y)) if up else (cx.move_to(a, y), cx.line_to(a + h, y + h))
    cx.set_source_rgb(*col); cx.set_line_width(lw); cx.stroke()
def lead(cx, s, x, y, tx, ty, size=9, col=INK, align="l", bg=True):
    """означение: надпис (x, y) с тънка линия до мястото (tx, ty)"""
    w = text_w(cx, s, size); x0 = x if align == "l" else x - w if align == "r" else x - w / 2; ax = min(max(tx, x0), x0 + w); ay = y + 3 if ty > y else y - size * .85
    if ty < y + 2 and ty > y - size: ax, ay = (x0 - 2 if tx < x0 else x0 + w + 2), y - size * .33
    seg(cx, [(ax, ay), (tx, ty)], col, .8); dot(cx, tx, ty, 1.6, col)
    if bg: cx.new_path(); rrect(cx, x0 - 2.5, y - size * .9, w + 5, size * 1.25, 3); cx.set_source_rgba(1, 1, 1, .88); cx.fill()
    T(cx, s, x0, y, size, col)
def subs(cx, s, sub, x, y, size, col=INK): w = T(cx, s, x, y, size, col); return w + T(cx, sub, x + w, y + size * .22, size * .62, col)
def warn(cx, y, s, x=M, w=CW, h=None):
    """„Внимавай!“ — само за наистина типична грешка"""
    ls = wrap(cx, s, w - 20, 9.5); h = h or 21 + 12 * len(ls); box(cx, x, y, w, h, BAD, .07); T(cx, "Внимавай!", x + 10, y + 14, 10.5, BAD); [T(cx, l, x + 10, y + 27 + i * 12) for i, l in enumerate(ls)]; return y + h
def note(cx, y, s, x=M, w=CW):
    """📌 неточност в учебника"""
    ls = wrap(cx, s, w - 20, 9); h = 9 + 11.5 * len(ls); box(cx, x, y, w, h, VIOLET, .06, dash=[4, 2]); [T(cx, l, x + 10, y + 13 + i * 11.5, 9) for i, l in enumerate(ls)]; return y + h
def film(cx, x, y, s, fn, ox=0, oy=0):
    """рисунка от филмче (в пиксели) на мястото (x, y) с мащаб s"""
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.translate(-ox, -oy); cx.new_path(); fn(cx); cx.restore(); cx.new_path()
def frac(cx, a, b, x, y, size, col=INK):
    """дроб с център x и дробна черта на височина y"""
    w = max(text_w(cx, a, size), text_w(cx, b, size)) + 5; T(cx, a, x, y - max(3, size * (.27 if a in "qy" else .16)), size, col, "c"); T(cx, b, x, y + size * .92, size, col, "c"); seg(cx, [(x - w / 2, y), (x + w / 2, y)], col, max(.9, size * .08)); return w
def _parts(s): import re; return [p for p in re.split(r"(\{[^}]*\})", s) if p]
def ml_w(cx, s, size): return sum(max(text_w(cx, a, size * .82) for a in p[1:-1].split("|")) + 7 if p[0] == "{" else text_w(cx, p, size) for p in _parts(s))
def ml(cx, s, x, y, size=11, col=INK, align="l"):
    """математически ред: {a|b} е дроб; връща x след края"""
    w = ml_w(cx, s, size); x = x - w / 2 if align == "c" else x - w if align == "r" else x
    for p in _parts(s):
        if p[0] == "{": a, b = p[1:-1].split("|"); q = max(text_w(cx, a, size * .82), text_w(cx, b, size * .82)) + 7; frac(cx, a, b, x + q / 2, y - size * .34, size * .82, col); x += q
        else: x += T(cx, p, x, y, size, col)
    return x
def axis(cx, x0, x1, y, lo, hi, marks=(), step=1, size=9):
    """числова ос; marks = [(стойност, надпис, цвят)]"""
    X = lambda v: lerp(x0 + 12, x1 - 16, (v - lo) / (hi - lo)); arrow(cx, x0, y, x1, y, INK, 1.4, None, 6); v = lo
    while v <= hi: seg(cx, [(X(v), y - 3), (X(v), y + 3)], INK, 1); v += step
    for v, s, c in marks: dot(cx, X(v), y, 4.4, INK); dot(cx, X(v), y, 3.4, c); T(cx, s, X(v), y + 15, size + 1, c, "c")
    return X
def hop(cx, x0, x1, y, h, col=INK, lw=1.5, s=6, dash=None):
    """дъга от (x0, y) до (x1, y), височина h (минус = надолу), стрелка в края"""
    cx.new_path(); cx.move_to(x0, y); cx.curve_to(lerp(x0, x1, .2), y - h * 1.33, lerp(x0, x1, .8), y - h * 1.33, x1, y); cx.set_source_rgb(*col); cx.set_line_width(lw); cx.set_dash(dash or []); cx.stroke(); cx.set_dash([]); head(cx, x1, y, math.atan2(h * 1.33, .2 * (x1 - x0)), col, s)
def same(f, g, n=1):
    """двата израза дават едно и също при много стойности (n = брой букви)"""
    import itertools; from fractions import Fraction as F
    for v in itertools.product([F(-7, 3), F(-2), F(1, 2), F(3), F(5, 4)], repeat=n): assert f(*v) == g(*v), v
def tile(cx, s, x, y, w, h, col, size=13, bg=.16, out=None):
    """плочка с надпис в средата"""
    box(cx, x, y, w, h, col, bg, 5, 1.2); ml(cx, s, x + w / 2, y + h / 2 + size * .36, size, out or INK, "c")
def area(cx, pts, c, hat=None, k=.78, lw=1.4, step=7):
    """фигура (точки или (x, y, w, h)) с цвят; hat=True/False са щрихи нагоре/надолу"""
    if not isinstance(pts[0], (tuple, list)): x, y, w, h = pts; pts = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]; path = lambda: (cx.new_path(), [cx.line_to(*p) for p in pts], cx.close_path())
    cx.save(); path(); cx.clip_preserve(); cx.set_source_rgb(*mix(c, WHITE, k)); cx.fill(); hat is not None and hatch(cx, min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys), mix(c, WHITE, .45), step, .9, hat); cx.restore(); path(); cx.set_source_rgb(*INK); cx.set_line_width(lw); cx.set_line_join(1); cx.stroke()
def lab(cx, s, x, y, z=15, col=INK):
    """надпис с бяла подложка, центриран в (x, y)"""
    w = ml_w(cx, s, z) + 8; box(cx, x - w / 2, y - z * .72, w, z * 1.35, WHITE, .95, 3, .1); ml(cx, s, x, y + z * .34, z, col, "c")
def head_box(cx, y, h, t, c, bg=.04, x=None, w=None, z=12): x = M if x is None else x; box(cx, x, y, w or CW, h, c, bg, lw=1.4); T(cx, t, x + 10, y + 18, z, c)
def run(key, draw):
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True); p = os.path.join(out, key)
    def page(cx):
        b = draw(cx); cx.new_path(); T(cx, "uchko.bg", A5W - M, A5H - 9, 8.5, MUTED, "r"); return b
    s = cairo.PDFSurface(p + ".pdf", A5W, A5H); b = page(cairo.Context(s)); s.finish(); s = cairo.PDFSurface(p + "-A4x2.pdf", 2 * A5W, A5H); cx = cairo.Context(s)
    for i in range(2): cx.save(); cx.translate(i * A5W, 0); cx.rectangle(0, 0, A5W, A5H); cx.clip(); page(cx); cx.restore()
    cx.new_path(); seg(cx, [(A5W, 8), (A5W, A5H - 8)], (.75, .75, .75), .5, [3, 3]); s.finish()
    subprocess.run(["pdftoppm", "-r", "110", "-png", "-singlefile", p + ".pdf", p], check=True); print(key, "долу при", round(b), "от", round(A5H - 20), "" if b < A5H - 18 else "ИЗЛИЗА")
