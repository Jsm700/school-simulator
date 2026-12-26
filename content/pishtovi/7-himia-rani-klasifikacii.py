# Пищов: Ранни класификации — времева линия с рисунка: триади като везна, спирала на цилиндър, октави като клавиши
from chem2 import *
assert (7 + 39) / 2 == 23
def draw(cx):
    y = title(cx, "ХИМИЯ", "Ранни класификации", "Как хората подреждали елементите преди Менделеев.") + 4; w = (CW - 9) / 2; H = 86
    box(cx, M, y, w, H, BLUE, .05, lw=1.6); T(cx, "Лавоазие", M + 10, y + 19, 12.6, BLUE); T(cx, "около 30 елемента", M + 10, y + 34, 10, MUTED); [(box(cx, M + 10 + i * 82, y + 42, 78, 34, c, .16, 6, 1.3), T(cx, s, M + 49 + i * 82, y + 63, 12, c, "c")) for i, (s, c) in enumerate((("метали", ACCENT), ("неметали", BLUE)))]
    x = M + w + 9; box(cx, x, y, w, H, OK, .05, lw=1.6); T(cx, "Далтон, Берцелиус", x + 10, y + 19, 12.6, OK); T(cx, "всеки елемент = свой атом", x + 10, y + 37, 10.4); T(cx, "със своя маса. Берцелиус", x + 10, y + 51, 10.4); T(cx, "мери 45, а Каницаро:", x + 10, y + 65, 10.4); T(cx, "още по-точно", x + 10, y + 79, 10.4); y += H + 9; H = 122
    box(cx, M, y, CW, H, ACCENT, .05, lw=1.7); T(cx, "Дьоберайнер: триади", M + 10, y + 20, 13, ACCENT)
    for i, (s, A) in enumerate((("Li", 7), ("Na", 23), ("K", 39))): X = M + 36 + i * 62; el(cx, X, y + 56 - (i == 1) * 0, s, 18); T(cx, str(A), X, y + 92, 15, ACCENT if i == 1 else INK, "c")
    T(cx, "трима сходни; средният е", M + 212, y + 44, 10.8); T(cx, "по средата и по маса:", M + 212, y + 59, 10.8); T(cx, "(7 + 39) : 2 = 23", M + 212, y + 84, 15, ACCENT); T(cx, "и така: Ca, Sr, Ba;  Cl, Br, I", M + 12, y + 113, 10.4, MUTED); y += H + 9; H = 150
    box(cx, M, y, w, H, VIOLET, .05, lw=1.7); T(cx, "Дьо Шанкуртоа: спирала", M + 10, y + 20, 12, VIOLET); X, t, b, R = M + 52, y + 38, y + 136, 30; cx.new_path(); cx.rectangle(X - R, t, 2 * R, b - t); fill(cx, (.92, .90, .98)); [seg(cx, [(X + s * R, t), (X + s * R, b)], INK, 1.6) for s in (-1, 1)]; [(cx.save(), cx.translate(X, q), cx.scale(1, .22), cx.new_path(), cx.arc(0, 0, R, 0, TAU), cx.restore(), cx.set_source_rgb(*INK), cx.set_line_width(1.6), cx.stroke()) for q in (t, b)]
    for k in range(3): seg(cx, [(X - R * math.cos(math.pi * i / 20), t + 10 + k * 28 + 14 * i / 20 + 5 * math.sin(math.pi * i / 20)) for i in range(21)], VIOLET, 2)
    seg(cx, [(X, t + 8), (X, b)], ACCENT, 1.3, [3, 3]); [el(cx, X, t + 23 + k * 28, s, 9) for k, s in enumerate(("Li", "Na", "K"))]; [T(cx, s, M + 88, y + 56 + i * 15, 9.2) for i, s in enumerate(("елементите вървят", "по спирала върху", "цилиндър, по маса"))]; T(cx, "сходните са един", M + 92, y + 108, 10.2, ACCENT); T(cx, "под друг", M + 92, y + 122, 10.2, ACCENT)
    x = M + w + 9; box(cx, x, y, w, H, BAD, .05, lw=1.7); T(cx, "Нюландс: октави", x + 10, y + 20, 12, BAD); L = ("Li", "Be", "B", "C", "N", "O", "F", "Na"); kw = 20.2
    for i, s in enumerate(L): area(cx, (x + 10 + i * kw, y + 34, kw, 56), BAD if i in (0, 7) else MUTED, None, .55 if i in (0, 7) else .94, 1.2); T(cx, s, x + 10 + (i + .5) * kw, y + 82, 10.6, INK, "c"); T(cx, str(i + 1), x + 10 + (i + .5) * kw, y + 103, 9.4, BAD if i in (0, 7) else MUTED, "c")
    [area(cx, (x + 10 + i * kw - 5, y + 34, 10, 30), INK, None, 0, .6) for i in (1, 2, 4, 5, 6)]; T(cx, "осмият прилича на първия,", x + 10, y + 122, 10.2); T(cx, "като нотите: до… до", x + 10, y + 137, 10.2); y += H + 9
    H = 74; box(cx, M, y, CW, H, INK, .04, lw=1.4); T(cx, "Защо не е стигнало?", M + 10, y + 19, 11.6, BAD); T(cx, "Правилата важали само за част от елементите. Много още не били открити.", M + 10, y + 37, 9.5); T(cx, "Но идеята вече е родена: свойствата се ПОВТАРЯТ.", M + 10, y + 60, 12.4, OK); return y + H
run("7-himia-rani-klasifikacii", draw)
