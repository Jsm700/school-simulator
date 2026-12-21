# Филмче „Условно наклонение“ (БЕЛ 7 кл., БГ Учебник, урок Е7) — v4: нарисуван герой (момче) с балончета, звукът от v3 непроменен
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from art import *
from lines import LINES

SUBJ, TITLE = "Български език и литература · 7. клас", "Условно наклонение"
at, W = make_sync(LINES)
C_IZ, C_POV, C_US = (0.20, 0.45, 0.85), (0.85, 0.40, 0.15), (0.50, 0.25, 0.80)

def sent(cx, parts, x, y, size, k, align="c"):
    """parts = [(текст, цвят или None, подчертан?)]"""
    if k <= 0: return
    full = "".join(p[0] for p in parts); w = text_w(cx, full, size)
    xx = x - w / 2 if align == "c" else x
    for s, col, ul in parts:
        ww = text_w(cx, s, size)
        if col and ul:
            cx.new_path(); cx.set_source_rgba(*col, 0.18 * k); rrect(cx, xx - 4, y - size * 0.95, ww + 8, size * 1.3, 8); cx.fill()
        text(cx, s, xx, y, size, col or INK, k)
        xx += ww

def panel(cx, x, y, w, h, k, fill=(1, 1, 1)):
    cx.new_path(); rrect(cx, x, y, w, h, 22); cx.set_source_rgba(*fill, 0.75 * k); cx.fill_preserve()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(3); cx.stroke()

def clip_rr(cx, x, y, w, h, r=16): cx.save(); cx.new_path(); rrect(cx, x, y, w, h, r); cx.clip()

# ---------- 0. Увертюра ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    k1 = ap(t, 0.3); k2 = ap(t, W(T, "a0", "бихте"))
    # лявата сценка: в клас, мечта за ваканция
    panel(cx, 60, 125, 560, 360, k1, (0.93, 0.96, 1.0))
    if k1 > 0:
        clip_rr(cx, 60, 125, 560, 360, 22)
        window(cx, 90, 150, 130, 110, k1)
        kd = ap(t, W(T, "a0", "ако имах"))
        look = (2, -3) if kd > 0 else (0, 0)
        person(cx, 200, 445, 0.9, k1, BOY, "smile" if kd > 0 else "neutral", look=look, arms={"r": dict(hand=(30, -40)), "l": dict(hand=(-30, -40))})
        desk(cx, 80, 420, 280, k1)
        book(cx, 310, 384, 50, k1, open_=False, col=C_IZ)
        dream(cx, 300, 140, 300, 190, (245, 300), kd)
        bed(cx, 330, 210, 190, kd, t)
        clock(cx, 560, 200, 24, ap(t, W(T, "a0", "до обед")), 12, 0)
        cx.restore()
    sent(cx, [("„Ако имах ваканция, ", None, 0), ("бих спал", C_US, 1), (" до обед.“", None, 0)], 340, 530, 26, ap(t, W(T, "a0", "ако имах")))
    # дясната сценка: на масата, учтива молба
    panel(cx, 660, 125, 560, 360, k2, (1.0, 0.96, 0.92))
    if k2 > 0:
        clip_rr(cx, 660, 125, 560, 360, 22)
        kg = ap(t, W(T, "a0", "всеки ден"), 1.2)
        hx, hy = lerp(-40, -122, kg), lerp(-22, -128, kg)
        person(cx, 1070, 455, 0.9, k2, DAD, "smile", look=(-3, 0), arms={"l": dict(hand=(hx, hy), bend=-1)})
        person(cx, 800, 465, 0.85, k2, BOY, "smile", look=(3, 0), arms={"r": dict(hand=(98, -88), bend=1)})
        cx.new_path(); rrect(cx, 680, 440, 520, 20, 6); cx.set_source_rgba(0.85, 0.55, 0.40, k2); cx.fill_preserve()
        cx.set_source_rgba(*INK, k2); cx.set_line_width(2.5); cx.stroke()
        for px in (760, 1130):
            cx.new_path(); cx.save(); cx.translate(px, 438); cx.scale(1, 0.3); cx.arc(0, 0, 44, 0, 2 * math.pi); cx.restore()
            cx.set_source_rgba(1, 1, 1, k2); cx.fill_preserve(); cx.set_source_rgba(*INK, k2); cx.set_line_width(2); cx.stroke()
        # солта: на масата → в ръката на бащата → към момчето
        sx = lerp(960, 1070 + 0.9 * hx, kg); sy = lerp(440, 455 + 0.9 * hy + 18, kg)
        salt(cx, sx, sy, k2)
        cx.restore()
        say(cx, 690, 140, 360, 62, "Бихте ли ми подали солта?", k2, C_US, 24, "l", (770, 240))
    topics(cx, t, ["какво е", "как се образува", "кога се използва"], 620,
           [ap(t, W(T, "a0", "какво е")), ap(t, W(T, "a0", "образува")), ap(t, W(T, "a0", "използва"))], INK, 28)

# ---------- 1. Трите наклонения ----------
def mini_fact(cx, x, y, k, t):
    person(cx, x + 90, y + 178, 0.68, k, BOY, "smile", look=(0, 3), arms={"r": dict(hand=(22, -92)), "l": dict(hand=(-22, -92))})
    book(cx, x + 90, y + 97, 64, k)
    check(cx, x + 190, y + 50, 18, k)

def mini_order(cx, x, y, k, t):
    cx.set_line_cap(1)
    for lw, c in ((22, INK), (17, DAD["shirt"])):
        cx.new_path(); cx.move_to(x - 10, y + 95); cx.line_to(x + 55, y + 80); cx.set_source_rgba(*c, k); cx.set_line_width(lw); cx.stroke()
    cx.new_path(); cx.arc(x + 60, y + 79, 9, 0, 2 * math.pi); cx.set_source_rgba(*SKIN, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.stroke()
    cx.new_path(); cx.move_to(x + 66, y + 77); cx.line_to(x + 82, y + 73); cx.set_source_rgba(*SKIN, k); cx.set_line_width(5); cx.stroke()
    say(cx, x + 4, y + 8, 120, 44, "Прочети!", k, C_POV, 20, "l", (x + 40, y + 70))
    person(cx, x + 180, y + 178, 0.68, k, BOY, "sulk", look=(-3, 0))

def mini_cond(cx, x, y, k, t):
    person(cx, x + 65, y + 178, 0.68, k, BOY, "think", look=(-2, 4), arms={"l": dict(hand=(0, -92), watch=True)})
    dream(cx, x + 125, y + 10, 104, 74, (x + 100, y + 50), k)
    book(cx, x + 177, y + 28, 54, k, dashed=True, col=C_US)

MOODS = [("изявително", "като факт", C_IZ, [("Прочетох книгата.", None, 0)], "изявително", "факт", mini_fact),
         ("повелително", "заповед", C_POV, [("Прочети книгата!", None, 0)], "повелително", "заповед", mini_order),
         ("условно", "възможно при условие", C_US, [("Ако имах време, ", None, 0), ("бих прочел", C_US, 1), (" книгата.", None, 0)], "условно", "условие", mini_cond)]
def scene_moods(cx, t, T):
    header(cx, SUBJ, TITLE, "Наклонението")
    ctext(cx, "Как говорещият представя действието?", 640, 175, 32, INK, ap(t, W(T, "b1", "представя")))
    for i, (name, how, col, parts, w1, w2, mini) in enumerate(MOODS):
        lid = "b2" if i == 2 else "b1"
        kk = ap(t, W(T, lid, w1) if i < 2 else W(T, "b2", "наклонението е условно")); y = 225 + i * 150
        card(cx, 100, y, 1080, 130, col, kk, 0.06)
        km = ap(t, W(T, lid, "прочетох") if i == 0 else (W(T, lid, "заповед") if i == 1 else W(T, "b2", "ако имах")))
        if km > 0:
            clip_rr(cx, 104, y + 4, 236, 122, 12); mini(cx, 108, y, km, t); cx.restore()
        text(cx, name, 360, y + 52, 32, col, kk); text(cx, how, 360, y + 92, 22, MUTED, ap(t, W(T, lid, w2)))
        sent(cx, parts, 905, y + 78, 28, ap(t, W(T, lid, "прочетох" if i == 0 else ("прочети" if i == 1 else "ако имах"))))

# ---------- 2. Сложни форми ----------
PERS = [("аз", "бих", "прочел", "аз бих"), ("ти", "би", "прочел", "ти би"), ("той, тя, то", "би", "прочел", "той би"),
        ("ние", "бихме", "прочели", "ние бихме"), ("вие", "бихте", "прочели", "вие бихте"), ("те", "биха", "прочели", "те биха")]

def scene_forms(cx, t, T):
    header(cx, SUBJ, TITLE, "Сложни форми")
    if t < T["c2"][0] - 0.2:
        kb = ap(t, W(T, "c1", "особени"))
        if kb > 0:
            puzzle(cx, 170, 190, 440, 320, C_US, kb, knob="r", r=34)
            ctext(cx, "особени форми на „съм“", 390, 245, 24, MUTED, kb)
            for i, s in enumerate(("бих", "би", "би", "бихме", "бихте", "биха")):
                kk = ap(t, W(T, "c1", "бих") + 0.35 * i); ctext(cx, s, 290 + (i % 2) * 200, 320 + (i // 2) * 60, 36, C_US, kk)
        kp = ap(t, W(T, "c1", "добавяме")); ks = ap(t, W(T, "c1", "причастие"), 0.7)
        if kp > 0:
            px = lerp(1280, 760, ease(kp)); px = lerp(px, 610, ks)
            puzzle(cx, px, 190, 440, 320, OK, kp, knob=None, notch="l", r=34)
            ctext(cx, "минало свършено", px + 230, 255, 26, OK, ap(t, W(T, "c1", "минало")))
            ctext(cx, "деятелно причастие", px + 230, 290, 26, OK, ap(t, W(T, "c1", "минало")))
            for i, s in enumerate(("прочел", "прочела", "прочели")): ctext(cx, s, px + 230, 365 + i * 45, 32, INK, ap(t, W(T, "c1", "прочел") + 0.4 * i))
            if ks >= 1:  # щрак
                f = max(0.0, 1 - (t - W(T, "c1", "причастие") - 0.7) / 0.6)
                if f > 0:
                    cx.new_path(); cx.arc(610, 350, 40 + 60 * (1 - f), 0, 2 * math.pi); cx.set_source_rgba(*ENERGY, f); cx.set_line_width(5); cx.stroke()
        sent(cx, [("бих", C_US, 1), (" ", None, 0), ("прочел", OK, 1)], 640, 590, 40, ap(t, W(T, "c1", "прочел") + 0.9))
        return
    # таблицата се пълни, докато момчето „говори“ от всяко лице
    cur = -1
    for i, (_, _, _, w) in enumerate(PERS):
        if t >= W(T, "c2", w) - 0.1: cur = i
    kb = ap(t, T["c2"][0] - 0.5)
    kf = ap(t, W(T, "c2", "той би") - 0.3); kt = ap(t, W(T, "c2", "те биха") - 0.3)
    # далечната групичка (те)
    for j, (dx, st) in enumerate(((0, LADY), (45, FRIEND), (90, DAD))):
        person(cx, 470 + dx, 420, 0.38, kt, dict(st), "smile", look=(-3, 0))
    pose = {}
    if cur == 0: pose = {"r": dict(hand=(-8, -92), finger=True)}
    elif cur == 1: pose = {"r": dict(hand=(75, -118), finger=-10, bend=1)}
    elif cur == 2: pose = {"r": dict(hand=(100, -108), finger=0, bend=1)}
    elif cur == 3: pose = {"r": dict(hand=(150, -130), bend=-1)}
    elif cur == 4: pose = {"r": dict(hand=(85, -95), finger=-20, bend=1), "l": dict(hand=(-85, -95), finger=-160, bend=-1)}
    elif cur == 5: pose = {"r": dict(hand=(85, -170), finger=-40, bend=1)}
    person(cx, 400, 600, 0.95, kf, FRIEND, "smile", look=(-3, 0) if cur < 5 else (3, -2))
    person(cx, 220, 600, 0.95, kb, BOY, "open" if cur >= 0 else "smile", look=(2, 0) if cur in (2, 3, 5) else (0, 0), arms=pose)
    if cur >= 0:
        p, aux, part, w = PERS[cur]
        ks = ap(t, W(T, "c2", w) - 0.1, 0.25)
        say(cx, 50, 240, 340, 66, f"{p.split(',')[0].capitalize()} {aux} {part}", ks, C_US, 27, "l", (200, 395))
    for i, (p, aux, part, w) in enumerate(PERS):
        kk = ap(t, W(T, "c2", w)); y = 165 + i * 60
        if i == cur:
            cx.new_path(); rrect(cx, 600, y - 4, 580, 52, 12); cx.set_source_rgba(*C_US, 0.13 * kk); cx.fill()
        text(cx, p, 820, y + 34, 32, MUTED, kk, "r"); text(cx, aux, 850, y + 34, 34, C_US, kk); text(cx, part, 1000, y + 34, 34, INK, kk)
    kr = ap(t, W(T, "c2", "по думичките"))
    if kr > 0:
        card(cx, 600, 545, 580, 120, C_US, kr, 0.08); ctext(cx, "Разпознава се по", 890, 592, 28, INK, kr); ctext(cx, "бих, би, бихме, бихте, биха", 890, 638, 28, C_US, kr)

# ---------- 3. Прости форми ----------
def scene_simple(cx, t, T):
    header(cx, SUBJ, TITLE, "Прости форми")
    ctext(cx, "прости форми", 640, 170, 34, C_US, ap(t, W(T, "d1", "прости")))
    for i, s in enumerate(("-ва-", "-ява-", "-а-")):
        kk = ap(t, W(T, "d1", "наставки") + 0.5 * i); card(cx, 250 + i * 290, 200, 200, 84, C_US, kk, 0.08); ctext(cx, s, 350 + i * 290, 256, 40, C_US, kk)
    items = (("редки", "редки"), ("в по-стари творби", "по-стари"), ("в разговорната реч", "разговорната"), ("изразяват готовност", "готовност"))
    for i, (s, w) in enumerate(items):
        kk = ap(t, W(T, "d1", w)); check(cx, 140, 355 + i * 72, 17, kk); text(cx, s, 175, 367 + i * 72, 30, INK, kk)
    kb = ap(t, W(T, "d1", "по-стари"))
    if kb > 0:
        book(cx, 700, 430, 110, kb, open_=False, old=True); book(cx, 760, 455, 100, kb, open_=False, old=True)
        ctext(cx, "стари книги", 735, 600, 22, MUTED, kb)
    kg = ap(t, W(T, "d1", "разговорната"))
    if kg > 0:
        bench(cx, 930, 600, 230, kg)
        person(cx, 1045, 600, 0.85, kg, GRANDPA, "smile", look=(-3, 0), legs=False, arms={"r": dict(hand=(40, -10)), "l": dict(hand=(-80, -110), finger=-120)})
        say(cx, 870, 335, 120, 56, "…", kg, INK, 34, "r", (985, 420))

# ---------- 4. Употреба ----------
def bus_bg(cx, x, y, w, h, k):
    cx.new_path(); rrect(cx, x, y, w, h, 22); cx.set_source_rgba(0.90, 0.92, 0.90, k); cx.fill()
    for i in range(3):
        cx.new_path(); rrect(cx, x + 25 + i * (w - 40) / 3, y + 25, (w - 40) / 3 - 20, 90, 12); cx.set_source_rgba(0.70, 0.86, 0.97, k); cx.fill_preserve()
        cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(3); cx.stroke()
    cx.new_path(); cx.rectangle(x, y + h - 40, w, 40); cx.set_source_rgba(0.55, 0.57, 0.60, k); cx.fill()
    cx.new_path(); cx.move_to(x + w - 50, y); cx.line_to(x + w - 50, y + h - 40); cx.set_source_rgba(0.95, 0.75, 0.15, k); cx.set_line_width(8); cx.stroke()

def scene_use(cx, t, T):
    header(cx, SUBJ, TITLE, "Кога се използва")
    if t < T["e2"][0] - 0.2:
        ctext(cx, "не винаги иска условие", 640, 160, 30, MUTED, ap(t, W(T, "e1", "не винаги")))
        kc = ap(t, 0.2)
        window(cx, 120, 200, 130, 110, kc)
        kw = ap(t, W(T, "e1", "желание"))
        person(cx, 330, 520, 0.95, kc, BOY, "yawn" if kw <= 0 else "smile", look=(3, -3), legs=False, arms={"l": dict(hand=(-6, -145))} if kw <= 0 else {"r": dict(hand=(30, -40)), "l": dict(hand=(-30, -40))})
        desk(cx, 190, 480, 280, kc)
        dream(cx, 540, 185, 520, 270, (410, 330), kw)
        beach(cx, 560, 205, 480, 230, kw, t)
        ctext(cx, "желание", 820, 525, 44, C_US, kw)
        sent(cx, [("„", None, 0), ("Би било", C_US, 1), (" чудесно вече да сме във ваканция.“", None, 0)], 820, 610, 28, ap(t, W(T, "e1", "би било")))
        return
    ctext(cx, "учтивост в официалното общуване", 640, 160, 30, INK, ap(t, W(T, "e2", "официалното")))
    k1 = ap(t, W(T, "e2", "отместете се")); k2 = ap(t, W(T, "e2", "бихте ли"))
    for (px, kk, rude) in ((80, k1, True), (680, k2, False)):
        if kk <= 0: continue
        clip_rr(cx, px, 185, 520, 370, 22); bus_bg(cx, px, 185, 520, 370, kk)
        if rude:
            person(cx, px + 330, 470, 0.9, kk, LADY, "frown", look=(-3, 0), arms={"r": dict(hand=(-22, -80)), "l": dict(hand=(22, -76))})
            person(cx, px + 120, 485, 0.75, kk, BOY, "frown", look=(3, 0), arms={"r": dict(hand=(85, -100), finger=0)})
        else:
            km = ap(t, W(T, "e2", "бихте ли") + 1.8, 1.2)
            person(cx, px + lerp(330, 415, km), 470, 0.9, kk, LADY, "smile", look=(-3, 0), arms={"r": dict(hand=(60, -60))} if km > 0 else {})
            person(cx, px + lerp(120, 260, km), 485, 0.75, kk, BOY, "smile", look=(3, 0))
        cx.restore()
        cx.new_path(); rrect(cx, px, 185, 520, 370, 22); cx.set_source_rgba(*LINE, kk); cx.set_line_width(3); cx.stroke()
    say(cx, 100, 200, 250, 64, "Отместете се!", k1, C_POV, 30, "l", (190, 300))
    say(cx, 700, 200, 320, 88, "Бихте ли се отместили малко?", k2, C_US, 26, "l", (790, 300))
    ctext(cx, "рязко", 340, 610, 30, C_POV, k1)
    kd = ap(t, W(T, "e2", "деликатно"))
    ctext(cx, "деликатно и скромно", 920, 610, 30, OK, kd)
    if kd > 0: check(cx, 920, 665, 22, kd)

# ---------- 5. Коя форма с кое лице ----------
def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Коя форма с кое лице")
    ctext(cx, "Коя форма отива с всяко лице?", 640, 175, 34, INK, ap(t, T["i1"][0]))
    # момчето „говори“ от всяко лице: жест + балонче + оцветен ред
    PH = [("с аз", 0, "Аз бих!", {"r": dict(hand=(-8, -92), finger=True)}),
          ("с ти", 1, "Ти би!", {"r": dict(hand=(75, -118), finger=-10, bend=1)}),
          ("той", 1, "Той би!", {"r": dict(hand=(100, -108), finger=0, bend=1)}),
          ("ти би искал", 1, "Ти би!", {"r": dict(hand=(75, -118), finger=-10, bend=1)}),
          ("с ние", 2, "Ние бихме!", {"r": dict(hand=(118, -118), bend=-1)}),
          ("с вие", 3, "Вие бихте!", {"r": dict(hand=(85, -95), finger=-20, bend=1), "l": dict(hand=(-85, -95), finger=-160, bend=-1)}),
          ("с те", 4, "Те биха!", {"r": dict(hand=(62, -198), finger=-15, bend=1)})]
    cur = -1
    for j, ph in enumerate(PH):
        if t >= W(T, "i2", ph[0]) - 0.1: cur = j
    kf = ap(t, W(T, "i2", "той") - 0.2); kt = ap(t, W(T, "i2", "с те") - 0.2)
    for dx, st in ((0, LADY), (42, FRIEND), (84, DAD)):
        person(cx, 445 + dx, 480, 0.36, kt, dict(st), "smile", look=(-3, 0))
    person(cx, 335, 610, 0.95, kf, FRIEND, "smile", look=(3, -2) if kt > 0 else (-3, 0))
    if cur < 0:
        person(cx, 190, 610, 0.95, ap(t, 0.2), BOY, "think", look=(3, -3), arms={"r": dict(hand=(8, -128))})
    else:
        w, row, txt, arms = PH[cur]
        look = (3, 0) if cur in (2, 4) else ((3, -3) if cur == 6 else (0, 0))
        person(cx, 190, 610, 0.95, 1, BOY, "open", look=look, arms=arms)
        ks = ap(t, W(T, "i2", w) - 0.1, 0.25)
        say(cx, 60, 250, 250, 64, txt, ks, C_US, 30, "l", (170, 395))
    rows = [("аз", "бих", "Аз бих искал.", "с аз"), ("ти, той, тя, то", "би", "Ти би искал.", "с ти"), ("ние", "бихме", "", "с ние"), ("вие", "бихте", "", "с вие"), ("те", "биха", "", "с те")]
    if cur >= 0:
        hr = PH[cur][1]; kh = ap(t, W(T, "i2", PH[cur][0]) - 0.1, 0.25)
        bx = 640 - text_w(cx, rows[hr][0], 32) - 30
        cx.new_path(); cx.set_source_rgba(*C_US, 0.15 * kh); rrect(cx, bx, 230 + hr * 72, 1180 - bx, 64, 14); cx.fill()
    for i, (p, f, ex, w) in enumerate(rows):
        kk = ap(t, W(T, "i2", w)); y = 272 + i * 72
        text(cx, p, 640, y, 32, MUTED, kk, "r"); text(cx, f, 670, y, 36, C_US, kk); text(cx, ex, 850, y, 30, INK, kk)

# ---------- 6. Спри и реши ----------
def picto(cx, kind, x, y, k, col):
    if k <= 0: return
    if kind == 0:  # календар
        cx.new_path(); rrect(cx, x - 22, y - 20, 44, 42, 6); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*col, k); cx.set_line_width(3); cx.stroke()
        cx.new_path(); cx.rectangle(x - 22, y - 20, 44, 12); cx.set_source_rgba(*col, k); cx.fill()
        for dx in (-10, 10): cx.new_path(); cx.move_to(x + dx, y - 26); cx.line_to(x + dx, y - 14); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
        for i in range(3):
            for j in range(2): cx.new_path(); cx.rectangle(x - 14 + i * 11, y - 2 + j * 10, 6, 6); cx.set_source_rgba(*col, 0.6 * k); cx.fill()
    elif kind == 1:  # пунктирно балонче
        cx.new_path(); rrect(cx, x - 26, y - 22, 52, 36, 14); cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve()
        cx.set_source_rgba(*col, k); cx.set_line_width(3); cx.set_dash([6, 4]); cx.stroke(); cx.set_dash([])
        for dx, dy, r in ((-18, 20, 4), (-25, 27, 2.5)):
            cx.new_path(); cx.arc(x + dx, y + dy, r, 0, 2 * math.pi); cx.set_source_rgba(*col, k); cx.fill()
    else:  # удивителен знак — заповед
        cx.new_path(); cx.arc(x, y, 22, 0, 2 * math.pi); cx.set_source_rgba(*col, k); cx.fill()
        text(cx, "!", x, y + 12, 34, (1, 1, 1), k, "c")

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    ctext(cx, "Кое изречение е с условно наклонение?", 640, 180, 32, INK, ap(t, W(T, "s1", "кое")))
    kb = ap(t, 0.2); kans = ap(t, c1)
    person(cx, 160, 610, 1.0, kb, BOY, "smile" if kans > 0 else "think", look=(3, -3) if kans <= 0 else (3, 0),
           arms={"r": dict(hand=(8, -128))} if kans <= 0 else {"r": dict(hand=(95, -120), finger=-10)})
    opts = [("1. Утре ще дойда.", "първо", "изявително", C_IZ, "първото"), ("2. Утре бих дошъл.", "второ", "условно", C_US, "второто"), ("3. Ела утре!", "трето", "повелително", C_POV, "третото")]
    for i, (s, w, lab, col, w2) in enumerate(opts):
        kk = ap(t, W(T, "s1", w)); y = 240 + i * 110
        hi = ap(t, W(T, "s2", w2))
        card(cx, 320, y, 800, 90, col if hi > 0 else INK, kk, 0.04 + 0.1 * hi)
        text(cx, s, 355, y + 58, 34, INK, kk); text(cx, lab, 1010, y + 58, 26, col, hi, "r")
        picto(cx, i, 1065, y + 45, hi, col)
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1180, 640)

# ---------- 7. Обобщение ----------
def icon(cx, i, x, y, k):
    if i == 0:
        dream(cx, x - 42, y - 34, 84, 56, (x - 40, y + 34), k); book(cx, x, y - 22, 44, k, dashed=True, col=C_US)
    elif i == 1:
        puzzle(cx, x - 44, y - 26, 44, 52, C_US, k, knob="r", r=10); puzzle(cx, x, y - 26, 44, 52, OK, k, knob=None, notch="l", r=10)
    else:
        clip_rr(cx, x - 50, y - 44, 100, 88, 14)
        if i == 2: person(cx, x, y + 90, 0.5, k, LADY, "smile")
        else: person(cx, x, y + 80, 0.55, k, BOY, "smile", arms={"r": dict(hand=(-8, -92), finger=True)})
        cx.restore()

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("Значение", "действие, възможно при условие", C_US, "представя"), ("Форми", "бих, би, бихме, бихте, биха + причастие", INK, "образува"),
            ("Употреба", "желание и учтивост", OK, "изразява"), ("Запомни", "с „аз“ — винаги бих", BAD, "винаги")]
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, "x1", w)); y = 140 + i * 104; h = 92
        cx.new_path(); cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 250, y, 900, h, 16); cx.fill()
        icon(cx, i, 175, y + h / 2, kk)
        text(cx, a, 285, y + h / 2 + 11, 30, col, kk); text(cx, b, 1115, y + h / 2 + 9, 24, INK, kk, "r")
    ctext(cx, "Сега е твой ред!", 640, 650, 60, VIOLET, ap(t, W(T, "x1", "сега")))

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_moods), (["c1", "c2"], scene_forms), (["d1"], scene_simple), (["e1", "e2"], scene_use),
          (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
