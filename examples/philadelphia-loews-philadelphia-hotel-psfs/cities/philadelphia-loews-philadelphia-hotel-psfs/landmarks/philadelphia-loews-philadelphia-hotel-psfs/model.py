"""The former PSFS tower at Twelfth and Market Streets, Philadelphia.

+X runs along Market Street, +Y towards it. The office slab hangs over a
curved banking hall and meets a black service spine across its south end.
"""
from math import cos, pi, sin
from art import ashlar, brick, curved_glass, glass, lit, metal, rectangle, warm


OUTLINE = [[-19.6, -52.3], [20.6, -52.3], [21.5, -44.7], [21.5, -8.5], [21.9, -8.5], [21.9, 3.2],
           [21.3, 3.2], [21.3, 36.5], [19.9, 40], [16.8, 41.7], [-18.2, 41.7], [-18.2, 3.2],
           [-19, 3.2], [-19, -8], [-19.6, -8]]
PLACE = dict(name="Loews Philadelphia Hotel", at=[-75.16033, 39.95145], angle=-8.6,
             group="attraction", view=[0, 2, 104, 17.3, 60, 218], detail=46,
             replace=[OUTLINE],
             lot=dict(ground=[[-20.1, -52.8], [21.1, -52.8], [22.4, -44], [22.4, 37], [20.6, 41], [17, 42.4], [-18.7, 42.4], [-18.7, 3.7], [-20.1, 3.7]],
                      surface="plaza"))

BUFF = brick("ab9f8d")
STONE = ashlar("d8ccb4")
LIMESTONE = ashlar("c9bda6")
BLACK = brick("2f3035")
SOUTH = brick("57544f")
GRANITE = metal("383b41")
GRANITE_EDGE = metal("555a60")
PANE = glass("566b7a")
DEEP = glass("333e47")
HALL = curved_glass("7f948f")
FRAME = metal("c5c5bd")
STEEL = metal("a7adb0")
ROOF = "a39e94"
PALE = "c8c3b6"
SHADE = "35373a"
BLUE = metal("275487")
BLUE_BACK = metal("28394d")
RED = metal("b4503f")
WHITE = metal("d4d1c9")
CONCRETE = ashlar("b8b0a2")
ROOM = warm("827f74")

W, E, S, N = -5.6, 15.9, 3.2, 42.4     # office slab
OVERHANG, FLOOR = 36.7, 3.525           # sixth floor and typical storey
TOP = OVERHANG+27*FLOOR                 # 33rd floor
PIERS = [5+5.9*i for i in range(7)]
WEST, EAST, REAR = -19, 21.9, -8
LEVELS = [28.7, 32.7]+[OVERHANG+FLOOR*i for i in range(27)]
PLANT = 16                              # louvred floor in LEVELS


def occupied(face, floor, bay):
    k = (face*73+floor*179+bay*283+5)*2654435761 % 4294967296
    return (k ^ k >> 15)*48271 % 101 < 15


def ribbon(m, face, a, b, z, h, rooms, key, panes, out=.05, far=True):
    """One band of steel sash. Occupied rooms stay individual at every scale."""
    if m.detail or far:
        face.panel((a+b)/2, z, b-a, h, PANE, out)
    step = (b-a)/rooms
    for i in range(rooms):
        if occupied(key[0], key[1], key[2]+i):
            face.panel(a+step*(i+.5), z+.12, step*.72, h-.2, ROOM, out+.05)
    if m.detail:
        for i in range(panes+1):
            face.panel(a+(b-a)*i/panes, z, .13, h, FRAME, out+.1)
        face.panel((a+b)/2, z+h*.42, b-a, .09, FRAME, out+.09)


def long_side(m, face, key, east):
    """Six bays between projecting limestone piers, with a cantilevered corner."""
    at = (lambda v: v-S) if east else (lambda v: N-v)
    for i, z in enumerate(LEVELS):
        plant = i == PLANT
        h = .72 if plant else 2.05 if i < 2 else 1.78
        base = z+(1.75 if plant else 1.02)
        ends = [(S+.35, 4.6)]+[(a+.42, b-.42) for a, b in zip(PIERS, PIERS[1:])]
        if z >= OVERHANG:
            ends.append((40.8, N-.02))
        if plant:
            lo, hi = sorted((at(S+.35), at(40)))
            face.panel((lo+hi)/2, base, hi-lo, h, DEEP, .05)
            continue
        if not m.detail:
            lo, hi = sorted((at(S+.35), at(N-.02 if z >= OVERHANG else 40)))
            face.panel((lo+hi)/2, base, hi-lo, h, PANE, .05)
        for j, (a, b) in enumerate(ends):
            lo, hi = sorted((at(a), at(b)))
            wide = b-a > 3
            ribbon(m, face, lo, hi, base, h, 2 if wide else 1, (key, i, j*2), 4 if wide else 1, far=False)
    for v in PIERS:
        x = E if east else W
        side = 1 if east else -1
        m.box(x+side*.18, v, 28.3, .5, .78, (138.2 if not east else 137.5 if v < 24 else TOP+.35)-28.3,
              STONE, bottom=False)


def slab(m):
    m.prism(rectangle((W+E)/2, (S+41.3)/2, E-W, 41.3-S), 28.3, OVERHANG, LIMESTONE, cap=False)
    ring = rectangle((W+E)/2, (S+N)/2, E-W, N-S)
    m.prism(ring, OVERHANG, TOP, BUFF, cap=PALE, bottom=True)
    south, east, north, west = m.walls(ring)
    long_side(m, east, 0, True)
    long_side(m, west, 1, False)
    north.box(north.length/2, OVERHANG-.12, north.length+.3, .5, .55, STONE, .1)
    for i, z in enumerate(LEVELS[2:], 2):
        if i == PLANT:
            north.panel(north.length/2, z+1.75, north.length-.1, .72, DEEP, .05)
        else:
            ribbon(m, north, .02, north.length-.02, z+1.02, 1.78, 7, (2, i, 0), 21)
    # Groups of four, six and four on the two floors under the cantilever.
    lower = m.wall((E, 41.3), (W, 41.3))
    for i, z in enumerate(LEVELS[:2]):
        for j, (a, b) in enumerate(((1.1, 6.2), (7, 14.5), (15.3, 20.4))):
            ribbon(m, lower, a, b, z+1, 2.05, 2, (4, i, j*3), (4, 6, 4)[j])
    crown(m)


def crown(m):
    """The executive floor, its corner solarium, and the empty sign enclosure."""
    m.prism([(W, S), (E, S), (E, 23), (8, 23), (8, N), (W, N)], TOP, 137.5, BUFF, cap=PALE)
    for a, b in (((8, 23), (8, N)), ((8, N), (W, N)), ((W, N), (W, S))):
        w = m.wall(a, b)
        w.box(w.length/2, 137.5, w.length, .35, .6, STONE, -.18)
    top = m.wall((W, N), (W, S))
    for j in range(2, 6):
        ribbon(m, top, N-PIERS[j+1]+.42 if j < 6 else 0, N-PIERS[j]-.42, TOP+1.2, 2.4, 2, (5, 3, j), 4)
    face = m.wall((E, S), (E, N))
    for j in range(3):
        ribbon(m, face, PIERS[j]-S+.42, min(PIERS[j+1], 22.8)-S-.42, TOP+1.2, 2.4, 2, (6, 2, j), 4)
    face = m.wall((8, N), (W, N))
    ribbon(m, face, .4, 9, TOP+1.2, 2.4, 3, (7, 4, 1), 8)
    room = m.walls([(8, 23), (13.2, 23), (13.2, 39.8), (8, 39.8)])
    for w in room[1:3]:
        w.panel(w.length/2, TOP, w.length, 3.8, DEEP, 0)
        n = 8 if w is room[1] else 3
        for i in range(n):
            if i in (1, 4, 5):
                w.panel(w.length*(i+.5)/n, TOP+.3, w.length/n*.75, 2.8, ROOM, .06)
            if m.detail:
                w.panel(w.length*i/n, TOP, .12, 3.8, FRAME, .1)
    m.box(12.15, 32.75, 135.75, 8.3, 19.7, .5, WHITE, top=PALE)
    m.box(E-.18, 32.7, TOP, .35, 19.4, .95, STONE)
    m.box(11.95, N-.18, TOP, 7.9, .35, .95, STONE)
    sign(m)


def sign(m):
    """Blank blue panels in a plain steel frame. No letters are drawn."""
    z, top = 138.7, 147.0
    end = [(2.12*cos(a)-2.3, 40.1+2.12*sin(a)) for a in [pi*i/6 for i in range(7)]]
    path = [(5.7, 5), *end, (-4.42, 5)]
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), BLUE)
        m.quad((*b, z), (*a, z), (*a, top), (*b, top), BLUE_BACK)
        if m.detail:
            for h in (z, top):
                m.beam((*a, h), (*b, h), .13, STEEL, 4)
    if m.detail:
        for i in range(9):
            t = i/8
            y = 5+35.1*t
            right = 5.7-5.88*t
            m.beam((-4.42, y, top-.2), (right, y, top-.2), .11, STEEL, 4)
            m.beam((-4.42, y, 137.5), (-4.42, y, top), .1, STEEL, 4)
            m.beam((right, y, 137.5), (right, y, top), .1, STEEL, 4)
            if i < 8:
                y2, r2 = y+35.1/8, right-5.88/8
                m.beam((-4.42, y, top-.2) if i % 2 else (right, y, top-.2),
                       (r2, y2, top-.2) if i % 2 else (-4.42, y2, top-.2), .08, STEEL, 3)
    m.beam((-2.3, 40.8, 137.5), (-2.3, 40.8, 155), .09, WHITE, 4, .05)


def spine(m):
    """Elevators and stairs in glazed black brick, stepped at the roof."""
    m.prism([(WEST, REAR), (-13.7, REAR), (-13.7, S), (WEST, S)], 0, 142.6, BLACK, cap=ROOF)
    m.prism([(-13.7, REAR), (5, REAR), (5, S), (-13.7, S)], 0, 146, BLACK, cap=ROOF)
    m.prism([(5, REAR-.5), (EAST, REAR-.5), (EAST, S), (5, S)], 0, 150.2, BLACK, cap="b3b5b4")
    back = m.wall((WEST, REAR), (EAST, REAR))
    back.panel(21.4, 28, 17.4, 117.6, SOUTH, .03)
    m.wall((5, REAR-.5), (EAST, REAR-.5)).panel(5.2, 28, 10.4, 121.8, SOUTH, .03)
    for x, y, w, d, h in ((-16.3, -2.4, 5.3, 11.2, 142.6), (-4.35, -2.4, 18.7, 11.2, 146)):
        for a, b, p, q in ((x, y-d/2+.15, w, .3), (x, y+d/2-.15, w, .3), (x-w/2+.15, y, .3, d-.6)):
            m.box(a, b, h, p, q, .75, BLACK, top=STEEL, bottom=False)
    east = m.wall((EAST, REAR-.5), (EAST, S))
    inner = m.wall((EAST, S), (E, S))
    north = m.wall((W, S), (WEST, S))
    west = m.wall((WEST, S), (WEST, REAR))
    southeast = m.wall((5, REAR-.5), (EAST, REAR-.5))
    for i, z in enumerate(LEVELS+[TOP]):
        z += 1.02
        if i == PLANT:
            east.panel(7, z+.7, 9, .72, DEEP, .05)
            continue
        ribbon(m, east, 2.6, east.length-.02, z, 1.78, 3, (8, i, 1), 8)
        ribbon(m, inner, 1.5, 4.7, z, 1.78, 1, (9, i, 2), 3)
        ribbon(m, back, 1.2, 5.6, z, 1.78, 1, (12, i, 5), 4)
        ribbon(m, southeast, 12.4, 15.5, z, 1.78, 1, (13, i, 3), 3)
        if z > 38:
            for j, a in enumerate((2.1, 7.7)):
                ribbon(m, north, a, a+4.4, z, 1.78, 1, (10, i, j*4), 4)
            for j, a in enumerate((1, 6)):
                ribbon(m, west, a, a+4.1, z, 1.78, 1, (11, i, j*3+1), 4)
    # Open plant galleries turn the east corners below the roof.
    for z in (139.4, 143.2):
        for w in (east, inner):
            w.panel(w.length/2, z, w.length-.05, 1.35, SHADE, .06)
            w.panel(w.length/2, z-.2, w.length, .2, STEEL, .08)
    for w in (east, inner, southeast):
        w.box(w.length/2, 149.75, w.length+.3, .4, .5, STEEL, .05)
    if m.detail:
        for i in range(7):
            east.panel(1.1+i*1.6, 147.6, .65, .55, DEEP, .05)


def mast(m):
    """Tapering antenna tower. Its highest survey return is 224.2 m up."""
    x, y = .6, -2.2
    rings = [(146, 3.45), (157, 2), (167, 1.35), (184, .92), (202, .62)]
    if m.detail:
        rings = [(146, 3.45), (151.5, 2.7), (157, 2), (162, 1.65), (167, 1.35), (172.5, 1.2), (178, 1.05),
                 (184, .92), (190, .8), (196, .7), (202, .62)]
    corner = ((-1, -1), (1, -1), (1, 1), (-1, 1))

    def at(i, j):
        z, r = rings[i]
        a, b = corner[j % 4]
        return x+a*r, y+b*r, z
    for i in range(len(rings)-1):
        color = RED if (i % 2 if not m.detail else i//2 % 2) == 0 else WHITE
        for j in range(4):
            m.beam(at(i, j), at(i+1, j), .19 if i < 4 else .14, color, 4 if m.detail else 3)
            if m.detail:
                m.beam(at(i+1, j), at(i+1, j+1), .09, color, 3)
                m.beam(at(i, j), at(i+1, j+1), .08, color, 3)
                m.beam(at(i, j+1), at(i+1, j), .08, color, 3)
    m.column(x, y, 201.6, 1.55, 1.3, RED, 8)
    m.beam((x, y, 202.8), (x, y, 214), .3, WHITE, 5, .22)
    m.beam((x, y, 214), (x, y, 224.2), .2, RED, 5, .1)
    m.column(x, y, 202.9, .42, .55, lit("ff4b35"), 6)
    m.column(x, y, 223.9, .25, .4, lit("ff4b35"), 6)
    if m.detail:
        for z in (206, 209, 212, 216, 219, 222):
            m.beam((x-.85, y, z), (x+.85, y, z), .06, WHITE, 3)
        for a, b, z, r in ((-3.2, -5.2, 149, 1.2), (3.8, 1.7, 150, .95), (3.6, -5.7, 148.4, .8)):
            m.ellipsoid(a, b, z, r, .3, r, WHITE, 10, 4, .5)
            m.beam((a, b, 146), (a, b, z), .1, STEEL, 4)
    m.box(-9.5, -1.4, 146, 4.4, 3.8, 1.3, STEEL, bottom=False)
    m.box(-9.2, -6, 146, 5.6, 2.4, .9, ROOF, bottom=False)
    if m.detail:
        for a, b in ((-16.4, -5.5), (-15.2, .6), (-17.6, -.4)):
            m.box(a, b, 142.6, 1.1, 1.1, 1.1, STEEL, bottom=False)
        m.beam((20.4, 1.7, 150.2), (20.4, 1.7, 153.5), .09, STEEL, 4)


def bank(m):
    """Polished granite and tall hall windows turn the street corner in one curve."""
    n = 10 if m.detail else 6
    cx, cy, r = 16.1, 36.5, 5.2
    arc = [(cx+r*cos(pi*i/(2*n)), cy+r*sin(pi*i/(2*n))) for i in range(n+1)]
    path = [(21.3, 3.2), *arc, (W, 41.7)]
    ring = [(E, 3.2), *path, (W, 40), (E, 40)]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        wall = m.wall(a, b)
        s, length = wall.length/2, wall.length
        curve = 0 < i < len(path)-2
        for z, h, tint in ((0, 1, GRANITE), (1, 3.1, DEEP), (4.1, 2.4, GRANITE), (6.5, 9, HALL), (15.5, 7.5, GRANITE)):
            wall.panel(s, z, length, h, tint, 0)
        cells = 1 if curve else 11 if i == 0 else 7
        for j in range(cells):
            c = length*(j+.5)/cells
            if not curve:
                if j % 4 != 2:
                    wall.panel(c, 1.2, length/cells*.8, 2.6, ROOM, .05)
                if j % 3 == 1:
                    wall.panel(c, 6.8, length/cells*.8, 3.7, ROOM, .05)
            if m.detail:
                wall.panel(length*j/cells, 6.5, .12, 9, FRAME, .08)
                wall.panel(length*j/cells, 15.5, .05, 7.4, GRANITE_EDGE, .04)
        if not curve:
            for j in range(0, cells+1, 4):
                wall.box(min(length-.4, max(.4, length*j/cells)), 1, .7, .3, 14.5, GRANITE, .06)
        if m.detail:
            for z in (6.45, 8.75, 11, 13.25, 15.4):
                wall.panel(s, z, length, .13, FRAME, .1)
            for z in (17.9, 20.4):
                wall.panel(s, z, length, .05, GRANITE_EDGE, .04)
        wall.panel(s, 22.85, length, .3, STEEL, .04)
    m.cap(ring, 23, ROOF)
    # Entrance canopies are measured in outline and simplified in profile.
    m.box(5, 43.9, 3.25, 21, 3.8, .45, STEEL)
    m.box(21.65, 20, 3.25, .9, 32, .4, STEEL)
    # The recessed mezzanine band carries the tower down to the curved hall.
    band = [(W, S), (17.8, S), (17.8, 41.65), (W, 41.65)]
    m.prism(band, 23, 28.3, GRANITE, cap=ROOF)
    for k, (wall, rooms) in enumerate(((m.wall(band[1], band[2]), 7), (m.wall(band[2], band[3]), 5))):
        ribbon(m, wall, .5, wall.length-.5, 23.4, 1.85, rooms, (14, 3+k, 2), rooms*3)


def west_base(m):
    ring = [(-18.2, S), (W, S), (W, 41.7), (-18.2, 41.7)]
    m.prism(ring, 0, 36.3, LIMESTONE, cap=PALE)
    face = m.wall((W, 41.7), (-18.2, 41.7))
    s, w = face.length/2, face.length
    face.panel(s, 0, w, 28.3, GRANITE, .04)
    for i, (z, h) in enumerate(((1, 4.3), (7.1, 5.2), (14.2, 4.6), (20.9, 4.7), (29.5, 2), (33, 2))):
        ribbon(m, face, .7, w-.7, z, h, 4, (15, i+2, 1), 8, out=.09)
    face.box(s, 36.3, w, .35, .6, LIMESTONE, -.18)
    m.box(-16, 10.7, 36.3, 4, 6, 2.9, SOUTH, top=ROOF, bottom=False)


def annex(m):
    """The 1990s hotel wing south of the spine. Facade divisions are estimated."""
    well = [(-14.2, -37), (-14.2, -17), (-4.7, -17), (-4.7, -37)]
    main = [(-15.3, -41), (11.4, -41), (11.4, -44.7), (21.5, -44.7), (21.5, -12), (19.4, -12),
            (19.4, REAR-.5), (5, REAR-.5), (5, REAR), (-15.3, REAR)]
    south = [(-19.6, -52.3), (20.6, -52.3), (20.6, -44.7), (11.4, -44.7), (11.4, -41), (-15.3, -41),
             (-15.3, -37.7), (-19.6, -37.7)]
    west = [(-19.6, -37.7), (-15.3, -37.7), (-15.3, REAR), (-19.6, REAR)]
    m.sides(main, 0, main, 28.3, CONCRETE)
    m.cap(main, 27.5, PALE, [well])
    m.prism(south, 0, 22.7, CONCRETE, cap="8f897e")
    m.prism(west, 0, 19.5, CONCRETE, cap=PALE)
    hole = well[::-1]
    for a, b in zip(well, well[1:]+well[:1]):
        m.quad((*a, 23.6), (*b, 23.6), (*b, 27.5), (*a, 27.5), "8d8a83")
    m.cap(hole, 23.6, "77756f")
    for a, b in zip(main, main[1:]+main[:1]):
        # A real parapet needs its inside face as well.
        m.quad((*b, 27.5), (*a, 27.5), (*a, 28.3), (*b, 28.3), CONCRETE)
        if m.detail and b != (5, REAR) and a != (5, REAR):
            m.beam((*a, 28.3), (*b, 28.3), .16, STEEL, 4)
    for y in (-21.7, -31.2):
        m.box(-9.3, y, 24, 6.4, 6.9, 3.8, STEEL, top=WHITE, bottom=False)
        for d in (-1.7, 1.7):
            m.column(-9.3, y+d, 27.8, 1.4, .35, SHADE, 12 if m.detail else 6)
    for x, y, w, d, h in ((8.2, -17.6, 3.6, 2, 1.4), (11.7, -20.4, 1.7, 4.4, 1.6), (16.4, -25.5, 2.6, 3, 1.5),
                          (16.6, -35, 3, 3.1, 1.5), (11.6, -36.8, 3.8, 1.9, 1.3)):
        m.box(x, y, 27.5, w, d, h, STEEL, bottom=False)
    east = m.wall((21.5, -44.7), (21.5, -12))
    n = 6
    step = east.length/n
    for i, (z, h) in enumerate(((6.8, 2.5), (12.2, 3), (17.6, 3), (23, 2.6))):
        for j in range(n):
            ribbon(m, east, step*j+.55, step*(j+1)-.55, z, h, 2, (16, i, j*2), 4)
    for j in range(n):
        if j in (0, 1):
            east.panel(step*(j+.5), .1, step-1, 4.3, SHADE, .05)
        else:
            east.panel(step*(j+.5), .7, step-1, 3.7, DEEP, .05)
            if j % 2:
                east.panel(step*(j+.5), .9, step-1.4, 3, ROOM, .1)
    east.box(east.length/2, 4.8, east.length, .7, .4, STEEL, .3)
    walls = ((m.wall((-19.6, -52.3), (20.6, -52.3)), 7), (m.wall((20.6, -52.3), (20.6, -44.7)), 1),
             (m.wall((-19.6, REAR), (-19.6, -52.3)), 7))
    for k, (wall, bays) in enumerate(walls):
        step = wall.length/bays
        for i, z in enumerate((6.8, 12.2)):
            for j in range(bays):
                ribbon(m, wall, step*j+.9, step*(j+1)-.9, z, 1.9, 2, (17+k, i, j*2), 4)
        wall.box(wall.length/2, 0, wall.length, .3, 1, GRANITE, .05)


def build(m):
    bank(m)
    west_base(m)
    slab(m)
    spine(m)
    mast(m)
    annex(m)
    for x, y in ((12, 44.5), (0, 44.5), (22.3, 10), (22.3, 28)):
        m.light(x, y, 2.9, 6.5, "ffd29a")
