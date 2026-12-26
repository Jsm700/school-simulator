# Пищов: Преизказни форми — видях (око) или чух (ухо); таблицата „две времена, една форма“
from common import *
films("7-bel-uslovno"); import art
def draw(cx):
    y = title(cx, "БЕЛ, ЕЗИК", "Преизказни глаголни форми", "Разказваш по чужди думи, не си бил свидетел.") + 2; H = 118; w = (CW - 8) / 2
    for i, (t, c, s, k) in enumerate((("ВИДЯХ", BLUE, "Някой свири.", "изявително"), ("ЧУХ ОТ ДРУГ", VIOLET, "Някой свирел.", "преизказно"))):
        x = M + i * (w + 8); box(cx, x, y, w, H, c, .07, lw=1.6); T(cx, t, x + w / 2, y + 20, 14, c, "c"); X, Y = x + 46, y + 66
        if i == 0: cx.save(); cx.translate(X, Y); cx.new_path(); cx.move_to(-34, 0); cx.curve_to(-16, -26, 16, -26, 34, 0); cx.curve_to(16, 26, -16, 26, -34, 0); cx.close_path(); cx.restore(); fill(cx, WHITE, 1, INK, 2.2); dot(cx, X, Y, 14, INK); dot(cx, X, Y, 12.6, BLUE); dot(cx, X, Y, 6, INK); dot(cx, X - 4, Y - 4, 2.6, WHITE)
        else:
            cx.save(); cx.translate(X - 4, Y); cx.new_path(); cx.move_to(-8, 30); cx.curve_to(-4, 18, -20, 6, -20, -10); cx.curve_to(-20, -36, 20, -38, 20, -8); cx.curve_to(20, 6, 8, 8, 6, 22); cx.curve_to(4, 34, -6, 36, -8, 30); cx.close_path(); cx.restore(); fill(cx, (.98, .84, .70), 1, INK, 2); cx.new_path(); cx.arc(X - 4, Y - 10, 10, math.pi * .9, TAU * 1.02); cx.set_source_rgb(*INK); cx.set_line_width(2); cx.stroke(); [(cx.new_path(), cx.arc(X + 12, Y - 6, 12 + 7 * q, -.6, .6), cx.set_source_rgb(*VIOLET), cx.set_line_width(2), cx.stroke()) for q in range(3)]
        T(cx, s.split()[0], x + 132, y + 58, 13, INK, "c"); T(cx, s.split()[1], x + 132, y + 78, 17, c, "c"); T(cx, k, x + w / 2, y + H - 12, 10.4, MUTED, "c")
    y += H + 8; R = [("сегашно,", "мин. несвършено", "търсел съм", "търсел", BLUE), ("минало", "свършено", "търсил съм", "търсил", OK), ("мин. неопределено,", "мин. предварително", "бил съм търсил", "бил търсил", ACCENT), ("бъдеще, бъдеще", "в миналото", "щял съм да търся", "щял да търси", VIOLET)]
    H = 28 + 32 * 4 + 4; box(cx, M, y, CW, H, INK, .02); T(cx, "Време", M + 14, y + 20, 10.8, MUTED); T(cx, "аз", M + 182, y + 20, 10.8, MUTED); T(cx, "той, тя", M + 288, y + 20, 10.8, MUTED)
    for i, (a, b, c, d, col) in enumerate(R): yy = y + 27 + i * 32; cx.new_path(); rrect(cx, M + 8, yy, CW - 16, 29, 6); fill(cx, mix(col, WHITE, .88)); T(cx, a, M + 14, yy + 12, 9.8); T(cx, b, M + 14, yy + 24, 9.8); arrow(cx, M + 130, yy + 15, M + 168, yy + 15, col, 1.8, None, 7); T(cx, c, M + 182, yy + 19, 11.6); T(cx, d, M + 288, yy + 19, 11.6, col)
    y += H + 8; h = 70; box(cx, M, y, w, h, BAD, .06, lw=1.4); T(cx, "Внимавай!", M + 10, y + 17, 11, BAD); T(cx, "„Свири“ става „свирел“,", M + 10, y + 36, 10.8); T(cx, "а не", M + 10, y + 52, 10.8); q = M + 36; ww = T(cx, "„свирил“.", q, y + 52, 10.8, BAD); seg(cx, [(q, y + 48.5), (q + ww, y + 48.5)], BAD, 1.3)
    x = M + w + 8; box(cx, x, y, w, h, OK, .06, lw=1.4); T(cx, "3 лице: без „е“ и „са“", x + 10, y + 17, 11, OK); T(cx, "той търсел", x + 10, y + 38, 13); T(cx, "те търсели", x + 100, y + 38, 13); ww = T(cx, "търсел е", x + 10, y + 60, 12, BAD); seg(cx, [(x + 10, y + 56), (x + 10 + ww, y + 56)], BAD, 1.3); T(cx, "„съм“ се изпуска", x + 74, y + 60, 9.8, MUTED); y += h + 8
    h = 102; box(cx, M, y, CW, h, INK, .02); T(cx, "Къде ги срещаме", M + 10, y + 17, 11.5)
    for i, (a, b, c) in enumerate((("приказки", "„Живели едно", "време…“"), ("новини, история", "не поемаш", "отговорност"), ("изненада", "„Я, имало", "рожденик!“"), ("с „бил“: недоверие", "„нямала била", "време“"))):
        X = M + CW * (i + .5) / 4; Y = y + 40
        if i == 0: film(cx, X, Y, .20, lambda q: art.book(q, 0, 0, 150, 1))
        if i == 1: cx.new_path(); cx.rectangle(X - 15, Y - 12, 30, 24); fill(cx, WHITE, 1, INK, 1.2); T(cx, "НОВИНИ", X, Y - 5, 6, INK, "c") if False else seg(cx, [(X - 11, Y - 7), (X + 11, Y - 7)], INK, 2.6); [seg(cx, [(X - 11, Y - 1 + k * 4), (X + 11, Y - 1 + k * 4)], MUTED, .9) for k in range(3)]
        if i == 2: cx.new_path(); rrect(cx, X - 16, Y - 2, 32, 14, 3); fill(cx, (.98, .72, .80), 1, INK, 1.2); [seg(cx, [(X + d, Y - 2), (X + d, Y - 9)], BLUE, 2) or dot(cx, X + d, Y - 11, 2, (1, .6, .1)) for d in (-8, 0, 8)]
        if i == 3: dot(cx, X, Y, 13, INK); dot(cx, X, Y, 11.8, (1, .88, .45)); dot(cx, X - 4, Y - 2, 1.6); dot(cx, X + 4, Y - 2, 1.6); seg(cx, [(X - 7, Y - 6), (X - 2, Y - 5)], INK, 1.4); seg(cx, [(X + 2, Y - 8), (X + 7, Y - 8)], INK, 1.4); seg(cx, [(X - 4, Y + 6), (X + 4, Y + 4)], INK, 1.4)
        T(cx, a, X, y + 69, 9.4 if len(a) < 17 else 8.8, VIOLET, "c"); T(cx, b, X, y + 84, 9.4, INK, "c"); T(cx, c, X, y + 96, 9.4, INK, "c")
    return y + h
run("7-bel-ezik-preizkazni", draw)
