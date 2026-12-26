"""ICE Condos west, 12 York Street, Toronto. Balconies trade faces halfway up."""
from math import hypot
from art import circle, glass, metal, pavers, warm

# Plan points in metres, reduced from City of Toronto massing record 2614.
# Four bowed faces, counterclockwise: north, west, south, east.
FACES = [
    [(8.4, 18.9), (5.8, 18.7), (3.3, 18.3), (.8, 17.6), (-1.7, 16.8), (-4, 15.7),
     (-6.3, 14.5), (-8.4, 13), (-10.4, 11.4), (-12.2, 9.6), (-13.9, 7.6)],
    [(-13.9, 7.6), (-13.9, 3.6), (-13.4, -.5), (-12.6, -4.5), (-11.5, -8.5),
     (-10.1, -12.3), (-8.3, -16), (-6.2, -19.5)],
    [(-6.2, -19.5), (-3.8, -19.1), (-1.4, -18.5), (.9, -17.6), (3.1, -16.6), (5.3, -15.4),
     (7.3, -14), (9.2, -12.4), (10.9, -10.6), (12.5, -8.8), (13.9, -6.7)],
    [(13.9, -6.7), (13.3, -.2), (12.2, 6.3), (10.5, 12.7), (8.4, 18.9)],
]
DEPTH = (1.55, 1.8, 1.55, 1.75)
CORE = [p for face in FACES for p in face[:-1]]
CANOPY = [(1.6, 20.3), (-3, 17.7), (-6.9, 14.3), (-10.3, 10.2), (-12.8, 5.6), (-13.8, 3.1),
          (-11.4, -4.9), (-7.8, -12.4), (-3, -19.3), (-.2, -22.4), (5.3, -17.7), (9.9, -12.1),
          (13.4, -5.8), (15.7, 1.1), (11.1, 9.5), (5.1, 17)]
HOLES = [(-1.3, -1.1, 5.24), (1.8, 9.8, 4.24), (9.1, 1.5, 3.35),
         (5.8, -7.7, 3.35), (-1.9, -10.9, 3.35), (-6.1, 5.9, 2.5)]

# Heights: 202.1 m peak and 197 m lower roof are published. The rest is estimated.
FIRST, STOREY, SWAP, FLOORS = 12, 3.07, 28, 56
CROWN, DECK, PARAPET, PEAK = FIRST+FLOORS*STOREY, 191.4, 197, 202.1

PLACE = dict(name="ICE Condos West", at=[-79.382038486, 43.641631143], angle=0,
             group="attraction", view=[0, 0, 98, 17.35, 60, 142],
             replace=[[(-14.9, 8.1), (-14.9, 3.4), (-12.4, -8.8), (-6.6, -20.4), (1, -18.6),
                       (9.8, -13), (14.8, -6.8), (13.2, 6.5), (9, 19.8), (.6, 18.6), (-9, 13.8)]],
             lot=dict(ground=[(-16.4, 8.8), (-16.4, 3.4), (-13.7, -9.5), (-7.3, -22), (1.4, -20.1),
                              (10.7, -14.1), (16.2, -7.3), (14.6, 7), (9.8, 21.4), (.5, 20.1), (-9.9, 15.1)],
                      surface="plaza"))

BLUE = glass("496f8e")
SHADE = glass("36536c")
SPANDREL = glass("86a5b9")
GUARD = glass("a4bfce")
SLAB = metal("d3d3cf")
FRAME = metal("6f8290")
CROWN_GLASS = glass("41657f")
WHITE = metal("eceeeb")
CONCRETE = metal("aaa9a3")
TILE = pavers("c6b79e")
PLANT = metal("8d9598")
ROOM = warm("71889a")


def point(path, t):
    """Point and outward normal at a fraction of one bowed face."""
    runs = [hypot(c-a, d-b) for (a, b), (c, d) in zip(path, path[1:])]
    s = t*sum(runs)
    for i, run in enumerate(runs):
        if s <= run or i == len(runs)-1:
            (a, b), (c, d) = path[i], path[i+1]
            k = s/run
            return a+(c-a)*k, b+(d-b)*k, (d-b)/run, (a-c)/run
        s -= run


def crescent(face, detail):
    """Inner and outer edge of a balcony that tapers into both corners."""
    stops = ((0, .14), (.06, .74), (.2, .95), (.36, 1), (.5, 1), (.64, 1), (.8, .95), (.94, .74), (1, .14)) \
        if detail else ((0, .14), (.1, .84), (.5, 1), (.9, .84), (1, .14))
    inner, outer = [], []
    for t, k in stops:
        x, y, u, v = point(FACES[face], t)
        inner.append((x, y))
        outer.append((x+u*k*DEPTH[face], y+v*k*DEPTH[face]))
    return inner, outer


def strip(m, path, z, top, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def balcony(m, shape, z, under=True):
    inner, outer = shape
    strip(m, outer, z, z+.34, SLAB)
    strip(m, outer, z+.34, z+1.42, GUARD)
    for a, b, c, d in zip(inner, inner[1:], outer, outer[1:]):
        m.quad((*c, z+.34), (*d, z+.34), (*b, z+.34), (*a, z+.34), SLAB)
        if under:
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), CONCRETE)


def occupied(face, bay, floor):
    return (face*31+bay*17+floor*13+(bay+3)*(floor+face)*7+floor*floor*5) % 41 < 6


def rooms(m):
    for f, path in enumerate(FACES):
        # Long survey chords on the east hold two rooms each.
        split = 2 if f == 3 else 1
        for i, wall in enumerate(m.wall(a, b) for a, b in zip(path, path[1:])):
            m.quad((*wall.a, 0), (*wall.b, 0), (*wall.b, CROWN), (*wall.a, CROWN), BLUE)
            width = wall.length/split
            for j in range(split):
                s, bay = width*(j+.5), i*split+j
                for floor in range(FLOORS):
                    if occupied(f, bay, floor):
                        wall.panel(s, FIRST+floor*STOREY+1.36, width*.7, 1.36, ROOM, .07)
            flush = range(0, SWAP) if f in (0, 2) else range(SWAP, FLOORS)
            step = 1 if m.detail else 2
            for floor in flush[::step]:
                wall.panel(wall.length/2, FIRST+floor*STOREY, wall.length, 1.02*step, SPANDREL, .05)
            if m.detail:
                low = FIRST if f in (0, 2) else FIRST+SWAP*STOREY
                for j in range(split):
                    wall.panel(width*j+.07, low, .14, SWAP*STOREY, FRAME, .1)


def balconies(m):
    shapes = [crescent(f, m.detail) for f in range(4)]
    for floor in range(0, FLOORS, 1 if m.detail else 2):
        for f in ((1, 3) if floor < SWAP else (0, 2)):
            balcony(m, shapes[f], FIRST+floor*STOREY, m.detail or floor == SWAP)
    # The last lower balcony becomes an open ledge where the pattern swaps.
    for f in (1, 3):
        balcony(m, shapes[f], FIRST+SWAP*STOREY, m.detail)


def lobby(m):
    for f, path in enumerate(FACES):
        for i, wall in enumerate(m.wall(a, b) for a, b in zip(path, path[1:])):
            wall.panel(wall.length/2, 10.6, wall.length, 1.4, SLAB, .12)
            if (i+f) % 3 == 1:
                wall.panel(wall.length/2, .5, wall.length*.72, 3.4, ROOM, .08)
            if m.detail:
                wall.panel(.12, 0, .24, 10.6, WHITE, .14)
                wall.panel(wall.length/2, 4.6, wall.length, .22, FRAME, .1)


def slope(x, y):
    """Top of the roof slab, highest along its west-northwest edge."""
    return PEAK-3.7*(1-(-.961*x+.276*y+15)/30)


def canopy(m):
    edge = sorted(slope(*p) for p in CANOPY)[-1]
    lift = PEAK-edge
    n = 24 if m.detail else 12
    holes = [circle(x, y, r, n) for x, y, r in HOLES]

    def at(p, drop=0):
        return (*p, slope(*p)+lift-drop)

    start = len(m.faces)
    m.cap(CANOPY, 0, WHITE, holes)
    flat, m.faces[start:] = m.faces[start:], []
    for a, b, c, _ in flat:
        a, b, c = a[:2], b[:2], c[:2]
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
            b, c = c, b
        m.tri(at(a), at(b), at(c), WHITE)
        m.tri(at(a, .8), at(c, .8), at(b, .8), CONCRETE)
    for ring in [CANOPY]+[h[::-1] for h in holes]:
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.quad(at(a, .8), at(b, .8), at(b), at(a), WHITE)
    # Slim props stand between the openings.
    for x, y in ((-7.6, 1.3), (4.7, 4.1), (3.6, -3.6), (-4.8, -6.5), (-3.2, 11.3), (9.4, -4)):
        top = at((x, y), .8)
        if m.detail:
            for dx, dy in ((-1.1, .5), (1.1, -.5)):
                m.beam((x+dx, y+dy, DECK), top, .17, WHITE, 5)
        else:
            m.beam((x, y, DECK), top, .22, WHITE, 3)


def crown(m):
    ring = CORE
    m.sides(ring, CROWN, ring, PARAPET, CROWN_GLASS)
    inside = [(x*.975, y*.975) for x, y in ring]
    m.sides(inside[::-1], DECK, inside[::-1], PARAPET, SHADE)
    for (a, b), (c, d) in zip(zip(ring, ring[1:]+ring[:1]), zip(inside, inside[1:]+inside[:1])):
        m.quad((*a, PARAPET), (*b, PARAPET), (*d, PARAPET), (*c, PARAPET), FRAME)
    m.cap(inside, DECK, TILE)
    for wall in m.walls(ring):
        wall.panel(wall.length/2, CROWN, wall.length, .5, SHADE, .07)
        wall.panel(wall.length/2, 190.3, wall.length, .45, SHADE, .07)
        if m.detail:
            for s in (.07, wall.length/2):
                wall.panel(s, CROWN+.5, .12, PARAPET-CROWN-.5, FRAME, .1)
    # Cooling plant below the north opening and tanks below the southeast one.
    m.box(2, 9.6, DECK, 6.2, 4.2, 2.5, PLANT, -.2, bottom=False)
    if m.detail:
        for x in (.6, 3.5):
            m.column(x, 9.9-(x-.6)*.2, DECK+2.5, 1.15, .35, SHADE, 12, cap=FRAME)
        for i in range(3):
            m.column(4+i*1.8, -7.8+i*.55, DECK, .7, 1.5, WHITE, 10)
        m.box(-2, -11, DECK, 3.6, 2.2, 1.8, PLANT, .25, bottom=False)


def build(m):
    rooms(m)
    lobby(m)
    balconies(m)
    crown(m)
    canopy(m)
    m.light(-15.5, 1, 3, 8, "ffd7a0")
    m.light(1, 19.5, 3, 8, "ffd7a0")
