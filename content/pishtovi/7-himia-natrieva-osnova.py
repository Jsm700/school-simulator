# Пищов: Натриева основа — разяжда; индикаторите; какво става в разтвора; с киселина и с CO₂
from chem import *
C = film_of("7-himia-naoh")
def sign(cx, x, y):
    """международният знак „разяждащо“"""
    cx.new_path(); [cx.line_to(x + a, y + b) for a, b in ((0, -31), (31, 0), (0, 31), (-31, 0))]; cx.close_path(); cx.set_line_join(1); fill(cx, WHITE, 1, (.86, .08, .10), 3.4)
    for d in (-1, 1): cx.save(); cx.translate(x + d * 9, y - 12); cx.rotate(d * .9); cx.new_path(); cx.rectangle(-2.4, -8, 4.8, 13); fill(cx, WHITE, 1, INK, 1.2); cx.restore(); dot(cx, x + d * 14, y - 3, 1.7); dot(cx, x + d * 14, y + 2, 1.7)
    cx.new_path(); cx.rectangle(x - 21, y + 7, 17, 5); fill(cx, INK); dot(cx, x - 14, y + 7, 2.6, WHITE); cx.new_path(); [cx.line_to(x + a, y + b) for a, b in ((4, 8), (18, 8), (21, 11), (18, 14), (4, 14))]; cx.close_path(); fill(cx, INK); dot(cx, x + 14, y + 8, 2.4, WHITE)
def draw(cx):
    y = title(cx, "ХИМИЯ", "Натриев хидроксид. Натриева основа") + 3
    H = 96; w1 = 214; box(cx, M, y, w1, H, INK, .02); film(cx, M + 46, y + 46, .42, lambda c: C.granules(c, 0, 0, 1)); T(cx, "NaOH", M + 46, y + 22, 14, INK, "c"); T(cx, "бял, твърд", M + 46, y + 78, 9.4, INK, "c"); T(cx, "поема влага", M + 46, y + 90, 9.4, MUTED, "c"); arrow(cx, M + 88, y + 48, M + 112, y + 48, INK, 2); T(cx, "+ вода", M + 99, y + 40, 9, BLUE, "c"); film(cx, M + 140, y + 28, .36, lambda c: C.beaker(c, 0, 0, 150, 130, 1)); T(cx, "натриева основа", M + 164, y + 90, 9.8, BLUE, "c"); T(cx, "затопля се!", M + 166, y + 20, 9.4, BAD, "c")
    x = M + w1 + 8; w2 = CW - w1 - 8; box(cx, x, y, w2, H, BAD, .07, lw=1.6); sign(cx, x + 38, y + 42); T(cx, "РАЗЯЖДА", x + 73, y + 24, 13, BAD); film(cx, x + 96, y + 47, .46, lambda c: C.goggles(c, 0, 0, 100, 1)); film(cx, x + 132, y + 47, .34, lambda c: C.glove(c, 0, 0, 100, 1)); T(cx, "очила и ръкавици", x + w2 / 2 + 6, y + 88, 10, INK, "c"); y += H + 8
    H = 62; box(cx, M, y, CW, H, BLUE, .06, lw=1.4); T(cx, "Дисоциация", M + 12, y + 18, 11.5, BLUE); T(cx, "NaOH", M + 26, y + 46, 18); arrow(cx, M + 88, y + 40, M + 118, y + 40, INK, 2); ball(cx, M + 142, y + 38, 16, (.55, .58, .66), "Na⁺"); T(cx, "+", M + 170, y + 45, 18, INK, "c"); ball(cx, M + 200, y + 38, 17, BLUE, "OH⁻"); T(cx, "Йоните OH⁻ сменят", M + 232, y + 36, 10); T(cx, "цвета на индикаторите.", M + 232, y + 49, 10); y += H + 8
    H = 118; box(cx, M, y, CW, H, INK, .02); T(cx, "Индикаторите в основа", M + CW / 2, y + 17, 11.5, INK, "c")
    for i, (n, a, b, ta, tb) in enumerate((("лакмус", (.62, .42, .82), (.15, .32, .80), "виолетов", "СИН"), ("универсален", (.72, .82, .30), (.15, .32, .80), "", "СИН"), ("фенолфталеин", (.96, .97, .99), (.86, .10, .42), "безцветен", "МАЛИНОВ"))):
        X = M + CW * (i + .5) / 3
        for d, c in ((-24, a), (24, b)): film(cx, X + d, y + 24, .28, lambda q: C.tube(q, 0, 0, 1, c, .7))
        arrow(cx, X - 10, y + 62, X + 10, y + 62, INK, 1.5, None, 6); T(cx, ta, X - 26, y + 98, 8.8, MUTED, "c"); T(cx, tb, X + 26, y + 98, 10, b, "c"); T(cx, n, X, y + 111, 10.5, INK, "c")
    y += H + 7; H = 86; w = (CW - 8) / 2
    for i, (t, e, n, c) in enumerate((("С киселина: неутрализация", "NaOH + HCl → NaCl + H₂O", "сол и вода + топлина", OK), ("С въглероден диоксид", "2NaOH + CO₂ → Na₂CO₃ + H₂O", "сол и вода", VIOLET))):
        x = M + i * (w + 8); box(cx, x, y, w, H, c, .07, lw=1.4); T(cx, t, x + w / 2, y + 17, 10.8, c, "c"); eq(cx, e, x + w / 2, y + 40, 11.4 if i == 0 else 10.2, INK, "c"); T(cx, n, x + w / 2, y + 57, 10, INK, "c")
        if i == 0: ball(cx, x + 36, y + 71, 11, BLUE, "OH⁻"); T(cx, "+", x + 58, y + 75, 13, INK, "c"); ball(cx, x + 80, y + 71, 11, BAD, "H⁺"); arrow(cx, x + 98, y + 71, x + 116, y + 71, INK, 1.6, None, 6); T(cx, "H₂O", x + 122, y + 76, 14, BLUE)
        else: T(cx, "затова се пази затворен", x + w / 2, y + 80, 9.2, MUTED, "c") if False else film(cx, x + w / 2, y + 71, .26, lambda c: C.co2(c, 0, 0, 40, 1)) if hasattr(C, "co2") else None
    y += H + 7; H = 100; box(cx, M, y, CW, H, ACCENT, .05, lw=1.4); T(cx, "Как се получава", M + 12, y + 18, 11.5, ACCENT); T(cx, "не се среща в природата", M + 112, y + 18, 9.4, MUTED); film(cx, M + 36, y + 46, .34, lambda c: C.factory(c, 0, 0, 100, 1)); T(cx, "В завода: ток през разтвор на NaCl (електролиза)", M + 62, y + 48, 10)
    T(cx, "В лабораторията:", M + 12, y + 72, 10); q = eq(cx, "Na₂O + H₂O → 2NaOH", M + 104, y + 72, 10.6); T(cx, "или", M + 77, y + 90, 10); eq(cx, "2Na + 2H₂O → 2NaOH + H₂", M + 104, y + 90, 10.6); film(cx, M + CW - 34, y + 66, .42, lambda c: C.soap(c, 0, 0, 100, 1)); T(cx, "каустик = сапун", M + CW - 12, y + 112, 9, INK, "r") if False else None; T(cx, "мазнини + NaOH = сапун", M + CW - 10, y + 95, 8.8, INK, "r"); return y + H
run("7-himia-natrieva-osnova", draw)
