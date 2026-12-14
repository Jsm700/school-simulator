# Филмче „Past simple или present perfect?“ (7 кл., английски, Live Beat, Unit 3c, стр. 32–33)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри за преглед в /tmp/frames ;  FAKE=1 → без глас
import math, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from engine import *
from lines import LINES

HERE = os.path.dirname(os.path.abspath(__file__))
SUBJ, TITLE = "Английски език · 7. клас · Unit 3c", "Past simple или present perfect?"
WHITE = (1, 1, 1); SKIN = (0.96, 0.80, 0.66); HAIR = (0.36, 0.20, 0.10); GOLD = (0.95, 0.72, 0.12)
PS, PP = BLUE, ACCENT          # цветовете на двете времена
PSL, PPL = (0.87, 0.92, 0.99), (0.99, 0.91, 0.85)
TXT = {lid: s for lid, s, _ in LINES}

def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def ap(t, t0, d=0.45): return fade(t, t0, d)
def wt(T, lid, word, n=0):
    """момент, в който Елена казва думата (по позицията ѝ в текста на репликата)"""
    s = TXT[lid]; i = -1
    for _ in range(n + 1): i = s.index(word, i + 1)
    return at(T, lid, i / len(s))

def card(cx, x, y, w, h, k, col=WHITE, border=None, r=18):
    if k <= 0: return
    cx.set_source_rgba(0, 0, 0, 0.06 * k); rrect(cx, x + 3, y + 5, w, h, r); cx.fill()
    cx.set_source_rgba(*col, k); rrect(cx, x, y, w, h, r); cx.fill()
    if border: cx.set_source_rgba(*border, k); cx.set_line_width(3); rrect(cx, x, y, w, h, r); cx.stroke()

def chip(cx, s, x, y, k, col, size=28, fillc=None):
    """етикет с център (x, y)"""
    if k <= 0: return
    w = text_w(cx, s, size) + 34; h = size * 1.6
    cx.set_source_rgba(*(fillc or col), k * (1 if fillc else 0.14)); rrect(cx, x - w / 2, y - h / 2, w, h, h / 2); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(2.5); rrect(cx, x - w / 2, y - h / 2, w, h, h / 2); cx.stroke()
    text(cx, s, x, y + size * 0.36, size, WHITE if fillc else col, k, "c")
    return w

def sentence(cx, parts, x, y, size, t, k, align="c"):
    """parts = [(текст, цвят или None, момент за примигване или None)]"""
    if k <= 0: return
    toks = [(s, dict({"c": c or INK, "a": k}, **({"blink": b} if b is not None else {}))) for s, c, b in parts]
    eq(cx, toks, x, y, size, t, align, gap=size * 0.28)

def pause_icon(cx, x, y, s, a, col=VIOLET):
    cx.set_source_rgba(*col, a); rrect(cx, x, y, s * 0.32, s, 4); cx.fill(); rrect(cx, x + s * 0.55, y, s * 0.32, s, 4); cx.fill()

def countdown(cx, x, y, r, t, t0, dur, k):
    if k <= 0: return
    p = max(0.0, min(1.0, (t - t0) / dur))
    cx.set_source_rgba(*LINE, k); cx.set_line_width(10); cx.new_path(); cx.arc(x, y, r, 0, 2 * math.pi); cx.stroke()
    cx.set_source_rgba(*VIOLET, k); cx.new_path(); cx.arc(x, y, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - p)); cx.stroke()
    text(cx, str(max(0, int(math.ceil(dur * (1 - p))))), x, y + 16, 44, VIOLET, k, "c")

# ---------- рисунки ----------
def trophy(cx, x, y, s, k):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.set_source_rgba(*GOLD, k)
    cx.move_to(-30, -80); cx.line_to(30, -80); cx.curve_to(30, -40, 15, -25, 0, -22); cx.curve_to(-15, -25, -30, -40, -30, -80); cx.close_path(); cx.fill()
    cx.set_line_width(6); cx.new_path(); cx.arc(-30, -62, 13, math.pi / 2, 3 * math.pi / 2); cx.stroke(); cx.new_path(); cx.arc(30, -62, 13, -math.pi / 2, math.pi / 2); cx.stroke()
    cx.rectangle(-5, -24, 10, 14); cx.fill(); rrect(cx, -22, -12, 44, 12, 3); cx.fill()
    cx.set_source_rgba(1, 1, 1, 0.5 * k); cx.rectangle(-18, -74, 6, 30); cx.fill()
    cx.restore()

def singer(cx, x, y, s, k, t=0.0, cup=0.0, sing=True, col=(0.80, 0.22, 0.50)):
    """Мия: (x, y) = стъпалата; s ≈ височина/200"""
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx.set_source_rgba(*INK, k); cx.set_line_width(12); cx.move_to(-12, 0); cx.line_to(-9, -62); cx.move_to(12, 0); cx.line_to(9, -62); cx.stroke()
    cx.set_source_rgba(*col, k); cx.move_to(-40, -60); cx.line_to(40, -60); cx.line_to(26, -150); cx.line_to(-26, -150); cx.close_path(); cx.fill()
    cx.set_line_width(11)
    cx.move_to(-24, -140); cx.line_to(-30, -104); cx.line_to(-6, -150 + 10) if False else None
    # лява ръка (на зрителя) държи микрофона пред устата
    cx.move_to(-24, -142); cx.line_to(-38, -110); cx.line_to(-14, -158); cx.stroke()
    cx.set_source_rgba(*INK, k); cx.set_line_width(7); cx.move_to(-14, -158); cx.line_to(-6, -176); cx.stroke()
    cx.arc(-4, -180, 7, 0, 2 * math.pi); cx.fill()
    # дясна ръка: вдигната с купата или свободна
    cx.set_source_rgba(*col, k); cx.set_line_width(11)
    if cup > 0: cx.move_to(24, -142); cx.line_to(46, -180); cx.line_to(52, -214); cx.stroke()
    else: cx.move_to(24, -142); cx.line_to(40, -96); cx.stroke()
    # коса и глава
    cx.set_source_rgba(*HAIR, k); cx.arc(0, -182, 27, math.pi, 2 * math.pi); cx.fill(); rrect(cx, -27, -186, 54, 52, 14); cx.fill()
    cx.set_source_rgba(*SKIN, k); cx.arc(0, -176, 21, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.arc(-7, -180, 2.6, 0, 2 * math.pi); cx.fill(); cx.arc(7, -180, 2.6, 0, 2 * math.pi); cx.fill()
    m = 3 + 3 * abs(math.sin(t * 7)) if sing else 0
    if m: cx.save(); cx.translate(2, -166); cx.scale(5, m); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    else: cx.set_line_width(3); cx.new_path(); cx.arc(0, -170, 7, 0.3, math.pi - 0.3); cx.stroke()
    cx.restore()
    if cup > 0: trophy(cx, x + 52 * s, y - 206 * s, 0.75 * s, k * cup)

def kid(cx, x, y, s, k, col, hair=HAIR, girl=False, talk=0.0, t=0.0):
    if k <= 0: return
    cx.save(); cx.translate(x, y); cx.scale(s, s); cx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx.set_source_rgba(*INK, k); cx.set_line_width(12); cx.move_to(-12, 0); cx.line_to(-9, -62); cx.move_to(12, 0); cx.line_to(9, -62); cx.stroke()
    cx.set_source_rgba(*col, k); rrect(cx, -30, -150, 60, 92, 16); cx.fill()
    cx.set_line_width(11); cx.move_to(-27, -140); cx.line_to(-38, -86); cx.move_to(27, -140); cx.line_to(38, -86); cx.stroke()
    cx.set_source_rgba(*hair, k)
    if girl: cx.arc(0, -180, 26, math.pi, 2 * math.pi); cx.fill(); rrect(cx, -26, -184, 52, 44, 12); cx.fill()
    else: cx.arc(0, -180, 23, math.pi * 1.05, math.pi * 1.95); cx.fill()
    cx.set_source_rgba(*SKIN, k); cx.arc(0, -174, 21, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*INK, k); cx.arc(-7, -178, 2.6, 0, 2 * math.pi); cx.fill(); cx.arc(7, -178, 2.6, 0, 2 * math.pi); cx.fill()
    m = talk * (2 + 3 * abs(math.sin(t * 8)))
    if m > 0.5: cx.save(); cx.translate(0, -164); cx.scale(5, m); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    else: cx.set_line_width(3); cx.new_path(); cx.arc(0, -168, 7, 0.3, math.pi - 0.3); cx.stroke()
    cx.restore()

def stage(cx, k):
    cx.set_source_rgba(0.16, 0.12, 0.26, k); cx.rectangle(48, 120, 560, 560); cx.fill()
    cx.set_source_rgba(1, 0.95, 0.7, 0.16 * k); cx.move_to(300, 120); cx.line_to(190, 610); cx.line_to(470, 610); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.45, 0.28, 0.18, k); cx.rectangle(48, 600, 560, 80); cx.fill()
    cx.set_source_rgba(0.75, 0.10, 0.18, k)
    for side in (0, 1):
        x0 = 48 if side == 0 else 608
        d = 1 if side == 0 else -1
        cx.move_to(x0, 120); cx.line_to(x0 + d * 90, 120); cx.curve_to(x0 + d * 50, 300, x0 + d * 70, 450, x0 + d * 30, 600); cx.line_to(x0, 600); cx.close_path(); cx.fill()

def tline(cx, k, y=360, x0=110, x1=1170, now=1000):
    if k <= 0: return
    cx.set_source_rgba(*INK, k); cx.set_line_width(4); cx.move_to(x0, y); cx.line_to(x1, y); cx.stroke()
    cx.move_to(x1 + 4, y); cx.line_to(x1 - 16, y - 10); cx.line_to(x1 - 16, y + 10); cx.close_path(); cx.fill()
    text(cx, "минало", x0, y + 48, 24, MUTED, k)
    cx.set_source_rgba(*OK, k); cx.set_line_width(5); cx.move_to(now, y - 30); cx.line_to(now, y + 30); cx.stroke()
    text(cx, "сега", now, y + 62, 28, OK, k, "c")

# ---------- сцени ----------
def scene_intro(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    stage(cx, ap(t, 0.1))
    singer(cx, 330, 600, 1.75, ap(t, at(T, "a1", 0.05)), t, cup=ap(t, wt(T, "a1", "She has won")), sing=t < T["a1"][1])
    text(cx, "Мия", 330, 660, 30, WHITE, ap(t, at(T, "a1", 0.05)), "c")
    k1 = ap(t, wt(T, "a1", "She has won"))
    card(cx, 650, 170, 580, 150, k1, PPL)
    sentence(cx, [("She", None, None), ("has won", PP, None), ("a talent show.", None, None)], 965, 260, 30, t, k1)
    k2 = ap(t, wt(T, "a1", "She won"))
    card(cx, 650, 350, 580, 150, k2, PSL)
    sentence(cx, [("She", None, None), ("won", PS, None), ("a talent show", None, None), ("last year.", None, None)], 965, 440, 30, t, k2)
    kv = ap(t, wt(T, "a2", "верни"))
    check(cx, 668, 250, 34, kv); check(cx, 668, 430, 34, kv)
    kq = ap(t, wt(T, "a2", "Кога"))
    text(cx, "Кога кое?", 940, 600, 48, VIOLET, kq, "c")

def scene_ps(cx, t, T):
    header(cx, SUBJ, TITLE, "Past simple")
    text(cx, "Past simple", 640, 180, 56, PS, ap(t, 0.2), "c")
    text(cx, "казваме кога", 640, 235, 32, INK, ap(t, wt(T, "b1", "кога")), "c")
    tline(cx, ap(t, at(T, "b2", 0.0)))
    kp = ap(t, wt(T, "b2", "точка"))
    if kp > 0:
        r = 14 + 5 * blink(t, wt(T, "b2", "точка"), 1.2)
        cx.set_source_rgba(*PS, kp); cx.new_path(); cx.arc(430, 360, r, 0, 2 * math.pi); cx.fill()
    for i, (w, x, y) in enumerate((("last year", 430, 300), ("yesterday", 760, 300), ("in May", 250, 300))):
        kk = ap(t, wt(T, "b2", w if w != "last year" else "Last year"))
        if kk > 0 and i > 0:
            cx.set_source_rgba(*PS, kk); cx.new_path(); cx.arc(x, 360, 9, 0, 2 * math.pi); cx.fill()
        chip(cx, w, x, y, kk, PS, 26)
    k = ap(t, wt(T, "b2", "She won"))
    trophy(cx, 430, 470, 0.7, k)
    card(cx, 240, 540, 800, 100, k, PSL)
    tb = wt(T, "b2", "She won")
    sentence(cx, [("She", None, None), ("won", PS, tb), ("a talent show", None, None), ("last year.", PS, tb + 0.9)], 640, 605, 38, t, k)

def scene_pp(cx, t, T):
    header(cx, SUBJ, TITLE, "Present perfect")
    text(cx, "Present perfect", 640, 180, 56, PP, ap(t, 0.2), "c")
    tline(cx, 1.0 * ap(t, 0.2))
    kb = ap(t, wt(T, "b3", "мост"), 1.2)
    if kb > 0:  # мостът от миналото към сега
        cx.save(); cx.set_source_rgba(*PP, 1); cx.set_line_width(7); cx.new_path()
        n = 40
        for i in range(int(n * kb) + 1):
            u = i / n; X = lerp(430, 1000, u); Y = 360 - math.sin(u * math.pi) * 130
            (cx.move_to if i == 0 else cx.line_to)(X, Y)
        cx.stroke(); cx.restore()
        cx.set_source_rgba(*PP, kb); cx.new_path(); cx.arc(430, 360, 12, 0, 2 * math.pi); cx.fill()
    kq = ap(t, wt(T, "b3", "Не казваме кога"))
    text(cx, "?", 430, 330, 52, PP, kq, "c")
    text(cx, "кога? — не казваме", 430, 430, 26, MUTED, kq, "c")
    kn = ap(t, wt(T, "b3", "днес"))
    text(cx, "важно е сега", 1000, 205, 28, OK, kn, "c")
    k = ap(t, wt(T, "b4", "She has won"))
    card(cx, 160, 470, 640, 100, k, PPL)
    tb = wt(T, "b4", "She has won")
    sentence(cx, [("She", None, None), ("has won", PP, tb), ("a talent show.", None, None)], 480, 535, 38, t, k)
    singer(cx, 1000, 690, 0.75, ap(t, wt(T, "b4", "победѝтелка")), t, cup=1.0, sing=False)
    kf = ap(t, wt(T, "b4", "Has или have"))
    card(cx, 160, 595, 640, 80, kf, WHITE, PP)
    sentence(cx, [("has / have", PP, None), ("+", INK, None), ("3-та форма", PP, None), ("(won)", MUTED, None)], 480, 648, 32, t, kf)

def scene_signals(cx, t, T):
    header(cx, SUBJ, TITLE, "Думите-сигнали")
    k0 = ap(t, 0.2)
    for X, name, col, lc in ((70, "Past simple", PS, PSL), (670, "Present perfect", PP, PPL)):
        card(cx, X, 300, 540, 380, k0, lc, col); text(cx, name, X + 270, 355, 38, col, k0, "c")
    words = [("c1", "Yesterday", "yesterday", PS), ("c1", "last week", "last week", PS), ("c1", "two days ago", "two days ago", PS),
             ("c1", "in twenty ten", "in 2010", PS), ("c1", "when", "When…?", PS),
             ("c2", "ever", "ever", PP), ("c2", "never", "never", PP), ("c2", "just", "just", PP), ("c2", "already", "already", PP), ("c2", "yet", "yet", PP)]
    slots = {PS: [(205, 430), (475, 430), (205, 510), (475, 510), (340, 590)], PP: [(805, 430), (1075, 430), (805, 510), (1075, 510), (940, 590)]}
    used = {PS: 0, PP: 0}
    for lid, key, shown, col in words:
        t0 = wt(T, lid, key); kk = ap(t, t0, 0.3)
        sx, sy = slots[col][used[col]]; used[col] += 1
        fly = ease((t - t0 - 0.6) / 0.6)
        X = lerp(640, sx, fly); Y = lerp(220, sy, fly)
        chip(cx, shown, X, Y, kk, col, 28)

def scene_dialog(cx, t, T):
    header(cx, SUBJ, TITLE, "Истински разговор")
    k0 = ap(t, 0.2)
    def speaking(lid, a, b): return 1.0 if wt(T, lid, a) <= t < wt(T, lid, b) else 0.0
    kid(cx, 130, 660, 1.2, k0, (0.20, 0.55, 0.45), talk=speaking("d1", "Have", "Yes") + speaking("d3", "When", "I went"), t=t)
    kid(cx, 1150, 660, 1.2, k0, (0.55, 0.35, 0.80), girl=True, talk=speaking("d1", "Yes", "Yes") + (1.0 if wt(T, "d1", "Yes") <= t < T["d1"][1] else 0) + speaking("d3", "I went", "Подро̀бностите"), t=t)
    rows = [("d1", "Have you ever been", "Have you ever been to a concert?", "L", PP),
            ("d1", "Yes", "Yes, I have.", "R", PP),
            ("d3", "When", "When did you go?", "L", PS),
            ("d3", "I went", "I went last summer. It was great!", "R", PS)]
    for i, (lid, key, s, side, col) in enumerate(rows):
        kk = ap(t, wt(T, lid, key) - 0.1)
        if kk <= 0: continue
        y = 150 + i * 95; w = text_w(cx, s, 30) + 40
        x = 250 if side == "L" else 1030 - w
        cx.set_source_rgba(*(PPL if col == PP else PSL), kk); rrect(cx, x, y, w, 64, 22); cx.fill()
        cx.set_source_rgba(*col, kk); cx.set_line_width(3); rrect(cx, x, y, w, 64, 22); cx.stroke()
        text(cx, s, x + 20, y + 43, 30, INK, kk)
    k2 = ap(t, wt(T, "d2", "Започваме"))
    chip(cx, "опит, без време → present perfect", 640, 560, k2, PP, 26)
    k3 = ap(t, wt(T, "d3", "Подро̀бностите"))
    chip(cx, "подробности: кога, къде, как → past simple", 640, 630, k3, PS, 26)

def scene_forms(cx, t, T):
    header(cx, SUBJ, TITLE, "Неправилните глаголи")
    k0 = ap(t, 0.2)
    xs = (300, 640, 980)
    text(cx, "основна форма", xs[0], 190, 26, MUTED, k0, "c")
    text(cx, "2-ра форма", xs[1], 190, 28, PS, ap(t, wt(T, "f1", "Втората")), "c")
    text(cx, "→ past simple", xs[1], 225, 24, PS, ap(t, wt(T, "f1", "Втората")), "c")
    text(cx, "3-та форма", xs[2], 190, 28, PP, ap(t, wt(T, "f1", "третата")), "c")
    text(cx, "→ have / has + …", xs[2], 225, 24, PP, ap(t, wt(T, "f1", "третата")), "c")
    rows = (("Sing", "sang", "sung."), ("Write", "wrote", "written."), ("Win", "won,", "won."))
    for i, (a, b, c) in enumerate(rows):
        y = 320 + i * 105
        card(cx, 140, y - 62, 1000, 88, ap(t, wt(T, "f1", a)), WHITE)
        for j, (key, n) in enumerate(((a, 0), (b, 0), (c, 0))):
            kk = ap(t, wt(T, "f1", key), 0.3)
            shown = key.rstrip(",.").lower()
            col = (INK, PS, PP)[j]
            text(cx, shown, xs[j], y, 40, col, kk, "c")
            hl = blink(t, wt(T, "f1", "Втората"), 1.4) if j == 1 else (blink(t, wt(T, "f1", "третата"), 1.4) if j == 2 else 0)
            if hl > 0 and kk > 0:
                cx.set_source_rgba(*ENERGY, 0.35 * hl); rrect(cx, xs[j] - 110, y - 50, 220, 66, 12); cx.fill()

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2)
    card(cx, 140, 150, 1000, 170, k, WHITE, LINE)
    text(cx, "Някой е написал:", 180, 200, 26, MUTED, k)
    ks = ap(t, wt(T, "e2", "Грешно"), 0.6)
    eq(cx, [("I", {"a": ap(t, wt(T, "e1", "I have"))}), ("have seen", {"a": ap(t, wt(T, "e1", "I have")), "strike": ks}),
            ("them", {"a": ap(t, wt(T, "e1", "I have"))}), ("yesterday.", {"a": ap(t, wt(T, "e1", "I have")), "ring": ap(t, wt(T, "e2", "Yesterday"), 0.6)})], 640, 280, 42, t)
    text(cx, "Грешно!", 640, 400, 58, BAD, ap(t, wt(T, "e2", "Грешно")), "c")
    kc = ap(t, wt(T, "e2", "Yesterday"))
    text(cx, "yesterday = кога → past simple", 640, 455, 28, PS, kc, "c")
    k2 = ap(t, wt(T, "e2", "I saw"))
    card(cx, 270, 490, 740, 80, k2, PSL)
    sentence(cx, [("I", None, None), ("saw", PS, wt(T, "e2", "I saw") + 0.2), ("them yesterday.", None, None)], 640, 543, 36, t, k2)
    check(cx, 960, 530, 26, k2)
    k3 = ap(t, wt(T, "e2", "When did"))
    card(cx, 270, 590, 740, 80, k3, PSL)
    sentence(cx, [("When", PS, None), ("did", PS, wt(T, "e2", "When did") + 0.2), ("you see them?", None, None)], 640, 643, 36, t, k3)
    check(cx, 960, 630, 26, k3)

QS = [("1.", "I", "(never / be)", "to a festival.", "have never been", "never"),
      ("2.", "We", "(go)", "to a concert last Saturday.", "went", "last Saturday"),
      ("3.", "", "(you / ever / sing)", "on stage?", "Have you ever sung", "ever")]

def scene_think(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    keys = ("Първото", "Второто", "Третото")
    for i, (n, subj, hint, rest, ans, sig) in enumerate(QS):
        y = 200 + i * 120; kk = ap(t, at(T, "s1", 0.2 + 0.1 * i))
        card(cx, 90, y - 55, 1100, 95, kk, WHITE, LINE)
        ka = ap(t, wt(T, "s2", keys[i]) + 0.4)
        x = 120; x += text(cx, n, x, y + 10, 32, MUTED, kk) + 16
        if subj: x += text(cx, subj, x, y + 10, 32, INK, kk) + 14
        if ka > 0:
            col = PP if i != 1 else PS
            x += text(cx, ans, x, y + 10, 32, col, ka) + 14
        else:
            cx.set_source_rgba(*MUTED, kk); cx.rectangle(x, y + 14, 170, 3); cx.fill(); x += 184
            x += text(cx, hint, x, y + 10, 26, MUTED, kk, bold=False) + 14
        text(cx, rest, x, y + 10, 32, INK, kk)
        kt = ap(t, wt(T, "s2", sig if i != 0 else "Never")) if i < 2 else ap(t, wt(T, "s2", "Have you ever") + 0.8)
        if kt > 0:
            chip(cx, "present perfect" if i != 1 else "past simple", 1040, y - 2, kt, PP if i != 1 else PS, 22, fillc=PP if i != 1 else PS)
    kr = ap(t, wt(T, "s1", "Спри")) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0:
        pause_icon(cx, 380, 585, 40, kr); text(cx, "Спри филмчето и реши в тетрадката", 440, 617, 30, VIOLET, kr)
        if t >= c0 - 0.3: countdown(cx, 1080, 600, 40, t, c0, c1 - c0, kr)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    k1 = ap(t, wt(T, "x1", "Казано е кога"))
    card(cx, 90, 140, 520, 330, k1, PSL, PS)
    text(cx, "Past simple", 350, 200, 40, PS, k1, "c")
    text(cx, "казано е кога", 350, 255, 30, INK, k1, "c")
    text(cx, "yesterday · last year", 350, 310, 26, MUTED, k1, "c")
    text(cx, "When did you…?", 350, 355, 26, MUTED, k1, "c")
    text(cx, "She won it last year.", 350, 425, 28, PS, k1, "c")
    k2 = ap(t, wt(T, "x1", "Не е казано"))
    card(cx, 670, 140, 520, 330, k2, PPL, PP)
    text(cx, "Present perfect", 930, 200, 40, PP, k2, "c")
    text(cx, "не е казано кога", 930, 255, 30, INK, k2, "c")
    text(cx, "опит или резултат сега", 930, 300, 26, MUTED, ap(t, wt(T, "x1", "опитът")), "c")
    text(cx, "ever · never · just · already · yet", 930, 355, 24, MUTED, k2, "c")
    text(cx, "She has won a talent show.", 930, 425, 28, PP, k2, "c")
    text(cx, "Сега е твой ред!", 640, 590, 72, VIOLET, ap(t, wt(T, "x1", "Сега е твой")), "c")

SCENES = [(["a1", "a2"], scene_intro), (["b1", "b2"], scene_ps), (["b3", "b4"], scene_pp), (["c1", "c2"], scene_signals),
          (["d1", "d2", "d3"], scene_dialog), (["f1"], scene_forms), (["e1", "e2"], scene_err), (["s1", "s2"], scene_think), (["x1"], scene_end)]

if __name__ == "__main__":
    if os.environ.get("FAKE"):  # преглед без глас: всяка реплика ~ 0,07 s на знак
        tl, t0 = [], 0.8
        for lid, s, extra in LINES: d = len(s) * 0.07; tl.append((lid, t0, t0 + d)); t0 += d + 1.2 + extra
        total = t0
    else:
        tl, total = timeline(LINES, os.path.join(HERE, "audio")); total += 1.5
    print("дължина", round(total, 1), "s")
    if len(sys.argv) > 1:
        os.makedirs("/tmp/frames", exist_ok=True)
        render(SCENES, tl, total, None, "/tmp/frames/f.mp4", only=[float(a) for a in sys.argv[1:]])
    else:
        render(SCENES, tl, total, os.path.join(HERE, "audio", "_all.wav"), os.path.join(HERE, "film.mp4")); print("готово")
