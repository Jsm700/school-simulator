# Пищов: Съединението — картата „две стават едно“, войната на картата, линия от петте дати
from common import *
S = film_of("7-istoria-saedinenie"); import plovdiv as pv
R = (.80, .16, .14)
def draw(cx):
    y = title(cx, "ИСТОРИЯ", "Съединението, 1885 г.") + 3; X0, Y0, XW, YH = 110, 222, 730, 330; s = CW / XW; H = YH * s
    cx.save(); cx.new_path(); rrect(cx, M, y, CW, H, 8); cx.clip(); cx.translate(M, y); cx.scale(s, s); cx.translate(-X0, -Y0); S.base_map(cx); S.region(cx, "OTTREST", S.OTT, 1); S.region(cx, "PRINC", S.FREE, 1); S.region(cx, "RUM2", S.HALF, 1); S.region(cx, "KARD", (.95, .75, .72), 1); S.hatch(cx, "KARD", BAD, 1); cx.restore(); cx.new_path()
    import bgmap as G
    def P(lo, la): a, b = G.P(lo, la); return M + (a - X0) * s, y + (b - Y0) * s
    def lab(lo, la, t, sz=10, c=INK): a, b = P(lo, la); w = text_w(cx, t, sz); cx.new_path(); rrect(cx, a - w / 2 - 3, b - sz * .85, w + 6, sz * 1.2, 3); fill(cx, WHITE, .88); T(cx, t, a, b, sz, c, "c")
    a, b = P(24.75, 42.15); dot(cx, a, b, 4.6, WHITE); dot(cx, a, b, 3.5, R); lab(24.75, 41.93, "Пловдив", 11, R); lab(25.3, 43.35, "Княжество България", 11.5); lab(26.2, 42.45, "Източна Румелия", 11); lab(22.9, 41.55, "Османска империя", 9.6, MUTED); lab(21.4, 43.6, "Сърбия", 9.6, MUTED); lab(25.75, 41.5, "Кърджалийско", 9, BAD); lab(23.1, 43.0, "Сливница", 9.8, BAD); a, b = P(23.0, 42.85); pv.star(cx, a, b, 6, BAD, 1); cx.new_path()
    p, q = P(26.9, 42.72), P(26.9, 43.05); arrow(cx, *p, *q, R, 4, None, 11); p, q = P(21.7, 43.35), P(22.55, 43.12); arrow(cx, *p, *q, BAD, 2.6, [5, 3], 8); cx.new_path(); rrect(cx, M, y, CW, H, 8); cx.set_source_rgb(*INK); cx.set_line_width(1.1); cx.stroke(); y += H + 7
    # две стават едно
    h = 58; box(cx, M, y, CW, h, OK, .08, lw=1.5); T(cx, "63 752", M + 72, y + 27, 17, INK, "c"); T(cx, "кв. км преди", M + 72, y + 43, 9.6, INK, "c"); arrow(cx, M + 126, y + 27, M + 166, y + 27, OK, 3, None, 10); T(cx, "95 223", M + 226, y + 29, 22, OK, "c"); T(cx, "кв. км след Съединението", M + 226, y + 45, 9.6, INK, "c"); pv.flagpole(cx, M + 316, y + 10, y + 50, 1) if False else seg(cx, [(M + 310, y + 8), (M + 310, y + 52)], (.5, .35, .2), 2.4); pv.flag(cx, M + 311, y + 9, 46, 28, "bg", 1, 0); cx.new_path(); y += h + 7
    # дати
    D = [("февруари", "1885", "Захари Стоянов създава БТЦРК в Пловдив", ACCENT), ("6 септември", "1885", "войската обсажда конака: Съединение!", R), ("8 септември", "1885", "княз Александър I го признава с манифест", BLUE), ("2 ноември", "1885", "сръбският крал Милан обявява война", BAD), ("5–7 ноември", "1885", "победа при Сливница, после Пирот", OK), ("19 февруари", "1886", "мир в Букурещ", MUTED), ("24 март", "1886", "Топхански акт: Великите сили признават", VIOLET)]
    h = 20 + 16.4 * len(D); box(cx, M, y, CW, h, INK, .02); lx = M + 116; seg(cx, [(lx, y + 15), (lx, y + h - 14)], (.65, .68, .74), 1.6)
    for i, (d, yr, t, c) in enumerate(D): yy = y + 21 + i * 16.6; T(cx, d, lx - 41, yy, 9.6, INK, "r"); T(cx, yr, lx - 10, yy, 10.6, c, "r"); dot(cx, lx, yy - 3.5, 5, INK); dot(cx, lx, yy - 3.5, 3.9, c); T(cx, t, lx + 12, yy, 9.9)
    y += h + 7; h = 108; w = 214; box(cx, M, y, w, h, BLUE, .06, lw=1.4); T(cx, "Великите сили: против", M + 10, y + 17, 11.2, BLUE); T(cx, "нарушен е Берлинският договор", M + 10, y + 31, 9.2, MUTED)
    for i, (a, b) in enumerate((("Русия", "изтегля офицерите си:"), ("", "„да, но без Батенберг“"), ("Великобритания", "първо против,"), ("", "после подкрепя"), ("Сърбия, Гърция", "искат компенсации"))): T(cx, a, M + 10, y + 47 + i * 12.8, 9.4, INK); T(cx, b, M + (48 if i < 2 else 92), y + 47 + i * 12.8, 9.2, MUTED if 0 else INK)
    x = M + w + 8; w2 = CW - w - 8; box(cx, x, y, w2, h, OK, .07, lw=1.4); T(cx, "Войната на капитаните", x + w2 / 2, y + 17, 10.6, OK, "c"); T(cx, "срещу генералите", x + w2 / 2, y + 30, 10.6, OK, "c"); cx.save(); cx.rectangle(x + 4, y + 32, w2 - 8, 62); cx.clip(); film(cx, x + 46, y + 96, .27, lambda c: pv.soldier(c, 0, 0, 1, 1)); film(cx, x + 108, y + 96, .27, lambda c: pv.chetnik(c, 0, 0, 1, 1)); cx.restore(); T(cx, "капитан", x + 46, y + 105, 9.2, INK, "c"); T(cx, "доброволец", x + 108, y + 105, 9.2, INK, "c"); y += h + 13
    T(cx, "Цената: Кърджалийско и селата по Въча остават на империята.", M, y, 9.9, BAD); return y + 3
run("7-istoria-saedinenieto", draw)
