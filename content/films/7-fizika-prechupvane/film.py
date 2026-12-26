# Филмче „Пречупване на светлината“ (физика 7 кл., Клет, урок 21, стр. 52–53). Води моливът в чашата; ъглите се смятат в water.py
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-fizika-prechupvane/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from water import *
SUBJ, TITLE = "Физика и астрономия · 7. клас", "Пречупване на светлината"
at, W_ = make_sync(LINES, os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
def clip(cx): cx.new_path(); cx.rectangle(0, 106, W, 614); cx.clip()
def table(cx): vgrad(cx, 106, 650, (.93, .90, .84), (.98, .96, .92)); rect(cx, 0, 650, W, 70, (.74, .54, .36), 1, INK, 3); line(cx, [(0, 668), (W, 668)], (.60, .42, .27), 1, 3)

# ---------- 1. Моливът в чашата ----------
DIR = rad(62)      # наклон на молива (от хоризонтала)
def straight(tipd):
    """прав молив, който пресича повърхността в (SX, SY); tipd = дълбочина на върха"""
    SX, SY = GX + 26, GB - WL; L = 430; tx, ty = SX - tipd / math.tan(DIR), SY + tipd; return (tx + L * math.cos(DIR), ty - L * math.sin(DIR)), (tx, ty), (SX, SY)
def broken(cx, tipd):
    p0, p1, (SX, SY) = straight(tipd); q, sh = seen(tipd, rad(49)); s1 = (p1[0] + sh, SY + q)
    cx.save(); cx.rectangle(0, 106, W, SY - 106); cx.clip(); pencil(cx, p0, p1); cx.restore()
    if tipd > 1: cx.save(); cx.rectangle(0, SY, W, 400); cx.clip(); u = (SX - s1[0], SY - s1[1]); n = math.hypot(*u); pencil(cx, (SX + u[0] / n * 30, SY + u[1] / n * 30), s1, top=False); cx.restore()
def scene_open(cx, t, T):
    head(cx, ""); w = lambda s, n=1: W_(T, "a0", s, n); v = lambda s, n=1: W_(T, "a1", s, n); cx.save(); clip(cx); table(cx)
    din = go(t, w("сложи") + .1, 1.3); out = go(t, w("извадиш") - .1, 1.2); td = lerp(-150, 262, din) if out <= 0 else lerp(262, -150, out); mv = ap(t, v("днес") - .3, .6)
    if mv < 1:
        glass_back(cx, t)
        if td > 0: broken(cx, td)
        else:
            a = go(t, w("прав") - .5, .9); p0, p1, _ = straight(td); c = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); cx.save(); cx.translate(lerp(c[0], 300, a), lerp(c[1], 330, a)); cx.rotate(.45 * a); pencil(cx, (p0[0] - c[0], p0[1] - c[1]), (p1[0] - c[0], p1[1] - c[1])); cx.restore()
        glass_front(cx); tag(cx, "счупен?", 960, 420, ap(t, w("счупен") - .1) * (1 - ap(t, w("извадиш") - .1, .3)), BAD, 42); tag(cx, "прав", 300, 610, ap(t, w("прав") - .05), OK, 40)
        k = ap(t, w("какво") - .1)
        if k > 0: circ(cx, 1020, 350, 92, VIOLET, .15 * k); text(cx, "?", 1020, 400, 145 + 8 * math.sin(t * 2.2), VIOLET, k, "c")
    if mv > 0:
        cx.push_group(); table(cx); X = (222, 640, 1058); ks = [ap(t, v(s) - .15) for s in ("завива", "лъже", "стъклена")]
        for i, x in enumerate(X):
            k = ks[i]
            if k <= .02: continue
            cx.save(); cx.translate(x, 390); cx.scale(back(k), back(k)); rect(cx, -192, -210, 384, 420, WHITE, 1, INK, 4, 26); cx.new_path(); rrect(cx, -188, -206, 376, 412, 23); cx.clip()
            if i == 0: vgrad(cx, -210, 0, (.80, .91, .99), (.96, .98, 1), -200, 400); sea(cx, 0, t, -192, 192, 210, bub=5); a = rad(52); b = to_water(a); beam(cx, [(-190 * math.tan(a) * .9, -171), (0, 0), (200 * math.tan(b), 200)], go(t, v("завива") - .1, 1.1), t, lw=8)
            if i == 1: vgrad(cx, -210, 0, (.80, .91, .99), (.96, .98, 1), -200, 400); sea(cx, -60, t, -192, 192, 210, bub=4); cx.save(); cx.scale(.62, .62); q, sh = seen(1, rad(49)); line(cx, [(150, -330), (0, -97)], INK, 1, 32); line(cx, [(150, -330), (0, -97)], (.98, .76, .20), 1, 25); tx, ty = -166, 258; X1 = (tx + sh * 355, -97 + q * 355); line(cx, [(0, -97), X1], INK, 1, 32); line(cx, [(0, -97), X1], (.98, .76, .20), 1, 25); cx.restore(); eye(cx, 106, -128, 1, 1.05)
            if i == 2:
                rect(cx, -192, -210, 384, 420, (.08, .14, .28)); P = [(-200 + 10 * j, 60 * math.sin(j * .19)) for j in range(41)]; line(cx, P, (.55, .78, .96), .55, 44); line(cx, P, (.80, .92, 1), .5, 34); u = [(x_, y_ + (13 if j % 2 else -13)) for j, (x_, y_) in enumerate(P[::3])]; beam(cx, u, 1, t * 2, (1, .55, .35), 5, 1, False)
                for s_ in (-1, 1): phone(cx, s_ * 128, -s_ * 118 * 0 + (-120 if s_ < 0 else 120), .62, 1, t)
            cx.restore(); text(cx, ("завива", "лъже", "пренася")[i], x, 650, 34, INK, k, "c")
        cx.pop_group_to_source(); cx.paint_with_alpha(mv)
    cx.restore()

# ---------- 2. Мит или факт: залезът ----------
HZ = 452
def sunset(cx, t, sy, night=0.0):
    vgrad(cx, 106, HZ, mix((.36, .40, .68), (.16, .18, .42), night), mix((1.0, .74, .42), (.90, .50, .36), night)); glow(cx, 430, sy, 330, (1, .80, .40), .55); circ(cx, 430, sy, 62, (1, .62, .22), 1); circ(cx, 430, sy, 54, (1, .74, .32), 1)
    clouds(cx, t, 0, W, [(.12, 190, .9, 6), (.5, 240, .7, 5), (.82, 170, 1.0, 6)], .5, (1, .86, .78))
def waves(cx, t, k=1.0):
    g = cairo.LinearGradient(0, HZ, 0, 720); g.add_color_stop_rgba(0, .30, .42, .62, k); g.add_color_stop_rgba(1, .12, .24, .44, k); cx.set_source(g); cx.new_path(); cx.rectangle(0, HZ, W, 270); cx.fill(); line(cx, [(0, HZ), (W, HZ)], (.16, .22, .38), 1, 3)
    for i in range(26): y = HZ + 14 + (i * 31) % 240; ww = 18 + (y - HZ) * .30; x = 430 + (22 + (y - HZ) * .35) * math.sin(i * 2.3 + t * .9); line(cx, [(x - ww, y), (x + ww, y)], (1, .78, .42), .55 * k, 4)
def mythpic(cx, t, T, m, sy):
    head(cx, "Мит или факт?"); cx.save(); clip(cx); w = lambda s, n=1: W_(T, m, s, n); sunset(cx, t, sy); waves(cx, t); boat(cx, 720 + 5 * t, HZ + 40, t, 1.3)
    k = ap(t, w("хоризонта") - .1); dash(cx, [(150, HZ), (150 + 560 * k, HZ)], WHITE, k, 5, (18, 12)); lab(cx, "хоризонт", 176, HZ - 18, k, INK, 26, "l"); sign(cx, 960, 690, ap(t, w("мит")), "МИТ", BAD, 1.05); sign(cx, 1172, 690, ap(t, w("факт")), "ФАКТ", OK, 1.05); k = ap(t, w("под него") - .1)
    if k > 0: arrow(cx, 566, HZ + 22, 566, HZ + 118, k, WHITE, 6); text(cx, "?", 640, HZ + 104, 92 + 6 * math.sin(t * 2.2), WHITE, k, "c")
    cx.restore()
def scene_myth(cx, t, T): mythpic(cx, t, T, "m1", lerp(330, HZ - 62, go(t, T["m1"][0], W_(T, "m1", "хоризонта") - T["m1"][0])))
def scene_fact(cx, t, T):
    m0 = T["m2"][0]; f = m0 + 10.45; w = lambda s, n=1: W_(T, "m2", s, n)
    if t < f - .05: mythpic(cx, t, T, "m2", HZ - 62); return
    head(cx, "Факт!"); cx.save(); clip(cx); g = m0 + 16.6; k = ap(t, f, .9); sunset(cx, t, HZ - 62); waves(cx, t, 1 - .55 * k)
    ys = HZ + 74; cx.new_path(); cx.arc(430, ys, 60, 0, TAU); cx.set_source_rgba(1, .90, .62, .60 * k); cx.fill_preserve(); cx.set_source_rgba(1, 1, 1, .95 * k); cx.set_line_width(5); cx.set_dash([14, 9]); cx.stroke(); cx.set_dash([]); dash(cx, [(150, HZ), (710, HZ)], WHITE, 1, 5, (18, 12)); lab(cx, "вижда се", 330, HZ - 92, k, ACCENT, 27, "r"); lab(cx, "истинското Слънце", 338, ys + 12, k, INK, 27, "r"); arrow(cx, 520, ys - 6, 520, HZ - 60, go(t, w("повдига") - .2, .9), WHITE, 7)
    sign(cx, 1172, 300, 1 - ap(t, m0 + 11.0, .3), "ФАКТ", OK, 1.05); tick(cx, 1172, 330, 30, k * (1 - ap(t, m0 + 11.0, .3)), OK, 13) if False else None
    q = ap(t, m0 + 11.05, .6)
    if q > 0:      # отстрани: Земята, въздухът и огънатият лъч
        cx.save(); cx.translate(0, 40 * (1 - ease(q))); rect(cx, 760, 140, 480, 550, (.07, .10, .24), .97 * q, WHITE, 5, 24); cx.new_path(); rrect(cx, 763, 143, 474, 544, 22); cx.clip(); ex, ey, R = 930, 900, 430; ka = ap(t, w("въздухът") - .1)
        for i in range(6): circ(cx, ex, ey, R + 66 - 11 * i, (.45, .70, .98), .13 * ka)
        circ(cx, ex, ey, R, (.32, .56, .80), 1, INK, 3); r = random.Random(4); [circ(cx, 780 + 440 * r.random(), 160 + 170 * r.random(), 1.6, WHITE, .7) for _ in range(26)]
        ox, oy = ex, ey - R; art.person(cx, ox, oy - 14, .34, 1, art.BOY, "smile", look=(5, 0)); hx, hy = ox + 6, oy - 72; line(cx, [(hx, hy + 14), (1250, hy + 14)], WHITE, 0, 1)
        S0, S1 = (1206, hy + 78), (1206, hy - 6); circ(cx, *S0, 27, (1, .74, .32), 1, WHITE, 2); z = go(t, w("пречупва") - .4, 1.5); P = [(lerp(S0[0] - 26, hx + 6, u), lerp(S0[1] - 6, hy, u) - 50 * math.sin(math.pi * u) * (1 if False else .9) * (1 - .15 * u)) for u in [j / 40 for j in range(41)]]; beam(cx, P, z, t, lw=6)
        kd = go(t, w("повдига") - .2, .9); sl = (P[-4][1] - P[-1][1]) / (P[-4][0] - P[-1][0]); far = (1206, hy + sl * (1206 - hx - 6)); dash(cx, [P[-1], (lerp(P[-1][0], far[0], kd), lerp(P[-1][1], far[1], kd))], WHITE, 1, 4) if kd > 0 else None; kk = ap(t, w("образа") - .1); cx.new_path(); cx.arc(*far, 27, 0, TAU); cx.set_source_rgba(1, .62, .22, .55 * kk); cx.fill_preserve(); cx.set_source_rgba(1, 1, 1, kk); cx.set_line_width(4); cx.set_dash([9, 6]); cx.stroke(); cx.set_dash([])
        text(cx, "Земя", ex, 640, 30, WHITE, 1, "c"); lab(cx, "въздух", 842, 402, ka, BLUE, 25); lab(cx, "образ", 1090, far[1] - 34, kk, ACCENT, 25); lab(cx, "Слънце", 1156, S0[1] + 58, ap(t, m0 + 11.4), INK, 24); cx.restore()
    tag(cx, "вече е залязло", 430, 676, ap(t, g + .7), OK, 38); cx.restore()

# ---------- 3. Лъчът на границата ----------
SY = 412; OX = 640; AP = rad(50); AR = to_water(AP)
def inc_pts(a=AP, r=318): return (OX - r * math.sin(a), SY - r * math.cos(a))
def ref_pts(b=AR, r=360): return (OX + r * math.sin(b), SY + r * math.cos(b))
def media(cx, t, ky=1): air(cx, SY); sea(cx, SY, t); lab(cx, "въздух", 1190, SY - 24, ky, BLUE, 26, "r"); lab(cx, "вода", 1190, SY + 46, ky, (.10, .32, .56), 26, "r")
def scene_ray(cx, t, T):
    head(cx, "На границата"); w = lambda s, n=1: W_(T, "b1", s, n); v = lambda s, n=1: W_(T, "b2", s, n); cx.save(); clip(cx); media(cx, t); a, b, O = inc_pts(), ref_pts(), (OX, SY); f1 = go(t, w("лъч") - .1, 2.0); f2 = go(t, w("сменя") - .2, 1.5); L = plen([a, O]); 
    kd = ap(t, w("друг път") - .2) * (1 - ap(t, T["b2"][0] - .2)); dash(cx, [O, (OX + 300 * math.sin(AP), SY + 300 * math.cos(AP))], WHITE, kd, 5); kp = go(t, v("и двата") - .4, .9); lab(cx, "перпендикуляр", OX + 16, 142, ap(t, v("перпендикуляра") - .3), PERP, 25, "l"); dash(cx, [(OX, SY - 292 * kp), (OX, SY + 292 * kp)], PERP, 1, 5) if kp > 0 else None
    wedge(cx, OX, SY, -math.pi / 2, -math.pi / 2 - AP, 116, A1, ap(t, v("на падане") - .2, .8)); wedge(cx, OX, SY, math.pi / 2, math.pi / 2 - AR, 130, A2, ap(t, v("на пречупване") - .2, .8))
    lampw(cx, *a, math.atan2(O[1] - a[1], O[0] - a[0]), 1, 1.0); beam(cx, [a, O], f1, t, lw=9, head=f1 < 1); mid(cx, a, O, .52, RAY, 24) if f1 >= 1 else None; beam(cx, [O, b], f2, t, lw=9); glow(cx, OX, SY, 70, (1, .92, .55), .8 * ap(t, w("повърхност") - .1, .3) * (1 - ap(t, w("друг път"), .8)))
    tag(cx, "пречупване", 300, 640, ap(t, w("пречупване") - .1) * (1 - ap(t, T["b2"][0] - .1, .3)), VIOLET, 42); lab(cx, "пречупен лъч", b[0] + 26, b[1] - 16, ap(t, v("пречупен") - .1), RAYD, 28, "l")
    k = ap(t, v("на падане") - .1); lab(cx, "ъгъл на падане", OX - 150, SY - 148, k, A1, 27, "r") if False else (lab(cx, "ъгъл на падане", 330, 330, k, A1, 27, "r"), line(cx, [(338, 322), (OX - 74, SY - 88)], A1, k, 3)); lab(cx, "50°", OX - 48, SY - 128, k, A1, 27); k = ap(t, v("на пречупване") - .1); lab(cx, "ъгъл на пречупване", 392, 560, k, A2, 27, "r"); line(cx, [(400, 552), (OX + 24, SY + 104)], A2, k, 3); lab(cx, "35°", OX + 48, SY + 168, k, A2, 27); cx.restore()

# ---------- 4. Защо завива ----------
def scene_why(cx, t, T):
    c2 = T["c2"][0] - .5
    if t < c2:
        head(cx, "Защо завива?"); w = lambda s, n=1: W_(T, "c1", s, n); cx.save(); clip(cx); by = 412; rect(cx, 0, 106, W, by - 106, (.42, .44, .50)); rect(cx, 0, by, W, 310, SAND); r = random.Random(2); [circ(cx, W * r.random(), by + 8 + 300 * r.random(), 1.5 + 2 * r.random(), (.74, .60, .34)) for _ in range(150)]; line(cx, [(0, by), (W, by)], (.60, .50, .34), 1, 5)
        ks = 1 - ap(t, w("представи") - .2, .5)
        if ks > 0:      # първо: светлината е по-бавна
            cx.push_group(); air(cx, by); sea(cx, by, t); lab(cx, "въздух", 180, 190, 1, BLUE, 28); lab(cx, "вода", 180, 500, 1, (.10, .32, .56), 28); f = t * .32 % 1
            for y, v_, s in ((270, 1.0, "бърза"), (570, 1 / N, "по-бавна")): x = 300 + 780 * ((t * .30 * v_) % 1); line(cx, [(300, y), (1100, y)], WHITE, .8, 5); beam(cx, [(max(300, x - 170), y), (x, y)], 1, t, lw=10); tag(cx, s, 700, y + 66, ap(t, w("по-бавна") - .1), OK if v_ == 1 else ACCENT, 34)
            cx.pop_group_to_source(); cx.paint_with_alpha(ks)
        if ks < 1:
            P = carpath(); t0, t1, t2, t3 = w("представи") + .1, w("едното") - .1, w("извърта") + .3, T["c1"][1] + 1.3; ph = [i for i, p in enumerate(P) if p[1] + math.sin(p[2]) * 37 > 0][0]; pe = [i for i, p in enumerate(P) if p[1] - math.sin(p[2]) * 37 > 0][0]; n = len(P) - 1
            i = lerp(120, ph, max(0, min(1, (t - t0) / (t1 - t0)))) if t < t1 else lerp(ph, pe, min(1, (t - t1) / (t2 - t1))) if t < t2 else lerp(pe, n, min(1, (t - t2) / (t3 - t2)) * .72); x, y, th = P[int(min(n, i))]; ox = 520; X, Y = ox + x, by + y; k = 1 - ks; dash(cx, [(ox + P[ph][0], 150), (ox + P[ph][0], 690)], WHITE, .9 * ap(t, t1 - .4), 5)
            for sd in (-1, 1):      # следи от колелата
                line(cx, [(ox + P[j][0] + sd * 37 * math.cos(P[j][2]), by + P[j][1] - sd * 37 * math.sin(P[j][2])) for j in range(0, int(i), 12)] or [(0, 0)], (.20, .20, .24), .45 * k, 11)
            cx.save(); cx.translate(X, Y); cx.scale(1.0, 1.0); topcar(cx, th); cx.restore()
            if t > t1 - .1: q = (X - 37 * math.cos(th), Y + 37 * math.sin(th)); r = random.Random(int(t * 7)); [circ(cx, q[0] + r.uniform(-30, 30), q[1] + r.uniform(-20, 26), 4 + 7 * r.random(), (.86, .72, .44), .7) for _ in range(9) if t < t2 + .4]
            lab(cx, "асфалт", 1190, 190, k, INK, 30, "r"); lab(cx, "пясък", 1190, 660, k, (.55, .40, .12), 30, "r"); lab(cx, "затъва", X - 150, Y + 74, ap(t, w("затъва") - .1) * (1 - ap(t, t2 + .5)), BAD, 30); lab(cx, "бърза", X + 170, Y - 62, ap(t, w("бърза") - .1) * (1 - ap(t, t2 + .5)), OK, 30); tag(cx, "извърта се", X + 260, Y + 20, ap(t, w("извърта") - .1), ACCENT, 36)
        cx.restore(); return
    head(cx, "По-плътна и по-малко плътна"); w = lambda s, n=1: W_(T, "c2", s, n); cx.save(); clip(cx); rect(cx, 0, 106, W, 614, PAPER); sy = 400
    for j, (x0, a, dn, wd, s, col) in enumerate(((30, 50, 1, "в по-плътна", "към перпендикуляра", OK), (440, 35, 0, "в по-малко", "далеч от него", BAD), (850, 0, 1, "отвесно", "направо", BLUE))):
        k = ap(t, (T["c2"][0] - .1 if j == 0 else w(wd) - .2)); 
        if k <= 0: continue
        cx.push_group(); cx.save(); cx.new_path(); rrect(cx, x0, 122, 400, 500, 24); cx.clip(); air(cx, sy, x0, x0 + 400); sea(cx, sy, t, x0, x0 + 400, 622, bub=4); O = (x0 + 200, sy); a = rad(a); f0 = w(wd) if j else w("в по-плътна"); kp = go(t, f0 + (-.2 if j else -1.0), .7); dash(cx, [(O[0], sy - 262 * kp), (O[0], sy + 206 * kp)], PERP, 1, 4) if kp > 0 else None; f = go(t, f0 - .1, 1.2); g = go(t, f0 + .9, 1.1)
        if dn: rr = 205 if a else 240; A = (O[0] - rr * math.sin(a), sy - rr * math.cos(a)); b = to_water(a); B = (O[0] + 212 * math.sin(b), sy + 212 * math.cos(b)); wedge(cx, *O, math.pi / 2, math.pi / 2 - b, 90, A2, g if a else 0); wedge(cx, *O, -math.pi / 2, -math.pi / 2 - a, 90, A1, f if a else 0)
        else: A = (O[0] - 212 * math.sin(a), sy + 212 * math.cos(a)); b = to_air(a); B = (O[0] + 240 * math.sin(b), sy - 240 * math.cos(b)); wedge(cx, *O, math.pi / 2, math.pi / 2 + a, 90, A1, f); wedge(cx, *O, -math.pi / 2, -math.pi / 2 + b, 90, A2, g)
        lampw(cx, *A, math.atan2(O[1] - A[1], O[0] - A[0]), 1, .55); beam(cx, [A, O], f, t, lw=8, head=f < 1); mid(cx, A, O, .6, RAY, 20) if f >= 1 else None; beam(cx, [O, B], g, t, lw=8); cx.restore(); cx.new_path(); rrect(cx, x0, 122, 400, 500, 24); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke()
        lab(cx, "въздух", x0 + 18, 160, 1, BLUE, 22, "l"); lab(cx, "вода", x0 + 18, 604, 1, (.10, .32, .56), 22, "l"); tag(cx, s, x0 + 200, 678, ap(t, f0 + 1.3), col, 30); cx.pop_group_to_source(); cx.paint_with_alpha(k)
    k = ap(t, w("по-плътна") - .1) * (1 - ap(t, w("в по-плътна") - .3)); tag(cx, "водата е оптически по-плътна", 640 + 220, 390, k, VIOLET, 40); cx.restore()

# ---------- 5. Молив и басейн ----------
EX, EY = 850, 170
def scene_lie(cx, t, T):
    if t < T["d2"][0] - .5:
        head(cx, "Счупеният молив"); w = lambda s, n=1: W_(T, "d1", s, n); cx.save(); clip(cx); sy = 404; air(cx, sy); sea(cx, sy, t, bub=6); sx = 470; dp = 262; p1 = (sx - dp / math.tan(DIR) * 1.0, sy + dp); L = 545; p0 = (p1[0] + L * math.cos(DIR), p1[1] - L * math.sin(DIR)); ka = ap(t, w("вярва") - .2, .8)
        a, b, im = rays_to_eye(p1[0], p1[1], sy, EX - 40, EY, 10); kl = go(t, w("вижда върха") - .3, .9) if "вижда върха" else 0; ks = ap(t, w("по-високо") - .2, .7)
        if ks < 1: pencil(cx, p0, p1)
        else: cx.save(); cx.rectangle(0, 106, W, sy - 106); cx.clip(); pencil(cx, p0, p1); cx.restore()
        if ks > 0: cx.save(); cx.rectangle(0, sy, W, 400); cx.clip(); cx.push_group(); rect(cx, 0, sy, W, 1, W0); pencil(cx, p0, p1); cx.pop_group_to_source(); cx.paint_with_alpha(.30 if ks >= 1 else 0); cx.restore()
        if ks > 0:      # каквото вижда окото: потопената част е вдигната
            cx.save(); cx.rectangle(0, sy, W, 400); cx.clip(); u = (sx - im[0], sy - im[1]); n = math.hypot(*u); cx.push_group(); pencil(cx, (sx + u[0] / n * 30, sy + u[1] / n * 30), im, top=False, col=(1, .90, .55)); cx.pop_group_to_source(); cx.paint_with_alpha(.90 * ks); cx.restore()
        f = go(t, w("пречупват") - 1.0, 2.3)
        for q in (a, b): e = (EX - 40, EY + (10 if q == a else -10) * 0); beam(cx, [p1, (q, sy), e], f, t, lw=5, head=False)
        mid(cx, p1, (a, sy), .55, RAY, 17) if f > .5 else None; mid(cx, (a, sy), (EX - 40, EY), .5, RAY, 17) if f >= 1 else None
        if ka > 0: [dash(cx, [(q, sy), (lerp(q, im[0], ka), lerp(sy, im[1], ka))], BAD, 1, 5) for q in (a, b)]
        circ(cx, *p1, 7, BAD); circ(cx, *im, 9 * ks, BAD, 1, WHITE, 3) if ks > 0 else None; eye(cx, EX, EY, ap(t, w("лъчите") - .3), 1.5, -.35 * 0); lab(cx, "върхът", p1[0] - 26, p1[1] - 8, ap(t, w("върха") - .1), INK, 26, "r"); lab(cx, "тук го виждаш", im[0] - 34, im[1] - 14, ks, BAD, 27, "r"); lab(cx, "окото вярва на прави линии", EX + 90, EY + 84, ap(t, w("прави линии") - .3), BAD, 25); tag(cx, "изглежда счупен", 960, 600, ap(t, w("счупен") - .1), VIOLET, 38); cx.restore(); return
    head(cx, "Басейнът"); w = lambda s, n=1: W_(T, "d2", s, n); cx.save(); clip(cx); sy = 326; air(cx, sy); clouds(cx, t, 0, W, [(.3, 170, .9, 8), (.72, 210, .7, 7)]); D = 330; bt = sy + D; rect(cx, 0, sy - 22, W, 440, (.80, .76, .70)); sea(cx, sy, t, 330, 1130, bt); 
    for i in range(11): line(cx, [(330 + i * 80, bt), (330 + i * 80, bt + 16)], WHITE, .8, 3)
    line(cx, [(330, sy - 22), (330, bt), (1130, bt), (1130, sy - 22)], INK, 1, 6); rect(cx, 330, bt, 800, 14, (.30, .62, .72)); k = go(t, w("по-плитък") - .4, 1.0); yb = lerp(bt, sy + D / N, k)
    if k > 0: rect(cx, 334, yb, 792, 12, (.65, .90, .95), .85 * k); dash(cx, [(334, yb), (1126, yb)], BAD, k, 5)
    kk = ap(t, w("отколкото") - .1); arrow(cx, 1010, sy + 8, 1010, bt - 4, kk, WHITE, 7); lab(cx, "истинското дъно", 1100, bt - 22, kk, INK, 28, "r"); arrow(cx, 480, sy + 8, 480, yb - 4, ap(t, w("по-плитък")), BAD, 7); lab(cx, "така изглежда", 520, yb - 20, ap(t, w("по-плитък")), BAD, 28, "l")
    art.person(cx, 230, sy - 84 + 2 * math.sin(t * 1.6), .64, 1, dict(art.BOY, shirt=art.SKIN, pants=(.85, .30, .25)), "think", look=(6, 6)); kw = ap(t, w("не вярвай") - .1); tag(cx, "Провери дълбочината!", 700, 210, kw, BAD, 42); cx.restore()

# ---------- 6. Гмуркаме се: граничният ъгъл ----------
def dive(cx, t, a, k=1, ref=0.0, show=True, L=(330, 300)):
    """лампа под водата, свети нагоре под ъгъл a спрямо перпендикуляра"""
    sy, O = 330, (640, 330); air(cx, sy); sea(cx, sy, t); lab(cx, "въздух", 1190, sy - 24, 1, BLUE, 26, "r"); lab(cx, "вода", 1190, sy + 46, 1, (.10, .32, .56), 26, "r"); dash(cx, [(640, 126), (640, 690)], PERP, 1, 5); A = (O[0] - L[0] * math.sin(a), sy + L[0] * math.cos(a)); b = to_air(a); wedge(cx, *O, math.pi / 2, math.pi / 2 + a, 104, A1, 1); lampw(cx, *A, math.atan2(O[1] - A[1], O[0] - A[0]), 1, .95); beam(cx, [A, O], 1, t, lw=9, head=False); mid(cx, A, O, .55, RAY, 24)
    if b is not None:
        r = 1 - math.cos(a) * .0 - .85 * (a / CRIT) ** 6; line(cx, [O, (O[0] + 250 * math.sin(a), sy + 250 * math.cos(a))], RAY, .28, 5)      # част винаги се отразява
        beam(cx, [O, (O[0] + (520 if a > rad(46) else L[1] - 20) * math.sin(b), sy - (520 if a > rad(46) else L[1] - 20) * math.cos(b))], 1, t, lw=9, k=.45 + .55 * max(0, r))
    elif ref > 0: beam(cx, [O, (O[0] + L[0] * math.sin(a), sy + L[0] * math.cos(a))], ref, t, lw=9)
def scene_dive(cx, t, T):
    head(cx, "Светлината под водата"); w = lambda s, n=1: W_(T, "e1", s, n); v = lambda s, n=1: W_(T, "e2", s, n); cx.save(); clip(cx); C = CRIT - 1e-5
    a = lerp(rad(18), C, (lambda u: u * u * (3 - 2 * u))(max(0, min(1, (t - w("накланяме")) / (w("плъзга") - w("накланяме") + .3))))); e = go(t, v("още малко") - .1, 1.0); a = lerp(a, rad(60), e) if e > 0 else a; dive(cx, t, a, ref=go(t, v("още малко") + .15, .9) if a > CRIT else 0); deg = math.degrees(a)
    lab(cx, "%d°" % round(deg), 640 - 150 * math.sin(a / 2) - 6, 330 + 158 * math.cos(a / 2), 1, A1, 34); kc = ap(t, w("граничният") - .1) * (1 - ap(t, v("още малко") - .2, .3)); tag(cx, "граничен ъгъл", 300, 200, kc, A1, 42); tag(cx, "вода: около 49°", 300, 268, ap(t, w("около") - .1) * (1 - ap(t, v("още малко") - .2, .3)), INK, 32); kx = ap(t, v("не излиза") - .1)
    if kx > 0: cx.save(); cx.translate(860, 210); line(cx, [(-34, -34), (34, 34)], BAD, kx, 14); line(cx, [(34, -34), (-34, 34)], BAD, kx, 14); cx.restore(); lab(cx, "навън: нищо", 910, 220, kx, BAD, 30, "l")
    tag(cx, "пълно вътрешно отражение", 640, 676, ap(t, v("пълно") - .1), VIOLET, 42); cx.restore()

# ---------- 7. Оптично влакно ----------
def fibpic(cx, t, f, sc=1, x=0, y=0, lw=5):
    C, U, D, P, inc = fiber(); cx.save(); cx.translate(x, y); cx.scale(sc, sc); poly(cx, U + D[::-1], (.62, .84, .98), .45); line(cx, U, (.80, .93, 1), 1, 5); line(cx, D, (.80, .93, 1), 1, 5); beam(cx, P, f, t * 1.6, (1, .50, .30), lw, 1, f < 1); cx.restore()
def scene_fiber(cx, t, T):
    w = lambda s, n=1: W_(T, "f1", s, n); v = lambda s, n=1: W_(T, "f2", s, n)
    if t < w("по такива") - .4:
        head(cx, "Оптично влакно"); cx.save(); clip(cx); rect(cx, 0, 106, W, 614, (.07, .12, .25)); f = go(t, w("светлината") - .2, 3.4); fibpic(cx, t, f); tag(cx, "стъклена нишка", 300, 186, ap(t, w("стъклена") - .1), BLUE, 38); k = ap(t, w("тънка") - .1)
        if k > 0: cx.save(); cx.translate(1010, 590); rect(cx, -200, -82, 400, 150, (.13, .20, .38), k, (.5, .6, .8), 3, 18); cx.new_path(); cx.move_to(-170, -24); cx.curve_to(-60, -50, 40, 0, 170, -30); cx.set_source_rgba(.62, .42, .26, k); cx.set_line_width(6); cx.stroke(); cx.new_path(); cx.move_to(-170, 26); cx.curve_to(-60, 0, 40, 50, 170, 20); cx.set_source_rgba(.62, .88, 1, k); cx.set_line_width(6); cx.stroke(); text(cx, "косъм", -160, -48, 24, (.92, .80, .68), k); text(cx, "влакно", -160, 58, 24, (.72, .92, 1), k); cx.restore()
        C, U, D, P, inc = fiber(); [circ(cx, *q, 9 + 3 * math.sin(t * 5 + i), WHITE, .85 * ap(t, w("отразява") + .1 * i)) for i, q in enumerate(P[1:-1])]; tag(cx, "отразява се", 330, 560, ap(t, w("отразява") - .1), ACCENT, 38); cx.restore(); return
    if t < T["f2"][0] - .5:
        head(cx, "Интернет през океана"); cx.save(); clip(cx); sy = 300; vgrad(cx, 106, sy, (.60, .80, .96), (.93, .97, 1)); clouds(cx, t, 0, W, [(.3, 160, .8, 7), (.7, 190, .7, 6)]); sea(cx, sy, t, y1=720, c0=(.34, .62, .84), c1=(.05, .14, .32), bub=12); F = lambda x: 640 - 330 * (1 if x < 170 or x > 1110 else 0)
        B = lambda x: 652 - (352 * max(0, 1 - max(0, x - 150) / 210) ** 1.6 if x < 360 else 352 * max(0, 1 - max(0, 1130 - x) / 210) ** 1.6 if x > 920 else 0) - 26 * math.sin(math.pi * (x - 360) / 280) ** 2 * (1 if 360 < x < 920 else 0); xs = [i * 10 for i in range(129)]; poly(cx, [(0, 720)] + [(x, B(x)) for x in xs] + [(1280, 720)], (.72, .60, .42), 1, INK, 3)
        for x0, n in ((14, 4), (1144, 4)):
            for i in range(n): h = (46, 74, 58, 84)[i]; rect(cx, x0 + i * 32, B(x0 + i * 32 + 15) - h, 28, h, (.86, .88, .93), 1, INK, 2); [rect(cx, x0 + i * 32 + 6 + 10 * a_, B(x0 + i * 32 + 15) - h + 8 + 15 * b_, 6, 8, (1, .80, .35)) for a_ in range(2) for b_ in range(int(h // 18))]
        q = [(x, B(x) - 5) for x in xs if 130 <= x <= 1150]; kf = go(t, w("по такива") - .2, 2.2); c = cut(q, plen(q) * kf); line(cx, c, INK, 1, 17); line(cx, c, (.95, .72, .20), 1, 11); cx.set_dash([4, 60], -t * 330); line(cx, c, WHITE, 1, 8); cx.set_dash([4, 60], t * 330 + 30); line(cx, c, (1, .45, .30), 1, 8); cx.set_dash([]); lab(cx, "кабел с оптични влакна", 640, 590, ap(t, w("кабели") - .1), INK, 30)
        phone(cx, 90, 165, .62, ap(t, w("интернет") - .2), t); phone(cx, 1190, 165, .62, ap(t, w("интернет") - .2), t); tag(cx, "почти целият интернет", 640, 410, ap(t, w("почти") - .1), ACCENT, 42); k = 1; cx.save(); cx.translate(lerp(380, 560, (t * .03) % 1), sy + 4); cx.scale(.62, .62); cargo_(cx); cx.restore(); cx.restore(); return
    head(cx, "Ендоскоп"); cx.save(); clip(cx); vgrad(cx, 106, 720, (.88, .95, .97), (.96, .98, .98)); rect(cx, 0, 640, W, 80, (.70, .82, .84)); r0 = (820, 170, 400, 300); k = ap(t, v("ендоскоп") - .2)
    art.person(cx, 640, 560, 1.22, 1, dict(hair=(.55, .55, .58), shirt=WHITE, pants=(.30, .42, .55), kind="dad"), "smile", arms={"l": dict(hand=(-66, -88)), "r": dict(hand=(58, -96))}, look=(5, -2)); line(cx, [(622, 420), (640, 446), (658, 420)], (.25, .50, .70), 1, 6)
    cx.new_path(); rrect(cx, 70, 520, 420, 120, 20); fillp(cx, (.72, .84, .92), 1, INK, 3); cx.new_path(); rrect(cx, 150, 440, 330, 96, 46); fillp(cx, (.55, .75, .72), 1, INK, 3); circ(cx, 124, 470, 44, art.SKIN, 1, INK, 3); cx.new_path(); cx.arc(124, 462, 45, math.pi * .85, math.pi * 1.75); cx.set_source_rgb(.35, .22, .12); cx.set_line_width(16); cx.stroke(); line(cx, [(134, 462), (146, 462)], INK, 1, 3); circ(cx, 152, 482, 5, (.6, .25, .22))
    cx.save(); cx.translate(320, 488); cx.scale(1.2, .8); circ(cx, 0, 0, 34, (.95, .62, .60), k, (.70, .30, .30), 3); cx.restore(); P = [(560, 452), (520, 392), (380, 360), (230, 380), (172, 440), (160, 482), (220, 492), (300, 488)]
    from frantsia import smooth
    S = smooth(P, 10); c = cut(S, plen(S) * go(t, v("ендоскоп") - .2, 1.4)); line(cx, c, INK, k, 13); line(cx, c, (.16, .20, .30), k, 9); cx.set_dash([5, 34], -t * 150); line(cx, c, (1, .85, .4), k, 6); cx.set_dash([]); circ(cx, *c[-1], 8, (1, .9, .5), k, INK, 2); glow(cx, *c[-1], 44, (1, .9, .5), .7 * k)
    x, y, ww, hh = r0; rect(cx, x + ww / 2 - 14, y + hh, 28, 176, STEEL, 1, INK, 3); rect(cx, x - 12, y - 12, ww + 24, hh + 24, (.16, .18, .24), 1, INK, 4, 18); cx.save(); cx.new_path(); cx.rectangle(x, y, ww, hh); cx.clip(); rect(cx, x, y, ww, hh, (.06, .07, .10)); q = ap(t, v("гледат") - .4, .7)
    for i in range(9): rr = 190 - 21 * i; circ(cx, x + ww / 2 + 6 * math.sin(t * .9 + i * .5), y + hh / 2 + 5 * math.cos(t * .7 + i * .5), rr, mix((.98, .66, .60), (.42, .10, .12), i / 9), q, (.72, .28, .28), 3)
    cx.restore(); tag(cx, "вижда отвътре, без да реже", 640, 690, ap(t, v("без да") - .3), OK, 36); cx.restore()
def cargo_(cx):
    from frantsia import cargo
    cargo(cx, 10)

# ---------- 8. Сега ти ----------
def scene_you(cx, t, T):
    head(cx, "Спри и помисли"); w = lambda s, n=1: W_(T, "s1", s, n); v = lambda s, n=1: W_(T, "s2", s, n); cx.save(); clip(cx); c0, c1 = T["s1"][1], T["s2"][0]; dive(cx, t, rad(60), ref=go(t, v("връща") - .4, 1.0)); lab(cx, "60°", 640 - 84, 330 + 152, ap(t, w("шейсет") - .1), A1, 40)
    k = ap(t, w("граничният") - .1); rect(cx, 60, 140, 330, 130, WHITE, .94 * k, A1, 5, 20); text(cx, "граничен ъгъл", 225, 184, 30, A1, k, "c"); text(cx, "49°", 225, 246, 58, INK, ap(t, w("четирийсет") - .1), "c"); kq = ap(t, w("ще излезе") - .1) * (1 - ap(t, c1 - .2, .4))
    if kq > 0: text(cx, "?", 830, 272, 130 + 8 * math.sin(t * 2.2), VIOLET, kq, "c"); dash(cx, [(640, 330), (780, 200)], VIOLET, kq, 6)
    countdown(cx, t, c0, c1, ap(t, w("спри")) * (1 - ap(t, c1 - .2, .4)), 1010, 210, 48); kk = ap(t, v("повече") - .3); tag(cx, "60° > 49°", 860, 214, kk, OK, 50); tag(cx, "цялата се връща", 640, 676, ap(t, v("цялата") - .1), VIOLET, 42); cx.restore()

# ---------- 9. Край ----------
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); x2 = T["x2"][0]; cx.save(); clip(cx); rect(cx, 0, 106, W, 614, PAPER)
    for j, (x0, k) in enumerate(((36, 1), (656, ap(t, w("а когато") - .3)))):
        if k <= 0: continue
        cx.push_group(); cx.save(); cx.new_path(); rrect(cx, x0, 124, 588, 500, 26); cx.clip(); sy = 360; air(cx, sy, x0, x0 + 588); sea(cx, sy, t, x0, x0 + 588, 624, bub=6); O = (x0 + 294, sy); dash(cx, [(O[0], 140), (O[0], 610)], PERP, 1, 4)
        if j == 0: a = AP; b = AR; A = (O[0] - 250 * math.sin(a), sy - 250 * math.cos(a)); lampw(cx, *A, math.atan2(O[1] - A[1], O[0] - A[0]), 1, .7); f = go(t, w("на границата") - .1, 1.3); beam(cx, [A, O], f, t, lw=8, head=False); beam(cx, [O, (O[0] + 250 * math.sin(b), sy + 250 * math.cos(b))], go(t, w("пречупва") - .4, 1.1), t, lw=8); lab(cx, "бърза", x0 + 440, 230, ap(t, w("скоростта") - .1), OK, 28); lab(cx, "по-бавна", x0 + 130, 520, ap(t, w("скоростта") + .3), ACCENT, 28)
        else:
            a = lerp(rad(35), rad(60), go(t, w("мине") - .5, 1.2)); A = (O[0] - 230 * math.sin(a), sy + 230 * math.cos(a)); b = to_air(a); wedge(cx, *O, math.pi / 2, math.pi / 2 + a, 80, A1, 1); lampw(cx, *A, math.atan2(O[1] - A[1], O[0] - A[0]), 1, .7); beam(cx, [A, O], 1, t, lw=8, head=False)
            if b is not None: beam(cx, [O, (O[0] + 230 * math.sin(b), sy - 230 * math.cos(b))], 1, t, lw=8)
            else: beam(cx, [O, (O[0] + 230 * math.sin(a), sy + 230 * math.cos(a))], go(t, w("мине") + .1, .9), t, lw=8)
        cx.restore(); cx.new_path(); rrect(cx, x0, 124, 588, 500, 26); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); cx.pop_group_to_source(); cx.paint_with_alpha(k)
    tag(cx, "пречупва се", 330, 682, ap(t, w("пречупва") - .1), VIOLET, 36); tag(cx, "връща се цялата", 950, 682, ap(t, w("връща") - .1), VIOLET, 36); k2 = ap(t, x2 - .35, .5)
    if k2 > 0:
        cx.push_group(); sy = 430; air(cx, sy); clouds(cx, t, 0, W, [(.2, 170, 1, 8), (.75, 200, .8, 7)]); sea(cx, sy, t, bub=12); rect(cx, 0, 676, W, 50, SAND, 1, INK, 3); rect(cx, 0, sy - 60, 330, 22, WOOD, 1, INK, 3); [rect(cx, x, sy - 40, 20, 400, mix(WOOD, INK, .2), 1, INK, 3) for x in (60, 270)]; art.person(cx, 215, sy - 130, .72, 1, art.BOY, "open", arms={"r": dict(hand=(62, -60))}, look=(6, 6))
        kp = ap(t, W_(T, "x2", "телефона") - .3); cx.save(); cx.translate(700, 640); cx.rotate(1.25); phone(cx, 0, 0, .72, 1, t); cx.restore(); text(cx, "Твой ред!", 780, 236, 84, VIOLET, ap(t, W_(T, "x2", "твой") - .1), "c"); tag(cx, "раздел „Оживи урока“", 790, 530, ap(t, W_(T, "x2", "извади") - .1), INK, 38); cx.pop_group_to_source(); cx.paint_with_alpha(k2)
    cx.restore()

SCENES = [(["a0", "a1"], scene_open), (["m1"], scene_myth), (["b1", "b2"], scene_ray), (["c1", "c2"], scene_why), (["d1", "d2"], scene_lie), (["e1", "e2"], scene_dive), (["f1", "f2"], scene_fiber), (["s1", "s2"], scene_you), (["m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
