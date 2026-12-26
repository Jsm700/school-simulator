# Рисунки за „Звук“. Частиците се местят по истинска надлъжна вълна s(x, t) = A·sin(kx − ωt); всяка се люлее около своето място.
import math, os, sys, random
_D = os.path.dirname(os.path.abspath(__file__)); sys.path.append(os.path.join(_D, "..", "7-fizika-prechupvane"))
from water import *
WOODC = (.74, .54, .36); STEEL = (.68, .72, .78); SND = (.93, .42, .13); YEL = (1.0, .80, .08); DOT = (.22, .45, .78); ROOM0, ROOM1 = (.94, .91, .86), (.99, .97, .94)
LADY = dict(hair=(.36, .20, .14), shirt=(.62, .16, .30), pants=(.62, .16, .30), kind="lady"); MOM = dict(hair=(.42, .28, .18), shirt=(.30, .52, .48), pants=(.26, .30, .40), kind="lady"); BOY2 = dict(hair=(.78, .58, .28), shirt=(.86, .48, .18), pants=(.24, .30, .46), kind="boy")
def arcs(cx, x, y, t, k, a0=-.55, a1=.55, col=SND, r0=26, r1=150, n=4, lw=6, v=70, amp=1.0):
    """звукови вълни от точка: дъги, които се разширяват и избледняват"""
    if k <= 0: return
    d = (r1 - r0) / n
    for i in range(n):
        r = r0 + (i * d + t * v) % (r1 - r0); q = 1 - (r - r0) / (r1 - r0); cx.new_path(); cx.arc(x, y, r, a0, a1); cx.set_source_rgba(*col, k * amp * min(1, 2.2 * q) * min(1, (r - r0) / 12 + .2)); cx.set_line_width(lw); cx.set_line_cap(1); cx.stroke()
def fork(cx, x, y, s=1.0, amp=0.0, t=0.0, k=1.0, f=9.0):
    """камертон; (x, y) = долният край на дръжката; amp = отклонение на върховете в пиксели; размито от бързото трептене"""
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    ph = [math.sin(TAU * f * t + j) for j in (0, .9, 1.8)] if amp > .2 else [0]
    for i, p in enumerate(ph):
        q = k if i == 0 else .26 * k; d = amp * p
        for col, lw in ((INK, 21), (STEEL, 15)):
            for sd in (-1, 1): cx.new_path(); cx.move_to(0, -118); cx.curve_to(sd * 38, -118, sd * 38, -140, sd * 38, -175); cx.curve_to(sd * 38, -230, sd * (38 + d * .45), -290, sd * (38 + d), -345); cx.set_source_rgba(*col, q); cx.set_line_width(lw); cx.set_line_cap(1); cx.stroke()
    for col, lw in ((INK, 21), (STEEL, 15)): line(cx, [(0, -118), (0, -6)], col, k, lw)
    cx.restore()
class Air:
    """въздух: неподвижни „места“ + отместване от вълната; front = докъде е стигнала вълната"""
    def __init__(s, x0, x1, y0, y1, step=26, seed=3):
        r = random.Random(seed); s.P = []; j = 0; y = y0
        while y <= y1:
            x = x0 + (step / 2 if j % 2 else 0)
            while x <= x1: s.P.append((x + r.uniform(-5, 5), y + r.uniform(-5, 5))); x += step
            y += step * .92; j += 1
        s.x0 = x0; s.L = 250.0; s.k = TAU / s.L
    def disp(s, x, t, v=210.0, A=26.0, since=0.0):
        """отместване на частица с място x; източникът е в x0 и тръгва в момент since"""
        u = (t - since) - (x - s.x0) / v
        return 0.0 if u <= 0 else A * min(1, u * v / s.L * 1.4) * math.sin(TAU * v / s.L * u)
    def draw(s, cx, t, since=1e9, k=1.0, hi=None, r=6.2, A=26.0, v=210.0, col=DOT, keep=None):
        for i, (x, y) in enumerate(s.P):
            if keep is not None and (i * 7919) % 1000 / 1000 >= keep: continue
            if i != hi: circ(cx, x + s.disp(x, t, v, A, since), y, r, col, k)
    def near(s, x, y): return min(range(len(s.P)), key=lambda i: (s.P[i][0] - x)**2 + (s.P[i][1] - y)**2)
def ruler(cx, ex, y, amp, t, k=1.0, L=430):
    """линийка, притисната към ръба на маса в (ex, y); свободният край трепти (форма на конзола)"""
    prof = lambda u: 1.5 * u * u - .5 * u**3
    for i, d in enumerate([math.sin(TAU * 7 * t + j * .8) for j in range(3)] if amp > .5 else [1.0 if amp < 0 else 0]):
        a = abs(amp) * d; P = [(ex + L * u / 20, y - 9 - a * prof(u / 20)) for u in range(21)]; Q = [(p[0], p[1] + 16) for p in reversed(P)]; cx.new_path(); [cx.line_to(*p) for p in P + Q]; cx.close_path(); cx.set_source_rgba(.98, .82, .36, k if i == 0 else .28 * k); cx.fill_preserve(); cx.set_source_rgba(*INK, k if i == 0 else .28 * k); cx.set_line_width(3); cx.stroke()
        if i == 0: [line(cx, [(P[j][0], P[j][1]), (P[j][0], P[j][1] + 8)], INK, k, 2) for j in range(1, 20)]
    rect(cx, ex - 210, y - 9, 212, 16, (.98, .82, .36), k, INK, 3)
def goblet(cx, x, y, s=1.0, d=0.0, k=1.0):
    """чаша на столче; (x, y) = основата; d = колко се разширява (+) или свива (−) ръбът"""
    cx.save(); cx.translate(x, y); cx.scale(s, s); w = 92 + d
    for sd in (0,): cx.new_path(); cx.save(); cx.scale(1, .20); cx.arc(0, 0, 74, 0, TAU); cx.restore(); cx.set_source_rgba(.82, .92, .98, .85 * k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(3.5); cx.stroke()
    line(cx, [(0, -4), (0, -128)], INK, k, 13); line(cx, [(0, -4), (0, -128)], (.82, .92, .98), k, 7)
    cx.new_path(); cx.move_to(-w, -350); cx.curve_to(-w - 14 + d * .2, -220, -70, -132, 0, -126); cx.curve_to(70, -132, w + 14 - d * .2, -220, w, -350); cx.set_source_rgba(.80, .92, .99, .55 * k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke()
    cx.save(); cx.translate(0, -350); cx.new_path(); cx.save(); cx.scale(1, .20 * (1 - d / 130)); cx.arc(0, 0, w, 0, TAU); cx.restore(); cx.set_source_rgba(.93, .98, 1, .8 * k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.stroke(); cx.restore(); line(cx, [(-w * .66, -310), (-w * .60, -225), (-w * .40, -178)], WHITE, .85 * k, 9); cx.restore()
_S = random.Random(11); SH_ = [(_S.uniform(-100, 100), _S.uniform(-350, -135), _S.uniform(-95, 95), _S.uniform(-330, -60), _S.uniform(12, 34), _S.uniform(-7, 7), _S.random() * 6) for _ in range(46)]
def shards(cx, x, y, u, s=1.0):
    """парчетата u секунди след счупването (хвърлени тела, спират на масата)"""
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    for a, b, vx, vy, r, w, p in SH_:
        g = 900.0; tb = (-vy + math.sqrt(vy * vy + 2 * g * max(0, -b - 4))) / g; q = min(u, tb); X, Y, R = a + vx * q, b + vy * q + g * q * q / 2, p + w * q
        cx.new_path(); [cx.line_to(X + r * m * math.cos(R + z), Y + r * m * math.sin(R + z) * (.45 if u > tb else 1)) for z, m in ((0, 1), (2.0, .7), (3.9, .9))]; cx.close_path(); cx.set_source_rgba(.80, .92, .99, .85); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(2.5); cx.stroke()
    cx.new_path(); cx.save(); cx.scale(1, .20); cx.arc(0, 0, 74, 0, TAU); cx.restore(); cx.set_source_rgba(.82, .92, .98, .85); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(3.5); cx.stroke(); line(cx, [(0, -4), (0, -112)], INK, 1, 13); line(cx, [(0, -4), (0, -112)], (.82, .92, .98), 1, 7); cx.restore()
def alarm(cx, x, y, s, t, ring=1.0):
    """будилник; (x, y) = долу в средата; чукчето удря, докато ring > 0"""
    j = math.sin(t * 60) * 2.0 * ring; cx.save(); cx.translate(x + j, y); cx.scale(s, s); [line(cx, [(sd * 40, -24), (sd * 62, 0)], INK, 1, 12) for sd in (-1, 1)]
    for sd in (-1, 1): cx.save(); cx.translate(sd * 46, -158); cx.rotate(sd * .55); cx.new_path(); cx.arc(0, 0, 34, math.pi, TAU); cx.close_path(); cx.set_source_rgb(.96, .76, .22); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(4); cx.stroke(); cx.restore()
    h = math.sin(t * 38) * .42 * ring; cx.save(); cx.translate(0, -140); cx.rotate(h); line(cx, [(0, 0), (0, -52)], INK, 1, 6); circ(cx, 0, -56, 10, INK, 1); cx.restore()
    circ(cx, 0, -78, 74, (.86, .24, .20), 1, INK, 5); circ(cx, 0, -78, 56, WHITE, 1, INK, 3); [line(cx, [pol(0, -78, i * TAU / 12, 50), pol(0, -78, i * TAU / 12, 43)], INK, 1, 4) for i in range(12)]; line(cx, [(0, -78), (0, -112)], INK, 1, 6); line(cx, [(0, -78), (26, -66)], INK, 1, 6); circ(cx, 0, -78, 5, INK, 1); cx.restore()
def mosquito(cx, x, y, s, t):
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    for i in range(5):
        a = -.95 + .55 * math.sin(t * 47 + i * 1.3)
        for sd in (0, .35): cx.save(); cx.translate(-4, -12); cx.rotate(a + sd - .5); cx.save(); cx.scale(1, .26); cx.new_path(); cx.arc(0, -10, 74, 0, TAU); cx.restore(); cx.set_source_rgba(.60, .74, .90, .20); cx.fill_preserve(); cx.set_source_rgba(*INK, .28); cx.set_line_width(2); cx.stroke(); cx.restore()
    for a, b, c, d in ((-12, 14, -40, 62), (2, 14, -4, 70), (14, 12, 38, 60)): line(cx, [(a, 6), (c * .8, b + 14), (c, d)], INK, 1, 3.4)
    cx.save(); cx.rotate(.22); cx.scale(1, .26); cx.new_path(); cx.arc(-52, 0, 56, 0, TAU); cx.restore(); cx.set_source_rgb(.46, .38, .34); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(3); cx.stroke(); circ(cx, 6, -2, 20, (.40, .34, .32), 1, INK, 3); circ(cx, 32, 2, 13, (.46, .38, .34), 1, INK, 3); circ(cx, 36, -2, 5, (.80, .20, .16), 1); line(cx, [(42, 8), (74, 28)], INK, 1, 3.4); line(cx, [(38, -8), (62, -22)], INK, 1, 2.4); cx.restore()
def ear(cx, x, y, s, k=1.0):
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.new_path(); cx.move_to(-18, 92); cx.curve_to(-78, 56, -92, -108, 12, -110); cx.curve_to(104, -110, 98, -8, 54, 26); cx.curve_to(26, 56, 38, 108, -18, 92); cx.close_path(); cx.set_source_rgba(.98, .84, .70, k); cx.fill_preserve(); cx.set_source_rgba(*INK, k); cx.set_line_width(5); cx.stroke(); cx.new_path(); cx.move_to(-24, -10); cx.curve_to(-26, -84, 66, -80, 50, -16); cx.curve_to(32, 18, -4, 6, 0, 44); cx.set_line_width(5); cx.stroke(); circ(cx, 8, 0, 13, (.55, .34, .26), k); cx.restore()
def storm(cx, t, fl):
    vgrad(cx, 106, 640, mix((.14, .16, .32), (.52, .56, .80), fl), mix((.36, .38, .54), (.80, .82, .94), fl))
def cliff(cx, x, y=720): cx.new_path(); [cx.line_to(*p) for p in ((x, y), (x + 6, 520), (x - 12, 430), (x + 14, 350), (x, 262), (x + 40, 196), (x + 110, 172), (x + 190, 150), (1290, 142), (1290, y))]; cx.close_path(); cx.set_source_rgb(.60, .56, .54); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(5); cx.stroke(); [line(cx, q, (.46, .42, .42), 1, 4) for q in ([(x + 40, 300), (x + 90, 330), (x + 80, 380)], [(x + 60, 460), (x + 120, 480)], [(x + 130, 240), (x + 170, 290)], [(x + 30, 580), (x + 90, 600), (x + 110, 650)])]
def wavefront(cx, x, y0, y1, d, k=1.0, col=SND, n=3, cv=26):
    """почти плосък вълнов фронт, идващ в x; d = +1 надясно, −1 наляво"""
    for i in range(n):
        X = x - d * i * 22; cx.new_path(); cx.move_to(X - d * cv, y0); cx.curve_to(X + d * 8, lerp(y0, y1, .3), X + d * 8, lerp(y0, y1, .7), X - d * cv, y1); cx.set_source_rgba(*col, k * (1 - .27 * i)); cx.set_line_width(8 - 1.5 * i); cx.set_line_cap(1); cx.stroke()
def profile(cx, x, y, s):
    """глава в профил, гледа надясно; черепът се вижда отвътре"""
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.new_path(); cx.move_to(-96, 190); cx.curve_to(-88, 130, -100, 110, -126, 60); cx.curve_to(-176, -60, -110, -196, 24, -192); cx.curve_to(116, -188, 140, -110, 138, -58); cx.curve_to(140, -36, 172, -6, 170, 10); cx.curve_to(166, 20, 148, 18, 144, 24); cx.curve_to(142, 36, 158, 44, 154, 54); cx.line_to(120, 62); cx.line_to(150, 74); cx.curve_to(156, 88, 144, 92, 144, 104); cx.curve_to(148, 140, 108, 146, 62, 136); cx.curve_to(40, 150, 36, 170, 40, 190); cx.close_path(); cx.set_source_rgb(.98, .84, .70); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(5); cx.stroke()
    cx.new_path(); cx.move_to(-100, 40); cx.curve_to(-146, -60, -92, -166, 24, -164); cx.curve_to(96, -162, 114, -100, 112, -58); cx.curve_to(112, -34, 120, -8, 118, 30); cx.line_to(74, 34); cx.curve_to(30, 34, -10, 30, -24, 52); cx.close_path(); cx.move_to(-30, 42); cx.line_to(2, 50); cx.curve_to(10, 86, 60, 86, 120, 84); cx.curve_to(126, 110, 100, 122, 60, 116); cx.curve_to(6, 112, -26, 84, -30, 42); cx.close_path(); cx.set_source_rgba(1, 1, .97, .92); cx.fill_preserve(); cx.set_source_rgba(.62, .50, .42, 1); cx.set_line_width(3.5); cx.stroke()
    cx.save(); cx.translate(70, -44); cx.scale(1, .9); circ(cx, 0, 0, 25, (.90, .74, .62), 1, (.62, .50, .42), 3); cx.restore(); circ(cx, 104, -48, 8, INK, 1); cx.restore()
def rec(cx, s, t):
    """телефон, който пуска запис: вълничка на екрана, говорител отгоре"""
    cx.save(); cx.scale(s, s); rect(cx, -56, -104, 112, 208, INK, 1, INK, 3, 18); rect(cx, -48, -84, 96, 164, (.13, .20, .40), 1, None, 0, 8); line(cx, [(-14, -94), (14, -94)], WHITE, .9, 4); circ(cx, 0, 58, 14, (.90, .26, .22), 1, WHITE, 3)
    for i in range(9): h = 8 + 26 * abs(math.sin(i * 1.3 + t * 5) * math.sin(i * .6 + t * 2.1)); line(cx, [(-36 + i * 9, -14 - h), (-36 + i * 9, -14 + h)], (.55, .85, 1), 1, 5)
    cx.restore()
