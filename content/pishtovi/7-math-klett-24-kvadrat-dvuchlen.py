# Пищов: (a ± b)² — нарязаният квадрат: a², b² и двата правоъгълника ab; за минуса ивиците се махат, ъгълчето се връща
from common import *
same(lambda a, b: (a + b)**2, lambda a, b: a*a + 2*a*b + b*b, 2); same(lambda a, b: (a - b)**2, lambda a, b: a*a - 2*a*b + b*b, 2); same(lambda a: (3*a + 5)**2, lambda a: 9*a*a + 30*a + 25); assert 59**2 == 3600 - 120 + 1 == 3481
def rect(cx, x, y, w, h, c, hat=None, k=.78):
    cx.save(); cx.rectangle(x, y, w, h); cx.clip_preserve(); cx.set_source_rgb(*mix(c, WHITE, k)); cx.fill(); hat is not None and hatch(cx, x, y, w, h, mix(c, WHITE, .45), 7, .9, hat); cx.restore(); cx.new_path(); cx.rectangle(x, y, w, h); cx.set_source_rgb(*INK); cx.set_line_width(1.4); cx.stroke()
def lab(cx, s, x, y, z=15): w = text_w(cx, s, z) + 8; box(cx, x - w / 2, y - z * .72, w, z * 1.35, WHITE, .95, 3, .1); T(cx, s, x, y + z * .32, z, INK, "c")
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Квадрат на двучлен", "Първото на квадрат, двойното произведение, второто на квадрат.") + 4; w = (CW - 10) / 2; H = 218; a, b = 92, 42
    x = M; box(cx, x, y, w, H, OK, .03, lw=1.5); X, Y = x + 34, y + 34; rect(cx, X, Y, a, a, BLUE); rect(cx, X + a, Y, b, a, ACCENT, True); rect(cx, X, Y + a, a, b, ACCENT, True); rect(cx, X + a, Y + a, b, b, OK); lab(cx, "a²", X + a / 2, Y + a / 2, 22); lab(cx, "ab", X + a + b / 2, Y + a / 2); lab(cx, "ab", X + a / 2, Y + a + b / 2); lab(cx, "b²", X + a + b / 2, Y + a + b / 2)
    for s, p, q in (("a", X + a / 2, Y - 7), ("b", X + a + b / 2, Y - 7), ("a", X - 13, Y + a / 2 + 5), ("b", X - 13, Y + a + b / 2 + 5)): T(cx, s, p, q, 14, VIOLET, "c")
    T(cx, "(a + b)²", x + w / 2, y + 190, 15, OK, "c"); T(cx, "= a² + 2ab + b²", x + w / 2, y + 208, 15, OK, "c")
    x = M + w + 10; box(cx, x, y, w, H, BAD, .03, lw=1.5); X, Y = x + 34, y + 34; S = a + b; b2 = 40; rect(cx, X, Y, S - b2, S - b2, BLUE); rect(cx, X + S - b2, Y, b2, S - b2, BAD, True, .86); rect(cx, X, Y + S - b2, S - b2, b2, BAD, True, .86); rect(cx, X + S - b2, Y + S - b2, b2, b2, OK); lab(cx, "(a − b)²", X + (S - b2) / 2, Y + (S - b2) / 2, 16); lab(cx, "b²", X + S - b2 / 2, Y + S - b2 / 2, 13)
    seg(cx, [(X, Y - 5), (X + S, Y - 5)], VIOLET, 1.4); T(cx, "a", X + S / 2, Y - 9, 14, VIOLET, "c"); T(cx, "a", X - 13, Y + S / 2 + 5, 14, VIOLET, "c"); T(cx, "b", X + S + 9, Y + S - b2 / 2 + 5, 13, VIOLET, "c")
    T(cx, "(a − b)²", x + w / 2, y + 190, 15, BAD, "c"); T(cx, "= a² − 2ab + b²", x + w / 2, y + 208, 15, BAD, "c"); y += H + 8
    H = 50; box(cx, M, y, CW, H, BAD, .03, dash=[4, 3]); T(cx, "При минуса: от целия квадрат a² махаме две ивици по ab.", M + 10, y + 19, 10); T(cx, "Ъгълчето b² е махнато два пъти, затова го връщаме веднъж: + b².", M + 10, y + 36, 10); y += H + 8
    H = 82; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача", M + 10, y + 18, 12, VIOLET); T(cx, "(3a + 5)² = (3a)² + 2 · 3a · 5 + 5² =", M + 14, y + 44, 14.5); T(cx, "= 9a² + 30a + 25", M + 82, y + 68, 17, OK); T(cx, "и тройката е на квадрат", M + CW - 10, y + 67, 9.5, MUTED, "r"); y += H + 8
    H = 38; box(cx, M, y, CW, H, BLUE, .04, lw=1.4); T(cx, "Наум", M + 10, y + 24, 12, BLUE); T(cx, "59² = (60 − 1)² = 3600 − 120 + 1 = 3481", M + CW / 2 + 14, y + 24.5, 13.5, INK, "c"); y += H + 8
    h = 58; box(cx, M, y, CW, h, BAD, .07, lw=1.4); T(cx, "Внимавай!", M + 10, y + 16, 11, BAD); T(cx, "(a − b)² ≠ a² − b²", M + CW / 2, y + 34, 16, BAD, "c"); T(cx, "провери с числа: (5 − 3)² = 4, а 25 − 9 = 16", M + CW / 2, y + 50, 9.8, INK, "c"); return y + h
run("7-math-klett-24-kvadrat-dvuchlen", draw)
