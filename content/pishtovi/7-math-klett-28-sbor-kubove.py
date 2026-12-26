# Пищов: a³ ± b³ — мост с три „знакови“ сигнала: същият, обратният, винаги плюс; таблица, в която средните се унищожават
from common import *
same(lambda a, b: (a-b)*(a*a+a*b+b*b), lambda a, b: a**3 - b**3, 2); same(lambda a, b: (a+b)*(a*a-a*b+b*b), lambda a, b: a**3 + b**3, 2); same(lambda x: (x-2)*(x*x+2*x+4), lambda x: x**3 - 8); same(lambda x: (3*x+1)*(9*x*x-3*x+1), lambda x: 27*x**3 + 1)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Сбор и разлика от кубове", "Къса скоба по дълга скоба.") + 4; H = 178; box(cx, M, y, CW, H, INK, .02); T(cx, "Трите знака: същият, обратният, плюс", M + CW / 2, y + 20, 12.5, INK, "c")
    for r, (sg, op, c) in enumerate((("−", "+", BLUE), ("+", "−", VIOLET))):
        q = y + 74 + r * 66; z = 21; X = {}; x = M + 22
        for k, s, cc in (("", "a³ ", INK), ("s0", sg, c), ("", " b³  =  (a ", INK), ("s1", sg, c), ("", " b)(a² ", INK), ("s2", op, BAD), ("", " ab ", INK), ("s3", "+", OK), ("", " b²)", INK)):
            w = text_w(cx, s, z)
            if k: dot(cx, x + w / 2, q - 7, 11.5, cc); T(cx, s, x + w / 2, q, z, WHITE, "c"); X[k] = x + w / 2
            else: T(cx, s, x, q, z, cc)
            x += w + (5 if k else 3)
        cx.new_path(); cx.move_to(X["s0"], q - 19); cx.curve_to(X["s0"] + 20, q - 38, X["s1"] - 20, q - 38, X["s1"], q - 19); cx.set_source_rgb(*c); cx.set_line_width(1.4); cx.stroke(); T(cx, "същият", (X["s0"] + X["s1"]) / 2, q - 22, 9, c, "c"); T(cx, "обратен", X["s2"], q + 17, 9, BAD, "c"); T(cx, "винаги +", X["s3"], q + 17, 9, OK, "c")
    y += H + 10; H = 128; head_box(cx, y, H, "Защо излизат само двата куба", BLUE); C = (M + 12, M + 56, M + 122, M + 188); W = (44, 66, 66, 62)
    for j, row in enumerate((("·", "a²", "+ab", "+b²"), ("a", "a³", "+a²b", "+ab²"), ("−b", "−a²b", "−ab²", "−b³"))):
        for i, s in enumerate(row):
            g = i and j; cnc = s in ("+a²b", "+ab²", "−a²b", "−ab²"); area(cx, (C[i], y + 28 + j * 30, W[i], 30), MUTED if not g else BAD if cnc else OK, None, .85 if not cnc else .92, 1); T(cx, s, C[i] + W[i] / 2, y + 49 + j * 30, 15, VIOLET if not g else MUTED if cnc else INK, "c"); cnc and seg(cx, [(C[i] + 12, y + 51 + j * 30), (C[i] + W[i] - 12, y + 36 + j * 30)], BAD, 1.6)
    T(cx, "зачеркнатите", M + 262, y + 60, 10.5, BAD); T(cx, "се унищожават", M + 262, y + 73, 10.5, BAD); T(cx, "остава", M + 262, y + 93, 10.5, OK); T(cx, "a³ − b³", M + 262, y + 112, 16, OK); y += H + 10
    H = 84; head_box(cx, y, H, "Решени задачи", VIOLET); T(cx, "(x − 2)(x² + 2x + 4) = x³ − 2³ = x³ − 8", M + 12, y + 43, 14.5); T(cx, "27x³ + 1 = (3x)³ + 1³ = (3x + 1)(9x² − 3x + 1)", M + 12, y + 68, 14); y += H + 10
    return warn(cx, y, "В дългата скоба средният член е ab, а не 2ab. Затова се казва „непълен квадрат“ и не се сгъва до (a ± b)².")
run("7-math-klett-28-sbor-kubove", draw)
