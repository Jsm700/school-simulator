# Филмче „Задачи от работа“ (математика 7 кл., Клет, урок 53)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES

SUBJ, TITLE = "Математика · 7. клас", "Задачи от работа"
at, W = make_sync(LINES, os.path.join(HERE, "audio"), ["x1"])
IV, PE = BLUE, ACCENT   # Иван, Петър
def A(toks, k): return [(s, dict(o, a=k * o.get("a", 1))) for s, o in toks]

def prob_box(cx, s, k, y=118, h=80, size=23):
    if k <= 0: return
    cx.set_source_rgba(1, 1, 1, k); rrect(cx, 80, y, 1120, h, 16); cx.fill()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(2); rrect(cx, 80, y, 1120, h, 16); cx.stroke()
    for i, ln in enumerate(wrap(cx, s, 1070, size)): text(cx, ln, 105, y + 32 + i * (size + 8), size, INK, k, bold=False)

def table(cx, t, X0, Y0, cw, rh, head_, rows, k):
    if k <= 0: return
    cx.set_source_rgba(*LINE, k); cx.set_line_width(2); n = len(rows) + 1
    for r in range(n + 1): cx.move_to(X0, Y0 + r * rh); cx.line_to(X0 + sum(cw), Y0 + r * rh)
    for c in range(len(cw) + 1): xx = X0 + sum(cw[:c]); cx.move_to(xx, Y0); cx.line_to(xx, Y0 + n * rh)
    cx.stroke()
    for c, h in enumerate(head_): text(cx, h, X0 + sum(cw[:c]) + cw[c] / 2, Y0 + rh * 0.66, 24, MUTED, k, "c")
    for r, row in enumerate(rows):
        for c, (toks, kk) in enumerate(row):
            if kk > 0: eq(cx, A(toks, kk), X0 + sum(cw[:c]) + cw[c] / 2, Y0 + (r + 1) * rh + rh * 0.68, 28, t, gap=4)

def person(cx, x, y, col, k, brush=0.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.arc(x, y - 70, 20, 0, 2 * math.pi); cx.fill()
    rrect(cx, x - 22, y - 46, 44, 70, 14); cx.fill()
    cx.set_line_width(8); cx.set_line_cap(1); cx.move_to(x - 12, y + 20); cx.line_to(x - 16, y + 60); cx.move_to(x + 12, y + 20); cx.line_to(x + 16, y + 60); cx.stroke()
    a = -0.6 + 0.5 * math.sin(brush * 6)
    hx, hy = x + 22 + 40 * math.cos(a), y - 30 + 40 * math.sin(a)
    cx.move_to(x + 18, y - 30); cx.line_to(hx, hy); cx.stroke()
    cx.set_source_rgba(0.55, 0.35, 0.2, k); cx.set_line_width(6); cx.move_to(hx, hy); cx.line_to(hx + 14, hy - 22); cx.stroke()

def fence(cx, x0, x1, y, k, painted=0.0):
    if k <= 0: return
    n = int((x1 - x0) / 46)
    for i in range(n):
        x = x0 + i * 46; f = 1 if (i + 0.5) / n < painted else 0
        col = mix((0.86, 0.80, 0.70), (0.30, 0.62, 0.40), f)
        cx.new_path(); cx.set_source_rgba(*col, k); cx.move_to(x, y); cx.line_to(x, y - 130); cx.line_to(x + 17, y - 150); cx.line_to(x + 34, y - 130); cx.line_to(x + 34, y); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.55, 0.45, 0.35, k); cx.rectangle(x0 - 6, y - 110, x1 - x0, 12); cx.fill(); cx.rectangle(x0 - 6, y - 40, x1 - x0, 12); cx.fill()

def bar(cx, x, y, w, h, parts, fill, col, k, label=None):
    """лента „цялата работа = 1“, разделена на parts, оцветени fill части (може дробно)"""
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); rrect(cx, x, y, w, h, 10); cx.fill()
    if fill > 0:
        cx.save(); rrect(cx, x, y, w, h, 10); cx.clip(); cx.set_source_rgba(*col, 0.55 * k); cx.rectangle(x, y, w * fill / parts, h); cx.fill(); cx.restore()
    cx.set_source_rgba(*INK, k); cx.set_line_width(3); rrect(cx, x, y, w, h, 10); cx.stroke()
    cx.set_line_width(2)
    for i in range(1, parts): cx.move_to(x + w * i / parts, y); cx.line_to(x + w * i / parts, y + h)
    cx.stroke()
    if label: text(cx, label, x - 20, y + h / 2 + 10, 26, col, k, "r")

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    k = ap(t, W(T, "a0", "двама")); pt = max(0, min(1, (t - W(T, "a0", "боядисват")) / 9))
    fence(cx, 250, 1030, 330, k, pt)
    person(cx, 200, 300, IV, k, t if pt < 1 else 0); person(cx, 1080, 300, PE, k, t + 1 if pt < 1 else 0)
    kq = ap(t, W(T, "a0", "единият"))
    text(cx, "сам: 2 h", 200, 400, 28, IV, kq, "c"); text(cx, "сам: 3 h", 1080, 400, 28, PE, ap(t, W(T, "a0", "другият")), "c")
    ctext(cx, "заедно: ? h", 640, 410, 36, VIOLET, ap(t, W(T, "a0", "колко ще")))
    topics(cx, t, ["A = N · T", "цялата работа = 1", "уравнението"], 560,
           [ap(t, W(T, "a0", "нормата")), ap(t, W(T, "a0", "не знаем")), ap(t, W(T, "a0", "съставя"))], INK, 30)

def scene_ant(cx, t, T):
    header(cx, SUBJ, TITLE, "Работа = норма × време")
    k = ap(t, T["b1"][0])
    if k > 0:
        X, Y = 330, 190
        cx.set_source_rgba(*ACCENT, 0.12 * k); cx.move_to(X, Y); cx.line_to(X - 170, Y + 270); cx.line_to(X + 170, Y + 270); cx.close_path(); cx.fill()
        cx.set_source_rgba(*ACCENT, k); cx.set_line_width(4); cx.move_to(X, Y); cx.line_to(X - 170, Y + 270); cx.line_to(X + 170, Y + 270); cx.close_path(); cx.stroke()
        cx.move_to(X - 106, Y + 168); cx.line_to(X + 106, Y + 168); cx.stroke(); cx.move_to(X, Y + 168); cx.line_to(X, Y + 270); cx.stroke()
        text(cx, "A", X, Y + 140, 60, ACCENT, k, "c"); text(cx, "N", X - 50, Y + 245, 50, INK, k, "c"); text(cx, "T", X + 50, Y + 245, 50, INK, k, "c")
        text(cx, "работа · норма · време", X, Y + 315, 22, MUTED, k, "c")
    text(cx, "20 m³ за 1 h", 620, 240, 34, INK, ap(t, W(T, "b1", "двайсет")))
    kk = ap(t, W(T, "b1", "шейсет"))
    if kk > 0: eq(cx, [("20 · 3 = 60 m³", {"a": kk, "blink": W(T, "b1", "шейсет")})], 620, 300, 34, t, "l")
    text(cx, "A = N · T", 620, 390, 54, ACCENT, ap(t, W(T, "b1", "работата е")))
    text(cx, "норма = за 1 час или за 1 ден", 620, 450, 26, MUTED, ap(t, W(T, "b2", "единица")))
    for i, (a_, fr, w) in enumerate([("N =", "§A|T", "нормата е"), ("T =", "§A|N", "а времето")]):
        eq(cx, A([(a_, {}), (fr, {})], ap(t, W(T, "b2", w))), 620 + i * 280, 560, 50, t, "l", gap=12)

def scene_one(cx, t, T):
    header(cx, SUBJ, TITLE, "Цялата работа = 1")
    if t < T["c2"][0] - 0.2:
        k = ap(t, T["c1"][0])
        fence(cx, 300, 980, 360, k, 0); text(cx, "?", 640, 250, 90, MUTED, k * (1 - ap(t, W(T, "c1", "приемаме"))), "c")
        ctext(cx, "не знаем колко е работата", 640, 450, 30, MUTED, ap(t, W(T, "c1", "оградата")))
        defbox(cx, "Тогава приемаме: цялата работа = 1", 520, ap(t, W(T, "c1", "приемаме")), VIOLET, 34)
        return
    ki = ap(t, W(T, "c2", "иван")); kp = ap(t, W(T, "c2", "петър"))
    bar(cx, 330, 180, 760, 70, 2, 1 if t > W(T, "c2", "половината") else 0, IV, ki, "Иван: 2 h")
    eq(cx, A([("за 1 h:", {}), ("§1|2", {"c": IV})], ap(t, W(T, "c2", "половината"))), 710, 310, 36, t)
    bar(cx, 330, 380, 760, 70, 3, 1 if t > W(T, "c2", "една трета") else 0, PE, kp, "Петър: 3 h")
    eq(cx, A([("за 1 h:", {}), ("§1|3", {"c": PE})], ap(t, W(T, "c2", "една трета"))), 710, 510, 36, t)
    kx = ap(t, W(T, "c2", "хикс часа"))
    if kx > 0: eq(cx, A([("за x h:", {}), ("x ·", {}), ("§1|3", {}), ("=", {}), ("§x|3", {"c": PE, "blink": W(T, "c2", "хикс върху три")})], kx), 710, 620, 40, t)

def scene_prob(cx, t, T):
    header(cx, SUBJ, TITLE, "Решена задача")
    prob_box(cx, "Иван може да свърши една работа за 2 h, а Петър — за 3 h. За колко време ще я свършат, ако работят заедно?", ap(t, 0.2))
    kh = ap(t, W(T, "p2", "таблица"))
    rows = [[([("Иван", {"c": IV})], kh), ([("§1|2", {})], ap(t, W(T, "p2", "нормата"))), ([("x", {})], ap(t, W(T, "p2", "времето"))), ([("§x|2", {"c": IV})], ap(t, W(T, "p2", "хикс върху две")))],
            [([("Петър", {"c": PE})], kh), ([("§1|3", {})], ap(t, W(T, "p2", "нормата"))), ([("x", {})], ap(t, W(T, "p2", "времето"))), ([("§x|3", {"c": PE})], ap(t, W(T, "p2", "хикс върху три")))]]
    table(cx, t, 290, 215, [200, 160, 160, 180], 56, ["", "N", "T, h", "A"], rows, kh)
    ke = ap(t, W(T, "p3", "уравнението"))
    if ke > 0:
        eq(cx, A([("§x|2", {"c": IV}), ("+", {}), ("§x|3", {"c": PE}), ("= 1", {"blink": W(T, "p3", "едно")})], ke), 640, 450, 44, t, gap=10)
        text(cx, "частите заедно = цялата работа", 1040, 445, 20, VIOLET, ke, "c")
    k1 = ap(t, W(T, "p4", "три хикс"))
    if k1 > 0: eq(cx, A([("3x + 2x = 6", {})], k1), 380, 540, 34, t); text(cx, "| · 6", 560, 538, 24, MUTED, ap(t, W(T, "p4", "по шест")))
    k2 = ap(t, W(T, "p4", "пет хикс"))
    if k2 > 0: eq(cx, A([("5x = 6  ⇒  x =", {}), ("§6|5", {"c": OK})], k2), 860, 540, 34, t)
    k3 = ap(t, W(T, "p4", "шест пети часа"))
    if k3 > 0:
        x0, tw, _ = eq(cx, A([("§6|5", {}), ("h = 1 h 12 min", {"c": OK})], k3), 640, 625, 40, t)
        box(cx, x0 - 20, 580, tw + 40, 70, ap(t, W(T, "p4", "дванайсет")))
    ctext(cx, "1 h 12 min < 2 h — по-бързо и от Иван ✓", 640, 690, 26, OK, ap(t, W(T, "p5", "дори")))

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    kw = ap(t, T["i2"][0])
    text(cx, "Някои мислят така:", 140, 185, 28, MUTED, ap(t, 0.2))
    eq(cx, [("2 h + 3 h = 5 h", {"a": ap(t, W(T, "i1", "два часа плюс")), "c": BAD if kw > 0.5 else INK})], 640, 270, 46, t)
    eq(cx, [("(2 + 3) : 2 = 2,5 h", {"a": ap(t, W(T, "i1", "средното")), "c": BAD if kw > 0.5 else INK})], 640, 350, 46, t)
    if kw > 0:
        for y in (255, 335):
            cx.set_source_rgba(*BAD, kw); cx.set_line_width(5); cx.move_to(420, y); cx.line_to(860, y); cx.stroke()
        ctext(cx, "Грешно!", 640, 440, 56, BAD, kw)
        ctext(cx, "двама работят по-бързо ⇒ заедно < 2 h", 640, 520, 32, OK, ap(t, W(T, "i2", "по-малко от два")))
        kk = ap(t, W(T, "i2", "събираме"))
        if kk > 0:
            ctext(cx, "събираме частите от работата, не времената:", 640, 590, 28, INK, kk)
            eq(cx, A([("§x|2", {"c": IV}), ("+", {}), ("§x|3", {"c": PE}), ("= 1", {})], kk), 640, 665, 36, t, gap=8)

def scene_alone(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимавай какво питат")
    k = ap(t, T["k1"][0]); d = 70; X0 = 330
    if k > 0:
        text(cx, "Вальо", X0 - 20, 255, 28, PE, k, "r"); text(cx, "Митко", X0 - 20, 365, 28, IV, ap(t, W(T, "k1", "митко")), "r")
        ks = ap(t, W(T, "k1", "пет дни"))
        if ks > 0:
            cx.set_source_rgba(*PE, 0.30 * ks); rrect(cx, X0, 215, 5 * d, 60, 10); cx.fill(); text(cx, "5 дни сам", X0 + 2.5 * d, 255, 26, PE, ks, "c")
        kx = ap(t, W(T, "k1", "хикс дни"))
        if kx > 0:
            for y, col in ((215, PE), (325, IV)):
                cx.set_source_rgba(*col, 0.55 * kx); rrect(cx, X0 + 5 * d + 6, y, 5.5 * d, 60, 10); cx.fill()
                text(cx, "x дни заедно", X0 + 7.75 * d + 6, y + 40, 26, (1, 1, 1), kx, "c")
        kb = ap(t, W(T, "k1", "хикс плюс"))
        if kb > 0:
            cx.set_source_rgba(*PE, kb); cx.set_line_width(3); cx.move_to(X0, 200); cx.line_to(X0, 190); cx.line_to(X0 + 10.5 * d + 6, 190); cx.line_to(X0 + 10.5 * d + 6, 200); cx.stroke()
            text(cx, "Вальо: x + 5 дни", X0 + 5.25 * d, 178, 28, PE, kb, "c")
    kq = ap(t, T["k2"][0])
    if kq > 0:
        defbox(cx, "Питат за колко дни е свършена цялата работа?", 440, kq, VIOLET, 28)
        x0, tw, _ = eq(cx, [("отговорът е  x + 5, а не само x", {"a": ap(t, W(T, "k2", "това е")), "c": OK})], 640, 600, 38, t)
        box(cx, x0 - 20, 556, tw + 40, 64, ap(t, W(T, "k2", "само")))

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    prob_box(cx, "Едната тръба пълни басейна за 6 h, а другата — за 12 h. За колко часа ще го напълнят заедно?", ap(t, 0.2), h=72)
    c0, c1 = T["s1"][1], T["s2"][0]
    kr = ap(t, at(T, "s1", 0.6)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        ctext(cx, "Твой ред! Спри филмчето и реши в тетрадката.", 640, 300, 34, VIOLET, kr)
        bar(cx, 380, 380, 600, 50, 6, 0, IV, kr, "6 h"); bar(cx, 380, 460, 600, 50, 12, 0, PE, kr, "12 h")
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.85)) * (1 - ap(t, c1 - 0.2, 0.4)), 1170, 620)
    if t > c1 - 0.3:
        k1 = ap(t, T["s2"][0])
        eq(cx, A([("§x|6", {"c": IV}), ("+", {}), ("§x|12", {"c": PE}), ("= 1", {})], k1), 640, 270, 42, t, gap=8)
        k2 = ap(t, W(T, "s2", "по дванайсет"))
        if k2 > 0: eq(cx, A([("2x + x = 12", {})], k2), 640, 360, 36, t); text(cx, "| · 12", 860, 358, 24, MUTED, k2)
        k3 = ap(t, W(T, "s2", "три хикс"))
        if k3 > 0:
            x0, tw, _ = eq(cx, A([("3x = 12  ⇒  x = 4 h", {"c": OK})], k3), 640, 450, 40, t); box(cx, x0 - 20, 405, tw + 40, 68, ap(t, W(T, "s2", "четири часа")))
        ks = ap(t, T["s3"][0])
        if ks > 0:
            cx.set_source_rgba(*VIOLET, 0.10 * ks); rrect(cx, 200, 540, 880, 90, 18); cx.fill()
            cx.set_source_rgba(*VIOLET, ks); cx.set_line_width(5); cx.set_line_cap(1)          # стълбичка (емоджито го няма в шрифта)
            for x in (458, 484): cx.move_to(x, 562); cx.line_to(x, 610); cx.stroke()
            for y in (572, 586, 600): cx.move_to(458, y); cx.line_to(484, y); cx.stroke()
            ctext(cx, "Подробно решение", 660, 597, 32, VIOLET, ks)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("A = N · T", "работа = норма × време", ACCENT, "работата е"), ("Цялата работа", "= 1, когато не е дадена", VIOLET, "не знаем"),
                          ("Уравнението", "частите заедно = цялата работа", BLUE, "частите"), ("Отговорът", "точно на въпроса", OK, "отговори")])

SCENES = [(["a0"], scene_overture), (["b1", "b2"], scene_ant), (["c1", "c2"], scene_one), (["p1", "p2", "p3", "p4", "p5"], scene_prob),
          (["i1", "i2"], scene_err), (["k1", "k2"], scene_alone), (["s1", "s2", "s3"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
