# Пищов: Периодична система — истинската карта в дългия вариант с цветни групи; брой по периоди; А и Б
from chem2 import *
PT = """H . . . . . . . . . . . . . . . . He
Li Be . . . . . . . . . . B C N O F Ne
Na Mg . . . . . . . . . . Al Si P S Cl Ar
K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr
Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe
Cs Ba La Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn
Fr Ra Ac Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og"""
G = [r.split() for r in PT.split("\n")]; N = [sum(c != "." for c in r) for r in G]; N[5] += 14; N[6] += 14
assert N == [2, 8, 8, 18, 18, 32, 32] and sum(N) == 118
def draw(cx):
    y = title(cx, "ХИМИЯ", "Периодична система", "118 елемента, подредени по броя на протоните.") + 4; H = 214; box(cx, M, y, CW, H, INK, .02); k = 19.2; X0, Y0 = M + 24, y + 32; FC = {0: (.62, .38, .80), 1: (.92, .56, .26), 16: (.40, .66, .16), 17: (.24, .54, .86)}
    [T(cx, str(i + 1), X0 + (i + .5) * k, y + 26, 8.6, FC.get(i, MUTED), "c") for i in range(18)]
    for r, R in enumerate(G):
        T(cx, str(r + 1), M + 15, Y0 + (r + .68) * k, 11, BAD, "c")
        for c, s in enumerate(R):
            if s != ".": col = MUTED if s == "H" else FC.get(c, (.66, .70, .78)); area(cx, (X0 + c * k + .7, Y0 + r * k + .7, k - 1.4, k - 1.4), col, None, .55 if c in FC and s != "H" else .84, .7); T(cx, s, X0 + (c + .5) * k, Y0 + (r + .68) * k, 8.8, INK, "c")
    for j, (n, z) in enumerate((("лантаноиди: 14, от 6. период", "58–71"), ("актиноиди: 14, от 7. период", "90–103"))):
        q = Y0 + 7 * k + 6 + j * 17; [area(cx, (X0 + 3 * k + i * k * .56, q, k * .56 - 1, 13), (VIOLET, BAD)[j], None, .74, .6) for i in range(14)]; T(cx, n, X0 + 11.2 * k, q + 10, 9, INK)
    T(cx, "период", M + 6, y + 14, 8.6, BAD); T(cx, "групи →", X0 + 3 * k, y + 14, 8.6, MUTED); X = X0 + 2.4 * k; T(cx, "алкални", X, Y0 + 15, 10.4, FC[0]); T(cx, "халогени", X + 62, Y0 + 15, 10.4, (.30, .52, .08)); T(cx, "благородни газове", X + 128, Y0 + 15, 10.4, FC[17]); y += H + 9
    H = 104; box(cx, M, y, CW, H, BAD, .04, lw=1.6); T(cx, "Периоди: редовете", M + 10, y + 19, 12.4, BAD); [(area(cx, (M + 20 + i * 50, y + 78 - n * 1.35, 34, n * 1.35), BAD if i < 3 else ACCENT, None, .4, 1.1), T(cx, str(n), M + 37 + i * 50, y + 74 - n * 1.35, 13, INK, "c"), T(cx, f"{i + 1}.", M + 37 + i * 50, y + 92, 10.4, MUTED, "c")) for i, n in enumerate(N)]; T(cx, "3 малки", M + 88, y + 40, 10.4, BAD, "c"); T(cx, "4 големи", M + 228, y + 34, 10.4, ACCENT, "c"); y += H + 9
    H = 58; box(cx, M, y, CW, H, OK, .06, lw=1.6); el(cx, M + 26, y + 29, "Na", 13); arrow(cx, M + 46, y + 29, M + 256, y + 29, OK, 2.4, None, 9); ball(cx, M + 276, y + 29, 13, FC[17], "Ar"); T(cx, "всеки период (без първия)", M + 150, y + 22, 10.4, INK, "c"); T(cx, "започва с метал, свършва с газ", M + 150, y + 46, 10.4, OK, "c"); T(cx, "благороден", M + CW - 8, y + 26, 10, FC[17], "r"); T(cx, "газ", M + CW - 8, y + 39, 10, FC[17], "r"); y += H + 9
    w = (CW - 9) / 2; H = 84; box(cx, M, y, w, H, VIOLET, .05, lw=1.5); T(cx, "Групи: колоните", M + 10, y + 19, 12.4, VIOLET); T(cx, "в една група = сходни свойства", M + 10, y + 39, 10.2); T(cx, "Na е 3. период, IA група", M + 10, y + 59, 11.6, VIOLET); T(cx, "Cl е 3. период, VIIA група", M + 10, y + 76, 11.2, VIOLET); x = M + w + 9; box(cx, x, y, w, H, BLUE, .05, lw=1.5); T(cx, "Два варианта", x + 10, y + 19, 12.4, BLUE); T(cx, "класически: 8 групи,", x + 10, y + 39, 10.6); T(cx, "главни (А) и вторични (Б)", x + 10, y + 53, 10.6); T(cx, "дълъг: 18 групи, 1–18", x + 10, y + 74, 10.6); return y + H
run("7-himia-periodichna-sistema", draw)
