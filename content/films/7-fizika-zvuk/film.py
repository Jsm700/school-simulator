# Филмче „Звук“ (физика 7 кл., Клет, урок 35, стр. 80–81). Води собственият ти глас на запис; вълната се смята в zvuk.py
# python3 film.py → film.mp4 ; python3 film.py 12 40 → кадри ; python3 film.py tl. Звукът: R2 films-audio/7-fizika-zvuk/audio/
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from zvuk import *
SUBJ, TITLE = "Физика и астрономия · 7. клас", "Звук"
at, W_ = make_sync(LINES, os.path.join(HERE, "audio"))
def head(cx, s=""): header(cx, SUBJ, TITLE, s)
def clip(cx): cx.new_path(); cx.rectangle(0, 106, W, 614); cx.clip()
def room(cx, y=640): vgrad(cx, 106, y, ROOM0, ROOM1); rect(cx, 0, y, W, 90, WOODC, 1, INK, 3); line(cx, [(0, y + 20), (W, y + 20)], (.60, .42, .27), 1, 3)
def panel(cx, x, y, w, h, k, col=WHITE, r=24):
    """начало на каре с изскачане; викащият затваря с cx.restore()"""
    b = max(.01, back(k)); cx.save(); cx.translate(x + w / 2, y + h / 2); cx.scale(b, b); cx.translate(-x - w / 2, -y - h / 2); rect(cx, x, y, w, h, col, 1, INK, 4, r); cx.new_path(); rrect(cx, x + 3, y + 3, w - 6, h - 6, r - 3); cx.clip()

# ---------- 1. Гласът на запис ----------
def scene_open(cx, t, T):
    head(cx, ""); w = lambda s, n=1: W_(T, "a0", s, n); v = lambda s, n=1: W_(T, "a1", s, n); cx.save(); clip(cx); room(cx); play = ap(t, w("запис") - .5) * (1 - ap(t, w("друг") + .6)); odd = ap(t, w("странно") - .1); fr = ap(t, w("наоколо") - .4)
    art.person(cx, 400, 536, 1.5, 1, art.BOY, "neutral" if odd > .5 else "smile", arms={"r": dict(hand=(74, -108)), **({"l": dict(hand=(-84 - 11 * math.sin(t * 9), -172), bend=-1)} if .3 < t < w("чувал") + .1 else {})}, look=(5, 0) if t > w("чувал") else (0, 0)); cx.save(); cx.translate(522, 356); cx.rotate(.12); rec(cx, .62, t); cx.restore(); arcs(cx, 494, 322, t, play, math.pi * .82, math.pi * 1.18, r0=14, r1=62, n=3, v=44, lw=5)
    k = odd * (1 - ap(t, v("никой") - .2)); text(cx, "?", 250, 300, 120 + 8 * math.sin(t * 2.4), VIOLET, k, "c"); tag(cx, "мой глас ли е това?", 250, 180, ap(t, w("друг") - .2) * (1 - ap(t, v("днес") - .4)), INK, 30)
    if fr > 0:
        cx.save(); cx.translate(lerp(420, 0, ease(fr)), 0); n = 5 * math.sin(t * 5) * ap(t, w("точно") - .2); art.person(cx, 850, 548, 1.28, 1, MOM, "smile", look=(-5, 0), tilt=n); art.person(cx, 1060, 560, 1.16, 1, BOY2, "smile", look=(-5, 0), tilt=-n); cx.restore(); tag(cx, "точно така звучиш", 950, 210, ap(t, w("точно") - .1) * (1 - ap(t, v("днес") - .4)), OK, 36)
    mv = ap(t, v("днес") - .3, .6)
    if mv > 0:
        cx.push_group(); vgrad(cx, 106, 720, ROOM0, ROOM1)
        for i, (wd, s) in enumerate((("откъде", "откъде тръгва"), ("през какво", "през какво минава"), ("собственият", "твоят глас"))):
            k = ap(t, v(wd) - .15); x = 48 + i * 404
            if k <= .02: continue
            panel(cx, x, 170, 376, 400, k)
            if i == 0: vgrad(cx, 170, 570, (.86, .93, 1), WHITE, x, 376); fork(cx, x + 188, 566, 1.0, 9, t); arcs(cx, x + 238, 290, t, 1, r1=130, n=3); arcs(cx, x + 138, 290, t, 1, math.pi - .55, math.pi + .55, r1=130, n=3)
            if i == 1: vgrad(cx, 170, 570, (.86, .93, 1), WHITE, x, 376); AIR1.draw(cx, t, -9, A=22)
            if i == 2: vgrad(cx, 170, 570, (.93, .88, 1), WHITE, x, 376); art.person(cx, x + 172, 560, 1.45, 1, art.BOY, "open", look=(4, 0)); arcs(cx, x + 210, 326, t, 1, r1=140, n=3)
            cx.restore(); text(cx, s, x + 188, 632, 32, INK, k, "c")
        cx.pop_group_to_source(); cx.paint_with_alpha(mv)
    cx.restore()
AIR1 = Air(440, 840, 190, 560, 27, 5)

# ---------- 2. Мит или факт: певицата и чашата ----------
GX_, GY_, GS = 800, 612, 1.05
def singer(cx, t, sing): art.person(cx, 250, 560, 1.5, 1, LADY, "open" if sing > .1 else "smile", arms={"r": dict(hand=(66, -92)), "l": dict(hand=(-52, -70))}, look=(5, 0)); arcs(cx, 288, 330, t, sing, -.34, .40, r0=30, r1=400, n=7, lw=7, v=150)
def tablem(cx): room(cx, 660); rect(cx, 590, 612, 420, 22, WOODC, 1, INK, 4, 8); [rect(cx, x, 634, 22, 90, mix(WOODC, INK, .15), 1, INK, 3) for x in (616, 962)]
def mythpic(cx, t, T, m):
    head(cx, "Мит или факт?"); cx.save(); clip(cx); w = lambda s, n=1: W_(T, m, s, n); tablem(cx); goblet(cx, GX_, GY_, GS); singer(cx, t, ap(t, w("певец") - .1)); k = ap(t, w("счупи") - .1); text(cx, "?", 1040, 400, 130 + 8 * math.sin(t * 2.2), VIOLET, k, "c"); k = ap(t, w("доко") - .3); tag(cx, "без да я докосва", 640, 178, k, INK, 32); sign(cx, 1050, 700, ap(t, w("мит")), "МИТ", BAD, .8); sign(cx, 1186, 700, ap(t, w("факт")), "ФАКТ", OK, .8); cx.restore()
def scene_myth(cx, t, T): mythpic(cx, t, T, "m1")
def swing(cx, t, t0, k):
    """люлка в рамка: всеки тласък идва в най-лявата точка, точно навреме → замахът расте"""
    if k <= 0: return
    X, Y, L, P = 1084, 150, 236, 1.55; n = max(0, (t - t0) / P); i = int(n); A = [.16, .34, .50, .64, .74, .80][min(i, 5)]; A0 = [.10, .16, .34, .50, .64, .74][min(i, 5)]; u = n - i
    th = -(A0 if u < .25 else A) * math.cos(TAU * u) if u < .75 else -A * math.cos(TAU * u)
    cx.push_group(); panel(cx, 926, 124, 330, 372, 1); vgrad(cx, 124, 496, (.80, .91, .99), (.95, .98, 1), 926, 330); rect(cx, 926, 452, 330, 44, (.56, .74, .42), 1, INK, 3); line(cx, [(948, 452), (980, Y), (1188, Y), (1220, 452)], WOODC, 1, 11)
    cx.save(); cx.translate(X, Y); cx.rotate(-th); line(cx, [(-24, 0), (-24, L)], INK, 1, 4); art.person(cx, 0, L + 2, .56, 1, art.BOY, "smile", look=(3, 0)); line(cx, [(24, 0), (24, L)], INK, 1, 4); rect(cx, -42, L, 84, 13, WOODC, 1, INK, 3, 4); cx.restore()
    if u < .30: kk = min(1, (.30 - u) / .12); x0 = X - math.sin(A0) * L - 78; yy = Y + L * .72; arrow(cx, max(934, x0), yy, max(934, x0) + 56, yy, kk, BAD, 9)
    cx.restore(); cx.pop_group_to_source(); cx.paint_with_alpha(k); tag(cx, "всеки път навреме", 1084, 530, k, BAD, 28)
def scene_fact(cx, t, T):
    w = lambda s, n=1: W_(T, "m2", s, n); f = w("факт", 2); br = w("пръсва") + .1; sw = w("като люлка")
    if t < f - .05: mythpic(cx, t, T, "m2"); return
    head(cx, "Факт!"); cx.save(); clip(cx); tablem(cx); g0 = w("пее много") - .1; g = max(0, min(1, (t - g0) / (br - g0))); am = 30 * g**1.6; ph = math.sin(TAU * 2.6 * t); sing = ap(t, w("улучи") - .3) * (1 - ap(t, br + .2, .5))
    singer(cx, t, max(sing, .0)); sign(cx, 1186, 700, 1, "ФАКТ", OK, .8)
    if t < br: goblet(cx, GX_, GY_, GS, am * ph)
    else: shards(cx, GX_, GY_, t - br, GS)
    [glow(cx, GX_ - 150 + (j * 97) % 300, GY_ - 6, 26, WHITE, max(0, math.sin(t * 2.6 + j * 1.9))**3 * ap(t, br + .9)) for j in range(6)]; fl = max(0, 1 - (t - br) / .3) if t >= br else 0; fl and glow(cx, GX_, 400, 300, WHITE, fl)
    ks = ap(t, sw - .2) * (1 - ap(t, w("накрая") - .2)); swing(cx, t, sw + .7, ks); k = ap(t, w("своя") - .2) * (1 - ap(t, br - .1, .3)) * (1 - ks)      # отгоре: ръбът става овал ту на едната, ту на другата страна
    if k > 0:
        cx.save(); cx.translate(1120, 260); cx.scale(back(k), back(k)); circ(cx, 0, 0, 104, WHITE, 1, INK, 4); d = max(am * 1.05, 2.5) * ph; cx.new_path(); cx.save(); cx.scale(62 + d, 62 - d); cx.arc(0, 0, 1, 0, TAU); cx.restore(); cx.set_source_rgba(.80, .92, .99, .9); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(6); cx.stroke(); dash(cx, [pol(0, 0, i * TAU / 40, 62) for i in range(41)], MUTED, 1, 2.5, (6, 6)); cx.restore(); text(cx, "отгоре", 1120, 396, 26, MUTED, k, "c")
    tag(cx, "своя честота", 800, 178, ap(t, w("своя") - .1) * (1 - ap(t, w("улучи") - .3)), VIOLET, 34); tag(cx, "същата честота", 640, 178, ap(t, w("улучи") - .1) * (1 - ap(t, w("люлее") - .3)), SND, 34); tag(cx, "люлее се все повече", 640, 178, ap(t, w("люлее") - .1) * (1 - ap(t, br - .1, .3)), BAD, 34); tag(cx, "звукът пренася енергия", 700, 200, ap(t, w("пренася") - .2), OK, 42); cx.restore()

# ---------- 3. Източникът трепти ----------
def scene_src(cx, t, T):
    head(cx, "Откъде тръгва звукът?"); w = lambda s, n=1: W_(T, "b1", s, n); v = lambda s, n=1: W_(T, "b2", s, n); cx.save(); clip(cx); p2 = ap(t, T["b2"][0] - .5, .5)
    if p2 < 1:
        vgrad(cx, 106, 720, ROOM0, ROOM1); mv = go(t, w("трептят") - .5, .9); cx.save(); cx.translate(0, lerp(0, -76, mv)); cx.translate(640, 400); cx.scale(lerp(1, .8, mv), lerp(1, .8, mv)); cx.translate(-640, -400); ex, y = 470, 430; rect(cx, -300, y, 770, 34, WOODC, 1, INK, 4); rect(cx, 380, y + 34, 34, 420, mix(WOODC, INK, .15), 1, INK, 4)
        pl = w("дръпни") + .1; rel = pl + 1.1; am = 0 if t < pl else -78 * go(t, pl, .8) if t < rel else 78 * math.exp(-(t - rel) * .16); ruler(cx, ex, y, am, t); hx = 330; press = ap(t, w("притисни") - .3)
        rect(cx, hx - 120, y - 52 - 60 * (1 - press), 130, 40, (.98, .84, .70), press, INK, 4, 18); [rect(cx, hx - 10, y - 50 - 60 * (1 - press) + i * 9, 44, 10, (.98, .84, .70), press, INK, 2.5, 5) for i in range(4)]; rect(cx, hx - 290, y - 58 - 60 * (1 - press), 180, 52, art.BOY["shirt"], press, INK, 4, 10)
        if t < rel: k = ap(t, pl); fy = y + 78 * go(t, pl, .8); circ(cx, ex + 420, fy - 26, 17, (.98, .84, .70), k, INK, 4)
        else: arcs(cx, ex + 350, y - 40, t, ap(t, rel + .1), -math.pi / 2 - .7, -math.pi / 2 + .7, r0=60, r1=230, n=4, v=80); tag(cx, "трепти", ex + 560, y + 10, ap(t, w("трепти") - .1), VIOLET, 40)
        cx.restore()
        if mv > .4:
            for i, (wd, s, x) in enumerate((("струните", "струни", 420), ("гласните", "гласни струни", 830))):
                k = ap(t, w(wd) - .2)
                if k <= .02: continue
                panel(cx, x, 420, 380, 200, k); vgrad(cx, 420, 620, (.98, .94, .86) if i == 0 else (1, .88, .86), WHITE, x, 380)
                if i == 0:
                    rect(cx, x - 10, 446, 410, 148, (.76, .44, .22), 1, INK, 3); rect(cx, x + 320, 440, 14, 160, (.95, .86, .66), 1, INK, 3)
                    for j in range(4): y_ = 470 + j * 33; a = 9 - j * 1.4; [line(cx, [(x + u * 32, y_ + a * math.sin(math.pi * u / 10) * math.sin(TAU * 6 * t + j + q * .9)) for u in range(11)], (.93, .93, .96), 1 if q == 0 else .4, 4 - j * .5) for q in range(3)]
                else:
                    g = 13 + 12 * math.sin(TAU * 4 * t); circ(cx, x + 190, 520, 88, (.86, .46, .46), 1, INK, 4); cx.new_path(); cx.move_to(x + 190, 446); cx.curve_to(x + 190 + g, 490, x + 190 + g * 1.8, 560, x + 190 + g * 1.5, 588); cx.line_to(x + 190 - g * 1.5, 588); cx.curve_to(x + 190 - g * 1.8, 560, x + 190 - g, 490, x + 190, 446); cx.set_source_rgb(.22, .08, .12); cx.fill()
                    for sd in (-1, 1): cx.new_path(); cx.move_to(x + 190, 446); cx.curve_to(x + 190 + sd * g, 490, x + 190 + sd * g * 1.8, 560, x + 190 + sd * g * 1.5, 588); cx.set_source_rgb(.99, .95, .92); cx.set_line_width(13); cx.stroke()
                cx.restore(); text(cx, s, x + 190, 656, 30, INK, k, "c")
        tag(cx, "източник на звук = тяло, което трепти", 640, 178, ap(t, w("източник") - .1), VIOLET, 38)
    if p2 > 0:
        cx.push_group(); room(cx, 650); hit = v("удряме") + .25; tch = v("топче") + .1; amp = 0 if t < hit else 2.2; rect(cx, 420, 590, 200, 60, (.80, .62, .42), 1, INK, 4, 8); fork(cx, 520, 596, 1.15, amp, t)
        tag(cx, "много бързо", 900, 300, ap(t, v("бързо") - .1) * (1 - ap(t, hit + .6)), VIOLET, 36); tag(cx, "много малко", 900, 372, ap(t, v("малко") - .1) * (1 - ap(t, hit + .6)), VIOLET, 36)
        if T["b2"][0] - .4 < t < hit + .5: u = go(t, hit - .5, .5) - go(t, hit, .5) - .12 * math.sin((t - T["b2"][0]) * 1.6) * (t < hit - .5); cx.save(); cx.translate(lerp(250, 418, u), 262); cx.rotate(-.35); line(cx, [(0, 0), (-150, 70)], WOODC, 1, 12); circ(cx, 0, 0, 25, (.86, .24, .20), 1, INK, 4); cx.restore()
        arcs(cx, 600, 250, t, ap(t, hit), r1=170); arcs(cx, 440, 250, t, ap(t, hit), math.pi - .55, math.pi + .55, r1=170); tag(cx, "изглежда неподвижен", 250, 420, ap(t, v("изглежда") - .1) * (1 - ap(t, v("доближаваме") - .2)), MUTED, 32)
        k = ap(t, v("доближаваме") - .3)
        if k > 0:
            px, py, L = 592, 130, 118; near = go(t, v("доближаваме") - .2, tch - v("доближаваме") + .2); kick = 0
            if t > tch: P = .82; n = int((t - tch) / P); u = ((t - tch) % P) / P; kick = (.62, .46, .70, .54)[n % 4] * math.sin(math.pi * u)
            sx = lerp(330, 0, near); X = px + sx + (L + 60) * math.sin(kick); Y = py + (L + 60) * math.cos(kick); line(cx, [(px + sx, 106), (px + sx, py), (X, Y)], INK, k, 3); circ(cx, X + 1, Y, 21, (.98, .98, .94), k, INK, 4); tag(cx, "отскача", 790, 250, ap(t, v("отскача") - .1), SND, 38)
        k = ap(t, v("значи") - .1)
        if k > 0: cx.save(); cx.translate(1010, 460); cx.scale(back(k), back(k)); circ(cx, 0, 0, 150, WHITE, 1, INK, 7); cx.save(); cx.new_path(); cx.arc(0, 0, 146, 0, TAU); cx.clip(); fork(cx, 0, 380, 1.32, 24, t, f=4); cx.restore(); line(cx, [(108, 108), (176, 176)], INK, 1, 24); cx.restore(); tag(cx, "трепти, само че малко и бързо", 1000, 690, k, VIOLET, 29)
        cx.pop_group_to_source(); cx.paint_with_alpha(p2)
    cx.restore()

# ---------- 4. Вълната ----------
AF = Air(196, 1110, 190, 600, 28, 8); HI = AF.near(640, 395)
def field(cx, t, since, k=1.0): vgrad(cx, 106, 720, (.90, .95, 1), WHITE); fork(cx, 92, 690, 1.25, 8 if t > since else 0, t, f=210 / 250); AF.draw(cx, t, since, k, HI)
def scene_wave(cx, t, T):
    head(cx, "Как пътува звукът?"); w = lambda s, n=1: W_(T, "c1", s, n); v = lambda s, n=1: W_(T, "c2", s, n); cx.save(); clip(cx); p2 = ap(t, w("въздуха") - .7, .6); c2 = T["c2"][0]
    if p2 < 1:
        vgrad(cx, 106, 250, (.74, .88, .98), (.93, .97, 1)); cx.new_path(); cx.rectangle(0, 226, W, 60); cx.set_source_rgb(.52, .74, .42); cx.fill(); g = cairo.LinearGradient(0, 270, 0, 720); g.add_color_stop_rgb(0, .52, .76, .90); g.add_color_stop_rgb(1, .24, .52, .74); cx.set_source(g); cx.new_path(); cx.rectangle(0, 270, W, 450); cx.fill(); line(cx, [(0, 270), (W, 270)], INK, 1, 3); art.person(cx, 170, 306, .66, 1, art.BOY, "smile", arms={"r": dict(hand=(66, -100))}, look=(5, 4)); X, Y = 660, 480; dr = w("пусни") + .1; u = (t - dr) / .75
        if 0 <= u < 1: circ(cx, lerp(216, X, u), 238 + (Y - 238) * u - 150 * 4 * u * (1 - u) * .5, 15, (.50, .48, .48), 1, INK, 3)
        if u >= 1:
            s = t - dr - .75
            for i in range(9):
                r = 118 * (s - i * .42)
                if r > 3: cx.new_path(); cx.save(); cx.translate(X, Y); cx.scale(1, .40); cx.arc(0, 0, r, 0, TAU); cx.restore(); q = max(0, 1 - r / 760); cx.set_source_rgba(1, 1, 1, .95 * q); cx.set_line_width(8 * q + 2); cx.stroke(); cx.new_path(); cx.save(); cx.translate(X, Y + 7); cx.scale(1, .40); cx.arc(0, 0, r, 0, TAU); cx.restore(); cx.set_source_rgba(.10, .30, .50, .45 * q); cx.set_line_width(5); cx.stroke()
    if p2 > 0:
        cx.push_group(); since = w("камертонът") + .1; field(cx, t, since); on = t > since; circ(cx, *(lambda p: (p[0] + AF.disp(p[0], t, since=since), p[1]))(AF.P[HI]), 7 + 8 * ap(t, c2 - .3), mix(DOT, YEL, ap(t, c2 - .3)), 1, INK if t > c2 - .3 else None, 3)
        def crest(q0):   # x на сгъстяване/разреждане, най-близо до x0+… (ds/dx най-малко/най-голямо)
            ph = (210 * (t - since) - q0 * 250) % 250; return AF.x0 + ph
        for wd, q0, s, col in (("сгъстява", 0.0, "сгъстяване", SND), ("разрежда", .5, "разреждане", BLUE)):
            k = ap(t, w(wd) - .1) * (1 - ap(t, c2 - .3))
            if k > 0:
                x = crest(q0) + 250; e = min(1, (x - AF.x0 - 250) / 30, (AF.x0 + 500 - x) / 30) * (1 if 210 * (t - since) > x - AF.x0 else 0); rect(cx, x - 34, 172, 68, 446, col, .16 * k * max(0, e)); text(cx, s, x, 654 if q0 == 0 else 162, 28, col, k * max(0, e), "c")
        tag(cx, "звукова вълна", 960, 156, ap(t, w("звукова") - .1) * (1 - ap(t, c2 - .3)), VIOLET, 40)
        k = ap(t, v("всяка") - .2)
        if k > 0: hx, hy = AF.P[HI]; line(cx, [(hx, hy - 46), (hx, hy + 46)], INK, k, 3.5); arrow(cx, hx, hy - 60, hx - 40, hy - 60, k, INK, 5); arrow(cx, hx, hy - 60, hx + 40, hy - 60, k, INK, 5); tag(cx, "люлее се на място", hx, hy - 88, k, INK, 30)
        k = ap(t, v("енергия") - .2); arrow(cx, 300, 660, 560, 660, k, SND, 11); tag(cx, "енергия", 430, 640, k, SND, 32); tick(cx, 600, 652, 26, k, OK, 11); k = ap(t, v("вещество") - .2); tag(cx, "вещество", 860, 664, k, INK, 32)
        if k > 0: [line(cx, [(990 - 20, 654 - s_ * 20), (990 + 20, 654 + s_ * 20)], BAD, k, 11) for s_ in (-1, 1)]
        cx.pop_group_to_source(); cx.paint_with_alpha(p2)
    cx.restore()

# ---------- 5. Честота ----------
def scene_freq(cx, t, T):
    head(cx, "Честота"); w = lambda s, n=1: W_(T, "d1", s, n); cx.save(); clip(cx); vgrad(cx, 106, 720, (.20, .24, .44), (.52, .54, .74)); circ(cx, 90, 180, 34, (.97, .94, .78), 1); mx, my = 330 + 14 * math.sin(t * 1.7), 330 + 12 * math.sin(t * 2.3); arcs(cx, 420, 330, t, 1, -.35, .35, (1, .82, .42), 50, 520, 13, 5, 190); mosquito(cx, mx, my, 1.75, t); ear(cx, 1010, 340, 1.5)
    k = ap(t, w("петстотин") - .5); n = int(500 * min(1, max(0, (t - w("петстотин") + .4) / 1.5)))
    if k > 0: rect(cx, 176, 470, 330, 132, WHITE, k, INK, 4, 20); text(cx, ("≈ " if n >= 500 else "") + str(n), 341, 534, 62, VIOLET, k, "c"); text(cx, "пъти в секунда", 341, 580, 28, INK, k, "c")
    k = ap(t, w("въздухът") - .2)
    if k > 0: rect(cx, 836, 530, 330, 72, WHITE, k, INK, 4, 20); text(cx, "≈ 500 пъти в секунда", 1001, 577, 27, VIOLET, k, "c")
    k = ap(t, w("честотата") - .2); tag(cx, "честота на звука", 660, 168, k, VIOLET, 42); k = ap(t, w("същата") - .2)
    if k > 0:
        rect(cx, 40, 622, 1200, 86, WHITE, .96 * k, INK, 3, 16)
        for x0, s in ((200, "източник"), (820, "ухо")): text(cx, s, x0 - 20, 674, 28, INK, k, "r"); line(cx, [(x0 + j * 4, 665 - 24 * math.sin(j * .30 - t * 9)) for j in range(86)], SND, k, 5)
        text(cx, "=", 640, 682, 54, OK, k, "c")
    cx.restore()

# ---------- 6. Среда ----------
JAR = [(random.Random(i).uniform(-168, 168), random.Random(i + 900).uniform(-330, -14), random.Random(i + 70).random() * 6) for i in range(90)]
def bell(cx, t, air_, ring, x=560, y=610, s=1.0):
    cx.save(); cx.translate(x, y); cx.scale(s, s); alarm(cx, 0, -14, 1.3, t, ring)
    for i, (a, b, p) in enumerate(JAR):
        q = max(0, min(1, air_ * 90 - i + .5))
        if q > 0 and a * a / 188**2 + max(0, -b - 180)**2 / 172**2 < 1: circ(cx, a + 7 * math.sin(t * 2 + p), b + 7 * math.cos(t * 1.7 + p), 5.5, DOT, .75 * q)
    cx.new_path(); cx.move_to(-190, 0); cx.line_to(-190, -180); cx.curve_to(-190, -405, 190, -405, 190, -180); cx.line_to(190, 0); cx.set_source_rgba(.80, .92, .99, .20); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(5); cx.stroke(); circ(cx, 0, -364, 15, (.80, .92, .99), 1, INK, 4); line(cx, [(-150, -60), (-150, -190), (-122, -270)], WHITE, .9, 10); rect(cx, -240, 0, 480, 26, STEEL, 1, INK, 4, 8); cx.restore()
def scene_medium(cx, t, T):
    head(cx, "Без среда няма звук"); w = lambda s, n=1: W_(T, "e1", s, n); v = lambda s, n=1: W_(T, "e2", s, n); cx.save(); clip(cx); room(cx, 636); p0, p1 = w("помпата") - .1, w("накрая") + .2; a = 1 - max(0, min(1, (t - p0) / (p1 - p0))); loud = a**.7; p2 = ap(t, T["e2"][0] - .5, .5)
    line(cx, [(640, 660), (640, 690), (960, 690), (960, 620)], INK, 1, 20); line(cx, [(640, 660), (640, 690), (960, 690), (960, 620)], (.55, .58, .64), 1, 12); st = 40 * math.sin(t * 6) * (1 if p0 < t < p1 else 0); line(cx, [(960, 430 + st), (960, 520)], STEEL, 1, 12); rect(cx, 900, 416 + st, 120, 20, WOODC, 1, INK, 4, 8); rect(cx, 916, 500, 88, 132, (.36, .52, .74), 1, INK, 4, 10); text(cx, "помпа", 960, 578, 24, WHITE, 1, "c")
    if p0 < t < p1: [circ(cx, 1010 + 130 * u, 520 - 60 * u, 5.5, DOT, 1 - u) for u in [((t * 1.2 + i / 6) % 1) for i in range(6)]]
    bell(cx, t, a, 1); arcs(cx, 560, 420, t, loud * ap(t, w("звъни") - .1), math.pi - .6, math.pi + .6, r0=205, r1=400, n=5, amp=1); arcs(cx, 560, 420, t, loud * ap(t, w("звъни") - .1), -.6, .6, r0=205, r1=400, n=5); tag(cx, "чува се", 180, 200, ap(t, w("чуваме") - .1) * (1 - ap(t, w("затихва") - .1)), OK, 36); tag(cx, "затихва", 180, 200, ap(t, w("затихва") - .1) * (1 - ap(t, w("накрая") - .1)), ACCENT, 36); tag(cx, "чукчето удря, тихо е", 210, 200, ap(t, w("удря") - .1), BAD, 34)
    if p2 > 0:
        cx.push_group(); vgrad(cx, 106, 720, (.93, .95, 1), WHITE); vk = ap(t, v("вакуум") - .4)
        for i, (wd, s, c0, st_) in enumerate((("газ", "газ", (.90, .95, 1), 46), ("течност", "течност", (.66, .84, .96), 25), ("твърдо", "твърдо тяло", (.80, .82, .87), 20))):
            k = ap(t, v(wd) - .15); x = 44 + i * 304
            if k <= .02: continue
            panel(cx, x, 200, 284, 330, k); rect(cx, x, 200, 284, 330, c0, 1); AE[i].draw(cx, t, -9, r=6.5, A=(20, 11, 7)[i], v=(110, 210, 330)[i]); cx.restore(); text(cx, s, x + 142, 580, 32, INK, k, "c"); tick(cx, x + 142, 640, 26, k, OK, 11)
        if vk > .04:
            x = 956; panel(cx, x, 200, 284, 330, vk); rect(cx, x, 200, 284, 330, (.07, .08, .18), 1); text(cx, "няма какво", x + 142, 356, 30, WHITE, ap(t, v("няма какво") - .1), "c"); text(cx, "да трепти", x + 142, 394, 30, WHITE, ap(t, v("няма какво") - .1), "c"); cx.restore(); text(cx, "вакуум", x + 142, 580, 32, INK, vk, "c"); [line(cx, [(x + 142 - 22, 630 - s_ * 22), (x + 142 + 22, 630 + s_ * 22)], BAD, ap(t, v("звук няма") - .1), 11) for s_ in (-1, 1)]
        tag(cx, "звукът има нужда от среда", 640, 162, ap(t, v("среда") - .2), VIOLET, 40); cx.pop_group_to_source(); cx.paint_with_alpha(p2)
    cx.restore()
AE = [Air(44 + i * 304 - 20, 44 + i * 304 + 310, 206, 528, st_, 4 + i) for i, st_ in enumerate((46, 27, 21))]

# ---------- 7. Скорост; твоят глас ----------
def scene_speed(cx, t, T):
    w = lambda s, n=1: W_(T, "f1", s, n); v = lambda s, n=1: W_(T, "f2", s, n); p2 = ap(t, T["f2"][0] - .5, .5); head(cx, "Къде звукът е най-бърз?" if p2 < .5 else "Тайната на твоя глас"); cx.save(); clip(cx)
    if p2 < 1:
        vgrad(cx, 106, 720, (.95, .96, .99), WHITE); X0, PX = 60, 1130 / 5800; rep = w("седемнадесет") + 1.15
        for i, (wd, s, vv, c, c1) in enumerate((("въздуха", "въздух", 340, (.88, .95, 1), BLUE), ("вода", "вода", 1480, (.62, .82, .95), (.10, .36, .62)), ("стомана", "стомана", 5800, (.78, .80, .86), (.30, .34, .44)))):
            y = 196 + i * 166; k = ap(t, w(wd) - .3); L = vv * PX
            if k <= 0: continue
            rect(cx, X0 - 20, y, 1190, 92, c, k, INK, 3, 14); text(cx, s, X0, y - 14, 32, INK, k); text(cx, ("≈ " if i else "≈ ") + str(vv) + " m/s", X0 + 1150, y - 14, 32, c1, k, "r"); u = max(0, min(1, (t - w(wd)) / 1.1)) if t < rep else max(0, min(1, (t - rep) / 1.6)); xx = X0 + L * u; rect(cx, X0, y + 58, L * u, 14, SND, .85 * k, None, 0, 5)
            for j in range(4 if i else 2): cx.new_path(); r = 26 - j * 5; cx.arc(xx - 20 - j * 15 + 20, y + 40, r, -.8, .8); cx.set_source_rgba(*SND, k * (1 - j * .22)); cx.set_line_width(6); cx.stroke()
            if i: text(cx, ("", "над 4 пъти по-бърз", "около 17 пъти по-бърз")[i], 640, y - 14, 30, INK, ap(t, w(("", "четири пъти", "седемнадесет")[i]) - .1), "c")
        text(cx, "Толкова минава звукът за 1 секунда", 640, 672, 30, MUTED, ap(t, w("секунда") - .3), "c")
    if p2 > 0:
        cx.push_group(); vgrad(cx, 106, 720, (.94, .92, 1), WHITE); ka = ap(t, v("само през въздуха") - .2); kb = ap(t, v("костите") - .4); kr = ap(t, v("записът") - .3); hx, hy = 380, 410; profile(cx, hx, hy, 1.35); mx, my = hx + 208, hy + 92; ex, ey = hx - 40, hy + 8
        if kb > 0:   # през костите: от гърлото по челюстта и черепа до вътрешното ухо
            for q, P in enumerate(([(hx + 60, hy + 200), (hx + 40, hy + 140), (hx - 6, hy + 92), (ex + 6, ey + 24)], [(mx - 70, my + 20), (mx - 130, my + 52), (hx - 8, hy + 112), (ex, ey + 30)])): beam(cx, P, go(t, v("костите") - .2, 1.0), t, SND, 9, kb, head=False)
            glow(cx, ex, ey, 70, SND, .5 * kb * (1 + .3 * math.sin(t * 9)))
        ear(cx, ex, ey, .52); arcs(cx, mx + 6, my, t, 1, -.6, .6, BLUE, 16, 190 if ka < .5 else 300, 5, 7, 90); ks = ap(t, v("себе си") - .2)
        if ks > 0: Z = ((mx + 24, my - 20), (mx + 110, hy - 400), (hx - 330, hy - 420), (ex - 20, ey - 16)); C = [tuple(sum(c * p[d] for c, p in zip(((1 - u)**3, 3 * u * (1 - u)**2, 3 * u * u * (1 - u), u**3), Z)) for d in (0, 1)) for u in [i / 40 for i in range(41)]]; beam(cx, C, go(t, v("себе си") - .1, 1.2), t, BLUE, 7, ks, head=False)
        tag(cx, "през въздуха", 640, 190, ks, BLUE, 32); tag(cx, "през костите", 250, 690, kb, SND, 32)
        if kr < 1: art.person(cx, 1040, 560, 1.4, 1 - kr, BOY2, "smile", look=(-5, 0)); tag(cx, "другите: само въздухът", 1010, 690, ka * (1 - kr), BLUE, 30)
        k = ap(t, v("ниските") - .3) * (1 - kr)
        if k > 0: rect(cx, 700, 150 + 90, 210, 96, WHITE, k, INK, 3, 16); line(cx, [(716 + j * 3, 288 - 27 * math.sin(j * .11 - t * 5)) for j in range(60)], SND, k, 6); text(cx, "ниски тонове", 805, 366, 25, SND, k, "c")
        if kr > 0: cx.save(); cx.translate(1000, 480); cx.push_group(); rec(cx, 1.25, t); cx.pop_group_to_source(); cx.paint_with_alpha(kr); cx.restore(); tag(cx, "записът: само въздухът", 1000, 690, kr, BLUE, 32)
        tag(cx, "по-плътно", hx - 210, 190, ap(t, v("плътно") - .1), VIOLET, 34); cx.pop_group_to_source(); cx.paint_with_alpha(p2)
    cx.restore()

# ---------- 8. Ехо ----------
CX0, SX0 = 1010, 250
def valley(cx, t): vgrad(cx, 106, 640, (.66, .84, .98), (.96, .98, 1)); clouds(cx, t, 0, 900, [(.15, 180, .9, 7), (.62, 220, .7, 6)]); cliff(cx, CX0); cx.new_path(); cx.move_to(0, 626); cx.curve_to(400, 604, 760, 660, 1040, 634); cx.line_to(W, 640); cx.line_to(W, 720); cx.line_to(0, 720); cx.close_path(); cx.set_source_rgb(.52, .74, .40); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(3); cx.stroke()
def shout(cx, t, op=True): art.person(cx, 200, 520, 1.15, 1, art.BOY, "open" if op else "smile", arms={"r": dict(hand=(44, -146), bend=1)}, look=(5, 0))
def echo(cx, u, dur=1.0, k=1.0):
    """u = секунди от викането; за dur стига до скалата, за още dur се връща"""
    if u < 0 or u > 2 * dur + .25: return
    f = u / dur; q = k * (1 - max(0, (u - 2 * dur) / .25))
    if f <= 1: wavefront(cx, lerp(SX0, CX0 - 6, f), 330, 430, 1, q)
    else: wavefront(cx, max(SX0 - 5, lerp(CX0 - 6, SX0, f - 1)), 340, 420, -1, q, BLUE, cv=22)
def scene_echo(cx, t, T):
    head(cx, "Ехо"); w = lambda s, n=1: W_(T, "g1", s, n); cx.save(); clip(cx); p2 = ap(t, w("празна") - .7, .5); s0 = w("викаш")
    if p2 < 1: valley(cx, t); echo(cx, t - s0, .95); d = t - s0 - 1.9 - .5; echo(cx, d, .95) if d > 0 and False else None; shout(cx, t, t < s0 + .9); tag(cx, "Е-хо-о!", 400, 270, ap(t, s0 - .1) * (1 - ap(t, s0 + 1.0)), SND, 40); tag(cx, "…хо-о!", 330, 250, ap(t, max(w("ехо") - .2, s0 + 1.9)), BLUE, 38); tag(cx, "отразява се", 830, 200, ap(t, w("връща") - .1), VIOLET, 34)
    if p2 > 0:
        cx.push_group(); cu = go(t, w("завеси") - .5, 1.0); vgrad(cx, 106, 640, (.90, .91, .94), (.97, .97, .99)); rect(cx, 0, 640, W, 80, (.70, .60, .52), 1, INK, 4); rect(cx, 0, 106, 90, 534, (.80, .82, .87), 1, INK, 4); rect(cx, 1190, 106, 90, 534, (.80, .82, .87), 1, INK, 4)
        for sd in (0, 1):
            ww = 150 * cu; x0 = 90 if sd == 0 else 1190 - ww
            if ww > 2: [rect(cx, x0 + ww * i / 5, 122, ww / 5 + 1, 516, mix((.62, .20, .30), (.80, .34, .42), i % 2), 1, None, 0) for i in range(5)]; line(cx, [(x0, 122), (x0 + ww, 122)], INK, 1, 10); line(cx, [(x0 + (ww if sd == 0 else 0), 122), (x0 + (ww if sd == 0 else 0), 638)], INK, 1, 4)
        art.person(cx, 640, 548, 1.0, 1, art.BOY, "open", look=(0, 0)); s1 = w("гласът") - .3; L, R = 90 + 150 * cu, 1190 - 150 * cu; stop = w("завеси") + .6
        for i in range(7):
            u = t - s1 - i * .75
            if u < 0: continue
            for d in (-1, 1):
                x = 640 + d * 520 * u; life = 1
                if s1 + i * .75 + abs(550 / 520) > stop: gone = (d > 0 and x > R) or (d < 0 and x < L); life = 0 if gone else 1; X, dd = x, d
                else: a_, b_ = 90, 1190; span = b_ - a_; z = (x - a_) % (2 * span); X, dd = (a_ + z, d) if z <= span else (a_ + 2 * span - z, -d); n = abs((x - a_) // span) if d > 0 else abs((b_ - x) // span); life = .62 ** n * (1 - ap(t, stop, .8))
                life > .03 and wavefront(cx, X, 380, 460, dd, .9 * life, SND, 2, 18)
        tag(cx, "кънти", 640, 200, ap(t, w("кънти") - .1) * (1 - ap(t, w("завеси") - .4)), BAD, 42); tag(cx, "платът поглъща звука", 640, 200, ap(t, w("платът") - .1), OK, 40); cx.pop_group_to_source(); cx.paint_with_alpha(p2)
    cx.restore()

# ---------- 9. Сега ти ----------
def scene_you(cx, t, T):
    head(cx, "Сега ти"); w = lambda s, n=1: W_(T, "s1", s, n); v = lambda s, n=1: W_(T, "s2", s, n); s2 = T["s2"][0]; cx.save(); clip(cx); valley(cx, t); a = w("чуваш") - .3; b = v("шестстотин") - .4; shout(cx, t, a - .2 < t < a + .7 or b - .2 < t < b + .7); echo(cx, t - a); echo(cx, t - b); q = 1 - ap(t, s2 - .3)
    k = ap(t, w("две секунди") - .2); rect(cx, 430, 130, 240, 96, WHITE, k, INK, 4, 20); text(cx, "t = 2 s", 550, 194, 46, VIOLET, k, "c"); k = ap(t, w("триста") - .2); rect(cx, 700, 130, 280, 96, WHITE, k, INK, 4, 20); text(cx, "v = 340 m/s", 840, 192, 38, BLUE, k, "c"); k = ap(t, w("разстояние") - .2)
    line(cx, [(SX0, 668), (CX0, 668)], INK, k, 5); [line(cx, [(x, 652), (x, 684)], INK, k, 5) for x in (SX0, CX0)]; rect(cx, 540, 640, 180, 58, WHITE, k * q, INK, 4, 14); text(cx, "s = ?", 630, 682, 38, BAD, k * q, "c"); countdown(cx, t, T["s1"][1], s2, ap(t, T["s1"][1] - .4) * q, 1190, 650)
    k1, k2, k3 = ap(t, v("шестстотин") - .1), ap(t, v("дотам") - .1) if "дотам" in LINES[14][1] else ap(t, v("пътят") - .1), ap(t, v("половината") - .1)
    if k1 > 0: rect(cx, 400, 256, 460, 66, WHITE, k1, INK, 4, 16); text(cx, "340 · 2 = 680 m", 630, 302, 38, INK, k1, "c")
    if k2 > 0: arrow(cx, 300, 480, 960, 480, k2, SND, 9); text(cx, "отиване", 630, 466, 28, SND, k2, "c"); k = ap(t, v("обратно") - .2); arrow(cx, 960, 540, 300, 540, k, BLUE, 9); text(cx, "връщане", 630, 578, 28, BLUE, k, "c")
    if k3 > 0: rect(cx, 440, 636, 380, 66, WHITE, k3, OK, 5, 16); text(cx, "680 : 2 = 340 m", 630, 682, 38, OK, k3, "c")
    cx.restore()

# ---------- 10. Да повторим ----------
def bolt(cx, x, y, k):
    P = [(x, y), (x - 34, y + 78), (x + 4, y + 84), (x - 48, y + 178), (x - 12, y + 182), (x - 70, y + 290)]; line(cx, P, (1, .95, .55), .35 * k, 26); line(cx, P, WHITE, k, 9)
AR_ = Air(330, 640, 160, 366, 29, 2)
def scene_end(cx, t, T):
    head(cx, "Да повторим"); w = lambda s, n=1: W_(T, "x1", s, n); x2 = T["x2"][0]; cx.save(); clip(cx); vgrad(cx, 106, 720, (.94, .95, 1), WHITE)
    for i, (wd, s, c) in enumerate((("тръгва", "тяло, което трепти", (.90, .95, 1)), ("газ", "газ, течност, твърдо тяло", (.88, .96, 1)), ("енергия", "енергия, но не и вещество", (1, .95, .86)), ("ехо", "ехо", (.92, .97, .90)))):
        k = ap(t, w(wd) - .3); x, y = 40 + (i % 2) * 610, 126 + (i // 2) * 296
        if k <= .02: continue
        panel(cx, x, y, 590, 230, k, c)
        if i == 0: fork(cx, x + 295, y + 330, .85, 10, t); arcs(cx, x + 340, y + 70, t, 1); arcs(cx, x + 250, y + 70, t, 1, math.pi - .55, math.pi + .55)
        if i == 1:
            for j, c_ in enumerate(((.90, .95, 1), (.62, .82, .95), (.76, .78, .84), (.07, .08, .18))): rect(cx, x + 20 + j * 140, y + 24, 130, 180, c_, 1, INK, 3, 10)
            for j in range(3): u = (t * (.5, .9, 1.6)[j]) % 1; wavefront(cx, x + 40 + j * 140 + 90 * u, y + 74, y + 154, 1, math.sin(math.pi * u), SND, 2, 14)
            kv = ap(t, w("вакуум") - .2); text(cx, "вакуум", x + 505, y + 60, 25, WHITE, kv, "c"); [line(cx, [(x + 479, y + 128 - s_ * 26), (x + 531, y + 128 + s_ * 26)], BAD, kv, 11) for s_ in (-1, 1)]
        if i == 2: cx.save(); cx.translate(x - 330 + 140, y - 160 + 16); AR_.draw(cx, t, -9, A=20, hi=(h := AR_.near(480, 262))); hx, hy = AR_.P[h]; circ(cx, hx + AR_.disp(hx, t, since=-9, A=20), hy, 13, YEL, 1, INK, 3); cx.restore(); arrow(cx, x + 470, y + 115, x + 565, y + 115, 1, SND, 11)
        if i == 3: u = (t - w("ехо")) % 2.4; rect(cx, x + 470, y - 5, 130, 240, (.60, .56, .54), 1, INK, 4); f = u / 1.1; (wavefront(cx, lerp(x + 150, x + 464, f), y + 74, y + 156, 1, 1, cv=16) if f <= 1 else wavefront(cx, max(x + 150, lerp(x + 464, x + 150, f - 1)), y + 74, y + 156, -1, max(0, min(1, 2.15 - f) * 1), BLUE, cv=16)); art.person(cx, x + 90, y + 260, 1.0, 1, art.BOY, "open", legs=False, look=(5, 0))
        cx.restore(); text(cx, s, x + 295, y + 264, 29, INK, k, "c")
    k2 = ap(t, x2 - .35, .5)
    if k2 > 0:
        cx.push_group(); fl0 = x2 - .1; e = t - fl0; fl = max(0, 1 - abs(e) / .22) + max(0, 1 - abs(e - .32) / .16) * .7; fl = min(1, max(0, fl)); storm(cx, t, fl); [circ(cx, 880 + a, 190 + b, r, mix((.28, .30, .42), (.66, .68, .82), fl), 1) for a, b, r in ((-150, 10, 60), (-80, -16, 76), (10, -26, 88), (100, -10, 74), (170, 14, 56), (20, 26, 74))]; bolt(cx, 880, 262, max(fl, .0)); cx.new_path(); cx.move_to(0, 590); cx.curve_to(400, 540, 800, 600, W, 556); cx.line_to(W, 720); cx.line_to(0, 720); cx.close_path(); cx.set_source_rgb(*mix((.18, .28, .24), (.40, .54, .42), fl)); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(3); cx.stroke(); art.person(cx, 210, 552, 1.0, 1, art.BOY, "open", look=(6, -4)); text(cx, "Твой ред!", 560, 400, 84, WHITE, ap(t, W_(T, "x2", "твой") - .1), "c"); r = 620 * ((t - fl0 - .3) / 3.2); r > 30 and arcs(cx, 850, 500, 0, 1, math.pi - .5, math.pi + .5, (1, .82, .42), r - 30, r + 60, 3, 6, 0); tag(cx, "„Оживи урока“: на колко километра е бурята?", 730, 676, ap(t, W_(T, "x2", "разбери") - .1), INK, 36); cx.pop_group_to_source(); cx.paint_with_alpha(k2)
    cx.restore()

SCENES = [(["a0", "a1"], scene_open), (["m1"], scene_myth), (["b1", "b2"], scene_src), (["c1", "c2"], scene_wave), (["d1"], scene_freq), (["e1", "e2"], scene_medium), (["f1", "f2"], scene_speed), (["g1"], scene_echo), (["s1", "s2"], scene_you), (["m2"], scene_fact), (["x1", "x2"], scene_end)]
if __name__ == "__main__": main(HERE, LINES, SCENES)
