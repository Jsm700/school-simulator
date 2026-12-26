# Пищов: Мешести — полип и медуза с двата пласта; копривната клетка преди и след; трите класа
from bio2 import *
def draw(cx):
    y = title(cx, "БИОЛОГИЯ", "Тип Мешести", "Торбичка с една уста и пипала, които парят.") + 4; H = 196; g = cairo.LinearGradient(0, y, 0, y + H); g.add_color_stop_rgb(0, .86, .95, .99); g.add_color_stop_rgb(1, .66, .84, .94); cx.new_path(); rrect(cx, M, y, CW, H, 8); cx.set_source(g); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(1.2); cx.stroke(); X, b = M + 74, y + 172
    for s in (-1, 1): [S(cx, [(X + s * 18, b - 88), (X + s * (34 + k * 8), b - 116 + k * 8), (X + s * (46 + k * 10), b - 104 + k * 22)], None, False, c, l) for k in range(3) for c, l in ((INK, 7), ((.98, .72, .44), 4.8))]
    def cupsh(r, h, t): return [(X - r, b - h), (X - r * .92, b - h * .5), (X - r * 1.15, b - t), (X, b - t + 3), (X + r * 1.15, b - t), (X + r * .92, b - h * .5), (X + r, b - h)]
    S(cx, cupsh(24, 96, 0), (.98, .72, .44), t=.7, lw=1.6); S(cx, cupsh(18.5, 97, 7), (.99, .95, .84), t=.7, lw=.7); S(cx, cupsh(15.5, 97, 10), (.90, .46, .42), t=.7, lw=.7); S(cx, cupsh(10, 98, 17), (.80, .92, .98), t=.7, lw=1); E(cx, X, b - 97, 22, 5, (.80, .92, .98), 0, INK, 1.2); jx, jy = M + 298, y + 74; jelly(cx, jx, jy, 54)
    T(cx, "ПОЛИП", X, y + 20, 13.6, ACCENT, "c"); T(cx, "прикрепен към дъното", X, y + 189, 10, INK, "c"); T(cx, "МЕДУЗА", jx, y + 20, 13.6, VIOLET, "c"); T(cx, "плува свободно", jx, y + 189, 10, INK, "c")
    for s, q, tx, ty, c in (("уста (само една)", 62, X + 12, b - 98, BLUE), ("ектодерма", 104, X + 20.5, b - 58, (.76, .40, .04)), ("мезоглея", 122, X + 17, b - 44, (.50, .42, .14)), ("ендодерма", 140, X + 12, b - 32, (.72, .20, .18)), ("празнина: смила", 158, X + 3, b - 28, BLUE)): pt(cx, s, M + 150, y + q, tx, ty, c, "l", 10.2)
    y += H + 9; H = 112; box(cx, M, y, CW, H, BAD, .05, lw=1.7); T(cx, "Копривната клетка: миниатюрен харпун", M + 10, y + 19, 12.4, BAD); Q = y + 72
    for i, X in enumerate((M + 44, M + 128)): E(cx, X, Q, 22, 27, (1, .88, .80)); E(cx, X, Q - 3, 12, 16, WHITE); dot(cx, X + 9, Q + 18, 4, NUC); seg(cx, [(X + 13, Q - 25), (X + 17, Q - 33)], INK, 1.6)
    S(cx, [(M + 44 + 8 * math.cos(k * 1.1) * (1 - k / 22), Q - 3 + 10 * math.sin(k * 1.1) * (1 - k / 22)) for k in range(17)], None, False, BAD, 1.4); seg(cx, [(M + 128, Q + 4), (M + 128, Q - 18), (M + 146, Q - 30)], BAD, 2); S(cx, [(M + 146 + k * 7, Q - 30 - 3 * math.sin(k * 1.3)) for k in range(5)], None, False, BAD, 1.4); arrow(cx, M + 74, Q, M + 98, Q, INK, 1.8, None, 7); T(cx, "допир", M + 86, Q - 8, 9, INK, "c"); L_(cx, ("нишката изскача и вкарва отрова:", "плячката се парализира,", "пипалата я носят до устата.", ("Затова медузата пари.", BAD)), M + 186, y + 44, 17, 10.2); y += H + 9
    w = (CW - 16) / 3; H = 116
    for i, (n, c, L) in enumerate((("Хидроидни", OK, ("най-прости;", "хидрата живее", "в сладка вода")), ("Медузи", VIOLET, ("в Черно море:", "ушата и", "белодробна")), ("Корали", ACCENT, ("само полипи;", "варовиков скелет:", "рифове")))):
        x = M + i * (w + 8); box(cx, x, y, w, H, c, .06, lw=1.6); T(cx, n, x + w / 2, y + 19, 12.4, c, "c"); X, Q = x + w / 2, y + 68
        if i == 0: polyp(cx, X, Q, 44, (.60, .78, .44)); S(cx, [(X + 5, Q - 18), (X + 14, Q - 24), (X + 18, Q - 32)], None, False, (.60, .78, .44), 5)
        if i == 1: jelly(cx, X, Q - 21, 18)
        if i == 2: [S(cx, [(X, Q), (X + d * .5, Q - 18), (X + d, Q - h)], None, False, cc, l) for d, h in ((-24, 30), (-9, 40), (9, 34), (25, 40)) for cc, l in ((INK, 9), ((.96, .56, .46), 6.6))]
        L_(cx, L, X, y + 82, 13, 9.8, INK, "c")
    y += H + 9; H = 34; box(cx, M, y, CW, H, BLUE, .06, lw=1.4); T(cx, "Дишат с цялата повърхност. Размножават се с ПЪПКИ или полово.", M + 10, y + 21, 10.6); return y + H
run("7-biologia-meshesti", draw)
