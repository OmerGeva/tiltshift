"""Perry Brooks Building · Austin, Texas.

A twelve-storey office slab on 8th Street. A garage runs south along Brazos,
with two glazed office floors on its street side and open parking behind.
"""
from art import ashlar, curtain, glass, lit, metal, rectangle, window

PLACE = {'name': 'Perry Brooks Building',
 'at': [-97.7413158, 30.2692072],
 'angle': -17.5,
 'group': 'building',
 'order': 140,
 'view': [6, 8, 15, 18.6, 43, -128],
 'detail': 67,
 'replace': [[0, 0, 4, 4]],
 'anchor': [6, 34.8, 47.6]}

# Local plan edges, in metres. Y runs toward 8th Street.
WEST, SPLIT, EAST = -24.6, -.6, 24.5
SOUTH, JOIN, NORTH = -42.5, 27.2, 42.5
TOWER = -12.4
FOOT = -4.2
DECKS = (6.4, 9.75, 13.1, 16.4)
OFFICE, ROOF = 19.75, 27.2
BASE, TOP = 6.7, 41.35

PANEL = ashlar("d2ccc0")
CONCRETE = "cfc8b9"
GRANITE = "3b3b3f"
SHADE = "3a3a3a"
PANE = glass("5f86a3")
DARK = glass("48606f")
FRAME = metal("c4c8c6")


def occupied(i, j, seed):
    """A fixed scatter of rooms in use. Most stay dark."""
    return (i*37+j*61+i*j*13+seed*29) % 17 < 3


def rect(a, b, c, d):
    return rectangle((a+c)/2, (b+d)/2, c-a, d-b)


def block(m, a, b, c, d, z, top, paint, cap=None):
    m.prism(rect(a, b, c, d), z, top, paint, cap)


def parapet(m, a, b, c, d, z, h, paint, open_side=None, t=.3):
    """Upstand inside the roof edge. Skip a side shared with a taller block."""
    runs = {'s': (a, b, c, b+t), 'n': (a, d-t, c, d),
            'w': (a, b+t, a+t, d-t), 'e': (c-t, b+t, c, d-t)}
    for k, (p, q, r, s) in runs.items():
        if k not in (open_side or ''):
            m.box((p+r)/2, (q+s)/2, z, r-p, s-q, h, paint, bottom=False)


def tower(m):
    block(m, TOWER, JOIN, EAST, NORTH, FOOT, BASE, GRANITE, False)
    block(m, TOWER, JOIN, EAST, NORTH, BASE, TOP, PANEL, "e3e1da")
    parapet(m, TOWER, JOIN, EAST, NORTH, TOP, .5, CONCRETE)
    south, east, north, west = m.walls(rect(TOWER, JOIN, EAST, NORTH))
    rise = (TOP-BASE)/11
    n = 6
    step = north.length/n
    # Five broad openings a floor on 8th Street, then one bay glazed to full height.
    # The two upper floors read as one band.
    for i in range(9):
        z = BASE+i*rise+.72
        for j in range(n-1):
            s = (j+.5)*step
            wide = step-.95
            tint = window("62777f") if occupied(i, j, 1) else DARK
            if j == 0:
                north.panel(s+.45, z, wide-.9, 1.95, tint, .06)
                north.panel(s-wide/2+.4, z, .8, 1.95, "a6a49d", .06)
            else:
                north.panel(s, z, wide, 1.95, tint, .06)
            if m.detail:
                for k in (-1, 0, 1):
                    north.panel(s+k*wide/4+(.45 if j == 0 else 0), z, .08, 1.95, FRAME, .1)
                north.box(s, z-.12, wide+.12, .16, .12, "dcd6ca", .08)
    low, high = BASE+9*rise+.55, TOP-.5
    north.panel(north.length/2, low, north.length-.75, high-low, PANE, .06)
    strip = (n-.5)*step
    north.panel(strip, BASE+.4, step-.55, low-BASE-.4, PANE, .06)
    for i in range(9):
        if i % 4 == 1:
            north.panel(strip+.9, BASE+i*rise+.72, step*.36, 1.95, window("62777f"), .09)
        if m.detail:
            north.panel(strip, BASE+i*rise+.2, step-.55, .3, metal("a9b5ba"), .1)
    if m.detail:
        for k in (-1, 0, 1):
            north.panel(strip+k*step*.23, BASE+.4, .09, low-BASE-.4, FRAME, .13)
    for i in (9, 10):
        z = BASE+i*rise+.75
        for j in range(n):
            if occupied(i, j, 1):
                north.panel((j+.5)*step+.4, z, step*.42, 1.95, window("62777f"), .09)
    north.panel(north.length/2, BASE+10*rise-.3, north.length-.75, .8, metal("a9b5ba"), .1)
    if m.detail:
        for j in range(1, n*4):
            north.panel(j*step/4, low, .09, high-low, FRAME, .13)
    # Openings above the garage follow the same rhythm. This side is an estimate.
    for i in range(3, 11):
        z = BASE+i*rise+.82
        for j in range(n):
            s = (j+.5)*step
            if 6 < s < 14 or (s > 14 and z < ROOF+1.4):
                continue
            tint = window("62777f") if occupied(i, j, 5) else DARK
            south.panel(s, z, step-.9, 1.72, tint, .06)
    # Tall shopfronts between the granite piers, stepping down with 8th Street.
    for j in range(n):
        s = (j+.5)*step
        floor = 2-3*(j+.5)/n
        north.panel(s, floor, step-1.15, 5.7-floor, window("7d705e") if j in (1, 3) else DARK, .07)
        if m.detail:
            north.panel(s, floor, .1, 5.7-floor, FRAME, .11)
            north.panel(s, 4.4, step-1.15, .1, FRAME, .11)
    north.box(north.length/2, BASE-.12, north.length, .2, .3, CONCRETE, .1)
    # Brazos entrance below a thin suspended canopy.
    east.panel(4.1, 1.5, 5.2, 3.6, window("8d7c63"), .06)
    east.box(4.1, 5.2, 7, 1.9, .24, "ece9e1", .95)
    if m.detail:
        for s in (2.35, 4.1, 5.85):
            east.panel(s, 1.5, .1, 3.6, FRAME, .1)
        for s in (1.4, 4.1, 6.8):
            m.beam(east.pt(s, 5.4, 1.7), east.pt(s, 7.1, .05), .045, FRAME, 4)
    m.light(*east.xy(4.1, 1.8), 4.7, 4, "ffce8e")

    # Roof rooms, east to west, and the stair and lift shaft on the south wall.
    block(m, 11.7, 28.5, 19, 38.2, TOP, 47.25, PANEL, "dcdad3")
    block(m, 19, 28.5, 21.5, 35.4, TOP, 44.5, CONCRETE, "d8d6cf")
    block(m, -5.4, 34, -1, 39.3, TOP, 45.35, CONCRETE, "d8d6cf")
    block(m, -3.6, 21.9, .9, JOIN, DECKS[3], 40.85, PANEL, "dcdad3")
    if m.detail:
        for x in (13.2, 15.2, 17.2):
            m.column(x, 33.5, 47.25, .42, .75, metal("a4a8a6"), 8)
        m.box(5.5, 34.5, TOP, 2.6, 1.9, 1.1, metal("b2b5b1"), bottom=False)


def offices(m):
    """Two glazed floors on the east side of the garage."""
    m.cap(rect(SPLIT, SOUTH, EAST, JOIN)[::-1], OFFICE-.4, "807b72")
    walls = m.walls(rect(SPLIT, SOUTH, EAST, JOIN))
    m.cap(rect(SPLIT, SOUTH, EAST, JOIN), ROOF, "e9e8e3")
    for side, n in ((0, 4), (1, 12), (3, 12)):
        w = walls[side]
        step = w.length/n
        w.panel(w.length/2, OFFICE-.4, w.length, ROOF-OFFICE+.4, PANE, 0)
        w.panel(w.length/2, OFFICE-.4, w.length, .55, CONCRETE, .1)
        w.panel(w.length/2, ROOF-.55, w.length, .55, CONCRETE, .1)
        w.panel(w.length/2, 23.25, w.length, .34, CONCRETE, .08)
        for j in range(n+1):
            s = .2+(w.length-.4)*j/n
            w.panel(s, OFFICE, .4, ROOF-OFFICE, CONCRETE, .12)
        for f in range(2):
            z = (20.25, 23.7)[f]
            for j in range(n):
                if occupied(f, j, side+7):
                    w.panel((j+.5)*step+(step*.24 if j % 2 else -step*.24), z,
                            step*.42, 2.7, window("62777f"), .04)
        if m.detail:
            for j in range(n*4):
                if j % 4:
                    w.panel(j*step/4, OFFICE, .08, ROOF-OFFICE, FRAME, .07)
    parapet(m, SPLIT, SOUTH, EAST, JOIN, ROOF, .28, "d9d6ce", 'n')
    # Plant and ducts located from discrete roof returns.
    grey = metal("b8bcb9")
    for x, y, w, d, h in [(12, 10.4, 3.6, 11.8, 2.55), (10, -9, 6.6, 7.6, 4.15),
                          (18, -9.5, 3.8, 8, 2.65), (7, -34, 1.9, 6, 2.2),
                          (5.2, 24, 4, 4.4, 2)]:
        m.box(x, y, ROOF, w, d, h, grey, top="cfd1cd", bottom=False)
        if m.detail and h > 2.3:
            for k in range(3):
                m.column(x, y+(k-1)*d*.3, ROOF+h, min(w, d*.3)*.32, .25,
                         metal("7f8785"), 10)


def garage(m):
    # A dark core set back from both streets leaves real openings at the decks.
    block(m, WEST+.3, SOUTH+3.6, EAST-5, JOIN, FOOT, OFFICE-3.6, SHADE, False)
    block(m, SPLIT+3, SOUTH+3.6, EAST-5, JOIN, OFFICE-3.6, OFFICE-.4, SHADE, False)
    # Street-level walls and the enclosed south bays on Brazos.
    block(m, WEST, SOUTH, EAST, JOIN, FOOT, DECKS[0]-.35, CONCRETE, False)
    solid = 5*(JOIN-SOUTH)/12
    block(m, EAST-4.9, SOUTH, EAST, SOUTH+solid, DECKS[0], 18.1, PANEL, CONCRETE)
    for z in DECKS[:3]:
        block(m, WEST, SOUTH, EAST, JOIN, z-.35, z, CONCRETE, "5d5a55")
        m.cap(rect(WEST, SOUTH, EAST, JOIN)[::-1], z-.35, "4f4c48")
    z = DECKS[3]
    block(m, WEST, SOUTH, EAST, JOIN, z-.35, z, CONCRETE, False)
    m.cap(rect(WEST, SOUTH, SPLIT, JOIN), z, "cdbf9f")
    m.cap(rect(SPLIT, SOUTH, EAST, JOIN), z, "6b665d")
    m.cap(rect(WEST, SOUTH, EAST, JOIN)[::-1], z-.35, "4f4c48")
    parapet(m, WEST, SOUTH, SPLIT, JOIN, z, 1.05, CONCRETE, 'e')

    south, east, _, west = m.walls(rect(WEST, SOUTH, EAST, JOIN))
    step = east.length/12
    # Projecting deck edges with a rail on the seven bays beside the tower.
    s0, s1 = solid, east.length
    for i, z in enumerate(DECKS):
        run, mid = s1-s0, (s0+s1)/2
        east.box(mid, z-.5, run, .95, 1.1, "d8d1c3", .45)
        if m.detail:
            for h in (.85, 1.15):
                m.beam(east.pt(s0+.1, z+h, .8), east.pt(s1-.1, z+h, .8), .05, FRAME, 4)
            for j in range(15):
                s = s0+.1+(run-.2)*j/14
                m.beam(east.pt(s, z+.6, .8), east.pt(s, z+1.15, .8), .04, FRAME, 4)
        top = DECKS[i+1]-.35 if i < 3 else OFFICE-.4
        for j in range(5, 12):
            east.box(j*step+.3, z, .6, .6, top-z, CONCRETE, -.35, False)
            if (i+j) % 3 == 0:
                east.box((j+.55)*step, top-.14, 2.1, .16, .1, lit("e9b65a"), -2.2)
        # 7th Street openings, with spandrels flush to the wall.
        south.box(south.length/2, z, south.length, .22, .75, CONCRETE, -.12)
        for j in range(9):
            if i < 3 or j >= 4:
                s = .3+(south.length-.6)*j/8
                south.box(s, z, .6, .6, top-z, CONCRETE, -.3, False)
        for j in (1, 4, 6):
            if i < 3:
                south.box((j+.5)*south.length/8, top-.14, 2, .16, .1, lit("e9b65a"), -2)
    # Slots above the enclosed bays.
    for j in range(6):
        east.box(max(.3, j*step), 18.1, .6, .6, OFFICE-18.5, CONCRETE, -.35, False)
    # The alley side is estimated as continuous spandrels and shaded openings.
    for z in DECKS[:3]:
        west.panel(west.length/2, z, west.length, 1.05, CONCRETE, .02)
        for j in range(13):
            west.panel(.3+(west.length-.6)*j/12, z+1.05, .6, 1.95, CONCRETE, .02)
    # The short end wall rises above the low wing.
    end = m.wall((TOWER, JOIN), (WEST, JOIN))
    for z in DECKS[:3]:
        end.panel(end.length/2, z, end.length, 1.05, CONCRETE, .02)
        for j in range(3):
            end.panel(.3+(end.length-.6)*j/2, z+1.05, .6, 1.95, CONCRETE, .02)
    # Columns carry the offices over the open parking level.
    back = m.wall((SPLIT, JOIN), (SPLIT, SOUTH))
    for j in range(13):
        back.box(.3+(back.length-.6)*j/12, DECKS[3], .6, .6, OFFICE-.4-DECKS[3], CONCRETE, -.35, False)

    # Shopfronts follow the falling pavement on Brazos.
    for j in range(12):
        s = (j+.5)*step
        floor = .3+1.5*(j+.5)/12
        if j in (0, 2):
            continue
        if j == 4:
            east.panel(s, floor-.3, 5, 3.9, SHADE, .06)
            continue
        east.panel(s, floor+.35, step-1, 3.5, window("7b705f") if j in (6, 10) else DARK, .06)
        if m.detail:
            for k in (-1, 0, 1):
                east.panel(s+k*(step-1)/4, floor+.35, .09, 3.5, FRAME, .1)
    for j in range(8):
        s = (j+.5)*south.length/8
        floor = -2.2+2.7*(j+.5)/8
        south.panel(s, floor, 4.7, 3.3, SHADE if j in (1, 2) else DARK, .06)
        if m.detail and j not in (1, 2):
            south.panel(s, floor, .1, 3.3, FRAME, .1)


def annex(m):
    """The low wing west of the slab, facing 8th Street and the alley."""
    block(m, WEST, JOIN, TOWER, NORTH, FOOT, 6.55, CONCRETE, "bdb8ad")
    parapet(m, WEST, JOIN, TOWER, NORTH, 6.55, .7, CONCRETE, 'es')
    n = m.wall((TOWER, NORTH), (WEST, NORTH))
    for i in range(2):
        n.panel((i+.5)*n.length/2, -1, 4.6, 4.6, SHADE if i else DARK, .06)


def build(m):
    tower(m)
    offices(m)
    garage(m)
    annex(m)
