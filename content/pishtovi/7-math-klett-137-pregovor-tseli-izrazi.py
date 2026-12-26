# Пищов: Преговор „Цели изрази“ — двупосочен път: разкриване ⇄ разлагане; пет чести грешки
from common import *
same(lambda x: (2*x-3)**2 - (x+1)*(x-1), lambda x: 3*x*x - 12*x + 10); same(lambda x: 3*x**3 - 12*x, lambda x: 3*x*(x-2)*(x+2)); same(lambda x, y: -2*x**2*y * 3*x*y**3, lambda x, y: -6*x**3*y**4, 2)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА · ПРЕГОВОР", "Цели изрази", "Едни и същи формули, четени в двете посоки.") + 4; H = 214; box(cx, M, y, CW, H, INK, .02); xl, xr = M + 14, M + 208; T(cx, "произведение", M + 84, y + 20, 12.5, BLUE, "c"); T(cx, "сбор", M + 284, y + 20, 12.5, ACCENT, "c"); arrow(cx, M + 146, y + 13, M + 240, y + 13, BLUE, 2.2, None, 8); arrow(cx, M + 240, y + 22, M + 146, y + 22, ACCENT, 2.2, [5, 3], 8)
    for i, (a, b) in enumerate((("a(b + c)", "ab + ac"), ("(a ± b)²", "a² ± 2ab + b²"), ("(a + b)(a − b)", "a² − b²"), ("(a ± b)³", "a³ ± 3a²b + 3ab² ± b³"), ("(a − b)(a² + ab + b²)", "a³ − b³"), ("(a + b)(a² − ab + b²)", "a³ + b³"))): q = y + 48 + i * 25; i % 2 == 0 and box(cx, M + 6, q - 17, CW - 12, 25, BLUE, .05, 5, .1); T(cx, a, M + 164, q, 13.2, BLUE, "r"); T(cx, "=", M + 178, q, 13, INK, "c"); T(cx, b, M + 194, q, 13.2, ACCENT)
    T(cx, "надясно: разкриваш скоби", M + 14, y + 206, 9.8, BLUE); T(cx, "наляво: разлагаш на множители", M + CW - 14, y + 206, 9.8, ACCENT, "r"); y += H + 9
    H = 71; box(cx, M, y, CW, H, OK, .05, lw=1.4); T(cx, "Едночлен в нормален вид", M + 10, y + 18, 11.8, OK); T(cx, "−2x²y · 3xy³ = −6x³y⁴", M + 12, y + 45, 15); T(cx, "коефициент −6", M + CW - 12, y + 38, 11, INK, "r"); T(cx, "степен 3 + 4 = 7", M + CW - 12, y + 54, 11, INK, "r"); T(cx, "числата по числата, показателите се събират", M + 12, y + 63, 9.4, MUTED); y += H + 9
    H = 94; head_box(cx, y, H, "Решени задачи", VIOLET); T(cx, "(2x − 3)² − (x + 1)(x − 1) =", M + 12, y + 39, 12.6); T(cx, "= 4x² − 12x + 9 − (x² − 1) = 3x² − 12x + 10", M + 12, y + 58, 12.6, OK); T(cx, "3x³ − 12x = 3x(x² − 4) = 3x(x − 2)(x + 2)", M + 12, y + 81, 12.6, OK); y += H + 9
    H = 82; box(cx, M, y, CW, H, BAD, .06, lw=1.5); T(cx, "Най-честите грешки", M + 10, y + 18, 11.8, BAD)
    for i, (a, b) in enumerate((("(a − b)² = a² − b²", "има среден член"), ("−(x² − 1) = −x² − 1", "вярно: −x² + 1"), ("(2x)² = 2x²", "вярно: 4x²"))): q = y + 36 + i * 18; w = T(cx, a, M + 14, q, 12); seg(cx, [(M + 12, q + 2), (M + 16 + w, q - 9)], BAD, 1.8); T(cx, b, M + CW - 14, q, 11.4, OK, "r")
    return y + H
run("7-math-klett-137-pregovor-tseli-izrazi", draw)
