# Филмче „Натриев хидроксид. Натриева основа“ (химия 7 кл., Булвест)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
# Формулите се показват само на екрана (гласът ги назовава с думи).
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES

SUBJ, TITLE = "Химия и опазване на околната среда · 7. клас", "Натриев хидроксид. Натриева основа"
at, W = make_sync(LINES)
GLASS = (0.80, 0.88, 0.95); WATER = (0.82, 0.92, 0.99)
VIOL = (0.55, 0.35, 0.70); LBLUE = (0.25, 0.40, 0.85); CRIM = (0.85, 0.10, 0.45); REDC = (0.88, 0.20, 0.20); UNIV = (0.40, 0.30, 0.80)
NA_C = (0.85, 0.55, 0.20); OH_C = (0.30, 0.55, 0.85)

def tube(cx, x, y, k, liquid=WATER, level=0.55, h=220, w=56, label=""):
    """епруветка, y = горният ръб"""
    if k <= 0: return
    cx.new_path(); cx.move_to(x - w / 2, y); cx.line_to(x - w / 2, y + h - w / 2); cx.arc_negative(x, y + h - w / 2, w / 2, math.pi, 0); cx.line_to(x + w / 2, y)
    cx.set_source_rgba(1, 1, 1, 0.6 * k); cx.fill_preserve()
    ly = y + h * (1 - level)
    cx.save(); cx.clip(); cx.set_source_rgba(*liquid, 0.9 * k); cx.rectangle(x - w, ly, 2 * w, h); cx.fill(); cx.restore()
    cx.new_path(); cx.move_to(x - w / 2, y); cx.line_to(x - w / 2, y + h - w / 2); cx.arc_negative(x, y + h - w / 2, w / 2, math.pi, 0); cx.line_to(x + w / 2, y)
    cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(3); cx.stroke()
    if label: ctext(cx, label, x, y + h + 40, 20, INK, k)

def beaker(cx, x, y, w, h, k, liquid=WATER, level=0.6):
    if k <= 0: return
    cx.new_path(); cx.rectangle(x - w / 2, y + h * (1 - level), w, h * level); cx.set_source_rgba(*liquid, 0.9 * k); cx.fill()
    cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(3); cx.move_to(x - w / 2 - 8, y); cx.line_to(x - w / 2, y + 8); cx.line_to(x - w / 2, y + h); cx.line_to(x + w / 2, y + h); cx.line_to(x + w / 2, y); cx.stroke()

def granules(cx, x, y, k, n=26, spread=150, wet=0.0, seed=3):
    if k <= 0: return
    rnd = random.Random(seed)
    for i in range(n):
        gx = x + (rnd.random() - 0.5) * spread; gy = y + (rnd.random() - 0.5) * spread * 0.3; r = 8 + rnd.random() * 4
        cx.new_path(); cx.set_source_rgba(*mix((1, 1, 1), (0.86, 0.93, 0.98), wet), k); cx.arc(gx, gy, r, 0, 2 * math.pi); cx.fill_preserve()
        cx.set_source_rgba(*INK, 0.35 * k); cx.set_line_width(1.5); cx.stroke()
        if wet > 0:
            cx.new_path(); cx.set_source_rgba(0.5, 0.7, 0.95, 0.7 * wet * k); cx.arc(gx + r * 0.4, gy - r * 0.4, r * 0.3, 0, 2 * math.pi); cx.fill()

def dish(cx, x, y, w, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*GLASS, 0.7 * k); cx.save(); cx.translate(x, y); cx.scale(w / 2, 22); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def hazard(cx, x, y, s, k):
    """ромб с червен кант — знак за разяждащо вещество (схематично: капки върху ръка и плоскост)"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(math.pi / 4)
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, -s / 2, -s / 2, s, s, 6); cx.fill()
    cx.set_source_rgba(0.85, 0.10, 0.10, k); cx.set_line_width(s * 0.08); rrect(cx, -s / 2, -s / 2, s, s, 6); cx.stroke(); cx.restore()
    cx.set_source_rgba(*INK, k)
    for dx in (-0.18, 0.12):
        cx.new_path(); cx.arc(x + dx * s, y - 0.12 * s, 0.05 * s, 0, 2 * math.pi); cx.fill()
    cx.rectangle(x - 0.3 * s, y + 0.1 * s, 0.25 * s, 0.08 * s); cx.fill(); cx.rectangle(x + 0.05 * s, y + 0.1 * s, 0.25 * s, 0.08 * s); cx.fill()
    for dx in (-0.25, -0.08, 0.1, 0.25):
        cx.new_path(); cx.arc(x + dx * s, y + 0.25 * s, 0.025 * s, 0, 2 * math.pi); cx.fill()

def goggles(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.20, 0.45, 0.70, k); cx.set_line_width(5)
    for dx in (-0.22, 0.22): cx.new_path(); cx.arc(x + dx * s, y, 0.18 * s, 0, 2 * math.pi); cx.stroke()
    cx.move_to(x - 0.04 * s, y); cx.line_to(x + 0.04 * s, y); cx.stroke()

def glove(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.30, 0.65, 0.45, k); rrect(cx, x - 0.25 * s, y - 0.1 * s, 0.5 * s, 0.5 * s, 0.1 * s); cx.fill()
    for i in range(4): rrect(cx, x - 0.24 * s + i * 0.125 * s, y - 0.45 * s, 0.1 * s, 0.4 * s, 0.05 * s); cx.fill()

def soap(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.95, 0.80, 0.85, k); rrect(cx, x - 0.45 * s, y - 0.2 * s, 0.9 * s, 0.4 * s, 0.15 * s); cx.fill()
    for i, (dx, dy, r) in enumerate(((0.3, -0.35, 0.1), (0.45, -0.5, 0.07), (0.15, -0.55, 0.06))):
        cx.new_path(); cx.set_source_rgba(0.70, 0.80, 0.95, k); cx.set_line_width(2); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); cx.stroke()

def bottle(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.95, 0.70, 0.20, k); rrect(cx, x - 0.25 * s, y - 0.35 * s, 0.5 * s, 0.75 * s, 0.08 * s); cx.fill()
    cx.set_source_rgba(0.85, 0.20, 0.20, k); rrect(cx, x - 0.1 * s, y - 0.5 * s, 0.2 * s, 0.17 * s, 4); cx.fill()
    hazard(cx, x, y + 0.05 * s, 0.28 * s, k)

def factory(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.55, 0.57, 0.62, k)
    cx.move_to(x - 0.5 * s, y + 0.3 * s); cx.line_to(x - 0.5 * s, y - 0.1 * s); cx.line_to(x - 0.2 * s, y + 0.05 * s); cx.line_to(x - 0.2 * s, y - 0.1 * s); cx.line_to(x + 0.1 * s, y + 0.05 * s); cx.line_to(x + 0.1 * s, y - 0.5 * s)
    cx.line_to(x + 0.25 * s, y - 0.5 * s); cx.line_to(x + 0.25 * s, y - 0.1 * s); cx.line_to(x + 0.5 * s, y - 0.1 * s); cx.line_to(x + 0.5 * s, y + 0.3 * s); cx.close_path(); cx.fill()

def ion(cx, x, y, r, col, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    ctext(cx, s, x, y + r * 0.3, r * 0.8, WHITE, k)

def drop(cx, x, y, s, k, col=(0.75, 0.85, 0.95)):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.move_to(x, y - 0.5 * s); cx.curve_to(x + 0.4 * s, y, x + 0.35 * s, y + 0.4 * s, x, y + 0.4 * s); cx.curve_to(x - 0.35 * s, y + 0.4 * s, x - 0.4 * s, y, x, y - 0.5 * s); cx.fill()

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    kn = ap(t, W(T, "a0", "предишния"))
    ctext(cx, "2Na + 2H₂O → 2NaOH + H₂↑", 640, 190, 36, INK, kn)
    kh = ap(t, W(T, "a0", "натриев хидроксид"))
    if kh > 0:
        x0, tw, pos = eq(cx, [("2Na + 2H₂O → ", {"a": 0}), ("2NaOH", {"a": 0}), (" + H₂↑", {"a": 0})], 640, 190, 36, t, gap=0)
        xx, ww = pos[1]; cx.set_source_rgba(*BAD, kh); cx.set_line_width(4); rrect(cx, xx - 8, 155, ww + 16, 48, 10); cx.stroke()
    for i, (fn, s, w) in enumerate(((soap, "сапун", "сапун"), (bottle, "препарати за канали", "канали"), (factory, "заводи", "заводи"))):
        kk = ap(t, W(T, "a0", w)); card(cx, 170 + i * 330, 250, 280, 220, INK, kk, 0.04); fn(cx, 310 + i * 330, 350, 140, kk); ctext(cx, s, 310 + i * 330, 450, 22, INK, kk)
    topics(cx, t, ["какво е", "защо внимателно", "как го разпознаваме"], 590, [ap(t, W(T, "a0", "какво е")), ap(t, W(T, "a0", "внимателно")), ap(t, W(T, "a0", "разпознаем"))], INK, 28)

def scene_props(cx, t, T):
    header(cx, SUBJ, TITLE, "Свойства")
    if t < T["b3"][0] - 0.2:
        k = ap(t, T["b1"][0]); wet = ap(t, W(T, "b2", "овлажняват"), 2.5)
        dish(cx, 360, 420, 340, k); granules(cx, 360, 400, k, 30, 220, wet)
        ctext(cx, "NaOH", 360, 230, 50, INK, k); ctext(cx, "бяло кристално вещество", 360, 520, 24, INK, ap(t, W(T, "b1", "бяло")))
        ctext(cx, "гранули, люспи", 360, 560, 22, MUTED, ap(t, W(T, "b1", "гранули")))
        ctext(cx, "„сода каустик“", 360, 610, 28, ACCENT, ap(t, W(T, "b1", "сода")))
        if wet > 0:
            rnd = random.Random(4)
            for i in range(10):
                f = (t * 0.4 + rnd.random()) % 1; x = 260 + rnd.random() * 200; y = lerp(250, 380, f)
                drop(cx, x, y, 14, wet * (1 - f) * 0.8)
            text(cx, "поема влага от въздуха", 660, 230, 28, BLUE, wet)
        ctext(cx, "хигроскопично", 900, 310, 40, VIOLET, ap(t, W(T, "b2", "хигроскопично")))
        kj = ap(t, W(T, "b2", "плътно"))
        if kj > 0:
            cx.set_source_rgba(*GLASS, 0.6 * kj); rrect(cx, 700, 420, 120, 140, 14); cx.fill(); cx.set_source_rgba(0.40, 0.30, 0.20, kj); rrect(cx, 690, 405, 140, 26, 6); cx.fill()
            granules(cx, 760, 530, kj, 12, 80, 0, 7); text(cx, "плътно затворен съд", 850, 500, 26, INK, kj)
        return
    k = ap(t, T["b3"][0]); diss = ap(t, W(T, "b3", "разтваря"), 2.0)
    beaker(cx, 500, 250, 260, 300, k, WATER, 0.65)
    granules(cx, 500, lerp(330, 500, diss), k * (1 - diss), 14, 120, 0, 9)
    kh = ap(t, W(T, "b3", "затопля"))
    if kh > 0:
        for i in range(3):
            x = 450 + i * 50; cx.set_source_rgba(*BAD, kh * 0.7); cx.set_line_width(4); cx.move_to(x, 240)
            for j in range(6): cx.line_to(x + (8 if j % 2 else -8), 240 - (j + 1) * 14 - ((t * 30) % 14))
            cx.stroke()
        text(cx, "разтворът се затопля", 720, 380, 32, BAD, kh)
    text(cx, "разтваря се много добре", 720, 320, 28, INK, ap(t, W(T, "b3", "разтваря")))
    text(cx, "епруветката е топла", 720, 440, 26, MUTED, ap(t, W(T, "b3", "топла")))

def scene_base(cx, t, T):
    header(cx, SUBJ, TITLE, "Натриева основа")
    k = ap(t, T["c1"][0])
    beaker(cx, 300, 230, 220, 280, k, WATER, 0.6); ctext(cx, "NaOH + вода", 300, 560, 26, INK, k)
    defbox(cx, "Водният разтвор на натриевия хидроксид се нарича натриева основа.", 600, ap(t, W(T, "c1", "нарича")), BLUE, 26, 100, 1080) if False else None
    ctext(cx, "= натриева основа", 300, 600, 32, BLUE, ap(t, W(T, "c1", "основа")))
    kr = ap(t, W(T, "c1", "разяжда"))
    text(cx, "разяжда кожата,", 560, 260, 30, BAD, kr); text(cx, "тъканите, хартията", 560, 300, 30, BAD, kr)
    hazard(cx, 700, 430, 120, ap(t, W(T, "c1", "знак")))
    text(cx, "разяждащо вещество", 790, 440, 24, INK, ap(t, W(T, "c1", "знак")))
    goggles(cx, 880, 580, 110, ap(t, W(T, "c1", "очила"))); glove(cx, 1080, 590, 110, ap(t, W(T, "c1", "ръкавици")))
    ctext(cx, "очила", 880, 650, 22, INK, ap(t, W(T, "c1", "очила"))); ctext(cx, "ръкавици", 1080, 650, 22, INK, ap(t, W(T, "c1", "ръкавици")))

IND = [("лакмус", VIOL, LBLUE, "виолетов → син", "лакмус"), ("фенолфталеин", (0.95, 0.96, 0.98), CRIM, "безцветен → малиновочервен", "фенолфталеин"), ("универсален", (0.95, 0.85, 0.40), UNIV, "→ синьо-виолетов", "универсалният")]
def scene_ions(cx, t, T):
    header(cx, SUBJ, TITLE, "Йони и индикатори")
    if t < T["d2"][0] - 0.2:
        k = ap(t, T["d1"][0]); sp = ap(t, W(T, "d1", "разпада"), 1.5)
        beaker(cx, 400, 220, 420, 360, k, WATER, 0.8)
        rnd = random.Random(2)
        for i in range(5):
            x = 260 + i * 70; y = 360 + rnd.random() * 120
            ion(cx, x - 24 - 10 * sp, y - 40 * sp, 24, NA_C, "Na⁺", k); ion(cx, x + 24 + 10 * sp, y + 40 * sp, 24, OH_C, "OH⁻", k)
        ctext(cx, "NaOH → Na⁺ + OH⁻", 930, 330, 42, INK, ap(t, W(T, "d1", "разпада")))
        text(cx, "положителен натриев йон", 760, 410, 24, NA_C, ap(t, W(T, "d1", "положителен")))
        text(cx, "отрицателен хидроксиден йон", 760, 450, 24, OH_C, ap(t, W(T, "d1", "отрицателен")))
        ctext(cx, "дисоциация", 930, 540, 44, VIOLET, ap(t, W(T, "d1", "дисоциация")))
        return
    ctext(cx, "OH⁻ променят цвета на индикаторите", 640, 175, 30, OH_C, ap(t, T["d2"][0]))
    for i, (name, c0, c1, s, w) in enumerate(IND):
        kk = ap(t, W(T, "d2", w)); ch = ap(t, W(T, "d2", w) + 1.0, 1.2)
        x = 290 + i * 350
        tube(cx, x, 230, kk, mix(c0, c1, ch), 0.55, 240, 70)
        ctext(cx, name, x, 520, 26, INK, kk); ctext(cx, s, x, 560, 22, mix(INK, c1, 0.6), ch * kk)
    ctext(cx, "основна среда", 640, 650, 32, UNIV, ap(t, W(T, "d2", "основна")))

def scene_react(cx, t, T):
    header(cx, SUBJ, TITLE, "Реакции")
    if t < T["e2"][0] - 0.2:
        k = ap(t, T["e1"][0]); pk = ap(t, W(T, "e1", "малинова")); fade_c = ap(t, W(T, "e1", "изчезва"), 0.8)
        col = mix(mix(WATER, CRIM, pk), WATER, fade_c)
        tube(cx, 320, 220, k, col, 0.5 + 0.15 * ap(t, W(T, "e1", "добавяме"), 3), 300, 90)
        kd = ap(t, W(T, "e1", "добавяме")) * (1 - fade_c)
        if kd > 0:
            for i in range(2):
                f = (t * 1.2 + i * 0.5) % 1; drop(cx, 320, lerp(150, 330, f), 20, kd * (1 - f))
            text(cx, "HCl", 380, 170, 28, REDC, kd)
        ctext(cx, "+ фенолфталеин", 320, 590, 22, CRIM, pk)
        ke = ap(t, W(T, "e1", "неутрализирали"))
        ctext(cx, "NaOH + HCl → NaCl + H₂O", 830, 330, 40, INK, ke)
        ctext(cx, "основа + киселина → сол + вода", 830, 390, 28, OK, ap(t, W(T, "e1", "готварска")))
        return
    defbox(cx, "Неутрализация — реакцията между основа и киселина, при която се получават сол и вода.", 140, ap(t, W(T, "e2", "запиши")), OK, 28)
    ctext(cx, "NaOH + HCl → NaCl + H₂O", 640, 330, 38, INK, ap(t, T["e2"][0]))
    ke = ap(t, T["e3"][0])
    ctext(cx, "+ въглероден диоксид от въздуха:", 640, 450, 26, MUTED, ke)
    ctext(cx, "2NaOH + CO₂ → Na₂CO₃ + H₂O", 640, 510, 38, INK, ap(t, W(T, "e3", "получават")))
    ctext(cx, "натриев карбонат + вода", 640, 555, 24, BLUE, ap(t, W(T, "e3", "карбонат")))
    ctext(cx, "→ съдът да е затворен", 640, 630, 28, ACCENT, ap(t, W(T, "e3", "затворен")))

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, at(T, "i1", 0.3)); kw = ap(t, T["i2"][0])
    text(cx, "Някой е записал:", 140, 180, 26, MUTED, k)
    eq(cx, [("„В основа лакмусът става червен.“", {"strike": ap(t, at(T, "i2", 0.02))})], 640, 260, 40, t)
    ctext(cx, "Грешно!", 640, 345, 56, BAD, kw)
    ka = ap(t, W(T, "i2", "киселина")); kb = ap(t, W(T, "i2", "в основа"))
    tube(cx, 470, 380, ka, REDC, 0.55, 200, 60); ctext(cx, "киселина", 470, 640, 24, REDC, ka)
    tube(cx, 810, 380, kb, LBLUE, 0.55, 200, 60); ctext(cx, "основа", 810, 640, 24, LBLUE, kb)
    ctext(cx, "основа → син лакмус", 640, 700, 30, LBLUE, ap(t, W(T, "i2", "запомни")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    k = ap(t, W(T, "s1", "епруветка"))
    ans = ap(t, W(T, "s2", "малиновочервен")); clear = ap(t, W(T, "s2", "обезцветява"), 1.0)
    tube(cx, 330, 200, k, mix(mix(WATER, (0.93, 0.93, 0.95), 1 - ans), WATER, clear) if ans < 1 else mix(CRIM, WATER, clear), 0.55, 300, 90)
    ctext(cx, "натриева основа + фенолфталеин", 330, 590, 22, INK, k)
    text(cx, "1. Какъв е цветът?", 600, 260, 30, INK, ap(t, W(T, "s1", "цветът")))
    text(cx, "2. А ако добавим солна киселина?", 600, 320, 30, INK, ap(t, W(T, "s1", "добавим")))
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1150, 620)
    text(cx, "1. малиновочервен", 600, 420, 30, CRIM, ans)
    text(cx, "2. обезцветява се — неутрализация", 600, 480, 30, OK, clear)
    text(cx, "сол + вода", 640, 530, 26, MUTED, ap(t, W(T, "s2", "сол")))

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("NaOH", "бяло, хигроскопично", INK, "бяло"), ("Натриева основа", "разяжда — очила и ръкавици", BAD, "разяжда"),
                          ("Индикатори", "лакмус → син, фенолфталеин → малинов", LBLUE, "лакмуса"), ("С киселина", "сол + вода", OK, "киселина")])

SCENES = [(["a0"], scene_overture), (["b1", "b2", "b3"], scene_props), (["c1"], scene_base), (["d1", "d2"], scene_ions), (["e1", "e2", "e3"], scene_react),
          (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
