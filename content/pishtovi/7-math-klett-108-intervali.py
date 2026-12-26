# Пищов: Интервали — една и съща информация три пъти: неравенство, чертеж, скоби
from geo import *
def ray(cx, x, y, w, a, b, la, lb, c):
    """ос с интервал: a, b = позиции 0..1 или None (безкрайност); la/lb = плътно ли е"""
    arrow(cx, x, y, x + w, y, INK, 1.4, None, 6); xa = x + 2 if a is None else x + a * w; xb = x + w - 8 if b is None else x + b * w
    cx.save(); cx.rectangle(xa, y - 9, xb - xa, 9); cx.clip(); hatch(cx, xa, y - 9, xb - xa, 9, c, 5, 1.1); cx.restore(); seg(cx, [(xa, y), (xb, y)], c, 4)
    for p, l, v in ((xa, la, a), (xb, lb, b)):
        if v is not None: dot(cx, p, y, 5, INK); not l and dot(cx, p, y, 3.4, WHITE)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Числови интервали", "Едно и също, записано по три начина.") + 4; H = 229; box(cx, M, y, CW, H, INK, .02); [T(cx, s, M + x, y + 19, 11, MUTED, "c") for s, x in (("неравенство", 52), ("на оста", 186), ("интервал", 320))]; seg(cx, [(M + 8, y + 26), (M + CW - 8, y + 26)], INK, 1.2)
    for i, (n, a, b, la, lb, it, c, mk) in enumerate((("x > 3", .4, None, 0, 0, "(3; +∞)", OK, ((.4, "3"),)), ("x ≤ 1", None, .55, 0, 1, "(−∞; 1]", BLUE, ((.55, "1"),)), ("2 < x < 5", .3, .7, 0, 0, "(2; 5)", ACCENT, ((.3, "2"), (.7, "5"))), ("2 ≤ x ≤ 5", .3, .7, 1, 1, "[2; 5]", VIOLET, ((.3, "2"), (.7, "5"))), ("2 ≤ x < 5", .3, .7, 1, 0, "[2; 5)", BAD, ((.3, "2"), (.7, "5"))))):
        q = y + 51 + i * 39; T(cx, n, M + 52, q + 5, 15, INK, "c"); ray(cx, M + 112, q, 148, a, b, la, lb, c); [T(cx, s, M + 112 + p * 148, q + 15, 10, INK, "c") for p, s in mk]; T(cx, it, M + 320, q + 5, 17, c, "c"); i < 4 and seg(cx, [(M + 8, q + 19), (M + CW - 8, q + 19)], LINE, .8)
    y += H + 10; w = (CW - 10) / 2; H = 82
    for i, (br, t, a, b, c) in enumerate((("[ ]", "квадратна: влиза", "плътно кръгче, ≤ или ≥", "затворен интервал", VIOLET), ("( )", "кръгла: не влиза", "празно кръгче, < или >", "отворен интервал", ACCENT))): x = M + i * (w + 10); box(cx, x, y, w, H, c, .06, lw=1.5); T(cx, br, x + 28, y + 49, 26, c, "c"); T(cx, t, x + 58, y + 30, 11.6, c); T(cx, a, x + 58, y + 50, 9.4); T(cx, b, x + 58, y + 68, 9.4, MUTED)
    y += H + 10; H = 106; head_box(cx, y, H, "Решена задача", OK); T(cx, "7 − 2x < 1", M + 12, y + 43, 14); T(cx, "−2x < −6", M + 12, y + 66, 14); T(cx, "x > 3", M + 12, y + 91, 16, OK); ray(cx, M + 130, y + 56, 220, .4, None, 0, 0, OK); T(cx, "3", M + 130 + 88, y + 73, 11, INK, "c"); T(cx, "x ∈ (3; +∞)", M + 240, y + 95, 16, OK, "c"); y += H + 10
    return warn(cx, y, "До ∞ скобата винаги е кръгла. Всички числа: (−∞; +∞).")
run("7-math-klett-108-intervali", draw)
