# Пищов: Преговор „Уравнения“ — три врати: линейно, произведение, модул
from common import *
assert 3*(4-1) - 2 == 4 + 3; assert all((x-3)*(2*x+5) == 0 for x in (3, -2.5)); assert all(abs(3*x-1) == 5 for x in (2, -4/3)); assert (30*36)/ (36) == 30
def door(cx, x, y, w, h, c): area(cx, (x, y, w, h), c, None, .82, 2); area(cx, (x + 7, y + 34, w - 14, h - 41), WHITE, None, 0, 1); dot(cx, x + w - 12, y + h * .5, 0.1, INK)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА · ПРЕГОВОР", "Уравнения", "Познай вида и влез през правилната врата.") + 4; H = 203; box(cx, M, y, CW, H, INK, .02); w = 112
    D = (("линейно", "ax = b", BLUE, (("a ≠ 0", "x = b : a", INK), ("a = 0, b ≠ 0", "няма корен", BAD), ("a = 0, b = 0", "всяко число", OK))), ("произведение", "A · B = 0", OK, (("или", "A = 0", INK), ("или", "B = 0", INK), ("отдясно", "само 0!", BAD))), ("модул", "|A| = c", ACCENT, (("c > 0", "A = c или A = −c", INK), ("c = 0", "A = 0", INK), ("c < 0", "няма корен", BAD))))
    for i, (n, f, c, L) in enumerate(D):
        x = M + 9 + i * 122.5; door(cx, x, y + 11, w, 181, c); T(cx, n, x + w / 2, y + 34, 12, INK, "c"); T(cx, f, x + w / 2, y + 74, 17, c, "c"); [(T(cx, a, x + w / 2, y + 96 + k * 33, 9.6, MUTED, "c"), T(cx, b, x + w / 2, y + 110 + k * 33, 11.4, d, "c")) for k, (a, b, d) in enumerate(L)]
    y += H + 8; H = 128; head_box(cx, y, H, "По една решена от всяка врата", VIOLET); C = (M + 12, M + 134, M + 258)
    for i, (c, L) in enumerate(((BLUE, ("3(x − 1) − 2 = x + 3", "3x − 5 = x + 3", "2x = 8", "x = 4")), (OK, ("(x − 3)(2x + 5) = 0", "x − 3 = 0", "2x + 5 = 0", "3 и −2,5")), (ACCENT, ("|3x − 1| = 5", "3x − 1 = 5", "3x − 1 = −5", "2 и −1{1|3}")))): i and seg(cx, [(C[i] - 7, y + 30), (C[i] - 7, y + H - 10)], LINE, 1); [ml(cx, s, C[i], y + 42 + k * 24, (10.8, 12, 12, 15)[k], c if k == 3 else INK) for k, s in enumerate(L)]
    y += H + 8; H = 86; head_box(cx, y, H, "Текстова задача: четири стъпки", OK)
    for i, (a, b) in enumerate((("x", "избери"), ("=", "състави"), ("x = ?", "реши"), ("OK", "провери"))): x = M + 12 + i * 90; box(cx, x, y + 25, 76, 31, OK, .1, 8, 1.3); T(cx, a, x + 38, y + 46, 14, OK, "c"); T(cx, b, x + 38, y + 73, 11, INK, "c"); i < 3 and arrow(cx, x + 78, y + 41, x + 88, y + 41, INK, 1.6, None, 5)
    y += H + 8; return warn(cx, y, "x² = 5x не се дели на x, губиш корен. Вярно: x² − 5x = 0, x(x − 5) = 0, корените са 0 и 5.")
run("7-math-klett-138-pregovor-uravneniya", draw)
