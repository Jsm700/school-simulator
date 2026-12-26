# Пищов: Източници на напрежение — генератор срещу батерия в разрез; как се свързват батериите
from phy import *
S = film_of("7-fizika-iztochnitsi")
def draw(cx):
    y = title(cx, "ФИЗИКА", "Източници на електрично напрежение") + 2; w = (CW - 8) / 2; H = 252
    box(cx, M, y, w, H, E_, .06, lw=1.4); T(cx, "Генератор", M + w / 2, y + 19, 13.5, E_, "c"); film(cx, M + 48, y + 84, .43, lambda c: S.turbine(c, 0, 0, 1, .4, 1)); film(cx, M + 132, y + 92, .37, lambda c: S.generator(c, 0, 0, 1, -.5, 1)); arrow(cx, M + 64, y + 88, M + 88, y + 88, INK, 1.8); lead(cx, "ротор", M + 118, y + 44, M + 128, y + 82, 10); T(cx, "върти се", M + 132, y + 148, 9.6, MUTED, "c")
    for i, s in enumerate(("вятър", "вода", "горива")): cx.new_path(); rrect(cx, M + 10 + i * 56, y + 188, 52, 17, 8); fill(cx, WHITE, 1, INK, .9); T(cx, s, M + 36 + i * 56, y + 200, 9.6, INK, "c")
    T(cx, "Въртене", M + 14, y + 229, 11.5); arrow(cx, M + 68, y + 225, M + 88, y + 225, INK, 1.8); T(cx, "електричество", M + 94, y + 229, 11, E_); T(cx, "така идва токът вкъщи", M + w / 2, y + 243, 9.2, MUTED, "c")
    x = M + w + 8; box(cx, x, y, w, H, ACCENT, .07, lw=1.4); T(cx, "Батерия", x + w / 2, y + 19, 13.5, ACCENT, "c"); film(cx, x + 52, y + 118, .58, lambda c: S.battery_cut(c, 0, 0, 200, 1, (0, 0, 0))); T(cx, "+", x + 52, y + 41, 15, P_, "c"); T(cx, "−", x + 52, y + 199, 16, E_, "c")
    lead(cx, "графитна", x + 98, y + 68, x + 52, y + 74, 10, P_); T(cx, "пръчка (+)", x + 98, y + 80, 10, P_); lead(cx, "цинков", x + 98, y + 142, x + 84, y + 150, 10, E_); T(cx, "цилиндър (−)", x + 98, y + 154, 10, E_); T(cx, "1,5 V", x + 104, y + 114, 18, INK); T(cx, "Химична", x + 14, y + 229, 11.5); arrow(cx, x + 71, y + 225, x + 89, y + 225, INK, 1.8); T(cx, "електрическа", x + 95, y + 229, 11, ACCENT); T(cx, "няма движещи се части", x + w / 2, y + 243, 9.2, MUTED, "c"); y += H + 8
    H = 156
    for i in (0, 1):
        x = M + i * (w + 8); box(cx, x, y, w, H, INK, .02); T(cx, "Последователно" if i == 0 else "Успоредно", x + w / 2, y + 17, 12, INK, "c")
        if i == 0:
            c = y + 56; wire(cx, [(x + 12, c), (x + w - 12, c)]); 
            for k in (0, 1): cx.new_path(); cx.rectangle(x + 24 + k * 74, c - 14, 64, 28); fill(cx, WHITE); batt(cx, x + 56 + k * 74, c, .36)
            T(cx, "1,5 V", x + 55, c + 27, 10.5, INK, "c"); T(cx, "1,5 V", x + 129, c + 27, 10.5, INK, "c"); T(cx, "+", x + 92, c + 27, 12, INK, "c"); T(cx, "= 3 V", x + w / 2, y + 112, 21, OK, "c"); T(cx, "„+“ на едната с „−“ на другата", x + w / 2, y + 131, 9.4, INK, "c"); T(cx, "напреженията се събират", x + w / 2, y + 145, 9.8, OK, "c")
        else:
            c = y + 42; wire(cx, [(x + 40, c), (x + 40, c + 36)]); wire(cx, [(x + w - 40, c), (x + w - 40, c + 36)]); wire(cx, [(x + 14, c + 18), (x + 40, c + 18)]); wire(cx, [(x + w - 14, c + 18), (x + w - 40, c + 18)])
            for k in (0, 1): wire(cx, [(x + 40, c + k * 36), (x + w - 40, c + k * 36)]); cx.new_path(); cx.rectangle(x + w / 2 - 34, c + k * 36 - 13, 68, 26); fill(cx, WHITE); batt(cx, x + w / 2, c + k * 36, .36)
            T(cx, "= 1,5 V", x + w / 2, y + 112, 21, OK, "c"); T(cx, "„+“ с „+“, „−“ с „−“, еднакви", x + w / 2, y + 131, 9.4, INK, "c"); T(cx, "колкото една, но работят по-дълго", x + w / 2, y + 145, 9.4, OK, "c")
    y += H + 8; h = 54; box(cx, M, y, CW, h, VIOLET, .06); film(cx, M + 32, y + 31, .30, lambda c: S.car_batt(c, 0, 0, 130, 1, 6, -1)) if False else (batt(cx, M + 40, y + 22, .32), [cx.new_path(), None][0]); bolt(cx, M + 40, y + 42, .9)
    T(cx, "Акумулаторна батерия", M + 86, y + 20, 11.5, VIOLET); T(cx, "зарежда се многократно: електрическа енергия", M + 86, y + 34, 9.6); T(cx, "в химична, после обратно", M + 86, y + 46, 9.6); return y + h
run("7-fizika-iztochnitsi-na-naprezhenie", draw)
