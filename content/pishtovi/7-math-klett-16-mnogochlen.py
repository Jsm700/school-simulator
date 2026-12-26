# Пищов: Многочлен — влак: всеки член е вагон със своя знак, подобните се прекачват в един, локомотивът дава степента
from common import *
same(lambda x: 4*x - 2*x**3 + 5 + x + 6*x**3 - 2, lambda x: 4*x**3 + 5*x + 3); same(lambda a, b: a**2*b - 3*a*b + 2*a**2*b + 4 + 3*a*b, lambda a, b: 3*a**2*b + 4, 2)
def wagon(cx, x, y, w, s, c, h=36, loco=False):
    box(cx, x, y, w, h, c, .2, 5, 1.4); T(cx, s, x + w / 2, y + h / 2 + 6, 16, INK, "c"); [(dot(cx, x + w * f, y + h + 4, 5.5, INK), dot(cx, x + w * f, y + h + 4, 2.4, WHITE)) for f in (.25, .75)]
    if loco: cx.new_path(); cx.rectangle(x + 9, y - 13, 10, 13); fill(cx, c, 1, INK, 1.2); [(dot(cx, x + 12 - k * 1 + k * 11, y - 20 - k * 5, 3.6 + k * 1.4, MUTED), dot(cx, x + 12 - k + k * 11, y - 20 - k * 5, 2.8 + k * 1.4, WHITE)) for k in range(3)]
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Многочлен. Нормален вид", "Сбор от едночлени. Всеки носи знака пред себе си.") + 4; H = 226; box(cx, M, y, CW, H, INK, .02); T(cx, "Подобните вагони се сливат", M + 10, y + 18, 11.5, INK)
    top = [("4x", BLUE), ("−2x³", VIOLET), ("+5", OK), ("+x", BLUE), ("+6x³", VIOLET), ("−2", OK)]; w = 52; ry = y + 36
    for i, (s, c) in enumerate(top): x = M + 13 + i * 60; wagon(cx, x, ry, w, s, c); i and seg(cx, [(x - 8, ry + 28), (x, ry + 28)], INK, 2.4)
    seg(cx, [(M + 6, ry + 46), (M + CW - 6, ry + 46)], MUTED, 2); by = y + 146; B = [(M + 40, 92, "4x³", VIOLET, "−2 + 6", (1, 4)), (M + 150, 80, "+5x", BLUE, "4 + 1", (0, 3)), (M + 248, 80, "+3", OK, "5 − 2", (2, 5))]
    for k, (x, ww, s, c, how, fr) in enumerate(B):
        for i in fr: a = M + 13 + i * 60 + w / 2; arrow(cx, a, ry + 50, x + ww / 2 + (a - x - ww / 2) * .12, by - (3 if k else 3), c, 1.5, ([5, 3], None, [2, 2])[k], 6)
        wagon(cx, x, by, ww, s, c, loco=False); k and seg(cx, [(B[k - 1][0] + B[k - 1][1], by + 28), (x, by + 28)], INK, 2.4); T(cx, how, x + ww / 2, by + 62, 10.5, c, "c")
    seg(cx, [(M + 6, by + 46), (M + CW - 6, by + 46)], MUTED, 2); T(cx, "4x³ + 5x + 3 е нормален вид: няма подобни", M + CW / 2, y + H - 4, 10.5, OK, "c"); y += H + 10
    H = 104; box(cx, M, y, CW, H, VIOLET, .05, lw=1.4); T(cx, "Степен: най-високата от всички членове", M + 10, y + 18, 12, VIOLET)
    for i, (s, d, c) in enumerate((("4x³", 3, VIOLET), ("5x", 1, BLUE), ("3", 0, OK))):
        x = M + 26 + i * 62; hh = 6 + d * 12; cx.new_path(); cx.rectangle(x, y + 82 - hh, 40, hh); fill(cx, mix(c, WHITE, .6), 1, INK, 1); T(cx, str(d), x + 20, y + 78 - hh, 12, c, "c"); T(cx, s, x + 20, y + 97, 12.5, INK, "c")
    T(cx, "4x³ + 5x + 3", M + 290, y + 48, 16, INK, "c"); T(cx, "е от 3-та степен", M + 290, y + 68, 12.5, VIOLET, "c"); T(cx, "a²b: степен 2 + 1 = 3", M + 290, y + 88, 10, MUTED, "c"); y += H + 10
    w = (CW - 10) / 2; box(cx, M, y, w, 46, BLUE, .05); T(cx, "2 члена: двучлен", M + w / 2, y + 18, 11, BLUE, "c"); T(cx, "x² − 9", M + w / 2, y + 37, 14, INK, "c"); box(cx, M + w + 10, y, w, 46, BLUE, .05); T(cx, "3 члена: тричлен", M + w * 1.5 + 10, y + 18, 11, BLUE, "c"); T(cx, "4x³ + 5x + 3", M + w * 1.5 + 10, y + 37, 14, INK, "c"); y += 56
    H = 62; box(cx, M, y, CW, H, OK, .05, lw=1.4); T(cx, "Решена задача", M + 10, y + 16, 11.5, OK); T(cx, "a²b − 3ab + 2a²b + 4 + 3ab = 3a²b + 4", M + CW / 2, y + 37, 14.5, INK, "c"); T(cx, "−3ab и 3ab се унищожават. Двучлен от 3-та степен.", M + CW / 2, y + 54, 10, MUTED, "c"); return y + H
run("7-math-klett-16-mnogochlen", draw)
