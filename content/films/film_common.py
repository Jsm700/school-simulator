# Общи помощни функции за филмчетата (от 18.12): синхрон по думи, карти, кутии, броене, подреждане, обобщение, main()
import math, os, sys, unicodedata
from engine import *

WHITE = (1, 1, 1)

def make_sync(LINES):
    TXT = {lid: _plain(s) for lid, s, _ in LINES}
    def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
    def W(T, k, word, n=1):
        """момент, в който се казва думата (n-тото срещане) — по позицията в текста"""
        s = TXT[k]; i = -1
        for _ in range(n): i = s.find(_plain(word), i + 1)
        assert i >= 0, (k, word)
        return at(T, k, i / len(s))
    return at, W

def _plain(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()
def ap(t, t0, d=0.45): return fade(t, t0, d)
def ctext(cx, s, x, y, size, col, k): text(cx, s, x, y, size, col, k, "c")

def card(cx, x, y, w, h, col, k, fill=0.08, r=16):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, fill * k); rrect(cx, x, y, w, h, r); cx.fill()
    cx.set_source_rgba(*col, 0.65 * k); cx.set_line_width(3); rrect(cx, x, y, w, h, r); cx.stroke()

def defbox(cx, s, y, k, col=BLUE, size=27, x=100, w=1080):
    if k <= 0: return 0
    lines = wrap(cx, s, w - 40, size); h = 34 + len(lines) * (size + 10)
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); rrect(cx, x, y, w, h, 18); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(4); rrect(cx, x, y, w, h, 18); cx.stroke()
    for i, ln in enumerate(lines): text(cx, ln, x + w / 2, y + 22 + size + i * (size + 10), size, INK, k, "c")
    return h

def bubble(cx, x, y, w, h, col, k, tail="l"):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.97 * k); rrect(cx, x, y, w, h, 18); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(3); rrect(cx, x, y, w, h, 18); cx.stroke()

def countdown(cx, t, c0, c1, kr, Xc, Yc, R=36):
    if kr <= 0: return
    cx.new_path(); cx.set_source_rgba(*LINE, kr); cx.set_line_width(8); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
    if t >= c0:
        f = min(1, (t - c0) / (c1 - c0))
        cx.new_path(); cx.set_source_rgba(*VIOLET, kr); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
        text(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 12, 32, VIOLET, kr, "c")

def topics(cx, t, items, y, k_list, col=INK, size=26):
    """„Днес ще научим“: 2–3 точки в ред, всяка се появява, когато се назове"""
    n = len(items); w = 1080 / n
    for i, (s, k) in enumerate(zip(items, k_list)):
        if k <= 0: continue
        x = 100 + i * w + w / 2
        cx.new_path(); cx.set_source_rgba(*VIOLET, k); cx.arc(x - text_w(cx, s, size) / 2 - 22, y - size * 0.35, 9, 0, 2 * math.pi); cx.fill()
        ctext(cx, s, x, y, size, col, k)

def sort_scene(cx, t, T, at, W, heads, items, s1="s1", s2="s2", y0=300, timer=(1180, 640)):
    """разпредели в групи: heads = [(цвят, име)], items = [(рисунка_fn или None, надпис, дума_в_s1, група, дума_в_s2)]"""
    c0, c1 = T[s1][1], T[s2][0]
    n = len(heads); cw = 1100 / n
    for i, (col, s) in enumerate(heads):
        kk = ap(t, at(T, s1, 0.1)); card(cx, 90 + i * cw, y0, cw - 30, 680 - y0, col, kk, 0.07); ctext(cx, s, 90 + i * cw + (cw - 30) / 2, y0 + 45, 28, col, kk)
    cnt = [0] * n; m_items = len(items)
    for i, (fn, s, w1, g, w2) in enumerate(items):
        kk = ap(t, W(T, s1, w1))
        x0 = 120 + i * (1040 / max(1, m_items - 1)) if m_items > 1 else 640; yA = 190
        slot = cnt[g]; cnt[g] += 1
        cols = 2 if (680 - y0) < 330 else 1
        x1 = 90 + g * cw + (cw - 30) / 2 + ((slot % 2) - 0.5) * (cw * 0.45) * (1 if cols == 2 else 0)
        y1 = y0 + 120 + (slot // cols if cols == 2 else slot) * 95
        m = ap(t, W(T, s2, w2), 0.8)
        x, y = lerp(x0, x1, ease(m)), lerp(yA, y1, ease(m))
        if fn: fn(cx, x, y - 18, kk)
        ctext(cx, s, x, y + 38, 20, INK, kk)
    countdown(cx, t, c0, c1, ap(t, at(T, s1, 0.85)) * (1 - ap(t, c1 - 0.2, 0.4)), *timer)

def summary(cx, t, T, W, rows, lid="x1", end_word="сега"):
    """rows = [(заглавие, текст, цвят, дума)]"""
    n = len(rows); h = min(90, 420 / n)
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, lid, w)); y = 150 + i * (h + 12)
        cx.new_path(); cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 140, y, 1000, h, 16); cx.fill()
        text(cx, a, 180, y + h / 2 + 11, 30, col, kk); text(cx, b, 1100, y + h / 2 + 9, 24, INK, kk, "r")
    ctext(cx, "Сега е твой ред!", 640, 650, 60, VIOLET, ap(t, W(T, lid, end_word)))

def main(HERE, LINES, SCENES):
    if os.environ.get("FAKE"):
        tl, t0 = [], 0.8
        for lid, s, extra in LINES: d = len(s) * 0.065; tl.append((lid, t0, t0 + d)); t0 += d + 0.6 + extra
        total = t0
    else:
        tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        if sys.argv[1] == "tl":
            for x in tl: print(x[0], "%d:%02d" % (x[1] // 60, x[1] % 60))
        else: render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
