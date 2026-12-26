# Пищов: Стопанство на Европа — трите сектора като пирамида от картинки, картата „повече услуги / повече индустрия и земеделие“, четирите свободи в ЕС
from maps import *
S = film_of("7-geografia-stopanstvo")
WN = ("France Germany Belgium Netherlands Luxembourg Switzerland Austria Ireland Norway Sweden Denmark Finland Iceland Liechtenstein".split() + ["United Kingdom"]); ES = "Bulgaria Romania Serbia Albania Macedonia Montenegro Kosovo Moldova Ukraine Belarus Poland Slovakia Hungary Croatia Greece Czechia Slovenia Lithuania Latvia Estonia Russia".split() + ["Bosnia and Herz."]
C3, C2, C1 = (.98, .84, .45), (.70, .78, .90), (.72, .86, .56)
def ic(cx, n, x, y, s): film(cx, x, y, 1, lambda c: getattr(S, "ic_" + n)(c, 0, 0, s))
def draw(cx):
    y = title(cx, "ГЕОГРАФИЯ", "Стопанство на Европа", "Един от най-силно развитите икономически райони в света.") + 2
    H = 188; box(cx, M, y, CW, H, INK, .02); T(cx, "Днес най-важни са услугите", M + CW / 2, y + 17, 12, INK, "c")
    for i, (c, n, k, w, it) in enumerate(((C3, "1. Услуги", "третичен сектор: търговия, транспорт, туризъм, финанси", CW - 20, "shop train plane ship bank person"), (C2, "2. Индустрия", "", 252, "factory car gear phone"), (C1, "3. Селско стопанство", "", 172, "wheat cow grape"))):
        h = (62, 52, 44)[i]; yy = y + (22, 86, 140)[i]; x = M + (CW - w) / 2; cx.new_path(); rrect(cx, x, yy, w, h, 7); fill(cx, c, .75, INK, 1.2); it = it.split(); T(cx, n, x + w / 2, yy + 13, 11.2, INK, "c"); k and T(cx, k, x + w / 2, yy + h - 5, 9, INK, "c")
        for j, q in enumerate(it): ic(cx, q, x + w * (j + .5) / len(it), yy + (31, 34, 31)[i], (24, 27, 24)[i])
    y += H + 8; H = 160; m = Map(M, y, 218, H, 15, 53, 238); m.draw(cx, lambda n: C3 if n in WN else mix(C2, C1, .5) if n in ES else (.96, .92, .78) if n in S.EUROPE else None); [m.hatch(cx, n, (.45, .55, .55), 4) for n in ES]; m.frame(cx)
    x = M + 226; w = CW - 226; hh = (H - 8) / 2
    for i, (t, c, a) in enumerate((("Запад и Север", C3, ("по-висок стандарт,", "силно развити услуги")), ("Изток и Югоизток", mix(C2, C1, .5), ("по-голям дял на", "индустрията и селското", "стопанство")))): yy = y + i * (hh + 8); cx.new_path(); rrect(cx, x, yy, w, hh, 8); fill(cx, c, .45, INK, 1.1); i and (cx.save(), cx.new_path(), cx.rectangle(x + w - 26, yy + 8, 18, 12), cx.clip(), hatch(cx, x + w - 26, yy + 8, 18, 12, (.45, .55, .55), 4), cx.restore()); T(cx, t, x + 10, yy + 19, 11.5); [T(cx, s, x + 10, yy + 33 + k * 12, 9.8) for k, s in enumerate(a)]; i == 0 and [ic(cx, q, x + 26 + k * 44, yy + 58, 24) for k, q in enumerate(("bank", "shop", "plane"))]
    y += H + 8; h = 54; box(cx, M, y, CW, h, OK, .06, lw=1.3); T(cx, "Защо е богата?", M + 10, y + 16, 11.2, OK)
    for i, (a, b, q) in enumerate((("благоприятно", "положение", "ship"), ("търговска", "история", "shop"), ("ранни фабрики", "(индустриализация)", "factory"))): xx = M + 10 + i * 112; ic(cx, q, xx + 14, y + 36, 24); T(cx, a, xx + 34, y + 33, 9.4); T(cx, b, xx + 34, y + 45, 9.4)
    y += h + 8; h = 66; box(cx, M, y, CW, h, BLUE, .06, lw=1.4); ic(cx, "eu", M + 34, y + 33, 48); T(cx, "ЕС: свободно се движат", M + 70, y + 17, 11.2, BLUE)
    for i, (a, q) in enumerate((("стоки", "ship"), ("хора", "person"), ("услуги", "shop"), ("капитали", "bank"))): xx = M + 96 + i * 74; ic(cx, q, xx, y + 36, 23); T(cx, a, xx, y + 59, 9.8, INK, "c")
    return y + h
run("7-geografia-stopanstvo", draw)
