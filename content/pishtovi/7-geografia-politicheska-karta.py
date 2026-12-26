# Пищов: Политическа карта на Европа — монархиите (корона) и федерациите (щриховка) на самата карта
from maps import *
F = film_of("7-geografia-politicheska-karta")
def crown(cx, x, y, s=1): cx.new_path(); [cx.line_to(x + a * s, y + b * s) for a, b in ((-6, 4), (-7, -4), (-3, 0), (0, -6), (3, 0), (7, -4), (6, 4))]; cx.close_path(); cx.set_line_join(1); fill(cx, ENERGY, 1, INK, 1)
MP = {"United Kingdom": (-1.6, 52.6), "Spain": (-3.8, 40), "Sweden": (15, 61.5), "Norway": (9, 61), "Denmark": (9.3, 56), "Netherlands": (5.5, 52.4), "Belgium": (4.6, 50.7)}
def draw(cx):
    y = title(cx, "ГЕОГРАФИЯ", "Политическа карта на Европа") + 3; H = 292; m = Map(M, y, CW, H, 13, 52.4, 470)
    m.draw(cx, lambda n: F.base_col(n) if n in F.EUROPE else None); [m.hatch(cx, n, INK, 5) for n in F.FEDERAL]; [crown(cx, *m.P(*p)) for p in MP.values()]
    for lo, la, s in ((2.3, 46.6, "Франция"), (10.3, 51.1, "Германия"), (22.3, 39.3, "Гърция"), (25.3, 42.6, "България"), (38, 55, "Русия"), (12.4, 43.0, "Италия"), (19.4, 52.0, "Полша"), (31, 49.2, "Украйна"), (25, 45.9, "Румъния")): m.label(cx, lo, la, s, 8.5, OK if s == "България" else INK)
    m.frame(cx); cx.new_path(); rrect(cx, M + 6, y + 6, 104, 34, 5); fill(cx, WHITE, .92, INK, .8); crown(cx, M + 17, y + 17); T(cx, "монархия", M + 30, y + 19, 9.4); cx.save(); cx.new_path(); cx.rectangle(M + 10, y + 25, 14, 10); fill(cx, WHITE, 1, INK, .8); cx.rectangle(M + 10, y + 25, 14, 10); cx.clip(); hatch(cx, M + 10, y + 25, 14, 10, INK, 4); cx.restore(); T(cx, "федерация", M + 30, y + 34, 9.4); y += H + 7
    w = (CW - 8) / 2; h = 76
    for i, (t, a) in enumerate((("Кой е начело?", (("Монархия", "крал или кралица,", "по наследство"), ("Република", "избран държавен", "глава"))), ("Кой управлява областите?", (("Унитарна", "един център: Франция,", "Гърция"), ("Федеративна", "области със самоуправ-", "ление: Германия"))))):
        x = M + i * (w + 8); box(cx, x, y, w, h, (VIOLET, BLUE)[i], .05, lw=1.3); T(cx, t, x + w / 2, y + 14, 10.4, (VIOLET, BLUE)[i], "c")
        for k, (n, p, q) in enumerate(a):
            yy = y + 28 + k * 25; X = x + 16
            if i == 0 and k == 0: crown(cx, X, yy + 5, 1.15)
            elif i == 0: cx.new_path(); cx.rectangle(X - 8, yy + 2, 16, 11); fill(cx, WHITE, 1, INK, 1); cx.new_path(); cx.rectangle(X - 4, yy - 4, 8, 8); fill(cx, (1, .9, .6), 1, INK, 1); seg(cx, [(X - 4, yy + 4), (X + 4, yy + 4)], INK, 1.6)
            else: cx.new_path(); cx.rectangle(X - 9, yy - 3, 18, 16); fill(cx, WHITE, 1, INK, 1.1); (k and [seg(cx, p_, INK, .9) for p_ in ([(X, yy - 3), (X, yy + 13)], [(X - 9, yy + 5), (X + 9, yy + 5)])]); [dot(cx, X + a_, yy + b_, 1.8, BLUE) for a_, b_ in (((-4.5, 1), (4.5, 1), (-4.5, 9), (4.5, 9)) if k else ((0, 5),))]
            T(cx, n, x + 32, yy + 3, 10); T(cx, p + " " + q if i == 0 and k else p, x + 32 + text_w(cx, n, 10) + 5, yy + 3, 8.5, MUTED) if False else (T(cx, (p + " " + q).replace("- ", ""), x + 32, yy + 14, 8.5, MUTED) if text_w(cx, (p + " " + q).replace("- ", ""), 8.5) < w - 36 else (T(cx, "области със самоуправление", x + 32, yy + 14, 8.5, MUTED), T(cx, "Германия", x + w - 8, yy + 3, 8.5, MUTED, "r")))
    y += h + 7; h = 66; box(cx, M, y, CW, h, ACCENT, .05, lw=1.3); T(cx, "44", M + 12, y + 32, 27, ACCENT); T(cx, "независими", M + 52, y + 19, 9.8); T(cx, "държави днес", M + 52, y + 31, 9.8); T(cx, "Как се появяват:", M + 12, y + 53, 9.4, MUTED); x0, x1 = M + 150, M + CW - 14; seg(cx, [(x0, y + 24), (x1, y + 24)], INK, 1.4)
    for q, a, b, c in ((x0 + 46, "XIX в.", "разпада се", "Османската империя"), (x1 - 52, "началото на 90-те", "разпадат се", "СССР и Югославия")): dot(cx, q, y + 24, 4.5, ACCENT); T(cx, a, q, y + 15, 10, ACCENT, "c"); T(cx, b, q, y + 40, 9.2, INK, "c"); T(cx, c, q, y + 52, 9.2, INK, "c")
    y += h + 7; h = 52; box(cx, M, y, CW, h, OK, .05, lw=1.3); T(cx, "Заедно:", M + 10, y + 20, 10.5, OK)
    for i, (a, b) in enumerate((("ЕС", "обща политика, пазар"), ("НАТО", "обща сигурност"), ("Съвет на Европа", "сътрудничество"))): x = M + (112, 212, 312)[i]; T(cx, a, x, y + 23, 13 if i < 2 else 10.5, BLUE, "c"); T(cx, b, x, y + 39, 8.8, INK, "c")
    return y + h
run("7-geografia-politicheska-karta", draw)
