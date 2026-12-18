# Пищов (A5) — „Българският национален въпрос (1878–1919)“, история 7 кл.
# python3 7-istoria-natsionalen-vapros.py → out/7-istoria-natsionalen-vapros.pdf (A5) + out/...-A4x2.pdf (два A5 на A4 за ламиниране)
# Картата е от филмчето (content/films/7-istoria-natsionalen-vapros/film.py) — същите граници, цветове и шрифт.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
FILM = os.path.join(HERE, "..", "films", "7-istoria-natsionalen-vapros")
sys.path.insert(0, FILM)
os.chdir(FILM)
import film as F
from film import cairo, text, text_w, wrap, rrect, INK, MUTED, BAD, OK, ACCENT, FREE, HALF, OTT, LOST

KEY = "7-istoria-natsionalen-vapros"
A5W, A5H = 419.53, 595.28          # pt
M = 22
PAPER = (1, 1, 1)


def draw(cx):
    cx.set_source_rgb(*PAPER); cx.paint()
    # заглавие
    text(cx, "ИСТОРИЯ · 7 КЛАС · ПИЩОВ", M, M + 9, 8.5, ACCENT)
    text(cx, "Българският национален въпрос", M, M + 29, 17, INK)
    y = M + 46
    for s in wrap(cx, "Стремежът всички българи да живеят в една държава. Възниква с Берлинския договор (1878).", A5W - 2 * M, 10, False):
        text(cx, s, M, y, 10, MUTED, bold=False); y += 13

    # карта — сцената „Берлин“ от филмчето, умалена
    mx, my, mw = M, y + 4, A5W - 2 * M
    X0, Y0, XW, YH = 110, 160, 730, 440
    s = mw / XW; mh = YH * s
    cx.save(); rrect(cx, mx, my, mw, mh, 8); cx.clip()
    cx.translate(mx, my); cx.scale(s, s); cx.translate(-X0, -Y0)
    F.base_map(cx)
    F.region(cx, "PRINC", FREE, 1); F.region(cx, "RUM", HALF, 1)
    F.region(cx, "MAC", OTT, 1); F.region(cx, "THR", OTT, 1)
    F.hatch(cx, "POMOR", LOST, 1); F.hatch(cx, "NDOB", LOST, 1)
    F.region(cx, "SS", BAD, 1, dash=True)
    F.label(cx, 25.1, 43.45, "Княжество България", 1, 24)
    F.label(cx, 25.6, 42.3, "Източна Румелия", 1, 24)
    F.label(cx, 21.75, 41.45, "Македония", 1, 24); F.label(cx, 26.4, 41.25, "Одринска Тракия", 1, 24)
    F.label(cx, 21.55, 43.25, "Поморавие", 1, 22, BAD); F.label(cx, 28.1, 44.2, "Сев. Добруджа", 1, 22, BAD)
    cx.restore()
    cx.set_source_rgba(*INK, 0.25); cx.set_line_width(0.6); rrect(cx, mx, my, mw, mh, 8); cx.stroke()
    text(cx, "1878, Берлин", mx + 8, my + 15, 10, INK)

    # легенда
    y = my + mh + 14
    items = [(FREE, "свободни", "fill"), (HALF, "полусвободни", "fill"), (OTT, "под османска власт", "fill"),
             (BAD, "Санстефанска България", "dash"), (LOST, "към Сърбия / Румъния", "hatch")]
    x = M
    for col, sname, kind in items:
        w = 12 + 4 + text_w(cx, sname, 8.5, False) + 10
        if x + w > A5W - M: x = M; y += 14
        if kind == "fill":
            cx.set_source_rgb(*col); rrect(cx, x, y - 8, 12, 9, 2); cx.fill()
        elif kind == "dash":
            cx.set_source_rgb(*col); cx.set_line_width(1.2); cx.set_dash([3, 2]); rrect(cx, x, y - 8, 12, 9, 2); cx.stroke(); cx.set_dash([])
        else:
            cx.save(); rrect(cx, x, y - 8, 12, 9, 2); cx.clip(); cx.set_source_rgba(*col, 0.3); cx.paint()
            cx.set_source_rgb(*col); cx.set_line_width(1)
            for j in range(-12, 14, 3): cx.move_to(x + j, y - 8); cx.line_to(x + j + 9, y + 1)
            cx.stroke(); cx.restore()
        text(cx, sname, x + 16, y, 8.5, INK, bold=False)
        x += w

    # линия на времето
    y += 17
    text(cx, "Линия на времето", M, y, 11, INK); y += 8
    ev = [("1878", "Сан Стефано обединява, Берлин разкъсва", BAD),
          ("1885", "Съединението (Пловдив)", OK),
          ("1903", "Илинденско-Преображенско въстание", ACCENT),
          ("1908", "Независимостта (Търново)", OK),
          ("1913", "Балкански войни; Букурещ: 1-ва национална катастрофа (Македония, Южна Добруджа)", BAD),
          ("1919", "Ньой: 2-ра национална катастрофа (Западни покрайнини, Западна Тракия)", BAD)]
    lx = M + 37
    y0 = y + 6
    rows = []
    for yr, s_, col in ev:
        ls = wrap(cx, s_, A5W - M - lx - 12, 9.5, False)
        rows.append((yr, ls, col, y + 5)); y += 5 + 11.5 * len(ls) + 1.5
    cx.set_source_rgba(*INK, 0.25); cx.set_line_width(1.2); cx.move_to(lx, y0); cx.line_to(lx, rows[-1][3] + 4); cx.stroke()
    for yr, ls, col, yy in rows:
        text(cx, yr, M, yy + 8, 10.5, col)
        cx.set_source_rgb(1, 1, 1); cx.arc(lx, yy + 4.5, 4.2, 0, 6.283); cx.fill()
        cx.set_source_rgb(*col); cx.arc(lx, yy + 4.5, 3, 0, 6.283); cx.fill()
        for j, l in enumerate(ls): text(cx, l, lx + 10, yy + 8 + j * 11.5, 9.5, INK, bold=False)

    # Внимавай
    y += 6
    msg = "Националният въпрос възниква с Берлинския договор, не със Санстефанския — Сан Стефано обединява земите, Берлин ги разкъсва."
    ls = wrap(cx, msg, A5W - 2 * M - 20, 9.5, False)
    bh = 22 + 12 * len(ls)
    cx.set_source_rgba(*BAD, 0.08); rrect(cx, M, y, A5W - 2 * M, bh, 8); cx.fill()
    cx.set_source_rgb(*BAD); cx.set_line_width(1.2); rrect(cx, M, y, A5W - 2 * M, bh, 8); cx.stroke()
    text(cx, "Внимавай!", M + 10, y + 15, 10.5, BAD)
    for j, l in enumerate(ls): text(cx, l, M + 10, y + 28 + j * 12, 9.5, INK, bold=False)

    text(cx, "uchko.bg", A5W - M, A5H - 10, 8, MUTED, align="r", bold=False)
    return y + bh


def main():
    out = os.path.join(HERE, "out"); os.makedirs(out, exist_ok=True)
    p5 = os.path.join(out, KEY + ".pdf")
    surf = cairo.PDFSurface(p5, A5W, A5H); cx = cairo.Context(surf)
    bottom = draw(cx); surf.finish()
    print("A5:", p5, "долу при", round(bottom), "от", round(A5H))
    p4 = os.path.join(out, KEY + "-A4x2.pdf")
    surf = cairo.PDFSurface(p4, 2 * A5W, A5H)   # A4 пейзаж: два A5 портрет един до друг
    cx = cairo.Context(surf)
    for i in range(2):
        cx.save(); cx.translate(i * A5W, 0); cx.rectangle(0, 0, A5W, A5H); cx.clip(); draw(cx); cx.restore()
    cx.set_source_rgba(0, 0, 0, 0.25); cx.set_line_width(0.5); cx.set_dash([3, 3]); cx.move_to(A5W, 8); cx.line_to(A5W, A5H - 8); cx.stroke()
    surf.finish(); print("A4:", p4)


if __name__ == "__main__":
    main()
