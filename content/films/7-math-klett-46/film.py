# Филмче „Уравнението |ax + b| = c“ (7 кл., Клет, урок 46)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Математика · 7. клас", "Уравнението |ax + b| = c"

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

# ---------- 1. Какво е модул ----------
def scene_modul(cx, t, T):
    header(cx, SUBJ, TITLE, "Какво е модул")
    k0 = ap(t, 0.2) * (1 - ap(t, at(T, "m2", 0.0) - 0.3, 0.5))
    if k0 > 0:
        text(cx, "|ax + b| = c", 640, 350, 100, BLUE, k0, "c"); text(cx, "уравнение с модул", 640, 420, 30, MUTED, k0, "c")
    k = ap(t, at(T, "m2", 0.02))
    if k <= 0: return
    ka = ap(t, at(T, "m2", 0.25), 1.0); kb = ap(t, at(T, "m2", 0.55), 1.0)
    X = numline(cx, 330, -5, 5, k, 240, 1040, marks=[(3, BLUE), (-3, ACCENT)] if ka > 0 else [], arcs=[(3, BLUE, ka), (-3, ACCENT, kb)])
    text(cx, "3 стъпки", (X(0) + X(3)) / 2, 255, 22, BLUE, ka, "c"); text(cx, "3 стъпки", (X(0) + X(-3)) / 2, 255, 22, ACCENT, kb, "c")
    eq(cx, [("|3| = 3", {"c": BLUE, "a": ap(t, at(T, "m2", 0.35))}), ("   ", {"a": 0}), ("|−3| = 3", {"c": ACCENT, "a": ap(t, at(T, "m2", 0.7))})], 640, 450, 46, t, gap=40)
    kc = ap(t, at(T, "m3", 0.15))
    if kc > 0:
        cx.set_source_rgba(*ENERGY, 0.25 * kc); rrect(cx, 290, 520, 700, 110, 22); cx.fill()
        text(cx, "|a| ≥ 0  винаги", 640, 572, 44, INK, kc, "c"); text(cx, "разстоянието не е отрицателно", 640, 612, 24, MUTED, ap(t, at(T, "m3", 0.4)), "c")

# ---------- 2. Решен пример ----------
def scene_example(cx, t, T):
    header(cx, SUBJ, TITLE, "Решен пример")
    eq(cx, [("|2x − 5|", {"c": BLUE}), ("=", {}), ("9", {"c": ACCENT, "blink": at(T, "p1", 0.6)})], 640, 170, 54, t)
    text(cx, "Кои числа имат модул 9?", 640, 225, 26, VIOLET, ap(t, at(T, "p1", 0.6)) * (1 - ap(t, at(T, "p3", 0.0))), "c")
    k = ap(t, at(T, "p2", 0.0)) * (1 - ap(t, at(T, "p3", 0.0) - 0.3, 0.5))
    if k > 0:
        numline(cx, 340, -10, 10, k, 200, 1080, marks=[(9, ACCENT), (-9, ACCENT)], arcs=[(9, ACCENT, ap(t, at(T, "p2", 0.15), 1.0)), (-9, ACCENT, ap(t, at(T, "p2", 0.3), 1.0))])
        text(cx, "9  и  −9", 640, 460, 40, ACCENT, ap(t, at(T, "p2", 0.45)), "c")
    L = [E("2x − 5  =  9", INK), E("2x  =  14", INK), E("x  =  7", OK)]
    R = [E("2x − 5  =  −9", INK), E("2x  =  −4", INK), E("x  =  −2", OK)]
    kl = [ap(t, at(T, "p3", 0.05)), ap(t, at(T, "p3", 0.25)), ap(t, at(T, "p3", 0.35))]
    kr = [ap(t, at(T, "p3", 0.55)), ap(t, at(T, "p3", 0.75)), ap(t, at(T, "p3", 0.85))]
    tree(cx, t, 170, None, L, R, 0, ap(t, at(T, "p3", 0.0)), kl, kr, 48)
    if t > at(T, "p4", 0.0):
        kk = ap(t, at(T, "p4", 0.02))
        cx.set_source_rgba(*OK, 0.10 * kk); rrect(cx, 120, 560, 1040, 120, 20); cx.fill()
        text(cx, "Проверка:", 150, 600, 26, OK, kk)
        eq(cx, [("x = 7:", {"a": ap(t, at(T, "p4", 0.1))}), ("|2·7 − 5| = |9| = 9", {"a": ap(t, at(T, "p4", 0.18)), "c": OK})], 330, 600, 30, t, "l")
        eq(cx, [("x = −2:", {"a": ap(t, at(T, "p4", 0.5))}), ("|2·(−2) − 5| = |−9| = 9", {"a": ap(t, at(T, "p4", 0.6)), "c": OK})], 330, 655, 30, t, "l")

# ---------- 3. Трите случая ----------
def scene_cases(cx, t, T):
    header(cx, SUBJ, TITLE, "Числото отдясно решава")
    X = [60, 455, 850]; Wc = 370; Y = 150; Hc = 440
    data = [("c > 0", "два корена", BLUE, "k1", ["|2x − 5| = 9", "x = 7 или x = −2"]),
            ("c = 0", "един корен", OK, "k2", ["|x − 3| = 0", "x − 3 = 0", "x = 3"]),
            ("c < 0", "няма решение", BAD, "k3", ["|x − 5| = −4", "разстояние ≠ −4", "x ∈ ∅"])]
    for i, (h, sub, col, lid, rows) in enumerate(data):
        k = ap(t, at(T, lid, 0.02))
        if k <= 0: continue
        cx.set_source_rgba(1, 1, 1, k); rrect(cx, X[i], Y, Wc, Hc, 22); cx.fill()
        cx.set_source_rgba(*col, k); cx.set_line_width(4); rrect(cx, X[i], Y, Wc, Hc, 22); cx.stroke()
        m = X[i] + Wc / 2
        text(cx, h, m, Y + 80, 50, col, k, "c"); text(cx, sub, m, Y + 130, 30, INK, k, "c")
        for j, r in enumerate(rows):
            text(cx, r, m, Y + 230 + j * 62, 32 if j == 0 else 28, OK if (j == len(rows) - 1 and i < 2) else BAD if (i == 2 and j > 0) else INK, ap(t, at(T, lid, 0.25 + j * 0.2)), "c")
    text(cx, "|ax + b| = c", 640, 655, 30, MUTED, ap(t, 0.3), "c")

# ---------- 4. Типичната грешка ----------
def scene_error(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай: два случая")
    eq(cx, [("|x + 2|", {"c": BLUE}), ("=", {}), ("6", {"c": ACCENT})], 640, 175, 52, t)
    k = ap(t, at(T, "e1", 0.8)); wr = ap(t, at(T, "e3", 0.05), 0.5)
    if k > 0:
        text(cx, "Някой е решил така:", 120, 262, 24, MUTED, k * (1 - wr)); text(cx, "Непълно!", 120, 262, 26, BAD, k * wr)
        fw = 1 - 0.5 * wr
        eq(cx, A(E("x + 2  =  6"), ap(t, at(T, "e2", 0.1)) * fw), 640, 262, 42, t)
        eq(cx, A(E("x  =  4"), ap(t, at(T, "e2", 0.4)) * fw), 640, 322, 42, t)
        text(cx, "?", 760, 330, 80, BAD, ap(t, at(T, "e2", 0.9)) * (1 - ap(t, T["e3"][0] + 0.2)), "c")
        balloon(cx, "а  x + 2 = −6 ?", 820, 220, ap(t, at(T, "e3", 0.1), 0.4) * (1 - ap(t, at(T, "e3", 0.6))), 26, BAD, (780, 250))
    kc = ap(t, at(T, "e3", 0.3))
    if kc > 0:
        text(cx, "Правилно:", 120, 430, 26, OK, kc)
        eq(cx, A([("x + 2 = 6", {}), ("или", {"c": VIOLET}), ("x + 2 = −6", {})], kc), 640, 430, 40, t, gap=30)
        k5 = ap(t, at(T, "e3", 0.6))
        x0, tw, _ = eq(cx, A([("x₁ = 4", {"c": OK}), (";", {}), ("x₂ = −8", {"c": OK})], k5), 640, 520, 46, t, gap=18)
        box(cx, x0 - 20, 470, tw + 40, 68, ap(t, at(T, "e3", 0.75)))

# ---------- 5. Спри и реши ----------
def pause_icon(cx, x, y, s, a):
    cx.set_source_rgba(*VIOLET, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    text(cx, "Твой ред!", 640, 175, 44, VIOLET, ap(t, 0.1), "c")
    eq(cx, [("|x − 3|", {"c": BLUE}), ("=", {}), ("5", {"c": ACCENT})], 640, 262, 62, t)
    c0, c1 = T["s1"][1], T["s2"][0]
    kr = ap(t, at(T, "s1", 0.3)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        pause_icon(cx, 330, 342, 40, kr); text(cx, "Спри филмчето и реши в тетрадката", 390, 375, 32, INK, kr)
        Xc, Yc, R = 640, 510, 78
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(14); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 22, 64, VIOLET, kr, "c")
        else: pause_icon(cx, Xc - 22, Yc - 28, 56, kr)
    if t > c1 - 0.3:
        tree(cx, t, 262, None, [E("x − 3  =  5"), E("x  =  8", OK)], [E("x − 3  =  −5"), E("x  =  −2", OK)], 0,
             ap(t, at(T, "s2", 0.05)), [ap(t, at(T, "s2", 0.1)), ap(t, at(T, "s2", 0.55))], [ap(t, at(T, "s2", 0.3)), ap(t, at(T, "s2", 0.75))], 50)

# ---------- 6. Модулът не е сам ----------
def scene_alone(cx, t, T):
    header(cx, SUBJ, TITLE, "Първо остави модула сам")
    rows = [(E("3|x − 1| + 2  =  8"), "t1", 0.05, ""), (E("3|x − 1|  =  6"), "t2", 0.1, "− 2 от двете страни"), (E("|x − 1|  =  2"), "t2", 0.35, ": 3 от двете страни"),
            ([("x − 1 = 2", {}), ("или", {"c": VIOLET}), ("x − 1 = −2", {})], "t2", 0.6, ""), ([("x₁ = 3", {"c": OK}), (";", {}), ("x₂ = −1", {"c": OK})], "t2", 0.8, "")]
    for i, (toks, lid, f, note) in enumerate(rows):
        k = ap(t, at(T, lid, f)) * (1 - 0.6 * ap(t, at(T, "t3", 0.0)))
        if k <= 0: continue
        x0, tw, _ = eq(cx, A(toks, k), 500, 180 + i * 66, 42, t, gap=24 if i >= 3 else None)
        if note: text(cx, note, x0 + tw + 30, 176 + i * 66, 22, ACCENT, k)
    k = ap(t, at(T, "t3", 0.05))
    if k > 0:
        cx.set_source_rgba(*ENERGY, 0.22 * k); rrect(cx, 160, 510, 960, 170, 20); cx.fill()
        text(cx, "|x − 3| = |3 − x|", 640, 560, 42, INK, k, "c")
        text(cx, "противоположни числа — едно и също разстояние до 0", 640, 600, 22, MUTED, ap(t, at(T, "t3", 0.3)), "c")
        Xf = numline(cx, 640, -4, 4, ap(t, at(T, "t3", 0.4)), 380, 900, marks=[(2, BLUE), (-2, ACCENT)], arcs=[(2, BLUE, ap(t, at(T, "t3", 0.5), 0.8)), (-2, ACCENT, ap(t, at(T, "t3", 0.6), 0.8))], labels=True)

# ---------- 7. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    text(cx, "Видя как става.", 640, 270, 36, MUTED, ap(t, 0.2), "c")
    text(cx, "Сега е твой ред!", 640, 360, 72, VIOLET, ap(t, at(T, "x1", 0.15)), "c")
    k = ap(t, at(T, "x1", 0.7))
    text(cx, "Когато филмчето свърши, натисни бутона", 640, 450, 28, MUTED, k, "c")
    text(cx, "„Към опита на живо“ — там е и листът за печат.", 640, 500, 32, BLUE, k, "c")
    text(cx, "Математиката се учи, като се решава.", 640, 610, 28, INK, ap(t, at(T, "x1", 0.85)), "c")

SCENES = [(["m1", "m2", "m3"], scene_modul), (["p1", "p2", "p3", "p4"], scene_example), (["k1", "k2", "k3"], scene_cases),
          (["e1", "e2", "e3"], scene_error), (["s1", "s2"], scene_you), (["t1", "t2", "t3"], scene_alone), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
