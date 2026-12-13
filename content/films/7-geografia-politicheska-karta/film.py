# Филмче „Политическа карта на Европа и Балканския полуостров“ (география 7 кл., Анубис/Клет)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; FAKE=1 — преглед без глас
import math, os, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES
import geo

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "География и икономика · 7. клас", "Политическа карта на Европа и Балканите"
SEA = (0.83, 0.90, 0.96); GRAYL = (0.88, 0.87, 0.84); WHITE = (1, 1, 1)
GOLD = (0.98, 0.80, 0.25); RED = (0.85, 0.25, 0.22)

EU = ["Austria", "Belgium", "Bulgaria", "Croatia", "Cyprus", "Czechia", "Denmark", "Estonia", "Finland", "France", "Germany", "Greece", "Hungary", "Ireland", "Italy",
      "Latvia", "Lithuania", "Luxembourg", "Malta", "Netherlands", "Poland", "Portugal", "Romania", "Slovakia", "Slovenia", "Spain", "Sweden"]
EUROPE = EU + ["United Kingdom", "Norway", "Iceland", "Switzerland", "Liechtenstein", "Andorra", "Monaco", "San Marino", "Vatican", "Albania", "Montenegro", "Serbia",
               "Kosovo", "Bosnia and Herz.", "Macedonia", "Moldova", "Ukraine", "Belarus", "Russia", "Turkey"]
BACK = ["Morocco", "Algeria", "Tunisia", "Libya", "Egypt", "Syria", "Iraq", "Iran", "Kazakhstan", "Georgia", "Armenia", "Azerbaijan", "Lebanon", "Israel", "Jordan",
        "Saudi Arabia", "N. Cyprus", "Greenland", "Palestine", "Uzbekistan", "Turkmenistan"]
FEDERAL = ["Germany", "Switzerland", "Austria", "Russia", "Belgium", "Bosnia and Herz."]
MONARCHY = ["United Kingdom", "Spain", "Sweden", "Norway", "Denmark", "Netherlands", "Belgium", "Luxembourg", "Liechtenstein", "Monaco"]
NATO = ["Albania", "Belgium", "Bulgaria", "Croatia", "Czechia", "Denmark", "Estonia", "Finland", "France", "Germany", "Greece", "Hungary", "Iceland", "Italy", "Latvia",
        "Lithuania", "Luxembourg", "Montenegro", "Netherlands", "Macedonia", "Norway", "Poland", "Portugal", "Romania", "Slovakia", "Slovenia", "Spain", "Sweden",
        "Turkey", "United Kingdom"]
YUGO = ["Slovenia", "Croatia", "Bosnia and Herz.", "Serbia", "Montenegro", "Macedonia", "Kosovo"]
USSR = ["Russia", "Ukraine", "Belarus", "Moldova", "Estonia", "Latvia", "Lithuania"]
BALKAN19 = ["Greece", "Serbia", "Romania", "Bulgaria", "Montenegro", "Albania"]

PAL = [(0.98, 0.86, 0.62), (0.80, 0.90, 0.68), (0.95, 0.75, 0.78), (0.78, 0.84, 0.95), (0.93, 0.83, 0.95), (0.99, 0.93, 0.70), (0.76, 0.91, 0.88), (0.96, 0.80, 0.66)]
FIX = {"Slovenia": PAL[2], "Croatia": PAL[0], "Bosnia and Herz.": PAL[1], "Serbia": PAL[6], "Montenegro": PAL[4], "Kosovo": PAL[7], "Macedonia": PAL[5],
       "Albania": PAL[2], "Greece": PAL[3], "Bulgaria": PAL[1], "Romania": PAL[0], "Turkey": PAL[4]}
def base_col(n): return FIX.get(n) or PAL[zlib.crc32(n.encode()) % len(PAL)]

P = geo.make_proj(15, 52, 470, 400, 880)
PATHS = {}
for n in EUROPE + BACK:
    if n not in geo.COUNTRIES: continue
    polys = []
    for poly in geo.COUNTRIES[n]:
        for r in poly:
            pts = [P(lo, la) for lo, la in r if -40 < lo < 75 and 25 < la < 82]
            if len(pts) > 2: polys.append(pts)
    PATHS[n] = polys

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)

# ---------- камера ----------
CAM_EU = (1.0, 470, 400)                           # (zoom, център x, център y) в координатите на картата
_bx, _by = P(21.0, 41.3); CAM_BK = (3.5, _bx - 90 / 3.5, _by)
SCR = (470, 410)                                   # къде на екрана отива центърът
def cam_lerp(a, b, k): return tuple(lerp(x, y, ease(k)) for x, y in zip(a, b))
def to_scr(cam, x, y): z, cx0, cy0 = cam; return SCR[0] + (x - cx0) * z, SCR[1] + (y - cy0) * z

def draw_map(cx, cam, colf, alphaf=None, lw=1.2):
    z, cx0, cy0 = cam
    cx.save(); cx.rectangle(0, 106, 1280, 614); cx.clip()
    cx.set_source_rgb(*SEA); cx.paint()
    cx.translate(SCR[0], SCR[1]); cx.scale(z, z); cx.translate(-cx0, -cy0)
    for n, polys in PATHS.items():
        col = colf(n); a = alphaf(n) if alphaf else 1.0
        cx.new_path()
        for pts in polys:
            cx.move_to(*pts[0])
            for p in pts[1:]: cx.line_to(*p)
            cx.close_path()
        cx.set_source_rgba(*col, a); cx.fill_preserve()
        cx.set_source_rgba(1, 1, 1, 0.9); cx.set_line_width(lw / z); cx.stroke()
    cx.restore()

def panel(cx, x, y, w, h, k):
    if k <= 0: return
    cx.set_source_rgba(1, 1, 1, 0.93 * k); rrect(cx, x, y, w, h, 18); cx.fill()

def maplabel(cx, cam, lon, lat, s, k, size=22, col=INK, dy=0):
    if k <= 0: return
    x, y = to_scr(cam, *P(lon, lat))
    w = text_w(cx, s, size)
    cx.set_source_rgba(1, 1, 1, 0.75 * k); rrect(cx, x - w / 2 - 6, y - size * 0.85 + dy, w + 12, size * 1.15, 6); cx.fill()
    text(cx, s, x, y + dy, size, col, k, "c")

def capital(cx, cam, lon, lat, s, k, side="r", size=20):
    if k <= 0: return
    x, y = to_scr(cam, *P(lon, lat))
    cx.set_source_rgba(*WHITE, k); cx.arc(x, y, 7, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.arc(x, y, 4.5, 0, 2 * math.pi); cx.fill()
    tx = x + 12 if side == "r" else x - 12
    text(cx, s, tx, y + 7, size, INK, k, "l" if side == "r" else "r")

def legend(cx, items, k, x=930, y=560):
    for i, (col, s) in enumerate(items):
        cx.set_source_rgba(*col, k); rrect(cx, x, y + i * 44, 30, 30, 6); cx.fill()
        text(cx, s, x + 44, y + i * 44 + 24, 24, INK, k)

def plain(n): return base_col(n) if n in EUROPE else GRAYL

# ---------- сцени ----------
def scene_intro(cx, t, T):
    header(cx, SUBJ, TITLE, "Какво е политическа карта")
    k = ap(t, 0.2)
    show = ap(t, at(T, "a1", 0.35), 1.2)
    draw_map(cx, CAM_EU, lambda n: mix(GRAYL, plain(n), show) if n in EUROPE else GRAYL)
    caps = [(23.32, 42.70, "София"), (2.35, 48.86, "Париж"), (13.40, 52.52, "Берлин"), (12.50, 41.90, "Рим"), (-3.70, 40.42, "Мадрид"), (-0.13, 51.51, "Лондон")]
    for i, (lo, la, s) in enumerate(caps): capital(cx, CAM_EU, lo, la, s, ap(t, at(T, "a1", 0.6 + 0.05 * i)), "r", 18)
    panel(cx, 880, 140, 370, 170, k)
    text(cx, "Политическата карта:", 1065, 185, 26, MUTED, k, "c")
    for i, s in enumerate(("държави", "граници", "столици")): text(cx, s, 1065, 228 + i * 30, 26, BLUE, ap(t, at(T, "a1", 0.45 + 0.1 * i)), "c")
    k2 = ap(t, at(T, "a2", 0.1))
    if k2 > 0:
        panel(cx, 880, 340, 370, 90, k2); text(cx, "се променя с историята", 1065, 395, 26, ACCENT, k2, "c")

# приблизителни исторически граници (дълж., шир.) — изрязват се по сушата
HIST = {
 "frank": ([[(-1.6, 43.3), (0.8, 41.0), (3.2, 41.8), (3.1, 43.0), (6.5, 43.1), (8.5, 44.3), (10.2, 43.9), (12.0, 42.4), (14.0, 42.2), (12.5, 44.5), (13.0, 45.6),
             (14.0, 45.3), (16.0, 46.0), (16.5, 47.8), (15.0, 49.0), (12.5, 50.3), (12.0, 52.0), (11.0, 53.5), (9.5, 54.8), (8.0, 53.6), (5.0, 53.4), (3.5, 51.4),
             (1.5, 50.9), (-1.5, 49.7), (-4.0, 48.6), (-2.0, 47.2), (-1.2, 46.0)]], (0.35, 0.55, 0.90), 4, 48.2, "Франкска държава"),
 "byz": ([[(19.4, 41.4), (20.6, 40.6), (22.0, 40.7), (23.5, 40.8), (25.0, 41.0), (26.5, 41.4), (28.0, 42.0), (29.2, 41.2), (26.6, 40.4), (24.0, 40.0), (23.0, 38.0),
           (21.5, 36.5), (20.9, 37.8), (19.4, 40.2)],
          [(26.0, 40.2), (29.0, 41.2), (31.5, 41.3), (35.0, 42.0), (38.0, 41.0), (41.5, 41.0), (41.0, 39.0), (38.5, 37.8), (36.0, 36.6), (32.0, 36.0), (29.0, 36.2), (27.0, 37.5), (26.2, 39.5)],
          [(15.6, 40.0), (16.6, 40.2), (17.2, 39.0), (16.5, 38.0), (15.6, 38.0)]], (0.85, 0.45, 0.65), 32.5, 39.2, "Византия"),
 "bg": ([[(19.8, 42.0), (20.5, 43.5), (21.5, 44.8), (22.8, 44.6), (24.5, 43.7), (26.5, 44.1), (28.6, 44.4), (29.5, 45.2), (28.8, 44.0), (28.0, 42.2), (26.5, 41.5),
          (25.0, 41.2), (23.5, 41.0), (22.0, 40.8), (20.6, 40.6), (20.0, 41.1)]], (0.30, 0.65, 0.35), 24.3, 42.6, "България"),
 "ott": ([[(15.8, 45.2), (16.6, 43.6), (18.2, 42.5), (19.4, 41.0), (20.0, 39.5), (21.2, 37.5), (22.5, 36.4), (26.0, 36.5), (28.0, 36.3), (32.0, 36.0), (36.0, 36.0),
           (35.0, 31.5), (40.0, 32.0), (44.0, 37.0), (44.0, 41.0), (41.5, 41.5), (37.0, 44.0), (36.5, 45.4), (33.5, 46.2), (30.0, 46.8), (26.5, 48.3), (22.5, 47.5),
           (20.5, 48.2), (18.0, 47.8), (16.5, 46.5)]], (0.80, 0.30, 0.25), 33.0, 39.0, "Османска империя"),
}

def draw_hist(cx, cam, key, k):
    if k <= 0: return
    polys, col, lo, la, name = HIST[key]
    z, cx0, cy0 = cam
    cx.save(); cx.rectangle(0, 106, 1280, 614); cx.clip()
    cx.translate(SCR[0], SCR[1]); cx.scale(z, z); cx.translate(-cx0, -cy0)
    cx.new_path()
    for n, pp in PATHS.items():
        for pts in pp:
            cx.move_to(*pts[0])
            for q in pts[1:]: cx.line_to(*q)
            cx.close_path()
    cx.clip()
    cx.new_path()
    for poly in polys:
        pts = [P(a, b) for a, b in poly]; cx.move_to(*pts[0])
        for q in pts[1:]: cx.line_to(*q)
        cx.close_path()
    cx.set_source_rgba(*col, 0.55 * k); cx.fill_preserve()
    cx.set_source_rgba(*mix(col, INK, 0.4), k); cx.set_line_width(3 / z); cx.set_dash([8 / z, 5 / z]); cx.stroke()
    cx.restore()
    maplabel(cx, cam, lo, la, name, k, 22, mix(col, INK, 0.5))

def scene_history(cx, t, T):
    header(cx, SUBJ, TITLE, "Как се променя картата")
    in_b2, in_b3 = ap(t, T["b2"][0] - 0.2), ap(t, T["b3"][0] - 0.2)
    def col(n):
        if n not in EUROPE: return GRAYL
        if in_b3 > 0 and (n in YUGO or n in USSR):
            return mix(GRAYL, (0.95, 0.62, 0.35) if n in YUGO else (0.70, 0.75, 0.95), in_b3)
        if in_b2 > 0 and n in BALKAN19 and in_b3 == 0:
            i = BALKAN19.index(n); return mix(GRAYL, base_col(n), ap(t, at(T, "b2", 0.35 + 0.08 * i)))
        return GRAYL
    draw_map(cx, CAM_EU, col)
    end1 = 1 - ap(t, T["b2"][0] - 0.3, 0.4)
    med = (1 - ap(t, at(T, "b1", 0.68), 0.6)) * end1
    draw_hist(cx, CAM_EU, "frank", ap(t, at(T, "b1", 0.38)) * med)
    draw_hist(cx, CAM_EU, "byz", ap(t, at(T, "b1", 0.30)) * med)
    draw_hist(cx, CAM_EU, "bg", ap(t, at(T, "b1", 0.50)) * med)
    kott = ap(t, at(T, "b1", 0.72), 0.6) * end1
    draw_hist(cx, CAM_EU, "ott", kott)
    panel(cx, 880, 140, 370, 130, 1)
    if t < T["b2"][0] - 0.2:
        text(cx, "Средновековие" if kott < 0.5 else "Османска империя", 1065, 200, 32, VIOLET if kott < 0.5 else BAD, end1 * (ap(t, 0.2)), "c")
        text(cx, "IX–X век" if kott < 0.5 else "XVI век", 1065, 238, 22, MUTED, end1, "c")
        text(cx, "границите са приблизителни", 1065, 690, 18, MUTED, end1, "c")
    elif t < T["b3"][0] - 0.2:
        kk = ap(t, T["b2"][0] - 0.2); text(cx, "XIX век", 1065, 192, 32, ACCENT, kk, "c"); text(cx, "независими балкански държави", 1065, 230, 20, MUTED, kk, "c")
    else:
        text(cx, "90-те години на XX в.", 1065, 192, 30, BAD, in_b3, "c"); text(cx, "разпад на СССР и Югославия", 1065, 230, 20, MUTED, in_b3, "c")
        legend(cx, [((0.70, 0.75, 0.95), "бивш СССР"), ((0.95, 0.62, 0.35), "бивша Югославия")], ap(t, at(T, "b3", 0.5)), 900, 600)

def scene_today(cx, t, T):
    header(cx, SUBJ, TITLE, "Европа днес")
    z = ap(t, at(T, "c1", 0.6), 1.2)
    cam = cam_lerp(CAM_EU, (2.6, *P(12.5, 42.5)), z * (1 - ap(t, T["c1"][1] - 0.6, 0.8)))
    draw_map(cx, cam, plain)
    k = ap(t, 0.2)
    panel(cx, 880, 140, 370, 160, k)
    text(cx, "44", 1065, 225, 80, BLUE, k, "c"); text(cx, "независими държави", 1065, 275, 26, INK, k, "c")
    maplabel(cx, cam, 45, 57, "Русия – най-голямата", ap(t, at(T, "c1", 0.4)) * (1 - z), 22, BAD)
    kv = ap(t, at(T, "c1", 0.65))
    if kv > 0:
        x, y = to_scr(cam, *P(12.45, 41.90))
        cx.set_source_rgba(*BAD, kv); cx.set_line_width(4); cx.new_path(); cx.arc(x, y, 18, 0, 2 * math.pi); cx.stroke()
        panel(cx, 880, 330, 370, 110, kv); text(cx, "Ватикана – най-малката", 1065, 378, 26, BAD, kv, "c"); text(cx, "в град Рим", 1065, 415, 22, MUTED, kv, "c")

def scene_structure(cx, t, T):
    header(cx, SUBJ, TITLE, "Държавно устройство")
    k1 = ap(t, at(T, "d1", 0.5)); k2 = ap(t, T["d2"][0])
    UNI = (0.55, 0.78, 0.55); FED = (0.98, 0.70, 0.35)
    def col(n):
        if n not in EUROPE: return GRAYL
        if n in FEDERAL: return mix(GRAYL, FED, k2)
        if n in ("France", "Greece", "Bulgaria"): return mix(GRAYL, UNI, k1)
        return mix(GRAYL, mix(GRAYL, UNI, 0.45), k2)
    draw_map(cx, CAM_EU, col)
    panel(cx, 880, 140, 370, 330, 1)
    text(cx, "унитарна", 1065, 190, 34, (0.25, 0.55, 0.25), ap(t, at(T, "d1", 0.25)), "c")
    text(cx, "единно управление", 1065, 225, 22, MUTED, ap(t, at(T, "d1", 0.3)), "c")
    text(cx, "Франция, Гърция, България", 1065, 260, 22, INK, k1, "c")
    text(cx, "федеративна", 1065, 320, 34, (0.85, 0.45, 0.10), ap(t, at(T, "d2", 0.1)), "c")
    text(cx, "области със самоуправление", 1065, 355, 22, MUTED, ap(t, at(T, "d2", 0.2)), "c")
    text(cx, "Германия, Швейцария,", 1065, 390, 22, INK, ap(t, at(T, "d2", 0.4)), "c")
    text(cx, "Австрия, Русия", 1065, 420, 22, INK, ap(t, at(T, "d2", 0.55)), "c")

def scene_monarchy(cx, t, T):
    header(cx, SUBJ, TITLE, "Форма на управление")
    kr = ap(t, at(T, "e1", 0.3)); km = ap(t, at(T, "e2", 0.25))
    REP = (0.70, 0.80, 0.95)
    def col(n):
        if n not in EUROPE: return GRAYL
        if n in MONARCHY: return mix(mix(GRAYL, REP, kr), GOLD, km)
        return mix(GRAYL, REP, kr)
    draw_map(cx, CAM_EU, col)
    panel(cx, 880, 140, 370, 300, 1)
    text(cx, "република", 1065, 195, 34, BLUE, kr, "c"); text(cx, "президент – избира се", 1065, 232, 22, MUTED, kr, "c")
    text(cx, "монархия", 1065, 300, 34, (0.75, 0.55, 0.05), km, "c"); text(cx, "крал или кралица –", 1065, 337, 22, MUTED, km, "c"); text(cx, "наследяват властта", 1065, 365, 22, MUTED, km, "c")
    for i, (lo, la, s) in enumerate(((-2, 53, "Великобритания"), (-4, 40, "Испания"), (15, 62.5, "Швеция"), (9, 61, "Норвегия"), (9.5, 56.2, "Дания"), (5.5, 52.4, "Нидерландия"), (4.5, 50.5, "Белгия"))):
        maplabel(cx, CAM_EU, lo, la, s, ap(t, at(T, "e2", 0.45 + 0.06 * i)), 17)

def scene_eu(cx, t, T):
    header(cx, SUBJ, TITLE, "ЕС и НАТО")
    ke = ap(t, at(T, "f1", 0.2), 0.8); kn = ap(t, T["f2"][0], 0.6); ks = ap(t, at(T, "f2", 0.55))
    EUC = (0.35, 0.55, 0.92); NATC = (0.60, 0.80, 0.62)
    def col(n):
        if n not in EUROPE: return GRAYL
        if n == "Switzerland" and ks > 0: return mix(GRAYL, RED, ks)
        if kn > 0:
            return mix(mix(GRAYL, EUC, ke) if n in EU else GRAYL, NATC if n in NATO else GRAYL, kn)
        return mix(GRAYL, EUC, ke) if n in EU else GRAYL
    draw_map(cx, CAM_EU, col)
    panel(cx, 880, 140, 370, 210, 1)
    if kn == 0:
        text(cx, "Европейски съюз", 1065, 190, 30, EUC, ke, "c"); text(cx, "27 държави", 1065, 232, 26, INK, ke, "c")
        text(cx, "общ пазар, обща политика", 1065, 268, 20, MUTED, ke, "c")
        text(cx, "България – от 2007 г.", 1065, 315, 24, OK, ap(t, at(T, "f1", 0.75)), "c")
    else:
        text(cx, "НАТО", 1065, 195, 34, (0.25, 0.55, 0.28), kn, "c"); text(cx, "сигурност и обща отбрана", 1065, 235, 22, MUTED, kn, "c")
        text(cx, "Швейцария – неутрална", 1065, 290, 24, RED, ks, "c"); text(cx, "нито ЕС, нито НАТО", 1065, 322, 20, MUTED, ks, "c")
    maplabel(cx, CAM_EU, 25.3, 42.7, "България", ap(t, at(T, "f1", 0.75)) * (1 - kn), 18, OK)

BAL = [("Slovenia", 14.8, 46.15, "Словения", 14.51, 46.06, "Любляна", "l", "g2", 0.08),
       ("Croatia", 16.4, 45.35, "Хърватия", 15.98, 45.81, "Загреб", "r", "g2", 0.2),
       ("Bosnia and Herz.", 17.2, 44.55, "Босна и Херцеговина", 18.41, 43.86, "Сараево", "l", "g2", 0.38),
       ("Serbia", 21.0, 43.65, "Сърбия", 20.46, 44.82, "Белград", "r", "g2", 0.6),
       ("Montenegro", 19.2, 42.95, "Черна гора", 19.26, 42.44, "Подгорица", "l", "g2", 0.8),
       ("Macedonia", 21.75, 41.55, "Сев. Македония", 21.43, 42.0, "Скопие", "r", "g3", 0.05),
       ("Albania", 20.05, 40.75, "Албания", 19.82, 41.33, "Тирана", "l", "g3", 0.3),
       ("Kosovo", 20.8, 42.3, "Косово", 21.17, 42.66, "Прищина", "r", "g3", 0.55),
       ("Greece", 22.0, 39.4, "Гърция", 23.73, 37.98, "Атина", "r", "g4", 0.08),
       ("Bulgaria", 26.3, 42.3, "България", 23.32, 42.70, "София", "r", "g4", 0.35),
       ("Romania", 25.0, 45.85, "Румъния", 26.10, 44.43, "Букурещ", "r", "g4", 0.55),
       ("Turkey", 27.2, 41.35, "Турция", None, None, None, "r", "g4", 0.8)]
BALN = {b[0]: b for b in BAL}
BAL_EU = ["Slovenia", "Croatia", "Greece", "Bulgaria", "Romania"]

def scene_balkans(cx, t, T):
    header(cx, SUBJ, TITLE, "Балканският полуостров")
    z = ap(t, at(T, "g1", 0.1), 1.6)
    cam = cam_lerp(CAM_EU, CAM_BK, z)
    keu = ap(t, at(T, "g5", 0.1))
    def col(n):
        if n not in EUROPE: return GRAYL
        if n in BALN:
            b = BALN[n]; kk = ap(t, at(T, b[8], b[9]))
            c = mix(GRAYL, base_col(n), max(kk, 0.25))
            if keu > 0: c = mix(c, (0.35, 0.55, 0.92) if n in BAL_EU else GRAYL, keu)
            return c
        return mix(plain(n), GRAYL, z)
    draw_map(cx, cam, col)
    for n, lo, la, s, clo, cla, cs, side, lid, f in BAL:
        kk = ap(t, at(T, lid, f))
        maplabel(cx, cam, lo, la, s, kk * (1 - 0.6 * keu if n not in BAL_EU else 1), 18, INK)
        if cs: capital(cx, cam, clo, cla, cs, ap(t, at(T, lid, f + 0.06)) * (1 - keu), side, 17)
    if keu > 0:
        panel(cx, 900, 140, 350, 120, keu)
        text(cx, "Членки на ЕС", 1075, 190, 30, (0.25, 0.45, 0.85), keu, "c"); text(cx, "5 балкански държави", 1075, 230, 22, MUTED, keu, "c")

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2)
    cx.set_source_rgba(1, 1, 0.97, k); rrect(cx, 140, 170, 1000, 150, 18); cx.fill()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(3); rrect(cx, 140, 170, 1000, 150, 18); cx.stroke()
    text(cx, "Някой е написал:", 180, 220, 26, MUTED, k)
    eq(cx, [("Испания е република.", {"strike": ap(t, at(T, "h2", 0.02))})], 640, 285, 40, t)
    k2 = ap(t, T["h2"][0])
    if k2 > 0:
        text(cx, "Грешно!", 640, 410, 64, BAD, k2, "c")
        text(cx, "Испания е монархия – начело е крал.", 640, 500, 36, OK, ap(t, at(T, "h2", 0.3)), "c")
        check(cx, 290, 485, 30, ap(t, at(T, "h2", 0.35)))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и помисли")
    c0, c1 = T["s1"][1], T["s2"][0]
    Q = ["Serbia", "Macedonia", "Albania", "Greece"]
    draw_map(cx, CAM_BK, lambda n: (base_col(n) if n in Q else GRAYL) if n in EUROPE else GRAYL)
    for i, n in enumerate(Q):
        b = BALN[n]; maplabel(cx, CAM_BK, b[1], b[2], b[3], ap(t, at(T, "s1", 0.2 + 0.07 * i)), 20)
        ka = ap(t, at(T, "s2", 0.08 + 0.22 * i))
        if ka > 0: capital(cx, CAM_BK, b[4], b[5], b[6], ka, b[7], 22)
    kr = ap(t, at(T, "s1", 0.5)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        panel(cx, 880, 140, 370, 260, kr)
        text(cx, "Кои са столиците?", 1065, 195, 30, INK, kr, "c")
        cx.set_source_rgba(*VIOLET, kr); rrect(cx, 960, 225, 11, 32, 4); cx.fill(); rrect(cx, 980, 225, 11, 32, 4); cx.fill()
        text(cx, "Спри и помисли", 1005, 252, 24, VIOLET, kr)
        Xc, Yc, R = 1065, 335, 36
        cx.set_source_rgba(*LINE, kr); cx.set_line_width(8); cx.new_path(); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.set_source_rgba(*VIOLET, kr); cx.new_path(); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 12, 32, VIOLET, kr, "c")

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("Политическа карта", "държави, граници, столици", BLUE, 0.1), ("Устройство", "унитарни и федеративни", (0.85, 0.45, 0.10), 0.3),
            ("Форма на управление", "републики и монархии", (0.75, 0.55, 0.05), 0.45), ("Балканите", "много малки държави", OK, 0.6)]
    for i, (a, b, col, f) in enumerate(rows):
        kk = ap(t, at(T, "x1", f))
        cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 200, 150 + i * 90, 880, 74, 16); cx.fill()
        text(cx, a, 240, 197 + i * 90, 30, col, kk); text(cx, b, 1040, 197 + i * 90, 26, INK, kk, "r")
    text(cx, "Сега е твой ред!", 640, 600, 72, VIOLET, ap(t, at(T, "x1", 0.88)), "c")

SCENES = [(["a1", "a2"], scene_intro), (["b1", "b2", "b3"], scene_history), (["c1"], scene_today), (["d1", "d2"], scene_structure), (["e1", "e2"], scene_monarchy),
          (["f1", "f2"], scene_eu), (["g1", "g2", "g3", "g4", "g5"], scene_balkans), (["h1", "h2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__":
    if os.environ.get("FAKE"):
        tl, t0 = [], 0.8
        for lid, s, extra in LINES: d = len(s) * 0.07; tl.append((lid, t0, t0 + d)); t0 += d + 1.2 + extra
        total = t0
    else:
        tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
