# Филмче „Глаголни времена“ (БЕЛ 7 кл., БГ Учебник, Е9). Изчезналата торта; лентата на времето се пълни с 7-те форми.
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-bel-vremena/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
import engine; _tl = engine.timeline
from engine import *
import film_common
from film_common import *
from lines import LINES
from kitchen import *
film_common.timeline = lambda l, d: _tl(l, d, gap=.45)
SUBJ, TITLE = "Български език · 7. клас", "Глаголни времена"
at, W_ = make_sync(LINES, os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
def go(t, t0, d): return ease((t - t0) / d)
def bub(cx, x, y, w, h, s, k, to, size=30, col=INK, tail="l"): art.say(cx, x, y, w, h, s, k, col, size, tail, to)
COL = {k: v[2] for k, v in TENSE.items()}

# ---------- 1. Кухнята ----------
def handset(cx, x, y, s, a=0.0):
    cx.save(); cx.translate(x, y); cx.rotate(a); cx.scale(s, s); R(cx, -7, -30, 14, 60, BAD, 1, INK, 3, 6); R(cx, -7, -38, 24, 20, BAD, 1, INK, 3, 7); R(cx, -7, 18, 24, 20, BAD, 1, INK, 3, 7); cx.restore()
def scene_open(cx, t, T):
    head(cx); w = lambda s, n=1: W_(T, "a0", s, n); v = lambda s, n=1: W_(T, "a1", s, n)
    R(cx, 0, 106, W, 614, WALL, 1, None); [R(cx, i, 106, 3, 614, (.96, .88, .72), 1, None) for i in range(0, W, 64)]
    A = (w("„ще я") - .1, w("„ям я") - .1, w("„изя́дох") - .1); on = pop(t, A[0] - .3, .7)
    c0 = pop(t, w("торта") - .2); Y = 330
    # преди отговорите: тортата в средата
    cake(cx, 640, lerp(470, 470, on), 250, c0 * (1 - on), 1)
    # мама в службата
    m = pop(t, w("мама") - .1); call = pop(t, w("звъни") - .1)
    if m > 0:
        cx.save(); cx.new_path(); cx.arc(160, 226, 106, 0, TAU); cx.clip(); R(cx, 40, 110, 240, 240, (.80, .88, .94), m, None); R(cx, 64, 140, 60, 60, WHITE, m, INK, 3); hap = "open" if w("„какво") < t < A[0] else "happy" if A[0] < t < A[2] else "frown" if t > A[2] + .5 else "neutral"
        art.person(cx, 160, 372, .92, m, MOM, hap, look=(5, 0)); (handset(cx, 206, 220, .8, .12) if call > .5 else None); cx.restore(); C(cx, 160, 226, 106, None, m, INK, 5)
        text(cx, "мама, на работа", 160, 362, 24, INK, m * (1 - on), "c")
    k = pop(t, w("братчето") - .2)
    if k > 0:
        cx.save(); cx.new_path(); cx.arc(1120, 226, 106, 0, TAU); cx.clip(); R(cx, 1000, 110, 240, 240, (1, .90, .72), k, None); kid(cx, 1120, 372, .92, k, "open" if any(a < t < a + 1 for a in A) else "smile", cream=t > A[1], look=(-5, 0)); handset(cx, 1072, 220, .8, 3.02); cx.restore(); C(cx, 1120, 226, 106, None, k, INK, 5)
    ring = call * (1 - pop(t, w("„какво") - .3))
    if ring > 0 and k < 1: phone(cx, 900, 230, .9, ring, ring, t)
    b = pop(t, w("„какво") - .1); bub(cx, 330, 130, 440, 78, "Какво става с тортата?", b, None, 33); P(cx, [(331, 156), (276, 196), (331, 184)], WHITE, b, (.28, .33, .42), 3.5, False)
    for i, (s, key, left, lab, w1) in enumerate((("Ще я изям.", "bad", 1, "още е цяла", "цяла"), ("Ям я.", "seg", .5, "има надежда", "надежда"), ("Изядох я.", "sv", 0, "няма я", "вече"))):
        q = pop(t, A[i]); x = 230 + i * 410
        if q <= 0: continue
        R(cx, x - 190, 372, 380, 326, WHITE, q, COL[key], 5, 24); cake(cx, x, 604, 190, q, left); pill(cx, s, x, 412, COL[key], q, 36); text(cx, lab, x, 676, 30, COL[key], pop(t, w(w1) - .1), "c")
    z = pop(t, w("времето") - .1); pill(cx, "времето на глагола", 640, 282, VIOLET, z, 36)
    mv = pop(t, T["a1"][0] - .2, .5)
    if mv > 0: group(cx, mv, lambda: nine(cx, t, v))
def nine(cx, t, v):
    head(cx, "Девет времена"); R(cx, 0, 106, W, 614, PAPER, 1, None); order = ["pred", "nesv", "sv", "bmin", "neop", "seg", "bad"]; m = go(t, v("на една") - .1, 1.5)
    C(cx, 640, 330, 196, WHITE, 1 - m, INK, 4); a0 = -math.pi / 2; P(cx, [(60, 590), (1210, 590)], None, m, INK, 6, False); P(cx, [(1236, 590), (1210, 577), (1210, 603)], INK, m)
    for i in range(9):
        k = pop(t, v("девет") - .7 + .12 * i, .3); hot = pop(t, v("седемте") - .1 + .07 * i, .3) if i < 7 else 0
        if k <= 0: continue
        a = a0 + TAU * (i + .5) / 9; x, y = 640 + (8 + 22 * hot) * math.cos(a), 330 + (8 + 22 * hot) * math.sin(a); rot = a; z = 1
        if i < 7: X = 130 + i * 170; x, y = lerp(x, X, m), lerp(y, 556, m); rot = lerp(a, -math.pi / 2, m); z = lerp(1, .62, m)
        al = k * (1 if i < 7 else 1 - m); c = mix((.97, .90, .78), COL[order[i]], hot * .85) if i < 7 else (.97, .90, .78)
        cx.save(); cx.translate(x, y); cx.rotate(rot); cx.scale(z * back(k), z * back(k)); d = math.pi / 9
        cx.new_path(); cx.move_to(0, 0); cx.arc(0, 0, 170, -d, d); cx.close_path(); cx.set_source_rgba(*c, al); cx.fill_preserve(); cx.set_source_rgba(*INK, al); cx.set_line_width(3); cx.stroke(); C(cx, 142, 0, 15, PINK, al, INK, 2); cx.restore()
    text(cx, "9", 960, 370, 130, INK, pop(t, v("девет") - .1) * (1 - m), "c"); text(cx, "7", 1090, 370, 130, ACCENT, pop(t, v("седемте") - .1) * (1 - m), "c")
    q = pop(t, v("различаваме") - .5); text(cx, "Днес: 7 времена на една линия", 640, 250, 46, INK, q, "c")

# ---------- 2. Любопитно ----------
PX, PY, PW, PH = 60, 146, 800, 500
def old(cx, t, T, m, col=0, fire=-1, title="Любопитно"):
    head(cx, title); frame_photo(cx, PX, PY, PW, PH); uprising(cx, PX, PY, PW, PH, t, col, fire); w = lambda s, n=1: W_(T, m, s, n)
    text(cx, "1876", 1080, 250, 84, INK, pop(t, w("осемстотин") - .3), "c"); k = pop(t, w("избухва") - .1); pill(cx, "избухва", 1080, 330, COL["seg"], k, 46); text(cx, "сегашно време", 1080, 396, 28, COL["seg"], pop(t, w("избухва") + .7) if m == "m1" else k, "c")
def scene_m1(cx, t, T):
    old(cx, t, T, "m1"); k = pop(t, W_(T, "m1", "защо") - .1); text(cx, "защо?", 1080, 540, 84 + 5 * math.sin(t * 2.2), VIOLET, k, "c")
def scene_m2(cx, t, T):
    w = lambda s, n=1: W_(T, "m2", s, n); f = w("оживява");
    live = go(t, f - .1, 1.2); fire = t - f - 1.0 if t > f + 1.0 else -1
    head(cx, "Любопитно"); j = pop(t, w("същото") - .1, .8); r = 1 - j; pw, ph, py = lerp(PW, 610, j), lerp(PH, 381, j), lerp(PY, 206, j); frame_photo(cx, PX, py, pw, ph); uprising(cx, PX, py, pw, ph, max(0, t - f), live, fire)
    text(cx, "1876", 1080, 250, 84, INK, pop(t, w("осемстотин") - .3) * r, "c"); pill(cx, "избухва", 1080, 330, COL["seg"], pop(t, w("избухва") - .1) * r, 46)
    text(cx, "защо?", 1080, 540, 84, VIOLET, pop(t, w("защо") - .1) * (1 - pop(t, w("защото") - .1)), "c")
    h = pop(t, w("историческо") - .5) * r; text(cx, "сегашно", 1080, 440, 40, COL["seg"], h, "c"); text(cx, "историческо време", 1080, 490, 36, COL["seg"], h, "c")
    if j > 0: group(cx, j, lambda: (classroom(cx, 750, 196, 490, 400, t, go(t, w("влиза") - .1, 1.8)), pill(cx, "влиза", 995, 650, COL["seg"], pop(t, w("влиза") - .05), 40), text(cx, "виц", 995, 172, 34, INK, 1, "c")))

# ---------- 3. Моментът на говорене ----------
def scene_now(cx, t, T):
    head(cx, "Моментът на говорене"); w = lambda s, n=1: W_(T, "b1", s, n); v = lambda s, n=1: W_(T, "b2", s, n)
    a, b = pop(t, w("преди") - .2, .8), pop(t, w("след") - .2, .8)
    R(cx, 0, 106, NOW - 150, 470, (.93, .88, .80), a, None); R(cx, NOW + 150, 106, W, 470, (.86, .93, 1), b, None)
    dim = 1 - .75 * pop(t, T["b2"][0] - .2); text(cx, "минало", 380, 350, 76, (.55, .40, .24), a, "c"); arrow(cx, 640, 400, 160, 400, a, (.55, .40, .24), 8); text(cx, "бъдеще", 1168, 186, 40, BLUE, b, "c")
    s = pop(t, w("моме́нта") - .3); strip(cx, {"seg": pop(t, v("сега́шно") - .3), "bad": pop(t, v("бъ́деще") - .3)}, k=s)
    talk = w("казваш") - .1 < t < T["b1"][1] or t > T["b2"][0]
    e = "open" if talk and int(t * 5) % 2 else "smile"; kid(cx, NOW, 492, .92, pop(t, .5), e, look=(0, 0), arms={"r": dict(hand=(54, -108))} if t > v("ям я") - .3 else None)
    ka = pop(t, v("ям я") - .2); apple(cx, NOW + 60, 372, 25, ka); bub(cx, NOW - 118, 122, 236, 72, "Ям ябълка." if t > T["b2"][0] else "…", pop(t, w("мигът") - .1), (NOW + 4, 262), 30)
    q = pop(t, v("довечера") - .1); n = pop(t, v("откаже") - .3)
    if q > 0: art.dream(cx, 1058, 214, 214, 156, (NOW + 80, 330), q, BLUE); cake(cx, 1165, 340, 100, q, 1); cx.set_line_cap(1); P(cx, [(1110, 350), (1220, 246)], None, n, BAD, 9, False)
    text(cx, "ще ям", 1165, 414, 34, COL["bad"], q, "c"); text(cx, "няма да ям", 1165, 470, 34, BAD, pop(t, v("няма") - .1), "c")

# ---------- 4. Сцени с двойни картини върху лентата ----------
BASE = {"seg": 1, "bad": 1}
def panel(cx, x, k, col):
    if k > 0: R(cx, x, 126, 580, 426, WHITE, k, col, 5, 24)
def scene_c(cx, t, T):
    head(cx, "Минало свършено и несвършено"); w = lambda s, n=1: W_(T, "c1", s, n); v = lambda s, n=1: W_(T, "c2", s, n)
    k1 = pop(t, w("повече") - .3); hint = pop(t, w("изя́дох") - .5); k2 = pop(t, T["c2"][0] - .2); sv, ns = pop(t, w("ми́нало", 1 + 1) - .1), pop(t, v("ми́нало") - .1)
    text(cx, "За миналото: 5 времена", 640, 340, 54, INK, k1 * (1 - hint), "c")
    if hint > 0:
        panel(cx, 40, hint, COL["sv"]); left = 1 - go(t, w("действието") - .1, 1.5); cake(cx, 250, 440, 210, hint, left); kid(cx, 480, 452, .80, hint, "smile" if left > .5 else "happy", look=(-5, 2))
        pill(cx, "Изядох тортата.", 330, 172, COL["sv"], hint, 34); text(cx, "приключило", 250, 520, 34, COL["sv"], pop(t, w("приключило") - .1), "c"); check(cx, 372, 510, 26, pop(t, w("приключило") + .3), COL["sv"])
    if k2 > 0:
        panel(cx, 660, k2, COL["nesv"]); r = pop(t, v("телефо́нът") - .1) * (1 - pop(t, v("ядя́х") + 1.6)); cake(cx, 905, 440, 200, k2, .5); kid(cx, 1120, 452, .80, k2, "open" if r > .4 else "neutral", look=(-5, 2), arms={"l": dict(hand=(-62, -74))}); phone(cx, 748, 272, .85, k2, r, t)
        pill(cx, "Телефонът звънна, аз ядях.", 950, 172, COL["nesv"], pop(t, v("когато")), 32); text(cx, "продължавало", 950, 520, 34, COL["nesv"], pop(t, v("продължа́вало") - .1), "c")
        text(cx, "?", 1012, 418, 64, COL["nesv"], pop(t, v("не е") - .1), "c")
    strip(cx, {**BASE, "sv": sv, "nesv": ns})
def scene_d(cx, t, T):
    head(cx, "Неопределено и предварително"); w = lambda s, n=1: W_(T, "d1", s, n); v = lambda s, n=1: W_(T, "d2", s, n); k = pop(t, .3); k2 = pop(t, T["d2"][0] - .2)
    panel(cx, 40, k, COL["neop"]); pill(cx, "Изял съм тортата.", 330, 172, COL["neop"], k, 34); q = pop(t, w("кога") - .1); art.clock(cx, 150, 340, 52, q, 4, 10); cx.set_line_cap(1); P(cx, [(104, 390), (196, 286)], None, pop(t, w("не се") - .1), BAD, 8, False)
    text(cx, "кога?", 150, 450, 30, MUTED, q, "c"); plate(cx, 400, 386, 250, k, True); z = pop(t, w("резултатът") - .2); lens(cx, 400, 356, 74, z); text(cx, "важен е резултатът", 380, 526, 32, COL["neop"], z, "c")
    if k2 > 0:
        panel(cx, 660, k2, COL["pred"]); pill(cx, "Когато мама влезе, бях изял…", 950, 172, COL["pred"], k2, 31)
        a = pop(t, v("първо") - .1); b = pop(t, v("чак") - .1); m0 = pop(t, v("мама") - .1)
        plate(cx, 790, 430, 180, k2, True); kid(cx, 905, 446, .62, k2, "happy", look=(5, 0)); R(cx, 1070, 236, 120, 250, (.30, .24, .22), k2, INK, 4)
        art.person(cx, 1130, 438, .66, m0, MOM, "open", look=(-5, 0)); R(cx, 1070, 236, 24, 250, (.62, .42, .27), k2, INK, 4)
        for x, n, kk in ((790, "1", a), (1130, "2", b)): C(cx, x, 520, 23, COL["pred"], kk, INK, 3); text(cx, n, x, 531, 32, WHITE, kk, "c")
        arrow(cx, 830, 520, 1088, 520, b, COL["pred"], 6)
    strip(cx, {**BASE, "sv": 1, "nesv": 1, "neop": pop(t, w("ми́нало") - .1), "pred": pop(t, v("предвари́телно") - .4)})
def scene_e(cx, t, T):
    head(cx, "Бъдеще време в миналото"); w = lambda s, n=1: W_(T, "e1", s, n); k = pop(t, .3); R(cx, 0, 106, W, 470, WALL, 1, None)
    kid(cx, 250, 480, 1.05, k, "smile" if t < w("не са") else "sulk", look=(5, -3), arms={"r": dict(hand=(104, -80))}); b = pop(t, w("щях") - .1); bub(cx, 90, 126, 420, 78, "Щях да ти оставя парче!", b, (255, 236), 31)
    d = pop(t, w("парче́") - .2); n = pop(t, w("не са") - .2)
    if d > 0:
        art.dream(cx, 560, 190, 330, 290, (330, 300), d, COL["bmin"]); plate(cx, 725, 420, 200, d * (1 - .6 * n)); slice_(cx, 725, 412, 1.5, d * (1 - n), True); text(cx, "за мама", 725, 250, 34, COL["bmin"], d, "c")
        [C(cx, 725 + x, 412 + y, 4, CHOC, n, None) for x, y in ((-30, 0), (10, 6), (36, -3))]
    p = pop(t, w("тепъ́рва") - .2); text(cx, "тепърва предстои", 1080, 330, 36, COL["bmin"], p, "c"); arrow(cx, 950, 370, 1200, 370, p, COL["bmin"], 7); text(cx, "и не стана", 1080, 440, 36, BAD, n, "c")
    strip(cx, {**BASE, "sv": 1, "nesv": 1, "neop": 1, "pred": 1, "bmin": pop(t, w("бъ́деще") - .1)})

# ---------- 5. Проверките ----------
def scene_f(cx, t, T):
    head(cx, "Две бързи проверки"); w = lambda s, n=1: W_(T, "f1", s, n); v = lambda s, n=1: W_(T, "f2", s, n); sw = pop(t, T["f2"][0] - .2, .6)
    if sw < 1:
        k = pop(t, w("ми́нало") - .1); q = pop(t, w("„често“") - .1); A, B = go(t, w("„често", 2) - .1, .9), go(t, w("„често", 3) - .1, .9); bounce = 26 * abs(math.sin(min(1, max(0, (t - w("„често", 3) - .8) / .7)) * math.pi))
        for y, s, key in ((170, "ядях торта", "nesv"), (400, "изядох торта", "sv")): art.puzzle(cx, 620, y, 420, 130, COL[key], k, knob=None, notch="l" if key == "nesv" else None, r=26); text(cx, s, 836, y + 82, 46, COL[key], k, "c")
        art.puzzle(cx, lerp(90, 392, A), 170, 228, 130, ACCENT, q, knob="r", r=26); text(cx, "често", lerp(90, 392, A) + 110, 252, 46, ACCENT, q, "c")
        X = lerp(90, 362, B) - bounce * 2.2 * (B >= 1); art.puzzle(cx, X, 400, 228, 130, ACCENT, q, knob="r", r=26); text(cx, "често", X + 110, 482, 46, ACCENT, q, "c")
        a, b = pop(t, w("звучи") - .1), pop(t, w("не звучи") - .1); check(cx, 1080, 240, 60, a, OK); text(cx, "несвършено", 836, 344, 32, COL["nesv"], pop(t, w("значи") + .2), "c")
        cx.set_line_cap(1); P(cx, [(1086, 440), (1138, 492)], None, b, BAD, 11, False); P(cx, [(1138, 440), (1086, 492)], None, b, BAD, 11, False); text(cx, "свършено", 836, 574, 32, COL["sv"], pop(t, w("значи", 2) + .2), "c")
    if sw > 0: group(cx, sw, lambda: she(cx, t, v))
def she(cx, t, v):
    R(cx, 0, 106, W, 614, PAPER, 1, None); Q = [("„ти“", "ти", 190), ("„той“", "той", 490), ("„тя“", "тя", 790), ("„то“", "то", 1090)]; ks = [pop(t, v(a) - .1) for a, _, _ in Q]
    e = pop(t, v("погледнеш") - .1) * (1 - ks[0])
    if e > 0:
        z = 120; a1, a2 = text_w(cx, "яде", z), text_w(cx, "ше", z); x0 = 640 - (a1 + a2) / 2; g = pop(t, v("края") - .1) * e; text(cx, "яде", x0, 420, z, INK, e); R(cx, x0 + a1 - 4, 320, a2 + 14, 130, None, e, COL["nesv"], 5, 16); text(cx, "?", x0 + a1 + a2 / 2, 420, z, COL["nesv"], e, "c"); lens(cx, x0 + a1 + a2 / 2, 384, 104, g)
    art.person(cx, 70, 505, .74, ks[0], art.GRANDPA, "open", arms={"r": dict(hand=(82, -96))}); kid(cx, 200, 505, .74, ks[0], "neutral", look=(-5, 0)); kid(cx, 490, 505, .74, ks[1], "neutral")
    art.person(cx, 790, 512, .74, ks[2], SIS, "neutral"); kid(cx, 1090, 528, .50, ks[3], "happy", cream=False)
    for i, (_, s, x) in enumerate(Q):
        pill(cx, s, x + (10 if i == 0 else 0), 286, INK, ks[i], 38); kk = pop(t, v(s + " яде́ше") - .1); z = 54; a1, a2 = text_w(cx, "яде", z), text_w(cx, "ше", z); x0 = x - (a1 + a2) / 2
        R(cx, x0 + a1 - 4, 602, a2 + 10, 64, COL["nesv"], kk, None, 0, 10); text(cx, "яде", x0, 650, z, INK, kk); text(cx, "ше", x0 + a1, 650, z, WHITE, kk)
    pill(cx, "-ше", 640, 190, COL["nesv"], pop(t, v("„ше“") - .1), 60)

# ---------- 6. Опитай сам ----------
def scene_s(cx, t, T):
    head(cx, "Опитай сам"); w = lambda s, n=1: W_(T, "s1", s, n); v = lambda s, n=1: W_(T, "s2", s, n); R(cx, 0, 106, W, 614, (.90, .94, .90), 1, None); R(cx, 0, 560, W, 160, (.80, .64, .46), 1, None)
    R(cx, 70, 210, 150, 350, (.30, .24, .22), 1, INK, 4); kk = go(t, w("вля́зох") - .3, 1.0); art.person(cx, lerp(150, 290, kk), 490, .84, min(1, kk * 4), art.FRIEND, "smile", look=(5, 0)); R(cx, 70, 210, 28, 350, (.62, .42, .27), 1, INK, 4)
    for x0, x1 in ((880, 840), (1040, 1080)): P(cx, [(x0, 290), (x1, 600)], None, 1, INK, 13, False); P(cx, [(x0, 290), (x1, 600)], None, 1, WOOD, 8, False)
    R(cx, 850, 270, 220, 200, WHITE, 1, INK, 4); p = min(1, max(0, (t - w("сестра")) / 3)); 
    if p > 0: art.sun(cx, 1025, 310, 14 * min(1, p * 3), 1, 0); R(cx, 890, 390, 90 * p, 60, (.96, .80, .55), 1, INK, 3); (P(cx, [(880, 390), (935, 345), (990, 390)], BAD, 1) if p > .7 else None)
    osc = 10 * math.sin(t * 5) if w("сестра") < t < T["s1"][1] else 0; art.person(cx, 760, 500, .95, 1, SIS, "smile", look=(5, 0), arms={"r": dict(hand=(96, -128 + osc))}); P(cx, [(760 + 91, 378 + osc * .95), (878, 366 + osc * .95)], None, 1, ACCENT, 7, False)
    k = pop(t, w("„когато") - .1); an = pop(t, T["s2"][0]); R(cx, 210, 122, 860, 74, WHITE, k, INK, 3, 18); s = 38; x = 240
    for word, kind in (("Когато ", 0), ("влязох", 1), (", сестра ми ", 0), ("рисува", 2), ("ше", 3), (".", 0)):
        ww = text_w(cx, word, s); hot = pop(t, v("ше") - .1) if kind == 3 else 0
        if hot: R(cx, x - 2, 134, ww + 4, 50, COL["nesv"], hot, None, 0, 8)
        c = INK if kind == 0 else mix(mix(INK, VIOLET, pop(t, w("кой") - .1)), COL["sv"] if kind == 1 else COL["nesv"], pop(t, v("вля́зох") - .1) if kind == 1 else an); c = mix(c, WHITE, hot); text(cx, word, x, 172, s, c, k); x += ww
    countdown(cx, t, T["s1"][1], T["s2"][0], pop(t, w("спри") - .1) * (1 - an), 1180, 640, 44)
    pill(cx, "продължавало", 760, 650, COL["nesv"], pop(t, v("продължа́вало") - .1), 34); pill(cx, "свършено", 290, 650, COL["sv"], pop(t, v("свъ́ршено") - .1), 34)

# ---------- 7. Преговор ----------
def scene_x(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); v = lambda s, n=1: W_(T, "x2", s, n); m = pop(t, T["x2"][0] - .3, .6)
    if m < 1:
        A = [w("сега́шно") - .1, w("бъ́деще") - .1]; five = w("цели пет") - .1; ks = {"seg": pop(t, A[0]), "bad": pop(t, A[1])}; [ks.__setitem__(s, pop(t, five + .16 * i)) for i, s in enumerate(("pred", "nesv", "sv", "bmin", "neop"))]
        seq = [("sv", "приключило", "приключило"), ("nesv", "продължа́вало", "продължавало"), ("neop", "резулта", "резултат"), ("pred", "първо", "станало първо"), ("bmin", "предстоя́ло", "предстояло")]
        hot = None
        for s, wd, _ in seq:
            if t > w(wd) - .15: hot = s
        kid(cx, NOW, 330, .62, pop(t, w("моме́нта") - .2), "open" if t < w("говорене") + .8 else "smile"); text(cx, "говоря", NOW + 58, 250, 28, INK, pop(t, w("гово́рене") - .1)); cx.set_dash([8, 8]); P(cx, [(NOW, 396), (NOW, 560)], None, pop(t, w("гово́рене") - .1), MUTED, 3, False); cx.set_dash([])
        for s, wd, lab in seq:
            kk = pop(t, w(wd) - .1); x = TENSE[s][1]; y = {"pred": 440, "nesv": 200, "sv": 440, "bmin": 200, "neop": 440}[s]
            if kk <= 0: continue
            scaled(cx, x, y, back(kk), lambda s=s: icon(cx, s)); text(cx, lab, x, y + 74, 24, COL[s], kk, "c"); P(cx, [(x, y + 88), (x, 576)], None, kk * .5, COL[s], 3, False)
        strip(cx, ks, hot=hot)
    if m > 0: group(cx, m, lambda: finale(cx, t, v))
def icon(cx, s):
    if s == "sv": plate(cx, 0, 10, 110, 1, True); check(cx, -14, -30, 30, 1, COL["sv"])
    elif s == "nesv": cake(cx, 0, 24, 90, 1, .5); text(cx, "…", 24, 6, 44, COL["nesv"])
    elif s == "neop": plate(cx, 0, 12, 110, 1, True); lens(cx, 0, 0, 34, 1)
    elif s == "pred": text(cx, "1", -40, 30, 74, COL["pred"], 1, "c"); arrow(cx, -8, 4, 40, 4, 1, COL["pred"], 6); text(cx, "2", 58, 22, 44, MUTED, 1, "c")
    else: slice_(cx, 0, 34, .9, 1, True)
def finale(cx, t, v):
    kitchen(cx); table(cx); plate(cx, 650, 482, 210, 1, True); ghost(cx, 650, 470, 150, 1); s = v("намери")
    art.person(cx, 330, 498, .9, 1, art.GRANDPA, "neutral", look=(4, 0)); art.person(cx, 950, 498, .9, 1, SIS, "neutral", look=(-4, 0)); kid(cx, 1120, 506, .84, 1, "neutral", look=(-5, 0))
    x = lerp(330, 1120, go(t, s - .2, 2.2)); lens(cx, x, 350, 74, pop(t, s - .3)); [text(cx, "?", a, 246, 60, VIOLET, pop(t, s + .2 + i * .3), "c") for i, a in enumerate((330, 950, 1120))]
    k = pop(t, v("тортата")); R(cx, 340, 618, 600, 78, VIOLET, k, None, 0, 22); text(cx, "Сега: „Оживи урока“", 640, 672, 44, WHITE, k, "c")

SCENES = [(["a0", "a1"], scene_open), (["m1"], scene_m1), (["b1", "b2"], scene_now), (["c1", "c2"], scene_c), (["d1", "d2"], scene_d), (["e1"], scene_e), (["f1", "f2"], scene_f), (["s1", "s2"], scene_s), (["m2"], scene_m2), (["x1", "x2"], scene_x)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
