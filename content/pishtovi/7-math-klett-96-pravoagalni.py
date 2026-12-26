# Пищов: Еднаквост на правоъгълни — четири „ключалки“: правият ъгъл вече е даден, трябват още само две неща
from geo import *
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Еднаквост на правоъгълни триъгълници", "Правият ъгъл вече е равен. Трябват още две неща.", 16) + 4; w = (CW - 8) / 2; h = 104
    for i, (t, s, new) in enumerate((("катет и катет", "k1 k2", 0), ("катет и остър ъгъл", "k1 a", 0), ("хипотенуза и остър ъгъл", "h a", 0), ("катет и хипотенуза", "k1 h", 1))):
        x = M + (i % 2) * (w + 8); yy = y + (i // 2) * (h + 8); c = BAD if new else OK; box(cx, x, yy, w, h, c, .05, lw=2 if new else 1.4); T(cx, t, x + 10, yy + 18, 11.8, c)
        for q in (0, 1):
            C = (x + 16 + q * 88, yy + 90); A = (C[0] + 62, C[1]); B = (C[0], C[1] - 56); "a" in s.split() and ang(cx, A, C, B, 20, ACCENT, bg=.5); poly(cx, (C, A, B), INK, .03, 1.6); rght(cx, C, A, B, 9, INK, 1.4); "k1" in s and (seg(cx, [C, A], BLUE, 3.8), tick(cx, C, A, 1)); "k2" in s and (seg(cx, [C, B], VIOLET, 3.8), tick(cx, C, B, 2)); "h" in s.split() and (seg(cx, [A, B], VIOLET, 3.8), tick(cx, A, B, 2))
        new and T(cx, "новият!", x + w - 10, yy + 18, 11, BAD, "r")
    y += 2 * h + 18; H = 62; box(cx, M, y, CW, H, BAD, .05, lw=1.4); T(cx, "Защо новият е специален", M + 10, y + 19, 11.8, BAD); T(cx, "Ъгълът тук не е между двете страни, но е прав. При 90° това стига,", M + 10, y + 37, 10.3); T(cx, "при друг ъгъл не стига.", M + 10, y + 52, 10.3); y += H + 9
    H = 172; head_box(cx, y, H, "Решена задача", VIOLET); T(cx, "AC ⊥ BC, AD ⊥ BD и BC = BD. Докажи, че AC = AD.", M + 10, y + 37, 11.2); A, B = (M + 22, y + 106), (M + 146, y + 106); L = 124; t = 25; ca = L * math.cos(math.radians(t)); C, D = pol(A, t, ca), pol(A, -t, ca); area(cx, (A, B, C), BLUE, True, .85, 1.6); area(cx, (A, B, D), BLUE, None, .88, 1.6); seg(cx, [A, B], BAD, 3.4); rght(cx, C, A, B, 9, INK, 1.6); rght(cx, D, A, B, 9, INK, 1.6); tick(cx, B, C, 1); tick(cx, B, D, 1); [T(cx, s, p[0] + dx, p[1] + dy, 13, INK, "c") for s, p, dx, dy in (("A", A, -9, 5), ("B", B, 10, 5), ("C", C, 3, -6), ("D", D, 3, 15))]
    for i, (s, z, c) in enumerate((("В △ABC и △ABD:", 11.4, MUTED), ("∢C = ∢D = 90°", 12, INK), ("AB е обща хипотенуза", 11.8, BAD), ("BC = BD, катети", 11.8, INK), ("△ABC ≅ △ABD", 12, VIOLET), ("AC = AD", 15, OK))): T(cx, s, M + 196, y + 62 + i * 20, z, c)
    y += H + 13; T(cx, "Знаеш ли единия остър ъгъл, другият е 90° минус него.", M, y, 10.2); return y + 3
run("7-math-klett-96-pravoagalni", draw)
