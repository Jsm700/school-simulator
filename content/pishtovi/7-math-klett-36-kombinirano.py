# Пищов: Комбинирано разлагане — пътека с три въпроса и връщане „докрай“; n³ − n като три поредни числа
from common import *
same(lambda x, y: 5*x*x - 5*y*y, lambda x, y: 5*(x-y)*(x+y), 2); same(lambda x, y: x*x - y*y + x + y, lambda x, y: (x+y)*(x-y+1), 2); same(lambda n: n**3 - n, lambda n: (n-1)*n*(n+1)); same(lambda x: 2*x**3 - 12*x*x + 18*x, lambda x: 2*x*(x-3)**2); assert all((n**3 - n) % 6 == 0 for n in range(200)); assert 7**3 - 7 == 336 == 6*7*8 == 6*56
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Разлагане: всички методи заедно", "Три въпроса, все в този ред.") + 4; H = 208; box(cx, M, y, CW, H, INK, .02)
    Q = (("Има ли общ множител?", "изнеси го", "5x² − 5y² = 5(x² − y²)", OK), ("Личи ли си формула?", "приложи я", "5(x² − y²) = 5(x − y)(x + y)", BLUE), ("Четири или повече члена?", "групирай", "(x² − y²) + (x + y)", ACCENT))
    for i, (q, a, e, c) in enumerate(Q):
        yy = y + 12 + i * 50; x = M + 34; i < 3 and seg(cx, [(M + 20, yy + 18), (M + 20, yy + 50 + (18 if i < 2 else 10))], (.75, .77, .82), 5); dot(cx, M + 20, yy + 20, 13, INK); dot(cx, M + 20, yy + 20, 11.6, c); T(cx, str(i + 1), M + 20, yy + 25.5, 15, WHITE, "c"); box(cx, x + 6, yy, 290, 44, c, .07, 8, 1.5); T(cx, q, x + 15, yy + 17, 12, c); T(cx, a, x + 287, yy + 17, 11, INK, "r"); T(cx, e, x + 15, yy + 36, 13)
    yy = y + 167; dot(cx, M + 20, yy + 14, 13, INK); dot(cx, M + 20, yy + 14, 11.6, VIOLET); T(cx, "4", M + 20, yy + 19.5, 15, WHITE, "c"); T(cx, "Може ли още? Върни се в началото.", M + 42, yy + 13, 12.5, VIOLET); T(cx, "край: никоя скоба не се разлага повече", M + 42, yy + 28, 9.8, MUTED); seg(cx, [(M + 276, yy + 9), (M + 354, yy + 9), (M + 354, y + 32)], VIOLET, 2, [5, 3]); arrow(cx, M + 354, y + 33, M + 334, y + 33, VIOLET, 2); y += H + 10
    H = 104; head_box(cx, y, H, "Решени задачи", BLUE); T(cx, "2x³ − 12x² + 18x = 2x(x² − 6x + 9) = 2x(x − 3)²", M + 12, y + 42, 13.4); T(cx, "x² − y² + x + y = (x − y)(x + y) + (x + y) =", M + 12, y + 66, 13.4); T(cx, "= (x + y)(x − y + 1)", M + 126, y + 89, 14.5, OK); y += H + 10
    H = 113; head_box(cx, y, H, "n³ − n винаги се дели на 6", OK); T(cx, "n³ − n = n(n² − 1) = (n − 1) · n · (n + 1)", M + 12, y + 40, 13.5); T(cx, "три поредни числа", M + CW - 12, y + 18, 10.5, OK, "r")
    for i, (v, c, s) in enumerate(((6, ACCENT, "дели се на 3"), (7, MUTED, ""), (8, BLUE, "четно"))): tile(cx, str(v), M + 60 + i * 66, y + 52, 40, 32, c, 18, .2); T(cx, s, M + 80 + i * 66, y + 95, 9.5, c, "c"); i < 2 and T(cx, "·", M + 113 + i * 66, y + 75, 18, INK, "c")
    T(cx, "= 336 = 6 · 56", M + 242, y + 74, 14.5, OK); T(cx, "сред 3 поредни винаги има четно и едно, което се дели на 3", M + CW / 2, y + 108, 8.8, MUTED, "c"); y += H + 10
    return warn(cx, y, "Щом изнесеш цялата скоба (x + y), на нейно място остава 1.")
run("7-math-klett-36-kombinirano", draw)
