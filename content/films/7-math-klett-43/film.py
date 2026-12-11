# Филмче „Уравнението ax + b = 0“ (7 кл., Клет, урок 43)
# python3 film.py            → film.mp4
# python3 film.py 12.5 40    → кадри за преглед (PNG) в тези секунди
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Математика · 7. клас", "Уравнението ax + b = 0"

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)


# ---------- 0. Какво е ax + b = 0 ----------
def badge(cx, x, y, n, k, col=VIOLET):
    if k <= 0: return
    cx.set_source_rgba(*col, k); cx.arc(x, y, 17, 0, 2 * math.pi); cx.fill()
    text(cx, str(n), x, y + 8, 22, (1, 1, 1), k, "c")

EXAMPLES = [  # (реплика, част, оригинал, нормален вид, етикет)
    ("d2", 0.0, [("2x", {}), ("+", {}), ("8", {}), ("=", {}), ("0", {})], None, [("a = 2,  b = 8", {})]),
    ("d3", 0.05, [("5x", {}), ("=", {}), ("15", {})], [("5x", {}), ("−", {}), ("15", {}), ("=", {}), ("0", {})], [("a = 5,  b = −15", {})]),
    ("d4", 0.05, [("3(x − 2)", {}), ("=", {}), ("0", {})], [("3x", {}), ("−", {}), ("6", {}), ("=", {}), ("0", {})], [("a = 3,  b = −6", {})]),
    ("d5", 0.05, [("4x + 1", {}), ("=", {}), ("x + 7", {})], [("3x", {}), ("−", {}), ("6", {}), ("=", {}), ("0", {})], [("a = 3,  b = −6", {})]),
    ("d6", 0.02, [("§1|2", {}), ("x + 1", {}), ("=", {}), ("0", {})], None, [("a =", {}), ("§1|2", {}), (",  b = 1", {})]),
    ("d6", 0.45, [("7 − x", {}), ("=", {}), ("0", {})], [("−x", {}), ("+", {}), ("7", {}), ("=", {}), ("0", {})], [("a = −1,  b = 7", {})]),
]

def scene_def(cx, t, T):
    header(cx, SUBJ, TITLE, "Какво е ax + b = 0")
    k0 = ap(t, 0.2) * (1 - ap(t, T["d1"][0] - 0.4, 0.5))
    if k0 > 0:
        text(cx, "ax + b = 0", 640, 360, 110, BLUE, k0, "c")
        text(cx, "линейно уравнение с едно неизвестно", 640, 430, 30, MUTED, k0, "c")
    k = ap(t, T["d1"][0] - 0.1)
    if k <= 0: return
    toks = [("a", {"c": BLUE, "a": k, "blink": at(T, "d1", 0.33)}), ("x", {"c": VIOLET, "a": k, "blink": at(T, "d1", 0.02)}), (" + ", {"a": k}),
            ("b", {"c": ACCENT, "a": k, "blink": at(T, "d1", 0.55)}), (" = ", {"a": k}), ("0", {"a": k})]
    _, _, pos = eq(cx, toks, 640, 200, 64, t, gap=4)
    lab = [(0, "число пред x", BLUE, 0.33, "r", 262), (1, "неизвестното", VIOLET, 0.05, "c", 290), (3, "число без x", ACCENT, 0.55, "l", 262)]
    for i, s, col, f, al, yy in lab:
        kk = ap(t, at(T, "d1", f)); xc = pos[i][0] + pos[i][1] / 2
        lx = xc + 8 if al == "r" else xc - 8 if al == "l" else xc
        cx.set_source_rgba(*col, kk); cx.set_line_width(2); cx.move_to(xc, 212); cx.line_to(xc, yy - 22); cx.stroke()
        text(cx, s, lx, yy, 22, col, kk, al)
    kc = ap(t, at(T, "d1", 0.85))
    text(cx, "a и b — коефициенти", 1020, 205, 22, MUTED, kc, "c")
    for n, (lid, f, orig, norm, tag) in enumerate(EXAMPLES):
        ke = ap(t, at(T, lid, f))
        if ke <= 0: continue
        col, row = n % 2, n // 2
        x0, y0 = 50 + col * 600, 306 + row * 92
        cx.set_source_rgba(1, 1, 1, ke); rrect(cx, x0, y0, 580, 84, 16); cx.fill()
        cx.set_source_rgba(*LINE, ke); cx.set_line_width(2); rrect(cx, x0, y0, 580, 84, 16); cx.stroke()
        x1, w1, _ = eq(cx, [(s, dict(o, a=ke)) for s, o in orig], x0 + 22, y0 + 44, 30, t, "l")
        kn = ap(t, at(T, lid, f + (0.5 if lid != "d6" else 0.3))) if norm else 0
        if norm and kn > 0:
            arrow(cx, x1 + w1 + 16, y0 + 34, x1 + w1 + 62, y0 + 34, kn, MUTED, 3)
            eq(cx, [(s, dict(o, a=kn, c=BLUE)) for s, o in norm], x1 + w1 + 78, y0 + 44, 30, t, "l")
        kt = ap(t, at(T, lid, f + (0.75 if lid in ("d3",) else 0.6 if lid != "d6" else 0.35))) if norm else ap(t, at(T, lid, f + 0.4))
        eq(cx, [(s, dict(o, a=kt, c=ACCENT)) for s, o in tag], x0 + 22, y0 + 74, 20, t, "l", gap=6)
    kb = ap(t, at(T, "d7", 0.05))
    if kb > 0:
        cx.set_source_rgba(*VIOLET, kb); rrect(cx, 160, 600, 960, 76, 20); cx.fill()
        text(cx, "6 различни на вид — 1 тип:  ax + b = 0", 640, 650, 32, (1, 1, 1), kb, "c")

# ---------- 1. Везната ----------
def balls(cx, xs, y, n, per_row, r, alphas=None, lift=None):
    for i in range(n):
        row, col = divmod(i, per_row); a = 1 if alphas is None else alphas[i]
        if a <= 0: continue
        dy = 0 if lift is None or alphas[i] >= 1 else -40 * (1 - a)
        x = xs + col * (2 * r + 3) + r; yy = y - r - row * (2 * r + 2) + dy
        cx.set_source_rgba(*ACCENT, a); cx.arc(x, yy, r, 0, 2 * math.pi); cx.fill()

def scene_scale(cx, t, T):
    header(cx, SUBJ, TITLE, "Уравнението е везна")
    k = ap(t, 0.15, 0.7)
    if k <= 0: return
    cx.save(); cx.translate(0, 30 * (1 - k))
    px, py, L = 640, 290, 300
    ang = 0.0
    tw = t - 0.15
    if 0 < tw < 3: ang = 0.09 * math.exp(-1.5 * tw) * math.sin(tw * 6)
    # стойка
    cx.set_source_rgba(*INK, k); cx.move_to(px - 70, 590); cx.line_to(px + 70, 590); cx.line_to(px, 550); cx.close_path(); cx.fill()
    cx.set_line_width(10); cx.move_to(px, 550); cx.line_to(px, py); cx.stroke()
    ends = []
    for s in (-1, 1):
        ex = px + s * L * math.cos(ang); ey = py + s * L * math.sin(ang); ends.append((ex, ey))
    cx.set_line_width(9); cx.set_line_cap(1); cx.move_to(*ends[0]); cx.line_to(*ends[1]); cx.stroke()
    cx.arc(px, py, 12, 0, 2 * math.pi); cx.fill()
    # премахване на по 6 топки (v3)
    r0 = at(T, "v3", 0.42); rem = ap(t, r0, 0.9)
    for side, (ex, ey) in enumerate(ends):
        bot = ey + 170
        cx.set_source_rgba(*MUTED, k); cx.set_line_width(2)
        cx.move_to(ex, ey); cx.line_to(ex - 105, bot - 4); cx.move_to(ex, ey); cx.line_to(ex + 105, bot - 4); cx.stroke()
        cx.set_source_rgba(*INK, k); cx.set_line_width(5); cx.new_path(); cx.arc(ex, bot - 46, 118, math.radians(25), math.radians(155)); cx.stroke()
        if side == 0:
            for i in range(3):
                bx = ex - 100 + i * 44
                cx.set_source_rgba(*BLUE, k); rrect(cx, bx, bot + 58 - 44, 38, 44, 6); cx.fill()
                text(cx, "x", bx + 19, bot + 46, 26, (1, 1, 1), k, "c")
            al = [k * (1 - rem)] * 6
            balls(cx, ex + 36, bot + 58, 6, 3, 11, al, True)
        else:
            al = [k * (1 - rem) if i >= 12 else k for i in range(18)]
            balls(cx, ex - 84, bot + 58, 18, 6, 11, al, True)
    cx.restore()
    # уравнение под везната
    y = 660
    if t < r0:
        eq(cx, [("3x", {"c": BLUE}), ("+", {}), ("6", {"c": ACCENT}), ("=", {}), ("18", {"c": ACCENT})], 640, y, 46, t)
    elif t < r0 + 1.6:
        eq(cx, [("3x", {"c": BLUE}), ("+", {}), ("6", {"c": ACCENT}), ("− 6", {"c": BAD}), ("=", {}), ("18", {"c": ACCENT}), ("− 6", {"c": BAD})], 640, y, 46, t)
    else:
        eq(cx, [("3x", {"c": BLUE}), ("=", {}), ("12", {"c": ACCENT})], 640, y, 46, t)
        text(cx, "Пак е в равновесие", 640, 702, 24, OK, ap(t, r0 + 1.6), "c")
    text(cx, "махаме по 6 от двете страни", 640, 130 + 30, 24, BAD, ap(t, r0 - 0.2) * (1 - ap(t, r0 + 2.4)), "c")

# ---------- 2. Решен пример ----------
def scene_example(cx, t, T):
    header(cx, SUBJ, TITLE, "Решен пример")
    S = 50
    eq(cx, [("3x", {}), ("+", {"blink": at(T, "p1", 0.82)}), ("6", {"blink": at(T, "p1", 0.82)}), ("=", {}), ("0", {})], 640, 190, S, t)
    k2 = ap(t, at(T, "p2", 0.05)); m = ap(t, at(T, "p2", 0.2)); st = ap(t, at(T, "p2", 0.45), 0.6)
    if k2 > 0:
        _, _, pos = eq(cx, [("3x", {"a": k2}), ("+", {"a": k2, "strike": st}), ("6", {"a": k2, "strike": st}), ("− 6", {"a": m, "c": ACCENT, "strike": st}),
                            ("=", {"a": k2}), ("0", {"a": k2}), ("− 6", {"a": m, "c": ACCENT})], 640, 270, S, t)
        x, w = pos[-1]
        balloon(cx, "0 − 6 = −6", x + w + 40, 218, ap(t, at(T, "p2", 0.7), 0.35), 28, VIOLET, (x + w + 8, 255))
    k3 = ap(t, at(T, "p3", 0.0))
    if k3 > 0:
        eq(cx, [("3x", {"a": k3, "blink": at(T, "p3", 0.55)}), ("=", {"a": k3}), ("−6", {"a": k3})], 640, 350, S, t)
    k4 = ap(t, at(T, "p4", 0.05)); m4 = ap(t, at(T, "p4", 0.15))
    if k4 > 0:
        _, _, pos = eq(cx, [("3x", {"a": k4}), (": 3", {"a": m4, "c": ACCENT}), ("=", {"a": k4}), ("−6", {"a": k4}), (": 3", {"a": m4, "c": ACCENT})], 640, 430, S, t)
        x, w = pos[-1]
        balloon(cx, "−6 : 3 = −2", x + w + 40, 378, ap(t, at(T, "p4", 0.45), 0.35), 28, VIOLET, (x + w + 8, 415))
    k5 = ap(t, at(T, "p4", 0.78))
    if k5 > 0:
        x0, tw, _ = eq(cx, [("x", {"a": k5, "c": OK}), ("=", {"a": k5, "c": OK}), ("−2", {"a": k5, "c": OK})], 640, 515, S + 6, t)
        box(cx, x0 - 22, 515 - 62, tw + 44, 82, ap(t, at(T, "p4", 0.9)))
    # проверка
    if t > at(T, "p5", 0.0):
        kk = ap(t, at(T, "p5", 0.05))
        cx.set_source_rgba(*OK, 0.10 * kk); rrect(cx, 160, 570, 960, 100, 20); cx.fill()
        text(cx, "Проверка:", 190, 632, 30, OK, kk)
        parts = [("3 · (−2) + 6", 0.3), ("= −6 + 6", 0.55), ("= 0", 0.75)]
        xx = 360
        for s, f in parts:
            xx += text(cx, s, xx, 634, 40, INK, ap(t, at(T, "p5", f))) + 16
        check(cx, xx + 14, 618, 36, ap(t, at(T, "p5", 0.86), 0.5))


# ---------- 2б. Едно и също нещо с различни имена ----------
def scene_same(cx, t, T):
    header(cx, SUBJ, TITLE, "Едно и също нещо")
    text(cx, "Едно и също нещо — с различни имена", 640, 165, 36, VIOLET, ap(t, 0.1), "c")
    k0 = ap(t, at(T, "n1", 0.1)) * (1 - ap(t, T["n2"][0] - 0.3, 0.5))
    if k0 > 0:
        eq(cx, [("3x", {"a": k0}), ("+", {"a": k0}), ("6", {"a": k0}), ("=", {"a": k0}), ("0", {"a": k0})], 640, 290, 56, t)
        kp = ap(t, at(T, "n1", 0.35)) * (1 - ap(t, T["n2"][0] - 0.3, 0.5))
        for i, (s, col) in enumerate([("изваждаме 6 от двете страни", BLUE), ("пренасяме 6 с обратен знак", ACCENT)]):
            x = 330 + i * 620
            w = text_w(cx, s, 28) + 44
            cx.set_source_rgba(*col, kp); cx.set_line_width(3); rrect(cx, x - w / 2, 380, w, 66, 18); cx.stroke()
            text(cx, s, x, 423, 28, col, kp, "c")
        ke = ap(t, at(T, "n1", 0.72))
        text(cx, "=", 640, 432, 72, VIOLET, ke * kp, "c")
        text(cx, "едно и също", 640, 500, 28, VIOLET, ke * kp, "c")
    # --- събиране/изваждане (n1–n2), после изчезва ---
    out1 = 1 - ap(t, T["n3"][0] - 0.2, 0.5)
    k = ap(t, at(T, "n2", 0.02)) * out1
    if k > 0:
        cx.set_source_rgba(*LINE, k); cx.rectangle(639, 210, 2, 300); cx.fill()
        text(cx, "Дълъг запис: от двете страни", 330, 230, 26, BLUE, k, "c")
        text(cx, "Кратко правило: пренасяне", 965, 230, 26, ACCENT, ap(t, at(T, "n2", 0.5)) * out1, "c"); badge(cx, 790, 221, 1, ap(t, at(T, "n2", 0.5)) * out1)
        st = ap(t, at(T, "n2", 0.25), 0.6)
        eq(cx, [("3x", {"a": k}), ("+ 6", {"a": k, "strike": st}), ("− 6", {"a": k, "c": BLUE, "strike": st}), ("=", {"a": k}), ("0", {"a": k}), ("− 6", {"a": k, "c": BLUE})], 330, 320, 40, t)
        eq(cx, [("3x", {"a": ap(t, at(T, "n2", 0.4)) * out1}), ("=", {"a": ap(t, at(T, "n2", 0.4)) * out1}), ("−6", {"a": ap(t, at(T, "n2", 0.4)) * out1})], 330, 400, 44, t)
        # прескачане на +6
        kr = ap(t, at(T, "n2", 0.5)) * out1
        if kr > 0:
            A = [("3x", {"a": 0}), ("+ 6", {"a": 0}), ("=", {"a": 0}), ("0", {"a": 0})]
            B = [("3x", {"a": 0}), ("=", {"a": 0}), ("0", {"a": 0}), ("− 6", {"a": 0})]
            _, _, pa = eq(cx, A, 950, 320, 40); _, _, pb = eq(cx, B, 950, 320, 40)
            m = ease((t - at(T, "n2", 0.62)) / 1.4)
            for (s, ia, ib) in [("3x", 0, 0), ("=", 2, 1), ("0", 3, 2)]:
                text(cx, s, lerp(pa[ia][0], pb[ib][0], m), 320, 40, INK, kr)
            x = lerp(pa[1][0], pb[3][0], m); y = 320 - 50 * math.sin(math.pi * m)
            text(cx, "+ 6" if m < 0.5 else "− 6", x, y, 40, mix(ACCENT, BAD, 1 if m >= 0.5 else 0), kr)
            if 0.05 < m < 0.95:
                cx.set_source_rgba(*ACCENT, 0.5 * kr); cx.set_line_width(2); cx.set_dash([6, 6]); cx.new_path()
                cx.move_to(pa[1][0] + 20, 290); cx.curve_to(pa[1][0] + 60, 250, pb[3][0] - 20, 250, pb[3][0] + 20, 290); cx.stroke(); cx.set_dash([])
            k2 = ap(t, at(T, "n2", 0.85)) * out1
            eq(cx, [("3x", {"a": k2}), ("=", {"a": k2}), ("−6", {"a": k2})], 950, 400, 44, t)
        kk = ap(t, at(T, "n2", 0.92)) * out1
        if kk > 0:
            cx.set_source_rgba(*OK, 0.12 * kk); rrect(cx, 300, 450, 680, 70, 18); cx.fill()
            text(cx, "Пренасянето е съкращение на записа от двете страни", 640, 495, 26, OK, kk, "c")
    # --- умножение/деление (n3–n4) ---
    k = ap(t, at(T, "n3", 0.05))
    if k > 0:
        cx.set_source_rgba(*LINE, k); cx.rectangle(639, 210, 2, 210); cx.fill()
        text(cx, "Делим двете страни на 3", 330, 230, 26, BLUE, k, "c")
        eq(cx, [("3x", {"a": k}), (": 3", {"a": k, "c": BLUE}), ("=", {"a": k}), ("−6", {"a": k}), (": 3", {"a": k, "c": BLUE})], 330, 300, 40, t)
        k3 = ap(t, at(T, "n3", 0.35))
        text(cx, "Неизвестен множител =", 965, 222, 24, ACCENT, k3, "c"); badge(cx, 762, 214, 2, k3)
        text(cx, "произведение : известния множител", 950, 252, 24, ACCENT, k3, "c")
        eq(cx, [("x", {"a": k3}), ("=", {"a": k3}), ("−6 : 3", {"a": k3})], 950, 300, 40, t)
        k4 = ap(t, at(T, "n3", 0.9))
        eq(cx, [("x", {"a": k4, "c": OK}), ("=", {"a": k4, "c": OK}), ("−2", {"a": k4, "c": OK})], 330, 370, 44, t)
        eq(cx, [("x", {"a": k4, "c": OK}), ("=", {"a": k4, "c": OK}), ("−2", {"a": k4, "c": OK})], 950, 370, 44, t)
    k = ap(t, at(T, "n4", 0.03))
    if k > 0:
        cx.set_source_rgba(1, 1, 1, k); rrect(cx, 100, 410, 1080, 150, 18); cx.fill()
        cx.set_source_rgba(*LINE, k); cx.set_line_width(2); rrect(cx, 100, 410, 1080, 150, 18); cx.stroke()
        badge(cx, 140, 446, 3, k); text(cx, "Правилото на кръста", 168, 454, 24, ACCENT, k)
        y = 515; S = 46
        _, _, pos = eq(cx, [("§10|x", {"a": k}), ("=", {"a": k}), ("§5|1", {"a": k})], 300, y, S, t, gap=36)
        kx = ap(t, at(T, "n4", 0.3), 0.8)
        if kx > 0:
            (xa, wa), (xb, wb) = pos[0], pos[2]
            cx.set_source_rgba(*VIOLET, 0.85); cx.set_line_width(3)
            for (x1, y1, x2, y2) in [(xa + wa * 0.5, y - S * 0.6, xb + wb * 0.5, y + S * 0.3), (xa + wa * 0.5, y + S * 0.3, xb + wb * 0.5, y - S * 0.6)]:
                cx.move_to(x1, y1); cx.line_to(lerp(x1, x2, kx), lerp(y1, y2, kx)); cx.stroke()
        k2 = ap(t, at(T, "n4", 0.42))
        eq(cx, [("10 · 1", {"a": k2, "c": VIOLET}), ("=", {"a": k2}), ("5 · x", {"a": k2, "c": VIOLET})], 640, y, 40, t)
        text(cx, "= умножаваме двете страни по x и по 1", 640, 552, 20, MUTED, ap(t, at(T, "n4", 0.62)), "c")
        k3 = ap(t, at(T, "n4", 0.85))
        eq(cx, [("5x", {"a": k3}), ("=", {"a": k3}), ("10", {"a": k3}), ("→", {"a": k3, "c": MUTED}), ("x", {"a": k3, "c": OK}), ("=", {"a": k3, "c": OK}), ("2", {"a": k3, "c": OK})], 990, y, 40, t)
    k = ap(t, at(T, "n5", 0.1))
    if k > 0:
        cx.set_source_rgba(*VIOLET, k); rrect(cx, 160, 575, 960, 100, 20); cx.fill()
        text(cx, "Три правила — не три метода, а един.", 640, 615, 32, (1, 1, 1), k, "c")
        text(cx, "Преки пътища за: едно и също от двете страни.", 640, 655, 26, (1, 1, 1), ap(t, at(T, "n5", 0.45)), "c")

# ---------- 3. Твой ред: спри и реши ----------
def pause_icon(cx, x, y, s, a):
    cx.set_source_rgba(*VIOLET, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    text(cx, "Твой ред!", 640, 175, 44, VIOLET, ap(t, 0.1), "c")
    eq(cx, [("4x", {}), ("−", {}), ("12", {}), ("=", {}), ("0", {})], 640, 262, 64, t)
    c0, c1 = T["s1"][1], T["s2"][0]
    kr = ap(t, at(T, "s1", 0.3)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        pause_icon(cx, 330, 342, 40, kr)
        text(cx, "Спри филмчето и реши в тетрадката", 390, 375, 32, INK, kr)
        cx_, cy_ = 640, 510; R = 78
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(14); cx.new_path(); cx.arc(cx_, cy_, R, 0, 2 * math.pi); cx.stroke()
        f = 0 if t < c0 else min(1, (t - c0) / (c1 - c0))
        if t >= c0:
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(cx_, cy_, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil((c1 - t)))), cx_, cy_ + 22, 64, VIOLET, kr, "c")
        else:
            pause_icon(cx, cx_ - 22, cy_ - 28, 56, kr)
    text(cx, "пренасяме −12 → отсреща става +12", 640, 320, 22, ACCENT, ap(t, at(T, "s2", 0.3)), "c")
    k = ap(t, at(T, "s2", 0.55)); m = ap(t, at(T, "s2", 0.6))
    if k > 0:
        eq(cx, [("4x", {"a": k}), ("−", {"a": k, "strike": ap(t, at(T, "s2", 0.7))}), ("12", {"a": k, "strike": ap(t, at(T, "s2", 0.7))}), ("+ 12", {"a": m, "c": ACCENT, "strike": ap(t, at(T, "s2", 0.7))}),
                ("=", {"a": k}), ("0", {"a": k}), ("+ 12", {"a": m, "c": ACCENT})], 640, 365, 48, t)
    k = ap(t, at(T, "s2", 0.85))
    if k > 0: eq(cx, [("4x", {"a": k}), ("=", {"a": k}), ("12", {"a": k})], 640, 445, 48, t)
    k = ap(t, at(T, "s3", 0.05))
    if k > 0:
        x0, tw, pos = eq(cx, [("x", {"a": k}), ("=", {"a": k}), ("12 : 4", {"a": k}), ("=", {"a": ap(t, at(T, "s3", 0.22))}), ("3", {"a": ap(t, at(T, "s3", 0.22)), "c": OK})], 640, 525, 48, t)
        x, w = pos[-1]; box(cx, x - 10, 525 - 50, w + 20, 66, ap(t, at(T, "s3", 0.3)))
    if t > at(T, "s3", 0.45):
        kk = ap(t, at(T, "s3", 0.45))
        cx.set_source_rgba(*OK, 0.10 * kk); rrect(cx, 260, 580, 760, 92, 20); cx.fill()
        xx = 290 + text(cx, "Проверка:", 290, 638, 30, OK, kk) + 20
        for s, f in [("4 · 3 − 12", 0.55), ("= 12 − 12", 0.7), ("= 0", 0.82)]:
            xx += text(cx, s, xx, 640, 38, INK, ap(t, at(T, "s3", f))) + 14
        check(cx, xx + 12, 624, 34, ap(t, at(T, "s3", 0.9), 0.5))

# ---------- 4. Минус пред скоба ----------
def scene_minus(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай: минус пред скоба")
    S = 44
    b1 = at(T, "g3", 0.12)
    eq(cx, [("7", {}), ("−", {"blink": b1}), ("(2x", {}), ("+", {"blink": b1 + 0.5}), ("3)", {"blink": b1 + 0.5}), ("=", {}), ("0", {})], 640, 180, S, t)
    k = ap(t, at(T, "g1", 0.8)); fadew = 1 - 0.6 * ap(t, at(T, "g3", 0.85))
    if k > 0:
        wr = ap(t, at(T, "g3", 0.85), 0.5)
        text(cx, "Някой е решил така:", 120, 258, 24, MUTED, k * (1 - wr))
        text(cx, "Грешно!", 120, 258, 26, BAD, k * wr)
        _, _, pos = eq(cx, [("7", {"a": k * fadew}), ("−", {"a": k * fadew}), ("2x", {"a": k * fadew}), ("+ 3", {"a": k * fadew, "ring": ap(t, at(T, "g2", 0.68), 0.7)}),
                            ("=", {"a": k * fadew}), ("0", {"a": k * fadew})], 640, 255, S, t)
        x, w = pos[-1]
        q = ap(t, at(T, "g2", 0.85)) * (1 - ap(t, T["g3"][0] + 0.3))
        text(cx, "?", x + w + 70, 262, 80, BAD, q, "c")
        xb, wb = pos[3]
        balloon(cx, "+ 3  става  − 3", x + w + 40, 205, ap(t, at(T, "g3", 0.62), 0.35) * (1 - ap(t, at(T, "g4", 0.0))), 26, BAD, (xb + wb + 6, 245))
        if t > at(T, "g3", 0.85):
            x0 = pos[0][0]; xe = pos[-1][0] + pos[-1][1]
            kk = ap(t, at(T, "g3", 0.85), 0.5)
            cx.set_source_rgba(*BAD, 0.8); cx.set_line_width(4); cx.move_to(x0 - 10, 240); cx.line_to(lerp(x0 - 10, xe + 10, kk), 240); cx.stroke()
    k = ap(t, at(T, "g4", 0.05))
    if k > 0:
        text(cx, "Правилно:", 120, 333, 24, OK, k)
        _, _, pos = eq(cx, [("7", {"a": k, "blink": at(T, "g4", 0.55)}), ("−", {"a": k}), ("2x", {"a": k}), ("− 3", {"a": k, "c": OK, "blink": at(T, "g4", 0.55)}), ("=", {"a": k}), ("0", {"a": k})], 640, 330, S, t)
        x, w = pos[-1]
        balloon(cx, "7 − 3 = 4", x + w + 40, 280, ap(t, at(T, "g4", 0.62), 0.35) * (1 - ap(t, at(T, "g5", 0.1))), 26, VIOLET, (x + w + 8, 318))
    k = ap(t, at(T, "g4", 0.8))
    if k > 0: eq(cx, [("4", {"a": k}), ("−", {"a": k}), ("2x", {"a": k}), ("=", {"a": k}), ("0", {"a": k})], 640, 405, S, t)
    k = ap(t, at(T, "g5", 0.4))
    if k > 0:
        _, _, pos = eq(cx, [("4", {"a": k}), ("=", {"a": k}), ("2x", {"a": k})], 640, 480, S, t)
        x, w = pos[-1]; text(cx, "−2x отсреща става +2x", x + w + 40, 476, 22, ACCENT, k)
    k = ap(t, at(T, "g5", 0.75))
    if k > 0:
        x0, tw, _ = eq(cx, [("x", {"a": k, "c": OK}), ("=", {"a": k, "c": OK}), ("4 : 2 = 2", {"a": k, "c": OK})], 640, 555, S, t)
        box(cx, x0 - 20, 555 - 52, tw + 40, 70, ap(t, at(T, "g5", 0.85)))
    if t > at(T, "g6", 0.0):
        kk = ap(t, at(T, "g6", 0.05))
        cx.set_source_rgba(*OK, 0.10 * kk); rrect(cx, 150, 598, 980, 86, 20); cx.fill()
        xx = 180 + text(cx, "Проверка:", 180, 652, 28, OK, kk) + 18
        for s, f in [("7 − (2 · 2 + 3)", 0.2), ("= 7 − 7", 0.5), ("= 0", 0.72)]:
            xx += text(cx, s, xx, 654, 36, INK, ap(t, at(T, "g6", f))) + 14
        check(cx, xx + 12, 638, 32, ap(t, at(T, "g6", 0.85), 0.5))

# ---------- 5. Трите случая ----------
def scene_cases(cx, t, T):
    header(cx, SUBJ, TITLE, "Колко решения?")
    X = [60, 455, 850]; Wc = 370; Y = 150; Hc = 440
    q = ap(t, at(T, "c1", 0.3))
    for i in range(3):
        k = ap(t, at(T, "c1", [0.0, 0.42, 0.72][i]))
        if i > 0 and k <= 0:
            if q > 0:
                cx.set_source_rgba(*LINE, q); cx.set_line_width(3); rrect(cx, X[i], Y, Wc, Hc, 22); cx.stroke()
                text(cx, "?", X[i] + Wc / 2, Y + Hc / 2 + 30, 90, LINE, q, "c")
            continue
        col = [BLUE, BAD, OK][i]
        cx.set_source_rgba(1, 1, 1, k); rrect(cx, X[i], Y, Wc, Hc, 22); cx.fill()
        cx.set_source_rgba(*col, k); cx.set_line_width(4); rrect(cx, X[i], Y, Wc, Hc, 22); cx.stroke()
        cxm = X[i] + Wc / 2
        head = ["a ≠ 0", "0 · x = 5", "0 · x = 0"][i]; sub = ["един корен", "няма решение", "всяко число е решение"][i]
        text(cx, head, cxm, Y + 80, 46, col, k, "c"); text(cx, sub, cxm, Y + 130, 28, INK, k, "c")
        if i == 0:
            text(cx, "3x = −6", cxm, Y + 230, 38, INK, ap(t, at(T, "c1", 0.08)), "c")
            text(cx, "x = −2", cxm, Y + 290, 38, OK, ap(t, at(T, "c1", 0.14)), "c")
        if i == 1:
            for j, (s, f) in enumerate([("0 · 7 = 0", 0.52), ("0 · (−3) = 0", 0.57), ("0 · 100 = 0", 0.62)]):
                a = ap(t, at(T, "c1", f)); text(cx, s, cxm - 40, Y + 215 + j * 58, 32, INK, a, "c"); text(cx, "≠ 5", cxm + 125, Y + 215 + j * 58, 30, BAD, a, "c")
            text(cx, "x ∈ ∅", cxm, Y + 405, 34, BAD, ap(t, at(T, "c1", 0.68)), "c")
        if i == 2:
            for j, (s, f) in enumerate([("0 · 7 = 0", 0.8), ("0 · (−3) = 0", 0.85), ("0 · 100 = 0", 0.9)]):
                a = ap(t, at(T, "c1", f)); text(cx, s, cxm - 30, Y + 215 + j * 58, 32, INK, a, "c"); check(cx, cxm + 115, Y + 205 + j * 58, 22, a)
            text(cx, "x ∈ ℚ", cxm, Y + 405, 34, OK, ap(t, at(T, "c1", 0.97)), "c")
    text(cx, "Важно е какво остава пред x — числото a.", 640, 655, 26, MUTED, ap(t, at(T, "c1", 0.15)), "c")

# ---------- 6. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    text(cx, "Видя как става.", 640, 250, 36, MUTED, ap(t, 0.2), "c")
    text(cx, "Сега е твой ред!", 640, 340, 72, VIOLET, ap(t, at(T, "e1", 0.15)), "c")
    k = ap(t, at(T, "e1", 0.7))
    text(cx, "Когато филмчето свърши, натисни бутона", 640, 440, 28, MUTED, k, "c")
    text(cx, "„Към опита на живо“ — там е и листът за печат.", 640, 490, 32, BLUE, k, "c")
    text(cx, "Математиката се учи, като се решава.", 640, 600, 28, INK, ap(t, at(T, "e1", 0.85)), "c")

SCENES = [(["v1", "d1", "d2", "d3", "d4", "d5", "d6", "d7"], scene_def), (["v2", "v3"], scene_scale), (["p1", "p2", "p3", "p4", "p5"], scene_example), (["n1", "n2", "n3", "n4", "n5"], scene_same), (["s1", "s2", "s3"], scene_you),
          (["g1", "g2", "g3", "g4", "g5", "g6"], scene_minus), (["c1"], scene_cases), (["e1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio"))
    total += 1.5
    print("дължина", round(total, 1), "s")
    out = os.path.join(HERE, "film.mp4")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
        if sys.argv[1] == "tl": pass
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), out)
        print("готово", out)
