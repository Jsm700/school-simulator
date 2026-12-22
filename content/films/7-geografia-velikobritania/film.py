# Филмче „Великобритания“ (география 7 кл., Анубис)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl
import math, os, random, re, sys, wave
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from film_common import _plain
from lines import LINES
from britain import *
import britain as B
import sweden as sw
from myth_common import seg_sync, with_question

SUBJ, TITLE = "География и икономика · 7. клас", "Великобритания"
at, _W0 = make_sync(LINES)

# ---------- синхрон: думите се закачат и за истинските паузи в гласа (по препинателните знаци) ----------
def _anchors(lid, s):
    """[(дял от текста, дял от времето)] за една реплика"""
    import numpy as np
    with wave.open(os.path.join(HERE, "audio", lid + ".wav")) as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
    n = sr // 100; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); q = e < max(60, e.max() * 0.02); D = len(e)
    sil, i = [], 0
    while i < D:
        if q[i]:
            j = i
            while j < D and q[j]: j += 1
            if j - i >= 20 and i > 20 and j < D - 20: sil.append((i / D, j / D))
            i = j
        else: i += 1
    N = len(s); pun = [m.end() / N for m in re.finditer(r"[.,:;?!]", s) if m.end() < N - 2]
    voiced = 1 - sum(b - a for a, b in sil); res = [(0, 0)]; pi = 0; gone = 0.0
    for a, b in sil:
        f = (a - gone) / voiced; gone += b - a
        c = [(abs(p - f), j) for j, p in enumerate(pun) if j >= pi]
        if c and min(c)[0] < 0.07: j = min(c)[1]; res += [(pun[j], a), (pun[j] + 1 / N, b)]; pi = j + 1
    return res + [(1.0001, 1)]
TXT = {l: _plain(s) for l, s, _ in LINES}
ANC = {l: _anchors(l, TXT[l]) for l in TXT}
def W(T, k, word, n=1):
    s = TXT[k]; i = -1
    for _ in range(n): i = s.find(_plain(word), i + 1)
    assert i >= 0, (k, word)
    f = i / len(s)
    for (a, ta), (b, tb) in zip(ANC[k], ANC[k][1:]):
        if a <= f < b: return at(T, k, ta + (tb - ta) * (f - a) / (b - a))
    return at(T, k, f)
def A(T, t, k, word, n=1, d=0.45, dt=0.0): return ap(t, W(T, k, word, n) + dt, d)

def bg(cx, scene): header(cx, SUBJ, TITLE, scene)
def panel(cx, x, y, w, h, k, col=(1, 1, 1), a=0.75):
    if k > 0: cx.new_path(); rrect(cx, x, y, w, h, 18); cx.set_source_rgba(*col, a * k); cx.fill()

# ---------- 0. Увертюра: Лондон ----------
def scene_overture(cx, t, T):
    bg(cx, "")
    cx.save(); cx.new_path(); cx.rectangle(0, 106, W_, 614); cx.clip()
    g = cairo.LinearGradient(0, 106, 0, 520); g.add_color_stop_rgb(0, 0.66, 0.82, 0.95); g.add_color_stop_rgb(1, 0.99, 0.93, 0.82); cx.set_source(g); cx.paint()
    for x, w, h in ((0, 90, 70), (90, 60, 110), (150, 120, 60), (270, 70, 95), (340, 110, 72), (450, 80, 84), (530, 120, 58), (650, 110, 76), (760, 90, 80), (850, 70, 120), (920, 130, 66), (1050, 80, 100), (1130, 150, 74)):
        R(cx, x, 500 - h, w, h, (0.80, 0.82, 0.86), 1, 0)
    R(cx, 0, 500, 1280, 78, (0.62, 0.63, 0.67), 1, 0); R(cx, 0, 572, 1280, 14, STONED, 1, 2)
    for i in range(14): R(cx, 10 + i * 96, 534, 46, 5, (0.95, 0.95, 0.95), 1, 0)
    R(cx, 0, 586, 1280, 140, (0.42, 0.62, 0.78), 1, 0)
    for i in range(26): x = (i * 173) % 1270; y = 608 + (i * 37) % 100; L(cx, [(x, y), (x + 44, y)], (0.68, 0.82, 0.92), 0.8, 4)
    kc = A(T, t, "a0", "часовник")
    if kc > 0:
        cx.save(); cx.new_path(); cx.rectangle(0, 0, 1280, 500); cx.clip(); r = go(t, W(T, "a0", "часовник"), 0.9)
        cx.translate(0, (1 - r) * 400); put(cx, 700, 500, 1, westminster); put(cx, 560, 500, 1, clocktower, sc=0.93); cx.restore()
    kb = A(T, t, "a0", "автобуси", dt=-0.4)
    if kb > 0: put(cx, lerp(-160, 330, go(t, W(T, "a0", "автобуси") - 0.4, 1.3)), 566, 1, bus, sc=1.05)
    kt = A(T, t, "a0", "чай")
    if kt > 0:
        cx.new_path(); cx.save(); cx.translate(135, 716); cx.scale(1, 0.28); cx.arc(0, 0, 190, 0, TAU); cx.restore(); F(cx, WOOD, kt); put(cx, 135, 690, kt, teacup)
    put(cx, 1085, 500, A(T, t, "a0", "машините"), engine, sc=0.95)
    cx.restore()
    for i, (w, lab, fn) in enumerate((("къде е", "къде?", m_map), ("защо", "защо там?", m_fac), ("с какво живее", "с какво живее?", m_bank))):
        put(cx, 786 + i * 192, 182, A(T, t, "a0", w), medal, fn, lab)
W_ = 1280
def m_map(cx, k):
    cx.set_source_rgba(*SEAC, k); cx.paint(); cx.save(); cx.scale(0.17, 0.17); cx.translate(-420, -400); shape(cx, B.PXUK, UKC, k, 6, INK); cx.restore()
def m_fac(cx, k): cx.save(); cx.translate(0, 38); cx.scale(0.3, 0.3); factory(cx, k); cx.restore()
def m_bank(cx, k): cx.save(); cx.translate(0, 32); cx.scale(0.52, 0.52); bank(cx, k); cx.restore()

# ---------- Мит или факт ----------
TX, TS = 250, 1.40
def myth_base(cx, kt, km, kf, kb, expr, fa=None):
    bg(cx, "Мит или факт?")
    cx.save(); cx.new_path(); cx.rectangle(0, 106, 1280, 614); cx.clip()
    g = cairo.LinearGradient(0, 106, 0, 690); g.add_color_stop_rgb(0, 0.70, 0.84, 0.96); g.add_color_stop_rgb(1, 0.98, 0.95, 0.88); cx.set_source(g); cx.paint()
    R(cx, -5, 690, 1290, 40, GRASS, 1, 2); put(cx, TX, 700, kt, eliztower, sc=TS)
    if kb > 0: art.person(cx, 570, 602, 0.98, kb, art.BOY, expr, arms={"r": dict(hand=(24, -128), finger=-70)} if expr == "think" else None, look=(3, -2))
    put(cx, 850, 700, km, sign, "МИТ", RED); cx.push_group(); put(cx, 1110, 700, kf, sign, "ФАКТ", OK); cx.pop_group_to_source(); cx.paint_with_alpha(1 - 0.75 * (fa or 0)); cx.restore()
def bigben_tag(cx, x, y, k, s=30): tag(cx, "Биг Бен", x, y, k, INK, s)
def scene_myth(cx, t, T):
    kq = A(T, t, "m1", "запомни")
    myth_base(cx, A(T, t, "m1", "часовникът"), ap(t, W(T, "m1", "мит") - 0.1), A(T, t, "m1", "факт"), kq, "think")
    kn = A(T, t, "m1", "биг бен")
    if kn > 0: arrow(cx, 412, 330, 322, 362, kn, VIOLET, 5); bigben_tag(cx, 482, 336, kn)
    if kq > 0:
        k = ap(t, W(T, "m1", "запомни") + 0.5); art.dream(cx, 720, 150, 230, 200, (622, 392), k); text(cx, "?", 835, 302, 150, VIOLET, k, "c")
# в края звучи m2_q.wav: въпросът се повтаря преди отговора; времената са измерени по паузите
MQ = seg_sync({"m2": [(7.93, 8.37, "Мит!"), (8.95, 12.54, "Биг Бен не е нито кулата, нито часовникът."), (13.05, 16.42, "Така наричат най-голямата камбана вътре в кулата."), (17.01, 20.3, "А самата кула се казва Кулата на Елизабет.")]})
def _reveal(cx, t, T):
    tm = MQ(T, "m2", 0); tn = MQ(T, "m2", 2); tb = MQ(T, "m2", 2, "камбана"); kc = ap(t, tn, 0.5)
    myth_base(cx, 1, 1, 1, 1, "open" if tm < t < tm + 2.5 else "smile", ap(t, tm))
    tick(cx, 850, 482, 24, ap(t, tm + 0.1), OK, 12)
    m = go(t, tb - 0.1, 0.9); k0 = 1 - ap(t, tn, 0.4)
    if k0 > 0: arrow(cx, 412, 330, 322, 362, 1, mix((0.80, 0.87, 0.93), VIOLET, k0), 5)
    if kc > 0:
        by = 700 - 304 * TS                                                      # камбанарията на кулата
        cx.new_path(); cx.arc(TX, by, 60, 0, TAU); cx.set_source_rgba(*VIOLET, kc); cx.set_line_width(5); cx.stroke()
        L(cx, [(TX + 60, by), (lerp(TX + 60, 806, kc), lerp(by, 292, kc))], VIOLET, kc, 4, [10, 9])
        th = tb + 1.0; hit = max(0, 1 - abs(t - th) / 0.35) if abs(t - th) < 0.35 else 0
        put(cx, 980, 292, kc, bellroom, 174, ease(hit), go(t, th, 0.9))
    x, y = lerp(482, 980, m), lerp(336, 430, m); bigben_tag(cx, x, y, 1, 30 + 6 * m)
    if k0 > 0: cross(cx, 482, 326, 34, ap(t, MQ(T, "m2", 1, "нито")) * k0, BAD, 9)
    ke = ap(t, MQ(T, "m2", 3, "кулата на")); tag(cx, "Кулата на Елизабет", TX, 672, ke, VIOLET, 32)

scene_reveal = with_question(scene_myth, _reveal, "m1", "m2", 2.83, 7.26, 1.89, 9.55)

# ---------- 1. Къде е ----------
MW = 740
def scene_pos(cx, t, T):
    bg(cx, "Къде е")
    parts = {n: A(T, t, "b2", w, c) for n, w, c in (("eng", "англия", 1), ("sco", "шотландия", 1), ("wal", "уелс", 1), ("nir", "северна", 2))}
    ukmap(cx, MW, A(T, t, "b1", "великобритания", d=0.8), parts)
    tag(cx, "Британски острови", 150, 160, A(T, t, "b1", "британските"), MUTED, 24)
    km = A(T, t, "b1", "ла манш")
    if km > 0:
        x1, y1 = P(-1.2, 50.15); tag(cx, "Ла Манш", x1 - 150, y1 + 26, km, BLUE, 24); arrow(cx, x1 - 82, y1 + 22, x1 - 6, y1 + 6, km, BLUE, 4)
    ku = A(T, t, "b1", "тунел", dt=-0.5)
    if ku > 0:
        x2, y2 = P(1.45, 51.0); circ(cx, x2, y2, 15, (1, 1, 1), 0.01); cx.new_path(); cx.arc(x2, y2, 15, 0, TAU); cx.set_source_rgba(*RED, ku); cx.set_line_width(4); cx.stroke()
        L(cx, [(x2 + 13, y2 - 9), (lerp(x2 + 13, 772, ku), lerp(y2 - 9, 390, ku))], RED, ku, 3, [8, 7])
        cx.save(); cx.translate(770, 135); tunnel(cx, ku, 470, 265, go(t, W(T, "b1", "влакове") - 0.7, 2.2)); cx.restore()
        tag(cx, "Англия", 814, 172, ku, INK, 18); tag(cx, "Франция", 1192, 172, ku, INK, 18)
    put(cx, 1005, 525, A(T, t, "b2", "обединено"), flag, 330)
    tag(cx, "Обединено кралство", 1005, 655, A(T, t, "b2", "обединено", dt=0.4), INK, 30)
    for n, s, lo, la in (("eng", "Англия", -1.2, 52.55), ("sco", "Шотландия", -4.1, 56.75), ("wal", "Уелс", -3.8, 52.2), ("nir", "Северна Ирландия", -8.9, 55.75)):
        x, y = P(lo, la); tag(cx, s, x, y, ap(parts[n], 0.3, 0.7), INK, 22 if n != "nir" else 20)

# ---------- 2. Природа ----------
def rain_map(cx, t, T):
    tg = W(T, "b3", "топлото"); f = go(t, tg, 2.2)
    if f <= 0: return
    b = [(60, 716), (40, 480), (60, 260), (262, 138)]; pts = []
    for i in range(41):
        u = i / 40 * f; v = 1 - u; pts.append(tuple(v ** 3 * b[0][j] + 3 * v * v * u * b[1][j] + 3 * v * u * u * b[2][j] + u ** 3 * b[3][j] for j in (0, 1)))
    L(cx, pts, WARM, 0.30, 44); L(cx, pts, WARM, 1, 13)
    (xa, ya), (xb, yb) = pts[-4], pts[-1]; a = math.atan2(yb - ya, xb - xa)
    poly(cx, [(xb + 26 * math.cos(a), yb + 26 * math.sin(a)), (xb + 22 * math.cos(a + 2.1), yb + 22 * math.sin(a + 2.1)), (xb + 22 * math.cos(a - 2.1), yb + 22 * math.sin(a - 2.1))], WARM, 1, 0)
    tag(cx, "Гълфстрийм", 108, 600, A(T, t, "b3", "гълфстрийм"), WARM, 25)
TH = [(-2.0, 51.68), (-1.6, 51.7), (-1.25, 51.75), (-1.1, 51.55), (-0.9, 51.48), (-0.6, 51.5), (-0.3, 51.42), (-0.1, 51.5), (0.2, 51.48), (0.55, 51.47)]
def thames(cx, f):
    if f <= 0: return
    p = [P(*q) for q in TH]; n = f * (len(p) - 1); i = int(n); out = p[:i + 1]
    if i < len(p) - 1: out.append((lerp(p[i][0], p[i + 1][0], n - i), lerp(p[i][1], p[i + 1][1], n - i)))
    L(cx, out, BLUE, 1, 5)
def scene_nature(cx, t, T):
    bg(cx, "Природа")
    ukmap(cx, MW); rain_map(cx, t, T)
    put(cx, 818, 345, A(T, t, "b3", "меки"), thermo, 0.62, WARM, sc=1.25); tag(cx, "мека зима", 838, 400, A(T, t, "b3", "меки", dt=0.2), WARM, 23)
    put(cx, 988, 188, A(T, t, "b3", "валежите"), cloud, go(t, W(T, "b3", "валежите") + 0.4, 1.0), sc=1.05); tag(cx, "чести валежи", 1000, 400, A(T, t, "b3", "чести"), BLUE, 23)
    put(cx, 1140, 408, A(T, t, "b3", "британците"), gent, False, sc=0.80)
    ku = A(T, t, "b3", "чадър", dt=-0.2)
    if ku > 0: put(cx, 1140 + 66 * .68, 408 - 200 * .68, ku, umbrella, 74, sc=1.0)
    kr = A(T, t, "b4", "релефът")
    ks = go(t, W(T, "b4", "нисък"), 0.8); kn = go(t, W(T, "b4", "север"), 0.9); kb = A(T, t, "b4", "бен")
    if kr > 0:
        cx.save(); cx.translate(770, 436); relief(cx, kr, 470, 258, ks, kn, kb); cx.restore()
        tag(cx, "юг", 806, 684, ks, INK, 22); tag(cx, "север", 1196, 684, kn, INK, 22); tag(cx, "Бен Невис", 1050, 474, kb, RED, 26)
    for i, (lo, la) in enumerate(((-5.3, 57.7), (-4.6, 57.95), (-4.2, 57.0), (-3.4, 56.95), (-4.5, 56.45), (-5.0, 57.25))):
        x, y = P(lo, la); put(cx, x, y + 10, A(T, t, "b4", "планини", dt=0.12 * i), peak, 0.85)
    pin(cx, -5.0, 56.8, "Бен Невис", kb, 20, "l")
    thames(cx, go(t, W(T, "b4", "река"), 1.4)); x, y = P(-1.7, 51.3); tag(cx, "Темза", x - 26, y + 18, A(T, t, "b4", "темза"), BLUE, 21)
    pin(cx, -0.12, 51.5, "Лондон", A(T, t, "b4", "лондон"), 23)

# ---------- 3. Хора и власт ----------
CITY = [(-0.12, 51.5, 17), (-2.24, 53.48, 8), (-1.9, 52.48, 8), (-1.55, 53.8, 5), (-4.25, 55.86, 5), (-3.2, 51.5, 3)]
_r = random.Random(5); FOLK = []
while len(FOLK) < 46:
    lo, la = -6 + 7.5 * _r.random(), 50.4 + 8 * _r.random()
    if B._inl.contains(Point(lo, la)) and all(math.hypot(P(lo, la)[0] - q[0], P(lo, la)[1] - q[1]) > 17 for q in FOLK): FOLK.append(P(lo, la))
_slots = []
for lo, la, n in CITY:
    x, y = P(lo, la)
    for i in range(n): a = i * 2.4; rr = 8.5 * math.sqrt(i); _slots.append((x + rr * math.cos(a) * 1.15, y + rr * math.sin(a)))
FCOL = [(0.20, 0.55, 0.62), (0.85, 0.40, 0.25), (0.45, 0.35, 0.65), (0.25, 0.50, 0.32), (0.75, 0.25, 0.38)]
_free = list(_slots); PAIR = []
for p in FOLK: q = min(_free, key=lambda s: math.hypot(p[0] - s[0], p[1] - s[1])); _free.remove(q); PAIR.append((p, q))
def scene_people(cx, t, T):
    bg(cx, "Хора и власт"); ukmap(cx, 620)
    t0 = W(T, "c1", "населението"); m = go(t, W(T, "c1", "повечето"), 1.8)
    for i, (p, q) in sorted(enumerate(PAIR), key=lambda z: z[1][1][1]):
        kk = ap(t, t0 + 0.03 * i, 0.3)
        if kk > 0: sw.person_icon(cx, lerp(p[0], q[0], m), lerp(p[1], q[1], m) + 8, 25, kk, FCOL[i % 5])
    kn = A(T, t, "c1", "седемдесет")
    if kn > 0: cx.save(); cx.translate(120, 180); s = pop(kn); cx.scale(s, s); tag(cx, "≈ 70 млн.", 0, 0, kn, INK, 40); cx.restore()
    pin(cx, -0.12, 51.5, "Лондон", A(T, t, "c1", "лондон"), 23)
    kl = A(T, t, "c1", "лондон")
    if kl > 0:
        panel(cx, 650, 124, 600, 236, kl, (0.86, 0.93, 0.99), 1); g = go(t, W(T, "c1", "лондон"), 1.6)
        cx.save(); cx.new_path(); rrect(cx, 650, 124, 600, 236, 18); cx.clip()
        put(cx, 1095, 336, 1, city, g, sc=0.92); cx.translate(0, (1 - min(1, g * 1.5)) * 220)
        put(cx, 860, 336, 1, westminster, 6, 210, sc=0.8); put(cx, 745, 336, 1, clocktower, sc=0.47)
        cx.restore(); R(cx, 650, 334, 600, 26, (0.42, 0.62, 0.78), kl, 0, 12)
        tag(cx, "Лондон", 950, 164, kl, INK, 28)
    # крал → парламент → правителство
    k1, k2, k3 = A(T, t, "c2", "кралят"), A(T, t, "c2", "парламентът", dt=-0.3), A(T, t, "c2", "правителство")
    kz = A(T, t, "c2", "законите")
    for x, k, c in ((650, k1, (0.98, 0.90, 0.72)), (856, k2, (0.86, 0.93, 0.88)), (1062, k3, (0.90, 0.88, 0.97))): panel(cx, x, 378, 192, 316, k if x != 856 else max(k2, kz), c, 1)
    if k1 > 0: cx.save(); cx.new_path(); cx.rectangle(650, 378, 192, 262); cx.clip(); sw.king(cx, 746, 612, 0.82, k1); cx.restore()
    tag(cx, "крал", 746, 676, k1, INK, 24)
    put(cx, 952, 630, k2, westminster, 5, 176, sc=0.95)
    put(cx, 952, 452, kz, scroll, ap(t, W(T, "c2", "приема") + 0.2, 0.4), sc=1.05)
    tag(cx, "парламент", 952, 676, k2, INK, 24)
    put(cx, 1158, 610, k3, cabinet, sc=0.78); tag(cx, "правителство", 1158, 676, k3, INK, 22)
    tag(cx, "парламентарна монархия", 220, 690, A(T, t, "c2", "парламентарна"), VIOLET, 27)

# ---------- 4. Индустриалната революция: горе — новите машини, отдолу — четирите причини като основи ----------
GY = 440
CX, CY, CW_, CH_ = [18 + 313 * i for i in range(4)], 466, 305, 244
def clipcard(cx, i, k, col):
    cx.new_path(); rrect(cx, CX[i], CY, CW_, CH_, 18); cx.set_source_rgba(*col, k); cx.fill_preserve(); cx.save(); cx.clip()
def edge(cx, i, k): cx.restore(); cx.new_path(); rrect(cx, CX[i], CY, CW_, CH_, 18); cx.set_source_rgba(*INK, k); cx.set_line_width(3); cx.stroke()
def scene_ir(cx, t, T):
    bg(cx, "Индустриалната революция")
    cx.save(); cx.new_path(); cx.rectangle(0, 106, 1280, 614); cx.clip(); cx.set_source_rgb(0.88, 0.94, 0.98); cx.paint(); cx.restore()
    R(cx, -5, GY, 1290, 300, SOIL, 1, 0)
    rs = random.Random(8)
    for i in range(40): x = rs.random() * 1270; y = GY + 34 + rs.random() * 230; circ(cx, x, y, 4 + i % 4, mix(SOIL, INK, 0.16), 1)
    R(cx, -5, GY - 2, 1290, 18, GRASS, 1, 2)
    kx = A(T, t, "d1", "осемнадесети")
    if kx > 0: cx.save(); cx.translate(225, 164); s = pop(kx); cx.scale(s, s); text(cx, "XVIII век", 0, 0, 52, VIOLET, kx, "c"); cx.restore()
    put(cx, 105, GY, A(T, t, "d1", "ръчният"), handloom, sc=1.05); tag(cx, "ръчно", 120, 215, A(T, t, "d1", "ръчният"), INK, 23)
    k = A(T, t, "d1", "машините")
    if k > 0:
        put(cx, 330, GY, k, powerloom, sc=1.1); arrow(cx, 182, 207, 270, 207, k, ACCENT, 5); tag(cx, "машина", 340, 215, k, INK, 23)
    tf = W(T, "d1", "големи"); put(cx, 590, GY, ap(t, tf), factory, go(t, tf + 0.5, 1.4), sc=0.84)
    g0 = CY + 200                                                             # „земята“ в картините
    # 1. наука — Нютон и ябълката
    k = A(T, t, "d2", "учени")
    if k > 0:
        clipcard(cx, 0, k, (0.86, 0.94, 0.99)); R(cx, CX[0], g0, CW_, 60, GRASS, k, 2)
        put(cx, CX[0] + 158, g0 + 4, k, newton, go(t, W(T, "d2", "обясняват"), 0.8)); edge(cx, 0, k)
        tag(cx, "Нютон", CX[0] + 152, CY + 232, A(T, t, "d2", "нютон"), INK, 23)
    # 2. изобретения — Уат и парната машина
    k = A(T, t, "d2", "джеймс", dt=-0.5)
    if k > 0:
        clipcard(cx, 1, k, (0.98, 0.93, 0.82)); R(cx, CX[1], g0, CW_, 60, (0.80, 0.68, 0.52), k, 2)
        put(cx, CX[1] + 52, g0 + 6, A(T, t, "d2", "джеймс", dt=-0.2), watt); te = W(T, "d2", "парната")
        put(cx, CX[1] + 208, g0 + 4, ap(t, te - 0.4), engine, 0.9 + 4 * TAU / 3 * go(t, te + 0.4, 2.6), ap(t, te), sc=0.58); edge(cx, 1, k)
        tag(cx, "Уат", CX[1] + 152, CY + 232, A(T, t, "d2", "уат"), INK, 23)
    # 3. пари — търговия и колонии
    tt = W(T, "d2", "търговията"); k = ap(t, tt - 0.3); tp = W(T, "d2", " пари "); tn = W(T, "d2", "нови")
    if k > 0:
        clipcard(cx, 2, k, (0.90, 0.95, 1.0)); R(cx, CX[2] - 5, g0 - 22, CW_ + 10, 80, (0.36, 0.62, 0.88), k, 2)
        put(cx, lerp(CX[2] + 400, CX[2] + 212, go(t, tt - 0.2, 1.3)), g0 - 12, 1, sailship, sc=1.08)
        R(cx, CX[2] - 5, g0 - 34, 126, 100, STONED, k, 2.5)
        put(cx, CX[2] + 60, g0 - 104 + 70, A(T, t, "d2", "колониите"), goods, sc=0.95)
        put(cx, CX[2] + 62, g0 - 112 + 88 + 26, ap(t, tp), coins, go(t, tp, 0.9), sc=1.0); edge(cx, 2, k)
        tag(cx, "пари", CX[2] + 152, CY + 232, ap(t, tp), INK, 23)
        for i in range(3):
            f = go(t, tn - 0.5 + 0.12 * i, 0.8)
            if 0 < f < 1: put(cx, lerp(CX[2] + 62, 800, f), lerp(g0 - 20, GY - 60, f) - 40 * math.sin(math.pi * f), 1, coin)
        put(cx, 795, GY, ap(t, tn + 0.35), factory, go(t, tn + 0.6, 1.0), sc=0.46)
    # 4. ресурси — въглища и руда една до друга
    tc, to = W(T, "d2", "въглищата"), W(T, "d2", "желязната"); k = ap(t, tc - 0.3)
    if k > 0:
        clipcard(cx, 3, k, mix(SOIL, (1, 1, 1), 0.28)); R(cx, CX[3] - 5, CY - 5, CW_ + 10, 20, GRASS, k, 2)
        seam(cx, CX[3] + 12, CY + 108, 138, 78, COALC, 1, go(t, tc, 0.7), 2); seam(cx, CX[3] + 156, CY + 108, 138, 78, OREC, 1, go(t, to, 0.7), 5)
        put(cx, CX[3] + 81, CY + 88, A(T, t, "d2", "енергия"), lambda c, q: flame(c, q, 0, 0, 1.35)); put(cx, CX[3] + 225, CY + 60, A(T, t, "d2", "суровина"), gear, 27)
        edge(cx, 3, k)
        tag(cx, "въглища", CX[3] + 80, CY + 230, ap(t, tc + 0.2), INK, 21); tag(cx, "руда", CX[3] + 226, CY + 230, ap(t, to + 0.2), OREC, 21)
    # градове и кораби: карта горе вдясно
    kd = A(T, t, "d3", "растат")
    if kd > 0:
        mx, my, mw, mh = 872, 118, 390, 306; ox, oy = mx + 190, my + 152; q = P(-2.3, 52.75); z = 1.12
        mp = lambda lo, la: (ox + z * (P(lo, la)[0] - q[0]), oy + z * (P(lo, la)[1] - q[1]))
        cx.save(); cx.new_path(); rrect(cx, mx, my, mw, mh, 18); cx.clip(); cx.set_source_rgba(*SEAC, kd); cx.paint(); cx.translate(ox, oy); cx.scale(z, z); cx.translate(-q[0], -q[1])
        shape(cx, B.PXO, LANDG, kd, 1.5); shape(cx, B.PXUK, UKC, kd, 1.5); cx.restore()
        cx.new_path(); rrect(cx, mx, my, mw, mh, 18); cx.set_source_rgba(*INK, kd); cx.set_line_width(3); cx.stroke()
        for lo, la, s, w in ((-2.24, 53.48, "Манчестър", "манчестър"), (-1.9, 52.48, "Бирмингам", "бирмингам")):
            x, y = mp(lo, la); kk = A(T, t, "d3", w); put(cx, x, y + 6, kk, factory, sc=0.2); tag(cx, s, x + 92, y + 2, kk, INK, 21)
        ts = W(T, "d3", "корабите"); fs = go(t, ts, 2.4)
        for i, (x0, y0, x1, y1) in enumerate(((*mp(-3.4, 53.55), *mp(-5.0, 53.5)), (*mp(1.85, 52.6), *mp(2.6, 53.35)), (*mp(-3.9, 51.2), *mp(-5.4, 51.0)))):
            kk = ap(t, ts + 0.2 * i)
            if kk > 0: L(cx, [(x0, y0), (lerp(x0, x1, fs), lerp(y0, y1, fs))], BLUE, kk, 3, [7, 6]); put(cx, lerp(x0, x1, fs), lerp(y0, y1, fs), kk, ship, sc=0.46)

# ---------- 5. Днес ----------
def scene_today(cx, t, T):
    bg(cx, "Стопанство днес")
    panel(cx, 24, 116, 1232, 226, 1, (0.90, 0.95, 0.99), 1)
    kf = ap(t, T["e1"][0] - 0.3); gr = go(t, W(T, "e1", "намаляват"), 1.2)
    if kf > 0: put(cx, 140, 306, kf * lerp(1, 0.45, gr), factory, 1 - gr, mix(BRICK, (0.7, 0.7, 0.72), gr), sc=lerp(0.56, 0.5, gr))
    for x, w, lab, fn in ((360, "банки", "банки", bank), (570, "застраховане", "застраховане", insured), (780, "търговия", "търговия", shop)):
        k = A(T, t, "e1", w); put(cx, x, 300, k, fn, sc=1.02); tag(cx, lab, x, 332, k, INK, 22)
    ks = A(T, t, "e2", "лондонското", dt=-0.3)
    put(cx, 1075, 300, ks, city, go(t, W(T, "e2", "лондонското") - 0.2, 1.5), sc=0.83); tag(cx, "Лондонското Сити", 1075, 332, ks, INK, 22)
    k3 = ap(t, T["e3"][0] - 0.2); panel(cx, 24, 354, 1232, 206, k3, (0.93, 0.96, 0.90), 1)
    for x, y, w, lab, fn, s in ((130, 440, "високи", "технологии", chip, 1.0), (350, 446, "самолетостроене", "самолети", jet, 0.95), (570, 510, "лекарства", "лекарства", meds, 1.1)):
        k = A(T, t, "e3", w); put(cx, x, y, k, fn, sc=s); tag(cx, lab, x, 546, k, INK, 22)
    kn = A(T, t, "e3", "дъното")
    if kn > 0:
        cx.save(); cx.new_path(); rrect(cx, 700, 354, 556, 206, 18); cx.clip(); R(cx, 700, 354, 556, 210, (0.86, 0.93, 0.98), kn, 0)
        R(cx, 700, 470, 556, 62, (0.36, 0.60, 0.84), kn, 0); R(cx, 700, 528, 556, 40, SOIL, kn, 0)
        put(cx, 830, 490, kn, rig, sc=0.72); L(cx, [(844, 436), (844, 436 + 116 * go(t, W(T, "e3", "дъното") + 0.3, 0.9))], INK, kn, 5); cx.restore()
        tag(cx, "Северно море", 1000, 512, A(T, t, "e3", "северно"), BLUE, 22)
        put(cx, 990, 424, A(T, t, "e3", "нефт"), oildrop, sc=1.05); tag(cx, "нефт", 1052, 432, A(T, t, "e3", "нефт"), INK, 22)
        kg = A(T, t, "e3", "газ")
        if kg > 0: put(cx, 1132, 450, kg, lambda c, k: flame(c, k, 0, 0, 1.5, (0.20, 0.50, 0.95))); tag(cx, "газ", 1186, 432, kg, INK, 22)
    ky = A(T, t, "e4", "две хиляди"); tb = W(T, "e4", "напуска"); f = go(t, tb, 1.5)
    if ky > 0:
        panel(cx, 24, 572, 1232, 138, ky, (0.95, 0.93, 0.98), 1); text(cx, "2020", 70, 662, 58, INK, ky)
        put(cx, 420, 641, ky, eu, 44); put(cx, lerp(420, 730, f), 641, ky, flag, 74 + 50 * f)
        if f > 0: arrow(cx, 512, 641, 512 + 128 * f, 641, 1, RED, 5)
        kx = A(T, t, "e4", "брегзит")
        if kx > 0: cx.save(); cx.translate(1010, 658); s = pop(kx); cx.scale(s, s); text(cx, "Брегзит", 0, 0, 52, VIOLET, kx, "c"); cx.restore()

# ---------- 6. Спри и помисли ----------
def scene_you(cx, t, T):
    bg(cx, "Спри и помисли"); c0, c1 = T["s1"][1], T["s2"][0]
    m = go(t, c1 - 0.6, 0.8); x, y, s = lerp(520, 640, m), lerp(560, 510, m), lerp(1.24, 0.80, m)
    te = W(T, "s2", "събира")
    for i, (x0, y0, x1, y1) in enumerate(((345, 300, 505, 385), (900, 300, 780, 385), (362, 600, 505, 505), (915, 600, 780, 505))): arrow(cx, x0, y0, x1, y1, go(t, te + 0.25 * i, 0.5), ACCENT, 8)
    put(cx, x, y, ap(t, T["s1"][0] - 0.2), factory, sc=s)
    kq = A(T, t, "s1", "назови") * (1 - ap(t, c1 - 0.6, 0.3))
    if kq > 0:
        cx.save(); cx.translate(900, 410); q = max(0.05, pop(kq)); cx.scale(q, q); text(cx, "?", 0, 0, 240, VIOLET, kq, "c"); cx.restore()
        text(cx, "2 причини", 900, 480, 40, INK, A(T, t, "s1", "две") * kq, "c")
    kc = A(T, t, "s1", "спри") * (1 - ap(t, c1 - 0.6, 0.3))
    if kc > 0:
        countdown(cx, t, c0, c1, kc, 900, 575, 52)
        if t < c0:
            for dx in (-15, 5): R(cx, 900 + dx, 553, 11, 44, VIOLET, kc, 0)
    k = A(T, t, "s2", "науката"); put(cx, 205, 335, k, newton, 1.0, sc=1.05); tag(cx, "наука", 205, 375, k, INK, 26)
    k = A(T, t, "s2", "изобретенията"); put(cx, 1085, 335, k, engine, 0.9 + 4 * go(t, W(T, "s2", "парната"), 1.4), sc=0.84); tag(cx, "изобретения", 1070, 375, k, INK, 26)
    k = A(T, t, "s2", "парите"); put(cx, 105, 640, k, coins, go(t, W(T, "s2", "парите"), 0.8), sc=1.35); tag(cx, "пари", 205, 688, k, INK, 26)
    put(cx, 252, 638, A(T, t, "s2", "търговията"), sailship, sc=1.1)
    k = A(T, t, "s2", "въглищата"); put(cx, 1000, 640, k, pile, COALC, 0.95); tag(cx, "въглища", 1000, 688, k, INK, 26)
    k = A(T, t, "s2", "рудата"); put(cx, 1165, 640, k, pile, OREC, 0.95); tag(cx, "руда", 1165, 688, k, OREC, 26)
    tick(cx, 640, 590, 34, A(T, t, "s2", "едно място"), OK, 13)

# ---------- 7. Край ----------
def scene_end(cx, t, T):
    bg(cx, "Да повторим")
    k4 = [ap(t, W(T, "x1", "четири") + 0.25 * i) for i in range(4)]
    cx.save(); cx.new_path(); rrect(cx, 410, 120, 460, 500, 22); cx.clip(); cx.translate(640, 372); cx.scale(0.86, 0.86); cx.translate(-385, -402)
    cx.set_source_rgb(*SEAC); cx.paint(); ukmap(cx, 760, A(T, t, "x1", "великобритания"), dict(zip(("eng", "sco", "wal", "nir"), k4)), -100); cx.restore()
    for i, (s, lo, la) in enumerate((("Англия", -1.2, 52.5), ("Шотландия", -4.1, 56.75), ("Уелс", -4.0, 52.2), ("С. Ирландия", -8.0, 55.75))):
        x, y = P(lo, la); tag(cx, s, 640 + 0.86 * (x - 385), 372 + 0.86 * (y - 402), k4[i], INK, 20)
    k = A(T, t, "x1", "мек"); put(cx, 180, 390, k, gent, True, sc=0.72); tag(cx, "мек и влажен", 195, 426, k, BLUE, 24)
    k = A(T, t, "x1", "индустриалната"); put(cx, 205, 652, k, engine, 0.9, sc=0.86); tag(cx, "индустриална революция", 190, 696, k, INK, 22)
    k = A(T, t, "x1", "услуги"); put(cx, 1080, 340, k, bank, sc=1.35); tag(cx, "услуги", 1080, 385, k, INK, 26)
    k = A(T, t, "x1", "лондон"); put(cx, 1080, 620, k, city, go(t, W(T, "x1", "лондон"), 1.3), sc=0.95); tag(cx, "Лондон", 1080, 664, k, INK, 26)
    kr = A(T, t, "x1", "твой ред")
    if kr > 0:
        cx.save(); cx.translate(640, 688); s = pop(kr); cx.scale(s, s); text(cx, "Твой ред!", 0, 0, 60, VIOLET, min(1, kr), "c"); cx.restore()

SCENES = [(["a0"], scene_overture), (["m1"], scene_myth), (["b1", "b2"], scene_pos), (["b3", "b4"], scene_nature), (["c1", "c2"], scene_people),
          (["d1", "d2", "d3"], scene_ir), (["e1", "e2", "e3", "e4"], scene_today), (["s1", "s2"], scene_you), (["m2"], scene_reveal), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
