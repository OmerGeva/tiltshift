"""Rise, the west residential tower of Brickell City Centre, Miami.

The long axis runs along Y. Zero is street level. Only the tower and the
part of the base directly below it are modelled. The rest of the shared
retail podium, its garden and the glass canopy belong to the map.
"""
from art import clear_glass, glass, metal, rectangle, warm, water

HALF, SOUTH, NORTH = 15, -37.9, 38.6

PLACE = dict(name="Rise at Brickell City Centre", at=[-80.194665696, 25.766867529],
             group="attraction", angle=1.93, view=[0, 0, 80, 17.6, 60, 128], detail=60,
             replace=[[-HALF, -38.6, HALF, NORTH]],
             lot=dict(ground=[-15.4, -39, 15.4, 39], surface="plaza"))

SLAB = metal("e6e8e6")
FLOOR = metal("cfd5d6")
FRAME = metal("eceeec")
CREST = metal("d3d8d9")
FIN = metal("aab2b6")
PANEL = metal("b4babc")
SHADE = metal("7f888d")
GLASS = glass("4f7387")
BAY = glass("64859a")
DEEP = glass("35474f")
ROOF = "d3d1ca"   # solid: raised paving would fade into the live map
PLANT = metal("c3c9ca")
FAN = metal("596166")
POOL = water("4aa6b4")
RAIL = clear_glass("a9cbd4")
ROOM = (warm("71858f"), warm("7d8c91"), warm("667d89"))

DECK = 33.1
TOP = 158.8
RIDGE = 1.0          # the frame is level south of this line
FALL = .397          # metres of drop per metre north
CORE = 12.9
EDGE = 14.35
# Surveyed slab tops. The regular floors are 3.1 m apart.
FLOORS = [37.5 + 3.1*i for i in range(33)] + [140.3, 144.1, 147.7, 151.7, 155.3]


def crown(v, lift=0):
    return TOP + lift - max(0, v-RIDGE)*FALL


def soffit(v):
    """Underside of the raised south end."""
    return 38 + max(0, -14-v)*.425


def ramp(m, u0, u1, v0, v1, low, high, tint, under=False):
    """A block whose bottom and top each run straight from v0 to v1."""
    a, b, c, d = (u0, v0, low[0]), (u1, v0, low[0]), (u1, v1, low[1]), (u0, v1, low[1])
    e, f, g, h = (u0, v0, high[0]), (u1, v0, high[0]), (u1, v1, high[1]), (u0, v1, high[1])
    m.quad(a, b, f, e, tint)
    m.quad(b, c, g, f, tint)
    m.quad(c, d, h, g, tint)
    m.quad(d, a, e, h, tint)
    m.quad(e, f, g, h, tint)
    if under:
        m.quad(d, c, b, a, tint)


def base(m):
    # The tower's own slice of the podium reaches both streets.
    m.box(0, 0, 0, 29.2, 76.2, 5.6, DEEP, top=False, bottom=False)
    m.box(0, 0, 5.6, 29.9, 77, DECK-5.6, PANEL, top=ROOF)
    for wall in (m.wall((-15, -38.5), (15, -38.5)), m.wall((15, 38.5), (-15, 38.5))):
        # Overlapping bands of metal cladding between dark garage louvers.
        for z, s, w in ((9.3, 11.4, 21), (13.7, 18.1, 22), (18.1, 11, 19.6),
                        (22.5, 17, 24), (26.9, 12.6, 23)):
            wall.panel(s, z, w, 1.6, SHADE, .06)
        wall.box(15, 5.2, 28, 1.5, .4, FRAME, .74)
        for s in (10.9, 19.1):
            wall.panel(s, .5, 4.4, 4.1, ROOM[0], -.32)
        if m.detail:
            for s in (4.2, 8.4, 15, 21.6, 25.8):
                wall.box(s, 0, .35, .3, 5.2, FIN, -.2)
            for i in range(11):
                wall.panel(15, 7.2+i*2.35, 29.6, .1, SHADE, .1)
    # The sides normally face the shared podium. Keep them quiet but not blank.
    for wall in (m.wall((15, -38.5), (15, 38.5)), m.wall((-15, 38.5), (-15, -38.5))):
        for z, s, w in ((9.3, 25, 44), (13.7, 49, 50), (18.1, 27, 48),
                        (22.5, 47, 54), (26.9, 30, 52)):
            wall.panel(s, z, w, 1.6, SHADE, .06)
        for s in (12, 25, 38.5, 52, 65):
            wall.panel(s, .5, 8.4, 4.1, GLASS, -.32)
        if m.detail:
            for i in range(11):
                wall.panel(38.5, 7.2+i*2.35, 76.6, .1, SHADE, .1)
    m.light(0, 40, 4, 8, "ffd6a0")
    m.light(0, -40, 4, 8, "ffd6a0")


def shaft(m):
    # Recessed lobby on the garden deck, then the glass body with its raised toe.
    m.box(0, 10.5, DECK, 22, 49, 5, DEEP, top=False, bottom=False)
    ramp(m, -11, 11, -27, -14, (DECK, DECK), (soffit(-27), soffit(-14)), DEEP)
    toe, bend, back = -36.1, -14, 36.7
    for s in (-1, 1):
        ring = [(toe, soffit(toe)), (bend, 38), (back, 38), (back, 144.1), (28.4, 144.1),
                (28.4, 148), (18.3, 148), (18.3, 151.7), (toe, 151.7)]
        face = [(s*CORE, v, z) for v, z in ring]
        # Split at the roof steps, so every face stays convex.
        for path in ((0, 1, 2, 3, 4), (0, 4, 5, 6), (0, 6, 7, 8)):
            pts = [face[i] for i in path]
            for p, q in zip(pts[1:], pts[2:]):
                m.tri(pts[0], *((p, q) if s > 0 else (q, p)), GLASS)
    m.quad((-CORE, toe, soffit(toe)), (CORE, toe, soffit(toe)), (CORE, toe, 151.7), (-CORE, toe, 151.7), GLASS)
    m.quad((CORE, back, 38), (-CORE, back, 38), (-CORE, back, 144.1), (CORE, back, 144.1), GLASS)
    m.quad((-EDGE, -37.6, soffit(-37.6)-.5), (-EDGE, -14, 37.4), (EDGE, -14, 37.4), (EDGE, -37.6, soffit(-37.6)-.5), SLAB)
    # Raking legs under the lifted corner.
    for s in (-1, 1):
        for a, b in (((s*8, -29.5), (s*12.4, -35.6)), ((s*8, -29.5), (s*4, -35.6)),
                     ((s*11.2, -19.5), (s*12.6, -26))):
            m.beam((*a, DECK), (*b, soffit(b[1])-.3), .48, FRAME, 6 if m.detail else 4)


def balconies(m):
    for z in FLOORS:
        south = -37.6 if z > 47.6 else -14-(z-38)/.425
        north = min(37.9, RIDGE+(TOP-1.1-z)/FALL)
        south = min(south, -13.5)
        y, d = (south+north)/2, north-south
        m.box(0, y, z-.34, 2*EDGE, d, .34, SLAB, top=FLOOR)
        if m.detail and z < 154:
            n = z+1.08
            for s in (-1, 1):
                x = s*(EDGE-.12)
                # Stop short of the sloping frame on the top floors.
                end = north-(3 if z > 143 else .12)
                a, b = (south+.12, end) if s > 0 else (end, south+.12)
                m.quad((x, a, z), (x, b, z), (x, b, n), (x, a, n), RAIL)
            if z > 47.6:
                m.quad((-EDGE, south+.12, z), (EDGE, south+.12, z), (EDGE, south+.12, n), (-EDGE, south+.12, n), RAIL)
            if z < 143:
                m.quad((EDGE, north-.12, z), (-EDGE, north-.12, z), (-EDGE, north-.12, n), (EDGE, north-.12, n), RAIL)


# Glass bays interrupt the balconies and shift sideways up the long faces.
# Position along Y, width, lower and upper floor. None reaches the roof frame.
LONG = [(-29.2, 2.7, 11, 24), (-26.1, 2.7, 24, 38), (-20.6, 2.7, 0, 13),
        (-14.6, 3.1, 0, 9), (-11.4, 3.1, 8, 38), (-4.3, 2.7, 15, 30),
        (-1.2, 2.7, 0, 15), (5.6, 3.1, 4, 38), (12.4, 2.7, 0, 38),
        (18.7, 2.7, 17, 38), (21.8, 2.7, 0, 17), (28.8, 2.7, 9, 38)]
SHORT = [(-4.6, 2.7, 0, 20), (-1.5, 2.7, 20, 38), (6.8, 2.7, 0, 38)]


def bays(m):
    def strip(face, s, wide, low, high, cap):
        z = FLOORS[low]-.34 if low else 37.2
        top = cap if high > 37 else min(cap, FLOORS[high]-.34)
        # Glass turns the corner to the balcony face. A deep fin closes one edge.
        face.box(s, z, wide, 1.5, top-z, BAY, .72, SLAB)
        face.box(s+wide/2+.15, z, .3, 1.7, top-z, FIN, .78)
        for f in FLOORS:
            if z+1 < f < top-.5:
                face.panel(s, f-.24, wide, .24, SLAB, 1.51)

    for s in (-1, 1):
        face = m.wall((CORE, -36), (CORE, 36)) if s > 0 else m.wall((-CORE, 36), (-CORE, -36))
        for v, wide, low, high in LONG:
            # The west face uses the same rhythm in the opposite order.
            v = v if s > 0 else -v
            while low < 37 and FLOORS[low]-.8 < soffit(v-1.6):
                low += 1
            strip(face, 36+s*v, wide, low, high, crown(v+wide/2+.5)-.9)
    north = m.wall((CORE, 36.7), (-CORE, 36.7))
    south = m.wall((-CORE, -36.1), (CORE, -36.1))
    for u, wide, low, high in SHORT:
        strip(north, CORE-u, wide, low, high, 143.4)
        strip(south, CORE+u, wide, max(low, 4), high, TOP-.9)


def rooms(m):
    """A sparse, irregular set of occupied rooms, identical at both scales."""
    faces = [(m.wall((CORE, -36), (CORE, 36)), 15, 1), (m.wall((-CORE, 36), (-CORE, -36)), 15, -1),
             (m.wall((-CORE, -36.1), (CORE, -36.1)), 5, 0), (m.wall((CORE, 36.7), (-CORE, 36.7)), 5, 0)]
    for j, (face, n, way) in enumerate(faces):
        step = face.length/n
        for f, z in enumerate(FLOORS[:-1]):
            if j == 2 and z < 47:
                continue
            for i in range(n):
                s = step*(i+.5)
                v = (s-36)*way
                if way and (z < soffit(v-2)+.3 or z+2.6 > (144.1 if v > 26 else 148 if v > 16 else 151.7)):
                    continue
                if not way and z > (147 if j == 2 else 139):
                    continue
                key = (f*37 + i*61 + j*29 + f*i*7 + (f*f) % 11*5) % 101
                if key < 13:
                    face.panel(s, z+.05, 3.1 if key % 3 else 2.2, 2.45, ROOM[key % 3], .06)
                elif m.detail and key % 2:
                    face.panel(s, z+.05, .12, 2.65, FIN, .06)
                if m.detail and i and key % 3 == 0 and z > 47:
                    # Thin screens divide neighboring balconies.
                    face.box(step*i, z, .1, 1.2, 2.7, FIN, .6)


def roof(m):
    # Terraces step down below the sloping frame.
    for v0, v1, z in ((-36.1, 18.3, 151.7), (18.3, 28.4, 148), (28.4, 36.7, 144.1)):
        m.cap([(-CORE, v0), (CORE, v0), (CORE, v1), (-CORE, v1)], z, ROOF)
    for v, z0, z1 in ((18.3, 148, 151.7), (28.4, 144.1, 148)):
        m.quad((CORE, v, z0), (-CORE, v, z0), (-CORE, v, z1), (CORE, v, z1), GLASS)
    # Glazed screen walls carry the frame past the last floor.
    for s in (-1, 1):
        a, b = sorted((s*CORE, s*(CORE-.5)))
        ramp(m, a, b, -36.1, RIDGE, (151.6, 151.6), (TOP-.8,)*2, GLASS)
        ramp(m, a, b, RIDGE, 18.3, (151.6, 151.6), (TOP-.8, crown(18.3)-.8), GLASS)
        ramp(m, a, b, 18.3, 28.4, (147.9, 147.9), (crown(18.3)-.8, crown(28.4)-.8), GLASS)
        ramp(m, a, b, 28.4, 36.7, (144, 144), (crown(28.4)-.8, crown(36.7)-.8), GLASS)
    m.box(0, -35.85, 151.6, 2*CORE, .5, 6.4, GLASS, top=False, bottom=False)
    # White frame: two long rails, both ends and a central spine.
    for s in (-1, 1):
        a, b = sorted((s*HALF, s*8.6))
        ramp(m, a, b, SOUTH, RIDGE, (TOP-.9,)*2, (TOP,)*2, FRAME, True)
        a, b = sorted((s*HALF, s*10.2))
        ramp(m, a, b, RIDGE, NORTH, (TOP-.9, crown(NORTH)-.9), (TOP, crown(NORTH)), FRAME, True)
        a, b = sorted((s*11.5, s*10.2))
        ramp(m, a, b, -35.8, RIDGE, (TOP-.1,)*2, (TOP+1,)*2, CREST)
        ramp(m, a, b, RIDGE, 37.2, (TOP-.1, crown(37.2)-.1), (TOP+1, crown(37.2)+1), CREST)
    m.box(0, -34.95, TOP-.9, 17.2, 5.9, .88, FRAME)
    m.box(0, -35.15, TOP-.1, 20.4, 1.3, 1.1, CREST)
    m.box(0, 37.7, crown(NORTH)-.9, 20.4, 1.8, 1.0, FRAME)
    ramp(m, -1.7, 1.9, -11.5, 4.6, (157.3,)*2, (158.3,)*2, FRAME, True)
    ramp(m, -1.7, 1.9, 4.6, 37, (157.3, 144.5), (158.3, 145.5), FRAME, True)
    # Rooftop plant.
    m.box(1.5, -25.4, 151.7, 17, .5, 6.8, CREST, bottom=False)
    m.box(4.7, -20, 151.7, 11, 8.8, 4.7, PLANT, bottom=False)
    m.box(6.3, -12.6, 151.7, 7, 2.8, 3.2, PLANT, bottom=False)
    m.box(9, 1.2, 151.7, 3, 5, 6.6, PLANT, bottom=False)
    m.box(-7, 4.5, 151.7, 4.4, 7.6, 3.3, PLANT, bottom=False)
    m.box(5.6, 9.4, 151.7, 3, 8, 3, PLANT, bottom=False)
    for v in (-21.5, -12.7):
        m.box(-4.4, v, 151.7, 4.8, 5.6, 7.7, PLANT, bottom=False)
        for d in (-1.35, 1.35):
            m.column(-4.4, v+d, 159.4, 1.15, .75, FAN, 12 if m.detail else 6)
    if m.detail:
        for u, v, w in ((-5.3, 13.2, 1.4), (4.3, 1.5, 1.6), (3.6, -5.5, 1.3), (-5.6, -3, 1.6)):
            m.box(u, v, 151.7, w, 3.2, 1.5, PLANT, bottom=False)
        for v in (1.5, 4.5, 7.5):
            m.beam((3.1, v-2, 153), (3.1, v+1, 153), .14, POOL, 5)
    # Private terraces with plunge pools either side of the spine.
    for v, z, w in ((32.8, 144.1, 4.2), (22.9, 148, 3)):
        for u in (-4.9, 5.1):
            m.box(u, v, z, w+1.4, 3.2, .9, FRAME, bottom=False)
            m.quad(*[(*p, z+.93) for p in rectangle(u, v, w, 2)], POOL)


def build(m):
    base(m)
    shaft(m)
    balconies(m)
    bays(m)
    rooms(m)
    roof(m)
