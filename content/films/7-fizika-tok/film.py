# Филмче „Електричен ток“ (физика 7 кл., Клет, урок 1) — v4 по стандарта ТЕМПО: натрупване, по едно движение, паузи между сцените, минимум текст
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from tok import *
from seg_common import make_W
from myth_common import with_question
from lines import LINES

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Електричен ток"
# Говорните отрязъци на репликите, сменени в audio_v5 (в m2 твърдението 2.92–8.53 е пропуснато нарочно — него го показва with_question)
SEG = {
 "m1": [(0.0, 1.58, "Мит или факт?"), (2.12, 3.59, "Щом натиснеш ключа,"), (4.01, 7.73, "електроните в жицата политат със скоростта на светлината."), (8.50, 9.89, "Запомни какво мислиш,"), (10.38, 11.47, "в края ще разберем.")],
 "e1": [(0.07, 1.75, "Зарядът се мери в кулони,"), (2.00, 3.36, "в чест на Шарл Кулон."), (3.85, 5.82, "Токът се мери в ампери,"), (6.27, 7.96, "в чест на Андре Ампер.")],
 "e2": [(0.0, 1.77, "Един ампер е ток, при"), (2.04, 6.96, "който за една секунда през сечението минава заряд един кулон.")],
 "e3": [(0.0, 0.37, "Пример."), (1.04, 4.46, "За десет секунди през лампата минават пет кулона."), (5.04, 7.12, "Токът е пет, делено на десет:"), (7.58, 8.78, "половин ампер.")],
 "f1": [(0.09, 2.59, "Токът се измерва с амперметър."), (3.12, 4.79, "Той се свързва последователно,"), (5.02, 5.96, "един след друг"),
        (6.16, 9.85, "с лампата и батерията, така че целият ток да минава през него."), (10.41, 13.47, "Буксата плюс се свързва към положителния полюс.")],
 "i1": [(0.0, 3.86, "Някой е свързал амперметъра успоредно на лампата,"), (4.12, 5.01, "встрани от нея.")],
 "i2": [(0.07, 0.54, "Грешно!"), (1.00, 1.89, "Амперметърът"), (2.15, 4.22, "има много малко съпротивление."), (4.65, 6.70, "Почти целият ток минава през него,"), (6.99, 7.83, "а не през лампата,"),
        (8.10, 9.47, "и уредът може да се повреди."), (10.28, 13.62, "Амперметърът се свързва само последователно.")],
 "s2": [(0.0, 0.67, "Четири,"), (0.87, 1.78, "делено на две:"), (2.36, 3.39, "два ампера.")],
 "m2": [(0.0, 2.50, "А сега: мит или факт?"), (9.20, 9.62, "Мит!"), (10.28, 12.36, "Електроните в проводника"), (12.73, 13.20, "пълзят"), (13.42, 14.91, "по-бавно от охлюв,"), (15.45, 17.19, "под един милиметър в секунда."),
        (17.86, 19.61, "Но жицата е пълна с тях."), (20.18, 21.50, "Когато натиснеш ключа,"), (21.81, 25.35, "всички тръгват едновременно и лампата светва веднага."), (26.28, 27.87, "Бързо пътува тласъкът,"), (28.27, 29.58, "а не самите електрони.")],
 "x1": [(0.07, 0.75, "Да повторим."), (1.33, 5.92, "Електричният ток е насочено движение на електрони в затворена верига."), (6.25, 9.30, "Токът е равен на заряда, разделен на времето."), (9.73, 11.70, "Токът се мери в ампери."),
        (12.16, 13.33, "Измерва се с"), (13.59, 14.44, "амперметър,"), (14.90, 16.66, "свързан последователно."), (17.27, 18.08, "Сега е твой ред!")]}
at = make_sync(LINES)[0]; W = make_W(LINES, SEG)

# ---------- 0. Увертюра ----------
SW_PATH = [(170, 338), (170, 140), (360, 140), (360, 178)]            # от ключа до крушката на тавана
PH_PATH = [(1140, 440), (1140, 500), (920, 500), (920, 452)]           # от контакта до телефона

def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    k1 = ap(t, W(T, "a0", "натискаш"))
    press = ap(t, W(T, "a0", "натискаш") + 0.4, 0.3)
    wire(cx, SW_PATH, k1, MUTED, 4)
    wall_switch(cx, 170, 400, k1, press)
    finger(cx, 170, 382 - 40 * (1 - press) - 60 * ap(t, W(T, "a0", "светва") + 0.3, 0.5), k1 * (1 - ap(t, W(T, "a0", "светва") + 0.3, 0.5)))
    put(cx, 360, 280, ap(t, W(T, "a0", "лампата")), lambda c, k: bulb(c, 0, 0, k, ap(t, W(T, "a0", "светва"), 0.3), 1.1, True))
    k2 = ap(t, W(T, "a0", "включваш"))
    wire(cx, PH_PATH, k2, MUTED, 4); socket(cx, 1140, 400, k2)
    put(cx, 920, 360, ap(t, W(T, "a0", "телефона")), lambda c, k: phone(c, 0, 0, k, 3 * max(0, t - W(T, "a0", "пълни")) / 10))
    ke = ap(t, W(T, "a0", "електричният"))
    clk = run(t, [(W(T, "a0", "електричният"), W(T, "a0", "какво е") - 0.6)], 120)
    flow(cx, SW_PATH, clk, ke, r=8, gap=55); flow(cx, PH_PATH, clk, ke, r=8, gap=55)
    put(cx, 640, 400, ke, lambda c, k: tag(c, "електричен ток", 0, 0, k, ELEC, 46))
    for i, (w, lab, fn) in enumerate((("какво е", "какво е", lambda c, k: qmark(c, 0, 0, k)), ("силен", "колко е силен", lambda c, k: gauge(c, 0, -6, k)),
                                      ("измерва", "как се измерва", lambda c, k: ammeter(c, 0, -10, k, 0.5, 0.5)))):
        kk = ap(t, W(T, "a0", w)); x = 380 + i * 260
        put(cx, x, 600, kk, fn); tag(cx, lab, x, 685, kk, INK, 24)

# ---------- Мит или факт ----------
def speed_lines(cx, x, y, k, n=3):
    for i in range(n):
        cx.set_source_rgba(*ELEC, 0.5 * k); cx.set_line_width(3); cx.set_line_cap(1)
        cx.new_path(); cx.move_to(x - 22 - i * 4, y - 8 + i * 8); cx.line_to(x - 70 - i * 12, y - 8 + i * 8); cx.stroke()

def scene_myth(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    sign(cx, 860, 690, ap(t, W(T, "m1", "мит") - 0.1), "МИТ", BAD)
    sign(cx, 1110, 690, ap(t, W(T, "m1", "факт")), "ФАКТ", OK)
    kw = ap(t, W(T, "m1", "натиснеш")); press = ap(t, W(T, "m1", "ключа"), 0.3)
    MP = [(170, 330), (170, 230), (680, 230), (680, 330)]
    wire(cx, MP, kw, MUTED, 5); wall_switch(cx, 170, 392, kw, press)
    put(cx, 680, 420, kw, lambda c, k: bulb(c, 0, 0, k, 0.9 * ap(t, W(T, "m1", "политат") + 0.5, 0.3)))
    tf = W(T, "m1", "политат"); ke = ap(t, W(T, "m1", "електроните"))
    f = ease(min(1, max(0, t - tf) / 0.7))
    for i in range(4):
        x = lerp(200, 640, f) - i * 46
        if ke > 0 and x > 175:
            charge(cx, x, 230, 11, -1, ke)
            if 0 < f < 1: speed_lines(cx, x, 230, ke)
    ks = ap(t, W(T, "m1", "светлината"))
    put(cx, 425, 160, ks, lambda c, k: tag(c, "300 000 km/s ?", 0, 0, k, ACCENT, 34))
    put(cx, 400, 560, ap(t, W(T, "m1", "запомни")), lambda c, k: qmark(c, 0, 0, k))

TB0, TB1, TBY, TBH = 230, 1000, 560, 70
def _reveal(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    tm = W(T, "m2", "мит", 2)
    km = ap(t, tm)
    sign(cx, 990, 330, 1, "МИТ", BAD, 0.75)
    cx.push_group(); sign(cx, 1180, 330, 1, "ФАКТ", OK, 0.75); cx.pop_group_to_source(); cx.paint_with_alpha(1 - 0.75 * km)
    tick(cx, 990, 128, 22, ap(t, tm + 0.1))
    # охлюв срещу електрон
    tsn = W(T, "m2", "пълзят"); kr = ap(t, tsn); ko = ap(t, W(T, "m2", "охлюв"))
    if kr > 0:
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(3); cx.new_path(); cx.move_to(90, 420); cx.line_to(800, 420); cx.stroke()
        for x in range(120, 800, 100): cx.new_path(); cx.move_to(x, 414); cx.line_to(x, 426); cx.stroke()
    go = run(t, [(W(T, "m2", "охлюв") + 0.3, W(T, "m2", "жицата") - 0.3)], 1.0)
    snail(cx, 170 + 70 * go, 300, kr, 1.25, go * 4)
    charge(cx, 170 + 12 * go, 395, 18, -1, ko)
    put(cx, 560, 395, ap(t, W(T, "m2", "милиметър")), lambda c, k: tag(c, "< 1 mm/s", 0, 0, k, ELEC, 34))
    # тръбата, пълна с електрони
    kt = ap(t, W(T, "m2", "жицата")); kf = ap(t, W(T, "m2", "пълна"), 1.2)
    tube(cx, TB0, TB1, TBY, TBH, kt)
    tp = W(T, "m2", "натиснеш"); tg = W(T, "m2", "едновременно")
    push = ease(min(1, max(0, t - tg) / 0.6)); D = 46
    plunger(cx, TB0 + 6 + D * push, TBY, TBH, ap(t, tp))
    n = int((TB1 - TB0 - 30) / D)
    for i in range(n + 1):
        x = TB0 + 30 + i * D + D * push
        kk = ap(t, W(T, "m2", "пълна") + i * 0.06, 0.3) if i < n else 0
        if i == n - 1: kk = ap(t, W(T, "m2", "пълна") + i * 0.06, 0.3)
        charge(cx, x, TBY, 17, -1, kk)
    if push > 0: charge(cx, TB1 + 34 * push, TBY - 40 * push, 17, -1, 1)
    kl = ap(t, W(T, "m2", "лампата"))
    put(cx, TB1 + 120, TBY - 20, ap(t, tp), lambda c, k: bulb(c, 0, 0, k, 0.95 * push))
    wire(cx, [(TB1, TBY), (TB1 + 120, TBY), (TB1 + 120, TBY + 74)], ap(t, tp), MUTED, 4)
    kp = ap(t, W(T, "m2", "тласъкът"), 0.3); fw = ease(min(1, max(0, t - W(T, "m2", "тласъкът")) / 0.5))
    if kp > 0:
        arrow(cx, TB0 + 10, TBY - TBH / 2 - 26, lerp(TB0 + 40, TB1 - 10, fw), TBY - TBH / 2 - 26, kp, CONV, 7)
        tag(cx, "тласъкът — бързо", 615, TBY - TBH / 2 - 70, ap(t, W(T, "m2", "тласъкът") + 0.4), CONV, 30)
    tag(cx, "електроните — бавно", 615, TBY + TBH / 2 + 46, ap(t, W(T, "m2", "самите")), ELEC, 30)

scene_reveal = with_question(scene_myth, _reveal, "m1", "m2", 2.92, 8.53, 2.12)

# ---------- 1. Заряди ----------
def scene_charges(cx, t, T):
    header(cx, SUBJ, TITLE, "Електрични заряди")
    ka = ap(t, W(T, "b1", "атоми"), 0.8)
    kp = ap(t, W(T, "b1", "протоните")); ke = ap(t, W(T, "b1", "електроните"))
    atom(cx, 330, 360, 175, ka, 2.5 * ease(ka) - 2.5, kp * (1 - ke), ke * (1 - ap(t, W(T, "b1", "зарядите"))))
    put(cx, 640, 250, kp, lambda c, k: charge(c, 0, 0, 34, 1, k)); tag(cx, "протон", 770, 262, kp, PROT, 30, False)
    put(cx, 640, 380, ke, lambda c, k: charge(c, 0, 0, 34, -1, k)); tag(cx, "електрон", 785, 392, ke, ELEC, 30, False)
    put(cx, 1080, 360, ap(t, W(T, "b1", "равни")), lambda c, k: scale_bal(c, 0, 0, k))
    # b2: двойки
    k1 = ap(t, W(T, "b2", "едноименните")); k3 = ap(t, W(T, "b2", "разноименните"))
    sp = 34 * ap(t, W(T, "b2", "отблъскват"), 0.8); cl = 30 * ap(t, W(T, "b2", "привличат"), 0.8)
    for cx0, sg in ((230, 1), (520, -1)):
        charge(cx, cx0 - 30 - sp, 610, 26, sg, k1); charge(cx, cx0 + 30 + sp, 610, 26, sg, k1)
        ka2 = k1 * ap(t, W(T, "b2", "отблъскват"))
        arrow(cx, cx0 - 60 - sp, 610, cx0 - 100 - sp, 610, ka2, BAD, 4); arrow(cx, cx0 + 60 + sp, 610, cx0 + 100 + sp, 610, ka2, BAD, 4)
    tag(cx, "отблъскват се", 375, 690, ap(t, W(T, "b2", "отблъскват")), BAD, 26)
    charge(cx, 900 - 60 + cl, 610, 26, 1, k3); charge(cx, 900 + 60 - cl, 610, 26, -1, k3)
    tag(cx, "привличат се", 900, 690, ap(t, W(T, "b2", "привличат")), OK, 26)

# ---------- 2. Какво е ток ----------
TX0, TX1, TY, TH = 200, 1080, 250, 100
BY = 600
E_PATH = [(560, BY), (150, BY), (150, TY), (1130, TY), (1130, BY), (724, BY)]    # електроните: от − към +
C_PATH = list(reversed(E_PATH))                                                   # посоката на тока: от + към −
def in_tube(x, y): return TX0 - 8 < x < TX1 + 8 and abs(y - TY) < 2
def in_parts(x, y): return in_tube(x, y) or (abs(x - 1130) < 2 and 356 < y < 496) or (abs(y - BY) < 2 and 296 < x < 384)

def circuit_tube(cx, t, kw, kb, closed, ce, drift, dirk, on, draw=1.0, ko=0.0, eclk=0.0):
    wire(cx, [(TX0, TY), (150, TY), (150, BY), (300, BY)], kw, INK, 5, draw); wire(cx, [(380, BY), (560, BY)], kw, INK, 5, draw)
    wire(cx, [(TX1, TY), (1130, TY), (1130, 360)], kw, INK, 5, draw); wire(cx, [(1130, 494), (1130, BY), (724, BY)], kw, INK, 5, draw)
    tube(cx, TX0, TX1, TY, TH, 1); lattice(cx, TX0, TX1, TY, TH, 1)
    free_e(cx, TX0, TX1, TY, TH, ce, eclk, drift, dirk)
    if kw > 0:
        knife(cx, 340, BY, kw, closed); bulb(cx, 1130, 400, kw, on)
        put(cx, 640, BY, kb, lambda c, k: battery(c, 0, 0, k))
    flow(cx, E_PATH, drift, kw * dirk, r=8, gap=62, skip=in_parts)

def scene_current(cx, t, T):
    header(cx, SUBJ, TITLE, "Какво е електричен ток")
    ce = ap(t, W(T, "c1", "електрони"))
    t_go = W(T, "c2", "тръгват"); t_open = W(T, "c3", "отворим"); t_close = T["c4"][0] - 0.3; t_freeze = W(T, "c4", "схемите")
    eclk = run(t, [(W(T, "c1", "електрони"), t_go), (t_open, T["c4"][0])], 1.0)
    drift = run(t, [(t_go, t_open), (t_close + 0.3, t_freeze)], 95)
    dirk = ap(t, t_go, 0.8) * (1 - ap(t, t_open, 0.8)) + ap(t, t_close + 0.3, 0.6)
    kw = ap(t, W(T, "c2", "свързваме")); draw = ap(t, W(T, "c2", "свързваме"), 1.4)
    closed = ap(t, W(T, "c2", "затваряме"), 0.5) * (1 - ap(t, t_open, 0.5)) + ap(t, t_close, 0.5)
    on = 0.9 * dirk
    circuit_tube(cx, t, kw, ap(t, W(T, "c2", "батерия")), closed, ce, drift, dirk, on, draw, eclk=eclk)
    # надписи над жицата
    tag(cx, "хаотично", 640, 170, ap(t, W(T, "c1", "хаотично")) * (1 - ap(t, t_go)), INK, 30)
    ka = ap(t, W(T, "c2", "отрицателния"))
    if ka > 0:
        text(cx, "−", 560, 182, 40, ELEC, ka, "c"); arrow(cx, 590, 168, 690, 168, ka, ELEC, 6); text(cx, "+", 720, 182, 40, PROT, ka, "c")
    # натрупване в средата на веригата
    kn = ap(t, W(T, "c1", "ток още")) * (1 - ap(t, t_go))
    cross(cx, 520, 400, 22, kn); tag(cx, "няма ток", 660, 412, kn, BAD, 32, False)
    put(cx, 640, 380, ap(t, W(T, "c2", "насоченото")), lambda c, k: tag(c, "насочено движение = ток", 0, 0, k, ELEC, 34))
    ks = ap(t, W(T, "c3", "само"))
    tick(cx, 430, 448, 16, ks); tag(cx, "затворена верига", 650, 462, ks, OK, 30, False)
    kp = ap(t, W(T, "c3", "прекъсва")) * (1 - ap(t, t_close))
    tag(cx, "прекъсната", 340, 530, kp, BAD, 24)
    ko = ap(t, W(T, "c4", "обратно"))
    if ko > 0:
        L = plen(C_PATH)
        for i in range(12):
            s = 60 + i * (L - 120) / 11; x, y = along(C_PATH, s)
            if in_parts(x, y): continue
            arrow_on(cx, C_PATH, s, ap(t, W(T, "c4", "обратно") + i * 0.08), CONV, 22)
        for i, x in enumerate((1000, 420)):
            arrow(cx, x, TY - TH / 2 - 22, x - 90, TY - TH / 2 - 22, ap(t, W(T, "c4", "обратно") + 0.4 + i * 0.3), CONV, 6)
    kc = ap(t, W(T, "c4", "договореност"))
    tag(cx, "в схемите: + → −", 640, 530, kc, CONV, 30, False)

# ---------- 3. Колко силен ----------
SX0, SX1, SY, SH = 140, 1140, 330, 120
def scene_strength(cx, t, T):
    header(cx, SUBJ, TITLE, "Колко силен е токът")
    k = ap(t, T["d1"][0] + 0.3)
    tb = W(T, "d1", "броим"); dur = 4.0
    drift = run(t, [(tb, tb + dur)], 125)
    tube(cx, SX0, SX1, SY, SH, k); lattice(cx, SX0, SX1, SY, SH, k)
    free_e(cx, SX0, SX1, SY, SH, k, 0.0, drift, 1.0, n=26, r=10, seed=11)
    kg = ap(t, W(T, "d1", "сечение"))
    gate(cx, 640, SY, SH, kg, 0.5 + 0.5 * math.sin(drift / 20) if drift > 0 else 0)
    tag(cx, "сечение", 640, SY + SH / 2 + 50, kg, ACCENT, 26)
    kb = ap(t, tb)
    n = int(drift * 26 / (SX1 - SX0 - 40))
    counter(cx, 640, 190, n, kb)
    put(cx, 1010, 180, kb, lambda c, kk: watch(c, 0, 0, kk, min(1, max(0, t - tb) / dur), ""))
    tag(cx, "1 s", 1090, 194, kb, INK, 28, False)
    # d2: формулата отдолу
    kI = ap(t, W(T, "d2", "равен")); kq = ap(t, W(T, "d2", "заряда")); kt = ap(t, W(T, "d2", "секунда"))
    put(cx, 820, 590, kq, lambda c, kk: bag(c, 0, 0, kk, "q", 0.8)); tag(cx, "заряд", 820, 690, kq, ELEC, 24, False)
    put(cx, 1020, 580, kt, lambda c, kk: watch(c, 0, 0, kk, 1.0, "")); tag(cx, "време", 1020, 690, kt, INK, 24, False)
    kd = ap(t, W(T, "d2", "делено")); ke = ap(t, W(T, "d2", "равно"))
    bl = blink(t, W(T, "d2", "главна"))
    text(cx, "I", 330, 620, 96, AMPC, kI); tag(cx, "ток", 330, 690, kI, AMPC, 24, False)
    text(cx, "=", 430, 612, 80, INK, ke, "c")
    frac(cx, "q", "t", 545, 585, 80, INK, ap(t, W(T, "d2", "ку")), kd)
    if bl > 0: cx.new_path(); cx.set_source_rgba(*AMPC, 0.15 * bl); rrect(cx, 290, 520, 80, 120, 12); cx.fill()

# ---------- 4. Единици ----------
def plaque(cx, x, y, k, letter, unit, name, kn, col, icon):
    if k <= 0: return
    card(cx, x - 230, y - 80, 460, 170, col, k, 0.06)
    circ(cx, x - 150, y + 5, 56, col, 0.15 * k, col, 4); text(cx, letter, x - 150, y + 28, 64, col, k, "c")
    text(cx, unit, x - 70, y + 4, 40, INK, k)
    text(cx, name, x - 70, y + 50, 22, MUTED, kn)
    icon(cx, x + 165, y + 5, k)

def scene_units(cx, t, T):
    header(cx, SUBJ, TITLE, "Единици")
    plaque(cx, 350, 220, ap(t, W(T, "e1", "кулони")), "C", "кулон", "Шарл Кулон", ap(t, W(T, "e1", "шарл")), ELEC, lambda c, x, y, k: bag(c, x, y, k, "", 0.7))
    plaque(cx, 930, 220, ap(t, W(T, "e1", "ампери")), "A", "ампер", "Андре Ампер", ap(t, W(T, "e1", "андре")), AMPC, lambda c, x, y, k: ammeter(c, x, y - 4, k, 0.5, 0.5))
    # e2: 1 C за 1 s = 1 A
    k2 = ap(t, T["e2"][0]); tm = W(T, "e2", "минава"); f = min(1, max(0, t - tm) / 2.2)
    tube(cx, 140, 700, 425, 70, k2); gate(cx, 420, 425, 70, ap(t, W(T, "e2", "сечението")))
    bag(cx, lerp(200, 640, ease(f)), 418, ap(t, W(T, "e2", "заряд")), "1 C", 0.62)
    put(cx, 800, 420, ap(t, W(T, "e2", "секунда")), lambda c, k: watch(c, 0, 0, k, f, "")); tag(cx, "1 s", 870, 432, ap(t, W(T, "e2", "секунда")), INK, 26, False)
    put(cx, 1060, 430, ap(t, tm + 2.2), lambda c, k: tag(c, "= 1 A", 0, 0, k, AMPC, 46))
    # e3: пример
    kx = ap(t, W(T, "e3", "пример"))
    put(cx, 170, 600, kx, lambda c, k: bulb(c, 0, -10, k, 0.7, 0.65))
    put(cx, 330, 600, ap(t, W(T, "e3", "десет")), lambda c, k: watch(c, 0, -10, k, 1.0, "10 s", 30))
    put(cx, 480, 600, ap(t, W(T, "e3", "пет")), lambda c, k: bag(c, 0, -8, k, "5 C", 0.75))
    kr = ap(t, W(T, "e3", "токът")); kd = ap(t, W(T, "e3", "делено"))
    text(cx, "I =", 650, 618, 56, AMPC, kr, "c")
    frac(cx, "5 C", "10 s", 800, 598, 48, INK, kr, kd)
    put(cx, 1010, 600, ap(t, W(T, "e3", "половин")), lambda c, k: tag(c, "= 0,5 A", 0, 18, k, AMPC, 52, False))

# ---------- 5. Амперметър ----------
AX0, AX1, AY0, AY1 = 260, 1020, 362, 590
A_PATH = [(560, AY1), (AX0, AY1), (AX0, AY0), (AX1, AY0), (AX1, AY1), (724, AY1)]     # електроните: от − към +
def in_series_parts(x, y): return (abs(x - AX0) < 2 and 398 < y < 536) or (abs(y - AY0) < 2 and 592 < x < 688)

def series_circuit(cx, k, draw, kb, kl, km, f, on, epos, ke, hi_plus=0.0, s=1.0):
    segs = [[(560, AY1), (AX0, AY1), (AX0, 534)], [(AX0, 400), (AX0, AY0), (594, AY0)], [(686, AY0), (AX1, AY0), (AX1, AY1), (724, AY1)]]
    Ls = [plen(p) for p in segs]; tot = sum(Ls); done = draw * tot
    for p, L in zip(segs, Ls):
        wire(cx, p, k, INK, 5, max(0, min(1, done / L))); done -= L
    put(cx, 640, AY1, kb, lambda c, kk: battery(c, 0, 0, kk))
    put(cx, AX0, 440, kl, lambda c, kk: bulb(c, 0, 0, kk, on))
    put(cx, 640, 270, km, lambda c, kk: ammeter(c, 0, 0, kk, f, 1.0, 0, hi_plus))
    flow(cx, A_PATH, epos, ke, r=8, gap=58, skip=in_series_parts)

def scene_ammeter(cx, t, T):
    header(cx, SUBJ, TITLE, "Амперметър")
    tg = W(T, "f1", "целият"); tbx = W(T, "f1", "буксата")
    km = ap(t, W(T, "f1", "амперметър")); kb = ap(t, W(T, "f1", "батерията")); kl = ap(t, W(T, "f1", "лампата"))
    draw = ap(t, W(T, "f1", "лампата"), 2.4)
    ke = ap(t, tg); epos = run(t, [(tg, tbx - 0.4)], 110)
    series_circuit(cx, 1, draw, kb, kl, km, 0.5 * ap(t, tg, 1.2), 0.85 * ke, epos, ke, ap(t, tbx))
    put(cx, 640, 470, ap(t, W(T, "f1", "последователно")), lambda c, k: tag(c, "последователно", 0, 0, k, AMPC, 36))
    kz = ap(t, tbx)
    lens(cx, 686, 352, 34, kz)
    kp = ap(t, W(T, "f1", "положителния"))
    if kp > 0:
        cx.set_dash([10, 8]); wire(cx, [(720, 380), (870, 470), (760, 560)], kp, PROT, 4, ap(t, W(T, "f1", "положителния"), 0.8)); cx.set_dash([])
        glow(cx, 748, AY1 - 10, 14, PROT, kp, 5, 0.1)
    tag(cx, "+ към +", 880, 420, kp, PROT, 28)

# ---------- 6. Типичната грешка ----------
P_PATH = [(560, AY1), (AX0, AY1), (AX0, 565), (540, 565), (540, 544), (507, 544), (433, 544), (380, 544), (380, 380), (AX0, 380), (AX0, AY0), (AX1, AY0), (AX1, AY1), (724, AY1)]
def in_par_parts(x, y): return abs(y - 544) < 2 and 431 < x < 509

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, T["i1"][0])
    wire(cx, [(560, AY1), (AX0, AY1), (AX0, 534)], k); wire(cx, [(AX0, 400), (AX0, AY0), (AX1, AY0), (AX1, AY1), (724, AY1)], k)
    battery(cx, 640, AY1, k)
    tp = W(T, "i2", "почти"); tbr = W(T, "i2", "повреди")
    on = 0.85 * (1 - ap(t, tp + 0.4, 0.8)) + 0.08
    bulb(cx, AX0, 440, k, on * k)
    km = ap(t, W(T, "i1", "амперметъра")); dr = ap(t, W(T, "i1", "успоредно"), 1.0)
    wire(cx, [(AX0, 380), (380, 380), (380, 544), (433, 544)], km, INK, 5, dr); wire(cx, [(507, 544), (540, 544), (540, 565), (AX0, 565)], km, INK, 5, dr)
    f = 1.06 * ap(t, tbr, 0.4) if t > tbr else 0.9 * ap(t, tp + 0.4, 0.8)
    put(cx, 470, 470, km, lambda c, kk: ammeter(c, 0, 0, kk, f, 0.8, ap(t, tbr, 0.6)))
    puff(cx, 470, 400, ap(t, tbr), max(0, t - tbr) / 2.0)
    tag(cx, "успоредно", 470, 665, ap(t, W(T, "i1", "успоредно")), BAD, 30)
    stamp(cx, "Грешно!", 760, 220, ap(t, T["i2"][0], 0.35))
    ke = ap(t, tp); epos = run(t, [(tp, tbr)], 230)
    flow(cx, P_PATH, epos, ke, r=8, gap=30, skip=in_par_parts)
    # правилното — малко вдясно
    ks = ap(t, W(T, "i2", "само"))
    if ks > 0:
        cx.save(); cx.translate(1150, 430); cx.scale(0.25, 0.25); cx.translate(-640, -420)
        series_circuit(cx, ks, 1, ks, ks, ks, 0.5, 0.8, 0, 0); cx.restore()
        tick(cx, 1150, 540, 22, ks); tag(cx, "последователно", 1150, 610, ks, OK, 24, False)

# ---------- 7. Спри и реши ----------
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    put(cx, 300, 300, ap(t, W(T, "s1", "две")), lambda c, k: watch(c, 0, 0, k, 1.0, "2 s", 44))
    put(cx, 560, 290, ap(t, W(T, "s1", "четири")), lambda c, k: bag(c, 0, 0, k, "4 C", 1.2))
    kq = ap(t, W(T, "s1", "колко"))
    text(cx, "I =", 820, 320, 70, AMPC, kq, "c"); put(cx, 950, 300, kq, lambda c, k: qmark(c, 0, 0, k))
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1170, 620)
    ka = ap(t, T["s2"][0]); kd = ap(t, W(T, "s2", "делено"))
    text(cx, "I =", 400, 588, 62, AMPC, ka, "c")
    frac(cx, "4 C", "2 s", 560, 568, 56, INK, ka, kd)
    put(cx, 760, 580, ap(t, W(T, "s2", "два")), lambda c, k: tag(c, "= 2 A", 0, 10, k, AMPC, 60, False))
    tick(cx, 900, 570, 24, ap(t, W(T, "s2", "ампера") + 0.3))

# ---------- 8. Край ----------
def tile(cx, x, k, col, lab, draw, kl=1):
    if k <= 0: return
    card(cx, x - 135, 170, 270, 300, col, k, 0.06)
    put(cx, x, 290, k, draw)
    tag(cx, lab, x, 440, min(k, kl), col, 26, False)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "Да повторим")
    def i1(c, k):
        tube(c, -100, 100, 0, 56, k); [charge(c, -60 + i * 40, (i % 2) * 12 - 6, 9, -1, k) for i in range(4)]
        arrow(c, -60, 48, 60, 48, k, ELEC, 5)
    def i2(c, k):
        wire(c, [(-90, -60), (90, -60), (90, 60), (-90, 60), (-90, -60)], k); bulb(c, 0, -80, k, 0.8, 0.45); battery(c, 0, 60, k, 0.45)
    def i3(c, k):
        text(c, "I =", -40, 10, 54, AMPC, k, "c"); frac(c, "q", "t", 50, -6, 50, INK, k)
    def i4(c, k):
        ammeter(c, 0, 0, k, 0.5, 0.85)
    tile(cx, 205, ap(t, W(T, "x1", "насочено")), ELEC, "насочено движение", i1)
    tile(cx, 495, ap(t, W(T, "x1", "затворена")), OK, "затворена верига", i2)
    tile(cx, 785, ap(t, W(T, "x1", "равен")), AMPC, "в ампери, A", i3, ap(t, W(T, "x1", "ампери")))
    tile(cx, 1075, ap(t, W(T, "x1", "измерва")), INK, "последователно", i4, ap(t, W(T, "x1", "последователно")))
    put(cx, 640, 600, ap(t, W(T, "x1", "сега")), lambda c, k: tag(c, "Сега е твой ред!", 0, 0, k, VIOLET, 60, False))

SCENES = [(["a0"], scene_overture), (["m1"], scene_myth), (["b1", "b2"], scene_charges), (["c1", "c2", "c3", "c4"], scene_current), (["d1", "d2"], scene_strength),
          (["e1", "e2", "e3"], scene_units), (["f1"], scene_ammeter), (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["m2"], scene_reveal), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
