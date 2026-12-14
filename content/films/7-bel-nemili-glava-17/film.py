# Филмче „Немили-недраги“: XVII глава и епилогът (7 кл., БЕЛ, БГ Учебник, стр. 70–71)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; FAKE=1 — преглед без глас
import math, os, sys, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Литература · 7. клас", "„Немили-недраги“: XVII глава"
WHITE = (1, 1, 1); SKY = (0.86, 0.91, 0.96); HILL = (0.62, 0.70, 0.45); HILL2 = (0.50, 0.58, 0.36); EARTH = (0.58, 0.44, 0.30)
SMOKE = (0.55, 0.55, 0.58); RED = (0.80, 0.16, 0.14); GREEN = (0.15, 0.50, 0.25); COAT = (0.25, 0.27, 0.33); SKIN = (0.95, 0.80, 0.66)
WOOD = (0.55, 0.38, 0.22); WALL = (0.93, 0.89, 0.80); SNOW = (0.97, 0.98, 1.0); GOLD = (0.85, 0.65, 0.13); PAPERW = (0.995, 0.985, 0.96)

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)

def card(cx, x, y, w, h, k, col=WHITE, r=18):
    if k <= 0: return
    cx.set_source_rgba(0, 0, 0, 0.06 * k); rrect(cx, x + 3, y + 5, w, h, r); cx.fill()
    cx.set_source_rgba(*col, k); rrect(cx, x, y, w, h, r); cx.fill()

def para(cx, s, x, y, maxw, size, col=INK, k=1.0, lh=1.35, align="l", bold=True):
    ls = wrap(cx, s, maxw, size, bold)
    for i, ln in enumerate(ls): text(cx, ln, x, y + i * size * lh, size, col, k, align, bold)
    return len(ls)

# ---------- рисунки ----------
def person(cx, x, y, s, k, coat=COAT, hat=None, flag=False, sway=0.0, dead_arm=False, broom=False, shake=0.0, mouth=False):
    """(x, y) = точката между стъпалата; s = мащаб (≈ височина/200)"""
    if k <= 0: return
    cx.save(); cx.translate(x + shake, y); cx.scale(s, s); cx.rotate(sway)
    cx.set_line_cap(cairo.LINE_CAP_ROUND)
    # крака
    cx.set_source_rgba(*mix(coat, INK, 0.4), k); cx.set_line_width(14)
    cx.move_to(-14, 0); cx.line_to(-10, -70); cx.move_to(14, 0); cx.line_to(10, -70); cx.stroke()
    # тяло
    cx.set_source_rgba(*coat, k); rrect(cx, -32, -150, 64, 90, 18); cx.fill()
    # ръце
    cx.set_source_rgba(*coat, k); cx.set_line_width(13)
    if dead_arm:  # изсъхнала дясна ръка (отляво на зрителя) — тънка, отпусната
        cx.set_line_width(7); cx.set_source_rgba(*mix(coat, PAPER, 0.25), k); cx.move_to(-30, -140); cx.line_to(-36, -88); cx.stroke()
    else:
        cx.move_to(-30, -140); cx.line_to(-44, -82); cx.stroke()
    cx.set_line_width(13); cx.set_source_rgba(*coat, k)
    if flag or broom:
        cx.move_to(30, -140); cx.line_to(48, -100); cx.stroke()
    else:
        cx.move_to(30, -140); cx.line_to(44, -82); cx.stroke()
    # глава
    cx.set_source_rgba(*SKIN, k); cx.arc(0, -172, 22, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.arc(-7, -175, 2.6, 0, 2 * math.pi); cx.fill(); cx.arc(7, -175, 2.6, 0, 2 * math.pi); cx.fill()
    cx.set_line_width(3)
    if mouth: cx.arc(0, -163, 6, 0, 2 * math.pi); cx.fill()
    else: cx.move_to(-6, -162); cx.line_to(6, -162); cx.stroke()
    # мустак
    cx.set_line_width(4); cx.move_to(-10, -166); cx.curve_to(-4, -170, 4, -170, 10, -166); cx.stroke()
    if hat == "kalpak":
        cx.set_source_rgba(*INK, k); rrect(cx, -22, -214, 44, 30, 8); cx.fill()
        cx.set_source_rgba(*RED, k); cx.arc(0, -205, 6, 0, 2 * math.pi); cx.fill()
    elif hat == "fes":
        cx.set_source_rgba(*RED, k); cx.move_to(-17, -188); cx.line_to(17, -188); cx.line_to(13, -214); cx.line_to(-13, -214); cx.close_path(); cx.fill()
    if flag:
        cx.set_source_rgba(*WOOD, k); cx.set_line_width(5); cx.move_to(48, -100); cx.line_to(56, -290); cx.stroke()
        wv = math.sin(sway * 30) * 0.0
        cx.set_source_rgba(*RED, k); cx.move_to(56, -290); cx.curve_to(90, -300, 110, -270, 140, -282); cx.line_to(136, -230); cx.curve_to(110, -220, 86, -246, 55, -238); cx.close_path(); cx.fill()
        cx.set_source_rgba(*GOLD, k); cx.arc(97, -258, 9, 0, 2 * math.pi); cx.fill()
    if broom:
        cx.set_source_rgba(*WOOD, k); cx.set_line_width(5); cx.move_to(30, -190); cx.line_to(70, 0); cx.stroke()
        cx.set_source_rgba(*GOLD, k); cx.move_to(58, -10); cx.line_to(84, -12); cx.line_to(92, 10); cx.line_to(52, 10); cx.close_path(); cx.fill()
    cx.restore()

def hills(cx, k=1.0):
    cx.set_source_rgba(*SKY, k); cx.rectangle(0, 106, W, 614); cx.fill()
    cx.set_source_rgba(*HILL2, k); cx.move_to(0, 520)
    for x in range(0, W + 41, 40): cx.line_to(x, 500 - 40 * math.sin(x / 210.0) - 20 * math.sin(x / 70.0))
    cx.line_to(W, 720); cx.line_to(0, 720); cx.close_path(); cx.fill()
    cx.set_source_rgba(*HILL, k); cx.move_to(0, 600)
    for x in range(0, W + 41, 40): cx.line_to(x, 590 - 25 * math.sin(x / 160.0 + 1))
    cx.line_to(W, 720); cx.line_to(0, 720); cx.close_path(); cx.fill()

def redoubt(cx, x, y, k):
    if k <= 0: return
    cx.set_source_rgba(*EARTH, k); cx.move_to(x - 230, y); cx.curve_to(x - 150, y - 120, x + 150, y - 120, x + 230, y); cx.close_path(); cx.fill()
    cx.set_source_rgba(*WOOD, k); cx.set_line_width(6)
    for i in range(-6, 7):
        px = x + i * 24; py = y - 92 + abs(i) * abs(i) * 1.6
        cx.move_to(px, py); cx.line_to(px + 4, py - 34); cx.stroke()

def smoke(cx, x, y, r, t, k):
    if k <= 0: return
    for i in range(5):
        ph = t * 0.6 + i * 1.3
        xx = x + 30 * math.sin(ph) + i * 18 - 36; yy = y - (ph % 4) * 30
        a = k * 0.45 * (1 - (ph % 4) / 4)
        cx.set_source_rgba(*SMOKE, a); cx.arc(xx, yy, r * (0.7 + 0.15 * (ph % 4)), 0, 2 * math.pi); cx.fill()

def flash(cx, x, y, t, t0, k):
    if k <= 0: return
    p = (t - t0) % 1.7
    if p < 0.25:
        a = (1 - p / 0.25) * k
        cx.set_source_rgba(1, 0.85, 0.3, a); cx.arc(x, y, 26, 0, 2 * math.pi); cx.fill()

def cross(cx, x, y, s, k, col=INK):
    if k <= 0: return
    cx.set_source_rgba(*col, k); cx.set_line_width(s * 0.18); cx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx.move_to(x, y - s / 2); cx.line_to(x, y + s / 2); cx.move_to(x - s * 0.32, y - s * 0.18); cx.line_to(x + s * 0.32, y - s * 0.18); cx.stroke()

def snowflakes(cx, t, k, n=70, seed=3):
    if k <= 0: return
    rnd = random.Random(seed)
    for i in range(n):
        x0 = rnd.uniform(0, W); sp = rnd.uniform(25, 60); ph = rnd.uniform(0, 600)
        y = 106 + (ph + t * sp) % 614; x = x0 + 12 * math.sin(t + i)
        cx.set_source_rgba(1, 1, 1, 0.85 * k); cx.arc(x, y, rnd.uniform(2, 4.5), 0, 2 * math.pi); cx.fill()

def office(cx, k):
    cx.set_source_rgba(*WALL, k); cx.rectangle(0, 106, W, 614); cx.fill()
    cx.set_source_rgba(*mix(WALL, WOOD, 0.35), k); cx.rectangle(0, 590, W, 130); cx.fill()
    # прозорец
    cx.set_source_rgba(*SKY, k); cx.rectangle(90, 170, 190, 220); cx.fill()
    cx.set_source_rgba(*WOOD, k); cx.set_line_width(8); cx.rectangle(90, 170, 190, 220); cx.stroke()
    cx.move_to(185, 170); cx.line_to(185, 390); cx.move_to(90, 280); cx.line_to(280, 280); cx.stroke()
    # шкаф с папки
    cx.set_source_rgba(*WOOD, k); cx.rectangle(330, 230, 150, 360); cx.fill()
    for r in range(4):
        for c in range(5):
            cx.set_source_rgba(*mix((0.85, 0.75, 0.55), INK, 0.1 * ((r + c) % 3)), k); cx.rectangle(342 + c * 27, 248 + r * 84, 20, 66); cx.fill()

def desk_clerk(cx, x, y, k, t, yell=0.0):
    if k <= 0: return
    person(cx, x, y - 40, 1.25, k, coat=(0.20, 0.22, 0.40), mouth=yell > 0.5)
    cx.set_source_rgba(*WOOD, k); cx.rectangle(x - 170, y - 160, 340, 30); cx.fill()
    cx.rectangle(x - 160, y - 130, 26, 130); cx.rectangle(x + 134, y - 130, 26, 130); cx.fill()
    cx.set_source_rgba(*PAPERW, k); cx.save(); cx.translate(x - 60, y - 166); cx.rotate(-0.08); cx.rectangle(0, 0, 90, 10); cx.fill(); cx.restore()
    if yell > 0:
        for i in range(3):
            a = -0.5 + i * 0.5; r1 = 70 + 12 * math.sin(t * 9 + i); r2 = r1 + 36
            cx.set_source_rgba(*BAD, yell); cx.set_line_width(5); cx.set_line_cap(cairo.LINE_CAP_ROUND)
            ox, oy = x - 40, y - 250
            cx.move_to(ox - r1 * math.cos(a), oy + r1 * math.sin(a) * 0.6); cx.line_to(ox - r2 * math.cos(a), oy + r2 * math.sin(a) * 0.6); cx.stroke()

def countdown(cx, x, y, r, t, t0, dur, k):
    if k <= 0: return
    p = max(0.0, min(1.0, (t - t0) / dur))
    cx.set_source_rgba(*LINE, k); cx.set_line_width(12); cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    cx.set_source_rgba(*ACCENT, k); cx.new_path(); cx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - p)); cx.stroke()
    n = max(0, int(math.ceil(dur * (1 - p))))
    text(cx, str(n), x, y + 22, 60, INK, k, "c")

# ---------- сцени ----------
QV = "Защо повествователят в края на седемнадесета глава от повестта „Немили-недраги“ пита с огорчение: „Бедни, бедни Македонски! Защо не умря при Гредетин?“"
QUOTE1 = "Бедни, бедни Македонски!"
QUOTE2 = "Защо не умря при Гредетин?…"

def scene_question(cx, t, T):
    header(cx, SUBJ, TITLE, "Литературният въпрос")
    k = ap(t, 0.2, 0.6)
    card(cx, 140, 190, 1000, 360, k, PAPERW)
    cx.set_source_rgba(*ACCENT, k); rrect(cx, 140, 190, 16, 360, 8); cx.fill()
    text(cx, "ЛИТЕРАТУРЕН ВЪПРОС", 190, 255, 24, ACCENT, k)
    para(cx, QV, 190, 320, 900, 36, INK, ap(t, at(T, "a0", 0.05)), lh=1.35)

def scene_intro(cx, t, T):
    header(cx, SUBJ, TITLE, "Последните думи")
    k = ap(t, 0.3, 0.8)
    card(cx, 200, 170, 880, 300, k, PAPERW)
    text(cx, "…Една дълга агония!…", 640, 250, 30, MUTED, k, "c", bold=False)
    text(cx, QUOTE1, 640, 320, 44, INK, ap(t, at(T, "a1", 0.45)), "c")
    kq = ap(t, at(T, "a1", 0.7))
    b = blink(t, at(T, "a2", 0.05), 1.6)
    if b > 0:
        w = text_w(cx, QUOTE2, 44); cx.set_source_rgba(*ENERGY, 0.5 * b); rrect(cx, 640 - w / 2 - 10, 345, w + 20, 62, 12); cx.fill()
    text(cx, QUOTE2, 640, 392, 44, mix(INK, ACCENT, b), kq, "c")
    text(cx, "Иван Вазов", 1050, 450, 22, MUTED, k, "r", bold=False)
    k2 = ap(t, at(T, "a2", 0.0))
    if k2 > 0:
        for i, (s, col) in enumerate((("героят е жив", OK), ("разказвачът съжалява", BAD))):
            x = 380 + i * 520
            card(cx, x - 210, 520, 420, 90, ap(t, at(T, "a2", 0.05 + 0.2 * i)))
            text(cx, s, x, 577, 32, col, ap(t, at(T, "a2", 0.05 + 0.2 * i)), "c")
        text(cx, "?", 640, 588, 70, ACCENT, ap(t, at(T, "a2", 0.45)), "c")

def scene_battle(cx, t, T):
    header(cx, SUBJ, TITLE, "Гредетин, 1876")
    cx.save(); cx.rectangle(0, 106, W, 614); cx.clip()
    hills(cx)
    redoubt(cx, 420, 600, 1)
    kb = ap(t, at(T, "b2", 0.35))
    for i, (sx, sy) in enumerate(((250, 470), (420, 440), (600, 470), (760, 430))):
        smoke(cx, sx, sy, 34, t, kb); flash(cx, sx, sy + 40, t + i * 0.4, 0, kb)
    for i, px in enumerate((330, 400, 470, 540)):
        person(cx, px, 528, 0.42, 1, hat="kalpak", flag=(i == 1), sway=0.04 * math.sin(t * 2 + i))
    cx.restore()
    card(cx, 870, 140, 370, 140, ap(t, 0.4))
    text(cx, "1876", 1055, 205, 50, ACCENT, ap(t, 0.4), "c")
    text(cx, "Сръбско-турската война", 1055, 248, 22, MUTED, ap(t, at(T, "b1", 0.3)), "c")
    kr = ap(t, at(T, "b2", 0.15))
    if kr > 0:
        card(cx, 140, 140, 260, 70, kr); text(cx, "редут", 270, 188, 30, INK, kr, "c")
        arrow(cx, 270, 212, 300, 545, kr, MUTED, 3)
    k3 = ap(t, T["b3"][0] - 0.2)
    if k3 > 0:
        card(cx, 870, 300, 370, 300, k3)
        rows = (("Бръчков", "куршум в главата"), ("Владиков", "бомба"), ("Бебровски", "два байонета"))
        for i, (n, how) in enumerate(rows):
            kk = ap(t, at(T, "b3", 0.08 + 0.3 * i))
            cross(cx, 905, 352 + i * 85, 34, kk)
            text(cx, n, 935, 362 + i * 85, 28, INK, kk)
            text(cx, how, 935, 392 + i * 85, 20, MUTED, kk, bold=False)

def scene_snow(cx, t, T):
    header(cx, SUBJ, TITLE, "Пътят обратно")
    cx.save(); cx.rectangle(0, 106, W, 614); cx.clip()
    cx.set_source_rgb(0.72, 0.78, 0.86); cx.paint()
    cx.set_source_rgb(*SNOW); cx.move_to(0, 520)
    for x in range(0, W + 41, 40): cx.line_to(x, 520 - 18 * math.sin(x / 180.0))
    cx.line_to(W, 720); cx.line_to(0, 720); cx.close_path(); cx.fill()
    walk = min(t, at(T, "b4", 0.8)) * 14
    for i, px in enumerate((300, 380)):
        person(cx, px + walk, 600, 0.55, 1, coat=(0.40, 0.38, 0.36), sway=0.08 + 0.03 * math.sin(t * 3 + i))
    snowflakes(cx, t, 1)
    cx.restore()
    k = ap(t, at(T, "b4", 0.1))
    card(cx, 790, 150, 450, 150, k)
    text(cx, "Попчето и Мравката", 1015, 210, 30, INK, k, "c")
    text(cx, "замръзват край Крайова", 1015, 255, 26, BLUE, ap(t, at(T, "b4", 0.55)), "c")

def scene_office(cx, t, T):
    header(cx, SUBJ, TITLE, "Единственият оцелял")
    cx.save(); cx.rectangle(0, 106, W, 614); cx.clip()
    office(cx, 1)
    kc = ap(t, T["c3"][0] - 0.3)
    yell = ap(t, at(T, "c3", 0.45), 0.3)
    desk_clerk(cx, 960, 640, kc, t, yell)
    shake = 3 * math.sin(t * 40) * yell
    sweep = math.sin(t * 2.2) * 0.06 * ap(t, at(T, "c2", 0.4))
    person(cx, 610, 660, 1.35, 1, hat=None, dead_arm=True, broom=ap(t, at(T, "c2", 0.3)) > 0.5, sway=sweep, shake=shake)
    cx.restore()
    k1 = ap(t, at(T, "c1", 0.3))
    card(cx, 40, 420, 270, 150, k1)
    text(cx, "11", 110, 505, 64, BAD, k1, "c"); text(cx, "рани", 210, 490, 30, INK, k1, "c"); text(cx, "заздравяват", 210, 525, 20, MUTED, k1, "c")
    ka = ap(t, at(T, "c1", 0.65))
    if ka > 0:
        card(cx, 500, 140, 330, 64, ka); text(cx, "дясната ръка изсъхва", 665, 182, 24, BAD, ka, "c")
        arrow(cx, 600, 206, 560, 345, ka, MUTED, 3)
    kr = ap(t, at(T, "c2", 0.05))
    if kr > 0:
        card(cx, 40, 140, 400, 100, kr); text(cx, "разсилен", 240, 190, 36, INK, kr, "c"); text(cx, "прислужник в учреждение", 240, 224, 20, MUTED, kr, "c")
    if yell > 0:
        card(cx, 870, 140, 360, 70, yell); text(cx, "грубият писар", 1050, 188, 28, BAD, yell, "c")
    k4 = ap(t, T["c4"][0] - 0.1)
    if k4 > 0:
        cx.set_source_rgba(*PAPER, 0.75 * k4); cx.rectangle(0, 106, W, 614); cx.fill()
        card(cx, 340, 300, 600, 170, k4, PAPERW)
        text(cx, "„Една дълга агония!…“", 640, 380, 46, INK, k4, "c")
        text(cx, "агония = бавно, мъчително страдание", 640, 435, 24, MUTED, ap(t, at(T, "c4", 0.5)), "c")

def scene_contrast(cx, t, T):
    header(cx, SUBJ, TITLE, "Две картини")
    k = ap(t, 0.2)
    # лява — Гредетин
    card(cx, 60, 130, 560, 360, k, (0.93, 0.96, 0.90))
    card(cx, 660, 130, 560, 360, k, (0.95, 0.92, 0.88))
    text(cx, "Тогава: Гредетин", 340, 175, 28, GREEN, k, "c"); text(cx, "Сега: канцеларията", 940, 175, 28, BAD, k, "c")
    person(cx, 340, 470, 0.95, k, hat="kalpak", flag=True, sway=0.03 * math.sin(t * 2))
    person(cx, 900, 470, 0.95, k, dead_arm=True, broom=True, shake=2 * math.sin(t * 30))
    pairs = (("войвода", "слуга"), ("юнак", "страх"), ("славна смърт", "забрава"))
    for i, (l, r) in enumerate(pairs):
        kk = ap(t, at(T, "d1", 0.3 + 0.2 * i))
        y = 540 + i * 52
        text(cx, l, 560, y, 30, GREEN, kk, "r"); text(cx, "↔", 640, y, 30, MUTED, kk, "c"); text(cx, r, 720, y, 30, BAD, kk, "l")
    k2 = ap(t, T["d2"][0] - 0.2)
    if k2 > 0:
        cx.set_source_rgba(*PAPER, k2); cx.rectangle(0, 106, W, 614); cx.fill()
        steps = (("Браила", "мечта за свобода", BLUE), ("1878", "свободата идва", OK), ("новата власт", "няма място за героите", BAD))
        for i, (a, b, col) in enumerate(steps):
            kk = ap(t, at(T, "d2", 0.05 + 0.3 * i)); x = 230 + i * 410
            card(cx, x - 170, 200, 340, 150, kk); text(cx, a, x, 262, 34, col, kk, "c"); text(cx, b, x, 305, 22, MUTED, kk, "c")
            if i < 2: arrow(cx, x + 178, 275, x + 232, 275, ap(t, at(T, "d2", 0.2 + 0.3 * i)), MUTED, 4)
    k3 = ap(t, T["d3"][0] - 0.2)
    if k3 > 0:
        card(cx, 160, 420, 960, 200, k3, PAPERW)
        text(cx, "Бръчков (пета глава):", 200, 470, 22, MUTED, k3, bold=False)
        q = "„България няма да забрави своите храбри синове“"
        text(cx, q, 640, 540, 34, INK, k3, "c")
        ks = ap(t, at(T, "d3", 0.65), 0.8)
        if ks > 0:
            w = text_w(cx, q, 34); cx.set_source_rgba(*BAD, 1); cx.set_line_width(5)
            cx.move_to(640 - w / 2, 528); cx.line_to(640 - w / 2 + w * ks, 522); cx.stroke()
            text(cx, "…но тя ги забрави", 640, 595, 28, BAD, ks, "c")

def scene_mistake(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай!")
    k = ap(t, 0.2)
    card(cx, 140, 150, 1000, 250, k, PAPERW)
    for i in range(5):
        cx.set_source_rgba(0.75, 0.83, 0.93, k); cx.rectangle(170, 225 + i * 40, 940, 2); cx.fill()
    text(cx, "Някой е написал:", 170, 200, 22, MUTED, k, bold=False)
    ls = wrap(cx, "Разказвачът пита така, защото Македонски е бил страхлив и се е скрил от боя.", 900, 30, False)
    ke = ap(t, at(T, "e1", 0.3)); kr = ap(t, T["e2"][0] - 0.1, 0.5)
    for i, ln in enumerate(ls):
        y = 258 + i * 40; text(cx, ln, 180, y, 30, BLUE, ke, bold=False)
        if kr > 0:
            w = text_w(cx, ln, 30, False); cx.set_source_rgba(*BAD, 1); cx.set_line_width(4)
            cx.move_to(176, y - 10); cx.line_to(176 + (w + 8) * kr, y - 10); cx.stroke()
    if kr > 0: text(cx, "Грешно!", 1100, 380, 44, BAD, kr, "r")
    kg = ap(t, at(T, "e2", 0.2))
    if kg > 0:
        card(cx, 140, 430, 1000, 200, kg)
        check(cx, 180, 505, 40, ap(t, at(T, "e2", 0.25), 0.6))
        para(cx, "Македонски е герой с единадесет рани. Разказвачът страда заедно с него: славната смърт щеше да е по-достойна от унижението.", 250, 495, 850, 28, INK, kg)

def scene_think(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    k = ap(t, 0.2)
    card(cx, 120, 150, 700, 380, k, PAPERW)
    text(cx, "…и тоя герой на Гредетин", 160, 230, 30, INK, k, bold=False)
    text(cx, "малодушно трепери", 160, 280, 30, INK, k, bold=False)
    text(cx, "пред гласа на грубия писар…", 160, 330, 30, INK, k, bold=False)
    reveal = ap(t, T["s2"][0], 0.4)
    b = blink(t, at(T, "s2", 0.0), 1.6)
    x0 = 160 + text_w(cx, "Една дълга ", 38, False); wa = text_w(cx, "агония", 38, reveal > 0.5)
    if b > 0:
        cx.set_source_rgba(*ENERGY, 0.55 * b); rrect(cx, x0 - 8, 362, wa + 16, 54, 10); cx.fill()
    text(cx, "Една дълга ", 160, 400, 38, INK, k, bold=False)
    text(cx, "агония", x0, 400, 38, mix(INK, ACCENT, max(b, reveal)), k, bold=reveal > 0.5)
    text(cx, "!…", x0 + wa + 2, 400, 38, INK, k, bold=False)
    text(cx, "Бедни, бедни Македонски!…", 160, 470, 30, INK, k, bold=False)
    kq = ap(t, at(T, "s1", 0.1))
    card(cx, 860, 150, 380, 220, kq)
    para(cx, "Коя дума показва, че животът му е мъчение?", 1050, 215, 330, 28, BLUE, kq, align="c")
    t0 = T["s1"][1] + 0.3
    countdown(cx, 1050, 490, 70, t, t0, 6.0, ap(t, t0 - 0.3) * (1 - reveal))
    if reveal > 0:
        card(cx, 860, 410, 380, 200, reveal)
        text(cx, "агония", 1050, 480, 44, ACCENT, reveal, "c")
        para(cx, "сега: бавно страдание", 1050, 530, 340, 22, BAD, ap(t, at(T, "s2", 0.45)), align="c")
        para(cx, "тогава: славна смърт", 1050, 568, 340, 22, OK, ap(t, at(T, "s2", 0.7)), align="c")

def scene_olv(cx, t, T):
    header(cx, SUBJ, TITLE, "Ключът към отговора")
    para(cx, "Въпрос: " + QV, 80, 140, 1120, 20, MUTED, ap(t, 0.2), lh=1.3, bold=False)
    blocks = (("o1", "1. Теза", "отговори направо на „защо?“", "сега: какъв е животът му · тогава: каква щеше да е смъртта", BLUE),
              ("o2", "2. Аргументи", "факт от текста + „това показва, че…“", "какво работи · как изглежда · как се държи пред писаря", ACCENT),
              ("o3", "3. Извод", "обобщи, не повтаряй тезата", "чувствата на разказвача · упрек към обществото", OK))
    for i, (lid, h, s1, s2, col) in enumerate(blocks):
        kk = ap(t, T[lid][0] - 0.2)
        y = 215 + i * 165
        card(cx, 80, y, 1120, 145, kk)
        cx.set_source_rgba(*col, kk); rrect(cx, 80, y, 16, 145, 8); cx.fill()
        text(cx, h, 130, y + 52, 34, col, kk)
        text(cx, s1, 450, y + 52, 28, INK, kk)
        para(cx, s2, 130, y + 105, 1040, 24, MUTED, ap(t, at(T, lid, 0.45)), bold=False)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "Да повторим")
    pts = (("Хъшовете загиват славно при Гредетин.", "x1", 0.08, GREEN),
           ("Жив остава само Македонски — сакат и унизен.", "x1", 0.3, BAD),
           ("Затова разказвачът пита защо не е умрял с другарите си.", "x1", 0.55, BLUE))
    for i, (s, lid, f, col) in enumerate(pts):
        kk = ap(t, at(T, lid, f)); y = 200 + i * 100
        cx.set_source_rgba(*col, kk); cx.arc(140, y - 12, 12, 0, 2 * math.pi); cx.fill()
        text(cx, s, 175, y, 32, INK, kk)
    kf = ap(t, at(T, "x1", 0.86), 0.6)
    text(cx, "Сега е твой ред!", 640, 600, 54, ACCENT, kf, "c")

SCENES = [(["a0"], scene_question), (["a1", "a2"], scene_intro), (["b1", "b2", "b3"], scene_battle), (["b4"], scene_snow),
          (["c1", "c2", "c3", "c4"], scene_office), (["d1", "d2", "d3"], scene_contrast), (["e1", "e2"], scene_mistake),
          (["s1", "s2"], scene_think), (["o1", "o2", "o3"], scene_olv), (["x1"], scene_end)]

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
