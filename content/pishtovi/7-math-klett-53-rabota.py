# Пищов: Задачи от работа — оградата като лента: Иван и Петър боядисват, частите се събират до 1
from common import *
from fractions import Fraction as Fr
assert Fr(6, 5) / 2 + Fr(6, 5) / 3 == 1
films("7-bel-uslovno"); import art
IV, PE = BLUE, (.86, .45, .10)
def fence(cx, x, y, w, h, n, col):
    """col(i) → цвят и щриховка на дъската i"""
    d = w / n; cx.new_path(); cx.rectangle(x - 3, y + h * .30, w + 6, 5); cx.rectangle(x - 3, y + h * .70, w + 6, 5); fill(cx, (.70, .55, .38), 1, INK, .8)
    for i in range(n):
        q = x + i * d + 1; c, ht = col(i); p = [(q, y + h), (q, y + 7), (q + d / 2 - 1, y), (q + d - 2, y + 7), (q + d - 2, y + h)]; cx.new_path(); [cx.line_to(*k) for k in p]; cx.close_path(); fill(cx, c, 1, INK, 1)
        if ht: cx.save(); [cx.line_to(*k) for k in p]; cx.close_path(); cx.clip(); hatch(cx, q, y, d, h, WHITE, 4, 1); cx.restore(); cx.new_path()
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Задачи от работа") + 3; h = 46; box(cx, M, y, CW, h, OK, .09, lw=1.6); T(cx, "A = N · T", M + 14, y + 31, 22); ml(cx, "N = {A|T}", M + 146, y + 29, 15); ml(cx, "T = {A|N}", M + 212, y + 29, 15); [T(cx, s, M + 284, y + 14 + k * 12.5, 9) for k, s in enumerate(("A: работа", "N: норма за 1 час", "T: време"))]; y += h + 8
    h = 100; box(cx, M, y, CW, h, INK, .02); T(cx, "Не е казано колко е работата? Цялата работа е 1.", M + CW / 2, y + 17, 11.6, INK, "c"); w = (CW - 40) / 2
    for i, (n, k, c, s) in enumerate((("Иван, сам за 2 часа", 2, IV, "{1|2} за час"), ("Петър, сам за 3 часа", 3, PE, "{1|3} за час"))): x = M + 14 + i * (w + 12); fence(cx, x, y + 27, w - 58, 40, 6, lambda j, k=k, c=c, i=i: (c if j < 6 / k else WHITE, i == 1 and j < 6 / k)); ml(cx, s, x + w - 52, y + 53, 11.5, c); T(cx, n, x + (w - 58) / 2, y + 85, 10, INK, "c")
    y += h + 8; H = 254; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача: заедно за колко време?", M + 10, y + 18, 12, VIOLET); cx.save(); cx.rectangle(M + 2, y + 24, CW - 4, 72); cx.clip()
    for q, st, f in ((M + 34, art.DAD, 0), (M + CW - 34, art.FRIEND, 1)): film(cx, q, y + 108, .32, lambda c: art.person(c, 0, 0, 1, 1, st, "smile", legs=False, arms={"l" if f else "r": dict(hand=(-62 if f else 62, -120))}))
    cx.restore(); fence(cx, M + 74, y + 34, CW - 148, 50, 10, lambda j: (IV if j < 6 else PE, j >= 6)); T(cx, "Иван", M + 34, y + 108, 9.8, IV, "c"); T(cx, "Петър", M + CW - 34, y + 108, 9.8, PE, "c"); W = CW - 148; a = M + 74; m = a + W * .6; seg(cx, [(a, y + 90), (a, y + 95), (m - 2, y + 95), (m - 2, y + 90)], IV, 1.4); seg(cx, [(m + 2, y + 90), (m + 2, y + 95), (a + W, y + 95), (a + W, y + 90)], PE, 1.4, [4, 2]); ml(cx, "{x|2}", (a + m) / 2, y + 111, 11.5, IV, "c"); ml(cx, "{x|3}", (m + a + W) / 2, y + 111, 11.5, PE, "c")
    X = (M + 14, M + 74, M + 114, M + 154); ws = (60, 40, 40, 44); yy = y + 128
    for r, row in enumerate((("", "N", "T", "A"), ("Иван", "{1|2}", "x", "{x|2}"), ("Петър", "{1|3}", "x", "{x|3}"))):
        hh = 18 if r == 0 else 27
        for k, s in enumerate(row): cx.new_path(); cx.rectangle(X[k], yy, ws[k], hh); fill(cx, mix(VIOLET, WHITE, .85) if r == 0 else WHITE, 1, INK, .8); ml(cx, s, X[k] + ws[k] / 2, yy + hh / 2 + 4, 10.6, (INK, IV, PE)[r], "c")
        yy += hh
    x = M + 214; ml(cx, "{x|2} + {x|3} = 1", x, y + 146, 15); T(cx, "· 6", x + 104, y + 146, 11, MUTED); T(cx, "3x + 2x = 6", x, y + 172, 14); ml(cx, "x = {6|5} часа", x, y + 196, 14); box(cx, M + 14, y + 212, CW - 28, 30, OK, .10, 6, 1.4); T(cx, "1 час и 12 минути", M + 26, y + 232, 14, OK); T(cx, "по-малко от 2 часа, има смисъл", M + 170, y + 231, 10.4); y += H + 8
    w = (CW - 8) / 2; h = 82; box(cx, M, y, w, h, BAD, .06, lw=1.4); T(cx, "Внимавай!", M + 10, y + 16, 11, BAD); T(cx, "2 + 3 = 5 часа", M + 10, y + 37, 13); seg(cx, [(M + 8, y + 33), (M + 104, y + 33)], BAD, 1.8); T(cx, "Часовете не се събират.", M + 10, y + 56, 10.2); T(cx, "Заедно е по-бързо!", M + 10, y + 71, 10.2, OK)
    x = M + w + 8; box(cx, x, y, w, h, BLUE, .06, lw=1.4); T(cx, "Единият почва 5 дни по-рано", x + 10, y + 16, 10.4, BLUE); cx.new_path(); cx.rectangle(x + 12, y + 28, 60, 12); fill(cx, IV, .8, INK, 1); cx.new_path(); cx.rectangle(x + 72, y + 28, 88, 12); fill(cx, IV, .8, INK, 1); cx.new_path(); cx.rectangle(x + 72, y + 43, 88, 12); fill(cx, PE, .8, INK, 1); T(cx, "5", x + 42, y + 52, 10, INK, "c"); T(cx, "x", x + 116, y + 38, 10, WHITE, "c"); T(cx, "x", x + 116, y + 53, 10, WHITE, "c"); T(cx, "първият: x + 5 дни, вторият: x", x + 10, y + 72, 9.8); return y + h
run("7-math-klett-53-rabota", draw)
