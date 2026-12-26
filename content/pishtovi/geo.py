# Геометрия за пищовите: точки (в координати на листа), ъгли, прави ъгли, чертички, прави, дъги, пергел. Ъглите са в градуси, нагоре е плюс.
from common import *
def pol(O, a, r): return (O[0] + r * math.cos(math.radians(a)), O[1] - r * math.sin(math.radians(a)))
def dirn(A, B): return math.degrees(math.atan2(A[1] - B[1], B[0] - A[0])) % 360
def dist(A, B): return math.hypot(A[0] - B[0], A[1] - B[1])
def mid(A, B, k=.5): return (lerp(A[0], B[0], k), lerp(A[1], B[1], k))
def cross(A, B, C, D):
    d = (B[0]-A[0])*(D[1]-C[1]) - (B[1]-A[1])*(D[0]-C[0]); t = ((C[0]-A[0])*(D[1]-C[1]) - (C[1]-A[1])*(D[0]-C[0])) / d; return mid(A, B, t)
def foot(P, A, B): t = ((P[0]-A[0])*(B[0]-A[0]) + (P[1]-A[1])*(B[1]-A[1])) / dist(A, B)**2; return mid(A, B, t)
def angle(A, V, B): d = abs(dirn(V, A) - dirn(V, B)); return min(d, 360 - d)
def arcp(cx, O, r, a0, a1, col=INK, lw=1.3, dash=None): seg(cx, [pol(O, lerp(a0, a1, i / 40), r) for i in range(41)], col, lw, dash)
def ang(cx, V, A, B, r=16, col=ACCENT, s="", z=11, n=1, k=None, bg=.2, big=False):
    """ъгъл AVB (по-малкият; big = другият): запълнен сектор, n дъги, надпис s на k·r от върха"""
    a, b = dirn(V, A), dirn(V, B); d = (b - a) % 360
    if (d > 180) != big: a, d = b, 360 - d
    cx.new_path(); cx.move_to(*V); [cx.line_to(*pol(V, a + d * i / 30, r)) for i in range(31)]; cx.close_path(); cx.set_source_rgba(*col, bg); cx.fill(); [arcp(cx, V, r - 2.6 * j, a, a + d, col, 1.4) for j in range(n)]
    if s: p = pol(V, a + d / 2, r * (k or 1) + z * .85 if k is None else r * k); T(cx, s, p[0], p[1] + z * .36, z, col, "c")
def rght(cx, V, A, B, s=8, col=INK, lw=1.2): p, q = pol(V, dirn(V, A), s), pol(V, dirn(V, B), s); seg(cx, [p, (p[0] + q[0] - V[0], p[1] + q[1] - V[1]), q], col, lw)
def tick(cx, A, B, n=1, col=INK, k=.5, s=4):
    a = dirn(A, B); m = mid(A, B, k); [seg(cx, [pol(pol(m, a, (j - (n - 1) / 2) * 3), a + 90, s), pol(pol(m, a, (j - (n - 1) / 2) * 3), a - 90, s)], col, 1.5) for j in range(n)]
def ln(cx, A, B, e=14, col=INK, lw=1.6, dash=None, e0=None): a = dirn(A, B); seg(cx, [pol(A, a + 180, e if e0 is None else e0), pol(B, a, e)], col, lw, dash)
def pt(cx, P, s="", dx=0, dy=-8, z=12, col=INK, r=2.6): dot(cx, *P, r, col); s and T(cx, s, P[0] + dx, P[1] + dy + (z * .36 if dy == 0 else 0), z, col, "c")
def poly(cx, pts, col=BLUE, bg=.1, lw=1.7, out=INK):
    cx.new_path(); [cx.line_to(*p) for p in pts]; cx.close_path(); cx.set_source_rgba(*col, bg); cx.fill_preserve(); cx.set_source_rgb(*out); cx.set_line_width(lw); cx.set_line_join(1); cx.stroke()
def tri(cx, A, B, C, n="ABC", col=BLUE, bg=.1, z=12, lw=1.7):
    """триъгълник с имена на върховете, изнесени навън от центъра"""
    poly(cx, (A, B, C), col, bg, lw); g = ((A[0]+B[0]+C[0])/3, (A[1]+B[1]+C[1])/3)
    for P, s in zip((A, B, C), n): q = pol(P, dirn(g, P), 10); T(cx, s, q[0], q[1] + z * .36, z, INK, "c")
def dim(cx, A, B, s, off=12, col=VIOLET, z=11): a = dirn(A, B) + 90; m = pol(mid(A, B), a, off); T(cx, s, m[0], m[1] + z * .36, z, col, "c")
def compass(cx, O, P, h=46, col=BLUE):
    """пергел: игла в O, молив в P"""
    H = (mid(O, P)[0], min(O[1], P[1]) - h); seg(cx, [H, O], INK, 2.6); seg(cx, [H, P], col, 3.2); dot(cx, *H, 5, INK); dot(cx, *H, 3, ENERGY); seg(cx, [H, (H[0], H[1] - 9)], INK, 3); dot(cx, *P, 1.8, col)
