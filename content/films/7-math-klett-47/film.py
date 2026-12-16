# Филмче „Уравнения, свеждащи се до линейни“ (7 кл., Клет, урок 47)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Математика · 7. клас", "Уравнения, свеждащи се до линейни"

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


# ---------- 1. Рецептата ----------
def scene_recipe(cx, t, T):
    header(cx, SUBJ, TITLE, "Рецептата")
    k0 = ap(t, 0.2)
    eq(cx, A([("x²", {"c": BLUE}), (",", {}), ("x³", {"c": BLUE}), (",", {}), ("x⁴", {"c": BLUE}), ("→", {"c": MUTED}), ("линейни", {"c": OK})], k0), 640, 190, 54, t, gap=16)
    steps = [("1", "Всичко на една страна  →  … = 0", "r2", 0.1), ("2", "Разложи на мно́жители  (общ мно́жител, формули)".replace("́", ""), "r3", 0.02), ("3", "Произведение = 0  →  линейни уравнения", "r3", 0.55)]
    for i, (n, s, lid, f) in enumerate(steps):
        k = ap(t, at(T, lid, f))
        if k <= 0: continue
        y = 280 + i * 110
        cx.set_source_rgba(1, 1, 1, k); rrect(cx, 140, y, 1000, 84, 18); cx.fill()
        cx.set_source_rgba(*VIOLET, k); cx.set_line_width(3); rrect(cx, 140, y, 1000, 84, 18); cx.stroke()
        cx.arc(190, y + 42, 22, 0, 2 * math.pi); cx.fill(); text(cx, n, 190, y + 52, 28, (1, 1, 1), k, "c")
        text(cx, s, 240, y + 54, 32, INK, k)
    text(cx, "като в урок 44", 1080, 625, 24, MUTED, ap(t, at(T, "r3", 0.85)), "r")

# ---------- 2. Решен пример 16 = x⁴ ----------
def scene_example(cx, t, T):
    header(cx, SUBJ, TITLE, "Решен пример")
    rows = [(E("16  =  x⁴"), "p1", 0.0, ""), (E("16 − x⁴  =  0"), "p1", 0.6, "всичко вляво"), (E("4² − (x²)²  =  0"), "p2", 0.2, "a² − b²"), (E("(4 − x²)(4 + x²)  =  0"), "p2", 0.75, "")]
    for i, (toks, lid, f, note) in enumerate(rows):
        k = ap(t, at(T, lid, f)) * (1 - 0.55 * ap(t, at(T, "p3", 0.1)))
        if k <= 0: continue
        x0, tw, _ = eq(cx, A(toks, k), 520, 165 + i * 56, 38, t)
        if note: text(cx, note, x0 + tw + 30, 161 + i * 56, 22, ACCENT, k)
    k = ap(t, at(T, "p3", 0.1))
    if k > 0:
        _, _, pos = eq(cx, A([("(2 − x)", {"c": BLUE}), ("(2 + x)", {"c": ACCENT}), ("(4 + x²)", {"c": MUTED}), ("=", {}), ("0", {})], k), 640, 430, 52, t, gap=10)
        for j, (s, col, lid, f) in enumerate([("x = 2", OK, "p3", 0.55), ("x = −2", OK, "p3", 0.8), ("≥ 4 > 0, няма корен", BAD, "p4", 0.4)]):
            kk = ap(t, at(T, lid, f)); xm = pos[j][0] + pos[j][1] / 2
            y2 = 478 if j < 2 else 530
            arrow(cx, xm, 448, xm, y2, kk, MUTED, 3); text(cx, s, xm, y2 + 32, 28 if j < 2 else 24, col, kk, "c")
    k = ap(t, at(T, "p4", 0.85))
    if k > 0:
        x0, tw, _ = eq(cx, A([("x₁ = 2", {"c": OK}), (";", {}), ("x₂ = −2", {"c": OK})], k), 640, 650, 44, t, gap=18)
        box(cx, x0 - 20, 604, tw + 40, 64, ap(t, at(T, "p4", 0.92)))

# ---------- 3. Типичната грешка ----------
def scene_error(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай: не дели на израз с x")
    eq(cx, E("x³ − 1  =  (x − 1)(5x − 7)"), 640, 170, 44, t)
    k = ap(t, at(T, "e1", 0.8)); wr = ap(t, at(T, "e3", 0.05), 0.5); fw = 1 - 0.55 * wr; out = 1.0
    if k > 0 and out > 0:
        text(cx, "Някой е решил така:", 80, 240, 22, MUTED, k * (1 - wr) * out); text(cx, "Грешно!", 80, 240, 24, BAD, k * wr * out)
        rows = [(E("(x − 1)(x² + x + 1)  =  (x − 1)(5x − 7)"), 0.08, ""), (E("x² + x + 1  =  5x − 7"), 0.45, ": (x − 1)"), (E("x² − 4x + 8  =  0"), 0.6, "няма решение…")]
        for i, (toks, f, note) in enumerate(rows):
            kk = ap(t, at(T, "e2", f)) * fw * out
            if kk <= 0: continue
            x0, tw, _ = eq(cx, A(toks, kk), 640, 240 + i * 58, 36, t)
            if note: text(cx, note, x0 + tw + 24, 236 + i * 58, 22, ACCENT if i == 1 else BAD, kk)
        text(cx, "?", 1120, 330, 80, BAD, ap(t, at(T, "e2", 0.9)) * (1 - ap(t, T["e3"][0] + 0.2)), "c")
        balloon(cx, "при x = 1:  x − 1 = 0 — на 0 не се дели!", 560, 380, ap(t, at(T, "e3", 0.15), 0.4) * (1 - ap(t, at(T, "e3", 0.68))), 24, BAD, (900, 300))
    k = ap(t, at(T, "e3", 0.7))
    if k > 0:
        text(cx, "Правилно: не делим, а изнасяме (x − 1)", 640, 455, 26, OK, k, "c")
    k = ap(t, at(T, "e4", 0.05))
    if k > 0:
        _, _, pos = eq(cx, A([("(x − 1)", {"c": BLUE}), ("(x² − 4x + 8)", {"c": ACCENT}), ("=", {}), ("0", {})], k), 640, 525, 48, t, gap=10)
        for j, (s, col, f) in enumerate([("x = 1", OK, 0.45), ("?", ACCENT, 0.85)]):
            kk = ap(t, at(T, "e4", f)); xm = pos[j][0] + pos[j][1] / 2
            arrow(cx, xm, 545, xm, 575, kk, MUTED, 3); text(cx, s, xm, 612, 34, col, kk, "c")

# ---------- 4. Точен квадрат (v2, 16.12: 8 = 4 + 4, „една четворка в повече“) ----------
def brace(cx, x0, x1, y, k, col):
    if k <= 0: return
    cx.set_source_rgba(*col, k); cx.set_line_width(4)
    cx.move_to(x0, y - 10); cx.line_to(x0, y); cx.line_to(x1, y); cx.line_to(x1, y - 10); cx.stroke()

def scene_square(cx, t, T):
    header(cx, SUBJ, TITLE, "Отделяме точен квадрат")
    gone = 1 - ap(t, at(T, "q2b", 0.0), 0.6)              # редовете 2–3 си свършват работата
    b8 = at(T, "q1c", 0.05)
    eq(cx, [("x² − 4x", {"c": ACCENT}), ("+", {"c": ACCENT}), ("8", {"c": ACCENT, "blink": b8})], 640, 180, 54, t)
    # (x − 2)² = x² − 4x + 4
    k = ap(t, at(T, "q1b", 0.05)) * gone
    if k > 0:
        eq(cx, A([("(x − 2)²", {"c": BLUE}), ("=", {}), ("x² − 4x", {}), ("+ 4", {"c": BLUE, "blink": at(T, "q1b", 0.7)})], k), 640, 258, 38, t)
        text(cx, "пълният квадрат иска + 4", 640, 296, 22, MUTED, ap(t, at(T, "q1b", 0.75)) * gone, "c")
    # 8 = 4 + 4
    k = ap(t, at(T, "q1c", 0.25)) * gone
    if k > 0:
        eq(cx, A([("8", {}), ("=", {}), ("4", {"c": BLUE}), ("+", {}), ("4", {"c": OK})], k), 640, 352, 44, t)
    # x² − 4x + 4 + 4  (след като редовете 2–3 изчезнат, долният блок се качва нагоре)
    dy = 150 * ap(t, at(T, "q2b", 0.1), 0.8)
    cx.save(); cx.translate(0, -dy)
    k = ap(t, at(T, "q1c", 0.55))
    if k > 0:
        _, _, pos = eq(cx, A([("x² − 4x", {"c": BLUE}), ("+ 4", {"c": BLUE}), ("+ 4", {"c": OK})], k), 640, 425, 44, t)
        kb = ap(t, at(T, "q1c", 0.7))
        brace(cx, pos[0][0] - 4, pos[1][0] + pos[1][1] + 4, 442, kb, BLUE)
        text(cx, "за квадрата", (pos[0][0] + pos[1][0] + pos[1][1]) / 2, 470, 20, BLUE, kb * (1 - ap(t, at(T, "q2", 0.0))), "c")
        text(cx, "отделно", pos[2][0] + pos[2][1] / 2, 470, 20, OK, ap(t, at(T, "q1c", 0.85)) * (1 - ap(t, at(T, "q2", 0.0))), "c")
        bx = (pos[0][0] + pos[1][0] + pos[1][1]) / 2
    # x² − 4x + 8 = (x − 2)² + 4
    k = ap(t, at(T, "q2", 0.05))
    if k > 0:
        _, _, p2 = eq(cx, A([("x² − 4x + 8", {}), ("=", {}), ("(x − 2)²", {"c": BLUE}), ("+ 4", {"c": OK})], k), 640, 530, 48, t, gap=14)
        xm = p2[2][0] + p2[2][1] / 2
        arrow(cx, bx, 448, xm, 490, ap(t, at(T, "q2", 0.1)), BLUE, 3)
        kk = ap(t, at(T, "q2", 0.6)) * (1 - ap(t, at(T, "q2b", 0.05)))
        text(cx, "една четворка в повече", p2[3][0] + p2[3][1] / 2, 576, 22, OK, kk, "c")
        for j, s, col, f in ((2, "≥ 0", BLUE, 0.15), (3, "> 0", OK, 0.3)):
            kk = ap(t, at(T, "q2b", f)); xm = p2[j][0] + p2[j][1] / 2
            arrow(cx, xm, 548, xm, 572, kk, MUTED, 3); text(cx, s, xm, 604, 30, col, kk, "c")
        text(cx, "винаги поне 4 → никога 0 → няма корен", 640, 650, 28, BAD, ap(t, at(T, "q2b", 0.6)), "c")
    cx.restore()
    k = ap(t, at(T, "q3", 0.1))
    if k > 0:
        cx.set_source_rgba(*OK, 0.12 * k); rrect(cx, 330, 620, 620, 64, 18); cx.fill()
        text(cx, "Един-единствен корен:  x = 1", 640, 664, 34, OK, k, "c")
    k = ap(t, at(T, "q4", 0.3))
    if k > 0:
        text(cx, "Под филмчето: „Подробно решение“ — всяка стъпка и защо", 640, 590, 24, BLUE, k, "c")

# ---------- 5. Спри и реши ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    text(cx, "Твой ред!", 640, 175, 44, VIOLET, ap(t, 0.1), "c")
    eq(cx, [("x³ − 9x", {"c": BLUE}), ("=", {}), ("0", {})], 640, 262, 62, t)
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
        for i, (toks, f) in enumerate([(E("x(x² − 9)  =  0"), 0.1), (E("x(x − 3)(x + 3)  =  0"), 0.4)]):
            eq(cx, A(toks, ap(t, at(T, "s2", f))), 640, 360 + i * 70, 46, t)
        k = ap(t, at(T, "s2", 0.8))
        x0, tw, _ = eq(cx, A([("x₁ = 0", {"c": OK}), (";", {}), ("x₂ = 3", {"c": OK}), (";", {}), ("x₃ = −3", {"c": OK})], k), 640, 530, 46, t, gap=16)
        box(cx, x0 - 20, 482, tw + 40, 68, ap(t, at(T, "s2", 0.88)))

# ---------- 6. Модул в модул ----------
def scene_nested(cx, t, T):
    header(cx, SUBJ, TITLE, "Модул в модул")
    eq(cx, E("||2x − 1| − 5|  =  3"), 640, 165, 46, t)
    kb = ap(t, at(T, "n2", 0.05))
    arrow(cx, 600, 180, 400, 215, kb, MUTED, 3); arrow(cx, 680, 180, 880, 215, kb, MUTED, 3); text(cx, "или", 640, 215, 26, VIOLET, kb, "c")
    for side, (a, b, f1, f2) in enumerate([("|2x − 1| − 5  =  3", "|2x − 1|  =  8", 0.1, 0.65), ("|2x − 1| − 5  =  −3", "|2x − 1|  =  2", 0.3, 0.85)]):
        xc = 380 if side == 0 else 900
        eq(cx, A(E(a), ap(t, at(T, "n2", f1))), xc, 255, 34, t); eq(cx, A(E(b), ap(t, at(T, "n2", f2))), xc, 310, 38, t)
    subs = [(250, "2x − 1  =  8", "x  =  4,5", 0.05, 0.15), (510, "2x − 1  =  −8", "x  =  −3,5", 0.2, 0.3), (770, "2x − 1  =  2", "x  =  1,5", 0.48, 0.58), (1030, "2x − 1  =  −2", "x  =  −0,5", 0.65, 0.75)]
    for i, (xc, a, b, f1, f2) in enumerate(subs):
        k1 = ap(t, at(T, "n3", f1)); par = 380 if i < 2 else 900
        arrow(cx, par + (-30 if i % 2 == 0 else 30), 325, xc, 365, k1, MUTED, 2)
        eq(cx, A(E(a), k1), xc, 400, 28, t); eq(cx, A(E(b, OK), ap(t, at(T, "n3", f2))), xc, 450, 30, t)
    k = ap(t, at(T, "n3", 0.88))
    if k > 0:
        cx.set_source_rgba(*OK, 0.12 * k); rrect(cx, 190, 520, 900, 110, 20); cx.fill()
        text(cx, "4 корена:  4,5;  −3,5;  1,5;  −0,5", 640, 572, 36, OK, k, "c")
        text(cx, "модулите се махат отвън навътре", 640, 612, 22, MUTED, k, "c")

# ---------- 7. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    text(cx, "Видя как става.", 640, 270, 36, MUTED, ap(t, 0.2), "c")
    text(cx, "Сега е твой ред!", 640, 360, 72, VIOLET, ap(t, at(T, "x1", 0.15)), "c")
    k = ap(t, at(T, "x1", 0.7))
    text(cx, "Когато филмчето свърши, натисни бутона", 640, 450, 28, MUTED, k, "c")
    text(cx, "„Към опита на живо“ — там е и листът за печат.", 640, 500, 32, BLUE, k, "c")
    text(cx, "Математиката се учи, като се решава.", 640, 610, 28, INK, ap(t, at(T, "x1", 0.85)), "c")


SCENES = [(["r1", "r2", "r3"], scene_recipe), (["p1", "p2", "p3", "p4"], scene_example), (["e1", "e2", "e3", "e4"], scene_error),
          (["q1", "q1b", "q1c", "q2", "q2b", "q3", "q4"], scene_square), (["s1", "s2"], scene_you), (["n1", "n2", "n3"], scene_nested), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
