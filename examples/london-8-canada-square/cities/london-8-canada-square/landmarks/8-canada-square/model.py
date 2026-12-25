"""8 Canada Square, Canary Wharf. A rounded square tower over a low west wing.

Local -Y faces the park and the main entrance. The outline and turn follow the
OS record, 56 m and the level list follow the engineers' published account.
Storey bands, crown and roof plant are original approximations.
"""
from math import cos, sin, pi
from zlib import crc32
from art import ashlar, glass, metal, warm

HALF, RADIUS = 28.0, 4.2
WING = (-47.0, -21.6, -27.6, 22.6)          # west, south, east, north
BASE, WING_TOP = 33.0, 29.6
FLOORS, PITCH = 37, 4.12                     # levels 6 to 42
CROWN = BASE + FLOORS*PITCH                  # 185.44
DECK, TOP = 192.2, 199.5


def rounded(half, r, n):
    """Counterclockwise from the west end of the south side."""
    c = half-r
    return [(x*c+r*cos(a), y*c+r*sin(a))
            for x, y, q in ((-1, -1, 2), (1, -1, 3), (1, 1, 0), (-1, 1, 1))
            for a in ((q+i/n)*pi/2 for i in range(n+1))]


OUTLINE = rounded(HALF, RADIUS, 3)
W, S, E, N = WING
PLACE = dict(name="8 Canada Square", at=[-0.0173946, 51.5054258], angle=-10,
             group="attraction", view=[-3, 0, 94, 16.75, 57, 146], detail=62,
             replace=[OUTLINE, [(W, S), (E, S), (E, N), (W, N)]],
             lot=dict(ground=[(-48, -22.6), (-29, -22.6), (-29, -29), (29, -29),
                              (29, 29), (-29, 29), (-29, 23.6), (-48, 23.6)],
                      surface="plaza"))

FRIT = "dae7e6"
CROWN_WHITE = "e4eeec"
SIGN = "cfdcdc"
VISION = glass("3d626d")
DEEP = glass("386069")
PODIUM = glass("558390")
JOINT = metal("51636a")
SEAM = "b3c2c4"
LIP = metal("d3d7d6")
DECK_GREY = ashlar("8f979a")
PLANT = metal("a9b1b3")
PLANT_DARK = metal("535d62")
ROOM = warm("587778")
GRANITE = ashlar("8d9293")


def ring(m, z, h, tint, out, n):
    """A thin continuous sleeve just proud of the facade."""
    path = rounded(HALF+out, RADIUS+out, n)
    m.sides(path, z, path, z+h, tint)


def occupied(face, floor, bay):
    """A few adjoining bays per floor. The same rooms at both levels."""
    group = (bay+floor*2+face)//3
    return crc32(f"{face}/{floor}/{group}".encode()) % 100 < 16


def tower(m):
    n = 5 if m.detail else 3
    body = rounded(HALF, RADIUS, n)
    m.prism(body, 0, CROWN, FRIT, cap=False)
    m.sides(body, CROWN, body, TOP-1.7, CROWN_WHITE)
    # Darker, taller glazing over the five public and trading levels.
    ring(m, .35, BASE-1.6, DEEP, .07, n)
    flat = 2*(HALF-RADIUS)
    bays = 31
    for f in range(FLOORS):
        z = BASE+f*PITCH+1.12
        ring(m, z, 1.96, VISION, .08, n)
        for j in range(4):
            wall = m.wall(*side(j))
            run = []
            for b in range(bays+1):
                on = b < bays and occupied(j, f, b)
                if on:
                    run.append(b)
                elif run:
                    a, width = run[0], len(run)
                    wall.panel((a+width/2)*flat/bays, z+.14, width*flat/bays-.22, 1.66, ROOM, .17)
                    run = []
        # Rounded corner suites, seen lit from the street on many evenings.
        for j in range(4):
            if crc32(f"corner {j}/{f}".encode()) % 100 < 24:
                corner(m, j, z+.14, 1.66, ROOM, .17, n)
    boardroom(m, bays, flat)
    if m.detail:
        for j in range(4):
            wall = m.wall(*side(j))
            for b in range(bays+1):
                # Filtered lines. Solid strips this thin would sparkle at a distance.
                foot = BASE-.4 if b % 2 else .35
                m.wire(wall.pt(b*flat/bays, foot, .2), wall.pt(b*flat/bays, TOP-1.7, .2), .05, JOINT)
        for f in range(FLOORS+1):
            ring(m, BASE+f*PITCH-.05, .1, SEAM, .1, n)
        for z in (5.6, 11.4, 17.2, 23.0, 28.8):
            ring(m, z, .42, JOINT, .13, n)
        for i in range(1, 7):
            ring(m, CROWN+i*1.76, .1, SEAM, .1, n)
        # Air grilles of the plant level just above the wing.
        wall, s = m.wall(*side(3)), 40
        wall.panel(s, BASE+PITCH+.25, 10.6, 3.5, PLANT_DARK, .24)
        for i in range(6):
            wall.panel(s, BASE+PITCH+.5+i*.55, 10.4, .16, PLANT, .29)


def side(j):
    """The straight part of south, east, north and west."""
    c = HALF-RADIUS
    return [((-c, -HALF), (c, -HALF)), ((HALF, -c), (HALF, c)),
            ((c, HALF), (-c, HALF)), ((-HALF, c), (-HALF, -c))][j]


def corner(m, j, z, h, tint, out, n):
    path = rounded(HALF+out, RADIUS+out, n)[j*(n+1):(j+1)*(n+1)]
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)


def boardroom(m, bays, flat):
    """Double-height executive windows, centred high on the west and east."""
    z = BASE+35*PITCH+1.12
    for j in (1, 3):
        wall = m.wall(*side(j))
        w = 19*flat/bays
        wall.panel(flat/2, z, w, 6.05, DEEP, .24)
        for b in (-7, -3, 1, 4):
            wall.panel(flat/2+b*flat/bays, z+.5, flat/bays-.25, 4.9, ROOM, .3)
        if m.detail:
            for b in range(-9, 10):
                wall.panel(flat/2+(b+.5)*flat/bays, z, .12, 6.05, JOINT, .35)


def crown(m):
    n = 5 if m.detail else 3
    # Blank panels where the lettering sits on the real tower.
    for j in range(4):
        wall = m.wall(*side(j))
        s = wall.length*.42
        wall.panel(s, CROWN+4.1, 27.4, 6.2, SIGN, .24)
        if m.detail:
            for dz in (0, 6.08):
                wall.panel(s, CROWN+4.1+dz, 27.4, .12, JOINT, .29)
            for ds in (-13.7, 13.7):
                wall.panel(s+ds, CROWN+4.1, .12, 6.2, JOINT, .29)
    outer = rounded(HALF+.55, RADIUS+.55, n)
    body = rounded(HALF, RADIUS, n)
    inner = rounded(HALF-3.1, 2.6, n)
    well = rounded(HALF-4.3, 2.0, n)
    m.sides(body, TOP-1.7, outer, TOP-1.45, LIP)
    m.sides(outer, TOP-1.45, outer, TOP, LIP)
    m.cap(outer, TOP, LIP, holes=[inner[::-1]])
    # The lip leans down into an open plant well.
    for (a, b), (c, d) in zip(pairs(inner), pairs(well)):
        m.quad((*b, TOP), (*a, TOP), (*c, TOP-1.9), (*d, TOP-1.9), PLANT)
        m.quad((*d, TOP-1.9), (*c, TOP-1.9), (*c, DECK), (*d, DECK), DECK_GREY)
    m.cap(well, DECK, DECK_GREY)
    rooftop(m)


def pairs(path):
    return list(zip(path, path[1:]+path[:1]))


def rooftop(m):
    # Lift and stair core, then two banks of seven closed circuit towers.
    m.box(0, 0, DECK, 12.6, 25, 6.5, PLANT, bottom=False)
    m.box(0, 3.5, DECK+6.5, 7.2, 10, .55, PLANT_DARK, bottom=False)
    for x in (-14.2, 14.2):
        for i in range(7):
            y = (i-3)*5.55
            m.box(x, y, DECK+.6, 9.4, 4.7, 4.7, PLANT, bottom=False)
            if m.detail:
                m.box(x, y, DECK, 8.6, 4.1, .6, PLANT_DARK, top=False, bottom=False)
                for dx in (-2.35, 2.35):
                    m.column(x+dx, y, DECK+5.3, 1.72, .5, PLANT_DARK, 10)
                    m.column(x+dx, y, DECK+5.8, .36, .1, PLANT, 6)
    # Two facade maintenance machines, parked with their arms below the lip.
    for x, y, d in ((20.9, -19.4, 1), (-20.9, 19.4, -1)):
        m.box(x, y, DECK+.4, 2.4, 4.2, 3.4, metal("c9a088"), bottom=False)
        if m.detail:
            m.beam((x, y, DECK+3.8), (x, y+d*9.5, DECK+5.6), .38, metal("c9a088"), 5)
    if m.detail:
        for x in (-22.4, -19.5, 19.5, 22.4):
            m.box(x, 0, DECK+.06, .22, 42, .2, PLANT_DARK, bottom=False)
        for x in (-8, 8):
            m.box(x, 0, DECK+.9, .8, 38, .8, PLANT_DARK, bottom=False)


def wing(m):
    """Five tall trading levels. Only this building's own west wing."""
    m.box((W+E)/2, (S+N)/2, 0, E-W, N-S, WING_TOP, FRIT, top=DECK_GREY, bottom=False)
    south, north = m.wall((W, S), (E, S)), m.wall((E, N), (W, N))
    west = m.wall((W, N), (W, S))
    L = E-W
    south.panel(L/2, .35, L-.3, WING_TOP-1.1, PODIUM, .08)
    # A dark recessed joint, then the white panelled box to the north.
    north.panel(3.3, .35, 6, WING_TOP-1.1, DEEP, .08)
    for f in range(5):
        z = .9+f*5.8
        for b in range(6):
            if (f*5+b*3+f*b) % 11 < 3:
                south.panel((b+.5)*L/6, z+1.2, L/6-.35, 2.6, ROOM, .17)
        if m.detail:
            south.panel(L/2, z+4.9, L-.3, .4, JOINT, .2)
            south.panel(L/2, z+2.4, L-.3, .09, JOINT, .2)
            north.panel(3.3, z+4.9, 6, .4, JOINT, .2)
    if m.detail:
        for b in range(7):
            south.panel(.15+b*(L-.3)/6, .35, .16, WING_TOP-1.1, JOINT, .24)
        for i in range(1, 16):
            north.panel(L/2+3.3, i*1.85, L-6.8, .1, SEAM, .06)
            west.panel(west.length/2, i*1.85, west.length-.2, .1, SEAM, .06)
        for i in range(1, 5):
            north.panel(6.6+i*3.1, .3, .1, WING_TOP-.6, SEAM, .08)
    # Raised plant strip along the west edge, with a low parapet elsewhere.
    m.box(W+2.6, (S+N)/2, WING_TOP, 5.2, N-S, 2.7, PLANT, bottom=False)
    for y in (S+.25, N-.25):
        m.box((W+5.2+E)/2, y, WING_TOP, E-W-5.2, .5, .9, FRIT, bottom=False)
    if m.detail:
        for i in range(5):
            m.box(W+10.5, S+6+i*8, WING_TOP, 4.2, 3.4, 1.5, PLANT, bottom=False)


def entrance(m):
    """Glazed lobby doors under a thin blank canopy, facing the park."""
    wall = m.wall(*side(0))
    c = wall.length/2
    m.box(0, -HALF-.35, 5.55, 24, .7, .5, LIP)
    for b in (-2, -1, 0, 1, 2):
        wall.panel(c+b*4.5, .3, 3.7, 4.7, ROOM if b % 2 == 0 else PODIUM, .2)
        if m.detail:
            wall.panel(c+b*4.5, .3, .12, 4.7, JOINT, .27)
            wall.panel(c+b*4.5, 2.9, 3.7, .12, JOINT, .27)
    m.light(0, -HALF-.8, 4.4, 10, "ffdca8")


def build(m):
    m.box(0, 0, .02, 57.4, 57.4, .1, GRANITE, bottom=False)
    tower(m)
    crown(m)
    wing(m)
    entrance(m)
