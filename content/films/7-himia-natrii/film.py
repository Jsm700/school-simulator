# Филмче „Натрий“ (химия 7 кл., Булвест)
# python3 film.py → film.mp4 ;  python3 film.py 12 40 → кадри в /tmp/frames ; python3 film.py tl ; FAKE=1 — преглед без глас
# Формулите се показват само на екрана (гласът ги назовава с думи).
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, HERE)
from engine import *
from film_common import *
from lines import LINES
from myth import scene_myth, scene_reveal

SUBJ, TITLE = "Химия и опазване на околната среда · 7. клас", "Натрий"
at, W = make_sync(LINES)
NA = (0.80, 0.82, 0.86); NAD = (0.55, 0.57, 0.62); WATER = (0.70, 0.85, 0.97); YEL = (0.99, 0.82, 0.15); H2C = (0.30, 0.55, 0.90)

def na_chunk(cx, x, y, s, k, dark=0.0, cut=0.0):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*mix(NA, NAD, dark), k)
    cx.move_to(x - 0.5 * s, y + 0.25 * s); cx.line_to(x - 0.4 * s, y - 0.25 * s); cx.line_to(x + 0.45 * s, y - 0.3 * s); cx.line_to(x + 0.5 * s, y + 0.2 * s); cx.close_path(); cx.fill()
    if cut > 0:
        cx.new_path(); cx.set_source_rgba(*mix((0.97, 0.98, 1.0), NAD, dark), k)
        cx.move_to(x + 0.05 * s, y - 0.28 * s); cx.line_to(x + 0.12 * s, y + 0.23 * s); cx.line_to(x + 0.5 * s, y + 0.2 * s); cx.line_to(x + 0.45 * s, y - 0.3 * s); cx.close_path(); cx.fill()
        if dark < 0.5:
            for i in range(3):
                cx.new_path(); cx.set_source_rgba(1, 1, 1, k * (1 - dark) * 0.9); cx.move_to(x + (0.18 + 0.08 * i) * s, y - 0.2 * s); cx.line_to(x + (0.22 + 0.08 * i) * s, y + 0.1 * s); cx.set_line_width(3); cx.stroke()

def knife(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.85, 0.87, 0.90, k); cx.move_to(x, y); cx.line_to(x + 0.6 * s, y - 0.08 * s); cx.line_to(x + 0.6 * s, y + 0.06 * s); cx.close_path(); cx.fill()
    cx.set_source_rgba(0.35, 0.25, 0.18, k); rrect(cx, x + 0.6 * s, y - 0.07 * s, 0.35 * s, 0.13 * s, 4); cx.fill()

def salt(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(1, 1, 1, k); rrect(cx, x - 0.25 * s, y - 0.3 * s, 0.5 * s, 0.7 * s, 10); cx.fill_preserve()
    cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(2); cx.stroke()
    cx.set_source_rgba(0.75, 0.77, 0.80, k); rrect(cx, x - 0.22 * s, y - 0.45 * s, 0.44 * s, 0.17 * s, 6); cx.fill()
    for dx in (-0.1, 0, 0.1): cx.new_path(); cx.set_source_rgba(*INK, k); cx.arc(x + dx * s, y - 0.37 * s, 0.02 * s, 0, 2 * math.pi); cx.fill()
    ctext(cx, "NaCl", x, y + 0.1 * s, max(14, 0.16 * s), INK, k)

def basin(cx, x, y, w, h, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(*WATER, 0.8 * k); rrect(cx, x - w / 2, y, w, h, 14); cx.fill()
    cx.set_source_rgba(*INK, 0.4 * k); cx.set_line_width(3); rrect(cx, x - w / 2, y - 20, w, h + 20, 14); cx.stroke()

def flame(cx, x, y, s, k, col=YEL):
    if k <= 0: return
    for c, sc in ((col, 1.0), (mix(col, WHITE, 0.6), 0.55)):
        cx.new_path(); cx.set_source_rgba(*c, k); cx.move_to(x, y - 0.55 * s * sc)
        cx.curve_to(x + 0.45 * s * sc, y - 0.1 * s * sc, x + 0.35 * s * sc, y + 0.4 * s * sc, x, y + 0.4 * s * sc)
        cx.curve_to(x - 0.35 * s * sc, y + 0.4 * s * sc, x - 0.45 * s * sc, y - 0.1 * s * sc, x, y - 0.55 * s * sc); cx.fill()

def jar(cx, x, y, s, k):
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.95, 0.85, 0.55, 0.55 * k); rrect(cx, x - 0.35 * s, y - 0.2 * s, 0.7 * s, 0.65 * s, 12); cx.fill()
    cx.set_source_rgba(*INK, 0.5 * k); cx.set_line_width(3); rrect(cx, x - 0.38 * s, y - 0.45 * s, 0.76 * s, 0.92 * s, 14); cx.stroke()
    cx.set_source_rgba(0.40, 0.30, 0.20, k); rrect(cx, x - 0.3 * s, y - 0.58 * s, 0.6 * s, 0.14 * s, 5); cx.fill()
    na_chunk(cx, x - 0.1 * s, y + 0.33 * s, 0.25 * s, k); na_chunk(cx, x + 0.13 * s, y + 0.35 * s, 0.22 * s, k)
    ctext(cx, "петрол", x, y - 0.05 * s, max(14, 0.12 * s), (0.55, 0.40, 0.15), k)

def atom(cx, x, y, r, k, lose=0.0):
    """Na: ядро + 3 слоя (2, 8, 1); последният електрон отлита при lose → 1"""
    if k <= 0: return
    cx.new_path(); cx.set_source_rgba(0.85, 0.30, 0.25, k); cx.arc(x, y, 0.18 * r, 0, 2 * math.pi); cx.fill()
    ctext(cx, "Na", x, y + 8, max(16, 0.13 * r), WHITE, k)
    for i, (rr, n) in enumerate(((0.38, 2), (0.65, 8), (0.92, 1))):
        cx.new_path(); cx.set_source_rgba(*LINE, k); cx.set_line_width(2); cx.arc(x, y, rr * r, 0, 2 * math.pi); cx.stroke()
        for j in range(n):
            a = j * 2 * math.pi / n + i * 0.3
            ex, ey = x + rr * r * math.cos(a), y + rr * r * math.sin(a)
            if i == 2: ex, ey = lerp(ex, x + 1.0 * r, lose), lerp(ey, y - 1.05 * r, lose)
            cx.new_path(); cx.set_source_rgba(*BLUE, k); cx.arc(ex, ey, 9, 0, 2 * math.pi); cx.fill()
    if lose > 0.9: ctext(cx, "e⁻", x + 1.0 * r + 26, y - 1.05 * r + 8, 24, BLUE, k)

def eqline(cx, s, y, k, size=34, x=640, col=INK):
    if k <= 0: return
    ctext(cx, s, x, y, size, col, k)

# ---------- сцени ----------
def scene_overture(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    ks = ap(t, W(T, "a0", "солта")); salt(cx, 640, 300, 200, ks)
    kg = ap(t, W(T, "a0", "хлор")); km = ap(t, W(T, "a0", "натрий"))
    if kg > 0: arrow(cx, 720, 300, 900, 300, kg, INK, 4)
    if km > 0: arrow(cx, 560, 300, 380, 300, km, INK, 4)
    if kg > 0:
        cx.new_path(); cx.set_source_rgba(0.75, 0.85, 0.35, 0.6 * kg); cx.arc(1000, 300, 60, 0, 2 * math.pi); cx.fill(); ctext(cx, "хлор (Cl)", 1000, 400, 30, INK, kg); ctext(cx, "отровен газ", 1000, 440, 24, INK, kg)
    na_chunk(cx, 300, 300, 120, km); ctext(cx, "натрий (Na)", 300, 400, 30, INK, km); ctext(cx, "метал", 300, 440, 24, INK, km)
    knife(cx, 220, 230, 160, ap(t, W(T, "a0", "нож")))
    kb = ap(t, W(T, "a0", "избухва")); basin(cx, 300, 530, 220, 70, kb)
    if kb > 0: flame(cx, 300, 500, 70 * kb, kb)
    ctext(cx, "Na — натрий", 640, 640, 50, VIOLET, ap(t, W(T, "a0", "запознаем")))

def scene_nature(cx, t, T):
    header(cx, SUBJ, TITLE, "В природата")
    ctext(cx, "само в съединения", 640, 180, 34, INK, ap(t, W(T, "b1", "съединения")))
    k1 = ap(t, W(T, "b1", "хлорид")); k2 = ap(t, W(T, "b1", "нитрат"))
    card(cx, 140, 240, 460, 360, BLUE, k1); salt(cx, 370, 380, 160, k1); ctext(cx, "натриев хлорид", 370, 500, 28, INK, k1); ctext(cx, "NaCl — готварска сол", 370, 545, 26, BLUE, ap(t, W(T, "b1", "готварската")))
    card(cx, 680, 240, 460, 360, ACCENT, k2)
    if k2 > 0:
        for i in range(7): cx.new_path(); cx.set_source_rgba(0.96, 0.96, 0.92, k2); cx.arc(860 + (i % 4) * 40, 360 + (i // 4) * 40, 18, 0, 2 * math.pi); cx.fill()
    ctext(cx, "натриев нитрат", 910, 500, 28, INK, k2); ctext(cx, "NaNO₃ — чилийска селитра", 910, 545, 26, ACCENT, ap(t, W(T, "b1", "чилийска")))

def scene_phys(cx, t, T):
    header(cx, SUBJ, TITLE, "Физични свойства")
    if t < T["c2"][0] - 0.2:
        props = [("сребристобял", "сребристобял"), ("метален блясък", "блясък"), ("по-лек от водата", "по-лек"), ("твърдо вещество (не течност, не газ)", "твърдите"), ("много мек — реже се с нож", "реже"),
                 ("ниска температура на топене", "топи"), ("провежда топлина и ток", "провежда")]
        k = ap(t, T["c1"][0]); na_chunk(cx, 300, 360, 260, k, 0, ap(t, W(T, "c1", "реже")))
        knife(cx, 200, 260, 220, ap(t, W(T, "c1", "реже")))
        for i, (s, w) in enumerate(props):
            kk = ap(t, W(T, "c1", w)); check(cx, 620, 205 + i * 64, 16, kk); text(cx, s, 650, 215 + i * 64, 27, INK, kk)
        ctext(cx, "→ метал", 300, 600, 40, BLUE, ap(t, W(T, "c1", "затова")))
        return
    lose = ap(t, W(T, "c2", "отдава"), 1.2)
    atom(cx, 420, 400, 200, ap(t, T["c2"][0]), lose)
    ctext(cx, "отдава 1 електрон", 420, 650, 28, BLUE, ap(t, W(T, "c2", "отдава")))
    kp = ap(t, W(T, "c2", "положителен"))
    ctext(cx, "Na → Na⁺ + e⁻", 900, 330, 42, INK, kp); ctext(cx, "положителен йон", 900, 380, 26, BAD, kp)
    kv = ap(t, W(T, "c2", "валентност"))
    if kv > 0:
        cx.new_path(); cx.set_source_rgba(*VIOLET, 0.12 * kv); rrect(cx, 720, 450, 360, 110, 16); cx.fill()
        ctext(cx, "валентност I", 900, 520, 44, VIOLET, kv)

REACT = [("d2", "студено", "4Na + O₂ → 2Na₂O", "динатриев оксид"), ("d2", "горене", "2Na + O₂ → Na₂O₂", "натриев пероксид"),
         ("d2", "хлора", "2Na + Cl₂ → 2NaCl", "натриев хлорид"), ("d2", "сярата", "2Na + S → Na₂S", "динатриев сулфид")]
def scene_chem(cx, t, T):
    header(cx, SUBJ, TITLE, "Химични свойства")
    if t < T["d2"][0] - 0.2:
        dark = ap(t, W(T, "d1", "потъмнява"), 2.0)
        na_chunk(cx, 400, 380, 340, ap(t, T["d1"][0]), dark, ap(t, W(T, "d1", "разрежеш")))
        ctext(cx, "блести като сребро", 400, 560, 28, INK, ap(t, W(T, "d1", "блести")) * (1 - dark))
        ctext(cx, "след минута потъмнява", 400, 600, 28, MUTED, dark)
        ctext(cx, "химически много активен", 900, 300, 30, BAD, ap(t, W(T, "d1", "активен")))
        ctext(cx, "+ кислород от въздуха", 900, 400, 30, BLUE, ap(t, W(T, "d1", "кислорода")))
        return
    if t < T["d3"][0] - 0.2:
        for i, (lid, w, f, name) in enumerate(REACT):
            kk = ap(t, W(T, lid, w)); y = 200 + i * 110
            card(cx, 120, y - 50, 1040, 90, BLUE, kk, 0.05)
            text(cx, f, 160, y + 8, 34, INK, kk); text(cx, name, 1130, y + 8, 26, BLUE, kk, "r")
        text(cx, "на студено", 640, 180, 18, MUTED, ap(t, W(T, "d2", "студено")))
        text(cx, "при горене", 640, 290, 18, MUTED, ap(t, W(T, "d2", "горене")))
        return
    if t < T["e1"][0] - 0.2:
        kb = ap(t, T["d3"][0]); basin(cx, 400, 380, 500, 180, kb)
        run = ap(t, W(T, "d3", "тича"), 0.4)
        bx = 250 + ((t - W(T, "d3", "тича")) * 120 % 300) * run if run > 0 else 300
        if kb > 0:
            cx.new_path(); cx.set_source_rgba(*NA, kb); cx.arc(bx, 372, 22, 0, 2 * math.pi); cx.fill()
            if run > 0:
                for j in range(4): cx.new_path(); cx.set_source_rgba(1, 1, 1, 0.8 * run); cx.arc(bx - 30 - j * 22, 368 + (j % 2) * 6, 6, 0, 2 * math.pi); cx.fill()
        kf = ap(t, W(T, "d3", "запали")); flame(cx, bx, 320, 90, kf)
        props = [("не потъва", "не потъва"), ("стопява се на топче", "топче"), ("тича със съскане", "съскане")]
        for i, (s, w) in enumerate(props):
            kk = ap(t, W(T, "d3", w)); check(cx, 720, 225 + i * 55, 14, kk); text(cx, s, 750, 235 + i * 55, 26, INK, kk)
        eqline(cx, "2Na + 2H₂O → 2NaOH + H₂↑", 450, ap(t, W(T, "d3", "получават")), 36, 955)
        ctext(cx, "натриев хидроксид + водород", 955, 500, 24, BLUE, ap(t, W(T, "d3", "хидроксид")))
        ctext(cx, "жълт пламък", 955, 560, 28, (0.85, 0.65, 0.05), kf)
        eqline(cx, "2Na + 2HCl → 2NaCl + H₂↑", 640, ap(t, T["d4"][0]), 36, 640)
        return
    # e1: заместване
    k = ap(t, T["e1"][0])
    for i, (left, mid, right) in enumerate((("2Na + 2", "H", "₂O → 2NaOH + H₂"), ("2Na + 2", "H", "Cl → 2NaCl + H₂"))):
        y = 250 + i * 120; kk = ap(t, W(T, "e1", "двете"))
        ctext(cx, left + mid + right, 640, y, 40, INK, kk)
    kz = ap(t, W(T, "e1", "заема"))
    if kz > 0:
        for i, (left, mid, right) in enumerate((("2Na + 2", "H", "₂O → 2NaOH + H₂"), ("2Na + 2", "H", "Cl → 2NaCl + H₂"))):
            y = 250 + i * 120; full = left + mid + right; x0 = 640 - text_w(cx, full, 40) / 2
            hx = x0 + text_w(cx, full, 40) - (text_w(cx, mid + right, 40) + text_w(cx, right, 40)) / 2   # отдясно: редът е с „→“ (DejaVu), а left сам би се мерил с Nunito
            cx.save(); cx.translate(hx, y - 14); cx.scale(19, 27); cx.new_path(); cx.arc(0, 0, 1, 0, 2 * math.pi); cx.restore(); cx.set_source_rgba(*BAD, kz); cx.set_line_width(3.5); cx.stroke()
        ctext(cx, "Na заема мястото на H", 640, 470, 32, BAD, kz)
    defbox(cx, "Химично заместване — атомите на един елемент заемат мястото на атомите на друг елемент в съединението.", 530, ap(t, W(T, "e1", "заместване")), VIOLET, 24)

def scene_keep(cx, t, T):
    header(cx, SUBJ, TITLE, "Как се пази")
    k0 = ap(t, W(T, "f1", "петрол"))
    jar(cx, 330, 400, 300, k0)
    ctext(cx, "под петрол", 330, 620, 30, INK, k0)
    items = [("въздух: кислород + влага", "въздуха", INK), ("→ натрият реагира и с двете", "реагира", BAD),
             ("петролът не реагира с натрия", "петролът", INK), ("и не пропуска въздуха", "пропуска", INK),
             ("натрият е по-тежък от петрола", "по-тежък", INK), ("→ на дъното, целият покрит", "дъното", BLUE)]
    for i, (txt, w, col) in enumerate(items):
        kk = ap(t, W(T, "f1", w)); text(cx, txt, 620, 200 + i * 70 + (20 if i >= 2 else 0) + (20 if i >= 4 else 0), 28, col, kk)

def scene_flame(cx, t, T):
    header(cx, SUBJ, TITLE, "Как се пази")
    kh = ap(t, W(T, "f2", "ръце"))
    if kh > 0:
        cx.new_path(); cx.set_source_rgba(0.95, 0.80, 0.65, kh)
        rrect(cx, 260, 220, 160, 200, 60); cx.fill()
        cx.new_path(); cx.set_source_rgba(*BAD, kh); cx.set_line_width(8); cx.move_to(240, 200); cx.line_to(440, 440); cx.move_to(440, 200); cx.line_to(240, 440); cx.stroke()
        ctext(cx, "не се пипа с ръце", 340, 500, 30, BAD, kh)
        ctext(cx, "кожата е влажна", 340, 545, 24, MUTED, ap(t, W(T, "f2", "кожата")))
    kf = ap(t, W(T, "f2", "жълтият")); flame(cx, 900, 330, 200, kf)
    ctext(cx, "жълт пламък = натрий", 900, 520, 30, (0.75, 0.55, 0.05), kf)

def scene_you(cx, t, T):
    header(cx, SUBJ, TITLE, "Спри и реши")
    c0, c1 = T["s1"][1], T["s2"][0]
    ctext(cx, "Na + вода → ? + ?", 640, 250, 50, INK, ap(t, W(T, "s1", "какви")))
    ctext(cx, "Коя реакция е това?", 640, 340, 34, VIOLET, ap(t, W(T, "s1", "коя")))
    ka = ap(t, W(T, "s2", "получават"))
    ctext(cx, "2Na + 2H₂O → 2NaOH + H₂↑", 640, 450, 42, OK, ka)
    ctext(cx, "натриев хидроксид и водород", 640, 500, 28, OK, ap(t, W(T, "s2", "хидроксид")))
    ctext(cx, "химично заместване", 640, 580, 36, VIOLET, ap(t, W(T, "s2", "заместване")))
    countdown(cx, t, c0, c1, ap(t, at(T, "s1", 0.85)) * (1 - ap(t, c1 - 0.2, 0.4)), 1150, 620)

def scene_end(cx, t, T):
    header(cx, SUBJ, TITLE, "")
    summary(cx, t, T, W, [("Натрий", "мек, лек, много активен метал", BLUE, "натрият е"), ("Валентност", "I", VIOLET, "валентност"),
                          ("Реагира с", "O₂, Cl₂, S, H₂O, киселини", BAD, "реагира"), ("Пази се", "под петрол", ACCENT, "пази")])

SCENES = [(["a0"], scene_overture), (["m1"], scene_myth), (["b1"], scene_nature), (["c1", "c2"], scene_phys), (["d1", "d2", "d3", "d4", "e1"], scene_chem),
          (["f1"], scene_keep), (["f2"], scene_flame), (["s1", "s2"], scene_you), (["m2"], scene_reveal), (["x1"], scene_end)]

if __name__ == "__main__": main(HERE, LINES, SCENES)
