# Точен синхрон по говорни отрязъци: SEG = {реплика: [(начало, край, думи), …]} в секунди от началото на wav-а.
# make_W(LINES, SEG) → W(T, реплика, "дума", n) — вътре в отрязъка мери по буквите; за реплика без SEG смята като film_common.make_sync.
from film_common import _plain, make_sync

def make_W(LINES, SEG):
    _, W0 = make_sync(LINES)
    def W(T, k, word, n=1):
        if k not in SEG: return W0(T, k, word, n)
        full, i, w = " ".join(_plain(s) for _, _, s in SEG[k]), -1, _plain(word)
        for _ in range(n):
            i = full.find(w, i + 1); assert i >= 0, (k, word, n)
        p = 0
        for a, b, s in SEG[k]:
            m = len(_plain(s))
            if i <= p + m: return T[k][0] + a + (b - a) * max(0, i - p) / m
            p += m + 1
    return W
