# Пищов: Линейно неравенство — разклонение по a: над 0, под 0, равно на 0
from geo import *
from fractions import Fraction as Fr
assert all((Fr(x, 2) - Fr(x - 1, 3) < 2) == (x < 10) for x in range(-30, 30))
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Линейно неравенство", "Първо го докарай до ax > b, после виж какво е a.") + 4; H = 208; box(cx, M, y, CW, H, INK, .02); c0 = M + CW / 2; box(cx, c0 - 58, y + 10, 116, 32, INK, .07, 16, 1.7); T(cx, "ax > b", c0, y + 32, 18, INK, "c"); w = 116
    for i, (h, c, ex, ans, n) in enumerate((("a > 0", OK, "3x > 12", "x > 4", "знакът остава"), ("a = 0", MUTED, "", "", ""), ("a < 0", BAD, "−3x > 12", "x < −4", "знакът се обръща"))):
        x = M + 7 + i * 122.5; m = x + w / 2; seg(cx, [(c0 + (m - c0) * .3, y + 42), (m, y + 62)], c, 3); box(cx, x, y + 62, w, 136, c, .07, lw=1.5); T(cx, h, m, y + 82, 15, c if i != 1 else INK, "c")
        if i != 1: T(cx, ex, m, y + 108, 14, INK, "c"); arrow(cx, m, y + 114, m, y + 128, c, 2, None, 6); T(cx, ans, m, y + 148, 18, c, "c"); T(cx, n, m, y + 166, 9.6, c, "c"); T(cx, "делиш на " + ("3", "", "−3")[i], m, y + 184, 9.6, MUTED, "c")
        else: T(cx, "0·x > 5", m, y + 104, 13.5, INK, "c"); T(cx, "0 > 5: невярно", m, y + 118, 9, MUTED, "c"); T(cx, "няма решение", m, y + 133, 11, BAD, "c"); seg(cx, [(x + 10, y + 142), (x + w - 10, y + 142)], LINE, 1); T(cx, "0·x > −5", m, y + 160, 13.5, INK, "c"); T(cx, "0 > −5: вярно", m, y + 174, 9, MUTED, "c"); T(cx, "всяко число", m, y + 189, 11, OK, "c")
    y += H + 10; H = 196; head_box(cx, y, H, "Решена задача: махни знаменателите", VIOLET); ml(cx, "{x|2} − {x − 1|3} < 2", M + 14, y + 52, 17); T(cx, "· 6", M + 176, y + 52, 16, BAD); T(cx, "общото кратно на 2 и 3", M + 206, y + 51, 10, MUTED)
    for i, (s, n, c) in enumerate((("3x − 2(x − 1) < 12", "всичко по 6, и двойката отдясно", INK), ("3x − 2x + 2 < 12", "минусът стига до края на скобата", INK), ("x < 10", "", OK))): T(cx, s, M + 14, y + 84 + i * 26, 15 if i < 2 else 18, c); T(cx, n, M + CW - 10, y + 83 + i * 26, 9.2, MUTED, "r")
    yy = y + 164; X = axis(cx, M + 14, M + CW - 14, yy, 4, 14, [(10, "10", OK)]); seg(cx, [(M + 16, yy), (X(10) - 6, yy)], OK, 5); dot(cx, X(10), yy, 4.6, INK); dot(cx, X(10), yy, 3.2, WHITE); T(cx, "10 не влиза", X(12), yy - 9, 9.2, MUTED, "c"); y += H + 10
    return warn(cx, y, "Числителят x − 1 влиза в скоба: −2(x − 1) = −2x + 2, а не −2x − 1.")
run("7-math-klett-106-lineino-neravenstvo", draw)
