"""Bahamas House, 231 East 46th Street. Local -Y faces the street."""
from art import ashlar, glass, lit, metal, rectangle, warm, window

PLACE = dict(name="Bahamas House", at=[-73.97105055, 40.75292593], angle=-29.07,
             group="building", view=[0, -9, 9, 20.3, 27, 24], detail=70,
             anchor=[0, -8, 21], replace=[[0, 0, 5, 9]])

granite = ashlar("a98678")
polished = "b8968a"
stucco = "bfb4a6"
mauve = "b58f8c"
party = "a89a8b"
membrane = "a3a4a1"
steel = metal("aeb0ae")
pane = glass("3c4a56")
FRONT, REAR = -14.77, 6.52    # main block, 21.3 m deep
WEST, EAST = -4.16, 4.15
ROOF = 15.7
FLOORS = (5.15, 7.85, 10.55, 13.25)


def opening(m, wall, s, z, w, h, frame, light=None):
    """One framed window. Lit rooms stay identical at both scales."""
    if m.detail:
        wall.panel(s, z-.12, w+.3, h+.24, frame, .04)
    wall.panel(s, z, w, h, light or pane, .09)
    if m.detail:
        wall.box(s, z-.2, w+.36, .2, .1, stucco, .08)


def entrance(m, front):
    """Raised doors in a granite recess, framed by a two-column portico."""
    y = FRONT
    for x in (-1.55, 1.55):
        m.box(x, y-.42, 0, .66, .84, 1.02, granite, bottom=False)
        if m.detail:
            m.box(x, y-.42, 1.02, .58, .58, .12, polished, bottom=False)
            m.column(x, y-.42, 1.14, .21, 2.02, polished, 12, cap=False)
            m.column(x, y-.42, 3.02, .27, .14, polished, 12, cap=False)
        else:
            m.box(x, y-.42, 1.02, .4, .4, 2.14, polished, top=False, bottom=False)
    m.box(0, y-.4, 3.16, 3.9, .96, .14, polished)
    m.box(0, y-.36, 3.3, 3.62, .72, 1.14, granite, top=False, bottom=False)
    m.box(0, y-.4, 4.44, 3.86, .88, .24, polished)
    # Four treads rise into the recess.
    for i in range(4 if m.detail else 1):
        depth = 1.62 - i*.3 if m.detail else 1.2
        m.box(0, y+.9-depth/2, i*.18 if m.detail else 0, 2.4 if i < 2 else 1.98,
              depth, .18 if m.detail else .72, polished, bottom=False)
    door = m.wall((-1, y+.9), (1, y+.9))
    door.panel(1, .72, 1.9, 2.38, steel, .02)
    for s in (.56, 1.44):
        if m.detail:
            for j in range(3):
                door.panel(s, .9+j*.7, .58, .63, warm("80705c"), .05)
        else:
            door.panel(s, .9, .58, 2.03, warm("80705c"), .05)
    if m.detail:
        for x in (-.9, .9):
            m.rail([(x, y-.62, .1), (x, y-.62, 1.12), (x, y-.45, 1.25),
                    (x, y+.2, 1.65), (x, y+.2, .72)], .025, steel, 5)
    # Paired cylindrical sconces, visible in the entrance photograph.
    for x in (-2.35, 2.35):
        m.box(x, y-.12, 2.45, .24, .2, .58, lit("ffe2b4"), bottom=False)
        if m.detail:
            for z in (2.37, 3.03):
                m.box(x, y-.13, z, .3, .26, .1, steel)
            m.light(x, y-.5, 2.6, 2.3, "ffd49a")


def facade(m, front):
    mid = front.length/2
    # Granite base courses flank the portico.
    for x in (-3.03, 3.02):
        width = 2.26
        m.box(x, FRONT-.04, .92, width, .16, .13, polished)
        m.box(x, FRONT-.05, 4.22, width, .2, .22, polished)
        if m.detail:
            for z in (1.75, 2.6, 3.45):
                front.panel(mid+x, z, width, .025, "76594f", .025)
    for floor, z in enumerate(FLOORS):
        # A broad middle bay and two slim outer bays.
        occupied = {(0, 1), (2, 0), (2, 3), (3, 2)}
        front.panel(mid, z-.25, 3.5, 2.5, mauve, .03)
        for i, x in enumerate((-1.08, 0, 1.08)):
            key = (floor, i+1)
            light = window("7c7467") if key in occupied else None
            front.panel(mid+x, z, .96, 1.85, light or pane, .09)
        if m.detail:
            front.box(mid, z-.28, 3.6, .24, .12, stucco, .1)
            front.panel(mid, z+1.27, 3.12, .06, mauve, .13)
        for i, x in ((0, -3.02), (4, 3.02)):
            light = window("766f64") if (floor, i) in occupied else None
            opening(m, front, mid+x, z, .98, 1.85, mauve, light)


def build(m):
    y = FRONT
    base = [(WEST, y), (-1.05, y), (-1.05, y+.9), (1.05, y+.9), (1.05, y),
            (EAST, y), (EAST, REAR), (WEST, REAR)]
    main = [(WEST, y), (EAST, y), (EAST, REAR), (WEST, REAR)]
    # Only the short street return and the light court can show the side walls.
    m.prism(base, 0, 3.2, granite, cap=False)
    m.prism(main, 3.2, 4.44, granite, cap=False)
    m.prism(main, 4.44, ROOF, stucco, cap=membrane)
    front, east, rear, west = m.walls(main)
    facade(m, front)
    entrance(m, front)

    # Lidar finds the roof edge projecting over the street.
    m.box(0, y-.24, 15.55, 8.31, .5, .22, stucco)
    m.box(0, y-.32, 15.77, 8.31, .92, .4, stucco)
    for x in (WEST+.13, EAST-.13):
        m.box(x, (y+.14+REAR)/2, ROOF, .26, REAR-y-.14, .32, party, bottom=False)
    m.box(0, REAR-.13, ROOF, 7.78, .26, .32, party, bottom=False)

    # Light court beside the neighbouring apartments.
    for floor, z in enumerate(FLOORS):
        for i, s in enumerate((11.1, 14.2)):
            opening(m, east, s, z, .95, 1.5, party,
                    window("6f695f") if (floor, i) in ((1, 0), (3, 1)) else None)

    # The two rear terraces step down into the block.
    m.prism([(WEST+1.32, REAR), (EAST, REAR), (EAST, 10.8), (WEST+1.32, 10.8)],
            0, 7.05, party, cap=membrane)
    m.prism([(WEST+1.32, 10.8), (EAST, 10.8), (EAST, 14.76), (WEST+1.32, 14.76)],
            0, 5, party, cap="979893")
    step = m.wall((EAST, 10.8), (WEST+1.32, 10.8))
    back = m.wall((EAST, 14.76), (WEST+1.32, 14.76))
    for i in range(3):
        for floor, z in enumerate(FLOORS[1:]):
            opening(m, rear, 1.45+i*2.7, z, 1.25, 1.65, party,
                    window("776f63") if (floor, i) in ((0, 2), (2, 1)) else None)
        opening(m, back, 1.2+i*2.3, 1.1, 1.3, 1.9, party)
    if m.detail:
        step.box(step.length/2, 7.05, step.length, .18, .3, party, -.09)
        back.box(back.length/2, 5, back.length, .18, .3, party, -.09)
        # Low equipment on the rear extension, from scattered lidar returns.
        m.box(.9, 12.6, 5, 2.5, 1.7, .68, metal("92938d"), bottom=False)

    # Surveyed stair housing, its low lobby and the forward plant enclosure.
    m.box(-.9, -.2, ROOF, 3.3, 4, 4.9, "c4bcae", bottom=False)
    m.box(-.5, -2.7, ROOF, 2.1, 1, 1.72, "b2aba0", bottom=False)
    m.box(-1, -7.8, ROOF, 3, 3.1, 2.55, "aaa79f", bottom=False)
    if m.detail:
        m.box(-.9, -.2, 20.6, 3.46, 4.16, .12, "95928a")
        hut = m.wall((-1.55, -3.2), (.55, -3.2))
        hut.panel(1.05, ROOF+.05, .85, 1.55, metal("69706f"), .04)
        plant = m.wall((-2.5, -9.35), (.5, -9.35))
        for j in range(5):
            plant.panel(1.5, ROOF+.5+j*.35, 2.5, .12, "777a77", .03)
        for x, yy in ((2.2, -.8), (3, -2.4)):
            m.column(x, yy, ROOF, .34, .5, steel, 12, cap="555b5b")
        # Narrow roofing strips cross the front part of the roof.
        for j in range(6):
            m.box(0, -13.7+j*.7, ROOF, 7.6, .05, .015, "969792", bottom=False)
