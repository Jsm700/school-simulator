# Пищов: Франция — картата от филмчето: влакът, планините, реките и какво се произвежда къде
from maps import *
films("7-geografia-frantsia"); import frantsia as V
def draw(cx):
    y = title(cx, "ГЕОГРАФИЯ", "Франция", "Република, столица Париж. Най-голямата по площ в Западна Европа.") + 2; H = 308; s = CW / V.MW; Y0 = 150
    cx.save(); cx.new_path(); rrect(cx, M, y, CW, H, 8); cx.clip(); cx.translate(M, y); cx.scale(s, s); cx.translate(-V.MX, -Y0); cx.new_path(); cx.rectangle(0, 100, 700, 620); cx.set_source_rgb(*V.SEA); cx.fill(); cx.set_fill_rule(1)
    for g in V.GF.values():
        if not g.is_empty: V.pth(cx, V.rings(g), V.MP); cx.set_source_rgb(*V.LANDG); cx.fill_preserve(); cx.set_source_rgb(1, 1, 1); cx.set_line_width(1.6); cx.stroke()
    V.pth(cx, V.rings(V.METRO), V.MP); cx.set_source_rgb(.80, .90, .70); cx.fill_preserve(); cx.set_source_rgb(*INK); cx.set_line_width(2); cx.stroke(); cx.set_fill_rule(0)
    for r in V.RIVERS: V.river(cx, r, 1, False)
    for r in V.RANGES: V.ranges(cx, r, 9)
    P = V.MP
    for i in range(4): a, b = P(2.0 + i * .32, 49.9); V.wheat(cx, a, b + 24, 1, 0, .62)
    a, b = P(-.3, 45.7); V.pop(cx, a, b, 1, V.grapes, sc=.62); a, b = P(-1.2, 48.35); V.pop(cx, a, b + 14, 1, V.cow, sc=.34); a, b = P(.6, 46.75); V.pop(cx, a, b + 20, 1, V.corn, 0, 0, 1, 0, .5); a, b = P(1.9, 43.75); V.pop(cx, a + 30, b - 20, 1, V.plane, sc=.17); a, b = P(5.6, 43.75); cx.save(); cx.translate(a + 34, b + 10); V.olive_tree(cx, 0, .28); cx.restore()
    L = lambda t, lo, la, sz=17, c=INK: V.mlabel(cx, t, *P(lo, la), 1, c, sz)
    [L(n, *p, 16, V.RIV) for n, p in (("Сена", (4.6, 48.05)), ("Лоара", (-1.1, 46.85)), ("Гарона", (.35, 44.15)), ("Рона", (3.95, 44.65)))]
    L("Атлантически океан", -3.35, 45.0, 17, BLUE); L("Средиземно море", 5.4, 42.35, 17, BLUE); L("Ла Манш", -1.2, 50.05, 17, BLUE); L("Великобритания", -1.2, 51.2, 16, MUTED); L("Испания", -1.8, 41.75, 16, MUTED); L("Централен масив", 2.2, 46.02); L("Алпи, Монблан", 7.0, 46.45); L("Пиренеи", -.9, 42.35)
    for lo, la, t, dx, dy in ((2.35, 48.86, "Париж", 42, 6), (5.37, 43.3, "Марсилия", -2, 28), (1.44, 43.6, "Тулуза", -46, 6)): a, b = P(lo, la); V.circ(cx, a, b, 7, V.FR, 1, WHITE, 2.5); V.mlabel(cx, t, a + dx, b + dy, 1, V.FR, 19)
    cx.restore(); cx.new_path(); rrect(cx, M, y, CW, H, 8); cx.set_source_rgb(*INK); cx.set_line_width(1.1); cx.stroke(); y += H + 7
    h = 88; w = (CW - 8) / 2; box(cx, M, y, w, h, OK, .06, lw=1.3); T(cx, "Селско стопанство", M + 10, y + 16, 11.2, OK); film(cx, M + 28, y + 56, .40, lambda c: V.bottle(c)); T(cx, "вино: 2-ра в Европа", M + 50, y + 38, 9.8); T(cx, "след Италия", M + 50, y + 50, 9, MUTED); T(cx, "говеда: 1-ва в Европа", M + 50, y + 66, 9.8); T(cx, "пшеница, царевица, маслини", M + 50 - 2, y + 81, 8.6)
    x = M + w + 8; box(cx, x, y, w, h, BLUE, .06, lw=1.3); T(cx, "Индустрия", x + 10, y + 16, 11.2, BLUE)
    for i, (n, fn, sc, d) in enumerate((("самолети", lambda c: V.plane(c), .115, 0), ("коли", lambda c: V.car(c, 0, 0, 1, 1, V.FB), .25, 10), ("парфюми", lambda c: V.perfume(c), .40, 6))): X = x + 32 + i * 61; film(cx, X, y + 40 + d, sc, fn); T(cx, n, X, y + 68, 9.4, INK, "c")
    T(cx, "кораби, лекарства, козметика", x + w / 2, y + 81, 8.8, MUTED, "c"); y += h + 7
    h = 80; box(cx, M, y, w, h, (.80, .52, 0), .08, lw=1.3); T(cx, "Ток от ядрени централи", M + 10, y + 16, 10.6, (.70, .44, 0)); film(cx, M + 32, y + 74, .165, lambda c: V.tower(c, 1)); film(cx, M + 62, y + 74, .14, lambda c: V.tower(c, 3)); X, Y = M + 106, y + 49
    for i in range(3): a0 = -math.pi / 2 + i * TAU / 3; cx.new_path(); cx.move_to(X, Y); cx.arc(X, Y, 21, a0, a0 + TAU / 3); cx.close_path(); fill(cx, ENERGY if i < 2 else WHITE, 1, INK, 1.2)
    T(cx, "около", M + 134, y + 38, 9); frac(cx, "2", "3", M + 148, y + 56, 13.5); box(cx, x, y, w, h, BAD, .06, lw=1.3); T(cx, "№ 1 по туристи", x + 10, y + 18, 12.5, BAD); T(cx, "над 100 милиона годишно", x + 10, y + 33, 9.6); [film(cx, x + 22 + i * 27, y + 63, .14, lambda c: V.tourist(c, 0, 0, 1, i, 1, 0)) for i in range(5)]; film(cx, x + w - 22, y + 75, .10, lambda c: V.eiffel(c)); return y + h
run("7-geografia-frantsia", draw)
