# Пищов: Отражение на светлината — големият чертеж с двата ъгъла, после гладко срещу грапаво и лунната пътека
from common import *
films("7-fizika-otrazhenie", "7-fizika-svetlina")
import light, random
RAY1, RAY2 = (.85, .42, .05), BLUE
def wedge(cx, x, y, a0, a1, r, col, up):
    cx.new_path(); cx.move_to(x, y); cx.arc(x, y, r, a0, a1); cx.close_path(); p = cx.copy_path(); cx.save(); cx.clip(); cx.set_source_rgba(*col, .16); cx.paint(); hatch(cx, x - r, y - r, 2 * r, r, col, 5, .8, up); cx.restore(); cx.new_path(); cx.append_path(p); cx.set_source_rgb(*col); cx.set_line_width(1.3); cx.stroke()
def draw(cx):
    y = title(cx, "ФИЗИКА", "Отражение на светлината", "Лъчът стига до повърхността, сменя посоката си и се връща в същата среда."); y += 2
    # големият чертеж
    H = 216; box(cx, M, y, CW, H, INK, .02); X, Y = A5W / 2, y + H - 30; L = 186; a = math.radians(50)
    cx.new_path(); cx.rectangle(M + 34, Y, CW - 68, 9); fill(cx, (.72, .82, .90), 1, INK, 1.1); cx.save(); cx.rectangle(M + 34, Y + 2, CW - 68, 7); cx.clip(); hatch(cx, M + 34, Y + 2, CW - 68, 7, INK, 6, .7); cx.restore()
    wedge(cx, X, Y, -math.pi / 2 - a, -math.pi / 2, 62, RAY1, True); wedge(cx, X, Y, -math.pi / 2, -math.pi / 2 + a, 62, RAY2, False)
    seg(cx, [(X, Y), (X, y + 22)], INK, 1.3, [5, 4]); seg(cx, [(X, Y - 9), (X + 9, Y - 9), (X + 9, Y)], INK, .9)
    p = lambda s, r: (X + s * r * math.sin(a), Y - r * math.cos(a)); x0, y0 = p(-1, L); x1, y1 = p(1, L); arrow(cx, x0, y0, X, Y, RAY1, 3, None, 11, .62); arrow(cx, X, Y, x1, y1, RAY2, 3, None, 12)
    cx.save(); cx.translate(x0, y0); cx.rotate(math.pi / 2 - a); cx.scale(.34, .34); light.flashlight(cx, 1); cx.restore(); cx.new_path(); dot(cx, X, Y, 3.4)
    T(cx, "перпендикуляр", X, y + 16, 9.5, INK, "c"); T(cx, "падащ лъч", M + 9, y0 + 62, 10.5, RAY1); T(cx, "отразен лъч", M + CW - 9, y1 + 62, 10.5, RAY2, "r")
    subs(cx, "α", "п", X - 40, Y - 66, 19, RAY1); subs(cx, "α", "о", X + 20, Y - 66, 19, RAY2); [(T(cx, a, X - 39, Y - 100 + i * 11, 9, RAY1, "c"), T(cx, b, X + 39, Y - 100 + i * 11, 9, RAY2, "c")) for i, (a, b) in enumerate((("ъгъл на", "ъгъл на"), ("падане", "отражение")))]; T(cx, "O, точка на падане", X, Y + 21, 9, INK, "c")
    y += H + 8
    # законът
    box(cx, M, y, CW, 44, OK, .09, lw=1.6); T(cx, "Закон за", M + 12, y + 19, 10, OK); T(cx, "отражението", M + 12, y + 32, 10, OK); xx = M + 100; xx += subs(cx, "α", "о", xx, y + 31, 27); xx += T(cx, "  =  ", xx, y + 31, 25); subs(cx, "α", "п", xx, y + 31, 27)
    for i, g in enumerate(("20°", "40°", "60°")): xg = M + 240 + i * 48; T(cx, g, xg, y + 17, 10.5, RAY1, "c"); arrow(cx, xg, y + 20, xg, y + 28.5, INK, 1, None, 5); T(cx, g, xg, y + 38.5, 10.5, RAY2, "c")
    y += 52
    # гладка / грапава
    w = (CW - 10) / 2; h = 124
    for i in range(2):
        bx = M + i * (w + 10); box(cx, bx, y, w, h, INK, .02); T(cx, "Гладка: огледално" if i == 0 else "Грапава: дифузно", bx + w / 2, y + 14, 10.5, INK, "c"); base = y + 86; r = random.Random(9)
        if i == 0: surf = [(bx + 14, base), (bx + w - 14, base)]
        else: surf = [(bx + 14 + k * (w - 28) / 14, base + (0 if k in (0, 14) else (-1.9 if k % 2 else 1.7) + r.uniform(-.9, .9))) for k in range(15)]
        cx.new_path(); [cx.line_to(*q) for q in surf]; cx.line_to(bx + w - 14, base + 13); cx.line_to(bx + 14, base + 13); cx.close_path(); fill(cx, (.72, .82, .90) if i == 0 else (.90, .85, .74), 1, INK, 1.1)
        for j in range(4):
            hx = bx + 44 + j * 25; hy = base; ang = 0
            if i:
                k = max(0, min(13, int((hx - bx - 14) / ((w - 28) / 14)))); (ax, ay), (bx2, by2) = surf[k], surf[k + 1]; u = (hx - ax) / (bx2 - ax); hy = lerp(ay, by2, u); ang = math.atan2(by2 - ay, bx2 - ax)
            d = (math.sin(math.radians(35)), math.cos(math.radians(35))); arrow(cx, hx - d[0] * 58, hy - d[1] * 58, hx, hy, RAY1, 1.4, None, 6, .55); n = (math.sin(ang), -math.cos(ang)); dt = d[0] * n[0] + d[1] * n[1]; q = (d[0] - 2 * dt * n[0], d[1] - 2 * dt * n[1]); ln = 54 if q[1] < -.25 else 26; arrow(cx, hx, hy, hx + q[0] * ln, hy + q[1] * ln, RAY2, 1.4, None, 6)
        T(cx, "огледало, спокойна вода: има образ" if i == 0 else "хартия, стена: няма образ", bx + w / 2, y + h - 10, 9, INK, "c")
    y += h + 8
    # внимавай с чертежче + лунна пътека
    w1 = 236; h = 76; box(cx, M, y, w1, h, BAD, .06); T(cx, "Внимавай!", M + 10, y + 15, 10.5, BAD); para(cx, "Ъгълът се мери от перпендикуляра, не от огледалото.", M + 10, y + 29, 128, 9.5)
    X, Y = M + 184, y + h - 13; seg(cx, [(X - 40, Y), (X + 40, Y)], INK, 2.4); seg(cx, [(X, Y), (X, y + 9)], INK, 1, [3, 3]); b = math.radians(60); q = (X - 48 * math.sin(b), Y - 48 * math.cos(b)); arrow(cx, *q, X, Y, RAY1, 2, None, 7, .35)
    cx.new_path(); cx.arc(X, Y, 25, -math.pi / 2 - b, -math.pi / 2); cx.set_source_rgb(*OK); cx.set_line_width(1.6); cx.stroke(); T(cx, "60°", X - 21, Y - 31, 10, OK, "c"); cx.new_path(); cx.arc(X, Y, 32, math.pi, math.pi + math.radians(30)); cx.set_source_rgb(*BAD); cx.set_line_width(1.6); cx.stroke(); T(cx, "30°", X - 47, Y - 6, 9.5, BAD, "c"); seg(cx, [(X - 57, Y - 4), (X - 37, Y - 15)], BAD, 1.4)
    x = M + w1 + 8; w = CW - w1 - 8; cx.save(); rrect(cx, x, y, w, h, 8); cx.clip(); cx.set_source_rgb(.16, .22, .40); cx.paint(); cx.rectangle(x, y + 28, w, h); cx.set_source_rgb(.22, .36, .58); cx.fill(); dot(cx, x + 30, y + 15, 9, (1, .95, .72)); r = random.Random(4)
    for i in range(20): yy = y + 32 + i * 2.2; ww = 4 + i * .5; xx = x + 30 + r.uniform(-1, 1) * (3 + i * .45); seg(cx, [(xx - ww, yy), (xx + ww, yy)], (1, .95, .72), 1.3)
    cx.restore(); T(cx, "Лунна пътека", x + 52, y + 14, 9, WHITE); T(cx, "вълничките са", x + 56, y + 44, 8.6, WHITE); T(cx, "като малки", x + 56, y + 55, 8.6, WHITE); T(cx, "огледала", x + 56, y + 66, 8.6, WHITE)
    return y + h
run("7-fizika-otrazhenie", draw)
