# Пищов: Задачи от движение — четирите случая на пътя + една решена задача (проверена със сметка)
from common import *
films("7-geografia-shvetsia", "7-istoria-nezavisimost")
from sweden import car
import tarnovo as N
assert 80 * 2 + 60 * (2 - .5) == 250
R1, R2 = (.80, .22, .18), BLUE
def carat(cx, x, y, col, flip=False, s=.22): cx.save(); cx.translate(x, y); cx.scale(-s if flip else s, s); car(cx, 0, 0, 1, 1, col); cx.restore(); cx.new_path()
def road(cx, x0, x1, y): cx.new_path(); cx.rectangle(x0, y, x1 - x0, 5); fill(cx, (.45, .47, .52)); seg(cx, [(x0 + 3, y + 2.5), (x1 - 3, y + 2.5)], WHITE, .9, [6, 5])
def brace(cx, x0, x1, y, s, col, up=False, dash=None):
    d = -1 if up else 1; seg(cx, [(x0, y), (x0, y + 5 * d), (x1, y + 5 * d), (x1, y)], col, 1.3, dash); T(cx, s, (x0 + x1) / 2, y + (16 if d > 0 else -9), 9.6, col, "c")
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Задачи от движение"); y += 4
    # формулите
    box(cx, M, y, CW, 42, OK, .09, lw=1.6); T(cx, "s = v · t", M + 16, y + 28, 22); T(cx, "v =", M + 158, y + 26, 15); frac(cx, "s", "t", M + 195, y + 21, 14); T(cx, "t =", M + 238, y + 26, 15); frac(cx, "s", "v", M + 273, y + 21, 14)
    for i, a in enumerate(("s: път", "v: скорост", "t: време")): T(cx, a, M + 304, y + 13 + i * 12, 9.2, MUTED)
    y += 50; w = (CW - 8) / 2; h = 92
    def cell(i, name, eq):
        x = M + (i % 2) * (w + 8); yy = y + (i // 2) * (h + 8); box(cx, x, yy, w, h, INK, .02); T(cx, name, x + 9, yy + 15, 11.5); T(cx, eq, x + w - 9, yy + 15, 11, OK, "r"); return x, yy
    s1 = lambda cx, a, b, x, y, sz, col, al="c": None
    # среща
    x, yy = cell(0, "Среща", ""); road(cx, x + 12, x + w - 12, yy + 52); m = x + 106; carat(cx, x + 32, yy + 53, R1); carat(cx, x + w - 32, yy + 53, R2, True); arrow(cx, x + 55, yy + 43, x + 78, yy + 43, R1, 1.8); arrow(cx, x + w - 55, yy + 43, x + w - 72, yy + 43, R2, 1.8, [3, 2]); N.pv.star(cx, m, yy + 49, 5.5, ENERGY, 1); cx.new_path()
    brace(cx, x + 12, m - 1, yy + 60, "s₁", R1); brace(cx, m + 1, x + w - 12, yy + 60, "s₂", R2, dash=[3, 2]); T(cx, "s₁ + s₂ = цялото", x + w - 9, yy + 15, 10.5, OK, "r")
    # настигане
    x, yy = cell(1, "Настигане", ""); road(cx, x + 12, x + w - 12, yy + 52); m = x + w - 24; carat(cx, x + 32, yy + 53, R1); carat(cx, x + 100, yy + 53, R2); arrow(cx, x + 55, yy + 43, x + 76, yy + 43, R1, 1.8); arrow(cx, x + 123, yy + 43, x + 135, yy + 43, R2, 1.8, [3, 2]); N.pv.star(cx, m, yy + 48, 5.5, ENERGY, 1); cx.new_path()
    seg(cx, [(x + 12, yy + 66), (m, yy + 66)], R1, 2); seg(cx, [(x + 12, yy + 71), (m, yy + 71)], R2, 2, [4, 3]); T(cx, "от едно и също място до срещата", x + w / 2, yy + 84, 8.8, INK, "c"); T(cx, "s₁ = s₂", x + w - 9, yy + 15, 11, OK, "r")
    # натам и обратно
    x, yy = cell(2, "Натам и обратно", ""); T(cx, "s₁ = s₂", x + w - 9, yy + 15, 11, OK, "r"); road(cx, x + 34, x + w - 34, yy + 48); 
    for q in (x + 21, x + w - 21): cx.new_path(); cx.rectangle(q - 9, yy + 38, 18, 15); fill(cx, (.97, .91, .76), 1, INK, 1); cx.new_path(); cx.move_to(q - 12, yy + 38); cx.line_to(q, yy + 28); cx.line_to(q + 12, yy + 38); cx.close_path(); fill(cx, (.72, .36, .26), 1, INK, 1)
    carat(cx, x + 78, yy + 49, R1); arrow(cx, x + 100, yy + 40, x + 128, yy + 40, R1, 1.8); arrow(cx, x + 128, yy + 62, x + 60, yy + 62, R2, 1.8, [3, 2]); T(cx, "пътят е същият, времената не са", x + w / 2, yy + 82, 8.9, INK, "c")
    # река
    x, yy = cell(3, "Река", ""); cx.save(); cx.new_path(); cx.rectangle(x + 1, yy + 40, w - 2, 32); cx.set_source_rgb(.72, .87, .97); cx.fill(); cx.restore()
    for i in range(4): seg(cx, [(x + 14 + i * 44, yy + 68), (x + 20 + i * 44, yy + 65.5), (x + 26 + i * 44, yy + 68), (x + 32 + i * 44, yy + 65.5)], BLUE, 1)
    for q, fl, c in ((x + 38, False, R1), (x + w - 38, True, R2)): cx.save(); cx.translate(q, yy + 54); cx.scale(-.62 if fl else .62, .62); N.boat(cx, 0, 0, 0); cx.restore(); cx.new_path(); d = -1 if fl else 1; arrow(cx, q + d * 21, yy + 50, q + d * 42, yy + 50, c, 1.8, [3, 2] if fl else None)
    T(cx, "течение c", x + w - 38, yy + 15, 9.5, BLUE, "r"); arrow(cx, x + w - 34, yy + 12, x + w - 10, yy + 12, BLUE, 1.6); T(cx, "по него: x + c", x + 9, yy + 85, 9.6, R1); T(cx, "срещу: x − c", x + w - 9, yy + 85, 9.6, R2, "r")
    y += 2 * h + 16
    # решената задача
    H = 200; box(cx, M, y, CW, H, VIOLET, .035, lw=1.4); T(cx, "Решена задача", M + 10, y + 16, 12, VIOLET); ty = para(cx, "Между два града има 250 km. Първата кола тръгва с 80 km/h, а половин час по-късно срещу нея тръгва втора с 60 km/h. След колко часа от тръгването на първата се срещат?", M + 10, y + 30, CW - 20, 9.3)
    r = ty + 11; road(cx, M + 14, M + CW - 14, r + 6); m = M + 14 + (CW - 28) * 160 / 250; carat(cx, M + 34, r + 7, R1); carat(cx, M + CW - 34, r + 7, R2, True); N.pv.star(cx, m, r + 2, 6, ENERGY, 1); cx.new_path(); brace(cx, M + 14, m - 1, r + 14, "80x", R1); brace(cx, m + 1, M + CW - 14, r + 14, "60(x − ½)", R2, dash=[3, 2]); r += 39
    tx = M + 10; cw = (30, 46, 48, 64); rows = (("", "v", "t", "s"), ("1", "80", "x", "80x"), ("2", "60", "x − ½", "60(x − ½)"))
    for a, row in enumerate(rows):
        xx = tx
        for b, c in enumerate(row):
            cx.new_path(); cx.rectangle(xx, r + a * 19, cw[b], 19); cx.set_source_rgba(*(VIOLET if a == 0 else WHITE), .12 if a == 0 else 1); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(.8); cx.stroke(); T(cx, c, xx + cw[b] / 2, r + a * 19 + 13, 10 if b < 3 else 9.6, (INK, R1, R2)[a], "c"); xx += cw[b]
    xx = tx + sum(cw) + 14; T(cx, "s₁ + s₂ = 250", xx, r + 6, 10, OK)
    for i, e in enumerate(("80x + 60(x − ½) = 250", "80x + 60x − 30 = 250", "140x = 280")): T(cx, e, xx, r + 22 + i * 14.5, 11)
    box(cx, xx, r + 57, 62, 21, OK, .10, 5, 1.4); T(cx, "x = 2 h", xx + 31, r + 72, 12.5, OK, "c"); T(cx, "160 + 90 = 250", tx, r + 73, 10.5, OK); T(cx, "проверка", tx + 88, r + 73, 9, MUTED); y += H + 8
    warn(cx, y, "Мерните единици да си пасват: при km/h времето е в часове. 45 min = ¾ h, а не 0,45 h.")
    return y + 33
run("7-math-klett-51-dvizhenie", draw)
