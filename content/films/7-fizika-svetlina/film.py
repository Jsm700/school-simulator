# Филмче „Светлина“ (физика 7 кл., Клет, урок 13) — v2 по стандарта ТЕМПО: натрупване, по едно движение, паузи между сцените, минимум текст
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
# Рисунките са в light.py.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from light import *

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Светлина"
at, W = make_sync(LINES)

def go(t, t0, d=1.0):
    """напредък на движение 0..1 (плавно)"""
    return ease((t - t0) / d)

# ---------- 1. Увертюра ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    room(cx, 1, go(t, W(T, "a0", "отваряш"), 1.4))
    for i, (w, lab) in enumerate((("откъде", "откъде?"), ("по какъв път", "по какъв път?"), ("колко бързо", "колко бързо?"))):
        k = ap(t, W(T, "a0", w)); x = 770 + i * 175
        if k <= 0: continue
        put(cx, x, 235, k, lambda c, kk: circ(c, 0, 0, 58, (1, 1, 1), kk, INK, 3))
        if i == 0: put(cx, x, 235, k, sun, 26)
        elif i == 1: put(cx, x, 235, k, lambda c, kk: ray(c, -36, 18, 36, -18, 1, kk, BEAM, 6))
        else: put(cx, x, 233, k, stopwatch, 30)
        tag(cx, lab, x, 335, k, INK, 22)

# ---------- 2. Източници ----------
SUN2, MOON2 = (150, 262), (1105, 272)
def scene_sources(cx, t, T):
    header(cx, SUBJ, TITLE, "Източници на светлина")
    tag(cx, "източник = свети сам", 470, 160, ap(t, W(T, "b1", "източник")), (0.75, 0.45, 0.0), 28)
    # топлинни
    put(cx, *SUN2, ap(t, W(T, "b1", "слънцето")), sun, 56)
    put(cx, 360, 345, ap(t, W(T, "b1", "звездите")), star, 44)
    put(cx, 190, 650, ap(t, W(T, "b1", "свещта")), candle, 150)
    kth = ap(t, W(T, "b1", "горещи"))
    put(cx, 400, 640, kth, thermo, 0.15 + 0.75 * go(t, W(T, "b1", "петстотин") - 0.3, 1.0), HOT, sc=1.3)
    tag(cx, "500 °C", 400, 425, ap(t, W(T, "b1", "петстотин") + 0.6), HOT, 26)
    tag(cx, "топлинни", 280, 700, ap(t, W(T, "b1", "топлинни")), HOT, 30)
    # студени
    put(cx, 570, 645, ap(t, W(T, "b2", "светодиодът")), led, 1.25)
    put(cx, 760, 470, ap(t, W(T, "b2", "неоновата")), neon, sc=1.1)
    kl = ap(t, W(T, "b2", "лазерът"))
    put(cx, 790, 655, kl, laser, go(t, W(T, "b2", "лазерът") + 0.4, 0.6), 150)
    kc = ap(t, W(T, "b2", "без да"))
    put(cx, 915, 610, kc, thermo, 0.12, COLD)
    put(cx, 915, 395, ap(t, W(T, "b2", "без да") + 0.6), snowflake, 26)
    tag(cx, "студени", 740, 700, ap(t, T["b2"][0] + 0.3), COLD, 30)
    # Луната
    kp = ap(t, T["b3"][0] - 0.3, 0.6)
    space_panel(cx, 975, 130, 275, 540, kp)
    tr = W(T, "b3", "отразява"); fr = go(t, tr, 1.0)
    lit = ap(t, tr + 0.9, 0.5)
    put(cx, *MOON2, ap(t, W(T, "b3", "луната")), moon, 56, lit, -1)
    text(cx, "?", MOON2[0] + 80, MOON2[1] - 40, 56, (1, 1, 1), ap(t, W(T, "b3", "не свети")) * (1 - lit))
    if fr > 0: ray(cx, SUN2[0] + 60, SUN2[1] + 1, MOON2[0] - 58, MOON2[1] - 2, fr, 1, BEAM, 5)
    put(cx, 1105, 590, ap(t, tr + 1.4), earth, 30)
    ray(cx, MOON2[0], MOON2[1] + 60, 1105, 552, go(t, tr + 1.8, 0.7), 1, (1, 0.95, 0.75), 4)
    put(cx, 1035, 440, ap(t, W(T, "b3", "планетите")), planet, 26, (0.95, 0.82, 0.55))
    put(cx, 1175, 455, ap(t, W(T, "b3", "планетите") + 0.4), planet, 40, (0.90, 0.75, 0.55), True)
    tag(cx, "отразява", 1112, 702, lit, (0.35, 0.40, 0.55), 28)

# ---------- 3. Как пътува ----------
def scene_travel(cx, t, T):
    header(cx, SUBJ, TITLE, "Как се разпространява")
    for y in (312, 512): cx.new_path(); cx.rectangle(60, y, 1160, 2); cx.set_source_rgba(*LINE, ap(t, 0.2)); cx.fill()
    # горна ивица: звук ✗ / светлина ✓
    kj = ap(t, W(T, "c1", "звукът")); tw = W(T, "c1", "празното")
    put(cx, 190, 222, kj, jar, go(t, tw, 1.0), sc=0.82)
    cross(cx, 318, 168, 22, ap(t, tw + 1.0, 0.6))
    tag(cx, "звук", 318, 228, kj, VIOLET, 24, False)
    ks = ap(t, W(T, "c1", "светлината може"), 0.6)
    space_panel(cx, 420, 126, 820, 176, ks, 7)
    put(cx, 500, 214, ks, sun, 38); put(cx, 1150, 214, ks, earth, 40)
    text(cx, "вакуум", 830, 160, 26, (1, 1, 1), ks, "c")
    td = W(T, "c1", "до нас"); ray(cx, 552, 214, 1102, 214, go(t, td, 1.1), 1, BEAM, 6)
    tick(cx, 1210, 150, 18, ap(t, td + 1.1, 0.6), (0.4, 0.95, 0.5), 7)
    # средна ивица: три среди и прав лъч
    for i, (kind, w, lab) in enumerate((("air", "въздух", "въздух"), ("water", "вода", "вода"), ("glass", "стъкло", "стъкло"))):
        k = ap(t, W(T, "c2", w)); x = 330 + i * 270
        put(cx, x, 412, k, block, kind, 250, 140)
        text(cx, lab, x, 468, 24, INK, k, "c")
    tp = W(T, "c2", "праволинейно")
    ray(cx, 110, 386, 1190, 386, go(t, tp, 1.6), 1, BEAM, 6, False)
    tl_ = W(T, "c2", "лъч"); kh = ap(t, tl_, 0.4)
    if kh > 0: ray(cx, 1170, 386, 1205, 386, 1, kh, BEAM, 6, True, False)
    tag(cx, "лъч", 1150, 345, ap(t, tl_ + 0.2), (0.75, 0.45, 0.0), 24)
    # долна ивица: сянка, свещ, лазер
    k3 = ap(t, W(T, "c3", "непрозрачните"))
    S, B, WX = (135, 615), (365, 615), 595
    put(cx, *S, k3, flashlight, sc=0.8); put(cx, *B, k3, ball, 28)
    if k3 > 0: cx.new_path(); rrect(cx, WX, 525, 16, 185, 4); cx.set_source_rgba(0.70, 0.66, 0.60, k3); cx.fill()
    tsh = W(T, "c3", "сянка"); fs = go(t, tsh, 0.9)
    if fs > 0:
        d = math.hypot(B[0] - S[0], B[1] - S[1]); half = math.asin(28 / d)
        for yw in (530, 542, 554, 573, 594, 615, 636, 657, 676, 688, 700):
            a = math.atan2(yw - S[1], WX - S[0])
            if abs(a) < half:   # спира в топката
                xe = B[0] - math.sqrt(max(0, 28 ** 2 - ((B[0] - S[0]) * math.tan(a)) ** 2)) - 2; ye = S[1] + (xe - S[0]) * math.tan(a)
            else: xe, ye = WX, yw
            ray(cx, S[0] + 4, S[1], xe, ye, fs, 0.85, BEAM, 2.5, False, False)
        ksh = ap(t, tsh + 0.8, 0.6)
        ys = WX - S[0]; h0 = ys * math.tan(half)
        cx.new_path(); cx.move_to(B[0], B[1] - 28); cx.line_to(WX, S[1] - h0); cx.line_to(WX, S[1] + h0); cx.line_to(B[0], B[1] + 28); cx.close_path()
        cx.set_source_rgba(*INK, 0.10 * ksh); cx.fill()
        cx.new_path(); cx.rectangle(WX, S[1] - h0, 16, 2 * h0); cx.set_source_rgba(*INK, 0.75 * ksh); cx.fill()
        tag(cx, "сянка", 680, 620, ksh, INK, 24)
    tc = W(T, "c3", "свещта"); put(cx, 860, 705, ap(t, tc), candle, 62, go(t, tc + 0.4, 0.8))
    tla = W(T, "c3", "лазерът"); put(cx, 1085, 615, ap(t, tla), laser, go(t, tla + 0.4, 0.6), 150, sc=0.85)

# ---------- 4. Скорост ----------
LANES = [("air", "въздуха", 1.0, "300 000"), ("water", "водата", 226 / 300, "226 000"), ("dia", "диаманта", 124 / 300, "124 000")]
def scene_speed(cx, t, T):
    header(cx, SUBJ, TITLE, "Скорост на светлината")
    ta, tb = W(T, "d1", "най-бързото"), W(T, "d1", "природата")
    for i, (fn, x) in enumerate(((cheetah, 150), (car, 360), (plane, 570), (rocket, 790))):
        put(cx, x, 205, ap(t, ta + i * (tb - ta + 0.4) / 4), fn, 1.15)
    tr = tb + 0.6; ray(cx, 40, 278, 880, 278, go(t, tr, 0.7), 1, BEAM, 7)
    k3 = ap(t, W(T, "d1", "триста"))
    if k3 > 0:
        cx.save(); cx.translate(460, 350); s = pop(k3); cx.scale(s, s); text(cx, "300 000 km/s", 0, 0, 50, (0.80, 0.45, 0.0), min(1, k3 * 1.5), "c"); cx.restore()
        text(cx, "за 1 s", 460, 385, 22, MUTED, ap(t, W(T, "d1", "секунда")), "c")
    # глобусът и 7½ обиколки
    GX, GY, R = 1065, 250, 100
    to = W(T, "d1", "обиколила"); kg = ap(t, to - 0.2)
    put(cx, GX, GY, kg, earth, 62)
    if kg > 0:
        cx.new_path(); cx.arc(GX, GY, R, 0, TAU); cx.set_source_rgba(*BEAM, 0.7 * kg); cx.set_line_width(2.5); cx.set_dash([8, 8]); cx.stroke(); cx.set_dash([])
        te = W(T, "d1", "половина") + 0.5; f = go(t, to + 0.3, te - to - 0.3) if t > to + 0.3 else 0
        n = 7.5 * f; a = -math.pi / 2 + n * TAU
        if 0 < f < 1:
            for j in range(1, 10): circ(cx, GX + R * math.cos(a - j * 0.09), GY + R * math.sin(a - j * 0.09), 9 - j * 0.7, BEAM, 0.6 * (1 - j / 10))
        circ(cx, GX + R * math.cos(a), GY + R * math.sin(a), 10, (1, 0.95, 0.6), kg if f > 0 else 0, (0.85, 0.5, 0.0), 2.5)
        if f > 0:
            s0 = "×7½" if f >= 1 else "×%d" % int(n)
            tag(cx, s0, GX + 150, GY - 80, 1, (0.80, 0.45, 0.0), 32)
    # три писти
    X0, X1 = 270, 960
    for i, (kind, w, ratio, num) in enumerate(LANES):
        y = 455 + i * 85; tw = W(T, "d2", w); k = ap(t, tw - 0.2)
        if k <= 0: continue
        cx.new_path(); cx.move_to(X0, y); cx.line_to(X1, y); cx.set_source_rgba(*MUTED, 0.5 * k); cx.set_line_width(3); cx.set_dash([10, 8]); cx.stroke(); cx.set_dash([])
        cx.new_path(); cx.rectangle(X1, y - 22, 4, 44); cx.set_source_rgba(*INK, 0.4 * k); cx.fill()
        icon = {"air": wind, "water": drop, "dia": diamond}[kind]
        put(cx, 200, y, k, icon, 0.85)
        f = go(t, tw + 0.3, 1.3); xe = lerp(X0, X0 + (X1 - X0) * ratio, f)
        if f > 0:
            cx.new_path(); cx.move_to(X0, y); cx.line_to(xe, y); cx.set_source_rgba(*BEAM, 0.45); cx.set_line_width(8); cx.set_line_cap(1); cx.stroke()
        circ(cx, xe, y, 12, (1, 0.9, 0.4), k, (0.85, 0.5, 0.0), 3)
        tag(cx, num, X0 + (X1 - X0) * ratio, y - 26, ap(t, tw + 1.4), (0.80, 0.45, 0.0) if i == 0 else INK, 22)
    tag(cx, "km/s", 1010, 460, ap(t, W(T, "d2", "километра")), MUTED, 20, False)
    # оптична плътност
    put(cx, 1200, 470, ap(t, W(T, "d3", "запиши")), pencil, 0.8)
    kb = ap(t, W(T, "d3", "по-бавно"))
    if kb > 0: arrow(cx, 1110, 440, 1110, 440 + 200 * go(t, W(T, "d3", "по-бавно"), 0.9), kb, VIOLET, 6)
    tag(cx, "оптична плътност", 1090, 700, ap(t, W(T, "d3", "оптичната")), VIOLET, 24)

# ---------- 5. Грешката ----------
def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай!")
    kn = ap(t, T["i1"][0] - 0.3)
    put(cx, 300, 320, kn, lambda c, k: (c.translate(-230, -150), notebook(c, k, 460, 300)))
    tw = W(T, "i1", "написал")
    for j, s in enumerate(("Луната е", "източник на светлина.")):
        f = go(t, tw + j * 1.0, 1.0)
        if f <= 0: continue
        cx.save(); cx.rectangle(130, 200 + j * 70, 380 * f, 70); cx.clip()
        text(cx, s, 135, 255 + j * 70, 30, (0.15, 0.30, 0.70), kn); cx.restore()
    tg = W(T, "i2", "грешно"); fg = go(t, tg, 0.5)
    if fg > 0:
        cx.set_line_cap(1); cx.set_source_rgba(*BAD, 1); cx.set_line_width(6)
        for j, w in enumerate((135, 320)):
            cx.new_path(); cx.move_to(130, 243 + j * 70); cx.line_to(130 + w * fg, 243 + j * 70); cx.stroke()
    cross(cx, 470, 175, 26, ap(t, tg + 0.4, 0.5))
    tag(cx, "осветено тяло", 300, 540, ap(t, W(T, "i2", "осветено") + 0.3), OK, 30)
    # Слънце → Луна
    SX, SY, MX, MY = 690, 330, 1020, 330
    put(cx, MX, MY, ap(t, W(T, "i2", "осветено")), moon, 60, ap(t, W(T, "i2", "слънцето") + 1.0, 0.5), -1)
    ts = W(T, "i2", "слънцето")
    put(cx, SX, SY, ap(t, ts - 0.3), sun, 50)
    ray(cx, SX + 80, SY, MX - 66, MY, go(t, ts + 0.2, 0.8), 1, BEAM, 6)
    tr = W(T, "i2", "различна")
    for i, f in enumerate((0.2, 0.5, 1.0, 0.5)):
        k = ap(t, tr + i * 0.45)
        if k <= 0: continue
        x = 760 + i * 130
        if i == 3: put(cx, x, 560, k, lambda c, kk: (c.scale(-1, 1), phase(c, kk, 44, 0.5)))
        else: put(cx, x, 560, k, phase, 44, f)
    tag(cx, "през месеца", 955, 665, ap(t, W(T, "i2", "месеца")), MUTED, 24)

# ---------- 6. Спри и реши ----------
E0, M0 = (150, 600), (1120, 200)
def _beam_pts(off):
    ax, ay = E0[0] + 30, E0[1] - 100; bx, by = M0[0] - 48, M0[1] + 18
    L = math.hypot(bx - ax, by - ay); nx, ny = -(by - ay) / L, (bx - ax) / L
    return ax + nx * off, ay + ny * off, bx + nx * off, by + ny * off
def _along(f, off):
    ax, ay, bx, by = _beam_pts(off); return lerp(ax, bx, f), lerp(ay, by, f)

def scene_solve(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    space_panel(cx, 40, 118, 1200, 345, ap(t, 0.2), 11)
    put(cx, *M0, ap(t, 0.3), moon, 50, 1, -1)
    put(cx, *E0, ap(t, 0.3), earth, 95)
    kl = ap(t, W(T, "s1", "лазерен"))
    if kl > 0:
        cx.save(); cx.translate(E0[0] + 24, E0[1] - 96); cx.rotate(math.atan2(M0[1] - E0[1], M0[0] - E0[0])); put(cx, 0, 0, kl, laser, sc=0.45); cx.restore()
    # лъчът натам (горе) и обратно (долу)
    fo = go(t, W(T, "s1", "огледало") - 0.3, 1.0); fb = go(t, W(T, "s1", "връща"), 1.0)
    ax, ay, bx, by = _beam_pts(-9); ray(cx, ax, ay, bx, by, fo, 1, LASER, 4)
    ax, ay, bx, by = _beam_pts(9); ray(cx, bx, by, ax, ay, fb, 1, LASER, 4)
    x, y = _along(0.62, -48); tag(cx, "2,5 s", x, y, ap(t, W(T, "s1", "две и половина")), (0.80, 0.45, 0.0), 26)
    kq = ap(t, W(T, "s1", "колко далеч")); kans = ap(t, W(T, "s4", "триста седемдесет") + 0.6, 0.6)
    x, y = _along(0.62, 52); tag(cx, "? km", x, y, kq * (1 - kans), (1, 1, 1) if False else INK, 26)
    tag(cx, "375 000 km", x, y, kans, OK, 28)
    countdown(cx, t, T["s1"][1], T["s2"][0], ap(t, T["s1"][1] - 0.3) * (1 - ap(t, T["s2"][0] - 0.2, 0.4)), 1190, 520, 30)
    # огледалото в лупа
    km = ap(t, W(T, "s2", "огледало"))
    if km > 0:
        LX, LY, LR = 600, 195, 64
        cx.new_path(); cx.move_to(LX + LR * 0.9, LY + 10); cx.line_to(M0[0] - 40, M0[1] + 8); cx.set_source_rgba(1, 1, 1, 0.6 * km); cx.set_line_width(2); cx.set_dash([5, 5]); cx.stroke(); cx.set_dash([])
        def lens(c, k):
            circ(c, 0, 0, LR, (0.55, 0.55, 0.58), k)
            c.save(); c.new_path(); c.arc(0, 0, LR, 0, TAU); c.clip()
            c.new_path(); c.rectangle(-LR, 20, 2 * LR, LR); c.set_source_rgba(0.72, 0.72, 0.70, k); c.fill()
            put(c, 0, 8, 1, mirror, 0.62); c.restore()
            c.new_path(); c.arc(0, 0, LR, 0, TAU); c.set_source_rgba(1, 1, 1, k); c.set_line_width(5); c.stroke()
        put(cx, LX, LY, km, lens)
    x, y = _along(0.33, -46); tag(cx, "натам →", x, y, ap(t, W(T, "s2", "тръгва")), LASER, 22)
    x, y = _along(0.33, 50); tag(cx, "← обратно", x, y, ap(t, W(T, "s2", "обратно")), LASER, 22)
    tag(cx, "× 2", 960, 345, ap(t, W(T, "s2", "два пъти")), VIOLET, 34)
    # сметките
    X = 330; Y1, Y2, Y3 = 525, 595, 668
    k1 = ap(t, W(T, "s3", "целия път"))
    if k1 > 0: text(cx, "s = v · t", X, Y1, 36, INK, k1)
    k2a = ap(t, W(T, "s3", "триста")); k2b = ap(t, W(T, "s3", "седемстотин"))
    s2a = "300 000 · 2,5"; text(cx, s2a, X, Y2, 36, INK, k2a)
    wa = text_w(cx, s2a + " ", 36); text(cx, "= 750 000 km", X + wa, Y2, 36, INK, k2b)
    tag(cx, "натам и обратно", X + wa + 380, Y2 - 10, ap(t, W(T, "s4", "натам")), MUTED, 20)
    tsc = W(T, "s4", "половината"); ksc = ap(t, tsc, 0.4) * (1 - ap(t, tsc + 1.6, 0.4))
    if ksc > 0: put(cx, X + wa + 150, Y2 - 12, ksc, scissors, 0.8, 0.35 * (1 - go(t, tsc + 0.6, 0.5)))
    k3a = ap(t, W(T, "s4", "делено")); k3b = ap(t, W(T, "s4", "триста седемдесет"))
    s3a = "750 000 : 2"; text(cx, s3a, X, Y3, 36, INK, k3a)
    wb = text_w(cx, s3a + " ", 36); text(cx, "=", X + wb, Y3, 36, INK, k3b)
    if k3b > 0:
        cx.save(); cx.translate(X + wb + text_w(cx, "= ", 36), Y3); s = pop(k3b); cx.scale(s, s); text(cx, "375 000 km", 0, 0, 40, OK, min(1, k3b * 1.5)); cx.restore()
    # ако забравиш да разделиш
    tf = W(T, "s5", "забравиш"); kf = ap(t, W(T, "s5", "два пъти"))
    if kf > 0:
        fg = go(t, W(T, "s5", "два пъти"), 1.2)
        gx, gy = lerp(M0[0], 1205, fg), lerp(M0[1], 158, fg)
        cx.new_path(); cx.move_to(M0[0] + 40, M0[1] - 12); cx.line_to(gx, gy); cx.set_source_rgba(1, 1, 1, 0.5 * kf); cx.set_line_width(2); cx.set_dash([6, 6]); cx.stroke(); cx.set_dash([])
        put(cx, gx, gy, kf, moon, 26, 0.5, -1)
        tag(cx, "750 000 km", 1110, 325, ap(t, W(T, "s5", "два пъти") + 1.0), BAD, 24)
        cross(cx, 1205, 318, 12, ap(t, W(T, "s5", "два пъти") + 1.3), BAD, 6)
    put(cx, 72, 528, ap(t, W(T, "s5", "учените")), observatory, 0.55)

# ---------- 7. Край ----------
def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "Да повторим")
    items = [("топлинни", "топлинни", lambda c, k: candle(c, k, 70), 30), ("студени", "студени", lambda c, k: led(c, k, 0.7), 34),
             ("луната", "отразява", lambda c, k: moon(c, k, 40, 1, -1), -10), ("вакуум", "и във вакуум", lambda c, k: jar(c, k), 0),
             ("праволинейно", "праволинейно", lambda c, k: ray(c, -60, 0, 60, 0, 1, k, BEAM, 7), 0),
             ("триста", "300 000 km/s", lambda c, k: stopwatch(c, k, 36), 0), ("по-плътните", "по-плътно → по-бавно", lambda c, k: diamond(c, k, 1.2), 0)]
    for i, (w, lab, fn, dy) in enumerate(items):
        row = 0 if i < 4 else 1; col = i if i < 4 else i - 4
        x = (190 + col * 300) if row == 0 else (340 + col * 300); y = 235 if row == 0 else 455
        k = ap(t, W(T, "x1", w))
        put(cx, x, y + dy * 1.4, k, fn, sc=1.05 if w == "вакуум" else 1.4)
        tag(cx, lab, x, y + 115, k, INK, 24)
    kr = ap(t, W(T, "x1", "твой ред"))
    if kr > 0:
        cx.save(); cx.translate(640, 660); s = pop(kr); cx.scale(s, s); text(cx, "Твой ред!", 0, 0, 52, VIOLET, min(1, kr * 1.5), "c"); cx.restore()

SCENES = [(["a0"], scene_overture), (["b1", "b2", "b3"], scene_sources), (["c1", "c2", "c3"], scene_travel), (["d1", "d2", "d3"], scene_speed),
          (["i1", "i2"], scene_err), (["s1", "s2", "s3", "s4", "s5"], scene_solve), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
