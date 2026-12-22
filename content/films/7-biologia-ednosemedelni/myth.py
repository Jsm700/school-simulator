# „Мит или факт?“ за „Едносемеделни“ — mf1 (кукичка след увода), mf2 (разкритие преди обобщението). Бамбукът е трева.
# (m1/m2 в този филм са репликите на „Типична грешка“, затова тук са mf1/mf2; звукът е films-audio/7-biologia-ednosemedelni/myth/m1, m2)
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, ".."))
from engine import *
from myth_common import with_question, shift, seg_sync, ask_signs, reveal_signs, qmark, put, ap, circ
from light import tag, pop

SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Многообразие на едносемеделните растения"
SEG = {
 "mf1": [(0.0, 1.35, "Мит или факт?"), (2.03, 3.16, "Бамбукът е дърво."), (3.89, 6.7, "Запомни какво мислиш, в края ще разберем.")],
 "mf2": [(0.0, 2.06, "А сега: мит или факт?"), (2.86, 3.34, "Мит!"), (3.73, 10.01, "Бамбукът е трева, роднина на житото и царевицата, и като тях е едносемеделно растение."),
         (10.57, 14.2, "И е рекордьор: някои видове растат с почти метър на ден.")]}
OFF = 1.45      # в края звучи m2_q.wav: въпросът се повтаря преди отговора
SEG["mf2"] = shift(SEG["mf2"], OFF, 1); S = seg_sync(SEG)
CULM, CULMD, LEAFC = (0.55, 0.73, 0.28), (0.33, 0.52, 0.14), (0.36, 0.62, 0.20)
BARK, CROWN = (0.50, 0.34, 0.20), (0.32, 0.58, 0.30)
FUR, BLK = (0.99, 0.98, 0.95), (0.16, 0.17, 0.20)

def ground(cx, y, k):
    cx.new_path(); cx.rectangle(0, y, W, H - y); cx.set_source_rgba(0.79, 0.87, 0.63, k); cx.fill()
    cx.set_source_rgba(*LEAFC, k); cx.set_line_width(3); cx.set_line_cap(1)
    for i in range(130): x = i * 10 + (i * 37 % 7); cx.new_path(); cx.move_to(x, y + 1); cx.line_to(x + (i * 13 % 9) - 4, y - 7 - i * 29 % 11); cx.stroke()

def oak(cx, x, y, h, k):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(h / 400, h / 400); cx.push_group()
    cx.new_path(); cx.move_to(-46, 0); cx.curve_to(-26, -30, -28, -110, -30, -180); cx.line_to(-92, -246); cx.line_to(-78, -258); cx.line_to(-8, -206); cx.line_to(70, -262); cx.line_to(84, -248); cx.line_to(30, -178)
    cx.curve_to(28, -110, 26, -30, 46, 0); cx.close_path(); cx.set_source_rgb(*BARK); cx.fill_preserve(); cx.set_source_rgb(*mix(BARK, INK, .5)); cx.set_line_width(3); cx.stroke()
    for dx in (-12, 2, 15): cx.new_path(); cx.move_to(dx, -20); cx.curve_to(dx - 5, -70, dx + 5, -110, dx, -165); cx.stroke()
    B = ((-100, -270, 62), (100, -270, 62), (-58, -330, 66), (58, -330, 66), (0, -300, 74), (0, -350, 56))
    for dx, dy, r in B: circ(cx, dx, dy, r + 3, mix(CROWN, INK, .45), 1)
    for dx, dy, r in B: circ(cx, dx, dy, r, CROWN, 1)
    for dx, dy, r in B[:4]: circ(cx, dx - r * .25, dy - r * .3, r * .4, mix(CROWN, (1, 1, 1), .18), 1)
    cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

def blade(cx, x, y, L, a, k):
    """тесен заострен лист"""
    cx.save(); cx.translate(x, y); cx.rotate(a); cx.new_path(); cx.move_to(0, 0); cx.curve_to(L * .3, -L * .13, L * .7, -L * .09, L, 0); cx.curve_to(L * .7, L * .06, L * .3, L * .1, 0, 0); cx.close_path()
    cx.set_source_rgba(*LEAFC, k); cx.fill_preserve(); cx.set_source_rgba(*CULMD, k); cx.set_line_width(1.5); cx.stroke(); cx.restore()

def culm(cx, x, y, h, w, k, node=62, leaves=True, tip=False):
    """бамбуково стъбло с възли; расте от земята, h = височината сега"""
    if k <= 0 or h < 4: return
    if tip: cx.new_path(); cx.move_to(x - w / 2, y - h + 14); cx.curve_to(x - w * .4, y - h - 8, x, y - h - 20, x + 2, y - h - 26); cx.curve_to(x + 4, y - h - 14, x + w * .5, y - h, x + w / 2, y - h + 14); cx.close_path(); cx.set_source_rgba(*mix(CULM, (.55, .40, .2), .4), k); cx.fill_preserve(); cx.set_source_rgba(*CULMD, k); cx.set_line_width(2); cx.stroke()
    cx.new_path(); cx.rectangle(x - w / 2, y - h, w, h); cx.set_source_rgba(*CULM, k); cx.fill_preserve(); cx.set_source_rgba(*CULMD, k); cx.set_line_width(2); cx.stroke()
    cx.new_path(); cx.rectangle(x - w * .28, y - h + 3, w * .18, h - 3); cx.set_source_rgba(1, 1, 1, .35 * k); cx.fill()
    i = 1
    while i * node < h - 6:
        yy = y - i * node; cx.new_path(); rrect(cx, x - w / 2 - 3, yy - 4, w + 6, 8, 4); cx.set_source_rgba(*CULMD, k); cx.fill()
        if leaves and i >= 2:
            sg = 1 if i % 2 else -1
            for da in (-.55, -.1, .35): blade(cx, x + sg * w / 2, yy, 62, da if sg > 0 else math.pi - da, k)
        i += 1

def grove(cx, x, y, h, k, grow=1.0):
    if k <= 0: return
    for dx, f, w in ((-52, .88, 17), (50, .94, 17), (0, 1, 22)): culm(cx, x + dx, y, h * f * grow, w, k, node=h / 6.4)

def panda(cx, x, y, s, k, look=0.0, mouth=0.0):
    """седнала панда; look −1..1 накъде гледа"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.push_group()
    def e(px, py, rx, ry, col, rot=0, out=True):
        cx.save(); cx.translate(px, py); cx.rotate(rot); cx.scale(rx, ry); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgb(*col)
        if out: cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(2.5); cx.stroke()
        else: cx.fill()
    e(0, -62, 56, 60, FUR)
    cx.save(); cx.new_path(); cx.save(); cx.translate(0, -62); cx.scale(55, 59); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.clip(); cx.rectangle(-70, -130, 140, 38); cx.set_source_rgb(*BLK); cx.fill(); cx.restore()
    for sg in (-1, 1): e(sg * 50, -72, 16, 36, BLK, sg * -.45); e(sg * 42, -14, 27, 17, BLK, sg * .15); e(sg * 50, -14, 10, 9, (.75, .72, .70), 0, False)
    hx = 9 * look
    for sg in (-1, 1): e(sg * 40 + hx * .4, -188, 18, 18, BLK)
    e(hx * .5, -148, 58, 49, FUR)
    for sg in (-1, 1):
        e(sg * 23 + hx, -152, 14, 18, BLK, sg * .5, False); e(sg * 21 + hx, -153, 7, 7.5, (1, 1, 1), 0, False); e(sg * 21 + hx + 3.4 * look, -153 - 1.5 * mouth, 4, 4.4, INK, 0, False)
    e(hx * 1.2, -131, 9, 6, BLK, 0, False)
    if mouth > .05: e(hx * 1.2, -114, 8 + 2 * mouth, 3 + 9 * mouth, (.72, .25, .25))
    else:
        cx.set_source_rgb(*INK); cx.set_line_width(3); cx.set_line_cap(1)
        for sg in (-1, 1): cx.new_path(); cx.move_to(hx * 1.2, -124); cx.curve_to(hx * 1.2 + sg * 2, -115, hx * 1.2 + sg * 11, -115, hx * 1.2 + sg * 13, -120); cx.stroke()
    cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

def clock24(cx, x, y, r, k, f):
    """часовник, който прави едно денонощие (два оборота на малката стрелка)"""
    if k <= 0: return
    circ(cx, x, y, r, (1, 1, 1), k, INK, 4)
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.set_line_cap(1)
    for i in range(12): a = i * math.pi / 6; cx.new_path(); cx.move_to(x + r * .82 * math.cos(a), y + r * .82 * math.sin(a)); cx.line_to(x + r * .92 * math.cos(a), y + r * .92 * math.sin(a)); cx.stroke()
    a = -math.pi / 2 + f * 4 * math.pi; cx.set_line_width(6); cx.new_path(); cx.move_to(x, y); cx.line_to(x + r * .55 * math.cos(a), y + r * .55 * math.sin(a)); cx.stroke()
    cx.set_source_rgba(*ACCENT, k); cx.set_line_width(4); cx.new_path(); cx.move_to(x, y); cx.line_to(x, y - r * .72); cx.stroke(); circ(cx, x, y, 5, INK, k)

def ruler(cx, x, y, h, k):
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - 13, y - h, 26, h); cx.set_source_rgba(1, .93, .70, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2.5); cx.stroke()
    for i in range(1, 10): yy = y - h * i / 10; cx.new_path(); cx.move_to(x + 13, yy); cx.line_to(x + (-3 if i == 5 else 3), yy); cx.stroke()
    text(cx, "1 m", x - 22, y - h + 14, 26, INK, k, "r"); text(cx, "0", x - 22, y - 2, 24, INK, k, "r")

# ---------- mf1 ----------
def scene_myth(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    t0 = T["mf1"][0]; tb = S(T, "mf1", 1); td = S(T, "mf1", 1, "дърво"); GY = 630
    ground(cx, GY, ap(t, 0.1))
    panda(cx, 445, GY + 12, 1.0, ap(t, 0.2), lerp(ap(t, tb + 0.15, 0.3), -1, ap(t, td + 0.15, 0.3)) * (1 - ap(t, S(T, "mf1", 2), 0.3)))
    grove(cx, 665, GY + 4, 470, 1, ease(max(0, min(1, (t - tb + 0.35) / 0.7))))
    put(cx, 205, GY + 4, ap(t, td - 0.1), lambda c, k: oak(c, 0, 0, 430, k))
    ask_signs(cx, t, t0, 890, 1130, 690)
    put(cx, 1010, 300, ap(t, S(T, "mf1", 2)), lambda c, k: qmark(c, 0, 0, k), sc=2.0)

# ---------- mf2 ----------
def _reveal(cx, t, T):
    from film import ear, corn_plant, corn, leafvein, DWHEAT
    header(cx, SUBJ, TITLE, "Мит или факт?")
    GY = 600; tm = S(T, "mf2", 1); ground(cx, GY, 1)
    grove(cx, 130, GY + 4, 370, 1)
    ko = 1 - ap(t, tm + 0.1, 0.6); oak(cx, 420, GY + 4, 400, ko)
    tw, tc = S(T, "mf2", 2, "житото"), S(T, "mf2", 2, "царевицата")
    put(cx, 300, GY, ap(t, tw - 0.1), lambda c, k: ear(c, 0, -232, 1.45, k))
    put(cx, 455, GY, ap(t, tc - 0.1), lambda c, k: corn_plant(c, 0, -198, 0.9, k))
    kb = ap(t, tc + 0.45)
    if kb > 0:
        cx.set_source_rgba(*DWHEAT, kb); cx.set_line_width(5); cx.set_line_cap(1); cx.set_line_join(1)
        cx.new_path(); cx.move_to(45, 212); cx.line_to(45, 196); cx.line_to(550, 196); cx.line_to(550, 212); cx.stroke()
        text(cx, "Житни", 298, 174, 42, DWHEAT, kb, "c")
    te = S(T, "mf2", 2, "едносемеделно")
    def lf(c, k): c.scale(.95, .95); leafvein(c, 0, 0, k, "par")
    put(cx, 660, 320, ap(t, te - 0.1), lf); put(cx, 660, 500, ap(t, te + 0.35), lambda c, k: corn(c, 0, 0, k, s=0.42))
    tag(cx, "1 семедел", 660, 590, ap(t, te + 0.35), LEAFC, 28)
    # метър за един ден
    tr = S(T, "mf2", 3); tg = S(T, "mf2", 3, "растат"); te2 = T["mf2"][0] + 13.9 + OFF; f = ease(max(0, min(1, (t - tg) / (te2 - tg))))
    kr = ap(t, tr); ruler(cx, 850, GY, 270, kr); culm(cx, 905, GY, lerp(24, 243, f), 30, kr, node=58, leaves=False, tip=True)
    clock24(cx, 1010, 400, 48, ap(t, tr + 0.5), f)
    panda(cx, 1155, GY + 14, 1.05, ap(t, 0.1), -0.9 * ap(t, tr, 0.3), ap(t, tg + 0.5, 0.5))
    put(cx, 1000, 672, ap(t, S(T, "mf2", 3, "метър") - 0.1), lambda c, k: tag(c, "≈ 90 cm за 1 ден", 0, 0, k, ACCENT, 40))
    reveal_signs(cx, t, tm, False, 960, 1110, 285)

scene_reveal = with_question(scene_myth, _reveal, "mf1", "mf2", 2.5, 3.63, 2.03)
