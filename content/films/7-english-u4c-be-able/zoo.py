# Рисунки за „be able to“: Сам, паяците, влакчето от думи, терариумът, къщата на „in“
import math, os, sys
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_D, "..", "7-bel-vremena"))
from kitchen import *
SAM = dict(art.FRIEND, shirt=(.22, .55, .78), pants=(.35, .33, .45)); LEA = dict(art.LADY, hair=(.25, .16, .12), shirt=(.55, .38, .72), pants=(.55, .38, .72)); PSY = dict(art.LADY, hair=(.62, .34, .14), shirt=(.24, .55, .48), pants=(.24, .55, .48))
FUR = (.36, .23, .17); BE = (.88, .42, .12); WILL = (.12, .42, .80); ABLE = (.10, .52, .36); PAST = (.72, .24, .24); PERF = (.46, .26, .66)

def spider(cx, x, y, s, k=1, t=0, mood="smile", walk=0.0, hat=False):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    for sx in (-1, 1):
        for i in range(4):
            w = 5 * math.sin(t * 9 + i * 1.7 + (sx > 0)) * walk; a = (-.7, -.3, .1, .5)[i]; kx, ky = sx * (80, 84, 74, 56)[i], (-50, -30, -12, 8)[i] + w; fx, fy = sx * (118, 112, 94, 68)[i], (12, 26, 36, 42)[i]
            for lw, c in ((17, INK), (11, FUR)): P(cx, [(sx * 20, a * 18), (kx, ky), (fx, fy)], None, k, c, lw, False)
            P(cx, [(sx * 20 + (kx - sx * 20) * .55, a * 18 + (ky - a * 18) * .55 - 1), (sx * 20 + (kx - sx * 20) * .75, a * 18 + (ky - a * 18) * .75 - 1)], None, k, (.86, .52, .26), 9, False)
    for i in range(26): a = i * TAU / 26; P(cx, [(40 * math.cos(a), -8 + 34 * math.sin(a)), (49 * math.cos(a + .08), -8 + 42 * math.sin(a + .08))], None, k, INK, 4, False)
    C(cx, 0, -8, 42, FUR, k, INK, 3, .86)
    for sx in (-1, 1): C(cx, sx * 15, -16, 12, WHITE, k, INK, 2.5); C(cx, sx * 15 + 2, -14, 5.5, INK, k, None); C(cx, sx * 34, -24, 5, WHITE, k, INK, 2)
    cx.new_path(); cx.set_source_rgba(*(1, .85, .75), k); cx.set_line_width(4); cx.set_line_cap(1)
    cx.arc(0, 2, 11, .25, math.pi - .25) if mood == "smile" else cx.arc(0, 16, 9, math.pi + .3, TAU - .3); cx.stroke()
    if hat: R(cx, -24, -56, 48, 9, BAD, k, INK, 2.5, 4); R(cx, -15, -80, 30, 26, BAD, k, INK, 2.5, 4)
    cx.restore()
def photo(cx, x, y, s, k, rot=0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(rot); cx.scale(s, s); R(cx, -80, -70, 160, 150, WHITE, k, INK, 3, 5); R(cx, -68, -58, 136, 104, (.80, .90, .78), k, INK, 2); spider(cx, 0, 4, .58, k); cx.restore()
def chair(cx, x, y, k=1):
    R(cx, x - 50, y - 92, 100, 16, WOOD, k, INK, 3, 5); [R(cx, a, y - 76, 13, 76, WOOD, k, INK, 3) for a in (x - 44, x + 31)]; R(cx, x + 38, y - 200, 13, 112, WOOD, k, INK, 3, 4); R(cx, x + 30, y - 200, 22, 20, WOOD, k, INK, 3, 5)
def tank(cx, x, y, w, h, k=1, lid=True):
    R(cx, x, y, w, h, (.82, .93, .96), .55 * k, None); R(cx, x + 4, y + h * .80, w - 8, h * .20 - 4, (.80, .66, .42), k, None)
    P(cx, [(x + w * .12, y + h * .82), (x + w * .17, y + h * .30), (x + w * .24, y + h * .24)], None, k, (.50, .36, .22), 9, False); [C(cx, x + w * a, y + h * b, 13, OK, k, INK, 2, .6) for a, b in ((.25, .22), (.15, .44), (.20, .34))]
    R(cx, x, y, w, h, None, k, INK, 5, 6); P(cx, [(x + w * .70, y + 14), (x + w * .60, y + h * .4)], None, k * .7, WHITE, 6, False)
    if lid: R(cx, x - 6, y - 14, w + 12, 16, (.45, .50, .60), k, INK, 3, 4)
def room(cx, wall=(.90, .94, .98), floor=(.82, .70, .54), y=576):
    R(cx, 0, 106, W, y - 106, wall, 1, None); R(cx, 0, y, W, 720 - y, floor, 1, None); R(cx, 0, y - 4, W, 6, mix(floor, INK, .35), 1, None)

# ---------- влакчето ----------
def wag_w(cx, s, size): return text_w(cx, s, size) + size * .85
def train(cx, y, wags, k=1, size=40, x=640, t=0, gap=12, align="c"):
    """wags = [(дума, цвят, 0..1)]; ширината се събира само от показаните вагони"""
    if k <= 0: return []
    ws = [wag_w(cx, s, size) * q + gap * q for s, _, q in wags]; tot = sum(ws); X = x - tot / 2 if align == "c" else x; h = size * 1.5; out = []
    P(cx, [(X - 40, y + h / 2 + 21), (X + tot + 40, y + h / 2 + 21)], None, k, (.50, .52, .58), 5, False)
    for (s, col, q), w in zip(wags, ws):
        if q > .02:
            a = k * min(1, q * 1.4); ww = w - gap * q; [C(cx, X + ww * f, y + h / 2 + 7, 10, (.35, .37, .44), a, INK, 3) for f in (.22, .78)]
            R(cx, X, y - h / 2, ww, h, col, a, INK, 3, 10); 
            if q > .5: text(cx, s, X + ww / 2, y + size * .34, size, WHITE, a * (q - .5) * 2, "c")
        out.append((X, w)); X += w
    return out
def wrong(cx, x, y, k, size=26): pill(cx, "НЕ Е ВЯРНО", x, y, BAD, k, size)

# ---------- къщата на „in“ ----------
def scene_card(cx, x, y, w, h, k, kind, t):
    if k <= 0: return
    cx.save(); cx.translate(x + w / 2, y + h / 2); z = .85 + .15 * back(k); cx.scale(z, z); cx.translate(-w / 2, -h / 2); wall = dict(hand=(.99, .92, .76), move=(.86, .93, .84), stay=(.98, .88, .84), book=(.84, .90, .98), brk=(.30, .34, .52), fit=(.99, .92, .76), give=(.90, .88, .97))[kind]
    R(cx, 0, 0, w, h, wall, k, None); R(cx, 0, h * .80, w, h * .20, (.74, .58, .42), k, None); cx.save(); cx.new_path(); cx.rectangle(0, 0, w, h); cx.clip(); b = h * .80; m = w / 2
    if kind == "hand": art.person(cx, m - 66, b - 42, .45, k, SAM, "smile", arms={"r": dict(hand=(84, -100))}); art.person(cx, m + 74, b - 44, .47, k, PSY, "smile", arms={"l": dict(hand=(-70, -100))}); cx.save(); cx.translate(m + 4, b - 92); cx.rotate(-.1); R(cx, -17, -22, 34, 44, WHITE, k, INK, 2.5); [R(cx, -11, -14 + 9 * i, 22, 3, MUTED, k, None) for i in range(4)]; cx.restore()
    if kind == "move":
        art.person(cx, m - 50, b - 42, .45, k, LEA, "happy", arms={"r": dict(hand=(56, -60)), "l": dict(hand=(-10, -50))}); R(cx, m - 46, b - 88, 56, 42, (.80, .62, .38), k, INK, 3); [R(cx, m + 40, b - 38 * (i + 1), 66, 38, (.84, .66, .42), k, INK, 3) for i in (0, 1)]; [R(cx, m + 68, b - 38 * (i + 1), 9, 38, (.95, .86, .62), k, None) for i in (0, 1)]
    if kind == "stay":
        art.window(cx, m + 40, 22, 74, 60, k); [P(cx, [(m + 48 + 11 * i, 30 + (i % 3) * 14), (m + 44 + 11 * i, 42 + (i % 3) * 14)], None, k, BLUE, 3, False) for i in range(6)]; R(cx, m - 100, b - 92, 160, 62, (.36, .55, .45), k, INK, 3, 14); art.person(cx, m - 24, b - 34, .44, k, SAM, "smile", legs=False); R(cx, m - 108, b - 40, 176, 40, (.42, .62, .50), k, INK, 3, 12); C(cx, m + 26, b - 62, 10, WHITE, k, INK, 2.5)
    if kind == "book":
        art.person(cx, m + 48, b - 42, .45, k, dict(SAM, shirt=BAD), "smile", legs=False); R(cx, m - 6, b - 66, 128, 66, WOOD, k, INK, 3, 4); C(cx, m + 20, b - 70, 11, ENERGY, k, INK, 2.5, .7); art.person(cx, m - 66, b - 42, .45, k, LEA, "smile"); R(cx, m - 116, b - 40, 32, 38, (.30, .45, .70), k, INK, 3, 5); text(cx, "HOTEL", m + 48, 25, 21, INK, k, "c")
    if kind == "brk":
        C(cx, w - 44, 38, 17, (1, .95, .75), k, None); R(cx, m - 62, 34, 116, b - 60, (.12, .14, .24), k, INK, 4); art.person(cx, m - 6, b - 24, .44, k, dict(art.BOY, shirt=(.20, .20, .24), hair=(.1, .1, .1)), "neutral", legs=False, arms={"l": dict(hand=(-62, -50)), "r": dict(hand=(62, -50))}); R(cx, m - 24, b - 114, 36, 12, INK, k, None, 0, 5); [C(cx, m - 6 + d, b - 109, 3.4, WHITE, k, None) for d in (-7, 7)]; R(cx, m - 74, b - 32, 140, 12, WOOD, k, INK, 3)
    if kind == "fit": [art.person(cx, m + d, b - 40, .42, k, st, "happy", arms={"r": dict(hand=(48, -112)), "l": dict(hand=(-48, -112))}) for d, st in ((-88, LEA), (-29, art.BOY), (30, SAM), (89, PSY))]
    if kind == "give": art.person(cx, m - 30, b - 42, .46, k, SAM, "sulk", arms={"r": dict(hand=(62, -160))}); P(cx, [(m + 1, b - 84), (m + 1, b - 154)], None, k, WOOD, 6, False); f = 3 * math.sin(t * 4); P(cx, [(m + 3, b - 154), (m + 66, b - 149 + f), (m + 64, b - 118 + f), (m + 3, b - 122)], WHITE, k)
    cx.restore(); R(cx, 0, 0, w, h, None, k, INK, 4); cx.restore()
