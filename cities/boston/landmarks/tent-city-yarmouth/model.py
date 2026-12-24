"""The freestanding Tent City rowhouse block at 3-9 Yarmouth Street, Boston.

Outline and roof height come from the Boston 3D survey. The facade is an
original composition in the vocabulary of the 1988 complex. +Y faces the
courtyard and -Y faces Yarmouth Street.
"""
from art import brick, glass, metal, shingle, window, warm, leaf, rectangle

# Survey outline of BOS-VIE1L-0OYYB-Q7DKG, squared to the street.
WEST, EAST = -11.68, 11.90
SECTIONS = [(-6.60, -5.06), (-1.90, -5.30), (2.17, -6.44), (7.22, -5.40), (EAST, -4.65)]
RING = [(WEST, -5.06), (-6.60, -5.06), (-6.60, -5.30), (-1.90, -5.30), (-1.90, -6.44),
        (2.17, -6.44), (2.17, -5.40), (7.22, -5.40), (7.22, -4.65), (EAST, -4.65),
        (EAST, 4.95), (6.91, 4.95), (6.91, 5.62), (-6.58, 5.62), (-6.58, 5.00), (WEST, 5.00)]
CORE = [(-6.60, -5.30), (-1.90, -5.30), (-1.90, -6.44), (2.17, -6.44), (2.17, -5.40),
        (7.22, -5.40), (7.22, 4.95), (6.91, 4.95), (6.91, 5.62), (-6.58, 5.62), (-6.60, 5.00)]

EAVE, TOP = 10.75, 14.2
FLOORS = (1.55, 4.75, 7.95, 11.25)

PLACE = dict(name="Tent City, 3\u20139 Yarmouth Street", at=[-71.0761388, 42.3457747], angle=-43,
             group="building", view=[0, -1, 6.4, 19.55, 56, 72], anchor=[0, 0, 15.2],
             replace=[RING], detail=95)

RED = brick("ab6b55")
CREAM = brick("d3bd93")
STONE = "dccba7"
BLUE = "4b5871"
SLATE = shingle("545963")
FRAME = metal("333b45")
SILVER = metal("747f89")
DOOR = metal("7d2f2f")
PANE = glass("3a4b5b")
ROOF = "a5a59f"
COPING = "c9ccca"
LIGHTS = (window("e8b878"), warm("8d6f52"), window("cfa477"))


def pane(face, floor, bay):
    """About one room in five is occupied, the same at both scales."""
    n = (face*37 + floor*53 + bay*29 + face*bay*11 + floor*floor*7) % 23
    return LIGHTS[n % 3] if n in (2, 7, 12, 19) else PANE


def opening(m, wall, s, z, w, h, tint, trim=True, out=0):
    """One sash window. The frame stands proud and the glass sits on it."""
    if not m.detail:
        wall.panel(s, z, w, h, tint, out+.05)
        return
    wall.panel(s, z-.05, w+.12, h+.1, FRAME, out+.04)
    wall.panel(s, z, w-.04, h, tint, out+.075)
    wall.panel(s, z+h*.5-.035, w-.04, .07, FRAME, out+.105)
    if trim:
        wall.box(s, z-.2, w+.26, .2, .15, STONE, out+.06)
        wall.box(s, z+h+.05, w+.26, .14, .2, STONE, out+.04)


def pair(m, wall, s, z, face, floor, bay, h=1.75):
    for side in (-.47, .47):
        opening(m, wall, s+side, z, .74, h, pane(face, floor, bay))


def oriel(m, wall, s, face, bay):
    """Two-storey metal bay window hung on the brick."""
    z, top, half, deep = 4.45, 10.0, .98, .72
    ring = [wall.xy(s-half, -.02), wall.xy(s-half+.38, deep), wall.xy(s+half-.38, deep), wall.xy(s+half, -.02)]
    m.prism(ring, z, top, SILVER, cap=metal("68737e"), bottom=True)
    for j in range(3):
        side = m.wall(ring[j], ring[j+1])
        w = side.length-.2
        for floor, base in ((1, 4.85), (2, 7.75)):
            side.panel(side.length/2, base, w, 1.95, pane(face, floor, bay), .035)
            if m.detail:
                side.panel(side.length/2, base+.93, w, .07, FRAME, .06)
    if m.detail:
        wall.box(s, top, 2*half+.12, deep*2+.1, .1, FRAME)


def stoop(m, wall, s):
    """Raised red door with a light surround, granite steps and iron rails."""
    wall.panel(s, .95, 1.5, 2.85, STONE, .045)
    wall.panel(s, 1.0, 1.12, 2.15, DOOR, .08)
    wall.panel(s, 3.24, 1.12, .42, LIGHTS[0], .08)
    if m.detail:
        wall.panel(s, 1.75, .56, 1.15, PANE, .11)
        wall.box(s, 3.8, 1.9, .9, .13, FRAME, .42)
    for i in range(5 if m.detail else 1):
        if m.detail:
            high, start, run = 1.0-i*.2, .02 if i == 0 else .75+(i-1)*.3, .73 if i == 0 else .3
        else:
            high, start, run = .8, .02, 1.5
        wall.box(s, -.6, 1.55, run, high+.6, "b9b3a7", start+run/2)
    m.light(*wall.xy(s, .8), 3.3, 3.2, "ffc98d")
    if m.detail:
        for side in (-.74, .74):
            m.rail([wall.pt(s+side, 1.9, .1), wall.pt(s+side, 1.9, .75), wall.pt(s+side, 1.1, 1.95)], .03, FRAME, 4)
            m.beam(wall.pt(s+side, .1, 1.95), wall.pt(s+side, 1.1, 1.95), .03, FRAME, 4)
            m.beam(wall.pt(s+side, 1.0, .7), wall.pt(s+side, 1.9, .7), .025, FRAME, 4)


def flank(m, x0, x1, y0, y1, west):
    """Slate mansard storey on an end house. Its inner side abuts the core."""
    low = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    k = .85
    a, b = (x0+k, x1) if west else (x0, x1-k)
    high = [(a, y0+k), (b, y0+k), (b, y1-k), (a, y1-k)]
    m.prism(low, EAVE+.12, TOP-.14, SLATE, cap=False, roof=high)
    m.prism(high, TOP-.14, TOP, COPING, cap=ROOF)

    def dormer(wall, s, face, bay):
        wall.box(s, EAVE+.42, 1.95, 1.0, 2.35, metal("56616d"), -.42, metal("6c7782"))
        for i, d in enumerate((-.43, .43)):
            wall.panel(s+d, EAVE+.72, .76, 1.72, pane(face, 3, bay), .115)
            if m.detail:
                wall.panel(s+d, EAVE+1.54, .76, .07, FRAME, .145)

    street, court = m.wall(low[0], low[1]), m.wall(low[2], low[3])
    dormer(street, street.length/2, 1 if west else 5, 3)
    dormer(court, court.length/2, 7 if west else 9, 4)
    end = m.wall(low[3], low[0]) if west else m.wall(low[1], low[2])
    for i, t in enumerate((.29, .71)):
        dormer(end, end.length*t, 11 if west else 12, i+2)


def build(m):
    # The skirt covers the small fall across the plot.
    m.prism(RING, -.8, EAVE, RED, cap=False)
    m.prism(CORE, EAVE, TOP-.12, RED, cap=False)
    m.prism(CORE, TOP-.12, TOP, COPING, cap=ROOF)
    flank(m, WEST, -6.60, -5.06, 5.00, True)
    flank(m, 7.22, EAST, -4.65, 4.95, False)

    # One pale raised coping follows the actual roof edge around the block.
    k = .85
    rim = [(WEST+k, -5.06+k), (-6.60, -5.06+k), *CORE[:6], (7.22, -4.65+k), (EAST-k, -4.65+k),
           (EAST-k, 4.95-k), (7.22, 4.95-k), *CORE[6:], (-6.60, 5.00-k), (WEST+k, 5.00-k)]
    for w in m.walls(rim):
        w.box(w.length/2, TOP-.02, w.length+.2, .24, .2, COPING, -.08)

    walls = m.walls(RING)
    street = [walls[i] for i in (0, 2, 4, 6, 8)]
    east, west = walls[9], walls[15]
    court = [walls[i] for i in (10, 12, 14)]

    # Broad material changes stay visible from a distance.
    for w in (street[1], street[3]):
        w.panel(w.length/2, .02, w.length, 3.95, CREAM, .02)
    for w in (*street, *court, east, west):
        w.panel(w.length/2, 9.98, w.length, .17, BLUE, .025)
        if m.detail:
            w.panel(w.length/2, .62, w.length, .16, STONE, .035)
            w.panel(w.length/2, 4.0, w.length, .1, STONE, .035)
    for w in (street[0], street[4], court[0], court[2], east, west):
        w.box(w.length/2, EAVE-.05, w.length+.1, .22, .2, STONE)
    for w in (street[1], street[2], street[3], court[1]):
        w.panel(w.length/2, 13.42, w.length, .17, BLUE, .025)

    # End houses have paired sashes on three brick floors below the mansard.
    for face, w in ((1, street[0]), (5, street[4])):
        for f in range(3):
            for b, t in enumerate((.25, .75)):
                pair(m, w, w.length*t, FLOORS[f], face, f, b)

    # Beside the centre, a metal oriel is paired with a raised house door.
    for face, w, door, bay in ((2, street[1], 1.12, 3.32), (4, street[3], 3.93, 1.65)):
        stoop(m, w, door)
        pair(m, w, bay, FLOORS[0], face, 0, 1)
        oriel(m, w, bay, face, 1)
        for f in (1, 2, 3):
            opening(m, w, door, FLOORS[f], .92, 1.75, pane(face, f, 0))
        pair(m, w, bay, FLOORS[3], face, 3, 2)

    # The projecting centre bay is brick to the parapet.
    c = street[2]
    stoop(m, c, c.length/2)
    for f in (1, 2, 3):
        pair(m, c, c.length/2, FLOORS[f], 3, f, 1)

    for face, w in ((7, court[2]), (9, court[0])):
        for f in range(3):
            pair(m, w, w.length/2, FLOORS[f], face, f, 1)
    c = court[1]
    for f in range(4):
        for b in range(5):
            s = c.length*(b+.5)/5
            if b in (1, 3) and f in (1, 2):
                continue
            if f == 0 and b in (0, 2, 4):
                c.panel(s, .3, 1.05, 2.4, DOOR, .05)
                if m.detail:
                    c.panel(s, 1.2, .7, 1.25, PANE, .08)
                    c.box(s, -.6, 1.7, 1.1, .85, "b9b3a7", .56)
            else:
                pair(m, c, s, FLOORS[f], 8, f, b)
    for b in (1, 3):
        oriel(m, c, c.length*(b+.5)/5, 8, b)

    for face, w in ((11, west), (12, east)):
        for f in range(3):
            for b, t in enumerate((.29, .71)):
                opening(m, w, w.length*t, FLOORS[f], .92, 1.55, pane(face, f, b))

    # Hatch, central curb and vent groups seen in the overhead photographs.
    m.box(-.6, -3.7, TOP, 1.25, 1.25, .5, "e2e4e1")
    m.box(.2, .3, TOP, 1.7, 1.15, .7, "98695a", top="73655e")
    for x, y in ((-5.0, .5), (4.2, -.5)):
        m.box(x, y, TOP, .95, .75, .65, SILVER, top="d5d8d6")
        if m.detail:
            m.box(x+1.0, y+.55, TOP, .55, .55, .5, "d5d8d6")
            m.column(x-1.0, y+.7, TOP, .11, .75, FRAME, 6)
            m.column(x-.8, y-1.1, TOP, .11, .6, FRAME, 6)
    if m.detail:
        # Clipped front planting between the stoops.
        for w, s, n in ((street[0], 2.5, 3.8), (street[1], 3.42, 1.9),
                        (street[3], 1.55, 1.9), (street[4], 2.4, 3.6)):
            w.box(s, -.5, n, .8, 1.15, leaf("5c7148"), .75)
