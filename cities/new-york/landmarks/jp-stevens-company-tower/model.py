"""J.P. Stevens Company Tower, with the avenue on local +X."""
from art import glass, metal, window, rectangle

PLACE = dict(name="J.P. Stevens Company Tower", at=[-73.9824216, 40.7578796],
             angle=-28.99, group="tower", view=[0, 0, 88, 17.45, 52, -92],
             anchor=[0, 0, 171.3], detail=95, replace=[[-2.85, -.9, 8, 8]])

STONE = "eee9de"
FRAME = metal("687778")
DARK = metal("283639")


def facade(m, wall, side, bays):
    span = wall.length / bays
    for i in range(1, bays):
        wall.box(i*span, 0, 1.17, 1.26, 168, STONE, .08)
    # Office rows share a continuous dark spandrel. The same rooms stay
    # occupied at either scale, even when the thin sash bars drop out.
    for floor in range(41):
        z = 9.55 + floor * 3.8
        wall.panel(wall.length/2, z, wall.length, 2.54,
                   glass(("345260", "385561", "304c57")[floor % 3]), .06)
        for bay in range(bays):
            seed = (floor*137 + bay*83 + side*271 + 11)**2 % 991
            if seed % 10 < 3:
                panes = 2 + seed % 3
                step = (span-1.2)/6
                start = (seed//11) % (7-panes)
                s = span*bay + .6 + step*(start+panes/2)
                wall.panel(s, z, panes*step-.12, 2.51,
                           window(("8b9994", "71898e", "587681")[seed % 3]), .13)
    if m.detail:
        for bay in range(bays):
            for j in range(1, 6):
                wall.panel(bay*span+.6+j*(span-1.2)/6, 9, .105, 156.5, FRAME, .2)
        for j in range(7):
            wall.panel(wall.length/2, 165.55+j*.28, wall.length, .1, FRAME, .1)
    wall.panel(wall.length/2, 167.35, wall.length, .45, STONE, .1)


def build(m):
    # Inset shopfront behind the free-standing piers.
    m.box(0, 0, 0, 37, 47.8, 9, glass("46626a"), top=False)
    for wall in m.walls(rectangle(0, 0, 37, 47.8)):
        n = round(wall.length/2)
        for i in range(n):
            if i % 4 in (1, 2):
                wall.panel((i+.5)*wall.length/n, .55, wall.length/n-.16,
                           5.7, window("799999"), .08)
            if m.detail:
                wall.box(i*wall.length/n, 0, .13, .16, 9, FRAME)
        wall.box(wall.length/2, 6.4, wall.length, .24, .32, DARK)
    m.box(0, 0, 9, 40, 50.8, 158.8, DARK, top=False)
    for x in (-20, 20):
        for y in (-25.4, 25.4):
            m.box(x, y, 0, 1.53, 1.53, 168, STONE)
    for i, wall in enumerate(m.walls(rectangle(0, 0, 40, 50.8))):
        facade(m, wall, i, 6 if wall.length > 45 else 5)

    m.box(21.5, 5.85, 6.7, 6.1, 22.8, .55, STONE)
    m.box(21.5, 5.85, 7.25, 5.9, 22.6, .15, FRAME)
    if m.detail:
        for y in (-2, 2, 6, 10, 14):
            m.box(19, y, 0, 1, 3.6, 4, glass("729395"))
            m.box(19.5, y, 0, .15, .14, 4, FRAME)
            m.box(19, y, 4, 1.2, 3.7, .22, DARK)
    m.box(-27.8, -8.56, 0, 15.6, 15.25, 8.9, "93918a", top=FRAME)

    # Recess the plant court into the main roof.
    court = rectangle(0, 5.575, 30.2, 5.85)[::-1]
    m.cap(rectangle(0, 0, 40, 50.8), 167.8, "8b8c86", holes=[court])
    m.sides(court, 163.3, court, 167.8, "8b8c86")
    m.cap(court[::-1], 163.3, DARK)
    m.box(0, -3.65, 167.8, 18.4, 12.6, 3.5, "999c96", top="c4c2b6", bottom=False)
    if m.detail:
        for x in (-11, -5.5, 0, 5.5, 11):
            m.box(x, 5.5, 163.3, 4.9, 4.8, 3.8, FRAME)
            m.column(x, 5.5, 167.1, 1.9, .48, DARK, 12)
            m.column(x, 5.5, 167.58, .54, .18, FRAME, 8)
        for x in (-6, 0, 6):
            m.box(x, -5, 171.3, 4, 6, .25, FRAME)
