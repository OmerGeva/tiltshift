"""1775 K Street, an open concrete frame wrapped around a dark glass office block."""
from art import ashlar, glass, metal, pavers, warm, edges

PLACE = dict(
    name='1775 K Street',
    at=[-77.0412681, 38.902892],
    angle=0,
    group='landmark',
    order=140,
    detail=62,
    # Just inside this lot, clear of the party walls on both sides.
    replace=[[(-22.5, -16.6), (19.2, -16.6), (19.0, 26.7), (10.9, 26.6),
              (10.9, 12.8), (-22.4, 12.0)]],
    view=[-2, -3, 18, 18.05, 54, 38],
)

concrete = ashlar("d3cdbf")
beam = "ddd7ca"
party = "b9b2a5"
dark = glass("343d44")
shop = glass("46535a")
slab = "4d5052"
gravel = "dcd8cd"
deck = "a9a59d"
screen = "bdb9b0"
steel = metal("9ba1a2")
rooms = [warm("66594a"), warm("5a5750"), warm("6b6152")]

# Survey corners. The north and east sides are party walls.
SW, SE = (-23.03, -17.10), (19.74, -17.15)
NE, NW = (19.62, 13.30), (-22.93, 12.54)
STREET, SECOND, GRID, TERRACE, FRAME, ROOF = 0, 4.9, 30.7, 34.0, 37.2, 37.6
FLOORS = 9
STOREY = (TERRACE - SECOND) / FLOORS


def parapet(m, ring, z, height, tint, t=.3):
    """A real rim around a flat roof, with its inner face visible from above."""
    x = sum(p[0] for p in ring) / len(ring)
    y = sum(p[1] for p in ring) / len(ring)
    inner = [(a + (t if a < x else -t), b + (t if b < y else -t)) for a, b in ring]
    m.sides(ring, z, ring, z+height, tint)
    m.sides(inner[::-1], z, inner[::-1], z+height, tint)
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        m.quad((*a, z+height), (*b, z+height), (*d, z+height), (*c, z+height), tint)


def rect(a, b, c, d):
    return [(a, b), (c, b), (c, d), (a, d)]


def front(m, a, b, bays, seed):
    """Glass, floor edges and the free-standing frame along one street."""
    w = m.wall(a, b)
    step = (w.length-.6)/bays
    # Glass sits behind the frame. Each occupied room belongs to one bay.
    for j in range(FLOORS):
        z = SECOND + j*STOREY
        if m.detail:
            w.panel(w.length/2, z-.24, w.length-2.2, .62, slab, -1.02)
        for i in range(bays):
            if (i*7 + j*11 + i*j*3 + seed) % 13 < 2:
                w.panel(.3+step*(i+.5), z+.62, step*.62, STOREY-1.15,
                        rooms[(i+2*j) % 3], -1.0)
    for i in range(bays+1):
        s = .3 + step*i
        w.box(s, -2.4, .5, .82, FRAME-.7+2.4, concrete, -.43, top=False)
    for z, h in ((SECOND-.55, .75), (GRID-.35, .6), (TERRACE-.35, .6), (FRAME-.7, .7)):
        w.box(w.length/2, z, w.length, .94, h, beam, -.47)
    if m.detail:
        for i in range(bays):
            s = .3+step*(i+.5)
            # Dark transom and one mullion in each ground-floor opening.
            w.panel(s, 3.25, step-.5, .16, slab, -1.0)
            w.panel(s, .1, .1, 3.15, slab, -1.0)
            for j in range(FLOORS):
                w.panel(s, SECOND+j*STOREY+.38, .09, STOREY-.62, slab, -.97)
        # Terrace railing behind the open top row.
        w.box(w.length/2, TERRACE+1.02, w.length-2.4, .06, .07, steel, -1.28)


def build(m):
    # Main block, inset behind the concrete frame on both streets.
    core = [(SW[0]+1.1, SW[1]+1.1), (SE[0]-.05, SE[1]+1.1),
            (NE[0]-.05, NE[1]-.05), (NW[0]+1.1, NW[1]-.05)]
    for i, (a, b) in enumerate(edges(core)):
        paint = dark if i in (0, 3) else party
        m.quad((*a, SECOND-.3), (*b, SECOND-.3), (*b, TERRACE), (*a, TERRACE), paint)
        m.quad((*a, -2.4), (*b, -2.4), (*b, SECOND-.3), (*a, SECOND-.3),
               shop if i in (0, 3) else party)
    m.cap(core, TERRACE, pavers("c3beb3"))
    front(m, SW, SE, 14, 3)
    front(m, NW, SW, 10, 8)

    # Lobby and shops at street level. A few lights, not a continuous strip.
    south, west = m.wall(SW, SE), m.wall(NW, SW)
    step = (south.length-.6)/14
    for i in (2, 6, 7, 11):
        south.panel(.3+step*(i+.5), .35, step-.7, 2.8, rooms[i % 3], -1.04)
    west.panel(.3+(west.length-.6)*.85, .35, 2.1, 2.8, rooms[0], -1.04)
    m.light(*south.xy(.3+step*7, .7), 3.6, 7.5, "ffc48a")

    # The top storey steps back behind the terrace.
    top = [(-19.7, -13.9), (19.66, -13.9), (19.57, 13.2), (-19.7, 12.6)]
    for i, (a, b) in enumerate(edges(top)):
        m.quad((*a, TERRACE), (*b, TERRACE), (*b, ROOF), (*a, ROOF),
               dark if i in (0, 3) else party)
    m.cap(top, ROOF, gravel)
    for i in (0, 3):
        w = m.walls(top)[i]
        w.box(w.length/2, ROOF-.42, w.length+.3, .5, .72, beam, .1)
        n = round(w.length/3.05)
        for j in range(n):
            s = w.length*(j+.5)/n
            if (j*5+i) % 9 == 1:
                w.panel(s, TERRACE+.5, 1.9, 2.4, rooms[j % 3], .05)
            if m.detail:
                w.panel(w.length*j/n+.12, TERRACE, .2, ROOF-TERRACE-.42, beam, .07)
    if m.detail:
        # Two warm-coloured dividers and planting on the K Street terrace.
        for x in (-12.9, 3.6):
            m.box(x, -14.95, TERRACE+.03, 1.0, 1.75, 1.35, "c98f7c")
        for i in range(7):
            m.box(-8.0+i*1.5, -14.45, TERRACE+.03, 1.0, .6, .5, "8d8980")
            m.ellipsoid(-8.0+i*1.5, -14.45, TERRACE+.85, .52, .4, .5, "68784f", 6, 3)

    # Stepped penthouse with the fan deck sunk behind a raised rim.
    ring = rect(-14.3, -8.1, 13.7, 12.9)
    m.prism(ring, ROOF, 41.4, screen, cap=deck)
    fans = rect(-11.2, -5.4, 8.1, 12.2)
    parapet(m, fans, 41.4, 2.5, beam)
    m.box(.7, 3.2, 41.4, 5.2, 4.7, 6.0, screen, top="8f8a82", bottom=False)
    for x, y in ((-9.8, 2.7), (-1.6, -.2), (-1.6, -3.2)):
        m.column(x, y, 41.4, .85, 1.1, steel, 12 if m.detail else 6, cap=False)
        m.dome(x, y, 42.5, 1.0, .65, metal("cdd1d0"), 12 if m.detail else 6, 3 if m.detail else 2)
    if m.detail:
        for x, y, w, d, h in ((-9.4, 9.8, 1.9, 2.0, 1.5), (-7.2, -.5, 1.9, 1.9, 1.5),
                              (-5.0, 5.0, 1.5, 1.7, 1.4), (-2.8, 8.5, 1.1, 1.4, 1.3),
                              (.9, 11.0, 1.4, 1.8, 1.7), (3.1, 9.7, 1.8, 1.9, 1.5),
                              (5.4, 3.7, 1.9, 1.9, 1.5), (-4.9, -4.2, 1.1, 1.1, 1.1),
                              (1.3, -4.2, 1.1, 1.1, 1.1)):
            m.box(x, y, 41.4, w, d, h, steel, top="d5d3cc", bottom=False)

    # Twin cooling towers in the eastern well, open to the sky.
    well = rect(13.7, -8.1, 19.5, 12.9)
    m.cap(well, ROOF+.03, "6f6e6a")
    for a, b in ((well[0], well[1]), (well[1], well[2]), (well[2], well[3])):
        w = m.wall(a, b)
        w.box(w.length/2, ROOF, w.length, .25, 3.4, screen, -.14)
    for y in (-3.4, 6.4):
        m.box(16.5, y, ROOF+.05, 2.8, 3.8, 2.5, steel, top="b3b7b6", bottom=False)
        n = 14 if m.detail else 8
        m.column(16.5, y, ROOF+2.55, 1.28, .35, "c5c9c8", n, cap="3d4447")
        if m.detail:
            for angle in (.35, 1.92):
                m.box(16.5, y, ROOF+2.92, 2.3, .36, .06, "d7d9d6", angle, bottom=False)

    # Flagpole at the front edge of the main roof.
    m.column(-1.5, -12.3, ROOF, .09, 7.2, steel, 5, .05)

    # Low service wing at the back of the lot.
    rear = [(10.4, 13.32), (19.58, 13.32), (19.52, 27.35), (10.45, 27.15)]
    m.prism(rear, -2.4, 4.6, party, cap="85827b")
    if m.detail:
        north = m.walls(rear)[2]
        north.panel(north.length*.35, 0, 3.4, 3.2, "6d6f6e", .05)
        back = m.wall(NE, NW)
        for j in range(FLOORS):
            for i in range(3):
                back.panel(1.6+i*2.6, SECOND+j*STOREY+.8, 1.4, 1.6, dark, .02)
