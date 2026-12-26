# Пищов: Растителни тъкани — всяка тъкан като миниатюра под микроскоп, до нея къде е и какво прави
from bio import *
def draw(cx):
    y = title(cx, "БИОЛОГИЯ", "Растителни тъкани", "Екип от клетки, всяка с една работа.") + 4; H = 91; R = 36
    D = (("Образувателна", BAD, "делят се цял живот", "растежът: върхът на стъблото и корена"), ("Основна", GR2, "фотосинтезираща: в листата", "резервна: корени, семена, плодове"), ("Покривна", BLUE, "епидермис: устица, влакънца", "корк: по стъблата на дърветата"), ("Проводяща", ACCENT, "дървесинни цеви: вода нагоре", "ликови цеви: хранителни вещества"), ("Механична", BR, "дебели стени: здравина", "държи растението изправено"))
    for i, (n, c, a, b) in enumerate(D):
        Y = y + i * (H + 6); box(cx, M, Y, CW, H, c, .05, lw=1.6); X, Q = M + 48, Y + H / 2; cx.save(); cx.new_path(); cx.arc(X, Q, R, 0, TAU); cx.clip(); cx.set_source_rgb(*mix(c, WHITE, .88)); cx.paint(); r = random.Random(i)
        if i == 0:
            for j in range(-3, 4):
                for k in range(-3, 4): area(cx, (X + k * 13 + (j % 2) * 6 - 6, Q + j * 12 - 6, 13, 12), (.98, .82, .78), None, 0, 1); dot(cx, X + k * 13 + (j % 2) * 6, Q + j * 12, 3.6, NUC)
        if i == 1:
            for k in range(-3, 3): rrect(cx, X + k * 13, Q - 40, 12, 44, 5); fill(cx, (.86, .94, .76), 1, INK, 1); [dot(cx, X + k * 13 + 6 + r.uniform(-2.4, 2.4), Q - 30 + j * 7, 2.4, GR2) for j in range(5)]
            for a_, b_ in ((-26, 18), (-8, 16), (12, 18), (28, 16), (-16, 33), (4, 33), (22, 33)): E(cx, X + a_, Q + b_, 10, 8.4, (.98, .94, .80)); [dot(cx, X + a_ + r.uniform(-5, 5), Q + b_ + r.uniform(-4, 4), 1.9, ENERGY) for _ in range(4)]
        if i == 2:
            [S(cx, blob((X + a_, Q + b_), 15, 7, .16, 3 + k, 1.2, .8), (.84, .92, .98), t=1, lw=1) for k, (a_, b_) in enumerate(((-28, -22), (4, -28), (30, -18), (-32, 6), (32, 10), (-22, 28), (6, 32), (30, 32)))]; [S(cx, [(X + s * 3, Q - 17), (X + s * 14, Q - 8), (X + s * 14, Q + 8), (X + s * 3, Q + 17), (X + s * 4, Q)], (.56, .78, .46), t=.95) for s in (-1, 1)]; E(cx, X, Q, 3, 12, INK)
        if i == 3:
            for a_, w_, cc in ((-30, 15, (.72, .86, .98)), (-13, 17, (.72, .86, .98)), (8, 13, (.98, .86, .66)), (23, 13, (.98, .86, .66))): area(cx, (X + a_, Q - 40, w_, 80), cc, None, 0, 1.4); [seg(cx, [(X + a_, Q - 34 + j * (9 if a_ < 0 else 24)), (X + a_ + w_, Q - 31 + j * (9 if a_ < 0 else 24))], INK, 1 if a_ < 0 else 1.6) for j in range(9 if a_ < 0 else 4)]
            arrow(cx, X - 14, Q + 24, X - 14, Q - 22, BLUE, 3, None, 9); arrow(cx, X + 21, Q - 20, X + 21, Q + 24, ACCENT, 3, None, 9)
        if i == 4: [(E(cx, X + a_ * 15 + (b_ % 2) * 7, Q + b_ * 14, 8.4, 8, (.78, .60, .40), 0, INK, 1.2), dot(cx, X + a_ * 15 + (b_ % 2) * 7, Q + b_ * 14, 3, WHITE)) for a_ in range(-3, 3) for b_ in range(-3, 4)]
        cx.restore(); cx.new_path(); cx.arc(X, Q, R, 0, TAU); cx.set_source_rgb(*INK); cx.set_line_width(2.4); cx.stroke(); T(cx, n, M + 98, Y + 27, 15, c); T(cx, a, M + 98, Y + 50, 11.4); T(cx, b, M + 98, Y + 69, 11.4 if len(b) < 34 else 10.4)
        if i == 2: T(cx, "дупка = устице:", M + CW - 10, Y + 18, 9, MUTED, "r"); T(cx, "газове и вода", M + CW - 10, Y + 29, 9, MUTED, "r")
        if i == 3: T(cx, "заедно: проводящо", M + CW - 10, Y + 18, 9, MUTED, "r"); T(cx, "снопче", M + CW - 10, Y + 29, 9, MUTED, "r")
    return y + 5 * H + 24
run("7-biologia-rastitelni-tukani", draw)
