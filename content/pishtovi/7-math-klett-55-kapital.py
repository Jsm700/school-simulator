# Пищов: Задачи от капитал — прасенцето с 2000 €, трите срока по 3 месеца, обратната задача
from common import *
assert 2000 * .02 / 4 == 10 and 2000 + 3 * 10 == 2030 and abs(1560 / 1.04 - 1500) < 1e-9
films("7-math-klett-55"); import bank as B
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Задачи от капитал") + 3; h = 104; box(cx, M, y, CW, h, OK, .08, lw=1.6); film(cx, M + 50, y + 52, .34, lambda c: B.pile(c, 0, 26, 1, 6, 6)); subs(cx, "K", "0", M + 36, y + 84, 16); T(cx, "внасяш", M + 50, y + 97, 9.4, MUTED, "c"); T(cx, "+", M + 104, y + 58, 22, INK, "c"); film(cx, M + 150, y + 52, .34, lambda c: B.pile(c, 0, 26, 1, 2, 2)); T(cx, "L", M + 150, y + 84, 16, OK, "c"); T(cx, "лихва", M + 150, y + 97, 9.4, MUTED, "c"); T(cx, "=", M + 194, y + 58, 22, INK, "c")
    x = M + 216; w = subs(cx, "K", "1", x, y + 34, 18); T(cx, " =", x + w, y + 34, 18); q = x + w + 28; w = subs(cx, "K", "0", q, y + 34, 18); T(cx, " + L", q + w, y + 34, 18); T(cx, "L = p% ·", x, y + 62, 14, OK); subs(cx, "K", "0", x + text_w(cx, "L = p% · ", 14), y + 62, 14, OK); T(cx, "проста лихва: всеки срок", x, y + 82, 9.6); T(cx, "само върху началните пари", x, y + 95, 9.6); y += h + 8
    h = 84; box(cx, M, y, CW, h, BLUE, .05, lw=1.4); T(cx, "Процентът p е за година. За по-кратък срок го делим:", M + 10, y + 16, 10.8, BLUE)
    for i, (n, k, s) in enumerate((("12 месеца", 12, "p"), ("6 месеца", 6, "p : 2"), ("3 месеца", 3, "p : 4"))):
        x = M + 12 + i * 122; [(cx.new_path(), cx.rectangle(x + j * 8.6, y + 28, 8, 16), fill(cx, BLUE if j < k else WHITE, .75 if j < k else 1, INK, .8)) for j in range(12)]; T(cx, n, x, y + 58, 10.4); T(cx, s, x + 100, y + 60, 15, BLUE, "r"); 
    T(cx, "две полугодия", M + 134, y + 74, 8.8, MUTED); T(cx, "четири тримесечия", M + 256, y + 74, 8.8, MUTED); y += h + 8
    H = 176; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Решена задача", M + 10, y + 17, 12, VIOLET); T(cx, "2000 € за 9 месеца, срок 3 месеца, 2% годишно.", M + 104, y + 17, 9.8); X = [M + 52 + i * 90 for i in range(4)]; by = y + 104
    for i, v in enumerate((2000, 2010, 2020, 2030)):
        cx.new_path(); cx.rectangle(X[i] - 24, by - 46, 48, 46); fill(cx, (.99, .86, .45), 1, INK, 1.2); [(cx.new_path(), cx.rectangle(X[i] - 24, by - 46 - 8 * (j + 1), 48, 8), fill(cx, OK, .75, INK, 1)) for j in range(i)]; T(cx, f"{v} €", X[i], by - 18, 11.5, INK, "c"); T(cx, ("сега", "3 мес.", "6 мес.", "9 мес.")[i], X[i], by + 13, 9.8, MUTED, "c"); i and (arrow(cx, X[i] - 62, by - 24, X[i] - 28, by - 24, OK, 1.8, None, 6), T(cx, "+10 €", X[i] - 45, by - 30, 10, OK, "c"))
    T(cx, "Срокове: 9 : 3 = 3", M + 12, y + 137, 10.6); T(cx, "За срок: 2% : 4 = 0,5%", M + 124, y + 137, 10.6); T(cx, "0,5% от 2000 = 10 €", M + 254, y + 137, 10.6); T(cx, "2000 + 3 · 10 = 2030 €", M + CW / 2, y + 162, 16, OK, "c"); y += H + 8
    w = (CW - 8) / 2; h = 98; box(cx, M, y, w, h, ACCENT, .05, lw=1.4); T(cx, "Наобратно: колко е внесено?", M + 10, y + 16, 10.4, ACCENT); T(cx, "След година при 4% има 1560 €.", M + 10, y + 32, 9.4); T(cx, "x + 0,04x = 1560", M + 10, y + 52, 12.5); T(cx, "1,04x = 1560", M + 10, y + 69, 12.5); T(cx, "x = 1500 €", M + 10, y + 88, 14, OK)
    x = M + w + 8; box(cx, x, y, w, h, BAD, .06, lw=1.4); T(cx, "Внимавай!", x + 10, y + 16, 11, BAD); T(cx, "4% от 1560 не е лихвата.", x + 10, y + 34, 10.4); T(cx, "Процентът е от началните", x + 10, y + 52, 10.4); T(cx, "пари, а тях ги търсиш.", x + 10, y + 66, 10.4); T(cx, "Кредит: връщаш сума + лихва.", x + 10, y + 87, 9.6, MUTED); return y + h
run("7-math-klett-55-kapital", draw)
