# Пищов: Едносемеделни — лалето и житото едно до друго: цвят, стъбло, лист, плод
from common import *
S = film_of("7-biologia-ednosemedelni"); import random
def petal(cx, x, y, a, L, w, col, out=INK, lw=1.1): cx.save(); cx.translate(x, y); cx.rotate(a); cx.new_path(); cx.move_to(0, 0); cx.curve_to(w, -L * .3, w * .8, -L * .85, 0, -L); cx.curve_to(-w * .8, -L * .85, -w, -L * .3, 0, 0); cx.close_path(); cx.restore(); fill(cx, col, 1, out, lw)
def draw(cx):
    y = title(cx, "БИОЛОГИЯ", "Едносемеделни растения", "Около 25% от цветните растения. Произлезли са от двусемеделните.") + 2
    w = (CW - 8) / 2; H = 372; GR = (.30, .56, .16)
    for i, (n, sub, c) in enumerate((("Кремови", "около 700 вида, Северно полукълбо", (.80, .20, .30)), ("Житни", "около 11 000 вида: степи, савани", (.70, .48, .05)))): x = M + i * (w + 8); box(cx, x, y, w, H, c, .05, lw=1.4); T(cx, n, x + w / 2, y + 19, 14, c, "c"); T(cx, sub, x + w / 2, y + 32, 8.6, MUTED, "c")
    # кремови
    x = M; gy = y + 176; cx.save(); cx.rectangle(x + 2, gy, w - 4, 36); cx.set_source_rgb(.88, .78, .64); cx.fill(); cx.restore(); film(cx, x + 48, gy - 70, .47, lambda c: S.tulip(c, 0, 0, 1, 1)); cx.new_path(); X, Y = x + 48, gy + 18; cx.move_to(X, Y - 20); cx.curve_to(X + 20, Y - 8, X + 17, Y + 11, X, Y + 11); cx.curve_to(X - 17, Y + 11, X - 20, Y - 8, X, Y - 20); fill(cx, (.86, .62, .36), 1, INK, 1.2); [seg(cx, [(X + q, Y + 9), (X + q * 1.6, Y + 16)], INK, .8) for q in (-7, -2, 3, 8)]; lead(cx, "луковица", x + 92, gy + 20, X + 14, Y - 2, 9.8); lead(cx, "или коренище", x + 92, gy + 32, x + 92, gy + 29, 8.8, MUTED) if False else T(cx, "(или коренище)", x + 92, gy + 31, 8.8, MUTED)
    fx, fy = x + 131, y + 88
    for k in range(6): petal(cx, fx, fy, k * TAU / 6 + (.0), 40, 17, (.98, .72, .74) if k % 2 else (.95, .50, .54))
    for k in range(6): a = k * TAU / 6 + TAU / 12; ex, ey = fx + 20 * math.sin(a), fy - 20 * math.cos(a); seg(cx, [(fx, fy), (ex, ey)], (.55, .38, .1), 1.3); dot(cx, ex, ey, 3.3, INK); dot(cx, ex, ey, 2.4, ENERGY)
    for k in range(3): a = k * TAU / 3; dot(cx, fx + 4 * math.sin(a), fy - 4 * math.cos(a), 4.4, INK); dot(cx, fx + 4 * math.sin(a), fy - 4 * math.cos(a), 3.4, (.55, .75, .35))
    T(cx, "6 листчета, 6 тичинки,", fx - 4, y + 142, 9, INK, "c"); T(cx, "триделно близалце", fx - 4, y + 153, 9.2, INK, "c")
    yy = y + 232; T(cx, "Плод: кутийка", x + 12, yy, 11.5, (.80, .20, .30)); cx.new_path(); X, Y = x + 128, yy + 8; cx.move_to(X - 12, Y - 14); cx.curve_to(X - 22, Y + 8, X - 10, Y + 20, X, Y + 21); cx.curve_to(X + 10, Y + 20, X + 22, Y + 8, X + 12, Y - 14); cx.line_to(X + 5, Y - 8); cx.line_to(X, Y - 15); cx.line_to(X - 5, Y - 8); cx.close_path(); fill(cx, (.72, .74, .40), 1, INK, 1.2); seg(cx, [(X, Y - 10), (X, Y + 20)], INK, .9); [dot(cx, X + q, Y + 4 + r, 2, (.35, .2, .1)) for q, r in ((-6, 0), (6, 0), (-5, 7), (6, 7))]
    T(cx, "прост околоцветник", x + 12, yy + 15, 9.4); T(cx, "многогодишни треви", x + 12, yy + 28, 9.4)
    film(cx, x + 48, y + H - 62, .30, lambda c: S.tulip(c, 0, 0, 1, 1)); film(cx, x + 128, y + H - 62, .30, lambda c: S.lily(c, 0, 0, 1, 1)); [(cx.new_path(), cx.rectangle(q - 24, y + H - 21, 48, 12), fill(cx, (.99, .955, .96)), T(cx, n, q, y + H - 11, 10, INK, "c")) for q, n in ((x + 48, "лале"), (x + 128, "бял крем"))]
    # житни
    x = M + w + 8; G2 = (.55, .62, .24); X = x + 44; seg(cx, [(X, gy + 30), (X, y + 92)], INK, 9.5); seg(cx, [(X, gy + 30), (X, y + 92)], G2, 7.4)
    for q in (gy + 14, gy - 30, y + 108): cx.new_path(); rrect(cx, X - 6.5, q - 3, 13, 6, 2.5); fill(cx, (.30, .42, .12), 1, INK, .9)
    film(cx, X, y + 92, .42, lambda c: S.ear(c, 0, 0, 1, 1, .5)); 
    for q, d in ((gy - 30, 1), (gy + 14, 1)): cx.new_path(); cx.move_to(X + 3, q); cx.line_to(X + 5, q - 24); cx.curve_to(X + 24, q - 46, X + 34, q - 38, X + 42, q - 16); cx.curve_to(X + 32, q - 32, X + 24, q - 34, X + 7, q - 14); cx.close_path(); fill(cx, (.45, .68, .25), 1, INK, 1)
    lead(cx, "клас", x + 72, y + 58, X + 6, y + 62, 9.8); lead(cx, "възел", x + 94, gy - 24, X + 7, gy - 30, 9.8); T(cx, "междувъзлие", x + 94, gy - 9, 9.2, MUTED); lead(cx, "лист обхваща", x + 94, gy + 14, X + 30, gy - 16, 9.2); T(cx, "стъблото", x + 94, gy + 25, 9.2)
    X2, Y2 = x + 140, y + 104; dot(cx, X2, Y2, 17, INK); dot(cx, X2, Y2, 15.6, G2); dot(cx, X2, Y2, 9.5, INK); dot(cx, X2, Y2, 8.4, WHITE); T(cx, "кухо стъбло", X2, y + 134, 9.4, INK, "c")
    yy = y + 232; T(cx, "Плод: зърно", x + 12, yy, 11.5, (.70, .48, .05)); film(cx, x + 104, yy + 1, .12, lambda c: S.corn(c, 0, 0, 1)); T(cx, "Опрашва ги вятърът:", x + 12, yy + 18, 9.6); X, Y = x + 40, yy + 52; petal(cx, X, Y + 14, -.25, 32, 7, (.62, .78, .36)); petal(cx, X, Y + 14, .25, 32, 7, (.72, .84, .46))
    for d in (-1, 1): seg(cx, [(X, Y - 6), (X + d * 15, Y - 12), (X + d * 21, Y + 6)], INK, .9); cx.new_path(); cx.rectangle(X + d * 21 - 2.6, Y + 5, 5.2, 11); fill(cx, ENERGY, 1, INK, .9); [seg(cx, [(X + d * (2 + k * 1.6), Y - 15 - k * 2.2), (X + d * (8 + k * 1.6), Y - 18 - k * 2.2)], BAD, 1) for k in range(5)]
    T(cx, "дълги дръжки", x + 76, yy + 44, 9.2); T(cx, "на тичинките,", x + 76, yy + 55, 9.2); T(cx, "пересто близалце", x + 76, yy + 66, 9.2)
    for k, (n, fn, dx) in enumerate((("пшеница", lambda c: S.ear(c, 0, 0, 1, 1), 26), ("ориз", lambda c: S.rice(c, 0, 0, 1, 1), 76), ("царевица", lambda c: S.corn_plant(c, 0, 0, 1, 1), 140))): cx.save(); cx.rectangle(x + dx - 26, yy + 74, 60, 56); cx.clip(); film(cx, x + dx, y + H - (40 if k < 2 else 54), (.30, .32, .20)[k], fn); cx.restore(); cx.new_path(); cx.rectangle(x + dx - 22, y + H - 21, 50, 12); fill(cx, (.995, .985, .965)); T(cx, n, x + dx + 2, y + H - 11, 9.6, INK, "c")
    y += H + 8; h = 66; box(cx, M, y, CW, h, OK, .06, lw=1.4)
    for k, s in enumerate(((0, 1), )): film(cx, M + 26, y + h / 2, .24, lambda c: S.leafvein(c, 0, 0, 1, "par"))
    T(cx, "Познай ги по листа:", M + 50, y + 20, 11.5, OK); T(cx, "успоредно жилкуване", M + 50, y + 36, 11.5); T(cx, "Още: палми, орхидеи, банани", M + 50, y + 53, 9.6, MUTED)
    x = M + 218; seg(cx, [(x, y + 9), (x, y + h - 9)], OK, .8, [3, 3]); T(cx, "Житните ни хранят:", x + 10, y + 20, 10.6); T(cx, "хляб, ориз, царевица,", x + 10, y + 33, 9.5); T(cx, "захар (тръстика),", x + 10, y + 45, 9.5); T(cx, "мебели (бамбук)", x + 10, y + 57, 9.5); return y + h
run("7-biologia-ednosemedelni", draw)
