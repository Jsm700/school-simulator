# Филмче „Условно наклонение“ (БЕЛ 7 кл., БГ Учебник, урок Е7)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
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

def speech(cx, x, y, w, h, s, k, col=INK, size=28):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); rrect(cx, x, y, w, h, 22); cx.fill()
    cx.move_to(x + 40, y + h); cx.line_to(x + 30, y + h + 26); cx.line_to(x + 70, y + h); cx.close_path(); cx.fill()
    cx.set_source_rgba(*col, 0.6 * k); cx.set_line_width(3); rrect(cx, x, y, w, h, 22); cx.stroke()
    ls = wrap(cx, s, w - 40, size)
    for i, ln in enumerate(ls): text(cx, ln, x + w / 2, y + h / 2 + size * 0.35 + (i - (len(ls) - 1) / 2) * (size + 8), size, col, k, "c")

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    speech(cx, 120, 170, 500, 120, "„Ако имах ваканция, бих спал до обед.“", ap(t, W(T, "a0", "ако имах")), INK, 26)
    speech(cx, 660, 250, 500, 120, "„Бихте ли ми подали солта?“", ap(t, W(T, "a0", "бихте")), INK, 26)
    ctext(cx, "всеки ден", 640, 450, 30, MUTED, ap(t, W(T, "a0", "всеки ден")))
    topics(cx, t, ["какво е", "как се образува", "кога се използва"], 580, [ap(t, W(T, "a0", "какво е")), ap(t, W(T, "a0", "образува")), ap(t, W(T, "a0", "използва"))], INK, 28)

MOODS = [("изявително", "като факт", C_IZ, [("Прочетох книгата.", None, 0)], "изявително", "факт"),
         ("повелително", "заповед", C_POV, [("Прочети книгата!", None, 0)], "повелително", "заповед"),
         ("условно", "възможно при условие", C_US, [("Ако имах време, ", None, 0), ("бих прочел", C_US, 1), (" книгата.", None, 0)], "условно", "условие")]
def scene_moods(cx, t, T):
    header(cx, SUBJ, TITLE, "Наклонението")
    ctext(cx, "Как говорещият представя действието?", 640, 175, 32, INK, ap(t, W(T, "b1", "представя")))
    for i, (name, how, col, parts, w1, w2) in enumerate(MOODS):
        lid = "b2" if i == 2 else "b1"
        kk = ap(t, W(T, lid, w1) if i < 2 else W(T, "b2", "наклонението е условно")); y = 230 + i * 150
        card(cx, 100, y, 1080, 125, col, kk, 0.06)
        text(cx, name, 130, y + 48, 32, col, kk); text(cx, how, 130, y + 88, 22, MUTED, ap(t, W(T, lid, w2)))
        sent(cx, parts, 780, y + 75, 30, ap(t, W(T, lid, "прочетох" if i == 0 else ("прочети" if i == 1 else "ако имах"))))

PERS = [("аз", "бих", "прочел", "аз бих"), ("ти", "би", "прочел", "ти би"), ("той, тя, то", "би", "прочел", "той би"),
        ("ние", "бихме", "прочели", "ние бихме"), ("вие", "бихте", "прочели", "вие бихте"), ("те", "биха", "прочели", "те биха")]
def scene_forms(cx, t, T):
    header(cx, SUBJ, TITLE, "Сложни форми")
    if t < T["c2"][0] - 0.2:
        kb = ap(t, W(T, "c1", "бих,"))
        card(cx, 140, 200, 460, 300, C_US, kb, 0.06); ctext(cx, "особени форми на „съм“", 370, 250, 24, MUTED, kb)
        for i, s in enumerate(("бих", "би", "би", "бихме", "бихте", "биха")):
            kk = ap(t, W(T, "c1", "бих") + 0.35 * i); ctext(cx, s, 270 + (i % 2) * 200, 320 + (i // 2) * 60, 36, C_US, kk)
        ctext(cx, "+", 640, 370, 70, INK, ap(t, W(T, "c1", "добавяме")))
        kp = ap(t, W(T, "c1", "минало"))
        card(cx, 680, 200, 460, 300, OK, kp, 0.06); ctext(cx, "минало свършено", 910, 260, 26, OK, kp); ctext(cx, "деятелно причастие", 910, 295, 26, OK, kp)
        for i, s in enumerate(("прочел", "прочела", "прочели")): ctext(cx, s, 910, 365 + i * 45, 32, INK, ap(t, W(T, "c1", "прочел") + 0.4 * i))
        return
    for i, (p, aux, part, w) in enumerate(PERS):
        kk = ap(t, W(T, "c2", w)); y = 180 + i * 62
        text(cx, p, 380, y + 30, 32, MUTED, kk, "r"); text(cx, aux, 410, y + 30, 34, C_US, kk); text(cx, part, 560, y + 30, 34, INK, kk)
    kr = ap(t, W(T, "c2", "по думичките"))
    if kr > 0:
        card(cx, 800, 250, 380, 180, C_US, kr, 0.08); ctext(cx, "Разпознава се", 990, 310, 28, INK, kr); ctext(cx, "по бих, би, бихме,", 990, 355, 26, C_US, kr); ctext(cx, "бихте, биха", 990, 395, 26, C_US, kr)

def scene_simple(cx, t, T):
    header(cx, SUBJ, TITLE, "Прости форми")
    ctext(cx, "прости форми", 640, 180, 34, C_US, ap(t, W(T, "d1", "прости")))
    for i, s in enumerate(("-ва-", "-ява-", "-а-")):
        kk = ap(t, W(T, "d1", "наставки") + 0.5 * i); card(cx, 250 + i * 290, 220, 200, 90, C_US, kk, 0.08); ctext(cx, s, 350 + i * 290, 280, 40, C_US, kk)
    ke = ap(t, W(T, "d1", "например"))
    sent(cx, [("не сто", None, 0), ("ява", C_US, 1), ("м", None, 0)], 450, 410, 40, ke)
    ctext(cx, "=", 640, 410, 40, INK, ap(t, W(T, "d1", "тоест")))
    ctext(cx, "не бих стоял", 830, 410, 40, INK, ap(t, W(T, "d1", "тоест")))
    for i, (s, w) in enumerate((("редки", "редки"), ("в по-стари творби и в разговорната реч", "по-стари"), ("изразяват готовност", "готовност"))):
        kk = ap(t, W(T, "d1", w)); check(cx, 300, 495 + i * 52, 15, kk); text(cx, s, 330, 505 + i * 52, 26, INK, kk)

def scene_use(cx, t, T):
    header(cx, SUBJ, TITLE, "Кога се използва")
    if t < T["e2"][0] - 0.2:
        ctext(cx, "не винаги иска условие", 640, 180, 30, MUTED, ap(t, W(T, "e1", "не винаги")))
        ctext(cx, "желание", 640, 260, 44, C_US, ap(t, W(T, "e1", "желание")))
        sent(cx, [("„", None, 0), ("Би било", C_US, 1), (" чудесно вече да сме във ваканция.“", None, 0)], 640, 380, 34, ap(t, W(T, "e1", "би било")))
        kv = ap(t, W(T, "e1", "ваканция"))
        if kv > 0:
            cx.new_path(); cx.set_source_rgba(0.98, 0.78, 0.15, kv); cx.arc(640, 520, 50, 0, 2 * math.pi); cx.fill()
            cx.set_source_rgba(0.98, 0.78, 0.15, kv); cx.set_line_width(5)
            for i in range(10): a = i * math.pi / 5 + t * 0.5; cx.move_to(640 + 62 * math.cos(a), 520 + 62 * math.sin(a)); cx.line_to(640 + 82 * math.cos(a), 520 + 82 * math.sin(a)); cx.stroke()
        return
    ctext(cx, "учтивост в официалното общуване", 640, 180, 30, INK, ap(t, W(T, "e2", "официалното")))
    speech(cx, 140, 240, 440, 130, "„Отместете се!“", ap(t, W(T, "e2", "отместете се")), C_POV, 34)
    speech(cx, 700, 240, 440, 130, "„Бихте ли се отместили малко?“", ap(t, W(T, "e2", "бихте ли")), C_US, 30)
    ctext(cx, "рязко", 360, 450, 26, C_POV, ap(t, W(T, "e2", "отместете се")))
    kd = ap(t, W(T, "e2", "деликатно"))
    ctext(cx, "деликатно и скромно", 920, 450, 28, OK, kd)
    if kd > 0: check(cx, 860, 520, 40, kd)

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2); kw = ap(t, T["i2"][0])
    eq(cx, [("„Аз ", {"a": k}), ("би", {"a": k, "strike": ap(t, at(T, "i2", 0.02)), "c": BAD}), (" искал да дойда.“", {"a": k})], 640, 240, 44, t, gap=0)
    ctext(cx, "Грешно!", 640, 330, 56, BAD, kw)
    sent(cx, [("Аз ", None, 0), ("бих", OK, 1), (" искал.", None, 0)], 640, 420, 44, ap(t, W(T, "i2", "аз бих")))
    rows = [("аз", "бих", "с аз"), ("ти, той, тя, то", "би", "само за"), ("ние", "бихме", "с ние")]
    for i, (p, f, w) in enumerate(rows):
        kk = ap(t, W(T, "i2", w)); text(cx, p, 620, 510 + i * 55, 30, MUTED, kk, "r"); text(cx, "→ " + f, 650, 510 + i * 55, 32, C_US, kk)

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    ctext(cx, "Кое изречение е с условно наклонение?", 640, 180, 32, INK, ap(t, W(T, "s1", "кое")))
    ka = ap(t, T["s2"][0])
    opts = [("1. Утре ще дойда.", "първо", "изявително", C_IZ, "първото"), ("2. Утре бих дошъл.", "второ", "условно", C_US, "второто"), ("3. Ела утре!", "трето", "повелително", C_POV, "третото")]
    for i, (s, w, lab, col, w2) in enumerate(opts):
        kk = ap(t, W(T, "s1", w)); y = 250 + i * 110
        hi = ap(t, W(T, "s2", w2))
        card(cx, 200, y, 880, 90, col if hi > 0 else INK, kk, 0.04 + 0.1 * hi)
        text(cx, s, 240, y + 58, 34, INK, kk); text(cx, lab, 1050, y + 58, 26, col, hi, "r")
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1180, 640)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Значение", "действие, възможно при условие", C_US, "представя"), ("Форми", "бих, би, бихме, бихте, биха + причастие", INK, "образува"),
                          ("Употреба", "желание и учтивост", OK, "изразява"), ("Внимавай", "с „аз“ — винаги бих", BAD, "винаги")])

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_moods), (["c1", "c2"], scene_forms), (["d1"], scene_simple), (["e1", "e2"], scene_use),
          (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
