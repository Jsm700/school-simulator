# Пищов: Художественият текст — едно и също събитие през два прозореца: новина и разказ
from common import *
def draw(cx):
    y = title(cx, "БЕЛ, ЕЗИК", "Художественият текст", "Една и съща буря, видяна през два прозореца.") + 3; w = (CW - 10) / 2; H = 184
    for i, (n, c) in enumerate((("Медиен текст", BLUE), ("Художествен текст", VIOLET))):
        x = M + i * (w + 10); box(cx, x, y, w, H, c, .05, lw=1.6); T(cx, n, x + w / 2, y + 19, 12.6, c, "c"); X, Y, W_, HH = x + 14, y + 28, w - 28, 74; cx.save(); cx.rectangle(X, Y, W_, HH); cx.clip(); g = cairo.LinearGradient(0, Y, 0, Y + HH)
        [g.add_color_stop_rgb(k, *q) for k, q in (((0, (.62, .68, .76)), (1, (.86, .90, .94))) if i == 0 else ((0, (.20, .16, .38)), (1, (.86, .52, .56))))]; cx.set_source(g); cx.paint(); cx.new_path(); cx.rectangle(X, Y + 58, W_, 20); fill(cx, (.48, .58, .42) if i == 0 else (.18, .20, .26))
        if i == 0:
            [dot(cx, X + a, Y + 16 + b, q, (.92, .94, .97)) for a, b, q in ((30, 0, 11), (44, -3, 14), (60, 1, 11), (100, 6, 9), (113, 4, 11))]; [seg(cx, [(X + 26 + k * 9, Y + 30), (X + 22 + k * 9, Y + 42)], BLUE, 1.3) for k in range(5)]; area_ = [(X + 92, Y + 60), (X + 92, Y + 42), (X + 108, Y + 32), (X + 124, Y + 42), (X + 124, Y + 60)]; cx.new_path(); [cx.line_to(*p) for p in area_]; cx.close_path(); fill(cx, WHITE, 1, INK, 1.1)
        else:
            cx.new_path(); cx.move_to(X + 6, Y + 40); [cx.curve_to(X + a, Y + b, X + c_, Y + d, X + e, Y + f) for a, b, c_, d, e, f in ((30, -8, 52, 44, 76, 22), (94, 6, 112, 6, 126, 20))]; cx.set_source_rgb(.60, .90, .62); cx.set_line_width(9); cx.set_line_cap(1); cx.stroke(); dot(cx, X + 128, Y + 20, 7.5, (.60, .90, .62)); dot(cx, X + 131, Y + 18, 1.7, INK); seg(cx, [(X + 135, Y + 22), (X + 145, Y + 25)], BAD, 1.8); seg(cx, [(X + 145, Y + 25), (X + 149, Y + 22)], BAD, 1.4); [seg(cx, [(X + 60 + k * 26, Y + 38), (X + 55 + k * 26, Y + 48), (X + 61 + k * 26, Y + 48), (X + 56 + k * 26, Y + 59)], ENERGY, 1.8) for k in range(2)]
        cx.restore(); cx.new_path(); cx.rectangle(X, Y, W_, HH); cx.set_source_rgb(*INK); cx.set_line_width(2); cx.stroke(); seg(cx, [(X + W_ / 2, Y), (X + W_ / 2, Y + HH)], INK, 1.4)
        [T(cx, s, x + w / 2, y + 120 + k * 15, z, q, "c") for k, (s, z, q) in enumerate(((("„Буря удари селото", 10.6, INK), ("в 18 часа.“", 10.6, INK), ("информира, има източник", 9.6, c), ("проверимо е", 9.6, MUTED)) if i == 0 else (("„Змеят се върна", 10.6, INK), ("и небето заплака.“", 10.6, INK), ("въздейства на чувствата", 9.6, c), ("измислен свят", 9.6, MUTED))))]
    y += H + 9; H = 124; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Четирите белега", M + 10, y + 18, 12, VIOLET); w = (CW - 26) / 2
    for i, (a, b, c) in enumerate((("Условност", "светът е измислен от автора", BLUE), ("Образност", "картини с метафори, сравнения", OK), ("Изразителност", "буди чувства и фантазия", ACCENT), ("Свобода на езика", "диалектни, жаргонни, нови думи", BAD))): xx = M + 8 + (i % 2) * (w + 10); yy = y + 27 + (i // 2) * 46; box(cx, xx, yy, w, 40, c, .08, 6, 1.1); T(cx, a, xx + 9, yy + 16, 11.6, c); T(cx, b, xx + 9, yy + 31, 9)
    y += H + 9; H = 114; box(cx, M, y, CW, H, OK, .04, lw=1.4); T(cx, "Как се търсят: „Змейно“ от Петко Тодоров", M + 10, y + 18, 12, OK)
    for i, (a, b) in enumerate((("метафори", "„съхне“, „запуши душата“"), ("поетични думи", "„морен“, „злак“"), ("диалектни и разговорни", "„заизнича“, „черкова“"), ("авторска нова дума", "„изведряното“ небе"))): q = y + 40 + i * 19; T(cx, a, M + 14, q, 10.8, MUTED); T(cx, b, M + 170, q, 12)
    y += H + 9; return warn(cx, y, "Лирическият Аз не е самият автор. Пиши „лирическият герой казва“, а не „Ботев казва“.")
run("7-bel-ezik-hudozhestven-tekst", draw)
