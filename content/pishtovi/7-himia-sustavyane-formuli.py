# Пищов: Съставяне на формули по валентност — четирите стъпки за Al и O, още четири с проверка
from chem2 import *
RN = {"I": 1, "II": 2, "III": 3, "IV": 4, "VI": 6}
def sol(a, va, b, vb):
    n = math.lcm(RN[va], RN[vb]); i, j = n // RN[va], n // RN[vb]; s = "₀₁₂₃₄₅₆"; return n, i, j, a + (s[i] if i > 1 else "") + b + (s[j] if j > 1 else "")
assert sol("Al", "III", "O", "II") == (6, 2, 3, "Al₂O₃") and sol("Ca", "II", "O", "II")[3] == "CaO" and sol("S", "VI", "O", "II")[3] == "SO₃" and sol("Mg", "II", "Cl", "I")[3] == "MgCl₂" and sol("Na", "I", "S", "II")[3] == "Na₂S"
def draw(cx):
    y = title(cx, "ХИМИЯ", "Съставяне на формули", "Знаеш валентностите? Значи знаеш и формулата.") + 4; H = 226; box(cx, M, y, CW, H, ACCENT, .04, lw=1.7); T(cx, "Алуминий и кислород, стъпка по стъпка", M + 10, y + 19, 12.4, ACCENT)
    for i, (t, d) in enumerate((("Знаци и валентности", "металът е вляво"), ("Най-малкото общо кратно", "НОК на 3 и 2"), ("Дели на всяка валентност", "това са индексите"), ("Напиши", "единицата не се пише"))):
        q = y + 52 + i * 48; dot(cx, M + 24, q, 12, ACCENT); T(cx, str(i + 1), M + 24, q + 5, 14, WHITE, "c"); T(cx, t, M + 44, q - 1, 11.4); T(cx, d, M + 44, q + 13, 9.8, MUTED); i < 3 and arrow(cx, M + 24, q + 15, M + 24, q + 33, MUTED, 1.4, None, 6); X = M + 214
        if i == 0: a = T(cx, "Al", X, q + 11, 24); T(cx, "III", X + a / 2, q - 10, 11, BAD, "c"); b = T(cx, "O", X + 54, q + 11, 24); T(cx, "II", X + 54 + b / 2, q - 10, 11, BAD, "c")
        if i == 1: T(cx, "НОК = 6", X, q + 7, 18, VIOLET)
        if i == 2: T(cx, "Al:  6 : 3 = 2", X, q - 1, 13.4); T(cx, "O:  6 : 2 = 3", X, q + 15, 13.4)
        if i == 3: T(cx, "Al₂O₃", X, q + 10, 26, OK)
    y += H + 9; H = 126; box(cx, M, y, CW, H, BLUE, .04, lw=1.5); cols = (M + 14, M + 92, M + 168, M + 258); [T(cx, s, X, y + 19, 10.4, MUTED) for s, X in zip(("валентности", "НОК", "индекси", "формула"), cols)]; T(cx, "вид", M + CW - 12, y + 19, 10.4, MUTED, "r")
    for i, (a, va, b, vb, n) in enumerate((("Na", "I", "S", "II", "Na"), ("Mg", "II", "Cl", "I", ""), ("Ca", "II", "O", "II", ""), ("S", "VI", "O", "II", ""))):
        N, p, r, f = sol(a, va, b, vb); q = y + 43 + i * 23; seg(cx, [(M + 8, q - 16), (M + CW - 8, q - 16)], mix(BLUE, WHITE, .6), .8); x = M + 14
        for s, v in ((a, va), (b, vb)): x += T(cx, s, x, q, 14); x += T(cx, v, x + 1, q - 6, 8, BAD) + 6
        T(cx, str(N), cols[1] + 6, q, 14, VIOLET); T(cx, f"{N}:{RN[va]}={p},  {N}:{RN[vb]}={r}", cols[2] - 24, q, 11); T(cx, f, cols[3], q, 15, OK)
        T(cx, ("сулфид", "хлорид", "оксид", "триоксид")[i], M + CW - 12, q, 10, INK, "r")
    y += H + 9; H = 72; box(cx, M, y, CW, H, VIOLET, .05, lw=1.5); T(cx, "Само неметали? Пиши по този ред:", M + 10, y + 19, 11.6, VIOLET); L = ("C", "N", "H", "S", "I", "Br", "Cl", "O", "F"); [(T(cx, s, M + 24 + i * 40, y + 47, 17, INK, "c"), i < 8 and arrow(cx, M + 36 + i * 40, y + 41, M + 52 + i * 40, y + 41, MUTED, 1.2, None, 5)) for i, s in enumerate(L)]; T(cx, "затова CO₂, а не O₂C;  NH₃, а не H₃N", M + 10, y + 64, 10.4, MUTED); y += H + 9
    return warn(cx, y, "Ca и O са II и II: НОК = 2, индексите са 1 и 1. Пишем CaO, не Ca₂O₂.")
run("7-himia-sustavyane-formuli", draw)
