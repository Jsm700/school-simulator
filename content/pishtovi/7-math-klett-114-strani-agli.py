# Пищов: Страни и ъгли — крокодилът: колкото по-широко зейне, толкова по-голяма е страната срещу ъгъла
from geo import *
def croc(cx, V, a, c, L=74):
    """челюсти с ъгъл a от върха V"""
    for s in (1, -1):
        d = s * a / 2; p = pol(V, d, L); n = d + 90 * s; q = [pol(V, 180, 8), pol(pol(V, d, 10), n, 13), pol(pol(V, d, L * .8), n, 9), p, V]; area(cx, q, OK, None, .35, 1.4); [area(cx, [pol(V, d, 22 + k * 11), pol(V, d, 30 + k * 11), pol(pol(V, d, 26 + k * 11), n + 180, 7)], WHITE, None, 0, .8) for k in range(4)]
    e = pol(pol(V, a / 2, 14), a / 2 + 90, 14); dot(cx, *e, 5.5, INK); dot(cx, *e, 4.3, WHITE); dot(cx, *e, 2, INK); u, w = pol(V, a / 2, L), pol(V, -a / 2, L); seg(cx, [u, w], c, 3.4); return u, w
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Страни и ъгли в триъгълника", "По-широко отворена уста, по-голяма хапка.") + 4; H = 160; box(cx, M, y, CW, H, INK, .02)
    for i, (a, t, c) in enumerate(((34, "малък ъгъл: малка страна срещу него", BLUE), (82, "голям ъгъл: голяма страна срещу него", BAD))): V = (M + 34 + i * 190, y + 76); croc(cx, V, a, c); ang(cx, V, pol(V, a / 2, 9), pol(V, -a / 2, 9), 19, c, bg=.5); [T(cx, s, M + 92 + i * 190, y + 140 + k * 12, 10.4, c, "c") for k, s in enumerate(t.split(": "))]
    y += H + 10; H = 142; box(cx, M, y, CW, H, VIOLET, .04, lw=1.4); T(cx, "Подреждат се еднакво", M + 10, y + 19, 12, VIOLET); A, B, C = (M + 24, y + 122), (M + 184, y + 122), (M + 66, y + 38); poly(cx, (A, B, C), INK, .02, 1.2); seg(cx, [B, C], BAD, 4.4) if dist(B, C) > dist(A, B) else None; ds = {"a": dist(B, C), "b": dist(A, C), "c": dist(A, B)}; seg(cx, [A, B], BAD, 4.4); seg(cx, [B, C], ACCENT, 3.4); seg(cx, [A, C], BLUE, 2.4); assert ds["c"] > ds["a"] > ds["b"]
    ang(cx, C, A, B, 19, BAD, "γ", 13, 3); ang(cx, A, B, C, 19, ACCENT, "α", 13, 2); ang(cx, B, A, C, 26, BLUE, "β", 13, 1); T(cx, "c", M + 104, y + 137, 14, BAD, "c"); T(cx, "a", M + 134, y + 74, 14, ACCENT, "c"); T(cx, "b", M + 34, y + 80, 14, BLUE, "c"); x = M + 206; T(cx, "c > a > b", x, y + 54, 18, INK); arrow(cx, x + 34, y + 62, x + 34, y + 80, VIOLET, 2.2, None, 7); arrow(cx, x + 46, y + 80, x + 46, y + 62, VIOLET, 2.2, None, 7); T(cx, "и обратно", x + 58, y + 75, 10, VIOLET); T(cx, "γ > α > β", x, y + 102, 18, INK); T(cx, "ъгълът е СРЕЩУ страната", x, y + 124, 10.4, MUTED); y += H + 10
    w = (CW - 10) / 2; H = 88
    for i, (t, P, c, s) in enumerate((("Правоъгълен", ((0, 0), (78, 0), (0, 46)), BLUE, "хипотенузата"), ("Тъпоъгълен", ((0, 0), (62, 0), (-22, 40)), ACCENT, "срещу тъпия ъгъл"))):
        x = M + i * (w + 10); box(cx, x, y, w, H, c, .05, lw=1.4); T(cx, t, x + 10, y + 18, 11.4, c); Q = [(x + (18, 36)[i] + a, y + 76 - b) for a, b in P]; poly(cx, Q, c, .08); seg(cx, [Q[1], Q[2]], BAD, 3.6); rght(cx, *Q, 9) if i == 0 else ang(cx, Q[0], Q[1], Q[2], 13, BAD); T(cx, "най-голяма е", x + w - 8, y + 40, 9.4, MUTED, "r"); T(cx, s, x + w - 8, y + 54, 9.8, BAD, "r")
    y += H + 10; H = 69; head_box(cx, y, H, "Решени задачи", OK); T(cx, "AB = 9, BC = 7, AC = 5:   γ > α > β", M + 12, y + 39, 12.4); T(cx, "α = 50°, β = 60°, γ = 70°:   AB > AC > BC", M + 12, y + 59, 12.4); return y + H
run("7-math-klett-114-strani-agli", draw)
