# Пищов: Електрично съпротивление — електронът се блъска в атомите; триъгълникът U, R, I; къс и дълъг проводник; капанът с mA
from phy import *
assert 6 / .5 == 12
def draw(cx):
    y = title(cx, "ФИЗИКА", "Електрично съпротивление", "Колко проводникът пречи на тока.") + 2
    H = 128; box(cx, M, y, CW, H, INK, .02); cy = y + 62; cx.new_path(); rrect(cx, M + 14, cy - 36, CW - 28, 72, 14); fill(cx, COP, 1, (.62, .36, .16), 1.8); A = []
    for i in range(8):
        for j in range(3): px, py = M + 44 + i * 42 + (21 if j == 1 else 0), cy + (j - 1) * 23; px < M + CW - 30 and (dot(cx, px, py, 8, (.90, .66, .44)), T(cx, "+", px, py + 4, 11, (.5, .27, .1), "c"))
    P = [(M + 26, cy + 9), (M + 55, cy + 8), (M + 78, cy - 13), (M + 96, cy - 11), (M + 137, cy + 12), (M + 156, cy + 9), (M + 206, cy - 13), (M + 222, cy - 11), (M + 262, cy + 12), (M + 283, cy + 9), (M + 328, cy - 12)]
    seg(cx, P, E_, 1.8, [4, 3]); head(cx, *P[-1], math.atan2(-21, 45), E_, 8); ch(cx, *P[0], -1, 7)
    for q in (P[1], P[3], P[5], P[7], P[9]):
        for k in range(6): a = k * TAU / 6 + .3; seg(cx, [(q[0] + 5 * math.cos(a), q[1] + 5 * math.sin(a)), (q[0] + 9 * math.cos(a), q[1] + 9 * math.sin(a))], BAD, 1.5)
    T(cx, "Електроните се удрят в атомите на метала. Токът намалява.", M + CW / 2, y + H - 11, 10.3, INK, "c"); T(cx, "електрон", M + 20, y + 18, 9.5, E_); T(cx, "удар!", M + 206, y + 18, 10, BAD); y += H + 8
    big(cx, y, 92); T(cx, "R =", M + 16, y + 56, 27); frac(cx, "U", "I", M + 78, y + 46, 25); X = M + 150; h = 74; cx.new_path(); [cx.line_to(*p) for p in ((X, y + 9), (X + 46, y + 9 + h), (X - 46, y + 9 + h))]; cx.close_path(); fill(cx, WHITE, 1, INK, 1.8); seg(cx, [(X - 23, y + 9 + h / 2), (X + 23, y + 9 + h / 2)], INK, 1.5); seg(cx, [(X, y + 9 + h / 2), (X, y + 9 + h)], INK, 1.5); T(cx, "U", X, y + 40, 16, VIOLET, "c"); T(cx, "R", X - 19, y + 74, 16, OK, "c"); T(cx, "I", X + 18, y + 74, 16, ACCENT, "c")
    x = M + 212; T(cx, "U = R · I", x, y + 25, 15); T(cx, "I =", x + 92, y + 25, 15); frac(cx, "U", "R", x + 128, y + 21, 14); T(cx, "Закрий търсеното с пръст.", x, y + 48, 9.6, MUTED); T(cx, "R се мери в ом:", x, y + 74, 10.5); T(cx, "1 Ω =", x + 84, y + 74, 12); frac(cx, "1 V", "1 A", x + 132, y + 70, 11); y += 100
    w = (CW - 8) / 2; h = 104
    for i in (0, 1):
        x = M + i * (w + 8); box(cx, x, y, w, h, INK, .02); T(cx, "Къс проводник" if i == 0 else "Два пъти по-дълъг", x + w / 2, y + 15, 10.8, INK, "c"); a, b, c = x + 20, x + w - 20, y + 74
        n = 5 if i == 0 else 11; p = [(a, c), (a, y + 34)] + [(lerp(a + 14 + (30 if i == 0 else 0), b - 14 - (30 if i == 0 else 0), k / n), y + 34 + (0 if k in (0, n) else -6 if k % 2 else 6)) for k in range(n + 1)] + [(b, y + 34), (b, c), (a, c)]; wire(cx, p, 1.6); q = p[2:3 + n]; seg(cx, q, (.80, .45, .12), 3.4)
        cx.new_path(); cx.rectangle(x + w / 2 - 25, c - 9, 50, 18); fill(cx, WHITE); batt(cx, x + w / 2, c, .25); meter(cx, b, y + 55, "A", 10); T(cx, "силен ток, малко R" if i == 0 else "по-слаб ток, по-голямо R", x + w / 2, y + h - 8, 9.6, OK if i == 0 else BAD, "c")
    y += h + 8; h = 96; box(cx, M, y, CW, h, BAD, .06, lw=1.3); T(cx, "Внимавай!", M + 10, y + 16, 10.8, BAD); T(cx, "Първо в основни единици.", M + 72, y + 16, 10); T(cx, "U = 6 V", M + 10, y + 44, 12); T(cx, "I = 500 mA", M + 10, y + 62, 12); arrow(cx, M + 78, y + 58, M + 92, y + 58, INK, 1.5, None, 6); T(cx, "0,5 A", M + 97, y + 62, 12, OK)
    T(cx, "R =", M + 148, y + 57, 12); frac(cx, "6", "500", M + 184, y + 53, 12, BAD); seg(cx, [(M + 168, y + 66), (M + 200, y + 40)], BAD, 1.8); T(cx, "R =", M + 222, y + 57, 12); frac(cx, "6 V", "0,5 A", M + 264, y + 53, 12, OK); T(cx, "= 12 Ω", M + 290, y + 58, 15, OK); T(cx, "1 kΩ = 1000 Ω     1 MΩ = 1 000 000 Ω     1 mA = 0,001 A", M + 10, y + h - 10, 9.6); y += h + 14
    T(cx, "Метали: малко R.  Изолатори: много голямо R.", M, y, 10); T(cx, "Амперметър: почти няма R.  Волтметър: много голямо R.", M, y + 14, 10); return y + 18
run("7-fizika-elektrichno-saprotivlenie", draw)
