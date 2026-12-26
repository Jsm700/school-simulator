# Пищов: Смеси и сплави — чаши със сол: веществото се събира, процентите не
from common import *
assert .4 * 100 + .2 * 300 == 100 and 100 / 400 == .25
import random
def beaker(cx, x, y, w, h, lev, n, col=(.70, .86, .97), seed=1):
    """чаша; (x, y) долу в средата; n зърна сол"""
    L = h * lev; cx.new_path(); cx.rectangle(x - w / 2, y - L, w, L); fill(cx, col); r = random.Random(seed); c = max(1, int(w / 9)); 
    for i in range(n): px = x - w / 2 + 6 + (i % c) * (w - 12) / max(1, c - 1); py = y - 6 - (i // c) * 9; cx.new_path(); cx.rectangle(px - 2.6, py - 2.6, 5.2, 5.2); fill(cx, WHITE, 1, INK, .9)
    seg(cx, [(x - w / 2 - 3, y - h - 2), (x - w / 2, y - h + 2), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h)], INK, 1.8)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Задачи от смеси и сплави") + 3; h = 54; box(cx, M, y, CW, h, OK, .08, lw=1.6); T(cx, "вещество = k% · цялата смес", M + 14, y + 25, 16); ml(cx, "200 g разтвор с 25% захар:  {25|100} · 200 = 50 g захар", M + 14, y + 46, 10.6, MUTED); y += h + 7
    H = 150; box(cx, M, y, CW, H, INK, .02); by = y + 94
    for x, w, h_, n, a, b, c in ((M + 50, 44, 52, 8, "100 g", "40%", "40 g сол"), (M + 164, 86, 72, 12, "300 g", "20%", "60 g сол"), (M + 306, 104, 84, 20, "400 g", "25%", "100 g сол")): beaker(cx, x, by, w, h_, .86, n); T(cx, a, x, by + 16, 11.5, INK, "c"); T(cx, b, x, by + 34, 17, VIOLET, "c"); T(cx, c, x, by + 50, 11.5, OK, "c")
    T(cx, "+", M + 96, by - 22, 24, INK, "c"); T(cx, "=", M + 230, by - 22, 24, INK, "c"); T(cx, "+", M + 104, by + 50, 13, OK, "c"); T(cx, "=", M + 232, by + 50, 13, OK, "c"); T(cx, "сол = сол + сол", M + 74, y + 17, 10.6, OK, "c") if False else None; y += H + 7
    H = 130; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Таблицата", M + 10, y + 17, 12, VIOLET); X = (M + 12, M + 68, M + 126, M + 170); ws = (56, 58, 44, 66); yy = y + 24
    for r, row in enumerate((("", "смес", "k%", "сол"), ("първи", "100", "40%", "40"), ("втори", "300", "20%", "60"), ("общо", "400", "x%", "100"))):
        for k, s in enumerate(row): cx.new_path(); cx.rectangle(X[k], yy, ws[k], 20); fill(cx, mix(VIOLET, WHITE, .85) if r == 0 else mix(OK, WHITE, .88) if r == 3 else WHITE, 1, INK, .8); T(cx, s, X[k] + ws[k] / 2, yy + 14, 11, INK, "c")
        yy += 20
    T(cx, "Смесите се събират. Солта се събира.", M + 12, y + 120, 9.8, OK); T(cx, "Процентите НЕ.", M + 210, y + 120, 9.8, BAD); x = M + 256; ml(cx, "{100|400} = {1|4}", x, y + 50, 16); T(cx, "= 25%", x + 6, y + 77, 20, VIOLET); T(cx, "между 20% и 40%,", x, y + 93, 9.2, MUTED); T(cx, "по-близо до 20%", x, y + 104, 9.2, MUTED); y += H + 7
    h = 56; box(cx, M, y, CW, h, BAD, .06, lw=1.4); T(cx, "Внимавай!", M + 10, y + 17, 11, BAD); ml(cx, "{40% + 20%|2} = 30%", M + 14, y + 40, 13.5); seg(cx, [(M + 12, y + 46), (M + 134, y + 25)], BAD, 2); T(cx, "Вярно е само ако двата разтвора", M + 156, y + 32, 10.6); T(cx, "са в равни количества.", M + 156, y + 47, 10.6); y += h + 7
    w = (CW - 8) / 2; h = 74; box(cx, M, y, w, h, BLUE, .06, lw=1.4); beaker(cx, M + 30, y + 64, 30, 40, .8, 3); T(cx, "Водата е 0%", M + 60, y + 22, 12, BLUE); T(cx, "Доливаш вода: солта е", M + 60, y + 40, 9.6); T(cx, "същата, сместа расте,", M + 60, y + 53, 9.6); T(cx, "процентът пада.", M + 60, y + 66, 9.6)
    x = M + w + 8; box(cx, x, y, w, h, (.60, .42, .10), .07, lw=1.4); cx.new_path(); [cx.line_to(x + 14 + a, y + 30 + b) for a, b in ((6, 0), (36, 0), (44, 24), (-2, 24))]; cx.close_path(); fill(cx, (.86, .62, .30), 1, INK, 1.4); cx.new_path(); [cx.line_to(x + 14 + a, y + 30 + b) for a, b in ((6, 0), (12, -9), (30, -9), (36, 0))]; cx.close_path(); fill(cx, (.94, .76, .46), 1, INK, 1.2); T(cx, "Сплав", x + 70, y + 22, 12, (.60, .42, .10)); T(cx, "смес от метали,", x + 70, y + 40, 9.6); T(cx, "смята се по", x + 70, y + 53, 9.6); T(cx, "същия начин.", x + 70, y + 66, 9.6); return y + h
run("7-math-klett-56-smesi", draw)
