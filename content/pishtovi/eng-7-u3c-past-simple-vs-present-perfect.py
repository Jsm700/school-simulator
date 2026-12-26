# Пищов: Past simple срещу Present perfect — сцената и линията на времето: точка с дата или мост до днес
from common import *
S = film_of("7-english-u3c-ps-pp"); PS, PP = (.80, .22, .18), BLUE
def draw(cx):
    y = title(cx, "АНГЛИЙСКИ", "Past simple или Present perfect?") + 3; H = 172; box(cx, M, y, CW, H, INK, .02); yy = y + 104; x0, xn = M + 22, M + CW - 62; arrow(cx, x0, yy, M + CW - 14, yy, INK, 2, None, 9); seg(cx, [(xn, yy - 10), (xn, yy + 10)], INK, 3); T(cx, "NOW", xn, yy + 25, 13, INK, "c"); T(cx, "сега", xn, yy + 36, 9.4, MUTED, "c")
    p = M + 84; dot(cx, p, yy, 7.5, INK); dot(cx, p, yy, 6, PS); film(cx, p, yy - 40, .62, lambda c: S.trophy(c, 0, 0, 1, 1)); seg(cx, [(p, yy - 10), (p, yy - 22)], PS, 1.6); T(cx, "in 2006", p, yy + 24, 14, PS, "c"); T(cx, "She won the show.", p, yy + 43, 11, INK, "c"); T(cx, "знаем кога", p, yy + 58, 9.8, PS, "c")
    q = M + 170; cx.new_path(); cx.move_to(q, yy); cx.curve_to(q + 26, yy - 66, xn - 26, yy - 66, xn, yy - 5); cx.set_source_rgb(*PP); cx.set_line_width(3); cx.set_dash([8, 5]); cx.stroke(); cx.set_dash([]); head(cx, xn, yy - 4, 1.2, PP, 12); T(cx, "?", q, yy + 25, 19, PP, "c"); X = (q + xn) / 2; T(cx, "She has sold", X, yy - 25, 13, PP, "c"); T(cx, "20 million records.", X, yy - 10, 11.5, PP, "c"); T(cx, "не казваме кога; важен е", X - 8, yy + 44, 9.4, PP, "c"); T(cx, "резултатът сега", X - 8, yy + 56, 9.4, PP, "c"); film(cx, X, yy - 68, .20, lambda c: [c.new_path() or c.arc(0, 0, 60, 0, TAU) or c.set_source_rgb(.12, .12, .16) or c.fill(), c.arc(0, 0, 22, 0, TAU) or c.set_source_rgb(*ACCENT) or c.fill()]); y += H + 8
    w = (CW - 8) / 2; h = 140
    for i, (n, c, f, ex, ws) in enumerate((("Past simple", PS, "won, went (V2)", "I went to a concert yesterday.", ("yesterday", "last year", "in 2010", "two days ago")), ("Present perfect", PP, "have / has + sold (V3)", "I've never heard that song.", ("ever", "never", "just", "already", "yet")))):
        x = M + i * (w + 8); box(cx, x, y, w, h, c, .06, lw=1.6); T(cx, n, x + w / 2, y + 21, 14, c, "c"); T(cx, f, x + w / 2, y + 40, 12, INK, "c"); T(cx, ex, x + w / 2, y + 60, 10.2, INK, "c"); T(cx, "Думи сигнали:", x + 12, y + 82, 9.6, MUTED); xx, ly = x + 12, y + 100
        for s in ws:
            ww = text_w(cx, s, 11.5) + 14
            if xx + ww > x + w - 6: xx = x + 12; ly += 25
            cx.new_path(); rrect(cx, xx, ly - 13, ww, 19, 9); fill(cx, WHITE, 1, c, 1.3); T(cx, s, xx + 7, ly + .8, 11.5, c); xx += ww + 6
    y += h + 8; h = 124; box(cx, M, y, CW, h, INK, .02); T(cx, "Как върви разговорът", M + CW / 2, y + 17, 11.6, INK, "c")
    for k, (s, l, c) in enumerate((("Have you ever been to a festival?", 1, PP), ("Yes, I have.", 0, PP), ("When did you go?", 1, PS))): ww = text_w(cx, s, 12) + 22; xx = M + 56 if l else M + CW - 56 - ww; yy = y + 28 + k * 30; cx.new_path(); rrect(cx, xx, yy, ww, 24, 11); fill(cx, WHITE, 1, c, 1.6); T(cx, s, xx + 11, yy + 16.5, 12, c)
    cx.save(); cx.rectangle(M + 2, y + 2, CW - 4, h - 4); cx.clip(); films("7-bel-uslovno"); import art; film(cx, M + 28, y + 142, .32, lambda c: art.person(c, 0, 0, 1, 1, art.BOY, "open", legs=False)); film(cx, M + CW - 28, y + 142, .32, lambda c: art.person(c, 0, 0, 1, 1, art.LADY, "smile", legs=False)); cx.restore(); y += h + 8
    warn(cx, y, "Има ли дата или „кога“, само past simple: I saw him yesterday, а не I have seen him yesterday."); return y + 45
run("eng-7-u3c-past-simple-vs-present-perfect", draw)
