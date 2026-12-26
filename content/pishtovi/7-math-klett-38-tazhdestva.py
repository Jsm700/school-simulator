# Пищов: Тъждества — трикът за числа на 5: ивицата от квадрата 65 × 65 се мести и става 60 × 70 + 25
from common import *
same(lambda a: (10*a+5)**2, lambda a: 100*a*(a+1) + 25); assert 65**2 == 4225 == 60*70 + 25; assert 35**2 == 1225 and 95**2 == 9025; same(lambda a, b: (a+b)**2 - (a-b)**2, lambda a, b: 4*a*b, 2); same(lambda x: (x+2)*(x-3) + x + 6, lambda x: x*x)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Тъждествата на работа", "Равенство, вярно при всяка стойност на буквите.") + 4; H = 236; box(cx, M, y, CW, H, INK, .02); T(cx, "65² за две секунди", M + CW / 2, y + 20, 13, INK, "c"); u = 1.75; A, b = 60 * u, 5 * u * 1.9; X, Y = M + 40, y + 48
    area(cx, (X, Y, A, A), BLUE); area(cx, (X + A, Y, b, A), BLUE, None, .88); area(cx, (X, Y + A, A, b), ACCENT, True); area(cx, (X + A, Y + A, b, b), OK, None, .3); T(cx, "60", X + A / 2, Y - 7, 13, VIOLET, "c"); T(cx, "5", X + A + b / 2, Y - 7, 12, VIOLET, "c"); T(cx, "60", X - 7, Y + A / 2 + 5, 13, VIOLET, "r"); T(cx, "5", X - 7, Y + A + b / 2 + 4, 12, VIOLET, "r"); T(cx, "65 · 65", X + A / 2, Y + A / 2 + 6, 17, INK, "c")
    P = M + 218; area(cx, (P, Y, A + b, A), BLUE); area(cx, (P + A, Y, b, A), BLUE, None, .88); area(cx, (P + A + b, Y, b, A), ACCENT, True); area(cx, (P, Y + A + 8, b, b), OK, None, .3); T(cx, "70", P + A / 2 + b, Y - 7, 13, VIOLET, "c"); T(cx, "60", P - 5, Y + A / 2 + 5, 13, VIOLET, "r"); T(cx, "60 · 70", P + A / 2 + 6, Y + A / 2 + 6, 17, INK, "c"); T(cx, "+ 25", P + b + 6, Y + A + 21, 13, OK); arrow(cx, X + A + b + 6, Y + A + b / 2, P - 22, Y + A - 20, ACCENT, 2.2, None, 8)
    S = (("65² = ", INK), ("6 · 7", BLUE), (" | ", MUTED), ("25", OK), (" = ", INK), ("42", BLUE), ("25", OK)); z = 21; x = M + CW / 2 - sum(text_w(cx, k, z) for k, _ in S) / 2
    for k, c in S: x += T(cx, k, x, y + 202, z, c)
    T(cx, "десетиците по следващото число, после залепи 25", M + CW / 2, y + 222, 10.3, INK, "c"); y += H + 9
    H = 66; head_box(cx, y, H, "Защо работи винаги", BLUE); T(cx, "(10a + 5)² = 100a² + 100a + 25 = 100a(a + 1) + 25", M + CW / 2, y + 40, 13, INK, "c"); T(cx, "35² = 1225     95² = 9025", M + CW / 2, y + 58, 11, MUTED, "c"); y += H + 9; w = (CW - 9) / 2; H = 118
    for i, (t, c, L) in enumerate((("Начин 1: едната страна", OK, ("(x + 2)(x − 3) + x + 6 =", "= x² − x − 6 + x + 6 =", "= x²")), ("Начин 2: разликата е 0", VIOLET, ("(a + b)² − (a − b)² = 4ab ?", "4ab − 4ab = 0", "вярно е")))):
        x = M + i * (w + 9); head_box(cx, y, H, t, c, x=x, w=w, z=11.5); [T(cx, s, x + 10, y + 42 + k * 22, (11.6, 11.6, 14)[k], c if k == 2 else INK) for k, s in enumerate(L)]; T(cx, ("преработвам я, докато стане другата", "лявата страна минус дясната")[i], x + 10, y + 107, 8.6, MUTED)
    y += H + 9; return warn(cx, y, "Не тръгвай от равенството, все едно вече е вярно. Работи с едната страна или с разликата.")
run("7-math-klett-38-tazhdestva", draw)
