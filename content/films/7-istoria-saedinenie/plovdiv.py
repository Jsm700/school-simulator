# Нарисувани елементи за „Съединението“: Пловдив на зазоряване, конакът, войници, четници, управителят, князът, знамена, иконки
import math, os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(_D, "..", "7-bel-uslovno"))
from engine import *
import art
from art import SKIN

UNIF = (0.20, 0.32, 0.24); RED = (0.80, 0.16, 0.14); GOLD = (0.92, 0.72, 0.18); SILVER = (0.80, 0.82, 0.86)
SOLDIER = dict(hair=(0.2, 0.15, 0.1), shirt=UNIF, pants=(0.15, 0.15, 0.18), kind="boy")
CHETNIK = dict(hair=(0.15, 0.1, 0.08), shirt=(0.93, 0.90, 0.82), pants=(0.36, 0.25, 0.16), kind="boy")
GOV = dict(hair=(0.15, 0.12, 0.1), shirt=(0.14, 0.14, 0.18), pants=(0.14, 0.14, 0.18), kind="dad")
PRINCE = dict(hair=(0.30, 0.20, 0.12), shirt=(0.16, 0.22, 0.42), pants=(0.16, 0.22, 0.42), kind="dad")

def _lt(cx, x, y, s, flip=False):
    cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s)

def cap(cx, x, y, s, k, col=UNIF, flip=False):
    _lt(cx, x, y, s, flip)
    cx.new_path(); rrect(cx, -44, -224, 88, 32, 8); cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.rectangle(-44, -200, 88, 7); cx.set_source_rgba(*RED, k); cx.fill()
    cx.new_path(); cx.move_to(8, -194); cx.line_to(56, -186); cx.set_source_rgba(*INK, k); cx.set_line_width(6); cx.stroke()
    cx.restore()

def sabre(cx, x, y, s, k, flip=False, raised=0.0):
    """сабя на колана (raised=0) или вдигната нагоре (raised=1) — в дясната ръка"""
    _lt(cx, x, y, s, flip); cx.set_line_cap(1)
    if raised <= 0:
        for lw, c in ((9, INK), (5, SILVER)):
            cx.new_path(); cx.move_to(-30, -20); cx.curve_to(-40, 20, -46, 50, -36, 86); cx.set_source_rgba(*c, k); cx.set_line_width(lw); cx.stroke()
        cx.new_path(); cx.move_to(-42, -24); cx.line_to(-18, -16); cx.set_source_rgba(*GOLD, k); cx.set_line_width(7); cx.stroke()
    else:
        hx, hy = 80, -175
        for lw, c in ((9, INK), (5, SILVER)):
            cx.new_path(); cx.move_to(hx, hy); cx.curve_to(hx + 10, hy - 50, hx + 30, hy - 90, hx + 55, hy - 120); cx.set_source_rgba(*c, k); cx.set_line_width(lw); cx.stroke()
        cx.new_path(); cx.move_to(hx - 12, hy - 4); cx.line_to(hx + 12, hy + 4); cx.set_source_rgba(*GOLD, k); cx.set_line_width(7); cx.stroke()
    cx.restore()

def soldier(cx, x, y, s, k, step=0.0, cheer=0.0, flip=False, look=(2, 0)):
    if k <= 0: return
    by = y - abs(math.sin(step)) * 6 * s
    arms = {"r": dict(hand=(80, -175))} if cheer > 0 else {"r": dict(hand=(40, -22 + 10 * math.sin(step)))}
    art.person(cx, x, by, s, k, SOLDIER, "open" if cheer > 0 else "neutral", look=look, arms=arms, flip=flip)
    # колан
    _lt(cx, x, by, s, flip); cx.new_path(); cx.rectangle(-36, -34, 72, 10); cx.set_source_rgba(*INK, k); cx.fill(); cx.restore()
    sabre(cx, x, by, s, k, flip, 1.0 if cheer > 0 else 0.0)
    cap(cx, x, by, s, k, flip=flip)

def kalpak(cx, x, y, s, k, lift=0.0, flip=False):
    _lt(cx, x, y, s, flip)
    cx.translate(0, -lift * 60)
    cx.new_path(); rrect(cx, -40, -256, 80, 62, 16); cx.set_source_rgba(0.12, 0.10, 0.09, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    for i in range(5):
        cx.new_path(); cx.arc(-30 + i * 15, -252, 6, math.pi, 2 * math.pi); cx.set_source_rgba(0.25, 0.22, 0.20, k); cx.fill()
    cx.restore()

def rifle(cx, x, y, s, k, flip=False):
    _lt(cx, x, y, s, flip); cx.set_line_cap(1)
    for lw, c in ((13, INK), (9, (0.50, 0.32, 0.16))):
        cx.new_path(); cx.move_to(42, -10); cx.line_to(22, -150); cx.set_source_rgba(*c, k); cx.set_line_width(lw); cx.stroke()
    cx.new_path(); cx.move_to(22, -150); cx.line_to(12, -230); cx.set_source_rgba(0.25, 0.25, 0.28, k); cx.set_line_width(6); cx.stroke()
    cx.restore()

def chetnik(cx, x, y, s, k, step=0.0, cheer=0.0, flip=False, look=(-2, 0)):
    if k <= 0: return
    by = y - abs(math.sin(step)) * 6 * s
    if cheer <= 0: rifle(cx, x, by, s, k, flip)
    arms = {"l": dict(hand=(-50, -212))} if cheer > 0 else {"r": dict(hand=(34, -95), bend=1)}
    art.person(cx, x, by, s, k, CHETNIK, "open" if cheer > 0 else "neutral", look=look, arms=arms, flip=flip)
    _lt(cx, x, by, s, flip)
    cx.new_path(); cx.rectangle(-36, -40, 72, 16); cx.set_source_rgba(*RED, k); cx.fill()             # пояс
    cx.new_path(); cx.move_to(-36, -124); cx.line_to(-14, -124); cx.line_to(-24, -40); cx.line_to(-36, -40); cx.close_path()   # елек
    cx.move_to(36, -124); cx.line_to(14, -124); cx.line_to(24, -40); cx.line_to(36, -40); cx.close_path()
    cx.set_source_rgba(0.40, 0.26, 0.14, k); cx.fill()
    cx.restore()
    if cheer > 0:  # калпакът във вдигнатата ръка
        hx, hy = (-50, -212) if not flip else (50, -212)
        kalpak(cx, x + hx * s, by + (hy - 22) * s + 225 * 0.9 * s, s * 0.9, k)
    else:
        kalpak(cx, x, by, s, k, 0, flip)

def fez(cx, x, y, s, k):
    """фес; (x, y) = основата на главата при s=1"""
    _lt(cx, x, y, s)
    cx.new_path(); cx.move_to(-30, -200); cx.line_to(30, -200); cx.line_to(22, -246); cx.line_to(-22, -246); cx.close_path()
    cx.set_source_rgba(*RED, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.move_to(0, -246); cx.curve_to(10, -246, 20, -236, 26, -214); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke()
    cx.restore()

def governor(cx, x, y, s, k, look=(0, 0)):
    if k <= 0: return
    art.person(cx, x, y, s, k, GOV, "frown", look=look, arms={"r": dict(hand=(18, -60)), "l": dict(hand=(-18, -60))})
    fez(cx, x, y, s, k)

def prince(cx, x, y, s, k, wave=0.0):
    if k <= 0: return
    hx = 85 + 15 * math.sin(wave * 8)
    art.person(cx, x, y, s, k, PRINCE, "smile", arms={"r": dict(hand=(hx, -205))}, legs=False)
    _lt(cx, x, y, s)
    for sx in (-1, 1):
        cx.new_path(); rrect(cx, sx * 36 - 16, -130, 32, 12, 4); cx.set_source_rgba(*GOLD, k); cx.fill()
    cx.new_path(); cx.move_to(0, -124); cx.line_to(0, -20); cx.set_source_rgba(*GOLD, k); cx.set_line_width(4); cx.stroke()
    for i in range(4): cx.new_path(); cx.arc(0, -110 + i * 24, 3.5, 0, 2 * math.pi); cx.set_source_rgba(*GOLD, k); cx.fill()
    cx.new_path(); cx.move_to(-16, -150); cx.curve_to(-8, -158, 8, -158, 16, -150); cx.curve_to(6, -153, -6, -153, -16, -150)   # мустак
    cx.set_source_rgba(*PRINCE["hair"], k); cx.fill()
    cx.restore()

# ---------- Пловдив ----------
def sky(cx, t0, t, k=1.0):
    f = max(0.0, min(1.0, (t - t0) / 12))
    top = mix((0.98, 0.62, 0.42), (0.55, 0.78, 0.96), f); bot = mix((1.0, 0.86, 0.62), (0.86, 0.94, 1.0), f)
    g = cairo.LinearGradient(0, 106, 0, 540); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    cx.rectangle(0, 106, 1280, 434); cx.set_source(g); cx.fill()
    sy = lerp(470, 200, f); cx.new_path(); cx.arc(1080, sy, 42, 0, 2 * math.pi); cx.set_source_rgba(1.0, 0.88, 0.45, 0.9); cx.fill()

def hills(cx):
    for (x, w, h, c) in ((120, 260, 160, 0.72), (380, 200, 120, 0.66), (900, 300, 170, 0.70), (1150, 220, 110, 0.64)):
        cx.new_path(); cx.move_to(x - w / 2, 540); cx.curve_to(x - w / 4, 540 - h, x + w / 4, 540 - h, x + w / 2, 540); cx.close_path()
        cx.set_source_rgb(c * 0.85, c * 0.82, c); cx.fill()
    for i in range(18):  # къщички по склоновете
        x = 40 + i * 70; y = 520 - 30 * abs(math.sin(i * 1.7))
        cx.new_path(); cx.rectangle(x, y, 26, 18); cx.set_source_rgb(0.92, 0.88, 0.82); cx.fill()
        cx.new_path(); cx.move_to(x - 3, y); cx.line_to(x + 13, y - 11); cx.line_to(x + 29, y); cx.close_path(); cx.set_source_rgb(0.75, 0.38, 0.28); cx.fill()

def ground(cx):
    cx.rectangle(0, 540, 1280, 180); cx.set_source_rgb(0.90, 0.85, 0.76); cx.fill()
    cx.set_source_rgba(0.75, 0.68, 0.58, 0.6); cx.set_line_width(1.5)
    for r in range(6):
        y = 552 + r * 28
        for i in range(-1, 30):
            x = i * 48 + (24 if r % 2 else 0); cx.new_path(); rrect(cx, x + 3, y, 42, 22, 8); cx.stroke()

def conak(cx, x, yb, k, door=0.0):
    """двуетажният конак; x = среда, yb = основата; връща (x на вратата, y на балкона, връх на покрива)"""
    W1, H1, W2, H2 = 340, 120, 380, 112
    cx.new_path(); cx.rectangle(x - W1 / 2, yb - H1, W1, H1); cx.set_source_rgba(0.97, 0.95, 0.90, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    y2 = yb - H1 - H2
    cx.new_path(); cx.rectangle(x - W2 / 2, y2, W2, H2); cx.set_source_rgba(0.98, 0.93, 0.80, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    for i in range(5):  # греди под чардака
        xx = x - W2 / 2 + 20 + i * (W2 - 40) / 4; cx.new_path(); cx.move_to(xx, yb - H1); cx.line_to(xx + 14, yb - H1 + 22); cx.set_source_rgba(0.45, 0.30, 0.18, k); cx.set_line_width(5); cx.stroke()
    ry = y2 - 70
    cx.new_path(); cx.move_to(x - W2 / 2 - 30, y2 + 4); cx.line_to(x - 60, ry); cx.line_to(x + 60, ry); cx.line_to(x + W2 / 2 + 30, y2 + 4); cx.close_path()
    cx.set_source_rgba(0.78, 0.33, 0.22, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    for i in range(1, 4):
        yy = lerp(y2 + 4, ry, i / 4); cx.new_path(); cx.move_to(x - lerp(W2 / 2 + 30, 60, i / 4), yy); cx.line_to(x + lerp(W2 / 2 + 30, 60, i / 4), yy)
        cx.set_source_rgba(0.60, 0.22, 0.15, k); cx.set_line_width(2); cx.stroke()
    def win(wx, wy, w=40, h=52):
        cx.new_path(); cx.rectangle(wx - w / 2, wy, w, h); cx.set_source_rgba(0.45, 0.62, 0.78, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
        cx.new_path(); cx.move_to(wx, wy); cx.line_to(wx, wy + h); cx.move_to(wx - w / 2, wy + h / 2); cx.line_to(wx + w / 2, wy + h / 2); cx.stroke()
    for dx in (-140, -80, 80, 140): win(x + dx, y2 + 30)
    for dx in (-120, 120): win(x + dx, yb - H1 + 36)
    # врата
    cx.new_path(); cx.move_to(x - 34, yb); cx.line_to(x - 34, yb - 70); cx.arc(x, yb - 70, 34, math.pi, 2 * math.pi); cx.line_to(x + 34, yb); cx.close_path()
    cx.set_source_rgba(*mix((0.48, 0.30, 0.16), (0.10, 0.08, 0.06), door), k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    # балкон (среда на горния етаж)
    by = y2 + 82
    cx.new_path(); cx.rectangle(x - 46, y2 + 14, 92, 68); cx.set_source_rgba(0.30, 0.22, 0.16, k); cx.fill()
    cx.new_path(); cx.rectangle(x - 60, by, 120, 12); cx.set_source_rgba(0.45, 0.30, 0.18, k); cx.fill()
    return x, by, ry

def flagpole(cx, x, ytop, ybase, k):
    cx.new_path(); cx.move_to(x, ybase); cx.line_to(x, ytop); cx.set_source_rgba(0.35, 0.30, 0.25, k); cx.set_line_width(5); cx.stroke()
    cx.new_path(); cx.arc(x, ytop - 4, 6, 0, 2 * math.pi); cx.set_source_rgba(*GOLD, k); cx.fill()

def flag(cx, x, y, w, h, kind, k, t):
    """развяващо се знаме; (x, y) = горе до пилона"""
    if k <= 0: return
    def wy(u): return 5 * math.sin(u * 5 - t * 4) * u
    if kind == "bg":
        cols = ((1, 1, 1), (0.0, 0.59, 0.43), (0.84, 0.15, 0.12))
        for i, c in enumerate(cols):
            cx.new_path(); n = 16
            for j in range(n + 1): u = j / n; cx.line_to(x + u * w, y + i * h / 3 + wy(u))
            for j in range(n, -1, -1): u = j / n; cx.line_to(x + u * w, y + (i + 1) * h / 3 + wy(u))
            cx.close_path(); cx.set_source_rgba(*c, k); cx.fill()
    else:
        cx.new_path(); n = 16
        for j in range(n + 1): u = j / n; cx.line_to(x + u * w, y + wy(u))
        for j in range(n, -1, -1): u = j / n; cx.line_to(x + u * w, y + h + wy(u))
        cx.close_path(); cx.set_source_rgba(*RED, k); cx.fill()
        mx, my = x + w * 0.42, y + h / 2 + wy(0.42)
        cx.new_path(); cx.arc(mx, my, h * 0.28, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.fill()
        cx.new_path(); cx.arc(mx + h * 0.08, my, h * 0.23, 0, 2 * math.pi); cx.set_source_rgba(*RED, k); cx.fill()
        star(cx, mx + h * 0.30, my, h * 0.11, (1, 1, 1), k)
    # контур
    cx.new_path(); n = 16
    for j in range(n + 1): u = j / n; cx.line_to(x + u * w, y + wy(u))
    for j in range(n, -1, -1): u = j / n; cx.line_to(x + u * w, y + h + wy(u))
    cx.close_path(); cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(1.5); cx.stroke()

def star(cx, x, y, r, col, k):
    cx.new_path()
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.42; a = -math.pi / 2 + i * math.pi / 5
        cx.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    cx.close_path(); cx.set_source_rgba(*col, k); cx.fill()

def manifest(cx, x, y, w, h, k):
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y, w, h, 8); cx.set_source_rgba(0.98, 0.94, 0.82, k); cx.fill_preserve(); cx.set_source_rgba(0.55, 0.42, 0.25, k); cx.set_line_width(3); cx.stroke()
    for yy in (y, y + h):
        cx.new_path(); rrect(cx, x - 8, yy - 9, w + 16, 18, 9); cx.set_source_rgba(0.85, 0.74, 0.52, k); cx.fill_preserve(); cx.set_source_rgba(0.55, 0.42, 0.25, k); cx.stroke()
    text(cx, "МАНИФЕСТ", x + w / 2, y + 48, 26, INK, k, "c")
    for i in range(3): cx.new_path(); cx.rectangle(x + 28, y + 70 + i * 16, w - 56, 4); cx.set_source_rgba(0.55, 0.42, 0.25, 0.45 * k); cx.fill()
    text(cx, "Княз Александър I", x + w / 2, y + h - 22, 18, INK, k, "c")
    cx.new_path(); cx.arc(x + w - 34, y + h - 54, 20, 0, 2 * math.pi); cx.set_source_rgba(*RED, k); cx.fill()
    star(cx, x + w - 34, y + h - 54, 10, (0.95, 0.75, 0.70), k)

# ---------- малки иконки (за изброяване в карета) ----------
def icon(cx, kind, x, y, k, s=1.0):
    """иконка с център (x, y), размер ~ 30·s"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.set_line_cap(1); cx.set_line_join(1)
    if kind == "fez_chain":
        cx.new_path(); cx.move_to(-14, 10); cx.line_to(10, 10); cx.line_to(6, -12); cx.line_to(-10, -12); cx.close_path()
        cx.set_source_rgba(*RED, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
        cx.new_path(); cx.move_to(-2, -12); cx.curve_to(4, -12, 8, -8, 9, 0); cx.set_line_width(2.5); cx.stroke()
        for i in range(2):
            cx.save(); cx.translate(13 + i * 8, 6 - i * 2); cx.rotate(0.6 * (1 if i else -1)); cx.scale(1, 0.6); cx.new_path(); cx.arc(0, 0, 5, 0, 2 * math.pi); cx.restore()
            cx.set_source_rgba(0.45, 0.45, 0.48, k); cx.set_line_width(2.5); cx.stroke()
    elif kind == "crown":
        cx.new_path(); cx.move_to(-15, 10); cx.line_to(-15, -6); cx.line_to(-8, 2); cx.line_to(0, -12); cx.line_to(8, 2); cx.line_to(15, -6); cx.line_to(15, 10); cx.close_path()
        cx.set_source_rgba(*GOLD, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
        for px in (-15, 0, 15): cx.new_path(); cx.arc(px, -12 if px == 0 else -6, 3, 0, 2 * math.pi); cx.set_source_rgba(*RED, k); cx.fill()
    elif kind == "gov":
        cx.new_path(); cx.move_to(-16, -4); cx.line_to(0, -14); cx.line_to(16, -4); cx.close_path(); cx.set_source_rgba(0.85, 0.85, 0.88, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
        for px in (-11, -4, 3, 10): cx.new_path(); cx.rectangle(px, -3, 4, 12); cx.set_source_rgba(0.85, 0.85, 0.88, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(1.5); cx.stroke()
        cx.new_path(); cx.rectangle(-16, 9, 32, 4); cx.set_source_rgba(*INK, k); cx.fill()
    elif kind == "sabres":
        for sg in (-1, 1):
            for lw, c in ((6, INK), (3.5, SILVER)):
                cx.new_path(); cx.move_to(sg * 12, 12); cx.curve_to(sg * 4, 0, -sg * 4, -8, -sg * 14, -14); cx.set_source_rgba(*c, k); cx.set_line_width(lw); cx.stroke()
            cx.new_path(); cx.move_to(sg * 6, 10); cx.line_to(sg * 16, 6); cx.set_source_rgba(*GOLD, k); cx.set_line_width(4); cx.stroke()
    elif kind == "map":
        cx.new_path(); cx.move_to(-15, -6); cx.line_to(-4, -12); cx.line_to(12, -8); cx.line_to(16, 4); cx.line_to(6, 12); cx.line_to(-12, 9); cx.close_path()
        cx.set_source_rgba(0.98, 0.83, 0.40, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.set_dash([4, 3]); cx.stroke(); cx.set_dash([])
    elif kind == "crescent":
        cx.new_path(); rrect(cx, -16, -11, 32, 22, 3); cx.set_source_rgba(*RED, k); cx.fill()
        cx.new_path(); cx.arc(-3, 0, 7, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.fill()
        cx.new_path(); cx.arc(-1, 0, 6, 0, 2 * math.pi); cx.set_source_rgba(*RED, k); cx.fill()
        star(cx, 7, 0, 4, (1, 1, 1), k)
    elif kind == "fez_man":
        cx.new_path(); cx.arc(0, 14, 13, math.pi, 2 * math.pi); cx.set_source_rgba(*GOV["shirt"], k); cx.fill()
        cx.new_path(); cx.arc(0, -1, 8, 0, 2 * math.pi); cx.set_source_rgba(*SKIN, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(1.5); cx.stroke()
        cx.new_path(); cx.move_to(-7, -7); cx.line_to(7, -7); cx.line_to(5, -16); cx.line_to(-5, -16); cx.close_path(); cx.set_source_rgba(*RED, k); cx.fill()
    cx.restore()
