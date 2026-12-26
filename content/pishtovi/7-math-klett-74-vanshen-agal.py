# Пищов: Външен ъгъл — α и γ се плъзгат и запълват β′; обиколка около триъгълника дава 360°
from geo import *
assert 110 - 45 == 65 and 180 - 110 == 70 and 45 + 65 + 70 == 180
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Външен ъгъл на триъгълник", "Съседен на вътрешния. Прави се, като удължиш страната.") + 4; H = 196; box(cx, M, y, CW, H, INK, .02); al, ga = 52, 60; be = 180 - al - ga; A, B = (M + 44, y + 142), (M + 186, y + 142); h = 142 / (1 / math.tan(math.radians(al)) + 1 / math.tan(math.radians(be))); C = (A[0] + h / math.tan(math.radians(al)), A[1] - h); D = (M + CW - 20, B[1])
    def wed(V, a0, a1, r, c, s, up, k=.62): area(cx, [V] + [pol(V, lerp(a0, a1, i / 24), r) for i in range(25)], c, up, .7, 1.2, 6); s and lab(cx, s, *pol(V, (a0 + a1) / 2, r * k), 14)
    wed(A, 0, al, 44, BLUE, "α", True); wed(C, 180 + al, 360 - be, 40, OK, "γ", False, .66); wed(B, 0, al, 62, BLUE, "α", True); wed(B, al, al + ga, 62, OK, "γ", False); wed(B, 180 - be, 180, 24, MUTED, "", None); poly(cx, (A, B, C), INK, 0, 2.2); seg(cx, [B, D], BAD, 2.6, [7, 4]); seg(cx, [B, pol(B, al, 86)], VIOLET, 1.8, [5, 4]); T(cx, "β", B[0] - 32, B[1] - 6, 13, INK, "c"); arcp(cx, B, 70, 3, 180 - be - 3, BAD, 2.4); T(cx, "β′", B[0] + 82, B[1] - 34, 18, BAD, "c")
    [T(cx, s, *p, 13, INK, "c") for s, p in (("A", (A[0] - 11, A[1] + 5)), ("B", (B[0], B[1] + 16)), ("C", (C[0], C[1] - 6)))]; T(cx, "успоредна на AC", M + CW - 10, y + 24, 9.4, VIOLET, "r"); T(cx, "β′ = α + γ", M + CW / 2, y + 180, 22, BAD, "c"); y += H + 10; w = (CW - 10) / 2
    H = 106; head_box(cx, y, H, "Кой външен ъгъл, кои вътрешни", BLUE); T(cx, "Външният е сборът на двата далечни вътрешни,", M + 12, y + 38, 11.2); T(cx, "а с близкия (съседния) прави 180°.", M + 12, y + 54, 11.2); T(cx, "β′ + β = 180°", M + 12, y + 80, 14.5, MUTED); T(cx, "β′ > α   и   β′ > γ", M + CW - 12, y + 80, 14.5, BLUE, "r"); T(cx, "винаги е по-голям от всеки далечен", M + CW - 12, y + 97, 9.5, MUTED, "r"); y += H + 10
    H = 112; box(cx, M, y, w, H, VIOLET, .05, lw=1.4); T(cx, "Обиколката е 360°", M + w / 2, y + 18, 11.5, VIOLET, "c"); P = [(M + 46, y + 72), (M + 122, y + 72), (M + 76, y + 36)]; poly(cx, P, VIOLET, .08)
    for i in range(3): V, U, N_ = P[i], P[i - 1], P[(i + 1) % 3]; e = pol(V, dirn(U, V), 26); arrow(cx, *V, *e, INK, 1.3, [3, 2], 5); ang(cx, V, e, N_, 13, BAD, "123"[i], 11)
    T(cx, "∢1 + ∢2 + ∢3 = 360°", M + w / 2, y + 105, 11, VIOLET, "c")
    x = M + w + 10; box(cx, x, y, w, H, OK, .05, lw=1.4); T(cx, "Решена задача", x + 10, y + 18, 11.5, OK); T(cx, "β′ = 110°, α = 45°", x + 10, y + 40, 12.5); T(cx, "γ = 110° − 45° = 65°", x + 10, y + 63, 13, OK); T(cx, "β = 180° − 110° = 70°", x + 10, y + 84, 13, OK); T(cx, "45° + 65° + 70° = 180°, излиза", x + 10, y + 104, 9.2, MUTED); y += H + 10
    return warn(cx, y, "Външният ъгъл не е всичко извън триъгълника (360° − β), а само съседният на вътрешния.")
run("7-math-klett-74-vanshen-agal", draw)
