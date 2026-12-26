# Пищов: Построяване на успоредна и перпендикулярна — „рибата“ от две дъги и равните кръстни ъгли
from geo import *
def perp(cx, x, y, w, h, on):
    a = y + (h * .56 if on else h * .60); B = (x + w / 2, a if on else y + 34); r = 40 if on else 56; dx = r if on else math.sqrt(r * r - (a - B[1])**2); Mm, N = (B[0] - dx, a), (B[0] + dx, a); R = 52 if on else 44; hh = math.sqrt(R * R - dx * dx); P, Q = (B[0], a - hh), (B[0], a + hh)
    seg(cx, [(x + 10, a), (x + w - 10, a)], INK, 2); T(cx, "a", x + w - 13, a - 6, 12)
    if on: arcp(cx, B, r, -22, 22, BLUE, 1.8); arcp(cx, B, r, 158, 202, BLUE, 1.8)
    else: d = math.degrees(math.asin((a - B[1]) / r)); arcp(cx, B, r, 180 + d - 14, 360 - d + 14, BLUE, 1.8)
    e = math.degrees(math.atan2(hh, dx)); [arcp(cx, V, R, c + s * e - 15, c + s * e + 15, ACCENT, 1.8, [5, 3]) for V, c in ((Mm, 0), (N, 180)) for s in (1, -1)]; seg(cx, [(B[0], min(P[1], B[1]) - 9), (B[0], Q[1] + 9)], OK, 2.6); rght(cx, (B[0], a), N, P, 9, OK, 1.6); pt(cx, Mm, "M", -11, -7, 11); pt(cx, N, "N", 11, -7, 11); pt(cx, P, "P", 11, 4, 11, ACCENT) if on else None; pt(cx, Q, "Q", 11, 4, 11, ACCENT); pt(cx, B, "B", -10, -5 if on else 3, 13, BAD, 3.4)
    if not on: pt(cx, P, "P", 11, -3, 11, ACCENT)
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Построяване: успоредна и перпендикулярна", "Само с линийка и пергел.", 15.5) + 4; w = (CW - 10) / 2; H = 214; box(cx, M, y, CW, H, INK, .02, lw=1.4); T(cx, "Перпендикуляр през B: еднакви стъпки", M + 10, y + 19, 12.5, OK)
    for i, n in enumerate(("B е на правата", "B не е на правата")): x = M + 6 + i * (w + 4); box(cx, x, y + 27, w - 5, 132, OK, .04, 6, 1); perp(cx, x, y + 27, w - 5, 132, i == 0); T(cx, n, x + 8, y + 40, 9.2, MUTED)
    for i, (s, c) in enumerate((("1  Дъга от B: пресича a в M и N.", BLUE), ("2  Равни дъги от M и N: срещат се в P и Q.", ACCENT), ("3  Права PQ. Тя е перпендикулярна на a.", OK))): T(cx, s, M + 12, y + 174 + i * 15.5, 10.8, c)
    y += H + 10; H = 178; box(cx, M, y, CW, H, INK, .02, lw=1.4); T(cx, "Успоредна през A: пренеси ъгъл", M + 10, y + 19, 12.5, VIOLET); A = (M + 74, y + 52); by = y + 128; B = (A[0] + 56, by); C = (M + 24, by); D = (M + 184, A[1]); seg(cx, [(M + 12, by), (M + 214, by)], INK, 2); T(cx, "a", M + 208, by - 6, 13); seg(cx, [(M + 26, A[1]), (M + 214, A[1])], VIOLET, 2.8); seg(cx, [pol(A, dirn(B, A), 14), pol(B, dirn(A, B), 14)], INK, 1.8)
    ang(cx, B, A, C, 24, ACCENT, "", bg=.4); ang(cx, A, B, D, 24, ACCENT, "", bg=.4); pt(cx, A, "A", -4, -9, 13, BAD, 3.4); pt(cx, B, "B", 12, 14, 13); pt(cx, C, "C", 0, 15, 13); pt(cx, D, "D", 0, -9, 13, VIOLET)
    for i, (s, c) in enumerate((("1  Избери B и C на a.", INK), ("2  Построй ∢DAB,", ACCENT), ("    равен на ∢CBA.", ACCENT), ("3  Права AD.", VIOLET))): T(cx, s, M + 228, y + 52 + i * 20, 11.6, c)
    T(cx, "AD ∥ a", M + 228, y + 144, 17, VIOLET); T(cx, "Защо: ъглите са кръстни (Z) и са равни, значи правите са успоредни.", M + CW / 2, y + H - 9, 9.9, INK, "c"); y += H + 10
    return warn(cx, y, "Във втората стъпка отворът на пергела е по-голям от половината MN. Иначе дъгите няма да се срещнат.")
run("7-math-klett-70-postroyavane", draw)
