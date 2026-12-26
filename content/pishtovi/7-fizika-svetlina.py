# Пищов: Светлина — от Слънцето през празното до нас: източници, права линия и сянка, надбягване на скорости
from phy import *
films("7-fizika-svetlina")
import light as L
def draw(cx):
    y = title(cx, "ФИЗИКА", "Светлина") + 3; w = (CW - 8) / 2; H = 126
    for i in (0, 1):
        x = M + i * (w + 8); box(cx, x, y, w, H, (.80, .35, .05) if i == 0 else E_, .06, lw=1.3); T(cx, "Топлинни източници" if i == 0 else "Студени източници", x + w / 2, y + 16, 11, (.80, .35, .05) if i == 0 else E_, "c"); T(cx, "нагорещени над около 500 °C" if i == 0 else "светят, без да са нагорещени", x + w / 2, y + 29, 9.2, INK, "c")
        if i == 0: film(cx, x + 48, y + 74, .46, lambda c: L.sun(c, 1)); film(cx, x + 134, y + 108, .40, lambda c: L.candle(c, 1)); T(cx, "Слънцето", x + 48, y + 118, 9.6, INK, "c"); T(cx, "свещ", x + 134, y + 118, 9.6, INK, "c")
        else: film(cx, x + 38, y + 71, .28, lambda c: L.neon(c, 1)); film(cx, x + 92, y + 100, .46, lambda c: L.led(c, 1)); film(cx, x + 150, y + 73, .30, lambda c: L.laser(c, 1, 1, 90)); T(cx, "неон", x + 38, y + 118, 9.4, INK, "c"); T(cx, "светодиод", x + 92, y + 118, 9.4, INK, "c"); T(cx, "лазер", x + 148, y + 118, 9.4, INK, "c")
    y += H + 7; h = 60; cx.new_path(); rrect(cx, M, y, CW, h, 8); fill(cx, (.09, .11, .24)); film(cx, M + 36, y + 30, .38, lambda c: L.sun(c, 1)); film(cx, M + CW - 118, y + 30, .36, lambda c: L.moon(c, 1)); arrow(cx, M + 72, y + 30, M + CW - 146, y + 30, (1, .85, .3), 2.4, None, 9); T(cx, "и през празното (вакуум)", M + 156, y + 22, 9.8, WHITE, "c"); T(cx, "Луната", M + CW - 90, y + 26, 10.2, WHITE); T(cx, "само отразява", M + CW - 90, y + 39, 9.6, WHITE); y += h + 8
    # права линия и сянка
    H = 122; box(cx, M, y, CW, H, INK, .02); T(cx, "В еднородна прозрачна среда светлината върви по права линия", M + CW / 2, y + 16, 10.3, INK, "c"); sx, sy = M + 42, y + 70; bx = M + 176; wx = M + CW - 52; r = 17; k = (wx - sx) / (bx - sx); ang = math.asin(r / (bx - sx)); yr = math.tan(ang) * (wx - sx)
    cx.new_path(); cx.move_to(bx, sy - r); cx.line_to(wx, sy - yr); cx.line_to(wx, sy + yr); cx.line_to(bx, sy + r); cx.close_path(); fill(cx, (.55, .56, .62), .35); film(cx, sx, sy + 40, .50, lambda c: L.candle(c, 1)); 
    for q in (-1.45, -1.0, 1.0, 1.45): e = math.tan(ang * q) * (wx - sx); arrow(cx, sx + 10, sy + math.tan(ang * q) * 10, wx - 1, sy + e, (.90, .60, .05), 1.6, None, 7, .45)
    dot(cx, bx, sy, r, INK); dot(cx, bx, sy, r - 1.5, (.80, .30, .25)); cx.new_path(); cx.rectangle(wx, y + 24, 10, H - 32); fill(cx, (.92, .92, .94), 1, INK, 1.2); cx.new_path(); cx.rectangle(wx, sy - yr, 10, 2 * yr); fill(cx, (.25, .26, .32)); T(cx, "сянка", wx + 14, sy + 3, 10.5); T(cx, "непрозрачно тяло", bx, y + H - 8, 9.4, INK, "c"); T(cx, "светлинен лъч", M + 96, y + 36, 9.4, (.70, .45, 0), "c"); y += H + 8
    big(cx, y, 46); T(cx, "c = 300 000 km/s", M + 14, y + 31, 21); T(cx, "= 3 · 10⁸ m/s", M + 214, y + 22, 11.5); T(cx, "най-голямата скорост в природата", M + 214, y + 37, 9.0, OK); y += 54
    H = 118; box(cx, M, y, CW, H, INK, .02)
    for i, (n, v, c) in enumerate((("вакуум", 300, (1, .90, .55)), ("въздух", 299.7, (.90, .95, 1)), ("вода", 226, (.62, .83, .97)), ("диамант", 124, (.75, .72, .95)))): yy = y + 12 + i * 22; T(cx, n, M + 58, yy + 11, 10.3, INK, "r"); cx.new_path(); cx.rectangle(M + 66, yy, v * .98, 15); fill(cx, c, 1, INK, 1); T(cx, ("300 000 km/s", "почти колкото във вакуум", "около 226 000 km/s", "около 124 000 km/s")[i], M + 72 if i != 3 else M + 72 + v * .98, yy + 11, 9.6)
    T(cx, "По-бавно в средата = по-голяма оптична плътност", M + CW / 2, y + H - 9, 10.4, VIOLET, "c"); return y + H
run("7-fizika-svetlina", draw)
