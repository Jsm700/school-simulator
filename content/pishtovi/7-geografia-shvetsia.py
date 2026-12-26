# Пищов: Швеция — карта с Кируна, горите, планините и Стокхолм; отстрани с какво живее
from maps import *
films("7-geografia-shvetsia"); import sweden as W
def draw(cx):
    y = title(cx, "ГЕОГРАФИЯ", "Швеция", "Най-голямата по площ скандинавска държава.") + 2; H = 402; w = 196; m = Map(M, y, w, H, 16.6, 62.4, 1560); m.draw(cx, lambda n: (.99, .90, .55) if n == "Sweden" else None, lw=.9); r = __import__("random").Random(5)
    for lo, la in ((14.6, 60.6), (16.6, 61.6), (15.4, 62.4), (17.4, 63.2), (18.6, 64.2), (16.9, 64.5), (20.4, 65.4), (15.4, 57.4), (13.9, 58.0), (19.0, 65.4), (14.2, 61.6)): film(cx, *m.P(lo, la), .24, lambda c: W.tree(c, 0, 0, 80, 1))
    for lo, la in ((13.2, 63.6), (14.4, 65.0), (15.6, 66.4), (17.2, 67.7), (12.7, 62.4)): X, Y = m.P(lo, la); cx.new_path(); [cx.line_to(X + a, Y + b) for a, b in ((-9, 7), (0, -8), (9, 7))]; cx.close_path(); fill(cx, (.62, .60, .62), 1, INK, .9); cx.new_path(); [cx.line_to(X + a, Y + b) for a, b in ((-3.4, -2), (0, -8), (3.4, -2), (0, -.5))]; cx.close_path(); fill(cx, WHITE)
    film(cx, *m.P(20.9, 67.6), .19, lambda c: W.mine(c, 0, 0, 100, 1)); m.pin(cx, 18.07, 59.33, "Стокхолм", 10.5, "l"); m.label(cx, 10.7, 61.0, "Норвегия", 9.4, MUTED); m.label(cx, 20.2, 57.0, "Балтийско", 9.4, BLUE, False); T(cx, "море", m.P(20.2, 57)[0], m.P(20.2, 57)[1] + 11, 9.4, BLUE, "c"); X, Y = m.P(20.6, 67.6); T(cx, "желязна руда", X, Y - 14, 9.6, INK, "c"); m.label(cx, 12.0, 65.9, "Скандинавски", 8.8); m.label(cx, 12.0, 65.55, "планини", 8.8); m.frame(cx)
    x = M + w + 8; w2 = CW - w - 8; h = 95
    def card(i, t, c, a): yy = y + i * (h + 7.3); box(cx, x, yy, w2, h, c, .06, lw=1.3); T(cx, t, x + 10, yy + 17, 11.5, c); [T(cx, s, x + 10, yy + 32 + k * 12, 9.4) for k, s in enumerate(a)]; return yy
    yy = card(0, "Гори", OK, ("дървесина, хартия, мебели",)); film(cx, x + 34, yy + 86, .30, lambda c: W.logs(c, 0, 0, 100, 1)); film(cx, x + 90, yy + 66, .38, lambda c: W.paper(c, 0, 0, 100, 1)); film(cx, x + 136, yy + 68, .36, lambda c: W.chair(c, 0, 0, 100, 1))
    yy = card(1, "Желязна руда", (.55, .30, .22), ("на север, с високо", "съдържание на метал")); film(cx, x + 46, yy + 88, .30, lambda c: W.mine(c, 0, 0, 100, 1)); film(cx, x + 128, yy + 74, .42, lambda c: W.ore(c, 0, 0, 100, 1))
    yy = card(2, "Високи технологии", BLUE, ("автомобили, телефони",)); film(cx, x + 56, yy + 88, .44, lambda c: W.car(c, 0, 0, 1, 1)); film(cx, x + 142, yy + 64, .30, lambda c: W.phone(c, 0, 0, 1, 1))
    yy = card(3, "Конституционна монархия", VIOLET, ("кралят е държавен глава,", "управляват парламентът", "и правителството")); film(cx, x + 144, yy + 84, .24, lambda c: W.crown(c, 0, 0, 100, 1)); y += H + 8
    h = 82; box(cx, M, y, CW, h, (.80, .52, 0), .08, lw=1.5); T(cx, "Скандинавски модел", M + 12, y + 18, 12.5, (.70, .44, 0)); T(cx, "висок стандарт и социална държава", M + 150, y + 18, 9)
    for i, (n, fn, sc) in enumerate((("училище", lambda c: W.school(c, 0, 0, 100, 1), .34), ("болница", lambda c: W.hospital(c, 0, 0, 100, 1), .32), ("детска градина", lambda c: W.kindergarten(c, 0, 0, 100, 1), .34), ("пенсии", lambda c: W.pensioner(c, 0, 0, .14, 1), 1))): X = M + CW * (i + .5) / 4; film(cx, X, y + (62 if i < 3 else 52), sc, fn); T(cx, n, X, y + 77, 9.6, INK, "c")
    return y + h
run("7-geografia-shvetsia", draw)
