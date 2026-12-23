# Филмче „Задачи от капитал“ (математика 7 кл., Клет, урок 55). Рисунките са в bank.py.
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — временна тишина, без глас
# Времената идват от думите (W) — при новия глас нищо не се сменя на ръка. Лихвата навсякъде е в HOT (оранжево), внесеното — в злато.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
import bank as B
from bank import art, pop, stack, coin, pile, price, tag, fly, HOT, HOT_D, GOLD_D

SUBJ, TITLE = "Математика · 7. клас", "Задачи от капитал"
at, W = make_sync(LINES, os.path.join(HERE, "audio"))
HOTT = (0.80, 0.36, 0.08)      # тъмнооранжев текст за лихвата

def w_(t, T): return lambda lid, word, d=0.45, n=1, dt=0.0: ap(t, W(T, lid, word, n) + dt, d)
def floor(cx, y): cx.set_source_rgb(0.925, 0.89, 0.82); cx.rectangle(0, y, 1280, 720 - y); cx.fill(); cx.set_source_rgb(0.80, 0.75, 0.66); cx.rectangle(0, y, 1280, 3); cx.fill()
def head(cx): header(cx, SUBJ, TITLE, "")
def E(cx, t, s, x, y, k, size=36, col=INK, align="c"):
    """ред от сметка; s — низ или токени"""
    if k > 0: return eq(cx, [(a, dict(o, a=k * o.get("a", 1))) for a, o in ([(s, {"c": col})] if isinstance(s, str) else s)], x, y, size, t, align)

# ---------- 0. Увертюра ----------
def s_over(cx, t, T):
    head(cx); q = w_(t, T); FL = 590; floor(cx, FL)
    kp, kb = q("a0", "касичка"), q("a0", "в банка")
    B.bank(cx, 565, FL, 0.92, kb); B.pig(cx, 190, FL, 0.95, kp)
    # твоите сто евро: купчинка, която отива в касичката; втора такава — в банката
    a = W(T, "a0", "касичка") + 0.35; x, y, m = fly(t, a, 0.8, (330, 400), (180, 455), 40)
    if m < 1: pop(cx, x, y, q("a0", "сто евро"), lambda: stack(cx, 0, 0, 5, 30 - 12 * m, 11 - 4 * m))
    price(cx, "100 €", lerp(330, 190, m), lerp(445, 640, m), q("a0", "сто евро"), 32)
    B.calendar(cx, 350, 215, 0.95, q("a0", "след една"), ap(t, W(T, "a0", "година"), 0.7))
    price(cx, "пак 100 €", 190, 676, q("a0", "пак ще"), 28, MUTED)
    b0 = W(T, "a0", "в банка") + 0.45; bx, by, bm = fly(t, b0, 0.8, (400, 500), (565, FL - 43), 60)
    if t > b0: stack(cx, bx, by, 5, 30, 11)
    kl = q("a0", "малко повече")
    if kl > 0: stack(cx, 565, FL - 43 - 55 - 30 * (1 - ease(kl)), 1, 30, 11, hot=True, k=kl)
    price(cx, "100 €", 520, 640, ap(t, b0 + 0.7), 32); price(cx, "+ малко", 640, 640, kl, 28, HOTT)
    # който вземе — връща повече
    kd = q("a0", "а който"); art.person(cx, 860, FL - 74, 0.82, kd, B.DAD, "happy")
    v0, r0 = W(T, "a0", "вземе"), W(T, "a0", "връща")
    if t > v0 and t < r0:
        x, y, m = fly(t, v0, 0.7, (640, FL - 43), (935, FL), 110); stack(cx, x, y, 4, 24, 10)
    if t >= r0:
        x, y, m = fly(t, r0, 0.9, (935, FL), (655, FL - 43), 110); stack(cx, x, y, 4, 24, 10); stack(cx, x, y - 40, 1, 24, 10, hot=True)
    # спестяване, кола, жилище
    B.car(cx, 1040, 272, 0.70, q("a0", "колата")); B.house(cx, 1192, 275, 0.66, q("a0", "жилище"))
    coin(cx, 935, 238, 32 * q("a0", "спестяванията"), q("a0", "спестяванията"))
    for i, (s, wd) in enumerate((("откъде идва", "откъде идва"), ("как се пресмята", "как се"), ("уравнение", "с уравнение"))): ctext(cx, s, (900, 1130, 1015)[i], (640, 640, 690)[i], 28, VIOLET, q("a0", wd))

# ---------- 1. Защо има лихва ----------
def s_why(cx, t, T):
    head(cx); q = w_(t, T); FL = 600; floor(cx, FL)
    B.bank(cx, 510, FL, 1.05, ap(t, 0.2), q("b1", "сейфа"))
    art.person(cx, 150, FL - 82, 0.9, q("b1", "плаща"), B.BOY, "smile")
    kh = q("b1", "банката ги"); art.person(cx, 860, FL - 80, 0.88, kh, B.DAD, "happy"); art.person(cx, 965, FL - 78, 0.85, q("b1", "банката ги", dt=0.25), B.LADY, "smile")
    # твоите пари: при теб → в банката → при хората
    p0, p1, p2 = W(T, "b1", "парите ти"), W(T, "b1", "назаем"), W(T, "b1", "те ѝ")
    A, C, D = (245, FL), (455, FL - 46), (1065, FL)
    if t < p0 + 0.05: pop(cx, *A, q("b1", "плаща", dt=0.4), lambda: stack(cx, 0, 0, 5, 30, 11))
    elif t < p1: x, y, _ = fly(t, p0, 0.9, A, C); stack(cx, x, y, 5, 30, 11)
    else: x, y, _ = fly(t, p1, 1.0, C, D, 110); stack(cx, x, y, 5, 30, 11, k=1 - ap(t, W(T, "b1", "други хора") + 0.75, 0.3))
    B.house(cx, 1150, FL, 0.95, q("b1", "други хора", dt=0.6))
    # плащат: оранжевите монети; част от тях стига до теб
    if t > p2:
        x, y, _ = fly(t, p2 + 0.1, 1.0, (1040, 520), (400, FL - 46), 130); p3 = W(T, "b1", "дава част")
        stack(cx, x, y, 2, 28, 11, hot=True)
        if t < p3: stack(cx, x, y - 22, 2, 28, 11, hot=True)
        else: x2, y2, _ = fly(t, p3, 0.9, (400, FL - 68), (245, FL), 80); stack(cx, x2, y2, 2, 28, 11, hot=True)
    k = q("b1", "лихва", 0.6)
    if k > 0:
        ctext(cx, "лихва", 170, 220, 62, HOTT, k); arrow(cx, 250, 245, 250, 545, q("b1", "лихва", 0.6, dt=0.3), HOT_D, 6)

def s_percent(cx, t, T):
    head(cx); q = w_(t, T); FL = 455; floor(cx, FL)
    art.person(cx, 120, FL - 72, 0.8, q("b2", "мария"), B.GIRL, "smile"); art.person(cx, 1165, FL - 72, 0.8, q("b2", "иван"), B.BOY, "happy", flip=True)
    ctext(cx, "Мария", 120, 495, 26, INK, q("b2", "мария")); ctext(cx, "Иван", 1165, 495, 26, INK, q("b2", "иван"))
    pop(cx, 260, FL, q("b2", "сто евро"), lambda: stack(cx, 0, 0, 5, 27, 11)); price(cx, "100 €", 260, 380, q("b2", "сто евро"), 32)
    # Иван: десет такива колонки
    X = [500 + i * 60 for i in range(10)]; k0 = W(T, "b2", "хиляда"); k10 = W(T, "b2", "десет пъти")
    for i, x in enumerate(X):
        kk = ap(t, k0 + i * 0.07, 0.3)
        if kk > 0: stack(cx, x, FL - 50 * (1 - kk), 5, 27, 11, k=kk)
        if t > k10: ctext(cx, str(i + 1), x, 380, 22, BLUE, ap(t, k10 + i * 0.12, 0.2))
    price(cx, "1000 €", 770, 335, q("b2", "хиляда"), 32)
    # поравно? — не е честно
    e0, e1 = q("b2", "еднакво"), q("b2", "защото", 0.5); f = e0 * (1 - q("b2", "при лихва", 0.3))
    for x in (260, 770):
        if f > 0: stack(cx, x, 560, 2, 27, 10, hot=True, k=f)
        if e1 > 0 and f > 0: cx.save(); cross(cx, x, 545, 30, e1 * f); cx.restore()
    # 3 % — от всяка колонка по 3 монети
    k3 = q("b2", "три процента")
    tag(cx, 420, 210, q("b2", "проценти"), "3 %" if k3 > 0 else "? %", "", HOT_D, size=44, hit=math.sin(math.pi * k3))
    m, v = W(T, "b2", "три евро"), W(T, "b2", "трийсет")
    pop(cx, 260, 560, ap(t, m), lambda: stack(cx, 0, 0, 3, 24, 9, hot=True)); price(cx, "3 €", 260, 625, ap(t, m), 36, HOTT)
    for i, x in enumerate(X): pop(cx, x, 560, ap(t, v + i * 0.06, 0.3), lambda: stack(cx, 0, 0, 3, 24, 9, hot=True))
    price(cx, "30 €", 770, 625, ap(t, v + 0.5), 36, HOTT)
    # еднакъв процент: стрелки от етикета към двете лихви
    kk = q("b2", "процентът е", 0.6)
    if kk > 0: arrow(cx, 380, 250, 290, 345, kk, HOT_D, 5); arrow(cx, 470, 250, 560, 345, kk, HOT_D, 5)

def cross(cx, *a): B.cross(cx, *a)

# ---------- 2. Записваме го ----------
def s_formula(cx, t, T):
    head(cx); q = w_(t, T); FL = 610; floor(cx, FL)
    art.person(cx, 120, FL - 82, 0.9, ap(t, 0.2), B.BOY, "smile"); B.bank(cx, 1080, FL, 0.92, ap(t, 0.2))
    pop(cx, 560, FL, q("c1", "парите в началото"), lambda: pile(cx, 0, 0, n=10, h=6, r=27, th=10, hot=[ap(t, W(T, "c1", "лихвата е") + i * 0.07, 0.35) for i in range(10)]))
    bump = lambda wd: math.sin(math.pi * q("c2", wd, 1.0))
    tag(cx, 800, 565, q("c1", "ка нула"), "K", "0", BLUE, (705, 580), 40, bump("взетата"))
    tag(cx, 800, 490, q("c1", "лихвата е", dt=0.45), "L", "", HOT_D, (705, 530), 40, bump("лихвата"))
    # L = p % · K₀
    k = q("c1", "процентът, умножен"); k2 = q("c1", "по началния")
    text(cx, "L", 180, 200, 50, HOTT, k); text(cx, "= p %", 220, 200, 50, INK, k); text(cx, "·", 370, 200, 50, INK, k2); B.ksub(cx, "K", "0", 396, 200, 50, BLUE, k2)
    k = q("c1", "а накрая"); k3 = q("c1", "имаме"); k4 = q("c1", "плюс")
    B.ksub(cx, "K", "1", 700, 200, 50, OK, k); text(cx, "=", 775, 200, 50, INK, k3); B.ksub(cx, "K", "0", 818, 200, 50, BLUE, k3); text(cx, "+", 895, 200, 50, INK, k4); text(cx, "L", 940, 200, 50, HOTT, k4)
    # посоката: банката → ти, при заема обратно
    ka, kr = q("c1", "плюс", 0.7, dt=0.3), q("c2", "обратна", 0.7)
    if kr <= 0: B.bigarrow(cx, 840, 260, 330, ka, OK)
    else: B.bigarrow(cx, 260, 840, 330, kr, B.HOT)
    ctext(cx, "влог", 550, 300, 34, OK, ka * (1 - ap(t, W(T, "c2", "обратна") - 0.3, 0.3))); ctext(cx, "връщаш", 550, 300, 40, HOTT, q("c2", "връщаш"))

# ---------- 3. Защо делим процента ----------
def s_year(cx, t, T):
    head(cx); q = w_(t, T); X = (225, 640, 1055); y, R = 340, 150
    B.year(cx, X[0], y, R, q("d1", "лихвеният"), [(0, 12, q("d1", "цяла година", 1.0))]); E(cx, t, "2 %", X[0], 655, q("d1", "цяла година", dt=0.4), 54, HOTT)
    ctext(cx, "12 месеца", X[0], 150, 30, INK, q("d1", "цяла година"))
    B.year(cx, X[1], y, R, q("d1", "по-кратък"), [(0, 6, q("d1", "половин година", 0.8))]); ctext(cx, "6 месеца", X[1], 150, 30, INK, q("d1", "шест месеца"))
    E(cx, t, [("§2 %|2", {})], X[1], 556, q("d1", "делим процента"), 56); E(cx, t, "1 %", X[1], 655, q("d1", "на две", dt=0.35), 54, HOTT)
    B.year(cx, X[2], y, R, q("d1", "три месеца"), [(0, 3, q("d1", "една четвърт", 0.7))]); ctext(cx, "3 месеца", X[2], 150, 30, INK, q("d1", "три месеца"))
    E(cx, t, [("§2 %|4", {})], X[2], 556, q("d1", "делим на четири"), 56); E(cx, t, "0,5 %", X[2], 655, q("d1", "четири", dt=0.4), 54, HOTT)

def s_simple(cx, t, T):
    head(cx); q = w_(t, T); FL = 560; floor(cx, FL)
    pop(cx, 260, FL, ap(t, 0.2), lambda: pile(cx, 0, 0, n=10, h=7, r=27, th=10)); tag(cx, 275, 620, ap(t, 0.6), "K", "0", BLUE, (190, 570), 40)
    X = (620, 820, 1020); t0 = W(T, "d2", "ако"); t1 = W(T, "d2", "още веднъж"); ts = (0.8, t1, t1 + 1.3)
    for i, x in enumerate(X):
        k = ap(t, ts[i]); ctext(cx, "%d. срок" % (i + 1), x, 620, 30, INK, k)
        pop(cx, x, FL, ap(t, ts[i] + 0.25), lambda: stack(cx, 0, 0, 3, 36, 13, hot=True))
    # всяка лихва се смята от същата купчина
    k0 = W(T, "d2", "само от")
    for i, x in enumerate(X):
        k = ap(t, k0 + i * 0.35, 0.5)
        if k > 0:
            h = 150 + i * 62; cx.save(); cx.new_path(); cx.rectangle(0, 0, lerp(260, x + 20, k), 720); cx.clip()
            cx.new_path(); cx.move_to(300, 440 - i * 6); cx.curve_to(340, 440 - h, x - 60, 440 - h, x, 488); cx.set_source_rgba(*HOT_D, 1); cx.set_line_width(5); cx.stroke(); cx.restore()
            if k > 0.95: cx.new_path(); cx.move_to(x + 4, 502); cx.line_to(x - 15, 482); cx.line_to(x + 9, 478); cx.close_path(); cx.set_source_rgba(*HOT_D, 1); cx.fill()
    ctext(cx, "проста лихва", 640, 185, 56, HOTT, q("d2", "проста лихва", 0.6))

# ---------- 4. Решена задача 1 ----------
def s_task1(cx, t, T):
    head(cx); q = w_(t, T); FL = 560; floor(cx, FL)
    pop(cx, 205, FL, q("p1", "внасяме"), lambda: pile(cx, 0, 0, n=10, h=8, r=27, th=10)); price(cx, "2000 €", 205, 625, q("p1", "две хиляди"), 38, BLUE)
    th = W(T, "p2", "три пъти"); L_ = [(i * 3, i * 3 + 3, ap(t, th + i * 0.55, 0.45)) for i in range(3)]
    ky = q("p1", "три месеца"); chk = q("p4", "цяла година")
    if t < th: L_ = [(0, 3, ky * (1 - q("p2", "първо", 0.3)))]
    B.year(cx, 560, 330, 150, q("p1", "за срок"), L_, ghost=(9, 12, chk))
    tag(cx, 755, 180, q("p1", "два процента"), "2 %", "", HOT_D, size=38); ctext(cx, "за година", 765, 240, 24, MUTED, q("p1", "годишна"))
    ctext(cx, "9 месеца", 560, 540, 32, INK, q("p1", "девет месеца"))
    X = 1040
    E(cx, t, "3 срока", X, 175, ap(t, th + 1.5), 36, BLUE)
    E(cx, t, [("§2 %|4", {}), ("= 0,5 %", {"c": HOTT, "a": q("p2", "е половин", dt=0.1)})], X, 233, q("p2", "два процента"), 44)
    E(cx, t, "1 % = 20 €", X, 300, q("p3", "двайсет"), 34); E(cx, t, "0,5 % = 10 €", X, 352, q("p3", "е десет евро"), 36, HOTT)
    s0 = W(T, "p3", "три срока")
    for i in range(3): pop(cx, 860 + i * 100, 435, ap(t, s0 + i * 0.4, 0.4), lambda: coin(cx, 0, 0, 42, 1, "10 €", hot=True))
    pop(cx, 1160, 435, chk, lambda: coin(cx, 0, 0, 42, 1, "10 €", hot=True, ghost=True))
    price(cx, "30 €", 960, 520, q("p3", "са трийсет"), 36, HOTT)
    k = q("p3", "накрая")
    if k > 0: x0, tw, _ = E(cx, t, [("2000", {"c": BLUE}), ("+", {}), ("30", {"c": HOTT}), ("=", {}), ("2030 €", {"c": OK, "a": q("p3", "две хиляди и")})], 530, 632, k, 44); box(cx, x0 - 18, 588, tw + 36, 62, q("p3", "две хиляди и", dt=0.3))
    E(cx, t, "година: 40 €", 990, 622, q("p4", "четирийсет"), 30); E(cx, t, [("§3|4", {}), ("от 40 = 30 €", {})], 990, 678, q("p4", "три четвърти от четирийсет"), 34, INK)
    check(cx, 1165, 660, 40, q("p4", "точно", 0.6))

# ---------- 5. Решена задача 2 ----------
def piles2(cx, t, T, kl, kr, lift=0.0, sw=0.0, known=0.0):
    if lift > 0: pile(cx, 250, 400, k=ease(min(1, lift * 2)), n=10, h=8, r=27, th=10)
    B.cloth(cx, 250, 405, 350, 170, kl, "?", lift, "x", sw)
    pop(cx, 1010, 400, kr, lambda: pile(cx, 0, 0, n=10, h=8, r=27, th=10, hot=[1] * 10))

def s_task2(cx, t, T):
    head(cx); q = w_(t, T); floor(cx, 400)
    lift = q("q3", "е хиляда и петстотин", 1.1); piles2(cx, t, T, q("q1", "внесъл"), q("q1", "накрая"), lift, q("q2", "хикс", 0.7))
    price(cx, "1560 €", 1010, 452, q("q1", "хиляда"), 36, OK); price(cx, "1500 €", 250, 452, ap(t, W(T, "q3", "е хиляда и петстотин") + 0.7), 36, BLUE)
    B.calendar(cx, 630, 205, 0.8, q("q1", "една година"), q("q1", "една година", 0.8, dt=0.3)); B.bigarrow(cx, 460, 800, 330, q("q1", "една година", 0.7, dt=0.5), B.HOT); price(cx, "4 %", 630, 385, q("q1", "четири процента"), 38, HOTT)
    # уравнението
    ks = q("q2", "лихвата е"); kt = q("q2", "заедно")
    E(cx, t, [("x", {"c": VIOLET, "a": q("q2", "хикс", dt=0.4)}), ("+", {"a": ks}), ("0,04x", {"c": HOTT, "a": ks}), ("=", {"a": kt}), ("1560", {"c": OK, "a": kt})], 380, 522, 1.0, 42)
    k = q("q3", "правят"); E(cx, t, [("1,04x", {"c": VIOLET}), ("=", {}), ("1560", {"c": OK})], 380, 582, k, 42)
    k = q("q3", "делим"); E(cx, t, [("x", {"c": VIOLET}), ("=", {}), ("§1560|1,04", {}), ("=", {"a": lift}), ("1500 €", {"c": BLUE, "a": lift})], 380, 662, k, 50)
    # проверка
    E(cx, t, [("4 % от 1500 =", {}), ("60 €", {"c": HOTT, "a": q("q4", "шейсет евро")})], 960, 545, q("q4", "четири процента"), 34)
    E(cx, t, [("1500 + 60 =", {}), ("1560 €", {"c": OK, "a": q("q4", "е хиляда")})], 940, 620, q("q4", "плюс", dt=-0.8), 34); check(cx, 1165, 612, 44, q("q4", "е хиляда", 0.6, dt=0.5))

# ---------- 6. Типична грешка ----------
def s_error(cx, t, T):
    head(cx); q = w_(t, T); floor(cx, 440)
    cx.save(); cx.translate(0, 40); piles2(cx, t, T, ap(t, 0.15), ap(t, 0.15), 0, 1.0); cx.restore()
    price(cx, "1560 €", 1010, 492, ap(t, 0.3), 36, OK); price(cx, "в началото", 250, 492, ap(t, 0.3), 30, MUTED)
    bad = q("i1", "от крайната сума", dt=0.0); no = q("i1", "не е смятана", 0.6)
    tag(cx, 850, 190, q("i1", "четири процента"), "4 %", "", HOT_D, size=44); arrow(cx, 900, 215, 975, 285, bad, BAD, 7)
    E(cx, t, "1560 − 4 %", 1010, 575, q("i1", "вадят"), 42, INK if no <= 0 else BAD); cross(cx, 1010, 561, 34, no)
    ok = q("i1", "смятана от началната", 0.6); tag(cx, 460, 190, ok, "4 %", "", OK, size=44); arrow(cx, 405, 215, 330, 280, ok, OK, 7)
    E(cx, t, "4 % от x", 250, 575, ok, 42, OK)
    k = q("i1", "уравнение", 0.6); E(cx, t, [("x", {"c": VIOLET}), ("+", {}), ("0,04x", {"c": HOTT}), ("=", {}), ("1560", {"c": OK})], 640, 660, k, 50)

# ---------- 7. Спри и реши ----------
def s_you(cx, t, T):
    head(cx); q = w_(t, T); FL = 440; floor(cx, FL)
    B.bank(cx, 190, FL, 0.80, q("s1", "сега ти")); art.person(cx, 780, FL - 70, 0.78, q("s1", "взет е"), B.DAD, "smile")
    a, r = W(T, "s1", "осемстотин"), W(T, "s1", "върнати")
    B.bigarrow(cx, 370, 690, 212, q("s1", "осемстотин", 0.7), GOLD_D, 30); price(cx, "800 €", 530, 178, ap(t, a + 0.2), 38, BLUE)
    B.bigarrow(cx, 690, 370, 402, q("s1", "върнати", 0.7), B.HOT, 30); price(cx, "840 €", 530, 370, q("s1", "общо"), 38, OK)
    B.calendar(cx, 935, 215, 0.72, q("s1", "една година"), q("s1", "една година", 0.8, dt=0.3))
    k5 = q("s2", "пет процента", 0.6); tag(cx, 540, 285, q("s1", "процента"), "5 %" if k5 > 0 else "x %", "", OK if k5 > 0 else VIOLET, size=36, hit=math.sin(math.pi * k5))
    countdown(cx, t, T["s1"][1], T["s2"][0] - 0.3, ap(t, W(T, "s1", "спри")) * (1 - ap(t, T["s2"][0] - 0.5, 0.4)), 1140, 270, 62)
    # решението
    E(cx, t, [("840 − 800 =", {}), ("40 €", {"c": HOTT, "a": q("s2", "четирийсет")})], 260, 530, q("s2", "разликата"), 40)
    E(cx, t, [("1 % =", {}), ("8 €", {"c": HOTT, "a": q("s2", "осем евро")})], 260, 600, q("s2", "един процент"), 40); E(cx, t, [("x % =", {"c": VIOLET}), ("8x €", {"c": VIOLET})], 260, 668, q("s2", "хикс процента"), 40)
    E(cx, t, "8x = 40", 640, 560, q("s2", "осем хикс е"), 44); k = q("s2", "хикс е пет")
    if k > 0: x0, tw, _ = E(cx, t, "x = 5", 640, 640, k, 48, OK); box(cx, x0 - 20, 592, tw + 40, 66, k)
    s = W(T, "s3", "подробно"); B.tablet(cx, 1040, 580, 320, 238, ap(t, T["s3"][0]), [ap(t, s + i * 0.45) for i in range(3)])

# ---------- 8. Край ----------
def s_end(cx, t, T):
    head(cx); q = w_(t, T); FL = 440; floor(cx, FL)
    k = q("x1", "лихвата е"); pop(cx, 180, FL, k, lambda: pile(cx, 0, 0, n=8, h=6, r=25, th=10, hot=[1] * 8)); tag(cx, 185, 210, q("x1", "процент"), "p %", "", HOT_D, size=38)
    B.year(cx, 485, 300, 118, q("x1", "по-кратък"), [(0, 3, q("x1", "делим", 0.7))]); E(cx, t, [("§p %|4", {"c": HOTT})], 485, 502, q("x1", "делим"), 54)
    k = W(T, "x1", "всеки срок")
    for i in range(3): pop(cx, 705 + i * 78, FL, ap(t, k + i * 0.3, 0.35), lambda: stack(cx, 0, 0, 3, 32, 12, hot=True))
    price(cx, "L + L + L", 783, 492, ap(t, k + 0.9), 34, HOTT)
    B.cloth(cx, 1085, FL + 4, 300, 170, q("x1", "неизвестна"), "?", 0, "x", q("x1", "хикс", 0.6)); E(cx, t, [("x", {"c": VIOLET}), ("+ p % · x", {"c": HOTT})], 1085, 492, q("x1", "уравнение"), 34)
    ctext(cx, "Сега е твой ред!", 560, 635, 64, VIOLET, q("x1", "сега е", 0.6))
    k = W(T, "x1", "отвори"); B.tablet(cx, 1090, 612, 290, 190, ap(t, k), [ap(t, k + 0.5 + i * 0.35) for i in range(2)])

SCENES = [(["a0"], s_over), (["b1"], s_why), (["b2"], s_percent), (["c1", "c2"], s_formula), (["d1"], s_year), (["d2"], s_simple), (["p1", "p2", "p3", "p4"], s_task1),
          (["q1", "q2", "q3", "q4"], s_task2), (["i1"], s_error), (["s1", "s2", "s3"], s_you), (["x1"], s_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
