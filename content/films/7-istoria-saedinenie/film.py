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
import plovdiv as pv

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
        for i, (s, w, ic) in enumerate((("васал на султана", "васал", "fez_chain"), ("свой княз", "княз", "crown"), ("свое правителство", "правителство", "gov"), ("своя войска", "войска", "sabres"))):
            kk = ap(t, W(T, "b1", w)); y = 236 + i * 31
            pv.icon(cx, ic, 942, y - 8, kk, 1.15); text(cx, s, 975, y, 22, INK, kk)
    label(cx, 25.4, 42.3, "Източна Румелия", k2, 22); dot(cx, 24.75, 42.15, "Пловдив", ap(t, W(T, "b2", "пловдив")), "r", 20)
    if k2 > 0:
        panel(cx, 890, 380, 360, 170, k2); text(cx, "Източна Румелия", 1070, 425, 28, (0.75, 0.55, 0.0), k2, "c")
        for i, (s, w, ic) in enumerate((("автономна област", "автономна", "map"), ("под властта на султана", "властта", "crescent"), ("управител — от султана", "назначава", "fez_man"))):
            kk = ap(t, W(T, "b2", w)); y = 464 + i * 31
            pv.icon(cx, ic, 942, y - 8, kk, 1.15); text(cx, s, 975, y, 22, INK, kk)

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
    t0 = T["d1"][0]
    pv.sky(cx, t0, t); pv.hills(cx); pv.ground(cx)
    tw = W(T, "d1", "войската"); tc = W(T, "d1", "чети"); to = W(T, "d1", "обграждат"); ta = W(T, "d1", "арестуват"); tf = W(T, "d1", "обявяват")
    kdoor = ap(t, ta - 0.3, 0.4)
    xd, ybal, ry = pv.conak(cx, 640, 540, 1, kdoor)
    # знамената
    pv.flagpole(cx, 640, ry - 120, ry, 1)
    kdown = ap(t, tf, 1.0); kup = ease(ap(t, tf + 0.9, 1.2))
    pv.flag(cx, 643, lerp(ry - 116, ry - 50, kdown), 76, 50, "ot", 1 - kdown, t)
    pv.flag(cx, 643, lerp(ry - 50, ry - 116, kup), 76, 50, "bg", ap(t, tf + 0.9, 0.3), t)
    cheer = ap(t, tf + 1.6, 0.3)
    # князът на балкона (9.IX)
    kp = ap(t, W(T, "d2", "пристига"))
    if kp > 0: pv.prince(cx, 640, ybal + 6, 0.5, kp, t)
    # войската отляво, четите отдясно
    near = ease(ap(t, to, 1.2))
    for j in range(4):
        f = ease(ap(t, tw + 0.25 * j, 2.6)); x = lerp(-90 - 60 * j, 120 + 90 * j, f) + 45 * near
        pv.soldier(cx, x, 662 - (j % 2) * 14, 0.58, 1 if f > 0 else 0, step=(t * 7 + j) if 0 < f < 1 else 0, cheer=cheer)
    for j in range(4):
        f = ease(ap(t, tc + 0.25 * j, 2.6)); x = lerp(1370 + 60 * j, 1160 - 90 * j, f) - 45 * near
        pv.chetnik(cx, x, 662 - (j % 2) * 14, 0.58, 1 if f > 0 else 0, step=(t * 7 + j) if 0 < f < 1 else 0, cheer=cheer, flip=True)
    # арестът
    kg = ap(t, ta, 0.4)
    if kg > 0:
        f = ease(ap(t, ta + 0.4, 1.6)); fo = ease(ap(t, tf - 0.4, 1.4))
        gx = lerp(640, 640, f) - 520 * fo; gy = lerp(540, 690, f); gs = lerp(0.40, 0.60, f)
        kk = kg * (1 - ap(t, tf + 0.6, 0.5))
        pv.governor(cx, gx, gy, gs, kk, look=(0, 2))
        for sx in (-1, 1): pv.soldier(cx, gx + sx * 95 * gs / 0.6, gy, gs, kk, step=(t * 7) if 0 < f < 1 or 0 < fo < 1 else 0, flip=sx > 0)
        if kk > 0:
            s0 = "Гаврил Кръстевич"; ww = text_w(cx, s0, 22); ky = gy - 260 * gs
            cx.new_path(); rrect(cx, gx - max(ww, 200) / 2 - 10, ky - 26, max(ww, 200) + 20, 60, 10); cx.set_source_rgba(1, 1, 1, 0.92 * kk); cx.fill()
            text(cx, s0, gx, ky, 22, BAD, kk, "c"); text(cx, "управителят — арестуван", gx, ky + 26, 16, MUTED, kk * ap(t, ta + 0.6), "c")
    # надписи
    kt = ap(t, t0 + 0.2) * (1 - ap(t, W(T, "d2", "манифест") - 0.6, 0.5))
    if kt > 0:
        cx.new_path(); rrect(cx, 30, 124, 290, 86, 16); cx.set_source_rgba(1, 1, 1, 0.88 * kt); cx.fill()
        text(cx, "6.IX.1885", 175, 168, 38, OK, kt, "c"); text(cx, "Пловдив, рано сутринта", 175, 196, 19, MUTED, ap(t, W(T, "d1", "рано")), "c")
    ku = ap(t, tf + 1.4, 0.5) * (1 - ap(t, W(T, "d2", "една държава") - 0.6, 0.4))
    if ku > 0:
        sc = 1 + 0.15 * max(0.0, 1 - (t - tf - 1.4) / 0.6)
        cx.save(); cx.translate(1040, 330); cx.scale(sc * 0.85, sc * 0.85)
        cx.new_path(); rrect(cx, -230, -48, 460, 64, 18); cx.set_source_rgba(1, 1, 1, 0.92 * ku); cx.fill_preserve(); cx.set_source_rgba(*OK, ku); cx.set_line_width(4); cx.stroke()
        text(cx, "СЪЕДИНЕНИЕ!", 0, 0, 46, OK, ku, "c"); cx.restore()
    km = ap(t, W(T, "d2", "манифест"))
    if km > 0:
        pv.manifest(cx, 40, 130, 220, 200, km); text(cx, "8.IX.1885", 150, 352, 22, INK, km, "c")
    if kp > 0:
        cx.new_path(); rrect(cx, 450, ybal + 18, 380, 40, 12); cx.set_source_rgba(1, 1, 1, 0.9 * kp); cx.fill()
        text(cx, "9.IX — княз Александър I в Пловдив", 640, ybal + 45, 19, INK, kp, "c")
    kmap = ap(t, W(T, "d2", "една държава") - 0.3)
    if kmap > 0:
        cx.new_path(); rrect(cx, 990, 120, 270, 175, 16); cx.set_source_rgba(1, 1, 1, 0.94 * kmap); cx.fill()
        cx.save(); cx.rectangle(990, 120, 270, 175); cx.clip(); cx.translate(990 - 130 * 0.36 + 10, 120 - 190 * 0.36 + 6); cx.scale(0.36, 0.36)
        kg2 = ap(t, W(T, "d2", "една държава"), 0.8)
        region(cx, "PRINC", FREE, kmap); region(cx, "RUM2", mix(HALF, FREE, kg2), kmap); cx.restore()
        text(cx, "една държава", 1125, 285, 20, OK, kg2, "c")

# ---------- Великите сили: карта на Европа ----------
from europe import PE, EP, eu_base, eu_region
sys.path.insert(0, os.path.join(HERE, "..", "7-bel-uslovno"))
import art

RED, DRED, ORNG = (0.86, 0.30, 0.26), (0.58, 0.08, 0.08), (0.96, 0.58, 0.18)
POW = [("RU", 38, 56, "Русия"), ("DE", 10.5, 51.2, "Германия"), ("AH", 17.5, 47.6, "Австро-Унгария"), ("FR", 2.5, 46.8, "Франция"), ("UK", -2.2, 53.6, "Великобритания"), ("IT", 12.6, 42.9, "Италия")]
POW_GRAY = (0.74, 0.73, 0.70)

def scroll(cx, x, y, w, h, k, tear):
    """свитък „Берлински договор 1878“; tear 0..1 — скъсва се на две"""
    if k <= 0: return
    zig = [(x + w / 2 + (8 if i % 2 else -8), y + i * h / 8) for i in range(9)]
    for side in (-1, 1):
        cx.save(); cx.translate(x + w / 2, y + h / 2); cx.rotate(side * 0.10 * tear); cx.translate(side * 26 * tear - x - w / 2, -y - h / 2)
        cx.new_path()
        if side < 0: cx.move_to(x, y); [cx.line_to(*p) for p in zig]; cx.line_to(x, y + h)
        else: cx.move_to(x + w, y); [cx.line_to(*p) for p in zig]; cx.line_to(x + w, y + h)
        cx.close_path(); cx.set_source_rgba(0.98, 0.93, 0.80, k); cx.fill_preserve(); cx.set_source_rgba(0.55, 0.42, 0.25, k); cx.set_line_width(2.5); cx.stroke()
        cx.save(); cx.new_path()
        if side < 0: cx.move_to(x, y); [cx.line_to(*p) for p in zig]; cx.line_to(x, y + h)
        else: cx.move_to(x + w, y); [cx.line_to(*p) for p in zig]; cx.line_to(x + w, y + h)
        cx.close_path(); cx.clip()
        text(cx, "Берлински договор", x + w / 2, y + 48, 24, INK, k, "c"); text(cx, "1878", x + w / 2, y + 88, 30, (0.55, 0.42, 0.25), k, "c")
        for i in range(2): cx.new_path(); cx.rectangle(x + 40, y + 102 + i * 10, w - 80, 3); cx.set_source_rgba(0.55, 0.42, 0.25, 0.4 * k); cx.fill()
        cx.restore(); cx.restore()

def officer(cx, x, y, s, k):
    art.person(cx, x, y, s, k, dict(hair=(0.2, 0.15, 0.1), shirt=(0.20, 0.32, 0.24), pants=(0.15, 0.15, 0.18), kind="boy"), "neutral", look=(2, -2))
    cx.new_path(); rrect(cx, x - 44 * s, y - 222 * s, 88 * s, 30 * s, 6 * s); cx.set_source_rgba(0.20, 0.32, 0.24, k); cx.fill_preserve()
    cx.set_source_rgba(*INK, k); cx.set_line_width(max(1, 2.5 * s)); cx.stroke()
    cx.new_path(); cx.rectangle(x - 44 * s, y - 198 * s, 88 * s, 6 * s); cx.set_source_rgba(0.85, 0.20, 0.18, k); cx.fill()
    cx.new_path(); cx.move_to(x + 10 * s, y - 192 * s); cx.line_to(x + 56 * s, y - 186 * s); cx.set_source_rgba(*INK, k); cx.set_line_width(max(1, 5 * s)); cx.stroke()

def reach(cx, x0, y0, x1, y1, k, col):
    """ръка, която посяга от (x0, y0) към (x1, y1)"""
    if k <= 0: return
    e = ease(min(1, k)); xe, ye = lerp(x0, x1, e), lerp(y0, y1, e)
    a = math.atan2(y1 - y0, x1 - x0); cx.set_line_cap(1)
    for lw, c in ((28, INK), (22, col)):
        cx.new_path(); cx.move_to(x0, y0); cx.curve_to(lerp(x0, xe, 0.5) - 20 * math.sin(a), lerp(y0, ye, 0.5) + 20 * math.cos(a), xe, ye, xe, ye)
        cx.set_source_rgba(*c, min(1, k * 2)); cx.set_line_width(lw); cx.stroke()
    for j in range(4):
        fa = a + (j - 1.5) * 0.38; L = 24 if j in (1, 2) else 18
        for lw, c in ((10, INK), (6.5, art.SKIN)):
            cx.new_path(); cx.move_to(xe, ye); cx.line_to(xe + L * math.cos(fa), ye + L * math.sin(fa)); cx.set_source_rgba(*c, min(1, k * 2)); cx.set_line_width(lw); cx.stroke()
    cx.new_path(); cx.arc(xe, ye, 14, 0, 2 * math.pi); cx.set_source_rgba(*art.SKIN, min(1, k * 2)); cx.fill_preserve(); cx.set_source_rgba(*INK, min(1, k * 2)); cx.set_line_width(2.5); cx.stroke()

def plabel(cx, x, y, s, k, size=20, col=INK):
    if k <= 0: return
    w = text_w(cx, s, size)
    cx.set_source_rgba(1, 1, 1, 0.82 * k); rrect(cx, x - w / 2 - 6, y - size * 0.85, w + 12, size * 1.15, 6); cx.fill()
    text(cx, s, x, y, size, col, k, "c")

def scene_powers(cx, t, T):
    header(cx, SUBJ, TITLE, "Великите сили")
    # приближаване към Балканите при Гърция и Сърбия
    z = 1 + 1.2 * ease(ap(t, W(T, "e2", "гърция") - 0.3, 1.4))
    fx, fy = PE(23.2, 41.8); tx, ty = lerp(fx, 430, (z - 1) / 1.2), lerp(fy, 430, (z - 1) / 1.2)
    def S(lon, lat):
        x, y = PE(lon, lat); return tx + (x - fx) * z, ty + (y - fy) * z
    cx.save(); cx.rectangle(0, 106, 1280, 614); cx.clip()
    cx.translate(tx, ty); cx.scale(z, z); cx.translate(-fx, -fy)
    eu_base(cx, False, 1 / z)
    # Великите сили: сиво → червено (доминото), Русия — тъмночервено, Великобритания → зелено
    for i, (key, lo, la, name) in enumerate(POW):
        kr = ap(t, W(T, "e1", "всички") + 0.35 * i, 0.5)
        col = mix(POW_GRAY, RED, kr)
        if key == "RU": col = mix(col, DRED, ap(t, W(T, "e1", "най-остро"), 0.8))
        if key == "UK": col = mix(col, OK, ap(t, W(T, "e2", "подкрепя"), 1.2))
        eu_region(cx, key, col, 1, 1.4 / z, False)
    for key, col in (("OT", OTT), ("BG", FREE)):
        eu_region(cx, key, col, 1, 1.4 / z, False)
    kg = ap(t, W(T, "e2", "гърция")); ks = ap(t, W(T, "e2", "сърбия"))
    eu_region(cx, "GR", mix(GRAYL, ORNG, kg), 1, 1.4 / z, False); eu_region(cx, "SR", mix(GRAYL, ORNG, ks), 1, 1.4 / z, False)
    # пулс по контура на Русия / Великобритания
    for key, k0, k1 in (("RU", W(T, "e1", "най-остро"), W(T, "e1", "изтегля")), ("UK", W(T, "e2", "великобритания"), W(T, "e2", "подкрепя") + 1.2)):
        if k0 <= t <= k1 + 0.5:
            f = 0.5 + 0.5 * math.sin((t - k0) * 6); kk = ap(t, k0) * (1 - ap(t, k1, 0.5))
            eu_region(cx, key, (0, 0, 0), 0.0001, 1, False)
            cx.save(); cx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); path(cx, EP[key]); cx.set_source_rgba(*(DRED if key == "RU" else OK), kk * f)
            cx.set_line_width((3 + 3 * f) / z); cx.stroke(); cx.restore()
    cx.restore()
    # имена на държавите
    kz = 1 - ap(t, W(T, "e2", "гърция") - 0.3, 0.6)
    for i, (key, lo, la, name) in enumerate(POW):
        x, y = S(lo, la); plabel(cx, x, y, name, ap(t, T["e1"][0] + 0.3) * kz, 20)
    x, y = S(lerp(25.3, 26.2, (z - 1) / 1.2), 42.75); plabel(cx, x, y, "България", 1, 20 if z < 1.5 else 26, OK)
    # руските офицери напускат България → Петербург
    xb, yb = S(26.9, 42.75); xp, yp = S(30.3, 59.9)
    ko = ap(t, W(T, "e1", "руските"))
    kp = ap(t, W(T, "e1", "петербург")) * kz
    if ko > 0 or kp > 0:
        kk = max(ko, kp) * kz
        for lw, c in ((6, INK), (3.5, (1, 1, 1))):
            cx.new_path(); cx.move_to(xb, yb - 20); cx.curve_to(xb + 60, yb - 140, xp + 40, yp + 120, xp, yp)
            cx.set_source_rgba(*c, 0.85 * kk); cx.set_line_width(lw); cx.set_dash([12, 8]); cx.stroke(); cx.set_dash([])
        cx.new_path(); cx.arc(xp, yp, 8, 0, 2 * math.pi); cx.set_source_rgba(1, 1, 1, kk); cx.fill_preserve(); cx.set_source_rgba(*INK, kk); cx.set_line_width(3); cx.stroke()
    t0 = W(T, "e1", "офицери")
    for j in range(4):
        tj = t0 + 0.45 * j; f = min(1.0, max(0.0, (t - tj) / 4.2))
        kj = ap(t, W(T, "e1", "руските") + 0.1 * j) * (1 - ap(t, tj + 3.6, 0.6))
        if kj <= 0: continue
        e = ease(f); mt = 1 - e
        # точка по кривата
        bx = mt ** 3 * xb + 3 * mt * mt * e * (xb + 60) + 3 * mt * e * e * (xp + 40) + e ** 3 * xp
        by = mt ** 3 * (yb - 20) + 3 * mt * mt * e * (yb - 140) + 3 * mt * e * e * (yp + 120) + e ** 3 * yp
        ox = (j - 1.5) * 30 * (1 - e)
        officer(cx, bx + ox, by + 30 * (1 - e) + 4 * math.sin(t * 9 + j) * (0 < f < 1), lerp(0.24, 0.10, e), kj)
    if kp > 0:
        plabel(cx, xp - 70, yp + 6, "Петербург", kp, 20, DRED)
        art.say(cx, 520, 122, 340, 84, "„Съединение — да, но без Батенберг!“", kp, DRED, 22, "l", (xp + 10, yp - 8))
    # Гърция и Сърбия посягат към България
    xs, ys = S(20.9, 43.9); xg, yg = S(22.3, 39.6)
    if ks > 0: plabel(cx, xs - 40, ys - 20, "Сърбия", ks, 24, (0.75, 0.40, 0.05))
    if kg > 0: plabel(cx, xg, yg + 40, "Гърция", kg, 24, (0.75, 0.40, 0.05))
    kh = ap(t, W(T, "e2", "земи"), 1.0)
    reach(cx, xs - 10, ys + 20, *S(23.15, 43.0), kh, ORNG)
    reach(cx, xg + 10, yg - 30, *S(24.2, 42.0), ap(t, W(T, "e2", "земи") + 0.3, 1.0), ORNG)
    # каре вдясно
    panel(cx, 890, 122, 360, 560, 1)
    scroll(cx, 920, 140, 300, 130, ap(t, T["e1"][0]), ease(ap(t, W(T, "e1", "нарушава"), 0.8)))
    kl = ap(t, W(T, "e1", "против"))
    for i, (col, s) in enumerate(((RED, "против"), (OK, "подкрепя"))):
        cx.new_path(); rrect(cx, 925 + i * 160, 298, 28, 28, 6); cx.set_source_rgba(*col, kl); cx.fill(); text(cx, s, 963 + i * 160, 320, 21, INK, kl)
    rows = [(DRED, "Русия — най-остро против", ap(t, W(T, "e1", "най-остро"))), (DRED, "изтегля офицерите си", ap(t, W(T, "e1", "изтегля"))),
            (RED, "Великобритания: против,", ap(t, W(T, "e2", "великобритания"))), (OK, "после подкрепя", ap(t, W(T, "e2", "подкрепя"))),
            ((0.75, 0.40, 0.05), "Гърция и Сърбия искат", kg), ((0.75, 0.40, 0.05), "земи като обезщетение", ap(t, W(T, "e2", "земи")))]
    for i, (col, s, kk) in enumerate(rows):
        y = 380 + i * 46 + (i // 2) * 14; text(cx, s, 925, y, 22, col, kk)
    if ap(t, W(T, "e2", "подкрепя")) > 0: check(cx, 1180, 380 + 3 * 46 + 14 - 8, 14, ap(t, W(T, "e2", "подкрепя")))
    text(cx, "схема", 870, 705, 15, MUTED, 0.8, "r")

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
