# „Мит или факт?“ за „Електрично напрежение“ — m1 (кукичка след увода), m2 (разкритие преди обобщението). Птиците на жицата.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, "..", "7-fizika-tok"))
from engine import *
from film_common import _plain, ap
from tok import put, circ, glow, tag, tick, sign, qmark, along, plen, run, WOOD, WHITE, TAU

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Електрично напрежение"
BROWN, BROWND, CREAM, CAP = (0.60, 0.41, 0.26), (0.38, 0.25, 0.16), (0.95, 0.88, 0.77), (0.47, 0.30, 0.20)
BOOT, BOOTD = (0.98, 0.76, 0.10), (0.72, 0.50, 0.02)

# (начало, край, изречение) — измерено по паузите в m1.wav / m2.wav
SEG = {
 "m1": [(0.0, 1.56, "Мит или факт?"), (2.25, 8.95, "Птиците кацат спокойно на жиците с ток, защото краката им ги пазят като гумени ботуши."), (9.84, 12.9, "Запомни какво мислиш, в края ще разберем.")],
 "m2": [(0.28, 0.76, "А сега:"), (1.21, 2.67, "мит или факт?"), (3.62, 4.14, "Мит!"), (5.14, 7.77, "Напрежението винаги е между две точки."),
        (8.27, 15.04, "През птицата ще потече ток само ако между двете места, с които тя докосва жиците, има напрежение."),
        (15.61, 23.85, "Но двата ѝ крака са на една и съща жица, а жицата е отличен проводник: по нея напрежението почти не намалява."),
        (24.45, 30.16, "Затова между краката на птицата то е почти нула и токът си продължава по жицата."),
        (30.81, 38.87, "Опасно е, ако птицата докосне едновременно две жици или жица и стълб, например с крак и с крило."),
        (39.70, 45.0, "Тогава между тези две точки има хиляди волта и токът минава през тялото ѝ.")]}

def S(T, k, i, word=None):
    """начало на i-тото изречение или на дума в него"""
    a, b, s = SEG[k][i]; f = 0
    if word:
        p = _plain(s); j = p.find(_plain(word)); assert j >= 0, word; f = j / len(p)
    return T[k][0] + a + (b - a) * f

# ---------- рисунки ----------
def boot(cx, x, y, s, k):
    """гумен ботуш; (x, y) = мястото на стъпалото върху жицата"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); q = max(0.05, s * (0.5 + 0.5 * k)); cx.scale(q, q)
    cx.new_path(); cx.move_to(-7, -26); cx.line_to(7, -26); cx.line_to(7, -11); cx.curve_to(17, -11, 20, -6, 20, 0); cx.line_to(-8, 0); cx.close_path()
    cx.set_source_rgba(*BOOT, k); cx.fill_preserve(); cx.set_source_rgba(*BOOTD, k); cx.set_line_width(1.8); cx.stroke()
    cx.new_path(); cx.rectangle(-9, -28, 18, 5); cx.set_source_rgba(*BOOTD, k); cx.fill()
    cx.new_path(); cx.move_to(-3, -20); cx.line_to(-3, -8); cx.set_source_rgba(1, 1, 1, 0.6 * k); cx.set_line_width(2); cx.stroke()
    cx.restore()

def bird(cx, x, y, s, k, wing=None, legs=(-10, 10), boots=0.0, sing=0.0, fold=0.0):
    """врабче, гледа надясно; (x, y) = точка на жицата между краката. wing = връх на разперено крило (локални координати)"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.push_group(); cx.set_line_cap(1); cx.set_line_join(1)
    # опашка
    cx.new_path(); cx.move_to(-22, -46); cx.line_to(-66, -30); cx.line_to(-62, -18); cx.line_to(-22, -30); cx.close_path()
    cx.set_source_rgb(*BROWND); cx.fill()
    # крака
    cx.set_source_rgb(0.78, 0.45, 0.25); cx.set_line_width(3.2)
    for lx in legs:
        fy = lerp(0, -14, fold)
        cx.new_path(); cx.move_to(lx * 0.6, -24); cx.line_to(lx, fy); cx.stroke()
        cx.new_path(); cx.move_to(lx - 5, fy); cx.line_to(lx + 7, fy); cx.stroke()
    # тяло
    cx.save(); cx.translate(0, -43); cx.rotate(-0.35); cx.scale(35, 24); cx.new_path(); cx.arc(0, 0, 1, 0, TAU); cx.restore()
    cx.set_source_rgb(*BROWN); cx.fill()
    cx.save(); cx.translate(9, -37); cx.rotate(-0.5); cx.scale(25, 16); cx.new_path(); cx.arc(0, 0, 1, 0, TAU); cx.restore()
    cx.set_source_rgb(*CREAM); cx.fill()
    # глава
    circ(cx, 27, -68, 17, CREAM, 1)
    cx.new_path(); cx.arc(27, -68, 17, math.pi * 0.92, math.pi * 1.95); cx.close_path(); cx.set_source_rgb(*CAP); cx.fill()
    circ(cx, 33, -68, 3.4, INK, 1); circ(cx, 34.2, -69.2, 1.1, WHITE, 1)
    circ(cx, 24, -58, 4.5, BROWND, 0.55)
    cx.set_source_rgb(0.93, 0.62, 0.15); o = 4 * sing
    cx.new_path(); cx.move_to(42, -72); cx.line_to(57, -67 - o); cx.line_to(42, -66); cx.close_path(); cx.fill()
    cx.new_path(); cx.move_to(42, -66); cx.line_to(54, -65 + o); cx.line_to(42, -61); cx.close_path(); cx.fill()
    # крило
    cx.new_path()
    if wing:
        wx, wy = wing
        nx, ny = (1, 0) if abs(wy + 45) > abs(wx) else (0, 1)
        cx.move_to(-20 * nx - 4 * ny, -44 - 12 * ny)
        cx.curve_to(lerp(-20 * nx, wx, .5) - 14 * nx, lerp(-44, wy, .5) - 14 * ny, wx - 4 * nx, wy - 4 * ny, wx, wy)
        cx.curve_to(wx + 10 * nx, wy + 10 * ny, lerp(16 * nx, wx, .4) + 10 * nx, lerp(-44, wy, .4) + 16 * ny, 16 * nx - 2 * ny, -44 + 12 * ny)
        cx.close_path()
    else:
        cx.move_to(14, -52); cx.curve_to(2, -64, -24, -54, -44, -30); cx.curve_to(-22, -24, 8, -28, 14, -52); cx.close_path()
    cx.set_source_rgb(*BROWND); cx.fill_preserve(); cx.set_source_rgb(*CREAM); cx.set_line_width(1.5); cx.stroke()
    for lx in legs: boot(cx, lx, 0, 0.62, boots)
    cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

def sag(x, x0, x1, y, d): u = (x - x0) / (x1 - x0); return y + d * 4 * u * (1 - u)

def cable(cx, x0, x1, y, d, k, lw=5):
    cx.new_path(); cx.move_to(x0, y)
    for i in range(1, 61): xx = lerp(x0, x1, i / 60); cx.line_to(xx, sag(xx, x0, x1, y, d))
    cx.set_source_rgba(*INK, k); cx.set_line_width(lw); cx.stroke()

def pole(cx, x, y0, y1, k, bar=True):
    cx.new_path(); cx.rectangle(x - 10, y0, 20, y1 - y0); cx.set_source_rgba(*WOOD, k); cx.fill()
    if bar:
        for yy in (y0 + 28, y0 + 108):
            cx.new_path(); cx.rectangle(x - 34, yy, 68, 11); cx.set_source_rgba(*mix(WOOD, INK, 0.25), k); cx.fill()
            cx.new_path(); rrect(cx, x - 8, yy - 20, 16, 20, 4); cx.set_source_rgba(0.35, 0.55, 0.62, k); cx.fill()

def fly_in(cx, x, y, s, t, t0, d=0.8):
    """врабчето долита отгоре вдясно, маха с крила и каца"""
    if t <= t0: return
    f = min(1, (t - t0) / d); e = 1 - (1 - f) ** 2
    wing = None if f >= 1 else (-14, -46 - 52 * math.cos(f * 6 * math.pi))
    bird(cx, x + 210 * (1 - e), y - 120 * (1 - e) ** 1.4, s, min(1, f * 4), wing, fold=1 - max(0, f * 4 - 3))

def dot(cx, x, y, k):
    circ(cx, x, y, 8, ENERGY, k, mix(ENERGY, INK, 0.6), 1.5)

# ---------- m1 ----------
def scene_myth(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    t0 = T["m1"][0]
    kw = ap(t, t0 + 1.55, 0.5); X0, X1 = 80, 1210
    pole(cx, X0, 130, 700, kw); pole(cx, X1, 130, 700, kw)
    cable(cx, X0, X1, 138, 26, kw, 4); cable(cx, X0, X1, 218, 90, kw, 5)
    sign(cx, 820, 700, ap(t, t0 - 0.1), "МИТ", BAD); sign(cx, 1060, 700, ap(t, t0 + 0.8), "ФАКТ", OK)
    kb = ap(t, S(T, "m1", 1, "гумени"), 0.4)
    for i, x in enumerate((300, 600, 900)): fly_in(cx, x, sag(x, X0, X1, 218, 90) - 2, 1.05, t, S(T, "m1", 1) + i * 0.95)
    kl = ap(t, S(T, "m1", 1, "краката") - 0.1)
    if kl > 0:   # лупа с краката
        x, y, r = 300, 548, 122; by = sag(300, X0, X1, 218, 90)
        cx.set_source_rgba(*VIOLET, 0.7 * kl); cx.set_line_width(3); cx.set_dash([7, 7])
        for sg in (-1, 1): cx.new_path(); cx.move_to(300 + sg * 24, by + 8); cx.line_to(x + sg * r * 0.8, y - r * 0.6); cx.stroke()
        cx.set_dash([])
        cx.save(); cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.set_source_rgba(1, 1, 1, kl); cx.fill_preserve(); cx.clip()
        cx.new_path(); cx.move_to(x - r, y + 66); cx.line_to(x + r, y + 66); cx.set_source_rgba(*INK, kl); cx.set_line_width(15); cx.stroke()
        bird(cx, x, y + 59, 3.6, kl, legs=(-13, 13)); 
        for i, lx in enumerate((-13, 13)): boot(cx, x + lx * 3.6, y + 59, 2.5, ap(t, S(T, "m1", 1, "гумени") + i * 0.35, 0.3))
        cx.restore()
        cx.new_path(); cx.arc(x, y, r, 0, TAU); cx.set_source_rgba(*VIOLET, kl); cx.set_line_width(6); cx.stroke()
    put(cx, 560, 560, ap(t, S(T, "m1", 2)), lambda c, k: qmark(c, 0, 0, k), sc=1.7)

# ---------- m2 ----------
WY, BX, BS, LEG = 450, 350, 2.5, 20          # жица, голямата птица, мащаб, разкрач
FL, FR = BX - LEG * BS, BX + LEG * BS

def shock(cx, pts, f):
    """път на тока през тялото: червена пунктирана линия, която се изтегля"""
    if f <= 0: return
    L = plen(pts); n = 40
    for col, lw in ((WHITE, 9), (BAD, 5)):
        cx.new_path(); cx.move_to(*pts[0])
        for i in range(1, n + 1):
            p = along(pts, min(L - 0.01, L * f * i / n)); cx.line_to(p[0], p[1])
        cx.set_dash([13, 9] if col == BAD else []); cx.set_line_cap(0); cx.set_line_width(lw); cx.set_source_rgba(*col, 1); cx.stroke()
    cx.set_dash([])

def touch(cx, x, y, k, hot):
    if k <= 0: return
    glow(cx, x, y, 9, BAD, hot * k, 5, 0.10); circ(cx, x, y, 9, mix(VIOLET, BAD, hot), k, WHITE, 2.5)

def scene_reveal(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    tm = S(T, "m2", 2); km = ap(t, tm, 0.35)
    # табелите: ФАКТ изчезва, МИТ „удря“ и остава
    kf = 1 - km
    if kf > 0: cx.push_group(); sign(cx, 1170, 282, 1, "ФАКТ", OK, 0.72); cx.pop_group_to_source(); cx.paint_with_alpha(kf)
    b = max(0, min(1, (t - tm) / 0.5)); sign(cx, 990, 282, 1, "МИТ", BAD, 0.72 + 0.16 * math.sin(math.pi * b))
    tick(cx, 1092, 200, 22, ap(t, tm + 0.3))
    # голямата птица на жицата
    cx.new_path(); cx.move_to(0, WY); cx.line_to(690, WY); cx.set_source_rgba(*INK, 1); cx.set_line_width(9); cx.stroke()
    tn = S(T, "m2", 6, "нула"); tr = S(T, "m2", 6, "токът")
    clk = run(t, [(S(T, "m2", 5, "отличен"), S(T, "m2", 5, "намалява") + 0.7), (tr, T["m2"][0] + 30.4)], 110)
    ke = ap(t, S(T, "m2", 5, "отличен") - 0.3)
    if ke > 0:
        for i in range(-1, 9):
            x = (i * 86 + clk % 86) - 20
            if x < 684: dot(cx, x, WY, ke)
    ks = ap(t, tr + 0.5, 0.2) * (1 - ap(t, T["m2"][0] + 30.3, 0.2))
    bird(cx, BX, WY - 4, BS, 1, legs=(-LEG, LEG), sing=ks)
    f = (t - tm) / 0.9     # ботушите изхвърчат
    for i, sg in enumerate((-1, 1)):
        if f <= 0: boot(cx, BX + sg * LEG * BS, WY - 4, 1.75, 1)
        elif f < 1:
            cx.save(); cx.translate(BX + sg * (LEG * BS + 230 * f), WY - 4 - 330 * f + 620 * f * f); cx.rotate(sg * 5 * f); boot(cx, 0, 0, 1.75, 1 - max(0, f - 0.7) / 0.3); cx.restore()
    for i, (dx, dy) in enumerate(((195, -215), (240, -250))): text(cx, "♪", BX + dx, WY + dy, 44 + 8 * i, VIOLET, ap(t, tr + 0.6 + 0.35 * i, 0.3), "c")
    # двете точки и U между тях
    kp = ap(t, S(T, "m2", 3, "между")); kp2 = ap(t, S(T, "m2", 3, "между") + 0.45); ku = ap(t, S(T, "m2", 3, "точки"))
    for x, k in ((FL, kp), (FR, kp2)):
        if k > 0:
            glow(cx, x, WY, 11, VIOLET, k, 5, 0.08); circ(cx, x, WY, 11, VIOLET, k, WHITE, 3)
            cx.new_path(); cx.move_to(x, WY + 18); cx.line_to(x, WY + 58); cx.set_source_rgba(*VIOLET, k); cx.set_line_width(3); cx.set_dash([6, 5]); cx.stroke(); cx.set_dash([])
    if ku > 0:
        cx.set_line_width(4); cx.set_source_rgba(*VIOLET, ku); cx.new_path(); cx.move_to(FL + 4, WY + 48); cx.line_to(FR - 4, WY + 48); cx.stroke()
        for x, d in ((FL + 2, 1), (FR - 2, -1)): cx.new_path(); cx.move_to(x, WY + 48); cx.line_to(x + 13 * d, WY + 40); cx.line_to(x + 13 * d, WY + 56); cx.close_path(); cx.fill()
    k0 = ap(t, tn - 0.15, 0.35)
    text(cx, "U", BX, WY + 112, 58, VIOLET, ku * (1 - k0), "c"); put(cx, BX, WY + 112, k0, lambda c, k: text(c, "U ≈ 0", 0, 0, 62, OK, k, "c"))
    # опасните случаи
    th = S(T, "m2", 8, "хиляди"); tb = S(T, "m2", 8, "токът"); hot = ap(t, th)
    # 1) крак на едната жица, крило до другата
    k1 = ap(t, S(T, "m2", 7, "две жици")); s = 1.12; x1, yb, yt = 900, 462, 330
    if k1 > 0:
        for yy in (yt, yb): cx.new_path(); cx.move_to(770, yy); cx.line_to(1080, yy); cx.set_source_rgba(*INK, k1); cx.set_line_width(6); cx.stroke()
        tip = (-12, (yt - yb) / s + 1); bird(cx, x1, yb - 2, s, k1, wing=tip)
        A, B = (x1 + 10 * s, yb), (x1 + tip[0] * s, yt)
        shock(cx, [A, (x1 + 4, yb - 46), (x1 - 6, yb - 72), B], ap(t, tb, 0.8))
        touch(cx, *A, k1, hot); touch(cx, *B, k1, hot)
        put(cx, 1164, 408, hot, lambda c, k: text(c, "хиляди V", 0, 0, 29, BAD, k, "c"))
    # 2) крак на жицата, крило до стълба
    k2 = ap(t, S(T, "m2", 7, "жица и стълб")); yb2, px = 672, 800
    if k2 > 0:
        pole(cx, px, 520, 706, k2, bar=False)
        cx.new_path(); cx.move_to(px + 10, yb2); cx.line_to(1080, yb2); cx.set_source_rgba(*INK, k2); cx.set_line_width(6); cx.stroke()
        cx.new_path(); rrect(cx, px + 8, yb2 - 9, 26, 18, 5); cx.set_source_rgba(0.35, 0.55, 0.62, k2); cx.fill()
        x2 = 925; tip = ((px + 11 - x2) / s, -78); bird(cx, x2, yb2 - 2, s, k2, wing=tip)
        A, B = (x2 + 10 * s, yb2), (px + 11, yb2 - 78 * s)
        shock(cx, [A, (x2 + 4, yb2 - 44), (x2 - 14, yb2 - 58), B], ap(t, tb, 0.8))
        touch(cx, *A, k2, hot); touch(cx, *B, k2, hot)
        put(cx, 1164, 618, hot, lambda c, k: text(c, "хиляди V", 0, 0, 29, BAD, k, "c"))
