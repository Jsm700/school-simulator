# Пищов: (a ± b)³ — кубът, разглобен на 8 части: a³, три плочи a²b, три греди ab², кубче b³
from common import *
same(lambda a, b: (a+b)**3, lambda a, b: a**3 + 3*a*a*b + 3*a*b*b + b**3, 2); same(lambda a, b: (a-b)**3, lambda a, b: a**3 - 3*a*a*b + 3*a*b*b - b**3, 2); assert 99**3 == 1000000 - 30000 + 300 - 1 == 970299; same(lambda x: (2*x-1)**3, lambda x: 8*x**3 - 12*x*x + 6*x - 1)
def cub(cx, x, y, w, d, h, c, k=1.0):
    """кутия: (x, y) предният долен ляв ъгъл; w ширина, d дълбочина, h височина"""
    ex, ey = d * .42, -d * .36; area(cx, (x, y - h, w, h), c, None, .62); area(cx, [(x, y - h), (x + ex, y - h + ey), (x + w + ex, y - h + ey), (x + w, y - h)], c, None, .82); area(cx, [(x + w, y), (x + w + ex, y + ey), (x + w + ex, y - h + ey), (x + w, y - h)], c, None, .4)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Куб на двучлен", "Голям куб със страна a + b се разглобява на 8 части.") + 4; H = 224; box(cx, M, y, CW, H, INK, .02); a, b = 58, 24; by = y + 122
    x = M + 14; e = lambda d: d * .42; f = lambda d: d * .36
    # сглобеният куб: предна част дълбочина b, задна a
    for (px, w, c), (pz, h, c2) in [(p, q) for q in ((0, a, 0), (a, b, 1)) for p in ((0, a, 0), (a, b, 1))]: pass
    S = a + b; area(cx, (x, by - a, a, a), ACCENT, None, .7); area(cx, (x + a, by - a, b, a), VIOLET, None, .7); area(cx, (x, by - S, a, b), VIOLET, None, .7); area(cx, (x + a, by - S, b, b), OK, None, .6)
    D = ((0, b), (b, a)); top = lambda px, w, d0, d: [(x + px + e(d0), by - S - f(d0)), (x + px + w + e(d0), by - S - f(d0)), (x + px + w + e(d0 + d), by - S - f(d0 + d)), (x + px + e(d0 + d), by - S - f(d0 + d))]; side = lambda pz, h, d0, d: [(x + S + e(d0), by - pz - f(d0)), (x + S + e(d0), by - pz - h - f(d0)), (x + S + e(d0 + d), by - pz - h - f(d0 + d)), (x + S + e(d0 + d), by - pz - f(d0 + d))]
    area(cx, top(0, a, *D[0]), VIOLET, None, .82); area(cx, top(a, b, *D[0]), OK, None, .78); area(cx, top(0, a, *D[1]), ACCENT, None, .82); area(cx, top(a, b, *D[1]), VIOLET, None, .82); area(cx, side(0, a, *D[0]), VIOLET, None, .5); area(cx, side(a, b, *D[0]), OK, None, .4); area(cx, side(0, a, *D[1]), ACCENT, None, .5); area(cx, side(a, b, *D[1]), VIOLET, None, .5)
    T(cx, "a", x + a / 2, by + 13, 12, INK, "c"); T(cx, "b", x + a + b / 2, by + 13, 12, INK, "c"); T(cx, "(a + b)³", x + S / 2 + 10, by + 38, 17, INK, "c"); T(cx, "=", M + 142, by + 38, 17, INK, "c")
    cub(cx, M + 160, by, 44, 44, 44, BLUE); [cub(cx, M + 236 + i * 5, by - 2 - i * 27, 44, 44, 14, ACCENT) for i in range(3)]; [cub(cx, M + 312, by - i * 32, 14, 14, 26, VIOLET) for i in range(3)]; cub(cx, M + 350, by, 13, 13, 13, OK)
    for p, s, n, c in ((M + 184, "a³", "1 куб", BLUE), (M + 264, "3a²b", "3 плочи", ACCENT), (M + 320, "3ab²", "3 греди", VIOLET), (M + 360, "b³", "", OK)): T(cx, s, p, by + 38, 16, c, "c"); T(cx, n, p, by + 53, 9.5, MUTED, "c")
    [T(cx, "+", p, by + 38, 14, INK, "c") for p in (M + 222, M + 296, M + 345)]; T(cx, "степента на a пада, степента на b расте; в средата: 3 и 3", M + CW / 2, y + H - 27, 10.3, INK, "c"); T(cx, "a³   →   a²b   →   ab²   →   b³", M + CW / 2, y + H - 9, 12.5, INK, "c"); y += H + 8
    H = 78; head_box(cx, y, H, "При минус знаците се редуват", BAD); z = 19; s = (("(a − b)³ = ", INK), ("+", OK), ("a³ ", INK), ("− ", BAD), ("3a²b ", INK), ("+ ", OK), ("3ab² ", INK), ("− ", BAD), ("b³", INK)); x = M + CW / 2 - sum(text_w(cx, k, z) for k, _ in s) / 2
    for k, c in s: x += T(cx, k, x, y + 47, z, c)
    T(cx, "минус има там, където b е на нечетна степен", M + CW / 2, y + 67, 10, MUTED, "c"); y += H + 8
    H = 82; head_box(cx, y, H, "Решена задача", VIOLET); T(cx, "(2x − 1)³ = (2x)³ − 3 · (2x)² · 1 + 3 · 2x · 1² − 1³", M + CW / 2, y + 44, 13.4, INK, "c"); T(cx, "= 8x³ − 12x² + 6x − 1", M + CW / 2, y + 68, 18, OK, "c"); y += H + 8
    H = 38; box(cx, M, y, CW, H, OK, .05, lw=1.4); T(cx, "99³ = (100 − 1)³ = 1 000 000 − 30 000 + 300 − 1 = 970 299", M + CW / 2, y + 24, 11.8, INK, "c"); y += H + 8
    return warn(cx, y, "(a + b)³ ≠ a³ + b³. Плочите и гредите не изчезват: (1 + 1)³ = 8, а 1 + 1 = 2.")
run("7-math-klett-27-kub-dvuchlen", draw)
