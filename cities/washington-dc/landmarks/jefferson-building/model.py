"""Jefferson Building, 1225 19th Street NW. Original geometry in metres.

A 1963 office block: seven floors of dark glass in a pale concrete grid over
a recessed ground floor, with glazed corners and a one-storey glass dining
room on the 19th Street side.
"""
from art import glass, leaf, metal, warm

PLACE = dict(
    name="Jefferson Building",
    at=[-77.0430685, 38.9066610],
    angle=-0.48,
    group="building",
    detail=52,
    replace=[[0, 0, 5, 5]],
    view=[-1, -1, 13, 18.8, 57, 38],
)

# Survey envelope, turned to the axis of the block.
W, D = 32.0, 27.0
ROOF = 27.28
CROWN = 27.72
SOFFIT = 4.1
FLOORS = 7
BAND = 1.02
STOREY = (CROWN - BAND - SOFFIT) / FLOORS
SKIN = .3               # glass line behind the outer face of the grid
PIER = .34

CONCRETE = "e5dfd2"
LIP = "f0ebdf"
SHADE = "bdb7aa"
STONE = "cfc8b9"
PANE = glass("26313d")
DARK = metal("30353a")
ALUMINIUM = metal("a9aeb0")
DECK = "c3beb3"
ROOM = [warm("4b4a48"), warm("464a50"), warm("544e48")]

# Occupied rooms: (floor, bay). Bay 0 and the last bay are the glazed corners.
SOUTH = [(0, 3), (0, 7), (1, 5), (2, 2), (2, 8), (3, 6), (4, 1), (4, 4), (5, 8), (6, 3)]
EAST = [(1, 2), (2, 5), (4, 3), (5, 6), (6, 1)]
NORTH = [(0, 6), (1, 2), (2, 7), (3, 4), (5, 3), (5, 9), (6, 6)]
WEST = [(0, 5), (1, 2), (2, 4), (3, 1), (3, 6), (5, 3), (6, 5)]


def rect(west, south, east, north):
    return [(west, south), (east, south), (east, north), (west, north)]


def block(inset):
    return rect(-W/2+inset, -D/2+inset, W/2-inset, D/2-inset)


def ring(m, outer, inner, z, top, tint, under=True):
    """A closed band with a visible top ledge and soffit."""
    m.sides(outer, z, outer, top, tint)
    m.cap(outer, top, tint, [inner])
    if under:
        # Wind the soffit downward, one trapezoid to a side.
        for i in range(4):
            j = (i+1) % 4
            m.quad((*outer[i], z), (*inner[i], z), (*inner[j], z), (*outer[j], z), SHADE)


def lines(length, full):
    """Pier centres. Narrow corner bays are a little over half a module."""
    step = length / (full + 1.08)
    return [step*(.54+i) for i in range(full+1)]


def grid(m):
    glassline = block(SKIN)
    m.sides(glassline, SOFFIT+.1, glassline, CROWN-.2, PANE)
    face, back = block(.1), block(SKIN+.01)
    for f in range(FLOORS+1):
        z = SOFFIT + f*STOREY
        ring(m, face, back, z, z+BAND, CONCRETE)
        if m.detail:
            # The shallow upper lip gives each spandrel its shadow line.
            ring(m, block(.0), block(.1), z+BAND-.36, z+BAND, LIP)

    for side, (w, full, rooms) in enumerate(zip(
            m.walls(block(0)), (9, 7, 9, 7), (SOUTH, EAST, NORTH, WEST))):
        marks = lines(w.length, full)
        for s in marks:
            w.box(s, SOFFIT-.08, PIER, .46, CROWN-SOFFIT+.08, LIP, .03)
        stops = [SKIN] + marks + [w.length-SKIN]
        for f in range(FLOORS):
            z = SOFFIT + f*STOREY + BAND
            h = STOREY - BAND
            if m.detail:
                w.panel(w.length/2, z+.31, w.length-2*SKIN, .07, DARK, -SKIN+.05)
            for bay in range(len(stops)-1):
                if (f, bay) not in rooms:
                    continue
                a, b = stops[bay]+PIER/2, stops[bay+1]-PIER/2
                # A partly drawn blind keeps the light smaller than the bay.
                w.panel((a+b)/2, z+.5, (b-a)*.86, h-.74,
                        ROOM[(f*3+bay+side) % 3], -SKIN+.035)
    if m.detail:
        for x in (-1, 1):
            for y in (-1, 1):
                m.box(x*(W/2-SKIN), y*(D/2-SKIN), SOFFIT+.9, .11, .11,
                      CROWN-SOFFIT-1.8, DARK, top=False, bottom=False)


def street(m):
    """Recessed shopfronts facing the streets and plain walls on the alley."""
    core = rect(-W/2+2.2, -D/2+2.0, W/2-.35, D/2-.35)
    m.prism(core, -1.2, SOFFIT, STONE, cap=False)
    # Underside of the first office floor, visible above the recess.
    a = block(.2)
    m.quad(*[(*p, SOFFIT+.02) for p in a[::-1]], SHADE)
    walls = m.walls(core)
    south, west = walls[0], walls[3]

    n = 9
    step = south.length/n
    for i in range(n):
        if i in (4, 8):
            continue                    # stone lobby wall and service bay
        south.panel(step*(i+.5), .45, step-.3, 3.05, PANE, .05)
        if i in (1, 6):
            south.panel(step*(i+.5), .8, step-.95, 1.9, ROOM[i % 3], .08)
        if m.detail:
            south.panel(step*(i+.5), 2.85, step-.3, .09, ALUMINIUM, .1)
            south.panel(step*(i+.5), .45, .08, 3.05, ALUMINIUM, .1)
    # Main door and the small shop sit north of the dining room.
    west.panel(8.1, .1, 3.2, 3.2, PANE, .05)
    west.panel(8.1, .4, 1.5, 2.2, ROOM[0], .08)
    if m.detail:
        for s in (6.55, 8.1, 9.65):
            west.panel(s, .1, .1, 3.2, ALUMINIUM, .11)
    m.box(-W/2+1.35, D/2-3.1, -1, 1.9, 5.1, 3.95, PANE, top=DARK)
    m.box(-W/2+1.2, D/2-3.1, 2.95, 2.3, 5.4, .75, ALUMINIUM)

    # Stone-clad columns stand on every other pier line.
    marks = lines(W, 9)
    for s in marks[::2]:
        m.box(-W/2+s, -D/2+.62, -1.2, .62, .62, SOFFIT+1.22, LIP, top=False, bottom=False)
    for s in lines(D, 7)[1::2]:
        m.box(-W/2+.62, D/2-s, -1.2, .62, .62, SOFFIT+1.22, LIP, top=False, bottom=False)
    # Alley walls: louvres and a loading door.
    for w, spots in ((walls[1], (4.5, 12.6, 19.0)), (walls[2], (6.0, 15.0, 23.5))):
        for s in spots:
            w.panel(s, .1, 3.3, 2.8, "7d817f", .04)
            if m.detail:
                for k in range(6):
                    w.panel(s, .38+k*.43, 3.3, .07, "62676a", .07)
    if m.detail:
        # Clipped hedge in the planter beside Jefferson Place.
        for x, width in ((-9.3, 9.2), (3.6, 12.2)):
            m.box(x, -D/2-.55, -1, width, .85, 1.35, STONE)
            m.box(x, -D/2-.55, .35, width-.2, .65, .62, leaf("50683f"))


def dining_room(m):
    """Glazed room at the west front, following the surveyed L-shaped roof."""
    face = -W/2 + .2
    plan = [(-20.36, -11.75), (face+2.1, -11.75), (face+2.1, 3.15),
            (-22.17, 3.15), (-22.17, 1.36), (-20.36, 1.36)]
    m.prism(plan, -1.1, .32, "6b6a66", cap=False)
    m.prism(plan, .32, 3.0, glass("4c5a60"), cap=False)
    m.prism(plan, 3.0, 3.62, ALUMINIUM, "aeb2b1")
    front = m.wall((-20.36, 1.36), (-20.36, -11.75))
    side = m.wall((-20.36, -11.75), (-15.9, -11.75))
    for i in (0, 2, 3):                # tables lit in three of the bays
        front.panel(front.length*(i+.5)/5, .95, 1.75, 1.25, ROOM[i % 3], .04)
    side.panel(side.length*.55, .95, 1.6, 1.25, ROOM[1], .04)
    for w, count in ((front, 5), (side, 2)):
        for i in range(count+1):
            w.box(w.length*i/count, .3, .26, .26, 2.72, ALUMINIUM, .02)
        if m.detail:
            for i in range(count*3):
                if i % 3:
                    w.panel(w.length*i/count/3, .32, .045, 2.68, ALUMINIUM, .07)
    if m.detail:
        m.box(-18.1, -4.2, 3.62, 3.6, 13.0, .05, "9da19f", bottom=False)


def roof(m):
    inside = block(.42)
    m.cap(inside, ROOF, DECK)
    # Inner face and top of the low parapet, above the last spandrel.
    for i in range(4):
        a, b = inside[i], inside[(i+1) % 4]
        m.quad((*b, ROOF), (*a, ROOF), (*a, CROWN), (*b, CROWN), SHADE)
    m.cap(block(.29), CROWN+.01, LIP, [inside])

    # Mechanical storey with an open equipment well on its east half.
    x0, x1, y0, y1 = -9.7, 9.5, -6.8, 7.0
    top, floor = 31.75, 29.1
    house = rect(x0, y0, x1, y1)
    well = rect(3.1, -2.9, 9.0, 2.8)
    m.prism(house, ROOF, top, CONCRETE, cap=False)
    m.cap(house, top, "cbc6bb", [well])
    m.cap(well, floor, "585c5d")
    for i in range(4):
        a, b = well[i], well[(i+1) % 4]
        m.quad((*b, floor), (*a, floor), (*a, top), (*b, top), "85877f")
    for y in (-1.35, 1.25):
        m.box(6.6, y, floor, 3.8, 1.25, 1.9, metal("8f9899"), bottom=False)
        if m.detail:
            m.box(6.6, y, floor+1.9, 3.5, .95, .08, "4d565a", bottom=False)
            for k in range(6):
                m.box(5.1+k*.6, y, floor+1.98, .09, 1.0, .05, ALUMINIUM, bottom=False)
    for x, y, r in ((-5.8, 2.1, .62), (-5.8, -1.8, .72)):
        m.column(x, y, top, r*.7, .5, ALUMINIUM, 10, cap=False)
        m.column(x, y, top+.5, r, .42, "e2e2dc", 10, upper=r*.55)
    # Lean-to, air handler and duct along the east side of the house.
    m.box(11.0, -.1, ROOF, 2.9, 3.0, 2.3, "77746c", top="6b6861", bottom=False)
    m.box(11.0, 5.0, ROOF, 1.1, 2.8, 1.6, "e7e6df", bottom=False)
    if not m.detail:
        return
    for w, count in zip(m.walls(house), (6, 4, 6, 4)):
        for i in range(count+1):
            s = .13+(w.length-.26)*i/count
            w.box(s, ROOF, .26, .16, top-ROOF, LIP, .07)
        w.box(w.length/2, top-.24, w.length+.24, .24, .28, LIP, .06)
    m.box(12.35, 4.7, ROOF+.35, .42, 5.6, .42, ALUMINIUM)
    m.box(10.7, 7.4, ROOF+.35, 3.7, .42, .42, ALUMINIUM)
    m.box(11.2, -4.0, ROOF, .8, 1.7, 1.1, ALUMINIUM, bottom=False)
    for x, y in ((-.4, -9.9), (12.5, -9.9), (-12.4, 9.7)):
        m.box(x, y, ROOF, 1.5, 1.3, .42, "8b8d8a", top="dcdcd6", bottom=False)
    for x, y in ((-12.7, -9.8), (-10.7, -7.9), (10.2, -8.2), (13.9, 11.6), (-14.2, 11.6)):
        m.column(x, y, ROOF, .13, .45, "5c5f60", 6)


def build(m):
    grid(m)
    street(m)
    dining_room(m)
    roof(m)
