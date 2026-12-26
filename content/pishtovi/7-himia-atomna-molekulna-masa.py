# Пищов: Атомна и молекулна маса — везна с единицата u; плочка от таблицата; сметки за Mr
from chem2 import *
def scale(cx, x, y, a=0):
    seg(cx, [(x, y), (x, y + 62)], INK, 4); seg(cx, [(x - 24, y + 62), (x + 24, y + 62)], INK, 5); P = [(x - 68, y + 4 + a), (x + 68, y + 4 - a)]; seg(cx, P, INK, 3.4); dot(cx, x, y + 3, 5, BAD)
    for p in P: seg(cx, [(p[0] - 26, p[1] + 34), p, (p[0] + 26, p[1] + 34)], MUTED, 1.2); cx.new_path(); cx.arc(p[0], p[1] + 34, 27, 0, math.pi); cx.save(); cx.restore(); seg(cx, [(p[0] - 29, p[1] + 34), (p[0] + 29, p[1] + 34)], INK, 3)
def draw(cx):
    y = title(cx, "ХИМИЯ", "Ar и Mr", "Колко пъти атомът е по-тежък от единицата u.") + 4; H = 144; box(cx, M, y, CW, H, INK, .02); X = M + 118; scale(cx, X, y + 42); el(cx, X - 68, y + 67, "C", 13); [area(cx, (X + 44 + (i % 6) * 8.2, y + 72 - (i // 6) * 8.2, 7.4, 7.4), ENERGY, None, .1, .8) for i in range(12)]; T(cx, "1 атом въглерод", X - 62, y + 124, 10.4, INK, "c"); T(cx, "12 тежести по 1 u", X + 66, y + 124, 10.4, INK, "c"); T(cx, "Ar(C) = 12", X, y + 27, 15, OK, "c"); x = M + 246
    [T(cx, s, x, y + 32 + i * 16, 10.6, c) for i, (s, c) in enumerate((("1 u е 1/12 от масата", INK), ("на въглеродния атом", INK), ("(6 протона, 6 неутрона)", MUTED)))]; T(cx, "Защо? В грамове", x, y + 92, 10.6, VIOLET); T(cx, "атомът е 0,000…: 22", x, y + 107, 10.6, VIOLET); T(cx, "нули след запетаята.", x, y + 122, 10.6, VIOLET); y += H + 9; H = 118
    box(cx, M, y, CW, H, BLUE, .04, lw=1.5); cell(cx, M + 12, y + 12, 72, 94, 11, "Na", "натрий", 22.99, BLUE); x = M + 100; T(cx, "Ar се гледа от таблицата:", x, y + 24, 12, BLUE); T(cx, "22,99 ≈ 23   значи Ar(Na) = 23", x, y + 43, 12)
    for i, (s, v) in enumerate((("H", "1"), ("C", "12"), ("N", "14"), ("O", "16"), ("S", "32"), ("Cl", "35,5"))): X = x + 20 + i * 44; el(cx, X, y + 72, s, 12); T(cx, v, X, y + 100, 13, INK, "c")
    y += H + 9; H = 153; box(cx, M, y, CW, H, OK, .05, lw=1.7); T(cx, "Mr: събери атомните маси", M + 10, y + 19, 12.4, OK); assert Mr("H₂O") == 18 and Mr("CO₂") == 44 and Mr("NH₃") == 17 and Mr("CaCO₃") == 100
    for i, (f, m, s, r) in enumerate((("H₂O", H2O, "2 · 1 + 16", 18), ("CO₂", CO2, "12 + 2 · 16", 44), ("NH₃", NH3, "14 + 3 · 1", 17), ("CaCO₃", None, "40 + 12 + 3 · 16", 100))): q = y + 47 + i * 32; m and mol(cx, M + 40, q - 6, m, 8.6); T(cx, f, M + 82, q, 15); T(cx, "= " + s, M + 146, q, 13.4, MUTED); T(cx, "= " + str(r), M + 276, q, 17, OK)
    area(cx, [(M + 26, y + 146), (M + 30, y + 130), (M + 48, y + 128), (M + 56, y + 146)], MUTED, None, .7, 1.3); T(cx, "вода", M + CW - 12, y + 47, 10, MUTED, "r"); T(cx, "амоняк", M + CW - 12, y + 111, 10, MUTED, "r"); y += H + 9
    return warn(cx, y, "Ar и Mr нямат мерна единица: те са „колко пъти“. Индексът умножава само своя елемент.")
run("7-himia-atomna-molekulna-masa", draw)
