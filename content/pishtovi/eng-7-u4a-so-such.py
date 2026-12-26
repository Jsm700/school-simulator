# Пищов: so / such — двете рафтчета; -ed (човекът) срещу -ing (филмът)
from common import *
films("7-bel-uslovno"); import art; SO, SU = (.86, .40, .08), VIOLET
def draw(cx):
    y = title(cx, "АНГЛИЙСКИ", "So и such", "И двете значат „толкова, такъв“. Гледай какво стои след тях.") + 2; w = (CW - 8) / 2; H = 178
    for i, (n, c, a, b) in enumerate((("SO", SO, "+ прилагателно", "или наречие"), ("SUCH", SU, "+ (a / an)", "+ прил. + съществително"))): x = M + i * (w + 8); box(cx, x, y, w, H, c, .07, lw=1.8); T(cx, n, x + w / 2, y + 34, 30, c, "c"); T(cx, a, x + w / 2, y + 52, 11, INK, "c"); T(cx, b, x + w / 2, y + 66, 11, INK, "c")
    x = M; film(cx, x + 48, y + 106, .54, lambda c: art.sun(c, 0, 0, 36, 1)); film(cx, x + 128, y + 124, .27, lambda c: art.person(c, 0, 6, 1, 1, art.GRANDPA if False else art.DAD, "open", legs=False)); [cx.new_path() or cx.move_to(x + 128 + a, y + 78 + b) or cx.curve_to(x + 131 + a, y + 83 + b, x + 125 + a, y + 86 + b, x + 128 + a, y + 78 + b) or fill(cx, BLUE) for a, b in ((-16, 0), (16, -2), (20, 8))]; T(cx, "It was so hot!", x + w / 2, y + 148, 14, SO, "c"); T(cx, "She ran so quickly.", x + w / 2, y + 167, 11.5, INK, "c")
    x = M + w + 8; cx.save(); cx.rectangle(x + 2, y + 72, w - 4, 60); cx.clip(); film(cx, x + 60, y + 144, .32, lambda c: art.person(c, 0, 0, 1, 1, art.BOY, "frown", legs=False, look=(0, 3))); cx.restore(); [dot(cx, x + 60 + d, y + 98, 4.5, (.95, .45, .42)) for d in (-9, 9)]; cx.new_path(); rrect(cx, x + 92, y + 80, 74, 34, 12); fill(cx, WHITE, 1, INK, 1.3); T(cx, "ха-ха!", x + 129, y + 101, 13, BAD, "c"); T(cx, "It was such an", x + w / 2, y + 148, 13, SU, "c"); T(cx, "embarrassing story!", x + w / 2, y + 165, 13, SU, "c"); y += H + 8
    h = 98; box(cx, M, y, CW, h, INK, .02); T(cx, "Много", M + 12, y + 18, 12)
    for i, (a, b, c, d) in enumerate((("so many", "people", "броимо", 1), ("so much", "water", "неброимо", 0))):
        x = M + 14 + i * 184; T(cx, a, x, y + 44, 17, SO); T(cx, b, x + 82, y + 44, 17); T(cx, c, x, y + 62, 10, MUTED)
        if d: [(dot(cx, x + 84 + k * 14, y + 60, 4, INK), cx.new_path(), cx.arc(x + 84 + k * 14, y + 74, 6, math.pi, TAU), cx.close_path(), fill(cx, SO, 1, INK, 1)) for k in range(5)]
        else: cx.new_path(); [cx.line_to(x + 86 + p, y + 54 + q) for p, q in ((0, 0), (26, 0), (22, 26), (4, 26))]; cx.close_path(); fill(cx, WHITE, 1, INK, 1.3); cx.new_path(); [cx.line_to(x + 86 + p, y + 54 + q) for p, q in ((1.5, 9), (24.5, 9), (22, 26), (4, 26))]; cx.close_path(); fill(cx, (.55, .78, .96), 1, INK, 1)
    T(cx, "Множествено без a: such pretty colours", M + 14, y + 91, 10.2, SU); y += h + 8
    h = 40; box(cx, M, y, CW, h, OK, .08, lw=1.5); T(cx, "… so hot (that) we stayed on the beach.", M + 12, y + 17, 12, OK); T(cx, "толкова горещо, че… Може и без that.", M + 12, y + 32, 9.8, MUTED); y += h + 8
    H = 142
    for i, (n, c, s, t) in enumerate((("-ed", BLUE, "I'm bored.", "какво чувства човекът"), ("-ing", (.75, .22, .30), "The film is boring.", "какво го предизвиква"))):
        x = M + i * (w + 8); box(cx, x, y, w, H, c, .06, lw=1.6); T(cx, n, x + 12, y + 28, 22, c); T(cx, t, x + 58, y + 25, 9.8, INK)
        if i == 0: cx.save(); cx.rectangle(x + 2, y + 34, w - 4, 62); cx.clip(); film(cx, x + w / 2, y + 112, .36, lambda q: art.person(q, 0, 0, 1, 1, art.FRIEND, "yawn", legs=False)); cx.restore()
        else: cx.new_path(); cx.rectangle(x + 46, y + 40, 94, 50); fill(cx, (.18, .20, .28), 1, INK, 2.4); seg(cx, [(x + 80, y + 90), (x + 72, y + 97)], INK, 2); seg(cx, [(x + 106, y + 90), (x + 114, y + 97)], INK, 2); T(cx, "z z z", x + 93, y + 71, 18, (.75, .80, .90), "c")
        T(cx, s, x + w / 2, y + 114, 14, c, "c"); T(cx, "tired, surprised" if False else ("excited, frightened, annoyed" if i == 0 else "exciting, frightening, annoying"), x + w / 2, y + 132, 9.6 if i == 0 else 9.4, MUTED, "c")
    return y + H
run("eng-7-u4a-so-such", draw)
