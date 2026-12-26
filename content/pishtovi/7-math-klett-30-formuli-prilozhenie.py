# Пищов: петте формули като ключове по форма на скобите; после изразът, който винаги дава 13
from common import *
same(lambda x: (x+3)**2 - (x-2)*(x+2) - 6*x, lambda x: 13); assert (2*10-1)**2 - 4*10*(10-2) == 41; same(lambda x: (2*x-1)**2 - 4*x*(x-2), lambda x: 4*x + 1)
def key(cx, x, y, c, n):
    dot(cx, x, y, 12, INK); dot(cx, x, y, 10.6, c); T(cx, str(n), x, y + 4.6, 13, WHITE, "c"); area(cx, (x + 12, y - 3, 34, 6), c, None, .2, 1); [area(cx, (x + 34 + k * 7, y + 3, 4, 3 + (n * (k + 2)) % 5), c, None, .2, .8) for k in range(2)]
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Формулите за съкратено умножение", "Виж формата на скобите и вземи правилния ключ.") + 4
    K = (("двучлен на квадрат", "(a ± b)² = a² ± 2ab + b²", BLUE), ("сбор по разлика", "(a + b)(a − b) = a² − b²", OK), ("двучлен на куб", "(a ± b)³ = a³ ± 3a²b + 3ab² ± b³", VIOLET), ("къса по дълга, с минус", "(a − b)(a² + ab + b²) = a³ − b³", ACCENT), ("къса по дълга, с плюс", "(a + b)(a² − ab + b²) = a³ + b³", BAD)); H = 5 * 33 + 12; box(cx, M, y, CW, H, INK, .02)
    for i, (n, f, c) in enumerate(K): q = y + 23 + i * 33; key(cx, M + 20, q, c, i + 1); T(cx, n, M + 78, q - 6, 9.2, c); T(cx, f, M + 78, q + 11, 14.5, INK); i < 4 and seg(cx, [(M + 78, q + 18), (M + CW - 10, q + 18)], LINE, .8)
    y += H + 10; H = 138; head_box(cx, y, H, "Не зависи от x", VIOLET); T(cx, "(x + 3)² − (x − 2)(x + 2) − 6x =", M + 12, y + 40, 14.5); T(cx, "= x² + 6x + 9 − (x² − 4) − 6x = 13", M + 12, y + 61, 14.5, OK)
    for i, v in enumerate((-5, 0, 100)): x = M + 14 + i * 120; tile(cx, "x = " + str(v).replace("-", "−"), x, y + 78, 58, 24, BLUE, 12); arrow(cx, x + 62, y + 90, x + 78, y + 90, INK, 1.6); tile(cx, "13", x + 82, y + 78, 28, 24, OK, 13)
    T(cx, "Щом x изчезна при опростяването, отговорът е един и същ за всяко x.", M + CW / 2, y + 124, 10, INK, "c"); y += H + 10
    H = 96; head_box(cx, y, H, "Първо опрости, после замествай: x = 10", OK); T(cx, "(2x − 1)² − 4x(x − 2) =", M + 12, y + 42, 14.5); T(cx, "= 4x² − 4x + 1 − 4x² + 8x = 4x + 1", M + 12, y + 64, 14.5); T(cx, "4 · 10 + 1 = 41", M + 12, y + 85, 15.5, OK); T(cx, "вместо 19² − 40 · 8", M + CW - 12, y + 85, 10.5, MUTED, "r"); assert 19**2 - 40*8 == 41; y += H + 10
    return warn(cx, y, "Минус пред формула: първо сложи резултата в скоба, после обърни знаците. −(x² − 4) = −x² + 4.")
run("7-math-klett-30-formuli-prilozhenie", draw)
