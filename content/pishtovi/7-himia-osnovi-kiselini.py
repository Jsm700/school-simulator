# Пищов: Основи и киселини — две чаши с йони; таблица; какво става, като се срещнат
from chem2 import *
def draw(cx):
    y = title(cx, "ХИМИЯ", "Основи и киселини", "OH⁻ срещу H⁺. Срещнат ли се, става вода.") + 4; w = (CW - 9) / 2; H = 204
    for i, (n, c, liq, a, b, ion, L) in enumerate((("ОСНОВА", BLUE, (.40, .56, .94), ("K⁺", C_["K"]), ("OH⁻", (.20, .40, .86)), "KOH → K⁺ + OH⁻", ("LiOH → Li⁺ + OH⁻", "Ca(OH)₂ → Ca²⁺ + 2OH⁻")), ("КИСЕЛИНА", BAD, (.96, .50, .48), ("H⁺", C_["H"]), ("Br⁻", C_["Br"]), "HBr → H⁺ + Br⁻", ("HI → H⁺ + I⁻", "H₂SO₄ → 2H⁺ + SO₄²⁻")))):
        x = M + i * (w + 9); box(cx, x, y, w, H, c, .05, lw=1.8); T(cx, n, x + w / 2, y + 21, 14, c, "c"); cup(cx, x + 34, y + 32, w - 68, 76, .82, liq, .55); [ball(cx, x + 54 + (k % 4) * 26, y + 62 + (k // 4) * 27, 10.4, *((a if (k + k // 4) % 2 == 0 else b)[::-1]), INK if (k + k // 4) % 2 == 0 and i == 1 else WHITE) for k in range(8)]; T2(cx, ion, x + w / 2, y + 130, 14.4, c); [T2(cx, s, x + w / 2, y + 152 + k * 18, 11.6, INK) for k, s in enumerate(L)]; T(cx, ("метал + хидроксидни йони", "водородни + киселинни йони")[i], x + w / 2, y + 192, 9.8, MUTED, "c")
    y += H + 9; H = 114; box(cx, M, y, CW, H, INK, .02); [T(cx, s, X, y + 18, 11.4, c, "c") for s, X, c in (("в основа", M + 176, BLUE), ("в киселина", M + 298, BAD))]
    for i, (n, l, r, cl, cr) in enumerate((("pH", "над 7", "под 7", None, None), ("лакмус", "син", "червен", (.18, .34, .84), (.86, .18, .22)), ("фенолфталеин", "малиновочервен", "безцветен", (.82, .10, .44), (.95, .97, 1)), ("повече са", "OH⁻", "H⁺", None, None))): q = y + 40 + i * 21; seg(cx, [(M + 8, q - 14.5), (M + CW - 8, q - 14.5)], mix(INK, WHITE, .75), .8); T(cx, n, M + 12, q, 11.4, MUTED); [(T(cx, s, X, q, 11.6, INK, "c"), cc and (dot(cx, X - 60, q - 4, 6, INK), dot(cx, X - 60, q - 4, 5, cc))) for s, X, cc in ((l, M + 176, cl), (r, M + 304, cr))]
    y += H + 9; H = 132; box(cx, M, y, CW, H, OK, .05, lw=1.7); T(cx, "С какво реагират", M + 10, y + 19, 12.4, OK)
    for i, (n, e) in enumerate((("основа + киселина", "KOH + HCl → KCl + H₂O"), ("основа + CO₂", "2KOH + CO₂ → K₂CO₃ + H₂O"), ("киселина + метал", "Zn + 2HCl → ZnCl₂ + H₂"), ("киселина + оксид", "CuO + 2HCl → CuCl₂ + H₂O"))): q = y + 42 + i * 25; T(cx, n, M + 12, q, 11, (VIOLET, BLUE, BAD, BAD)[i]); eq(cx, e, M + 142, q, 14)
    return y + H
def T2(cx, s, x, y, z, c):
    """реакция на дисоциация; ²⁺ и ²⁻ се рисуват с горен индекс, а йонният баланс е написан на ръка"""
    P = re.split("(→|²)", s); W = sum(z * 1.7 if p == "→" else text_w(cx, "2", z * .62) if p == "²" else text_w(cx, p, z) for p in P); X = x - W / 2
    for p in P:
        if p == "→": arrow(cx, X + z * .25, y - z * .34, X + z * 1.4, y - z * .34, INK, 1.5, None, 6); X += z * 1.7
        elif p == "²": X += T(cx, "2", X, y - z * .36, z * .62, c)
        elif p: T(cx, p, X, y, z, c); X += text_w(cx, p, z)
run("7-himia-osnovi-kiselini", draw)
