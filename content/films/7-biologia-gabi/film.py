# Филмче „Царство Гъби. Обща характеристика“ (биология 7 кл., Клет/Анубис)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES

SUBJ, TITLE = "Биология и здравно образование · 7. клас", "Царство Гъби"
at, W = make_sync(LINES)
CAP = (0.55, 0.33, 0.18); STEM = (0.95, 0.90, 0.78); SOIL = (0.55, 0.42, 0.30); HYPHA = (0.92, 0.92, 0.88); MOLD = (0.35, 0.55, 0.35)
C_PL, C_AN, C_F = (0.25, 0.60, 0.30), (0.80, 0.40, 0.20), (0.55, 0.35, 0.70)

# ---------- рисунки ----------
def mushroom(cx, x, y, s, k, gills=0.0):
    """манатарка: y = основата на пънчето"""
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*STEM, k); cx.move_to(x - 0.16 * s, y); cx.curve_to(x - 0.22 * s, y - 0.3 * s, x - 0.14 * s, y - 0.5 * s, x - 0.1 * s, y - 0.6 * s)
    cx.line_to(x + 0.1 * s, y - 0.6 * s); cx.curve_to(x + 0.14 * s, y - 0.5 * s, x + 0.22 * s, y - 0.3 * s, x + 0.16 * s, y); cx.close_path(); cx.fill()
    cx.new_path(); cx.set_source_rgba(*CAP, k); cx.move_to(x - 0.42 * s, y - 0.56 * s); cx.curve_to(x - 0.4 * s, y - 0.95 * s, x + 0.4 * s, y - 0.95 * s, x + 0.42 * s, y - 0.56 * s); cx.close_path(); cx.fill()
    if gills > 0:
        cx.set_source_rgba(0.85, 0.80, 0.65, gills * k); cx.set_line_width(2)
        for i in range(9): xx = x - 0.36 * s + i * 0.09 * s; cx.move_to(xx, y - 0.56 * s); cx.line_to(x, y - 0.6 * s); cx.stroke()

def bread(cx, x, y, s, k, mold=0.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.85, 0.62, 0.35, k); rrect(cx, x - 0.5 * s, y - 0.3 * s, s, 0.6 * s, 0.25 * s); cx.fill()
    cx.new_path(); cx.set_source_rgba(0.96, 0.88, 0.70, k); rrect(cx, x - 0.42 * s, y - 0.22 * s, 0.84 * s, 0.46 * s, 0.18 * s); cx.fill()
    if mold > 0:
        rnd = random.Random(2)
        for i in range(16):
            cx.new_path(); cx.set_source_rgba(*mix(MOLD, (0.5, 0.6, 0.5), rnd.random()), mold * k * 0.85)
            cx.arc(x + (rnd.random() - 0.5) * 0.7 * s, y + (rnd.random() - 0.5) * 0.35 * s, (0.03 + 0.05 * rnd.random()) * s, 0, 2 * math.pi); cx.fill()

def yeast(cx, x, y, r, k, bud=0.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.95, 0.88, 0.65, k); cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(0.75, 0.62, 0.35, k); cx.set_line_width(2); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    cx.new_path(); cx.set_source_rgba(0.55, 0.40, 0.65, k); cx.arc(x - 0.2 * r, y, 0.25 * r, 0, 2 * math.pi); cx.fill()
    if bud > 0:
        bx = x + r + 0.45 * r * bud; br = 0.55 * r * bud
        cx.new_path(); cx.set_source_rgba(0.95, 0.88, 0.65, k); cx.arc(bx, y - 0.2 * r, br, 0, 2 * math.pi); cx.fill()
        cx.set_source_rgba(0.75, 0.62, 0.35, k); cx.arc(bx, y - 0.2 * r, br, 0, 2 * math.pi); cx.stroke()

def plant(cx, x, y, s, k):
    if k <= 0: return
    cx.set_source_rgba(0.30, 0.60, 0.30, k); cx.set_line_width(4); cx.move_to(x, y); cx.line_to(x, y - 0.7 * s); cx.stroke()
    for sg in (-1, 1):
        cx.new_path(); cx.save(); cx.translate(x, y - 0.4 * s); cx.rotate(sg * 0.6); cx.scale(0.25 * s, 0.1 * s); cx.arc(sg * 1, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()

def beetle(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.15, 0.25, 0.20, k); cx.save(); cx.translate(x, y); cx.scale(0.3 * s, 0.4 * s); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    cx.new_path(); cx.arc(x, y - 0.45 * s, 0.13 * s, 0, 2 * math.pi); cx.fill()
    cx.set_line_width(2.5)
    for sg in (-1, 1):
        for i in range(3): cx.move_to(x + sg * 0.25 * s, y - 0.15 * s + i * 0.15 * s); cx.line_to(x + sg * 0.48 * s, y - 0.25 * s + i * 0.2 * s); cx.stroke()
    cx.set_source_rgba(1, 1, 1, 0.5 * k); cx.move_to(x, y - 0.35 * s); cx.line_to(x, y + 0.38 * s); cx.stroke()

def drop(cx, x, y, s, k, col=(0.35, 0.60, 0.95)):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.move_to(x, y - 0.5 * s); cx.curve_to(x + 0.4 * s, y, x + 0.35 * s, y + 0.4 * s, x, y + 0.4 * s); cx.curve_to(x - 0.35 * s, y + 0.4 * s, x - 0.4 * s, y, x, y - 0.5 * s); cx.fill()

def sun(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.98, 0.75, 0.15, k); cx.arc(x, y, 0.3 * s, 0, 2 * math.pi); cx.fill()
    cx.set_line_width(4)
    for i in range(8): a = i * math.pi / 4; cx.move_to(x + 0.38 * s * math.cos(a), y + 0.38 * s * math.sin(a)); cx.line_to(x + 0.5 * s * math.cos(a), y + 0.5 * s * math.sin(a)); cx.stroke()

def leaf(cx, x, y, s, k, rot=0.0, col=(0.70, 0.50, 0.20), spots=0.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(rot)
    cx.new_path(); cx.set_source_rgba(*col, k); cx.move_to(-0.5 * s, 0); cx.curve_to(-0.2 * s, -0.35 * s, 0.3 * s, -0.3 * s, 0.5 * s, 0); cx.curve_to(0.3 * s, 0.3 * s, -0.2 * s, 0.35 * s, -0.5 * s, 0); cx.fill()
    if spots > 0:
        for dx, dy in ((-0.15, -0.05), (0.15, 0.06), (0.05, -0.12), (-0.25, 0.08)):
            cx.new_path(); cx.set_source_rgba(0.35, 0.25, 0.10, spots * k); cx.arc(dx * s, dy * s, 0.06 * s, 0, 2 * math.pi); cx.fill()
    cx.restore()

def hypha_tree(cx, x, y, s, k, septa=False, t=0.0, grow=1.0, seed=4, col=HYPHA, lw=6):
    """мицел: разклонени нишки от (x, y)"""
    if k <= 0: return
    rnd = random.Random(seed)
    def br(x0, y0, a, L, d):
        if d > 4 or L < 8: return
        L2 = L * min(1, grow * 1.3 - d * 0.15) if grow < 1 else L
        if L2 <= 0: return
        x1, y1 = x0 + L2 * math.cos(a), y0 + L2 * math.sin(a)
        cx.set_source_rgba(*col, k); cx.set_line_width(max(2, lw - d)); cx.set_line_cap(1); cx.move_to(x0, y0); cx.line_to(x1, y1); cx.stroke()
        if septa:
            cx.set_source_rgba(*INK, 0.6 * k); cx.set_line_width(2)
            for f in (0.35, 0.7):
                px, py = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f; nx, ny = -math.sin(a) * (lw - d + 3) / 2, math.cos(a) * (lw - d + 3) / 2
                cx.move_to(px - nx, py - ny); cx.line_to(px + nx, py + ny); cx.stroke()
        else:
            cx.new_path(); cx.set_source_rgba(0.55, 0.40, 0.65, 0.8 * k); cx.arc(x0 + (x1 - x0) * 0.5, y0 + (y1 - y0) * 0.5, 2.5, 0, 2 * math.pi); cx.fill()
        for j in range(2): br(x1, y1, a + (rnd.random() - 0.5) * 1.4 + (0.5 if j else -0.5), L * (0.6 + 0.2 * rnd.random()), d + 1)
    for i in range(3): br(x, y, -math.pi / 2 + (i - 1) * 1.1 + math.pi, s * 0.35, 0)

def cell(cx, x, y, w, h, k, wall=1.0, glyco=0.0, vac=1.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*CAP, 0.9 * k * wall); rrect(cx, x - w / 2 - 10, y - h / 2 - 10, w + 20, h + 20, 40); cx.fill()
    cx.new_path(); cx.set_source_rgba(0.98, 0.95, 0.86, k); rrect(cx, x - w / 2, y - h / 2, w, h, 32); cx.fill()
    cx.new_path(); cx.set_source_rgba(0.55, 0.40, 0.65, k); cx.arc(x - 0.1 * w, y, 0.13 * h, 0, 2 * math.pi); cx.fill()
    for dx, dy, r in ((0.22, -0.15, 0.13), (0.28, 0.18, 0.09)):
        cx.new_path(); cx.set_source_rgba(0.70, 0.85, 0.95, k * vac); cx.arc(x + dx * w, y + dy * h, r * h, 0, 2 * math.pi); cx.fill()
    if glyco > 0:
        rnd = random.Random(5)
        for i in range(14):
            cx.new_path(); cx.set_source_rgba(0.85, 0.55, 0.25, glyco * k); cx.arc(x + (rnd.random() - 0.5) * 0.7 * w, y + (rnd.random() - 0.5) * 0.65 * h, 5, 0, 2 * math.pi); cx.fill()

def spores(cx, x, y, k, t, n=14, spread=180):
    if k <= 0: return
    rnd = random.Random(9)
    for i in range(n):
        f = ((t * 0.25 + rnd.random()) % 1)
        xx = x + (rnd.random() - 0.5) * 60 + f * spread * (rnd.random() - 0.2); yy = y + f * 120 * (rnd.random() - 0.6)
        cx.new_path(); cx.set_source_rgba(0.45, 0.30, 0.15, k * (1 - f)); cx.arc(xx, yy, 3.5, 0, 2 * math.pi); cx.fill()

def lbl(cx, s, x, y, k, col=INK, size=22): ctext(cx, s, x, y, size, col, k)


def tube(cx, x0, y, L, h, k, septa=False, nuclei=6, t=0.0):
    """уедрена хифа: тръбичка с цитоплазма, ядра и (по желание) напречни стени"""
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.80, 0.68, 0.45, k); rrect(cx, x0 - 8, y - h / 2 - 8, L + 16, h + 16, h / 2 + 8); cx.fill()
    cx.new_path(); cx.set_source_rgba(0.97, 0.94, 0.84, k); rrect(cx, x0, y - h / 2, L, h, h / 2); cx.fill()
    for i in range(nuclei):
        xx = x0 + (i + 0.5) * L / nuclei + 6 * math.sin(t + i); cx.new_path(); cx.set_source_rgba(0.55, 0.40, 0.65, k); cx.arc(xx, y + 6 * math.cos(i * 1.7), h * 0.17, 0, 2 * math.pi); cx.fill()
    if septa:
        for i in range(1, nuclei):
            xx = x0 + i * L / nuclei; cx.set_source_rgba(0.80, 0.68, 0.45, k); cx.rectangle(xx - 4, y - h / 2, 8, h); cx.fill()

def zoom(cx, t, T):
    k = ap(t, T["d1b"][0])
    if t < T["d2"][0] - 0.2:
        ctext(cx, "една хифа под микроскопа", 640, 180, 32, C_F, k)
        cx.new_path(); cx.set_source_rgba(*C_F, 0.5 * k); cx.set_line_width(4); cx.arc(640, 420, 210, 0, 2 * math.pi); cx.stroke()
        cx.save(); cx.new_path(); cx.arc(640, 420, 206, 0, 2 * math.pi); cx.clip()
        cx.set_source_rgba(1, 1, 1, k); cx.paint(); tube(cx, 380, 420, 520, 110, k, False, 5, t); cx.restore()
        lbl(cx, "тънка тръбичка", 640, 670, ap(t, W(T, "d1b", "тръбичка")), INK, 26)
        kc = ap(t, W(T, "d1b", "цитоплазма")); text(cx, "цитоплазма", 900, 300, 24, (0.60, 0.50, 0.25), kc); arrow(cx, 895, 310, 800, 380, kc, INK, 3)
        kn = ap(t, W(T, "d1b", "ядра")); text(cx, "ядра", 300, 300, 24, (0.45, 0.30, 0.55), kn); arrow(cx, 340, 310, 440, 405, kn, INK, 3)
        return
    k1 = ap(t, T["d2"][0]); k2 = ap(t, W(T, "d2", "при други"))
    card(cx, 100, 170, 1080, 230, BAD, k1, 0.04); card(cx, 100, 430, 1080, 230, OK, k2, 0.04)
    tube(cx, 180, 280, 920, 90, k1, False, 8, t)
    text(cx, "без напречни стени — ядрата са в една обща клетка", 640, 375, 24, BAD, ap(t, W(T, "d2", "обща")), "c")
    tube(cx, 180, 540, 920, 90, k2, True, 8, t)
    text(cx, "с напречни стени — клетки една след друга", 640, 635, 24, OK, ap(t, W(T, "d2", "наредени")), "c")

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    k1 = ap(t, W(T, "a0", "манатарката")); k2 = ap(t, W(T, "a0", "плесента")); k3 = ap(t, W(T, "a0", "маята"))
    mushroom(cx, 280, 380, 230, k1); lbl(cx, "манатарка", 280, 420, k1)
    bread(cx, 640, 300, 220, k2, k2); lbl(cx, "плесен", 640, 420, k2)
    for i, (dx, dy) in enumerate(((0, 0), (40, 25), (-35, 30), (10, -40))): yeast(cx, 1000 + dx, 300 + dy, 22, k3, 0.6 if i == 0 else 0)
    lbl(cx, "мая", 1000, 420, k3)
    kg = ap(t, W(T, "a0", "всички са гъби"))
    ctext(cx, "Всички са гъби!", 640, 500, 40, C_F, kg)
    kp = ap(t, W(T, "a0", "растения"))
    if kp > 0:
        w = text_w(cx, "растения?", 30); text(cx, "растения?", 640, 555, 30, MUTED, kp, "c")
        sk = ap(t, W(T, "a0", "защо не са"), 0.5)
        if sk > 0: cx.set_source_rgba(*BAD, kp); cx.set_line_width(4); cx.move_to(640 - w / 2 - 6, 545); cx.line_to(640 - w / 2 - 6 + (w + 12) * sk, 545); cx.stroke()
    topics(cx, t, ["устройство", "хранене", "размножаване"], 640, [ap(t, W(T, "a0", "устроени")), ap(t, W(T, "a0", "хранят")), ap(t, W(T, "a0", "размножават"))], INK, 28)

def scene_kingdom(cx, t, T):
    header(cx, SUBJ, TITLE, "Отделно царство")
    if t < T["b2"][0] - 0.2:
        ctext(cx, "над 100 000 вида", 640, 180, 36, C_F, ap(t, W(T, "b1", "сто")))
        ctext(cx, "отделно царство", 640, 230, 30, INK, ap(t, W(T, "b1", "царство")))
        kp = ap(t, W(T, "b1", "едно място"))
        card(cx, 120, 280, 480, 330, C_PL, kp, 0.05); plant(cx, 280, 520, 140, kp); mushroom(cx, 440, 520, 150, kp)
        lbl(cx, "растат на едно място — като растенията", 360, 580, kp, C_PL, 22)
        kh = ap(t, W(T, "b1", "хлорофил"))
        card(cx, 680, 280, 480, 330, C_AN, kh, 0.05)
        if kh > 0:
            cx.new_path(); cx.set_source_rgba(0.30, 0.65, 0.30, kh); cx.arc(920, 400, 50, 0, 2 * math.pi); cx.fill()
            cx.set_source_rgba(*BAD, kh); cx.set_line_width(7); cx.move_to(870, 350); cx.line_to(970, 450); cx.stroke()
        lbl(cx, "без хлорофил", 920, 500, kh, C_AN, 26)
        lbl(cx, "несамостойно хранене", 920, 560, ap(t, W(T, "b1", "несамостойно")), C_AN, 24)
        return
    ctext(cx, "Какво им трябва?", 640, 180, 34, INK, ap(t, T["b2"][0]))
    for i, (fn, s, w) in enumerate(((drop, "влага", "влага"), (sun, "топлина", "топлина"), (leaf, "хранителни вещества", "хранителни"))):
        kk = ap(t, W(T, "b2", w)); card(cx, 130 + i * 360, 230, 300, 240, C_F, kk, 0.05); fn(cx, 280 + i * 360, 330, 120, kk); lbl(cx, s, 280 + i * 360, 440, kk, INK, 24)
    kr = ap(t, W(T, "b2", "дъжд"))
    for i in range(5): mushroom(cx, 420 + i * 110, 650, 80 * ap(t, W(T, "b2", "изникват") + 0.15 * i), kr)
    if kr > 0:
        for i in range(18): x = 380 + (i * 37) % 560; y = 520 + ((t * 300 + i * 53) % 90); cx.set_source_rgba(0.35, 0.60, 0.95, 0.6 * kr); cx.set_line_width(2); cx.move_to(x, y); cx.line_to(x - 4, y + 12); cx.stroke()

def scene_cell(cx, t, T):
    header(cx, SUBJ, TITLE, "Гъбната клетка")
    k = ap(t, T["c1"][0])
    gl = ap(t, W(T, "c2", "гликоген"))
    cell(cx, 380, 400, 420, 260, k, 1, gl)
    lbl(cx, "ядро", 340, 300, ap(t, W(T, "c1", "ядро")), (0.45, 0.30, 0.55))
    lbl(cx, "вакуоли", 520, 300, ap(t, W(T, "c1", "вакуоли")), (0.30, 0.50, 0.70))
    kw = ap(t, W(T, "c1", "клетъчна стена"))
    if kw > 0: arrow(cx, 640, 520, 580, 500, kw, INK, 3); text(cx, "клетъчна стена", 650, 530, 24, CAP, kw)
    kc = ap(t, W(T, "c1", "целулоза"))
    if kc > 0:
        text(cx, "не от целулоза", 820, 220, 26, MUTED, kc)
        kh = ap(t, W(T, "c1", "а от хитин")); text(cx, "а от хитин", 820, 260, 34, C_AN, kh)
        kb = ap(t, W(T, "c1", "бръмбарите")); beetle(cx, 1000, 380, 150, kb); lbl(cx, "хитин и в черупката на бръмбара", 1000, 480, kb, INK, 20)
    if gl > 0:
        cx.new_path(); cx.set_source_rgba(*PAPER, gl); cx.rectangle(780, 190, 480, 330); cx.fill()
        text(cx, "запас: не нишесте,", 820, 260, 26, MUTED, gl); text(cx, "а гликоген", 820, 300, 34, C_AN, gl)
        text(cx, "като при животните", 820, 340, 24, C_AN, ap(t, W(T, "c2", "животните")))
        ks = ap(t, W(T, "c2", "сближават"))
        if ks > 0:
            card(cx, 800, 400, 420, 150, C_AN, ks, 0.07); text(cx, "хитин + гликоген", 1010, 455, 28, INK, ks, "c"); text(cx, "→ близо до животните", 1010, 505, 26, C_AN, ks, "c")

def scene_myc(cx, t, T):
    header(cx, SUBJ, TITLE, "Тялото: мицел")
    if T["d1b"][0] - 0.2 <= t < T["d3"][0] - 0.2:
        zoom(cx, t, T); return
    if t < T["d1b"][0] - 0.2:
        km = ap(t, W(T, "d1", "мицел"))
        ctext(cx, "мицел = тялото на гъбата", 640, 175, 32, C_F, km)
        k1 = ap(t, W(T, "d1", "едноклетъчен")); k2 = ap(t, W(T, "d1", "многоклетъчен"))
        card(cx, 100, 210, 510, 420, C_F, k1, 0.04); card(cx, 670, 210, 510, 420, C_F, k2, 0.04)
        cx.save(); cx.rectangle(100, 210, 510, 420); cx.clip(); hypha_tree(cx, 355, 330, 330, k1, False, t, 1, 4, (0.85, 0.80, 0.70), 9); cx.restore()
        cx.save(); cx.rectangle(670, 210, 510, 420); cx.clip(); hypha_tree(cx, 925, 330, 330, k2, True, t, 1, 6, (0.85, 0.80, 0.70), 9); cx.restore()
        lbl(cx, "едноклетъчен", 355, 600, k1, INK, 26); lbl(cx, "многоклетъчен", 925, 600, k2, INK, 26)
        lbl(cx, "хифи — тънки преплетени нишки", 925, 250, ap(t, W(T, "d1", "хифи")), C_F, 22)
        return
    # d3: плодно тяло и мицел в почвата
    k = ap(t, T["d3"][0])
    cx.new_path(); cx.set_source_rgba(*SOIL, 0.85 * k); cx.rectangle(0, 430, 1280, 290); cx.fill()
    cx.new_path(); cx.set_source_rgba(0.35, 0.60, 0.30, k); cx.rectangle(0, 420, 1280, 14); cx.fill()
    km = ap(t, W(T, "d3", "мицелът"), 1.5)
    hypha_tree(cx, 640, 440, 900, km, False, t, km, 11, HYPHA, 5)
    mushroom(cx, 640, 435, 300, ap(t, W(T, "d3", "шапката")))
    kp = ap(t, W(T, "d3", "плодното"))
    if kp > 0: arrow(cx, 900, 250, 740, 280, kp, INK, 3); text(cx, "плодно тяло", 910, 255, 28, CAP, kp)
    if km > 0: text(cx, "мицел — по-голямата част", 860, 640, 28, WHITE, km)

def scene_food(cx, t, T):
    header(cx, SUBJ, TITLE, "Хранене")
    if t < T["e2"][0] - 0.2:
        k = ap(t, T["e1"][0])
        cx.save(); cx.rectangle(0, 110, 1280, 500); cx.clip(); hypha_tree(cx, 640, 330, 460, k, True, t, 1, 6, (0.85, 0.80, 0.70), 8); cx.restore()
        ka = ap(t, W(T, "e1", "цялата"))
        if ka > 0:
            rnd = random.Random(1)
            for i in range(16):
                a = rnd.random() * 2 * math.pi; r0 = 300; r1 = 170
                f = (t * 0.6 + rnd.random()) % 1
                x = 640 + math.cos(a) * lerp(r0, r1, f) * 1.2; y = 400 + math.sin(a) * lerp(r0, r1, f) * 0.6
                cx.new_path(); cx.set_source_rgba(*OK, ka * (1 - f)); cx.arc(x, y, 6, 0, 2 * math.pi); cx.fill()
        card(cx, 140, 615, 1000, 70, OK, ka, 0.10); ctext(cx, "поемат храната с цялата повърхност на мицела", 640, 660, 28, OK, ka)
        return
    ks = ap(t, T["e2"][0]); kp = ap(t, T["e3"][0])
    card(cx, 100, 160, 520, 480, (0.55, 0.45, 0.25), ks, 0.05); ctext(cx, "сапрофитно", 360, 205, 32, (0.55, 0.40, 0.15), ks)
    lbl(cx, "от мъртви организми и храни", 360, 240, ks, MUTED, 20)
    bread(cx, 250, 360, 170, ap(t, W(T, "e2", "хляба")), ap(t, W(T, "e2", "хляба"), 1.5))
    kl = ap(t, W(T, "e2", "листа"))
    for i in range(3): leaf(cx, 410 + i * 50, 480 + (i % 2) * 20, 90, kl * (1 - 0.5 * ap(t, W(T, "e2", "разграждат"), 2.0)), 0.3 * i)
    lbl(cx, "плесен на хляба", 250, 450, ap(t, W(T, "e2", "хляба")), INK, 20); lbl(cx, "разграждат листа и пънове", 450, 590, kl, INK, 20)
    card(cx, 660, 160, 520, 480, BAD, kp, 0.05); ctext(cx, "паразитно", 920, 205, 32, BAD, kp)
    lbl(cx, "от живи организми", 920, 240, kp, MUTED, 20)
    kk = ap(t, W(T, "e3", "разболяват"))
    leaf(cx, 840, 380, 160, kp, -0.3, (0.30, 0.60, 0.30), kk); plant(cx, 1040, 470, 180, kp)
    if kk > 0:
        for dx, dy in ((-10, -100), (20, -60)): cx.new_path(); cx.set_source_rgba(0.35, 0.25, 0.10, kk); cx.arc(1040 + dx, 470 + dy, 8, 0, 2 * math.pi); cx.fill()
    lbl(cx, "разболяват растения, животни и хора", 920, 590, kk, INK, 20)

def scene_repro(cx, t, T):
    header(cx, SUBJ, TITLE, "Размножаване")
    if t < T["f2"][0] - 0.2:
        ctext(cx, "безполово", 640, 175, 32, C_F, ap(t, W(T, "f1", "безполово")))
        ky = ap(t, W(T, "f1", "маята")); bud = ap(t, W(T, "f1", "израства"), 2.0); off = ap(t, W(T, "f1", "отделя"), 1.0)
        card(cx, 120, 220, 480, 380, C_F, ky, 0.04)
        yeast(cx, 300, 400, 60, ky, bud * (1 - off))
        if off > 0: yeast(cx, lerp(300 + 87, 470, off), lerp(388, 360, off), 33 * (1 + 0.3 * off), ky)
        lbl(cx, "пъпкуване (мая)", 360, 560, ky, INK, 24)
        kp = ap(t, W(T, "f1", "части"))
        card(cx, 680, 220, 480, 380, C_F, kp, 0.04)
        hypha_tree(cx, 830, 400, 230, kp, True, t, 1, 6, (0.85, 0.80, 0.70), 7)
        sp = ap(t, W(T, "f1", "части"), 1.5)
        cx.save(); cx.translate(160 * sp, 0); hypha_tree(cx, 960, 380, 120, kp * sp, True, t, 1, 13, (0.85, 0.80, 0.70), 6); cx.restore()
        lbl(cx, "части от мицела", 920, 560, kp, INK, 24)
        return
    ks = ap(t, W(T, "f2", "спори"))
    mushroom(cx, 400, 600, 420, ap(t, T["f2"][0]), ap(t, W(T, "f2", "под шапката")))
    spores(cx, 400, 380, ap(t, W(T, "f2", "под шапката")), t, 22, 300)
    ctext(cx, "спори", 400, 180, 34, CAP, ks)
    lbl(cx, "образуват се под шапката", 400, 650, ap(t, W(T, "f2", "под шапката")), INK, 22)
    kpo = ap(t, W(T, "f2", "полово"))
    if kpo > 0:
        card(cx, 760, 260, 420, 300, C_AN, kpo, 0.05); ctext(cx, "полово", 970, 310, 30, C_AN, kpo)
        m = ap(t, W(T, "f2", "сливане"), 1.5)
        for sg in (-1, 1):
            cx.new_path(); cx.set_source_rgba(0.95, 0.88, 0.65, kpo); cx.arc(970 + sg * 70 * (1 - m), 420, 34, 0, 2 * math.pi); cx.fill()
            cx.set_source_rgba(0.75, 0.62, 0.35, kpo); cx.set_line_width(2); cx.arc(970 + sg * 70 * (1 - m), 420, 34, 0, 2 * math.pi); cx.stroke()
        lbl(cx, "полови клетки / сливане", 970, 520, kpo, INK, 22)

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2); kw = ap(t, T["i2"][0])
    text(cx, "Някой е написал:", 140, 180, 26, MUTED, k)
    eq(cx, [("„Гъбите са растения без цвят.“", {"strike": ap(t, at(T, "i2", 0.02))})], 640, 270, 42, t)
    ctext(cx, "Грешно!", 640, 360, 56, BAD, kw)
    for i, (s, w) in enumerate((("нямат хлорофил", "хлорофил"), ("стената е от хитин", "хитин"), ("запасът е гликоген", "гликоген"))):
        kk = ap(t, W(T, "i2", w)); check(cx, 430, 425 + i * 55, 16, kk); text(cx, s, 460, 435 + i * 55, 30, INK, kk)
    ctext(cx, "Гъбите са отделно царство.", 640, 650, 34, C_F, ap(t, W(T, "i2", "отделно")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и разпредели")
    sort_scene(cx, t, T, at, W, [(C_PL, "общо с растенията"), (C_AN, "общо с животните")],
               [(None, "растат на едно място", "растат", 0, "растат"), (None, "хитин в стената", "стената", 1, "хитинът"),
                (None, "гликоген като запас", "запас", 1, "гликогенът"), (None, "без собствена храна", "храна", 1, "несамостойното")], y0=290)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Царство", "отделно — не са растения", C_F, "царство"), ("Тяло", "мицел от хифи", (0.55, 0.40, 0.15), "мицел"),
                          ("Клетка", "стена от хитин, запас гликоген", C_AN, "стената"), ("Хранене", "сапрофитно и паразитно", OK, "хранят"), ("Размножаване", "главно със спори", CAP, "спори")])

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_kingdom), (["c1", "c2"], scene_cell), (["d1", "d1b", "d2", "d3"], scene_myc), (["e1", "e2", "e3"], scene_food),
          (["f1", "f2"], scene_repro), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
