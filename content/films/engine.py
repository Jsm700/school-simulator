# Двигател за филмчетата на Учко: cairo (1280×720, 30 fps) → ffmpeg (H.264 + AAC).
# Сцената е функция draw(cx, t, T): t = секунди от началото на сцената, T = {id на реплика: (начало, край)} спрямо сцената.
import math, os, subprocess, wave, struct
import cairocffi as cairo

W, H, FPS = 1280, 720, 30
PAPER = (0.965, 0.949, 0.918); INK = (0.09, 0.137, 0.231); MUTED = (0.42, 0.45, 0.52)
BLUE = (0.145, 0.388, 0.788); ACCENT = (0.91, 0.455, 0.231); OK = (0.118, 0.541, 0.353); BAD = (0.784, 0.216, 0.176)
VIOLET = (0.486, 0.227, 0.929); ENERGY = (0.96, 0.72, 0.0); LINE = (0.902, 0.875, 0.82)
NUNITO = "NunitoU"; DEJAVU = "DejaVu Sans"
_NU = None

def _nunito_chars():
    global _NU
    if _NU is None:
        try:
            from fontTools.ttLib import TTFont
            _NU = set(TTFont(os.path.expanduser("~/.fonts/NunitoU-ExtraBold.ttf")).getBestCmap().keys())
        except Exception:
            _NU = set()
    return _NU

def font(cx, size, s="", bold=True):
    fam = NUNITO if all(ord(c) in _nunito_chars() or c == " " for c in s) else DEJAVU
    cx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cx.set_font_size(size)

def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def fade(t, t0, d=0.45): return ease((t - t0) / d)
def lerp(a, b, k): return a + (b - a) * k
def mix(c1, c2, k): return tuple(lerp(a, b, k) for a, b in zip(c1, c2))

def text_w(cx, s, size, bold=True):
    font(cx, size, s, bold); return cx.text_extents(s)[4]

def text(cx, s, x, y, size, color=INK, alpha=1.0, align="l", bold=True):
    """y е базовата линия. align: l | c | r"""
    if alpha <= 0.001: return 0
    font(cx, size, s, bold); w = cx.text_extents(s)[4]
    if align == "c": x -= w / 2
    elif align == "r": x -= w
    cx.set_source_rgba(*color, alpha); cx.move_to(x, y); cx.show_text(s)
    return w

def wrap(cx, s, maxw, size, bold=True):
    out, cur = [], ""
    for wd in s.split(" "):
        t = (cur + " " + wd).strip()
        if text_w(cx, t, size, bold) > maxw and cur: out.append(cur); cur = wd
        else: cur = t
    if cur: out.append(cur)
    return out

def rrect(cx, x, y, w, h, r):
    cx.new_path(); cx.arc(x + w - r, y + r, r, -math.pi / 2, 0); cx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cx.close_path()

def blink(t, t0, dur=1.4):
    """0..1 пулсиране (3 примигвания) в интервала [t0, t0+dur]"""
    if t < t0 or t > t0 + dur: return 0.0
    return 0.5 - 0.5 * math.cos((t - t0) / dur * 6 * math.pi)

# ---------- дроб ----------
def frac_w(cx, s, size):
    n, d = s[1:].split("|"); return max(text_w(cx, n, size * 0.7), text_w(cx, d, size * 0.7)) + 10

def frac(cx, s, x, y, size, color=INK, alpha=1.0):
    """s = "§числител|знаменател"; x = лявата граница, y = базовата линия на реда"""
    n, d = s[1:].split("|"); w = frac_w(cx, s, size); fs = size * 0.7
    text(cx, n, x + w / 2, y - size * 0.48, fs, color, alpha, "c")
    cx.set_source_rgba(*color, alpha); cx.rectangle(x, y - size * 0.36, w, max(2.5, size * 0.06)); cx.fill()
    text(cx, d, x + w / 2, y + size * 0.36, fs, color, alpha, "c")
    return w

# ---------- уравнение от токени ----------
# tok = (текст, {"c": цвят, "a": алфа, "blink": t0, "strike": k 0..1, "ring": k 0..1, "box": k})
def eq(cx, toks, x, y, size, t=0.0, align="c", gap=None):
    gap = size * 0.22 if gap is None else gap
    ws = [frac_w(cx, s, size) if s.startswith("§") else text_w(cx, s, size) for s, _ in toks]
    total = sum(ws) + gap * (len(toks) - 1)
    x0 = x - total / 2 if align == "c" else x
    pos = []; xx = x0
    for (s, o), w in zip(toks, ws):
        a = o.get("a", 1.0); col = o.get("c", INK)
        b = blink(t, o["blink"]) if "blink" in o else 0.0
        if b > 0:
            cx.save(); cx.set_source_rgba(*ENERGY, 0.55 * b); rrect(cx, xx - 6, y - size * 0.82, w + 12, size * 1.05, 10); cx.fill(); cx.restore()
            col = mix(col, ACCENT, b)
        if s.startswith("§"): frac(cx, s, xx, y, size, col, a)
        else: text(cx, s, xx, y, size, col, a)
        if o.get("strike", 0) > 0:
            k = o["strike"]; cx.set_source_rgba(*BAD, a); cx.set_line_width(size * 0.07)
            cx.move_to(xx - 4, y - size * 0.3); cx.line_to(xx - 4 + (w + 8) * k, y - size * 0.3 - 6 * k); cx.stroke()
        if o.get("ring", 0) > 0:
            k = o["ring"]; cx.save(); cx.set_source_rgba(*BAD, a); cx.set_line_width(4)
            cx.translate(xx + w / 2, y - size * 0.33); cx.scale((w + 26) / 2, size * 0.72); cx.new_path()
            cx.arc(0, 0, 1, -math.pi / 2, -math.pi / 2 + 2 * math.pi * k); cx.restore(); cx.stroke()
        pos.append((xx, w)); xx += w + gap
    return x0, total, pos

def box(cx, x, y, w, h, k, color=OK):
    if k <= 0: return
    cx.set_source_rgba(*color, k); cx.set_line_width(4); rrect(cx, x, y, w, h, 14); cx.stroke()

def balloon(cx, s, x, y, k, size=30, color=VIOLET, tail=None):
    """Балонче със сметка; (x, y) = горен ляв ъгъл; tail = (tx, ty) върх на опашката"""
    if k <= 0: return
    w = text_w(cx, s, size) + 36; h = size * 1.7
    cx.save(); cx.translate(x + w / 2, y + h / 2); sc = 0.85 + 0.15 * k; cx.scale(sc, sc); cx.translate(-(x + w / 2), -(y + h / 2))
    if tail:
        cx.set_source_rgba(*color, k); cx.move_to(x + w * 0.35, y + h / 2); cx.line_to(tail[0], tail[1]); cx.line_to(x + w * 0.6, y + h / 2); cx.close_path(); cx.fill()
    cx.set_source_rgba(*color, k); rrect(cx, x, y, w, h, 16); cx.fill()
    text(cx, s, x + 18, y + h * 0.68, size, (1, 1, 1), k)
    cx.restore()
    return w

def check(cx, x, y, s, k, color=OK):
    if k <= 0: return
    cx.save(); cx.set_source_rgba(*color, 1); cx.set_line_width(s * 0.16); cx.set_line_cap(cairo.LINE_CAP_ROUND); cx.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = [(x, y), (x + s * 0.35, y + s * 0.35), (x + s, y - s * 0.45)]
    seg1 = min(1, k * 2); cx.move_to(*pts[0]); cx.line_to(lerp(pts[0][0], pts[1][0], seg1), lerp(pts[0][1], pts[1][1], seg1))
    if k > 0.5: seg2 = (k - 0.5) * 2; cx.line_to(lerp(pts[1][0], pts[2][0], seg2), lerp(pts[1][1], pts[2][1], seg2))
    cx.stroke(); cx.restore()

def arrow(cx, x1, y1, x2, y2, k, color=ACCENT, lw=4):
    if k <= 0: return
    x2 = lerp(x1, x2, k); y2 = lerp(y1, y2, k)
    cx.set_source_rgba(*color, 1); cx.set_line_width(lw); cx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx.move_to(x1, y1); cx.line_to(x2, y2); cx.stroke()
    a = math.atan2(y2 - y1, x2 - x1)
    cx.move_to(x2, y2); cx.line_to(x2 - 16 * math.cos(a - 0.45), y2 - 16 * math.sin(a - 0.45)); cx.line_to(x2 - 16 * math.cos(a + 0.45), y2 - 16 * math.sin(a + 0.45)); cx.close_path(); cx.fill()

def header(cx, subject, title, scene_title):
    cx.set_source_rgb(*PAPER); cx.paint()
    text(cx, subject.upper(), 48, 52, 17, ACCENT)
    text(cx, title, 48, 84, 26, INK)
    if scene_title: text(cx, scene_title, W - 48, 84, 22, MUTED, align="r")
    cx.set_source_rgb(*LINE); cx.rectangle(48, 104, W - 96, 2); cx.fill()

# ---------- аудио и сглобяване ----------
def wav_len(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()

def timeline(lines, audio_dir, gap=1.2, lead=0.8):
    """Връща [(id, начало, край)], обща дължина и пише общия WAV"""
    out, t, pcm = [], lead, bytearray(b"\x00\x00" * int(24000 * lead))
    for lid, _, extra in lines:
        p = os.path.join(audio_dir, lid + ".wav"); d = wav_len(p)
        with wave.open(p) as w: pcm += w.readframes(w.getnframes())
        out.append((lid, t, t + d)); t += d
        pause = gap + extra; pcm += b"\x00\x00" * int(24000 * pause); t += pause
        n = int(round(t * 24000)) * 2  # подравняване на байтовете с времето
        if len(pcm) < n: pcm += b"\x00" * (n - len(pcm))
        elif len(pcm) > n: del pcm[n:]
    with wave.open(os.path.join(audio_dir, "_all.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(bytes(pcm))
    return out, t

def render(scenes, tl, total, audio_wav, out_mp4, only=None):
    """scenes = [(списък id на реплики, draw)]; сцената започва малко преди първата си реплика.
    only = [секунди] → вместо видео пише PNG кадри за преглед."""
    starts = {lid: (a, b) for lid, a, b in tl}
    spans = []
    for i, (ids, fn) in enumerate(scenes):
        s0 = 0.0 if i == 0 else starts[ids[0]][0] - 0.6
        spans.append([s0, None, ids, fn])
    for i in range(len(spans)): spans[i][1] = spans[i + 1][0] if i + 1 < len(spans) else total
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cx = cairo.Context(surf)
    def frame(tt):
        for s0, s1, ids, fn in spans:
            if s0 <= tt < s1 or (s1 == total and tt >= s0):
                T = {k: (starts[k][0] - s0, starts[k][1] - s0) for k in ids}
                cx.save(); fn(cx, tt - s0, T); cx.restore()
                fi = min(1, (tt - s0) / 0.35) if s0 > 0 else 1  # плавно влизане
                if fi < 1: cx.set_source_rgba(*PAPER, 1 - fi); cx.paint()
                return
    if only:
        for tt in only:
            frame(tt); surf.write_to_png(out_mp4.replace(".mp4", "_%06.2f.png" % tt))
        return
    n = int(math.ceil(total * FPS))
    ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", audio_wav, "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p",
                           "-af", "apad", "-c:a", "aac", "-b:a", "96k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out_mp4], stdin=subprocess.PIPE)
    for i in range(n):
        frame(i / FPS); surf.flush(); ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
