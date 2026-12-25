# Филмче „Отражение на светлината“ (физика 7 кл., Клет, урок 20) — ТЕМПО: натрупване, по едно движение, малко текст
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from optics import *

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Отражение на светлината"
at, W_ = make_sync(LINES, None if os.environ.get("FAKE") else os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)

# ---------- 1. Стаята ----------
def scene_room(cx, t, T):
    head(cx)
    off = go(t, W_(T, "a0", "лампата") + 0.4, 0.5); on2 = go(t, W_(T, "a1", "светло") - 0.2, 0.6); L = 1 - off * (1 - on2)
    room(cx, L)
    km = ap(t, W_(T, "a1", "огледалото") - 0.2); wall_mirror(cx, 880, 190, 200, 250, km, ap(t, W_(T, "a1", "лицето")))
    ks = ap(t, W_(T, "a1", "стената")); text(cx, "?", 1180, 340, 90, MUTED, ks, "c")
    dark(cx, 1 - L)
    if L < 0.5: # в тъмното остава само прозорчето
        pass
    kb = lambda w: ap(t, W_(T, "a0", w)) * (1 - ap(t, W_(T, "a0", "изгасиш")))
    for w, x, y in (("книгата", 420, 428), ("масата", 690, 455), ("ръката", 609, 462)):
        k = kb(w)
        if k > 0: cx.new_path(); cx.arc(x, y + (0 if w != "масата" else 27), (70 if w == "книгата" else 40), 0, TAU); cx.set_source_rgba(*ACCENT, k); cx.set_line_width(6); cx.stroke()

# ---------- 2. Мит или факт ----------
def scene_myth(cx, t, T):
    head(cx, "Мит или факт?")
    space_panel(cx, 60, 130, 700, 540, 1, 5)
    put(cx, 270, 390, ap(t, W_(T, "m1", "луната")), fullmoon, 130)
    k = ap(t, W_(T, "m1", "асфалт")); text(cx, "=", 445, 410, 70, (1, 1, 1), k, "c"); put(cx, 500, 300, k, asphalt, 220, 190)
    sign(cx, 890, 650, ap(t, W_(T, "m1", "мит")), "МИТ", BAD, 1.15); sign(cx, 1130, 650, ap(t, W_(T, "m1", "факт")), "ФАКТ", OK, 1.15)
    k = ap(t, W_(T, "m1", "запомни")); 
    if k > 0: circ(cx, 1010, 260, 60, VIOLET, 0.15 * k); text(cx, "?", 1010, 292, 90, VIOLET, k, "c")

# ---------- 3. Какво е отражение ----------
def scene_what(cx, t, T):
    head(cx, "Отражение")
    k0 = ap(t, 0.2)
    mirror_h(cx, 90, 520, 560, k0)
    t1 = W_(T, "b1", "достигне") - 0.4; ray(cx, 110, 220, 305, 556, go(t, t1, 0.9), 1, BEAM, 7)
    tb = W_(T, "b1", "връща"); ray(cx, 305, 556, 500, 220, go(t, tb, 0.9), 1, BEAM, 7)
    tag(cx, "отражение", 305, 650, ap(t, W_(T, "b1", "отражение")), CIN, 34)
    k = ap(t, T["b2"][0] - 0.2)
    if k > 0:
        cx.new_path(); cx.rectangle(590, 130, 2, 550); cx.set_source_rgba(*LINE, k); cx.fill()
        cx.new_path(); cx.rectangle(640, 600, 590, 20); cx.set_source_rgba(*WOOD, k); cx.fill()
        put(cx, 700, 600, k, lamp, 1, sc=1.25); kb = ap(t, W_(T, "b2", "книгата") - 0.2); art.book(cx, 905, 546, 150, kb)
        art.person(cx, 1150, 600, 1.25, k, flip=True, look=(0.5, 0.4), legs=False)
        ray(cx, 790, 440, 900, 532, go(t, W_(T, "b2", "пада"), 0.8), 1, BEAM, 7)
        ray(cx, 905, 530, 1108, 398, go(t, W_(T, "b2", "отразява"), 0.9), 1, BEAM, 7)
        put(cx, 1000, 210, ap(t, W_(T, "b2", "окото")), eyeicon, 1.6); tick(cx, 1105, 210, 24, ap(t, W_(T, "b2", "виждаш")))

# ---------- 4. Един лъч: имената ----------
def scene_names(cx, t, T):
    head(cx, "Един лъч")
    X, Y, A, R = 640, 600, math.radians(42), 430
    mirror_h(cx, 330, 950, Y, ap(t, W_(T, "c1", "огледалото") - 0.2))
    xi, yi = dirp(X, Y, UP - A, R); xo, yo = dirp(X, Y, UP + A, R)
    ti = W_(T, "c1", "идва"); ray(cx, xi, yi, X, Y, go(t, ti, 1.0), 1, BEAM, 7)
    tag(cx, "падащ лъч", 215, 310, ap(t, W_(T, "c1", "падащият")), CIN, 30)
    kp = ap(t, W_(T, "c1", "докосва")); ray(cx, X, Y, xo, yo, go(t, W_(T, "c1", "тръгва"), 1.0), 1, BEAM, 7)
    ti2 = W_(T, "c2", "издигаме"); perp(cx, X, Y, 390, ap(t, ti2, 0.2), go(t, ti2, 0.9))
    circ(cx, X, Y, 12, BAD, kp, (1, 1, 1), 3); tag(cx, "точка на падане", X, 672, ap(t, W_(T, "c1", "точката")), BAD, 26)
    tag(cx, "отразен лъч", 1075, 310, ap(t, W_(T, "c1", "отразеният")), COUT, 30)
    tag(cx, "перпендикуляр", X, 185, ap(t, W_(T, "c2", "перпендикуляр") + 0.4), INK, 26)
    k1 = go(t, W_(T, "c2", "между"), 0.8); k2 = go(t, W_(T, "c2", "между", 2), 0.8)
    wedge(cx, X, Y, UP, UP - A, 150, CIN, k1, 9); wedge(cx, X, Y, UP, UP + A, 150, COUT, k2, 9)
    tag(cx, "ъгъл на падане", 395, 460, ap(t, W_(T, "c2", "ъгъл на падане")), CIN, 28)
    tag(cx, "ъгъл на отражение", 905, 460, ap(t, W_(T, "c2", "ъгъл на отражение")), COUT, 28)

# ---------- 5. Оптичният кръг ----------
def scene_law(cx, t, T):
    head(cx, "Законът за отражението")
    X, Y, R = 360, 420, 225
    disc(cx, X, Y, R, ap(t, 0.2))
    rows = [("двайсет", 20, BLUE), ("четирийсет", 40, VIOLET), ("шейсет", 60, OK)]
    for i, (w, d, col) in enumerate(rows):
        t1, t2 = W_(T, "d1", w), W_(T, "d1", w, 2); a = math.radians(d); nxt = W_(T, "d1", rows[i + 1][0]) if i < 2 else 1e9
        dim = 1 - 0.65 * go(t, nxt - 0.3, 0.4)
        xi, yi = dirp(X, Y, UP - a, R - 20); xo, yo = dirp(X, Y, UP + a, R - 20)
        ray(cx, xi, yi, X, Y, go(t, t1 - 0.2, 0.6), dim, col, 6); ray(cx, X, Y, xo, yo, go(t, t2 - 0.5, 0.6), dim, col, 6)
        y = 235 + i * 88; k1, k2 = ap(t, t1), ap(t, t2)
        text(cx, f"{d}°", 800, y, 54, col, k1, "c"); text(cx, "=", 930, y, 50, INK, k2, "c"); text(cx, f"{d}°", 1060, y, 54, col, k2, "c")
    kh = ap(t, W_(T, "d1", "пада")); text(cx, "падане", 800, 165, 26, MUTED, kh, "c"); text(cx, "отражение", 1060, 165, 26, MUTED, kh, "c")
    k = ap(t, W_(T, "d2", "законът"))
    if k > 0:
        cx.new_path(); rrect(cx, 680, 500, 520, 150, 22); cx.set_source_rgba(*BLUE, k); cx.fill()
        ke = ap(t, W_(T, "d2", "равен")); sym(cx, "α", "о", 780, 600, 74, (1, 1, 1), ap(t, W_(T, "d2", "ъгълът"))); text(cx, "=", 940, 598, 66, (1, 1, 1), ke, "c"); sym(cx, "α", "п", 1010, 600, 74, (1, 1, 1), ap(t, W_(T, "d2", "ъгъла на падане")))

# ---------- 6. Перископът ----------
def scene_scope(cx, t, T):
    head(cx, "С две огледала")
    k = ap(t, 0.2)
    cx.new_path(); cx.rectangle(0, 106, W, 224); cx.set_source_rgba(0.80, 0.91, 0.98, k); cx.fill()
    cx.new_path(); cx.rectangle(0, 330, W, 390); cx.set_source_rgba(*SEA, k); cx.fill()
    cx.new_path(); cx.rectangle(0, 460, W, 260); cx.set_source_rgba(*DEEP, 0.55 * k); cx.fill()
    ks = ap(t, W_(T, "p1", "капитанът") - 0.4); sub(cx, ks); scope(cx, ap(t, W_(T, "p1", "две огледала") - 0.3))
    if ks > 0: art.person(cx, 660, 672, 0.56, ks, st=art.DAD, flip=True, look=(0.6, 0), legs=False); captain_cap(cx, 660, 672 - 194 * 0.56, 0.56, ks)
    put(cx, 180, 322, ap(t, W_(T, "p1", "кораба") - 1.2), ship, 1.1)
    t0 = W_(T, "p1", "кораба"); ray(cx, 262, 262, 516, 262, go(t, t0, 0.6), 1, BEAM, 6, False); ray(cx, 520, 262, 520, 576, go(t, t0 + 0.6, 0.6), 1, BEAM, 6, False); ray(cx, 520, 580, 632, 580, go(t, t0 + 1.2, 0.5), 1, BEAM, 6)
    tag(cx, "перископ", 640, 215, ap(t, W_(T, "p1", "перископът")), INK, 30)

# ---------- 7. Огледално и дифузно ----------
D45 = (math.cos(math.radians(50)), math.sin(math.radians(50)))
ROUGH = [(715, 0, -17), (790, -9, 14), (862, 5, -6), (940, -7, 21), (1015, 3, -24), (1090, -8, 5), (1160, 4, -12)]
def scene_two(cx, t, T):
    head(cx, "Гладко и грапаво")
    cx.new_path(); cx.rectangle(638, 125, 3, 560); cx.set_source_rgba(*LINE, 1); cx.fill()
    mirror_h(cx, 60, 590, 560, ap(t, W_(T, "e1", "гладка") - 0.2))
    t1, t2 = W_(T, "e1", "успоредните") - 0.2, W_(T, "e1", "отразяват")
    for x in (215, 270, 325, 380):
        ray(cx, x - D45[0] * 310 + 60, 560 - D45[1] * 310, x + 60, 558, go(t, t1, 0.9), 1, BEAM, 5); ray(cx, x + 60, 558, x + 60 + D45[0] * 250, 560 - D45[1] * 250, go(t, t2, 0.9), 1, BEAM, 5)
    tag(cx, "огледално", 325, 655, ap(t, W_(T, "e1", "огледално")), BLUE, 34)
    wall_mirror(cx, 335, 135, 100, 122, ap(t, W_(T, "e1", "образ") - 0.2))
    # хартията
    kp = ap(t, T["e2"][0] - 0.2)
    if kp > 0:
        kr = go(t, W_(T, "e2", "грапава") - 0.3, 0.8)
        cx.new_path(); cx.move_to(672, 560)
        for i, (x, dy, sl) in enumerate(ROUGH):
            s = math.tan(math.radians(sl)); cx.line_to(x - 26, 560 + (dy - s * 26) * kr); cx.line_to(x + 26, 560 + (dy + s * 26) * kr)
        cx.line_to(1220, 560); cx.line_to(1220, 602); cx.line_to(672, 602); cx.close_path(); cx.set_source_rgba(1, 1, 1, kp); cx.fill_preserve(); cx.set_source_rgba(*MUTED, kp); cx.set_line_width(4); cx.stroke()
        cx.save(); cx.new_path(); cx.rectangle(644, 106, 636, 614); cx.clip()
        ti, to = W_(T, "e2", "всеки"), W_(T, "e2", "тръгва") - 0.3
        for i, (x, dy, sl) in enumerate(ROUGH):
            y = 560 + dy; L = 300; ray(cx, x - D45[0] * L, y - D45[1] * L, x, y - 2, go(t, ti, 0.9), 0.75, BEAM, 4)
            th = math.radians(sl); nx, ny = math.sin(th), -math.cos(th); q = D45[0] * nx + D45[1] * ny; ox, oy = D45[0] - 2 * q * nx, D45[1] - 2 * q * ny
            m = min(1.0, (y - 150) / max(1e-3, -oy) / 330) if oy < 0 else 0.4; m = min(m, (1235 - x) / (ox * 330)) if ox > 0 else m
            ray(cx, x, y - 2, x + ox * 330 * m, y + oy * 330 * m, go(t, to, 1.0), 1, COUT, 4)
        cx.restore()
        tag(cx, "дифузно", 945, 655, ap(t, W_(T, "e2", "дифузно")), COUT, 34)
        for i, (x, y) in enumerate(((760, 175), (945, 160), (1130, 175))): put(cx, x, y, ap(t, W_(T, "e3", "отвсякъде") + i * 0.3), eyeicon, 1.0)
        kf = W_(T, "e3", "не.") ; put(cx, 1130, 610, ap(t, kf - 0.9), paper_face, 80, 96); cross(cx, 1240, 660, 22, ap(t, kf, 0.4))

# ---------- 8. Лунната пътека ----------
def scene_path(cx, t, T):
    head(cx, "Лунната пътека")
    X, H0, MY = 860, 370, 500
    cx.new_path(); cx.rectangle(0, 106, W, H0 - 106); cx.set_source_rgb(*SPACE); cx.fill(); cx.new_path(); cx.rectangle(0, H0, W, H - H0); cx.set_source_rgb(0.09, 0.20, 0.36); cx.fill()
    for a, b, c in ((0.1, .2, 2), (0.23, .55, 3), (0.42, .3, 2), (0.5, .7, 2), (0.9, .25, 3), (0.8, .7, 2), (0.31, .15, 2)): circ(cx, a * W, 110 + b * 240, c, (1, 1, 1), 0.8)
    put(cx, X, 235, 1, fullmoon, 58)
    w = go(t, W_(T, "f1", "вятър") - 0.2, 2.6); ki = ap(t, W_(T, "f1", "една луна") - 0.3) * (1 - min(1, w * 3))
    circ(cx, X, MY, 56, (0.80, 0.82, 0.80), 0.85 * ki)
    glints(cx, X, MY, H0, H, w, min(1, w * 3))
    if 0 < go(t, W_(T, "f1", "вятър") - 0.3, 0.5): put(cx, 560, 320, ap(t, W_(T, "f1", "вятър") - 0.3), light.wind, 2.0)
    k = ap(t, W_(T, "f1", "вълничка") - 0.3)
    if k > 0:   # лупата: вълничките като огледалца
        LX, LY, LR = 250, 420, 165
        circ(cx, LX, LY, LR + 9, (1, 1, 1), k); cx.save(); cx.new_path(); cx.arc(LX, LY, LR, 0, TAU); cx.clip(); cx.set_source_rgba(0.12, 0.26, 0.45, k); cx.paint()
        cx.new_path(); cx.move_to(LX - LR, LY + 60)
        for i in range(0, 2 * LR + 1, 4): cx.line_to(LX - LR + i, LY + 60 + 10 * math.sin(i / 26))
        cx.line_to(LX + LR, LY + LR); cx.line_to(LX - LR, LY + LR); cx.close_path(); cx.set_source_rgba(0.25, 0.50, 0.78, k); cx.fill()
        tm = W_(T, "f1", "малко огледало"); 
        for j, ph in enumerate((70, 122, 170, 232, 285)):
            i = ph; xx, yy = LX - LR + i, LY + 60 + 10 * math.sin(i / 26); sl = math.degrees(math.atan(10 / 26 * math.cos(i / 26)))
            mirror_s(cx, xx, yy - 4, 44, sl, ap(t, tm + j * 0.15)); 
            f = go(t, W_(T, "f1", "праща") + j * 0.15, 0.7)
            th = math.radians(sl); ray(cx, xx, yy - 8, xx + 95 * math.sin(2 * th), yy - 8 - 95 * math.cos(2 * th), f, 1, (1, 0.95, 0.70), 5)
        cx.restore()
    tag(cx, "лунна пътека", X, 690, ap(t, W_(T, "f1", "лунната")), CIN, 32)

# ---------- 9. Спри и реши ----------
def scene_solve(cx, t, T):
    head(cx, "Спри и реши")
    X, Y, R, A = 400, 590, 370, math.radians(60)
    mirror_h(cx, 60, 740, Y, ap(t, 0.2))
    xi, yi = dirp(X, Y, UP - A, R); xo, yo = dirp(X, Y, UP + A, R)
    ray(cx, xi, yi, X, Y, go(t, W_(T, "s1", "лъч"), 0.9), 1, BEAM, 7)
    k30 = ap(t, W_(T, "s1", "трийсет")); wedge(cx, X, Y, -math.pi, -math.pi + math.radians(30), 130, BAD, k30, 8, 0.15, 0); text(cx, "30°", X - 172, Y - 38, 40, BAD, k30, "c")
    ray(cx, X, Y, xo, yo, go(t, W_(T, "s1", "отражение"), 0.9), 1, BEAM, 7)
    tm = W_(T, "s2", "перпендикуляра") - 0.4; perp(cx, X, Y, 340, ap(t, tm, 0.2), go(t, tm, 0.8))
    kq = ap(t, W_(T, "s1", "колко")) * (1 - ap(t, tm)); text(cx, "?", X + 110, Y - 120, 76, VIOLET, kq, "c")
    countdown(cx, t, T["s1"][1], T["s2"][0], ap(t, T["s1"][1] - 0.3) * (1 - ap(t, T["s2"][0] - 0.2, 0.4)), 1000, 400, 70)
    kt = ap(t, W_(T, "s2", "трийсет")); text(cx, "30°", 990, 230, 66, INK, kt, "c"); cross(cx, 990, 208, 46, ap(t, W_(T, "s2", "капан"), 0.5))
    ks = ap(t, W_(T, "s3", "деветдесет")); text(cx, "90°", 830, 390, 56, INK, ks, "c")
    k = ap(t, W_(T, "s3", "минус")); text(cx, "−", 915, 390, 56, INK, k, "c"); text(cx, "30°", 1000, 390, 56, BAD, ap(t, W_(T, "s3", "трийсет")), "c")
    k60 = ap(t, W_(T, "s3", "шейсет")); text(cx, "=", 1085, 390, 56, INK, k60, "c"); text(cx, "60°", 1175, 390, 60, OK, k60, "c")
    kp = go(t, W_(T, "s3", "ъгълът на падане"), 0.7); ko = go(t, W_(T, "s3", "ъгълът на отражение"), 0.7)
    wedge(cx, X, Y, UP, UP - A, 175, OK, kp, 10); wedge(cx, X, Y, UP, UP + A, 175, OK, ko, 10)
    text(cx, "60°", X - 105, Y - 195, 40, OK, kp, "c"); text(cx, "60°", X + 105, Y - 195, 40, OK, ko, "c")
    if kp > 0: sym(cx, "α", "п", 860, 510, 54, OK, kp); text(cx, "= 60°", 940, 510, 54, OK, kp)
    if ko > 0: sym(cx, "α", "о", 860, 600, 54, OK, ko); text(cx, "= 60°", 940, 600, 54, OK, ko); tick(cx, 1150, 582, 30, ap(t, W_(T, "s3", "шейсет", 3)))

# ---------- 10. Луната: факт ----------
def scene_fact(cx, t, T):
    """първо пак въпросът (картината от m1), после разкритието"""
    f = go(t, T["m2"][0] - 0.7, 0.5)
    if f < 1:
        head(cx, "Мит или факт?"); space_panel(cx, 60, 130, 700, 540, 1, 5); put(cx, 270, 390, ap(t, W_(T, "m2q", "повърхността") - 0.3), fullmoon, 130)
        k = ap(t, W_(T, "m2q", "асфалт")); text(cx, "=", 445, 410, 70, (1, 1, 1), k, "c"); put(cx, 500, 300, k, asphalt, 220, 190)
        sign(cx, 890, 650, ap(t, W_(T, "m2q", "мит")), "МИТ", BAD, 1.15); sign(cx, 1130, 650, ap(t, W_(T, "m2q", "факт")), "ФАКТ", OK, 1.15)
    if f > 0: cx.push_group(); _fact(cx, t, T); cx.pop_group_to_source(); cx.paint_with_alpha(f)

def _fact(cx, t, T):
    head(cx, "Мит или факт?")
    space_panel(cx, 40, 125, 1200, 560, 1, 9)
    MX, MY = 700, 390
    put(cx, 150, 390, ap(t, T["m2"][0] - 0.2), light.sun, 60); put(cx, MX, MY, 1, fullmoon, 120)
    tf = W_(T, "m2", "факт"); kn = 1 - ap(t, W_(T, "m2", "тя връща") - 0.3)
    if kn > 0: sign(cx, 330, 650, ap(t, tf) * kn, "ФАКТ", OK, 1.25)
    f = go(t, W_(T, "m2", "тя връща") - 1.2, 1.0)
    for i in range(10):
        y = MY - 90 + i * 20; ray(cx, 250, y, MX - math.sqrt(max(0, 120 ** 2 - (y - MY) ** 2)) - 6, y, f, 1, BEAM, 5)
    ray(cx, MX - 55, MY + 108, 470, 640, go(t, W_(T, "m2", "десета"), 0.8), 1, (1, 0.96, 0.75), 6)
    k = ap(t, W_(T, "m2", "десета")); text(cx, "1 от 10", 330, 645, 34, (1, 1, 1), k, "c")
    put(cx, 940, 205, ap(t, W_(T, "m2", "ярка") - 0.2), asphalt, 240, 130); text(cx, "стар асфалт", 1060, 375, 26, (1, 1, 1), ap(t, W_(T, "m2", "ярка") - 0.2), "c")

# ---------- 11. Край ----------
def _mini(cx, k):
    mirror_h(cx, -130, 130, 60, k); ray(cx, -115, -60, 0, 58, 1, k, BEAM, 6); ray(cx, 0, 58, 115, -60, 1, k, BEAM, 6); perp(cx, 0, 60, 130, k)
    a = math.atan2(115, 118); wedge(cx, 0, 60, UP, UP - a, 62, OK, k, 8); wedge(cx, 0, 60, UP, UP + a, 62, OK, k, 8)
def _rough(cx, k):
    cx.new_path(); cx.move_to(-120, 50)
    for i in range(13): cx.line_to(-120 + i * 20, 50 + (8 if i % 2 else -6))
    cx.set_source_rgba(*MUTED, k); cx.set_line_width(6); cx.stroke()
    for a in (-70, -35, -5, 25, 60): x, y = dirp(0, 44, UP + math.radians(a), 125); ray(cx, 0, 44, x, y, 1, k, COUT, 5)
def scene_end(cx, t, T):
    head(cx, "Да повторим")
    put(cx, 230, 280, ap(t, W_(T, "x1", "ъгълът")), _mini, sc=1.15); tag(cx, "равни", 230, 450, ap(t, W_(T, "x1", "равен")), OK, 30)
    k = ap(t, W_(T, "x1", "гладкото")); wall_mirror(cx, 575, 185, 130, 160, k); tag(cx, "гладко → образ", 640, 450, ap(t, W_(T, "x1", "образ")), BLUE, 28)
    put(cx, 1040, 290, ap(t, W_(T, "x1", "грапавото")), _rough, sc=1.15); tag(cx, "грапаво → разпръсква", 1040, 450, ap(t, W_(T, "x1", "разпръсква")), COUT, 28)
    k = ap(t, T["x2"][0]); text(cx, "Твой ред!", 330, 620, 58, VIOLET, k, "c")
    k = ap(t, W_(T, "x2", "играта")); tag(cx, "раздел „Оживи урока“", 330, 675, k, INK, 24); mirror_s(cx, 800, 660, 110, -28, k); f1 = go(t, W_(T, "x2", "уцели") - 0.3, 0.6); f2 = go(t, W_(T, "x2", "звездата") - 0.1, 0.5)
    ray(cx, 560, 655, 798, 655, f1, 1, BEAM, 7, False);
    a = math.radians(2 * -28); ray(cx, 800, 655, 800 + 112 * math.cos(a), 655 + 112 * math.sin(a), f2, 1, BEAM, 7, False)
    put(cx, 800 + 132 * math.cos(a), 655 + 132 * math.sin(a), k, star, 28, mix((0.6, 0.65, 0.8), ENERGY, f2))

SCENES = [(["a0", "a1"], scene_room), (["m1"], scene_myth), (["b1", "b2"], scene_what), (["c1", "c2"], scene_names), (["d1", "d2"], scene_law), (["p1"], scene_scope),
          (["e1", "e2", "e3"], scene_two), (["f1"], scene_path), (["s1", "s2", "s3"], scene_solve), (["m2q", "m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
