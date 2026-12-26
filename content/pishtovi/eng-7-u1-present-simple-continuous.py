# Пищов: Present simple / continuous — календар с петъци срещу часовник „сега“; глаголи без -ing; What's he like?
from eng import *
def draw(cx):
    y = ttl(cx, "Present simple или continuous?", "Всеки петък срещу точно сега."); H = 190
    for x, c, n, L, ex, bg in ((M, BLUE, "PRESENT SIMPLE", "винаги, по навик", "She *plays* tennis every Friday.", "Играе тенис всеки петък."), (X2, RED, "PRESENT CONTINUOUS", "точно сега", "She *is playing* tennis now.", "Сега играе тенис.")): hd(cx, y, H, None, c, .06, x=x, w=W2); T(cx, n, x + W2 / 2, y + 21, 13 if c == BLUE else 12, c, "c"); T(cx, L, x + W2 / 2, y + 36, 10, MUTED, "c"); EB(cx, x + W2 / 2, y + 116, ex, bg, c, 10.8, "c")
    cal(cx, M + 60, y + 44, 1.4, "FRIDAYS", BLUE, (4, 11, 18, 25)); clk(cx, X2 + 46, y + 71, 24, 5, 0, RED); man(cx, X2 + 116, y + 98, 48, RED, None, 1, 1); dot(cx, X2 + 146, y + 52, 5, OK); E(cx, X2 + 133, y + 52, 7, 10, ENERGY)
    R(cx, "he / she / it + *-s*", M + 12, y + 148, 11, BLUE); R(cx, "*Do* you play?  She *doesn't* play.", M + 12, y + 164, 10.2, BLUE); T(cx, "every day, usually, often", M + 12, y + 181, 10, MUTED); R(cx, "*am / is / are* + глагол *-ing*", X2 + 12, y + 148, 11, RED); R(cx, "*Are* you play*ing*?", X2 + 12, y + 164, 10.2, RED); T(cx, "now, at the moment, today", X2 + 12, y + 181, 10, MUTED); y += H + 9
    H = 116; hd(cx, y, H, "Без -ing: глаголи за чувство и мисъл", VIOLET); xx = M + 12
    for i, s in enumerate(("know", "like", "love", "hate", "want", "need", "remember", "understand", "seem", "believe")): r = i // 6; xx = M + 12 if i in (0, 6) else xx; xx += chip(cx, xx, y + 44 + r * 23, s, VIOLET, 11.4) + 5
    R(cx, "I *don't understand*.", M + 12, y + 104, 11.4, OK); wrong(cx, M + 142, y + 104, "I'm not understanding."); y += H + 9
    H = 82; hd(cx, y, H, None, ACCENT); smile(cx, M + 34, y + 41, 20); T(cx, "What's he like?  =  Какъв е той?", M + 66, y + 24, 13, ACCENT); EB(cx, M + 66, y + 44, "He's *friendly* and *easy-going*.", "Дружелюбен е и спокоен. (Не: какво харесва.)", ACCENT, 11.4); T(cx, "Какво харесва = What does he like?", M + 66, y + 74, 10, BLUE); y += H + 9
    return flow(cx, y, (("clever", "умен"), ("lazy", "мързелив"), ("generous", "щедър"), ("mean", "стиснат"), ("rude", "груб"), ("shy", "срамежлив"), ("hard-working", "трудолюбив")), OK)
run("eng-7-u1-present-simple-continuous", draw)
