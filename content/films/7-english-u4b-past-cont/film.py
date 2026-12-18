# Филмче „Past continuous и past simple: when, while, as“ (английски 7 кл., Live Beat, Unit 4b)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES

SUBJ, TITLE = "Английски език · 7. клас", "Past continuous и past simple"
at, W = make_sync(LINES)
C_PC, C_PS, C_CONJ = (0.20, 0.45, 0.85), (0.88, 0.42, 0.12), (0.50, 0.25, 0.80)

def sent(cx, parts, x, y, size, k, align="c"):
    if k <= 0: return
    full = "".join(p[0] for p in parts); w = text_w(cx, full, size)
    xx = x - w / 2 if align == "c" else x
    for s, col, ul in parts:
        ww = text_w(cx, s, size)
        if col and ul:
            cx.new_path(); cx.set_source_rgba(*col, 0.16 * k); rrect(cx, xx - 4, y - size * 0.95, ww + 8, size * 1.3, 8); cx.fill()
        text(cx, s, xx, y, size, col or INK, k)
        xx += ww

def bg(cx, s, x, y, k, size=24): ctext(cx, s, x, y, size, MUTED, k)

def timeline(cx, y, k, x0=140, x1=1140):
    if k <= 0: return
    arrow(cx, x0, y, x1, y, k, INK, 3); text(cx, "сега", x1 - 10, y + 32, 20, MUTED, k, "r")

def longbar(cx, xa, xb, y, k, label="", grow=1.0):
    if k <= 0: return
    xb2 = lerp(xa, xb, grow)
    cx.new_path(); cx.set_source_rgba(*C_PC, 0.85 * k); rrect(cx, xa, y - 14, max(1, xb2 - xa), 28, 14); cx.fill()
    for i in range(int((xb2 - xa) / 30)):
        cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.5 * k); cx.arc(xa + 18 + i * 30, y, 3, 0, 2 * math.pi); cx.fill()
    if label: ctext(cx, label, (xa + xb) / 2, y - 30, 24, C_PC, k)

def flash(cx, x, y, k, label="", above=True):
    if k <= 0: return
    s = 30 * (0.7 + 0.3 * k)
    cx.new_path(); cx.set_source_rgba(*C_PS, k)
    for px, py in ((0.1, -1), (-0.45, 0.1), (0, 0.1), (-0.15, 1), (0.45, -0.2), (0, -0.2)): cx.line_to(x + px * s, y + py * s)
    cx.close_path(); cx.fill()
    if label: ctext(cx, label, x, y + (-42 if above else 58), 24, C_PS, k)

def plate(cx, x, y, s, k, spill=0.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); cx.save(); cx.translate(x, y); cx.scale(s, s * 0.35); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill_preserve()
    cx.set_source_rgba(*INK, 0.4 * k); cx.set_line_width(2); cx.stroke()
    cx.new_path(); cx.set_source_rgba(0.85, 0.35, 0.20, k); cx.save(); cx.translate(x, y); cx.scale(s * 0.5, s * 0.15); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    if spill > 0:
        for dx, dy, r in ((0.9, -0.4, 0.12), (1.1, -0.1, 0.08), (1.25, -0.5, 0.06)):
            cx.new_path(); cx.set_source_rgba(0.85, 0.35, 0.20, spill * k); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); cx.fill()

def shirt(cx, x, y, s, k, stain=0.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.60, 0.80, 0.95, k)
    for px, py in ((-0.3, -0.5), (-0.6, -0.3), (-0.5, -0.05), (-0.35, -0.15), (-0.35, 0.5), (0.35, 0.5), (0.35, -0.15), (0.5, -0.05), (0.6, -0.3), (0.3, -0.5), (0.12, -0.42), (-0.12, -0.42)):
        cx.line_to(x + px * s, y + py * s)
    cx.close_path(); cx.fill()
    if stain > 0: cx.new_path(); cx.set_source_rgba(0.85, 0.35, 0.20, stain * k); cx.arc(x + 0.05 * s, y + 0.1 * s, 0.12 * s, 0, 2 * math.pi); cx.fill()

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    kp = ap(t, W(T, "a0", "вечерях")); ks = ap(t, W(T, "a0", "разлях"))
    plate(cx, 380, 300, 120, kp, ks); shirt(cx, 830, 290, 200, ks, ks)
    ctext(cx, "вечерях", 380, 420, 30, INK, kp); ctext(cx, "разлях соса", 830, 420, 30, INK, ks)
    kb = ap(t, W(T, "a0", "минало"))
    ctext(cx, "на български: минало време", 640, 470, 26, MUTED, kb * (1 - ap(t, W(T, "a0", "английски"))))
    ke = ap(t, W(T, "a0", "английски"))
    ctext(cx, "past continuous", 380, 480, 32, C_PC, ke); ctext(cx, "past simple", 830, 480, 32, C_PS, ke)
    topics(cx, t, ["when", "while", "as"], 600, [ap(t, W(T, "a0", "when")), ap(t, W(T, "a0", "while")), ap(t, W(T, "a0", "as."))], C_CONJ, 36)

def scene_two(cx, t, T):
    header(cx, SUBJ, TITLE, "Дълго и кратко действие")
    timeline(cx, 330, ap(t, T["b1"][0]))
    kb = ap(t, W(T, "b1", "в ход"))
    longbar(cx, 260, 900, 330, kb, "в ход", ap(t, W(T, "b1", "в ход"), 2.0))
    kf = ap(t, W(T, "b1", "образува"))
    if kf > 0:
        sent(cx, [("was / were", C_PC, 1), (" + ", None, 0), ("-ing", C_PC, 1)], 640, 200, 34, kf)
    sent(cx, [("I ", None, 0), ("was having", C_PC, 1), (" dinner.", None, 0)], 640, 440, 40, ap(t, W(T, "b1", "i was having")))
    bg(cx, "Вечерях.", 640, 480, ap(t, W(T, "b1", "вечерях")))
    kps = ap(t, T["b2"][0])
    flash(cx, 600, 330, kps, "")
    if kps > 0 and t < T["b3"][0] - 0.2:
        sent(cx, [("I ", None, 0), ("spilt", C_PS, 1), (" some sauce.", None, 0)], 640, 570, 40, ap(t, W(T, "b2", "i spilt")))
        bg(cx, "Разлях сос. — кратко, завършено", 640, 610, ap(t, W(T, "b2", "разлях")))
    kc = ap(t, T["b3"][0])
    if kc > 0:
        cx.new_path(); cx.set_source_rgba(*PAPER, kc); cx.rectangle(0, 520, 1280, 200); cx.fill()
        ctext(cx, "прекъсва", 600, 395, 22, C_PS, kc)
        sent(cx, [("While", C_CONJ, 1), (" I ", None, 0), ("was having", C_PC, 1), (" dinner, I ", None, 0), ("spilt", C_PS, 1), (" some sauce.", None, 0)], 640, 580, 38, ap(t, W(T, "b3", "while i")))
        bg(cx, "Докато вечерях, разлях сос.", 640, 625, ap(t, W(T, "b3", "докато")))

def scene_conj(cx, t, T):
    header(cx, SUBJ, TITLE, "while, as, when")
    if t < T["c3"][0] - 0.2:
        k1 = ap(t, T["c1"][0]); k2 = ap(t, T["c2"][0])
        card(cx, 100, 140, 1080, 250, C_PC, k1, 0.04)
        text(cx, "while / as + дълго действие", 130, 185, 28, C_CONJ, k1)
        sent(cx, [("As", C_CONJ, 1), (" I ", None, 0), ("was rubbing", C_PC, 1), (" the stain, I ", None, 0), ("knocked over", C_PS, 1), (" a glass.", None, 0)], 640, 265, 34, ap(t, W(T, "c1", "as i was")))
        bg(cx, "Докато търках петното, съборих една чаша.", 640, 310, ap(t, W(T, "c1", "докато")))
        longbar(cx, 300, 800, 355, ap(t, W(T, "c1", "as i was")), "", 1); flash(cx, 650, 355, ap(t, W(T, "c1", "knocked")), "")
        card(cx, 100, 420, 1080, 250, C_PS, k2, 0.04)
        text(cx, "when + кратко действие", 130, 465, 28, C_CONJ, k2)
        sent(cx, [("I ", None, 0), ("was watching", C_PC, 1), (" TV ", None, 0), ("when", C_CONJ, 1), (" the phone ", None, 0), ("rang", C_PS, 1), (".", None, 0)], 640, 545, 34, ap(t, W(T, "c2", "i was watching")))
        bg(cx, "Гледах телевизия, когато телефонът звънна.", 640, 590, ap(t, W(T, "c2", "гледах")))
        longbar(cx, 300, 800, 635, ap(t, W(T, "c2", "i was watching")), "", 1); flash(cx, 700, 635, ap(t, W(T, "c2", "rang")), "")
        return
    ctext(cx, "две кратки действия едно след друго", 640, 180, 30, INK, ap(t, W(T, "c3", "две кратки")))
    timeline(cx, 340, ap(t, T["c3"][0]))
    k1 = ap(t, W(T, "c3", "got")); k2 = ap(t, W(T, "c3", "realised"))
    flash(cx, 460, 340, k1, "got home"); flash(cx, 760, 340, k2, "realised")
    arrow(cx, 500, 300, 720, 300, k2, MUTED, 3)
    sent(cx, [("When", C_CONJ, 1), (" I ", None, 0), ("got", C_PS, 1), (" home, I ", None, 0), ("realised", C_PS, 1), (" my top was dirty.", None, 0)], 640, 480, 36, ap(t, W(T, "c3", "when i got")))
    bg(cx, "Когато се прибрах, видях, че блузата ми е мръсна.", 640, 525, ap(t, W(T, "c3", "когато")))
    ctext(cx, "и двете — past simple", 640, 610, 30, C_PS, ap(t, W(T, "c3", "и двете")))

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2); kw = ap(t, T["i2"][0])
    eq(cx, [("I ", {"a": k}), ("watched", {"a": k, "c": BAD, "strike": ap(t, W(T, "i2", "щом"), 0.6)}), (" TV when the phone rang.", {"a": k})], 640, 220, 40, t, gap=0)
    if kw > 0:
        timeline(cx, 350, kw, 240, 1040)
        ok = ap(t, W(T, "i2", "щом"), 0.6)
        flash(cx, 560, 350, kw, "rang", False)
        if ok < 1:
            cx.new_path(); cx.set_source_rgba(*C_PC, 0.85 * kw * (1 - ok)); rrect(cx, 600, 336, 300, 28, 14); cx.fill()
            ctext(cx, "телевизорът — чак след звъна?", 750, 310, 22, BAD, kw * (1 - ok))
        longbar(cx, 320, 900, 350, ok, "", 1)
    sent(cx, [("I ", None, 0), ("was watching", C_PC, 1), (" TV when the phone rang.", None, 0)], 640, 510, 40, ap(t, W(T, "i2", "i was watching")))
    ctext(cx, "гледането е било в ход → past continuous", 640, 570, 28, OK, ap(t, W(T, "i2", "в ход")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    ka = ap(t, T["s2"][0])
    ctext(cx, "Сложи глаголите в правилното време:", 640, 190, 30, INK, ap(t, W(T, "s1", "сложи")))
    if ka < 1:
        sent(cx, [("I ", None, 0), ("(walk)", C_PC, 1), (" home when I ", None, 0), ("(see)", C_PS, 1), (" a fox.", None, 0)], 640, 320, 44, ap(t, W(T, "s1", "walk")) * (1 - ka))
    if ka > 0:
        sent(cx, [("I ", None, 0), ("was walking", C_PC, 1), (" home when I ", None, 0), ("saw", C_PS, 1), (" a fox.", None, 0)], 640, 320, 44, ka)
        timeline(cx, 460, ap(t, W(T, "s2", "ходенето")), 240, 1040)
        longbar(cx, 320, 900, 460, ap(t, W(T, "s2", "ходенето")), "was walking", 1)
        flash(cx, 700, 460, ap(t, W(T, "s2", "лисицата")), "saw", False)
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1180, 640)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Дълго, в ход", "past continuous — while, as", C_PC, "дълго"), ("Кратко, прекъсва", "past simple — when", C_PS, "кратко действие, което"),
                          ("Две кратки", "и двете past simple", C_CONJ, "две кратки")])

SCENES = [(["a0"], scene_overture), (["b1", "b2", "b3"], scene_two), (["c1", "c2", "c3"], scene_conj), (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
