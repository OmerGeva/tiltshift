"""1166 Avenue of the Americas, viewed from the east."""
from art import glass, metal, window, warm

PLACE = dict(name="1166 Avenue of the Americas", group="building",
             at=[-73.98200504, 40.75688612], angle=-28.78,
             view=[0, 0, 91, 17.55, 54, 283], detail=57,
             replace=[[0, 0, 53, 53]])

FRAME = metal("888d91")
TRIM = metal("c4c5c1")
VENT = metal("273642")
PANE = glass("496880")
ROOM = [window("587488"), window("708797"), warm("697c86")]


def facade(m, wall, side):
    pitch = 166 / 43
    for floor in range(43):
        z = 8 + floor * pitch
        wall.panel(27, z, 54, 1.23, FRAME, .08)
        if m.detail:
            wall.panel(27, z + 1.08, 54, .15, metal("616b75"), .12)
        for bay in range(18):
            x = 1.5 + 3 * bay
            if floor in (6, 29) and 3 <= bay < 15:
                wall.panel(x, z + 1.23, 3, pitch - 1.23, VENT, .1)
                if m.detail:
                    for j in range(4):
                        wall.panel(x, z + 1.6 + j * .52, 2.6, .09, FRAME, .15)
                continue
            # Paired offices share a tenant, with occasional single rooms.
            key = (floor * 379 + side * 719 + bay // 2 * 97) ** 3 % 997
            if key < 97 or (key + bay * 31) % 37 == 0:
                wall.panel(x, z + 1.23, 2.48, pitch - 1.23, ROOM[key % 3], .1)
            elif m.detail and key % 4 == 0:
                wall.panel(x, z + 1.23, 2.48, pitch - 1.23, glass("56748a"), .1)
    for i in range(1, 18):
        if m.detail:
            wall.box(i * 3, 8, .52, .24, 166, FRAME, .13)
        else:
            wall.panel(i * 3, 8, .52, 166, FRAME, .2)


def build(m):
    m.box(0, 0, -.6, 51, 51, 8.6, glass("395361"), top=False)
    m.box(0, 0, 8, 54, 54, 166, PANE, top=False)
    ring = [(-27, -27), (27, -27), (27, 27), (-27, 27)]
    for side, wall in enumerate(m.walls(ring)):
        facade(m, wall, side)
        for i in range(9):
            wall.box(3 + i * 6, -.35, .85, 1.6, 8.35, FRAME, -.72)
        if m.detail:
            for i in range(17):
                wall.box(3 + 3 * i, 0, .13, .18, 8, TRIM, -1.43)
            wall.box(27, 4.6, 51, .2, .18, TRIM, -1.4)
    for x, y in ring:
        m.box(x, y, 8, .48, .48, 166, FRAME)
    # West lobby doors and projecting illuminated soffit.
    for y in (-9, 9):
        m.box(-26, y, 0, 2.4, 2, 8, VENT)
    for y in range(-6, 7, 3):
        m.box(-25.66, y, .08, .16, 2.72, 4.3, window("97b5bc"))
    m.box(-29, 0, 5.1, 7, 20, .56, TRIM)
    if m.detail:
        for y in range(-8, 9, 4):
            m.box(-30, y, 5, 3.9, 3.65, .11, warm("e9e4cf"))

    m.box(0, 0, 174, 54.44, 54.44, .4, FRAME, top="aab0af")
    m.box(-2.1, -.65, 174.4, 18.2, 21.85, 8.4, metal("777f83"), top="bfc2bd")
    if m.detail:
        for wall in m.walls(ring):
            wall.box(27, 174.4, 54, .3, .7, TRIM)
        for x in (-11.24, 7.04):
            for y in (-7, -.65, 5.7):
                m.box(x, y, 175.5, .16, 5.6, 5.8, VENT)
                for j in range(7):
                    m.box(x, y, 176 + j * .75, .27, 5.6, .14, FRAME)
        for y in (-7, 0, 7):
            m.box(12, y, 174.4, 5, 5, 1.4, TRIM)
            m.column(12, y, 175.8, 2, .26, VENT, 16)
