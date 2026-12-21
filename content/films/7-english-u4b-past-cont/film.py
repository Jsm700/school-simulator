# Филмче „Past continuous и past simple“ (английски 7 кл., Live Beat, Unit 4b) — v2: нарисувана история с една героиня
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from home import *
from lines import LINES

SUBJ, TITLE = "Английски език · 7. клас", "Past continuous и past simple"
at, W = make_sync(LINES)
C_PC, C_PS, C_CONJ = PC, PS, CONJ
SX, SY, SWD = 90, 118, 1100

def sent(cx, parts, x, y, size, k, align="c"):
    if k <= 0: return
    full = "".join(p[0] for p in parts); w = text_w(cx, full, size)
    xx = x - w / 2 if align == "c" else x
    for s, col, ul in parts:
        ww = text_w(cx, s, size)
        if col and ul:
            cx.new_path(); cx.set_source_rgba(*col, 0.16 * k); rrect(cx, xx - 4, y - size * 0.95, ww + 8, size * 1.3, 8); cx.fill()
        text(cx, s, xx, y, size, col or INK, k)
        xx += ww

def bg(cx, s, x, y, k, size=24): ctext(cx, s, x, y, size, MUTED, k)

def tline(cx, y, k, x0=140, x1=1140):
    if k <= 0: return
    arrow(cx, x0, y, x1, y, k, INK, 3); text(cx, "сега", x1 - 10, y + 32, 20, MUTED, k, "r")

def longbar(cx, xa, xb, y, k, label="", grow=1.0, t=0.0):
    if k <= 0: return
    xb2 = lerp(xa, xb, grow)
    cx.new_path(); cx.set_source_rgba(*C_PC, 0.85 * k); rrect(cx, xa, y - 14, max(1, xb2 - xa), 28, 14); cx.fill()
    for i in range(int((xb2 - xa) / 30)):
        xx = xa + 18 + ((i * 30 + t * 40) % max(1, (xb2 - xa - 30)))
        cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.55 * k); cx.arc(xx, y, 3, 0, 2 * math.pi); cx.fill()
    if label: ctext(cx, label, (xa + xb) / 2, y - 30, 24, C_PC, k)

def flash(cx, x, y, k, label="", above=True):
    if k <= 0: return
    s = 30 * (0.7 + 0.3 * k)
    cx.new_path(); cx.set_source_rgba(*C_PS, k)
    for px, py in ((0.1, -1), (-0.45, 0.1), (0, 0.1), (-0.15, 1), (0.45, -0.2), (0, -0.2)): cx.line_to(x + px * s, y + py * s)
    cx.close_path(); cx.fill()
    if label: ctext(cx, label, x, y + (-42 if above else 58), 24, C_PS, k)

def bracket(cx, x0, x1, y, k, col=INK):
    if k <= 0: return
    cx.new_path(); cx.move_to(x0, y - 14); cx.curve_to(x0, y, x0, y, x0 + 20, y); cx.line_to((x0 + x1) / 2 - 16, y); cx.line_to((x0 + x1) / 2, y + 14)
    cx.line_to((x0 + x1) / 2 + 16, y); cx.line_to(x1 - 20, y); cx.curve_to(x1, y, x1, y, x1, y - 14)
    cx.set_source_rgba(*col, k); cx.set_line_width(3); cx.stroke()

def flashwhite(cx, t, t0, k=1.0):
    """фотосветкавица върху сцената"""
    if t < t0: return
    a = math.exp(-(t - t0) * 5) * k
    if a > 0.01:
        cx.save(); cx.new_path(); rrect(cx, SX, SY, SWD, 330, 22); cx.clip(); cx.set_source_rgba(1, 1, 1, a); cx.paint(); cx.restore()

# ---------- кухнята ----------
def eat_e(t, t_stop):
    tt = min(t, t_stop); return 0.5 - 0.5 * math.cos(2 * math.pi * tt * 0.45)

def hpos(L, e):
    hp = L.get("hp", (40, -46)); return (lerp(hp[0], 24, e), lerp(hp[1], -140, e))

def kitchen(cx, t, k, L, e=0.0, stain=0.0, expr="happy", look=(0, 0), drop_f=None, hand=None, glass_tilt=0.0, glass_water=1.0, puddle_k=0.0,
            minute=10, steam=True, left=None, rag_pos=None, sh=330):
    gx, gy, gs = L["g"]
    stage_in(cx, SX, SY, SWD, sh, k, wall=(0.99, 0.94, 0.82))
    wallpaper(cx, SX, SY, SWD, sh, k)
    if "win" in L: window(cx, *L["win"], k)
    wclock(cx, *L["clock"], 34, k, minute)
    lamp(cx, L["lamp"], SY, SY + 36, k)
    hl = hpos(L, e) if hand is None else hand
    arms = {"r": dict(hand=hl)}
    if left: arms["l"] = dict(hand=left)
    ex = "open" if (hand is None and e > 0.85) else expr
    girl(cx, gx, gy, gs, k, ex, arms, look, legs=False, stain=stain)
    tx0, tx1, ty = L["table"]
    table(cx, tx0, ty, tx1 - tx0, k)
    px, py, pr = L["plate"]
    plate(cx, px, py, pr, k, 1.0, t if steam else None)
    if "glass" in L:
        gl = L["glass"]; glass(cx, gl[0], gl[1], k, glass_tilt, glass_water); puddle(cx, gl[0] - 70, gl[1] + 4, 70, puddle_k)
    hw = (gx + hl[0] * gs, gy + hl[1] * gs)
    if rag_pos is None:
        fork(cx, hw[0], hw[1], k, lerp(math.pi / 2 + 0.35, math.pi, e) if hand is None else L.get("fork_ang", 2.6))
    else:
        rag(cx, hw[0], hw[1], k)
    if drop_f is not None and 0 < drop_f < 1:
        sx_, sy_ = px + 20, py - 15; ex_, ey_ = gx + 6 * gs, gy - 78 * gs; mx_, my_ = px + 70, py - 160
        f = drop_f; dx = (1 - f) ** 2 * sx_ + 2 * f * (1 - f) * mx_ + f * f * ex_; dy = (1 - f) ** 2 * sy_ + 2 * f * (1 - f) * my_ + f * f * ey_
        cx.set_line_cap(1); cx.set_source_rgba(*SAUCE, 0.5 * k); cx.set_line_width(3)
        for i in (1, 2, 3):
            g_ = max(0, f - 0.06 * i); qx = (1 - g_) ** 2 * sx_ + 2 * g_ * (1 - g_) * mx_ + g_ * g_ * ex_; qy = (1 - g_) ** 2 * sy_ + 2 * g_ * (1 - g_) * my_ + g_ * g_ * ey_
            cx.new_path(); cx.move_to(qx + 10, qy); cx.line_to(qx + 22, qy + 6); cx.stroke()
        drop(cx, dx, dy, 12, k)
    stage_out(cx, SX, SY, SWD, sh, k)
    return hw

L_OV = dict(g=(450, 402, 1.05), hp=(46, -14), table=(230, 870, 392), plate=(505, 400, 88), clock=(175, 200), lamp=660, win=(930, 170, 190, 150), glass=(320, 392))
L_TWO = dict(g=(320, 382, 0.95), hp=(42, -12), table=(150, 580, 374), plate=(362, 382, 72), clock=(170, 180), lamp=480, glass=(205, 374))

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    ts = W(T, "a0", "разлях")
    df = (t - ts) / 0.55
    stain = ap(t, ts + 0.5, 0.2)
    kitchen(cx, t, 1.0, L_OV, e=eat_e(t, ts - 0.4) if t < ts else 0.35,
            stain=stain, expr="happy" if t < ts + 0.4 else "open", drop_f=df if 0 < df < 1 else None,
            hand=None if t < ts else hpos(L_OV, 0.35), minute=10 + min(t, ts) * 0.8)
    splat(cx, 610, 220, ap(t, ts + 0.5, 0.2) * (1 - ap(t, ts + 2.2, 0.5)))
    # долу: вечерях / разлях → минало време → две времена
    kp = ap(t, W(T, "a0", "вечерях")); ks = ap(t, ts)
    ke = ap(t, W(T, "a0", "английски"), 0.8)
    ctext(cx, "вечерях", 420, 500, 32, mix(INK, C_PC, ke), kp); ctext(cx, "разлях соса", 860, 500, 32, mix(INK, C_PS, ke), ks)
    kb = ap(t, W(T, "a0", "минало"))
    gap = ke * 110
    bracket(cx, 300, 640 - gap / 2, 525, kb, mix(INK, C_PC, ke)); bracket(cx, 640 + gap / 2, 980, 525, kb, mix(INK, C_PS, ke))
    if ke < 1: ctext(cx, "на български: минало време", 640, 575, 26, MUTED, kb * (1 - ke))
    ctext(cx, "past continuous", 420, 578, 32, C_PC, ke); ctext(cx, "past simple", 860, 578, 32, C_PS, ke)
    for wd, x, ic, n in (("when", 380, bell, 1), ("while", 640, hourglass, 1), ("as", 880, hourglass, 1)):
        word = "as." if wd == "as" else wd
        tag(cx, wd, x, 655, ap(t, W(T, "a0", word)), ic, t)

def scene_two(cx, t, T):
    header(cx, SUBJ, TITLE, "Дълго и кратко действие")
    t2 = T["b2"][0]; tsp = W(T, "b2", "i spilt"); t3 = T["b3"][0]; tland = W(T, "b3", "spilt")
    eating = t < t2
    if eating: e = eat_e(t, 999); hand = None
    else: e = 0.35; hand = hpos(L_TWO, 0.35)
    df = None
    if t >= tsp and t < tland: df = min(0.5, (t - tsp) / 0.3)
    elif t >= tland: df = 0.5 + (t - tland) / 0.35
    stain = ap(t, tland + 0.3, 0.2)
    expr = "happy" if t < tsp else "open"
    kitchen(cx, t, 1.0, L_TWO, e=e, hand=hand, stain=stain, expr=expr, drop_f=df, minute=10 + min(t, t2) * 1.6, steam=eating, sh=300)
    if t >= tland: splat(cx, 470, 210, ap(t, tland + 0.3, 0.2) * (1 - ap(t, tland + 2.2, 0.5)))
    # „снимка“: визьор и светкавица
    kc = ap(t, tsp, 0.15) * (1 - ap(t, t3 - 0.3, 0.3))
    corners(cx, SX + 30, SY + 25, 520, 250, kc, INK)
    flashwhite(cx, t, tsp)
    # was / were / -ing
    kf = ap(t, W(T, "b1", "образува"))
    if kf > 0:
        card(cx, 640, 140, 520, 255, C_PC, kf, 0.06)
        person_k = kf
        girl(cx, 690, 228, 0.22, person_k, "smile")
        text(cx, "was", 760, 218, 44, C_PC, kf); text(cx, "I, he, she, it", 870, 214, 22, MUTED, kf)
        kw = ap(t, W(T, "b1", "were"))
        from art import BOY, FRIEND
        for i, (st, dx) in enumerate(((BOY, -16), (GIRL, 0), (FRIEND, 16))):
            person(cx, 690 + dx * 1.6, 310, 0.20, kw, st, "smile")
        text(cx, "were", 760, 300, 44, C_PC, kw); text(cx, "we, you, they", 880, 296, 22, MUTED, kw)
        ki = ap(t, W(T, "b1", "глагол"))
        text(cx, "+ глагол + -ing", 700, 375, 32, INK, ki); ing_arrow(cx, 1030, 364, 18, ki, t)
    # линия на времето
    tline(cx, 478, ap(t, W(T, "b1", "в ход")))
    t0b = W(T, "b1", "в ход")
    g = max(0.0, min(1.0, (min(t, t2) - t0b) / max(0.1, t2 - t0b)))
    if t < t3:
        longbar(cx, 260, 600, 478, ap(t, t0b), "в ход", g, t if eating else 0)
    else:
        longbar(cx, 260, 900, 478, 1.0, "", 1.0, 0)
        crack(cx, 600, 478, ap(t, t3))
    flash(cx, 600, 478, ap(t, tsp, 0.2))
    sent(cx, [("I ", None, 0), ("was having", C_PC, 1), (" dinner.", None, 0)], 640, 556, 40, ap(t, W(T, "b1", "i was having")) * (1 - ap(t, t3 - 0.3, 0.3)))
    bg(cx, "Вечерях.", 640, 594, ap(t, W(T, "b1", "вечерях")) * (1 - ap(t, t3 - 0.3, 0.3)))
    sent(cx, [("I ", None, 0), ("spilt", C_PS, 1), (" some sauce.", None, 0)], 640, 648, 40, ap(t, tsp) * (1 - ap(t, t3 - 0.3, 0.3)))
    bg(cx, "Разлях сос. — кратко, завършено", 640, 686, ap(t, W(T, "b2", "разлях")) * (1 - ap(t, t3 - 0.3, 0.3)))
    kc3 = ap(t, t3)
    if kc3 > 0:
        ctext(cx, "прекъсва", 600, 530, 24, C_PS, kc3)
        sent(cx, [("While", C_CONJ, 1), (" I ", None, 0), ("was having", C_PC, 1), (" dinner, I ", None, 0), ("spilt", C_PS, 1), (" some sauce.", None, 0)], 640, 575, 38, ap(t, W(T, "b3", "while i")))
        bg(cx, "Докато вечерях, разлях сос.", 640, 622, ap(t, W(T, "b3", "докато")))
        tag(cx, "while", 640, 682, ap(t, W(T, "b3", "while i")), hourglass, t, 28)

L_C1 = dict(g=(560, 400, 1.0), table=(300, 980, 390), plate=(850, 396, 66), clock=(190, 200), lamp=760, glass=(440, 390))

def living(cx, t, k, tv_on=1.0, ring=0.0, look=(4, 0), expr="smile", remote_k=0.0, press=0.0, check_k=0.0, h=330):
    stage_in(cx, SX, SY, SWD, h, k, wall=(0.86, 0.92, 0.88), floor=(0.78, 0.62, 0.46), fy=SY + h - 40)
    for i in range(14):
        cx.new_path(); cx.rectangle(SX + i * 80, SY, 40, h - 40); cx.set_source_rgba(0.80, 0.88, 0.84, k); cx.fill()
    # картина и саксия
    cx.new_path(); cx.rectangle(150, 160, 110, 80); cx.set_source_rgba(*WOOD, k); cx.fill()
    cx.new_path(); cx.rectangle(158, 168, 94, 64); cx.set_source_rgba(0.70, 0.85, 0.95, k); cx.fill()
    cx.new_path(); cx.move_to(158, 232); cx.line_to(195, 190); cx.line_to(225, 215); cx.line_to(252, 195); cx.line_to(252, 232); cx.close_path(); cx.set_source_rgba(0.35, 0.60, 0.40, k); cx.fill()
    cx.new_path(); cx.move_to(745, 408); cx.line_to(735, 360); cx.line_to(795, 360); cx.line_to(785, 408); cx.close_path(); cx.set_source_rgba(0.80, 0.45, 0.30, k); cx.fill()
    for a_ in (-0.9, -0.4, 0.1, 0.6, 1.1):
        cx.new_path(); cx.save(); cx.translate(765, 360); cx.rotate(a_ - math.pi / 2); cx.scale(48, 13); cx.arc(1, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(0.25, 0.55, 0.30, k); cx.fill()
    side_table(cx, 300, 330, k); phone(cx, 300, 330, k, ring, t)
    sofa(cx, 420, 358, 280, k)
    arms = {"r": dict(hand=(30, -20)), "l": dict(hand=(-30, -20))}
    if remote_k > 0: arms["r"] = dict(hand=(75, -95))
    girl(cx, 560, 392, 0.98, k, expr, arms, look, legs=False)
    if remote_k > 0: remote(cx, 560 + 75 * 0.98, 392 - 95 * 0.98, k * remote_k, press)
    sofa_front(cx, 420, 358, 280, k)
    cx.new_path(); cx.rectangle(820, 318, 220, 90); cx.set_source_rgba(*WOOD_D, k); cx.fill()
    tv(cx, 840, 178, 180, 118, k, tv_on, t)
    stage_out(cx, SX, SY, SWD, h, k)

def scene_conj(cx, t, T):
    t2, t3 = T["c2"][0], T["c3"][0]
    if t < t2 - 0.05:
        header(cx, SUBJ, TITLE, "while и as")
        tk = W(T, "c1", "knocked")
        rub = t >= W(T, "c1", "as i was") - 0.3
        sw = math.sin(t * 9) * 12 if rub and t < tk + 0.2 else 0
        hand = (8 + sw, -82) if rub else (40, -46)
        left = (-80, -14) if t < tk else (-118, -22)
        tilt = -1.57 * ap(t, tk, 0.35)
        kitchen(cx, t, 1.0, L_C1, hand=hand, stain=1.0, expr="frown" if t < tk else "open", look=(0, 3) if t < tk else (-4, 2),
                minute=25, steam=False, left=left, rag_pos=rub or None, glass_tilt=tilt, glass_water=1 - ap(t, tk + 0.2, 0.6),
                puddle_k=ap(t, tk + 0.25, 0.8), sh=320)
        if rub: bubbles(cx, 568, 312, t, ap(t, W(T, "c1", "as i was")) * (1 - ap(t, tk, 0.3)))
        bang(cx, "Дзън!", 400, 300, ap(t, tk + 0.25, 0.2) * (1 - ap(t, tk + 2.2, 0.5)), C_PS, 40)
        tag(cx, "while", 1040, 180, ap(t, W(T, "c1", "while")), hourglass, t, 30)
        tag(cx, "as", 1040, 250, ap(t, W(T, "c1", "след as")), hourglass, t, 30)
        ctext(cx, "+ дълго действие", 1040, 312, 22, C_PC, ap(t, W(T, "c1", "дългото")))
        tline(cx, 480, ap(t, T["c1"][0]))
        longbar(cx, 300, 800, 480, ap(t, W(T, "c1", "as i was")), "", 1, t if t < tk else 0)
        flash(cx, 650, 480, ap(t, tk, 0.2))
        sent(cx, [("As", C_CONJ, 1), (" I ", None, 0), ("was rubbing", C_PC, 1), (" the stain, I ", None, 0), ("knocked over", C_PS, 1), (" a glass.", None, 0)], 640, 570, 36, ap(t, W(T, "c1", "as i was")))
        bg(cx, "Докато търках петното, съборих една чаша.", 640, 615, ap(t, W(T, "c1", "докато")))
        return
    if t < t3 - 0.05:
        header(cx, SUBJ, TITLE, "when")
        tr = W(T, "c2", "rang")
        ring = ap(t, tr, 0.15)
        living(cx, t, ap(t, t2 - 0.05, 0.4), 1.0, ring, (5, 0) if t < tr + 0.2 else (-5, 0), "smile" if t < tr + 0.2 else "open")
        bang(cx, "дрън-дрън!", 300, 268, ring, C_PS, 30)
        tag(cx, "when", 300, 150 + 0, ap(t, W(T, "c2", "when")), lambda c, x, y, k, s, col, tt: bell(c, x, y, k, s, col, tt, ring), t, 30)
        ctext(cx, "+ кратко действие", 300, 212, 22, C_PS, ap(t, W(T, "c2", "краткото")) * (1 - ring))
        tline(cx, 480, ap(t, t2))
        longbar(cx, 300, 800, 480, ap(t, W(T, "c2", "i was watching")), "", 1, t)
        flash(cx, 700, 480, ap(t, tr, 0.2))
        sent(cx, [("I ", None, 0), ("was watching", C_PC, 1), (" TV ", None, 0), ("when", C_CONJ, 1), (" the phone ", None, 0), ("rang", C_PS, 1), (".", None, 0)], 640, 570, 38, ap(t, W(T, "c2", "i was watching")))
        bg(cx, "Гледах телевизия, когато телефонът звънна.", 640, 615, ap(t, W(T, "c2", "гледах")))
        return
    # c3: две кратки
    header(cx, SUBJ, TITLE, "Две кратки действия")
    k0 = ap(t, t3 - 0.05, 0.4)
    tg = W(T, "c3", "got"); trl = W(T, "c3", "realised")
    # панел 1 — вратата
    P1 = (SX, SY, 520, 320)
    cx.save(); cx.new_path(); rrect(cx, *P1, 22); cx.clip()
    cx.set_source_rgba(0.95, 0.88, 0.78, k0); cx.paint()
    cx.new_path(); cx.rectangle(SX, SY + 280, 520, 40); cx.set_source_rgba(0.70, 0.55, 0.40, k0); cx.fill()
    op = ap(t, tg, 0.6)
    door(cx, 320, 150, 150, 250, k0, op)
    walk = max(0, min(1, (t - tg) / 1.2))
    if op > 0.2:
        cx.save(); cx.new_path(); cx.rectangle(320, 150, 150, 260); cx.clip()
        girl(cx, 390 + walk * 10, 330, 0.62, k0 * ap(t, tg + 0.2, 0.3), "smile", stain=1.0)
        cx.restore()
    # закачалка
    cx.new_path(); cx.rectangle(510, 190, 70, 8); cx.set_source_rgba(*WOOD_D, k0); cx.fill()
    cx.new_path(); cx.arc(530, 210, 22, 0, math.pi); cx.set_source_rgba(0.85, 0.30, 0.30, k0); cx.fill()
    cx.restore(); cx.new_path(); rrect(cx, *P1, 22); cx.set_source_rgba(*INK, 0.25 * k0); cx.set_line_width(3); cx.stroke()
    numcircle(cx, 1, SX + 34, SY + 34, ap(t, tg))
    text(cx, "got home", SX + 66, SY + 44, 26, C_PS, ap(t, tg))
    # панел 2 — огледалото
    P2 = (SX + 580, SY, 520, 320)
    k2 = ap(t, trl - 0.8)
    cx.save(); cx.new_path(); rrect(cx, *P2, 22); cx.clip()
    cx.set_source_rgba(0.90, 0.92, 0.97, k0); cx.paint()
    mx, my = SX + 580 + 260, SY + 165
    mirror_frame(cx, mx, my, 105, 135, k0)
    mirror_clip(cx, mx, my, 105, 135)
    noticed = t >= trl
    girl(cx, mx, my + 150, 0.78, k0 * k2, "frown" if noticed else "smile", look=(0, 3) if noticed else (0, 0), stain=1.0,
         arms={"r": dict(hand=(20, -95))} if noticed else None)
    mirror_shine(cx, mx, my, 105, 135, k0)
    cx.restore(); cx.new_path(); rrect(cx, *P2, 22); cx.set_source_rgba(*INK, 0.25 * k0); cx.set_line_width(3); cx.stroke()
    bang(cx, "О, не!", mx + 160, my - 70, ap(t, trl + 0.2, 0.2), BAD, 36)
    numcircle(cx, 2, P2[0] + 34, SY + 34, ap(t, trl))
    text(cx, "realised", P2[0] + 66, SY + 44, 26, C_PS, ap(t, trl))
    arrow(cx, SX + 528, SY + 160, SX + 574, SY + 160, ap(t, trl), MUTED, 4)
    # линия на времето
    tline(cx, 490, ap(t, t3))
    flash(cx, 460, 490, ap(t, tg, 0.2)); flash(cx, 760, 490, ap(t, trl, 0.2))
    numcircle(cx, 1, 460, 545, ap(t, tg)); numcircle(cx, 2, 760, 545, ap(t, trl))
    arrow(cx, 500, 455, 720, 455, ap(t, trl), MUTED, 3)
    sent(cx, [("When", C_CONJ, 1), (" I ", None, 0), ("got", C_PS, 1), (" home, I ", None, 0), ("realised", C_PS, 1), (" my top was dirty.", None, 0)], 640, 612, 36, ap(t, W(T, "c3", "when i got")))
    bg(cx, "Когато се прибрах, видях, че блузата ми е мръсна.", 640, 652, ap(t, W(T, "c3", "когато")))
    ctext(cx, "и двете — past simple", 640, 700, 28, C_PS, ap(t, W(T, "c3", "и двете")))

def panel_living(cx, t, x, y, k, sc=0.6, **kw):
    """малък хол в рамка (x, y — горен ляв ъгъл; 530 × 200)"""
    if k <= 0: return
    w, h = 530, 200
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 18); cx.clip()
    cx.translate(x + w / 2, y + h / 2); cx.scale(sc, sc); cx.translate(-650, -(SY + 165 + 20))
    living(cx, t, k, **kw)
    cx.restore()
    cx.new_path(); rrect(cx, x, y, w, h, 18); cx.set_source_rgba(*INK, 0.3 * k); cx.set_line_width(3); cx.stroke()

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2); t2 = T["i2"][0]; tok = W(T, "i2", "щом")
    eq(cx, [("I ", {"a": k}), ("watched", {"a": k, "c": BAD, "strike": ap(t, tok, 0.6)}), (" TV when the phone rang.", {"a": k})], 640, 168, 40, t, gap=0)
    kp = ap(t, t2) * (1 - ap(t, tok - 0.2, 0.4))
    tch = W(T, "i2", "чак")
    if kp > 0:
        # ① звъни, телевизорът е черен; ② чак тогава пуска телевизора
        panel_living(cx, t, 90, 200, kp, tv_on=0.0, ring=1.0, look=(-5, 0), expr="open")
        numcircle(cx, 1, 118, 228, kp)
        k2 = kp * ap(t, tch)
        panel_living(cx, t, 660, 200, k2, tv_on=ap(t, tch + 0.8, 0.3), ring=0.0, look=(5, 0), expr="smile", remote_k=1.0, press=ap(t, tch + 0.6, 0.2))
        numcircle(cx, 2, 688, 228, k2)
        bang(cx, "?!", 640, 320, k2 * ap(t, tch + 1.0, 0.3), BAD, 60)
        tline(cx, 460, kp, 240, 1040)
        flash(cx, 520, 460, kp, "rang", False)
        longbar(cx, 600, 960, 460, k2, "", ap(t, tch + 0.8, 1.2), t)
        ctext(cx, "телевизорът — чак след звъна?", 780, 425, 22, BAD, k2)
    kr = ap(t, tok, 0.5)
    if kr > 0:
        panel_living(cx, t, 375, 200, kr, tv_on=1.0, ring=1.0, look=(-5, 0), expr="open")
        check(cx, 940, 300, 50, ap(t, W(T, "i2", "в ход")), OK)
        tline(cx, 460, kr, 240, 1040)
        longbar(cx, 320, 900, 460, kr, "", 1, t)
        flash(cx, 560, 460, kr, "rang", False)
    sent(cx, [("I ", None, 0), ("was watching", C_PC, 1), (" TV when the phone rang.", None, 0)], 640, 590, 40, ap(t, W(T, "i2", "i was watching")))
    ctext(cx, "гледането е било в ход → past continuous", 640, 645, 28, OK, ap(t, W(T, "i2", "в ход")))

def street(cx, t, k, off, walking, fox_f=None, eyes_k=0.0, expr="smile", arms=None):
    stage_in(cx, SX, SY, SWD, 330, k, wall=(0.2, 0.2, 0.35))
    night_sky(cx, SX, SY, SWD, 330, k)
    houses(cx, SX, SY + 270, k, off * 0.5)
    cx.new_path(); cx.rectangle(SX, SY + 270, SWD, 60); cx.set_source_rgba(0.45, 0.43, 0.50, k); cx.fill()
    for i in range(16):
        xx = SX + ((i * 90 - off) % 1440) - 90
        cx.new_path(); cx.rectangle(xx, SY + 270, 3, 60); cx.set_source_rgba(0.35, 0.33, 0.40, k); cx.fill()
    for i in range(3):
        street_lamp(cx, SX + ((i * 520 - off) % 1560) - 200, SY + 285, k)
    gx, gy, gs = 480, SY + 222, 0.72
    if walking: walk_legs(cx, gx, gy, gs, k, t * 6.5)
    sw = math.sin(t * 6.5) * 22 if walking else 0
    a = arms or {"r": dict(hand=(40 + sw, -20)), "l": dict(hand=(-40 - sw, -20))}
    girl(cx, gx, gy, gs, k, expr, a, (5, 0), legs=not walking, stain=0.0)
    bush(cx, 930, SY + 300, k, eyes_k * 2 * math.sin(t * 20) if fox_f is None and eyes_k > 0 else 0)
    if fox_f is None: eyes_glow(cx, 925, SY + 225, eyes_k, 0.2 + 0.8 * abs(math.cos(t * 1.3)) ** 0.2)
    else:
        fx = lerp(930, 760, fox_f); fy = SY + 300 - math.sin(math.pi * min(1, fox_f)) * 90
        fox(cx, fx, fy, 0.9, k)
    stage_out(cx, SX, SY, SWD, 330, k)

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    walking = t < c1
    off = min(t, c1) * 70
    fox_f = None if t < c1 else min(1, (t - c1) / 0.6)
    surprised = t >= c1 + 0.2
    street(cx, t, 1.0, off, walking, fox_f, ap(t, W(T, "s1", "fox")), "open" if surprised else "smile",
           {"r": dict(hand=(92, -170)), "l": dict(hand=(-92, -170))} if surprised else None)
    if t >= c1: flashwhite(cx, t, c1, 0.6)
    ka = ap(t, c1)
    ctext(cx, "Сложи глаголите в правилното време:", 640, 492, 28, INK, ap(t, W(T, "s1", "сложи")) * (1 - ka))
    if ka < 1:
        sent(cx, [("I ", None, 0), ("(walk)", C_PC, 1), (" home when I ", None, 0), ("(see)", C_PS, 1), (" a fox.", None, 0)], 640, 560, 44, ap(t, W(T, "s1", "walk")) * (1 - ka))
    if ka > 0:
        sent(cx, [("I ", None, 0), ("was walking", C_PC, 1), (" home when I ", None, 0), ("saw", C_PS, 1), (" a fox.", None, 0)], 640, 520, 44, ka)
        tline(cx, 640, ap(t, W(T, "s2", "ходенето")), 240, 1040)
        longbar(cx, 320, 900, 640, ap(t, W(T, "s2", "ходенето")), "was walking", 1)
        flash(cx, 700, 640, ap(t, W(T, "s2", "лисицата")), "saw", False)
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1180, 640)

def thumb(cx, kind, x, y, k, t):
    if k <= 0: return
    cx.save(); cx.translate(x, y)
    if kind == 0:
        plate(cx, 0, 18, 46, k, 1.0, t); fork(cx, 30, -10, k, 2.4, 0.9)
    elif kind == 1:
        phone(cx, 0, 30, k, 1.0, t)
    else:
        door(cx, -50, -38, 40, 74, k, 0.6); mirror_frame(cx, 30, 0, 22, 32, k); cx.new_path(); cx.arc(30, 4, 6, 0, 2 * math.pi); cx.set_source_rgba(*SAUCE, k); cx.fill()
    cx.restore()

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("Дълго, в ход", "past continuous — while, as", C_PC, "дълго"), ("Кратко, прекъсва", "past simple — when", C_PS, "кратко действие, което"),
            ("Две кратки", "и двете past simple", C_CONJ, "две кратки")]
    h = 110
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, "x1", w)); y = 140 + i * (h + 14)
        cx.new_path(); cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 120, y, 1040, h, 18); cx.fill()
        cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.9 * kk); cx.arc(210, y + h / 2, 46, 0, 2 * math.pi); cx.fill()
        thumb(cx, i, 210, y + h / 2, kk, t)
        text(cx, a, 290, y + h / 2 + 11, 32, col, kk); text(cx, b, 1130, y + h / 2 + 9, 26, INK, kk, "r")
    ctext(cx, "Сега е твой ред!", 640, 650, 60, VIOLET, ap(t, W(T, "x1", "сега")))

SCENES = [(["a0"], scene_overture), (["b1", "b2", "b3"], scene_two), (["c1", "c2", "c3"], scene_conj), (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
