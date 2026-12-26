# Пищов: Валентност — „ръце“ за хващане; таблица с постоянна и променлива; решена задача
from chem2 import *
def hand(cx, x0, y0, x1, y1, c=INK): seg(cx, [(x0, y0), (x1, y1)], c, 3)
def draw(cx):
    y = title(cx, "ХИМИЯ", "Валентност", "Колко „ръце“ има един атом, за да се хване за други.") + 4; H = 158; box(cx, M, y, CW, H, INK, .02); c = y + 64
    for X, s, P, f, n in ((M + 46, "Cl", ((-1.0, 0),), "HCl", "I"), (M + 136, "O", ((-.8, .75), (.8, .75)), "H₂O", "II"), (M + 230, "N", ((-1, .1), (1, .1), (0, 1)), "NH₃", "III"), (M + 326, "C", ((-1, 0), (1, 0), (0, -1), (0, 1)), "CH₄", "IV")):
        X_ = X + (12 if s == "Cl" else 0)
        for a, b in P: hand(cx, X_, c, X_ + a * 30, c + b * 30); el(cx, X_ + a * 30, c + b * 30, "H", 9)
        el(cx, X_, c, s, 15); T(cx, f, X, y + 126, 14, INK, "c"); T(cx, n + " валентност", X, y + 143, 11.4, BAD, "c")
    y += H + 9; H = 46; box(cx, M, y, CW, H, OK, .07, lw=1.6); T(cx, "Мярката е водородът: H винаги е I.", M + 12, y + 19, 12, OK); T(cx, "Кислородът винаги е II.", M + 12, y + 37, 12, OK); y += H + 9; H = 150; w = (CW - 9) / 2
    box(cx, M, y, w, H, BLUE, .05, lw=1.6); T(cx, "Постоянна", M + 10, y + 19, 13, BLUE); [(T(cx, a, M + 12, y + 45 + i * 33, 17, BLUE), T(cx, b, M + 48, y + 44 + i * 33, 14)) for i, (a, b) in enumerate((("I", "H, Na, K, F"), ("II", "O, Mg, Ca, Zn"), ("III", "Al")))]; T(cx, "винаги една и съща", M + 12, y + 138, 10.4, MUTED)
    x = M + w + 9; box(cx, x, y, w, H, VIOLET, .05, lw=1.6); T(cx, "Променлива", x + 10, y + 19, 13, VIOLET); [(T(cx, a, x + 14, y + 42 + i * 22, 14, VIOLET), T(cx, b, x + 54, y + 42 + i * 22, 12.4)) for i, (a, b) in enumerate((("Cu", "I, II"), ("Fe", "II, III"), ("S", "II, IV, VI"), ("N", "II, IV, V и др."), ("Cl", "I до VII")))]; T(cx, "най-малка: нисша, най-голяма: висша", x + 10, y + 143, 8.4, MUTED); y += H + 9
    H = 104; box(cx, M, y, CW, H, ACCENT, .05, lw=1.6); T(cx, "Как се записва и проверява", M + 10, y + 19, 12.4, ACCENT); X, Y = M + 16, y + 66
    p = X
    for s, r, i in (("Al", "III", "2"), ("O", "II", "3")): a = T(cx, s, p, Y, 32); T(cx, r, p + a / 2, Y - 27, 13, BAD, "c"); b = T(cx, i, p + a, Y + 7, 19, VIOLET); p += a + b + 5
    X = M + 134; T(cx, "римска цифра отгоре: валентност", X, y + 40, 11, BAD); T(cx, "Al:  III · 2 = 6", X, y + 62, 13.4); T(cx, "O:   II · 3 = 6", X, y + 80, 13.4); T(cx, "равни: вярна формула", X + 110, y + 71, 11, OK); T(cx, "валентност · индекс е еднакво от двете страни", X, y + 97, 9.6, MUTED); assert 3 * 2 == 2 * 3; return y + H
run("7-himia-valentnost", draw)
