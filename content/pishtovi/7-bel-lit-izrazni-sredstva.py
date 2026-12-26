# Пищов: Изразни средства — пътни знаци покрай стиха: знак, име, цитат, какво прави
from lit import *
def sign(cx, x, y, k, c, s):
    seg(cx, [(x, y + 6), (x, y + 24)], MUTED, 3.4)
    if k == 0: cx.new_path(); cx.arc(x, y, 14.5, 0, TAU); fill(cx, WHITE, 1, c, 3.4)
    if k == 1: cx.new_path(); [cx.line_to(x + a, y + b) for a, b in ((0, -17), (17, 12), (-17, 12))]; cx.close_path(); cx.set_line_join(1); fill(cx, WHITE, 1, c, 3.2)
    if k == 2: cx.new_path(); rrect(cx, x - 14, y - 14, 28, 28, 4); fill(cx, c, 1, INK, 1.2)
    if k == 3: cx.new_path(); [cx.line_to(x + a, y + b) for a, b in ((0, -18), (18, 0), (0, 18), (-18, 0))]; cx.close_path(); fill(cx, ENERGY, 1, INK, 1.4)
    s(cx, x, y)
A = lambda *a, **k: (lambda cx, x, y: arrow(cx, x + a[0], y + a[1], x + a[2], y + a[3], k.get("c", INK), 2, None, 6)); L = lambda s, z=13, c=INK, d=5: (lambda cx, x, y: T(cx, s, x, y + d, z, c, "c")); both = lambda *f: (lambda cx, x, y: [g(cx, x, y) for g in f])
def draw(cx):
    y = title(cx, "БЕЛ, ЛИТЕРАТУРА", "„На прощаване“: изразните средства", "Като пътни знаци: показват коя дума е важна.") + 3
    S = (("Анафора", "„там, дето… там, дето…“", "еднакво начало на стиховете", 2, BLUE, both(lambda cx, x, y: [seg(cx, [(x - 9, y - 6 + i * 6), (x + 9, y - 6 + i * 6)], WHITE, 1.6) or seg(cx, [(x - 9, y - 6 + i * 6), (x - 3, y - 6 + i * 6)], ENERGY, 3.4) for i in range(3)])), ("Епанафора", "„в земята, / в земята“", "краят става начало", 2, BLUE, both(A(-9, 5, 7, 5, c=WHITE), A(9, -5, -7, -5, c=WHITE))),
         ("Етимологична фигура", "„черни чернеят“", "две думи с един корен", 0, OK, L("2×", 13)), ("Инверсия", "„майко юнашка“", "епитетът е след думата", 0, OK, both(A(-4, 8, -4, -8), A(5, -8, 5, 8))),
         ("Постоянен епитет", "„либе хубаво“", "трайна двойка от песните", 3, ENERGY, L("∞", 17)), ("Синекдоха", "„бащино огнище“", "част вместо цялото: домът", 3, ENERGY, lambda cx, x, y: house(cx, x, y + 7, .42)),
         ("Метафора", "„куршум пропей“, „тежка чужбина“", "преносно значение", 1, RD, L("!", 17, INK, 9)), ("Антитеза", "„пътят е страшен, но славен“", "две противоположности", 1, RD, both(A(1, 4, 9, 4), A(-1, 4, -9, 4))),
         ("Градация", "„хайдутин, бунтовник“", "всяка следваща е по-силна", 2, VIOLET, lambda cx, x, y: [(cx.new_path(), cx.rectangle(x - 10 + i * 7, y + 8 - (i + 1) * 5, 5, (i + 1) * 5), fill(cx, WHITE)) for i in range(3)]), ("Поанта", "„стига ми тая награда“", "силният финал", 2, VIOLET, L("✓", 16, WHITE)))
    w = (CW - 8) / 2; h = 69
    for i, (n, q, d, k, c, s) in enumerate(S): x = M + (i % 2) * (w + 8); yy = y + (i // 2) * (h + 6); cc = ACCENT if k == 3 else c; box(cx, x, yy, w, h, cc, .05, lw=1.3); sign(cx, x + 24, yy + 27, k, c, s); T(cx, n, x + 48, yy + 17, 11.4, cc); e = para(cx, q, x + 48, yy + 32, w - 52, 9.6, INK, 1.2); T(cx, d, x + 10 if text_w(cx, d, 8.7) > w - 56 and False else x + 48, yy + 62, 8.4, MUTED) if text_w(cx, d, 8.4) < w - 50 else para(cx, d, x + 48, e, w - 52, 8.2, MUTED, 1.1)
    y += 5 * (h + 6) + 2; H = 50; box(cx, M, y, CW, H, OK, .05, lw=1.4); T(cx, "Осмосричен стих, силабическо стихосложение", M + 10, y + 19, 11.6, OK); T(cx, "като в народната песен. Епифора в творбата няма.", M + 10, y + 37, 10.6); y += H + 8
    return warn(cx, y, "Не стига да назовеш средството. Кажи и какво внушава.")
run("7-bel-lit-izrazni-sredstva", draw)
