# Филмче „Светлина“ (физика 7 кл., Клет, урок 13)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES

SUBJ, TITLE = "Физика и астрономия · 7. клас", "Светлина"
at, W = make_sync(LINES)
SUNC, LIGHT, SPACE, MOONC, EARTHC = (0.98, 0.72, 0.15), (0.98, 0.85, 0.30), (0.08, 0.10, 0.20), (0.82, 0.82, 0.80), (0.25, 0.50, 0.85)
HOT, COLD = (0.90, 0.45, 0.15), (0.25, 0.55, 0.90)

def sun(cx, x, y, r, k, t=0.0):
    if k <= 0: return
    for i in range(4, 0, -1):
        cx.new_path(); cx.set_source_rgba(*SUNC, 0.08 * k); cx.arc(x, y, r + i * 10, 0, 2 * math.pi); cx.fill()
    cx.set_line_width(4)
    for i in range(12):
        a = i * math.pi / 6 + t * 0.2
        cx.set_source_rgba(*SUNC, k); cx.move_to(x + (r + 6) * math.cos(a), y + (r + 6) * math.sin(a)); cx.line_to(x + (r + 22) * math.cos(a), y + (r + 22) * math.sin(a)); cx.stroke()
    cx.new_path(); cx.set_source_rgba(*SUNC, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()

def star(cx, x, y, r, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 0.95, 0.6, k)
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        cx.line_to(x + rr * math.cos(a), y + rr * math.sin(a))
    cx.close_path(); cx.fill()

def candle(cx, x, y, s, k, t=0.0):
    if k <= 0: return
    cx.set_source_rgba(0.95, 0.92, 0.85, k); rrect(cx, x - 0.12 * s, y - 0.5 * s, 0.24 * s, 0.6 * s, 4); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(2); cx.move_to(x, y - 0.5 * s); cx.line_to(x, y - 0.56 * s); cx.stroke()
    fl = 1 + 0.06 * math.sin(t * 9)
    for i in range(3, 0, -1):
        cx.new_path(); cx.set_source_rgba(*LIGHT, 0.08 * k); cx.arc(x, y - 0.72 * s, 0.12 * s * i * 1.4, 0, 2 * math.pi); cx.fill()
    cx.new_path(); cx.set_source_rgba(0.98, 0.65, 0.15, k); cx.move_to(x, y - 0.95 * s * fl); cx.curve_to(x + 0.1 * s, y - 0.75 * s, x + 0.08 * s, y - 0.6 * s, x, y - 0.58 * s)
    cx.curve_to(x - 0.08 * s, y - 0.6 * s, x - 0.1 * s, y - 0.75 * s, x, y - 0.95 * s * fl); cx.fill()

def led(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.40, 0.85, 0.55, 0.3 * k); cx.arc(x, y - 0.3 * s, 0.35 * s, 0, 2 * math.pi); cx.fill()
    cx.new_path(); cx.set_source_rgba(0.40, 0.85, 0.55, k); cx.move_to(x - 0.15 * s, y - 0.1 * s); cx.line_to(x - 0.15 * s, y - 0.35 * s); cx.arc(x, y - 0.35 * s, 0.15 * s, math.pi, 0); cx.line_to(x + 0.15 * s, y - 0.1 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.move_to(x - 0.07 * s, y - 0.1 * s); cx.line_to(x - 0.07 * s, y + 0.3 * s); cx.move_to(x + 0.07 * s, y - 0.1 * s); cx.line_to(x + 0.07 * s, y + 0.22 * s); cx.stroke()

def neon(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.95, 0.30, 0.55, 0.25 * k); cx.set_line_width(0.22 * s); cx.set_line_cap(1)
    cx.move_to(x - 0.4 * s, y); cx.curve_to(x - 0.2 * s, y - 0.5 * s, x + 0.2 * s, y + 0.5 * s, x + 0.4 * s, y); cx.stroke()
    cx.set_source_rgba(0.95, 0.30, 0.55, k); cx.set_line_width(0.07 * s)
    cx.move_to(x - 0.4 * s, y); cx.curve_to(x - 0.2 * s, y - 0.5 * s, x + 0.2 * s, y + 0.5 * s, x + 0.4 * s, y); cx.stroke()

def laser(cx, x, y, s, k, beam=0.0, x2=None, col=(0.90, 0.15, 0.15)):
    if k <= 0: return
    cx.set_source_rgba(0.35, 0.38, 0.45, k); rrect(cx, x - 0.45 * s, y - 0.12 * s, 0.6 * s, 0.24 * s, 6); cx.fill()
    if beam > 0:
        xe = x2 if x2 is not None else x + 1.4 * s
        cx.set_source_rgba(*col, k * beam); cx.set_line_width(4); cx.move_to(x + 0.15 * s, y); cx.line_to(lerp(x + 0.15 * s, xe, beam), y); cx.stroke()

def moon(cx, x, y, r, k, lit_from=-1.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.35, 0.36, 0.40, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.save(); cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.clip()
    cx.new_path(); cx.set_source_rgba(*MOONC, k); cx.rectangle(x - r if lit_from < 0 else x, y - r, r, 2 * r); cx.fill(); cx.restore()

def earth(cx, x, y, r, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*EARTHC, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    for dx, dy, rr in ((-0.3, -0.2, 0.35), (0.35, 0.25, 0.3), (0.1, -0.5, 0.18)):
        cx.new_path(); cx.set_source_rgba(0.35, 0.70, 0.40, k); cx.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); cx.fill()

def space(cx, k):
    if k <= 0: return
    cx.set_source_rgba(*SPACE, k); cx.rectangle(0, 106, 1280, 614); cx.fill()
    rnd = random.Random(3)
    for i in range(70):
        cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.6 * k); cx.arc(rnd.random() * 1280, 110 + rnd.random() * 600, 1.2 + rnd.random() * 1.2, 0, 2 * math.pi); cx.fill()

def eye(cx, x, y, s, k, op=1.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(1, 0.55 * max(0.05, op))
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); cx.arc(0, 0, s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(4 / 0.55); cx.arc(0, 0, s, 0, 2 * math.pi); cx.stroke(); cx.restore()
    if op > 0.3:
        cx.new_path(); cx.set_source_rgba(0.30, 0.55, 0.40, k); cx.arc(x, y, 0.4 * s * 0.55, 0, 2 * math.pi); cx.fill()
        cx.new_path(); cx.set_source_rgba(*INK, k); cx.arc(x, y, 0.18 * s * 0.55, 0, 2 * math.pi); cx.fill()

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    k = ap(t, W(T, "a0", "отваряш"))
    eye(cx, 640, 300, 140, k, ap(t, W(T, "a0", "отваряш"), 1.2))
    kl = ap(t, W(T, "a0", "благодарение"))
    if kl > 0:
        for i in range(5): arrow(cx, 200, 200 + i * 40, 470, 280 + i * 10, kl, SUNC, 3)
        sun(cx, 150, 260, 45, kl, t)
    topics(cx, t, ["откъде идва", "по какъв път", "колко бързо"], 560, [ap(t, W(T, "a0", "откъде")), ap(t, W(T, "a0", "по какъв")), ap(t, W(T, "a0", "колко бързо"))], INK, 30)

def scene_sources(cx, t, T):
    header(cx, SUBJ, TITLE, "Източници на светлина")
    if t < T["b3"][0] - 0.2:
        defbox(cx, "Източник на светлина — тяло, което само излъчва светлина.", 140, ap(t, W(T, "b1", "нарича")), SUNC, 28)
        kh = ap(t, W(T, "b1", "слънцето")); kc = ap(t, T["b2"][0])
        card(cx, 100, 250, 520, 400, HOT, kh, 0.05); ctext(cx, "топлинни", 360, 295, 30, HOT, ap(t, W(T, "b1", "топлинни")))
        sun(cx, 200, 400, 40, ap(t, W(T, "b1", "слънцето")), t); star(cx, 360, 400, 34, ap(t, W(T, "b1", "звездите")))
        candle(cx, 520, 470, 140, ap(t, W(T, "b1", "свещта")), t)
        ctext(cx, "над ≈ 500 °C", 360, 610, 26, HOT, ap(t, W(T, "b1", "петстотин")))
        card(cx, 660, 250, 520, 400, COLD, kc, 0.05); ctext(cx, "студени", 920, 295, 30, COLD, kc)
        led(cx, 760, 430, 110, ap(t, W(T, "b2", "светодиодът"))); neon(cx, 920, 410, 140, ap(t, W(T, "b2", "неоновата")))
        laser(cx, 1060, 430, 120, ap(t, W(T, "b2", "лазерът")), ap(t, W(T, "b2", "лазерът"), 1.0), 1170)
        ctext(cx, "светят, без да се нагорещяват", 920, 610, 22, COLD, ap(t, W(T, "b2", "без")))
        return
    space(cx, ap(t, T["b3"][0], 0.6))
    sun(cx, 160, 400, 70, 1, t); moon(cx, 900, 400, 80, ap(t, W(T, "b3", "луната")), -1)
    kr = ap(t, W(T, "b3", "отразява"))
    for i in range(4):
        y = 340 + i * 40; arrow(cx, 260, y, 815, y, kr, SUNC, 3)
    if kr > 0:
        for i in range(3): arrow(cx, 985, 380 + i * 20, 1200, 300 + i * 60, kr, (0.95, 0.95, 0.85), 3)
    ctext(cx, "не свети сама — отразява слънчевата светлина", 640, 640, 28, WHITE, kr)
    ctext(cx, "Луната?", 900, 270, 32, WHITE, ap(t, W(T, "b3", "луната")))

def scene_travel(cx, t, T):
    header(cx, SUBJ, TITLE, "Как се разпространява")
    if t < T["c2"][0] - 0.2:
        k = ap(t, T["c1"][0], 0.6); space(cx, k)
        sun(cx, 170, 400, 70, k, t); earth(cx, 1100, 400, 50, k)
        f = (t * 0.5) % 1
        for i in range(3):
            y = 380 + i * 20; x = lerp(260, 1040, (f + i * 0.33) % 1)
            cx.new_path(); cx.set_source_rgba(*LIGHT, k); cx.arc(x, y, 6, 0, 2 * math.pi); cx.fill()
        ctext(cx, "светлината пътува и през празното пространство (вакуум)", 640, 640, 26, WHITE, ap(t, W(T, "c1", "светлината може")))
        ctext(cx, "звукът — не", 640, 200, 26, (0.9, 0.5, 0.5), ap(t, W(T, "c1", "звукът")))
        return
    if t < T["c3"][0] - 0.2:
        ctext(cx, "праволинейно", 640, 180, 40, SUNC, ap(t, W(T, "c2", "праволинейно")))
        for i, s in enumerate(("въздух", "вода", "стъкло")):
            kk = ap(t, W(T, "c2", s)); cx.set_source_rgba(*[(0.92, 0.95, 1.0), (0.75, 0.88, 0.98), (0.85, 0.95, 0.93)][i], kk); rrect(cx, 140 + i * 340, 240, 320, 220, 14); cx.fill()
            ctext(cx, s, 300 + i * 340, 280, 24, INK, kk)
        kl = ap(t, W(T, "c2", "светлинен"))
        arrow(cx, 180, 400, 1080, 400, ap(t, W(T, "c2", "праволинейно")), (0.85, 0.55, 0.0), 5)
        if kl > 0: text(cx, "светлинен лъч", 640, 560, 34, (0.85, 0.55, 0.0), kl, "c")
        return
    # сянка + свещ/лазер
    k = ap(t, T["c3"][0])
    sun(cx, 160, 300, 40, k, t)
    cx.set_source_rgba(*INK, k); rrect(cx, 420, 250, 60, 110, 8); cx.fill()
    for y in (240, 270, 300, 330, 360):
        arrow(cx, 210, 300, 1000, lerp(300, y + (y - 300) * 3.2, 1) if True else y, 0, SUNC, 2)
    for yy in (180, 210, 390, 420):
        arrow(cx, 210, 300, 700, 300 + (yy - 300) * 1.6, k, SUNC, 2)
    ks = ap(t, W(T, "c3", "сянка"))
    if ks > 0:
        cx.new_path(); cx.set_source_rgba(0.2, 0.2, 0.25, 0.35 * ks); cx.move_to(480, 250); cx.line_to(720, 200); cx.line_to(720, 420); cx.line_to(480, 360); cx.close_path(); cx.fill()
        text(cx, "сянка", 620, 315, 26, INK, ks, "c")
    kc = ap(t, W(T, "c3", "свещта")); kz = ap(t, W(T, "c3", "лазерът"))
    card(cx, 790, 170, 400, 220, INK, kc, 0.04); candle(cx, 990, 330, 130, kc, t)
    if kc > 0:
        for i in range(10):
            a = i * math.pi / 5; arrow(cx, 990 + 30 * math.cos(a), 245 + 30 * math.sin(a), 990 + 90 * math.cos(a), 245 + 90 * math.sin(a), kc, SUNC, 2)
    text(cx, "във всички посоки", 990, 380, 20, INK, kc, "c")
    card(cx, 140, 470, 1050, 180, INK, kz, 0.04); laser(cx, 260, 560, 160, kz, ap(t, W(T, "c3", "сноп"), 1.0), 1150)
    text(cx, "тесен сноп", 700, 630, 24, BAD, ap(t, W(T, "c3", "сноп")), "c")

def scene_speed(cx, t, T):
    header(cx, SUBJ, TITLE, "Скорост на светлината")
    if t < T["d2"][0] - 0.2:
        ctext(cx, "най-бързото нещо в природата", 640, 180, 32, SUNC, ap(t, W(T, "d1", "най-бързото")))
        kv = ap(t, W(T, "d1", "триста"))
        if kv > 0: eq(cx, [("c ≈ 300 000 km/s", {"a": kv})], 640, 260, 44, t)
        ke = ap(t, W(T, "d1", "обиколила"))
        earth(cx, 640, 470, 110, ke)
        if ke > 0:
            n = min(7.5, max(0, (t - W(T, "d1", "обиколила")) * 3.5))
            a0 = -math.pi / 2; a1 = a0 + 2 * math.pi * n
            cx.set_source_rgba(*SUNC, ke); cx.set_line_width(4); cx.new_path(); cx.arc(640, 470, 135, a0, a1); cx.stroke()
            text(cx, "× %.1f" % n if n < 7.5 else "× 7,5 за 1 s", 820, 480, 32, SUNC, ke)
        return
    rows = [("вакуум", 300000, "300 000", "вакуум", "T"), ("въздух", 299700, "≈ 299 700", "въздуха", "d2"), ("вода", 226000, "≈ 226 000", "водата", "d2"), ("диамант", 124000, "≈ 124 000", "диаманта", "d2")]
    for i, (s, v, lab, w, lid) in enumerate(rows):
        kk = ap(t, W(T, "d2", w)) if lid == "d2" else ap(t, T["d2"][0])
        y = 180 + i * 80; text(cx, s, 270, y + 30, 28, INK, kk, "r")
        L = 700 * v / 300000 * ap(t, (W(T, "d2", w) if lid == "d2" else T["d2"][0]), 1.0)
        cx.set_source_rgba(*SUNC, kk); rrect(cx, 290, y + 5, max(1, L), 36, 10); cx.fill()
        text(cx, lab + " km/s", 1010, y + 32, 24, INK, kk)
    defbox(cx, "Колкото по-бавно се движи светлината в една среда, толкова по-голяма е оптичната ѝ плътност.", 520, ap(t, W(T, "d3", "запиши")), VIOLET, 26)

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2); kw = ap(t, T["i2"][0])
    text(cx, "Някой е написал:", 140, 180, 26, MUTED, k)
    eq(cx, [("„Луната е източник на светлина.“", {"strike": ap(t, at(T, "i2", 0.02))})], 640, 260, 42, t)
    ctext(cx, "Грешно!", 640, 345, 56, BAD, kw)
    ko = ap(t, W(T, "i2", "осветено"))
    for i, ph in enumerate((0.15, 0.4, 0.75, 1.0)):
        x = 360 + i * 190; kk = ap(t, W(T, "i2", "различна") + 0.3 * i)
        cx.new_path(); cx.set_source_rgba(0.35, 0.36, 0.40, kk); cx.arc(x, 500, 55, 0, 2 * math.pi); cx.fill()
        cx.save(); cx.new_path(); cx.arc(x, 500, 55, 0, 2 * math.pi); cx.clip(); cx.new_path(); cx.set_source_rgba(*MOONC, kk); cx.rectangle(x + 55 - 110 * ph, 445, 110 * ph, 110); cx.fill(); cx.restore()
    ctext(cx, "осветено тяло — отразява светлината на Слънцето", 640, 420, 26, INK, ko)
    ctext(cx, "виждаме само осветената част", 640, 620, 26, MUTED, ap(t, W(T, "i2", "осветената")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0 = T["s1"][1]; c1 = c0 + 6.8
    k = ap(t, T["s1"][0], 0.6)
    space(cx, k); earth(cx, 180, 360, 60, k); moon(cx, 1100, 360, 34, k, -1)
    kb = ap(t, W(T, "s1", "лазерен"))
    if kb > 0:
        f = ((t - W(T, "s1", "лазерен")) * 0.4) % 2
        xb = 240 + 820 * (f if f < 1 else 2 - f)
        cx.set_source_rgba(0.95, 0.20, 0.20, kb); cx.set_line_width(3); cx.move_to(240, 360); cx.line_to(xb, 360); cx.stroke()
        cx.new_path(); cx.arc(xb, 360, 6, 0, 2 * math.pi); cx.fill()
    text(cx, "t = 2,5 s (натам и обратно)", 640, 230, 28, WHITE, ap(t, W(T, "s1", "връща")), "c")
    text(cx, "разстоянието до Луната = ?", 640, 480, 34, SUNC, ap(t, W(T, "s1", "колко")), "c")
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1170, 620)

def scene_solve(cx, t, T):
    header(cx, SUBJ, TITLE, "Решението стъпка по стъпка")
    # горе: Земя — Луна, лъч натам и обратно
    k = ap(t, T["s2"][0])
    cx.set_source_rgba(*SPACE, k); rrect(cx, 60, 125, 1160, 210, 18); cx.fill()
    earth(cx, 150, 230, 45, k); moon(cx, 1120, 230, 28, k, -1)
    cx.set_source_rgba(0.75, 0.80, 0.85, k); cx.rectangle(1086, 214, 6, 32); cx.fill()
    text(cx, "огледало", 1089, 285, 18, WHITE, ap(t, W(T, "s2", "огледало")), "c")
    kt = ap(t, W(T, "s2", "тръгва"), 1.2); kr = ap(t, W(T, "s2", "обратно"), 1.2)
    if kt > 0: arrow(cx, 200, 205, lerp(200, 1080, kt), 205, k, (0.95, 0.25, 0.25), 4); text(cx, "натам", 640, 190, 22, (1, 0.6, 0.6), kt, "c")
    if kr > 0: arrow(cx, 1080, 255, lerp(1080, 200, kr), 255, k, (0.95, 0.25, 0.25), 4); text(cx, "обратно", 640, 290, 22, (1, 0.6, 0.6), kr, "c")
    k2 = ap(t, W(T, "s2", "два пъти"))
    if k2 > 0: text(cx, "за 2,5 s → разстоянието 2 пъти", 640, 320, 22, SUNC, k2, "c")
    # стъпка 1
    k3 = ap(t, T["s3"][0])
    if k3 > 0:
        text(cx, "1.", 90, 420, 34, ACCENT, k3); text(cx, "целият път", 140, 420, 26, MUTED, k3)
        eq(cx, [("път", {"a": ap(t, W(T, "s3", "пътят"))}), ("=", {"a": ap(t, W(T, "s3", "равен"))}), ("скорост", {"a": ap(t, W(T, "s3", "скоростта"))}), ("·", {"a": ap(t, W(T, "s3", "умножена"))}), ("време", {"a": ap(t, W(T, "s3", "времето"))})], 790, 420, 34, t)
        kn = ap(t, W(T, "s3", "триста"))
        if kn > 0:
            x0, tw, _ = eq(cx, [("300 000 km/s", {"a": kn, "blink": W(T, "s3", "триста")}), ("·", {"a": kn}), ("2,5 s", {"a": ap(t, W(T, "s3", "по две")), "blink": W(T, "s3", "по две")}), ("=", {"a": ap(t, W(T, "s3", "прави"))})], 560, 490, 36, t)
            text(cx, "750 000 km", x0 + tw + 16, 503, 38, (0.85, 0.55, 0.0), ap(t, W(T, "s3", "седемстотин")))
    # стъпка 2
    k4 = ap(t, T["s4"][0])
    if k4 > 0:
        text(cx, "2.", 90, 580, 34, ACCENT, k4); text(cx, "до Луната — половината", 140, 580, 26, MUTED, ap(t, W(T, "s4", "половината")))
        kd = ap(t, W(T, "s4", "делено"))
        if kd > 0:
            x0, tw, _ = eq(cx, [("§750 000 km|2", {"a": kd, "blink": W(T, "s4", "делено")}), ("=", {"a": ap(t, W(T, "s4", "прави"))})], 380, 650, 36, t)
            text(cx, "375 000 km", x0 + tw + 16, 664, 40, OK, ap(t, W(T, "s4", "седемдесет")))
    k5 = ap(t, T["s5"][0])
    if k5 > 0:
        cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.95 * k5); rrect(cx, 820, 540, 400, 150, 16); cx.fill()
        cx.set_source_rgba(*BAD, k5); cx.set_line_width(3); rrect(cx, 820, 540, 400, 150, 16); cx.stroke()
        text(cx, "Внимавай!", 1020, 580, 26, BAD, k5, "c"); text(cx, "без „: 2“ → 750 000 km —", 1020, 620, 20, INK, ap(t, W(T, "s5", "забравиш")), "c")
        text(cx, "два пъти повече", 1020, 650, 20, INK, ap(t, W(T, "s5", "по-голямо")), "c")

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Източници", "топлинни и студени; Луната отразява", HOT, "източниците"), ("Път", "и във вакуум, праволинейно", SUNC, "праволинейно"),
                          ("Скорост", "≈ 300 000 km/s във вакуум", INK, "триста"), ("Среди", "по-плътна среда — по-бавно", VIOLET, "по-плътните")])

SCENES = [(["a0"], scene_overture), (["b1", "b2", "b3"], scene_sources), (["c1", "c2", "c3"], scene_travel), (["d1", "d2", "d3"], scene_speed),
          (["i1", "i2"], scene_err), (["s1"], scene_you), (["s2", "s3", "s4", "s5"], scene_solve), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
