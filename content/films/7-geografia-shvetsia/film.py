# Филмче „Швеция“ (география 7 кл., Анубис)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
# Картата: geo.py + countries-50m.json от 7-geografia-politicheska-karta (Natural Earth). Езерата са схематични елипси.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE); sys.path.append(os.path.join(HERE, "..", "7-geografia-politicheska-karta"))
from engine import *
from film_common import *
from lines import LINES
import geo

SUBJ, TITLE = "География и икономика · 7. клас", "Швеция"
at, W = make_sync(LINES)
SEA = (0.83, 0.90, 0.96); GRAYL = (0.90, 0.89, 0.86); SWE = (0.98, 0.80, 0.30); LAKE = (0.62, 0.80, 0.95)
FOREST = (0.25, 0.55, 0.30); ORE = (0.55, 0.35, 0.30); TECH = (0.20, 0.45, 0.85)

P = geo.make_proj(17.5, 61.0, 440, 420, 2050)
NAMES = ["Sweden", "Norway", "Finland", "Denmark", "Estonia", "Latvia", "Lithuania", "Russia", "Germany", "Poland", "Belarus", "Netherlands", "United Kingdom", "Iceland"]
PATHS = {}
for n in NAMES:
    if n not in geo.COUNTRIES: continue
    polys = []
    for poly in geo.COUNTRIES[n]:
        for r in poly:
            pts = [P(lo, la) for lo, la in r if -10 < lo < 45 and 50 < la < 75]
            if len(pts) > 2: polys.append(pts)
    PATHS[n] = polys

def draw_map(cx, colf):
    cx.save(); cx.rectangle(0, 106, 880, 614); cx.clip()
    cx.set_source_rgb(*SEA); cx.paint()
    for n, polys in PATHS.items():
        cx.new_path()
        for pts in polys:
            cx.move_to(*pts[0])
            for p in pts[1:]: cx.line_to(*p)
            cx.close_path()
        cx.set_source_rgb(*colf(n)); cx.fill_preserve(); cx.set_source_rgba(1, 1, 1, 0.9); cx.set_line_width(1.2); cx.stroke()
    cx.restore()

def base(cx, k_swe=1.0):
    draw_map(cx, lambda n: mix(GRAYL, SWE, k_swe) if n == "Sweden" else GRAYL)
    text(cx, "схема", 870, 705, 15, MUTED, 0.8, "r")

def maplabel(cx, lon, lat, s, k, size=20, col=INK):
    if k <= 0: return
    x, y = P(lon, lat); w = text_w(cx, s, size)
    cx.set_source_rgba(1, 1, 1, 0.8 * k); rrect(cx, x - w / 2 - 6, y - size * 0.85, w + 12, size * 1.15, 6); cx.fill()
    text(cx, s, x, y, size, col, k, "c")

def pin(cx, lon, lat, s, k, col=BAD, side="r", size=20):
    if k <= 0: return
    x, y = P(lon, lat); r = 7 + 5 * (1 - k)
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); cx.arc(x, y, r + 2.5, 0, 2 * math.pi); cx.fill()
    cx.new_path(); cx.set_source_rgba(*col, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    if s:
        w = text_w(cx, s, size); tx = x + 14 if side == "r" else x - 14 - w
        cx.set_source_rgba(1, 1, 1, 0.8 * k); rrect(cx, tx - 5, y - size * 0.75, w + 10, size * 1.1, 6); cx.fill()
        text(cx, s, tx, y + size * 0.3, size, INK, k)

def panel(cx, x, y, w, h, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.94 * k); rrect(cx, x, y, w, h, 18); cx.fill()

def lake(cx, lon, lat, rx, ry, ang, k):
    if k <= 0: return
    x, y = P(lon, lat); cx.save(); cx.translate(x, y); cx.rotate(ang); cx.scale(rx, ry)
    cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*LAKE, k); cx.fill()

# ---------- икони ----------
def tree(cx, x, y, s, k, col=FOREST):
    if k <= 0: return
    cx.set_source_rgba(0.45, 0.30, 0.18, k); cx.rectangle(x - 0.06 * s, y, 0.12 * s, 0.25 * s); cx.fill()
    cx.new_path(); cx.set_source_rgba(*col, k); cx.move_to(x, y - 0.6 * s); cx.line_to(x + 0.3 * s, y + 0.05 * s); cx.line_to(x - 0.3 * s, y + 0.05 * s); cx.close_path(); cx.fill()

def ore(cx, x, y, s, k):
    if k <= 0: return
    for dx, dy, r in ((-0.2, 0.05, 0.2), (0.15, 0.08, 0.18), (0, -0.12, 0.2)):
        cx.new_path(); cx.set_source_rgba(*ORE, k); cx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); cx.fill()
        cx.new_path(); cx.set_source_rgba(0.75, 0.72, 0.70, k); cx.arc(x + dx * s - 0.05 * s, y + dy * s - 0.05 * s, 0.05 * s, 0, 2 * math.pi); cx.fill()

def carico(cx, x, y, s, k, col=(0.20, 0.45, 0.85)):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); rrect(cx, x - 0.5 * s, y - 0.12 * s, s, 0.28 * s, 0.08 * s); cx.fill()
    rrect(cx, x - 0.28 * s, y - 0.32 * s, 0.52 * s, 0.24 * s, 0.08 * s); cx.fill()
    for dx in (-0.28, 0.28): cx.new_path(); cx.set_source_rgba(*INK, k); cx.arc(x + dx * s, y + 0.17 * s, 0.11 * s, 0, 2 * math.pi); cx.fill()

def mast(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.move_to(x - 0.2 * s, y + 0.4 * s); cx.line_to(x, y - 0.3 * s); cx.line_to(x + 0.2 * s, y + 0.4 * s); cx.stroke()
    for r in (0.15, 0.28):
        cx.new_path(); cx.set_source_rgba(*TECH, k); cx.arc(x, y - 0.3 * s, r * s, -math.pi * 0.8, -math.pi * 0.2); cx.stroke()

def chair(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.80, 0.62, 0.38, k)
    cx.rectangle(x - 0.3 * s, y - 0.05 * s, 0.6 * s, 0.1 * s); cx.fill(); cx.rectangle(x - 0.3 * s, y - 0.5 * s, 0.1 * s, 0.9 * s); cx.fill()
    cx.rectangle(x + 0.2 * s, y, 0.1 * s, 0.4 * s); cx.fill()

def bolt(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.98, 0.75, 0.10, k)
    for px, py in ((0.1, -0.5), (-0.25, 0.05), (0, 0.05), (-0.1, 0.5), (0.25, -0.1), (0, -0.1)): cx.line_to(x + px * s, y + py * s)
    cx.close_path(); cx.fill()

def crown(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.95, 0.72, 0.15, k)
    for px, py in ((-0.5, 0.3), (-0.5, -0.2), (-0.25, 0.05), (0, -0.35), (0.25, 0.05), (0.5, -0.2), (0.5, 0.3)): cx.line_to(x + px * s, y + py * s)
    cx.close_path(); cx.fill()

def building(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.85, 0.82, 0.76, k); cx.move_to(x - 0.55 * s, y - 0.25 * s); cx.line_to(x, y - 0.55 * s); cx.line_to(x + 0.55 * s, y - 0.25 * s); cx.close_path(); cx.fill()
    cx.rectangle(x - 0.5 * s, y - 0.25 * s, s, 0.6 * s); cx.fill()
    for i in range(4): cx.set_source_rgba(0.65, 0.60, 0.52, k); cx.rectangle(x - 0.4 * s + i * 0.25 * s, y - 0.18 * s, 0.08 * s, 0.45 * s); cx.fill()

def eu(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.10, 0.25, 0.65, k); rrect(cx, x - 0.6 * s, y - 0.4 * s, 1.2 * s, 0.8 * s, 6); cx.fill()
    for i in range(12):
        a = i * math.pi / 6; cx.new_path(); cx.set_source_rgba(1, 0.85, 0.10, k); cx.arc(x + 0.25 * s * math.cos(a), y + 0.25 * s * math.sin(a), 0.04 * s, 0, 2 * math.pi); cx.fill()

def icon_card(cx, x, y, fn, s, k, title):
    if k <= 0: return
    card(cx, x - 85, y - 75, 170, 170, INK, k, 0.04); fn(cx, x, y, 70, k); ctext(cx, title, x, y + 80, 20, INK, k)

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    items = [("мебелите", chair, "мебели"), ("колите", carico, "коли"), ("мрежи", mast, "мрежи")]
    for i, (w, fn, s) in enumerate(items): icon_card(cx, 330 + i * 310, 260, fn, 70, ap(t, W(T, "a0", w)), s)
    ctext(cx, "…нещо шведско", 640, 430, 30, MUTED, ap(t, W(T, "a0", "шведско")))
    ctext(cx, "Как една северна страна е станала толкова богата?", 640, 500, 30, INK, ap(t, W(T, "a0", "богата")))
    topics(cx, t, ["къде е", "стопанството", "как живеят"], 610, [ap(t, W(T, "a0", "къде")), ap(t, W(T, "a0", "стопанството")), ap(t, W(T, "a0", "живеят"))], INK, 28)

def scene_pos(cx, t, T):
    header(cx, SUBJ, TITLE, "Къде е Швеция")
    ks = ap(t, W(T, "b1", "швеция"), 0.8)
    base(cx, ks)
    maplabel(cx, 15.2, 60.3, "ШВЕЦИЯ", ks, 26, INK)
    if ap(t, W(T, "b1", "планини")) > 0:
        kk = ap(t, W(T, "b1", "планини"), 1.0)
        pts = [P(lo, la) for lo, la in ((12.2, 59.5), (12.4, 61.0), (12.5, 62.5), (13.5, 64.5), (15.5, 66.0), (17.5, 67.8), (19.5, 68.8))]
        cx.set_source_rgba(0.45, 0.32, 0.20, kk); cx.set_line_width(5); cx.set_dash([4, 7]); cx.move_to(*pts[0])
        for p in pts[1:]: cx.line_to(*p)
        cx.stroke(); cx.set_dash([])
        maplabel(cx, 9.6, 64.6, "Скандинавски планини", kk, 18, (0.45, 0.32, 0.20))
    maplabel(cx, 6.2, 62.6, "Скандинавски полуостров", ap(t, W(T, "b1", "полуостров")), 17, MUTED)
    maplabel(cx, 9.0, 61.0, "Норвегия", ap(t, W(T, "b1", "норвегия")), 20)
    maplabel(cx, 26.5, 64.0, "Финландия", ap(t, W(T, "b1", "финландия")), 20)
    maplabel(cx, 19.5, 57.0, "Балтийско море", ap(t, W(T, "b1", "балтийско")), 20, BLUE)
    kz = ap(t, W(T, "b1", "ботническият"))
    if kz > 0: x0, y0 = P(25.5, 61.6); x1, y1 = P(20.3, 62.4); arrow(cx, x0 - 40, y0 - 8, x1, y1, kz, BLUE, 3)
    maplabel(cx, 26.5, 61.4, "Ботнически залив", kz, 18, BLUE)
    kb = ap(t, T["b2"][0])
    if kb > 0:
        panel(cx, 900, 150, 350, 330, kb)
        text(cx, "най-голямата", 1075, 200, 26, INK, kb, "c"); text(cx, "скандинавска държава", 1075, 232, 22, MUTED, kb, "c")
        k4 = ap(t, W(T, "b2", "четири"))
        for i in range(4):
            kk = ap(t, W(T, "b2", "четири") + 0.2 * i); cx.new_path(); cx.set_source_rgba(0.55, 0.80, 0.52, kk); rrect(cx, 935 + i * 75, 290, 60, 60, 8); cx.fill()
            text(cx, "БГ", 965 + i * 75, 328, 20, WHITE, kk, "c")
        text(cx, "≈ 4 пъти България", 1075, 410, 26, OK, k4, "c"); text(cx, "≈ 450 000 км²", 1075, 450, 22, MUTED, k4, "c")

def scene_nature(cx, t, T):
    header(cx, SUBJ, TITLE, "Природа")
    base(cx)
    kp = ap(t, W(T, "c1", "полярния"))
    if kp > 0:
        pts = [P(lo, 66.56) for lo in range(4, 36)]
        cx.set_source_rgba(*BLUE, kp); cx.set_line_width(3); cx.set_dash([10, 6]); cx.move_to(*pts[0])
        for p in pts[1:]: cx.line_to(*p)
        cx.stroke(); cx.set_dash([]); maplabel(cx, 26.0, 66.9, "Полярен кръг", kp, 18, BLUE)
    if t < T["c2"][0] - 0.2:
        kd = ap(t, W(T, "c1", "полярен ден")); kn = ap(t, W(T, "c1", "полярна нощ"))
        panel(cx, 900, 170, 350, 380, max(kd, kn))
        if kd > 0:
            cx.new_path(); cx.set_source_rgba(0.98, 0.78, 0.15, kd); cx.arc(1000, 270, 40, 0, 2 * math.pi); cx.fill(); text(cx, "лято:", 1060, 262, 22, MUTED, kd); text(cx, "полярен ден", 1060, 292, 24, INK, kd)
        if kn > 0:
            cx.new_path(); cx.set_source_rgba(0.20, 0.25, 0.45, kn); cx.arc(1000, 430, 40, 0, 2 * math.pi); cx.fill()
            cx.new_path(); cx.set_source_rgba(0.95, 0.95, 0.85, kn); cx.arc(1012, 420, 26, 0, 2 * math.pi); cx.fill()
            cx.new_path(); cx.set_source_rgba(0.20, 0.25, 0.45, kn); cx.arc(1024, 412, 22, 0, 2 * math.pi); cx.fill()
            text(cx, "зима:", 1060, 422, 22, MUTED, kn); text(cx, "полярна нощ", 1060, 452, 24, INK, kn)
        return
    kl = ap(t, W(T, "c2", "езера"))
    for lo, la, rx, ry, a in ((13.4, 58.9, 22, 12, -0.4), (14.5, 58.2, 6, 18, 0.2), (16.5, 59.4, 14, 5, 0), (14.6, 63.2, 8, 5, 0), (15.0, 61.0, 6, 4, 0), (17.5, 65.5, 7, 4, 0.5)):
        lake(cx, lo, la, rx, ry, a, kl)
    kr = ap(t, W(T, "c2", "реки"))
    if kr > 0:
        for (lo0, la0, lo1, la1) in ((16.0, 67.5, 22.0, 65.7), (14.0, 66.0, 19.5, 63.8), (13.5, 64.0, 17.4, 62.4), (13.0, 62.0, 17.2, 60.7)):
            x0, y0 = P(lo0, la0); x1, y1 = P(lo1, la1); cx.set_source_rgba(*BLUE, kr); cx.set_line_width(2.5); cx.move_to(x0, y0); cx.line_to(lerp(x0, x1, kr), lerp(y0, y1, kr)); cx.stroke()
    kf = ap(t, W(T, "c2", "горите"))
    for i, (lo, la) in enumerate(((15.0, 64.5), (17.5, 64.0), (14.0, 62.0), (16.5, 61.5), (19.5, 66.0), (13.5, 60.2), (15.5, 59.0), (18.0, 62.5), (21.0, 67.0), (16.5, 66.5))):
        x, y = P(lo, la); tree(cx, x, y, 30, ap(t, W(T, "c2", "горите") + 0.08 * i))
    if kl > 0:
        panel(cx, 900, 170, 350, 220, max(kl, kf))
        text(cx, "хиляди езера", 1075, 230, 26, BLUE, kl, "c"); text(cx, "пълноводни реки", 1075, 275, 24, BLUE, kr, "c")
        text(cx, "гори: над половината", 1075, 330, 24, FOREST, kf, "c"); text(cx, "от територията", 1075, 360, 22, FOREST, kf, "c")

def scene_people(cx, t, T):
    header(cx, SUBJ, TITLE, "Население и столица")
    base(cx)
    kp = ap(t, W(T, "d1", "населението"))
    if kp > 0:
        import random; rnd = random.Random(3)
        for i in range(110):
            la = 55.5 + (rnd.random() ** 2.2) * 12.5; lo = 12.5 + rnd.random() * 6.5 + (la - 58) * 0.35
            x, y = P(lo, la); kk = ap(t, W(T, "d1", "повечето") + 0.01 * i) if la < 60.5 else kp
            if la >= 60.5 and rnd.random() > 0.35: continue
            cx.new_path(); cx.set_source_rgba(*BAD, 0.75 * kk); cx.arc(x, y, 3.5, 0, 2 * math.pi); cx.fill()
        panel(cx, 900, 170, 350, 120, kp); text(cx, "≈ 10 милиона", 1075, 225, 30, INK, kp, "c"); text(cx, "повечето — на юг", 1075, 262, 22, BAD, ap(t, W(T, "d1", "повечето")), "c")
    ks = ap(t, T["d2"][0])
    lake(cx, 16.8, 59.45, 22, 5, 0, ap(t, W(T, "d2", "меларен")))
    pin(cx, 18.07, 59.33, "Стокхолм", ks, BAD, "r", 24)
    if ks > 0:
        panel(cx, 900, 320, 350, 260, ks)
        cx.save(); cx.rectangle(920, 340, 310, 170); cx.clip(); cx.set_source_rgba(*SEA, ks); cx.paint()
        import random; rnd = random.Random(7)
        for i in range(14):
            x = 940 + rnd.random() * 270; y = 360 + rnd.random() * 130; r = 12 + rnd.random() * 22
            cx.new_path(); cx.set_source_rgba(0.93, 0.90, 0.82, ap(t, W(T, "d2", "острови") + 0.05 * i)); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
            for j in range(3): cx.set_source_rgba(0.80, 0.35, 0.25, ap(t, W(T, "d2", "острови") + 0.05 * i)); cx.rectangle(x - 8 + j * 6, y - 6, 4, 8); cx.fill()
        cx.restore()
        text(cx, "столица върху много острови", 1075, 545, 20, INK, ap(t, W(T, "d2", "острови")), "c")
        text(cx, "езеро Меларен + Балтийско море", 1075, 572, 17, BLUE, ap(t, W(T, "d2", "меларен")), "c")

def scene_gov(cx, t, T):
    header(cx, SUBJ, TITLE, "Управление")
    k = ap(t, W(T, "e1", "конституционна"))
    ctext(cx, "конституционна монархия", 640, 180, 40, VIOLET, k)
    kc = ap(t, W(T, "e1", "кралят")); kp = ap(t, W(T, "e1", "парламент"))
    card(cx, 160, 230, 420, 280, (0.85, 0.65, 0.10), kc, 0.06); crown(cx, 370, 330, 110, kc); ctext(cx, "кралят", 370, 430, 30, INK, kc); ctext(cx, "държавен глава", 370, 470, 22, MUTED, kc)
    card(cx, 700, 230, 420, 280, BLUE, kp, 0.06); building(cx, 910, 340, 140, kp); ctext(cx, "парламент и правителство", 910, 440, 26, INK, kp); ctext(cx, "вземат решенията", 910, 478, 22, OK, ap(t, W(T, "e1", "решенията")), "c") if False else ctext(cx, "вземат решенията", 910, 478, 22, OK, kp)
    ke = ap(t, W(T, "e1", "европейския")); eu(cx, 520, 610, 80, ke); text(cx, "член на ЕС от 1995 г.", 590, 622, 30, INK, ke)

def scene_econ(cx, t, T):
    header(cx, SUBJ, TITLE, "Стопанство")
    base(cx)
    kf = ap(t, W(T, "f1", "горите"))
    for i, (lo, la) in enumerate(((15.0, 64.5), (17.5, 64.0), (14.0, 62.0), (16.5, 61.5), (19.5, 66.0), (18.0, 62.5))):
        x, y = P(lo, la); tree(cx, x, y, 30, kf)
    kk = ap(t, W(T, "f2", "кируна"))
    if kk > 0: x, y = P(20.2, 67.85); ore(cx, x + 30, y + 30, 40, kk)
    pin(cx, 20.2, 67.85, "Кируна", kk, ORE, "r", 20)
    if ap(t, W(T, "f2", "изнася")) > 0:
        x0, y0 = P(20.5, 67.6); x1, y1 = P(14.0, 68.6); arrow(cx, x0, y0, x1, y1, ap(t, W(T, "f2", "изнася"), 1.0), ORE, 4)
    kt = ap(t, T["f3"][0])
    if kt > 0:
        for i, (lo, la, fn) in enumerate(((12.5, 57.8, carico), (18.0, 59.0, mast), (14.5, 56.8, chair), (16.0, 58.6, carico))):
            x, y = P(lo, la); fn(cx, x, y, 34, ap(t, W(T, "f3", ["автомобили", "телекомуникационна", "мебели", "камиони"][i])))
    kh = ap(t, W(T, "f3", "реките"))
    for lo, la in ((19.0, 66.2), (16.5, 64.0), (15.5, 62.6)):
        x, y = P(lo, la); bolt(cx, x, y, 36, kh)
    rows = [("гори", "хартия, мебели, къщи", FOREST, ap(t, W(T, "f1", "дървесината"))), ("желязна руда", "много желязо, износ", ORE, ap(t, W(T, "f2", "руда"))),
            ("високи технологии", "коли, камиони, телеком.", TECH, kt), ("реки", "водноелектрически централи", BLUE, kh)]
    for i, (a, b, col, k) in enumerate(rows):
        if k <= 0: continue
        panel(cx, 900, 150 + i * 135, 350, 120, k); text(cx, str(i + 1) + ". " + a, 925, 195 + i * 135, 26, col, k); text(cx, b, 925, 235 + i * 135, 20, INK, k)

def scene_model(cx, t, T):
    header(cx, SUBJ, TITLE, "Скандинавски модел")
    k = ap(t, W(T, "g1", "жизнен"))
    ctext(cx, "висок жизнен стандарт", 640, 180, 36, OK, k)
    kd = ap(t, W(T, "g1", "данъците"))
    card(cx, 140, 230, 300, 160, BAD, kd, 0.05); ctext(cx, "високи данъци", 290, 300, 28, BAD, kd); ctext(cx, "→", 500, 320, 50, INK, ap(t, W(T, "g1", "държавата")))
    items = [("безплатно образование", "образование"), ("добро здравеопазване", "здравеопазване"), ("грижа за децата", "децата"), ("и за възрастните", "възрастните")]
    for i, (s, w) in enumerate(items):
        kk = ap(t, W(T, "g1", w)); check(cx, 600, 255 + i * 55, 16, kk); text(cx, s, 630, 265 + i * 55, 28, INK, kk)
    defbox(cx, "Скандинавски модел — висок жизнен стандарт, силна социална държава и развита икономика.", 520, ap(t, W(T, "g1", "нарича")), VIOLET, 26)

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    c0, c1 = T["s1"][1], T["s2"][0]
    ctext(cx, "Кои две природни богатства са в основата", 640, 200, 32, INK, ap(t, W(T, "s1", "кои")))
    ctext(cx, "на шведската промишленост?", 640, 245, 32, INK, ap(t, W(T, "s1", "кои")))
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 640, 400, 44)
    kg = ap(t, W(T, "s2", "горите")); kr = ap(t, W(T, "s2", "руда"))
    icon_card(cx, 450, 390, tree, 70, kg, "гори"); icon_card(cx, 830, 390, ore, 70, kr, "желязна руда")
    ctext(cx, "+ върху тях — високите технологии", 640, 600, 28, TECH, ap(t, W(T, "s2", "технологии")))

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Положение", "Скандинавски п-в, столица Стокхолм", SWE and (0.75, 0.55, 0.0), "скандинавска"), ("Управление", "конституционна монархия", VIOLET, "монархия"),
                          ("Стопанство", "гори, желязна руда, технологии", OK, "стопанството")])

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_pos), (["c1", "c2"], scene_nature), (["d1", "d2"], scene_people), (["e1"], scene_gov),
          (["f1", "f2", "f3"], scene_econ), (["g1"], scene_model), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
