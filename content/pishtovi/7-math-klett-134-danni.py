# Пищов: Данни — един клас, три изгледа: таблица, стълбове, кръг
from geo import *
D = (("пеша", 10, BLUE, True), ("автобус", 8, ACCENT, False), ("кола", 7, OK, None)); assert sum(d[1] for d in D) == 25 and 40 + 32 + 28 == 100 and abs(144 + 115.2 + 100.8 - 360) < 1e-9
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Организиране и представяне на данни", "Един клас от 25 ученици: как идват на училище.", 16) + 4; H = 122; box(cx, M, y, CW, H, INK, .02); X = (M + 12, M + 124, M + 184, M + 266); hd = ("начин", "брой", "процент", "ъгъл"); [T(cx, s, X[i] + (0 if i == 0 else 22), y + 20, 10.6, MUTED, "l" if i == 0 else "c") for i, s in enumerate(hd)]; seg(cx, [(M + 8, y + 27), (M + CW - 8, y + 27)], INK, 1.2)
    for i, (n, k, c, h) in enumerate(D): q = y + 46 + i * 21; area(cx, (X[0], q - 11, 14, 14), c, h, .7, 1); T(cx, n, X[0] + 22, q, 12.5); T(cx, str(k), X[1] + 22, q, 13, INK, "c"); T(cx, f"{k * 4}%", X[2] + 22, q, 13, c, "c"); T(cx, f"{k * 14.4:g}°".replace(".", ","), X[3] + 22, q, 13, INK, "c")
    seg(cx, [(M + 8, y + 95), (M + CW - 8, y + 95)], INK, 1); T(cx, "общо", X[0] + 22, y + 112, 12.5); [T(cx, s, X[i + 1] + 22, y + 112, 13, INK, "c") for i, s in enumerate(("25", "100%", "360°"))]; y += H + 10; w = (CW - 10) / 2; H = 192
    box(cx, M, y, w, H, BLUE, .03, lw=1.4); T(cx, "Правоъгълна (стълбове)", M + w / 2, y + 19, 11.2, BLUE, "c"); g = y + 148; [(seg(cx, [(M + 28, g - k * 10.4), (M + w - 8, g - k * 10.4)], LINE, .8), T(cx, str(k), M + 23, g - k * 10.4 + 3.5, 9, MUTED, "r")) for k in range(0, 11, 2)]
    for i, (n, k, c, h) in enumerate(D): x = M + 38 + i * 48; area(cx, (x, g - k * 10.4, 34, k * 10.4), c, h, .65); T(cx, n, x + 17, g + 14, 9.6, INK, "c"); lab(cx, str(k), x + 17, g - k * 10.4 + 13, 11.5)
    seg(cx, [(M + 28, y + 34), (M + 28, g), (M + w - 6, g)], INK, 1.6); T(cx, "чети височината на стълба", M + w / 2, y + 183, 8.8, MUTED, "c")
    x = M + w + 10; box(cx, x, y, w, H, OK, .03, lw=1.4); T(cx, "Кръгова", x + w / 2, y + 19, 11.2, OK, "c"); O = (x + w / 2, y + 97); a = 90
    for n, k, c, h in D: s = k * 14.4; area(cx, [O] + [pol(O, a - s * i / 40, 62) for i in range(41)], c, h, .65); lab(cx, f"{k * 4}%", *pol(O, a - s / 2, 38), 12); a -= s
    T(cx, "целият кръг е 360°, 1% е 3,6°", x + w / 2, y + 183, 8.8, MUTED, "c"); y += H + 10
    H = 122; head_box(cx, y, H, "Двете сметки", VIOLET); ml(cx, "процент = {брой|общ брой} · 100", M + 12, y + 45, 13); ml(cx, "{8|25} · 100 = 32%", M + CW - 12, y + 45, 13, ACCENT, "r"); T(cx, "ъгъл = процент · 3,6°", M + 12, y + 74, 13); T(cx, "32 · 3,6° = 115,2°", M + CW - 12, y + 74, 13, ACCENT, "r"); T(cx, "Обратно: 28% от 25 ученици са 25 · 28 : 100 = 7 души.", M + 12, y + 104, 11, OK); return y + H
run("7-math-klett-134-danni", draw)
