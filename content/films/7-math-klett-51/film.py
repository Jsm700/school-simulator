# Филмче „Задачи от движение“ (7 кл., Клет, урок 51)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Математика · 7. клас", "Задачи от движение"

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)
def A(toks, k): return [(s, dict(o, a=k * o.get("a", 1))) for s, o in toks]
def E(s, c=INK): return [(p, {"c": c}) for p in s.split("  ")]  # „|2x − 5|  =  9“ → токени

def tree(cx, t, y0, top, left, right, k0, kb, kl, kr, size=46):
    if k0 > 0 and top: eq(cx, A(top, k0), 640, y0, size, t)
    if kb > 0:
        arrow(cx, 600, y0 + 18, 400, y0 + 66, kb, MUTED, 3); arrow(cx, 680, y0 + 18, 880, y0 + 66, kb, MUTED, 3)
        text(cx, "или", 640, y0 + 70, 30, VIOLET, kb, "c")
    for side, rows, k in ((0, left, kl), (1, right, kr)):
        for i, row in enumerate(rows):
            kk = k[i] if isinstance(k, (list, tuple)) else k
            if kk > 0: eq(cx, A(row, kk), 380 if side == 0 else 900, y0 + 118 + i * 60, size - 4, t)

def numline(cx, y, lo, hi, k, x0=140, x1=1140, marks=(), arcs=(), labels=True):
    """Числова ос; marks = [(стойност, цвят)]; arcs = [(стойност, цвят, k)] — дъга от 0 до стойността"""
    if k <= 0: return None
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.move_to(x0 - 10, y); cx.line_to(x1 + 10, y); cx.stroke()
    cx.move_to(x1 + 18, y); cx.line_to(x1 + 4, y - 7); cx.line_to(x1 + 4, y + 7); cx.close_path(); cx.fill()
    for v in range(lo, hi + 1):
        big = v == 0 or v % 5 == 0 or (hi - lo) <= 12
        cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.move_to(X(v), y - (9 if big else 5)); cx.line_to(X(v), y + (9 if big else 5)); cx.stroke()
        if labels and (big or v in [m[0] for m in marks]): text(cx, ("−" if v < 0 else "") + str(abs(v)), X(v), y + 34, 20, INK if v else ACCENT, k, "c")
    for v, col, ka in arcs:
        if ka <= 0: continue
        a0, a1 = X(0), X(v); mid = (a0 + a1) / 2; r = abs(a1 - a0) / 2
        cx.set_source_rgba(*col, ka); cx.set_line_width(3); cx.new_path()
        n = 40; m = ease(ka)
        for i in range(n + 1):
            th = math.pi * i / n * m
            px = mid - r * math.cos(th) if v > 0 else mid + r * math.cos(th); py = y - min(r * 0.55, 80) * math.sin(th)
            (cx.move_to if i == 0 else cx.line_to)(px, py)
        cx.stroke()
    for v, col in marks:
        cx.set_source_rgba(*col, k); cx.arc(X(v), y, 8, 0, 2 * math.pi); cx.fill()
    return X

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


def road(cx, y, k, kind="meet", x0=200, x1=1080, label="250 km"):
    if k <= 0: return
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.move_to(x0, y); cx.line_to(x1, y); cx.stroke()
    for xx, nm in ((x0, "A"), (x1, "B")):
        cx.arc(xx, y, 6, 0, 2 * math.pi); cx.fill(); text(cx, nm, xx, y + 30, 22, INK, k, "c")
    if kind == "meet":
        arrow(cx, x0 + 10, y - 16, x0 + 180, y - 16, k, BLUE, 4); arrow(cx, x1 - 10, y - 16, x1 - 180, y - 16, k, ACCENT, 4)
    else:
        arrow(cx, x0 + 10, y - 16, x0 + 160, y - 16, k, ACCENT, 4); arrow(cx, x0 + 10, y - 34, x0 + 260, y - 34, k, BLUE, 4)
    if label: text(cx, label, (x0 + x1) / 2, y + 30, 22, MUTED, k, "c")

def table(cx, t, X0, Y0, cw, rh, head_, rows, k):
    if k <= 0: return
    cx.set_source_rgba(*LINE, k); cx.set_line_width(2)
    n = len(rows) + 1
    for r in range(n + 1): cx.move_to(X0, Y0 + r * rh); cx.line_to(X0 + sum(cw), Y0 + r * rh)
    for c in range(len(cw) + 1): xx = X0 + sum(cw[:c]); cx.move_to(xx, Y0); cx.line_to(xx, Y0 + n * rh)
    cx.stroke()
    for c, h in enumerate(head_): text(cx, h, X0 + sum(cw[:c]) + cw[c] / 2, Y0 + rh * 0.66, 22, MUTED, k, "c")
    for r, row in enumerate(rows):
        for c, (toks, kk) in enumerate(row):
            if kk <= 0: continue
            eq(cx, A(toks, kk), X0 + sum(cw[:c]) + cw[c] / 2, Y0 + (r + 1) * rh + rh * 0.68, 26, t, gap=4)

# ---------- 1. s = v · t ----------
def scene_svt(cx, t, T):
    header(cx, SUBJ, TITLE, "s = v · t")
    k = ap(t, at(T, "a2", 0.0))
    if k > 0:
        cx.set_source_rgba(*BLUE, 0.12 * k); cx.move_to(330, 190); cx.line_to(170, 450); cx.line_to(490, 450); cx.close_path(); cx.fill()
        cx.set_source_rgba(*BLUE, k); cx.set_line_width(4); cx.move_to(330, 190); cx.line_to(170, 450); cx.line_to(490, 450); cx.close_path(); cx.stroke()
        cx.move_to(230, 352); cx.line_to(430, 352); cx.stroke(); cx.move_to(330, 352); cx.line_to(330, 450); cx.stroke()
        text(cx, "s", 330, 320, 56, ACCENT, k, "c"); text(cx, "v", 285, 425, 48, INK, k, "c"); text(cx, "t", 375, 425, 48, INK, k, "c")
        text(cx, "път · скорост · време", 330, 495, 22, MUTED, k, "c")
        text(cx, "s = v · t", 620, 250, 50, ACCENT, ap(t, at(T, "a2", 0.1)))
        for i, (a_, fr, f) in enumerate([("v =", "§s|t", 0.55), ("t =", "§s|v", 0.78)]):
            eq(cx, A([(a_, {}), (fr, {})], ap(t, at(T, "a2", f))), 620, 362 + i * 112, 58, t, "l", gap=12)
    k = ap(t, at(T, "a3", 0.3))
    if k > 0:
        cx.set_source_rgba(*ENERGY, 0.22 * k); rrect(cx, 160, 540, 960, 130, 20); cx.fill()
        text(cx, "km/h  →  времето в часове", 640, 585, 30, INK, k, "c")
        eq(cx, A([("30 min =", {}), ("§1|2", {}), ("h", {}), ("   ", {"a": 0}), ("45 min =", {}), ("§3|4", {}), ("h", {})], ap(t, at(T, "a3", 0.6))), 640, 640, 30, t, gap=8)

# ---------- 2. Среща ----------
def scene_meet(cx, t, T):
    header(cx, SUBJ, TITLE, "Решена задача: среща")
    prob_box(cx, "Автомобил тръгва от A към B със скорост 80 km/h. Половин час по-късно от B към A тръгва камион със скорост 60 km/h. Разстоянието AB е 250 km. Колко часа е пътувал автомобилът до срещата?", ap(t, 0.2), h=96)
    road(cx, 262, ap(t, at(T, "p1", 0.4)))
    kh = ap(t, at(T, "p2", 0.6))
    rows = [[([("Автомобил", {"c": BLUE})], kh), ([("80", {})], ap(t, at(T, "p2", 0.7))), ([("x", {})], ap(t, at(T, "p2", 0.1))), ([("80x", {"c": BLUE})], ap(t, at(T, "p3", 0.1)))],
            [([("Камион", {"c": ACCENT})], kh), ([("60", {})], ap(t, at(T, "p2", 0.75))), ([("x −", {}), ("§1|2", {})], ap(t, at(T, "p2", 0.35))), ([("60(x −", {"c": ACCENT}), ("§1|2", {"c": ACCENT}), (")", {"c": ACCENT})], ap(t, at(T, "p3", 0.45)))]]
    table(cx, t, 250, 300, [200, 160, 180, 240], 44, ["", "v, km/h", "t, h", "s, km"], rows, kh)
    k = ap(t, at(T, "p4", 0.55))
    eq(cx, A([("80x + 60(x −", {}), ("§1|2", {}), (")", {}), ("= 250", {})], k), 640, 470, 36, t, gap=6)
    text(cx, "s₁ + s₂ = 250", 1100, 466, 22, VIOLET, ap(t, at(T, "p4", 0.3)), "c")
    eq(cx, A(E("140x − 30  =  250"), ap(t, at(T, "p5", 0.15))), 640, 522, 32, t)
    k = ap(t, at(T, "p5", 0.6))
    if k > 0:
        x0, tw, _ = eq(cx, A([("x = 2 h", {"c": OK})], k), 640, 578, 40, t); box(cx, x0 - 20, 536, tw + 40, 58, ap(t, at(T, "p5", 0.75)))
    k = ap(t, at(T, "p6", 0.1))
    text(cx, "Проверка:  80 · 2 = 160 km;   60 · 1,5 = 90 km;   160 + 90 = 250 ✓", 640, 640, 26, OK, k, "c")

# ---------- 3. Типичната грешка ----------
def scene_error(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай с мерните единици")
    text(cx, "Някой е записал пътя на камиона така:", 640, 200, 28, MUTED, ap(t, 0.2), "c")
    wr = ap(t, at(T, "e2", 0.05))
    eq(cx, [("60(x −", {"c": BAD if wr > 0.5 else INK}), ("30", {"c": BAD, "ring": ap(t, at(T, "e1", 0.6), 0.7)}), (")", {"c": BAD if wr > 0.5 else INK})], 640, 300, 64, t, gap=8)
    text(cx, "?", 900, 310, 80, BAD, ap(t, at(T, "e1", 0.8)) * (1 - ap(t, T["e2"][0] + 0.2)), "c")
    balloon(cx, "km/h, а 30 са минути!", 760, 330, ap(t, at(T, "e2", 0.1), 0.4), 26, BAD, (700, 300))
    k = ap(t, at(T, "e2", 0.4))
    if k > 0:
        eq(cx, A([("30 min =", {}), ("§30|60", {}), ("h =", {}), ("§1|2", {}), ("h", {})], k), 640, 450, 42, t, gap=10)
        k2 = ap(t, at(T, "e2", 0.6))
        x0, tw, _ = eq(cx, A([("60(x −", {"c": OK}), ("§1|2", {"c": OK}), (")", {"c": OK})], k2), 640, 560, 56, t, gap=6)
        box(cx, x0 - 24, 506, tw + 48, 84, ap(t, at(T, "e2", 0.7)))

# ---------- 4. Среща и настигане ----------
def scene_kinds(cx, t, T):
    header(cx, SUBJ, TITLE, "Среща и настигане")
    for i, (title_, kind, form, k) in enumerate([("Един срещу друг", "meet", "s₁ + s₂ = S", ap(t, 0.2)), ("В една посока — настигане", "catch", "s₁ = s₂", ap(t, at(T, "k1", 0.15)))]):
        if k <= 0: continue
        X = 70 + i * 600
        cx.set_source_rgba(1, 1, 1, k); rrect(cx, X, 160, 540, 400, 22); cx.fill()
        cx.set_source_rgba(*(BLUE if i == 0 else VIOLET), k); cx.set_line_width(4); rrect(cx, X, 160, 540, 400, 22); cx.stroke()
        text(cx, title_, X + 270, 220, 30, INK, k, "c")
        road(cx, 330, k, kind, X + 50, X + 490, "")
        text(cx, form, X + 270, 460, 52, BLUE if i == 0 else VIOLET, k, "c")
        text(cx, "пътищата заедно = цялото разстояние" if i == 0 else "изминали са един и същ път", X + 270, 515, 22, MUTED, k, "c")

# ---------- 5. Спри и реши ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    prob_box(cx, "Колоездач тръгва със скорост 12 km/h. След 30 min по същия път тръгва втори със скорост 18 km/h. След колко време вторият ще настигне първия?", ap(t, 0.2), h=80, size=23)
    c0, c1 = T["s1"][1], T["s2"][0]
    kr = ap(t, at(T, "s1", 0.4)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        text(cx, "Твой ред!", 640, 270, 44, VIOLET, kr, "c")
        pause_icon(cx, 330, 310, 40, kr); text(cx, "Спри филмчето и реши в тетрадката", 390, 343, 32, INK, kr)
        Xc, Yc, R = 640, 480, 78
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(14); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 22, 64, VIOLET, kr, "c")
        else: pause_icon(cx, Xc - 22, Yc - 28, 56, kr)
    if t > c1 - 0.3:
        step(cx, 1, "x h — времето на втория;  първият: x + 1/2 h", 270, ap(t, at(T, "s2", 0.1)))
        kk = ap(t, at(T, "s2", 0.7))
        if kk > 0:
            step(cx, 2, "", 345, kk); eq(cx, A([("18x = 12(x +", {}), ("§1|2", {}), (")", {}), ("   пътищата са равни", {"c": MUTED})], kk), 145, 352, 30, t, "l", gap=6)
        step(cx, 3, "6x = 6   →   x = 1 h", 420, ap(t, at(T, "s3", 0.1)))
        k3 = ap(t, at(T, "s3", 0.4))
        cx.set_source_rgba(*OK, 0.12 * k3); rrect(cx, 240, 460, 800, 70, 18); cx.fill()
        text(cx, "Настига го след 1 час", 640, 505, 32, OK, k3, "c")
        text(cx, "Проверка: 18 · 1 = 18 km;  12 · 1,5 = 18 km ✓", 640, 585, 26, INK, ap(t, at(T, "s3", 0.65)), "c")

# ---------- 7. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    text(cx, "Видя как става.", 640, 270, 36, MUTED, ap(t, 0.2), "c")
    text(cx, "Сега е твой ред!", 640, 360, 72, VIOLET, ap(t, at(T, "x1", 0.15)), "c")
    k = ap(t, at(T, "x1", 0.7))
    text(cx, "Когато филмчето свърши, натисни бутона", 640, 450, 28, MUTED, k, "c")
    text(cx, "„Към опита на живо“ — там е и листът за печат.", 640, 500, 32, BLUE, k, "c")
    text(cx, "Математиката се учи, като се решава.", 640, 610, 28, INK, ap(t, at(T, "x1", 0.85)), "c")




SCENES = [(["a1", "a2", "a3"], scene_svt), (["p1", "p2", "p3", "p4", "p5", "p6"], scene_meet), (["e1", "e2"], scene_error),
          (["k1"], scene_kinds), (["s1", "s2", "s3"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
