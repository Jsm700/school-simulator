# Филмче „Електрично напрежение“ (7 кл., физика, Клет, урок 3)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES
from sync import W
from myth import scene_myth, scene_reveal

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Физика и астрономия · 7. клас", "Електрично напрежение"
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

# ---------- 1. Въпросът ----------
def scene_q(cx, t, T):
    header(cx, SUBJ, TITLE, "Защо едната свети по-силно?")
    ts = W(T, "a1", "втората свети")
    for i, (v, g, w0, w1) in enumerate((("1,5 V", 0.45, "ето", "един и"), ("4,5 V", 1.0, "еднакви", "четири"))):
        X = 230 + i * 560
        circuit(cx, t, X, 220, X + 320, 520, ap(t, W(T, "a1", w0)), "", g * ap(t, ts + 0.35 * i, 0.8))
        text(cx, v, X - 50, 380, 32, ACCENT, ap(t, W(T, "a1", w1)), "r")
    k = ap(t, W(T, "a2", "разликата"))
    if k > 0:
        cx.set_source_rgba(*VIOLET, 0.12 * k); rrect(cx, 290, 575, 700, 90, 20); cx.fill()
        text(cx, "Разликата: електричното напрежение", 640, 632, 34, VIOLET, k, "c")

# ---------- 2–3. Консуматор и източник ----------
def scene_energy(cx, t, T):
    stage_c = t > T["c1"][0] - 0.3
    header(cx, SUBJ, TITLE, "Източник → консуматор" if stage_c else "Напрежение върху консуматора")
    k = ap(t, 0.2); g = ap(t, W(T, "b2", "светва"), 0.6) + 0.45 * ap(t, W(T, "b4", "по-силно"), 0.6)
    circuit(cx, t, 330, 150, 950, 430, k, "", 0.9 * g, ap(t, W(T, "b2", "зарядите")))
    text(cx, "4,5 V", 280, 300, 30, ACCENT, ap(t, W(T, "b4", "четири")) * (1 - ap(t, T["c1"][0] - 0.3, 0.4)), "r")
    kb = ap(t, W(T, "b1", "между")) * (1 - ap(t, T["b3"][0], 0.4))
    if kb > 0:  # „напрежение между краищата“
        cx.set_source_rgba(*VIOLET, kb); cx.set_line_width(3); cx.set_dash([8, 6])
        cx.move_to(985, 150); cx.line_to(1060, 150); cx.move_to(985, 430); cx.line_to(1060, 430); cx.stroke(); cx.set_dash([])
        arrow(cx, 1040, 290, 1040, 160, kb, VIOLET, 3); arrow(cx, 1040, 290, 1040, 420, kb, VIOLET, 3)
        text(cx, "U", 1070, 302, 40, VIOLET, kb)
        text(cx, "без напрежение — няма ток", 640, 520, 30, MUTED, ap(t, W(T, "b1", "без")) * (1 - ap(t, T["b2"][0], 0.4)), "c")
    kl = ap(t, W(T, "b2", "предали")) * (1 - ap(t, T["c2"][0], 0.4))
    if kl > 0:
        arrow(cx, 1010, 470, 975, 340, kl, ACCENT, 3); text(cx, "енергия → светлина и топлина", 1000, 500, 24, ACCENT, kl, "c")
    ks = ap(t, W(T, "c1", "батерията")) * (1 - ap(t, T["c2"][0], 0.4))
    if ks > 0:
        arrow(cx, 200, 470, 300, 310, ks, OK, 3); text(cx, "тук получават енергия", 200, 500, 24, OK, ks, "c")
    if not stage_c:
        defbox(cx, "Електричното напрежение е мярка за енергията, която електричните заряди отдават на консуматора при протичането на ток.", 555, ap(t, W(T, "b3", "електричното")))
        k4, k5 = ap(t, W(T, "b4", "повече")), ap(t, W(T, "b4", "по-високо"))
        text(cx, "повече енергия на 1 C", 610, 262, 30, VIOLET, k4, "c"); text(cx, "↓", 610, 299, 30, VIOLET, k5, "c"); text(cx, "по-високо напрежение", 610, 338, 30, VIOLET, k5, "c")
    else:
        defbox(cx, "Електричното напрежение на източник е мярка за енергията, която зарядите получават, когато преминат през източника.", 555, ap(t, W(T, "c2", "електричното")), OK)
    # легенда
    kd = ap(t, W(T, "b2", "минават"))
    if kd > 0:
        for i, (col, s) in enumerate(((ENERGY, "заряд с енергия"), (GREY, "отдал енергията"))):
            cx.set_source_rgba(*col, kd); cx.arc(70, 160 + i * 40, 9, 0, 2 * math.pi); cx.fill()
            text(cx, s, 90, 168 + i * 40, 20, MUTED, kd)

# ---------- 4. U и волт ----------
def scene_unit(cx, t, T):
    header(cx, SUBJ, TITLE, "Означение и единица")
    text(cx, "U", 330, 290, 140, VIOLET, ap(t, W(T, "d1", "буква")), "c"); text(cx, "напрежение", 330, 340, 26, MUTED, ap(t, W(T, "d1", "напрежението")), "c")
    text(cx, "волт", 760, 250, 56, INK, ap(t, W(T, "d1", "волт")), "c"); text(cx, "V", 760, 340, 90, ACCENT, ap(t, W(T, "d1", "латинско")), "c")
    k3 = ap(t, W(T, "d2", "алесандро")) * (1 - ap(t, T["d3"][0], 0.4))
    text(cx, "Алесандро Волта (Италия) · първата батерия, ок. 1800 г.", 640, 470, 28, MUTED, k3, "c")
    for i, (v, nm, w0, w1) in enumerate((("1,5 V", "батерия", "обикновената", "един"), ("4,5 V", "плоска", "плоската", "четири"), ("9 V", "правоъгълна", "малката", "девет"), ("12 V", "акумулатор", "акумулаторът", "дванайсет"), ("230 V", "контакт ⚠", "контактът", "двеста"))):
        out = 1 - ap(t, T["d4"][0], 0.4); kk = ap(t, W(T, "d3", w0)) * out
        if kk <= 0: continue
        X = 160 + i * 240; bad = i == 4
        cx.set_source_rgba(*(BAD if bad else BLUE), 0.12 * kk); rrect(cx, X - 100, 420, 200, 120, 18); cx.fill()
        text(cx, v, X, 480, 40, BAD if bad else INK, ap(t, W(T, "d3", w1)) * out, "c"); text(cx, nm, X, 520, 22, BAD if bad else MUTED, kk, "c")
    k4 = ap(t, W(T, "d4", "силата"))
    if k4 > 0:
        cx.set_source_rgba(1, 1, 1, k4); rrect(cx, 240, 420, 800, 200, 20); cx.fill()
        cx.set_source_rgba(*LINE, k4); cx.set_line_width(2); rrect(cx, 240, 420, 800, 200, 20); cx.stroke()
        cx.move_to(240, 520); cx.line_to(1040, 520); cx.stroke()
        text(cx, "сила на тока   I   →   ампер (A)", 640, 485, 32, BLUE, k4, "c")
        text(cx, "напрежение   U   →   волт (V)", 640, 585, 32, ACCENT, ap(t, W(T, "d4", "напрежението")), "c")

# ---------- 5. Волтметър ----------
def scene_volt(cx, t, T):
    header(cx, SUBJ, TITLE, "Волтметър")
    k = ap(t, 0.2); onbat = ap(t, W(T, "v2", "свързваш"))
    if t < T["v3"][0]:
        circuit(cx, t, 330, 170, 850, 450, k, "", 0.8)
        my = 310
        if onbat < 1:  # към лампата
            km = ap(t, W(T, "v1", "волтметър")) * (1 - onbat); kk = ap(t, W(T, "v1", "двата му")) * (1 - onbat)
            wire(cx, [(850, 240), (1010, 240), (1010, 280)], kk, VIOLET, 3); wire(cx, [(850, 380), (1010, 380), (1010, 340)], kk, VIOLET, 3)
            meter(cx, 1010, my, km)
            for yy in (240, 380): cx.set_source_rgba(*VIOLET, kk); cx.arc(850, yy, 7, 0, 2 * math.pi); cx.fill()
        if onbat > 0:
            wire(cx, [(330, 240), (170, 240), (170, 280)], onbat, VIOLET, 3); wire(cx, [(330, 380), (170, 380), (170, 340)], onbat, VIOLET, 3)
            meter(cx, 170, my, onbat)
            for yy in (240, 380): cx.set_source_rgba(*VIOLET, onbat); cx.arc(330, yy, 7, 0, 2 * math.pi); cx.fill()
        parts = (("успоредно", "успоредно"), (" — към двата края", "двата му"), (", веригата не се прекъсва", "веригата")); x = 640 - text_w(cx, "".join(p for p, _ in parts), 28) / 2
        for p, w in parts: text(cx, p, x, 540, 28, VIOLET, ap(t, W(T, "v1", w))); x += text_w(cx, p, 28)
    else:
        text(cx, "Запомни!", 640, 330, 54, VIOLET, ap(t, T["v3"][0] + 0.2, 0.3) * (1 - ap(t, W(T, "v3", "амперметърът") - 0.3, 0.3)), "c")
        for i, (let, col, ser, s, w) in enumerate((("A", BLUE, True, "амперметър — последователно", "амперметърът"), ("V", VIOLET, False, "волтметър — успоредно", "волтметърът"))):
            X = 120 + i * 560; k3 = ap(t, W(T, "v3", w))
            wire(cx, loop_pts(X, 190, X + 400, 450), k3)
            battery_v(cx, X, 320, k3); lamp_v(cx, X + 400, 320, k3, 0.7)
            if ser:
                cx.set_source_rgba(*PAPER, k3); cx.rectangle(X + 160, 175, 80, 30); cx.fill(); meter(cx, X + 200, 190, k3, "A", BLUE)
            else:
                wire(cx, [(X + 400, 250), (X + 480, 250), (X + 480, 290)], k3, VIOLET, 3); wire(cx, [(X + 400, 390), (X + 480, 390), (X + 480, 350)], k3, VIOLET, 3)
                meter(cx, X + 480, 320, k3)
            text(cx, s, X + 220, 540, 30, col, k3, "c")

# ---------- 6. Спри и помисли ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и опитай")
    c0, c1 = T["s1"][1], T["s2"][0]
    wrong = 1
    k = ap(t, 0.2)
    X = lerp(380, 140, ap(t, c1 - 0.4, 0.6))
    if wrong > 0:  # грешно: V в самата верига
        kw = k * (1 if t < c1 else 1)
        wire(cx, loop_pts(X, 200, X + 460, 470), kw); battery_v(cx, X, 335, kw); lamp_v(cx, X + 460, 335, kw, 0)
        cx.set_source_rgba(*PAPER, kw); cx.rectangle(X + 190, 185, 80, 30); cx.fill(); meter(cx, X + 230, 200, kw)
        if t > c1:
            kx = ap(t, W(T, "s2", "не е"))
            cx.set_source_rgba(*BAD, kx); cx.set_line_width(8)
            cx.move_to(X + 195, 165); cx.line_to(X + 265, 235); cx.move_to(X + 265, 165); cx.line_to(X + 195, 235); cx.stroke()
            text(cx, "последователно — грешно", X + 230, 540, 28, BAD, ap(t, W(T, "s2", "последователно")), "c")
    if t > c1:
        kr = ap(t, W(T, "s2", "трябва")); ku = ap(t, W(T, "s2", "успоредно"))
        X2 = 700
        wire(cx, loop_pts(X2, 200, X2 + 380, 470), kr); battery_v(cx, X2, 335, kr); lamp_v(cx, X2 + 380, 335, kr, 0.8)
        wire(cx, [(X2 + 380, 265), (X2 + 470, 265), (X2 + 470, 305)], kr, VIOLET, 3); wire(cx, [(X2 + 380, 405), (X2 + 470, 405), (X2 + 470, 365)], kr, VIOLET, 3)
        meter(cx, X2 + 470, 335, kr); check(cx, X2 + 40, 530, 34, ku); text(cx, "успоредно — вярно", X2 + 90, 552, 28, OK, ku)
    out = 1 - ap(t, c1 - 0.5, 0.4); kq = ap(t, W(T, "s1", "правилно")) * out; kr = ap(t, W(T, "s1", "спри")) * out
    text(cx, "Правилно ли е свързан волтметърът?", 640, 560, 34, INK, kq, "c")
    if kr > 0:
        pause_icon(cx, 360, 600, 34, kr); text(cx, "Спри филмчето и опитай сам", 410, 630, 28, VIOLET, kr)
        Xc, Yc, R = 1000, 620, 40
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(9); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 13, 36, VIOLET, kr, "c")

# ---------- 7. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("U — мярка за енергията, която зарядите отдават на консуматора", "напрежението"), ("единица: волт (V)", "мери се"), ("волтметър — успоредно", "волтметър")]
    for i, (s, f) in enumerate(rows): text(cx, s, 640, 200 + i * 55, 28, INK, ap(t, W(T, "x1", f)), "c")
    text(cx, "Сега е твой ред!", 640, 450, 72, VIOLET, ap(t, W(T, "x1", "сега")), "c")
    text(cx, "След края: бутонът „Опит на живо“", 640, 530, 28, BLUE, ap(t, W(T, "x1", "сега") + 0.8), "c")

SCENES = [(["a1", "a2"], scene_q), (["m1"], scene_myth), (["b1", "b2", "b3", "b4", "c1", "c2"], scene_energy), (["d1", "d2", "d3", "d4"], scene_unit),
          (["v1", "v2", "v3"], scene_volt), (["s1", "s2"], scene_you), (["m2"], scene_reveal), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
