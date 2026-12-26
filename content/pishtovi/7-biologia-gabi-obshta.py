# Пищов: Царство Гъби — разрез на гората: горе плодното тяло, долу мицелът; под лупа клетката; хранене и размножаване
from common import *
films("7-biologia-gabi")
import forest as F
def draw(cx):
    y = title(cx, "БИОЛОГИЯ", "Царство Гъби", "Над 100 000 вида. Еукариоти, прикрепени, не си правят сами храната."); y += 2
    # разрезът: пикселите на филма, умалени
    H = 238; s = CW / 760; gy = y + 120
    cx.save(); rrect(cx, M, y, CW, H, 8); cx.clip(); g = cairo.LinearGradient(0, y, 0, gy); g.add_color_stop_rgb(0, .80, .91, .98); g.add_color_stop_rgb(1, .96, .98, .95); cx.set_source(g); cx.paint(); cx.rectangle(M, gy, CW, H); cx.set_source_rgb(.90, .82, .70); cx.fill()
    def wood(c):
        F.boletus(c, 250, 4, 178, 1, gills=1); F.boletus(c, 392, 5, 96, 1); F.leaf(c, 90, -12, 46, 1); F.leaf(c, 640, -10, 40, 1, rot=.6)
    def myc(c): c.rectangle(0, 2, 760, 400); c.clip(); F.mycelium(c, 250, 4, 130, 1, depth=5, col=(.62, .48, .34), lw=3.2, aspect=1.5); F.mycelium(c, 392, 4, 74, 1, depth=5, seed=5, col=(.62, .48, .34), lw=2.8)
    film(cx, M, gy, s, myc); film(cx, M, gy, s, wood); seg(cx, [(M, gy), (M + CW, gy)], (.34, .52, .26), 2.4)
    cx.restore(); cx.new_path(); rrect(cx, M, y, CW, H, 8); cx.set_source_rgb(*INK); cx.set_line_width(1.1); cx.stroke(); bx = M + 250 * s
    lead(cx, "плодно тяло", M + 10, y + 26, bx - 30, y + 62, 10.5); lead(cx, "спори: отдолу на гуглата", M + 172, y + 26, bx + 26, gy - 50, 9.5)
    cx.new_path(); rrect(cx, M + 7, y + H - 40, 104, 35, 5); fill(cx, WHITE, .85); T(cx, "МИЦЕЛ", M + 12, y + H - 24, 15); T(cx, "тялото на гъбата", M + 12, y + H - 10, 9.5); lead(cx, "хифи (нишки)", M + 12, gy + 22, bx - 30, gy + 34, 9.5)
    # клетката под лупа
    X, Y, R = M + 292, gy + 53, 53; cx.new_path(); cx.arc(X, Y, R, 0, TAU); cx.set_source_rgb(1, 1, 1); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(3); cx.stroke(); seg(cx, [(X - R * .72, Y + R * .72), (X - R * 1.02, Y + R * 1.06)], INK, 6); film(cx, X, Y, .30, lambda c: F.fungal_cell(c, 0, 0, 142, 96, 1, glyco=1.0))
    lead(cx, "гликоген", X + 44, gy + 111, X + 19, Y + 19, 9); lead(cx, "вакуола", X - 74, gy + 86, X - 20, Y + 12, 9)
    lead(cx, "ядро", X - 30, Y - 36, X - 11, Y - 5, 9); lead(cx, "клетъчна стена от хитин", M + CW - 8, gy - 22, X + 24, Y - 24, 9, INK, "r"); y += H + 7
    # гликоген
    box(cx, M, y, CW, 32, ACCENT, .08); T(cx, "Хитин + гликоген", M + 10, y + 21, 12.5, ACCENT); arrow(cx, M + 128, y + 16.5, M + 150, y + 16.5, INK, 1.6); T(cx, "по това приличат на животните", M + 158, y + 21, 10.5); film(cx, M + CW - 24, y + 16, .26, lambda c: F.beetle(c, 0, 0, 96, 1, rot=1.57)); y += 39
    # хранене
    w = (CW - 8) / 2; h = 66
    for i, (a, b) in enumerate((("Сапрофитно", "от мъртви организми, храни и продукти"), ("Паразитно", "от жив организъм"))):
        x = M + i * (w + 8); box(cx, x, y, w, h, INK, .02); T(cx, a, x + 9, y + 15, 11); para(cx, b, x + 9, y + 29, 104, 9)
        if i == 0: film(cx, x + w - 42, y + 52, .27, lambda c: F.log(c, 0, 0, 200, 1)); film(cx, x + w - 42, y + 45, .26, lambda c: (F.boletus(c, -34, 0, 84, 1), F.boletus(c, 40, 2, 60, 1)))
        else: film(cx, x + w - 40, y + 58, .42, lambda c: F.leaf(c, 0, -46, 84, 1, col=(.36, .62, .30), spots=1)); T(cx, "петната са гъба", x + 9, y + 58, 9, MUTED)
    y += h + 13; T(cx, "Храната влиза през цялата повърхност на мицела.", M, y, 9.8, OK); y += 9
    # размножаване
    h = 90; box(cx, M, y, CW, h, INK, .02); T(cx, "Безполово", M + 10, y + 15, 11); T(cx, "Полово", M + 286, y + 15, 11); seg(cx, [(M + 276, y + 8), (M + 276, y + h - 8)], INK, .8, [3, 3])
    film(cx, M + 46, y + 48, .36, lambda c: F.yeast(c, 0, 0, 44, 1, bud=.9)); film(cx, M + 134, y + 28, .20, lambda c: (c.rectangle(-190, 0, 380, 165), c.clip(), F.mycelium(c, 0, 0, 90, 1, depth=5, seed=8, col=(.62, .48, .34), lw=7))); film(cx, M + 226, y + 52, .36, lambda c: F.boletus(c, 0, 0, 78, 1)); film(cx, M + 226, y + 53, .30, lambda c: F.spores(c, 0, -20, 1, 3.0, n=26, spread=.6, fall=24))
    for xx, a, b in ((46, "пъпкуване", "(дрожди)"), (134, "части от", "мицела"), (226, "спори", "")): T(cx, a, M + xx, y + 74, 9.3, INK, "c"); T(cx, b, M + xx, y + 85, 9.3, INK, "c")
    for dx in (-13, 13): cx.new_path(); cx.arc(M + 326 + dx, y + 42, 15, 0, TAU); fill(cx, (.95, .86, .68), 1, INK, 1.2); dot(cx, M + 326 + dx, y + 42, 4, VIOLET)
    T(cx, "сливат се", M + 326, y + 74, 9.3, INK, "c"); T(cx, "две клетки", M + 326, y + 85, 9.3, INK, "c"); y += h + 14
    T(cx, "Трябват им: влага, топлина и хранителни вещества.", M, y, 9.8); return y + 2
run("7-biologia-gabi-obshta", draw)
