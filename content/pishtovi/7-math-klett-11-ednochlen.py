# Пищов: Едночлен — разбъркани плочки се подреждат на рафтове: числа, a, b; после анатомия на 15a³b³
from common import *
same(lambda a, b: 3*a**2 * 5*b**3 * a, lambda a, b: 15*a**3*b**3, 2); same(lambda x, y: -4*x*y * x * __import__("fractions").Fraction(1, 2) * y**3, lambda x, y: -2*x**2*y**4, 2); assert 3 + 7 + 6 == 16
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Едночлен. Нормален вид", "Число, буква или произведение от числа и букви.") + 4; H = 226; box(cx, M, y, CW, H, INK, .02); T(cx, "3a² · 5b³a", M + 12, y + 24, 17); T(cx, "разбъркано", M + CW - 12, y + 22, 10, MUTED, "r")
    P = [("3", VIOLET), ("a", BLUE), ("a", BLUE), ("5", VIOLET), ("b", ACCENT), ("b", ACCENT), ("b", ACCENT), ("a", BLUE)]
    for i, (s, c) in enumerate(P):
        x = M + 26 + i * 41; cx.save(); cx.translate(x + 15, y + 52); cx.rotate((-.14, .1, -.06, .15, -.1, .07, -.13, .12)[i]); tile(cx, s, -15, -15, 30, 30, c, 17, .2); cx.restore(); i < 7 and T(cx, "·", x + 35, y + 57, 16, INK, "c")
    arrow(cx, M + CW / 2, y + 74, M + CW / 2, y + 92, INK, 2, None, 8)
    for k, (n, c, its, r, how) in enumerate((("числа", VIOLET, "35", "15", "3 · 5"), ("буква a", BLUE, "aaa", "a³", "3 пъти"), ("буква b", ACCENT, "bbb", "b³", "3 пъти"))):
        x = M + 10 + k * 120; w = 114; T(cx, n, x + w / 2, y + 106, 10.5, c, "c"); n_ = len(its); [tile(cx, s, x + w / 2 - n_ * 15.5 + j * 31 + 1, y + 113, 28, 28, c, 16, .2) for j, s in enumerate(its)]; seg(cx, [(x + 2, y + 144), (x + w - 2, y + 144)], INK, 3); T(cx, how, x + w / 2, y + 158, 9.5, MUTED, "c")
    T(cx, "15a³b³", M + CW / 2, y + 194, 30, OK, "c"); T(cx, "нормален вид: едно число отпред, всяка буква само веднъж", M + CW / 2, y + 214, 10.5, OK, "c"); y += H + 10
    H = 104; box(cx, M, y, CW, H, BLUE, .04, lw=1.4); T(cx, "Коефициент и степен", M + 10, y + 18, 12, BLUE); s = "−80x³y⁷z⁶"; z = 27; w0 = text_w(cx, s, z); x = M + CW / 2 - w0 / 2 - 40; a = text_w(cx, "−80", z); T(cx, "−80", x, y + 54, z, VIOLET); T(cx, "x³y⁷z⁶", x + a, y + 54, z, INK)
    seg(cx, [(x, y + 60), (x, y + 65), (x + a - 2, y + 65), (x + a - 2, y + 60)], VIOLET, 1.4); T(cx, "коефициент", x + a / 2 - 12, y + 79, 10.5, VIOLET, "c"); seg(cx, [(x + a + 3, y + 60), (x + a + 3, y + 65), (x + w0, y + 65), (x + w0, y + 60)], INK, 1.4); T(cx, "буквена част", x + (a + w0) / 2 + 6, y + 79, 10.5, INK, "c")
    T(cx, "степен", M + CW - 58, y + 34, 11, OK, "c"); T(cx, "3 + 7 + 6", M + CW - 58, y + 52, 13, INK, "c"); T(cx, "16", M + CW - 58, y + 78, 23, OK, "c"); T(cx, "степента е сборът от показателите на буквите", M + 10, y + H - 8, 9.5, MUTED); y += H + 10
    H = 72; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача", M + 10, y + 17, 12, VIOLET); ml(cx, "−4xy · x · {1|2} · y³ = (−4 · {1|2}) · (x · x) · (y · y³) = −2x²y⁴", M + CW / 2, y + 42, 13, INK, "c"); T(cx, "коефициент −2, степен 2 + 4 = 6", M + CW / 2, y + 63, 10.5, OK, "c"); y += H + 16
    T(cx, "Буква без показател е на първа степен: y = y¹.", M, y, 10); T(cx, "Числото 7 също е едночлен, от нулева степен.", M, y + 15, 10); return y + 18
run("7-math-klett-11-ednochlen", draw)
