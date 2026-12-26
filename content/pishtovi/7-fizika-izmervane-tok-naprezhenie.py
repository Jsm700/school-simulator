# Пищов: Мултицетът — голям чертеж на уреда с обхватите и буксите, стълбата на обхватите, двете свързвания
from phy import *
def draw(cx):
    y = title(cx, "ФИЗИКА", "Измерване с мултицет", "Един уред за ток, напрежение и други величини.") + 2
    H = 318; w = 206; box(cx, M, y, w, H, INK, .02); X = M + w / 2; cx.new_path(); rrect(cx, M + 12, y + 10, w - 24, H - 20, 16); fill(cx, (.98, .80, .25), 1, INK, 2); cx.new_path(); rrect(cx, M + 22, y + 20, w - 44, H - 40, 10); fill(cx, (.20, .22, .28))
    cx.new_path(); rrect(cx, M + 34, y + 30, w - 68, 44, 5); fill(cx, (.78, .86, .74), 1, INK, 1.4); T(cx, "53.4", M + w - 44, y + 62, 27, INK, "r")
    cy = y + 160; R = 40; cx.new_path(); cx.arc(X, cy, R, 0, TAU); fill(cx, (.34, .37, .44), 1, WHITE, 1.2); L = [("OFF", -90, WHITE)] + [(s, a, (.70, .80, 1)) for s, a in (("200", 198), ("20", 180), ("2000m", 162), ("200m", 144))] + [("1000", 216, (.70, .80, 1))] + [(s, a, (1, .76, .56)) for s, a in (("200µ", -18), ("2000µ", 0), ("20m", 18), ("200m", 36), ("10A", 54))]
    for s, a, c in L: q = math.radians(a); xx, yy = X + (R + 5) * math.cos(q), cy + (R + 5) * math.sin(q); dot(cx, xx, yy, 1.8, c); T(cx, s, X + (R + 9) * math.cos(q), cy + (R + 9) * math.sin(q) + 3 - (4 if a == -90 else 0), 8.6, c, "c" if a == -90 else "r" if math.cos(q) < 0 else "l")
    q = math.radians(198); seg(cx, [(X - 26 * math.cos(q), cy - 26 * math.sin(q)), (X + 30 * math.cos(q), cy + 30 * math.sin(q))], (.55, .58, .66), 11); head(cx, X + 37 * math.cos(q), cy + 37 * math.sin(q), q, WHITE, 9); T(cx, "DCV", M + 32, cy - 44, 10.5, (.70, .80, 1)); T(cx, "DCA", M + w - 32, cy - 34, 10.5, (1, .76, .56), "r")
    for i, (s, c) in enumerate((("10ADC", BAD), ("VΩmA", BAD), ("COM", (.05, .05, .07)))): xx = M + 52 + i * 51; yy = y + H - 50; dot(cx, xx, yy, 12, WHITE); dot(cx, xx, yy, 10.6, c); dot(cx, xx, yy, 5, (.3, .3, .34)); T(cx, s, xx, yy - 17, 8.8, WHITE, "c"); T(cx, "+" if i < 2 else "−", xx, yy + 25, 13, WHITE, "c")
    x = M + w + 8; w2 = CW - w - 8; box(cx, x, y, w2, 82, INK, .02)
    for i, (a, b, c) in enumerate((("DCV", "постоянно напрежение", E_), ("DCA", "постоянен ток", ACCENT), ("COM", "„−“, винаги", INK), ("VΩmA", "„+“, ток до 200 mA", BAD), ("10ADC", "„+“, ток до 10 A", BAD))): T(cx, a, x + 8, y + 16 + i * 14.5, 9.4, c); T(cx, b, x + 47, y + 16 + i * 14.5, 8.7)
    yy = y + 90; h = 142; box(cx, x, yy, w2, h, OK, .06, lw=1.5); T(cx, "Не знаеш стойността?", x + 9, yy + 15, 10.5, OK)
    for i, s in enumerate(("1000 V", "200 V", "20 V", "2000 mV")): xx = x + 10 + i * 24; y3 = yy + 26 + i * 20; cx.new_path(); cx.rectangle(xx, y3, 56, 17); fill(cx, mix(OK, WHITE, .25 + .18 * i), 1, INK, 1); T(cx, s, xx + 28, y3 + 12, 9.6, INK, "c"); i < 3 and arrow(cx, xx + 64, y3 + 5, xx + 72, y3 + 17, INK, 1.4, None, 5)
    T(cx, "Почни от най-големия,", x + 9, yy + h - 20, 9.5); T(cx, "после намалявай.", x + 9, yy + h - 8, 9.5)
    y4 = yy + h + 8; h = H - 240; box(cx, x, y4, w2, h, BAD, .06, lw=1.3); cx.new_path(); rrect(cx, x + 10, y4 + 14, 56, 32, 4); fill(cx, (.78, .86, .74), 1, INK, 1.3); T(cx, "1", x + 16, y4 + 39, 24); T(cx, "„1“ вляво =", x + 74, y4 + 25, 10, BAD); T(cx, "включи по-", x + 74, y4 + 38, 10); T(cx, "голям обхват", x + 74, y4 + 51, 10); T(cx, "", x, y4); y += H + 8
    h = 134; box(cx, M, y, CW, h, INK, .02)
    for i in (0, 1):
        x = M + 14 + i * 186; a, b, c, d = x + 8, x + 152, y + 36, y + 98; m = (a + b) / 2; wire(cx, [(a, c), (b, c), (b, d), (a, d), (a, c)]); cx.new_path(); cx.rectangle(m - 27, d - 10, 54, 20); fill(cx, WHITE); batt(cx, m, d, .28); lamp(cx, m, c - 12 if i == 0 else c - 3, .33)
        def mm(x, y): cx.new_path(); rrect(cx, x - 11, y - 16, 22, 32, 4); fill(cx, (.98, .80, .25), 1, INK, 1.4); cx.new_path(); cx.rectangle(x - 7, y - 12, 14, 8); fill(cx, (.78, .86, .74), 1, INK, .8); dot(cx, x, y + 5, 5, INK)
        if i == 0: mm(b, (c + d) / 2); T(cx, "+", b + 9, d - 7, 11, BAD); T(cx, "−", b + 9, c + 10, 11); T(cx, "Ток: последователно", x + 80, y + h - 10, 10, ACCENT, "c")
        else: wire(cx, [(m - 44, c), (m - 44, c + 32), (m + 44, c + 32), (m + 44, c)], 1.3); [dot(cx, m + q, c, 2.6) for q in (-44, 44)]; mm(m, c + 31); T(cx, "−", m - 26, c + 27, 11, INK, "c"); T(cx, "+", m + 26, c + 27, 11, BAD, "c"); T(cx, "Напрежение: успоредно", x + 80, y + h - 10, 10, E_, "c")
    y += h + 13; T(cx, "На обхват 200 V „53.4“ е 53,4 V. На обхват 200 mV е 53,4 mV.", M, y, 9.8); T(cx, "Свързваш при отворен ключ. Затваряш след проверка от учителя.", M, y + 14, 9.8, MUTED); return y + 16
run("7-fizika-izmervane-tok-naprezhenie", draw)
