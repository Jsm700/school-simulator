# Филмче „Електрично съпротивление“ (7 кл., физика, Клет, урок 6)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES
from seg_common import make_W

# говорните отрязъци на новите реплики (audio_v11)
W = make_W(LINES, {
 "a1": [(0.0, 0.54, "Здравей!"), (1.12, 4.45, "Свързваме една и съща батерия първо с къс проводник,"), (4.81, 6.51, "а после с два пъти по-дълъг."), (6.91, 8.70, "Амперметърът показва,"), (8.78, 9.90, "че през дългия"), (10.39, 13.00, "тече два пъти по-слаб ток."), (13.45, 13.91, "Защо?")],
 "c1": [(0.04, 1.70, "Единицата е ом,"), (2.11, 4.78, "в чест на немския физик Георг Ом."), (5.37, 8.03, "Пише се с гръцката буква омега."), (8.51, 9.70, "При напрежение"), (10.01, 10.95, "един волт"), (11.41, 13.07, "и ток един ампер"), (13.52, 15.91, "съпротивлението е точно един"), (16.14, 16.41, "ом.")],
 "c2": [(0.05, 0.38, "Пример:"), (0.96, 1.88, "волтметърът"), (2.26, 4.76, "показва шест волта върху лампата."), (5.13, 6.18, "Амперметърът"), (6.41, 7.01, "показва"), (7.15, 8.25, "половин ампер."), (8.78, 10.29, "Шест, делено на половина,"), (10.71, 11.38, "е дванайсет."), (11.98, 14.22, "Съпротивлението е дванайсет ома.")],
 "m1": [(0.0, 1.59, "Внимавай с единиците."), (1.90, 7.93, "Някой е сметнал съпротивлението при шест волта и петстотин милиампера така:"), (8.52, 10.53, "шест, делено на петстотин."), (11.13, 12.83, "Получил е съвсем малко число."), (13.36, 13.84, "Грешно!")],
 "m2": [(0.0, 2.07, "Първо превръщаш в основни единици:"), (2.27, 4.09, "петстотин милиампера"), (4.32, 5.66, "са половин ампер."), (6.29, 7.92, "Шест, делено на половина"), (8.36, 9.19, "дванайсет ома.")]})

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Физика и астрономия · 7. клас", "Електрично съпротивление"
GREY = (0.70, 0.72, 0.76)

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)

def pause_icon(cx, x, y, s, a):
    cx.set_source_rgba(*VIOLET, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()



def prob_box(cx, s, k, y=118, h=104, size=21):
    if k <= 0: return
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, 80, y, 1120, h, 16); cx.fill()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(2); rrect(cx, 80, y, 1120, h, 16); cx.stroke()
    for i, ln in enumerate(wrap(cx, s, 1070, size)): text(cx, ln, 105, y + 30 + i * (size + 8), size, INK, k, bold=False)

def step(cx, n, s, y, k, col=VIOLET):
    if k <= 0: return
    cx.set_source_rgba(*col, k); cx.arc(110, y - 8, 17, 0, 2 * math.pi); cx.fill(); text(cx, str(n), 110, y, 22, (1, 1, 1), k, "c")
    text(cx, s, 140, y, 26, INK, k)

# ---------- 1. Четирите стъпки ----------
def scene_steps(cx, t, T):
    header(cx, SUBJ, TITLE, "Четирите стъпки")
    text(cx, "задача с думи  →  уравнение", 640, 175, 44, BLUE, ap(t, 0.2), "c")
    S = [("Неизвестното и ограничението за него", "i2", 0.1), ("Изрази останалото чрез него → уравнение", "i2", 0.55), ("Реши уравнението", "i3", 0.05), ("Провери ограничението и отговори на въпроса", "i3", 0.35)]
    for i, (s, lid, f) in enumerate(S):
        k = ap(t, at(T, lid, f))
        if k <= 0: continue
        y = 240 + i * 100
        cx.set_source_rgba(1, 1, 1, k); rrect(cx, 140, y, 1000, 80, 18); cx.fill()
        cx.set_source_rgba(*VIOLET, k); cx.set_line_width(3); rrect(cx, 140, y, 1000, 80, 18); cx.stroke()
        cx.arc(190, y + 40, 22, 0, 2 * math.pi); cx.fill(); text(cx, str(i + 1), 190, y + 50, 28, (1, 1, 1), k, "c")
        text(cx, s, 240, y + 52, 32, INK, k)

# ---------- 2. Митко и Тошко ----------
def scene_mitko(cx, t, T):
    header(cx, SUBJ, TITLE, "Решена задача")
    prob_box(cx, "Митко и Тошко събират пари. Парите на Тошко са 2/5 от парите на Митко. Ако Митко даде 6 € на Тошко, парите на Тошко ще станат 2/3 от парите на Митко. По колко е събрал всеки?", ap(t, 0.2))
    step(cx, 1, "x € — парите на Митко;  x > 6", 262, ap(t, at(T, "m2", 0.15)))
    k = ap(t, at(T, "m3", 0.1))
    if k > 0:
        X0, Y0, cw, rh = 300, 285, [190, 230, 280], 46
        cols = [("", "в началото", "след това")]
        rows = [("Митко", "x", "x − 6", "m3", 0.75, "m4", 0.1), ("Тошко", "2/5 x", "2/5 x + 6", "m3", 0.85, "m4", 0.5)]
        xs = [X0, X0 + cw[0], X0 + cw[0] + cw[1]]
        cx.set_source_rgba(*LINE, k); cx.set_line_width(2)
        for r in range(4): cx.move_to(X0, Y0 + r * rh); cx.line_to(X0 + sum(cw), Y0 + r * rh)
        for c in range(4): xx = X0 + sum(cw[:c]); cx.move_to(xx, Y0); cx.line_to(xx, Y0 + 3 * rh)
        cx.stroke()
        text(cx, "в началото", xs[1] + cw[1] / 2, Y0 + 31, 22, MUTED, k, "c"); text(cx, "след това", xs[2] + cw[2] / 2, Y0 + 31, 22, MUTED, k, "c")
        cells = {("Митко", 0): [("x", {"c": BLUE})], ("Митко", 1): [("x − 6", {"c": ACCENT})],
                 ("Тошко", 0): [("§2|5", {"c": BLUE}), ("x", {"c": BLUE})], ("Тошко", 1): [("§2|5", {"c": ACCENT}), ("x + 6", {"c": ACCENT})]}
        for i, (nm, a, b, l1, f1, l2, f2) in enumerate(rows):
            y = Y0 + (i + 1) * rh + 32
            text(cx, nm, xs[0] + cw[0] / 2, y, 24, INK, k, "c")
            eq(cx, A(cells[(nm, 0)], ap(t, at(T, l1, f1))), xs[1] + cw[1] / 2, y - 2, 26, t, gap=4)
            eq(cx, A(cells[(nm, 1)], ap(t, at(T, l2, f2))), xs[2] + cw[2] / 2, y - 2, 26, t, gap=4)
        step(cx, 2, "", 345, k)
    k = ap(t, at(T, "m5", 0.45))
    if k > 0:
        eq(cx, A([("§2|5", {}), ("x + 6", {}), ("=", {}), ("§2|3", {}), ("(x − 6)", {})], k), 640, 490, 40, t, gap=8)
    k = ap(t, at(T, "m6", 0.2))
    if k > 0:
        step(cx, 3, "· 15:   6x + 90 = 10x − 60   →   x = 37,5", 560, k)
    k = ap(t, at(T, "m7", 0.05))
    if k > 0:
        step(cx, 4, "37,5 > 6  ✓", 610, k, OK)
        kk = ap(t, at(T, "m7", 0.55))
        cx.set_source_rgba(*OK, 0.12 * kk); rrect(cx, 380, 625, 820, 62, 18); cx.fill()
        text(cx, "Митко: 37,5 €   ·   Тошко: 2/5 · 37,5 = 15 €", 790, 666, 28, OK, kk, "c")

# ---------- 3. Дара ----------
def scene_dara(cx, t, T):
    header(cx, SUBJ, TITLE, "Провери ограничението!")
    prob_box(cx, "Дара има няколко картички. Ако даде 6 на Вальо и после си купи 2 пъти повече, отколкото е имала в началото, ще има 6 картички. Колко картички е имала?", ap(t, 0.2), h=80)
    step(cx, 1, "x — картичките в началото;  x > 6", 250, ap(t, at(T, "d2", 0.05)))
    k = ap(t, at(T, "d2", 0.4))
    eq(cx, A(E("x − 6 + 2x  =  6"), k), 640, 320, 44, t)
    eq(cx, A(E("3x  =  12"), ap(t, at(T, "d2", 0.75))), 640, 380, 40, t)
    k = ap(t, at(T, "d2", 0.85))
    eq(cx, A([("x = 4", {"c": BLUE})], k), 640, 440, 46, t)
    k = ap(t, at(T, "d3", 0.05))
    if k > 0:
        eq(cx, A([("4 > 6", {"c": BAD}), ("?", {"c": BAD})], k), 640, 510, 48, t, gap=6)
        text(cx, "НЕ!", 820, 512, 48, BAD, ap(t, at(T, "d3", 0.15)), "c")
        kk = ap(t, at(T, "d3", 0.5))
        cx.set_source_rgba(*BAD, 0.12 * kk); rrect(cx, 240, 560, 800, 100, 20); cx.fill()
        text(cx, "Коренът не става — задачата няма решение.", 640, 605, 30, BAD, kk, "c")
        text(cx, "Дара е сгрешила сметката.", 640, 642, 24, INK, ap(t, at(T, "d3", 0.6)), "c")

# ---------- 4. Спри и реши ----------
def pause_icon(cx, x, y, s, a):
    cx.set_source_rgba(*VIOLET, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()


def wire(cx, pts, k, col=INK, lw=4):
    cx.set_source_rgba(*col, k); cx.set_line_width(lw); cx.move_to(*pts[0])
    for p in pts[1:]: cx.line_to(*p)
    cx.stroke()

def battery_v(cx, x, y, k, label="", lsize=26):
    """батерия на вертикален проводник при (x, y): дълга тънка (+) отгоре, къса дебела (−) отдолу"""
    cx.set_source_rgba(*PAPER, k); cx.rectangle(x - 40, y - 14, 80, 28); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.move_to(x - 34, y - 10); cx.line_to(x + 34, y - 10); cx.stroke()
    cx.set_line_width(10); cx.move_to(x - 17, y + 10); cx.line_to(x + 17, y + 10); cx.stroke()
    if label: text(cx, label, x - 50, y + 10, lsize, ACCENT, k, "r")

def lamp_v(cx, x, y, k, glow=0.0, r=30):
    if glow > 0:
        for i in range(6, 0, -1):
            cx.set_source_rgba(*ENERGY, 0.07 * glow * k); cx.arc(x, y, r + i * 14 * glow, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*mix((1, 1, 1), (1, 0.93, 0.55), glow), k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    d = r * 0.7; cx.move_to(x - d, y - d); cx.line_to(x + d, y + d); cx.move_to(x + d, y - d); cx.line_to(x - d, y + d); cx.stroke()

def meter(cx, x, y, k, letter="V", col=VIOLET, r=30):
    cx.set_source_rgba(1, 1, 1, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    text(cx, letter, x, y + 11, 32, col, k, "c")

def loop_pts(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]

def along(pts, s):
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; s %= sum(L)
    for i, l in enumerate(L):
        if s <= l: f = s / l; return (lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)), i, f
        s -= l
    return pts[0], 0, 0

def circuit(cx, t, x0, y0, x1, y1, k, volts="", glow=0.0, dots=0.0, speed=90, energy=True, lsize=26):
    """лява страна: батерия; дясна: лампа. Заряди по часовниковата стрелка: нагоре от батерията, надясно, надолу през лампата, назад."""
    if k <= 0: return
    my = (y0 + y1) / 2
    wire(cx, loop_pts(x0, y0, x1, y1), k)
    battery_v(cx, x0, my, k, volts, lsize); lamp_v(cx, x1, my, k, glow)
    if dots > 0:
        pts = [(x0, my - 14), (x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, my + 14)]
        L = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)); n = 14
        for j in range(n):
            (px, py), seg, f = along(pts, t * speed + j * L / n)
            full = seg in (0, 1) or (seg == 2 and py < my)  # с енергия: от батерията до лампата
            col = ENERGY if (full and energy) else (GREY if energy else BLUE)
            cx.set_source_rgba(*col, dots * k); cx.arc(px, py, 8, 0, 2 * math.pi); cx.fill()
            cx.set_source_rgba(*INK, 0.5 * dots * k); cx.set_line_width(1.5); cx.arc(px, py, 8, 0, 2 * math.pi); cx.stroke()

def defbox(cx, s, y, k, col=BLUE, size=27, h=None):
    if k <= 0: return
    lines = wrap(cx, s, 1040, size); h = h or 34 + len(lines) * (size + 10)
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, 100, y, 1080, h, 18); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); rrect(cx, 100, y, 1080, h, 18); cx.stroke()
    for i, ln in enumerate(lines): text(cx, ln, 640, y + 22 + size + i * (size + 10), size, INK, k, "c")

def countdown(cx, t, c0, c1, kr, Xc, Yc, R=40):
    cx.set_source_rgba(*LINE, kr); cx.set_line_width(9); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
    if t >= c0:
        f = min(1, (t - c0) / (c1 - c0))
        cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
        text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 13, 36, VIOLET, kr, "c")


def A(toks, k): return [(s, dict(o, a=k * o.get("a", 1))) for s, o in toks]
BEIGE = (0.86, 0.76, 0.58)

def frac_eq(cx, t, left, num, den, x, y, size, k, col=INK, right=None, align="c", kr=1):
    toks = [(left, {"c": col}), ("§%s|%s" % (num, den), {"c": col})]
    if right: toks += [(right, {"c": OK, "a": kr})]
    return eq(cx, A(toks, k), x, y, size, t, align, gap=12)

def zigwire(cx, x0, x1, y, k, n=0):
    """проводник между x0 и x1; n зигзага (по-дълъг)"""
    cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.move_to(x0, y)
    if n == 0: cx.line_to(x1, y)
    else:
        w = (x1 - x0) / (2 * n)
        for i in range(2 * n): cx.line_to(x0 + (i + 0.5) * w, y + (-40 if i % 2 == 0 else 40)); 
        cx.line_to(x1, y)
    cx.stroke()

def exp_circuit(cx, t, X, k, n, cur, glow):
    """батерия отляво, лампа отдясно, амперметър отдолу, проводникът (къс/дълъг) отгоре"""
    if k <= 0: return
    wire(cx, [(X + 300, 200), (X + 300, 440), (X, 440), (X, 200)], k)
    battery_v(cx, X, 320, k); lamp_v(cx, X + 300, 320, k, glow, 26)
    cx.set_source_rgba(*PAPER, k); cx.rectangle(X + 120, 425, 60, 30); cx.fill(); meter(cx, X + 150, 440, k, "A", BLUE, 26)
    zigwire(cx, X, X + 300, 200, k, n)
    text(cx, cur, X + 150, 510, 36, BLUE, k, "c")

# ---------- 1. Опитът ----------
def scene_exp(cx, t, T):
    header(cx, SUBJ, TITLE, "Защо токът намалява?")
    k2 = ap(t, at(T, "a2", 0.05))
    kk = 1 - k2
    exp_circuit(cx, t, 160, ap(t, W(T, "a1", "свързваме")) * kk, 0, "1,2 A", 0.9)
    text(cx, "къс проводник", 310, 150, 26, MUTED, ap(t, W(T, "a1", "къс")) * kk, "c")
    exp_circuit(cx, t, 780, ap(t, W(T, "a1", "после")) * kk, 3, "0,6 A", 0.4)
    text(cx, "два пъти по-дълъг", 930, 150, 26, MUTED, ap(t, W(T, "a1", "два пъти")) * kk, "c")
    text(cx, "Защо?", 640, 620, 48, VIOLET, ap(t, W(T, "a1", "защо")) * kk, "c")
    if k2 > 0:  # електрони сред атомите
        cx.set_source_rgba(1, 1, 1, k2); rrect(cx, 140, 160, 1000, 380, 24); cx.fill()
        cx.set_source_rgba(*LINE, k2); cx.set_line_width(3); rrect(cx, 140, 160, 1000, 380, 24); cx.stroke()
        for r in range(4):
            for c in range(10):
                ax, ay = 210 + c * 95 + (r % 2) * 45, 215 + r * 90
                cx.set_source_rgba(*GREY, k2); cx.arc(ax, ay, 22, 0, 2 * math.pi); cx.fill()
        for j in range(9):
            ph = (t * 140 + j * 113) % 1000
            ex = 150 + ph; ey = 260 + (j % 3) * 90 + 14 * math.sin(t * 9 + j * 2.1)
            cx.set_source_rgba(*BLUE, k2); cx.arc(ex, ey, 9, 0, 2 * math.pi); cx.fill()
        text(cx, "електроните се удрят в атомите на метала", 640, 600, 30, INK, ap(t, at(T, "a2", 0.2)), "c")
        text(cx, "по-дълъг път → повече удари → по-слаб ток", 640, 650, 28, ACCENT, ap(t, at(T, "a2", 0.7)), "c")

# ---------- 2. Определение и формула ----------
def scene_def(cx, t, T):
    header(cx, SUBJ, TITLE, "Електрично съпротивление")
    kb1 = ap(t, at(T, "b1", 0.2)) * (1 - ap(t, T["b2"][0], 0.4))
    defbox(cx, "Електричното съпротивление е физична величина, която характеризира свойството на проводниците да намаляват електричния ток, който тече през тях.", 200, kb1)
    text(cx, "R", 640, 470, 110, ACCENT, ap(t, at(T, "b1", 0.85)) * (1 - ap(t, T["b2"][0], 0.4)), "c")
    if t > T["b2"][0]:
        k = ap(t, T["b2"][0], 0.35)
        x0, tw, _ = frac_eq(cx, t, "R =", "U", "I", 640, 300, 96, k, ACCENT)
        box(cx, x0 - 30, 190, tw + 60, 190, ap(t, at(T, "b2", 0.6)))
        frac_eq(cx, t, "I =", "U", "R", 420, 540, 60, ap(t, at(T, "b3", 0.25)))
        eq(cx, A([("U = R · I", {})], ap(t, at(T, "b3", 0.65))), 860, 560, 60, t)

# ---------- 3. Ом ----------
def scene_unit(cx, t, T):
    header(cx, SUBJ, TITLE, "Единица: ом")
    k = ap(t, 0.2) * (1 - ap(t, T["c2"][0], 0.4))
    if k > 0:
        text(cx, "Ω", 330, 380, 170, ACCENT, k, "c"); text(cx, "ом — Георг Ом", 330, 450, 28, MUTED, k, "c")
        k2 = ap(t, W(T, "c1", "един волт")) * k
        frac_eq(cx, t, "1 Ω =", "1 V", "1 A", 820, 330, 64, k2)
    if t > T["c2"][0]:
        kc = ap(t, T["c2"][0] + 0.1)
        circuit(cx, t, 160, 190, 600, 460, kc, "", 0.8)
        cx.set_source_rgba(*PAPER, kc); cx.rectangle(340, 445, 80, 30); cx.fill(); meter(cx, 380, 460, kc, "A", BLUE)
        wire(cx, [(600, 260), (680, 260), (680, 295)], kc, VIOLET, 3); wire(cx, [(600, 390), (680, 390), (680, 355)], kc, VIOLET, 3); meter(cx, 680, 325, kc)
        text(cx, "6 V", 760, 335, 36, VIOLET, ap(t, W(T, "c2", "шест волта")))
        text(cx, "0,5 A", 380, 540, 36, BLUE, ap(t, W(T, "c2", "половин ампер")), "c")
        frac_eq(cx, t, "R =", "6 V", "0,5 A", 900, 260, 52, ap(t, W(T, "c2", "шест, делено")), INK, "= 12 Ω", kr=ap(t, W(T, "c2", "дванайсет")))

# ---------- 4. От какво зависи ----------
def scene_dep(cx, t, T):
    header(cx, SUBJ, TITLE, "От какво зависи")
    k = ap(t, 0.2) * (1 - ap(t, T["d2"][0], 0.4))
    if k > 0:
        for i, (lab, n, cur, rr) in enumerate((("15 cm", 0, "I = 1,2 A", "R = 1,25 Ω"), ("30 cm", 4, "I = 0,6 A", "R = 2,5 Ω"))):
            y = 260 + i * 180
            text(cx, lab, 140, y + 10, 30, MUTED, k)
            zigwire(cx, 260, 260 + (300 if n == 0 else 600), y, k, n)
            text(cx, cur, 1000, y - 10, 30, BLUE, ap(t, at(T, "d1", 0.3 + 0.1 * i)))
            text(cx, rr, 1000, y + 35, 30, ACCENT, ap(t, at(T, "d1", 0.7)))
        text(cx, "U = 1,5 V и в двата случая", 640, 630, 28, INK, ap(t, at(T, "d1", 0.15)), "c")
    if t > T["d2"][0]:
        rows = [("метали", "малко", 0.08, OK), ("изолатори", "много голямо", 0.25, BAD), ("съединителни проводници, амперметър", "≈ 0", 0.55, BLUE), ("волтметър", "много голямо", 0.85, VIOLET)]
        for i, (a, b, f, col) in enumerate(rows):
            kk = ap(t, at(T, "d2", f)); y = 220 + i * 100
            cx.set_source_rgba(*col, 0.1 * kk); rrect(cx, 160, y - 50, 960, 80, 16); cx.fill()
            text(cx, a, 200, y + 2, 32, INK, kk); text(cx, b, 1080, y + 2, 32, col, kk, "r")

# ---------- 5. Резистор ----------
def scene_res(cx, t, T):
    header(cx, SUBJ, TITLE, "Резистор")
    k = ap(t, 0.2)
    if k > 0:
        cx.set_source_rgba(*GREY, k); cx.set_line_width(5); cx.move_to(200, 280); cx.line_to(460, 280); cx.move_to(820, 280); cx.line_to(1080, 280); cx.stroke()
        cx.set_source_rgba(*BEIGE, k); rrect(cx, 460, 230, 360, 100, 40); cx.fill()
        cx.set_source_rgba(*INK, k); cx.set_line_width(3); rrect(cx, 460, 230, 360, 100, 40); cx.stroke()
        for i, col in enumerate(((0.8, 0.1, 0.1), (0.1, 0.1, 0.1), (0.8, 0.1, 0.1), (0.85, 0.65, 0.1))):
            kk = ap(t, at(T, "e1", 0.6 + 0.05 * i))
            cx.set_source_rgba(*col, kk); cx.rectangle(520 + i * (60 if i < 3 else 75), 232, 24, 96); cx.fill()
        text(cx, "два извода", 330, 330, 24, MUTED, ap(t, at(T, "e1", 0.3)), "c"); text(cx, "два извода", 950, 330, 24, MUTED, ap(t, at(T, "e1", 0.3)), "c")
        text(cx, "цветни ивици = стойността", 640, 380, 26, MUTED, ap(t, at(T, "e1", 0.75)), "c")
    k2 = ap(t, at(T, "e2", 0.15))
    if k2 > 0:
        text(cx, "1 kΩ = 1000 Ω", 640, 490, 46, INK, k2, "c")
        text(cx, "1 MΩ = 1 000 000 Ω", 640, 570, 46, INK, ap(t, at(T, "e2", 0.55)), "c")

# ---------- 6. Грешка ----------
def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай с единиците")
    text(cx, "U = 6 V,   I = 500 mA,   R = ?", 640, 200, 40, INK, ap(t, 0.2), "c")
    k = ap(t, W(T, "m1", "някой")); ke = ap(t, W(T, "m1", "шест, делено"))
    text(cx, "Някой е решил така:", 640, 270, 26, MUTED, k, "c")
    x0, tw, _ = eq(cx, A([("R = 6 : 500 = 0,012 Ω", {"c": BAD, "strike": ap(t, W(T, "m1", "грешно"))})], ke), 640, 340, 44, t)
    text(cx, "Грешно!", 640, 410, 40, BAD, ap(t, W(T, "m1", "грешно")), "c")
    if t > T["m2"][0]:
        text(cx, "500 mA = 0,5 A", 640, 480, 44, VIOLET, ap(t, W(T, "m2", "петстотин")), "c")
        k3 = ap(t, W(T, "m2", "шест, делено"))
        x0, tw, _ = frac_eq(cx, t, "R =", "6 V", "0,5 A", 640, 600, 46, k3, INK, "= 12 Ω", kr=ap(t, W(T, "m2", "дванайсет")))
        box(cx, x0 - 20, 530, tw + 40, 120, ap(t, W(T, "m2", "дванайсет") + 0.3))

# ---------- 7. Спри и реши ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    k = ap(t, 0.2)
    circuit(cx, t, 160, 190, 560, 460, k, "12 V", 0.9, lsize=30)
    text(cx, "I = 2 A", 360, 540, 36, BLUE, k, "c")
    text(cx, "R = ?", 900, 250, 60, ACCENT, ap(t, at(T, "s1", 0.5)), "c")
    kr = ap(t, at(T, "s1", 0.6)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        pause_icon(cx, 760, 330, 34, kr); text(cx, "Спри и реши", 810, 360, 30, VIOLET, kr)
        countdown(cx, t, c0, c1, kr, 900, 480)
    if t > c1 - 0.3:
        frac_eq(cx, t, "R =", "U", "I", 900, 380, 48, ap(t, at(T, "s2", 0.1)))
        k3 = ap(t, at(T, "s2", 0.45))
        x0, tw, _ = frac_eq(cx, t, "R =", "12 V", "2 A", 900, 540, 48, k3, INK, "= 6 Ω")
        box(cx, x0 - 20, 470, tw + 40, 120, ap(t, at(T, "s2", 0.8)))

# ---------- 8. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    text(cx, "R — колко проводникът намалява тока", 640, 190, 30, INK, ap(t, at(T, "x1", 0.08)), "c")
    frac_eq(cx, t, "R =", "U", "I", 640, 290, 44, ap(t, at(T, "x1", 0.35)))
    text(cx, "единица: ом (Ω);  по-дълъг проводник → по-голямо R", 640, 400, 28, INK, ap(t, at(T, "x1", 0.55)), "c")
    text(cx, "Сега е твой ред!", 640, 510, 72, VIOLET, ap(t, at(T, "x1", 0.85)), "c")
    text(cx, "След края: бутонът „Опит на живо“", 640, 580, 28, BLUE, ap(t, at(T, "x1", 0.92)), "c")

SCENES = [(["a1", "a2"], scene_exp), (["b1", "b2", "b3"], scene_def), (["c1", "c2"], scene_unit), (["d1", "d2"], scene_dep),
          (["e1", "e2"], scene_res), (["m1", "m2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
