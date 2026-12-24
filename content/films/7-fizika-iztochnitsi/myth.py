# „Мит или факт?“ за „Източници на напрежение“ — m1 (кукичка след увода), m2 (пак твърдението, после разкритието); звук audio_v4. Лимоните и телефонът.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, ".."))
from engine import *
from myth_common import with_question, seg_sync, ask_signs, reveal_signs, qmark, put, ap, circ, glow
from light import tag

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Източници на електрично напрежение"
SEG = {
 "m1": [(0.0, 1.44, "Мит или факт?"), (2.04, 5.36, "Няколко лимона стигат, за да заредиш телефона си."), (6.12, 8.94, "Запомни какво мислиш, в края ще разберем.")],
 "m2": [(1.04, 2.65, "мит или факт?"), (7.09, 7.63, "Мит!"), (8.05, 9.25, "Един лимон"), (9.59, 12.21, "с две различни метални пластинки"), (12.71, 14.95, "дава под един волт напрежение"),
        (15.27, 16.67, "и съвсем слаб ток."), (17.19, 19.00, "Няколко лимона заедно"), (19.33, 21.01, "палят малка светлинка,"), (21.56, 24.71, "но за телефон ще ти трябват стотици лимони.")]}
CLAIM = "Няколко лимона стигат, за да заредиш телефона си"
S = seg_sync(SEG)
LEM, LEMD, LEML = (0.99, 0.84, 0.18), (0.72, 0.55, 0.05), (1.0, 0.93, 0.50)
COP, ZN = (0.80, 0.45, 0.22), (0.70, 0.73, 0.78)

def lemon(cx, x, y, r, k, rot=0.0, plates=1.0):
    """лимон (r = половин дължина); пластинките стърчат отгоре: мед вляво, цинк вдясно"""
    if k <= 0 or r < 1: return
    cx.save(); cx.translate(x, y); cx.scale(r / 100, r / 100); cx.set_line_join(1)
    if plates > 0:
        for px, col in ((-42, COP), (42, ZN)):
            up = 60 * (1 - plates); cx.new_path(); cx.rectangle(px - 11, -122 - up, 22, 100); cx.set_source_rgba(*col, k * plates); cx.fill_preserve(); cx.set_source_rgba(*mix(col, INK, .5), k * plates); cx.set_line_width(3); cx.stroke()
    cx.rotate(rot); cx.new_path(); cx.move_to(-104, 0); cx.curve_to(-96, -14, -88, -22, -80, -34); cx.curve_to(-50, -78, 50, -78, 80, -34); cx.curve_to(88, -22, 98, -14, 110, 0)
    cx.curve_to(98, 14, 88, 22, 80, 34); cx.curve_to(50, 78, -50, 78, -80, 34); cx.curve_to(-88, 22, -96, 14, -104, 0); cx.close_path()
    cx.set_source_rgba(*LEM, k); cx.fill_preserve(); cx.set_source_rgba(*LEMD, k); cx.set_line_width(4); cx.stroke()
    cx.save(); cx.translate(-22, -26); cx.rotate(-.15); cx.scale(40, 13); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*LEML, .9 * k); cx.fill()
    if r > 40:
        for dx, dy in ((30, 20), (52, -4), (8, 38), (-34, 26), (-58, 6), (62, 22), (-10, 12)): circ(cx, dx, dy, 2.6, LEMD, .45 * k)
    cx.restore()
def tops(x, y, r): return (x - .42 * r, y - 1.12 * r), (x + .42 * r, y - 1.12 * r)

def cord(cx, pts, k, col=INK, lw=4):
    """жичка — изтегля се по дължина"""
    if k <= 0: return
    L = [math.dist(a, b) for a, b in zip(pts, pts[1:])]; left = sum(L) * min(1, k)
    cx.new_path(); cx.move_to(*pts[0]); cx.set_line_join(1); cx.set_line_cap(1)
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        f = min(1, left / l) if l else 1; cx.line_to(lerp(a[0], b[0], f), lerp(a[1], b[1], f)); left -= l
        if left <= 0: break
    cx.set_source_rgba(*col, 1); cx.set_line_width(lw); cx.stroke()

def phone(cx, x, y, h, k, lvl=0.06, red=1.0):
    """телефон с празна батерия на екрана; (x, y) = средата; red — мига"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(h / 240, h / 240)
    cx.new_path(); rrect(cx, -62, -120, 124, 240, 18); cx.set_source_rgba(0.16, 0.19, 0.25, k); cx.fill()
    cx.new_path(); rrect(cx, -53, -104, 106, 208, 8); cx.set_source_rgba(0.86, 0.93, 0.98, k); cx.fill(); circ(cx, 0, -112, 3, (.5, .55, .6), k)
    cx.new_path(); rrect(cx, -34, -24, 62, 34, 6); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke(); cx.rectangle(30, -14, 6, 14); cx.fill()
    cx.new_path(); cx.rectangle(-30, -20, max(3, 54 * lvl), 26); cx.set_source_rgba(*BAD, k * red); cx.fill()
    text(cx, "1%", -2, 46, 26, BAD, k, "c"); cx.restore()

def table(cx, x0, x1, y, k):
    for x in (x0 + 34, x1 - 54): cx.new_path(); cx.rectangle(x, y + 20, 20, 700 - y - 20); cx.set_source_rgba(0.55, 0.38, 0.23, k); cx.fill()
    cx.new_path(); rrect(cx, x0, y, x1 - x0, 24, 6); cx.set_source_rgba(0.70, 0.50, 0.31, k); cx.fill()

# ---------- m1 ----------
def scene_myth(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    table(cx, 50, 800, 470, ap(t, T["m1"][0] - 0.5)); X, Y, R = (145, 295, 445), 418, 66
    tl = S(T, "m1", 1, "няколко") - .15; tp = S(T, "m1", 1, "телефона")
    text(cx, CLAIM, 640, 168, 36, VIOLET, ap(t, S(T, "m1", 1) - .1), "c")
    for i, x in enumerate(X): put(cx, x, Y, ap(t, tl + i * .28, .4), lambda c, k: lemon(c, 0, 0, R, k))
    put(cx, 680, 350, ap(t, S(T, "m1", 1, "стигат")), lambda c, k: phone(c, 0, 0, 236, k, red=1 if t < tp else .45 + .55 * math.cos((t - tp) * 5) ** 2))
    kw = ap(t, S(T, "m1", 1, "заредиш"), .9)
    for i in range(2): (_, a), (b, _) = tops(X[i], Y, R), tops(X[i + 1], Y, R); cord(cx, [a, (a[0], 320), (b[0], 320), b], min(1, kw * 2))
    a, b = tops(X[0], Y, R)[0], tops(X[2], Y, R)[1]
    cord(cx, [b, (b[0], 300), (560, 300), (560, 440), (618, 440)], kw * 2 - 1); cord(cx, [a, (a[0], 215), (590, 215), (590, 420), (618, 420)], kw * 2 - 1, BAD)
    ask_signs(cx, t, T["m1"][0], 910, 1140, 700)
    put(cx, 1025, 290, ap(t, S(T, "m1", 2)), lambda c, k: qmark(c, 0, 0, k), sc=2.0)

# ---------- m2 ----------
PILE = []                                        # купчината: редове отдолу нагоре
for row in range(14):
    n = 15 - row
    for i in range(n): PILE.append((1052 + (i - (n - 1) / 2) * 28 + (row * 7 + i * 5) % 9 - 4, 690 - row * 21, ((i * 37 + row * 53) % 100) / 100 * 2.6 - 1.3))

def _reveal(cx, t, T):
    from film import meter, lamp
    header(cx, SUBJ, TITLE, "Мит или факт?")
    cx.save(); cx.new_path(); cx.rectangle(0, 107, W, H); cx.clip()
    # един лимон: пластинки, под един волт, слаб ток
    x, y, r = 210, 390, 122; kp = ap(t, S(T, "m2", 3, "метални") - .5, .6)
    put(cx, x, y, ap(t, S(T, "m2", 2) - .1), lambda c, k: lemon(c, 0, 0, r, k, plates=kp)); a, b = tops(x, y, r)
    text(cx, "мед", a[0] - 26, 290, 28, COP, kp, "r"); text(cx, "цинк", b[0] + 24, 290, 28, mix(ZN, INK, .45), kp)
    kv = ap(t, S(T, "m2", 4) - .2, .8)
    cord(cx, [b, (b[0], 215), (436, 215)], kv); cord(cx, [a, (a[0], 150), (560, 150), (560, 215), (504, 215)], kv, BAD)
    put(cx, 470, 215, ap(t, S(T, "m2", 4) - .1), lambda c, k: meter(c, 0, 0, k, "0,9 V" if t > S(T, "m2", 4, "един") else ""))
    put(cx, 470, 385, ap(t, S(T, "m2", 5, "слаб") - .1), lambda c, k: tag(c, "слаб ток", 0, 0, k, BLUE, 38))
    # няколко лимона „заедно палят“ светлинка — на второто „няколко лимона“, свързани един след друг
    ts = S(T, "m2", 6, "заедно"); X, Y, R = (105, 235, 365), 645, 52
    for i, q in enumerate(X): put(cx, q, Y, ap(t, ts - .15 + i * .22, .35), lambda c, k: lemon(c, 0, 0, R, k))
    kc = ap(t, ts + .55, .5); up = Y - 1.12 * R - 22
    for i in range(2): (_, p), (q, _) = tops(X[i], Y, R), tops(X[i + 1], Y, R); cord(cx, [p, (p[0], up), (q[0], up), q], kc)
    p, q = tops(X[0], Y, R)[0], tops(X[2], Y, R)[1]; cord(cx, [q, (q[0], up), (520, up), (520, 625)], kc); cord(cx, [p, (p[0], up - 24), (560, up - 24), (560, 625)], kc, BAD)
    put(cx, 540, 645, ap(t, ts + .3), lambda c, k: lamp(c, 0, 0, k, .85 * ap(t, S(T, "m2", 7, "палят") + .3, .5), 26))
    # за телефон — стотици
    put(cx, 1052, 430, ap(t, S(T, "m2", 8, "телефон") - .15), lambda c, k: phone(c, 0, 0, 210, k))
    tt = S(T, "m2", 8, "трябват")
    for i, (px, py, a_) in enumerate(PILE):
        f = max(0, min(1, (t - tt - i * .0125) / .32))
        if f > 0: lemon(cx, px, lerp(-30, py, f * f), 23, 1, a_, 0)
    put(cx, 745, 470, ap(t, S(T, "m2", 8, "стотици")), lambda c, k: tag(c, "стотици!", 0, 0, k, ACCENT, 44))
    reveal_signs(cx, t, S(T, "m2", 1), False, 960, 1110, 285); cx.restore()

scene_reveal = with_question(scene_myth, _reveal, "m1", "m2", 3.04, 6.36, 2.04)
