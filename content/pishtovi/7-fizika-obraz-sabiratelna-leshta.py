# Пищов: Образ от събирателна леща — трите случая, построени в мащаб с двата лъча
from phy2 import *
def img(d, f): return d * f / (d - f)
assert abs(img(3, 1) - 1.5) < 1e-9 and img(1.5, 1) == 3 and img(.5, 1) == -1
def case(cx, x, y, w, h, Lx, u, d, H_, c, n1, n2, n3):
    """u = пиксели за едно f; d = разстояние на предмета във f; H_ = височина на предмета"""
    box(cx, x, y, w, h, c, .04, lw=1.6); ax = y + h * .52; seg(cx, [(x + 6, ax), (x + w - 6, ax)], MUTED, 1, [6, 3, 1.5, 3]); L = (Lx, ax); conv(cx, *L, h * .34, 7)
    for k in (-2, -1, 1, 2):
        X = Lx + k * u
        if x + 8 < X < x + w - 8: dot(cx, X, ax, 2.6, BAD); T(cx, ("F" if abs(k) == 1 else "2F"), X, ax + 13, 10, BAD, "c")
    dp = img(d, 1); Px = Lx - d * u; Ix = Lx + dp * u; hi = H_ * dp / d; S = (Px, ax - H_); I = (Ix, ax + hi); A = (Lx, ax - H_); cndl(cx, Px, ax, H_)
    if dp > 0: ray(cx, [S, A, I], RAYC, 1.7); ray(cx, [S, I], BLUE, 1.7, .3); cndl(cx, Ix, ax, hi, .75, -1)
    else:
        e = min(x + w - 10, Lx + .85 * u); r1 = (e, A[1] + H_ * (e - Lx) / u); r2 = (e, ax + H_ / (d * u) * (e - Lx)); ray(cx, [S, A, r1], RAYC, 1.7); ray(cx, [S, r2], BLUE, 1.7, .7); seg(cx, [A, I], RAYC, 1.2, [4, 3]); seg(cx, [S, I], BLUE, 1.2, [4, 3]); cndl(cx, Ix, ax, -hi, .4)
    T(cx, n1, x + 10, y + 17, 12, c); T(cx, n2, x + w - 10, y + 17, 10.6, INK, "r"); T(cx, n3, x + w - 10, y + h - 8, 9.8, MUTED, "r")
def draw(cx):
    y = title(cx, "ФИЗИКА", "Построяване на образ", "Два лъча от върха на предмета. Където се срещнат, там е образът.", 17) + 4; H = 44; box(cx, M, y, CW, H, INK, .03, lw=1.2); seg(cx, [(M + 12, y + 14), (M + 34, y + 14)], RAYC, 3.4); T(cx, "успореден: след лещата минава през F", M + 42, y + 18, 11, (.65, .40, .02)); seg(cx, [(M + 12, y + 32), (M + 34, y + 32)], BLUE, 3.4); T(cx, "централен: минава през средата, без да се чупи", M + 42, y + 36, 11, BLUE); y += H + 8
    case(cx, M, y, CW, 113, M + 200, 47, 3, 30, BLUE, "Далеч: над 2f", "действителен, обърнат, УМАЛЕН", "фотоапарат, око"); y += 120; case(cx, M, y, CW, 135, M + 130, 58, 1.5, 24, OK, "Между f и 2f", "действителен, обърнат, УВЕЛИЧЕН", "прожектор"); y += 142; case(cx, M, y, CW, 119, M + 190, 92, .5, 27, ACCENT, "Близо: под f", "НЕдействителен, прав, УВЕЛИЧЕН", "лупа"); y += 126
    H = 48; box(cx, M, y, CW, H, VIOLET, .05, lw=1.4); T(cx, "Действителният се хваща на екран: лъчите наистина се срещат.", M + 10, y + 19, 10.6); T(cx, "Размазан ли е? Премести екрана, докато се изясни: фокусиране.", M + 10, y + 37, 10.6); return y + H
run("7-fizika-obraz-sabiratelna-leshta", draw)
