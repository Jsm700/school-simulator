# Филмче „Задачи от смеси и сплави“ (математика 7 кл., Клет, урок 56). Рисунките са в mixart.py.
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl
# Времената идват от думите (W). Веществото е в тъмнооранжево, цялото — в синьо, хикс — във виолетово. Широчината на съдовете е в истинския мащаб.
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
import mixart as M
from mixart import art, pop, price, tag, vessel, slots, mixing, heap, WATER, WATER_D, SYRUP, drink
from myth_common import ask_signs, reveal_signs, sign, tick

SUBJ, TITLE = "Математика · 7. клас", "Задачи от смеси и сплави"
at, W = make_sync(LINES, os.path.join(HERE, "audio"))
HOTT = (0.80, 0.36, 0.08)

def w_(t, T): return lambda lid, word, d=0.45, n=1, dt=0.0: ap(t, W(T, lid, word, n) + dt, d)
def floor(cx, y): cx.set_source_rgb(0.925, 0.89, 0.82); cx.rectangle(0, y, 1280, 720 - y); cx.fill(); cx.set_source_rgb(0.80, 0.75, 0.66); cx.rectangle(0, y, 1280, 3); cx.fill()
def head(cx): header(cx, SUBJ, TITLE, "")
def E(cx, t, s, x, y, k, size=36, col=INK, align="c"):
    if k > 0: return eq(cx, [(a, dict(o, a=k * o.get("a", 1))) for a, o in ([(s, {"c": col})] if isinstance(s, str) else s)], x, y, size, t, align)
def boxed(cx, t, s, x, y, k, size=52):
    if k > 0: x0, tw, _ = E(cx, t, s, x, y, k, size, OK); box(cx, x0 - 20, y - size * 0.96, tw + 40, size * 1.36, k)
def pulse(t, t0, d=0.7): return math.sin(math.pi * max(0, min(1, (t - t0) / d)))

# ---------- 0. Увертюра ----------
def s_over(cx, t, T):
    head(cx); q = w_(t, T); FL = 590; floor(cx, FL)
    a, b = W(T, "a0", "единия път"), W(T, "a0", "другия път")
    ex = "smile" if t < W(T, "a0", "толкова") else "frown" if t < b else "think" if t < W(T, "a0", "продуктите") else "smile"
    art.person(cx, 120, FL - 78, 0.88, q("a0", "правиш"), M.BOY, ex)
    M.syrup(cx, 255, FL, 1.0, q("a0", "сироп"))
    vessel(cx, 385, FL, 104, 160, ap(t, a), 125, drink(0.95)); vessel(cx, 535, FL, 104, 160, ap(t, b), 125, drink(0.12))
    for i in range(5): M.drop(cx, 353 + 32 * (i % 3) + 16 * (i // 3), 395 - 40 * (i // 3), 11, ap(t, W(T, "a0", "количествата") + 0.12 * i, 0.3))
    M.drop(cx, 535, 395, 11, ap(t, W(T, "a0", "количествата") + 0.7, 0.3))
    M.medicine(cx, 710, FL, 1.25, q("a0", "лекарството")); M.ring(cx, 905, FL, 1.35, q("a0", "златото")); M.jar(cx, 1075, FL, 1.2, q("a0", "а баба"), q("a0", "солта"))
    for s, x, wd in (("колко силна", 250, "колко силна"), ("смесване", 640, "смесим"), ("уравнение", 1030, "уравнение")): ctext(cx, s, x, 668, 46, VIOLET, q("a0", wd))

# ---------- Мит или факт? ----------
def myth(cx, t, T, L, kin=None):
    """въпросът; едни и същи думи в m1 и m2"""
    head(cx); q = w_(t, T); FL = 620; floor(cx, FL); k = q(L, "имаме"); ks = q(L, "слънце", 0.7); kn = q(L, "осем процента", 0.3)
    M.sun(cx, 110, 200, 40, ks, t); kh = q(L, "сега тежат")
    M.scale(cx, 330, FL, k, 100 * q(L, "имаме", 0.5, dt=0.6), "50 kg" if kh > 0.5 else "100 kg", kh, VIOLET if kh > 0.5 else INK); kc = q(L, "имаме", 0.4, dt=0.35); M.crate(cx, 330, FL - 168 - 60 * (1 - kc), kc)
    tag(cx, 635, 300, q(L, "девет процента"), "98 % вода" if kn > 0 else "99 % вода", "", BLUE, size=44, hit=0.6 * pulse(t, W(T, L, "осем процента")))
    ask_signs(cx, t, T[L][0] + (W(T, L, "мит") - T[L][0]), 870, 1095, FL + 30, 1.0)
def s_myth1(cx, t, T): myth(cx, t, T, "m1"); art.person(cx, 640, 620 - 70, 0.80, w_(t, T)("m1", "запомни"), M.GIRL, "think")

def s_myth2(cx, t, T):
    tr = W(T, "m2", "факт!"); f = ease((t - tr + 0.1) / 0.4)
    if f < 1: myth(cx, t, T, "m2")
    if f <= 0: return
    if f < 1: cx.push_group()
    head(cx); q = w_(t, T); FL = 620; floor(cx, FL)
    g = ease((t - W(T, "m2", "изпарява")) / 2.0); kg = 100 - 50 * g
    M.sun(cx, 110, 200, 40, q("m2", "слънцето изпарява", 0.7), t)
    M.scale(cx, 330, FL, 1, kg, "%d kg" % round(kg), 0, OK if g >= 1 else INK); M.crate(cx, 330, FL - 168, 1, 1 - g)
    c = 29; X, Y = 850, 596; M.hundred(cx, X, Y, c, q("m2", "освен вода", 0.7), g, q("m2", "сухо"))
    tag(cx, X - 145, 268, q("m2", "освен вода"), "98 % вода" if g >= 1 else "99 % вода", "", BLUE, size=40, hit=0.5 * pulse(t, W(T, "m2", "изпарява") + 1.9))
    kd = q("m2", "сухо"); text(cx, "1 kg", X + 16, 560, 46, HOTT, q("m2", "един килограм")); text(cx, "сухо вещество", X + 16, 594, 30, HOTT, kd)
    if t < W(T, "m2", "сухо"): reveal_signs(cx, t, tr, True, 870, 1095, FL + 30, 1.0)
    else: m = ease((t - W(T, "m2", "сухо")) / 0.6); xs, sc = lerp(1095, 1172, m), lerp(1, 0.72, m); sign(cx, xs, FL + 30, 1, "ФАКТ", OK, sc); tick(cx, lerp(1223, 1172, m), lerp(535, 470, m), 20, 1)
    E(cx, t, [("§1|100", {}), ("= 1 %", {"c": HOTT})], 880, 340, q("m2", "един процент"), 54, align="l"); E(cx, t, [("§1|50", {}), ("= 2 %", {"c": HOTT})], 880, 455, q("m2", "два процента"), 54, align="l")
    k = q("m2", "всичко тежи"); box(cx, 235, FL + 6, 190, 62, k)
    if f < 1: cx.pop_group_to_source(); cx.paint_with_alpha(f)

# ---------- 1. Защо проценти ----------
def s_why(cx, t, T):
    head(cx); q = w_(t, T); FL = 545; floor(cx, FL); y = 640
    sp = q("b2", "само две", 0.8); gap = 60 * sp
    M.jug(cx, 270, FL, 2, q("b1", "коя"), q("b1", "десет"), (0, 1, 2), q("b1", "три от"), hit=pulse(t, W(T, "b2", "три от")))
    M.jug(cx, 760, FL, 4, q("b1", "коя", dt=0.2), q("b1", "двайсет"), (0, 1, 2, 3), q("b1", "четири"), gap=gap, hit=pulse(t, W(T, "b1", "е повече")) + pulse(t, W(T, "b2", "само две") + 0.8))
    kq = q("b1", "по-сладка") * (1 - q("b2", "тоест"))
    ctext(cx, "?", 510, 360, 150, VIOLET, kq)
    for x, a, b, wd in ((270, "3 от 10", "30 %", "три от"), (760, "4 от 20", "20 %", "четири")):
        k2 = q("b2", "тоест трийсет" if a[0] == "3" else "само две", dt=-0.2); ctext(cx, a, x, y, 48, HOTT, q("b1", wd) * (1 - k2))
    E(cx, t, [("§3|10", {}), ("= 30 %", {"c": HOTT, "a": q("b2", "трийсет")})], 270, y, q("b2", "тоест трийсет", dt=-0.2), 56)
    k = q("b2", "само две", dt=0.3)
    E(cx, t, [("§2|10", {}), ("= 20 %", {"c": HOTT, "a": q("b2", "двайсет")})], 760, y, k, 56)
    check(cx, 245, 165, 58, q("b2", "малката е"))
    ctext(cx, "концентрация", 1010, 185, 58, VIOLET, q("b2", "концентрация"))

# ---------- 2. Записваме го ----------
def s_formula(cx, t, T):
    head(cx); q = w_(t, T); f = ap(t, T["c2"][0] - 0.3, 0.4)
    if f < 1:
        cx.push_group(); FL = 545; floor(cx, FL)
        E(cx, t, [("вещество", {"c": HOTT, "a": q("c1", "веществото")}), ("=", {"a": q("c1", "умножаваме")}), ("процент", {"c": VIOLET, "a": q("c1", "процента по")}), ("·", {"a": q("c1", "процента по")}), ("цялото", {"c": BLUE, "a": q("c1", "цялото")})], 640, 190, 1, 52)
        k = q("c1", "двеста"); vessel(cx, 330, FL, 190, 240, k, 200, WATER, band=0.25 * q("c1", "една четвърт", 0.7), bcol=M.HOT)
        kb = q("c1", "една четвърт", 0.7)
        if kb > 0:
            cx.set_source_rgba(*INK, 0.45 * kb); cx.set_line_width(2.5); cx.set_dash([8, 7])
            for i in (1, 2, 3): cx.move_to(238, FL - 50 * i); cx.line_to(422, FL - 50 * i); cx.stroke()
            cx.set_dash([])
        ctext(cx, "200 g", 330, 612, 48, BLUE, k); tag(cx, 540, 420, q("c1", "двайсет"), "25 %", "", VIOLET, size=44)
        heap(cx, 900, FL, 170, q("c1", "петдесет"))
        E(cx, t, [("§1|4", {}), ("· 200", {"c": BLUE}), ("= 50 g", {"c": HOTT, "a": q("c1", "петдесет")})], 900, 640, q("c1", "една четвърт"), 56)
        cx.pop_group_to_source(); cx.paint_with_alpha(1 - f)
    if f > 0:
        cx.push_group(); FL = 500; floor(cx, FL); a, b = W(T, "c2", "от първия"), W(T, "c2", "от втория")
        mixing(cx, t, FL, [(140, 110, 3, a - 0.3, q("c2", "два разтвора")), (390, 220, 5, max(b, a + 2.0), q("c2", "два разтвора", dt=0.25))], (900, 330), 190, 150, ck=q("c2", "нищо"))
        k = W(T, "c2", "събираме солта"); ctext(cx, "сол", 200, 590, 44, HOTT, ap(t, k))
        for i in range(8): M.grain(cx, 330 + 34 * i + 60 * (i > 2), 575, r=11, k=ap(t, k + 0.2 + 0.08 * i, 0.25))
        ctext(cx, "+", 445, 590, 44, INK, ap(t, k + 0.4)); E(cx, t, "= 8", 710, 592, ap(t, k + 0.9), 48, HOTT)
        k = W(T, "c2", "цялото"); E(cx, t, [("100 g + 200 g", {}), ("= 300 g", {"c": BLUE, "a": ap(t, k + 0.4)})], 470, 676, ap(t, k), 48, BLUE)
        for s, x, u in (("100 g", 140, a - 0.3), ("200 g", 390, max(b, a + 2.0))): ctext(cx, s, x, 292, 40, BLUE, q("c2", "два разтвора") * (1 - ap(t, u)))
        cx.pop_group_to_source(); cx.paint_with_alpha(f)

# ---------- 3. Задача 1 ----------
def s_task1(cx, t, T):
    head(cx); q = w_(t, T); FL = 430; floor(cx, FL); A, B, C = 150, 420, 960; u = W(T, "p2", "а целият") - 0.3
    kr = q("p3", "двайсет и пет")
    mixing(cx, t, FL, [(A, 72, 8, u, q("p1", "сто грама")), (B, 216, 12, u + 1.7, q("p1", "триста"))], (C, 288), 130, 100, d=2.2, ck=q("p1", "каква"), scale=0.8)
    hot = pulse(t, W(T, "p3", "от по-слабия"), 1.2)
    ctext(cx, "100 g", A, 278, 38, BLUE, q("p1", "сто грама") * (1 - 0.75 * ap(t, u))); ctext(cx, "300 g", B, 278, 38 + 14 * hot, BLUE, q("p1", "триста") * max(1 - 0.75 * ap(t, u + 1.7), ap(t, W(T, "p3", "от по-слабия"))))
    tag(cx, A, 195, q("p1", "четирийсет"), "40 %", "", VIOLET, size=40); tag(cx, B, 195, q("p1", "двайсет"), "20 %", "", VIOLET, size=40)
    tag(cx, C + 215, 375, q("p1", "концентрацията"), "25 %" if kr > 0 else "? %", "", M.OK if kr > 0 else VIOLET, size=42, hit=0.6 * pulse(t, W(T, "p3", "двайсет и пет")))
    heap(cx, A - 62, 512, 52, q("p2", "четирийсет")); text(cx, "40 g", A - 24, 512, 46, HOTT, q("p2", "четирийсет"))
    heap(cx, B - 66, 512, 72, q("p2", "шейсет")); text(cx, "60 g", B - 20, 512, 46, HOTT, q("p2", "шейсет")); ctext(cx, "+", 285, 512, 46, INK, q("p2", "общо"))
    k = q("p2", "сто грама"); E(cx, t, [("= 100 g", {"c": HOTT}), ("сол", {"c": HOTT})], 520, 512, k, 46, align="l"); E(cx, t, "400 g", C, 512, q("p2", "четиристотин"), 46, BLUE)
    E(cx, t, [("§100 g|400 g", {}), ("=", {"a": q("p3", "една четвърт")}), ("§1|4", {"a": q("p3", "една четвърт")}), ("= 25 %", {"c": OK, "a": kr})], C, 625, q("p3", "сто от"), 54)
    # скала 20–40
    k = q("p3", "между", 0.6)
    if k > 0:
        x0, x1, y = 130, 630, 625; cx.set_line_cap(1); cx.set_source_rgb(*INK); cx.set_line_width(6); cx.new_path(); cx.move_to(x0, y); cx.line_to(lerp(x0, x1, k), y); cx.stroke()
        for v, wd in ((20, "между двайсет"), (40, "четирийсет")): xx = lerp(x0, x1, (v - 20) / 20); kk = q("p3", wd); cx.set_source_rgba(*INK, kk); cx.move_to(xx, y - 14); cx.line_to(xx, y + 14); cx.stroke(); ctext(cx, "%d %%" % v, xx, y + 56, 38, VIOLET, kk)
        z = W(T, "p3", "по-близо"); m = ease((t - z) / 0.5)
        if m > 0: xx = lerp(x0, x1, 0.25); cx.new_path(); cx.arc(xx, lerp(y - 60, y, m), 15, 0, 2 * math.pi); M._fs(cx, OK, m, 3); ctext(cx, "25 %", xx + 6, y - 26, 38, OK, ap(t, z + 0.3))

# ---------- 4. Типична грешка ----------
def s_error(cx, t, T):
    head(cx); q = w_(t, T); FL = 500; floor(cx, FL)
    x0 = 640; E(cx, t, [("§40 % + 20 %|" + ("2" if t > W(T, "i1", "делят") else " "), {}), ("= 30 %", {"a": q("i1", "трийсет")})], x0, 205, q("i1", "събират"), 60)
    M.strike(cx, 385, 228, 895, 150, q("i1", "нашите", 0.6), 11)
    k = q("i1", "по равно")
    for x, n in ((170, 8), (350, 4)): vessel(cx, x, FL, 104, 150, k, 110, WATER, slots(n, 104, 110))
    ctext(cx, "=", 260, FL - 60, 44, INK, k); check(cx, 430, FL - 70, 50, ap(t, W(T, "i1", "по равно") + 0.35))
    k = q("i1", "нашите")
    vessel(cx, 740, FL, 72, 150, k, 110, WATER, slots(8, 72, 110)); vessel(cx, 1020, FL, 216, 150, k, 110, WATER, slots(12, 216, 110)); ctext(cx, "≠", 845, FL - 50, 56, BAD, k)
    ctext(cx, "100 g", 740, FL - 165, 34, BLUE, k); ctext(cx, "300 g", 1020, FL - 165, 34, BLUE, k)
    k = q("i1", "процентите не"); ctext(cx, "40 % + 20 %", 330, 630, 52, VIOLET, k); M.strike(cx, 165, 635, 495, 590, ap(t, W(T, "i1", "не се събират"), 0.6), 10)
    k = ap(t, W(T, "i1", "събира се вещ")); ctext(cx, "40 g + 60 g", 890, 630, 52, HOTT, k); check(cx, 1080, 610, 50, q("i1", "веществото"))

# ---------- 5 и 6. Задача с уравнение ----------
def three(cx, t, FL, X, wA, wx, k, unit, amt, pct, dots, fill, syr=False, lev=100, h=128):
    """три съда: известен, x, общ; k = появявания (A, x, общ); fill = 0→1 колко е долято"""
    col = (lambda p: drink(p)) if syr else (lambda p: WATER); dc = SYRUP if syr else M.WHITE; ps = [int(p[:2]) / 100 for p in pct]
    vessel(cx, X[0], FL, wA, h, k[0], lev, col(ps[0]), slots(dots[0], wA, lev), dc)
    vessel(cx, X[1], FL, wx, h, k[1], lev * fill, col(ps[1]), slots(dots[1], wx, lev)[:int(dots[1] * fill + 0.01)] if fill > 0.95 else (), dc, dash=fill <= 0)
    wC = wA + wx; vessel(cx, X[2], FL, wC, h, k[2], lev * fill, col(ps[2]), slots(dots[0] + dots[1], wC, lev) if fill > 0.95 else (), dc, dash=fill <= 0)

def s_task2(cx, t, T):
    head(cx); q = w_(t, T); FL = 395; floor(cx, FL); X = (200, 560, 990); u = W(T, "q3", "добавяме"); fill = ease((t - u) / 1.2)
    k = (q("q1", "имаме"), q("q1", "колко"), q("q1", "за да станат"))
    three(cx, t, FL, X, 164, 82, k, "kg", None, ("10", "40", "20"), (4, 8), fill)
    ctext(cx, "4 kg", X[0], 252, 40, BLUE, k[0]); ctext(cx, "2 kg" if fill > 0.5 else "x kg", X[1], 252, 40, VIOLET, q("q2", "хикс")); ctext(cx, "6 kg" if t > W(T, "q4", "сместа") else "(4 + x) kg", X[2], 252, 40, BLUE, q("q2", "четири плюс"))
    for x, s, kk in ((X[0], "10 %", q("q1", "десет")), (X[1], "40 %", q("q1", "четирийсет")), (X[2], "20 %", q("q1", "двайсет"))): tag(cx, x, 178, kk, s, "", VIOLET, size=38)
    y = 478; k1, k2, k3 = q("q2", "нула цяло"), q("q2", "нула цяло", n=2), q("q2", "нула цяло", n=3); ke = q("q3", "равна")
    ctext(cx, "0,4", X[0], y, 54, HOTT, k1); ctext(cx, "0,4x", X[1], y, 54, HOTT, k2); ctext(cx, "0,2(4 + x)", X[2], y, 54, HOTT, k3)
    ctext(cx, "+", 380, y, 54, INK, q("q3", "двата")); ctext(cx, "=", 770, y, 54, INK, ke)
    E(cx, t, "0,2x = 0,4", 380, 566, q("q3", "решаваме"), 50); boxed(cx, t, "x = 2", 380, 662, q("q3", "хикс е две"), 56)
    E(cx, t, [("0,4 + 0,8", {}), ("= 1,2", {"c": HOTT, "a": q("q4", "едно цяло")})], 940, 566, q("q4", "нула цяло"), 48)
    E(cx, t, [("§20|100", {"c": VIOLET}), ("· 6", {"c": BLUE}), ("= 1,2", {"c": HOTT, "a": q("q4", "едно цяло", n=2)})], 940, 655, q("q4", "двайсет процента"), 52); check(cx, 1130, 610, 60, ap(t, W(T, "q4", "едно цяло", 2) + 0.6))

def s_you(cx, t, T):
    head(cx); q = w_(t, T); FL = 395; floor(cx, FL); X = (160, 430, 760); u = W(T, "s2", "добавяме"); fill = ease((t - u) / 1.0)
    k = (q("s1", "имаш"), q("s1", "колко"), q("s1", "за да стане"))
    three(cx, t, FL, X, 156, 78, k, "L", None, ("20", "50", "30"), (0, 0), fill, True)
    ctext(cx, "6 L", X[0], 252, 40, BLUE, k[0]); ctext(cx, "3 L" if fill > 0.5 else "x L", X[1], 252, 40, VIOLET, q("s1", "колко")); ctext(cx, "(6 + x) L", X[2], 252, 40, BLUE, q("s2", "шест плюс"))
    for x, s, kk in ((X[0], "20 %", q("s1", "двайсет")), (X[1], "50 %", q("s1", "петдесет")), (X[2], "30 %", q("s1", "трийсет"))): tag(cx, x, 178, kk, s, "", VIOLET, size=38)
    countdown(cx, t, T["s1"][1], T["s2"][0] - 0.3, ap(t, W(T, "s1", "спри")) * (1 - ap(t, T["s2"][0] - 0.5, 0.4)), 1120, 270, 62)
    y = 478; ctext(cx, "1,2", X[0], y, 54, HOTT, q("s2", "едно цяло")); ctext(cx, "0,5x", X[1], y, 54, HOTT, q("s2", "нула цяло")); k3 = q("s2", "заедно")
    ctext(cx, "+", 295, y, 54, INK, k3); ctext(cx, "=", 580, y, 54, INK, k3); ctext(cx, "0,3(6 + x)", X[2], y, 54, HOTT, q("s2", "нула цяло", n=2))
    E(cx, t, "0,2x = 0,6", 295, 566, q("s2", "оттук"), 50); boxed(cx, t, "x = 3", 295, 662, q("s2", "хикс е три"), 56)
    s = W(T, "s3", "подробно"); M.tablet(cx, 1085, 570, 320, 238, ap(t, T["s3"][0]), [ap(t, s + i * 0.45) for i in range(3)], icon=lambda: vessel(cx, -112, -50, 30, 34, 1, 22, WATER))

# ---------- 7. Край ----------
def s_end(cx, t, T):
    head(cx); q = w_(t, T); FL = 440; floor(cx, FL)
    k = q("x1", "концентрацията"); M.jug(cx, 165, FL, 2, k, k, (0, 1, 2), q("x1", "каква част"), cw=46, ch=44); ctext(cx, "30 %", 165, 505, 50, HOTT, q("x1", "веществото"))
    u = W(T, "x1", "събираме веществото"); mixing(cx, t, FL, [(400, 56, 3, u - 0.4, q("x1", "когато")), (510, 84, 4, u + 1.1, q("x1", "когато", dt=0.2))], (740, 140), 120, 92, d=2.0, ck=q("x1", "когато", dt=0.4))
    k = q("x1", "а не проц"); ctext(cx, "% + %", 560, 505, 50, VIOLET, k); M.strike(cx, 475, 508, 645, 470, ap(t, W(T, "x1", "а не проц") + 0.5), 9)
    vessel(cx, 1090, FL, 150, 170, q("x1", "неизвестно"), 0, dash=True); ctext(cx, "x", 1090, FL - 50, 110, VIOLET, q("x1", "хикс")); ctext(cx, "уравнение", 1090, 500, 46, HOTT, q("x1", "уравнение"))
    ctext(cx, "Сега е твой ред!", 560, 640, 64, VIOLET, q("x1", "сега е", 0.6))
    k = W(T, "x1", "отвори"); M.tablet(cx, 1090, 618, 290, 180, ap(t, k), [ap(t, k + 0.5 + i * 0.35) for i in range(2)], icon=lambda: vessel(cx, -97, -22, 30, 34, 1, 22, WATER))

SCENES = [(["a0"], s_over), (["m1"], s_myth1), (["b1", "b2"], s_why), (["c1", "c2"], s_formula), (["p1", "p2", "p3"], s_task1), (["i1"], s_error),
          (["q1", "q2", "q3", "q4"], s_task2), (["s1", "s2", "s3"], s_you), (["m2"], s_myth2), (["x1"], s_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
