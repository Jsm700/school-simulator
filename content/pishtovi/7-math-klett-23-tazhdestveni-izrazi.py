# Пищов: Тъждествени изрази — две графики: едната двойка се покрива навсякъде, другата се среща само в една точка
from common import *
same(lambda x: (x + 1)*(x + 3) - 3, lambda x: x*x + 4*x); assert [x for x in range(-50, 50) if 2*x + 3 == 5*x] == [1]; same(lambda x: 2*(x + 1), lambda x: 2*x + 2); same(lambda a: (a + 2)*(a - 1) - a, lambda a: a*a - 2)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Тъждествени изрази", "Изглеждат различно, но винаги дават едно и също число.") + 4; w = (CW - 10) / 2; H = 268
    D = (("Тъждество", OK, "2(x + 1) = 2x + 2", lambda x: 2 * x + 2, lambda x: 2 * x + 2, ("2(x + 1)", "2x + 2"), "вярно при всяко x"), ("Не е тъждество", BAD, "2x + 3 = 5x", lambda x: 2 * x + 3, lambda x: 5 * x, ("2x + 3", "5x"), "вярно само при x = 1"))
    for i, (n, c, f, g, h, nm, r) in enumerate(D):
        x = M + i * (w + 10); box(cx, x, y, w, H, c, .04, lw=1.6); T(cx, n, x + w / 2, y + 19, 13, c, "c"); T(cx, f, x + w / 2, y + 42, 15.5, INK, "c"); ox, oy, ux, uy = x + 58, y + 142, 24, 9.2; P = lambda a, b: (ox + a * ux, oy - b * uy)
        [seg(cx, [(ox + k * ux, y + 54), (ox + k * ux, y + 162)], (.9, .91, .94), .7) for k in range(-2, 5)]; arrow(cx, x + 8, oy, x + w - 6, oy, INK, 1.2, None, 5); arrow(cx, ox, y + 164, ox, y + 52, INK, 1.2, None, 5); [T(cx, str(k), ox + k * ux, oy + 11, 8.5, MUTED, "c") for k in (1, 2, 3)]
        cx.save(); cx.rectangle(x + 4, y + 54, w - 8, 110); cx.clip(); seg(cx, [P(-2, g(-2)), P(4, g(4))], mix(BLUE, WHITE, .35), 6 if i == 0 else 2.4); seg(cx, [P(-2, h(-2)), P(4, h(4))], ACCENT, 1.8, [5, 4]); cx.restore()
        if i: p = P(1, 5); dot(cx, *p, 5, INK); dot(cx, *p, 3.6, WHITE)
        T(cx, "x", x + 22, y + 184, 11, MUTED, "c"); T(cx, nm[0], x + 72, y + 184, 11, BLUE, "c"); T(cx, nm[1], x + 134, y + 184, 11, ACCENT, "c"); seg(cx, [(x + 8, y + 190), (x + w - 8, y + 190)], INK, 1)
        for k, v in enumerate((0, 1, 5)): yy = y + 205 + k * 16; e = g(v) == h(v); T(cx, str(v), x + 22, yy, 12, INK, "c"); T(cx, str(g(v)), x + 72, yy, 12, INK, "c"); T(cx, str(h(v)), x + 134, yy, 12, INK, "c"); T(cx, "=" if e else "≠", x + 104, yy, 12, OK if e else BAD, "c")
        T(cx, r, x + w / 2, y + H - 9, 11, c, "c")
    y += H + 10; H = 142; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Доказва се, като двете страни се опростят докрай", M + 10, y + 18, 11, VIOLET); T(cx, "(a + 2)(a − 1) − a = a² − 2", M + CW / 2, y + 42, 16, INK, "c"); T(cx, "Лявата страна:", M + 12, y + 66, 10.5, MUTED)
    T(cx, "a² − a + 2a − 2 − a", M + 116, y + 66, 13.5); T(cx, "= a² − 2", M + 116, y + 86, 14.5, OK); T(cx, "Дясната страна:", M + 12, y + 108, 10.5, MUTED); T(cx, "a² − 2", M + 116, y + 108, 14.5, OK); T(cx, "Еднакви са, значи е тъждество.", M + CW / 2, y + 131, 11.5, OK, "c"); y += H + 10
    return warn(cx, y, "Едно съвпадение не доказва нищо. Но една стойност, при която не излиза, стига, за да кажеш „не е тъждество“.")
run("7-math-klett-23-tazhdestveni-izrazi", draw)
