# Пищов: Възраждането — зимата се стопява в пролет: патриархалният човек пред своята къща и възрожденецът на път
from lit import *
def draw(cx):
    y = title(cx, "БЕЛ, ЛИТЕРАТУРА", "Възраждането: народът се събужда", "От началото на XVIII век до Освобождението. Като пролет след зима.") + 3; H = 168; m = M + CW / 2
    with scene(cx, y, H, (.66, .74, .86), (.90, .94, .98)):
        grad(cx, m, y, CW / 2, H, (.55, .80, .98), (1, .95, .80)); dot(cx, m + 146, y + 34, 15, ENERGY); hill(cx, [(M, y + 96), (M + 60, y + 82), (m, y + 100)], SNOW, y + H); hill(cx, [(m, y + 100), (m + 80, y + 82), (M + CW, y + 98)], (.56, .78, .40), y + H); house(cx, M + 124, y + 122, 1.3, True, snow=True); flakes(cx, M, y, CW / 2, 120, 46); person(cx, M + 52, y + 122, .33, OLD, "neutral")
        cx.new_path(); cx.move_to(m + 60, y + H); cx.curve_to(m + 90, y + 130, m + 40, y + 116, m + 92, y + 90); cx.line_to(m + 98, y + 90); cx.curve_to(m + 60, y + 118, m + 130, y + 130, m + 112, y + H); cx.close_path(); fill(cx, (.90, .80, .60)); person(cx, m + 84, y + 122, .33, TEACH, "smile", arms={"r": dict(hand=(46, -70))}); film(cx, m + 104, y + 98, .16, lambda c: art.book(c, 0, 0, 120, 1))
        seg(cx, [(m + 150, y + 132), (m + 150, y + 92)], WOOD, 4); [dot(cx, m + 150 + a, y + 82 + b, 12, (.98, .74, .82)) for a, b in ((-12, 4), (12, 4), (0, -8), (0, 8))]; [seg(cx, [(m + 20 + i * 11, y + 158), (m + 20 + i * 11, y + 148)], OK, 1.6) or dot(cx, m + 20 + i * 11, y + 146, 2.8, (BAD, ENERGY, VIOLET)[i % 3]) for i in range(3)]; tag(cx, "сън", M + 24, y + 20, 11.5); tag(cx, "пробуждане", m + 46, y + 20, 11.5, OK)
    seg(cx, [(m, y), (m, y + H)], INK, 1.3); y += H + 8; w = (CW - 8) / 2; h = 96
    for i, (n, c, L) in enumerate((("Патриархалният човек", MUTED, ("живее уседнало", "домът му: семейството и родът", "пази живота и традициите си")), ("Възрожденецът", OK, ("пътува, учи", "домът му: цялото отечество", "посвещава се на обща кауза")))): x = M + i * (w + 8); box(cx, x, y, w, h, c, .07, lw=1.5); T(cx, n, x + 10, y + 18, 12, c if i else INK); [(dot(cx, x + 14, y + 35 + k * 19, 2.4, c), T(cx, s, x + 22, y + 39 + k * 19, 9.8)) for k, s in enumerate(L)]
    y += h + 8; H = 122; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Петте ценности на нацията", M + 10, y + 18, 12, VIOLET)
    for i, (n, c, k) in enumerate((("родна земя", OK, 0), ("език", BLUE, 1), ("история", ACCENT, 2), ("вяра", ENERGY, 3), ("идеал", BAD, 4))):
        X = M + 42 + i * 73; Y = y + 60; dot(cx, X, Y, 25, INK); dot(cx, X, Y, 23.6, mix(c, WHITE, .72))
        if k == 0: peaks(cx, [(X - 17, Y + 9), (X - 6, Y - 9), (X + 2, Y + 2), (X + 8, Y - 5), (X + 17, Y + 9)], OK, Y + 10)
        if k == 1: T(cx, "Аз", X, Y + 7, 19, INK, "c")
        if k == 2: film(cx, X, Y - 2, .20, lambda c_: art.book(c_, 0, 0, 170, 1))
        if k == 3: seg(cx, [(X, Y - 14), (X, Y + 14)], INK, 4); seg(cx, [(X - 9, Y - 5), (X + 9, Y - 5)], INK, 4)
        if k == 4: flagp(cx, X - 11, Y + 15, 28, "bg", .62)
        T(cx, n, X, y + 101, 10.8, INK, "c")
    T(cx, "идеалът: свободна държава", M + CW - 12, y + 116, 9.2, BAD, "r"); T(cx, "„История славянобългарска“", M + 92, y + 116, 9.2, ACCENT); y += H + 8
    H = 84; box(cx, M, y, CW, H, BLUE, .04, lw=1.4); T(cx, "Знанието е сила", M + 10, y + 18, 12, BLUE)
    for i, (a, b, c) in enumerate((("„Рибният буквар“", "Петър Берон", ""), ("≈ 1500", "училища", ""), ("над 1000", "творби", ""), ("читалища", "Лом, Свищов…", ""))): X = M + 54 + i * 90; T(cx, a, X, y + 44, 10.4 if i in (0, 3) else 15, BLUE, "c"); T(cx, b, X, y + 60, 9, INK, "c")
    T(cx, "Априловската гимназия в Габрово, първите вестници", M + CW / 2, y + 77, 9.4, MUTED, "c"); return y + H
run("7-bel-lit-vazrazhdane", draw)
