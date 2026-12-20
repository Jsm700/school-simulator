# Филмче „Електричен ток“ (физика 7 кл., Клет, урок 1) — направено наново 20.12
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys, random, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
_s = importlib.util.spec_from_file_location("posl", os.path.join(HERE, "..", "7-fizika-posledovatelno", "film.py"))
posl = importlib.util.module_from_spec(_s); _s.loader.exec_module(posl)
cell, lamp, meter, wire, along = posl.cell, posl.lamp, posl.meter, posl.wire, posl.along
ENERGY_C, AMP = posl.ENERGY_C, posl.AMP

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Електричен ток"
at, W = make_sync(LINES)
PROT, ELEC, METAL = (0.85, 0.30, 0.25), (0.20, 0.45, 0.85), (0.80, 0.80, 0.84)

def charge(cx, x, y, r, sign, k):
    if k <= 0: return
    col = PROT if sign > 0 else ELEC
    cx.new_path(); cx.set_source_rgba(*col, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    ctext(cx, "+" if sign > 0 else "−", x, y + r * 0.45, r * 1.3, WHITE, k)

def atom(cx, x, y, s, k, t=0.0):
    if k <= 0: return
    for i in range(3):
        cx.save(); cx.translate(x, y); cx.rotate(i * math.pi / 3); cx.scale(1, 0.38)
        cx.new_path(); cx.set_source_rgba(*INK, 0.35 * k); cx.set_line_width(2 / 0.6); cx.arc(0, 0, s, 0, 2 * math.pi); cx.restore(); cx.stroke()
    for dx, dy, sg in ((-0.08, -0.06, 1), (0.08, 0.05, 1), (0.06, -0.09, 0), (-0.06, 0.08, 0)):
        cx.new_path(); cx.set_source_rgba(*(PROT if sg else (0.6, 0.6, 0.6)), k); cx.arc(x + dx * s, y + dy * s, 0.12 * s, 0, 2 * math.pi); cx.fill()
    for i in range(3):
        a = t * (1.5 + i * 0.3) + i * 2.1; rot = i * math.pi / 3
        ex, ey = s * math.cos(a), 0.38 * s * math.sin(a)
        charge(cx, x + ex * math.cos(rot) - ey * math.sin(rot), y + ex * math.sin(rot) + ey * math.cos(rot), 0.11 * s, -1, k)

def switch(cx, x, y, k, closed=1.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*INK, k); cx.arc(x - 40, y, 6, 0, 2 * math.pi); cx.fill(); cx.arc(x + 40, y, 6, 0, 2 * math.pi); cx.fill()
    a = (1 - closed) * 0.6
    cx.set_line_width(5); cx.move_to(x - 40, y); cx.line_to(x - 40 + 80 * math.cos(a), y - 80 * math.sin(a)); cx.stroke()

# верига: батерия долу, лампа горе вдясно, ключ горе вляво
X0, X1, Y0, Y1 = 300, 980, 250, 520
BX = 640
LOOP_E = [(BX - 65, Y1), (X0, Y1), (X0, Y0), (X1, Y0), (X1, Y1), (BX + 65, Y1)]   # електроните: от − към +

def circuit(cx, t, k, closed=1.0, flow=0.0, glow=0.0, conv=0.0):
    if k <= 0: return
    wire(cx, [(BX + 65, Y1), (X1, Y1), (X1, Y0), (760, Y0)], k); wire(cx, [(700, Y0), (520, Y0)], k); wire(cx, [(440, Y0), (X0, Y0), (X0, Y1), (BX - 65, Y1)], k)
    cell(cx, BX, Y1, k, 130, 48, "")
    lamp(cx, 730, Y0, k, glow); switch(cx, 480, Y0, k, closed)
    text(cx, "ключ", 480, Y0 + 50, 20, MUTED, k, "c"); text(cx, "лампа", 730, Y0 + 62, 20, MUTED, k, "c")
    if flow > 0:
        L = 2 * (X1 - X0) + 2 * (Y1 - Y0) - 130
        for i in range(16):
            x, y = along(LOOP_E, (t * 110 + i * L / 16) % L)
            cx.new_path(); cx.set_source_rgba(*ELEC, flow); cx.arc(x, y, 7, 0, 2 * math.pi); cx.fill()
    if conv > 0:
        arrow(cx, X1 + 30, Y1 - 60, X1 + 30, Y0 + 70, conv, (0.85, 0.60, 0.0), 5)
        text(cx, "+ → −", X1 + 40, (Y0 + Y1) / 2, 24, (0.75, 0.55, 0.0), conv)

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    k1 = ap(t, W(T, "a0", "лампата"))
    lamp(cx, 380, 300, k1, ap(t, W(T, "a0", "светва"), 0.4)); ctext(cx, "светва веднага", 380, 400, 24, INK, k1)
    k2 = ap(t, W(T, "a0", "телефона"))
    if k2 > 0:
        cx.set_source_rgba(*INK, k2); rrect(cx, 860, 210, 100, 180, 16); cx.fill()
        f = 0.3 + 0.7 * ap(t, W(T, "a0", "пълни"), 3.0)
        cx.set_source_rgba(*OK, k2); rrect(cx, 875, 225 + 150 * (1 - f), 70, 150 * f, 8); cx.fill()
        ctext(cx, "батерията се пълни", 910, 430, 24, INK, k2)
    ctext(cx, "електричният ток", 640, 500, 40, ELEC, ap(t, W(T, "a0", "електричният")))
    topics(cx, t, ["какво е", "колко е силен", "как се измерва"], 610, [ap(t, W(T, "a0", "какво е")), ap(t, W(T, "a0", "силен")), ap(t, W(T, "a0", "измерва"))], INK, 28)

def scene_charges(cx, t, T):
    header(cx, SUBJ, TITLE, "Електрични заряди")
    if t < T["b2"][0] - 0.2:
        atom(cx, 380, 400, 190, ap(t, W(T, "b1", "атоми")), t)
        kp = ap(t, W(T, "b1", "протоните")); ke = ap(t, W(T, "b1", "електроните"))
        charge(cx, 800, 300, 34, 1, kp); text(cx, "протон: положителен", 850, 312, 28, PROT, kp)
        charge(cx, 800, 400, 34, -1, ke); text(cx, "електрон: отрицателен", 850, 412, 28, ELEC, ke)
        text(cx, "зарядите — равни по големина", 760, 510, 26, INK, ap(t, W(T, "b1", "равни")))
        return
    k1 = ap(t, W(T, "b2", "едноименните")); k2 = ap(t, W(T, "b2", "разноименните"))
    sp = 40 * ap(t, W(T, "b2", "отблъскват"), 1.0); at_ = 40 * ap(t, W(T, "b2", "привличат"), 1.0)
    card(cx, 100, 170, 520, 420, INK, k1, 0.04); card(cx, 660, 170, 520, 420, INK, k2, 0.04)
    charge(cx, 300 - sp, 330, 36, 1, k1); charge(cx, 420 + sp, 330, 36, 1, k1)
    charge(cx, 300 - sp, 450, 36, -1, k1); charge(cx, 420 + sp, 450, 36, -1, k1)
    arrow(cx, 280 - sp, 390, 200 - sp, 390, k1 * (sp / 40), INK, 3); arrow(cx, 440 + sp, 390, 520 + sp, 390, k1 * (sp / 40), INK, 3)
    ctext(cx, "отблъскват се", 360, 550, 28, BAD, ap(t, W(T, "b2", "отблъскват")))
    charge(cx, 840 + at_, 390, 36, 1, k2); charge(cx, 1000 - at_, 390, 36, -1, k2)
    ctext(cx, "привличат се", 920, 550, 28, OK, ap(t, W(T, "b2", "привличат")))

def lattice(cx, t, k, directed=0.0):
    if k <= 0: return
    cx.save(); cx.rectangle(140, 230, 1000, 260); cx.clip()
    cx.set_source_rgba(*METAL, 0.5 * k); cx.rectangle(140, 230, 1000, 260); cx.fill()
    for i in range(12):
        for j in range(4):
            cx.new_path(); cx.set_source_rgba(0.55, 0.55, 0.62, k); cx.arc(190 + i * 82, 265 + j * 63, 16, 0, 2 * math.pi); cx.fill()
    rnd = random.Random(5)
    for n in range(30):
        x0, y0 = 150 + rnd.random() * 980, 240 + rnd.random() * 240; a = rnd.random() * 6.28; sp = 40 + rnd.random() * 30
        xr = x0 + sp * math.sin(t * 2.3 + a) * 1.2; yr = y0 + sp * 0.5 * math.cos(t * 1.9 + a * 1.3)
        xd = 150 + ((x0 + t * 120) % 980)
        x = lerp(xr, xd, directed); y = lerp(yr, y0, directed)
        charge(cx, x, y, 9, -1, k)
    cx.restore()

def scene_current(cx, t, T):
    header(cx, SUBJ, TITLE, "Какво е електричен ток")
    if t < T["c2"][0] - 0.2:
        lattice(cx, t, ap(t, T["c1"][0]), 0)
        ctext(cx, "хаотично, във всички посоки", 640, 560, 30, INK, ap(t, W(T, "c1", "хаотично")))
        ctext(cx, "ток още няма", 640, 620, 30, BAD, ap(t, W(T, "c1", "ток още")))
        return
    if t < T["c3"][0] - 0.2:
        kc = ap(t, W(T, "c2", "затваряме"))
        circuit(cx, t, ap(t, T["c2"][0]), 1, ap(t, W(T, "c2", "тръгват")), 0.8 * ap(t, W(T, "c2", "тръгват")))
        text(cx, "от − към +", 640, 600, 28, ELEC, ap(t, W(T, "c2", "отрицателния")), "c")
        defbox(cx, "Електричен ток — насочено движение на електроните.", 620, ap(t, W(T, "c2", "насоченото")), ELEC, 28)
        return
    if t < T["c4"][0] - 0.2:
        op = ap(t, W(T, "c3", "отворим"), 0.6)
        circuit(cx, t, 1, 1 - op, 1 - op, 0.8 * (1 - op))
        ctext(cx, "веригата е прекъсната — токът спира", 640, 610, 28, BAD, ap(t, W(T, "c3", "прекъсва")))
        ctext(cx, "ток тече само в затворена верига", 640, 665, 28, OK, ap(t, W(T, "c3", "само")))
        return
    circuit(cx, t, 1, 1, 0.5, 0.8, ap(t, W(T, "c4", "обратно")))
    ctext(cx, "по договореност в схемите: от + към −", 640, 620, 28, (0.75, 0.55, 0.0), ap(t, W(T, "c4", "договореност")))

def wire_xs(cx, t, k, ks, y=360, counting=0.0, t0=0.0):
    cx.set_source_rgba(*METAL, k); rrect(cx, 140, y - 60, 1000, 120, 60); cx.fill()
    if ks > 0:
        cx.save(); cx.translate(640, y); cx.scale(0.35, 1); cx.new_path(); cx.arc(0, 0, 60, 0, 2 * math.pi); cx.restore()
        cx.set_source_rgba(*ACCENT, 0.5 * ks); cx.fill_preserve(); cx.set_source_rgba(*ACCENT, ks); cx.set_line_width(3); cx.stroke()
        text(cx, "напречно сечение", 640, y - 90, 24, ACCENT, ks, "c")
    for i in range(14):
        x = 150 + ((i * 70 + t * 140) % 980); yy = y - 20 + (i % 3) * 20
        charge(cx, x, yy, 10, -1, k)
    if counting > 0:
        cnt = int(max(0, (t - t0)) * 2.3)
        text(cx, f"за 1 секунда: {cnt}…", 640, y + 110, 30, INK, counting, "c")

def scene_strength(cx, t, T):
    header(cx, SUBJ, TITLE, "Колко силен е токът")
    if t < T["d2"][0] - 0.2:
        wire_xs(cx, t, ap(t, T["d1"][0]), ap(t, W(T, "d1", "сечение")), 360, ap(t, W(T, "d1", "броим")), W(T, "d1", "броим"))
        return
    # тръбата остава горе, определението и формулата се появяват под нея
    m = ap(t, T["d2"][0], 0.8)
    wire_xs(cx, t, 1, 1, lerp(360, 250, m))
    defbox(cx, "Токът е равен на заряда, преминал през напречното сечение за една секунда.", 360, ap(t, W(T, "d2", "запиши")), ELEC, 26)
    kf = ap(t, W(T, "d2", "главна"))
    eq(cx, [("I", {"a": kf}), ("=", {"a": kf}), ("§q|t", {"a": ap(t, W(T, "d2", "ку"))})], 640, 560, 80, t)
    text(cx, "I — ток    q — заряд    t — време", 640, 690, 26, MUTED, ap(t, W(T, "d2", "делено")), "c")

def scene_units(cx, t, T):
    header(cx, SUBJ, TITLE, "Единици")
    if t < T["e3"][0] - 0.2:
        kq = ap(t, W(T, "e1", "кулони")); ka = ap(t, W(T, "e1", "ампери"))
        card(cx, 140, 170, 460, 200, INK, kq, 0.05); text(cx, "заряд q", 370, 220, 26, MUTED, kq, "c"); text(cx, "кулон, C", 370, 280, 40, INK, kq, "c"); text(cx, "Шарл Кулон", 370, 335, 22, MUTED, ap(t, W(T, "e1", "шарл")), "c")
        card(cx, 680, 170, 460, 200, AMP, ka, 0.05); text(cx, "ток I", 910, 220, 26, MUTED, ka, "c"); text(cx, "ампер, A", 910, 280, 40, AMP, ka, "c"); text(cx, "Андре Ампер", 910, 335, 22, MUTED, ap(t, W(T, "e1", "андре")), "c")
        k2 = ap(t, T["e2"][0])
        if k2 > 0:
            eq(cx, [("1 A", {"a": k2}), ("=", {"a": k2}), ("§1 C|1 s", {"a": ap(t, W(T, "e2", "заряд"))})], 640, 520, 56, t)
        return
    k = ap(t, T["e3"][0])
    text(cx, "Пример", 140, 180, 30, ACCENT, k)
    text(cx, "t = 10 s", 300, 260, 36, INK, ap(t, W(T, "e3", "десет")), "c"); text(cx, "q = 5 C", 300, 320, 36, INK, ap(t, W(T, "e3", "пет")), "c")
    lamp(cx, 300, 450, k, 0.7)
    kr = ap(t, W(T, "e3", "токът"))
    if kr > 0:
        x0, tw, _ = eq(cx, [("I", {"a": kr}), ("=", {"a": kr}), ("§5 C|10 s", {"a": kr, "blink": W(T, "e3", "делено")})], 720, 330, 56, t)
        text(cx, "= 0,5 A", x0 + tw + 16, 350, 46, AMP, ap(t, W(T, "e3", "половин")))

def scene_ammeter(cx, t, T):
    header(cx, SUBJ, TITLE, "Амперметър")
    k = ap(t, T["f1"][0])
    wire(cx, [(BX + 65, Y1), (X1, Y1), (X1, Y0), (760, Y0)], k); wire(cx, [(700, Y0), (506, Y0)], k); wire(cx, [(454, Y0), (X0, Y0), (X0, Y1), (BX - 65, Y1)], k)
    cell(cx, BX, Y1, k, 130, 48, ""); lamp(cx, 730, Y0, k, 0.8)
    km = ap(t, W(T, "f1", "амперметър"))
    meter(cx, 480, Y0, km, "A", "0,5 A" if t > W(T, "f1", "целият") else "", AMP, 26, Y0 - 80)
    ctext(cx, "последователно — целият ток минава през него", 640, 610, 26, AMP, ap(t, W(T, "f1", "последователно")))
    kb = ap(t, W(T, "f1", "буксата"))
    if kb > 0: text(cx, "+", 520, Y0 - 12, 26, BAD, kb); arrow(cx, 560, Y0 - 40, 520, Y0 - 20, kb, BAD, 3); text(cx, "буксата + към + на батерията", 570, Y0 - 40, 20, BAD, kb)

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, T["i1"][0]); kw = ap(t, T["i2"][0])
    text(cx, "Някой е свързал амперметъра успоредно на лампата:", 140, 175, 26, MUTED, k)
    wire(cx, [(BX + 65, Y1), (X1, Y1), (X1, Y0), (760, Y0)], k); wire(cx, [(700, Y0), (X0, Y0), (X0, Y1), (BX - 65, Y1)], k)
    cell(cx, BX, Y1, k, 130, 48, ""); lamp(cx, 730, Y0, k, 0.8 * (1 - ap(t, W(T, "i2", "почти"), 0.8)))
    wire(cx, [(650, Y0), (650, Y0 + 110), (704, Y0 + 110)], k); wire(cx, [(756, Y0 + 110), (810, Y0 + 110), (810, Y0)], k)
    meter(cx, 730, Y0 + 110, k, "A", "", AMP)
    if kw > 0:
        ctext(cx, "Грешно!", 640, 640, 50, BAD, kw)
        kk = ap(t, W(T, "i2", "почти"))
        if kk > 0: arrow(cx, 660, Y0 + 150, 800, Y0 + 150, kk, BAD, 6); text(cx, "почти целият ток — през уреда", 730, Y0 + 190, 22, BAD, kk, "c")
        text(cx, "само последователно!", 1000, 420, 26, OK, ap(t, W(T, "i2", "само")), "c")

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    text(cx, "t = 2 s", 400, 280, 44, INK, ap(t, W(T, "s1", "две")), "c"); text(cx, "q = 4 C", 400, 360, 44, INK, ap(t, W(T, "s1", "четири")), "c")
    text(cx, "I = ?", 800, 320, 50, AMP, ap(t, W(T, "s1", "колко")), "c")
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1170, 620)
    ka = ap(t, T["s2"][0])
    if ka > 0:
        x0, tw, _ = eq(cx, [("I", {"a": ka}), ("=", {"a": ka}), ("§4 C|2 s", {"a": ka})], 560, 520, 50, t)
        text(cx, "= 2 A", x0 + tw + 14, 538, 44, AMP, ap(t, W(T, "s2", "два")))

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Ток", "насочено движение на електрони", ELEC, "насочено"), ("Условие", "затворена верига", OK, "затворена"),
                          ("Формула", "I = q / t, в ампери (A)", AMP, "равен"), ("Измерване", "амперметър — последователно", INK, "измерва")])

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_charges), (["c1", "c2", "c3", "c4"], scene_current), (["d1", "d2"], scene_strength),
          (["e1", "e2", "e3"], scene_units), (["f1"], scene_ammeter), (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
