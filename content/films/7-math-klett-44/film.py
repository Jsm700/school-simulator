# Филмче „Уравнението (ax + b)(cx + d) = 0“ (7 кл., Клет, урок 44)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Математика · 7. клас", "Уравнението (ax + b)(cx + d) = 0"

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)
def A(toks, k): return [(s, dict(o, a=k * o.get("a", 1))) for s, o in toks]

def tree(cx, t, y0, top, left, right, k0, kb, kl, kr, size=46, word_blink=None):
    """Уравнение горе и два клона (или) с по едно уравнение отдолу"""
    if k0 > 0: eq(cx, A(top, k0), 640, y0, size, t)
    if kb > 0:
        arrow(cx, 600, y0 + 18, 400, y0 + 70, kb, MUTED, 3); arrow(cx, 680, y0 + 18, 880, y0 + 70, kb, MUTED, 3)
        b = blink(t, word_blink) if word_blink is not None else 0
        text(cx, "или", 640, y0 + 74, 30, mix(VIOLET, ACCENT, b), kb, "c")
    for side, toks, k in ((0, left, kl), (1, right, kr)):
        for i, row in enumerate(toks):
            kk = k[i] if isinstance(k, (list, tuple)) else k
            if kk > 0: eq(cx, A(row, kk), 380 if side == 0 else 900, y0 + 125 + i * 64, size - 4, t)

# ---------- 1. Правилото ----------
def scene_rule(cx, t, T):
    header(cx, SUBJ, TITLE, "Правилото")
    k0 = ap(t, 0.2) * (1 - ap(t, at(T, "i2", 0.0) - 0.3, 0.5))
    if k0 > 0:
        eq(cx, [("(ax + b)", {"c": BLUE, "a": k0}), ("·", {"a": k0}), ("(cx + d)", {"c": ACCENT, "a": k0}), ("=", {"a": k0}), ("0", {"a": k0})], 640, 330, 70, t)
        kk = ap(t, at(T, "i1", 0.6)) * k0
        text(cx, "линейно", 470, 410, 30, BLUE, kk, "c"); text(cx, "линейно", 780, 410, 30, ACCENT, kk, "c")
        text(cx, "две уравнения от миналия урок", 640, 480, 28, MUTED, ap(t, at(T, "i1", 0.75)) * k0, "c")
    k = ap(t, at(T, "i2", 0.15))
    if k > 0:
        cx.set_source_rgba(*ENERGY, 0.25 * k); rrect(cx, 190, 160, 900, 150, 22); cx.fill()
        text(cx, "A · B = 0", 640, 220, 50, INK, k, "c")
        text(cx, "⇔   A = 0   или   B = 0", 640, 285, 40, VIOLET, ap(t, at(T, "i2", 0.55)), "c")
    rows = [("3 · 0 = 0", OK, 0.05), ("0 · 7 = 0", OK, 0.3), ("5 · 2 = 10 ≠ 0", BAD, 0.6)]
    for i, (s, col, f) in enumerate(rows):
        kk = ap(t, at(T, "i3", f))
        if kk <= 0: continue
        text(cx, s, 420, 400 + i * 80, 44, INK, kk)
        if col == OK: check(cx, 700, 385 + i * 80, 34, ap(t, at(T, "i3", f + 0.08), 0.5))
        else: text(cx, "нито един множител не е 0", 790, 400 + i * 80, 22, BAD, kk)

# ---------- 2. Решен пример ----------
def scene_example(cx, t, T):
    header(cx, SUBJ, TITLE, "Решен пример")
    top = [("(2x − 6)", {"c": BLUE}), ("(x + 4)", {"c": ACCENT}), ("=", {}), ("0", {})]
    L1 = [[("2x − 6", {"c": BLUE}), ("=", {}), ("0", {})], [("2x", {}), ("=", {}), ("6", {})], [("x", {"c": OK}), ("=", {"c": OK}), ("3", {"c": OK})]]
    R1 = [[("x + 4", {"c": ACCENT}), ("=", {}), ("0", {})], [("x", {"c": OK}), ("=", {"c": OK}), ("−4", {"c": OK})]]
    kl = [ap(t, at(T, "w2", 0.62)), ap(t, at(T, "w3", 0.08)), ap(t, at(T, "w3", 0.3))]
    kr = [ap(t, at(T, "w2", 0.82)), ap(t, at(T, "w3", 0.6))]
    tree(cx, t, 175, top, L1, R1, ap(t, 0.2), ap(t, at(T, "w2", 0.25)), kl, kr, 50, word_blink=at(T, "o1", 0.15))
    if kl[2] > 0: box(cx, 300, 175 + 125 + 2 * 64 - 48, 160, 64, ap(t, at(T, "w3", 0.4)))
    if kr[1] > 0: box(cx, 812, 175 + 125 + 64 - 48, 176, 64, ap(t, at(T, "w3", 0.7)))
    if t > at(T, "w4", 0.0):
        kk = ap(t, at(T, "w4", 0.02))
        cx.set_source_rgba(*OK, 0.10 * kk); rrect(cx, 120, 560, 1040, 120, 20); cx.fill()
        text(cx, "Проверка:", 150, 600, 26, OK, kk)
        eq(cx, [("x = 3:", {"a": ap(t, at(T, "w4", 0.1))}), ("(2·3 − 6)(3 + 4)", {"a": ap(t, at(T, "w4", 0.15))}), ("=", {"a": ap(t, at(T, "w4", 0.25))}), ("0 · 7 = 0", {"a": ap(t, at(T, "w4", 0.3)), "c": OK})], 330, 600, 30, t, "l")
        eq(cx, [("x = −4:", {"a": ap(t, at(T, "w4", 0.55))}), ("(2·(−4) − 6)(−4 + 4)", {"a": ap(t, at(T, "w4", 0.6))}), ("=", {"a": ap(t, at(T, "w4", 0.7))}), ("(−14) · 0 = 0", {"a": ap(t, at(T, "w4", 0.75)), "c": OK})], 330, 655, 30, t, "l")
    ko = ap(t, at(T, "o1", 0.05)) * (1 - ap(t, T["o1"][1] + 0.6, 0.4))
    if ko > 0:
        balloon(cx, "„или“ — стига едната скоба да е 0", 760, 120, ko, 24, VIOLET, (680, 255))

# ---------- 3. Типичната грешка ----------
def scene_error(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай: не дели на x")
    eq(cx, [("x", {"c": BLUE}), ("(x − 5)", {"c": ACCENT}), ("=", {}), ("0", {})], 640, 175, 52, t, gap=6)
    k = ap(t, at(T, "e1", 0.8)); wr = ap(t, at(T, "e3", 0.05), 0.5)
    if k > 0:
        text(cx, "Някой е решил така:", 120, 262, 24, MUTED, k * (1 - wr)); text(cx, "Грешно!", 120, 262, 26, BAD, k * wr)
        fadew = 1 - 0.55 * wr
        k1 = ap(t, at(T, "e2", 0.05)) * fadew
        text(cx, "делим двете страни на x  ( : x )", 640, 258, 28, ACCENT, k1, "c")
        k2 = ap(t, at(T, "e2", 0.35)) * fadew
        eq(cx, [("x − 5", {"a": k2}), ("=", {"a": k2}), ("0", {"a": k2})], 640, 312, 40, t)
        k3 = ap(t, at(T, "e2", 0.5)) * fadew
        eq(cx, [("x", {"a": k3}), ("=", {"a": k3}), ("5", {"a": k3})], 640, 372, 40, t)
        q = ap(t, at(T, "e2", 0.9)) * (1 - ap(t, T["e3"][0] + 0.2))
        text(cx, "?", 760, 382, 80, BAD, q, "c")
        if wr > 0:
            cx.set_source_rgba(*BAD, 0.85 * wr); cx.set_line_width(4)
            cx.move_to(560, 300); cx.line_to(lerp(560, 720, wr), 300); cx.stroke(); cx.move_to(600, 360); cx.line_to(lerp(600, 680, wr), 360); cx.stroke()
            balloon(cx, "x може да е 0, а на 0 не се дели!", 780, 330, ap(t, at(T, "e3", 0.12), 0.4), 24, BAD, (760, 270))
    kc = ap(t, at(T, "e3", 0.45))
    if kc > 0:
        text(cx, "Правилно:", 120, 470, 26, OK, kc)
        eq(cx, [("x = 0", {"a": kc, "c": OK}), ("или", {"a": kc, "c": VIOLET}), ("x − 5 = 0", {"a": kc})], 640, 470, 42, t, gap=30)
        k5 = ap(t, at(T, "e3", 0.75))
        x0, tw, _ = eq(cx, [("x₁ = 0", {"a": k5, "c": OK}), (";", {"a": k5}), ("x₂ = 5", {"a": k5, "c": OK})], 640, 560, 46, t, gap=18)
        box(cx, x0 - 20, 560 - 50, tw + 40, 68, ap(t, at(T, "e3", 0.85)))

# ---------- 4. Спри и реши ----------
def pause_icon(cx, x, y, s, a):
    cx.set_source_rgba(*VIOLET, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    text(cx, "Твой ред!", 640, 175, 44, VIOLET, ap(t, 0.1), "c")
    eq(cx, [("(3x − 6)", {"c": BLUE}), ("(x + 1)", {"c": ACCENT}), ("=", {}), ("0", {})], 640, 262, 60, t, gap=8)
    c0, c1 = T["s1"][1], T["s2"][0]
    kr = ap(t, at(T, "s1", 0.3)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        pause_icon(cx, 330, 342, 40, kr); text(cx, "Спри филмчето и реши в тетрадката", 390, 375, 32, INK, kr)
        X, Y, R = 640, 510, 78
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(14); cx.new_path(); cx.arc(X, Y, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(X, Y, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), X, Y + 22, 64, VIOLET, kr, "c")
        else: pause_icon(cx, X - 22, Y - 28, 56, kr)
    L1 = [[("3x − 6", {"c": BLUE}), ("=", {}), ("0", {})], [("x", {"c": OK}), ("=", {"c": OK}), ("2", {"c": OK})]]
    R1 = [[("x + 1", {"c": ACCENT}), ("=", {}), ("0", {})], [("x", {"c": OK}), ("=", {"c": OK}), ("−1", {"c": OK})]]
    if t > c1 - 0.3:
        tree(cx, t, 262, [], L1, R1, 0, ap(t, at(T, "s2", 0.05)), [ap(t, at(T, "s2", 0.1)), ap(t, at(T, "s2", 0.3))], [ap(t, at(T, "s2", 0.45)), ap(t, at(T, "s2", 0.62))], 50)

# ---------- 5. Първо разлагаме ----------
def scene_factor(cx, t, T):
    header(cx, SUBJ, TITLE, "Първо разлагаме")
    k = ap(t, 0.2)
    eq(cx, [("x² − 9", {"a": k}), ("=", {"a": k}), ("0", {"a": k})], 330, 200, 44, t)
    text(cx, "a² − b² = (a − b)(a + b)", 330, 245, 22, VIOLET, ap(t, at(T, "f1", 0.7)), "c")
    k2 = ap(t, at(T, "f2", 0.05))
    eq(cx, [("(x − 3)", {"a": k2, "c": BLUE}), ("(x + 3)", {"a": k2, "c": ACCENT}), ("=", {"a": k2}), ("0", {"a": k2})], 330, 310, 44, t, gap=6)
    k3 = ap(t, at(T, "f2", 0.6))
    eq(cx, [("x₁ = 3", {"a": k3, "c": OK}), (";", {"a": k3}), ("x₂ = −3", {"a": k3, "c": OK})], 330, 390, 40, t, gap=14)
    cx.set_source_rgba(*LINE, ap(t, at(T, "f3", 0.0))); cx.rectangle(639, 160, 2, 280); cx.fill()
    k4 = ap(t, at(T, "f3", 0.02))
    eq(cx, [("3x² − 12x", {"a": k4}), ("=", {"a": k4}), ("0", {"a": k4})], 950, 200, 44, t)
    text(cx, "изнасяме общия множител 3x", 950, 245, 22, VIOLET, ap(t, at(T, "f3", 0.35)), "c")
    k5 = ap(t, at(T, "f3", 0.45))
    eq(cx, [("3x", {"a": k5, "c": BLUE}), ("(x − 4)", {"a": k5, "c": ACCENT}), ("=", {"a": k5}), ("0", {"a": k5})], 950, 310, 44, t, gap=6)
    k6 = ap(t, at(T, "f3", 0.7))
    eq(cx, [("x₁ = 0", {"a": k6, "c": OK}), (";", {"a": k6}), ("x₂ = 4", {"a": k6, "c": OK})], 950, 390, 40, t, gap=14)
    text(cx, "не делим на x!", 950, 440, 24, BAD, ap(t, at(T, "f3", 0.85)), "c")
    kb = ap(t, at(T, "f4", 0.1))
    if kb > 0:
        cx.set_source_rgba(*VIOLET, kb); rrect(cx, 160, 520, 960, 120, 20); cx.fill()
        text(cx, "разложи  →  произведение = 0  →  две линейни уравнения", 640, 570, 30, (1, 1, 1), kb, "c")
        text(cx, "Формулите за съкратено умножение са ключът.", 640, 615, 26, (1, 1, 1), ap(t, at(T, "f4", 0.5)), "c")

# ---------- 6. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    text(cx, "Видя как става.", 640, 270, 36, MUTED, ap(t, 0.2), "c")
    text(cx, "Сега е твой ред!", 640, 360, 72, VIOLET, ap(t, at(T, "x1", 0.15)), "c")
    k = ap(t, at(T, "x1", 0.7))
    text(cx, "Когато филмчето свърши, натисни бутона", 640, 450, 28, MUTED, k, "c")
    text(cx, "„Към опита на живо“ — там е и листът за печат.", 640, 500, 32, BLUE, k, "c")
    text(cx, "Математиката се учи, като се решава.", 640, 610, 28, INK, ap(t, at(T, "x1", 0.85)), "c")

SCENES = [(["i1", "i2", "i3"], scene_rule), (["w1", "w2", "w3", "w4", "o1"], scene_example), (["e1", "e2", "e3"], scene_error),
          (["s1", "s2"], scene_you), (["f1", "f2", "f3", "f4"], scene_factor), (["x1"], scene_end)]

if __name__ == "__main__":
    tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
