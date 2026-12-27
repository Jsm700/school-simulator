# Пищов: „Бай Ганьо пътува“ — комикс в четири кадъра по релсите: преобличане, гонитба, купе, Виена
from bel2 import *
BG = dict(hair=(.12, .09, .08), shirt=(.46, .24, .20), pants=(.30, .22, .18), kind="dad"); STATI = dict(hair=(.30, .20, .12), shirt=(.26, .34, .50), pants=(.24, .26, .34), kind="boy")
def bay(cx, x, y, s, expr="neutral", coat=True, legs=True, **k):
    st = dict(BG, shirt=(.30, .32, .38)) if coat else BG; person(cx, x, y, s, st, expr, legs=legs, **k); film(cx, x, y, s, lambda c: N.facial(c, 0, 0, 1, 1, BG["hair"], False)); film(cx, x, y, s, lambda c: (c.new_path(), c.move_to(-40, -186), c.line_to(-30, -232), c.line_to(30, -232), c.line_to(40, -186), c.close_path(), c.set_source_rgb(.16, .12, .10), c.fill()))
def draw(cx):
    y = title(cx, "БЕЛ, ЛИТЕРАТУРА", "„Бай Ганьо пътува“: четири случки", "Разказва Стати. Историите приличат на анекдоти.") + 3; w = (CW - 8) / 2; h = 146; y0 = y
    for i, (t, q) in enumerate((("1. Преобличането", "„вече цял европеец“"), ("2. Гонитбата", "три километра за едно килимче"), ("3. Купето", "яде чуждото, книга не чете"), ("4. Виена", "„град като град“"))):
        x = M + (i % 2) * (w + 8); yy = y + (i // 2) * (h + 8); cx.save(); cx.new_path(); rrect(cx, x, yy, w, h, 8); cx.clip(); grad(cx, x, yy, w, h, *(((.98, .92, .80), (.96, .84, .70)), ((.72, .86, .97), (.92, .95, .84)), ((.70, .52, .38), (.84, .70, .54)), ((.80, .84, .94), (.96, .94, .88)))[i]); cx.translate(x, yy)
        if i == 0: bay(cx, 52, 104, .34, "neutral", False); arrow(cx, 82, 80, 104, 80, INK, 2.4, None, 8); bay(cx, 138, 104, .34, "smile")
        if i == 1: K.loco(cx, 146, 96, 1.15); seg(cx, [(0, 99), (w, 99)], INK, 1.5); bay(cx, 44, 98, .30, "open", arms={"r": dict(hand=(82, -120)), "l": dict(hand=(-60, -90))}); [seg(cx, [(4, 62 + k * 9), (18, 62 + k * 9)], GRAY, 1.6) for k in range(3)]
        if i == 2: rect(cx, 62, 24, 62, 40, SKY, 1.5, 4); hill(cx, [(62, 54), (90, 44), (124, 56)], GRASS, 64); rect(cx, 0, 94, w, 60, (.46, .20, .18), 1.3); bay(cx, 40, 106, .33, "open", legs=False, arms={"r": dict(hand=(64, -96))}); disc(cx, 62, 74, 6, (.80, .55, .28), 1.2); person(cx, 146, 106, .33, STATI, "think", legs=False)
        if i == 3: rect(cx, 84, 40, 90, 66, (.92, .90, .84), 1.4); poly(cx, [(80, 40), (129, 20), (178, 40)], (.42, .62, .56), 1.3); [rect(cx, 92 + k * 21, 52, 11, 48, (.70, .78, .88), 1) for k in range(4)]; bay(cx, 42, 104, .34, "frown", look=(-4, 0), arms={"r": dict(hand=(20, -40)), "l": dict(hand=(-20, -40))}); [rect(cx, 32 + k * 7, 86, 4.6, 11, GOLD, .9, 1.5) for k in range(4)]
        cx.restore(); cx.new_path(); rect(cx, x + 1, yy + h - 38, w - 2, 37, WHITE, 0); T(cx, t, x + 9, yy + h - 23, 11.4, (RD, BLUE, ACCENT, VIOLET)[i]); T(cx, q, x + 9, yy + h - 9, 10); cx.new_path(); rrect(cx, x, yy, w, h, 8); cx.set_source_rgb(*INK); cx.set_line_width(1.5); cx.stroke()
    y += 2 * h + 16
    y = cards(cx, y, [("Гротеска", BLUE, ["смешно до невероятност: влакът само сменя линията, а той го гони"]), ("Мнителност", VIOLET, ["не вярва на хотелската каса, носи мускалите в пояса си"])], z=10.2) + 8
    return card(cx, M, y, CW, "Дрехата е нова, човекът е същият", RD, ["Белгийската мантия покрива „агарянския ямурлук“, но не и навиците.", ("Образ тип: събира чертите на некултурния и користен човек.", RD)], 10.4)
run("7-bel-lit-bay-ganyo-patuva", draw)
