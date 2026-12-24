# Филмче „Измерване на ток и напрежение“ (7 кл., физика, Клет, урок 5)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES
from seg_common import make_W

# говорните отрязъци на новите a1 и c2 (audio_v4)
W = make_W(LINES, {"a1": [(0.22, 0.80, "Здравей!"), (1.64, 6.12, "В лабораторията мериш тока и напрежението с мултицет."), (6.83, 8.08, "Това е един уред,"), (8.61, 9.82, "който може да бъде и"), (9.98, 11.11, "амперметър,"), (11.58, 12.50, "и волтметър.")],
 "c2": [(0.28, 3.77, "Ако на дисплея в левия край светне само единица,"), (4.35, 6.03, "стойността е над обхвата."), (6.87, 8.11, "Превключи на по-голям.")]})

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Физика и астрономия · 7. клас", "Измерване на ток и напрежение"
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
RED = (0.82, 0.18, 0.16); YEL = (0.98, 0.80, 0.18)
JACKS = {"10ADC": -1, "VΩmA": 0, "COM": 1}
DIAL = {"OFF": -90, "DCV": -160, "DCA": -20}

def multimeter(cx, x, y, k, disp="", disp_col=INK, ang=-90, dial_lbl=True, hl=None, s=1.0, left=False):
    """x, y — център на корпуса; връща координатите на буксите"""
    if k <= 0: return {nm: (x + i * 90 * s, y + 170 * s) for nm, i in JACKS.items()}
    w, h = 300 * s, 470 * s
    cx.set_source_rgba(*YEL, k); rrect(cx, x - w / 2, y - h / 2, w, h, 30 * s); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); rrect(cx, x - w / 2, y - h / 2, w, h, 30 * s); cx.stroke()
    cx.set_source_rgba(0.80, 0.86, 0.80, k); rrect(cx, x - 115 * s, y - 205 * s, 230 * s, 80 * s, 10 * s); cx.fill()
    cx.set_source_rgba(*INK, k); rrect(cx, x - 115 * s, y - 205 * s, 230 * s, 80 * s, 10 * s); cx.stroke()
    if disp: text(cx, disp, x + (-103 if left else 100) * s, y - 145 * s, 54 * s, disp_col, k, "l" if left else "r")
    dy = y - 10 * s; R = 70 * s
    cx.set_source_rgba(0.2, 0.22, 0.26, k); cx.arc(x, dy, R, 0, 2 * math.pi); cx.fill()
    a = math.radians(ang); cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(6 * s)
    cx.move_to(x, dy); cx.line_to(x + (R - 10 * s) * math.cos(a), dy + (R - 10 * s) * math.sin(a)); cx.stroke()
    if dial_lbl:
        for nm, an in DIAL.items():
            aa = math.radians(an); text(cx, nm, x + (R + 30 * s) * math.cos(aa), dy + (R + 30 * s) * math.sin(aa) + 7 * s, 20 * s, INK, k, "c")
    pos = {}
    for nm, i in JACKS.items():
        jx, jy = x + i * 90 * s, y + 170 * s; pos[nm] = (jx, jy)
        if hl and nm in hl:
            cx.set_source_rgba(*hl[nm], 0.35 * k); cx.arc(jx, jy, 30 * s, 0, 2 * math.pi); cx.fill()
        cx.set_source_rgba(*(RED if nm != "COM" else INK), k); cx.arc(jx, jy, 16 * s, 0, 2 * math.pi); cx.fill()
        cx.set_source_rgba(0.1, 0.1, 0.1, k); cx.arc(jx, jy, 7 * s, 0, 2 * math.pi); cx.fill()
        text(cx, nm, jx, jy + 44 * s, 18 * s, INK, k, "c")
    return pos

def lead(cx, p, q, k, col):
    if k <= 0: return
    cx.set_source_rgba(*col, k); cx.set_line_width(6); cx.move_to(*p)
    cx.curve_to(p[0], p[1] + 80, q[0], q[1] + 80, q[0], q[1]); cx.stroke()

# ---------- 1. Мултицетът ----------
def scene_mm(cx, t, T):
    header(cx, SUBJ, TITLE, "Мултицет")
    f = ap(t, at(T, "a2", 0.3), 1.2)
    multimeter(cx, 400, 410, ap(t, 0.2), "OFF" if f < 0.5 else "0.00", INK, lerp(-90, -160, f))
    text(cx, "= амперметър + волтметър", 880, 300, 34, BLUE, ap(t, W(T, "a1", "амперметър")), "c")
    k = ap(t, at(T, "a2", 0.1))
    text(cx, "превключвателят избира:", 880, 400, 28, MUTED, k, "c")
    text(cx, "величината и обхвата", 880, 445, 34, INK, k, "c")
    text(cx, "без работа → OFF", 880, 540, 30, ACCENT, ap(t, at(T, "a2", 0.75)), "c")

# ---------- 2. Буксите ----------
def scene_jacks(cx, t, T):
    header(cx, SUBJ, TITLE, "Буксите")
    alt = ap(t, at(T, "b2", 0.55))
    hl = {"COM": INK}
    if t > T["b2"][0]: hl["VΩmA" if alt < 0.5 else "10ADC"] = RED
    pos = multimeter(cx, 330, 380, ap(t, 0.2), "", INK, -160, True, hl, 0.9)
    lead(cx, pos["COM"], (pos["COM"][0] + 40, 700), ap(t, at(T, "b1", 0.4)), INK)
    if t > T["b2"][0]:
        j = "VΩmA" if alt < 0.5 else "10ADC"
        lead(cx, pos[j], (pos[j][0] - 40, 700), ap(t, at(T, "b2", 0.1)), RED)
    text(cx, "черен → COM  (–)", 820, 230, 34, INK, ap(t, at(T, "b1", 0.5)))
    text(cx, "червен → VΩmA", 820, 320, 34, RED, ap(t, at(T, "b2", 0.1)))
    text(cx, "напрежение; ток до 200 mA", 820, 358, 24, MUTED, ap(t, at(T, "b2", 0.2)))
    text(cx, "червен → 10ADC", 820, 440, 34, RED, alt)
    text(cx, "ток до 10 A", 820, 478, 24, MUTED, alt)
    k = ap(t, at(T, "b3", 0.1))
    if k > 0:
        cx.set_source_rgba(*BLUE, 0.12 * k); rrect(cx, 790, 530, 440, 100, 18); cx.fill()
        text(cx, "+ на уреда → към + на източника", 1010, 572, 24, BLUE, k, "c"); text(cx, "– (COM) → към –", 1010, 610, 24, BLUE, k, "c")

# ---------- 3. Обхват ----------
def scene_range(cx, t, T):
    header(cx, SUBJ, TITLE, "Обхват")
    stage3 = t > T["c3"][0] - 0.2
    if not stage3:
        k = ap(t, 0.2)
        text(cx, "DCV — постоянно напрежение", 330, 170, 26, MUTED, k, "c")
        for i, r in enumerate(["1000 V", "200 V", "20 V", "2000 mV", "200 mV"]):
            text(cx, r, 330, 230 + i * 62, 40, INK, ap(t, at(T, "c1", 0.05 + 0.06 * i)), "c")
        ka = ap(t, at(T, "c1", 0.55))
        arrow(cx, 480, 220, 480, 500, ka, VIOLET, 5); text(cx, "започни отгоре", 510, 350, 28, VIOLET, ka); text(cx, "и намалявай", 510, 388, 28, VIOLET, ka)
        k2 = ap(t, W(T, "c2", "дисплея"))
        if k2 > 0:
            multimeter(cx, 960, 410, k2, "1", BAD, -150, False, None, 0.85, left=True)
            cx.set_source_rgba(*BAD, 0.12 * ap(t, W(T, "c2", "превключи"))); rrect(cx, 760, 620, 400, 70, 16); cx.fill()
            text(cx, "→ по-голям обхват", 960, 665, 32, BAD, ap(t, W(T, "c2", "превключи")), "c")
    else:
        for i, (rg, unit, f) in enumerate((("обхват 200 V", "53,4 V", 0.15), ("обхват 200 mV", "53,4 mV", 0.6))):
            kk = ap(t, at(T, "c3", f)); X = 330 + i * 620
            multimeter(cx, X, 420, kk, "53.4", INK, -170 if i == 0 else -150, False, None, 0.8)
            text(cx, rg, X, 150, 30, MUTED, kk, "c")
            text(cx, "= " + unit, X + 150, 245, 36, OK, ap(t, at(T, "c3", f + 0.15)))

# ---------- 4. Свързване ----------
def scene_conn(cx, t, T):
    header(cx, SUBJ, TITLE, "Как се свързва")
    for i, (let, col, ser, s, lid) in enumerate((("A", BLUE, True, "ток — последователно", "d1"), ("V", VIOLET, False, "напрежение — успоредно", "d2"))):
        k3 = ap(t, at(T, lid, 0.1)); X = 120 + i * 560
        if k3 <= 0: continue
        wire(cx, loop_pts(X, 190, X + 400, 430), k3)
        battery_v(cx, X, 310, k3); lamp_v(cx, X + 400, 310, k3, 0.7)
        if ser:
            cx.set_source_rgba(*PAPER, k3); cx.rectangle(X + 160, 175, 80, 30); cx.fill(); meter(cx, X + 200, 190, k3, "A", BLUE)
        else:
            wire(cx, [(X + 400, 240), (X + 480, 240), (X + 480, 280)], k3, VIOLET, 3); wire(cx, [(X + 400, 380), (X + 480, 380), (X + 480, 340)], k3, VIOLET, 3)
            meter(cx, X + 480, 310, k3)
        text(cx, s, X + 220, 500, 30, col, k3, "c")
    k = ap(t, at(T, "d3", 0.1))
    if k > 0:
        cx.set_source_rgba(*ACCENT, 0.15 * k); rrect(cx, 190, 560, 900, 100, 20); cx.fill()
        # отворен ключ
        cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.move_to(240, 615); cx.line_to(280, 615); cx.line_to(330, 585); cx.move_to(335, 615); cx.line_to(370, 615); cx.stroke()
        cx.arc(280, 615, 5, 0, 2 * math.pi); cx.fill(); cx.arc(335, 615, 5, 0, 2 * math.pi); cx.fill()
        text(cx, "Ключът е отворен, докато свързваш.", 400, 603, 28, INK, k)
        text(cx, "Затваряш след проверка от учителя.", 400, 640, 24, ACCENT, ap(t, at(T, "d3", 0.5)))

# ---------- 5. Спри и помисли ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    c0, c1 = T["s1"][1], T["s2"][0]
    ans = ap(t, at(T, "s2", 0.35))
    hl = {"10ADC": RED, "COM": INK} if ans > 0.5 else None
    pos = multimeter(cx, 330, 390, ap(t, 0.2), "", INK, lerp(-90, -20, ap(t, at(T, "s2", 0.8), 1.0)), True, hl, 0.9)
    text(cx, "Ток ≈ 2 A", 860, 200, 48, INK, ap(t, 0.3), "c")
    kr = ap(t, at(T, "s1", 0.5)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        text(cx, "Коя букса? Какъв обхват?", 860, 280, 32, MUTED, kr, "c")
        pause_icon(cx, 720, 330, 34, kr); text(cx, "Спри и помисли", 770, 360, 28, VIOLET, kr)
        countdown(cx, t, c0, c1, kr, 860, 470)
    if t > c1 - 0.3:
        text(cx, "2 A > 200 mA", 860, 290, 36, VIOLET, ap(t, at(T, "s2", 0.1)), "c")
        if ans > 0:
            lead(cx, pos["10ADC"], (pos["10ADC"][0] - 40, 700), ans, RED); lead(cx, pos["COM"], (pos["COM"][0] + 40, 700), ans, INK)
        text(cx, "червен → 10ADC", 860, 380, 34, RED, ans, "c"); text(cx, "черен → COM", 860, 430, 34, INK, ans, "c")
        k3 = ap(t, at(T, "s2", 0.8))
        cx.set_source_rgba(*OK, 0.12 * k3); rrect(cx, 700, 470, 320, 80, 18); cx.fill()
        text(cx, "обхват 10 A", 860, 525, 40, OK, k3, "c")

# ---------- 6. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("черен → COM", 0.08), ("обхват: от по-големия към по-малкия", 0.2), ("„1“ на дисплея → по-голям обхват", 0.38), ("ток — последователно, напрежение — успоредно", 0.55)]
    for i, (s, f) in enumerate(rows): text(cx, s, 640, 190 + i * 55, 30, INK, ap(t, at(T, "x1", f)), "c")
    text(cx, "Сега е твой ред!", 640, 470, 72, VIOLET, ap(t, at(T, "x1", 0.85)), "c")
    text(cx, "След края: бутонът „Опит на живо“", 640, 550, 28, BLUE, ap(t, at(T, "x1", 0.92)), "c")

SCENES = [(["a1", "a2"], scene_mm), (["b1", "b2", "b3"], scene_jacks), (["c1", "c2", "c3"], scene_range),
          (["d1", "d2", "d3"], scene_conn), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
