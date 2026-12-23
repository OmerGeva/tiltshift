"""Chanin Building, from the 41st Street wing to the fluted attic."""
from art import ashlar, brick, glass, metal, rectangle, window

PLACE = dict(name="Chanin Building", at=[-73.97662539, 40.75122391],
             angle=-29.06, group="tower", replace=[[-4, -8, 20, 20]],
             view=[0, 0, 115, 17.38, 51, -31], detail=52)

BUFF = brick("d6b690")
STONE = ashlar("edd5ad")
ROOF = "91877c"
BRONZE = metal("916744")
DARK = glass("44515b")
LIT = window("736960")


def occupied(side, bay, floor):
    value = side*197 + bay*137 + floor*311
    return (value*value//37 + value*13) % 19 < 3


def offices(m, ring, low, high, rows, level):
    m.prism(ring, low, high, BUFF, cap=ROOF)
    rise = (high-low)/rows
    for side, wall in enumerate(m.walls(ring)):
        if wall.length < 2.6:
            continue
        count = max(1, round((wall.length-1)/2.85))
        pitch = (wall.length-1)/count
        for i in range(count):
            s = .5+(i+.5)*pitch
            wall.panel(s, low+.14, pitch*.61, high-low-.52,
                       "af9177" if m.detail else "81766d", .055)
            for j in range(rows):
                on = occupied(side, i, level+j)
                if m.detail or on:
                    z = low+(j+.24)*rise
                    wall.panel(s, z, pitch*.55, rise*.54, LIT if on else DARK, .115)
                    if m.detail:
                        wall.panel(s, z, .095, rise*.54, "af9e87", .17)
        if m.detail:
            wall.panel(wall.length/2, high-.36, wall.length, .32, STONE, .09)


def shops(m, ring):
    m.prism(ring, 0, 22, STONE, cap=ROOF)
    for side, w in enumerate(m.walls(ring)):
        span = w.length
        w.panel(span/2, 0, span, 6.2, "383337", .06)
        w.panel(span/2, 6.2, span, 1.1, BRONZE, .08)
        w.panel(span/2, 16.5, span, 1, "bd9162", .08)
        n = max(1, round(span/5.55))
        step = span/n
        for i in range(n):
            s = (i+.5)*step
            entry = side in (0, 1, 2) and i == n//2
            w.panel(s, .4, step*.86, 5.46, LIT if entry else DARK, .14)
            w.panel(s, 7.3, step*.76, 9.2, BRONZE, .14)
            if entry:
                w.box(s, 5.3, step*.97, 1.8, .46, BRONZE, .8)
            for k in (-1, 0, 1):
                for j in range(2):
                    if m.detail or occupied(side, i, j):
                        w.panel(s+k*step*.232, 7.6+4.8*j, step*.21, 3.5,
                                LIT if occupied(side, i, j) else DARK, .21)
                if m.detail:
                    w.panel(s+k*step*.22, .4, .13, 5.46, BRONZE, .22)
            if m.detail:
                w.box(s, 16.6, step*.86, .45, .43, STONE, .09)
            for k in (-1, 1):
                w.panel(s+k*step*.23, 18.1, step*.25, 2.5, DARK, .12)


def crown(m):
    # Two combs of fins along the long elevations and three at each end.
    m.box(.2, -.6, 176, 14, 36.4, 4.3, STONE, top=ROOF, bottom=False)
    core = rectangle(.2, -.6, 7.8, 30)
    m.prism(core, 180.3, 189.2, "977557", cap=ROOF)
    for side, w in enumerate(m.walls(core)):
        n = 11 if side % 2 else 3
        pitch = (w.length-1.4)/(n-1)
        for i in range(n):
            s = .7+i*pitch
            w.box(s, 180.3, 1.32, 2.2, 8.9, STONE, .94)
            if m.detail:
                w.box(s, 185.6, 1.45, .48, 3.57, "e4bf88", 2.17)
                w.panel(s, 181, .56, 4.45, "c69a66", 2.11)
            if i < n-1:
                w.panel(s+pitch/2, 180.6, 1.04, 5.8, DARK, .1)
        for i in range(n):
            w.panel(.7+i*pitch, 176.6, 1.16, 2.9, DARK, 3.28 if side % 2 else 3.32)
    m.box(.15, 9.9, 189.2, 7.2, 8.4, 6.8, "625952", bottom=False)
    m.box(.1, -.65, 189.2, 5.8, 10, 1.6, ROOF, bottom=False)
    m.column(.15, 9.9, 196, .21, 10, metal("9a9286"), 6)
    if m.detail:
        for j in range(3):
            m.box(.15, 9.9, 191+j*1.75, 7.46, 8.65, .23, BRONZE)


def build(m):
    # West light court and shorter frontage along 42nd Street.
    west = [(-18.5, 29.8), (-18.5, 14.6), (-8.4, 14.6),
            (-8.4, -8.7), (-18.5, -8.7)]
    shops(m, [(-34.2, -29.8), (18.6, -29.8), (18.6, 29.8)] + west +
          [(-18.5, 5.5), (-29.6, 5.5), (-29.6, 2.5), (-34.2, 2.5)])
    offices(m, [(-34, -29.8), (18.6, -29.8), (18.6, -15), (14, -15),
                (14, 13.5), (18.6, 13.5), (18.6, 29.8)] + west +
            [(-34, -8.7)], 22, 55.2, 9, 4)
    offices(m, [(-34, -27), (14, -27), (14, 25), (-14, 25),
                (-14, 14.6), (-8.4, 14.6), (-8.4, -8.7), (-34, -8.7)],
            55.2, 67.3, 3, 13)
    offices(m, [(-34, -19.8), (-26, -19.8), (-26, -22), (10.7, -22),
                (10.7, -15.7), (14, -15.7), (14, 14.4), (10.7, 14.4),
                (10.7, 24.4), (-9.7, 24.4), (-9.7, 14.6), (-8.4, 14.6),
                (-8.4, -8.7), (-34, -8.7)], 67.3, 83.5, 5, 16)
    offices(m, [(-26, -20.1), (8.6, -20.1), (8.6, -9.8), (10.6, -9.8),
                (10.6, 8.6), (8.6, 8.6), (8.6, 19), (-7.9, 19),
                (-7.9, -8.8), (-26, -8.8)], 83.5, 96.9, 4, 21)
    shaft = rectangle(.35, -.55, 16.5, 39.1)
    offices(m, shaft, 96.9, 176, 23, 25)
    for x, y in shaft:
        m.box(x, y, 97, .79, .79, 77.4, STONE, bottom=False)
        if m.detail:
            m.box(x, y, 171.8, 1.05, 1.05, 2.3, "c79e71")
    crown(m)
