# Филмче „So или such? (+ -ed и -ing)“ (английски 7 кл., Live Beat, Unit 4a)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES

SUBJ, TITLE = "Английски език · 7. клас", "So или such?"
at, W = make_sync(LINES)
C_SO, C_SUCH, C_ADJ, C_N = (0.20, 0.45, 0.85), (0.85, 0.40, 0.15), (0.25, 0.60, 0.35), (0.60, 0.30, 0.75)

def sent(cx, parts, x, y, size, k, align="c"):
    """parts = [(текст, цвят или None, подчертан?)] — изречение с оцветени думи"""
    if k <= 0: return
    full = "".join(p[0] for p in parts); w = text_w(cx, full, size)
    xx = x - w / 2 if align == "c" else x
    for s, col, ul in parts:
        ww = text_w(cx, s, size)
        if col and ul:
            cx.new_path(); cx.set_source_rgba(*col, 0.18 * k); rrect(cx, xx - 4, y - size * 0.95, ww + 8, size * 1.3, 8); cx.fill()
        text(cx, s, xx, y, size, col or INK, k)
        xx += ww

def bg(cx, s, x, y, k, size=24): ctext(cx, s, x, y, size, MUTED, k)

def face(cx, x, y, r, k, mood="bored"):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.98, 0.85, 0.55, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.set_line_width(3)
    if mood == "bored":
        cx.move_to(x - 0.45 * r, y - 0.15 * r); cx.line_to(x - 0.15 * r, y - 0.15 * r); cx.move_to(x + 0.15 * r, y - 0.15 * r); cx.line_to(x + 0.45 * r, y - 0.15 * r); cx.stroke()
        cx.move_to(x - 0.3 * r, y + 0.4 * r); cx.line_to(x + 0.3 * r, y + 0.4 * r); cx.stroke()
    else:
        for dx in (-0.3, 0.3): cx.new_path(); cx.arc(x + dx * r, y - 0.15 * r, 0.12 * r, 0, 2 * math.pi); cx.fill()
        cx.new_path(); cx.arc(x, y + 0.35 * r, 0.18 * r, 0, 2 * math.pi); cx.stroke()

def screen(cx, x, y, w, h, k, label="FILM"):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.20, 0.22, 0.28, k); rrect(cx, x - w / 2, y - h / 2, w, h, 10); cx.fill()
    cx.set_source_rgba(0.55, 0.60, 0.70, k); cx.rectangle(x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20); cx.fill()
    ctext(cx, label, x, y + 10, 28, WHITE, k)

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    k1 = ap(t, W(T, "a0", "толкова горещо")); k2 = ap(t, W(T, "a0", "толкова смешна"))
    ctext(cx, "толкова горещо", 360, 230, 36, INK, k1); ctext(cx, "толкова смешна история", 920, 230, 36, INK, k2)
    kso = ap(t, W(T, "a0", "so и")); ksu = ap(t, W(T, "a0", "such"))
    if kso > 0: arrow(cx, 360, 260, 520, 360, kso, INK, 4)
    if ksu > 0: arrow(cx, 920, 260, 760, 360, ksu, INK, 4)
    ctext(cx, "so", 560, 420, 72, C_SO, kso); ctext(cx, "such", 740, 420, 72, C_SUCH, ksu)
    topics(cx, t, ["so или such", "bored или boring"], 600, [ap(t, W(T, "a0", "коя кога")), ap(t, W(T, "a0", "bored"))])

def scene_so(cx, t, T):
    header(cx, SUBJ, TITLE, "So")
    defbox(cx, "so + прилагателно / наречие", 140, ap(t, T["b1"][0]), C_SO, 34)
    sent(cx, [("It was ", None, 0), ("so", C_SO, 1), (" ", None, 0), ("hot", C_ADJ, 1), (".", None, 0)], 640, 300, 44, ap(t, W(T, "b1", "it was so hot")))
    bg(cx, "Беше толкова горещо.", 640, 345, ap(t, W(T, "b1", "беше")))
    sent(cx, [("She ran ", None, 0), ("so", C_SO, 1), (" ", None, 0), ("quickly", C_ADJ, 1), (".", None, 0)], 640, 420, 44, ap(t, W(T, "b1", "she ran")))
    bg(cx, "Тя тичаше толкова бързо.", 640, 465, ap(t, W(T, "b1", "тя тичаше")))
    k2 = ap(t, W(T, "b2", "it was so hot that"))
    sent(cx, [("It was ", None, 0), ("so", C_SO, 1), (" hot ", None, 0), ("that", ACCENT, 1), (" we stayed on the beach.", None, 0)], 640, 560, 38, k2)
    bg(cx, "Беше толкова горещо, че останахме на плажа.", 640, 605, ap(t, W(T, "b2", "беше")))

def scene_such(cx, t, T):
    header(cx, SUBJ, TITLE, "Such")
    defbox(cx, "such + (a/an) + прилагателно + съществително", 140, ap(t, T["c1"][0]), C_SUCH, 34)
    sent(cx, [("It was ", None, 0), ("such", C_SUCH, 1), (" an ", None, 0), ("embarrassing", C_ADJ, 1), (" ", None, 0), ("story", C_N, 1), (".", None, 0)], 640, 310, 42, ap(t, W(T, "c1", "it was such")))
    bg(cx, "Беше толкова неловка история.", 640, 355, ap(t, W(T, "c1", "беше")))
    k1 = ap(t, W(T, "c2", "единствено")); k2 = ap(t, W(T, "c2", "множествено"))
    card(cx, 100, 410, 520, 200, C_SUCH, k1); ctext(cx, "единствено число", 360, 455, 24, MUTED, k1)
    sent(cx, [("such ", C_SUCH, 0), ("a", ACCENT, 1), (" lovely surprise", None, 0)], 360, 540, 34, ap(t, W(T, "c2", "such a lovely")))
    card(cx, 660, 410, 520, 200, C_SUCH, k2); ctext(cx, "множествено число — без a", 920, 455, 24, MUTED, k2)
    sent(cx, [("such ", C_SUCH, 0), ("pretty colours", None, 0)], 920, 540, 34, ap(t, W(T, "c2", "such pretty")))

def scene_many(cx, t, T):
    header(cx, SUBJ, TITLE, "So many, so much")
    k1 = ap(t, W(T, "d1", "so many")); k2 = ap(t, W(T, "d1", "so much"))
    card(cx, 100, 170, 520, 420, C_SO, k1); ctext(cx, "so many", 360, 230, 46, C_SO, k1); ctext(cx, "+ броими", 360, 275, 26, MUTED, k1)
    for i in range(12):
        if k1 > 0: cx.new_path(); cx.set_source_rgba(0.95, 0.80, 0.65, k1); cx.arc(200 + (i % 6) * 64, 360 + (i // 6) * 80, 18, 0, 2 * math.pi); cx.fill()
    ctext(cx, "so many people", 360, 540, 32, INK, ap(t, W(T, "d1", "so many people")))
    card(cx, 660, 170, 520, 420, C_SO, k2); ctext(cx, "so much", 920, 230, 46, C_SO, k2); ctext(cx, "+ неброими", 920, 275, 26, MUTED, k2)
    if k2 > 0: cx.new_path(); cx.set_source_rgba(0.45, 0.70, 0.95, k2); rrect(cx, 780, 330, 280, 140, 20); cx.fill()
    ctext(cx, "so much water", 920, 540, 32, INK, ap(t, W(T, "d1", "so much water")))

def scene_rule(cx, t, T):
    header(cx, SUBJ, TITLE, "Как да не сбъркаш")
    k = ap(t, W(T, "e1", "погледни"))
    ctext(cx, "Погледни думата след празното място:", 640, 180, 32, INK, k)
    ka = ap(t, W(T, "e1", "само прилагателно")); kn = ap(t, W(T, "e1", "има съществително"))
    card(cx, 120, 240, 480, 330, C_SO, ka); ctext(cx, "само прилагателно", 360, 300, 28, C_ADJ, ka)
    ctext(cx, "→ so", 360, 390, 60, C_SO, ap(t, W(T, "e1", "пиши so")))
    sent(cx, [("so ", C_SO, 0), ("frightening", C_ADJ, 1)], 360, 490, 32, ap(t, W(T, "e1", "пиши so")))
    card(cx, 680, 240, 480, 330, C_SUCH, kn); ctext(cx, "прилагателно + съществително", 920, 300, 26, C_N, kn)
    ctext(cx, "→ such", 920, 390, 60, C_SUCH, ap(t, W(T, "e1", "пиши such")))
    sent(cx, [("such a ", C_SUCH, 0), ("frightening", C_ADJ, 1), (" ", None, 0), ("film", C_N, 1)], 920, 490, 32, ap(t, W(T, "e1", "пиши such")))

def scene_edging(cx, t, T):
    header(cx, SUBJ, TITLE, "-ed или -ing?")
    k1 = ap(t, W(T, "f1", "-ed")); k2 = ap(t, W(T, "f2", "-ing"))
    card(cx, 100, 160, 520, 440, C_ADJ, k1); ctext(cx, "-ed: как се чувства човекът", 360, 210, 26, C_ADJ, k1)
    face(cx, 360, 330, 70, ap(t, W(T, "f1", "i am bored")), "bored")
    sent(cx, [("I am ", None, 0), ("bored", C_ADJ, 1), (".", None, 0)], 360, 470, 40, ap(t, W(T, "f1", "i am bored")))
    bg(cx, "Аз съм отегчен.", 360, 515, ap(t, W(T, "f1", "аз съм")))
    card(cx, 660, 160, 520, 440, ACCENT, k2); ctext(cx, "-ing: какво предизвиква чувството", 920, 210, 26, ACCENT, k2)
    screen(cx, 920, 330, 200, 130, ap(t, W(T, "f2", "the film")))
    sent(cx, [("The film is ", None, 0), ("boring", ACCENT, 1), (".", None, 0)], 920, 470, 40, ap(t, W(T, "f2", "the film")))
    bg(cx, "Филмът е скучен.", 920, 515, ap(t, W(T, "f2", "филмът")))
    kp = ap(t, W(T, "f2", "същото"))
    ctext(cx, "excited — exciting  ·  frightened — frightening", 640, 650, 28, INK, kp)

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешки!")
    k1 = ap(t, W(T, "g1", "it was such hot"))
    eq(cx, [("It was such hot.", {"strike": ap(t, W(T, "g1", "грешно"))})], 400, 220, 40, t)
    ctext(cx, "Грешно!", 900, 225, 44, BAD, ap(t, W(T, "g1", "грешно")))
    ctext(cx, "след such трябва съществително", 640, 290, 26, MUTED, ap(t, W(T, "g1", "след such")))
    sent(cx, [("It was ", None, 0), ("so", C_SO, 1), (" hot.", None, 0)], 640, 350, 40, ap(t, W(T, "g1", "правилно")))
    k2 = ap(t, W(T, "g2", "i was boring"))
    eq(cx, [("I was boring in the lesson.", {"strike": ap(t, W(T, "g2", "ако искаш"))})], 640, 460, 38, t)
    ctext(cx, "= ти си бил скучен за другите", 640, 510, 26, BAD, ap(t, W(T, "g2", "това значи")))
    sent(cx, [("I was ", None, 0), ("bored", C_ADJ, 1), (".", None, 0)], 640, 600, 40, ap(t, W(T, "g2", "i was bored")))
    check(cx, 520, 590, 22, ap(t, W(T, "g2", "i was bored") + 0.3))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    a1 = ap(t, W(T, "s2", "such: such")); a2 = ap(t, W(T, "s2", "so: so"))
    ctext(cx, "so или such?", 640, 180, 36, VIOLET, ap(t, T["s1"][0]))
    sent(cx, [("1. It was ", None, 0), ("____" if a1 == 0 else "such", C_SUCH if a1 else MUTED, 1), (" a frightening ", None, 0), ("film", C_N if a1 > 0 else None, a1 > 0), (".", None, 0)], 640, 300, 42, ap(t, W(T, "s1", "първо")))
    sent(cx, [("2. The film was ", None, 0), ("____" if a2 == 0 else "so", C_SO if a2 else MUTED, 1), (" ", None, 0), ("frightening", C_ADJ if a2 > 0 else None, a2 > 0), (".", None, 0)], 640, 400, 42, ap(t, W(T, "s1", "второ")))
    ctext(cx, "има съществително → such", 640, 520, 28, C_SUCH, a1)
    ctext(cx, "само прилагателно → so", 640, 570, 28, C_SO, a2)
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.85)) * (1 - ap(t, c1 - 0.2, 0.4)), 1150, 600)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("so", "+ прилагателно", C_SO, "so пред"), ("such", "+ съществително", C_SUCH, "such пред"),
                          ("-ed", "как се чувстваш", C_ADJ, "-ed"), ("-ing", "какво те кара да се чувстваш", ACCENT, "-ing")])

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_so), (["c1", "c2"], scene_such), (["d1"], scene_many), (["e1"], scene_rule),
          (["f1", "f2"], scene_edging), (["g1", "g2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
