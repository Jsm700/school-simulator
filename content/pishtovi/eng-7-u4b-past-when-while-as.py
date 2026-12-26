# Пищов: past continuous + past simple — дългата лента и светкавицата, която я прекъсва; up-глаголите в картинки
from common import *
films("7-bel-uslovno"); import art; PC, PS = BLUE, (.80, .22, .18)
def flash(cx, x, y, s=1, c=PS): cx.new_path(); [cx.line_to(x + a * s, y + b * s) for a, b in ((4, -22), (-11, 4), (-1, 4), (-6, 24), (12, -6), (2, -6))]; cx.close_path(); cx.set_line_join(1); fill(cx, ENERGY, 1, INK, 1.5)
def ic(cx, n, x, y):
    if n == "give up": seg(cx, [(x, y + 14), (x, y - 14)], (.5, .35, .2), 2.4); cx.new_path(); [cx.line_to(x + a, y + b) for a, b in ((1, -14), (22, -10), (20, -3), (22, 3), (1, 0))]; cx.close_path(); fill(cx, WHITE, 1, INK, 1.3)
    if n == "pick up": cx.new_path(); cx.rectangle(x - 9, y + 3, 18, 12); fill(cx, (.90, .72, .42), 1, INK, 1.3); arrow(cx, x, y, x, y - 16, OK, 2.6, None, 8)
    if n == "take up": seg(cx, [(x - 14, y + 13), (x + 6, y - 9)], (.6, .4, .2), 2.6); cx.new_path(); cx.save(); cx.translate(x + 9, y - 9); cx.scale(1, 1.2); cx.arc(0, 0, 8, 0, TAU); cx.restore(); fill(cx, WHITE, 1, INK, 1.4); dot(cx, x - 6, y - 10, 3.4, (.75, .85, .2))
    if n == "turn up": cx.new_path(); cx.rectangle(x - 11, y - 15, 22, 30); fill(cx, (.62, .42, .26), 1, INK, 1.4); cx.new_path(); cx.rectangle(x - 7, y - 11, 14, 26); fill(cx, (1, .93, .7), 1, INK, 1); dot(cx, x, y - 2, 4, INK); cx.new_path(); cx.arc(x, y + 13, 7, math.pi, TAU); cx.close_path(); fill(cx, INK)
    if n == "cheer up": dot(cx, x, y, 14, INK); dot(cx, x, y, 12.7, (1, .86, .35)); [dot(cx, x + d, y - 4, 1.8) for d in (-5, 5)]; cx.new_path(); cx.arc(x, y + 1, 7, .2, math.pi - .2); cx.set_source_rgb(*INK); cx.set_line_width(1.8); cx.stroke()
    if n == "stand up": dot(cx, x, y - 11, 4.6, INK); seg(cx, [(x, y - 6), (x, y + 4)], INK, 4); seg(cx, [(x - 5, y + 15), (x, y + 4), (x + 5, y + 15)], INK, 2.6); arrow(cx, x + 14, y + 10, x + 14, y - 12, OK, 2.2, None, 7)
def draw(cx):
    y = title(cx, "АНГЛИЙСКИ", "Past continuous и Past simple", "Нещо е траело, а нещо кратко го е прекъснало.") + 2; H = 190; box(cx, M, y, CW, H, INK, .02); by = y + 94; x0, x1 = M + 20, M + CW - 20; fx = M + 236
    cx.save(); cx.rectangle(M + 2, y + 2, CW - 4, 80); cx.clip(); film(cx, M + 62, y + 90, .32, lambda c: art.person(c, 0, 0, 1, 1, art.LADY, "smile", legs=False)); cx.new_path(); cx.rectangle(M + 16, y + 66, 110, 16); fill(cx, (.92, .40, .38), 1, INK, 1.2); cx.new_path(); cx.save(); cx.translate(M + 98, y + 65); cx.scale(1, .3); cx.arc(0, 0, 18, 0, TAU); cx.restore(); fill(cx, WHITE, 1, INK, 1.2); cx.restore()
    cx.new_path(); rrect(cx, x0, by, x1 - x0, 24, 12); fill(cx, mix(PC, WHITE, .6), 1, INK, 1.4); cx.save(); cx.new_path(); rrect(cx, x0, by, x1 - x0, 24, 12); cx.clip(); cx.set_source_rgba(1, 1, 1, .45); cx.set_line_width(3); cx.new_path(); cx.move_to(x0, by + 12); [cx.curve_to(x0 + k * 24 + 8, by + 2, x0 + k * 24 + 16, by + 22, x0 + (k + 1) * 24, by + 12) for k in range(15)]; cx.stroke(); cx.restore(); T(cx, "I was having dinner", x0 + 14, by + 16.5, 13, INK)
    flash(cx, fx, by + 2, 1.35); T(cx, "I spilt some sauce!", fx + 22, by - 20, 12, PS); dot(cx, fx + 6, by + 45, 5, PS); dot(cx, fx + 14, by + 49, 3, PS); T(cx, "дълго: was / were + -ing", x0, by + 42, 10.6, PC); T(cx, "кратко: past simple", fx + 22, by - 36, 10.6, PS)
    T(cx, "While", M + 20, by + 76, 15, ACCENT); T(cx, "I was having dinner,", M + 68, by + 76, 13.6, PC); T(cx, "I spilt some sauce.", M + 210, by + 76, 14, PS); y += H + 8
    w = (CW - 16) / 3; h = 126
    for i, (n, c, t, a, b) in enumerate((("while / as", PC, "пред дългото", "As I was rubbing", "the stain, I knocked"), ("when", PS, "пред краткото", "I was sleeping", "when he called."), ("when + when", ACCENT, "две кратки поред", "When I got home,", "I realised it was dirty."))):
        x = M + i * (w + 8); box(cx, x, y, w, h, c, .06, lw=1.5); T(cx, n if i < 2 else "when", x + w / 2, y + 21, 14.5, c, "c"); T(cx, t, x + w / 2, y + 36, 9.8, MUTED, "c"); yy = y + 58; seg(cx, [(x + 12, yy), (x + w - 12, yy)], (.75, .78, .84), 1.4)
        if i < 2: cx.new_path(); rrect(cx, x + 14, yy - 6, w - 28, 12, 6); fill(cx, mix(PC, WHITE, .55 if i == 0 else .75), 1, INK, 1); flash(cx, x + w * .62, yy, .62 if i == 0 else .8)
        else: flash(cx, x + w * .34, yy, .7); flash(cx, x + w * .66, yy, .7); T(cx, "1", x + w * .34 - 13, yy - 6, 10, INK, "c"); T(cx, "2", x + w * .66 - 13, yy - 6, 10, INK, "c")
        T(cx, a, x + w / 2, y + 90, 9.6, INK, "c"); T(cx, b, x + w / 2, y + 103, 9.6 if i < 2 else 9.2, INK, "c"); i == 0 and T(cx, "over a glass.", x + w / 2, y + 116, 9.6, INK, "c")
    y += h + 8; h = 132; box(cx, M, y, CW, h, OK, .06, lw=1.4); T(cx, "Фразови глаголи с up", M + 10, y + 17, 11.6, OK)
    for i, (n, b) in enumerate((("give up", "отказвам се"), ("pick up", "вдигам"), ("take up", "започвам хоби"), ("turn up", "появявам се"), ("cheer up", "развеселявам се"), ("stand up", "ставам прав"))): X = M + 8 + (i % 3) * 120; Y = y + 48 + (i // 3) * 48; ic(cx, n, X + 22, Y); T(cx, n, X + 46, Y - 1, 12.5, OK); T(cx, b, X + 46, Y + 12, 9.4 if len(b) < 14 else 8.7, INK)
    return y + h
run("eng-7-u4b-past-when-while-as", draw)
