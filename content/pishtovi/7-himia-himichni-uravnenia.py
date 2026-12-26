# Пищов: Химични уравнения — везна с молекули: атомите вляво и вдясно са равен брой
from chem import *
HC, OC = (.95, .95, .97), (.85, .25, .22)
def h2(cx, x, y, r=9): ball(cx, x - r * .8, y, r, HC, "H", INK); ball(cx, x + r * .8, y, r, HC, "H", INK)
def o2(cx, x, y, r=12): ball(cx, x - r * .8, y, r, OC, "O"); ball(cx, x + r * .8, y, r, OC, "O")
def w(cx, x, y, r=12): ball(cx, x, y - r * .25, r, OC, "O"); ball(cx, x - r * .95, y + r * .62, r * .74, HC, "H", INK); ball(cx, x + r * .95, y + r * .62, r * .74, HC, "H", INK)
def draw(cx):
    y = title(cx, "ХИМИЯ", "Химични уравнения", "Кратък запис на реакция с химични знаци и формули.") + 2
    H = 214; box(cx, M, y, CW, H, INK, .02); X = M + CW / 2; by = y + 60; Lx, Rx = M + 92, M + CW - 92; seg(cx, [(X, by - 8), (X, y + 172)], INK, 4.5); cx.new_path(); cx.move_to(X - 42, y + 176); cx.line_to(X + 42, y + 176); cx.line_to(X + 26, y + 164); cx.line_to(X - 26, y + 164); cx.close_path(); fill(cx, (.45, .48, .56), 1, INK, 1.2); seg(cx, [(Lx, by), (Rx, by)], INK, 4.5); dot(cx, X, by, 6, INK); dot(cx, X, by, 4, ENERGY); py = y + 142
    for q in (Lx, Rx): seg(cx, [(q - 66, py), (q, by), (q + 66, py)], INK, 1.1); cx.new_path(); cx.move_to(q - 72, py); cx.line_to(q + 72, py); cx.curve_to(q + 58, py + 17, q - 58, py + 17, q - 72, py); cx.close_path(); fill(cx, (.80, .83, .88), 1, INK, 1.4)
    h2(cx, Lx - 38, py - 11); h2(cx, Lx - 6, py - 11) if False else h2(cx, Lx - 24, py - 30); o2(cx, Lx + 26, py - 14); w(cx, Rx - 26, py - 17); w(cx, Rx + 26, py - 17)
    T(cx, "Преди: реактанти", Lx, y + 20, 11, BLUE, "c"); T(cx, "(изходни вещества)", Lx, y + 33, 9.2, MUTED, "c"); T(cx, "След: продукти", Rx, y + 20, 11, OK, "c"); T(cx, "(получените)", Rx, y + 33, 9.2, MUTED, "c"); T(cx, "4 H и 2 O", Lx, y + 174, 11.5, BLUE, "c"); T(cx, "4 H и 2 O", Rx, y + 174, 11.5, OK, "c"); eq(cx, "2H₂ + O₂ → 2H₂O", X, y + 203, 20, BLUE, "c", OK); y += H + 8
    h = 44; box(cx, M, y, CW, h, OK, .09, lw=1.6); T(cx, "Закон за запазване на масата", M + CW / 2, y + 18, 12, OK, "c"); T(cx, "обща маса на реактантите = обща маса на продуктите", M + CW / 2, y + 34, 10.6, INK, "c"); y += h + 8
    h = 57; box(cx, M, y, CW, h, INK, .02)
    for i, (a, b) in enumerate((("+", "взаимодейства с"), ("ar", "получава се"), ("2H₂O", "две молекули вода"))):
        x = M + CW * (i + .5) / 3; (arrow(cx, x - 20, y + 25, x + 20, y + 25, INK, 2.2, None, 9) if a == "ar" else T(cx, a, x, y + (33 if i == 0 else 31), 25 if i == 0 else 17, VIOLET, "c")); T(cx, b, x, y + 49, 9.8, INK, "c"); i and seg(cx, [(M + CW * i / 3, y + 10), (M + CW * i / 3, y + h - 10)], INK, .6, [3, 3])
    y += h + 8; h = 88; box(cx, M, y, CW, h, VIOLET, .05, lw=1.4); T(cx, "Как се изравнява", M + 10, y + 16, 11.5, VIOLET)
    for i, (n, s, t) in enumerate((("1", "Mg + O₂   MgO", "броим: 2 O и 1 O"), ("2", "Mg + O₂   2MgO", "2 пред MgO"), ("3", "2Mg + O₂   2MgO", "2 пред Mg, готово"))):
        x = M + 8 + i * 121; dot(cx, x + 8, y + 36, 8, VIOLET); T(cx, n, x + 8, y + 39.6, 10.5, WHITE, "c"); a, b = s.split("   "); q = x + 20; q += T(cx, a, q, y + 40, 11.2); arrow(cx, q + 3, y + 36, q + 15, y + 36, INK, 1.2, None, 5); T(cx, b, q + 18, y + 40, 11.2, OK if i == 2 else INK); T(cx, t, x + 4, y + 57, 9.2, MUTED)
    ok("2Mg + O₂ → 2MgO"); T(cx, "Проверка: 2 Mg = 2 Mg,  2 O = 2 O", M + 10, y + 78, 10, OK); y += h + 8
    h = 58; box(cx, M, y, CW, h, BAD, .06, lw=1.4); T(cx, "Внимавай!", M + 10, y + 16, 10.8, BAD); T(cx, "Сменяш само числата", M + 10, y + 33, 10); T(cx, "ПРЕД формулите.", M + 10, y + 46, 10); x = M + 150; T(cx, "2", x, y + 38, 26, OK); T(cx, "H₂O", x + 17, y + 38, 26); T(cx, "може", x + 8, y + 51, 9, OK, "c"); x = M + 262; T(cx, "H₂O₂", x, y + 38, 26); seg(cx, [(x - 4, y + 42), (x + 78, y + 14)], BAD, 2.4); T(cx, "друго вещество!", x + 38, y + 53, 9, BAD, "c"); return y + h
run("7-himia-himichni-uravnenia", draw)
