"""Sixth Avenue office slab and stepped cross-street wing."""
from art import glass, metal, rectangle, warm, window

PLACE = dict(name="UBS Building", at=[-73.98020792, 40.76104105], angle=-29.07,
             group="tower", detail=90, view=[-10, 0, 92, 17.6, 39, -106],
             anchor=[0, 0, 165.4], replace=[[-36.3, -.4, 8, 8]])

STEEL = metal("b4bdc0")
FRAME = metal("7d8a93")
MULLION = metal("8f9ba2")
PIER = metal("8794a0")
BRONZE = metal("94774d")
BLACK = metal("222b38")
SPANDREL = metal("232a36")
PALE = "d3d4cf"
GRAVEL = "918d87"
TERRACE = "83888c"

BASE, FLOOR = 8, (160.9-8)/39


def facade(m, wall, seed, floors, bays, top, first=0, foot=BASE, vents=()):
    """Pale slab band, black spandrel and window on one shared floor grid.

    Every structural bay holds five equal panes. foot hides anything below
    an adjoining terrace. Occupied rooms are short runs inside one bay.
    """
    length = wall.length
    pane = length/bays/5
    mid = length/2
    for level in range(first, first+floors):
        z = BASE + FLOOR*level
        if level in vents:
            if m.detail:
                for j in (1, 2):
                    wall.panel(mid, z+FLOOR*j/3, length, .08, FRAME, .07)
            continue
        if z+.55 > foot:
            wall.panel(mid, z, length, .55, STEEL, .1)
        wall.panel(mid, z+1.6, length, FLOOR-1.6,
                   glass(("4f6d7b", "567482")[(level*5+seed) % 3 == 0]), .06)
        for bay in range(bays):
            key = level*293 + bay*73 + seed*131
            h = (key*key*31 + 19*key) % 997
            if h < 330:
                run = 2 + h % 4
                start = (h//4) % (6-run)
                light = warm("60757e") if h % 5 == 0 else window("60757e")
                wall.panel((bay*5+start+run/2)*pane, z+1.68, run*pane-.16,
                           FLOOR-1.78, light, .12)
    # Coping closes the last floor against the surveyed roof.
    end = BASE + FLOOR*(first+floors)
    wall.panel(mid, end-.3, length, top-end+.3, STEEL, .11)
    for i in range(bays*5+1):
        s = .09 + (length-.18)*i/(bays*5)
        if m.detail:
            wall.box(s, foot, .1, .16, top-foot, MULLION, .13)
        elif i % 5 == 0:
            wall.panel(s, foot, .24, top-foot, MULLION, .2)


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .35, FRAME, 16 if m.detail else 8, cap=BLACK)
    if m.detail:
        for turn in (0, 1.5708):
            m.box(x, y, z+.37, 2*r, .16, .08, STEEL, turn, bottom=False)
        m.column(x, y, z+.37, r*.2, .16, STEEL, 8)


def ground(m):
    # The avenue lobby sits deep behind a single row of square piers.
    lobby = rectangle(-2.4, 0, 45.9, 33)
    m.prism(lobby, -1, 6.9, glass("3d5660"), cap=False)
    for side, wall in enumerate(m.walls(lobby)[:3]):
        n = 6
        step = wall.length/n
        for i in range(n):
            if (i+side) % 3 != 1:
                wall.panel((i+.5)*step, .3, step-.5, 5.9, warm("86745c"), .07)
            if m.detail:
                for j in range(4):
                    wall.box((i+j/4)*step, 0, .12, .16, 6.9, BRONZE, .12)
                wall.panel((i+.5)*step, 2.9, step, .14, BRONZE, .16)
    for side, wall in enumerate(m.walls(rectangle(0, 0, 49.2, 42.5))):
        n = (7, 6)[side % 2]
        for i in range(n):
            wall.box(wall.length*i/n, -1, 1.1, 1.1, 7.9, PIER, top=False)
    m.box(0, 0, 6.9, 50.7, 44, 1.1, STEEL, top=False)

    # A shallower glazed base carries the slab line around the wing.
    base = rectangle(-61.95, -.64, 59.4, 51.6)
    m.prism(base, -1, 6.9, glass("3d5660"), cap=False)
    for side, wall in enumerate(m.walls(base)):
        if side in (1, 3):
            continue
        for i in range(9):
            s = .55 + (wall.length-1.1)*i/8
            wall.box(s, -1, 1.1, 1.1, 7.9, PIER, .7, top=False)
            if i < 8 and i % 3 == 1:
                wall.panel(s+3.65, .4, 5.4, 4.6, warm("7b7060"), .07)
            if m.detail and i < 8:
                for j in range(1, 4):
                    wall.box(s+j*1.82, 0, .12, .14, 6.9, FRAME, .1)
    m.box(-61.95, -.64, 6.9, 59.4, 54.25, 1.1, STEEL, top=False)
    m.box(-28.8, -.45, -1, 6.9, 36, 9, glass("3d5660"), top=False)


def tower(m):
    plan = rectangle(0, 0, 50.7, 44)
    well = [(-22.3, -19.9), (22.3, -19.9), (22.3, -7.5), (-22.3, -7.5)]
    m.prism(plan, 8, 160.9, SPANDREL, cap=False)
    for side, wall in enumerate(m.walls(plan)):
        facade(m, wall, 2+side*7, 39, (7, 6)[side % 2], 160.9, vents=(13, 37, 38))

    # Pale deck cut by the sunken cooling trench beside 51st Street.
    m.cap(plan, 160.9, PALE, [well])
    m.sides(well[::-1], 156.9, well[::-1], 160.9, "59636b")
    m.cap(well, 156.9, "59636b")
    m.box(0, -13.7, 156.9, 40.5, 8.4, 3.2, FRAME, top="d9dcda", bottom=False)
    for x in (-15, -5, 5, 15):
        fan(m, x, -13.7, 160.1, 3.15)
    for y in (-21.8, 21.8):
        m.box(0, y, 160.9, 50.7, .4, 1.1, STEEL, bottom=False)
    for x in (-25.15, 25.15):
        m.box(x, 0, 160.9, .4, 43.2, 1.1, STEEL, bottom=False)

    m.prism([(-4, -.8), (-.9, -.8), (-.9, -7.2), (6.5, -7.2),
             (6.5, 6.6), (-4, 6.6)], 160.9, 165.4, "aeb3b2", cap="dedfda")
    m.box(-16, 3, 160.9, 3, 6.8, 3.3, "a6abab", top="dedfda", bottom=False)
    m.box(17.4, 2.5, 160.9, 2.3, 10.5, 1.8, FRAME, top="6d767b", bottom=False)
    if m.detail:
        for x, y in ((2, 13.5), (9.5, 10.5), (-8.7, -3.8)):
            m.box(x, y, 160.9, 1.5, 1.5, .9, FRAME, bottom=False)
        for y in (-1, 2.5, 6):
            m.box(17.4, y, 162.7, 1.5, 1.8, .5, BLACK, bottom=False)


def wing(m):
    lower = rectangle(-61.95, -.64, 59.4, 54.25)
    spine = rectangle(-58.5, -.45, 66.3, 36)
    m.prism(lower, 8, 44.4, SPANDREL, cap=TERRACE)
    for side, wall in enumerate(m.walls(lower)[:3]):
        facade(m, wall, 31+side*5, 9, (8, 7, 8)[side], 44.4)
    link = rectangle(-28.8, -.45, 6.9, 36)
    m.sides(link, 8, link, 44.4, SPANDREL)
    m.prism(spine, 44.4, 63.9, SPANDREL, cap=GRAVEL)
    for side, wall in enumerate(m.walls(spine)):
        if side != 1:
            facade(m, wall, 53+side*5, 5, (9, 0, 9, 5)[side], 63.9, 9, 44.4, (13,))
        if side % 2 == 0:
            facade(m, m.walls(link)[side], 71+side, 9, 1, 44.4)
    for y in (-18.25, 17.35):
        m.box(-58.5, y, 63.9, 66.3, .4, .7, STEEL, bottom=False)
    m.box(-91.45, -.45, 63.9, .4, 35.2, .7, STEEL, bottom=False)
    for y in (-27.57, 26.29):
        m.box(-61.95, y, 44.4, 59.4, .4, .7, STEEL, bottom=False)

    # Plant follows the overhead photo: three long housings, four units,
    # an open pipe frame and a three-fan cooler nearest the tower.
    for x in (-75, -68.7, -62.4):
        m.box(x, -1.5, 63.9, 4.7, 14.5, 2.6, "68737a", top="7b8488", bottom=False)
    for x in (-70.5, -66, -61.5, -57):
        m.box(x, 10, 63.9, 3, 3, 2.2, FRAME, top="a4abad", bottom=False)
    m.box(-38, -4, 63.9, 10.5, 4.6, 2.3, FRAME, top="b3b9b9", bottom=False)
    for x in (-41.3, -38, -34.7):
        fan(m, x, -4, 66.2, 1.35)
    m.box(-49, 8.6, 63.9, 6, 3.2, 2, FRAME, top="8d9699", bottom=False)
    if m.detail:
        for x in (-56, -52, -48):
            m.box(x, -4, 66.5, .3, 10, .3, STEEL)
            for y in (-8.8, .8):
                m.box(x, y, 63.9, .3, .3, 2.6, STEEL, top=False, bottom=False)
        for y in (-8.8, .8):
            m.box(-52, y, 66.8, 8.3, .3, .3, STEEL)
        m.box(-52, -4, 63.9, 6.4, 7, 1.1, "6d6660", bottom=False)


def build(m):
    ground(m)
    tower(m)
    wing(m)
