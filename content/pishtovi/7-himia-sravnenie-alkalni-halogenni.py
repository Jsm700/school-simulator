# Пищов: Алкални срещу халогенни — ринг: електронът прескача от K към Br; таблица лице в лице
from chem2 import *
def draw(cx):
    y = title(cx, "ХИМИЯ", "Алкални срещу халогенни", "Едните дават електрон, другите вземат. Идеална двойка.") + 4; H = 140; box(cx, M, y, CW, H, INK, .02); c = y + 70; A, B = (M + 84, c), (M + CW - 84, c)
    for (X, Y), s, n in ((A, "K", 1), (B, "Br", 7)):
        cx.new_path(); cx.arc(X, Y, 40, 0, TAU); cx.set_source_rgb(*MUTED); cx.set_line_width(1.2); cx.set_dash([4, 3]); cx.stroke(); cx.set_dash([]); el(cx, X, Y, s, 22)
        for k in range(n): a = 0 if n == 1 else 45 * (k + 1) + 180; p = pol((X, Y), a, 40); ball(cx, *p, 5.4, BLUE, ""); T(cx, "−", p[0], p[1] + 3.6, 10, WHITE, "c")
    p, q = pol(A, 0, 40), pol(B, 180, 40); arrow(cx, p[0] + 9, p[1], q[0] - 6, q[1], BLUE, 2.4, [6, 3], 9); T(cx, "e⁻", (p[0] + q[0]) / 2, c - 8, 15, BLUE, "c"); T(cx, "K → K⁺ + e⁻", A[0], y + 128, 12.4, VIOLET, "c"); T(cx, "Br + e⁻ → Br⁻", B[0], y + 128, 12.4, C_["Br"], "c"); eq(cx, "2K + Br₂ → 2KBr", M + CW / 2, y + 28, 15, OK, "c"); y += H + 9; rows = (("вид", "метали", "неметали"), ("при 20 °C", "твърди, с блясък", "газ, течност, твърдо"), ("ток, топлина", "провеждат", "не провеждат"), ("електрон", "ДАВАТ 1, йон M⁺", "ВЗЕМАТ 1, йон X⁻"), ("молекули", "без молекули, M", "двуатомни, X₂"), ("с водород", "реагират (хидриди)", "реагират (HX)"), ("с кислород", "реагират", "НЕ, не пряко"), ("с вода", "основа + водород", "киселини"))
    rh = 23; H = 30 + rh * len(rows); a, b = M + 82, M + 228; box(cx, a, y, 144, H, VIOLET, .08, lw=1.6); box(cx, b, y, CW - 228, H, ACCENT, .08, lw=1.6); T(cx, "Li Na K Rb Cs", a + 72, y + 20, 13.4, VIOLET, "c"); T(cx, "F Cl Br I", b + 74, y + 20, 13.4, ACCENT, "c")
    for i, (n, l, r) in enumerate(rows): q = y + 45 + i * rh; seg(cx, [(M, q - 16), (M + CW, q - 16)], mix(INK, WHITE, .75), .8); T(cx, n, M, q, 10.4, MUTED); T(cx, l, a + 72, q, 11.2, INK, "c"); T(cx, r, b + 74, q, 11.2, BAD if r.startswith("НЕ") else INK, "c")
    y += H + 9; H = 70; box(cx, M, y, CW, H, BAD, .05, lw=1.6); T(cx, "Активност: в обратни посоки", M + CW / 2, y + 18, 12.4, BAD, "c")
    for X, L, d in ((M + 16, ("Li", "Na", "K", "Rb", "Cs"), 1), (M + 210, ("F", "Cl", "Br", "I"), -1)): n = len(L); [el(cx, X + 13 + i * 33, y + 40, s, (7 + i * 1.6) if d > 0 else (14 - i * 2)) for i, s in enumerate(L)]; e = (X, X + n * 33 - 8); arrow(cx, *((e[0], y + 63, e[1], y + 63) if d > 0 else (e[1], y + 63, e[0], y + 63)), BAD, 2.4, None, 9)
    y += H + 8; return note(cx, y, "Металите не се разтварят във вода, а РЕАГИРАТ с нея.")
run("7-himia-sravnenie-alkalni-halogenni", draw)
