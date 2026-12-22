# „Мит или факт?“ за „Царство Гъби“ — m1 (кукичка след увода), m2 (разкритие преди обобщението). Гъбата великан в Орегон.
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, ".."))
from forest import *
from myth_common import with_question, shift, seg_sync, ask_signs, reveal_signs, qmark, put, ap, circ
from usa_shape import USA, OREGON

SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Царство Гъби"
SEG = {
 "m1": [(0.0, 1.49, "Мит или факт?"), (1.99, 4.82, "Най-големият жив организъм на Земята"), (5.20, 6.60, "не е синият кит,"), (7.09, 7.70, "а гъба."), (8.76, 11.4, "Запомни какво мислиш, в края ще разберем.")],
 "m2": [(0.0, 2.2, "А сега: мит или факт?"), (3.11, 3.60, "Факт!"),
        (3.86, 13.09, "В една гора в Орегон, в Америка, живее гъба, чийто мицел се простира под земята на почти десет квадратни километра."),
        (13.70, 16.27, "Това са повече от хиляда футболни игрища."), (16.71, 21.8, "Отгоре виждаш само малки гъбки, а всичко останало е скрито в почвата.")]}
OFF = 5.85      # в края звучи m2_q.wav: въпросът се повтаря преди отговора
SEG["m2"] = shift(SEG["m2"], OFF, 1); S = seg_sync(SEG)
GOLD, GOLDD = (0.98, 0.76, 0.16), (0.75, 0.50, 0.05)
SEA, WHALE, WHALE_B = (0.36, 0.62, 0.86), (0.27, 0.45, 0.66), (0.80, 0.88, 0.94)

def crown(cx, x, y, w, k):
    """корона; (x, y) = средата на долния ръб"""
    if k <= 0: return
    h = w * 0.62
    cx.new_path(); cx.move_to(x - w / 2, y)
    for px, py in ((-0.56, -0.8), (-0.26, -0.42), (0, -1), (0.26, -0.42), (0.56, -0.8), (0.5, 0)): cx.line_to(x + px * w, y + py * h)
    cx.close_path(); cx.set_line_join(1); cx.set_source_rgba(*GOLD, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    for px, py in ((-0.56, -0.8), (0, -1), (0.56, -0.8)): circle(cx, x + px * w, y + py * h, w * 0.055, (0.86, 0.28, 0.24), k, 2)

def globe_top(cx, x, y, r, k):
    if k <= 0: return
    cx.save(); cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.set_source_rgba(*SEA, k); cx.fill_preserve(); cx.clip()
    for dx, dy, rx, ry, rot in ((-250, -270, 120, 60, -.5), (-150, -345, 70, 30, -.2), (90, -330, 130, 55, .2), (230, -250, 110, 60, .6), (-40, -240, 80, 34, 0)):
        ellipse(cx, x + dx, y + dy, rx, ry, (0.45, 0.70, 0.40), k, 0, rot)
    cx.restore(); cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke()

def pedestal(cx, x, y, k):
    """(x, y) = земята; горе е на y − 130"""
    if k <= 0: return
    for w, y0, h in ((190, -28, 34), (140, -108, 82), (176, -132, 26)):
        cx.new_path(); rrect(cx, x - w / 2, y + y0, w, h, 5); cx.set_source_rgba(0.93, 0.91, 0.87, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
    text(cx, "1", x, y - 45, 58, GOLDD, k, "c")

def whale(cx, x, y, s, k, spout=0.0):
    """син кит, гледа наляво; (x, y) = средата на тялото, дължина около 600"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.set_line_join(1); cx.set_line_cap(1)
    if spout > 0:
        cx.set_source_rgba(*SEA, k); cx.set_line_width(7)
        for sg in (-1, -0.35, 0.35, 1): cx.new_path(); cx.move_to(-170, -76); cx.curve_to(-170, -76 - 60 * spout, -170 + 20 * sg, -76 - 80 * spout, -170 + 52 * sg * spout, -76 - (74 - 22 * abs(sg)) * spout); cx.stroke()
    def body():
        cx.new_path(); cx.move_to(-300, 0); cx.curve_to(-290, -70, -190, -84, -90, -76); cx.curve_to(60, -66, 170, -34, 246, -22)
        cx.curve_to(262, -52, 286, -70, 318, -78); cx.curve_to(312, -46, 300, -24, 282, -8); cx.curve_to(302, 6, 314, 26, 318, 52); cx.curve_to(284, 42, 262, 26, 246, 6)
        cx.curve_to(150, 34, 40, 70, -90, 74); cx.curve_to(-210, 76, -300, 60, -300, 0); cx.close_path()
    body(); cx.set_source_rgba(*WHALE, k); cx.fill()
    cx.save(); body(); cx.clip()
    cx.new_path(); cx.move_to(-310, 14); cx.curve_to(-200, 30, -60, 36, 170, 14); cx.line_to(170, 120); cx.line_to(-310, 120); cx.close_path(); cx.set_source_rgba(*WHALE_B, k); cx.fill()
    cx.set_source_rgba(*WHALE, 0.55 * k); cx.set_line_width(3)
    for i in range(4): cx.new_path(); cx.move_to(-290 + 14 * i, 28 + i * 11); cx.curve_to(-200, 44 + i * 10, -100, 50 + i * 8, 30 - 22 * i, 44 + i * 7); cx.stroke()
    cx.restore()
    body(); cx.set_source_rgba(*INK, k); cx.set_line_width(4 / max(s, .2)); cx.stroke()
    cx.new_path(); cx.move_to(-110, 34); cx.curve_to(-90, 70, -60, 108, -14, 122); cx.curve_to(-20, 90, -36, 54, -62, 30); cx.close_path(); cx.set_source_rgba(*mix(WHALE, INK, 0.2), k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3.5); cx.stroke()
    circ(cx, -226, -8, 8, (1, 1, 1), k); circ(cx, -228, -8, 5, INK, k)
    cx.restore()

def honey(cx, x, y, h, k, lean=0.0):
    """дребна горска гъбка (пънчушка)"""
    if k <= 0 or h <= 1: return
    cx.save(); cx.translate(x, y); cx.rotate(lean); cx.scale(h / 50, h / 50)
    cx.new_path(); cx.move_to(-4, 2); cx.line_to(-3, -34); cx.line_to(3, -34); cx.line_to(4, 2); cx.close_path(); cx.set_source_rgba(*STEM, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
    cx.new_path(); cx.move_to(-19, -30); cx.curve_to(-17, -48, -6, -52, 0, -52); cx.curve_to(6, -52, 17, -48, 19, -30); cx.curve_to(8, -26, -8, -26, -19, -30); cx.close_path()
    cx.set_source_rgba(0.86, 0.60, 0.24, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke(); cx.restore()

def pitch(cx, x, y, w, h, k):
    """футболно игрище отгоре"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); q = max(0.05, pop(k)); cx.scale(q, q); a = min(1, k * 2)
    cx.new_path(); cx.rectangle(-w / 2, -h / 2, w, h); cx.set_source_rgba(0.33, 0.62, 0.32, a); cx.fill()
    cx.set_source_rgba(1, 1, 1, 0.85 * a); cx.set_line_width(1.8)
    cx.new_path(); cx.rectangle(-w / 2 + 4, -h / 2 + 4, w - 8, h - 8); cx.stroke()
    cx.new_path(); cx.move_to(0, -h / 2 + 4); cx.line_to(0, h / 2 - 4); cx.stroke(); cx.new_path(); cx.arc(0, 0, h * 0.17, 0, 2 * math.pi); cx.stroke()
    for sg in (-1, 1): cx.new_path(); cx.rectangle(sg * (w / 2 - 4) - (9 if sg > 0 else 0), -h * 0.2, 9, h * 0.4); cx.stroke()
    cx.restore()

def usa_map(cx, x, y, w, h, k, ko):
    if k <= 0: return
    cx.new_path(); rrect(cx, x, y, w, h, 16); cx.set_source_rgba(0.80, 0.90, 0.97, k); cx.fill_preserve(); cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(6); cx.stroke()
    q = 0.78; sc = min((w - 36) / (58.5 * q), (h - 30) / 25.5)
    P = lambda lo, la: (x + w / 2 + (lo + 95.8) * q * sc, y + h / 2 - (la - 37.2) * sc)
    for pts, col, a, lw in ((USA, (0.97, 0.93, 0.82), k, 2.5), (OREGON, ACCENT, ko, 2.5)):
        cx.new_path()
        for p in pts: cx.line_to(*P(*p))
        cx.close_path(); cx.set_source_rgba(*col, a); cx.fill_preserve(); cx.set_source_rgba(*INK, a); cx.set_line_width(lw); cx.set_line_join(1); cx.stroke()
    a, b = P(-116.4, 42.9); text(cx, "Орегон", a + 8, b + 4, 25, INK, ko)

# ---------- m1 ----------
def scene_myth(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    t0 = T["m1"][0]; X = 330
    ke = ap(t, S(T, "m1", 1) - 0.3); globe_top(cx, X, 1020, 430, ke)
    pedestal(cx, X, 596, ap(t, S(T, "m1", 1, "жив")))
    crown(cx, X, 330 - 90 * (1 - ap(t, S(T, "m1", 1, "организъм"), 0.4)), 96, ap(t, S(T, "m1", 1, "организъм"), 0.3))
    tk = S(T, "m1", 2); f = ap(t, tk - 0.15, 0.9)
    whale(cx, lerp(1240, 880, f), 300, 0.98, f, ap(t, tk + 0.95, 0.4))
    tg = S(T, "m1", 3); kg = ap(t, tg, 0.45)
    if kg > 0: honey(cx, X, 463, 104 * pop(kg), 1)
    ask_signs(cx, t, t0, 900, 1130, 706)
    put(cx, 690, 610, ap(t, S(T, "m1", 4)), lambda c, k: qmark(c, 0, 0, k), sc=1.5)

# ---------- m2 ----------
GY, C_MY = 330, FUN
def _reveal(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    cx.save(); cx.rectangle(0, 106, 1280, 614); cx.clip()
    sky(cx, 1, GY); far_trees(cx, GY, 0.55)
    kmy = ease(ap(t, S(T, "m2", 2, "мицел"), 3.2)); th = S(T, "m2", 4, "всичко"); kg = ap(t, S(T, "m2", 4, "скрито"), 0.6)
    soil(cx, GY, 1, clear=0.35 * ap(t, S(T, "m2", 2, "мицел"), 1.0))
    tp = S(T, "m2", 3, "хиляда"); nx, ny = 14, 5     # игрищата лягат на вълна отляво надясно, под мицела
    for i in range(nx):
        for j in range(ny): pitch(cx, 56 + i * 90, 462 + j * 58, 78, 48, ap(t, tp + i * 0.075, 0.3))
    cx.save(); cx.rectangle(0, GY, 1280, 720 - GY); cx.clip()     # мицелът остава под земята
    for i, x0 in enumerate((640, 170, 1110)):
        mycelium(cx, x0, GY + 4, (1150, 760, 760)[i], 1, kmy if i == 0 else ease(max(0, min(1, kmy * 1.5 - 0.5))), (4, 3, 3)[i], 11 + 6 * i, HYPHA, 6, aspect=0.55, glow=kg)
    cx.restore()
    grass_line(cx, GY, 1)
    for x, s in ((468, 172), (590, 186), (715, 176), (828, 164)): tree(cx, x, GY + 2, s, 1)
    tm = S(T, "m2", 4, "малки")
    for i, (x, h, l) in enumerate(((412, 34, -.1), (434, 26, .15), (530, 36, 0), (642, 28, -.12), (664, 38, .08), (772, 34, 0), (882, 30, -.1), (904, 38, .1))):
        honey(cx, x, GY + 3, 1.25 * h * pop(ap(t, tm + i * 0.09, 0.35)), 1, l)
    usa_map(cx, 40, 128, 330, 178, ap(t, S(T, "m2", 2, "гора") - 0.2), ap(t, S(T, "m2", 2, "Орегон")))
    reveal_signs(cx, t, S(T, "m2", 1), True, 968, 1118, GY + 6)
    put(cx, 330, 392, ap(t, S(T, "m2", 2, "десет") - 0.2), lambda c, k: tag(c, "≈ 10 km²", 0, 0, k, C_MY, 40))
    put(cx, 860, 392, ap(t, tp - 0.1), lambda c, k: tag(c, "> 1000 футболни игрища", 0, 0, k, (0.20, 0.48, 0.22), 36))
    cx.restore()

scene_reveal = with_question(scene_myth, _reveal, "m1", "m2", 2.61, 8.31, 1.99)
