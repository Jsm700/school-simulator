# Пищов: II признак — страна и двата ѝ ъгъла: лъчите се срещат само на едно място; ширината на реката без брод
from geo import *
def draw(cx):
    y = title(cx, "МАТЕМАТИКА", "Втори признак за еднаквост", "Страна и двата ъгъла до нея.") + 4; H = 162; box(cx, M, y, CW, H, OK, .03, lw=1.5)
    for i, n in enumerate(("ABC", "MNP")):
        A = (M + 24 + i * 188, y + 124); B = (A[0] + 126, A[1]); a, b = 58, 42; h = 126 / (1 / math.tan(math.radians(a)) + 1 / math.tan(math.radians(b))); C = (A[0] + h / math.tan(math.radians(a)), A[1] - h); ang(cx, A, B, C, 24, BLUE, bg=.35); ang(cx, B, A, C, 26, ACCENT, n=2, bg=.35); seg(cx, [A, pol(C, a, 16)], INK, 1.6, [5, 3]); seg(cx, [B, pol(C, 180 - b, 16)], INK, 1.6, [5, 3]); seg(cx, [A, B], OK, 3.8); tick(cx, A, B, 1); pt(cx, C, r=3.6, col=BAD); [T(cx, s, *p, 13, INK, "c") for s, p in zip(n, ((A[0] - 9, A[1] + 8), (B[0] + 9, B[1] + 8), (C[0] + 14, C[1] + 1)))]
    T(cx, "≅", M + 186, y + 88, 24, OK, "c"); T(cx, "двата лъча се срещат само в една точка", M + CW / 2, y + 152, 11.5, OK, "c"); y += H + 10
    H = 76; box(cx, M, y, CW, H, BLUE, .05, lw=1.4); T(cx, "Стигат страна и кои да е два съответни ъгъла", M + 10, y + 19, 11.8, BLUE); T(cx, "Два ъгъла равни, значи и третият: γ = 180° − α − β.", M + 12, y + 39, 11); T(cx, "В еднакви триъгълници са равни и съответните h, l и m.", M + 12, y + 60, 11, MUTED); y += H + 10
    H = 214; head_box(cx, y, H, "Решена задача: колко е широка реката?", VIOLET); k = 62; B = (M + 40, y + 106); A = (B[0], B[1] - k); C = (B[0] + 56, B[1]); D = (C[0] + 56, B[1]); E = (D[0], D[1] + k); cx.save(); cx.rectangle(M + 8, A[1] + 4, 176, k - 8); cx.clip(); cx.new_path(); cx.rectangle(M + 8, A[1] + 4, 176, k - 8); cx.set_source_rgb(*mix(BLUE, WHITE, .72)); cx.fill()
    for r in range(3): seg(cx, [(M + 8 + i * 4, A[1] + 18 + r * 15 + 2 * math.sin(i * .9 + r)) for i in range(46)], mix(BLUE, WHITE, .4), 1.1)
    cx.restore(); poly(cx, (A, B, C), ACCENT, .22, 1.6); poly(cx, (E, D, C), ACCENT, .22, 1.6); seg(cx, [B, D], INK, 2); rght(cx, B, A, C, 8, INK); rght(cx, D, E, C, 8, INK); [ang(cx, C, *q, 13, BAD, bg=.5) for q in ((A, B), (D, E))]; tick(cx, B, C, 2); tick(cx, C, D, 2)
    dot(cx, A[0], A[1] - 9, 9, OK); seg(cx, [(A[0], A[1] - 1), (A[0], A[1] - 9)], INK, 2.4); [T(cx, s, *p, 12.5, INK, "c") for s, p in (("A", (A[0] + 15, A[1] - 6)), ("B", (B[0] - 10, B[1] + 10)), ("C", (C[0] - 4, C[1] + 16)), ("D", (D[0] + 11, D[1] + 4)), ("E", (E[0] + 11, E[1] + 4)))]; T(cx, "река", M + 164, A[1] + 34, 10.5, BLUE, "c")
    for i, (s, c) in enumerate((("BC = CD (така мерим)", INK), ("∢B = ∢D = 90°", INK), ("∢ACB = ∢ECD", BAD), ("(противоположни)", BAD), ("△ABC ≅ △EDC (II)", VIOLET), ("AB = ED", OK), ("Мериш ED на сушата!", OK))): T(cx, s, M + 206, y + 44 + i * 22, (12, 12, 12, 10, 12, 16, 11.5)[i], c)
    T(cx, "Вървиш по брега от B до D, после навътре, докато C и A застанат в една линия.", M + CW / 2, y + H - 9, 8.7, MUTED, "c"); y += H + 10
    return y - 10
run("7-math-klett-82-vtori-priznak", draw)
