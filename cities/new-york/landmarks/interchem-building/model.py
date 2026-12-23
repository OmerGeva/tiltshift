"""Interchem Building, facing Sixth Avenue along local +X."""
from art import ashlar, glass, metal, rectangle, warm, window

PLACE = dict(name="Interchem Building", at=[-73.9838, 40.756], angle=-28.84,
             group="tower", view=[-6, 0, 87, 17.30, 48, -86], detail=85,
             anchor=[-6.8, .6, 168], replace=[[-2.8, .3, 9, 9]])

stone = ashlar("e2dacc")
bronze = metal("605750")
pane = glass("364453")


def offices(m, wall, n, side, start, end, base, step):
    pitch = wall.length / n
    width = pitch * .61
    for i in range(n):
        s = pitch * (i + .5)
        z = base + start * step
        height = (end - start) * step
        if m.detail:
            wall.panel(s, z, width, height, bronze, .06)
        else:
            wall.panel(s, z, width, height, pane, .15)
        for floor in range(start, end):
            key = (floor * 227 + i * 79 + side * 43 + i*i*31 + floor*i*17) % 101
            occupied = key < 19
            if occupied or m.detail:
                tint = (warm("625755") if key < 8 else window("576371")) if occupied else pane
                wall.panel(s, base + floor * step + .12, width, step * .66, tint, .17)
        if m.detail and i:
            # Projecting limestone reveals give the narrow slots depth.
            wall.box(i * pitch, z, pitch - width, .44, height, stone, .24)


def build(m):
    tower = rectangle(-6.8, .6, 45, 38)
    walls = m.walls(tower)
    m.prism(tower, 0, 162.4, stone, cap="817e79")
    step = (162.4 - 11) / 41
    for side, w in enumerate(walls):
        offices(m, w, 12 if side % 2 else 14, side, 0, 41, 11, step)
        # Six double-width openings across the avenue lobby.
        bays = 6 if side % 2 else 7
        pitch = w.length / bays
        for i in range(bays):
            s = (i + .5) * pitch
            w.panel(s, .2, pitch - 1.1, 9.8, glass("799092"), .09)
            w.panel(s, .25, pitch - 1.1, 3.2, warm("987e60") if side == 1 else pane, .16)
            w.panel(s, 3.45, pitch - 1.1, .25, bronze, .19)
            if m.detail:
                for offset in (-1, 1):
                    w.panel(s + offset * pitch / 6, .2, .10, 9.8, bronze, .24)
        w.box(w.length / 2, 10, w.length - .82 if w.length < 40 else w.length, .58, 1, stone, .12)

    # Recessed roof plant behind an open-topped limestone screen.
    for w in walls:
        w.box(w.length / 2, 162.4, w.length - 1.24 if w.length < 40 else w.length, .62, 5.5, stone, -.31)
        n = 12 if w.length < 40 else 14
        w.row(n, 162.4, 4.2, 1.85, metal("474542"), out=.10)
        if m.detail:
            for j in range(1, 6):
                w.row(n, 162.4 + .7*j, .11, 1.85, bronze, out=.19)
    m.prism([(-25.7,-12), (-22.8,-15), (-11.7,-15), (-8.9,-12),
             (-8.9,2.4), (-2.4,2.4), (-2.4,16.4), (-23,16.4), (-25.7,13)],
            162.4, 165.2, metal("a49e92"))
    for x in (2, 9):
        for y in (-9, 0, 9):
            m.box(x, y, 162.4, 5, 7, .8, metal("aaa599"), bottom=False)
            if m.detail:
                m.column(x, y, 163.2, 2, .28, bronze, 12, cap="47494a")

    for sign, z, length in ((1, 38.7, 26.4), (-1, 39.2, 26.9)):
        y = .6 + sign * 19
        ledge = rectangle(-29.3 + length/2, y + sign*2.5, length, 5)
        m.prism(ledge, 0, z, stone, cap="858477")
        outer = m.walls(ledge)[2 if sign == 1 else 0]
        offices(m, outer, 8, 5 + sign, 0, 7, 11, step)
        outer.row(4, .3, 9.7, 5, pane)
        m.box(-17, y + sign*2.5, z, 21, 2.6, .45, "748755", bottom=False)

    # Glazed pavilions return around the central forecourt.
    for south, h in ((False, 7.5), (True, 7.6)):
        ring = [(-2.9,19.6), (15.7,19.6), (15.7,12.7), (23.9,12.7),
                (23.9,30.8), (-2.9,30.8)]
        if south:
            ring = [(-8.3,-29.6), (23.9,-29.6), (23.9,-12), (15.7,-12),
                    (15.7,-18.4), (-2.4,-18.4), (-2.4,-23.4), (-8.3,-23.4)]
        m.prism(ring, 0, h-1.5, glass("46606a"), cap=False)
        m.prism(ring, h-1.5, h, stone, cap="a3a195")
        for w in m.walls(ring):
            if max(w.a[0], w.b[0]) < 23 and abs(w.a[1]) < 25:
                continue
            count = round(w.length/3)
            for i in range(count):
                s = i*w.length/count
                w.panel(s, .1, .24, h-1.6, bronze, .1)
                if i % 3 == 1:
                    w.panel(s+w.length/count/2, .4, w.length/count-.35, 4.7, warm("776859"), .08)
            w.panel(w.length/2, h-2, w.length, .5, bronze, .12)
    if m.detail:
        for y in (-9.1, 9.9):
            m.column(16.55, y, .1, 1.45, 3.15, glass("526664"), 12)
            m.column(16.55, y, 3.25, 1.52, .23, bronze, 12)
        for y in (-3, 3.8):
            m.column(20.6, y, 1.55, .09, 2.1, bronze, 6)
            m.column(20.6, y, 3, .55, 1.45, "669346", 7, 1.13)
            m.column(20.6, y, 4.45, 1.13, 1.7, "83aa56", 7, .24)
    m.box(20.6, .4, .1, 2.7, 10, .65, stone)
    m.box(20.6, .4, .75, 3, 10.3, .2, stone, bottom=False)
    m.box(20.6, .4, .95, 2.2, 9.5, .6, "67814b", bottom=False)
