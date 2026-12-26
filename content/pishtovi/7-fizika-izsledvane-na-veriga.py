# Пищов: Опитно изследване — двете схеми с уредите; студена и гореща жичка; потенциометър
from phy2 import *
def circ_(cx, x, y, w, ser):
    xl, xr, yt, yb = x + 16, x + w - 16, y + 48, y + 142
    if ser: wire(cx, [(xl, yb), (xl, yt), (xr, yt), (xr, yb), (xl, yb)])
    else: ym = y + 96; wire(cx, [(xl, yb), (xl, yt), (xr, yt), (xr, yb), (xl, yb)]); wire(cx, [(xl, ym), (xr, ym)]); [dot(cx, p, ym, 3, INK) for p in (xl, xr)]
    m = x + w / 2; cx.new_path(); cx.rectangle(m - 7, yb - 9, 14, 18); cx.set_source_rgb(1, 1, 1); cx.fill(); seg(cx, [(m - 6, yb - 12), (m - 6, yb + 12)], INK, 1.8); seg(cx, [(m + 6, yb - 6), (m + 6, yb + 6)], INK, 4)
    if ser: bulb(cx, x + 62, yt - 2, 10, .8); bulb(cx, x + 124, yt - 2, 10, .8); meter(cx, xl + 0, y + 96, "A", 11); [(wire(cx, [(a - 20, yt), (a - 20, yt + 32), (a + 20, yt + 32), (a + 20, yt)], 1.1), meter(cx, a, yt + 32, "V", 10)) for a in (x + 62, x + 124)]
    else: bulb(cx, x + 122, yt - 2, 10, 1); bulb(cx, x + 122, y + 94, 10, .5); meter(cx, x + 66, yt, "A₁", 11); meter(cx, x + 66, y + 96, "A₂", 11); meter(cx, xl + 22, yb, "A", 11)
def draw(cx):
    y = title(cx, "ФИЗИКА", "Изследване на верига с два консуматора", "Кой уред къде се слага и какво проверяваш.", 16) + 4; w = (CW - 9) / 2; H = 206
    for i, (n, c, f, r) in enumerate((("Последователно", BLUE, "U ≈ U₁ + U₂", "R₁ = U₁ : I,  R₂ = U₂ : I"), ("Успоредно", OK, "I ≈ I₁ + I₂", "напрежението е общо"))): x = M + i * (w + 9); box(cx, x, y, w, H, c, .05, lw=1.6); T(cx, n, x + w / 2, y + 19, 12.6, c, "c"); circ_(cx, x, y, w, i == 0); T(cx, f, x + w / 2, y + 178, 17, INK, "c"); T(cx, r, x + w / 2, y + 196, 10, MUTED, "c")
    y += H + 9; H = 64; box(cx, M, y, CW, H, VIOLET, .05, lw=1.4); T(cx, "Амперметър: последователно, в пътя на тока.", M + 12, y + 19, 11.2); T(cx, "Волтметър: успоредно, на двата края на лампата.", M + 12, y + 37, 11.2); T(cx, "Защо „≈“, а не „=“? Всяко измерване има малка грешка.", M + 12, y + 55, 10.4, VIOLET); y += H + 9; H = 108
    box(cx, M, y, w, H, BAD, .05, lw=1.5); T(cx, "Студена и гореща лампа", M + 10, y + 19, 11.4, BAD); bulb(cx, M + 44, y + 50, 14, 0); bulb(cx, M + 136, y + 50, 14, 1); T(cx, "малко R", M + 44, y + 88, 11, BLUE, "c"); T(cx, "голямо R", M + 136, y + 88, 11, BAD, "c"); T(cx, "над 1000 °C", M + 136, y + 101, 9.4, MUTED, "c"); T(cx, "изгасена", M + 44, y + 101, 9.4, MUTED, "c"); arrow(cx, M + 72, y + 52, M + 106, y + 52, INK, 1.8, None, 7)
    x = M + w + 9; box(cx, x, y, w, H, ACCENT, .05, lw=1.5); T(cx, "Потенциометър", x + 10, y + 19, 11.4, ACCENT); cx.new_path(); cx.rectangle(x + 26, y + 58, 130, 14); fill(cx, WHITE, 1, INK, 1.8); [seg(cx, [(x + 30 + k * 9.6, y + 58), (x + 34 + k * 9.6, y + 72)], ACCENT, 1.5) for k in range(13)]; wire(cx, [(x + 10, y + 65), (x + 26, y + 65)]); wire(cx, [(x + 156, y + 65), (x + 172, y + 65)]); arrow(cx, x + 92, y + 32, x + 92, y + 56, INK, 2.2, None, 8); arrow(cx, x + 100, y + 38, x + 122, y + 38, BAD, 1.6); arrow(cx, x + 84, y + 38, x + 62, y + 38, BAD, 1.6); T(cx, "три извода: два края и плъзгач", x + w / 2, y + 88, 9.8, INK, "c"); T(cx, "местиш го, съпротивлението се мени", x + w / 2, y + 101, 9, MUTED, "c"); y += H + 9
    return warn(cx, y, "Съпротивление с мултицет се мери само БЕЗ напрежение. Първо изключи източника.")
run("7-fizika-izsledvane-na-veriga", draw)
