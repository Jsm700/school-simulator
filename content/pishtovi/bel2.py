# Рисунки за пищовите по БЕЛ (Л18+, Е9+): картина с местни координати, карти с пренасяне, балончета, дървета, птици, цветен текст
from lit import *
import hist as K
GOLD, PAP, SKY, GRASS, STONE = K.GOLD, K.PAP, (.72, .86, .97), (.66, .80, .48), (.62, .64, .66); GRAY = (.45, .47, .52)
ILI = dict(hair=(.72, .70, .68), shirt=(.22, .20, .26), pants=(.22, .20, .26), kind="lady"); REB = dict(hair=(.18, .13, .10), shirt=(.80, .76, .66), pants=(.36, .28, .20), kind="boy"); MONK = dict(hair=(.30, .26, .24), shirt=(.12, .12, .15), pants=(.12, .12, .15), kind="lady"); GIRL = dict(hair=(.36, .22, .14), shirt=(.80, .30, .32), pants=(.80, .30, .32), kind="lady"); SHEP = dict(hair=(.30, .24, .20), shirt=(.56, .44, .32), pants=(.40, .34, .28), kind="grandpa"); GUN = dict(hair=(.26, .20, .16), shirt=(.72, .22, .20), pants=(.40, .36, .32), kind="dad")
class pic(scene):
    """with pic(cx, y, H, горе, долу): (0, 0) е горният ляв ъгъл на картината, ширина CW (или w)"""
    def __enter__(s): super().__enter__(); s.a[0].translate(s.a[5], s.a[1])
def rows(cx, L, w, z):
    o = []
    for s in L:
        t, c, q = (s, INK, z) if isinstance(s, str) else (s + (z,))[:3] if len(s) == 2 else s
        o += [(l, c, q) for l in wrap(cx, t, w, q)] if t else [("", INK, z * .45)]
    return o
def card_h(cx, w, t, L, z=10.4, lead=1.34): return (24 if t else 7) + sum(q * lead for _, _, q in rows(cx, L, w - 20, z)) + 5
def card(cx, x, y, w, t, c, L, z=10.4, h=None, tz=12, lead=1.34, bg=.05, al="l", dash=None):
    """каре със заглавие и пренесени редове ("текст" или ("текст", цвят[, размер])); връща долния край"""
    h = h or card_h(cx, w, t, L, z, lead); box(cx, x, y, w, h, c, bg, lw=1.5, dash=dash); X = x + (w / 2 if al == "c" else 10)
    if t: T(cx, t, X, y + 18, tz, c, al)
    q = y + (22 if t else 5)
    for l, k, s in rows(cx, L, w - 20, z): q += s * lead; l and T(cx, l, X, q, s, k, al)
    return y + h
def cards(cx, y, C, ws=None, gap=8, z=10.4, h=0, **k):
    """карти една до друга с еднаква височина: C = [(заглавие, цвят, редове)]"""
    n = len(C); ws = ws or [1] * n; W = [(CW - gap * (n - 1)) * v / sum(ws) for v in ws]; h = max([h] + [card_h(cx, w, t, L, z) for w, (t, c, L) in zip(W, C)]); x = M
    for w, (t, c, L) in zip(W, C): card(cx, x, y, w, t, c, L, z, h, **k); x += w + gap
    return y + h
def bub(cx, x, y, L, tx, ty, z=10, c=INK, bg=WHITE):
    """балонче: център x, горен край y, опашка към (tx, ty)"""
    L = [L] if isinstance(L, str) else L; w = max(text_w(cx, s, z) for s in L) + 14; h = len(L) * z * 1.25 + 7; b = y + h if ty > y + h else y if ty < y else y + h / 2; m = min(max(tx, x - w / 2 + 14), x + w / 2 - 14)
    side = y <= ty <= y + h; e = x - w / 2 if tx < x else x + w / 2; cx.new_path(); [cx.line_to(*p) for p in (((e, ty - 5), (tx, ty), (e, ty + 5)) if side else ((m - 5, b), (tx, ty), (m + 5, b)))]; fill(cx, bg, 1, INK, 1.2); cx.new_path(); rrect(cx, x - w / 2, y, w, h, 7); fill(cx, bg, 1, INK, 1.2); cx.new_path(); cx.rectangle(*((e - 1.4, ty - 4, 2.8, 8) if side else (m - 4, b - 1.4, 8, 2.8))); fill(cx, bg); [T(cx, s, x, y + z * 1.12 + i * z * 1.25, z, c, "c") for i, s in enumerate(L)]
def poly(cx, P, c, lw=1.2, out=INK): cx.new_path(); [cx.line_to(*p) for p in P]; cx.close_path(); fill(cx, c, 1, out, lw) if out else fill(cx, c)
def rect(cx, x, y, w, h, c, lw=1.2, r=0): cx.new_path(); rrect(cx, x, y, w, h, r) if r else cx.rectangle(x, y, w, h); fill(cx, c, 1, INK, lw) if lw else fill(cx, c)
def disc(cx, x, y, r, c, lw=1.2): cx.new_path(); cx.arc(x, y, r, 0, TAU); fill(cx, c, 1, INK, lw) if lw else fill(cx, c)
def sunny(cx, x, y, r, c=(1, .80, .25)): [seg(cx, [(x + r * 1.25 * math.cos(a * TAU / 12), y + r * 1.25 * math.sin(a * TAU / 12)), (x + r * 1.65 * math.cos(a * TAU / 12), y + r * 1.65 * math.sin(a * TAU / 12))], c, 2) for a in range(12)]; disc(cx, x, y, r, c)
def moon(cx, x, y, r=11): cx.new_path(); cx.arc(x, y, r, -1.1, 2.2); cx.arc_negative(x - r * .25, y - r * .15, r * .82, 1.95, -.85); cx.close_path(); fill(cx, (.97, .95, .80))
def stars(cx, w, h, n=30, seed=2): flakes(cx, 0, 0, w, h, n, seed, (.95, .95, .85))
def fir(cx, x, y, s=1, c=(.24, .46, .32)): rect(cx, x - 2.4 * s, y - 10 * s, 4.8 * s, 10 * s, WOOD, 1); [poly(cx, [(x - (15 - k * 3) * s, y - (8 + k * 11) * s), (x, y - (28 + k * 11) * s), (x + (15 - k * 3) * s, y - (8 + k * 11) * s)], c, 1) for k in range(3)]
def oak(cx, x, y, s=1, c=(.40, .62, .34)):
    rect(cx, x - 3.4 * s, y - 24 * s, 6.8 * s, 24 * s, WOOD, 1.1); Q = ((-13, -32, 11), (13, -32, 11), (0, -44, 14), (0, -30, 12)); [dot(cx, x + a * s, y + b * s, r * s + 1.1) for a, b, r in Q]; [dot(cx, x + a * s, y + b * s, r * s, c) for a, b, r in Q]
def swallow(cx, x, y, s=1, c=(.14, .16, .24), belly=WHITE):
    """кацнала лястовичка"""
    cx.new_path(); cx.move_to(x - 5 * s, y - 13 * s); cx.curve_to(x + 1 * s, y - 20 * s, x + 8 * s, y - 13 * s, x + 5 * s, y - 4 * s); cx.line_to(x + 3 * s, y + 1 * s); cx.line_to(x + 5 * s, y + 13 * s); cx.line_to(x + 0, y + 4 * s); cx.line_to(x - 3 * s, y + 13 * s); cx.line_to(x - 3 * s, y); cx.curve_to(x - 7 * s, y - 4 * s, x - 6 * s, y - 9 * s, x - 5 * s, y - 13 * s); cx.close_path(); fill(cx, c, 1, INK, 1); cx.new_path(); cx.move_to(x - 4.4 * s, y - 9 * s); cx.curve_to(x + 1 * s, y - 8 * s, x + 0, y - 2 * s, x - 2 * s, y); cx.curve_to(x - 6 * s, y - 3 * s, x - 5.6 * s, y - 7 * s, x - 4.4 * s, y - 9 * s); fill(cx, belly); poly(cx, [(x - 4.6 * s, y - 14 * s), (x - 9 * s, y - 12.4 * s), (x - 4.8 * s, y - 11.4 * s)], ENERGY, .7); dot(cx, x - 1.6 * s, y - 13.6 * s, 1.1 * s, WHITE if sum(c) < 1.5 else INK)
def flybird(cx, x, y, s=1, c=WHITE): cx.new_path(); cx.move_to(x - 16 * s, y - 9 * s); cx.curve_to(x - 6 * s, y - 9 * s, x - 2 * s, y - 4 * s, x, y - 1 * s); cx.curve_to(x + 4 * s, y - 8 * s, x + 12 * s, y - 13 * s, x + 20 * s, y - 13 * s); cx.curve_to(x + 13 * s, y - 6 * s, x + 9 * s, y, x + 6 * s, y + 3 * s); cx.line_to(x + 15 * s, y + 10 * s); cx.line_to(x + 5 * s, y + 7 * s); cx.line_to(x + 5 * s, y + 14 * s); cx.line_to(x - 1 * s, y + 5 * s); cx.curve_to(x - 8 * s, y + 5 * s, x - 9 * s, y, x - 7 * s, y - 2 * s); cx.close_path(); fill(cx, c, 1, INK, 1.2)
def wheat(cx, x, y, h=26, c=(.88, .68, .22)): seg(cx, [(x, y), (x, y - h)], (.70, .54, .20), 1.4); [(cx.save(), cx.translate(x + d * 2.4, y - h + k * 4.4), cx.rotate(d * .5), cx.scale(1, 2), cx.new_path(), cx.arc(0, 0, 1.9, 0, TAU), cx.restore(), fill(cx, c, 1, (.55, .40, .12), .6)) for k in range(4) for d in (-1, 1)]
def waves(cx, x, y, w, n, dy=10, c=WHITE, lw=1.3, seed=1): r = random.Random(seed); [seg(cx, [(a, b), (a + 12, b)], c, lw) for a, b in ((x + r.random() * (w - 14), y + k * dy) for k in range(n))]
def sheep(cx, x, y, s=1): [seg(cx, [(x + a * s, y - 6 * s), (x + a * s, y)], INK, 1.8 * s) for a in (-7, -3, 4, 8)]; Q = ((-7, -11, 6), (0, -13, 7), (7, -11, 6), (0, -8, 6)); [dot(cx, x + a * s, y + b * s, r * s + 1) for a, b, r in Q]; [dot(cx, x + a * s, y + b * s, r * s, (.96, .95, .90)) for a, b, r in Q]; disc(cx, x - 14 * s, y - 13 * s, 4 * s, (.30, .28, .28), .8)
def cartw(cx, x, y, s=1):
    """каруца"""
    poly(cx, [(x - 38 * s, y - 24 * s), (x + 38 * s, y - 24 * s), (x + 32 * s, y - 10 * s), (x - 32 * s, y - 10 * s)], WOOD, 1.3); seg(cx, [(x - 38 * s, y - 17 * s), (x + 36 * s, y - 17 * s)], INK, .9); [(disc(cx, x + a * s, y - 7 * s, 9 * s, (.86, .72, .50), 1.8), [seg(cx, [(x + a * s, y - 7 * s), (x + a * s + 8.4 * s * math.cos(k * TAU / 8), y - 7 * s + 8.4 * s * math.sin(k * TAU / 8))], INK, .9) for k in range(8)]) for a in (-22, 22)]
def heart(cx, x, y, r, c=RD): cx.new_path(); cx.move_to(x, y + r); cx.curve_to(x - r * 2, y - r * .3, x - r * .9, y - r * 1.5, x, y - r * .4); cx.curve_to(x + r * .9, y - r * 1.5, x + r * 2, y - r * .3, x, y + r); fill(cx, c, 1, INK, 1.1)
def rich(cx, P, x, y, z=11, lead=1.5, w=None):
    """ред на парчета: "текст" или ("текст", цвят[, подчертан: 1 черта, 2 двойна, 3 вълна]); „\\n“ = нов ред"""
    x0 = x
    for p in P:
        if p == "\n": x = x0; y += z * lead; continue
        s, c, u = (p, INK, 0) if isinstance(p, str) else (tuple(p) + (0,))[:3]; a = x; x += T(cx, s, x, y, z, c)
        if u in (1, 2): [seg(cx, [(a, y + 3 + 2.4 * k), (x, y + 3 + 2.4 * k)], c, 1.1) for k in range(u)]
        if u == 3: cx.new_path(); [cx.line_to(a + k, y + 3.6 + 1.2 * math.sin(k * 1.1)) for k in range(int(x - a) + 1)]; cx.set_source_rgb(*c); cx.set_line_width(1.1); cx.stroke()
    return y
def num(cx, n, x, y, c, r=8.4): dot(cx, x, y, r + 1, INK); dot(cx, x, y, r, c); T(cx, str(n), x, y + r * .48, r * 1.35, WHITE, "c")
def cross(cx, x, y, r=5, c=BAD): seg(cx, [(x - r, y - r), (x + r, y + r)], c, 2.6); seg(cx, [(x + r, y - r), (x - r, y + r)], c, 2.6)
def tick(cx, x, y, r=5, c=OK): seg(cx, [(x - r, y), (x - r * .2, y + r * .8), (x + r, y - r)], c, 2.6)
def mount(cx, H, base, col=(.56, .62, .58), seed=3, w=CW, amp=30): r = random.Random(seed); peaks(cx, [(k * w / 8, base - r.random() * amp - (amp * .5 if k % 2 else 0)) for k in range(9)], col, H)
