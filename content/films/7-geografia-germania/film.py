# Филмче „Германия“ (география 7 кл., Анубис, стр. 60) — с товарен кораб по Рейн: картата вляво, гледката вдясно; юг → север = наляво → надясно
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-geografia-germania/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from seg_common import make_W
from lines import LINES
from germania import *
from frantsia import _P, _c
SUBJ, TITLE = "География и икономика · 7. клас", "Германия"
at, _wa = make_sync(LINES, os.path.join(HERE, "audio"))
SEG = {"e1": [(0, 2.35, "Но заводите продължават да работят."), (2.80, 4.0, "Германия прави"), (4.4, 5.4, "автомобили,"), (6.0, 6.8, "кораби,"), (7.2, 8.2, "лекарства,"), (8.7, 9.64, "пласт маси"), (10.06, 11.0, "и електроника."), (11.6, 14.7, "По-голямата част от тези стоки тя продава в други държави."), (15.06, 16.5, "Това се нарича износ.")],
       "m2": [(0, 2.10, "А сега да се върнем на въпроса."), (2.48, 7.72, "В Германия има закрита ски писта, която е най-дългата в света."), (8.32, 12.66, "Тя е построена върху планина от камъни, извадени от въглищна мина."), (13.24, 14.5, "Мит или факт?"), (15.1, 15.5, "Факт!"),
              (16.1, 19.52, "Когато копаят въглища, миньорите изваждат и много камъни."), (20.02, 23.62, "С години ги трупали на едно място и се получила цяла планина."), (24.22, 28.62, "В град Ботроп върху нея построили писта, дълга шестстотин и четиридесет метра.")]}
_wm = make_W(LINES, SEG)
def W_(T, k, s, n=1): return (_wm if k in SEG else _wa)(T, k, s, n)
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
def trip(t, pts):
    if t <= pts[0][0]: return pts[0][1]
    for (a, p), (b, q) in zip(pts, pts[1:]):
        if t < b: return lerp(p, q, ease((t - a) / (b - a)))
    return pts[-1][1]
def bigarrow(cx, x0, x1, y, k, col, h=64):
    if k <= 0: return
    s = 1 if x1 > x0 else -1; x = lerp(x0, x1, ease(k)); b = x - s * 50; poly(cx, [(x0, y - h / 3), (b, y - h / 3), (b, y - h * .68), (x, y), (b, y + h * .68), (b, y + h / 3), (x0, y + h / 3)], col, 1, INK, 3.5)
def layer(cx, k, fn):
    """преливане към следващата картина в същата сцена"""
    if k <= 0: return
    cx.save(); cx.push_group(); cx.rectangle(0, 106, W, 614); cx.clip(); fn(); cx.pop_group_to_source(); cx.paint_with_alpha(k); cx.restore()

# ---------- 1. Увод ----------
def scene_open(cx, t, T):
    head(cx); w = lambda s, n=1: W_(T, "a0", s, n); cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); d = 34 * t; vgrad(cx, 106, 520, (.45, .72, .95), (.95, .97, .98)); clouds(cx, 0, 0, W, [(.62, 160, .9, 0), (.92, 214, .8, 0)])
    cx.save(); cx.scale(W / WW, 1); hillsb(cx, d * .15, 520, 190, (.60, .74, .62), 5, 1); hillsb(cx, d * .35, 536, 120, (.46, .68, .40), 6, 4); cx.restore(); rect(cx, 0, 530, W, 30, (.56, .74, .40))
    X = 1080 - d * .9; cx.save(); cx.translate(X, 436); cx.scale(1.25, 1.25); cx.new_path(); cx.move_to(-190, 80); cx.curve_to(-90, 60, -70, 0, 0, -2); cx.curve_to(70, 0, 100, 60, 190, 80); cx.close_path(); fillp(cx, (.50, .70, .40), 1, INK, 2.5); castle(cx); cx.restore()
    for i in range(16): x = (i * 118 - d * .9) % 1890 - 180; cx.save(); cx.translate(x, 552); fir(cx, 58 + 16 * (i % 3)) if i % 4 else ptree(cx, .8); cx.restore()
    vgrad(cx, 556, 720, (.42, .68, .90), (.22, .50, .78)); r = random.Random(5)
    for i in range(24): x = (r.random() * 1400 - d * 1.4) % 1400 - 60; y = 572 + r.random() * 140; line(cx, [(x, y), (x + 34, y)], WHITE, .5, 3.5)
    bx = lerp(-520, 470, go(t, .2, 3.2)) + 16 * t * .5; wake(cx, bx - 330, 652, t, 1.3); cx.save(); cx.translate(bx, 640 + 2 * math.sin(t * 1.4)); cx.scale(1.42, 1.42); barge(cx, t); cx.restore(); tag(cx, "Рейн", 1130, 676, ap(t, w("реин")), BLUE, 46)
    k = ap(t, w("цяла") - .2, .6); m = ap(t, w("по пътя"), .5)
    if k > 0:
        cx.save(); cx.translate(212, 292); s = .305 * back(k); cx.scale(s, s); rect(cx, -345, -540, 690, 1150, WHITE, .93, INK, 9, 60); x0, y0 = P1(10.4, 51.2); cx.translate(-x0, -y0); cx.scale(1.0, 1.0); cx.translate(0, 34); g = 1.75; cx.translate(x0, y0); cx.scale(g, g); cx.translate(-x0, -y0); pth(cx, rings(GER), P1); cx.set_source_rgb(*FRC); cx.fill_preserve(); cx.set_source_rgb(*OK); cx.set_line_width(5); cx.stroke()
        gmount(cx, "alps", (t - w("планините") + .1)); kr = ap(t, w("равнините") - .1)
        if kr > 0: [ell(cx, *P1(lo, la), a, b, (.99, .93, .48), .85 * kr) for lo, la, a, b in ((9.2, 53.0, 74, 30), (12.6, 53.3, 58, 30))]
        a, b = P1(10.9, 48.4), P1(10.4, 53.6); u = go(t, w("от планините") + .3, 2.2); 
        if u > 0: y = lerp(a[1], b[1], u); line(cx, [a, (lerp(a[0], b[0], u), y + 14)], ACCENT, 1, 15); poly(cx, [(lerp(a[0], b[0], u), y - 14), (lerp(a[0], b[0], u) - 24, y + 24), (lerp(a[0], b[0], u) + 24, y + 24)], ACCENT)
        cx.restore(); tag(cx, "север", 212, 138, ap(t, w("север")), BLUE, 24); tag(cx, "юг", 212, 474, ap(t, w("юг")), ACCENT, 24)
    k = ap(t, w("стопанство") - .1)
    if k > 0: [pop(cx, x, 212, ap(t, w("стопанство") - .1 + .3 * i), lambda c, fn=fn: (circ(c, 0, 0, 66, WHITE, .95, INK, 3.5), fn(c))) for i, (x, fn) in enumerate(((470, lambda c: (c.translate(4, 44), c.scale(.52, .52), factory(c, t))), (626, lambda c: car(c, 0, 30, .55, 1, (.80, .20, .22))), (782, chip)))]
    cx.restore()

# ---------- 2. Мит или факт ----------
def base(cx, t):
    vgrad(cx, 106, 620, (.60, .82, .96), (.95, .98, .99)); clouds(cx, 0, 0, W, [(.40, 170, .9, 0), (.60, 240, .7, 0)]); rect(cx, 0, 616, W, 104, (.58, .74, .42), 1, None); line(cx, [(0, 616), (W, 616)], INK, 1, 3)
def mythpic(cx, t, T, m, rk=0.0):
    head(cx, "Мит или факт?"); w = lambda s, n=1: W_(T, m, s, n); cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); base(cx, t); ks = ap(t, w("закрита") - .1, .7); kh = ap(t, w("закрита") - .9, .8)
    if kh > 0: hill(cx, ease(kh), rk)
    hall(cx, t, ks); tag(cx, "закрита ски писта", 640, 176, ap(t, w("писта")), (.20, .42, .68), 32) ; tag(cx, "най-дългата в света", 720, 238, ap(t, w("наи-дългата")), VIOLET, 30); k = ap(t, w("камъни") - .1); tag(cx, "камъни от мина", 250, 540, k, INK, 34)
    sign(cx, 950, 690, ap(t, w("мит")), "МИТ", BAD, 1.1); sign(cx, 1160, 690, ap(t, w("факт")), "ФАКТ", OK, 1.1); k = ap(t, w("запомни") if m == "m1" else w("мит") - .5); circ(cx, 1055, 290, 84, VIOLET, .15 * k); text(cx, "?", 1055, 336, 130, VIOLET, k, "c"); cx.restore()
def scene_myth(cx, t, T): mythpic(cx, t, T, "m1")
def scene_fact(cx, t, T):
    w = lambda s, n=1: W_(T, "m2", s, n); f1 = w("факт", 2); z = w("когато") - .35
    if t < z + .5: mythpic(cx, t, T, "m2", ap(t, f1, .5)); tick(cx, 1160, 436, 36, ap(t, f1), OK, 15)
    def fn():
        base(cx, t); rect(cx, 0, 616, W, 104, (.55, .42, .30)); poly(cx, [(0, 676), (400, 664), (800, 682), (W, 668), (W, 704), (800, 712), (400, 696), (0, 704)], (.13, .13, .15)); line(cx, [(0, 616), (W, 616)], INK, 1, 3); tu = w("трупали"); g = go(t, tu - .2, 2.6); hb = w("построили")
        rect(cx, 1010, 616, 26, 72, (.30, .22, .16), 1, INK, 2.5); rect(cx, 900, 662, 250, 44, (.30, .22, .16), 1, INK, 2.5); cx.save(); cx.translate(1023, 616); cx.scale(1.25, 1.25); headframe(cx, t * 1.6); cx.restore(); tag(cx, "въглищна мина", 1090, 330, ap(t, w("въглища")), INK, 30)
        k = ap(t, w("миньорите") - .1); art.person(cx, 1186, 584, .52, k, dict(hair=(.2, .15, .1), shirt=(.25, .35, .55), pants=(.2, .25, .4), kind="dad"), "smile"); (cx.new_path(), cx.arc(1186, 482, 24, math.pi, TAU), cx.close_path(), fillp(cx, GOLD, k, INK, 2.5)) if k > 0 else None
        hill(cx, .16 * ap(t, w("камъни") - .1) + .84 * g if t > w("камъни") - .1 else 0, 1); hall(cx, t, ap(t, hb - .2, .8)); q0 = w("изваждат")
        for i in range(8):
            u = (t - q0 - i * 1.0) / 2.0
            if 0 < u < 1 and t < hb: cx.save(); cx.translate(lerp(960, lerp(330, 860, g), u), 614); cx.scale(.9, .9); coalcart(cx, min(1, 6 * u, 6 * (1 - u)), True); cx.restore()
        tag(cx, "камъни", 700, 540, ap(t, w("камъни")) * (1 - ap(t, tu + .3, .4)), INK, 32); tag(cx, "Ботроп", 250, 540, ap(t, w("ботроп")), FR, 38); k = ap(t, w("шестстотин") - .1)
        if k > 0: cx.save(); cx.translate(196, 214); cx.rotate(HA); line(cx, [(-8, -128), (-8 + 688 * k, -128)], ACCENT, 1, 7); [line(cx, [(x, -142), (x, -114)], ACCENT, 1, 7) for x in ((-8, 680) if k > .98 else (-8,))]; cx.restore(); tag(cx, "640 метра", 640, 250, k, ACCENT, 46)
        tag(cx, "ФАКТ!", 1110, 190, 1, OK, 54)
    layer(cx, ap(t, z, .5), fn); header_fix(cx, t, z)
def header_fix(cx, t, z):
    if t > z + .5: cx.save(); cx.rectangle(0, 0, W, 104); cx.clip(); head(cx, "Факт!"); cx.restore()

# ---------- 3. Къде е Германия ----------
def city(cx, t, k):
    sky(cx, t, v=2); r = random.Random(9); rect(cx, 0, 440, WW, 150, (.76, .76, .78)); cols = [(.96, .84, .66), (.90, .66, .54), (.80, .86, .90), (.98, .92, .78), (.74, .80, .68)]
    for i in range(9):
        e = back(max(0, min(1, k * 2.0 - i * .1))); h = (150 + 90 * r.random()) * e; x = 10 + i * 66
        if h > 4: rect(cx, x, 440 - h, 62, h, cols[i % 5], 1, INK, 2.5); poly(cx, [(x - 3, 440 - h), (x + 31, 440 - h - 40), (x + 65, 440 - h)], BRICK, 1, INK, 2.5); [rect(cx, x + 9 + 26 * a, 440 - h + 16 + 36 * b, 17, 22, (.45, .62, .78), 1, INK, 1.8) for a in (0, 1) for b in range(int(h // 40))]
    rect(cx, 0, 436, WW, 8, INK)
def scene_where(cx, t, T):
    head(cx, "Къде е Германия?"); w = lambda s, n=1: W_(T, "b1", s, n); v = lambda s, n=1: W_(T, "b2", s, n); n0 = w("девет") - .5; nb = max(0, (t - n0) / .2); gmap(cx, nb); gglow(cx, go(t, w("средата") - .8)); rhine(cx); marker(cx, BAS); mlabel(cx, "Германия", *P1(10.4, 50.7), ap(t, .4), OK, 30)
    for i, (s, lo, la) in enumerate((("Дания", 9.2, 55.35), ("Полша", 16.7, 52.4), ("Чехия", 14.9, 49.55), ("Австрия", 14.6, 47.5), ("Швейцария", 7.7, 46.75), ("Франция", 4.6, 48.2), ("Люксембург", 5.0, 49.45), ("Белгия", 4.3, 50.5), ("Нидерландия", 4.7, 52.45))): mlabel(cx, s, *P1(lo, la), ap(t, n0 + .2 * i, .3), INK, 19)
    mlabel(cx, "Северно море", *P1(5.2, 54.5), ap(t, w("северно")), BLUE, 23); mlabel(cx, "Балтийско море", *P1(15.3, 54.75), ap(t, w("балтииско")), BLUE, 23); c0 = T["b2"][0] - .4
    def vw(cx):
        kc = ap(t, c0, .6)
        if kc < 1:
            cx.set_source_rgb(*SEA); cx.paint(); EP = geo.make_proj(12, 52, 300, 300, 980); cx.set_fill_rule(1)
            if "eu" not in _c: _c["eu"] = [rings(_P(n).intersection(sbox(-24, 33, 64, 73)).simplify(.05)) for n in geo.COUNTRIES if n not in ("Antarctica", "Germany") and any(-20 < p[0][0][0] < 45 and 34 < p[0][0][1] < 71 for p in geo.COUNTRIES[n])]
            for q in _c["eu"]: pth(cx, q, EP); cx.set_source_rgb(*LANDG); cx.fill_preserve(); cx.set_source_rgb(1, 1, 1); cx.set_line_width(1.2); cx.stroke()
            pth(cx, rings(GER), EP); cx.set_source_rgb(*GREEN); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(3); cx.stroke(); k = ap(t, w("средата") - .2, .7); cx.new_path(); cx.arc(292, 302, 96 + 40 * (1 - k), 0, TAU); cx.set_source_rgba(*ACCENT, k); cx.set_line_width(7); cx.stroke(); tag(cx, "в средата на Европа", 300, 446, ap(t, w("средата")), ACCENT, 32); tag(cx, "9 съседни държави", 300, 520, ap(t, w("девет")), INK, 34); gflag(cx, 40, 44, 130, 80, t, ap(t, .3))
        if kc > 0:
            cx.push_group(); city(cx, t, .28 + ap(t, v("градове") - .4, 1.0)); n = max(0, (t - v("осемдесет")) / .10)
            for i in range(24): k = max(0, min(1, n - i)); a, b = i % 12, i // 12; art.person(cx, 38 + a * 47 + 14 * b, 500 + 46 * b, .36, k, (art.BOY, art.LADY, art.DAD, art.FRIEND, art.GRANDPA, CROWD[0])[(i * 5 + b) % 6], "smile") if k > 0 else None
            tag(cx, "83 милиона души", 300, 76, ap(t, v("осемдесет")), VIOLET, 44); ke = ap(t, v("европеиския") - .3); pop(cx, 118, 164, ke, lambda c: (rect(c, -78, -38, 156, 78, (.0, .20, .60), 1, INK, 3, 6), [poly(c, [(28 * math.cos(a) + q * math.cos(b), 1 + 28 * math.sin(a) + q * math.sin(b)) for j in range(10) for q, b in [((6 if j % 2 == 0 else 2.6), -math.pi / 2 + j * math.pi / 5)]], (1, .84, .10)) for i in range(12) for a in [i * TAU / 12]])); tag(cx, "най-много в Съюза", 390, 174, ap(t, v("толкова") - .2), OK, 32); cx.pop_group_to_source(); cx.paint_with_alpha(kc)
    view(cx, vw)

# ---------- 4. От Алпите до морето ----------
def scene_relief(cx, t, T):
    head(cx, "От Алпите до морето"); w = lambda s, n=1: W_(T, "c1", s, n); v = lambda s, n=1: W_(T, "c2", s, n); gmap(cx); kl = ap(t, v("северногерманската") - .3, .9)
    if kl > 0: clipm(cx); pth(cx, rings(GER), P1); cx.clip(); [ell(cx, *P1(lo, la), a, b, (.99, .94, .50), .75 * kl) for lo, la, a, b in ((8.2, 53.0, 90, 52), (10.6, 53.2, 96, 60), (13.0, 53.0, 90, 62))]; cx.restore()
    ka = t - w("алпите") + .2; gmount(cx, "alps", ka); [gmount(cx, k, t - w(x) + .2) for k, x in (("sw", "шварцвалд"), ("th", "тюрингенвалд"), ("hz", "харц"))]; e0 = v("елба"); rhine(cx); elbe(cx, go(t, e0 - .5, 1.6)); fl = ap(t, v("затова")); flow(cx, RH, t, fl); flow(cx, ELB, t, ap(t, e0 + 1.2))
    marker(cx, trip(t, [(w("тръгваме"), BAS), (w("шварцвалд"), lerp(BAS, KOB, .45)), (T["c1"][1], KOB - .02), (v("колкото"), KOB), (T["c2"][1] + 1.5, KOL)])); mlabel(cx, "Алпи", *P1(12.6, 46.85), ap(t, w("алпите")), INK, 24)
    for s, x, lo, la in (("Шварцвалд", "шварцвалд", 9.7, 48.15), ("Тюрингенвалд", "тюрингенвалд", 11.4, 50.2), ("Харц", "харц", 10.7, 51.4)): mlabel(cx, s, *P1(lo, la), ap(t, w(x)), (.16, .40, .20), 21)
    mlabel(cx, "Рейн", *P1(6.5, 49.6), 1, RIV, 24); mlabel(cx, "Елба", *P1(13.1, 52.3), ap(t, e0), RIV, 24); mlabel(cx, "низина", *P1(9.0, 52.8), ap(t, v("северногерманската")), (.45, .36, .04), 24); mlabel(cx, "Кьолн", *P1(5.75, 50.95), ap(t, T["c2"][1] - 1.5), INK, 19)
    def vw(cx):
        profile(cx, t, ap(t, w("алпите") - .5, 1.0), ap(t, w("след тях") - .1, 1.0), ap(t, v("накрая") - .2, 1.0), go(t, v("реките") - .1, 1.6), ap(t, v("накрая") + .4, .8)); tag(cx, "юг", 62, 48, ap(t, w("южната")), ACCENT, 32); tag(cx, "север", 506, 48, ap(t, v("север")), BLUE, 32)
        tag(cx, "Алпи", 100, 548, ap(t, w("алпите")), INK, 28); tag(cx, "по-ниски планини", 300, 176, ap(t, w("по-ниски")) * (1 - ap(t, v("високото") - .4, .3)), INK, 26); tag(cx, "гори", 300, 548, ap(t, w("гори")), (.16, .44, .24), 28); tag(cx, "низина", 440, 316, ap(t, v("низина")), (.50, .42, .06), 28); tag(cx, "море", 526, 548, ap(t, v("накрая") + 1.4), BLUE, 26)
        k = ap(t, v("високото")); 
        if k > 0: line(cx, [(196, 118), (lerp(196, 500, k), lerp(118, 270, k))], ACCENT, 1, 8); (poly(cx, [(520, 280), (488, 280), (502, 252)], ACCENT) if k > .95 else None); tag(cx, "високо", 246, 104, k, ACCENT, 26); tag(cx, "ниско", 516, 240, ap(t, v("ниското")), BLUE, 26)
    view(cx, vw)

# ---------- 5. Рурски басейн ----------
def ruhrview(cx, t, km, ks, now, mv=1.0):
    vgrad(cx, 0, 430, mix(mix((.52, .76, .95), (.70, .70, .72), .75 * ks), (.46, .76, .97), now), (.95, .96, .95), 0, WW); clouds(cx, 0, 0, WW, [(.5, 66, .8, 0), (.88, 110, .7, 0)], .9 * max(now, 1 - ks)); rect(cx, 0, 420, WW, 170, mix((.62, .58, .50), (.52, .74, .38), now)); line(cx, [(0, 420), (600, 420)], INK, 1, 3)
    if now > 0:
        for i, (x, s) in enumerate(((290, 1.1), (560, 1.2), (20, 1.15), (244, .85))): k = max(0, min(1, now * 2 - i * .25)); pop(cx, x, 424, k, ptree, sc=s)
    if ks > 0: cx.save(); cx.translate(408, 420 + 260 * (1 - ease(ks))); cx.scale(1.12, 1.12); steelworks(cx, t, 1 - now); cx.restore()
    if km > 0:
        cx.save(); cx.translate(130, 420 + 330 * (1 - ease(km))); cx.scale(1.36, 1.36); rect(cx, -86, -58, 60, 58, BRICK, 1, INK, 2.8); poly(cx, [(-90, -58), (-56, -80), (-22, -58)], (.40, .44, .52), 1, INK, 2.5); headframe(cx, t * 1.8 * (1 - now)); cx.restore()
        if now < 1: cx.save(); cx.translate(252, 422); cx.scale(ease(km) * (1 - now) + .001, ease(km) * (1 - now) + .001); heap(cx, w=56, h=44); cx.restore()
def scene_ruhr(cx, t, T):
    head(cx, "Рурски басейн"); w = lambda s, n=1: W_(T, "d1", s, n); v = lambda s, n=1: W_(T, "d2", s, n); gmap(cx); seenm(cx, 2); rb = ap(t, w("раионът") - .1, .8); x, y = P1(7.25, 51.45)
    if rb > 0: ell(cx, x, y, 62 * back(rb), 34 * back(rb), ACCENT, .45, ACCENT, 4)
    rhine(cx); ru = go(t, w("река рур") - .3, 1.3); ruhr_(cx, ru); marker(cx, trip(t, [(0, KOL), (w("дуисбург") + .5, DUI)])); gdot(cx, 6.76, 51.43, "Дуисбург", ap(t, w("дуисбург") + .5), -76, 40, 23); mlabel(cx, "Рейн", *P1(6.5, 49.6), 1, RIV, 24); mlabel(cx, "Рур", *P1(8.75, 51.15), ap(t, w("река рур")), (.02, .44, .55), 26); mlabel(cx, "Рурски басейн", *P1(8.6, 52.05), ap(t, w("рурски")), ACCENT, 25)
    c0 = w("повече") - .4; now = ap(t, v("днес") - .2, 1.4)
    def vw(cx):
        kc = ap(t, c0, .6)
        if kc < 1: port(cx, t, lerp(-260, 270, go(t, .1, 2.6))); tag(cx, "речно пристанище", 300, 60, ap(t, w("речно")), INK, 36)
        if kc > 0:
            cx.push_group(); ruhrview(cx, t, ap(t, w("повече") - .1, .9), ap(t, w("с тях") - .3, .9), now)
            for i in range(3):
                u = ((t - w("копаели")) * .2 + i / 3) % 1; k = ap(t, w("копаели") - .1) * (1 - ap(t, v("затворена") - .2)); cx.save(); cx.translate(lerp(170, 330, u), 452); cx.scale(.72, .72); coalcart(cx, k * min(1, 6 * u, 6 * (1 - u))); cx.restore()
            tag(cx, "въглища", 116, 60, ap(t, w("въглища")) * (1 - ap(t, v("затворена") - .3)), INK, 32); tag(cx, "стомана", 460, 60, ap(t, w("стомана")) * (1 - now), ACCENT, 32); kh = ap(t, w("тежката") - .1) * (1 - now); tag(cx, "тежка индустрия", 300, 556, kh, VIOLET, 32); pop(cx, 128, 528, ap(t, w("метали") - .1) * (1 - now), beams, sc=.78); pop(cx, 484, 526, ap(t, w("големи машини") - .1) * (1 - now), digger, sc=.78)
            kl = ap(t, v("затворена") - .1); pop(cx, 130, 330 - 160 * now, kl, lock2018, sc=lerp(1.15, .8, now)); kx = ap(t, v("чужбина") - .2) * (1 - now); tag(cx, "отвън – по-евтини", 420, 130, kx, INK, 28)
            tag(cx, "музей", 396, 352, ap(t, v("музеи") - .1), VIOLET, 36); tag(cx, "парк", 290, 556, ap(t, v("паркове") - .1), OK, 36)
            if now > .3: [tourist(cx, x, 500, .5, i, ap(t, v("музеи") + .2 * i), t) for i, x in enumerate((470, 534))]; g = go(t, v("старите"), 2.6); cx.save(); cx.translate(lerp(-60, 176, g), 552); cx.scale(1.1, 1.1); cyclist(cx, t if g < 1 else 0); cx.restore()
            cx.pop_group_to_source(); cx.paint_with_alpha(kc)
    view(cx, vw)

# ---------- 6. Износ и внос ----------
def scene_trade(cx, t, T):
    head(cx, "Износ и внос"); w = lambda s, n=1: W_(T, "e1", s, n); v = lambda s, n=1: W_(T, "e2", s, n); cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); vgrad(cx, 106, 720, (.90, .95, .98), (.97, .97, .95)); cx.save(); cx.translate(250, 414); cx.scale(1.02, 1.02); x0, y0 = P1(10.4, 51.2); cx.translate(-x0, -y0); pth(cx, rings(GER), P1); cx.set_source_rgb(*FRC); cx.fill_preserve(); cx.set_source_rgb(*OK); cx.set_line_width(5); cx.stroke(); cx.restore()
    pop(cx, 250, 440, ap(t, w("заводите") - .3), factory, t, sc=1.25); tag(cx, "Германия", 250, 496, ap(t, w("заводите")), OK, 30); out = go(t, w("продава") - .3, .9)
    for i, (wd, s, fn) in enumerate((("автомобили", "автомобили", lambda c: car(c, 0, 36, .66, 1, (.80, .20, .22))), ("кораби", "кораби", lambda c: (c.translate(-2, 20), cargo(c, 8, .44))), ("лекарства", "лекарства", lambda c: (c.translate(-6, 12), pills(c))), ("пласт", "пластмаси", plastic), ("електроника", "електроника", chip))):
        k = ap(t, w(wd) - .15); x = 512 + i * 160; pop(cx, x, 222, k, lambda c, fn=fn: (rect(c, -72, -72, 144, 144, WHITE, 1, INK, 3, 18), fn(c))); tag(cx, s, x, 322, k, INK, 21)
    bigarrow(cx, 470, 1050, 440, out, OK, 92); text(cx, "износ", 740, 457, 48, WHITE, ap(t, w("износ") - .1), "c"); kd = ap(t, w("други държави") - .2)
    if kd > 0: cx.save(); cx.translate(1160, 512); q = back(kd); cx.scale(q, q); circ(cx, 0, 0, 88, SEA, 1, INK, 4); cx.new_path(); cx.arc(0, 0, 86, 0, TAU); cx.clip(); WP = geo.make_proj(-20, 25, 0, 0, 62); [(pth(cx, r, WP), cx.set_source_rgb(.62, .78, .50), cx.fill()) for r in world()]; cx.restore(); tag(cx, "други държави", 1158, 648, kd, INK, 23)
    k = go(t, v("купува") - .3, .9); bigarrow(cx, 1030, 470, 590, k, (.30, .50, .80), 92); text(cx, "внос", 830, 607, 48, WHITE, ap(t, v("внос") - .1), "c"); m = go(t, v("купува") - .1, 1.0); pop(cx, lerp(660, 540, m), 590, ap(t, v("нефта") - .1), barrel, sc=.86); pop(cx, lerp(980, 640, m) if False else lerp(780, 646, m), 588, ap(t, v("газ") - .2), gas, t, sc=.86); tag(cx, "нефт", 540, 680, ap(t, v("нефта")), INK, 25); tag(cx, "газ", 646, 680, ap(t, v("газ")), INK, 25); cx.restore()
def world():
    if "wd" not in _c: _c["wd"] = [rings(g) for n in geo.COUNTRIES if n != "Antarctica" for g in [_P(n).simplify(.6)] if not g.is_empty and g.area > 4]
    return _c["wd"]

# ---------- 7. Федеративна република ----------
def scene_fed(cx, t, T):
    head(cx, "Федеративна република"); w = lambda s, n=1: W_(T, "f1", s, n); v = lambda s, n=1: W_(T, "f2", s, n); c0 = w("в германия") - .4
    if t < c0 + .5:
        cx.save(); cx.rectangle(0, 106, W, 614); cx.clip(); vgrad(cx, 106, 720, (.95, .94, .99), (.98, .97, .96)); tag(cx, "федеративна република", 640, 176, ap(t, w("федеративна")), VIOLET, 48); j = go(t, w("съставена") + 1.4, 1.0); D = [(-1, -1), (1, -1), (-1, 1), (1, 1)]
        for i, pts in enumerate(CPART):
            k = ap(t, w("държава") - .2 + 0 * i) if False else ap(t, w("държава") - .1 + .22 * i); dx, dy = D[i]; mx, my = sum(p[0] for p in pts) / 5, sum(p[1] for p in pts) / 5
            def pc(c, pts=pts, i=i, mx=mx, my=my):
                poly(c, pts, PC[i], 1, INK, 4); g = ap(t, w("всяка част") + .1 + .3 * i); c.translate(mx, my + 34); pop(c, 0, 0, g, gov, sc=.72)
            pop(cx, 640 + dx * 46 * (1 - j), 420 + dy * 26 * (1 - j), k, pc, sc=1.32)
        tag(cx, "части", 1100, 330, ap(t, w("части")), INK, 34); tag(cx, "всяка със свое правителство", 640, 690, ap(t, w("свое")), INK, 32); cx.restore()
    def fn():
        vgrad(cx, 106, 720, (.90, .95, .98), (.97, .97, .95)); n = max(0, (t - w("провинции") + .3) / .17); provinces(cx, n); tag(cx, "провинции", 1000, 176, ap(t, w("провинции")), VIOLET, 38); k = ap(t, w("шестнаисет") - .1); text(cx, "16", 800, 206, 92 * max(.02, back(k)), VIOLET, k, "c")
        ks = ap(t, w("всяка провинция") - .1); rect(cx, 656, 232, 588, 186, WHITE, ks, INK, 3.5, 22); text(cx, "всяка провинция сама", 950, 272, 30, INK, ks, "c"); pop(cx, 950, 346, ap(t, w("учат") - .2), blackboard, sc=1.05); pop(cx, 760, 384, ks, gov, sc=.95); tag(cx, "училище", 1140, 354, ap(t, w("училище") - .2), OK, 28)
        kb = ap(t, w("а за армията") - .1); rect(cx, 656, 432, 588, 266, WHITE, kb, INK, 3.5, 22); text(cx, "общото правителство", 950, 472, 30, INK, kb, "c"); pop(cx, 740, 560, ap(t, w("армията") - .1), shield, sc=1.0); tag(cx, "армия", 728, 664, ap(t, w("армията")), INK, 24); pop(cx, 868, 556, ap(t, w("договорите") - .1), treaty, sc=1.0); tag(cx, "договори", 876, 664, ap(t, w("договорите")), INK, 24); kd = ap(t, w("общото") - .1); pop(cx, 1090, 626, kd, dome, t, sc=1.02); tag(cx, "Берлин", 1090, 674, ap(t, w("берлин")), FR, 28)
        for s, wd, lo, la, dx, dy, kk in (("Берлин", "берлин", 13.4, 52.52, 6, -20, min(1, ap(t, w("берлин")))), ("Хамбург", "хамбург", 10.0, 53.55, 26, 34, ap(t, v("хамбург"))), ("Мюнхен", "мюнхен", 11.57, 48.14, 0, -18, ap(t, v("мюнхен"))), ("Кьолн", "кьолн", 6.96, 50.94, 8, -18, ap(t, v("кьолн"))), ("Франкфурт", "франкфурт", 8.68, 50.11, 6, 36, ap(t, v("франкфурт")))):
            if kk <= 0: continue
            x, y = P2(lo, la); cap = s == "Берлин"; pl = ap(t, v("столицата")) if cap else 0; (poly(cx, [(x + (17 if q % 2 == 0 else 7.5) * math.cos(-math.pi / 2 + q * math.pi / 5) * back(kk), y + (17 if q % 2 == 0 else 7.5) * math.sin(-math.pi / 2 + q * math.pi / 5) * back(kk)) for q in range(10)], FR, 1, WHITE, 2.5) if cap else circ(cx, x, y, 9 * back(kk), FR, 1, WHITE, 3)); mlabel(cx, s, x + dx, y + dy, kk, INK, 25 + 5 * pl)
        x, y = P2(10.0, 53.55); pop(cx, x - 74, y - 12, ap(t, v("морско") - .2), lambda c: (circ(c, 0, 0, 34, WHITE, 1, INK, 3), c.scale(.17, .17), c.translate(0, 80), cargo(c, 8, 1.1)), sc=1.15); tag(cx, "най-голямото пристанище", 180, 168, ap(t, v("морско")), BLUE, 22)
    layer(cx, ap(t, c0, .5), fn)

# ---------- 8. Спри и помисли ----------
def scene_you(cx, t, T):
    head(cx, "Спри и помисли"); w = lambda s, n=1: W_(T, "s1", s, n); v = lambda s, n=1: W_(T, "s2", s, n); c0, c1 = T["s1"][1], T["s2"][0]; gmap(cx); rhine(cx, go(t, w("реин"), 2.6)); a = ap(t, w("алпите") - .2); [pop(cx, *(lambda q: (q[0], q[1] + 14))(P1(*p)), a, mount, 1.05, True, (.58, .56, .60)) for p in ((8.3, 46.75), (9.9, 46.8), (10.9, 47.3), (12.1, 47.35))]
    mlabel(cx, "Алпи", *P1(13.3, 46.95), a, INK, 25); mlabel(cx, "Северно море", *P1(4.9, 53.6), ap(t, w("северно")), BLUE, 24); mlabel(cx, "Рейн", *P1(6.4, 49.6), ap(t, w("реин")), RIV, 25); flow(cx, RH, t, ap(t, w("влива") + .6)); q = ap(t, w("къде")); ans = ap(t, v("по-висока") - .1)
    for s, wd, y, col in (("на север", "север", 200, BLUE), ("на юг", "на юг", 668, ACCENT)): k = ap(t, w("или на") + .1 if wd == "север" else w("на юг")); tag(cx, s, 330 if y < 300 else 128, y, k, col, 32)
    def vw(cx):
        if ans < 1:
            cx.set_source_rgb(.95, .93, .99); cx.paint(); text(cx, "Къде земята", 300, 110, 44, INK, q, "c"); text(cx, "е по-висока?", 300, 164, 44, INK, q, "c")
            for x, s, col, wd in ((160, "на юг", ACCENT, "на юг"), (440, "на север", BLUE, "или на")): k = ap(t, w(wd)); pop(cx, x, 286, k, lambda c, s=s, col=col: (rect(c, -120, -56, 240, 112, col, 1, INK, 4, 22), text(c, s, 0, 14, 42, WHITE, 1, "c")))
            countdown(cx, t, c0, c1, ap(t, w("спри")) * (1 - ap(t, c1 - .2, .4)), 300, 460, 58)
        if ans > 0:
            cx.push_group(); profile(cx, t, 1, 1, 1, go(t, v("реката") - .1, 1.6), 1); tag(cx, "юг", 62, 48, 1, ACCENT, 32); tag(cx, "север", 506, 48, 1, BLUE, 32); tick(cx, 142, 40, 22, ap(t, v("на юг")), OK, 11); k = ap(t, v("високо към")); line(cx, [(196, 118), (lerp(196, 500, k), lerp(118, 270, k))], ACCENT, k, 8); poly(cx, [(520, 280), (488, 280), (502, 252)], ACCENT, 1 if k > .95 else 0); tag(cx, "високо", 246, 104, k, ACCENT, 28); tag(cx, "ниско", 516, 240, ap(t, v("ниско")), BLUE, 28); tag(cx, "Рейн", 330, 536, ap(t, v("щом")), RIV, 32); cx.pop_group_to_source(); cx.paint_with_alpha(ans)
    view(cx, vw)

# ---------- 10. Да повторим ----------
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); x2 = lambda s, n=1: W_(T, "x2", s, n); gmap(cx); kn = ap(t, w("равнинна") - .2, .7); kp = max(0, (t - w("шестнаисет") + .2) / .07); c2 = T["x2"][0] - .4
    if kp > 0: clipm(cx); provinces(cx, kp, P1); cx.restore()
    if kn > 0: clipm(cx); pth(cx, rings(GER), P1); cx.clip(); [ell(cx, *P1(lo, la), a, b, (.99, .94, .50), .55 * kn * (1 - .6 * min(1, kp / 8))) for lo, la, a, b in ((8.2, 53.0, 90, 52), (10.6, 53.2, 96, 60), (13.0, 53.0, 90, 62))]; cx.restore()
    km = t - w("планинска") + .3; [gmount(cx, k, km - .15 * i) for i, k in enumerate(("alps", "sw", "th", "hz"))]; rhine(cx); marker(cx, trip(t, [(0, DUI), (T["x1"][1], SEAP - .05)])); mlabel(cx, "планини", *P1(11.6, 48.9), ap(t, w("планинска")), INK, 25); mlabel(cx, "равнини", *P1(10.6, 53.0), kn, (.45, .36, .04), 25); gdot(cx, 13.4, 52.52, "Берлин", ap(t, w("берлин")), 0, 34, 25)
    def vw(cx):
        vgrad(cx, 0, 420, (.54, .78, .96), (.95, .98, .99), 0, WW); clouds(cx, 0, 0, WW, [(.9, 60, .7, 0)]); hillsb(cx, 0, 420, 90, (.58, .76, .50), 5, 6); water(cx, 414, WH, t); k = ap(t, w("шестнаисет") - .1); text(cx, "16", 92, 112, 84 * max(.02, back(k)), VIOLET, k, "c"); tag(cx, "провинции", 254, 96, k, VIOLET, 30); pop(cx, 476, 178, ap(t, w("столица") - .1), dome, t, sc=.95); k = ap(t, w("има") - .1); tag(cx, "83 милиона души", 176, 176, k, INK, 30); tag(cx, "№ 1 в Съюза", 140, 236, ap(t, w("европеиския")), OK, 28)
        ki = ap(t, w("индустрия") - .3); pop(cx, 130, 408, ki, factory, t, sc=1.0); g = go(t, w("индустрия"), 1.4); cx.save(); cx.translate(lerp(-330, 280, g), 516); cx.scale(.98, .98); barge(cx, t); cx.restore(); ko = ap(t, w("износ") - .5); 
        if ko > 0: bigarrow(cx, 300, 556, 350, ko, OK, 76); text(cx, "износ", 414, 363, 38, WHITE, ap(t, w("износ") - .1), "c")
    view(cx, vw)
    def fn():
        vgrad(cx, 106, 600, (.52, .80, .97), (.97, .97, .90)); art.sun(cx, 1130, 220, 62, 1, t); clouds(cx, 0, 0, W, [(.1, 180, 1, 0), (.72, 170, .8, 0)]); cx.save(); cx.scale(W / WW, 1); hillsb(cx, 0, 610, 110, (.52, .74, .44), 5, 3); cx.restore(); rect(cx, 0, 600, W, 120, (.98, .88, .62)); cx.save(); cx.translate(20, 40); cx.scale(.98, .98); provinces(cx, max(0, (t - T["x2"][0]) / .06)); cx.restore(); pop(cx, 840, 430, ap(t, x2("кога") - .2), cal, t, sc=1.15); k = ap(t, x2("лятната")); text(cx, "?", 840, 530, 170, VIOLET, ap(t, x2("кога") + .3), "c")
        [art.person(cx, 1080 + i * 110, 610, .80, ap(t, x2("ваканция") - .2 + .2 * i), (art.BOY, art.FRIEND)[i], "smile", arms={"r": dict(hand=(60, -200))}) for i in range(2)]; tag(cx, "раздел „Оживи урока“", 800, 180, ap(t, x2("твои")), VIOLET, 40)
    layer(cx, ap(t, c2, .5), fn)

SCENES = [(["a0"], scene_open), (["m1"], scene_myth), (["b1", "b2"], scene_where), (["c1", "c2"], scene_relief), (["d1", "d2"], scene_ruhr), (["e1", "e2"], scene_trade), (["f1", "f2"], scene_fed), (["s1", "s2"], scene_you), (["m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
