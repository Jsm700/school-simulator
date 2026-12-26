# Пищов: Преговор „Равнобедрени и правоъгълни“ — един чертеж, който събира и трите факта
from geo import *
assert 12 / 2 == 6
def draw(cx):
    y = title(cx, "МАТЕМАТИКА · ПРЕГОВОР", "Равнобедрен и правоъгълен", "Три факта, които се срещат постоянно заедно.") + 4; w = (CW - 16) / 3; H = 142
    for i, (n, c, a, b) in enumerate((("равнобедрен", BLUE, "α = β", "h, l и m съвпадат"), ("ъгъл 30°", ACCENT, "a = {c|2}", "катетът срещу 30°"), ("медиана", OK, "m = {c|2}", "към хипотенузата"))):
        x = M + i * (w + 8); box(cx, x, y, w, H, c, .05, lw=1.5); T(cx, n, x + w / 2, y + 18, 12, c, "c")
        if i == 0: A, B, C = (x + 24, y + 92), (x + w - 24, y + 92), (x + w / 2, y + 30); [ang(cx, *q, 14, c, bg=.4) for q in ((A, B, C), (B, A, C))]; poly(cx, (A, B, C), c, .06, 1.8); tick(cx, A, C, 2); tick(cx, B, C, 2); F = mid(A, B); seg(cx, [C, F], VIOLET, 2.2); rght(cx, F, B, C, 7)
        else:
            A, B = (x + 10, y + 92), (x + w - 10, y + 92); r = dist(A, B) / 2; F = mid(A, B); C = pol(F, 60, r); i == 1 and ang(cx, A, B, C, 26, c, "30°", 9.5, bg=.4, k=1.4); poly(cx, (A, B, C), c, .06, 1.8); rght(cx, C, A, B, 7)
            if i == 1: seg(cx, [B, C], BAD, 3.8)
            else: seg(cx, [F, C], BAD, 3.4); [tick(cx, F, p) for p in (A, B, C)]
        ml(cx, a, x + w / 2, y + 116, 15, INK, "c"); T(cx, b, x + w / 2, y + 135, 9.2, MUTED, "c")
    y += H + 10; H = 226; head_box(cx, y, H, "Една задача с всичко вътре", VIOLET); T(cx, "∢C = 90°, ∢A = 30°, AB = 12 cm, M е среда на AB.", M + 10, y + 37, 11.2); T(cx, "Какъв е △MBC и колко е периметърът му?", M + 10, y + 53, 11.2); A, B = (M + 24, y + 200), (M + 204, y + 200); F = mid(A, B); C = pol(F, 60, 90); area(cx, (F, B, C), OK, True, .8, 1.2); ang(cx, A, B, C, 34, ACCENT, "30°", 11, bg=.4, k=1.35); ang(cx, B, A, C, 20, BLUE, "60°", 11, bg=.4, k=1.7); poly(cx, (A, B, C), VIOLET, .03, 2.2); seg(cx, [F, C], BAD, 3); rght(cx, C, A, B, 10); [tick(cx, F, p, 1) for p in (A, B, C)]; tick(cx, B, C, 1); [T(cx, s, p[0] + a, p[1] + b, 13, INK, "c") for s, p, a, b in (("A", A, -8, 12), ("B", B, 8, 12), ("C", C, 4, -7), ("M", F, 0, 16))]
    [T(cx, s, M + 222, y + 78 + i * 20.5, z, c) for i, (s, z, c) in enumerate((("BC = 12 : 2 = 6", 12.4, ACCENT), ("(срещу 30°)", 9.6, MUTED), ("CM = 12 : 2 = 6", 12.4, BAD), ("(медиана)", 9.6, MUTED), ("MB = 6 (половин AB)", 11.6, INK), ("△MBC е равностранен", 11.6, OK), ("P = 3 · 6 = 18 cm", 13.6, OK)))]; y += H + 10
    H = 104; box(cx, M, y, CW, H, OK, .05, lw=1.4); T(cx, "Работят и наобратно", M + 10, y + 19, 12, OK); [T(cx, s, M + 14, y + 41 + i * 18, 11) for i, s in enumerate(("два равни ъгъла: триъгълникът е равнобедрен", "катет половината от хипотенузата: срещу него е 30°", "медиана половината от страната: срещу страната е 90°", "равнобедрен с ъгъл 60°: равностранен"))]; return y + H
run("7-math-klett-141-pregovor-triagalnitsi", draw)
