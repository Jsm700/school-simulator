# Филмче „Изграждане на Княжество България“ (история 7 кл., Булвест/Клет, урок 14, стр. 78–81)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
import math, os, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from lines import LINES

SUBJ, TITLE = "История и цивилизации · 7. клас", "Изграждане на Княжество България"
WHITE = (1, 1, 1); GOLD = (0.85, 0.65, 0.15); RED = (0.80, 0.22, 0.20); GREEN = (0.20, 0.55, 0.30)
C_CON = (0.25, 0.40, 0.75)   # консерватори
C_LIB = (0.88, 0.45, 0.12)   # либерали
C_LEG, C_EXE, C_JUD = (0.30, 0.50, 0.85), (0.45, 0.45, 0.50), (0.85, 0.50, 0.30)

def _plain(s): return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()
TXT = {lid: _plain(s) for lid, s, _ in LINES}
def at(T, k, f=0.0): a, b = T[k]; return a + (b - a) * f
def W(T, k, word, n=1):
    s = TXT[k]; i = -1
    for _ in range(n): i = s.find(_plain(word), i + 1)
    assert i >= 0, (k, word)
    return at(T, k, i / len(s))
def ap(t, t0, d=0.45): return fade(t, t0, d)

def card(cx, x, y, w, h, col, k, fill=0.10, r=16):
    if k <= 0: return
    cx.set_source_rgba(*col, fill * k); rrect(cx, x, y, w, h, r); cx.fill()
    cx.set_source_rgba(*col, 0.65 * k); cx.set_line_width(3); rrect(cx, x, y, w, h, r); cx.stroke()

def ctext(cx, s, x, y, size, col, k): text(cx, s, x, y, size, col, k, "c")

# ---------- рисунки ----------
def person(cx, x, y, s, k, col=(0.35, 0.45, 0.60), hat=None):
    if k <= 0: return
    cx.new_path()
    cx.set_source_rgba(0.95, 0.80, 0.65, k); cx.arc(x, y - 0.3 * s, 0.15 * s, 0, 2 * math.pi); cx.fill()
    cx.set_source_rgba(*col, k); cx.move_to(x - 0.25 * s, y + 0.45 * s); cx.curve_to(x - 0.25 * s, y - 0.12 * s, x + 0.25 * s, y - 0.12 * s, x + 0.25 * s, y + 0.45 * s); cx.close_path(); cx.fill()
    if hat == "cap":   # войнишка фуражка
        cx.set_source_rgba(0.25, 0.32, 0.25, k); rrect(cx, x - 0.15 * s, y - 0.5 * s, 0.3 * s, 0.1 * s, 0.03 * s); cx.fill()
        cx.rectangle(x - 0.18 * s, y - 0.42 * s, 0.36 * s, 0.04 * s); cx.fill()
    if hat == "crown": crown(cx, x, y - 0.5 * s, 0.32 * s, k)

def crown(cx, x, y, s, k):
    cx.new_path(); cx.set_source_rgba(*GOLD, k)
    cx.move_to(x - 0.5 * s, y + 0.3 * s); cx.line_to(x - 0.5 * s, y - 0.2 * s); cx.line_to(x - 0.25 * s, y + 0.05 * s); cx.line_to(x, y - 0.35 * s)
    cx.line_to(x + 0.25 * s, y + 0.05 * s); cx.line_to(x + 0.5 * s, y - 0.2 * s); cx.line_to(x + 0.5 * s, y + 0.3 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(*RED, k); cx.arc(x, y + 0.12 * s, 0.07 * s, 0, 2 * math.pi); cx.fill()

def book(cx, x, y, s, k, title="КОНСТИТУЦИЯ"):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.55, 0.12, 0.12, k); rrect(cx, x - 0.38 * s, y - 0.5 * s, 0.76 * s, s, 0.04 * s); cx.fill()
    cx.set_source_rgba(*GOLD, k); cx.set_line_width(0.02 * s); rrect(cx, x - 0.32 * s, y - 0.44 * s, 0.64 * s, 0.88 * s, 0.03 * s); cx.stroke()
    crown(cx, x, y - 0.12 * s, 0.25 * s, k)
    text(cx, title, x, y + 0.18 * s, max(10, 0.085 * s), GOLD, k, "c"); text(cx, "1879", x, y + 0.33 * s, max(10, 0.09 * s), GOLD, k, "c")

def building(cx, x, y, s, k, col=(0.92, 0.88, 0.80)):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.rectangle(x - 0.5 * s, y - 0.2 * s, s, 0.6 * s); cx.fill()
    cx.set_source_rgba(0.60, 0.30, 0.25, k); cx.move_to(x - 0.58 * s, y - 0.2 * s); cx.line_to(x, y - 0.5 * s); cx.line_to(x + 0.58 * s, y - 0.2 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.45, 0.60, 0.75, k)
    for i in range(4):
        cx.rectangle(x - 0.4 * s + i * 0.22 * s, y - 0.08 * s, 0.13 * s, 0.17 * s); cx.fill(); cx.rectangle(x - 0.4 * s + i * 0.22 * s, y + 0.17 * s, 0.13 * s, 0.17 * s); cx.fill()

def books(cx, x, y, s, k):
    if k <= 0: return
    for i, c in enumerate(((0.75, 0.25, 0.20), (0.25, 0.45, 0.70), (0.30, 0.60, 0.35), (0.85, 0.65, 0.20))):
        cx.new_path(); cx.set_source_rgba(*c, k); cx.rectangle(x - 0.4 * s + i * 0.2 * s, y - 0.4 * s + (i % 2) * 0.08 * s, 0.17 * s, 0.8 * s - (i % 2) * 0.08 * s); cx.fill()

def bank(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.55, 0.55, 0.60, k); cx.move_to(x - 0.5 * s, y - 0.2 * s); cx.line_to(x, y - 0.5 * s); cx.line_to(x + 0.5 * s, y - 0.2 * s); cx.close_path(); cx.fill()
    cx.rectangle(x - 0.45 * s, y + 0.32 * s, 0.9 * s, 0.12 * s); cx.fill()
    for dx in (-0.33, -0.11, 0.11, 0.33): cx.rectangle(x + dx * s - 0.05 * s, y - 0.15 * s, 0.1 * s, 0.45 * s); cx.fill()

def chain(cx, x0, y, x1, k, col=(0.55, 0.55, 0.58), r=14):
    if k <= 0: return
    n = int((x1 - x0) / (1.6 * r)); cx.set_line_width(4)
    for i in range(n):
        cx.new_path(); cx.save(); cx.translate(x0 + i * 1.6 * r + r, y); cx.scale(1, 0.55 if i % 2 == 0 else 0.25)
        cx.arc(0, 0, r, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*col, k); cx.stroke()

def bubble(cx, x, y, w, h, col, k, tail="l"):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.97 * k); rrect(cx, x, y, w, h, 18); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(3); rrect(cx, x, y, w, h, 18); cx.stroke()
    tx = x + 60 if tail == "l" else x + w - 60
    cx.new_path(); cx.move_to(tx - 15, y + h - 2); cx.line_to(tx + (-25 if tail == "l" else 25), y + h + 30); cx.line_to(tx + 15, y + h - 2); cx.close_path()
    cx.set_source_rgba(1, 1, 1, k); cx.fill_preserve(); cx.set_source_rgba(*col, k); cx.stroke()
    cx.set_source_rgba(1, 1, 1, k); cx.rectangle(tx - 13, y + h - 6, 26, 6); cx.fill()

def datebox(cx, x, y, d, m, yr, k, col=RED):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); rrect(cx, x, y, 150, 150, 14); cx.fill()
    cx.set_source_rgba(*col, k); rrect(cx, x, y, 150, 44, 14); cx.fill(); cx.rectangle(x, y + 30, 150, 14); cx.fill()
    ctext(cx, m, x + 75, y + 31, 22, WHITE, k); ctext(cx, d, x + 75, y + 105, 54, INK, k); ctext(cx, yr, x + 75, y + 138, 20, MUTED, k)
    cx.set_source_rgba(*LINE, k); cx.set_line_width(2); rrect(cx, x, y, 150, 150, 14); cx.stroke()

def cross(cx, x, y, r, k, col=BAD):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, k); cx.set_line_width(6); cx.set_line_cap(1)
    cx.move_to(x - r, y - r); cx.line_to(x + r, y + r); cx.move_to(x + r, y - r); cx.line_to(x - r, y + r); cx.stroke()

def year_banner(cx, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*RED, k); rrect(cx, 540, 130, 200, 60, 14); cx.fill(); ctext(cx, s, 640, 172, 36, WHITE, k)

# ---------- сцени ----------
def scene_start(cx, t, T):
    header(cx, SUBJ, TITLE, "Временно руско управление")
    year_banner(cx, "1878", ap(t, W(T, "a1", "хиляда")))
    k1 = 1 - ap(t, T["a2"][0] - 0.3, 0.5)
    if k1 > 0:
        ctext(cx, "Свободна държава, но…", 640, 250, 34, INK, ap(t, W(T, "a1", "свободна")) * k1)
        for i, (w, s) in enumerate((("закони", "закони"), ("войска", "войска"), ("управление", "управление"))):
            kk = ap(t, W(T, "a1", w)) * k1; x = 290 + i * 350
            card(cx, x - 140, 310, 280, 200, MUTED, kk, 0.05); ctext(cx, s, x, 470, 30, INK, kk); cross(cx, x, 380, 40, ap(t, W(T, "a1", w) + 0.3) * k1)
        ctext(cx, "Как се строи държава от нулата?", 640, 600, 32, VIOLET, ap(t, W(T, "a1", "как")) * k1)
        return
    # a2–a4
    k2 = ap(t, T["a2"][0])
    ctext(cx, "Временно руско управление", 640, 250, 34, BLUE, ap(t, W(T, "a2", "временното")))
    # 9 месеца като лента
    kb = ap(t, W(T, "a2", "девет"))
    if kb > 0:
        for i in range(9):
            ki = ap(t, W(T, "a2", "девет") + 0.12 * i, 0.3)
            cx.new_path(); cx.set_source_rgba(*BLUE, ki); rrect(cx, 250 + i * 88, 275, 78, 34, 8); cx.fill()
            ctext(cx, str(i + 1), 289 + i * 88, 300, 20, WHITE, ki)
        ctext(cx, "9 месеца", 640, 345, 24, MUTED, kb)
    items = [("soldier", "войници", "30 000 войници"), ("school", "военно", "военно училище"), ("books", "библиотека", "Народна библиотека"), ("bank", "банка", "Народна банка")]
    for i, (nm, w, s) in enumerate(items):
        kk = ap(t, W(T, "a3", w)); x = 220 + i * 280
        card(cx, x - 120, 380, 240, 210, BLUE, kk, 0.06)
        if nm == "soldier":
            for j in range(3): person(cx, x - 60 + j * 60, 470, 70, kk, (0.30, 0.40, 0.30), "cap")
        elif nm == "school": building(cx, x, 470, 120, kk)
        elif nm == "books": books(cx, x, 470, 110, kk)
        else: bank(cx, x, 470, 110, kk)
        ctext(cx, s, x, 565, 22, INK, kk)
    ka = ap(t, W(T, "a4", "васал"))
    if ka > 0:
        chain(cx, 330, 650, 950, ka); ctext(cx, "васал на Османската империя", 640, 630, 24, MUTED, ka)
        kh = ap(t, W(T, "a4", "хартия"))
        cx.new_path(); cx.set_source_rgba(1, 0.98, 0.9, kh); rrect(cx, 520, 655, 240, 50, 8); cx.fill(); ctext(cx, "само на хартия", 640, 690, 24, OK, kh)

def scene_assembly(cx, t, T):
    header(cx, SUBJ, TITLE, "Учредителното събрание")
    if t < T["b2"][0] - 0.2:
        book(cx, 330, 410, 260, ap(t, W(T, "b1", "конституцията")))
        ctext(cx, "основният закон на държавата", 330, 600, 24, INK, ap(t, W(T, "b1", "основният")))
        datebox(cx, 640, 250, "10", "февруари", "1879 г.", ap(t, W(T, "b1", "десети")))
        building(cx, 990, 330, 220, ap(t, W(T, "b1", "търново")))
        ctext(cx, "Търново", 990, 450, 30, INK, ap(t, W(T, "b1", "търново")))
        ctext(cx, "Учредително събрание", 860, 520, 28, BLUE, ap(t, W(T, "b1", "учредителното")))
        return
    # зала с две групи
    kl = ap(t, W(T, "b2", "либерали")); kc = ap(t, W(T, "b2", "консерватори"))
    ksplit = ap(t, W(T, "b2", "разделят"))
    kwin = ap(t, W(T, "b4", "мнозинство"))
    for i in range(24):
        r, c = divmod(i, 8)
        x0 = 140 + c * 58 + r * 10; y0 = 560 + r * 55
        lib = (i % 8) >= 3     # 5 от 8 — либерали (мнозинство)
        col = mix((0.6, 0.6, 0.62), C_LIB if lib else C_CON, ksplit)
        xx = x0 + (90 if lib else 0) * ksplit
        person(cx, xx, y0, 52, ap(t, T["b2"][0]), col)
    ctext(cx, "консерватори", 220, 530, 24, C_CON, kc); ctext(cx, "либерали", 560, 530, 24, C_LIB, kl)
    if kwin > 0:
        ctext(cx, "мнозинство!", 560, 495, 28, C_LIB, kwin)
    ctext(cx, "първите политически партии", 380, 170, 28, INK, ap(t, W(T, "b2", "политически")))
    # балончета
    kb3 = ap(t, T["b3"][0])
    bubble(cx, 770, 175, 450, 220, C_CON, kb3)
    if kb3 > 0:
        text(cx, "Консерваторите:", 795, 215, 24, C_CON, kb3)
        for j, (w, s) in enumerate((("готов", "народът не е готов"), ("безвластие", "много права → безвластие"), ("силен", "нужен е силен княз"))):
            kk = ap(t, W(T, "b3", w)); text(cx, "• " + s, 800, 260 + j * 42, 23, INK, kk)
    kb4 = ap(t, T["b4"][0])
    bubble(cx, 770, 440, 450, 220, C_LIB, kb4)
    if kb4 > 0:
        text(cx, "Либералите:", 795, 480, 24, C_LIB, kb4)
        for j, (w, s) in enumerate((("опит", "народът има политически опит"), ("парламентът", "силен парламент"), ("правата", "широки права"))):
            kk = ap(t, W(T, "b4", w)); text(cx, "• " + s, 800, 525 + j * 42, 23, INK, kk)
        check(cx, 1185, 470, 22, kwin)

def powerbox(cx, x, y, w, h, col, title, sub, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*col, 0.15 * k); rrect(cx, x, y, w, h, 14); cx.fill()
    cx.set_source_rgba(*col, k); cx.set_line_width(3); rrect(cx, x, y, w, h, 14); cx.stroke()
    ctext(cx, title, x + w / 2, y + 40, 25, col, k)
    for j, s in enumerate(sub): ctext(cx, s, x + w / 2, y + 78 + j * 30, 21, INK, k)

def scene_constitution(cx, t, T):
    header(cx, SUBJ, TITLE, "Търновската конституция")
    if t < T["c2"][0] - 0.2:
        datebox(cx, 250, 260, "16", "април", "1879 г.", ap(t, W(T, "c1", "шестнайсети")))
        book(cx, 640, 380, 300, ap(t, W(T, "c1", "търновската")))
        ctext(cx, "Търновската конституция", 640, 580, 30, RED, ap(t, W(T, "c1", "търновската")))
        kmo = ap(t, W(T, "c1", "конституционна"))
        crown(cx, 1000, 330, 120, kmo); ctext(cx, "конституционна", 1000, 440, 26, INK, kmo); ctext(cx, "монархия", 1000, 475, 26, INK, kmo)
        return
    if t < T["c4"][0] - 0.2:
        k1 = ap(t, W(T, "c2", "законодателната")); k2 = ap(t, W(T, "c2", "изпълнителната")); k3 = ap(t, W(T, "c2", "съдебната"))
        ctext(cx, "Властта е разделена на три части", 640, 165, 30, INK, ap(t, W(T, "c2", "разделена")))
        powerbox(cx, 110, 330, 330, 200, C_LEG, "законодателна", ["Народно събрание", "приема законите", "и данъците"], k1)
        powerbox(cx, 475, 330, 330, 200, C_EXE, "изпълнителна", ["Министерски съвет", "(правителство)"], k2)
        powerbox(cx, 840, 330, 330, 200, C_JUD, "съдебна", ["съдилищата"], k3)
        kk = ap(t, W(T, "c3", "князът"))
        if kk > 0:
            cx.new_path(); cx.set_source_rgba(*GOLD, 0.18 * kk); rrect(cx, 440, 200, 400, 100, 14); cx.fill()
            cx.set_source_rgba(*GOLD, kk); cx.set_line_width(3); rrect(cx, 440, 200, 400, 100, 14); cx.stroke()
            crown(cx, 490, 245, 50, kk); text(cx, "княз", 530, 248, 30, INK, kk)
            for j, (w, s) in enumerate((("утвърждава", "утвърждава законите"), ("външната", "външна политика"), ("главнокомандващ", "главнокомандващ"))):
                text(cx, s, 620, 228 + j * 27, 19, INK, ap(t, W(T, "c3", w)))
        kv = ap(t, W(T, "c3", "депутатите"))
        if kv > 0:
            cx.new_path(); cx.set_source_rgba(*GREEN, 0.15 * kv); rrect(cx, 110, 590, 1060, 90, 14); cx.fill()
            cx.set_source_rgba(*GREEN, kv); cx.set_line_width(3); rrect(cx, 110, 590, 1060, 90, 14); cx.stroke()
            for j in range(6): person(cx, 160 + j * 55, 640, 50, kv, GREEN)
            text(cx, "избиратели: мъжете над 21 години", 500, 625, 25, GREEN, ap(t, W(T, "c3", "мъжете")))
            text(cx, "пряко и тайно", 500, 660, 23, INK, ap(t, W(T, "c3", "пряко")))
            arrow(cx, 275, 588, 275, 535, kv, GREEN, 5)
        return
    if t < T["c5"][0] - 0.2:
        ctext(cx, "Широки граждански права", 640, 170, 32, OK, ap(t, W(T, "c4", "широки")))
        rights = [("робството", "забранено робство"), ("безплатно", "безплатно начално образование"), ("задължително", "задължително образование"),
                  ("печата", "свобода на печата"), ("словото", "свобода на словото"), ("сдружаване", "право на сдружаване")]
        for j, (w, s) in enumerate(rights):
            kk = ap(t, W(T, "c4", w)); x = 170 + (j % 2) * 500; y = 260 + (j // 2) * 120
            card(cx, x, y, 450, 90, OK, kk, 0.07); check(cx, x + 45, y + 45, 22, kk); text(cx, s, x + 85, y + 55, 25, INK, kk)
        return
    # c5: София — схема
    k = ap(t, T["c5"][0])
    cx.new_path(); cx.set_source_rgba(0.93, 0.88, 0.75, k); cx.save(); cx.translate(640, 420); cx.scale(420, 230); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.fill()
    for s, x, y in (("Мизия", 640, 290), ("Тракия", 800, 500), ("Македония", 450, 520)): ctext(cx, s, x, y, 26, MUTED, k)
    ctext(cx, "земите, в които живеят българи (схема)", 640, 690, 22, MUTED, k)
    ks = ap(t, W(T, "c5", "софия"))
    if ks > 0:
        cx.new_path(); cx.set_source_rgba(*RED, ks); cx.arc(600, 410, 14 + 6 * (1 - ks), 0, 2 * math.pi); cx.fill()
        text(cx, "София — столица", 625, 420, 30, RED, ks)
    ctext(cx, "в средата", 640, 200, 30, INK, ap(t, W(T, "c5", "средата")))

def scene_prince(cx, t, T):
    header(cx, SUBJ, TITLE, "Изборът на княз")
    datebox(cx, 130, 230, "17", "април", "1879 г.", ap(t, W(T, "d1", "седемнайсети")))
    ctext(cx, "Първо Велико народно събрание", 205, 430, 22, INK, ap(t, W(T, "d1", "велико")))
    kp = ap(t, W(T, "d1", "александър"))
    person(cx, 640, 420, 260, kp, (0.20, 0.25, 0.45), "crown")
    ctext(cx, "княз Александър I Батенберг", 640, 600, 32, INK, kp)
    ks = ap(t, W(T, "d1", "подкрепата"))
    card(cx, 900, 260, 300, 200, BLUE, ks, 0.06)
    ctext(cx, "подкрепа от", 1050, 305, 24, MUTED, ks); ctext(cx, "Русия", 1050, 360, 30, BLUE, ap(t, W(T, "d1", "русия")))
    ctext(cx, "и Великите сили", 1050, 410, 26, BLUE, ap(t, W(T, "d1", "сили")))

def party(cx, x, title, col, names, ks, k):
    card(cx, x, 210, 400, 380, col, k, 0.06)
    ctext(cx, title, x + 200, 255, 30, col, k)
    for j, (s, kk) in enumerate(zip(names, ks)):
        person(cx, x + 50, 310 + j * 56, 44, kk, col); text(cx, s, x + 85, 320 + j * 56, 24, INK, kk)

def scene_politics(cx, t, T):
    header(cx, SUBJ, TITLE, "Политическият живот до 1885 г.")
    LIBN = [("Драган Цанков", "цанков"), ("Петко Каравелов", "каравелов"), ("Петко Славейков", "славейков"), ("Стефан Стамболов", "стамболов"), ("Захари Стоянов", "стоянов")]
    CONN = [("Константин Стоилов", "стоилов"), ("Григор Начович", "начович")]
    if t < T["e3"][0] - 0.2:
        kl = ap(t, W(T, "e1", "либералната")); kc = ap(t, W(T, "e2", "консерваторите"))
        party(cx, 120, "либерали", C_LIB, [s for s, _ in LIBN], [ap(t, W(T, "e1", w)) for _, w in LIBN], kl)
        party(cx, 760, "консерватори", C_CON, [s for s, _ in CONN], [ap(t, W(T, "e2", w)) for _, w in CONN], kc)
        ctext(cx, "искат широки свободи", 320, 640, 24, C_LIB, ap(t, W(T, "e1", "искат")))
        kpr = ap(t, W(T, "e2", "предпочита"))
        crown(cx, 1080, 480, 60, kpr); text(cx, "князът ги предпочита", 800, 490, 22, INK, kpr)
        ctext(cx, "губят изборите", 960, 640, 26, BAD, ap(t, W(T, "e2", "губят")))
        return
    # линия на времето 1879 → 1881 → 1883
    kt = ap(t, T["e3"][0])
    cx.new_path(); cx.set_source_rgba(*LINE, kt); cx.set_line_width(6); cx.move_to(120, 330); cx.line_to(1160, 330); cx.stroke()
    pts = [(220, "1879", "конституция", None, None), (640, "1881", "режим на", "пълномощията", W(T, "e3", "хиляда")), (1060, "1883", "конституцията", "е възстановена", W(T, "e4", "хиляда"))]
    for i, (x, yr, a, b, t0) in enumerate(pts):
        kk = kt if t0 is None else ap(t, t0)
        cx.new_path(); cx.set_source_rgba(*(RED if i == 1 else OK), kk); cx.arc(x, 330, 14, 0, 2 * math.pi); cx.fill()
        ctext(cx, yr, x, 300, 30, INK, kk); ctext(cx, a, x, 380, 24, RED if i == 1 else OK, kk)
        if b: ctext(cx, b, x, 410, 24, RED if i == 1 else OK, kk)
    # книгата: зачертана → възстановена
    kb = ap(t, W(T, "e3", "отменя")); kr = ap(t, W(T, "e4", "възстановена"))
    if t < T["e5"][0] - 0.2:
        book(cx, 640, 560, 180, kt)
        if kb > 0 and kr < 1: cross(cx, 640, 560, 80 * kb, kb * (1 - kr))
        check(cx, 760, 520, 30, kr)
        ctext(cx, "князът отменя конституцията", 330, 560, 24, BAD, kb * (1 - kr))
        ctext(cx, "либералите се съпротивляват", 970, 560, 24, C_LIB, ap(t, W(T, "e4", "съпротивляват")))
        return
    # e5: разцепване
    kc = 1 - ap(t, W(T, "e5", "разпадат"), 0.8)
    card(cx, 120, 470, 300, 200, C_CON, kc, 0.06); ctext(cx, "консерваторите", 270, 520, 26, C_CON, kc); ctext(cx, "консерваторите се разпадат", 270, 600, 24, MUTED, ap(t, W(T, "e5", "разпадат")))
    ks = ap(t, W(T, "e5", "разцепват"))
    card(cx, 790, 470, 300, 200, C_LIB, 1 - ks, 0.06); ctext(cx, "либералите", 940, 575, 28, C_LIB, 1 - ks)
    for x, nm in ((650, "каравелов"), (960, "цанков")):
        kk = ap(t, W(T, "e5", nm))
        card(cx, x, 470, 270, 200, C_LIB, ks, 0.06)
        person(cx, x + 135, 555, 80, kk, C_LIB); ctext(cx, nm.capitalize(), x + 135, 645, 26, INK, kk)
    ctext(cx, "либералите се разцепват", 940, 450, 24, C_LIB, ks)

def scene_err(cx, t, T):
    header(cx, SUBJ, TITLE, "Внимание, грешка!")
    k = ap(t, 0.2)
    cx.new_path(); cx.set_source_rgba(1, 1, 0.97, k); rrect(cx, 90, 170, 1100, 200, 18); cx.fill()
    cx.set_source_rgba(*LINE, k); cx.set_line_width(3); rrect(cx, 90, 170, 1100, 200, 18); cx.stroke()
    text(cx, "Някой е написал:", 130, 220, 26, MUTED, k)
    eq(cx, [("Конституцията е написана от Русия", {"strike": ap(t, at(T, "i2", 0.02))})], 640, 280, 34, t)
    eq(cx, [("и дава цялата власт на княза.", {"strike": ap(t, at(T, "i2", 0.05))})], 640, 335, 34, t)
    k2 = ap(t, T["i2"][0])
    if k2 > 0:
        ctext(cx, "Грешно!", 640, 440, 64, BAD, k2)
        ctext(cx, "Приета е от българските депутати в Търново.", 640, 520, 30, OK, ap(t, W(T, "i2", "приета")))
        ctext(cx, "Следва идеите на либералите.", 640, 570, 30, OK, ap(t, W(T, "i2", "идеите")))
        ctext(cx, "Властта е разделена, законите приема Народното събрание.", 640, 620, 28, OK, ap(t, W(T, "i2", "разделена")))

ORDER = [("Изборът на княз", "изборът", 3, "17.IV.1879"), ("Търновската конституция", "търновската", 2, "16.IV.1879"), ("Временното руско управление", "временното", 0, "1878–1879"),
         ("Режимът на пълномощията", "режимът", 4, "1881"), ("Учредителното събрание", "учредителното", 1, "10.II.1879")]
ANS = {0: ("s2", "временното"), 1: ("s2", "учредителното"), 2: ("s2", "конституцията"), 3: ("s2", "изборът"), 4: ("s2", "режимът")}
def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и подреди по време")
    c0, c1 = T["s1"][1], T["s2"][0]
    for j in range(5):
        kk = ap(t, at(T, "s1", 0.1))
        cx.new_path(); cx.set_source_rgba(*LINE, 0.5 * kk); rrect(cx, 700, 170 + j * 104, 480, 84, 14); cx.fill()
        cx.set_source_rgba(*VIOLET, kk); cx.arc(745, 212 + j * 104, 24, 0, 2 * math.pi); cx.fill(); ctext(cx, str(j + 1), 745, 222 + j * 104, 26, WHITE, kk)
    for i, (s, w, slot, dt) in enumerate(ORDER):
        kk = ap(t, W(T, "s1", w))
        lid, aw = ANS[slot]; m = ap(t, W(T, lid, aw), 0.8)
        x = lerp(90, 785, ease(m)); y = lerp(170 + i * 104, 170 + slot * 104, ease(m))
        cx.new_path(); cx.set_source_rgba(1, 1, 1, kk); rrect(cx, x, y + 6, 380, 72, 12); cx.fill()
        cx.set_source_rgba(*BLUE, kk); cx.set_line_width(2.5); rrect(cx, x, y + 6, 380, 72, 12); cx.stroke()
        text(cx, s, x + 18, y + 40, 23, INK, kk); text(cx, dt, x + 18, y + 68, 18, MUTED, m)
    kr = ap(t, at(T, "s1", 0.85)) * (1 - ap(t, c1 - 0.2, 0.4))
    if kr > 0 and t >= c0 - 0.5:
        Xc, Yc, R = 640, 690, 26
        cx.new_path(); cx.set_source_rgba(*LINE, kr); cx.set_line_width(7); cx.arc(Xc, Yc, R, 0, 2 * math.pi); cx.stroke()
        if t >= c0:
            f = min(1, (t - c0) / (c1 - c0))
            cx.new_path(); cx.set_source_rgba(*VIOLET, kr); cx.arc(Xc, Yc, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (1 - f)); cx.stroke()
            ctext(cx, str(max(1, math.ceil(c1 - t))), Xc, Yc + 9, 24, VIOLET, kr)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    rows = [("Търновската конституция", "1879 г.", RED, "търновската"), ("Конституционна монархия", "княз + парламент", GOLD, "конституционна"),
            ("Три власти", "законодателна, изпълнителна, съдебна", BLUE, "власти"), ("Широки права", "за гражданите", OK, "права")]
    for i, (a, b, col, w) in enumerate(rows):
        kk = ap(t, W(T, "x1", w))
        cx.new_path(); cx.set_source_rgba(*col, 0.12 * kk); rrect(cx, 160, 150 + i * 90, 960, 74, 16); cx.fill()
        text(cx, a, 200, 197 + i * 90, 30, col, kk); text(cx, b, 1080, 197 + i * 90, 24, INK, kk, "r")
    ctext(cx, "Сега е твой ред!", 640, 640, 64, VIOLET, ap(t, W(T, "x1", "сега")))

SCENES = [(["a1", "a2", "a3", "a4"], scene_start), (["b1", "b2", "b3", "b4"], scene_assembly), (["c1", "c2", "c3", "c4", "c5"], scene_constitution),
          (["d1"], scene_prince), (["e1", "e2", "e3", "e4", "e5"], scene_politics), (["i1", "i2"], scene_err), (["s1", "s2"], scene_you), (["x1"], scene_end)]

if __name__ == "__main__":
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
