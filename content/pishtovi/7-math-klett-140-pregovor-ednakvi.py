# Пищов: Преговор „Еднакви триъгълници“ — четирите признака като ключове + рецепта за доказателство
from geo import *
def draw(cx):
    y = title(cx, "МАТЕМАТИКА · ПРЕГОВОР", "Еднакви триъгълници", "Четири признака и една рецепта.") + 4; w = (CW - 8) / 2; h = 96
    for i, (n, t, c) in enumerate((("I", "страна, ъгъл, страна", BLUE), ("II", "ъгъл, страна, ъгъл", OK), ("III", "три страни", ACCENT), ("IV", "катет и хипотенуза", BAD))):
        x = M + (i % 2) * (w + 8); yy = y + (i // 2) * (h + 8); box(cx, x, yy, w, h, c, .05, lw=1.6); T(cx, n, x + 22, yy + 32, 21, c, "c"); T(cx, t, x + w - 8, yy + 18, 10, INK, "r"); A, B = (x + 62, yy + 82), (x + 160, yy + 82); C = (x + 92, yy + 30) if i < 3 else (x + 62, yy + 30)
        if i == 0: ang(cx, A, B, C, 17, c, bg=.5)
        if i == 1: ang(cx, A, B, C, 17, c, bg=.5); ang(cx, B, A, C, 21, c, n=2, bg=.5)
        poly(cx, (A, B, C), INK, .03, 1.5)
        for a, b, k in {0: ((A, B, 1), (A, C, 2)), 1: ((A, B, 1),), 2: ((A, B, 1), (A, C, 2), (B, C, 3)), 3: ((A, B, 1), (B, C, 2))}[i]: seg(cx, [a, b], c, 3.6); tick(cx, a, b, k)
        i == 3 and (rght(cx, A, B, C, 9, INK, 1.6), T(cx, "само при", x + 8, yy + 66, 8.6, MUTED), T(cx, "прав ъгъл", x + 8, yy + 77, 8.6, MUTED))
    y += 2 * h + 18; H = 78; box(cx, M, y, CW, H, VIOLET, .05, lw=1.4); T(cx, "Рецепта за „докажи, че са равни“", M + 10, y + 18, 11.6, VIOLET)
    for i, (a, b) in enumerate((("намери", "два триъгълника"), ("отбележи", "3 равни неща"), ("назови", "признака"), ("запиши", "съответните"))): x = M + 8 + i * 91; box(cx, x, y + 27, 84, 42, VIOLET, .08, 7, 1); T(cx, f"{i + 1}. {a}", x + 42, y + 45, 10.6, VIOLET, "c"); T(cx, b, x + 42, y + 60, 9, INK, "c")
    y += H + 10; H = 176; head_box(cx, y, H, "Решена задача", BLUE); T(cx, "ABCD е квадрат, BM = CN. Докажи, че AM = BN.", M + 10, y + 37, 11.4); s = 100; A = (M + 28, y + 162); B, C, D = (A[0] + s, A[1]), (A[0] + s, A[1] - s), (A[0], A[1] - s); k = 44; Mm, N = (B[0], B[1] - k), (C[0] - k, C[1]); poly(cx, (A, B, C, D), INK, .02, 2); poly(cx, (A, B, Mm), BLUE, .22, 1); poly(cx, (B, C, N), ACCENT, .2, 1); seg(cx, [A, Mm], BLUE, 2.8); seg(cx, [B, N], ACCENT, 2.8); rght(cx, B, A, C, 9); rght(cx, C, B, D, 9); tick(cx, B, Mm, 2); tick(cx, C, N, 2); tick(cx, A, B, 1, k=.3); tick(cx, B, C, 1, k=.8)
    [T(cx, q, p[0] + a, p[1] + b, 12, INK, "c") for q, p, a, b in (("A", A, -9, 6), ("B", B, 9, 8), ("C", C, 9, 0), ("D", D, -9, 0), ("M", Mm, 12, 4), ("N", N, 0, -6))]
    [T(cx, t, M + 172, y + 62 + i * 21, z, c) for i, (t, z, c) in enumerate((("△ABM и △BCN:", 11.4, MUTED), ("AB = BC (квадрат)", 11.8, INK), ("∢B = ∢C = 90°", 11.8, INK), ("BM = CN (дадено)", 11.8, INK), ("△ABM ≅ △BCN (I признак)", 11.4, VIOLET), ("AM = BN", 14.5, OK)))]; return y + H
run("7-math-klett-140-pregovor-ednakvi", draw)
