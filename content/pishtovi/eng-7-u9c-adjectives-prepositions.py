# Пищов: Прилагателно + предлог — магнити по предлози; гарата на сбогуването; скалата a bit → very
from eng import *
def draw(cx):
    y = ttl(cx, "It's so different from London", "Всяко прилагателно си има предлог.", 19); H = 248; hd(cx, y, H, None, INK, .02); L = (("AT", RED, (("good", "добър в"), ("bad", "слаб в"))), ("IN", BLUE, (("interested", "с интерес към"),)), ("ON", ACCENT, (("keen", "запален по"),)), ("FOR", OK, (("famous", "прочут с"),)), ("FROM", VIOLET, (("different", "различен от"),)), ("TO", PINK, (("similar", "подобен на"),)), ("OF", RED, (("tired", "уморен от"), ("scared", "страх го е от"), ("proud", "горд с"))), ("WITH", BLUE, (("fed up", "писнало му е от"), ("bored", "отегчен от"), ("angry", "ядосан на"))), ("ABOUT", OK, (("excited", "развълнуван за"), ("worried", "притеснен за"), ("upset", "разстроен от"))))
    cols = ((0, 1, 2, 3, 4, 5), (6, 7, 8)); 
    for k, ids in enumerate(cols):
        q = y + 12; x = M + 10 + k * 184
        for i in ids:
            p, c, W = L[i]; h = 17 * len(W) + (15 if k == 0 and len(W) == 1 else 13 if k == 0 else 21); h = {0: h if len(W) > 1 else 32, 1: 70}[k]; S_ = 50 if k == 0 else 54; box(cx, x, q, 176 if k == 0 else 172, h, c, .09, 7, 1.2); rrect(cx, x, q, S_, h, 7); fill(cx, c, 1, c, 1); T(cx, p, x + S_ / 2, q + h / 2 + 4.6, 13 if len(p) < 5 else 12, WHITE, "c"); st = (h - 6) / len(W)
            for j, (a, b) in enumerate(W): v = q + 3 + st * j + st / 2 + 3.6; T(cx, a, x + S_ + 7, v, 10.8, c); T(cx, b, x + (171 if k == 0 else 168), v, 8.4, MUTED, "r")
            q += h + (4.4 if k == 0 else 7)
    y += H + 9; H = 76; hd(cx, y, H, None, RED); T(cx, "След предлога: нещо или глагол с -ING", M + 12, y + 22, 12.6, RED); EB(cx, M + 12, y + 43, "I'm not very *good at goodbyes*.", "Не ме бива в сбогуванията.", RED, 11); EB(cx, M + 200, y + 43, "We got *fed up with sitting*.", "Писна ни да седим.", RED, 11); wrong(cx, M + 200, y + 70, "good at sing", 9.6); y += H + 9
    H = 122; hd(cx, y, H, "Колко точно?", ACCENT); g = y + 78
    for i, (a, b) in enumerate((("a bit", "малко"), ("quite", "доста"), ("pretty", "доста (разговорно)"), ("very", "много"), ("really", "много, наистина"))): x = M + 14 + i * 71; h = (14, 28, 32, 50, 52)[i]; area(cx, (x, g - h, 62, h), mix(ENERGY, RED, i / 4), None, .1, 1.2); T(cx, a, x + 31, g + 14, 13, INK, "c"); T(cx, b, x + 31, g + 26, 7.6, MUTED, "c")
    R(cx, "I'm *quite* excited about it.  Доста съм развълнуван.", M + 12, y + 116, 10, RED); return y + H
run("eng-7-u9c-adjectives-prepositions", draw)
