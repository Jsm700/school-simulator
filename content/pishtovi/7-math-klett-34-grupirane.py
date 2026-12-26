# Пищов: Групиране — четирима по двама: всяка двойка изнася своето и двете врати трябва да отварят с един и същ ключ (скобата)
from common import *
same(lambda x, y: x*y - x + 2*y - 2, lambda x, y: (y-1)*(x+2), 2); same(lambda a, x: a*x - 5*a - 3*x + 15, lambda a, x: (x-5)*(a-3), 2); same(lambda a, b: a*a - 2*a*b + b*b - 9, lambda a, b: (a-b-3)*(a-b+3), 2)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Разлагане чрез групиране", "Четири члена, общ множител няма. Раздели ги по двойки.") + 4; H = 246; box(cx, M, y, CW, H, INK, .02); q = y + 34
    P = [("xy", BLUE), ("−x", BLUE), ("+2y", ACCENT), ("−2", ACCENT)]; [tile(cx, s, M + 32 + i * 80 + (0 if i < 2 else 6), y + 14, 66, 34, c, 19, .16) for i, (s, c) in enumerate(P)]
    for i, c in ((0, BLUE), (1, ACCENT)):
        x = M + 32 + i * 166; seg(cx, [(x + 4, y + 54), (x + 4, y + 60), (x + 142, y + 60), (x + 142, y + 54)], c, 1.8, None if i == 0 else [4, 3]); T(cx, "изнасям " + ("x", "2")[i], x + 73, y + 76, 10.5, c, "c"); arrow(cx, x + 73, y + 82, x + 73, y + 98, c, 1.8)
        T(cx, ("x", "+ 2")[i], x + 22, y + 124, 20, c, "c"); box(cx, x + 42, y + 103, 84, 32, OK, .2, 7, 2); T(cx, "(y − 1)", x + 84, y + 125, 19, OK, "c")
    cx.new_path(); cx.move_to(M + 116, y + 138); cx.curve_to(M + 116, y + 168, M + 282, y + 168, M + 282, y + 138); cx.set_source_rgb(*OK); cx.set_line_width(2); cx.stroke(); T(cx, "еднакви!", M + 199, y + 155, 11.5, OK, "c"); arrow(cx, M + 199, y + 162, M + 199, y + 184, OK, 2, None, 8); S = (("(y − 1)", OK), ("(", INK), ("x", BLUE), (" + 2", ACCENT), (")", INK)); z = 25; x = M + 199 - sum(text_w(cx, k, z) for k, _ in S) / 2
    for k, c in S: x += T(cx, k, x, y + 212, z, c)
    T(cx, "Скобите не съвпадат? Размести членовете и опитай с друга двойка.", M + CW / 2, y + 234, 10, MUTED, "c"); y += H + 10
    H = 98; head_box(cx, y, H, "Минус пред втората група: знаците вътре се обръщат", BAD, z=11.5); T(cx, "ax − 5a − 3x + 15 =", M + 12, y + 42, 15); T(cx, "= a(x − 5) − 3(x − 5) = (x − 5)(a − 3)", M + 12, y + 66, 15); T(cx, "−3 · (−5) = +15, значи вътре е − 5", M + 12, y + 87, 10.8, BAD); y += H + 10
    H = 78; head_box(cx, y, H, "Понякога групата е три и един", VIOLET); T(cx, "a² − 2ab + b² − 9 = (a − b)² − 3² =", M + 12, y + 43, 14.5); T(cx, "= (a − b − 3)(a − b + 3)", M + 12, y + 66, 15.5, OK); y += H + 10
    return warn(cx, y, "x(y − 1) + 2(y − 1) още не е разложено: има плюс отвън.")
run("7-math-klett-34-grupirane", draw)
