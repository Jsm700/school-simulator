# Филмче „Как се пише отговор на литературен въпрос (ОЛВ)“ (БЕЛ 7 кл., урок Л16)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES

SUBJ, TITLE = "Български език и литература · 7. клас", "Как се пише ОЛВ"
at, W = make_sync(LINES)
C_T, C_A, C_I = (0.20, 0.45, 0.85), (0.85, 0.45, 0.10), (0.25, 0.60, 0.35)   # теза, аргументи, извод
QUESTION = "Защо повествователят пита за Македонски: „Защо не умря при Гредетин?“"

def sheet(cx, x, y, w, h, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 0.98, k); rrect(cx, x, y, w, h, 10); cx.fill()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(2); rrect(cx, x, y, w, h, 10); cx.stroke()
    cx.set_source_rgba(0.75, 0.85, 0.95, 0.6 * k); cx.set_line_width(1.5)
    for i in range(int(h / 34)): cx.move_to(x + 20, y + 40 + i * 34); cx.line_to(x + w - 20, y + 40 + i * 34); cx.stroke()

def block(cx, x, y, w, h, col, title, k, sub=None):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, 0.14 * k); rrect(cx, x, y, w, h, 14); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(3); rrect(cx, x, y, w, h, 14); cx.stroke()
    ctext(cx, title, x + w / 2, y + h / 2 + (0 if sub else 10), 30, col, k)
    if sub: ctext(cx, sub, x + w / 2, y + h / 2 + 36, 20, INK, k)

def para(cx, s, x, y, w, size, col, k, center=False):
    for i, ln in enumerate(wrap(cx, s, w, size)): text(cx, ln, x + (w / 2 if center else 0), y + i * (size + 9), size, col, k, "c" if center else "l")

def mini_structure(cx, k, hi=None):
    if k <= 0: return
    for i, (s, col) in enumerate((("теза", C_T), ("аргументация", C_A), ("извод", C_I))):
        a = 1.0 if hi in (None, i) else 0.35
        cx.new_path(); cx.set_source_rgba(*col, 0.85 * k * a); rrect(cx, 880 + i * 0, 130 + i * 0, 0, 0, 1)
        text(cx, s, 1180, 145 + i * 26, 20, col, k * a, "r")

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    kq = ap(t, W(T, "a0", "въпрос"))
    sheet(cx, 120, 170, 480, 300, kq); text(cx, "Контролно по литература", 150, 210, 22, MUTED, kq)
    text(cx, "3. Защо …? Отговори с текст.", 150, 260, 24, INK, kq)
    kb = ap(t, W(T, "a0", "слаба"))
    if kb > 0:
        cx.new_path(); cx.set_source_rgba(*BAD, kb); cx.set_line_width(4); cx.arc(520, 400, 46, 0, 2 * math.pi); cx.stroke(); ctext(cx, "3", 520, 418, 50, BAD, kb)
    kr = ap(t, W(T, "a0", "разказват")); kd = ap(t, W(T, "a0", "доказват"))
    block(cx, 700, 200, 220, 110, MUTED, "разказва", kr); block(cx, 960, 200, 220, 110, OK, "доказва", kd)
    if kr > 0 and kd > 0: cross_k = kd; cx.new_path(); cx.set_source_rgba(*BAD, cross_k); cx.set_line_width(5); cx.move_to(710, 255); cx.line_to(910, 255); cx.stroke()
    ctext(cx, "ОЛВ — отговор на литературен въпрос", 640, 560, 32, VIOLET, ap(t, W(T, "a0", "отговор на литературен")))

def scene_struct(cx, t, T):
    header(cx, SUBJ, TITLE, "Какво е ОЛВ")
    defbox(cx, "Отговорът на литературен въпрос доказва една теза с аргументи от творбата.", 150, ap(t, W(T, "b1", "доказва")), VIOLET, 28)
    for i, (s, col, w) in enumerate((("теза", C_T, "теза,"), ("аргументация", C_A, "аргументация"), ("извод", C_I, "извод"))):
        kk = ap(t, W(T, "b1", w)); x = 140 + i * 360
        block(cx, x, 340, 300, 150, col, s, kk)
        if i < 2 and kk > 0: arrow(cx, x + 305, 415, x + 355, 415, ap(t, W(T, "b1", ("аргументация", "извод")[i])), INK, 4)

def scene_thesis(cx, t, T):
    header(cx, SUBJ, TITLE, "1. Тезата")
    kq = ap(t, T["c1"][0])
    cx.new_path(); cx.set_source_rgba(*VIOLET, 0.10 * kq); rrect(cx, 100, 130, 1080, 90, 14); cx.fill()
    text(cx, "Въпрос:", 130, 170, 22, VIOLET, kq); para(cx, QUESTION, 230, 170, 920, 24, INK, kq)
    if t < T["c3"][0] - 0.2:
        kt = ap(t, W(T, "c2", "тезата"))
        block(cx, 100, 260, 260, 100, C_T, "теза", kt, "1–2 изречения")
        ke = ap(t, W(T, "c2", "например"))
        if ke > 0:
            sheet(cx, 400, 250, 780, 200, ke)
            para(cx, "Защото животът на Македонски след войната е унизителен, а смъртта в битката щеше да бъде славна.", 430, 300, 720, 27, C_T, ke)
            for w, x0, x1, y in (("унизителен", 430, 1150, 0), ):
                pass
            kc = ap(t, W(T, "c2", "славна"))
            if kc > 0:
                ctext(cx, "живот ↔ смърт", 790, 500, 30, ACCENT, kc); ctext(cx, "унизителен ↔ славна", 790, 540, 26, ACCENT, kc)
        return
    kw = ap(t, W(T, "c3", "македонски"))
    sheet(cx, 200, 260, 880, 120, kw); text(cx, "„Македонски е бил смел.“", 240, 330, 30, INK, kw)
    kx = ap(t, W(T, "c3", "не е теза"))
    if kx > 0:
        cx.new_path(); cx.set_source_rgba(*BAD, kx); cx.set_line_width(5); cx.move_to(230, 320); cx.line_to(230 + 380 * kx, 320); cx.stroke()
        ctext(cx, "не е теза", 900, 330, 32, BAD, kx)
    ctext(cx, "не отговаря на „защо?“", 640, 450, 30, BAD, ap(t, W(T, "c3", "защо")))
    ctext(cx, "Тезата отговаря пряко на въпроса.", 640, 540, 32, OK, ap(t, W(T, "c3", "отговаря пряко")))

def scene_args(cx, t, T):
    header(cx, SUBJ, TITLE, "2. Аргументацията")
    if t < T["d3"][0] - 0.2:
        ka = ap(t, W(T, "d1", "аргумент"))
        ctext(cx, "аргумент = факт + тълкуване", 640, 175, 36, C_A, ka)
        kf = ap(t, W(T, "d1", "факт")); ki = ap(t, W(T, "d1", "тълкуване"))
        block(cx, 120, 220, 480, 100, BLUE, "факт от текста", kf); block(cx, 680, 220, 480, 100, C_A, "тълкуване", ki, "какво показва?")
        kf2 = ap(t, W(T, "d2", "факт")); ki2 = ap(t, W(T, "d2", "тълкуване"))
        sheet(cx, 120, 360, 480, 260, kf2); para(cx, "Бившият войвода мете канцеларията с лявата си ръка.", 145, 420, 430, 27, BLUE, kf2)
        sheet(cx, 680, 360, 480, 260, ki2); para(cx, "Това показва колко ниско е паднал героят, който някога е водил чета.", 705, 420, 430, 27, C_A, ki2)
        if ki2 > 0: arrow(cx, 605, 490, 675, 490, ki2, INK, 5)
        return
    ks = ap(t, T["d3"][0])
    block(cx, 440, 160, 400, 90, C_T, "теза", ks)
    for i, (s, w) in enumerate((("подтеза А: животът му сега", "сега"), ("подтеза Б: смъртта му тогава", "тогава"))):
        kk = ap(t, W(T, "d3", w)); x = 140 + i * 520
        if kk > 0: arrow(cx, 640, 255, x + 220, 320, kk, C_A, 4)
        block(cx, x, 320, 440, 90, C_A, s, kk)
        for j in range(2):
            card(cx, x + 20 + j * 210, 440, 190, 80, C_A, kk, 0.05); ctext(cx, "аргумент %d" % (2 * i + j + 1), x + 115 + j * 210, 488, 22, INK, kk)
    ctext(cx, "поне два аргумента", 640, 600, 28, OK, ap(t, W(T, "d3", "поне")))

def scene_error(cx, t, T):
    header(cx, SUBJ, TITLE, "Най-честата грешка")
    k = ap(t, W(T, "e1", "някой"))
    sheet(cx, 140, 160, 1000, 200, k)
    para(cx, "Македонски живее в Румъния, после се връща, работи в канцеларията и мете…", 175, 220, 930, 28, INK, k)
    kx = ap(t, W(T, "e1", "това е преразказ"))
    if kx > 0:
        ctext(cx, "Това е преразказ!", 640, 430, 48, BAD, kx)
        cx.new_path(); cx.set_source_rgba(*BAD, kx); cx.set_line_width(5); rrect(cx, 140, 160, 1000, 200, 10); cx.stroke()
    ke = ap(t, T["e2"][0])
    if ke > 0:
        ctext(cx, "фактите са верни, но липсва тълкуването", 640, 510, 28, INK, ke)
        ctext(cx, "След всеки факт: „Какво показва това?“", 640, 580, 34, OK, ap(t, W(T, "e2", "питай")))

def scene_concl(cx, t, T):
    header(cx, SUBJ, TITLE, "3. Изводът")
    k = ap(t, W(T, "f1", "изводът"))
    block(cx, 140, 160, 300, 100, C_I, "извод", k)
    ctext(cx, "обобщава мисълта на автора", 820, 200, 28, INK, ap(t, W(T, "f1", "обобщава")))
    ctext(cx, "не повтаря тезата дума по дума", 820, 245, 26, BAD, ap(t, W(T, "f1", "повтаря")))
    ke = ap(t, W(T, "f1", "например"))
    sheet(cx, 140, 300, 1000, 200, ke)
    para(cx, "Вазов изпитва горчивина и съчувствие към героите и упреква обществото, което ги забравя.", 175, 360, 930, 28, C_I, ke)

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и опитай")
    c0, c1 = T["s1"][1], T["s2"][0]
    kf = ap(t, W(T, "s1", "факт"))
    block(cx, 100, 150, 220, 90, BLUE, "факт", kf)
    sheet(cx, 340, 140, 840, 140, kf); para(cx, "Македонски има единайсет рани, а е разсилен с изсъхнала ръка.", 370, 200, 780, 28, BLUE, kf)
    ki = ap(t, W(T, "s1", "тълкуване"))
    block(cx, 100, 330, 220, 90, C_A, "тълкуване", ki)
    sheet(cx, 340, 320, 840, 180, ki); text(cx, "Това показва, че …", 370, 380, 28, MUTED, ki * (1 - ap(t, c1)))
    ka = ap(t, T["s2"][0])
    if ka > 0: para(cx, "Това показва, че човек, който е дал всичко за свободата, сега е забравен и унизен.", 370, 380, 780, 28, C_A, ka)
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.85)) * (1 - ap(t, c1 - 0.2, 0.4)), 640, 600)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Теза", "отговаря пряко на въпроса", C_T, "теза"), ("Аргументи", "факт + тълкуване", C_A, "аргументи"),
                          ("Извод", "обобщава, не повтаря", C_I, "извод"), ("Не разказвай —", "доказвай!", BAD, "не разказвай")])

SCENES = [(["a0"], scene_overture), (["b1"], scene_struct), (["c1", "c2", "c3"], scene_thesis), (["d1", "d2", "d3"], scene_args),
          (["e1", "e2"], scene_error), (["f1"], scene_concl), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
