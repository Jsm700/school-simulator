# Филмче „Преизказни глаголни форми“ (7 кл., БЕЛ, БГ Учебник, стр. 52–55)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; FAKE=1 — преглед без глас (в отделно копие на папката!)
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Български език · 7. клас", "Преизказни глаголни форми"
WHITE = (1, 1, 1); SKY = (0.86, 0.91, 0.96); GRASS = (0.62, 0.70, 0.45); COAT = (0.25, 0.27, 0.33); SKIN = (0.95, 0.80, 0.66)
PAPERW = (0.995, 0.985, 0.96); NEWS = (0.93, 0.92, 0.88); GREEN = (0.15, 0.50, 0.25); CAKE = (0.96, 0.78, 0.82)

TXT = {lid: s for lid, s, _ in LINES}
def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)
def FR(lid, word, n=1):
    """дял от репликата, когато започва n-тата поява на думата (по позицията в текста)"""
    s = TXT[lid]; i = -1
    for _ in range(n): i = s.index(word, i + 1)
    return i / len(s)
def aw(T, lid, word, n=1): return at(T, lid, FR(lid, word, n))

def card(cx, x, y, w, h, k, col=WHITE, r=18):
    if k <= 0: return
    cx.set_source_rgba(0, 0, 0, 0.06 * k); rrect(cx, x + 3, y + 5, w, h, r); cx.fill()
    cx.set_source_rgba(*col, k); rrect(cx, x, y, w, h, r); cx.fill()

def para(cx, s, x, y, maxw, size, col=INK, k=1.0, lh=1.35, align="l", bold=True):
    ls = wrap(cx, s, maxw, size, bold)
    for i, ln in enumerate(ls): text(cx, ln, x, y + i * size * lh, size, col, k, align, bold)
    return len(ls)

def hl(cx, x, y, w, size, b):
    """жълто примигване зад дума; y = базова линия"""
    if b <= 0: return
    cx.set_source_rgba(*ENERGY, 0.55 * b); rrect(cx, x - 8, y - size * 0.85, w + 16, size * 1.15, 10); cx.fill()

def parts(cx, segs, x, y, size, k, align="l", bold=True):
    """segs = [(текст, цвят)] на един ред; връща позициите [(x, w)]"""
    ws = [text_w(cx, s, size, bold) for s, _ in segs]; tot = sum(ws)
    xx = x - tot / 2 if align == "c" else x; pos = []
    for (s, c), w in zip(segs, ws):
        text(cx, s, xx, y, size, c, k, bold=bold); pos.append((xx, w)); xx += w
    return pos

def strike(cx, x, y, w, k, size=30):
    if k <= 0: return
    cx.set_source_rgba(*BAD, 1); cx.set_line_width(4); cx.move_to(x - 4, y - size * 0.3); cx.line_to(x - 4 + (w + 8) * k, y - size * 0.3 - 4 * k); cx.stroke()

def cross_mark(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(*BAD, k); cx.set_line_width(s * 0.16); cx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx.move_to(x - s / 2, y - s / 2); cx.line_to(x + s / 2, y + s / 2); cx.move_to(x + s / 2, y - s / 2); cx.line_to(x - s / 2, y + s / 2); cx.stroke()

# ---------- рисунки ----------
def person(cx, x, y, s, k, coat=COAT, hair=INK, girl=False, mouth=False, arm_up=False, hold=False):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx.set_source_rgba(*mix(coat, INK, 0.4), k); cx.set_line_width(14)
    cx.move_to(-14, 0); cx.line_to(-10, -70); cx.move_to(14, 0); cx.line_to(10, -70); cx.stroke()
    cx.set_source_rgba(*coat, k)
    if girl:
        cx.move_to(-30, -150); cx.line_to(30, -150); cx.line_to(44, -60); cx.line_to(-44, -60); cx.close_path(); cx.fill()
    else:
        rrect(cx, -32, -150, 64, 90, 18); cx.fill()
    cx.set_line_width(13)
    cx.move_to(-30, -140); cx.line_to(-44, -82); cx.stroke()
    if arm_up: cx.move_to(30, -140); cx.line_to(58, -196); cx.stroke()
    elif hold: cx.move_to(30, -140); cx.line_to(54, -112); cx.line_to(30, -104); cx.stroke()
    else: cx.move_to(30, -140); cx.line_to(44, -82); cx.stroke()
    cx.set_source_rgba(*SKIN, k); cx.arc(0, -172, 22, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*hair, k); cx.arc(0, -178, 23, math.pi * 1.05, math.pi * 1.95); cx.fill()
    if girl:
        cx.arc(-22, -162, 9, 0, 2 * math.pi); cx.fill(); cx.arc(22, -162, 9, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.arc(-7, -173, 2.6, 0, 2 * math.pi); cx.fill(); cx.arc(7, -173, 2.6, 0, 2 * math.pi); cx.fill()
    cx.set_line_width(3)
    if mouth: cx.arc(0, -162, 5, 0, 2 * math.pi); cx.fill()
    else: cx.new_path(); cx.arc(0, -166, 6, 0.3, math.pi - 0.3); cx.stroke()
    cx.restore()

def plane(cx, x, y, s, k, ang=0.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(ang); cx.scale(s, s)
    cx.set_source_rgba(*WHITE, k); rrect(cx, -90, -14, 180, 28, 14); cx.fill()
    cx.set_source_rgba(*BLUE, k)
    cx.move_to(-10, 0); cx.line_to(30, 0); cx.line_to(-20, 55); cx.line_to(-40, 55); cx.close_path(); cx.fill()
    cx.move_to(-70, -10); cx.line_to(-55, -10); cx.line_to(-82, -45); cx.line_to(-92, -45); cx.close_path(); cx.fill()
    for i in range(5): cx.arc(-40 + i * 22, -3, 4, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k * 0.5); cx.set_line_width(2); rrect(cx, -90, -14, 180, 28, 14); cx.stroke()
    cx.restore()

def newspaper(cx, x, y, w, h, k, head="НОВИНИ"):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(-0.05)
    cx.set_source_rgba(0, 0, 0, 0.08 * k); cx.rectangle(4, 6, w, h); cx.fill()
    cx.set_source_rgba(*NEWS, k); cx.rectangle(0, 0, w, h); cx.fill()
    text(cx, head, w / 2, 34, 26, INK, k, "c")
    cx.set_source_rgba(*INK, k); cx.rectangle(14, 44, w - 28, 3); cx.fill()
    plane(cx, w * 0.3, 88, 0.32, k)
    for i in range(7):
        cx.set_source_rgba(*MUTED, 0.6 * k); cx.rectangle(w * 0.55 if i < 3 else 14, 64 + i * 16, (w * 0.45 - 14) if i < 3 else w - 28, 5); cx.fill()
    cx.restore()

def eye(cx, x, y, s, k, col=OK):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.set_source_rgba(*WHITE, k); cx.move_to(-40, 0); cx.curve_to(-20, -30, 20, -30, 40, 0); cx.curve_to(20, 30, -20, 30, -40, 0); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(5); cx.move_to(-40, 0); cx.curve_to(-20, -30, 20, -30, 40, 0); cx.curve_to(20, 30, -20, 30, -40, 0); cx.stroke()
    cx.arc(0, 0, 13, 0, 2 * math.pi); cx.fill(); cx.set_source_rgba(*INK, k); cx.arc(0, 0, 6, 0, 2 * math.pi); cx.fill()
    cx.restore()

def bubble(cx, x, y, s, k, col=VIOLET):
    """балонче „чужди думи“ с три точки"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.set_source_rgba(*col, k); rrect(cx, -44, -30, 88, 56, 18); cx.fill()
    cx.move_to(-20, 24); cx.line_to(-34, 44); cx.line_to(-2, 24); cx.close_path(); cx.fill()
    cx.set_source_rgba(*WHITE, k)
    for i in (-1, 0, 1): cx.arc(i * 22, -2, 6, 0, 2 * math.pi); cx.fill()
    cx.restore()

def book(cx, x, y, k):
    if k <= 0: return
    cx.set_source_rgba(*mix(BLUE, INK, 0.3), k); rrect(cx, x - 70, y - 50, 140, 100, 8); cx.fill()
    cx.set_source_rgba(*PAPERW, k); cx.rectangle(x - 62, y - 42, 60, 84); cx.fill(); cx.rectangle(x + 2, y - 42, 60, 84); cx.fill()
    for i in range(5):
        cx.set_source_rgba(*MUTED, 0.5 * k); cx.rectangle(x - 56, y - 30 + i * 15, 48, 4); cx.fill(); cx.rectangle(x + 8, y - 30 + i * 15, 48, 4); cx.fill()

def cake(cx, x, y, k, t):
    if k <= 0: return
    cx.set_source_rgba(*CAKE, k); rrect(cx, x - 60, y - 40, 120, 60, 10); cx.fill()
    cx.set_source_rgba(*WHITE, k); cx.rectangle(x - 60, y - 40, 120, 12); cx.fill()
    for i in (-30, 0, 30):
        cx.set_source_rgba(*BLUE, k); cx.rectangle(x + i - 3, y - 70, 6, 30); cx.fill()
        cx.set_source_rgba(1, 0.75 + 0.15 * math.sin(t * 8 + i), 0.2, k); cx.arc(x + i, y - 76, 6, 0, 2 * math.pi); cx.fill()

def countdown(cx, x, y, r, t, t0, dur, k):
    if k <= 0: return
    p = max(0.0, min(1.0, (t - t0) / dur))
    cx.set_source_rgba(*LINE, k); cx.set_line_width(12); cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    cx.set_source_rgba(*ACCENT, k); cx.new_path(); cx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - p)); cx.stroke()
    n = max(0, int(math.ceil(dur * (1 - p))))
    text(cx, str(n), x, y + 22, 60, INK, k, "c")

# ---------- сцени ----------
def scene_intro(cx, t, T):
    header(cx, SUBJ, TITLE, "Видях или чух?")
    k = ap(t, 0.3, 0.7)
    text(cx, "Видял ли си го сам,", 640, 230, 48, INK, k, "c")
    text(cx, "или са ти го казали?", 640, 300, 48, INK, ap(t, aw(T, "a1", "или само")), "c")
    ke = ap(t, aw(T, "a1", "собствените")); kb = ap(t, aw(T, "a1", "чул"))
    card(cx, 240, 380, 340, 230, ke); eye(cx, 410, 470, 1.6, ke); text(cx, "видях сам", 410, 580, 32, OK, ke, "c")
    card(cx, 700, 380, 340, 230, kb); bubble(cx, 870, 465, 1.4, kb); text(cx, "чух от друг", 870, 580, 32, VIOLET, kb, "c")

def scene_two(cx, t, T):
    header(cx, SUBJ, TITLE, "Две изречения")
    # ляво — свидетел
    ka = ap(t, at(T, "a2", 0.05))
    card(cx, 60, 130, 560, 330, ka, SKY)
    if ka > 0:
        cx.save(); rrect(cx, 60, 130, 560, 330, 18); cx.clip()
        cx.set_source_rgba(*GRASS, ka); cx.rectangle(60, 400, 560, 60); cx.fill()
        cx.set_source_rgba(*MUTED, ka); cx.rectangle(60, 392, 560, 10); cx.fill()
        p = min(1.0, max(0.0, (t - at(T, "a2", 0.15)) / 5.0))
        plane(cx, lerp(560, 330, ease(p)), lerp(180, 360, ease(p)), 0.9, ka, ang=lerp(0.25, 0.0, ease(p)))
        person(cx, 160, 452, 0.85, ka, coat=(0.20, 0.45, 0.70), arm_up=True)
        cx.restore()
        eye(cx, 110, 175, 0.7, ka)
    # дясно — по чужди думи
    kb = ap(t, at(T, "a3", 0.0))
    card(cx, 660, 130, 560, 330, kb, (0.95, 0.93, 0.98))
    if kb > 0:
        newspaper(cx, 880, 175, 280, 200, kb)
        person(cx, 760, 452, 0.85, kb, coat=(0.55, 0.30, 0.55), girl=True, hold=True)
        bubble(cx, 1160, 180, 0.7, kb)
    # изреченията
    k1 = ap(t, aw(T, "a2", "Самолетът"))
    pos = parts(cx, [("Самолетът се ", INK), ("върна", OK), (".", INK)], 340, 530, 34, k1, "c")
    hl(cx, pos[1][0], 530, pos[1][1], 34, blink(t, aw(T, "a2", "Самолетът") + 1.0))
    parts(cx, [("Самолетът се ", INK), ("върна", OK), (".", INK)], 340, 530, 34, k1, "c")
    text(cx, "свидетел", 340, 590, 28, OK, ap(t, aw(T, "a2", "свидѐтел")), "c")
    k2 = ap(t, aw(T, "a3", "Самолетът"))
    pos = parts(cx, [("Самолетът се ", INK), ("върнал", VIOLET), (".", INK)], 940, 530, 34, k2, "c")
    hl(cx, pos[1][0], 530, pos[1][1], 34, blink(t, aw(T, "a3", "Самолетът") + 1.0))
    parts(cx, [("Самолетът се ", INK), ("върнал", VIOLET), (".", INK)], 940, 530, 34, k2, "c")
    text(cx, "прочел, чул от някого", 940, 590, 28, VIOLET, ap(t, aw(T, "a3", "Прочел")), "c")

def scene_rule(cx, t, T):
    header(cx, SUBJ, TITLE, "Правилото")
    for i, (h, s, col, lid, w1, ic) in enumerate((("изявително наклонение", "говоря като свидетел", OK, "b1", "изявително", eye),
                                                   ("преизказни форми", "предавам чужди думи", VIOLET, "b1", "преизка̀зни", bubble))):
        kk = ap(t, aw(T, lid, w1) - 0.3)
        x = 340 + i * 600
        card(cx, x - 270, 140, 540, 170, kk)
        ic(cx, x - 200, 225, 0.8, kk, col)
        text(cx, h, x + 40, 215, 32, col, kk, "c"); text(cx, s, x + 40, 262, 26, MUTED, kk, "c")
    kn = ap(t, T["b2"][0] - 0.2)
    if kn > 0:
        card(cx, 80, 350, 1120, 300, kn, PAPERW)
        text(cx, "В НОВИНИТЕ", 120, 400, 22, ACCENT, kn)
        segs = [("Според очевидци се ", INK), ("чуло", VIOLET), (" изпращяване,", INK)]
        p1 = parts(cx, segs, 120, 470, 36, ap(t, aw(T, "b2", "Според")))
        segs2 = [("след което двигателят ", INK), ("започнал", VIOLET), (" да дими.", INK)]
        p2 = parts(cx, segs2, 120, 530, 36, ap(t, aw(T, "b2", "след")))
        hl(cx, p1[1][0], 470, p1[1][1], 36, blink(t, aw(T, "b2", "чуло")))
        hl(cx, p2[1][0], 530, p2[1][1], 36, blink(t, aw(T, "b2", "започнал")))
        parts(cx, segs, 120, 470, 36, ap(t, aw(T, "b2", "Според"))); parts(cx, segs2, 120, 530, 36, ap(t, aw(T, "b2", "след")))
        text(cx, "журналистът не е бил там → предава чужди думи", 640, 612, 26, MUTED, ap(t, aw(T, "b2", "Журналистът")), "c", bold=False)

ROWS = (("c1", "сегашно", "пише", "Сегашно", "пѝшел"),
        ("c1", "минало несвършено", "пишеше", "несвъ̀ршено", "пѝшел"),
        ("c2", "минало свършено", "писа", "свъ̀ршено", "пѝсал"),
        ("c3", "минало неопределено", "е писал", "неопределено", "бил писал"),
        ("c3", "минало предварително", "беше писал", "предварително", "бил писал"),
        ("c4", "бъдеще", "ще пише", "Бъдеще", "щял да пише"),
        ("c4", "бъдеще в миналото", "щеше да пише", "миналото", "щял да пише"))
PRE = {"пѝшел": "пишел", "пѝсал": "писал"}

def scene_table(cx, t, T):
    header(cx, SUBJ, TITLE, "Глаголът „пиша“, 3 л. ед. ч.")
    x0, x1, x2, y0, rh = 70, 480, 800, 140, 70
    kh = ap(t, 0.3)
    text(cx, "ВРЕМЕ", x0 + 24, y0 + 24, 20, MUTED, kh); text(cx, "ИЗЯВИТЕЛНО", x1, y0 + 24, 20, OK, kh); text(cx, "ПРЕИЗКАЗНО", x2, y0 + 24, 20, VIOLET, kh)
    groups = ((0, 1, "c1", "пѝшел"), (2, 2, "c2", "пѝсал"), (3, 4, "c3", "бил"), (5, 6, "c4", "щял"))
    for r0, r1, lid, pw in groups:
        yA = y0 + 40 + r0 * rh; yB = y0 + 40 + (r1 + 1) * rh; ym = (yA + yB) / 2 + 12
        single = r0 == r1
        hi = ap(t, aw(T, "c5", "Само" if single else "Една"), 0.4) if t >= T["c5"][0] - 0.1 else 0.0
        bg = mix(WHITE, (1, 0.93, 0.70), hi) if single else mix(WHITE, (0.93, 0.90, 1.0), hi)
        card(cx, x0, yA + 4, 1140, yB - yA - 8, ap(t, aw(T, lid, ROWS[r0][3]) - 0.3), bg)
        kp = ap(t, aw(T, lid, pw))
        for r in range(r0, r1 + 1):
            _, name, ind, key, _ = ROWS[r]
            kr = ap(t, aw(T, lid, key) - 0.15); y = y0 + 40 + r * rh + 46
            text(cx, name, x0 + 24, y, 28, INK, kr)
            text(cx, ind, x1, y, 32, OK, kr)
            arrow(cx, x1 + text_w(cx, ind, 32) + 20, y - 10, x2 - 24, ym - 12, kp, MUTED, 3)
        form = PRE.get(ROWS[r0][4], ROWS[r0][4])
        text(cx, form, x2, ym, 40, ACCENT if single else VIOLET, kp)
        if hi > 0: text(cx, "своя форма!" if single else "2 → 1", 1195, ym, 26, ACCENT if single else VIOLET, hi, "r")

def scene_third(cx, t, T):
    header(cx, SUBJ, TITLE, "Трето лице")
    k = ap(t, 0.3)
    card(cx, 140, 150, 1000, 130, k)
    text(cx, "В 3 л. спомагателният глагол „е“ / „са“ се изпуска", 640, 228, 34, INK, k, "c")
    k1 = ap(t, aw(T, "d1", "той"))
    card(cx, 200, 320, 380, 120, k1); text(cx, "той пишел", 390, 395, 44, VIOLET, k1, "c"); check(cx, 520, 380, 30, ap(t, aw(T, "d1", "той") + 0.3, 0.5))
    k2 = ap(t, aw(T, "d1", "те пѝшели"))
    card(cx, 700, 320, 380, 120, k2); text(cx, "те пишели", 890, 395, 44, VIOLET, k2, "c"); check(cx, 1030, 380, 30, ap(t, aw(T, "d1", "те пѝшели") + 0.3, 0.5))
    k3 = ap(t, aw(T, "d1", "Не казваме"))
    card(cx, 390, 480, 500, 120, k3)
    pos = parts(cx, [("той ", INK), ("е", BAD), (" пишел", INK)], 640, 555, 44, k3, "c")
    kx = ap(t, aw(T, "d1", "Не казваме") + 0.8, 0.5)
    if kx > 0:
        cx.save(); cx.set_source_rgba(*BAD, 1); cx.set_line_width(4); cx.translate(pos[1][0] + pos[1][1] / 2, 540); cx.scale(28, 30)
        cx.new_path(); cx.arc(0, 0, 1, -math.pi / 2, -math.pi / 2 + 2 * math.pi * kx); cx.restore(); cx.stroke()
        cross_mark(cx, 840, 540, 34, kx)

def scene_trap(cx, t, T):
    header(cx, SUBJ, TITLE, "Клопката: свирел или свирил?")
    k = ap(t, 0.3)
    card(cx, 80, 135, 1120, 140, k, PAPERW)
    para(cx, "Сегашно и минало несвършено → минало несвършено деятелно причастие (-ел)", 640, 192, 1060, 30, INK, ap(t, aw(T, "d2", "Сегашно")), align="c")
    ka = ap(t, aw(T, "d2", "Някой свири"))
    card(cx, 120, 300, 480, 130, ka); text(cx, "Някой свири.", 360, 360, 36, OK, ka, "c"); text(cx, "Някой свиреше.", 360, 405, 26, OK, ka * 0.8, "c")
    arrow(cx, 610, 365, 690, 365, ap(t, aw(T, "d2", "става")), MUTED, 5)
    kb = ap(t, aw(T, "d2", "свѝрел"))
    card(cx, 700, 300, 460, 130, kb)
    pos = parts(cx, [("Някой ", INK), ("свирел", VIOLET)], 930, 380, 44, kb, "c")
    hl(cx, pos[1][0], 380, pos[1][1], 44, blink(t, aw(T, "d2", "свѝрел")))
    parts(cx, [("Някой ", INK), ("свирел", VIOLET)], 930, 380, 44, kb, "c")
    check(cx, 1110, 360, 30, ap(t, aw(T, "d2", "свѝрел") + 0.4, 0.5))
    kc = ap(t, aw(T, "d2", "свѝрил"))
    card(cx, 700, 470, 460, 110, kc)
    w = text_w(cx, "Някой свирил", 40)
    text(cx, "Някой свирил", 930, 540, 40, INK, kc, "c")
    strike(cx, 930 - w / 2, 540, w, ap(t, aw(T, "d2", "свѝрил") + 0.3, 0.5), 40)
    kd = ap(t, aw(T, "d2", "Свѝрил идва"))
    card(cx, 120, 470, 480, 110, kd)
    text(cx, "свирил ← минало свършено", 360, 535, 28, ACCENT, kd, "c")
    text(cx, "(вчера той свири)", 360, 568, 22, MUTED, kd, "c", bold=False)

def scene_use(cx, t, T):
    header(cx, SUBJ, TITLE, "Кога ги използваме?")
    items = (("e1", "приказките", "Имало едно време…", book), ("e1", "медиите", "…двигателят започнал да дими", None), ("e2", "изненада", "Я, имало рожденик днес!", None))
    words = ("приказките", "медиите", "изненада")
    for i, (lid, h, ex, ic) in enumerate(items):
        kk = ap(t, aw(T, lid, words[i]) - 0.2); x = 230 + i * 410
        card(cx, x - 190, 140, 380, 300, kk)
        if i == 0: book(cx, x, 230, kk)
        elif i == 1:
            cx.save(); cx.translate(x - 90, 165); cx.scale(0.64, 0.64); newspaper(cx, 0, 0, 280, 200, kk, "НОВИНИ"); cx.restore()
        else: cake(cx, x, 270, kk, t)
        text(cx, h, x, 350, 32, BLUE, kk, "c")
        para(cx, ex, x, 395, 340, 22, INK, kk, align="c", bold=False)
    k3 = ap(t, T["e3"][0] - 0.2)
    if k3 > 0:
        card(cx, 80, 470, 1120, 190, k3, PAPERW)
        text(cx, "+ бил / била / било → недоверие, ирония", 120, 520, 30, ACCENT, ap(t, aw(T, "e3", "бил")))
        kq = ap(t, aw(T, "e3", "Предложих"))
        pos = parts(cx, [("…но тя ", INK), ("нямала била", VIOLET), (" време! Да бе.", INK)], 120, 585, 36, kq)
        hl(cx, pos[1][0], 585, pos[1][1], 36, blink(t, aw(T, "e3", "нямала")))
        parts(cx, [("…но тя ", INK), ("нямала била", VIOLET), (" време! Да бе.", INK)], 120, 585, 36, kq)
        text(cx, "не вярвам съвсем", 1160, 640, 24, MUTED, ap(t, aw(T, "e3", "Говорещият")), "r", bold=False)

def scene_mistake(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай!")
    k = ap(t, 0.2)
    card(cx, 140, 150, 1000, 230, k, PAPERW)
    for i in range(4):
        cx.set_source_rgba(0.75, 0.83, 0.93, k); cx.rectangle(170, 225 + i * 40, 940, 2); cx.fill()
    text(cx, "Някой е написал:", 170, 200, 22, MUTED, k, bold=False)
    ke = ap(t, aw(T, "f1", "Той"))
    p1 = parts(cx, [("Той ", BLUE), ("е", BLUE), (" пишел домашното цяла вечер,", BLUE)], 180, 262, 32, ke, bold=False)
    p2 = parts(cx, [("а утре щял да ", BLUE), ("пишел", BLUE), (" още.", BLUE)], 180, 312, 32, ap(t, aw(T, "f1", "а утре")), bold=False)
    for (px, pw), lid, w in ((p1[1], "f2", "той"), (p2[1], "f2", "щял да пише,")):
        kr = ap(t, aw(T, lid, w) - 0.5, 0.5)
        if kr > 0:
            cx.save(); cx.set_source_rgba(*BAD, 1); cx.set_line_width(4); cx.translate(px + pw / 2, 251 if lid == "f2" and w == "той" else 301)
            cx.scale(pw / 2 + 14, 26); cx.new_path(); cx.arc(0, 0, 1, -math.pi / 2, -math.pi / 2 + 2 * math.pi * kr); cx.restore(); cx.stroke()
    kr = ap(t, T["f2"][0] - 0.1, 0.5)
    if kr > 0: text(cx, "Две грешки!", 1110, 360, 40, BAD, kr, "r")
    for i, (good, bad, w) in enumerate((("той пишел", "той е пишел", "той"), ("щял да пише", "щял да пишел", "щял да пише,"))):
        kg = ap(t, aw(T, "f2", w))
        x = 390 + i * 500
        card(cx, x - 230, 420, 460, 200, kg)
        check(cx, x - 190, 485, 34, ap(t, aw(T, "f2", w) + 0.3, 0.5))
        text(cx, good, x + 20, 500, 40, OK, kg, "c")
        ww = text_w(cx, bad, 30)
        text(cx, bad, x + 20, 570, 30, MUTED, kg, "c"); strike(cx, x + 20 - ww / 2, 570, ww, kg, 30)

def scene_think(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    k = ap(t, 0.2)
    card(cx, 100, 150, 1080, 170, k, PAPERW)
    text(cx, "Преизкажи:", 140, 205, 24, MUTED, k, bold=False)
    text(cx, "Елица винаги работеше усърдно.", 640, 275, 46, INK, ap(t, aw(T, "s1", "Елѝца")), "c")
    reveal = ap(t, T["s2"][0], 0.4)
    t0 = T["s1"][1] + 0.3
    countdown(cx, 640, 470, 80, t, t0, 6.0, ap(t, t0 - 0.3) * (1 - reveal))
    if reveal > 0:
        card(cx, 160, 360, 960, 280, reveal)
        pos = parts(cx, [("Елица винаги ", INK), ("работела", VIOLET), (" усърдно.", INK)], 640, 440, 46, reveal, "c")
        hl(cx, pos[1][0], 440, pos[1][1], 46, blink(t, aw(T, "s2", "рабо̀тела")))
        parts(cx, [("Елица винаги ", INK), ("работела", VIOLET), (" усърдно.", INK)], 640, 440, 46, reveal, "c")
        check(cx, 1060, 420, 30, ap(t, aw(T, "s2", "рабо̀тела") + 0.3, 0.5))
        text(cx, "работеше = минало несвършено → работела", 640, 515, 28, BLUE, ap(t, aw(T, "s2", "Работеше")), "c")
        kw = ap(t, aw(T, "s2", "а не"))
        w = text_w(cx, "работила", 34)
        text(cx, "работила", 640, 585, 34, MUTED, kw, "c"); strike(cx, 640 - w / 2, 585, w, kw, 34)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "Да повторим")
    pts = (("Преизказните форми предават чужди думи.", "Преизка̀зните", VIOLET),
           ("Една форма служи за две времена — освен минало свършено.", "Една", BLUE),
           ("В 3 л. спомагателният глагол се изпуска: той пишел.", "трето", OK),
           ("свирел, а не свирил!", "помни", ACCENT))
    for i, (s, w, col) in enumerate(pts):
        kk = ap(t, aw(T, "x1", w)); y = 190 + i * 88
        cx.set_source_rgba(*col, kk); cx.arc(120, y - 12, 12, 0, 2 * math.pi); cx.fill()
        text(cx, s, 155, y, 32, INK, kk)
    kf = ap(t, aw(T, "x1", "Сега"), 0.6)
    text(cx, "Сега е твой ред!", 640, 620, 54, ACCENT, kf, "c")

SCENES = [(["a1"], scene_intro), (["a2", "a3"], scene_two), (["b1", "b2"], scene_rule), (["c1", "c2", "c3", "c4", "c5"], scene_table),
          (["d1"], scene_third), (["d2"], scene_trap), (["e1", "e2", "e3"], scene_use), (["f1", "f2"], scene_mistake),
          (["s1", "s2"], scene_think), (["x1"], scene_end)]

if __name__ == "__main__":
    AUD = os.path.join(HERE, "audio")
    if os.environ.get("FAKE"):
        import wave as _w
        os.makedirs(AUD, exist_ok=True)
        for lid, txt, _ in LINES:
            p = os.path.join(AUD, lid + ".wav")
            if not os.path.exists(p):
                with _w.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(b"\x00\x00" * int(24000 * len(txt) / 14))
    tl, total = timeline(LINES, AUD)
    print("общо", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, os.path.join(AUD, "_all.wav"), "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(AUD, "_all.wav"), os.path.join(HERE, "film.mp4"))
