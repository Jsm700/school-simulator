# Пищов: Електричен ток — жица под лупа (броим заряда за 1 s), веригата с амперметъра, двата заряда
from phy import *
def draw(cx):
    y = title(cx, "ФИЗИКА", "Електричен ток", "Насочено движение на електрони в затворена верига.") + 2
    H = 168; box(cx, M, y, CW, H, INK, .02); cy = y + 74; cx.new_path(); rrect(cx, M + 14, cy - 34, CW - 28, 68, 34); fill(cx, COP, 1, (.62, .36, .16), 1.8)
    for i in range(9):
        for j in (0, 1): px, py = M + 40 + i * 36 + 18 * j, cy - 17 + 34 * j; px < M + CW - 30 and (dot(cx, px, py, 6, (.93, .70, .48)), T(cx, "+", px, py + 3.6, 10, (.55, .30, .12), "c"))
    gx = M + CW / 2 + 9; cx.save(); cx.translate(gx, cy); cx.scale(.26, 1); cx.new_path(); cx.arc(0, 0, 42, 0, TAU); cx.restore(); cx.set_source_rgba(*VIOLET, .16); cx.fill_preserve(); cx.set_source_rgb(*VIOLET); cx.set_line_width(2.2); cx.stroke()
    for x, dy in ((34, 4), (78, -20), (92, 14), (133, -3), (150, 24), (228, -24), (222, 8), (264, 20), (290, -8), (322, 8)): arrow(cx, M + x + 4, cy + dy, M + x + 19, cy + dy, E_, 1.3, None, 5); ch(cx, M + x, cy + dy)
    T(cx, "напречно сечение", gx, y + 20, 10, VIOLET, "c"); seg(cx, [(gx, y + 24), (gx, cy - 42)], VIOLET, .9); lead(cx, "електрон", M + 22, y + 20, M + 78, cy - 26, 10, E_); lead(cx, "атом на метала", M + CW - 14, y + 20, M + 310, cy - 24, 10, (.55, .30, .12), "r")
    film(cx, M + 34, y + H - 26, .40, lambda c: K.watch(c, 0, 0, 1, .999, "")); T(cx, "За 1 секунда колко заряд минава през сечението?", M + 58, y + H - 30, 10.5); T(cx, "Това е токът.", M + 58, y + H - 15, 10.5, OK); y += H + 8
    big(cx, y, 62); T(cx, "I =", M + 20, y + 42, 28); frac(cx, "q", "t", M + 82, y + 33, 24)
    for i, (a, b, c) in enumerate((("I", "ток", "ампер, A"), ("q", "заряд", "кулон, C"), ("t", "време", "секунда, s"))): yy = y + 18 + i * 17; T(cx, a, M + 122, yy, 12.5, OK); T(cx, b, M + 140, yy, 10.5); T(cx, c, M + 184, yy, 10.5, MUTED)
    x = M + 268; seg(cx, [(x - 8, y + 9), (x - 8, y + 53)], OK, .8, [3, 3]); T(cx, "1 A =", x, y + 36, 13); frac(cx, "1 C", "1 s", x + 54, y + 31, 12.5); y += 70
    # верига
    w = 222; H = 182; box(cx, M, y, w, H, INK, .02); x0, x1, y0, y1 = M + 26, M + w - 26, y + 48, y + 140; wire(cx, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]); cx.new_path(); cx.rectangle((x0 + x1) / 2 - 30, y1 - 13, 60, 26); fill(cx, WHITE); batt(cx, (x0 + x1) / 2, y1, .34); cx.new_path()
    lamp(cx, (x0 + x1) / 2, y0 - 16, .40); meter(cx, x1, (y0 + y1) / 2, "A", 15); T(cx, "амперметър", x1 - 20, y0 + 40, 9.5, ACCENT, "r"); T(cx, "последователно", x1 - 20, y0 + 52, 9.5, ACCENT, "r")
    for px, py in ((x0, y0 + 24), (x0, y0 + 56), (x0 + 30, y0)): ch(cx, px, py, -1, 5)
    arrow(cx, x0 - 11, y0 + 64, x0 - 11, y0 + 14, E_, 1.6, None, 6); T(cx, "Електроните: от − към +", M + w / 2, y + H - 9, 9.8, E_, "c")
    x = M + w + 8; w2 = CW - w - 8; box(cx, x, y, w2, H, INK, .02); T(cx, "Два вида заряди", x + w2 / 2, y + 16, 10.5, INK, "c"); c = x + w2 / 2
    for i, (a, b, s, al) in enumerate(((1, 1, "отблъскват се", 1), (-1, -1, "отблъскват се", 1), (1, -1, "привличат се", 0))):
        yy = y + 38 + i * 44; ch(cx, c - 20, yy, a, 10); ch(cx, c + 20, yy, b, 10)
        for d in (-1, 1): (arrow(cx, c + d * 33, yy, c + d * 54, yy, INK, 1.6, None, 6) if al else arrow(cx, c + d * 52, yy, c + d * 33, yy, INK, 1.6, None, 6))
        T(cx, s, c, yy + 22, 9.2, INK, "c")
    T(cx, "+ протон     − електрон", c, y + H - 9, 9.3, MUTED, "c"); return y + H
run("7-fizika-elektrichen-tok", draw)
