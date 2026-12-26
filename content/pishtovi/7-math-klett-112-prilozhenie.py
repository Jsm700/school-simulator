# Пищов: Приложение на неравенствата — портфейлът: 50 евро, раница и тетрадки; колоездачът с обратния път
from geo import *
films("7-bel-uslovno", "7-istoria-nezavisimost"); import art
assert max(n for n in range(50) if 14 + 3 * n <= 50) == 12; assert 36 / 18 + 36 / 12 == 5
def bike(cx, x, y, c, f=1):
    for d in (-13, 13): cx.new_path(); cx.arc(x + d, y - 8, 8, 0, TAU); cx.set_source_rgb(*INK); cx.set_line_width(1.8); cx.stroke()
    p = lambda a, b: (x + f * a, y - b); seg(cx, [p(-13, 8), p(-2, 8), p(8, 20), p(-6, 20), p(-13, 8)], c, 2.2); seg(cx, [p(-6, 20), p(-2, 8)], c, 2.2); seg(cx, [p(13, 8), p(7, 24), p(12, 25)], c, 2.2); seg(cx, [p(-7, 23), p(-3, 35), p(8, 25)], INK, 2.4); seg(cx, [p(-7, 23), p(1, 17), p(-2, 6)], INK, 2.4); dot(cx, *p(0, 41), 5, INK)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Приложение на неравенствата", "„Поне“ и „най-много“ в задачата? Значи неравенство.") + 4; w = (CW - 10) / 2; H = 60
    for i, (a, b, s, c) in enumerate((("поне", "не по-малко от", "≥", OK), ("най-много", "не повече от", "≤", ACCENT))): x = M + i * (w + 10); box(cx, x, y, w, H, c, .07, lw=1.5); T(cx, a, x + 12, y + 27, 15, c); T(cx, b, x + 12, y + 46, 11, INK); T(cx, s, x + w - 30, y + 42, 30, c, "c")
    y += H + 9; H = 192; head_box(cx, y, H, "Имаш 50 €. Раница за 14 € и тетрадки по 3 €.", BLUE, z=12); film(cx, M + 40, y + 126, .33, lambda c: art.person(c, 0, 0, 1, 1, art.BOY, "smile")); T(cx, "Колко най-много", M + 78, y + 40, 11.4); T(cx, "тетрадки може да купиш?", M + 78, y + 55, 11.4); bx = M + 78; bw = CW - 90; u = bw / 50; area(cx, (bx, y + 66, 14 * u, 24), ACCENT, True); [area(cx, (bx + (14 + 3 * k) * u, y + 66, 3 * u, 24), BLUE, None, .75, 1) for k in range(12)]; lab(cx, "14 €", bx + 7 * u, y + 78, 10.5); lab(cx, "12 по 3 €", bx + 32 * u, y + 78, 10.5); T(cx, "50 €", bx + bw, y + 103, 10.5, INK, "r"); T(cx, "0", bx, y + 103, 10.5, INK)
    for i, (n, s, c) in enumerate((("x е броят тетрадки", "14 + 3x ≤ 50", INK), ("прехвърлям 14", "3x ≤ 36", INK), ("x е естествено число", "x ≤ 12, най-много 12", OK))): T(cx, n, M + 78, y + 124 + i * 24, 9.6, MUTED); T(cx, s, M + 196, y + 124 + i * 24, 14, c)
    y += H + 9; H = 180; head_box(cx, y, H, "Отиваш с 18 km/h, връщаш се с 12 km/h, най-много 5 часа", VIOLET, z=10.6); g = y + 76; seg(cx, [(M + 20, g), (M + CW - 20, g)], INK, 2); bike(cx, M + 110, g, BLUE); bike(cx, M + 270, g, ACCENT, -1); arrow(cx, M + 136, g - 22, M + 164, g - 22, BLUE, 2); arrow(cx, M + 244, g - 22, M + 216, g - 22, ACCENT, 2); T(cx, "18 km/h", M + 40, g - 18, 10.4, BLUE, "c"); T(cx, "12 km/h", M + 334, g - 18, 10.4, ACCENT, "c"); T(cx, "x km", M + CW / 2, g + 14, 12, INK, "c"); T(cx, "време = път : скорост", M + 14, y + 108, 10.4, MUTED)
    ml(cx, "{x|18} + {x|12} ≤ 5", M + 14, y + 134, 16); T(cx, "· 36", M + 122, y + 134, 13, BAD); T(cx, "2x + 3x ≤ 180", M + 172, y + 134, 14.5); T(cx, "x ≤ 36 km", M + 284, y + 134, 15.5, OK); T(cx, "проверка: 36 : 18 + 36 : 12 = 2 + 3 = 5 часа", M + CW / 2, y + 166, 10.4, INK, "c"); y += H + 12
    T(cx, "Накрая: дължина и време са над 0, а броят е цяло число.", M, y, 10.2, BAD); return y + 3
run("7-math-klett-112-prilozhenie", draw)
