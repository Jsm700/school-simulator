# „Мит или факт?“ за „Двусемеделни“ — m1 (кукичка след увода), m2 (разкритие преди обобщението). Фъстъкът е бобово растение.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, ".."))
from engine import *
from myth_common import with_question, shift, seg_sync, ask_signs, reveal_signs, qmark, put, ap, circ
from light import tag

SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Многообразие на двусемеделните растения"
SEG = {
 "m1": [(0.0, 1.47, "Мит или факт?"), (2.15, 5.78, "Фъстъкът е ядка, като ореха и лешника."), (6.38, 9.3, "Запомни какво мислиш, в края ще разберем.")],
 "m2": [(0.0, 2.69, "А сега: мит или факт?"), (3.48, 3.99, "Мит!"), (4.50, 6.84, "Фъстъкът е бобово растение,"), (7.20, 9.07, "роднина на фасула и граха."),
        (9.78, 12.27, "И като тях е двусемеделен."), (12.74, 16.0, "А шушулките му узряват под земята.")]}
OFF = 3.94      # в края звучи m2_q.wav: въпросът се повтаря преди отговора
SEG["m2"] = shift(SEG["m2"], OFF, 1); S = seg_sync(SEG)
SHELL, SHELLD = (0.87, 0.70, 0.44), (0.60, 0.42, 0.20)
KERN, KERND = (0.72, 0.36, 0.26), (0.48, 0.20, 0.14)
FAB = (0.55, 0.35, 0.85)
GREEN, DGREEN, LGREEN = (0.30, 0.56, 0.16), (0.18, 0.40, 0.10), (0.62, 0.80, 0.36)

def _shell(cx, L):
    h = L / 2
    cx.new_path(); cx.move_to(-h, 0); cx.curve_to(-h, -.52 * h, -.62 * h, -.56 * h, -.42 * h, -.50 * h); cx.curve_to(-.22 * h, -.45 * h, -.12 * h, -.33 * h, 0, -.33 * h)
    cx.curve_to(.14 * h, -.33 * h, .22 * h, -.50 * h, .46 * h, -.52 * h); cx.curve_to(.72 * h, -.54 * h, h, -.44 * h, h, 0); cx.curve_to(h, .44 * h, .72 * h, .54 * h, .46 * h, .52 * h)
    cx.curve_to(.22 * h, .50 * h, .14 * h, .33 * h, 0, .33 * h); cx.curve_to(-.12 * h, .33 * h, -.22 * h, .45 * h, -.42 * h, .50 * h); cx.curve_to(-.62 * h, .56 * h, -h, .52 * h, -h, 0); cx.close_path()

def peanut(cx, x, y, L, k, rot=0.0, open_=0.0, eyes=0.0, look=0.0):
    """фъстък в черупка; open_ — отворена шушулка с две ядчици; eyes — лице (стои изправен)"""
    if k <= 0 or L < 2: return
    h = L / 2; cx.save(); cx.translate(x, y); cx.rotate(rot); cx.set_line_join(1); cx.set_line_cap(1)
    _shell(cx, L); cx.set_source_rgba(*SHELL, k); cx.fill()
    cx.save(); _shell(cx, L); cx.clip(); cx.set_source_rgba(*SHELLD, .5 * k); cx.set_line_width(max(1, L * .010))
    for i in range(-3, 4): cx.new_path(); cx.move_to(-h, i * .14 * h); cx.curve_to(-.4 * h, i * .20 * h, -.2 * h, i * .09 * h, 0, i * .09 * h); cx.curve_to(.2 * h, i * .09 * h, .4 * h, i * .20 * h, h, i * .14 * h); cx.stroke()
    for i in range(-6, 7): cx.new_path(); cx.move_to(i * .15 * h, -.6 * h); cx.curve_to(i * .15 * h + .05 * h, -.2 * h, i * .15 * h - .05 * h, .2 * h, i * .15 * h, .6 * h); cx.stroke()
    cx.restore()
    if open_ > 0:
        cx.save(); cx.scale(.86, .80); _shell(cx, L); cx.restore(); cx.set_source_rgba(.98, .92, .78, k * open_); cx.fill_preserve(); cx.set_source_rgba(*SHELLD, .6 * k * open_); cx.set_line_width(2); cx.stroke()
        for sx in (-.45, .47):
            cx.save(); cx.translate(sx * h, 0); cx.scale(.31 * h, .30 * h); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*KERN, k * open_); cx.fill_preserve(); cx.set_source_rgba(*KERND, k * open_); cx.set_line_width(2.5); cx.stroke()
            circ(cx, (sx - .1) * h, -.11 * h, .07 * h, (1, 1, 1), .4 * k * open_)
    _shell(cx, L); cx.set_source_rgba(*SHELLD, k); cx.set_line_width(max(1.5, L * .016)); cx.stroke(); cx.restore()
    if eyes > 0:   # лицето не се върти с черупката
        yy = y - L * .22
        for sg in (-1, 1): circ(cx, x + sg * L * .085, yy, L * .062, (1, 1, 1), k * eyes, INK, 2); circ(cx, x + sg * L * .085 + look * L * .028, yy + L * .005, L * .032, INK, k * eyes)
        cx.set_source_rgba(*INK, k * eyes); cx.set_line_width(3); cx.set_line_cap(1); cx.new_path(); cx.move_to(x - L * .05, yy + L * .115); cx.curve_to(x - L * .02, yy + L * .095, x + L * .02, yy + L * .135, x + L * .055, yy + L * .105); cx.stroke()

def walnut(cx, x, y, r, k):
    if k <= 0: return
    circ(cx, x, y, r, (0.76, 0.56, 0.34), k, (0.45, 0.29, 0.14), 4); cx.set_source_rgba(0.45, 0.29, 0.14, k); cx.set_line_cap(1); cx.set_line_width(5)
    cx.new_path(); cx.move_to(x, y - r); cx.curve_to(x - r * .22, y - r * .3, x + r * .22, y + r * .3, x, y + r); cx.stroke(); cx.set_line_width(2.6)
    for sg in (-1, 1):
        for a, b in ((-.62, .30), (-.25, .62), (.15, .40), (.5, .58)):
            cx.new_path(); cx.move_to(x + sg * r * .2, y + a * r); cx.curve_to(x + sg * r * .4, y + (a - .2) * r, x + sg * r * (.2 + b * .6), y + (a + .25) * r, x + sg * r * (.25 + b), y + (a + .02) * r); cx.stroke()

def hazelnut(cx, x, y, r, k):
    if k <= 0: return
    cx.new_path(); cx.move_to(x, y - r * 1.15); cx.curve_to(x + r * .5, y - r * .9, x + r, y - r * .5, x + r, y + r * .15); cx.curve_to(x + r, y + r * .8, x + r * .5, y + r, x, y + r); cx.curve_to(x - r * .5, y + r, x - r, y + r * .8, x - r, y + r * .15); cx.curve_to(x - r, y - r * .5, x - r * .5, y - r * .9, x, y - r * 1.15); cx.close_path()
    cx.set_source_rgba(0.70, 0.40, 0.18, k); cx.fill_preserve(); cx.set_source_rgba(0.42, 0.22, 0.08, k); cx.set_line_width(4); cx.stroke()
    cx.save(); cx.translate(x, y + r * .72); cx.scale(r * .72, r * .26); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(0.90, 0.76, 0.54, k); cx.fill()
    cx.set_source_rgba(1, 1, 1, .4 * k); cx.set_line_width(6); cx.set_line_cap(1); cx.new_path(); cx.arc(x, y, r * .68, math.pi * 1.05, math.pi * 1.4); cx.stroke()

def bowl(cx, x, y, w, k):
    """купа, (x, y) = средата на ръба"""
    if k <= 0: return
    h = w * .40; cx.new_path(); cx.move_to(x - w / 2, y); cx.curve_to(x - w * .46, y + h * .8, x - w * .25, y + h, x - w * .16, y + h); cx.line_to(x + w * .16, y + h); cx.curve_to(x + w * .25, y + h, x + w * .46, y + h * .8, x + w / 2, y); cx.close_path()
    cx.set_source_rgba(0.35, 0.58, 0.80, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke()
    cx.new_path(); rrect(cx, x - w / 2 - 10, y - 11, w + 20, 22, 11); cx.set_source_rgba(0.48, 0.70, 0.89, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.stroke()
    text(cx, "ядки", x, y + h * .62, 52, (1, 1, 1), k, "c")

def drop(t, t0, d=0.55):
    """0 → 1 падане с един малък отскок"""
    f = max(0, min(1, (t - t0) / d))
    return (f / .65) ** 2 if f < .65 else 1 - .10 * math.sin(math.pi * (f - .65) / .35)

def beanpod(cx, x, y, L, k):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(-0.08); cx.new_path(); cx.move_to(-L / 2, L * .02); cx.curve_to(-L * .3, -L * .17, L * .3, -L * .17, L / 2, -L * .05); cx.curve_to(L * .3, L * .14, -L * .3, L * .14, -L / 2, L * .02); cx.close_path()
    cx.set_source_rgba(0.80, 0.86, 0.52, k); cx.fill_preserve(); cx.set_source_rgba(*DGREEN, k); cx.set_line_width(3); cx.stroke()
    for i in range(4):
        cx.save(); cx.translate(-L * .29 + i * L * .19, -L * .012); cx.scale(L * .078, L * .048); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*mix((0.95, 0.62, 0.74), (0.52, 0.34, 0.18), .55), k); cx.fill_preserve(); cx.set_source_rgba(*INK, .5 * k); cx.set_line_width(1.5); cx.stroke()
    cx.restore()

def soil_view(cx, x, y, w, h, k, f_peg, f_pod):
    """разрез: фъстъченото растение; f_peg — дръжките се забиват, f_pod — шушулките наедряват"""
    if k <= 0: return
    G = y + h * .39; cx.push_group(); cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 18); cx.clip()
    cx.set_source_rgb(0.84, 0.92, 0.97); cx.paint(); cx.new_path(); cx.rectangle(x, G, w, h); cx.set_source_rgb(0.56, 0.40, 0.26); cx.fill()
    for i in range(60): circ(cx, x + (i * 97 % int(w)), G + 14 + (i * 53 % int(h * .54)), 2 + i % 4, (0.44, 0.30, 0.18), .7)
    cx.new_path(); cx.rectangle(x, G - 4, w, 8); cx.set_source_rgb(*GREEN); cx.fill()
    c = x + w / 2; cx.set_line_cap(1)
    for sg in (-1, 1):     # корени
        for a in (.25, .7): cx.new_path(); cx.move_to(c, G); cx.curve_to(c + sg * 8, G + 40, c + sg * 40 * a, G + 60, c + sg * 60 * a, G + 112); cx.set_source_rgb(0.90, 0.82, 0.66); cx.set_line_width(4); cx.stroke()
    E = ((-190, 0.0), (-105, .12), (105, .06), (190, .18))
    for dx, d in E:        # дръжките от цветовете надолу
        p = max(0, min(1, (f_peg - d) / .8)); x1, y1 = c + dx * .72, G - 42
        if p > 0:
            yy = lerp(y1, G + 46, p); cx.new_path(); cx.move_to(x1, y1); cx.curve_to(x1 + dx * .22, y1 + 6, c + dx, y1 + 20, c + dx, max(yy, y1 + 8)); cx.set_source_rgb(0.50, 0.62, 0.24); cx.set_line_width(5); cx.stroke()
            if f_pod > 0: peanut(cx, c + dx, G + 46 + 34 * f_pod, 84 * f_pod, 1, math.pi / 2 + (.25 if dx > 0 else -.25))
    for sg in (-1, 1):     # стъбла и листа
        for L_, hh in ((165, 40), (90, 60)):
            cx.new_path(); cx.move_to(c, G); cx.curve_to(c + sg * L_ * .3, G - hh * .5, c + sg * L_ * .6, G - hh, c + sg * L_, G - hh); cx.set_source_rgb(*GREEN); cx.set_line_width(6); cx.stroke()
            for q in (.45, .75, 1.0):
                px, py = c + sg * L_ * q, G - hh * min(1, q * 1.25)
                for a in (-2.2, -.95): cx.save(); cx.translate(px + 17 * math.cos(a), py + 17 * math.sin(a)); cx.rotate(a); cx.scale(18, 10); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgb(0.42, 0.68, 0.26); cx.fill_preserve(); cx.set_source_rgb(*DGREEN); cx.set_line_width(1.5); cx.stroke()
    for dx, _ in E:
        px, py = c + dx * .72, G - 46
        for a in (-2.4, -1.57, -.74): circ(cx, px + 8 * math.cos(a), py + 8 * math.sin(a), 8, (0.99, 0.80, 0.12), 1, (0.75, 0.52, 0.05), 1.5)
    cx.restore(); cx.new_path(); rrect(cx, x, y, w, h, 18); cx.set_source_rgb(1, 1, 1); cx.set_line_width(6); cx.stroke()
    cx.pop_group_to_source(); cx.paint_with_alpha(k)

# ---------- m1 ----------
BX, BY = 360, 480
def nuts(cx, x, y, k_w, k_h, dw, dh):
    if dw > 0: walnut(cx, x - 128, lerp(-90, y - 42, dw), 66, 1)
    if dh > 0: hazelnut(cx, x + 130, lerp(-90, y - 42, dh), 56, 1)

def scene_myth(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    cx.save(); cx.rectangle(0, 106, W, H); cx.clip()
    ask_signs(cx, t, T["m1"][0], 860, 1100, 700)
    tp = S(T, "m1", 1); dp = drop(t, tp - .2); q = ap(t, S(T, "m1", 2), .4)
    if dp > 0: peanut(cx, BX, lerp(-150, BY - 78, dp), 250, 1, math.pi / 2, eyes=1, look=q)
    nuts(cx, BX, BY, 1, 1, drop(t, S(T, "m1", 1, "ореха") - .3), drop(t, S(T, "m1", 1, "лешника") - .3))
    bowl(cx, BX, BY, 480, ap(t, 0.15))
    put(cx, 850, 300, ap(t, S(T, "m1", 2)), lambda c, k: qmark(c, 0, 0, k), sc=2.0)
    cx.restore()

# ---------- m2 ----------
def _reveal(cx, t, T):
    from film import pod, bean
    header(cx, SUBJ, TITLE, "Мит или факт?")
    tm = S(T, "m2", 1); kb = 1 - ap(t, tm + .15, .5); f = ease(max(0, min(1, (t - tm) / .8)))
    # фъстъкът изскача от купата и ляга на своето място сред бобовите
    px, py = lerp(BX, 175, f), lerp(BY - 78, 320, f) - 110 * math.sin(math.pi * f)
    op = ap(t, S(T, "m2", 2, "бобово")); 
    if f < 1 or op < 1: peanut(cx, px, py, lerp(250, 230, f), 1, lerp(math.pi / 2, -.1, f), eyes=1 - ap(t, tm + .1, .3))
    if kb > 0: cx.push_group(); nuts(cx, BX, BY, 1, 1, 1, 1); bowl(cx, BX, BY, 480, 1); cx.pop_group_to_source(); cx.paint_with_alpha(kb)
    if op > 0: peanut(cx, 175, 320, 230, 1, -.1, open_=op)
    text(cx, "фъстък", 175, 425, 28, INK, op, "c")
    k1, k2 = ap(t, S(T, "m2", 3, "фасула") - .1), ap(t, S(T, "m2", 3, "граха") - .1)
    put(cx, 440, 320, k1, lambda c, k: beanpod(c, 0, 0, 240, k)); text(cx, "фасул", 440, 425, 28, INK, k1, "c")
    put(cx, 705, 320, k2, lambda c, k: pod(c, 0, 0, 230, k)); text(cx, "грах", 705, 425, 28, INK, k2, "c")
    kf = ap(t, S(T, "m2", 2, "бобово") + .5)
    if kf > 0:
        x1 = lerp(300, 830, max(ap(t, S(T, "m2", 3) , .5), 0)); cx.set_source_rgba(*FAB, kf); cx.set_line_width(5); cx.set_line_cap(1); cx.set_line_join(1)
        cx.new_path(); cx.move_to(48, 222); cx.line_to(48, 206); cx.line_to(x1, 206); cx.line_to(x1, 222); cx.stroke(); text(cx, "Бобови", lerp(174, 439, (x1 - 300) / 530), 180, 44, FAB, kf, "c")
    # два семедела
    td = S(T, "m2", 4, "като"); ks = ap(t, td); sp = ap(t, S(T, "m2", 4, "двусемеделен"), 1.0)
    put(cx, 210, 555, ks, lambda c, k: bean(c, 0, 0, k, split=sp, coat=1 - sp, s=.62))
    text(cx, "2 семедела", 210, 688, 34, DGREEN, ap(t, S(T, "m2", 4, "двусемеделен") + .7), "c")
    # под земята
    ts = S(T, "m2", 5); soil_view(cx, 460, 452, 772, 246, ap(t, ts - .25), ap(t, ts + .15, 1.5), ap(t, ts + 1.3, 1.5))
    reveal_signs(cx, t, tm, False, 960, 1110, 285)

scene_reveal = with_question(scene_myth, _reveal, "m1", "m2", 3.11, 6.74, 2.15)
