# Филмче „Спектър на светлината“ (физика 7 кл., Клет, урок 23, стр. 56–57). Нишката: лимонът на екрана (a0 → f1)
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-fizika-spektar/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from spektar import *
SUBJ, TITLE = "Физика и астрономия · 7. клас", "Спектър на светлината"
at, W_ = make_sync(LINES, os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
def clip(cx): cx.new_path(); cx.rectangle(0, 106, W, 614); cx.clip()
def quest(cx, x, y, size, t, k, col=VIOLET): text(cx, "?", x, y, size + 6 * math.sin(t * 2.2), col, k, "c")
def layer(cx, k, fn):
    if k <= 0: return
    cx.push_group(); fn(); cx.pop_group_to_source(); cx.paint_with_alpha(min(1, k))

# ---------- 1. Лимонът на екрана ----------
def scene_open(cx, t, T):
    head(cx, ""); w = lambda s, n=1: W_(T, "a0", s, n); v = lambda s, n=1: W_(T, "a1", s, n); cx.save(); clip(cx); rect(cx, 0, 106, W, 614, (.93, .95, .99)); mv = ap(t, T["a1"][0] - .4, .6)
    if mv < 1:
        phone_(cx, 430, 412, 1.12, ap(t, w("лимон") - .2)); tag(cx, "жълт", 700, 330, ap(t, w("жълт") - .1), (.80, .58, 0), 46); k = ap(t, w("нито една") - .3)
        lens(cx, 470, 470, 78, k); text(cx, "0", 860, 470, 120, BAD, ap(t, w("нито една") - .05), "c"); text(cx, "жълти точици", 860, 520, 36, INK, ap(t, w("жълта точица") - .1), "c"); quest(cx, 1110, 480, 230, t, ap(t, w("откъде") - .1))
    if mv > 0:
        def cards():
            rect(cx, 0, 106, W, 614, (.93, .95, .99))
            for i, (x, s, wd) in enumerate(((226, "бялата светлина", "какво се крие"), (640, "небесната дъга", "как се появява"), (1054, "само три цвята", "три цвята"))):
                k = ap(t, v(wd) - .1)
                if k <= .02: continue
                cx.save(); cx.translate(x, 380); cx.scale(back(k), back(k)); cx.new_path(); rrect(cx, -190, -200, 380, 400, 26); cx.save(); cx.clip()
                if i == 0: rect(cx, -190, -200, 380, 400, DARK2); glowline(cx, [(-190, 40), (60, -20)], WHITE, 1, 14); circ(cx, 96, -28, 62, WHITE, .14, WHITE, 4); quest(cx, 96, 4, 92, t, 1, WHITE)
                if i == 1: vgrad(cx, -200, 200, (.55, .74, .92), (.88, .94, .98), -190, 380); rainbow(cx, 0, 130, 166, 62); rect(cx, -190, 110, 380, 100, (.45, .70, .35))
                if i == 2: rect(cx, -190, -200, 380, 400, DARK); spots(cx, [("R", -112, 0, 50, 1), ("G", 0, 0, 50, 1), ("B", 112, 0, 50, 1)])
                cx.restore(); cx.new_path(); rrect(cx, -190, -200, 380, 400, 26); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); cx.restore(); text(cx, s, x, 636, 34, INK, k, "c")
        layer(cx, mv, cards)
    cx.restore()

# ---------- 2. Мит или факт: дъгата ----------
HZ = 560
def field(cx, t): vgrad(cx, 106, 600, (.52, .68, .84), (.90, .95, .98)); cloud(cx, 210, 190, 1.2, .9); cloud(cx, 1090, 180, 1.3, .9)
def mythpic(cx, t, T, m):
    head(cx, "Мит или факт?"); cx.save(); clip(cx); w = lambda s, n=1: W_(T, m, s, n); field(cx, t); rainbow(cx, 430, 640, 400, 90, ap(t, w("небесната") - .3, .8) if m == "m1" else 1); hills(cx)
    text(cx, "цял кръг?", 430, 470, 54, INK, ap(t, w("цял кръг") - .1), "c"); sign(cx, 955, 700, ap(t, w("мит")) if m == "m1" else 1, "МИТ", BAD, 1.05); sign(cx, 1168, 700, ap(t, w("факт")) if m == "m1" else 1, "ФАКТ", OK, 1.05); cx.restore()
def scene_myth(cx, t, T): mythpic(cx, t, T, "m1")
def scene_fact(cx, t, T):
    w = lambda s, n=1: W_(T, "m2", s, n); f = w("факт", 2) - .05
    if t < f: mythpic(cx, t, T, "m2"); return
    head(cx, "Факт!"); cx.save(); clip(cx); field(cx, t); X, Y, R = 640, 560, 330; g = w("докато"); rainbow(cx, lerp(430, X, go(t, f, .9)), lerp(640, Y, go(t, f, .9)), lerp(400, R, go(t, f, .9)), lerp(90, 72, go(t, f, .9))); hills(cx, 560)
    art.person(cx, X, 602, .62, ap(t, w("стоим") - .4), art.BOY, "smile", look=(0, -6)); k = ap(t, w("земята пречи") - .2, .8)
    if k > 0:      # долната част: зад земята, затова е само очертана
        cx.save(); cx.new_path(); cx.rectangle(0, 572, W, 150); cx.clip(); cx.new_path(); cx.set_line_cap(0); cx.set_dash([18, 12]); [(cx.new_path(), cx.arc(X, Y, r, 0, math.pi), cx.set_source_rgba(1, 1, 1, .9 * k), cx.set_line_width(5), cx.stroke()) for r in (R, R - 72)]; cx.set_dash([]); cx.restore(); tag(cx, "земята пречи", 640, 704, k, BAD, 28)
    tag(cx, "горната част", 640, 190, ap(t, w("горната") - .1), OK, 34); sign(cx, 1160, 700, 1 - ap(t, w("стоим"), .4), "ФАКТ", OK, 1.05 + .16 * math.sin(math.pi * max(0, min(1, (t - f) / .5)))); q = ap(t, w("от самолет") - .2, .6)
    def plane():
        rect(cx, 0, 106, W, 614, (.86, .88, .92)); [line(cx, [(x, 106), (x, 720)], (.76, .79, .84), 1, 4) for x in (110, 1170)]; cx.save(); cx.new_path(); rrect(cx, 230, 130, 820, 566, 190); cx.clip(); vgrad(cx, 106, 720, (.42, .62, .84), (.74, .86, .95)); r = random.Random(5)
        for i in range(16): cloud(cx, 200 + 880 * r.random() - 3 * t, 480 + 220 * r.random(), .7 + .7 * r.random(), .85, (.90, .93, .97))
        a = go(t, w("целият кръг") - 1.1, 1.3); rainbow(cx, 620, 410, 232, 62, 1, -math.pi / 2, -math.pi / 2 + TAU * a); cx.save(); cx.translate(620, 410); cx.rotate(-.5); cx.set_source_rgba(.20, .30, .44, .55); cx.new_path(); cx.save(); cx.scale(1, .13); cx.arc(0, 0, 38, 0, TAU); cx.restore(); cx.fill(); poly(cx, [(6, 0), (-12, -34), (-20, -34), (-8, 0), (-20, 34), (-12, 34)], (.20, .30, .44), .55); poly(cx, [(-28, 0), (-38, -13), (-42, -13), (-38, 0), (-42, 13), (-38, 13)], (.20, .30, .44), .55); cx.restore()
        poly(cx, [(1060, 720), (1060, 560), (890, 610), (868, 640)], (.80, .83, .88), 1, (.45, .50, .58), 3); cx.restore(); cx.new_path(); rrect(cx, 230, 130, 820, 566, 190); cx.set_source_rgb(.97, .97, .98); cx.set_line_width(26); cx.stroke_preserve(); cx.set_source_rgb(.55, .60, .68); cx.set_line_width(4); cx.stroke()
        tag(cx, "от самолет", 120, 180, ap(t, w("самолет") - .1), BLUE, 30); tag(cx, "целият кръг", 1120, 660, ap(t, w("целият") - .1), OK, 34)
    layer(cx, q, plane); cx.restore()

# ---------- 3. Нютон и призмата ----------
PB = Prism(560, 300, 250, 10); SX = 985
def scene_newton(cx, t, T):
    head(cx, "Опитът на Нютон" if t < T["b2"][0] else "Спектър"); w = lambda s, n=1: W_(T, "b1", s, n); v = lambda s, n=1: W_(T, "b2", s, n); cx.save(); clip(cx); dark(cx); rect(cx, 0, 660, W, 60, (.13, .11, .15)); H = PB.back((PB.P[0] - 74) / PB.d[0])
    rect(cx, 0, 106, 74, 614, (.24, .17, .13), 1, (.42, .31, .22), 3); [line(cx, [(0, y), (74, y)], (.16, .11, .09), 1, 4) for y in range(170, 720, 74)]; rect(cx, 60, H[1] - 12, 16, 24, WHITE); glow(cx, 74, H[1], 90, (1, .97, .85), .75)
    f = go(t, w("слънчевата") - .1, 1.6); far = PB.back(-470); hit = ap(t, w("през стъклена") - .1, .6); fi = go(t, w("призма") - .1, .8); fo = go(t, w("призма") + .6, 1.1); kp = ap(t, w("пуска") - .1); ks = ap(t, w("екрана") - .3)
    P = [H, far] if kp <= 0 else [H, PB.P]; glowline(cx, cut(P, plen(P) * f), WHITE, 1, 9); wtext(cx, "бяла светлина", 214, H[1] + 66, 30, ap(t, w("бяла") - .1))
    if ks > 0: poly(cx, [(SX, 330), (SX + 34, 312), (SX + 34, 706), (SX, 714)], (.90, .90, .92), ks, (.60, .64, .72), 3)
    if kp > 0: PB.fan(cx, SX if ks > 0 else SX, fi, fo if ks > .5 else fo * .55); PB.body(cx, kp, fi)
    if ks > 0 and fo >= 1:
        y0, y1 = PB.end(0, SX)[1], PB.end(1, SX)[1]; n = 60; [poly(cx, [(SX, PB.end(i / n, SX)[1]), (SX + 34, PB.end(i / n, SX)[1] - 5), (SX + 34, PB.end(min(1, (i + 2) / n), SX)[1] - 5), (SX, PB.end(min(1, (i + 2) / n), SX)[1])], spec((i + .5) / n), ks) for i in range(n)]
    kn = ap(t, w("исак") - .3) * (1 - ap(t, T["b2"][0] - .4)); newton(cx, 290, 604, .80, kn); wtext(cx, "Исак Нютон", 290, 706, 32, kn); tag(cx, "преди повече от 350 години", 960, 164, ap(t, w("триста") - .1) * (1 - ap(t, T["b2"][0] - .4)), ACCENT, 32)
    tag(cx, "цветна ивица", 1130, 262, ap(t, w("цветна") - .1) * (1 - ap(t, v("спектър") - .3, .3)), BLUE, 34); tag(cx, "спектър", 1130, 262, ap(t, v("спектър") - .1), VIOLET, 46)
    q = ap(t, v("призмата") - .1) * (1 - ap(t, v("не.") - .1, .3)); quest(cx, 555, 340, 100, t, q, WHITE); kz = ap(t, v("вътре") - .5)
    if kz > 0:      # какво има в бялата светлина
        M = (400, 560); cx.save(); line(cx, [(400, PB.back((PB.P[0] - 400) / PB.d[0])[1] + 8), (M[0], M[1] - 96)], WHITE, .8 * kz, 4); circ(cx, *M, 98, DARK, kz); cx.new_path(); cx.arc(*M, 96, 0, TAU); cx.clip()
        for i in range(6): line(cx, [(290, M[1] - 55 + 22 * i + 20), (510, M[1] - 55 + 22 * i - 20)], SPEC[i], kz, 19)
        cx.restore(); cx.new_path(); cx.arc(*M, 98, 0, TAU); cx.set_source_rgba(1, 1, 1, kz); cx.set_line_width(6); cx.stroke(); wtext(cx, "вътре са всички", 400, 696, 28, kz)
    tag(cx, "само ги разделя", 330, 166, ap(t, v("разделила") - .2), OK, 34)
    for i, s in enumerate(NAMES): y = PB.end((i + .5) / 6, SX)[1]; k = ap(t, v(s) - .1); yl = 392 + 43 * i; line(cx, [(SX + 38, y - 5), (SX + 66, yl)], SPEC[i], k, 4); text(cx, s, SX + 76, yl + 10, 32, mix(SPEC[i], WHITE, .28 if i < 4 else .45), k)
    cx.restore()

# ---------- 4. Защо призмата ги разделя ----------
PC = Prism(560, 440, 530)
def scene_why(cx, t, T):
    w = lambda s, n=1: W_(T, "c1", s, n); v = lambda s, n=1: W_(T, "c2", s, n); head(cx, "Как ги разделя?" if t < T["c2"][0] else "И още веднъж"); cx.save(); clip(cx); dark(cx); P = PC.P; H = PC.back(430); X = 1300; vi, re = PC.ray(1), PC.ray(0); c2 = T["c2"][0] - .3
    PC.body(cx, 1, .3); wtext(cx, "въздух", 150, 250, 30, ap(t, w("въздуха") - .1), (.70, .84, 1)); wtext(cx, "стъкло", 560, 640, 30, ap(t, w("стъклото") - .1), (.70, .84, 1)); f = go(t, w("когато") - .1, 1.6)
    kf = ap(t, c2, .6); kv, kr = go(t, w("виолетовата") - .1, 1.0), go(t, w("червената") - .1, 1.0); full = go(t, v("пречупва") - .3, 1.1); kd = ap(t, w("пречупва") - .4) * (1 - ap(t, c2 + .2)); base = go(t, w("тя се забавя") - .2, 1.0)
    A = [P, (P[0] + PC.d[0] * 330, P[1] + PC.d[1] * 330)]; dash(cx, A, WHITE, kd, 4)
    if kv <= 0: q = PC.ray(.5)[0]; glowline(cx, cut([P, q], plen([P, q]) * base), WHITE, 1, 8) if base > 0 else None
    elif kv < 1: q = PC.ray(.5)[0]; glowline(cx, [P, q], WHITE, 1 - kv, 8)
    inn = lambda e, k_, c, sp: (glowline(cx, cut([P, e], plen([P, e]) * k_), c, 1, 8), [circ(cx, lerp(P[0], e[0], z), lerp(P[1], e[1], z), 8, WHITE) for z in [min(1, ((t * .8) % 1.6) * sp)] if k_ >= 1 and z < 1 and kf < 1])
    if kv > 0 and kf < 1: a0 = math.atan2(PC.d[1], PC.d[0]); wedge(cx, *P, a0, math.atan2(vi[1][1], vi[1][0]), 176, SPEC[5], kv, .30); inn(vi[0], kv, SPEC[5], .62)
    if kr > 0 and kf < 1: a0 = math.atan2(PC.d[1], PC.d[0]); wedge(cx, *P, a0, math.atan2(re[1][1], re[1][0]), 118, SPEC[0], kr, .30); inn(re[0], kr, SPEC[0], .92)
    glowline(cx, cut([H, P], plen([H, P]) * f), WHITE, 1, 11); PC.fan(cx, X, 1, full, kf); circ(cx, *P, 7, WHITE, f)
    kl = 1 - ap(t, c2); tag(cx, "по-бавна", 560, 480, ap(t, w("забавя") - .1) * (1 - ap(t, w("виолетовата") - .2, .3)), ACCENT, 36)
    tag(cx, "виолетова: най-силно", 1010, 520, ap(t, w("най-силно") - .2) * kl, (.50, .20, .82), 36); tag(cx, "червена: най-слабо", 1000, 260, ap(t, w("най-слабо") - .2) * kl, (.84, .16, .13), 36); wtext(cx, "най-бавна", 1010, 578, 30, ap(t, w("най-много") - .1) * kl); wtext(cx, "най-бърза", 1000, 318, 30, ap(t, w("най-малко") - .1) * kl)
    if full > .02: ring = ap(t, v("пречупва") - .2) * (1 - ap(t, v("раздалечават") + 1.2)); m = PC.ray(.5)[0]; cx.new_path(); cx.arc(*m, 50, 0, TAU); cx.set_source_rgba(1, 1, 1, ring); cx.set_line_width(5); cx.stroke(); wtext(cx, "второ пречупване", 860, 240, 34, ring)
    for i, s in enumerate(NAMES):      # всеки цвят поотделно
        k = ap(t, v("виждаме") - .2 + .12 * i); a = PC.ray((i + .5) / 6); L = 500; x, y = a[0][0] + a[2][0] * L, a[0][1] + a[2][1] * L; circ(cx, x, y, 13, SPEC[i], k, WHITE, 4)
    cx.restore()

# ---------- 5. Капката и дъгата ----------
DR = Drop(800, 312, 172)
def scene_drop(cx, t, T):
    if t < T["d2"][0] - .5:
        head(cx, "Капката дъжд"); w = lambda s, n=1: W_(T, "d1", s, n); cx.save(); clip(cx); g = ap(t, w("милиони") - .3, .7)
        if g < 1:
            dark(cx); DR.body(cx, ap(t, .2)); E0 = DR.path(.5)[0][0]; H = (0, E0[1]); f = go(t, w("светлината") - .3, 1.3); glowline(cx, cut([H, E0], plen([H, E0]) * f), WHITE, 1, 11); a, b, c = go(t, w("влиза") + .2, .9), go(t, w("отразява") - .1, .9), go(t, w("излиза") - .1, 1.1)
            cx.save(); cx.new_path(); cx.rectangle(0, 106, W, 520); cx.clip(); DR.leak(cx, b); DR.fan(cx, a, b, c, 420); cx.restore(); wtext(cx, "бяла светлина", 200, E0[1] + 56, 30, f); tag(cx, "влиза", E0[0] - 110, E0[1] + 62, ap(t, w("влиза") - .1), BLUE, 32); m = DR.path(.5)[0][1]; tag(cx, "отражение", m[0] + 130, m[1] - 52, ap(t, w("отразява") - .1), ACCENT, 34); tag(cx, "излиза", 950, 530, ap(t, w("излиза") - .1), OK, 32)
            kc = ap(t, w("разделена") - .1)
            for u, s, dy in ((.92, "виолетово", -20), (.08, "червено", 34)): p, d = DR.path(u); L = (590 - p[2][1]) / d[1]; x = p[2][0] + d[0] * L; text(cx, s, x + (-64 if u > .5 else 40), 602, 34, mix(SPEC[5 if u > .5 else 0], WHITE, .4), kc, "r" if u > .5 else "l")
        def many():
            vgrad(cx, 106, 720, (.42, .56, .74), (.82, .90, .96)); rainbow(cx, 640, 650, 470, 120, ap(t, w("правят") - .3, .9)); r = random.Random(8)
            for i in range(150):
                x, y, s = 1280 * r.random(), 120 + 520 * r.random(), 5 + 6 * r.random(); y = 112 + (y - 112 + t * 60) % 520; cx.new_path(); cx.move_to(x, y - 1.9 * s); cx.curve_to(x + s * .4, y - s, x + s, y - s * .5, x + s, y); cx.arc(x, y, s, 0, math.pi); cx.curve_to(x - s, y - s * .5, x - s * .4, y - s, x, y - 1.9 * s); cx.set_source_rgba(.88, .96, 1, .75); cx.fill()
            hills(cx, 610); tag(cx, "милиони капки", 640, 520, ap(t, w("милиони")), BLUE, 40)
        layer(cx, g, many); booknote(cx, ap(t, w("отразява") + .95, .4), ("В учебника (стр. 57) пише „пълно вътрешно отражение“.", "Не е пълно: част от светлината излиза отзад.")); cx.restore(); return
    head(cx, "Как да видиш дъга"); w = lambda s, n=1: W_(T, "d2", s, n); cx.save(); clip(cx); ks, kr = ap(t, w("слънцето") - .1, .7), ap(t, w("дъждът") - .1, .7); warm = ks * .8
    vgrad(cx, 106, 600, mix((.55, .68, .82), (.50, .62, .82), warm), mix((.90, .94, .97), (1, .88, .68), warm)); X, Y, R = 910, 610, 330
    if ks > 0: glow(cx, 110, 500, 260, (1, .85, .45), .7 * ks); sunny(cx, 110, 500, 46, ks)
    cloud(cx, 740, 180, 1.3, kr); cloud(cx, 930, 170, 1.5, kr); cloud(cx, 1120, 185, 1.3, kr); rain(cx, 610, 1240, 215, 590, t, kr, 90); rainbow(cx, X, Y, R, 88, ap(t, w("гърба") + .2, .9)); hills(cx, 570)
    art.person(cx, 400, 622, 1.0, 1, art.BOY, "open" if t > w("гърба") else "smile", arms={"r": dict(hand=(74, -118))} if t > w("гърба") + .3 else None, look=(8, -6))
    tag(cx, "Слънцето отзад", 170, 640, ks, ACCENT, 30); tag(cx, "дъждът отпред", 910, 690, kr, BLUE, 30); arrow(cx, 190, 470, 320, 470, ap(t, w("гърба") - .2), (.95, .62, .10), 8); tag(cx, "сутрин", 150, 180, ap(t, w("сутрин") - .1), VIOLET, 34); tag(cx, "късно следобед", 190, 250, ap(t, w("късно") - .1), VIOLET, 34)
    a = rad(-128)
    for wd, rr, s, c, yy in (("най-отгоре", R - 8, "червено", (.84, .14, .12), 330), ("най-отдолу", R - 82, "виолетово", (.45, .16, .78), 470)):
        k = ap(t, w(wd) + .3)
        if s == "червено": p = (X + rr * math.cos(a), Y + rr * math.sin(a)); line(cx, [(600, yy - 10), p], c, k, 5); circ(cx, *p, 8, c, k, WHITE, 3); lab(cx, s, 590, yy, k, c, 32, "r")
        else: p = (X, Y - rr); line(cx, [(X, yy - 34), p], c, k, 5); circ(cx, *p, 8, c, k, WHITE, 3); lab(cx, s, X, yy, k, c, 32)
    cx.restore()

# ---------- 6. Обратно: събираме светлина ----------
def scene_mix(cx, t, T):
    w = lambda s, n=1: W_(T, "e1", s, n); v = lambda s, n=1: W_(T, "e2", s, n); cx.save(); e2 = T["e2"][0] - .5
    if t < e2:
        head(cx, "Обратно: събираме"); clip(cx); dark(cx); g = ap(t, w("стигат") - .3, .5)
        def gather():
            dark(cx); p = Prism(330, 330, 220); k1 = go(t, w("раздели") - .8, 1.2); glowline(cx, [p.back(330), p.P], WHITE, 1, 9); p.fan(cx, 640, k1, k1); p.body(cx); k2 = go(t, w("съберем") - .3, 1.3); C = (1110, 400)
            for i in range(6): y = 230 + 68 * i; circ(cx, 760, y, 24, SPEC[i], ap(t, w("можем") - .2 + .08 * i)); glowline(cx, cut([(790, y), C], plen([(790, y), C]) * k2), SPEC[i], 1 if k2 > 0 else 0, 7)
            k3 = ap(t, w("бяла", 2) - .1); glow(cx, *C, 140, WHITE, .7 * k3); circ(cx, *C, 56, WHITE, k3); wtext(cx, "разделяме", 330, 670, 34, k1); wtext(cx, "събираме", 940, 670, 34, k2)
        if g < 1: gather()
        def three():
            dark(cx); n = ap(t, w("водните") - .3, .7); L = (("R", 330, "червен"), ("G", 640, "зелен"), ("B", 950, "син")); sh = lerp(0, -1, ease(n)); on = {c: ap(t, w(s) - .1, .35) for c, _, s in L}
            pos = {c: (lerp(x, 150 + 225 * i, ease(n)), 410) for i, (c, x, s) in enumerate(L)}
            for c, x, s in L: cone(cx, pos[c][0], 208, *pos[c], lerp(110, 84, n), c, on[c])
            spots(cx, [(c, *pos[c], lerp(110, 84, n), on[c]) for c, _, _ in L])
            for c, x, s in L: lampbody(cx, pos[c][0], 208, math.pi / 2, c, on[c]); wtext(cx, s, pos[c][0], 566, 36, on[c])
            tag(cx, "основни цветове на светлината", lerp(640, 375, ease(n)), 630, ap(t, w("основни") - .1), VIOLET, 34); kl = ap(t, w("а не") - .1); tag(cx, "светлина", 375, 696, kl, BLUE, 34)
            if n > 0:      # палитра: с боите е друго
                cx.save(); cx.translate(990 + 320 * (1 - ease(n)), 390); cx.save(); cx.scale(1.35, 1); circ(cx, 0, 0, 165, (.86, .68, .46), 1, INK, 3); cx.restore(); circ(cx, 150, 70, 26, DARK); [circ(cx, x, y, 42, PAINT[c]) for x, y, c in ((-130, -50, "R"), (-20, -100, "G"), (105, -65, "B"))]; km = go(t, w("смесваме") - .2, 1.0)
                if km > 0: line(cx, cut([(-130, -50), (-60, 50)], 124 * km), PAINT["R"], .9, 22); line(cx, cut([(-20, -100), (-40, 50)], 152 * km), PAINT["G"], .9, 22); circ(cx, -45, 66, 50 * km, (.40, .27, .14))
                cx.restore(); tag(cx, "боя", 990, 640, ap(t, w("бои") - .1), (.62, .40, .18), 40)
        layer(cx, g, three); cx.restore(); return
    head(cx, "Смесваме светлина"); clip(cx); dark(cx); r = 92; Y = 350
    for x, a, b, wa, wb, s, s2, wr, w2, n1, n2 in ((175, "R", "G", "червена", "зелена", "жълто", "", "жълто", "", 1, 1), (480, "R", "B", "червена", "синя", "магента", "пурпурночервено", "магента", "пурпурно", 2, 1), (790, "B", "G", "синя", "зелена", "циан", "синьо-зелено", "циан", "синьо-зелено", 2, 2)):
        k1, k2 = ap(t, v(wa, n1) - .1), ap(t, v(wb, n2) - .1); m = go(t, v("заедно") - .1 if x == 175 else v(wr) - .75, .7); spots(cx, [(a, x, Y - lerp(104, 50, m), r, k1), (b, x, Y + lerp(104, 50, m), r, k2)])
        k = ap(t, v(wr) - .05); text(cx, s, x, 590, 42, {"жълто": (1, .95, .2), "магента": (1, .45, 1), "циан": (.3, 1, 1)}[s], k, "c"); wtext(cx, s2, x, 632, 27, ap(t, v(w2) - .1) if w2 else 0)
    k = ap(t, v("трите") - .1); m = go(t, v("равни") - .3, .8); D = lerp(112, 54, m); C = (1105, 360)
    if k > 0: spots(cx, [(c, C[0] + D * math.cos(a), C[1] + D * math.sin(a), r, k) for c, a in (("R", -math.pi / 2), ("G", math.pi * 5 / 6), ("B", math.pi / 6))])
    wtext(cx, "бяло", C[0], 590, 46, ap(t, v("бяло") - .1)); cx.restore()

# ---------- 7. Тайната на лимона и дискът ----------
def scene_lemon(cx, t, T):
    cx.save()
    if t < T["f2"][0] - .5:
        head(cx, "Тайната на лимона"); w = lambda s, n=1: W_(T, "f1", s, n); clip(cx); rect(cx, 0, 106, W, 614, (.93, .95, .99)); phone_(cx, 270, 412, 1.12); kl = ap(t, w("погледнеш") - .1, .6); z = go(t, w("лупа") - .2, .9); C, R = (810, 408), 258; lx, ly = lerp(420, 204, kl), lerp(640, 446, kl)
        if z > 0:
            inl = go(t, w("там") - .1, 1.0); edge = lerp(-20, -420, inl); out = go(t, w("слива") - .5, 1.6); cell = lerp(84, 9, out); base = lambda s: ap(t, w(s) - .1, .3); r = R * back(z) if z < 1 else R; line(cx, [(lx + 40, ly - 30), (C[0] - r * .7, C[1] - r * .7)], INK, .35 * z, 3); line(cx, [(lx + 40, ly + 30), (C[0] - r * .7, C[1] + r * .7)], INK, .35 * z, 3)
            on = {"R": .25 + .75 * base("червени"), "G": .25 + .75 * base("зелени"), "B": .25 + .75 * base("сини")}; dots(cx, *C, r, cell, edge * (1 - .0 * out), on); ky = ap(t, w("вижда жълто") - .5, .9); circ(cx, *C, r, LEM, ky)
            cx.new_path(); cx.arc(*C, r, 0, TAU); cx.set_source_rgb(*INK); cx.set_line_width(18); cx.stroke_preserve(); cx.set_source_rgb(.80, .84, .90); cx.set_line_width(9); cx.stroke()
            kn = 1 - ap(t, w("те са") - .2, .3)
            for s, wd, c, y in (("червени", "червени", PAINT["R"], 220), ("зелени", "зелени", PAINT["G"], 290), ("сини", "сини", PAINT["B"], 360)): tag(cx, s, 1184, y, ap(t, w(wd) - .1), mix(c, (.55, .57, .62), ap(t, w("зелените") + .1)) if s == "сини" else c, 32)
            kk = ap(t, w("светят") - .1); wtext(cx, "угаснали", 1184, 410, 28, ap(t, w("зелените") + .1), INK); text(cx, "жълто!", 810, 432, 84, INK, ap(t, w("вижда жълто") + .3), "c")
        lens(cx, lx, ly, 46, kl, 2.2); cx.restore(); return
    head(cx, "Опит без телефон"); w = lambda s, n=1: W_(T, "f2", s, n); clip(cx); vgrad(cx, 106, 720, (.90, .93, .98), (.97, .96, .93)); C, R = (560, 400), 230; t0 = w("завърти") - .05; s = max(0, t - t0); a = .5 * 7 * min(s, 2.6) ** 2 + 7 * 2.6 * max(0, s - 2.6); blur = ease((t - w("не успява") + .5) / 1.9)
    line(cx, [(C[0], 610), (C[0], 716)], INK, 1, 24); line(cx, [(C[0], 612), (C[0], 716)], (.98, .76, .20), 1, 17); disc(cx, *C, R, a, {"R": go(t, w("червено") - .1, .5), "G": go(t, w("зелено") - .1, .5), "B": go(t, w("синьо") - .1, .5)}, 0); kd = ap(t, w("три равни") - .1)
    if s > 0:      # размазване: следи на секторите, после почти бяло
        for q in range(1, 7): cx.push_group(); disc(cx, *C, R, a - q * .16 * min(1.6, s), {"R": 1, "G": 1, "B": 1}, 0); cx.pop_group_to_source(); cx.paint_with_alpha(.34 / (1 + .4 * q) * min(1, s / 1.2))
        circ(cx, *C, R - 3, (.93, .93, .90), blur * .94)
    [line(cx, [C, (C[0] + (R - 3) * kd * math.cos(a - math.pi / 2 + i * TAU / 3), C[1] + (R - 3) * kd * math.sin(a - math.pi / 2 + i * TAU / 3))], INK, 1 - blur, 4) for i in range(3)] if kd > 0 else None; circ(cx, *C, 11, STEEL, 1, INK, 3)
    kk = ap(t, t0); 
    if kk > 0: cx.new_path(); cx.arc(*C, R + 34, -1.2, -1.2 + 1.5 * kk); cx.set_source_rgb(*ACCENT); cx.set_line_width(9); cx.stroke(); e = -1.2 + 1.5 * kk; p = (C[0] + (R + 34) * math.cos(e), C[1] + (R + 34) * math.sin(e)); poly(cx, [(p[0] - 24 * math.cos(e), p[1] - 24 * math.sin(e)), (p[0] + 24 * math.cos(e), p[1] + 24 * math.sin(e)), (p[0] - 32 * math.sin(e), p[1] + 32 * math.cos(e))], ACCENT)
    tag(cx, "3 равни части", 990, 220, kd, BLUE, 36); eye(cx, 1000, 400, ap(t, w("окото") - .1), 1.9); tag(cx, "почти бял", 990, 600, ap(t, w("почти") - .1), OK, 44); cx.restore()

# ---------- 8. Сега ти ----------
def stage(cx): vgrad(cx, 106, 620, (.09, .10, .19), (.06, .07, .14)); rect(cx, 0, 620, W, 100, (.13, .11, .16)); line(cx, [(0, 620), (W, 620)], (.25, .24, .34), 1, 3); line(cx, [(0, 128), (W, 128)], (.30, .33, .42), 1, 10)
def scene_you(cx, t, T):
    head(cx, "Сега ти"); w = lambda s, n=1: W_(T, "s1", s, n); v = lambda s, n=1: W_(T, "s2", s, n); cx.save(); clip(cx); stage(cx); C, R = (640, 450), 130; kb, kg = ap(t, w("син ") - .1, .4), ap(t, w("зелен") - .1, .4); kr = ap(t, v("червен прожектор") - .1, .4); kc = ap(t, v("циан") - .1, .35); c0, c1 = T["s1"][1], T["s2"][0]
    PB_, PG, PR_ = (170, 230), (1110, 230), (640, 226); ang = lambda p: math.atan2(C[1] - p[1], C[0] - p[0]); cx.save(); cx.new_path(); cx.rectangle(0, 106, W, 614); cx.arc(*C, R + 2, 0, TAU); cx.set_fill_rule(1); cx.clip(); cx.set_fill_rule(0)
    cx.save(); cx.new_path(); cx.rectangle(0, 106, C[0], 614); cx.clip() if kc <= 0 else cx.new_path(); cone(cx, *PB_, *C, R, "B", kb); cx.restore(); cx.save(); cx.new_path(); cx.rectangle(C[0], 106, C[0], 614); cx.clip() if kc <= 0 else cx.new_path(); cone(cx, *PG, *C, R, "G", kg); cx.restore(); cone(cx, *PR_, *C, R, "R", kr); cx.restore()
    circ(cx, *C, R, (.11, .12, .20)); on = max(kb, kg); spots(cx, [("B", *C, R, kc), ("G", *C, R, kc), ("R", *C, R, kr)]); q = ap(t, w("едно и също") - .1) * (1 - kc)
    if q > 0: cx.set_dash([18, 12]); cx.new_path(); cx.arc(*C, R, 0, TAU); cx.set_source_rgba(1, 1, 1, q); cx.set_line_width(5); cx.stroke(); cx.set_dash([]); quest(cx, C[0], C[1] + 48, 140, t, q, WHITE)
    lampbody(cx, *PB_, ang(PB_), "B", kb, 1.2); lampbody(cx, *PG, ang(PG), "G", kg, 1.2); lampbody(cx, *PR_, ang(PR_), "R", kr, 1.2) if t > v("ако") - .1 else None; wtext(cx, "син", 170, 340, 34, kb); wtext(cx, "зелен", 1110, 340, 34, kg); wtext(cx, "червен", 780, 226, 34, kr)
    circ(cx, 1010, 560, 58, (.95, .95, .98), ap(t, w("спри")) * (1 - ap(t, c1 - .2, .4))); countdown(cx, t, c0, c1, ap(t, w("спри")) * (1 - ap(t, c1 - .2, .4)), 1010, 560, 48); kw = ap(t, v("бяло") - .1); tag(cx, "циан", 380, 640, ap(t, v("циан") - .1), (0, .52, .56), 46); wtext(cx, "синьо-зелено", 380, 700, 30, ap(t, v("синьо-зелено") - .1)); tag(cx, "+ червено = бяло", 900, 640, kw, VIOLET, 42); cx.restore()

# ---------- 9. Край ----------
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); x2 = T["x2"][0]; cx.save(); clip(cx); rect(cx, 0, 106, W, 614, PAPER)
    for j, (x0, wd, s) in enumerate(((40, "бялата", "смес от цветове"), (450, "призмата", "разделяме"), (860, "а от червена", "събираме"))):
        k = ap(t, w(wd) - .15)
        if k <= 0: continue
        def one():
            cx.save(); cx.new_path(); rrect(cx, x0, 130, 380, 470, 26); cx.clip(); cx.save(); cx.translate(x0, 130); rect(cx, 0, 0, 380, 470, DARK2)
            if j == 0:
                glowline(cx, [(0, 300), (380, 170)], WHITE, 1, 14); M = (190, 235); circ(cx, *M, 118, DARK); cx.save(); cx.new_path(); cx.arc(*M, 116, 0, TAU); cx.clip(); g = go(t, w("смес") - .3, .8); [line(cx, [(60, M[1] - 65 + 26 * i + 45), (320, M[1] - 65 + 26 * i - 45)], mix(WHITE, SPEC[i], g), 1, 25) for i in range(6)]; cx.restore(); cx.new_path(); cx.arc(*M, 118, 0, TAU); cx.set_source_rgb(1, 1, 1); cx.set_line_width(6); cx.stroke()
            if j == 1:
                p = Prism(150, 120, 170); glowline(cx, [p.back(200), p.P], WHITE, 1, 7); p.fan(cx, 400, 1, 1); p.body(cx); q = go(t, w("дъждовната") - .1, .7)
                if q > 0: d = Drop(250, 346, 64); y = d.path(.5)[0][0]; rect(cx, 0, 262, 380, 208, DARK, q); line(cx, [(0, 262), (380, 262)], WHITE, .5 * q, 3); d.body(cx, q); glowline(cx, [(0, y[1]), y], WHITE, q, 7); d.fan(cx, q, q, q, 260)
            if j == 2:
                m = go(t, w("можем") - .2, .8); D = lerp(100, 58, m); spots(cx, [(c, 190 + D * math.cos(a), 240 + D * math.sin(a), 98, ap(t, w(q) - .1, .3)) for c, a, q in (("R", -math.pi / 2, "червена"), ("G", math.pi * 5 / 6, "зелена"), ("B", math.pi / 6, "синя"))])
            cx.restore(); cx.restore(); cx.new_path(); rrect(cx, x0, 130, 380, 470, 26); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); text(cx, s, x0 + 190, 656, 36, INK, 1, "c")
        layer(cx, k, one)
    def last():
        stage(cx); C = (640, 500)
        z = W_(T, "x2", "запали"); L = (("R", 300, 0, C[0] - 62, C[1] - 20), ("G", 640, .3, C[0], C[1] + 20), ("B", 980, .6, C[0] + 62, C[1] - 20)); on = {c: ap(t, z - .1 + d, .3) for c, _, d, _, _ in L}
        for c, x, d, tx, ty in L: cone(cx, x, 210, tx, ty, 92, c, on[c])
        spots(cx, [(c, tx, ty, 92, on[c]) for c, _, _, tx, ty in L]); [lampbody(cx, x, 210, math.atan2(ty - 210, tx - x), c, on[c], 1.1) for c, x, _, tx, ty in L]
        wtext(cx, "Твой ред!", 230, 560, 72, ap(t, W_(T, "x2", "твой") - .1)); tag(cx, "раздел „Оживи урока“", 1040, 560, ap(t, z - .2), VIOLET, 34)
    layer(cx, ap(t, x2 - .4, .5), last); cx.restore()

SCENES = [(["a0", "a1"], scene_open), (["m1"], scene_myth), (["b1", "b2"], scene_newton), (["c1", "c2"], scene_why), (["d1", "d2"], scene_drop), (["e1", "e2"], scene_mix), (["f1", "f2"], scene_lemon), (["s1", "s2"], scene_you), (["m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
