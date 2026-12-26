# Пищов: Посоки — карта на града с маршрут; топка и кутия за предлозите; въпрос и отговор
from eng import *
def draw(cx):
    y = ttl(cx, "You can't miss it", "Как стигаш от гарата до киното."); H = 188; hd(cx, y, H, None, (.60, .70, .56), .30); Y1, Y2, XA, XB = y + 62, y + 140, M + 122, M + 246
    for r in ((M + 1, Y1 - 11, CW - 2, 22), (M + 1, Y2 - 11, CW - 2, 22), (XA - 11, y + 1, 22, H - 2), (XB - 11, y + 1, 22, H - 2)): cx.rectangle(*r); fill(cx, (.86, .86, .88))
    [seg(cx, [(M + 4, q), (M + CW - 4, q)], WHITE, 1.6, [8, 7]) for q in (Y1, Y2)]; [seg(cx, [(q, y + 4), (q, y + H - 4)], WHITE, 1.6, [8, 7]) for q in (XA, XB)]
    for bx, by, bw, bh, c, n in ((M + 12, y + 12, 88, 32, ACCENT, "SCHOOL"), (M + 143, y + 12, 82, 32, BLUE, "BANK"), (M + 268, y + 12, 96, 32, RED, "CINEMA"), (M + 143, y + 80, 82, 42, OK, "PARK"), (M + 268, y + 80, 96, 42, VIOLET, "MUSEUM"), (M + 12, y + 80, 88, 42, GOLD, "SHOP"), (M + 12, y + 157, 88, 24, MUTED, "STATION")): area(cx, (bx, by, bw, bh), c, None, .25, 1.4); T(cx, n, bx + bw / 2, by + bh / 2 + 4, 11, WHITE if n != "SHOP" else INK, "c")
    seg(cx, [(M + 56, Y2 + 14), (M + 56, Y2), (XA, Y2), (XA, Y1), (M + 300, Y1)], RED, 4); arrow(cx, M + 296, Y1, M + 316, Y1 - 15, RED, 4, None, 11); [(dot(cx, a, b, 8.6, RED), T(cx, s, a, b + 3.8, 10.4, WHITE, "c")) for a, b, s in ((M + 78, Y2, "1"), (XA, Y2 - 34, "2"), (XB, Y1, "3"))]; y += H + 9
    H = 104; hd(cx, y, H, None, RED); say(cx, M + 12, y + 10, 158, ("Excuse me. Can you tell me", "*the way to* the cinema?"), BLUE, -1, 10); T(cx, "Извинете, как да стигна", M + 14, y + 74, 9.4, MUTED); T(cx, "до киното?", M + 14, y + 86, 9.4, MUTED); [(dot(cx, M + 192, y + 19 + i * 26, 8, RED), T(cx, str(i + 1), M + 192, y + 22.8 + i * 26, 10, WHITE, "c"), R(cx, e, M + 206, y + 20 + i * 26, 11, RED), T(cx, b, M + 206, y + 31 + i * 26, 9, MUTED)) for i, (e, b) in enumerate((("*Go straight on.*", "Върви направо."), ("*Turn left* at the traffic lights.", "Завий наляво на светофара."), ("*Turn right*. Go *past* the bank.", "Завий надясно. Мини банката.")))]; T(cx, "It's opposite the museum. (срещу)", M + 192, y + 97, 9.8, OK); y += H + 9
    H = 172; hd(cx, y, H, None, BLUE); B = (.80, .62, .40)
    for i, (n, b, P) in enumerate((("in", "в", ((0, 0),)), ("on", "върху", ((0, -17),)), ("under", "под", ((0, 17),)), ("next to", "до", ((21, 4),)), ("between", "между", ((0, 4),)), ("behind", "зад", ((9, -11),)), ("into", "навътре", ((-24, -10, 0, 2),)), ("out of", "навън", ((0, 0, 26, -12),)), ("over", "над", ((-24, 6, 24, 6),)), ("across", "през", ((-24, 14, 24, -14),)), ("along", "по, покрай", ((-26, 16, 26, 16),)), ("round", "около", ()))):
        x = M + 33 + (i % 6) * 62; q = y + 36 + (i // 6) * 80
        if n == "behind": dot(cx, x + 9, q - 11, 7.4, INK); dot(cx, x + 9, q - 11, 6.2, RED)
        if n == "between": [area(cx, (x + d - 6, q - 8, 12, 20), B, None, .1, 1.2) for d in (-19, 19)]
        else: area(cx, (x - 11, q - 9, 22, 19), B if n not in ("in", "into", "out of") else (.94, .84, .68), None, .1, 1.3)
        for p in P:
            if len(p) == 2 and n != "behind": dot(cx, x + p[0], q + p[1], 6.6, INK); dot(cx, x + p[0], q + p[1], 5.4, RED)
            if len(p) == 4: (S(cx, [(x - 24, q + 6), (x - 12, q - 18), (x + 12, q - 18), (x + 20, q - 3)], None, False, RED, 2.6), arrow(cx, x + 19, q - 6, x + 24, q + 6, RED, 2.6, None, 8)) if n == "over" else arrow(cx, x + p[0], q + p[1], x + p[2], q + p[3], RED, 2.6, None, 8)
        if n == "round": cx.new_path(); cx.arc(x, q, 20, math.radians(-60), math.radians(200)); cx.set_source_rgb(*RED); cx.set_line_width(2.6); cx.stroke(); arrow(cx, *pol((x, q), 175, 20), *pol((x, q), 135, 21), RED, 2.6, None, 8)
        T(cx, n, x, q + 34, 11.4, BLUE, "c"); T(cx, b, x, q + 45, 9.2, MUTED, "c")
    return y + H
run("eng-7-u5b-prepositions-directions", draw)
