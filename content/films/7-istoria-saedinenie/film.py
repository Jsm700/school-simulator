# Филмче „Съединението на Източна Румелия с Княжество България и неговата защита“ (история 7 кл., Булвест, урок 15)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
# Картата е схема (bgmap.py = геометрията от 7-istoria-natsionalen-vapros). Кърджалийско е част от Източна Румелия до Топханския акт.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from bgmap import *
from lines import LINES

SUBJ, TITLE = "История и цивилизации · 7. клас", "Съединението (1885)"
at, W = make_sync(LINES)

KARD = BG.intersection(THR).intersection(Polygon([(24.85, 42.3), (26.3, 42.3), (26.3, 41.2), (24.85, 41.2)])).difference(RUM)   # Източните Родопи до днешната граница
R["KARD"] = proj_geom(KARD)
R["RUM2"] = proj_geom(RUM.union(KARD))
R["OTTREST"] = proj_geom(MACG.union(THRG).difference(KARD))

def bmap(cx, rum_col=HALF, kard=None):
    base_map(cx); note(cx)
    region(cx, "OTTREST", OTT, 1)
    region(cx, "PRINC", FREE, 1); region(cx, "RUM2", rum_col, 1)
    if kard is not None: region(cx, "KARD", kard, 1)

def person(cx, x, y, s, k, col=(0.35, 0.45, 0.60), cap=False):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.96, 0.84, 0.70, k); cx.arc(x, y - 0.62 * s, 0.16 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); rrect(cx, x - 0.24 * s, y - 0.44 * s, 0.48 * s, 0.6 * s, 0.1 * s); cx.fill()
    if cap: cx.set_source_rgba(0.25, 0.30, 0.25, k); rrect(cx, x - 0.17 * s, y - 0.86 * s, 0.34 * s, 0.12 * s, 4); cx.fill()

def flagbg(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.35, 0.30, 0.25, k); cx.rectangle(x, y - s, 4, s * 1.6); cx.fill()
    for i, c in enumerate(((1, 1, 1), (0.0, 0.59, 0.43), (0.84, 0.15, 0.12))):
        cx.set_source_rgba(*c, k); cx.rectangle(x + 4, y - s + i * s * 0.22, s * 0.9, s * 0.22); cx.fill()
    cx.set_source_rgba(*INK, 0.3 * k); cx.set_line_width(1); cx.rectangle(x + 4, y - s, s * 0.9, s * 0.66); cx.stroke()

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    ku = ap(t, W(T, "a0", "обединяват"), 1.0) * (1 - ap(t, W(T, "a0", "днес"), 0.8))
    bmap(cx, mix(HALF, FREE, ku))
    kb = ap(t, W(T, "a0", "разделя"))
    label(cx, 25.0, 43.45, "Княжество България", kb, 22); label(cx, 25.4, 42.3, "Източна Румелия", kb, 22)
    yearbox(cx, "1878", "Берлинският договор разделя българите", kb, BAD, 140, 150)
    yearbox(cx, "1885", "обединение — без разрешение", ap(t, W(T, "a0", "седем години")), OK, 310, 150)
    kt = ap(t, W(T, "a0", "днес"))
    if kt > 0:
        panel(cx, 890, 480, 360, 175, kt)
        for i, (s, w) in enumerate((("как е подготвено", "подготвено"), ("как става", "как става"), ("как е защитено", "защитено"))):
            kk = ap(t, W(T, "a0", w)); cx.new_path(); cx.set_source_rgba(*VIOLET, kk); cx.arc(920, 520 + i * 48 - 8, 8, 0, 2 * math.pi); cx.fill()
            text(cx, s, 940, 520 + i * 48, 24, INK, kk)

def scene_two(cx, t, T):
    header(cx, SUBJ, TITLE, "Двете части")
    bmap(cx)
    k1 = ap(t, T["b1"][0]); k2 = ap(t, T["b2"][0])
    label(cx, 25.0, 43.45, "Княжество България", k1, 22); dot(cx, 23.32, 42.70, "София", ap(t, W(T, "b1", "софия")), "l", 20)
    if k1 > 0:
        panel(cx, 890, 150, 360, 200, k1); text(cx, "Княжество", 1070, 195, 28, OK, k1, "c")
        for i, (s, w) in enumerate((("васал на султана", "васал"), ("свой княз", "княз"), ("свое правителство", "правителство"), ("своя войска", "войска"))):
            text(cx, s, 1070, 232 + i * 30, 22, INK, ap(t, W(T, "b1", w)), "c")
    label(cx, 25.4, 42.3, "Източна Румелия", k2, 22); dot(cx, 24.75, 42.15, "Пловдив", ap(t, W(T, "b2", "пловдив")), "r", 20)
    if k2 > 0:
        panel(cx, 890, 380, 360, 170, k2); text(cx, "Източна Румелия", 1070, 425, 28, (0.75, 0.55, 0.0), k2, "c")
        text(cx, "автономна област", 1070, 462, 22, INK, ap(t, W(T, "b2", "автономна")), "c")
        text(cx, "под властта на султана", 1070, 492, 22, INK, ap(t, W(T, "b2", "властта")), "c")
        text(cx, "управител — от султана", 1070, 522, 22, INK, ap(t, W(T, "b2", "назначава")), "c")

def scene_prep(cx, t, T):
    header(cx, SUBJ, TITLE, "Подготовка")
    bmap(cx)
    kp = ap(t, W(T, "c1", "пловдив")); dot(cx, 24.75, 42.15, "Пловдив", kp, "r", 22, OK)
    yearbox(cx, "II.1885", "Пловдив", ap(t, W(T, "c1", "февруари")), ACCENT, 140, 130)
    kc = ap(t, W(T, "c1", "основава"))
    if kc > 0:
        panel(cx, 890, 290, 360, 150, kc); person(cx, 945, 405, 80, kc)
        text(cx, "Захари Стоянов", 990, 335, 24, INK, kc); text(cx, "БТЦРК", 990, 372, 30, BAD, ap(t, W(T, "c1", "комитет")))
        text(cx, "Български таен централен", 990, 400, 15, MUTED, kc); text(cx, "революционен комитет", 990, 420, 15, MUTED, kc)
    km = ap(t, W(T, "c1", "македония"))
    label(cx, 21.9, 41.5, "Македония — по-късно", km, 20, MUTED)
    kg = ap(t, W(T, "c1", "целта"))
    if kg > 0: panel(cx, 890, 460, 360, 60, kg); text(cx, "Цел: Съединението", 1070, 500, 26, OK, kg, "c")
    ko = ap(t, W(T, "c2", "офицери"))
    if ko > 0:
        panel(cx, 890, 540, 360, 130, ko)
        for i in range(3): person(cx, 930 + i * 40, 640, 60, ko, (0.25, 0.35, 0.28), True)
        text(cx, "майор Данаил Николаев", 1050, 590, 19, INK, ap(t, W(T, "c2", "данаил")))
        text(cx, "княз Александър I — „да“", 1050, 630, 19, INK, ap(t, W(T, "c2", "княз")))

def scene_sept(cx, t, T):
    header(cx, SUBJ, TITLE, "6 септември 1885")
    ku = ap(t, W(T, "d1", "обявяват"), 1.2)
    bmap(cx, mix(HALF, FREE, ku))
    kp = ap(t, T["d1"][0])
    dot(cx, 24.75, 42.15, "Пловдив", kp, "r", 22, OK)
    if kp > 0 and ku < 1:
        x, y = P(24.75, 42.15); r = 14 + 10 * (0.5 + 0.5 * math.sin(t * 4))
        cx.new_path(); cx.set_source_rgba(*OK, 0.5 * kp * (1 - ku)); cx.set_line_width(3); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    yearbox(cx, "6.IX.1885", "Пловдив, рано сутринта", kp, OK, 140, 130)
    k1 = ap(t, W(T, "d1", "войската"))
    if k1 > 0:
        panel(cx, 890, 290, 360, 210, k1)
        for i in range(4): person(cx, 925 + i * 32, 400, 52, k1, (0.25, 0.35, 0.28), True)
        for i in range(3): person(cx, 1060 + i * 30, 400, 48, ap(t, W(T, "d1", "чети")), (0.45, 0.35, 0.25))
        flagbg(cx, 1170, 380, 46, ap(t, W(T, "d1", "обявяват")))
        text(cx, "обграждат конака", 1070, 445, 21, INK, ap(t, W(T, "d1", "конака")), "c")
        text(cx, "арестуват Гаврил Кръстевич", 1070, 478, 19, BAD, ap(t, W(T, "d1", "арестуват")), "c")
    if ku > 0:
        panel(cx, 890, 520, 360, 70, ku); text(cx, "СЪЕДИНЕНИЕ!", 1070, 568, 34, OK, ku, "c")
    k2 = ap(t, T["d2"][0])
    if k2 > 0:
        panel(cx, 890, 605, 360, 90, k2); text(cx, "8.IX — манифест на княза", 1070, 642, 22, INK, k2, "c")
        text(cx, "една държава", 1070, 676, 22, OK, ap(t, W(T, "d2", "една държава")), "c")

def power(cx, x, y, name, col, stance, k, ks, cross=0.0, arrow_to=None):
    if k <= 0: return
    card(cx, x, y, 500, 120, col, k, 0.06)
    cx.new_path(); cx.set_source_rgba(*col, k); cx.arc(x + 55, y + 60, 32, 0, 2 * math.pi); cx.fill()
    text(cx, name, x + 105, y + 52, 30, INK, k)
    text(cx, stance, x + 105, y + 92, 23, BAD if "против" in stance else OK, ks)

def scene_powers(cx, t, T):
    header(cx, SUBJ, TITLE, "Великите сили")
    defbox(cx, "Съединението нарушава Берлинския договор — Великите сили са против.", 130, ap(t, W(T, "e1", "нарушава")), BAD, 26)
    kr = ap(t, W(T, "e1", "русия"))
    power(cx, 100, 240, "Русия", (0.80, 0.25, 0.22), "против — изтегля офицерите си", kr, ap(t, W(T, "e1", "изтегля")))
    kq = ap(t, W(T, "e1", "казват"))
    if kq > 0:
        bubble(cx, 100, 380, 500, 80, (0.80, 0.25, 0.22), kq); text(cx, "„Съединение — да,", 350, 412, 24, INK, kq, "c"); text(cx, "но без Батенберг!“", 350, 444, 24, INK, kq, "c")
    kb = ap(t, W(T, "e2", "великобритания"))
    sw = ap(t, W(T, "e2", "подкрепя"))
    power(cx, 680, 240, "Великобритания", (0.20, 0.35, 0.70), "против" if sw < 0.5 else "подкрепя", kb, abs(1 - 2 * sw) if sw < 1 else 1)
    kg = ap(t, W(T, "e2", "гърция"))
    power(cx, 680, 400, "Гърция и Сърбия", (0.40, 0.55, 0.80), "искат земи като обезщетение", kg, ap(t, W(T, "e2", "земи")))

def scene_war(cx, t, T):
    header(cx, SUBJ, TITLE, "Сръбско-българската война (1885)")
    bmap(cx, FREE)
    k1 = ap(t, T["f1"][0])
    label(cx, 21.6, 43.75, "Сърбия", k1, 24, BAD)
    yearbox(cx, "2.XI.1885", "крал Милан обявява война", k1, BAD, 140, 130)
    ks = ap(t, W(T, "f1", "на юг"))
    if ks > 0:
        x0, y0 = P(25.6, 41.95); x1, y1 = P(23.3, 42.75)
        cx.new_path(); cx.set_source_rgba(*OK, ks); cx.arc(x0, y0, 10, 0, 2 * math.pi); cx.fill()
        label(cx, 25.9, 41.75, "войската — при османската граница", ks * (1 - ap(t, W(T, "f1", "пеша"))), 17)
        arrow(cx, x0, y0, x1, y1, ap(t, W(T, "f1", "пеша"), 1.5), OK, 6)
    kv = ap(t, W(T, "f1", "доброволци"))
    if kv > 0:
        for lo, la in ((25.6, 43.2), (27.9, 43.2), (24.6, 43.1), (26.5, 42.6)):
            x0, y0 = P(lo, la); x1, y1 = P(23.4, 42.8); arrow(cx, x0, y0, lerp(x0, x1, 0.75), lerp(y0, y1, 0.75), kv, (0.45, 0.65, 0.40), 3)
        panel(cx, 890, 290, 360, 50, kv); text(cx, "доброволци от цялата страна", 1070, 323, 20, OK, kv, "c")
    ka = ap(t, W(T, "f1", "обявява"))
    if ka > 0:
        x0, y0 = P(22.2, 43.35); x1, y1 = P(22.95, 42.9); arrow(cx, x0, y0, x1, y1, ap(t, W(T, "f1", "обявява"), 1.2), BAD, 6)
    kst = ap(t, W(T, "f2", "сливница")); dot(cx, 23.04, 42.85, "Сливница", kst, "r", 22, BAD, star=True)
    if kst > 0:
        panel(cx, 890, 355, 360, 90, kst); text(cx, "5–7.XI — Сливница", 1070, 393, 24, INK, kst, "c"); text(cx, "победа", 1070, 428, 22, OK, ap(t, W(T, "f2", "разбиват")), "c")
    kp = ap(t, W(T, "f2", "пирот")) * (1 - ap(t, W(T, "f4", "остава"), 0.8))
    if ap(t, W(T, "f2", "гонят")) > 0:
        x0, y0 = P(23.0, 42.95); x1, y1 = P(22.62, 43.15); arrow(cx, x0, y0, x1, y1, ap(t, W(T, "f2", "гонят"), 1.0) * (1 - ap(t, W(T, "f4", "остава"), 0.8)), OK, 5)
    dot(cx, 22.6, 43.15, "Пирот", kp, "l", 20, OK)
    kc = ap(t, T["f3"][0])
    if kc > 0:
        panel(cx, 890, 460, 360, 90, kc); text(cx, "„войната на капитаните", 1070, 497, 21, INK, kc, "c"); text(cx, "срещу генералите“", 1070, 527, 21, INK, kc, "c")
    km = ap(t, T["f4"][0])
    if km > 0:
        panel(cx, 890, 565, 360, 110, km); text(cx, "19.II.1886 — Букурещ", 1070, 603, 24, BLUE, km, "c")
        text(cx, "мир; границата остава същата", 1070, 640, 19, INK, ap(t, W(T, "f4", "остава")), "c")

def scene_tophane(cx, t, T):
    header(cx, SUBJ, TITLE, "Топханският акт (1886)")
    kl = ap(t, W(T, "g2", "отстъпва"), 0.6); ko = ap(t, W(T, "g2", "но територията"), 1.0)
    bmap(cx, FREE, mix(FREE, OTT, ko))
    hatch(cx, "KARD", LOST, kl * (1 - ko))
    label(cx, 25.38, 41.62, "Кърджалийско", kl, 18, BAD)
    k1 = ap(t, T["g1"][0])
    yearbox(cx, "24.III.1886", "Топхански акт — Великите сили признават Съединението", k1, OK, 140, 175)
    kk = ap(t, W(T, "g1", "князът"))
    if kk > 0: panel(cx, 890, 330, 360, 90, kk); text(cx, "князът на България =", 1070, 367, 21, INK, kk, "c"); text(cx, "управител на Румелия", 1070, 397, 21, INK, kk, "c")
    ka = ap(t, W(T, "g2", "нараства"))
    if ka > 0:
        panel(cx, 890, 440, 360, 150, ka)
        text(cx, "≈ 64 000 км²", 1070, 485, 26, MUTED, ka, "c")
        arrow(cx, 1070, 497, 1070, 527, ap(t, W(T, "g2", "на около деветдесет")), OK, 4)
        text(cx, "≈ 95 000 км²", 1070, 568, 34, OK, ap(t, W(T, "g2", "на около деветдесет")), "c")

EV = [("Основан е комитетът в Пловдив", "II.1885", "комитетът"), ("Обявено е Съединението", "6.IX.1885", "обявяването"),
      ("Битката при Сливница", "XI.1885", "сливница"), ("Мир в Букурещ", "II.1886", "букурещ"), ("Топханският акт", "III.1886", "топханският")]
SHUF = [2, 4, 0, 1, 3]   # реда, в който ги казва s1
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и подреди")
    c0, c1 = T["s1"][1], T["s2"][0]
    text(cx, "Подреди по време:", 60, 160, 28, INK, ap(t, 0.2))
    text(cx, "Разбъркани", 330, 195, 20, MUTED, ap(t, 0.2), "c"); text(cx, "По реда на времето", 930, 195, 20, MUTED, ap(t, at(T, "s1", 0.3)), "c")
    H0, ST = 76, 92
    for i in range(5):
        y = 212 + i * ST; ks = ap(t, at(T, "s1", 0.1))
        cx.set_source_rgba(*MUTED, 0.6 * ks); cx.set_line_width(2.5); cx.set_dash([10, 7]); rrect(cx, 660, y, 560, H0, 14); cx.stroke(); cx.set_dash([])
        cx.set_source_rgba(*MUTED, 0.5 * ks); cx.arc(634, y + H0 / 2, 19, 0, 2 * math.pi); cx.fill(); text(cx, str(i + 1), 634, y + H0 / 2 + 8, 22, WHITE, ks, "c")
    words = ["сливница", "топханският", "комитета", "обявяването", "мирът"]
    for slot, ei in enumerate(SHUF):
        ka = ap(t, W(T, "s1", words[slot]))
        if ka <= 0: continue
        km = ap(t, W(T, "s2", EV[ei][2] if ei != 3 else "мирът"), 0.8) if t > c1 - 0.5 else 0.0
        x = lerp(60, 660, km); y = lerp(212 + slot * ST, 212 + ei * ST, km); w = lerp(540, 560, km)
        cx.set_source_rgba(1, 1, 1, ka); rrect(cx, x, y, w, H0, 14); cx.fill()
        box(cx, x, y, w, H0, km, OK)
        text(cx, EV[ei][0], x + 24, y + 47, 25, INK, ka)
        if km > 0.6:
            kk = (km - 0.6) / 0.4; text(cx, EV[ei][1], x + w - 20, y + 48, 24, OK, kk, "r")
            cx.set_source_rgba(*OK, kk); cx.arc(634, y + H0 / 2, 20, 0, 2 * math.pi); cx.fill(); text(cx, str(ei + 1), 634, y + H0 / 2 + 8, 22, WHITE, kk, "c")
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.9)) * (1 - ap(t, c1 - 0.2, 0.4)), 1180, 160, 26)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("6.IX.1885", "българите сами обявяват Съединението", OK, "шести"), ("Сливница", "Съединението е защитено", BAD, "сливница"),
                          ("Топхански акт", "Съединението е признато", BLUE, "топханския")])

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_two), (["c1", "c2"], scene_prep), (["d1", "d2"], scene_sept), (["e1", "e2"], scene_powers),
          (["f1", "f2", "f3", "f4"], scene_war), (["g1", "g2"], scene_tophane), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
