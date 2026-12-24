"""Burlington House. The short east elevation faces Sixth Avenue."""
from art import glass, metal, window, lit

PLACE = dict(name="Burlington House", at=[-73.97905494, 40.76300798],
             angle=-28.88, group="building", view=[0, 0, 99, 17.05, 49, 9],
             detail=75, replace=[[0, 0, 62, 46]])

INK = metal("242934")
STEEL = metal("596471")
EDGE = metal("a4afba")


def facade(wall, side, bays, detail):
    mid = wall.length / 2
    pitch = (wall.length - .8) / bays
    story = 188 / 48
    for floor in range(48):
        z = 7 + story * floor
        wall.panel(mid, z, wall.length, .79, INK, .06)
        if detail:
            wall.panel(mid, z + .85, wall.length, .09, STEEL, .08)
        for bay in range(bays):
            # A few occupied rooms per elevation, with independent blinds.
            seed = (side * 512 + floor * 10 + bay + 1) * 2654435761
            code = (seed ^ (seed >> 13)) % 113
            if code < 17:
                x = .4 + pitch * (bay + .5)
                wall.panel(x, z + 1, pitch - .8, 2.45,
                           window("556877" if code < 10 else "445465"), .12)

    for i in range(bays + 1):
        x = .4 + pitch * i
        wall.box(x, 7, .75, .74, 188.9, INK, .23)
        wall.panel(x, 7, .2, 188.9, EDGE, .63)
        if detail and i < bays:
            for j in range(1, 5):
                wall.box(x + pitch*j/5, 7, .11, .24, 188, STEEL, .13)
        if i % 2 == 0:
            wall.box(x, 0, 1.05, 1.1, 7, "cac9c3", -.36)
    if detail:
        for i in range(bays * 3):
            wall.box(.4 + i*pitch/3, .5, .1, .16, 6.4, STEEL, -1.13)


def build(m):
    m.box(0, 0, 0, 65, 49, .65, "aba9a6")
    m.box(0, 0, .65, 62.2, 46.1, 6.35, glass("668298"))
    m.box(0, 0, 7, 64.6, 48.5, 188, glass("36495b"), top=False)
    ring = [(-32.3, -24.25), (32.3, -24.25), (32.3, 24.25), (-32.3, 24.25)]
    for side, wall in enumerate(m.walls(ring)):
        facade(wall, side, 8 if side % 2 else 10, m.detail)

    # Avenue portico, thin illuminated soffit and shallow stair.
    for i in range(5):
        m.box(40.55 - i*.9, 0, 0, .9, 24, .13*(i+1), "d5d3ce")
    m.box(34.5, 0, 0, 4, 24, .65, "d5d3ce")
    m.box(34, 0, 6.5, 6, 21, .44, EDGE)
    m.box(36.8, 0, 6.36, .22, 20, .14, lit("ffe3af"))
    for y in (-9, -3, 3, 9):
        m.column(35.6, y, .65, .22, 5.85, EDGE, 8)
    if m.detail:
        for y in (-6, 0, 6):
            m.box(31.5, y, .65, .66, 3.5, 3.8, glass("94b3bf"))
            m.box(31.5, y, 4.45, .8, 3.7, .19, EDGE)
            m.light(34, y, 5.8, 7, "ffd9a4", False)

    m.box(0, 0, 195, 64.7, 48.6, 1.11, INK, top="82878a")
    m.box(-3, 0, 196.11, 32, 18, 3.6, STEEL, top="a4aaab")
    m.box(-3, 0, 199.71, 32.4, 18.4, .3, EDGE)
    if m.detail:
        for x in (-13, -3, 7):
            for y in (-4, 4):
                m.column(x, y, 200.01, 3, .55, STEEL, 12)
                m.column(x, y, 200.56, 2.6, .09, INK, 12)
