# Пищов: Еднакви триъгълници — единият е завъртяно копие на другия; буквите се четат в двойки
from geo import *
assert 18 - 7 - 5 == 6
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Еднакви триъгълници", "Сложиш ли единия върху другия, съвпадат напълно.") + 4; H = 178; box(cx, M, y, CW, H, INK, .02); T1 = ((0, 0), (118, 0), (34, -78)); A, B, C = [(M + 28 + a, y + 124 + b) for a, b in T1]; t = math.radians(-152); O = (M + 338, y + 80); Mm, N, P = [(O[0] + a * math.cos(t) - b * math.sin(t), O[1] + a * math.sin(t) + b * math.cos(t)) for a, b in T1]
    for tr, n in (((A, B, C), "ABC"), ((Mm, N, P), "MNP")):
        for i, (c, k) in enumerate(((BLUE, 1), (OK, 2), (ACCENT, 3))): ang(cx, tr[i], tr[(i + 1) % 3], tr[(i + 2) % 3], 17, c, n=k, bg=.35)
        tri(cx, *tr, n, INK, .02, 14, 2); tick(cx, tr[0], tr[1], 1); tick(cx, tr[1], tr[2], 2); tick(cx, tr[2], tr[0], 3)
    cx.new_path(); cx.move_to(M + 152, y + 82); cx.curve_to(M + 168, y + 56, M + 186, y + 52, M + 204, y + 64); cx.set_source_rgb(*VIOLET); cx.set_line_width(2.2); cx.stroke(); head(cx, M + 206, y + 66, .75, VIOLET, 9); T(cx, "завърти", M + 180, y + 44, 10, VIOLET, "c"); T(cx, "еднакви чертички: равни страни;  еднакви дъги: равни ъгли", M + CW / 2, y + H - 10, 10, INK, "c"); y += H + 10
    H = 122; box(cx, M, y, CW, H, BLUE, .04, lw=1.4); T(cx, "Редът на буквите казва кое на кое отговаря", M + 10, y + 19, 12, BLUE); z = 25; q = y + 58; x0 = M + 104
    T(cx, "△", x0 - 24, q, 21, INK); T(cx, "≅  △", x0 + 78, q, 21, INK); X1 = [x0 + 8 + i * 24 for i in range(3)]; X2 = [x0 + 142 + i * 25 for i in range(3)]
    for i, c in enumerate((BLUE, OK, ACCENT)):
        T(cx, "ABC"[i], X1[i], q, z, c, "c"); T(cx, "MNP"[i], X2[i], q, z, c, "c"); d = 12 + 7 * i; seg(cx, [(X1[i], q + 5), (X1[i], q + 5 + d), (X2[i], q + 5 + d), (X2[i], q + 5)], c, 1.8, (None, [5, 3], [2, 2])[i])
    T(cx, "AB = MN     BC = NP     AC = MP", M + CW / 2, y + 112, 13, INK, "c"); y += H + 10
    H = 114; head_box(cx, y, H, "Решена задача", OK); T(cx, "△ABC ≅ △MNP,  AB = 7,  NP = 5,  периметърът на △ABC е 18 cm.", M + 10, y + 38, 10); T(cx, "BC = NP = 5", M + 12, y + 59, 13.5); T(cx, "AC = 18 − 7 − 5 = 6", M + 12, y + 80, 13.5); T(cx, "MP = AC = 6 cm", M + 12, y + 103, 15.5, OK); T(cx, "еднаквите имат", M + CW - 12, y + 66, 10.4, MUTED, "r"); T(cx, "равни периметри", M + CW - 12, y + 80, 10.4, MUTED, "r"); y += H + 10
    return warn(cx, y, "△ABC ≅ △MNP и △ABC ≅ △NMP не е едно и също: във второто A отговаря на N.")
run("7-math-klett-79-ednakvi", draw)
