# „Мит или факт?“ за „Натрий“ — m1 (кукичка след увода), m2 (въпросът пак + разкритие преди обобщението). Плуващите метали.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, ".."))
from myth_common import *
from light import tag, pop

SUBJ, TITLE = "Химия и опазване на околната среда · 7. клас", "Натрий"
SEG = {
 "m1": [(0.0, 1.37, "Мит или факт?"), (1.81, 3.91, "Всички метали потъват във вода."), (4.75, 5.99, "Запомни какво мислиш,"), (6.34, 7.20, "в края ще разберем.")],
 "m2": [(0.03, 2.55, "А сега: мит или факт?"), (3.20, 5.39, "Всички метали потъват във вода."), (6.07, 6.73, "Мит!"),
        (7.35, 11.18, "Натрият е по-лек от водата и плува по повърхността ѝ."), (11.76, 13.59, "А литият е още по-лек:"), (14.05, 15.89, "той плува дори в нефтено масло.")]}
S = seg_sync(SEG)
WAT, WATD, OIL, OILD = (0.62, 0.82, 0.97), (0.25, 0.52, 0.80), (0.96, 0.80, 0.36), (0.66, 0.45, 0.08)
IRON, STEEL, GOLD, COPPER = (0.45, 0.47, 0.52), (0.70, 0.74, 0.80), (0.98, 0.78, 0.22), (0.84, 0.50, 0.28)
NA, LI = (0.84, 0.86, 0.90), (0.93, 0.93, 0.95)

def _o(cx, col, k, lw=3):
    cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(lw); cx.set_line_join(1); cx.stroke()

# предметите: (0, 0) = средата
def nail(cx, k):
    cx.rotate(-0.5); cx.new_path(); cx.move_to(-52, -5); cx.line_to(38, -5); cx.line_to(58, 0); cx.line_to(38, 5); cx.line_to(-52, 5); cx.close_path(); _o(cx, IRON, k)
    cx.new_path(); rrect(cx, -62, -16, 11, 32, 3); _o(cx, IRON, k)
def key(cx, k):
    cx.rotate(0.35)
    cx.new_path(); cx.rectangle(-14, -6, 74, 12); _o(cx, GOLD, k); cx.new_path(); cx.rectangle(34, 5, 10, 17); _o(cx, GOLD, k); cx.new_path(); cx.rectangle(50, 5, 10, 13); _o(cx, GOLD, k)
    circ(cx, -34, 0, 25, GOLD, k, INK); circ(cx, -34, 0, 10, WAT, k, INK)
def spoon(cx, k):
    cx.rotate(-0.25); cx.new_path(); rrect(cx, -20, -5, 90, 10, 5); _o(cx, STEEL, k)
    cx.save(); cx.translate(-42, 0); cx.scale(1.45, 1); cx.new_path(); cx.arc(0, 0, 20, 0, 2 * math.pi); cx.restore(); _o(cx, STEEL, k)
def coin(cx, k):
    circ(cx, 0, 0, 30, COPPER, k, INK); circ(cx, 0, 0, 22, mix(COPPER, (1, 1, 1), 0.25), k); text(cx, "1", 0, 12, 34, mix(COPPER, INK, 0.5), k, "c")

def tank(cx, x, y, w, h, k, top, col, cold):
    """съд в разрез: (x, y) = горен ляв ъгъл, top = височина на повърхността"""
    if k <= 0: return
    cx.new_path(); rrect(cx, x, top, w, y + h - top, 18); cx.set_source_rgba(*col, 0.72 * k); cx.fill()
    cx.new_path(); cx.rectangle(x, top, w, 24); cx.set_source_rgba(*col, 0.72 * k); cx.fill()
    cx.new_path(); cx.move_to(x, top); cx.line_to(x + w, top); cx.set_source_rgba(*cold, k); cx.set_line_width(4); cx.stroke()
    cx.set_line_cap(1); cx.new_path(); cx.move_to(x, y); cx.line_to(x, y + h - 18); cx.arc_negative(x + 18, y + h - 18, 18, math.pi, math.pi / 2); cx.line_to(x + w - 18, y + h); cx.arc_negative(x + w - 18, y + h - 18, 18, math.pi / 2, 0); cx.line_to(x + w, y)
    cx.set_source_rgba(*INK, 0.75 * k); cx.set_line_width(5); cx.stroke()

def lump(cx, x, y, r, col, s, k):
    """парче мек метал с името си"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); q = pop(k); cx.scale(q, q); a = min(1, 2 * k)
    pts = [(-1.15, -0.25), (-0.7, -0.8), (0.55, -0.85), (1.12, -0.3), (1.0, 0.55), (0.35, 0.85), (-0.75, 0.75)]
    cx.new_path()
    for p in pts: cx.line_to(p[0] * r, p[1] * r)
    cx.close_path(); _o(cx, col, a, 3.5)
    cx.new_path(); cx.move_to(-0.62 * r, -0.52 * r); cx.line_to(0.35 * r, -0.58 * r); cx.set_source_rgba(1, 1, 1, a); cx.set_line_width(5); cx.set_line_cap(1); cx.stroke()
    text(cx, s, 0, 0.42 * r, r * 0.86, INK, a, "c"); cx.restore()

def floater(cx, x, y, r, col, s, k, surf):
    """над повърхността — ясно, под нея — през течността"""
    for y0, h, a in ((106, surf - 106, 1), (surf, 720 - surf, 0.62)):
        cx.save(); cx.rectangle(0, y0, 1280, h); cx.clip(); cx.push_group(); lump(cx, x, y, r, col, s, k); cx.pop_group_to_source(); cx.paint_with_alpha(a); cx.restore()

def splash(cx, x, y, k, col):
    if k <= 0 or k >= 1: return
    for sg in (-1, -0.5, 0.5, 1): circ(cx, x + sg * (30 + 46 * k), y - 8 - (70 - 30 * abs(sg)) * math.sin(math.pi * k), 6, col, 1 - k)

def bob(t, t1, h=16):
    """клатушкане след падане, затихва за около 1,5 s"""
    d = t - t1
    return 0 if d < 0 else h * math.exp(-2.4 * d) * math.sin(7 * d)

# ---------- m1 ----------
TX, TY, TW, TH, TOP = 90, 190, 600, 450, 290
def scene_myth(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    t0 = T["m1"][0]; tm, ts = S(T, "m1", 1, "метали"), S(T, "m1", 1, "потъват")
    tank(cx, TX, TY, TW, TH, ap(t, S(T, "m1", 1) - 0.4), TOP, WAT, WATD)
    for i, (fn, x, yb) in enumerate(((nail, 175, 596), (key, 315, 598), (spoon, 465, 604), (coin, 610, 605))):
        k = ap(t, tm - 0.45 + i * 0.12, 0.35); ti = ts + i * 0.10; f = max(0, min(1, (t - ti) / 0.95)); y = lerp(168, yb, f * f * (1.6 - 0.6 * f))
        splash(cx, x, TOP, (t - ti - 0.42) / 0.5, WATD)
        if k > 0: cx.save(); cx.translate(x, y); q = pop(k); cx.scale(q, q); fn(cx, min(1, 2 * k)); cx.restore()
    ask_signs(cx, t, t0, 860, 1090, 706)
    put(cx, 975, 330, ap(t, S(T, "m1", 2)), lambda c, k: qmark(c, 0, 0, k), sc=1.8)

# ---------- m2 ----------
def _reveal(cx, t, T):
    header(cx, SUBJ, TITLE, "Мит или факт?")
    tn = S(T, "m2", 3); tl = S(T, "m2", 4); tp = S(T, "m2", 3, "плува"); to = S(T, "m2", 5)
    tank(cx, 80, 240, 440, 400, 1, 330, WAT, WATD); tag(cx, "вода", 300, 620, 1, WATD, 28)
    cx.save(); cx.translate(175, 585); nail(cx, 1); cx.restore()          # пиронът от въпроса си стои на дъното
    cx.save(); cx.translate(425, 590); coin(cx, 1); cx.restore()
    # натрият: пада, гмурва се за малко и изплува
    k = ap(t, tn - 0.1, 0.35); f = max(0, min(1, (t - tn - 0.7) / 0.35)); y = lerp(228, 326, f * f) + bob(t, tn + 1.05, 34)
    splash(cx, 300, 330, (t - tn - 0.98) / 0.6, WATD); floater(cx, 300, y, 50, NA, "Na", k, 330)
    tag(cx, "натрий", 300, 166, k, INK, 32)
    tag(cx, "плува", 300, 440, ap(t, tp), OK, 34)
    # литият върху нефтеното масло
    kt = ap(t, to - 0.35); tank(cx, 610, 240, 300, 400, kt, 330, OIL, OILD); tag(cx, "нефтено масло", 760, 620, kt, OILD, 28)
    k = ap(t, S(T, "m2", 4, "литият") - 0.1, 0.35); f = max(0, min(1, (t - to - 0.1) / 0.4)); y = lerp(228, 312, f * f) + bob(t, to + 0.5, 22)
    splash(cx, 760, 330, (t - to - 0.45) / 0.6, OILD); floater(cx, 760, y, 50, LI, "Li", k, 330)
    tag(cx, "литий", 760, 166, k, INK, 32)
    tag(cx, "плува", 760, 440, ap(t, S(T, "m2", 5, "плува")), OK, 34)
    reveal_signs(cx, t, S(T, "m2", 2), False, 1080, 1080, 660, 0.95)

scene_reveal = with_question(scene_myth, _reveal, "m1", "m2", 3.20, 5.39, 1.81)
