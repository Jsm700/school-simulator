# Рисунки за „Условно наклонение“: герой (момче) и хора, балончета, предмети. Начало на координатите — ханшът (средата долу на тялото).
import math
from engine import *

SKIN = (0.98, 0.83, 0.70); CHEEK = (0.95, 0.55, 0.50)
BOY = dict(hair=(0.33, 0.20, 0.10), shirt=(0.16, 0.60, 0.60), pants=(0.22, 0.27, 0.42), kind="boy")
FRIEND = dict(hair=(0.85, 0.62, 0.25), shirt=(0.95, 0.60, 0.20), pants=(0.30, 0.30, 0.35), kind="boy2")
LADY = dict(hair=(0.55, 0.25, 0.15), shirt=(0.62, 0.30, 0.55), pants=(0.62, 0.30, 0.55), kind="lady")
DAD = dict(hair=(0.20, 0.15, 0.12), shirt=(0.35, 0.45, 0.70), pants=(0.25, 0.25, 0.30), kind="dad")
GRANDPA = dict(hair=(0.80, 0.80, 0.80), shirt=(0.55, 0.45, 0.35), pants=(0.35, 0.33, 0.30), kind="grandpa")
OUT = INK

SH = {"r": (30, -112), "l": (-30, -112)}

def _ik(S, P, L1=50, L2=48, bend=1):
    dx, dy = P[0] - S[0], P[1] - S[1]; d = max(1e-3, min(L1 + L2 - 0.5, math.hypot(dx, dy)))
    a = math.atan2(dy, dx); c = (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d); c = max(-1, min(1, c))
    b = a + bend * math.acos(c)
    E = (S[0] + L1 * math.cos(b), S[1] + L1 * math.sin(b))
    a2 = math.atan2(P[1] - E[1], P[0] - E[0])
    return E, (E[0] + L2 * math.cos(a2), E[1] + L2 * math.sin(a2)), a2

def _seg(cx, pts, col, k, w=14):
    cx.set_line_cap(1); cx.set_line_join(1)
    for lw, c in ((w + 5, OUT), (w, col)):
        cx.new_path(); cx.move_to(*pts[0])
        for p in pts[1:]: cx.line_to(*p)
        cx.set_source_rgba(*c, k); cx.set_line_width(lw); cx.stroke()

def _circle(cx, x, y, r, col, k, out=2.5):
    cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.set_source_rgba(*col, k); cx.fill_preserve()
    if out: cx.set_source_rgba(*OUT, k); cx.set_line_width(out); cx.stroke()
    else: cx.new_path()

def _arm(cx, side, hand, st, k, finger=None, bend=None, watch=False):
    S = SH[side]
    if bend is None: bend = -1 if side == "r" else 1
    E, Hh, a2 = _ik(S, hand, bend=bend)
    _seg(cx, [S, E, Hh], st["shirt"], k)
    if watch:
        _circle(cx, Hh[0] - 9 * math.cos(a2), Hh[1] - 9 * math.sin(a2), 7, (1, 1, 1), k, 2)
    _circle(cx, Hh[0], Hh[1], 9, SKIN, k, 2)
    if finger is not None:
        fa = a2 if finger is True else math.radians(finger)
        _seg(cx, [Hh, (Hh[0] + 16 * math.cos(fa), Hh[1] + 16 * math.sin(fa))], SKIN, k, 4)

def _face(cx, st, expr, k, look=(0, 0)):
    hx, hy = 0, -168
    lx, ly = look
    if expr in ("sleep", "yawn"):
        for sx in (-14, 14):
            cx.new_path(); cx.arc(hx + sx, hy - 2, 6, 0.2, math.pi - 0.2); cx.set_source_rgba(*OUT, k); cx.set_line_width(3); cx.stroke()
    else:
        for sx in (-14, 14): _circle(cx, hx + sx + lx, hy - 2 + ly, 4.5, OUT, k, 0)
    # вежди
    cx.set_line_width(3.5); cx.set_line_cap(1); cx.set_source_rgba(*OUT, k)
    for sx in (-14, 14):
        cx.new_path()
        if expr in ("frown", "sulk"):  # навъсени: вътрешният край надолу
            inner, outer = hx + sx * 0.4, hx + sx * 1.6
            cx.move_to(outer, hy - 20); cx.line_to(inner, hy - 12)
        elif expr == "think":
            cx.move_to(hx + sx - 7, hy - 16 - (4 if sx > 0 else 0)); cx.line_to(hx + sx + 7, hy - 18 - (4 if sx > 0 else 0))
        else:
            cx.arc(hx + sx, hy - 10, 9, math.pi * 1.2, math.pi * 1.8)
        cx.stroke()
    for sx in (-24, 24): _circle(cx, hx + sx, hy + 10, 6, CHEEK, 0.35 * k, 0)
    my = hy + 18; cx.set_line_width(3.5); cx.set_source_rgba(*OUT, k); cx.new_path()
    if expr in ("smile", "happy"):
        cx.arc(hx, my - 8, 12, 0.25 * math.pi, 0.75 * math.pi); cx.stroke()
    elif expr in ("frown", "sulk"):
        cx.arc(hx, my + 8, 10, 1.2 * math.pi, 1.8 * math.pi); cx.stroke()
    elif expr == "yawn":
        cx.save(); cx.translate(hx, my + 1); cx.scale(1, 1.3); cx.arc(0, 0, 7, 0, 2 * math.pi); cx.restore()
        cx.set_source_rgba(0.55, 0.15, 0.15, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    elif expr == "open":
        cx.arc(hx, my - 2, 8, 0, math.pi); cx.close_path(); cx.set_source_rgba(0.55, 0.15, 0.15, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    else:  # neutral, think, sleep
        cx.move_to(hx - 7, my); cx.line_to(hx + 7, my - (2 if expr == "think" else 0)); cx.stroke()

def _hair_back(cx, st, k):
    hx, hy = 0, -168
    if st["kind"] == "lady":
        _circle(cx, hx, hy - 46, 17, st["hair"], k)                       # кок
        cx.new_path(); cx.arc(hx, hy + 2, 46, math.pi * 0.95, math.pi * 2.05); cx.line_to(hx + 44, hy + 30); cx.line_to(hx - 44, hy + 30); cx.close_path()
        cx.set_source_rgba(*st["hair"], k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()

def _hair_front(cx, st, k):
    hx, hy = 0, -168
    kind = st["kind"]; cx.set_source_rgba(*st["hair"], k)
    if kind == "grandpa":
        for sx in (-1, 1):
            cx.new_path(); cx.arc(hx + sx * 36, hy - 4, 11, 0, 2 * math.pi); cx.set_source_rgba(*st["hair"], k); cx.fill()
        # очила и мустак
        cx.set_line_width(2.5); cx.set_source_rgba(*OUT, k)
        for sx in (-14, 14): cx.new_path(); cx.arc(hx + sx, hy - 2, 10, 0, 2 * math.pi); cx.stroke()
        cx.new_path(); cx.move_to(hx - 4, hy - 3); cx.line_to(hx + 4, hy - 3); cx.stroke()
        cx.new_path(); cx.move_to(hx - 16, hy + 14); cx.curve_to(hx - 8, hy + 6, hx + 8, hy + 6, hx + 16, hy + 14); cx.curve_to(hx + 6, hy + 12, hx - 6, hy + 12, hx - 16, hy + 14)
        cx.set_source_rgba(*st["hair"], k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(1.5); cx.stroke()
        return
    cx.new_path()
    if kind == "lady":
        cx.arc(hx, hy - 4, 41, math.pi * 1.02, math.pi * 1.98); cx.curve_to(hx + 30, hy - 26, hx - 10, hy - 30, hx - 40, hy - 10)
    elif kind == "boy2":
        cx.save(); cx.scale(-1, 1)
        cx.arc(hx, hy - 2, 42, math.pi * 1.0, math.pi * 2.0); cx.line_to(hx + 40, hy - 14)
        cx.curve_to(hx + 20, hy - 22, hx + 5, hy - 34, hx - 10, hy - 22); cx.curve_to(hx - 22, hy - 30, hx - 34, hy - 20, hx - 42, hy - 6)
        cx.restore()
    else:  # boy, dad
        cx.arc(hx, hy - 2, 42, math.pi * 1.0, math.pi * 2.0); cx.line_to(hx + 40, hy - 14)
        cx.curve_to(hx + 20, hy - 22, hx + 5, hy - 34, hx - 10, hy - 22); cx.curve_to(hx - 22, hy - 30, hx - 34, hy - 20, hx - 42, hy - 6)
    cx.close_path(); cx.set_source_rgba(*st["hair"], k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()

def person(cx, x, y, s, k, st=BOY, expr="smile", arms=None, look=(0, 0), legs=True, flip=False, tilt=0):
    """arms = {"r": dict(hand=(x,y), finger=None|True|ъгъл, bend=±1, watch=bool), "l": ...}; липсващата ръка виси"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s)
    arms = arms or {}
    a = {"r": dict(hand=(40, -22)), "l": dict(hand=(-40, -22))}; a.update(arms)
    if legs:
        for sx in (-1, 1):
            _seg(cx, [(sx * 15, -6), (sx * 18, 82)], st["pants"], k, 17)
            cx.new_path(); cx.save(); cx.translate(sx * 24, 88); cx.scale(1.6, 1); cx.arc(0, 0, 9, 0, 2 * math.pi); cx.restore()
            cx.set_source_rgba(*OUT, k); cx.fill()
    if st["kind"] == "lady" and legs:  # пола
        cx.new_path(); cx.move_to(-36, -40); cx.line_to(36, -40); cx.line_to(46, 40); cx.line_to(-46, 40); cx.close_path()
        cx.set_source_rgba(*st["shirt"], k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    # тяло
    cx.new_path(); rrect(cx, -36, -128, 72, 132, 22); cx.set_source_rgba(*st["shirt"], k); cx.fill_preserve()
    cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    # врат, глава
    cx.save(); cx.translate(0, -128); cx.rotate(math.radians(tilt)); cx.translate(0, 128)
    cx.new_path(); cx.rectangle(-9, -136, 18, 12); cx.set_source_rgba(*SKIN, k); cx.fill()
    _hair_back(cx, st, k)
    _circle(cx, 0, -168, 40, SKIN, k)
    for sx in (-1, 1): _circle(cx, sx * 40, -166, 7, SKIN, k, 2)  # уши
    _circle(cx, 0, -168, 40, SKIN, k, 0)
    _hair_front(cx, st, k); _face(cx, st, expr, k, look)
    cx.restore()
    for side in ("l", "r"):
        d = a[side]; _arm(cx, side, d["hand"], st, k, d.get("finger"), d.get("bend"), d.get("watch", False))
    cx.restore()

# ---------- балончета ----------
def dream(cx, x, y, w, h, tail, k, col=VIOLET):
    """пунктирно балонче (мечта/възможност); tail = точка над главата"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y, w, h, 36); cx.set_source_rgba(1, 1, 1, 0.95 * k); cx.fill_preserve()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); cx.set_dash([12, 9]); cx.stroke(); cx.set_dash([])
    if tail[1] > y + h: bx, by = (x + w * 0.25 if tail[0] < x + w / 2 else x + w * 0.75), y + h + 6
    else: bx, by = (x - 6 if tail[0] < x else x + w + 6), y + h * 0.7
    rs = (11, 8, 5) if min(w, h) > 90 else (7, 5, 3)
    for i, r in enumerate(rs):
        f = 0.12 + i * 0.3; px, py = lerp(bx, tail[0], f), lerp(by, tail[1], f)
        cx.new_path(); cx.arc(px, py, r, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve()
        cx.set_source_rgba(*col, k); cx.set_line_width(3); cx.set_dash([5, 4]); cx.stroke(); cx.set_dash([])

def say(cx, x, y, w, h, s, k, col=INK, size=26, tail="l", tail_to=None):
    """плътно балонче с реч"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y, w, h, 20); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve()
    cx.set_source_rgba(*col, 0.8 * k); cx.set_line_width(3.5); cx.stroke()
    if tail_to:
        bx = x + w * (0.25 if tail == "l" else 0.75)
        cx.new_path(); cx.move_to(bx - 14, y + h - 2); cx.line_to(*tail_to); cx.line_to(bx + 14, y + h - 2)
        cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*col, 0.8 * k); cx.stroke()
        cx.new_path(); cx.move_to(bx - 12, y + h - 1); cx.line_to(bx + 12, y + h - 1); cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(5); cx.stroke()
    if s:
        ls = wrap(cx, s, w - 30, size)
        for i, ln in enumerate(ls): text(cx, ln, x + w / 2, y + h / 2 + size * 0.36 + (i - (len(ls) - 1) / 2) * (size + 6), size, col, k, "c")

# ---------- предмети ----------
def book(cx, x, y, w, k, open_=True, col=(0.80, 0.25, 0.25), dashed=False, old=False):
    if k <= 0: return
    h = w * 0.62
    if dashed: cx.set_dash([8, 6])
    if open_:
        for sx in (-1, 1):
            cx.new_path(); cx.move_to(x, y + h * 0.1); cx.curve_to(x + sx * w * 0.2, y - h * 0.05, x + sx * w * 0.4, y, x + sx * w * 0.5, y + h * 0.05)
            cx.line_to(x + sx * w * 0.5, y + h); cx.curve_to(x + sx * w * 0.35, y + h * 0.9, x + sx * w * 0.15, y + h * 0.92, x, y + h)
            cx.close_path(); cx.set_source_rgba(1, 1, 1, k if not dashed else 0.6 * k); cx.fill_preserve()
            cx.set_source_rgba(*(col if dashed else OUT), k); cx.set_line_width(2.5); cx.stroke()
            for i in range(3):
                yy = y + h * (0.32 + i * 0.18); cx.new_path(); cx.move_to(x + sx * w * 0.1, yy); cx.line_to(x + sx * w * 0.4, yy)
                cx.set_source_rgba(*MUTED, 0.6 * k); cx.set_line_width(2); cx.stroke()
    else:
        c = (0.55, 0.38, 0.22) if old else col
        cx.new_path(); rrect(cx, x - w / 2, y, w, h * 1.3, 6); cx.set_source_rgba(*c, k); cx.fill_preserve()
        cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
        cx.new_path(); cx.rectangle(x - w / 2 + 8, y + 4, 6, h * 1.3 - 8); cx.set_source_rgba(*OUT, 0.35 * k); cx.fill()
        if old:
            for i in range(2):
                cx.new_path(); cx.rectangle(x - w * 0.25, y + h * (0.35 + 0.3 * i), w * 0.55, 5); cx.set_source_rgba(0.85, 0.7, 0.35, k); cx.fill()
            cx.new_path(); cx.move_to(x + w / 2 - 14, y); cx.line_to(x + w / 2, y + 14); cx.line_to(x + w / 2, y); cx.close_path()
            cx.set_source_rgba(*PAPER, k); cx.fill()
    cx.set_dash([])

def clock(cx, x, y, r, k, hour=12, minute=0):
    if k <= 0: return
    for sx in (-1, 1): _circle(cx, x + sx * r * 0.7, y - r * 0.85, r * 0.3, ACCENT, k, 2)
    _circle(cx, x, y, r, (1, 1, 1), k, 3)
    cx.set_line_cap(1); cx.set_source_rgba(*OUT, k)
    for ang, L, lw in ((hour % 12 * 30 + minute * 0.5, 0.5, 4), (minute * 6, 0.75, 3)):
        a = math.radians(ang - 90); cx.new_path(); cx.move_to(x, y); cx.line_to(x + r * L * math.cos(a), y + r * L * math.sin(a)); cx.set_line_width(lw); cx.stroke()

def desk(cx, x, y, w, k):
    cx.new_path(); rrect(cx, x, y, w, 22, 6); cx.set_source_rgba(0.72, 0.52, 0.32, k); cx.fill_preserve()
    cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.rectangle(x + 10, y + 22, w - 20, 70); cx.set_source_rgba(0.62, 0.43, 0.26, k); cx.fill_preserve()
    cx.set_source_rgba(*OUT, k); cx.stroke()

def window(cx, x, y, w, h, k):
    cx.new_path(); cx.rectangle(x, y, w, h); cx.set_source_rgba(0.70, 0.86, 0.97, k); cx.fill_preserve()
    cx.set_source_rgba(*OUT, k); cx.set_line_width(4); cx.stroke()
    cx.new_path(); cx.move_to(x + w / 2, y); cx.line_to(x + w / 2, y + h); cx.move_to(x, y + h / 2); cx.line_to(x + w, y + h / 2); cx.set_line_width(3); cx.stroke()
    for cx0, cy0 in ((x + w * 0.25, y + h * 0.25),):
        for dx, r in ((-12, 10), (0, 14), (14, 10)): _circle(cx, cx0 + dx, cy0, r, (1, 1, 1), k, 0)

def sun(cx, x, y, r, k, t=0):
    if k <= 0: return
    cx.set_source_rgba(0.98, 0.78, 0.15, k); cx.set_line_width(r * 0.12); cx.set_line_cap(1)
    for i in range(10):
        a = i * math.pi / 5 + t * 0.5; cx.new_path(); cx.move_to(x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a)); cx.line_to(x + r * 1.6 * math.cos(a), y + r * 1.6 * math.sin(a)); cx.stroke()
    _circle(cx, x, y, r, (0.98, 0.78, 0.15), k, 0)

def beach(cx, x, y, w, h, k, t=0):
    """плаж в правоъгълник (x, y, w, h)"""
    if k <= 0: return
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 24); cx.clip()
    cx.set_source_rgba(0.75, 0.90, 1.0, k); cx.paint()
    sun(cx, x + w * 0.78, y + h * 0.25, h * 0.12, k, t)
    sea = y + h * 0.55
    cx.new_path(); cx.move_to(x, sea)
    for i in range(int(w // 20) + 2): cx.line_to(x + i * 20, sea + 5 * math.sin(i * 1.3 + t * 2))
    cx.line_to(x + w, y + h); cx.line_to(x, y + h); cx.close_path(); cx.set_source_rgba(0.20, 0.55, 0.85, k); cx.fill()
    cx.new_path(); cx.move_to(x, y + h * 0.78); cx.curve_to(x + w * 0.3, y + h * 0.70, x + w * 0.6, y + h * 0.82, x + w, y + h * 0.74)
    cx.line_to(x + w, y + h); cx.line_to(x, y + h); cx.close_path(); cx.set_source_rgba(0.96, 0.85, 0.55, k); cx.fill()
    # чадър
    ux, uy = x + w * 0.25, y + h * 0.48
    cx.new_path(); cx.move_to(ux, uy); cx.line_to(ux + 6, y + h * 0.9); cx.set_source_rgba(*OUT, k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); cx.arc(ux, uy, h * 0.18, math.pi, 2 * math.pi); cx.close_path(); cx.set_source_rgba(*BAD, k); cx.fill_preserve()
    cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    cx.restore()

def bed(cx, x, y, w, k, t=0):
    """легло с момче, което спи; x, y = горе вляво"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y + 40, w, 50, 10); cx.set_source_rgba(0.62, 0.43, 0.26, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); rrect(cx, x - 6, y - 10, 22, 110, 8); cx.set_source_rgba(0.62, 0.43, 0.26, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.stroke()
    cx.new_path(); rrect(cx, x + 20, y + 10, 70, 34, 14); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.stroke()
    # глава
    cx.save(); cx.translate(x + 62, y + 14); cx.scale(0.42, 0.42); cx.translate(0, 168)
    _circle(cx, 0, -168, 40, SKIN, k); _hair_front(cx, BOY, k); _face(cx, BOY, "sleep", k); cx.restore()
    cx.new_path(); rrect(cx, x + 70, y + 18, w - 74, 34, 14); cx.set_source_rgba(0.45, 0.65, 0.95, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.stroke()
    for i in range(3):
        ph = (t * 0.6 + i / 3) % 1
        text(cx, "z", x + 80 + ph * 50 + i * 4, y - ph * 50, 18 + 10 * ph, VIOLET, k * (1 - ph) * 1.5)

def puzzle(cx, x, y, w, h, col, k, knob="r", notch=None, r=30):
    """парче пъзел: knob = страна с издатина, notch = страна с вдлъбнатина"""
    cy = y + h / 2
    cx.new_path(); cx.move_to(x, y); cx.line_to(x + w, y)
    if knob == "r": cx.line_to(x + w, cy - r); cx.arc(x + w, cy, r, -math.pi / 2, math.pi / 2)
    cx.line_to(x + w, y + h); cx.line_to(x, y + h)
    if notch == "l": cx.line_to(x, cy + r); cx.arc_negative(x, cy, r, math.pi / 2, -math.pi / 2)
    cx.close_path()
    cx.set_source_rgba(*mix(col, (1, 1, 1), 0.88), k); cx.fill_preserve(); cx.set_source_rgba(*col, k); cx.set_line_width(4); cx.stroke()

def salt(cx, x, y, k):
    cx.new_path(); rrect(cx, x - 12, y - 34, 24, 34, 6); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); rrect(cx, x - 12, y - 42, 24, 12, 5); cx.set_source_rgba(0.75, 0.75, 0.78, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.stroke()
    for dx in (-5, 0, 5): _circle(cx, x + dx, y - 37, 1.5, OUT, k, 0)

def bench(cx, x, y, w, k):
    cx.new_path(); rrect(cx, x, y, w, 14, 4); cx.set_source_rgba(0.62, 0.43, 0.26, k); cx.fill_preserve(); cx.set_source_rgba(*OUT, k); cx.set_line_width(2.5); cx.stroke()
    for dx in (14, w - 24): cx.new_path(); cx.rectangle(x + dx, y + 14, 10, 40); cx.set_source_rgba(*OUT, k); cx.fill()
