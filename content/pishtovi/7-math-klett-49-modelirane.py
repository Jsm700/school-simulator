# Пищов: Моделиране — пътека от четири стъпки, вървяна с една и съща задача (Тошко и Митко)
from common import *
from fractions import Fraction as Fr
x_ = Fr(75, 2); assert Fr(2, 5) * x_ + 6 == Fr(2, 3) * (x_ - 6) == 21
films("7-bel-uslovno", "7-istoria-nezavisimost"); import art, tarnovo as N
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Моделиране с линейни уравнения", "Превеждаме задачата от думи на език от числа.") + 2; H = 118; box(cx, M, y, CW, H, INK, .02); cx.save(); cx.rectangle(M + 2, y + 2, CW - 4, H - 4); cx.clip(); film(cx, M + 48, y + 120, .36, lambda c: art.person(c, 0, 0, 1, 1, art.FRIEND, "smile", legs=False)); film(cx, M + CW - 48, y + 120, .36, lambda c: art.person(c, 0, 0, 1, 1, art.BOY, "smile", legs=False)); cx.restore(); T(cx, "Тошко", M + 48, y + 18, 11, INK, "c"); T(cx, "Митко", M + CW - 48, y + 18, 11, INK, "c")
    film(cx, M + 104, y + 104, .52, lambda c: N.coins(c, 2, 1)); film(cx, M + CW - 108, y + 104, .52, lambda c: N.coins(c, 5, 1)); arrow(cx, M + CW - 134, y + 88, M + 132, y + 88, ACCENT, 3, None, 10); T(cx, "дава 6 €", M + CW / 2, y + 80, 11.5, ACCENT, "c"); para(cx, "Тошко има 2/5 от парите на Митко.", M + 92, y + 18, CW - 184, 9.8, INK, align="c"); para(cx, "След като Митко му даде 6 €, Тошко има 2/3 от парите на Митко.", M + 92, y + 43, CW - 184, 9.8, INK, align="c"); T(cx, "Колко имат?", M + CW / 2, y + 110, 11, VIOLET, "c"); y += H + 10
    S = [(BLUE, "Избери x и ограничението", 58), (VIOLET, "Изрази останалото, състави уравнение", 121), (ACCENT, "Реши", 82), (OK, "Провери и отговори", 68)]
    for i, (c, t, h) in enumerate(S):
        i < 3 and seg(cx, [(M + 15, y + 15), (M + 15, y + h + 22)], (.75, .77, .82), 4); dot(cx, M + 15, y + 15, 14, INK); dot(cx, M + 15, y + 15, 12.7, c); T(cx, str(i + 1), M + 15, y + 20.5, 15, WHITE, "c"); x = M + 38; w = CW - 38; box(cx, x, y, w, h, c, .05, lw=1.3); T(cx, t, x + 10, y + 17, 11.5, c)
        if i == 0: T(cx, "x = парите на Митко", x + 10, y + 36, 11.5); T(cx, "x > 6", x + 170, y + 36, 14, c); T(cx, "иначе няма как да даде 6 €", x + 10, y + 52, 9.5, MUTED)
        if i == 1:
            X = (x + 10, x + 76, x + 178); [cx.new_path() or cx.rectangle(X[k], y + 26, (66, 102, 146)[k], 18) or fill(cx, mix(c, WHITE, .8), 1, INK, .8) for k in range(3)]; T(cx, "в началото", X[1] + 51, y + 39, 9.8, INK, "c"); T(cx, "след това", X[2] + 73, y + 39, 9.8, INK, "c")
            for r, (n, a, b) in enumerate((("Митко", "x", "x − 6"), ("Тошко", "{2|5}x", "{2|5}x + 6"))): yy = y + 44 + r * (20 + 6 * r); hh = 20 if r == 0 else 27; yy = y + 44 + r * 20; [(cx.new_path(), cx.rectangle(X[k], yy, (66, 102, 146)[k], hh), fill(cx, WHITE, 1, INK, .8)) for k in range(3)]; T(cx, n, X[0] + 33, yy + hh / 2 + 4, 10.4, INK, "c"); ml(cx, a, X[1] + 51, yy + hh / 2 + 4, 11.5, INK, "c"); ml(cx, b, X[2] + 73, yy + hh / 2 + 4, 11.5, INK, "c")
            ml(cx, "{2|5}x + 6 = {2|3}(x − 6)", x + w / 2, y + 111, 15, c, "c")
        if i == 2: T(cx, "умножаваме по 15:", x + 10, y + 37, 9.8, MUTED); T(cx, "6x + 90 = 10(x − 6)", x + 112, y + 37, 12.5); T(cx, "6x + 90 = 10x − 60", x + 112, y + 55, 12.5); T(cx, "4x = 150", x + 112, y + 73, 12.5); arrow(cx, x + 176, y + 69, x + 200, y + 69, INK, 1.6); T(cx, "x = 37,5", x + 208, y + 74, 16, c); y += -4 if False else 0
        if i == 3: T(cx, "37,5 > 6, става.", x + 10, y + 36, 11); T(cx, "Митко: 37,50 €", x + 128, y + 36, 12.5, c); ml(cx, "Тошко: {2|5} · 37,5 = 15 €", x + 128, y + 58, 12.5, c); T(cx, "виж какво питат!", x + 10, y + 56, 10, BAD)
        y += h + 7
    return y - 7
run("7-math-klett-49-modelirane", draw)
