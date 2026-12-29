# Филмче „Will I be able to touch a spider?“ (английски 7 кл., Live Beat 4c). Влакче от думи: сменя се само вагонът „be“, „able to“ е вечно същият.
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-english-u4c-be-able/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
import engine; _tl = engine.timeline
from engine import *
import film_common
from film_common import *
from lines import LINES
from zoo import *
film_common.timeline = lambda l, d: _tl(l, d, gap=.45)
SUBJ, TITLE = "Английски език · 7. клас · Unit 4c", "Will I be able to touch a spider?"
at, W_ = make_sync(LINES, os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
def go(t, t0, d): return ease((t - t0) / d)
def wf(T, k): return lambda s, n=1: W_(T, k, s, n)
def bgt(cx, s, x, y, k, size=30): text(cx, s, x, y, size, MUTED, k, "c")
def bub(cx, x, y, w, h, s, k, to, size=32, tail="l"): art.say(cx, x, y, w, h, s, k, INK, size, tail, to)

# ---------- 1 ----------
def scene_open(cx, t, T):
    head(cx); w, v = wf(T, "a0"), wf(T, "a1"); room(cx); art.window(cx, 960, 170, 170, 140, 1)
    ph = pop(t, w("паяк") - .3); j = go(t, w("скача") - .1, .5); z = pop(t, w("зоопа́рка") - .3); chair(cx, 430, 640)
    photo(cx, 760, lerp(300, 420, go(t, w("паяк") - .3, .5)), 1.05, ph * (1 - z), .12)
    y = lerp(560, 466, j) - 70 * math.sin(math.pi * j); art.person(cx, lerp(330, 425, j), y, .95, pop(t, w("сам") - .3), SAM, "open" if .02 < j and t < w("утре") else "think" if j > 0 else "smile", look=(5, 0), arms={"r": dict(hand=(66, -140)), "l": dict(hand=(-66, -140))} if 0 < j and t < w("утре") else None)
    if z > 0:
        P(cx, [(700, 576), (700, 300), (1200, 300), (1200, 576)], (.70, .84, .70), z, INK, 4); P(cx, [(680, 304), (950, 214), (1220, 304)], (.42, .60, .42), z, INK, 4); text(cx, "ZOO", 950, 284, 48, WHITE, z, "c"); tank(cx, 800, 372, 300, 190, z); spider(cx, 960, 500, .72, z, t)
    bub(cx, 120, 122, 560, 76, "Will I be able to touch a spider?", pop(t, w("will") - .1), (430, 232), 32); bgt(cx, "Ще мога ли да пипна паяк?", 400, 696, pop(t, w("ще мога") - .1), 32)
    mv = pop(t, T["a1"][0] - .2, .5)
    if mv > 0:
        def plan():
            R(cx, 0, 106, W, 614, PAPER, 1, None); a, b, c, d = pop(t, v("„мога“") - .1), pop(t, v("бъ́деще") - .1), pop(t, v("ми́нало") - .1), pop(t, v("can") - .1)
            text(cx, "мога", 640, 270, 90, INK, a, "c"); arrow(cx, 760, 320, 930, 390, b, WILL, 8); pill(cx, "бъдеще", 1010, 420, WILL, b, 40); arrow(cx, 520, 320, 350, 390, c, PAST, 8); pill(cx, "минало", 270, 420, PAST, c, 40); pill(cx, "can", 640, 420, MUTED, d, 40); bgt(cx, "не стига", 640, 484, d); e = pop(t, v("дума in") - .1); pill(cx, "глагол + in", 640, 610, PERF, e, 44)
        group(cx, mv, plan)

# ---------- 2. Любопитно ----------
def claim(cx, t, w):
    room(cx, (.93, .90, .84)); a = pop(t, w("човек") - .1); b = pop(t, w("паяк") - .2); c = pop(t, w("след няколко") - .1); d = pop(t, w("погали") - .3); sh = 3 * math.sin(t * 34) * (b > .5)
    art.person(cx, 170 + sh, 500, .9, a, SAM, "open" if b > .5 else "neutral", look=(5, 0), arms={"l": dict(hand=(-30, -150)), "r": dict(hand=(64, -140))} if b > .5 else None); photo(cx, 350, 330, .95, b)
    art.clock(cx, 560, 300, 54, c, 3, 0); arrow(cx, 480, 420, 650, 420, c, INK, 8); text(cx, "няколко часа", 565, 482, 28, INK, c, "c")
    art.person(cx, 790, 500, .9, d, SAM, "happy", look=(5, 2), arms={"r": dict(hand=(94, -52))}); R(cx, 860, 520, 250, 20, WOOD, d, INK, 3, 6); [R(cx, x, 540, 14, 60, WOOD, d, INK, 3) for x in (880, 1076)]; spider(cx, 975, 484, .85, d, t)
def how(cx, t, t0, k=1): text(cx, "как става?", 565, 660, 60 + 4 * math.sin(t * 2.2), VIOLET, pop(t, t0) * k, "c")
def scene_myth(cx, t, T): head(cx, "Любопитно"); w = wf(T, "m1"); claim(cx, t, w); how(cx, t, w("как мислиш") - .1)
def scene_fact(cx, t, T):
    w = wf(T, "m2"); f = w("тайната") - .1
    if t < w("чика́го") - .3: head(cx, "Любопитно"); claim(cx, t, w); how(cx, t, w("погали"), 1 - pop(t, f)); pill(cx, "малки стъпки", 565, 650, OK, pop(t, w("малките") - .1), 46); return
    head(cx, "Любопитно"); room(cx, (.88, .93, .95)); k = pop(t, w("чика́го") - .1); s1, s2, s3 = go(t, w("стъпка") - .1, .8), go(t, w("стъпка", 2) - .1, .8), go(t, w("след два") + .2, 1.2); p = (s1 + s2 + s3) / 3
    x = lerp(300, 852, p); touch = pop(t, w("докосват") - .3); half = pop(t, w("половин") - .1); art.person(cx, 110, 500, .84, k, PSY, "smile", look=(5, 0))
    art.person(cx, x, 500 - 5 * abs(math.sin(p * 20)) * (0 < p < 1), .88, k, LEA, "open" if p < .3 else "neutral" if p < .95 else "happy", look=(5, 0), arms={"r": dict(hand=(92, -58))} if touch > .5 else None)
    R(cx, 900, 520, 280, 20, WOOD, k, INK, 3, 6); [R(cx, a, 540, 14, 60, WOOD, k, INK, 3) for a in (922, 1144)]; spider(cx, 1030, 484, .92, k, t); (tank(cx, 890, 386, 290, 134, k * (1 - s3)) if s3 < 1 else None); text(cx, "Флорънс", 1035, 640, 28, INK, k, "c")
    text(cx, "Чикаго · 12 души", 330, 160, 36, INK, k, "c"); m = pop(t, w("три") - .2) * (1 - pop(t, w("докосват")))
    if m > 0: P(cx, [(x + 40, 640), (890, 640)], None, m, BAD, 5, False); [P(cx, [(a, 628), (a, 652)], None, m, BAD, 5, False) for a in (x + 40, 890)]; text(cx, "3 метра" if p < .02 else "", (x + 930) / 2, 624, 34, BAD, m, "c")
    art.clock(cx, 700, 172, 42, pop(t, w("след два") - .1), 3, 0); text(cx, "2–3 часа", 820, 184, 34, INK, pop(t, w("след два") - .1), "c")
    train(cx, 246, [("They", INK, 1), ("were", BE, 1), ("able to", ABLE, 1), ("touch", (.40, .44, .54), 1), ("a spider!", (.40, .44, .54), 1)], pop(t, w("they") - .1), 34, 560); pill(cx, "след половин година: пак!", 640, 684, OK, half, 32)

# ---------- 3. can и be able to ----------
def sea(cx, x, y, w, h, k, t, body=True):
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 22); cx.clip(); R(cx, x, y, w, h, (.80, .92, 1), k, None); art.sun(cx, x + w - 70, y + 54, 24, k, 0); yy = y + h * .56
    if body: art.person(cx, x + w * .45, yy + 42 + 3 * math.sin(t * 2.4), .8, k, SAM, "happy", legs=False, arms={"r": dict(hand=(114, -150 + 18 * math.sin(t * 2.4))), "l": dict(hand=(-114, -120 - 18 * math.sin(t * 2.4)))})
    P(cx, [(x - 10, y + h + 10)] + [(x + i * 14, yy + 6 * math.sin(i * .7 + t * 2)) for i in range(int(w / 14) + 2)] + [(x + w + 10, y + h + 10)], (.22, .56, .84), .94 * k, None); cx.restore(); R(cx, x, y, w, h, None, k, INK, 4, 22)
def scene_can(cx, t, T):
    head(cx, "can → be able to"); w, v = wf(T, "b1"), wf(T, "b2"); G = (.40, .44, .54); a = pop(t, w("can") - .1); sea(cx, 60, 130, 420, 250, pop(t, w("i can") - .1), t); text(cx, "сега", 600, 190, 34, MUTED, a); train(cx, 250, [("I", INK, 1), ("can", BE, 1), ("swim", G, 1)], pop(t, w("i can") - .1) if t > w("i can") - .1 else a * 0, 42, 860); pill(cx, "can", 860, 250, BE, a * (1 - pop(t, w("i can") - .1)), 44); bgt(cx, "Мога да плувам.", 860, 344, pop(t, w("мога да") - .1), 30)
    f = pop(t, w("бъ́деще") - .1); text(cx, "бъдеще", 80, 470, 34, MUTED, f); q = pop(t, w("will can") - .3); u = pop(t, T["b2"][0] - .1); sl = go(t, w("will can") - .2, .5); al = q * (1 - u); yb = 480
    if al > 0: d = 26 * abs(math.sin(min(1, max(0, (t - w("will can") - .3) / .8)) * TAU)); train(cx, yb, [("will", WILL, 1)], al, 46, 480 - d); train(cx, yb, [("can", BE, 1)], al, 46, 480 + lerp(420, 140, sl) + d); wrong(cx, 930, yb, pop(t, w("will can") + .3) * (1 - u), 32)
    if u > 0:
        e = pop(t, v("be able") - .1); text(cx, "am", 0, 0, 1, INK, 0); y = 500; bgt(cx, "мога, в състояние съм", 800, 600, pop(t, v("мога") - .1), 32); i = pop(t, v("i am") - .1); train(cx, y, [("I", INK, i), ("am" if i > .5 else "be", BE, 1), ("able to", ABLE, 1), ("swim", G, i)], e, 46, 760); bgt(cx, "Мога да плувам.", 760, 664, pop(t, v("мога да пл") - .1), 32)

# ---------- 4. Бъдеще ----------
G = (.40, .44, .54)
def zoo(cx, x, y, w, h, k, t, touch, expr="happy"):
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 24); cx.clip(); R(cx, x, y, w, h, (.86, .94, .86), k, None); R(cx, x, y + h * .84, w, h * .16, (.78, .66, .48), k, None); m = x + w / 2; b = y + h * .84
    R(cx, m - 6, b - 74, w * .42, 14, WOOD, k, INK, 3, 4); [R(cx, m + a, b - 60, 11, 60, WOOD, k, INK, 3) for a in (8, w * .42 - 34)]; spider(cx, m + w * .20, b - 104, .68, k, t); art.person(cx, m - w * .19, b - 70, .78, k, SAM, expr, look=(5, 1), arms={"r": dict(hand=(92, -56))} if touch else None); cx.restore(); R(cx, x, y, w, h, None, k, INK, 4, 24)
def bedroom(cx, x, y, w, h, k, t, st, lamp=False):
    cx.save(); cx.new_path(); rrect(cx, x, y, w, h, 24); cx.clip(); R(cx, x, y, w, h, (.17, .20, .38), k, None); R(cx, x, y + h * .84, w, h * .16, (.26, .22, .32), k, None); C(cx, x + w - 60, y + 56, 24, (1, .95, .75), k, None); C(cx, x + w - 50, y + 50, 22, (.17, .20, .38), k, None); b = y + h * .84
    if lamp: C(cx, x + 60, b - 118, 76, (1, .84, .40), .30 * k, None)
    R(cx, x + 36, b - 60, 48, 60, WOOD, k, INK, 3); P(cx, [(x + 60, b - 60), (x + 60, b - 100)], None, k, INK, 6, False); P(cx, [(x + 34, b - 100), (x + 86, b - 100), (x + 74, b - 142), (x + 46, b - 142)], (1, .88, .5) if lamp else (.50, .48, .55), k)
    R(cx, x + 110, b - 128, 18, 128, WOOD, k, INK, 3, 5); R(cx, x + 124, b - 60, w - 170, 42, WOOD, k, INK, 3, 6); R(cx, x + 134, b - 92, 92, 36, WHITE, k, INK, 3, 14); cx.save(); cx.translate(x + 186, b - 86); cx.rotate(-1.15); cx.scale(.62, .62); cx.translate(0, 168); art._hair_back(cx, st, k); C(cx, 0, -168, 40, art.SKIN, k); art._hair_front(cx, st, k); art._face(cx, st, "open", k); cx.restore(); R(cx, x + 214, b - 88, w - 262, 44, (.45, .60, .88), k, INK, 3, 14); cx.restore(); R(cx, x, y, w, h, None, k, INK, 4, 24)
def scene_future(cx, t, T):
    head(cx, "Бъдеще: will be able to"); w, v = wf(T, "c1"), wf(T, "c2"); k = pop(t, w("will") - .1); a = pop(t, w("tomorrow") - .1); n = pop(t, w("won't") - .1); ns = pop(t, w("i won't") - .1); q = go(t, v("отива") - .2, 1.0); c = pop(t, T["c2"][0] - .2)
    zoo(cx, 60, 320, 540, 330, a, t, True); bedroom(cx, 680, 320, 540, 330, ns, t, SAM)
    if c < 1: train(cx, 170, [("I", INK, a), ("will", WILL, 1), ("be", BE, 1), ("able to", ABLE, 1), ("touch", G, a), ("a spider.", G, a)], k * (1 - n), 42, 640); train(cx, 170, [("I", INK, ns), ("won't", BAD, 1), ("be", BE, 1), ("able to", ABLE, 1), ("sleep.", G, ns)], n * (1 - c), 42, 640)
    bgt(cx, "Утре ще мога да пипна паяк.", 330, 694, pop(t, w("утре") - .1), 28); bgt(cx, "Няма да мога да спя.", 950, 694, pop(t, w("няма да мога") - .1), 28); bgt(cx, "утре", 640, 272, a * (1 - n) * 0, 28)
    if c > 0:
        z = 42; W0 = [("I", INK), ("will", WILL), ("be", BE), ("able to", ABLE), ("touch", G), ("a spider", G)]; ws = [wag_w(cx, s, z) + 12 for s, _ in W0]; X0 = 640 - (sum(ws) + 60) / 2; xs = [X0 + sum(ws[:i]) for i in range(6)]
        P(cx, [(X0 - 40, 222), (X0 + sum(ws) + 90, 222)], None, c, (.50, .52, .58), 5, False)
        for i, (s, col) in enumerate(W0):
            x = xs[i]; y = 170
            if i == 0: x = lerp(xs[0], xs[0] + ws[1], q)
            if i == 1: x = lerp(xs[1], xs[0], q); y = 170 - 0 * q + (-52) * math.sin(math.pi * q) * -1.15
            h = z * 1.5; [C(cx, x + (ws[i] - 12) * f, y + h / 2 + 7, 10, (.35, .37, .44), c, INK, 3) for f in (.22, .78)]; R(cx, x, y - h / 2, ws[i] - 12, h, col, c, INK, 3, 10); text(cx, "Will" if i == 1 and q > .5 else s, x + (ws[i] - 12) / 2, y + z * .34, z, WHITE, c, "c")
        text(cx, "?", X0 + sum(ws) + 24, 190, 70, WILL, pop(t, v("spider") - .1), "c")

# ---------- 5. Минало ----------
def scene_past(cx, t, T):
    head(cx, "Минало и досега"); w, v = wf(T, "d1"), wf(T, "d2"); a = pop(t, w("was able") - .1); b = pop(t, w("were") - .1); h = pop(t, w("he was") - .1); c = pop(t, T["d2"][0] - .2); hv = pop(t, v("have") - .1); hs = pop(t, v("has been") - .1); s = pop(t, v("she has") - .1)
    up = 1 - h
    pill(cx, "минало", 150, 160, PAST, pop(t, w("ми́нало") - .1) * (1 - c), 32); train(cx, 230, [("was", BE, 1), ("able to", ABLE, 1)], a * up, 46, 440); train(cx, 230, [("were", BE, 1), ("able to", ABLE, 1)], b * up, 46, 890); bgt(cx, "I, he, she, it", 440, 330, a * up); bgt(cx, "we, you, they", 890, 330, b * up)
    train(cx, 175, [("He", INK, 1), ("wasn't", BE, 1), ("able to", ABLE, 1), ("look at a photo of a spider.", G, 1)], h * (1 - c), 34, 690)
    if h > 0: R(cx, 60, 320, 540, 330, (.94, .90, .82), h, None, 0, 24); R(cx, 60, 588, 540, 62, (.78, .66, .48), h, None, 0, 18); photo(cx, 430, 450, .95, h, .06); art.person(cx, 210 + 2 * math.sin(t * 30) * (1 - c), 530, .84, h, SAM, "frown", arms={"r": dict(hand=(16, -166)), "l": dict(hand=(-16, -166))}); R(cx, 60, 320, 540, 330, None, h, INK, 4, 24)
    bgt(cx, "Той не можеше да погледне снимка на паяк.", 330, 694, pop(t, w("той") - .1), 25)
    pill(cx, "целият живот досега", 250, 160, PERF, pop(t, v("живот") - .1) * (1 - s), 30); train(cx, 235, [("have", PERF, 1), ("been", BE, 1), ("able to", ABLE, 1)], hv * (1 - s), 42, 400); train(cx, 235, [("has", PERF, 1), ("been", BE, 1), ("able to", ABLE, 1)], hs * (1 - s), 42, 910); bgt(cx, "he, she", 910, 336, hs * (1 - s), 28)
    train(cx, 185, [("She", INK, 1), ("has never", PERF, 1), ("been", BE, 1), ("able to", ABLE, 1), ("sleep", G, 1), ("in the dark.", G, 1)], s, 36, 640); bedroom(cx, 680, 320, 540, 330, s, t, LEA, True); bgt(cx, "Никога не е можела да спи на тъмно.", 950, 694, pop(t, v("тя") - .1), 26)

# ---------- 6. Само be се сменя ----------
def scene_be(cx, t, T):
    head(cx, "Сменя се само be"); w = wf(T, "e1"); k = pop(t, .3); seq = [("will be", w("will be"), WILL, "бъдеще"), ("was", w("was"), PAST, "минало"), ("were", w("were"), PAST, "минало"), ("has been", w("has been"), PERF, "досега")]; g = pop(t, w("глаголът") - .1); s = 62; L = 520
    cur = ("be", 0, BE, "")
    for q in seq:
        if t > q[1] - .1: cur = q
    b = 1 - ease((t - cur[1] + .1) / .35) if cur[1] else 0; b = math.sin(math.pi * min(1, max(0, (t - cur[1] + .1) / .4))) if cur[1] else 0
    ww = wag_w(cx, cur[0], s); hh = s * 1.5; y = 300; P(cx, [(60, 367), (1220, 367)], None, k, (.50, .52, .58), 6, False)
    for x, tx, col, kk, dy in ((L - 14 - ww, cur[0], cur[2], k, -26 * b), (L, "able to", ABLE, k, 0)):
        wd = wag_w(cx, tx, s); [C(cx, x + wd * f, y + hh / 2 + 9 + dy, 13, (.35, .37, .44), kk, INK, 3) for f in (.22, .78)]; R(cx, x, y - hh / 2 + dy, wd, hh, col, kk, INK, 4, 12); text(cx, tx, x + wd / 2, y + s * .34 + dy, s, WHITE, kk, "c")
    la = pop(t, w("able") - .1); XR = L + wag_w(cx, "able to", s); P(cx, [(L, 226), (XR, 226)], None, la, ABLE, 6, False); text(cx, "винаги същото", (L + XR) / 2, 206, 30, ABLE, la, "c")
    vb = ("touch", "sleep", "look"); vi = sum(t > w(q) - .1 for q in vb); tx = vb[max(0, vi - 1)] if vi else "…"; wd = wag_w(cx, tx, s); x = XR + 14; [C(cx, x + wd * f, y + hh / 2 + 9, 13, (.35, .37, .44), g, INK, 3) for f in (.22, .78)]; R(cx, x, y - hh / 2, wd, hh, G, g, INK, 4, 12); text(cx, tx, x + wd / 2, y + s * .34, s, WHITE, g, "c")
    for i, q in enumerate(seq): kk = pop(t, q[1] + .2); pill(cx, q[0], 200 + i * 293, 520, q[2], kk, 40); bgt(cx, q[3], 200 + i * 293, 590, kk, 28)

# ---------- 7. Къщата на in ----------
ROOMS = [("hand", "hand in", "предавам", "f1", "hand in", 0, 0), ("move", "move in", "нанасям се", "f1", "move in", 0, 1), ("stay", "stay in", "оставам вкъщи", "f1", "stay in", 0, 2), ("book", "book in", "регистрирам се", "f1", "book in", 0, 3), ("brk", "break in", "влизам с взлом", "f2", "break in", 1, 0), ("fit", "fit in", "вписвам се", "f2", "fit in", 1, 1), ("give", "give in", "отстъпвам", "f2", "give in", 1, 2)]
def scene_in(cx, t, T):
    head(cx, "Глаголи с in"); w, v = wf(T, "f1"), wf(T, "f2"); i0 = pop(t, w("in") - .1) * (1 - pop(t, w("hand") - .4)); text(cx, "глагол + in", 640, 360, 80, PERF, i0, "c"); bgt(cx, "ново значение", 640, 430, pop(t, w("ново") - .1) * i0, 40); hot = pop(t, v("внимавай") - .1)
    for kind, en, bg, lid, wd, r, c in ROOMS:
        f = w if lid == "f1" else v; k = pop(t, f(wd) - .15); x, y = 44 + c * 302 + (151 if r else 0), 122 + r * 296; scene_card(cx, x, y, 286, 206, k, kind, t); m = x + 143; b = blink(t, v("hand in") - .1) if kind == "hand" and hot > 0 else blink(t, v("give in", 2) - .1) if kind == "give" and hot > 0 else 0
        if b > 0: R(cx, x - 5, y - 5, 296, 216, None, b, ENERGY, 9)
        text(cx, en, m, y + 240, 34, PERF, k, "c"); text(cx, bg, m, y + 270, 24, INK, k, "c")

# ---------- 8. Опитай сам ----------
def scene_try(cx, t, T):
    head(cx, "Опитай сам"); w, v = wf(T, "s1"), wf(T, "s2"); text(cx, "Утре няма да мога да дойда.", 640, 190, 46, INK, pop(t, w("„утре") - .1), "c"); an = pop(t, T["s2"][0] + .4); a, b = pop(t, w("първо") - .1), pop(t, w("второ") - .1)
    for y, n, k, tx, ok in ((330, "1", a, [("I", INK), ("won't", BAD), ("can", BE), ("come tomorrow.", G)], False), (500, "2", b, [("I", INK), ("won't", BAD), ("be", BE), ("able to", ABLE), ("come tomorrow.", G)], True)):
        z = k * (1 if ok else 1 - .55 * an); C(cx, 90, y, 32, VIOLET, k, INK, 3); text(cx, n, 90, y + 15, 42, WHITE, k, "c"); train(cx, y, [(s, c, 1) for s, c in tx], z, 42, 160, align="l")
    check(cx, 1130, 505, 60, an, OK); wrong(cx, 1060, 330, an, 28); countdown(cx, t, T["s1"][1], T["s2"][0], pop(t, w("спри") - .1) * (1 - pop(t, T["s2"][0] - .1)), 640, 640, 44); text(cx, "will / won't + can", 640, 664, 38, BAD, pop(t, v("след") - .1), "c"); P(cx, [(460, 652), (820, 652)], None, pop(t, v("никога") - .1), BAD, 6, False)

# ---------- 9. Преговор ----------
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w, v = wf(T, "x1"), wf(T, "x2"); m = pop(t, T["x2"][0] - .3, .6); y = 430; P(cx, [(50, y), (1210, y)], None, 1, INK, 7, False); P(cx, [(1238, y), (1210, y - 14), (1210, y + 14)], INK)
    a, b, c, d = pop(t, w("сега") - .1), pop(t, w("бъ́деще") - .1), pop(t, w("ми́нало") - .1), pop(t, w("целия") - .1); C(cx, 760, y, 15, WHITE, a, INK, 5); text(cx, "сега", 760, y + 56, 32, INK, a, "c"); pill(cx, "can", 760, y - 66, BE, pop(t, w("can") - .1), 44)
    text(cx, "бъдеще", 1050, y + 56, 32, WILL, b, "c"); C(cx, 1050, y, 13, WILL, b); pill(cx, "will be able to", 1060, y - 66, WILL, pop(t, w("will") - .1), 34); text(cx, "минало", 270, y + 56, 32, PAST, c, "c"); C(cx, 270, y, 13, PAST, c); pill(cx, "was / were able to", 290, y - 66, PAST, pop(t, w("was") - .1), 34)
    P(cx, [(70, 560), (740, 560)], None, d, PERF, 14, False); text(cx, "целият живот досега", 400, 540, 28, PERF, d, "c"); pill(cx, "have / has been able to", 405, 620, PERF, pop(t, w("have") - .1), 36); art.person(cx, 760, 268, .55, a, SAM, "smile"); spider(cx, 1050, 262, .62, b, t); photo(cx, 270, 250, .70, c)
    if m > 0:
        def fin():
            room(cx, (.88, .94, .88)); [R(cx, 330 + i * 130, 600, 90, 22, (.60, .72, .60), 1, INK, 3, 8) for i in range(4)]; p = go(t, v("заведи") - .1, 1.6); art.person(cx, lerp(190, 330, p), 496 - 5 * abs(math.sin(p * 12)) * (p < 1), .92, 1, SAM, "think" if p < .9 else "smile", look=(5, 0)); tank(cx, 860, 330, 340, 230); R(cx, 840, 560, 380, 22, WOOD, 1, INK, 3, 6); [R(cx, x, 582, 16, 70, WOOD, 1, INK, 3) for x in (866, 1178)]; spider(cx, 1040, 486, .85, 1, t, hat=True); k = pop(t, v("паяка") - .2); R(cx, 340, 140, 600, 78, VIOLET, k, None, 0, 22); text(cx, "Сега: „Оживи урока“", 640, 194, 44, WHITE, k, "c")
        group(cx, m, fin)

SCENES = [(["a0", "a1"], scene_open), (["m1"], scene_myth), (["b1", "b2"], scene_can), (["c1", "c2"], scene_future), (["d1", "d2"], scene_past), (["e1"], scene_be), (["f1", "f2"], scene_in), (["s1", "s2"], scene_try), (["m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
