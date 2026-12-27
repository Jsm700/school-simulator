# Пищов: „По жътва“ — нивата под жестокото слънце, песента над нея; лентата, прекършена от „Но“
from bel2 import *
PEN = dict(hair=(.42, .28, .16), shirt=(.96, .95, .90), pants=(.62, .24, .26), kind="lady")
def penka(cx, x, y, s, expr="smile", **k): person(cx, x, y, s, PEN, expr, **k); film(cx, x, y, s, lambda c: (c.new_path(), c.move_to(-44, -160), c.curve_to(-48, -222, 48, -222, 44, -160), c.curve_to(34, -194, -34, -194, -44, -160), c.close_path(), c.set_source_rgb(1, 1, 1), c.fill_preserve(), c.set_source_rgb(*INK), c.set_line_width(3), c.stroke()))
def draw(cx):
    y = title(cx, "БЕЛ, ЛИТЕРАТУРА", "„По жътва“ на Елин Пелин", "Разказ от 1904 г. Песента над нивите на Софийско поле.") + 3; H = 214
    with pic(cx, y, H, (1, .80, .46), (1, .93, .70)):
        sunny(cx, 330, 38, 22, (1, .58, .20)); peaks(cx, [(0, 98), (80, 72), (190, 96), (280, 78), (CW, 94)], (.80, .70, .56), H); cx.new_path(); cx.rectangle(0, 110, CW, H); fill(cx, (.93, .77, .36), 1, INK, 1); [wheat(cx, 8 + i * 14.6, 146 + (i * 7) % 11, 30) for i in range(26)]; person(cx, 88, 164, .36, dict(YOUNG, shirt=(.95, .94, .88)), "open", arms={"r": dict(hand=(60, -100))}); penka(cx, 272, 164, .36, arms={"l": dict(hand=(-64, -92)), "r": dict(hand=(62, -86))})
        cx.new_path(); cx.arc(246, 122, 9, .6, 4.4); cx.set_source_rgb(.55, .58, .64); cx.set_line_width(3); cx.stroke(); [wheat(cx, 296 + k * 4, 138 - abs(k) , 22) for k in (-1, 0, 1)]; [wheat(cx, 4 + i * 17, 212 + (i * 5) % 9, 30) for i in range(23)]
        for k, (a, b) in enumerate(((118, 78), (144, 58), (172, 68), (200, 50), (226, 62))): dot(cx, a, b, 4, VIOLET); seg(cx, [(a + 3.4, b), (a + 3.4, b - 16)], VIOLET, 1.8); seg(cx, [(a + 3.4, b - 16), (a + 9, b - 11)], VIOLET, 2)
        tag(cx, "Никола", 88, 206, 10.4); tag(cx, "Пенка", 272, 206, 10.4); tag(cx, "песента: „чиста като извор“", 16, 24, 11, VIOLET, "l"); tag(cx, "„Тежко и душно“", 366, 84, 10.4, RD, "r")
    y += H + 8; H = 112; box(cx, M, y, CW, H, RD, .03, lw=1.5); m = M + CW / 2; rect(cx, M + 10, y + 12, CW / 2 - 24, 50, mix(ENERGY, WHITE, .70), 1.4, 5); T(cx, "труд, вяра, радост", M + 96, y + 32, 11.6, INK, "c"); T(cx, "„Бог ни помага!“", M + 96, y + 50, 11, OK, "c")
    rect(cx, m + 14, y + 12, CW / 2 - 24, 50, (.42, .44, .52), 1.4, 5); T(cx, "къси изречения, удари", m + 95, y + 32, 11, WHITE, "c"); T(cx, "„Боже! Пак жертва!“", m + 95, y + 50, 11.4, WHITE, "c"); poly(cx, [(m - 12, y + 8), (m + 12, y + 8), (m + 3, y + 36), (m + 13, y + 38), (m - 4, y + 70), (m - 1, y + 44), (m - 13, y + 42)], RD, 1.3); T(cx, "„Но ето че дотича…“", m, y + 86, 13, RD, "c"); T(cx, "едно „но“ обръща целия разказ", m, y + 103, 10, INK, "c"); y += H + 8
    y = cards(cx, y, [("Песента на Пенка", VIOLET, ["любовно признание", "и лошо предчувствие: бори се „с някое злокобно съмнение“"]), ("Краят", INK, ["„Пенке, моя радост, моя песен!“", "Полето празнува „тъжен празник“."])], z=10.2) + 8
    return card(cx, M, y, CW, "", BLUE, [("Човекът е по-ценен от хляба.", BLUE, 11.4), "Елин Пелин (1877–1949), „художник на българското село“."], 10, al="c")
run("7-bel-lit-po-zhatva", draw)
