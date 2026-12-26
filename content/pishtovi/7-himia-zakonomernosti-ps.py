# Пищов: Закономерности — карта на главните групи: метали/неметали с границата B–At и стрелките; валентностите по групи
from chem2 import *
from chem import _at as _at_
RW = ("Li Be B C N O F", "Na Mg Al Si P S Cl", "K Ca Ga Ge As Se Br", "Rb Sr In Sn Sb Te I", "Cs Ba Tl Pb Bi Po At")
GR = ("IA", "IIA", "IIIA", "IVA", "VA", "VIA", "VIIA")
OX = ("Na₂O", "MgO", "Al₂O₃", "SiO₂", "P₂O₅", "SO₃", "Cl₂O₇"); HY = ("NaH", "MgH₂", "AlH₃", "SiH₄", "PH₃", "H₂S", "HCl"); VH = [n if n <= 4 else 8 - n for n in range(1, 8)]
for n, (o, h) in enumerate(zip(OX, HY), 1):
    a = _at_(o.translate(U)); e = [k for k in a if k != "O"][0]; assert a["O"] * 2 == a[e] * n, o; b = _at_(h.translate(U)); assert b["H"] == VH[n - 1] and VH == [1, 2, 3, 4, 3, 2, 1], h
def draw(cx):
    y = title(cx, "ХИМИЯ", "Закономерности в системата", "Знаеш ли мястото, знаеш и характера на елемента.") + 4; H = 226; box(cx, M, y, CW, H, INK, .02); k, h = 40, 31; X0, Y0 = M + 48, y + 40; border = {0: 2, 1: 3, 2: 4, 3: 5, 4: 6}
    [T(cx, g, X0 + (i + .5) * k, y + 34, 10.4, MUTED, "c") for i, g in enumerate(GR)]
    for r, R in enumerate(RW):
        for c, s in enumerate(R.split()): m = c < border[r]; col = ACCENT if m else BLUE; d = (4 - r + c) / 10 if m else (r + 6 - c) / 10; area(cx, (X0 + c * k + 1, Y0 + r * h + 1, k - 2, h - 2), col, None, .28 + .55 * min(1, d), .8); T(cx, s, X0 + (c + .5) * k, Y0 + (r + .68) * h, 15, INK, "c")
    P = [(X0 + 2 * k, Y0)]; [P.extend([(X0 + (r + 2) * k, Y0 + (r + 1) * h), (X0 + (r + 3) * k, Y0 + (r + 1) * h)]) for r in range(4)]; P.append((X0 + 6 * k, Y0 + 5 * h)); seg(cx, P, BAD, 3.4); arrow(cx, M + 26, Y0 + 4, M + 26, Y0 + 5 * h - 4, ACCENT, 3.6, None, 11); arrow(cx, X0 + 7 * k + 22, Y0 + 5 * h - 4, X0 + 7 * k + 22, Y0 + 4, BLUE, 3.6, None, 11)
    for X, s, c in ((M + 16, "по-метални", ACCENT), (X0 + 7 * k + 36, "по-неметални", BLUE)): cx.save(); cx.translate(X, Y0 + 2.5 * h); cx.rotate(-math.pi / 2); T(cx, s, 0, 0, 10.6, c, "c"); cx.restore()
    T(cx, "МЕТАЛИ", X0 + 4, y + 212, 12.4, ACCENT); T(cx, "границата: от B до At", X0 + 3.5 * k, y + 212, 10.4, BAD, "c"); T(cx, "НЕМЕТАЛИ", X0 + 7 * k - 4, y + 212, 12.4, BLUE, "r"); y += H + 9
    H = 130; box(cx, M, y, CW, H, OK, .05, lw=1.7); T(cx, "Валентностите в 3. период", M + 10, y + 19, 12.4, OK); xx = lambda i: M + 100 + i * 42; RM = ("I", "II", "III", "IV", "V", "VI", "VII")
    [T(cx, g, xx(i), y + 38, 10.4, MUTED, "c") for i, g in enumerate(GR)]; T(cx, "с кислород", M + 10, y + 62, 10.6, BAD); T(cx, "с водород", M + 10, y + 104, 10.6, BLUE)
    for i in range(7): T(cx, RM[i], xx(i), y + 60, 15, BAD, "c"); T(cx, OX[i], xx(i), y + 75, 10, INK, "c"); T(cx, RM[VH[i] - 1], xx(i), y + 102, 15, BLUE, "c"); T(cx, HY[i], xx(i), y + 117, 10, INK, "c")
    y += H + 9; w = (CW - 9) / 2; H = 78; box(cx, M, y, w, H, BAD, .05, lw=1.5); T(cx, "С кислород: висша", M + 10, y + 19, 12, BAD); T(cx, "= номера на групата", M + 10, y + 39, 11.8); T(cx, "S е във VIA: VI, значи SO₃", M + 10, y + 56, 10.4, MUTED); T(cx, "изключение: F винаги е I", M + 10, y + 71, 10.4, BAD); x = M + w + 9; box(cx, x, y, w, H, BLUE, .05, lw=1.5); T(cx, "С водород", x + 10, y + 19, 12, BLUE); T(cx, "до IVA: номера; после 8 − номера", x + 10, y + 39, 10); T(cx, "S: 8 − 6 = 2, значи H₂S", x + 10, y + 60, 12, OK); y += H + 9
    return warn(cx, y, "Плавно растат Z и атомната маса. Периодично се повтарят свойствата и валентността.") if False else note(cx, y, "Плавно: Z и атомната маса. Периодично: свойствата и валентността.")
run("7-himia-zakonomernosti-ps", draw)
