# Филмче „Царство Гъби. Обща характеристика“ (биология 7 кл., Клет/Анубис) — v3 по стандарта на Съединението v5
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from seg_common import make_W
from lines import LINES
from forest import *
from forest import _o
from myth import scene_myth, scene_reveal

SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Царство Гъби"
SEG = {"x1": [(0.07, 0.79, "Да повторим."), (1.21, 3.09, "Гъбите са отделно царство."), (3.50, 5.73, "Тялото им е мицел от хифи."), (6.08, 7.40, "Стената е от хитин,"), (7.69, 8.87, "запасът е гликоген."),
              (9.47, 11.61, "Хранят се сапрофитно и паразитно"), (12.04, 13.90, "и се размножават главно със спори."), (14.49, 15.37, "Сега е твой ред!")]}
at = make_sync(LINES)[0]; W = make_W(LINES, SEG)
C_PL, C_AN, C_F = (0.25, 0.58, 0.30), (0.82, 0.42, 0.18), (0.55, 0.35, 0.70)

def K(t, T, lid, word, d=0.45, n=1): return ap(t, W(T, lid, word, n), d)
def phase(t, a, b, d=0.4):
    """видимост на фаза между моментите a и b (с преливане)"""
    return ap(t, a - d, d) * (1 - ap(t, b - d, d)) if a > 0 else 1 - ap(t, b - d, d)

def ring_clip(cx, x, y, r):
    cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.clip()

# ---------- мини-сцени за увертюрата (локални координати: кръг с радиус 200 около (0, 0)) ----------
def mini_forest(cx, t, k):
    cx.new_path(); cx.rectangle(-700, -400, 1400, 470); cx.set_source_rgba(0.80, 0.90, 0.95, k); cx.fill()
    for i, x in enumerate((-560, -380, -230, 230, 380, 560)): tree(cx, x, 70, 300 + 60 * (i % 2), k, mix((0.30, 0.55, 0.30), (0.50, 0.68, 0.48), 0.5 if i % 2 else 0))
    soil(cx, 70, k, -700, 700, 400, 4); grass_line(cx, 70, k, -700, 700)
    moss(cx, 0, 74, 240, k)
    boletus(cx, 10, 72, 170 * pop(ap(t, 0.3, 1.0)), k)
    amanita(cx, -150, 72, 80, k); boletus(cx, 140, 72, 90, k)

def mini_kitchen(cx, t, k, mold):
    cx.new_path(); cx.rectangle(-300, -300, 600, 600); cx.set_source_rgba(0.98, 0.92, 0.80, k); cx.fill()
    for i in range(-3, 4): cx.new_path(); cx.rectangle(i * 60 - 2, -300, 4, 360); cx.set_source_rgba(0.93, 0.84, 0.70, k); cx.fill()
    cx.new_path(); cx.rectangle(-300, 60, 600, 300); cx.set_source_rgba(0.72, 0.50, 0.32, k); cx.fill()
    cx.new_path(); cx.rectangle(-300, 60, 600, 10); cx.set_source_rgba(0.55, 0.36, 0.22, k); cx.fill()
    ellipse(cx, 0, 90, 150, 30, (1, 1, 1), k, 2.5)
    bread(cx, 0, 40, 190, k, mold)

def mini_dough(cx, t, k, rise):
    cx.new_path(); cx.rectangle(-300, -300, 600, 600); cx.set_source_rgba(0.93, 0.90, 0.98, k); cx.fill()
    cx.new_path(); cx.rectangle(-300, 80, 600, 300); cx.set_source_rgba(0.80, 0.66, 0.50, k); cx.fill()
    dough_bowl(cx, -40, 90, 210, k, rise, t)
    for i, (dx, dy, r) in enumerate(((110, -90, 26), (150, -40, 20), (95, -20, 16))):
        yeast(cx, dx, dy + 6 * math.sin(t * 2 + i), r, k * ap(rise, 0.3 + 0.15 * i, 0.3), 0.7 if i == 0 else 0)

MED = [(240, 345), (640, 345), (1040, 345)]; MR = 165

def medallion(cx, x, y, r, s, k, fn, *args):
    if k <= 0: return
    cx.save(); ring_clip(cx, x, y, r); cx.translate(x, y); cx.scale(s, s); fn(cx, *args); cx.restore()
    if r < 600: cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, k); cx.set_line_width(8); cx.stroke(); cx.new_path(); cx.arc(x, y, r + 4, 0, 2 * math.pi); cx.set_source_rgba(*INK, 0.35 * k); cx.set_line_width(2); cx.stroke()

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    tp = W(T, "a0", "плесента"); tm = W(T, "a0", "маята"); tr = W(T, "a0", "роднини"); trs = W(T, "a0", "дълго"); td = W(T, "a0", "устроени") - 0.6
    kmed = 1 - ap(t, trs - 0.3, 0.5)
    # 1) гората на цял екран → свива се в медальон
    f = ease(ap(t, tp - 0.7, 0.9))
    x, y = lerp(640, MED[0][0], f), lerp(470, MED[0][1], f); r = lerp(900, MR, f); s = lerp(1.25, MR / 200, f)
    medallion(cx, x, y, r, s, kmed, mini_forest, t, 1)
    if f < 0.6:
        cx.save(); cx.rectangle(0, 0, 1280, 106); cx.clip(); header(cx, SUBJ, TITLE, ""); cx.restore()
    tag(cx, "манатарка", MED[0][0], MED[0][1] + MR + 34, kmed * ap(t, tp - 0.2), CAP, 24)
    # 2) хляб с плесен
    k2 = pop(ap(t, tp, 0.6)) * kmed
    if k2 > 0: medallion(cx, MED[1][0], MED[1][1], MR * k2, MR / 200 * k2, kmed, mini_kitchen, t, 1, ap(t, W(T, "a0", "хляб"), 4.0))
    tag(cx, "плесен", MED[1][0], MED[1][1] + MR + 34, kmed * ap(t, W(T, "a0", "хляб")), MOLD, 24)
    # 3) мая в тестото
    k3 = pop(ap(t, tm, 0.6)) * kmed
    if k3 > 0: medallion(cx, MED[2][0], MED[2][1], MR * k3, MR / 200 * k3, kmed, mini_dough, t, 1, ap(t, W(T, "a0", "тестото") - 0.3, 3.0))
    tag(cx, "мая", MED[2][0], MED[2][1] + MR + 34, kmed * ap(t, W(T, "a0", "тестото")), FUN, 24)
    # 4) роднини: родословни линии към общ корен „Гъби“
    kr = ap(t, tr, 0.8) * kmed
    if kr > 0:
        cx.set_line_cap(1)
        for (mx, my) in MED:
            cx.new_path(); cx.move_to(mx, my + MR + 56); cx.curve_to(mx, my + MR + 100, 640, 590, 640, lerp(my + MR + 56, 625, kr)); cx.set_source_rgba(*C_F, kr); cx.set_line_width(6); cx.stroke()
    kg = ap(t, W(T, "a0", "всички са гъби"), 0.5) * kmed
    if kg > 0:
        cx.save(); cx.translate(640, 655); sc = pop(kg); cx.scale(sc, sc)
        cx.new_path(); rrect(cx, -170, -34, 340, 62, 31); cx.set_source_rgba(*C_F, kg); cx.fill(); text(cx, "Всички са гъби!", 0, 10, 34, WHITE, kg, "c"); cx.restore()
    # 5) учените: в хербария при растенията → печат „НЕ!“
    ks = ap(t, trs - 0.2, 0.6) * (1 - ap(t, td, 0.5))
    if ks > 0:
        sky(cx, ks, 720)
        cx.new_path(); cx.rectangle(0, 560, 1280, 160); cx.set_source_rgba(0.80, 0.68, 0.52, ks); cx.fill()
        bx = 330; art.person(cx, bx, 520, 1.05, ks, SCI, "neutral", arms={"r": dict(hand=(115, -150))}, look=(3, -1))
        magnifier(cx, bx + 121 + 40, 520 - 158 - 72, 110, ks, 0.5)
        herbarium(cx, 790, 380, 440, ks)
        boletus(cx, 790, 470, 160, ks)
        stamp(cx, 900, 300, 120, ap(t, W(T, "a0", "защо не са"), 0.5))
        tag(cx, "учените: „гъбите са растения“", 640, 170, ks, MUTED, 26)
    # 6) какво ще видим
    kt = ap(t, td, 0.5)
    if kt > 0:
        ctext(cx, "Днес ще видим", 640, 190, 36, INK, kt)
        items = [("как са устроени", "устроени", lambda x, y, k: microscope(cx, x + 10, y - 20, 160, k)),
                 ("как се хранят", "хранят", lambda x, y, k: (mycelium(cx, x, y, 300, k, 1, 5, 21, (0.85, 0.80, 0.68), 4, down="all"), nutrients(cx, x, y + 10, 130, 90, k, t, 24))),
                 ("как се размножават", "размножават", lambda x, y, k: (boletus(cx, x, y + 70, 160, k, 1), spores(cx, x, y - 10, k, t, 30, 120, fall=110)))]
        for i, (s_, w_, fn) in enumerate(items):
            kk = pop(K(t, T, "a0", w_, 0.6)); x = 260 + i * 380
            if kk <= 0: continue
            cx.new_path(); cx.arc(x, 400, 150 * kk, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, 0.9); cx.fill_preserve(); cx.set_source_rgba(*C_F, 0.6); cx.set_line_width(4); cx.stroke()
            cx.save(); ring_clip(cx, x, 400, 150 * kk); fn(x, 400, 1); cx.restore()
            ctext(cx, s_, x, 600, 28, INK, min(1, kk))

def scene_kingdom(cx, t, T):
    header(cx, SUBJ, TITLE, "Отделно царство")
    if t < T["b2"][0] - 0.3:
        tc = W(T, "b1", "царство"); tdv = W(T, "b1", "не се движат"); th = W(T, "b1", "хлорофил"); tn = W(T, "b1", "несамостойно")
        # 1) над 100 000 вида
        k1 = phase(t, 0.01, tc)
        if k1 > 0:
            rnd = random.Random(12); fns = (boletus, amanita, chanterelle, parasol, puffball)
            for i in range(28):
                x = 90 + (i % 7) * 183 + rnd.uniform(-30, 30); y = 300 + (i // 7) * 115 + rnd.uniform(-15, 15)
                kk = pop(ap(t, W(T, "b1", "сто") - 1.2 + i * 0.05, 0.5)) * k1
                if kk > 0: fns[i % 5](cx, x, y + 60, (95 if i % 5 != 3 else 75) * kk, k1)
            kc = ap(t, W(T, "b1", "сто"), 0.4) * k1
            if kc > 0:
                n = int(100000 * ease(ap(t, W(T, "b1", "сто"), 1.4)))
                cx.new_path(); rrect(cx, 390, 130, 500, 90, 45); cx.set_source_rgba(*C_F, kc); cx.fill()
                text(cx, "над %s вида" % format(n, ",").replace(",", " "), 640, 192, 44, WHITE, kc, "c")
        # 2) три царства
        k2 = phase(t, tc, tdv)
        if k2 > 0:
            for i, (col, s_, ic) in enumerate(((C_PL, "Растения", 0), (C_F, "Гъби", 1), (C_AN, "Животни", 2))):
                x = 270 + i * 370; big = 1.25 if i == 1 else 1.0
                kk = pop(ap(t, tc - 0.2 + (0.3 if i == 1 else 0), 0.6)) * k2
                if kk <= 0: continue
                castle(cx, x, 500, 190 * big * kk, k2, col, ap(t, tc + 0.4, 0.5) if i == 1 else 0)
                if ic == 0: tree(cx, x, 630, 130, k2)
                elif ic == 1: boletus(cx, x - 35, 630, 100, k2); amanita(cx, x + 45, 630, 80, k2)
                else: rabbit(cx, x, 630, 90, k2)
                ctext(cx, s_, x, 690, 34 if i == 1 else 28, col, k2)
            ctext(cx, "отделно царство", 640, 160, 38, C_F, ap(t, tc + 0.4) * k2)
        # 3) гората: не се движат, без хлорофил, несамостойно
        k3 = ap(t, tdv - 0.4, 0.4)
        if k3 > 0:
            sky(cx, k3, 560); far_trees(cx, 560, k3 * 0.7)
            soil(cx, 560, k3, y1=720); grass_line(cx, 560, k3)
            tree(cx, 260, 562, 380, k3)
            log(cx, 760, 545, 300, k3, -0.03)
            boletus(cx, 760, 525, 190, k3)
            hop = ap(t, tdv, 3.0)
            if 0 < hop < 1: rabbit(cx, lerp(-80, 1380, hop), 560, 70, k3, hop * 22)
            tag(cx, "растат на едно място", 520, 175, K(t, T, "b1", "едно място") * (1 - ap(t, th - 0.3)), C_PL, 28)
            ks = K(t, T, "b1", "хлорофил")
            if ks > 0:
                sun(cx, 1130, 200, 130, ks, t)
                cx.set_line_cap(1); cx.set_line_width(5)
                for tx, ty in ((330, 330), (240, 300), (180, 360)):
                    f = ease(ap(t, W(T, "b1", "хлорофил"), 0.8)); cx.move_to(1080, 220); cx.line_to(lerp(1080, tx, f), lerp(220, ty, f)); cx.set_source_rgba(0.99, 0.80, 0.2, 0.55 * ks); cx.stroke()
                f = ease(ap(t, W(T, "b1", "хлорофил"), 0.8)); cx.move_to(1080, 230); cx.line_to(lerp(1080, 790, f), lerp(230, 420, f)); cx.set_source_rgba(0.99, 0.80, 0.2, 0.55 * ks); cx.stroke()
                leaf(cx, 300, 330, 110, ks, -0.4, LEAFG, spark=0.5 + 0.5 * math.sin(t * 5))
                tag(cx, "хлорофил → сам си прави храна", 300, 200, ks, C_PL, 22)
                kx = K(t, T, "b1", "храна")
                circle(cx, 900, 330, 34, (0.30, 0.68, 0.30), ks, 2.5); cross(cx, 900, 330, 34, kx)
                tag(cx, "без хлорофил", 900, 260, kx, BAD, 24)
            kn = K(t, T, "b1", "несамостойно")
            if kn > 0:
                nutrients(cx, 760, 480, 200, 70, kn, t, 26, (0.55, 0.38, 0.22))
                tag(cx, "храни се несамостойно — от дънера", 760, 650, kn, CAP, 26)
        return
    # b2: какво им трябва
    k = ap(t, T["b2"][0] - 0.3, 0.4)
    kw = K(t, T, "b2", "влага"); kt = K(t, T, "b2", "топлина"); kh = K(t, T, "b2", "хранителни"); ki = K(t, T, "b2", "изникват", 0.3)
    sky(cx, k, 530, warm=0.3 * kt); far_trees(cx, 530, k * 0.6, seed=5)
    soil(cx, 530, k, y1=720, clear=0.15 * kh); grass_line(cx, 530, k)
    ctext(cx, "Какво им трябва?", 640, 165, 34, INK, k * (1 - ki))
    cloud(cx, 260, 230, 220, kw, kw * (0.4 + 0.6 * ki), t); tag(cx, "влага", 260, 380, kw * (1 - ki), (0.25, 0.50, 0.85), 28)
    sun(cx, 640, 285, 160, kt, t); thermo(cx, 760, 345, 150, kt, ease(ap(t, W(T, "b2", "топлина"), 1.5)) * 0.8); tag(cx, "топлина", 640, 380, kt * (1 - ki), (0.85, 0.50, 0.10), 28)
    for i in range(4):
        f = ease(ap(t, W(T, "b2", "хранителни") + 0.2 * i, 1.6))
        leaf(cx, 940 + i * 60, lerp(200, 520, f), 70, kh, 0.4 * i + f * 2, mix((0.80, 0.55, 0.18), (0.55, 0.35, 0.18), i / 3), crumble=0.6 * ap(t, W(T, "b2", "хранителни") + 1.6 + 0.2 * i, 1.2))
    nutrients(cx, 1030, 600, 180, 60, kh * ap(t, W(T, "b2", "хранителни") + 1.6, 0.5), t, 20, (0.45, 0.30, 0.15))
    tag(cx, "хранителни вещества", 1030, 380, kh * (1 - ki), (0.55, 0.38, 0.15), 26)
    rnd = random.Random(31); fns = (boletus, amanita, boletus, chanterelle, puffball, boletus, parasol, boletus)
    for i in range(8):
        x = 110 + i * 150 + rnd.uniform(-20, 20)
        kk = pop(ap(t, W(T, "b2", "изникват") + 0.12 * i, 0.5))
        if kk > 0: fns[i](cx, x, 533, (110 if fns[i] != parasol else 80) * kk, 1)
    tag(cx, "след топъл дъжд — гъбите изникват!", 640, 640, K(t, T, "b2", "дъжд"), C_F, 28)

def scene_cell(cx, t, T):
    header(cx, SUBJ, TITLE, "Гъбната клетка")
    k = ap(t, T["c1"][0] - 0.3, 0.5)
    tg = W(T, "c2", "а гликоген"); tsb = W(T, "c2", "сближават")
    kc = 1 - ap(t, tsb - 0.3, 0.5)
    if kc > 0:
        z = ease(ap(t, T["c1"][0] - 0.3, 1.2))
        cxp, cyp = 400, 420
        chit = ap(t, W(T, "c1", "а от хитин"), 0.8)
        fungal_cell(cx, cxp, cyp, 250 * (0.4 + 0.6 * z), 165 * (0.4 + 0.6 * z), k * kc, t, nuc=pop(K(t, T, "c1", "ядро", 0.5)), vac=pop(K(t, T, "c1", "вакуоли", 0.5)),
                    wall=1, chitin=chit, glyco=ap(t, tg, 2.0), glow=blink(t, W(T, "c1", "клетъчна стена"), 1.6))
        tag(cx, "ядро", 300, 300, K(t, T, "c1", "ядро") * kc, NUC, 24)
        tag(cx, "вакуоли", 560, 300, K(t, T, "c1", "вакуоли") * kc, (0.30, 0.52, 0.75), 24)
        tag(cx, "клетъчна стена", 400, 640, K(t, T, "c1", "клетъчна стена") * kc, mix((0.55, 0.45, 0.30), CHITIN, chit), 26)
        tag(cx, "гъбна клетка", 400, 160, k * kc, C_F, 30)
        # дясно: растителна клетка (целулоза) → бръмбар (хитин) → картоф (нишесте) → заек (гликоген)
        tb = W(T, "c1", "бръмбарите"); tn = W(T, "c2", "нишесте")
        kp = K(t, T, "c1", "целулоза") * (1 - ap(t, tb - 0.4, 0.4))
        if kp > 0:
            plant_cell(cx, 980, 400, 230, 170, kp, t); tag(cx, "растителна клетка", 980, 240, kp, C_PL, 24)
            tag(cx, "стена от целулоза", 980, 560, kp, C_PL, 24); cross(cx, 980, 560, 40, ap(t, W(T, "c1", "а от хитин"), 0.6) * kp, BAD, 7)
        tag(cx, "стена от ХИТИН", 400, 690, ap(t, W(T, "c1", "а от хитин")) * kc, CHITIN, 30)
        kb = ap(t, tb - 0.3, 0.5) * (1 - ap(t, tn - 0.4, 0.4))
        if kb > 0:
            f = ease(ap(t, tb - 0.3, 1.6))
            beetle(cx, lerp(1400, 1000, f), lerp(520, 420, f), 190, kb, ap(t, tb + 0.8, 0.6) * (0.7 + 0.3 * math.sin(t * 5)), t * 14 * (1 - f), -0.9 * (1 - f) - 0.25 * f)
            tag(cx, "черупка от хитин", 1000, 620, ap(t, tb + 0.6) * kb, CHITIN, 26)
        kn = ap(t, tn - 0.3, 0.5) * (1 - ap(t, W(T, "c2", "животните") - 0.3, 0.5))
        if kn > 0:
            potato(cx, 980, 420, 300, kn, ap(t, tn, 0.6)); tag(cx, "нишесте — запас при растенията", 980, 600, kn, C_PL, 22)
            cross(cx, 980, 420, 90, ap(t, tg - 0.4, 0.5), BAD, 10)
        ka = ap(t, tg - 0.1, 0.5)
        if ka > 0:
            tag(cx, "запас: ГЛИКОГЕН", 980, 240, ka, GLYCO, 30)
            kr = K(t, T, "c2", "животните", 0.6)
            rabbit(cx, 990, 520, 190 * pop(kr), kc)
            if kr > 0:
                rnd = random.Random(2)
                for i in range(18): circle(cx, 990 + rnd.uniform(-60, 40), 460 + rnd.uniform(-20, 30), 5, GLYCO, kr * kc, 1)
            tag(cx, "като при животните", 990, 620, kr * kc, C_AN, 26)
    # сближават: везна
    kv = ap(t, tsb - 0.3, 0.5)
    if kv > 0:
        mv = ease(ap(t, tsb + 0.3, 1.6))
        L, R = balance(cx, 640, 360, 300, kv, mv)
        tree(cx, L[0], L[1] + 20, 160, kv); ctext(cx, "растения", L[0], L[1] + 80, 28, C_PL, kv)
        rabbit(cx, R[0] - 55, R[1] + 20, 110, kv); beetle(cx, R[0] + 70, R[1] - 20, 80, kv, 1)
        ctext(cx, "животни", R[0], R[1] + 80, 28, C_AN, kv)
        bx = lerp(640, R[0], mv); by = lerp(335, R[1] - 60, mv) - 80 * math.sin(mv * math.pi)
        boletus(cx, bx, by, 110, kv)
        tag(cx, "хитин + гликоген → по-близо до животните", 640, 170, ap(t, tsb + 0.4), C_AN, 28)

def scene_myc(cx, t, T):
    header(cx, SUBJ, TITLE, "Тялото: мицел")
    t1b = T["d1b"][0]; t2 = T["d2"][0]; t3 = T["d3"][0]
    # d1
    if t < t1b - 0.2:
        te = W(T, "d1", "едноклетъчен")
        k0 = phase(t, 0.01, te)
        if k0 > 0:
            sky(cx, k0, 300); far_trees(cx, 300, k0 * 0.6); soil(cx, 300, k0, clear=0.3 * K(t, T, "d1", "мицел", 1.0)); grass_line(cx, 300, k0)
            mycelium(cx, 640, 305, 900, k0, ease(ap(t, W(T, "d1", "мицел") - 0.4, 2.5)), 6, 11, HYPHA, 5, aspect=0.55)
            boletus(cx, 640, 302, 170, k0)
            tag(cx, "мицел = тялото на гъбата", 960, 200, K(t, T, "d1", "мицел") * k0, C_F, 32)
        k1 = ap(t, te - 0.3, 0.5)
        if k1 > 0:
            tm = W(T, "d1", "многоклетъчен")
            for i, (x, tt) in enumerate(((330, te), (950, tm))):
                kk = pop(ap(t, tt - 0.2, 0.6))
                if kk <= 0: continue
                cx.save(); cx.new_path(); cx.arc(x, 400, 240 * kk, 0, 2 * math.pi); cx.set_source_rgba(0.40, 0.30, 0.22, 1); cx.fill_preserve(); cx.clip()
                if i == 0:
                    mycelium(cx, x, 400, 560, 1, ease(ap(t, te, 2.0)), 5, 3, (0.93, 0.90, 0.80), 9, down="all")
                    rnd = random.Random(1)
                    for j in range(14): circle(cx, x + rnd.uniform(-160, 160), 400 + rnd.uniform(-140, 140), 0, NUC, 0, 0)
                else:
                    thin = ap(t, W(T, "d1", "тънки"), 0.8); white = ap(t, W(T, "d1", "безцветни"), 0.8); weave = ap(t, W(T, "d1", "преплетени"), 1.6)
                    col = mix((0.85, 0.72, 0.45), HYPHA, white)
                    mycelium(cx, x, 400, 560, 1, ease(ap(t, tm, 2.0)), 6, 5, col, lerp(10, 4, thin), down="all", septa=1)
                    if weave > 0:
                        mycelium(cx, x - 80, 320, 460, 1, ease(weave), 6, 17, col, lerp(10, 4, thin), down="all", septa=1)
                        mycelium(cx, x + 80, 480, 460, 1, ease(weave), 6, 23, col, lerp(10, 4, thin), down="all", septa=1)
                cx.restore()
                cx.new_path(); cx.arc(x, 400, 240 * kk, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, 1); cx.set_line_width(8); cx.stroke()
            tag(cx, "едноклетъчен", 330, 690, ap(t, te), C_F, 28)
            tag(cx, "многоклетъчен — от хифи", 950, 690, ap(t, tm), C_F, 28)
            for j, (s_, w_) in enumerate((("тънки", "тънки"), ("безцветни", "безцветни"), ("преплетени", "преплетени"))):
                tag(cx, s_, 950 + (j - 1) * 185, 140, K(t, T, "d1", w_), INK, 24)
        return
    # d1b: под микроскопа
    if t < t2 - 0.2:
        k = ap(t, t1b - 0.2, 0.5)
        km = K(t, T, "d1b", "микроскопа", 0.6)
        microscope(cx, 170, 520, 230 * pop(km), 1)
        eyepiece(cx, 700, 420, 260 * ease(min(1, k * 1.3)), k)
        hypha_tube(cx, 470, 420, 460, 120, k, t, 0, 5, 1)
        cx.restore()
        tag(cx, "една хифа под микроскопа", 700, 140, k, C_F, 30)
        tag(cx, "тънка тръбичка", 700, 610, K(t, T, "d1b", "тръбичка"), INK, 26)
        kc = K(t, T, "d1b", "цитоплазма"); tag(cx, "цитоплазма", 1110, 300, kc, (0.60, 0.48, 0.20), 26); arrow(cx, 1060, 320, 860, 405, kc, INK, 3)
        kn = K(t, T, "d1b", "ядра"); tag(cx, "ядра", 1110, 540, kn, NUC, 26); arrow(cx, 1070, 520, 930, 440, kn, INK, 3)
        return
    # d2: без / с напречни стени
    if t < t3 - 0.2:
        k1 = ap(t, t2 - 0.2, 0.5); k2 = K(t, T, "d2", "при други")
        hypha_tube(cx, 150, 270, 980, 100, k1, t, 0, 8, 1.2, cell_glow=blink(t, W(T, "d2", "обща"), 1.8))
        tag(cx, "няма напречни стени", 340, 170, K(t, T, "d2", "няма напречни"), BAD, 24)
        tag(cx, "ядрата — в една обща клетка", 900, 170, K(t, T, "d2", "обща"), BAD, 24)
        sp = ap(t, W(T, "d2", "делят") - 0.3, 2.2)
        hypha_tube(cx, 150, 520, 980, 100, k2, t, sp if sp > 0 else 0.001, 8, 0.4)
        if sp > 0:
            for i in range(8):
                if ease((sp * 7 - i + 1)) > 0.5 and i % 2: cx.new_path(); cx.rectangle(150 + i * 980 / 8 + 5, 470, 980 / 8 - 10, 100); cx.set_source_rgba(*ENERGY, 0.18 * k2); cx.fill()
        tag(cx, "напречни стени", 340, 420, K(t, T, "d2", "делят"), OK, 24)
        tag(cx, "клетки, наредени една след друга", 860, 420, K(t, T, "d2", "наредени"), OK, 24)
        kn = K(t, T, "d2", "наредени", 1.4)
        for i in range(8):
            if kn > 0: text(cx, str(i + 1), 150 + (i + 0.5) * 980 / 8, 615, 24, OK, ap(t, W(T, "d2", "наредени") + 0.12 * i, 0.3), "c")
        return
    # d3: плодно тяло и мицел в почвата
    k = ap(t, t3 - 0.2, 0.5)
    tb = W(T, "d3", "береш"); tg = W(T, "d3", "по-голямата")
    clear = ap(t, tg - 0.3, 1.2)
    sky(cx, k, 400); far_trees(cx, 400, k * 0.6, seed=8); tree(cx, 1190, 400, 230, k)
    soil(cx, 400, k, clear=clear * 0.75); grass_line(cx, 400, k)
    mycelium(cx, 640, 405, 1500, k * clear, ease(ap(t, tg, 3.0)), 7, 41, HYPHA, 5, aspect=0.32)
    reach = ease(ap(t, tb - 0.2, 1.0)) * (1 - ease(ap(t, W(T, "d3", "плодното") + 0.3, 0.8)))
    art.person(cx, 330, 312, 0.95, k, KID, "smile", arms={"r": dict(hand=(lerp(40, 250, reach), lerp(-22, 30, reach)))}, look=(3, 2))
    hand_basket(cx, 190, 400, 70, k)
    boletus(cx, 640, 403, 230, k)
    kp = K(t, T, "d3", "плодното")
    if kp > 0:
        cx.new_path(); cx.arc(640, 300, 155, 0, 2 * math.pi); cx.set_source_rgba(*ENERGY, 0.6 * kp * (0.6 + 0.4 * math.sin(t * 4))); cx.set_line_width(5); cx.stroke()
        tag(cx, "плодно тяло — само малката част", 960, 300, kp, CAP, 26)
    tag(cx, "шапката", 520, 210, K(t, T, "d3", "шапката") * (1 - kp), CAP, 22); tag(cx, "пънчето", 760, 360, K(t, T, "d3", "пънчето") * (1 - kp), CAP, 22)
    tag(cx, "мицелът — по-голямата част, скрит в почвата", 640, 680, ap(t, tg + 0.3), C_F, 28)

def scene_food(cx, t, T):
    header(cx, SUBJ, TITLE, "Хранене")
    t2 = T["e2"][0]; t3 = T["e3"][0]
    if t < t2 - 0.2:
        k = ap(t, T["e1"][0] - 0.2, 0.5); ku = K(t, T, "e1", "уста")
        boletus(cx, 280, 600, 330, k)
        no_mouth(cx, 280, 470, 150, ku); cross(cx, 280, 480, 70, ap(t, W(T, "e1", "уста") + 0.4, 0.5))
        tag(cx, "нямат уста", 280, 180, ku, BAD, 30)
        kc = K(t, T, "e1", "цялата")
        if kc > 0:
            cx.save(); cx.new_path(); cx.arc(860, 410, 270, 0, 2 * math.pi); cx.set_source_rgba(0.42, 0.31, 0.22, kc); cx.fill_preserve(); cx.clip()
            nutrients(cx, 860, 410, 280, 280, kc, t, 70, OK, 3)
            mycelium(cx, 860, 410, 640, kc, 1, 6, 5, HYPHA, 6, down="all", glow=0.5 + 0.5 * math.sin(t * 4), flow=t)
            cx.restore(); cx.new_path(); cx.arc(860, 410, 270, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, kc); cx.set_line_width(8); cx.stroke()
            tag(cx, "поемат храната с цялата повърхност", 860, 700, kc, OK, 26)
        return
    if t < t3 - 0.2:
        k = ap(t, t2 - 0.2, 0.5)
        tag(cx, "САПРОФИТНО — от мъртви организми и храни", 640, 160, ap(t, T["e2"][0] - 0.3), (0.55, 0.38, 0.15), 30)
        kb = K(t, T, "e2", "и храни")
        if kb > 0:
            cx.new_path(); rrect(cx, 70, 220, 480, 440, 24); cx.set_source_rgba(0.98, 0.92, 0.80, kb); cx.fill()
            cx.new_path(); cx.rectangle(70, 560, 480, 100); cx.set_source_rgba(0.72, 0.50, 0.32, kb); cx.fill()
            bread(cx, 310, 480, 260, kb, ap(t, W(T, "e2", "плесента"), 3.5))
            for j in range(6):
                mold_tuft(cx, 270 + 25 * j - 40, 420 + 8 * (j % 3), 50 * ap(t, W(T, "e2", "плесента") + 1.2 + 0.2 * j, 1.0), kb, t)
            tag(cx, "плесен върху хляба", 310, 620, K(t, T, "e2", "плесента"), MOLD, 24)
        km = K(t, T, "e2", "мъртви")
        if km > 0:
            cx.save(); cx.new_path(); rrect(cx, 620, 220, 590, 440, 24); cx.clip()
            sky(cx, km, 500); soil(cx, 500, km, 620, 1210, 660, clear=0.4); grass_line(cx, 500, km, 620, 1210)
            mycelium(cx, 915, 505, 700, km, ease(ap(t, W(T, "e2", "разграждат"), 2.5)), 6, 13, HYPHA, 4, aspect=0.35)
            for i in range(5):
                leaf(cx, 700 + i * 55, 492 - (i % 2) * 6, 70, km, 0.3 * i, mix((0.80, 0.55, 0.18), (0.55, 0.35, 0.18), i / 4), crumble=ap(t, W(T, "e2", "листа") + 0.25 * i, 1.4))
            log(cx, 1080, 470, 210, km, 0, ap(t, W(T, "e2", "пънове"), 2.0))
            boletus(cx, 1040, 450, 80 * pop(K(t, T, "e2", "разграждат", 0.6)), km)
            cx.restore()
            tag(cx, "разграждат листа и пънове", 915, 620, K(t, T, "e2", "листа"), (0.55, 0.38, 0.15), 24)
        return
    tag(cx, "ПАРАЗИТНО — от живи организми", 640, 160, ap(t, T["e3"][0] - 0.3), BAD, 30)
    tr = W(T, "e3", "разболяват")
    for i, (w_, s_) in enumerate((("растения", "растения"), ("животни", "животни"), ("хора", "хора"))):
        kk = pop(K(t, T, "e3", w_, 0.6)); x = 240 + i * 400
        if kk <= 0: continue
        cx.new_path(); cx.arc(x, 420, 165 * kk, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, 1); cx.fill_preserve(); cx.set_source_rgba(*BAD, 0.6); cx.set_line_width(4); cx.stroke()
        sick = ap(t, W(T, "e3", w_) + 0.3, 1.2)
        cx.save(); ring_clip(cx, x, 420, 160 * kk)
        if i == 0: leaf(cx, x, 420, 250, 1, -0.4, LEAFG, sick)
        elif i == 1: fish(cx, x, 420, 210, 1, sick)
        else: foot(cx, x - 40, 480, 210, 1, sick)
        cx.restore()
        ctext(cx, s_, x, 630, 30, BAD, min(1, kk))

def scene_repro(cx, t, T):
    header(cx, SUBJ, TITLE, "Размножаване")
    t2 = T["f2"][0]
    if t < t2 - 0.2:
        tag(cx, "БЕЗПОЛОВО", 640, 160, K(t, T, "f1", "безполово"), C_F, 32)
        ky = K(t, T, "f1", "маята", 0.6)
        if ky > 0:
            ti = W(T, "f1", "израства"); to = W(T, "f1", "отделя")
            bud = ap(t, ti - 0.2, 2.0); sep = ap(t, to, 1.2)
            yeast(cx, 330, 430, 140 * pop(ky), 1, bud, sep)
            if sep >= 1:
                for j in range(3): yeast(cx, 520 + j * 0, 330 + j * 0, 0, 0)
            tag(cx, "пъпкуване (маята)", 360, 640, K(t, T, "f1", "пъпкуване"), FUN, 26)
            tag(cx, "пъпка", 640, 220, ap(t, ti + 0.5) * (1 - ap(t, to + 1.4)), FUN, 22)
            tag(cx, "отделя се!", 650, 220, ap(t, to + 0.6), OK, 22)
        kp = K(t, T, "f1", "части", 0.6)
        if kp > 0:
            br = ease(ap(t, W(T, "f1", "части") + 0.5, 1.0)); gr = ap(t, W(T, "f1", "части") + 1.3, 2.0)
            mycelium(cx, 900, 420, 230, kp, 1, 5, 7, (0.90, 0.85, 0.72), 6, down="all", septa=1)
            cx.save(); cx.translate(140 * br, 60 * br)
            mycelium(cx, 1000, 420, 90, kp, 1, 3, 29, (0.90, 0.85, 0.72), 6, down="all", septa=1)
            mycelium(cx, 1000, 420, 190, kp * gr, gr, 5, 31, (0.90, 0.85, 0.72), 5, down="all", septa=1)
            cx.restore()
            tag(cx, "части от мицела", 980, 660, kp, C_F, 26)
        return
    k = ap(t, t2 - 0.2, 0.5)
    ts = W(T, "f2", "под шапката"); tp = W(T, "f2", "има и полово")
    kl = 1 - ap(t, tp - 0.3, 0.5) * 0.0
    sky(cx, k, 600, 0.2); grass_line(cx, 600, k); soil(cx, 600, k, clear=0.3)
    boletus(cx, 380, 603, 300, k, ap(t, ts - 0.3, 0.6))
    kg = blink(t, ts, 1.6)
    if kg > 0: cx.new_path(); cx.save(); cx.translate(380, 603 - 180); cx.scale(1, 0.18); cx.arc(0, 0, 170, 0, 2 * math.pi); cx.restore(); _o(cx, kg, 6, ENERGY)
    wind = 500 * ap(t, W(T, "f2", "спори", 1), 3.0)
    spores(cx, 380, 400, K(t, T, "f2", "спори"), t, 60, wind, fall=230)
    for j in range(3):
        g = ap(t, W(T, "f2", "спори") + 3 + j * 1.2, 2.0)
        if g > 0: mycelium(cx, 640 + j * 120, 603, 160, 1, g, 4, 50 + j, HYPHA, 3, aspect=0.5)
    tag(cx, "спори", 380, 170, K(t, T, "f2", "спори"), CAP, 32)
    tag(cx, "образуват се под шапката", 380, 670, ap(t, ts), CAP, 24)
    kpo = ap(t, tp - 0.2, 0.5)
    if kpo > 0:
        cx.new_path(); rrect(cx, 800, 170, 430, 420, 24); cx.set_source_rgba(1, 1, 1, 0.94 * kpo); cx.fill_preserve(); cx.set_source_rgba(*C_AN, kpo); cx.set_line_width(4); cx.stroke()
        ctext(cx, "ПОЛОВО", 1015, 220, 32, C_AN, kpo)
        m = ease(ap(t, W(T, "f2", "полови клетки"), 1.4))
        for sg, col in ((-1, (0.95, 0.80, 0.55)), (1, (0.75, 0.85, 0.98))):
            circle(cx, 1015 + sg * 120 * (1 - m), 330, 38, col, kpo); circle(cx, 1015 + sg * 120 * (1 - m), 330, 10, NUC, kpo, 0)
        if m >= 1: star(cx, 1015, 330, 30 * (0.7 + 0.3 * math.sin(t * 6)), ENERGY, kpo)
        tag(cx, "полови клетки", 1015, 400, K(t, T, "f2", "полови клетки"), C_AN, 22)
        ksl = K(t, T, "f2", "сливане")
        m2 = ease(ap(t, W(T, "f2", "сливане"), 1.4))
        if ksl > 0:
            for sg in (-1, 1):
                cx.new_path(); cx.move_to(1015 + sg * 200, 490); cx.line_to(1015 + sg * (20 + 140 * (1 - m2)), 490); cx.set_line_cap(1); cx.set_source_rgba(*mix(OUT, HYPHA, 0.5), ksl); cx.set_line_width(22); cx.stroke()
                cx.new_path(); cx.move_to(1015 + sg * 200, 490); cx.line_to(1015 + sg * (20 + 140 * (1 - m2)), 490); cx.set_source_rgba(*(0.95, 0.90, 0.78), ksl); cx.set_line_width(16); cx.stroke()
            if m2 >= 1: circle(cx, 1015, 490, 18, ENERGY, ksl * (0.6 + 0.4 * math.sin(t * 6)), 0)
            tag(cx, "сливане на две клетки", 1015, 550, ksl, C_AN, 22)

def icon_card(cx, x, y, k, s_, kind, t):
    if k <= 0: return
    w, h = 250, 120
    cx.new_path(); rrect(cx, x - w / 2, y - h / 2, w, h, 18); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*C_F, 0.7 * k); cx.set_line_width(3); cx.stroke()
    ix, iy = x - 72, y + 6
    if kind == 0: cx.new_path(); cx.rectangle(ix - 40, iy + 20, 80, 4); cx.set_source_rgba(*SOIL, k); cx.fill(); boletus(cx, ix, iy + 20, 60, k); mycelium(cx, ix, iy + 24, 60, k, 1, 3, 2, HYPHA, 2, aspect=0.5)
    elif kind == 1: beetle(cx, ix, iy, 48, k, 1)
    elif kind == 2:
        rnd = random.Random(4)
        for i in range(9): circle(cx, ix + rnd.uniform(-25, 25), iy + rnd.uniform(-22, 22), 7, GLYCO, k, 1.2)
    else: sun(cx, ix, iy - 4, 70, k, t); cross(cx, ix, iy - 4, 26, k, BAD, 6)
    lines = s_.split("|")
    for i, ln in enumerate(lines): text(cx, ln, x + 45, y + 8 + (i - (len(lines) - 1) / 2) * 26, 19, INK, k, "c")

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и разпредели")
    k = ap(t, T["s1"][0] - 0.2, 0.5)
    tag(cx, "Сега ти!", 640, 150, k, VIOLET, 30)
    ctext(cx, "общо с растенията", 210, 215, 26, C_PL, k); tree(cx, 210, 470, 170, k)
    ctext(cx, "общо с животните", 1070, 215, 26, C_AN, k); rabbit(cx, 1010, 290, 60, k); beetle(cx, 1130, 260, 40, k, 1)
    items = [("растат на|едно място", 0, "растат на едно", "растат", 0), ("хитин в|стената", 1, "хитин в", "хитинът", 1), ("гликоген|като запас", 2, "гликоген като", "гликогенът", 1), ("без собствена|храна", 3, "без собствена", "несамостойното", 1)]
    slot = 0
    for i, (s_, kind, w1, w2, g) in enumerate(items):
        kk = pop(K(t, T, "s1", w1, 0.5))
        x0, y0 = 640 + (i % 2 - 0.5) * 272, 270 + (i // 2) * 140
        if g == 0: x1, y1 = 210, 590
        else: x1, y1 = 1070, 360 + slot * 130; slot += 1
        m = ease(ap(t, W(T, "s2", w2), 0.8))
        if kk <= 0.01: continue
        cx.save(); cx.translate(lerp(x0, x1, m), lerp(y0, y1, m)); cx.scale(kk, kk); icon_card(cx, 0, 0, min(1, kk) if kk > 0 else 0, s_, kind, t); cx.restore()
        if m >= 1: check(cx, lerp(x0, x1, m) + 95, lerp(y0, y1, m) - 40, 26, ap(t, W(T, "s2", w2) + 0.8, 0.4))
    c0, c1 = T["s1"][1], T["s2"][0]
    kb = ap(t, W(T, "s1", "спри")) * (1 - ap(t, c1 - 0.2, 0.4))
    if kb > 0:
        cx.new_path(); rrect(cx, 450, 590, 380, 70, 35); cx.set_source_rgba(*VIOLET, kb); cx.fill()
        text(cx, "Спри и опитай сам", 665, 636, 28, WHITE, kb, "c")
        for dx in (0, 14): cx.new_path(); cx.rectangle(495 + dx, 610, 8, 30); cx.set_source_rgba(*WHITE, kb); cx.fill()
    countdown(cx, t, c0, c1, ap(t, c0 - 0.2) * (1 - ap(t, c1 - 0.2, 0.4)), 640, 520, 32)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "Да повторим")
    k = ap(t, T["x1"][0] - 0.2, 0.5)
    sky(cx, k, 420, 0.25); far_trees(cx, 420, k * 0.6, seed=6)
    km = K(t, T, "x1", "мицел", 1.0)
    soil(cx, 420, k, clear=0.55 * km); grass_line(cx, 420, k)
    mycelium(cx, 640, 425, 1100, k * km, ease(ap(t, W(T, "x1", "мицел"), 2.0)), 6, 61, HYPHA, 4, aspect=0.4)
    ksp = K(t, T, "x1", "спори")
    spores(cx, 640, 300, ksp, t, 40, 300, fall=130)
    kw = ap(t, W(T, "x1", "сега е") - 0.2, 0.4)
    boletus(cx, 640, 423, 190, k, wave=t * 6 * kw)
    kc = K(t, T, "x1", "царство", 0.6); castle(cx, 140, 400, 150 * pop(kc), 1, C_F, kc); tag(cx, "отделно царство", 150, 150, kc, C_F, 24)
    tag(cx, "мицел от хифи", 640, 670, km, C_F, 26)
    kh = K(t, T, "x1", "хитин", 0.6); beetle(cx, 1110, 300, 90 * pop(kh), 1, 1); tag(cx, "стена от хитин", 1110, 150, kh, CHITIN, 24)
    kg = K(t, T, "x1", "гликоген", 0.6)
    if kg > 0:
        rnd = random.Random(9)
        for i in range(14): circle(cx, 1100 + rnd.uniform(-60, 60), 560 + rnd.uniform(-40, 40), 8 * pop(kg), GLYCO, 1, 1.2)
        tag(cx, "запас гликоген", 1100, 650, kg, GLYCO, 24)
    ks = K(t, T, "x1", "сапрофитно", 0.6); log(cx, 370, 405, 200 * pop(ks), 1); bread(cx, 180, 560, 120 * pop(ks), 1, 1); tag(cx, "сапрофитно", 260, 650, ks, (0.55, 0.38, 0.15), 24)
    kp = K(t, T, "x1", "паразитно", 0.6); leaf(cx, 900, 330, 120 * pop(kp), 1, -0.4, LEAFG, 1); tag(cx, "паразитно", 900, 250, kp, BAD, 24)
    tag(cx, "главно спори", 400, 250, ksp, CAP, 24)
    if kw > 0:
        cx.save(); cx.translate(640, 165); sc = pop(kw); cx.scale(sc, sc)
        cx.new_path(); rrect(cx, -260, -44, 520, 80, 40); cx.set_source_rgba(*VIOLET, min(1, kw)); cx.fill(); text(cx, "Сега е твой ред!", 0, 14, 44, WHITE, min(1, kw), "c"); cx.restore()

SCENES = [(["a0"], scene_overture), (["m1"], scene_myth), (["b1", "b2"], scene_kingdom), (["c1", "c2"], scene_cell), (["d1", "d1b", "d2", "d3"], scene_myc), (["e1", "e2", "e3"], scene_food),
          (["f1", "f2"], scene_repro), (["s1", "s2"], scene_you), (["m2"], scene_reveal), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
