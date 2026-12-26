# Четириъгълници за пищовите: върхове A долу ляво, B долу дясно, C горе дясно, D горе ляво
from geo import *
def para4(x, y, a, b, t): A = (x, y); B = (x + a, y); D = pol(A, t, b); return A, B, (D[0] + a, D[1]), D
def names(cx, P, s="ABCD", z=12.5, d=10): O = mid(P[0], P[2]); [T(cx, n, *(lambda q: (q[0], q[1] + z * .36))(pol(p, dirn(O, p), d)), z, INK, "c") for n, p in zip(s, P)]
def quad(cx, P, c=BLUE, bg=.1, n="ABCD", lw=2): poly(cx, P, c, bg, lw); n and names(cx, P, n)
def diags(cx, P, c1=BAD, c2=VIOLET, lw=2.4): seg(cx, [P[0], P[2]], c1, lw); seg(cx, [P[1], P[3]], c2, lw); return mid(P[0], P[2])
def par(cx, A, B, n=1, k=.5, col=INK):
    """стрелкички за успоредни страни"""
    a = dirn(A, B); m = mid(A, B, k)
    for j in range(n): p = pol(m, a, 3 + j * 5); seg(cx, [pol(p, a + 145, 6), p, pol(p, a - 145, 6)], col, 1.6)
