# Пищов: Общ множител — трите члена се разглобяват на плочки; колоните, които ги има навсякъде, излизат пред скобата
from common import *
same(lambda x, y: 8*x*x*y + 12*x*y*y - 20*x*y, lambda x, y: 4*x*y*(2*x + 3*y - 5), 2); same(lambda x, y: 2*x*(3*y+1) - 3*(3*y+1), lambda x, y: (3*y+1)*(2*x-3), 2); same(lambda x, y: 5*(x-y) + x*(y-x), lambda x, y: (x-y)*(5-x), 2)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Изнасяне на общ множител", "Каквото го има във всеки член, излиза пред скобата.") + 4; H = 214; box(cx, M, y, CW, H, INK, .02); T(cx, "8x²y + 12xy² − 20xy", M + CW / 2, y + 26, 20, INK, "c"); s = 27; x0 = M + 92
    box(cx, x0 - 5, y + 38, 4 * 32 + 4, 108, OK, .12, 8, 2.2)
    for j, (n, com, rest) in enumerate((("8x²y", "22xy", "2x"), ("12xy²", "22xy", "3y"), ("20xy", "22xy", "5"))):
        q = y + 44 + j * 34; T(cx, n, M + 78, q + 19, 16, INK, "r"); [tile(cx, k, x0 + i * 32, q, s, s, OK, 15, .28) for i, k in enumerate(com)]; [tile(cx, k, x0 + 146 + i * 32, q, s, s, ACCENT, 15, .16) for i, k in enumerate(rest)]
    T(cx, "общо", x0 + 60, y + 162, 11, OK, "c"); T(cx, "остава", x0 + 176, y + 162, 11, ACCENT, "c"); q = y + 192; z = 22; S = (("4xy", OK), (" (", INK), ("2x", ACCENT), (" + ", INK), ("3y", ACCENT), (" − ", INK), ("5", ACCENT), (")", INK)); x = M + CW / 2 - sum(text_w(cx, k, z) for k, _ in S) / 2
    for k, c in S: x += T(cx, k, x, q, z, c)
    y += H + 10; H = 66; head_box(cx, y, H, "Как намирам общия множител", BLUE); T(cx, "Число: НОД(8; 12; 20) = 4", M + 12, y + 37, 12.5); T(cx, "Буква: най-ниската ѝ степен, x и y", M + 12, y + 56, 12.5); T(cx, "4 · x · y", M + CW - 14, y + 51, 17, OK, "r"); y += H + 10
    H = 122; head_box(cx, y, H, "Общото може да е цяла скоба", VIOLET); q = y + 46; x = M + 50
    for k, c in (("2x", INK), ("(3y + 1)", OK), (" − ", INK), ("3", INK), ("(3y + 1)", OK)): w = T(cx, k, x, q, 17, c); c is OK and seg(cx, [(x + 2, q + 5), (x + w - 2, q + 5)], OK, 2); x += w
    T(cx, "= (3y + 1)(2x − 3)", M + 50, y + 72, 17, OK); seg(cx, [(M + 10, y + 82), (M + CW - 10, y + 82)], LINE, 1); T(cx, "Обърната скоба:  y − x = −(x − y)", M + 12, y + 98, 11.5, BAD); T(cx, "5(x − y) + x(y − x) = 5(x − y) − x(x − y) = (x − y)(5 − x)", M + 12, y + 114, 11.2); y += H + 10
    h = 58; box(cx, M, y, CW, h, BAD, .07, lw=1.4); T(cx, "Внимавай!", M + 10, y + 16, 11, BAD); T(cx, "Изнесеш ли целия член, остава 1:", M + 82, y + 16, 10.6); T(cx, "x² + x = x(x + 1),  а не x · x", M + CW / 2, y + 42, 16, INK, "c"); return y + h
run("7-math-klett-31-obsht-mnozhitel", draw)
