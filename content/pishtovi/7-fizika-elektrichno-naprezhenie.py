# Пищов: Електрично напрежение — зарядите като куриери: батерията ги зарежда с енергия, лампата я взима
from phy import *
def draw(cx):
    y = title(cx, "ФИЗИКА", "Електрично напрежение", "Без напрежение между двата края на консуматора няма ток.") + 2
    H = 206; box(cx, M, y, CW, H, INK, .02); x0, x1, y0, y1 = M + 62, M + CW - 62, y + 52, y + 160; cx.new_path(); cx.rectangle(x0, y0, x1 - x0, y1 - y0); cx.set_source_rgb(.80, .84, .90); cx.set_line_width(13); cx.set_line_join(1); cx.stroke_preserve(); cx.set_source_rgb(1, 1, 1); cx.set_line_width(9); cx.stroke()
    my = (y0 + y1) / 2; cx.save(); cx.translate(x0, my); cx.rotate(-math.pi / 2); batt(cx, 0, 0, .46); cx.restore(); cx.new_path(); lamp(cx, x1, my - 14, .72)
    for i in range(6): xx = lerp(x0 + 16, x1 - 16, i / 5); ch(cx, xx, y1, -1, 6.5); bolt(cx, xx, y1 - 17, .95)
    for i in range(6): ch(cx, lerp(x0 + 16, x1 - 16, i / 5), y0, -1, 6.5)
    arrow(cx, M + 150, y1 + 17, M + 226, y1 + 17, E_, 1.8); arrow(cx, M + 226, y0 - 17, M + 150, y0 - 17, E_, 1.8); T(cx, "пълни с енергия", M + CW / 2, y1 + 34, 10.5, (.72, .50, 0), "c"); T(cx, "отдали са я", M + CW / 2, y0 - 25, 10.5, MUTED, "c")
    T(cx, "Източникът", x0 + 28, my - 4, 11, INK); T(cx, "дава енергия", x0 + 28, my + 9, 9.8, INK); T(cx, "Консуматорът", x1 - 30, my - 4, 11, INK, "r"); T(cx, "я получава", x1 - 30, my + 9, 9.8, INK, "r"); y += H + 8
    big(cx, y, 50); T(cx, "U", M + 16, y + 37, 34); T(cx, "напрежение, мери се във волтове (V)", M + 54, y + 21, 11.5); T(cx, "= колко енергия отдава всеки 1 C заряд", M + 54, y + 38, 10.8, OK); y += 58
    w = (CW - 8) / 2; h = 70
    for i, (v, n, s) in enumerate((("1,5 V", 1, "малко енергия"), ("4,5 V", 3, "3 пъти повече"))):
        x = M + i * (w + 8); box(cx, x, y, w, h, INK, .02); T(cx, v, x + 12, y + 27, 17, VIOLET); T(cx, s, x + 12, y + 45, 9.6); film(cx, x + w - 72, y + 34, 1, lambda c: K.bag(c, 0, 0, 1, "1 C", .55)); [bolt(cx, x + w - 36 + j * 13, y + 34, 1.3) for j in range(n)]
    y += h + 8; h = 142; box(cx, M, y, CW, h, INK, .02)
    for i in (0, 1):
        x = M + 14 + i * 186; a, b, c, d = x + 8, x + 152, y + 40, y + 104; wire(cx, [(a, c), (b, c), (b, d), (a, d), (a, c)]); cx.new_path(); cx.rectangle((a + b) / 2 - 27, d - 10, 54, 20); fill(cx, WHITE); batt(cx, (a + b) / 2, d, .28); lamp(cx, (a + b) / 2, c - 3 if i else c - 13, .33)
        if i == 0: meter(cx, b, (c + d) / 2, "A", 13); T(cx, "Амперметърът: последователно", x + 80, y + h - 10, 9.6, ACCENT, "c")
        else: wire(cx, [((a + b) / 2 - 42, c), ((a + b) / 2 - 42, c + 35), ((a + b) / 2 + 42, c + 35), ((a + b) / 2 + 42, c)], 1.3); [dot(cx, (a + b) / 2 + q, c, 2.6) for q in (-42, 42)]; meter(cx, (a + b) / 2, c + 35, "V", 13); T(cx, "Волтметърът: успоредно", x + 80, y + h - 10, 9.6, VIOLET, "c")
    seg(cx, [(M + CW / 2 + 4, y + 10), (M + CW / 2 + 4, y + h - 10)], INK, .7, [3, 3]); return y + h
run("7-fizika-elektrichno-naprezhenie", draw)
