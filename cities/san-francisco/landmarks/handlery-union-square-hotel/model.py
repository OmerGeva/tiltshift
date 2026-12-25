"""Handlery Union Square Hotel, 351 Geary Street, the former Hotel Stewart.

Local metres. +X runs east along Geary Street and +Y faces the street.
Survey shell and roof levels are listed in source.json. Ornament is our own.
"""
from math import hypot
from art import ashlar, glass, lit, metal, warm

FRONT = 19.5
EAST, WEST = 21.4, -28.2
PLACE = dict(name="Handlery Union Square Hotel", at=[-122.4090043, 37.7869934], angle=9.2,
             group="building", view=[-2, 5, 13, 19.65, 66, 103], detail=60,
             replace=[[(-28.1, -8.8), (-20.8, -8.8), (-20.8, -21.4), (-12, -21.4), (-12, -19.6),
                       (20.2, -20.1), (20.1, 8.2), (21.5, 9.3), (21.4, 20), (-28.1, 20)]])

STONE = ashlar("dccdb8")
PALE = "e6ddcf"
SIDE = "ddd5c8"
TRIM = "e9dcc8"
RUST = metal("95523d")
DEEP = metal("753e30")
IRON = metal("b9ae9e")
ROOF = metal("a8988a")
DARK = glass("435561")
FRAME = metal("eee9df")

BASE = 5.35                       # top of the shopfronts
STOREY = 3.02
BOWS = [-23.2, -17.9, -12.6, -3.9, 2.3, 8.5, 14.9]
FLAT = [(-26.3, 1.85), (-15.25, 1.15), (-8.9, 1.0), (-7.4, 1.0), (-.8, 1.25),
        (5.4, 1.15), (11.7, 1.25), (18.8, 1.75)]
ESCAPES = [(-27.7, -23.2), (-17.7, -12.8), (-3.7, 2.1), (8.8, 14.6)]
PROFILE = [(1.5, 0), (1.2, .55), (.57, .88), (-.57, .88), (-1.2, .55), (-1.5, 0)]

# Outlines run counterclockwise. Roofs are laser levels above the street.
WING = [(WEST, -8.8), (-20.6, -8.8), (-20.6, -21.5), (-12, -21.5), (-12, 14), (-20.4, 14),
        (-20.4, 18.2), (WEST, 18.2), (WEST, 11.2), (-25.8, 11.2), (-25.8, -3.7), (WEST, -3.7)]
WING_WELL = [(-12, 6), (-9.2, 6), (-9.2, 11.2), (-12, 11.2)]
CORE = [(-9.2, -2.2), (-7.1, -2.2), (-7.1, -10.2), (2.95, -10.2), (2.95, 9), (2.95, 12),
        (-12, 12), (-12, 11.2), (-9.2, 11.2), (-9.2, 6), (-12, 6), (-12, -2.2)]
MAIN = [(-7.1, -10.2), (-9.35, -10.2), (-9.35, -21.7), (-4.6, -21.7), (-4.6, -19.8), (8.8, -20),
        (8.8, -22), (13.7, -22), (13.7, -20.2), (20.2, -20.2), (20.1, 8.2), (EAST, 9.3),
        (EAST, FRONT), (WEST, FRONT), (WEST, 18.2), (-20.4, 18.2), (-20.4, 14), (-12, 14),
        (-12, 12), (2.95, 12), (2.95, 9), (13.05, 9), (13.05, 4.1), (2.95, 4.1),
        (2.95, -5.5), (13.05, -5.5), (13.05, -10.2)]


def occupied(*key):
    """A fixed scatter. Around one room in six is lit."""
    n = 17
    for k in key:
        n = (n*31+int(k)*47+11) % 1009
    return (n*n+n//7) % 6 == 0


def pane(m, wall, s, z, w, h, key):
    if m.detail:
        wall.panel(s, z-.09, w+.22, h+.18, FRAME, .05)
    wall.panel(s, z, w, h, warm("5f7682") if occupied(*key) else DARK, .1)
    if m.detail:
        wall.panel(s, z+h*.5-.04, w, .08, FRAME, .13)


def parapet(m, a, b, z, h, paint):
    x, y = b[0]-a[0], b[1]-a[1]
    length = hypot(x, y)
    nx, ny = y/length, -x/length
    c, d = (a[0]-nx*.32, a[1]-ny*.32), (b[0]-nx*.32, b[1]-ny*.32)
    m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), paint)
    m.quad((*d, z), (*c, z), (*c, z+h), (*d, z+h), paint)
    m.quad((*a, z+h), (*b, z+h), (*d, z+h), (*c, z+h), TRIM)


def shell(m):
    m.prism(MAIN, -3, 24.6, SIDE, ROOF)
    m.prism(WING, -3, 27.75, SIDE, ROOF)
    m.prism(CORE, -3, 27.1, SIDE, ROOF)
    # Low roofs in the three enclosed light wells and the narrow rear slot.
    for x0, y0, x1, y1, z in [(-12, 6, -9.2, 11.2, 5.4), (2.95, 4.1, 13.05, 9, 5.2),
                              (2.95, -10.2, 13.05, -5.5, 5.6), (-12, -21.5, -7.1, -2.2, 6)]:
        m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, ROOF)
    for ring, z, h, indices in [(WING, 27.75, 1.05, (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11)),
                                (CORE, 27.1, .65, (2, 3, 4, 5)),
                                (MAIN, 24.6, 1.15, (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11))]:
        for i in indices:
            parapet(m, ring[i], ring[(i+1) % len(ring)], z, h, SIDE)
    # Lift and stair rooms beside the west light well.
    m.box(-8.2, 3.5, 27.1, 6, 6.6, 5, SIDE, top=ROOF, bottom=False)
    m.box(-18.2, -17, 27.75, 3.6, 6, 2.5, metal("bcb9b2"), bottom=False)


def bow(m, u, index):
    ring = [(u+x, FRONT+y) for x, y in PROFILE]
    if not m.detail:
        ring = [ring[0], (u+.85, FRONT+.86), (u-.85, FRONT+.86), ring[-1]]
    top = BASE+6*STOREY
    foot = [(u+(x-u)*.55, FRONT+(y-FRONT)*.3) for x, y in ring]
    for (a, b), (c, d) in zip(list(zip(ring, ring[1:])), list(zip(foot, foot[1:]))):
        m.quad((*a, BASE+.45), (*b, BASE+.45), (*b, top), (*a, top), STONE)
        m.quad((*c, BASE-.1), (*d, BASE-.1), (*b, BASE+.45), (*a, BASE+.45), TRIM)
    walls = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    middle = len(walls)//2
    sides = (1, 2, 3) if m.detail else (0, 1, 2)
    for floor in range(6):
        z = BASE+floor*STOREY
        for part, i in enumerate(sides):
            w = walls[i]
            pane(m, w, w.length/2, z+.82, .9 if i == middle else .56, 1.75, (floor, index, part//2))
            if m.detail and floor:
                w.panel(w.length/2, z-.02, w.length*.72, .5, TRIM, .05)
        if m.detail:
            for w in walls[1:-1]:
                w.panel(w.length/2, z+2.72, w.length, .13, TRIM, .09)
    if m.detail:
        # A plain shell form closes each bow below the cornice.
        for k in range(5):
            x = u+(k-2)*.43
            m.beam((u, FRONT+.93, top-.42), (x, FRONT+.98, top+.36-.06*abs(k-2)), .1, TRIM, 4, .19)


def bracket(m, u, drop=True):
    m.box(u, FRONT+.62, 22.95, .5, 1.24, .95, RUST)
    if m.detail:
        m.box(u, FRONT+.38, 22.1, .44, .76, .85, RUST)
        m.box(u, FRONT+.22, 21.2, .32, .44, .9, DEEP)
        if drop:
            m.box(u, FRONT+.13, 20.1, .2, .26, 1.1, RUST)
        m.beam((u-.26, FRONT+1.02, 22.98), (u+.26, FRONT+1.02, 22.98), .24, DEEP, 7)


def escape(m, a, b):
    y = FRONT+1.32
    mid, width = (a+b)/2, b-a
    for floor in range(6):
        z = BASE+floor*STOREY+.5
        m.box(mid, FRONT+.68, z-.13, width, 1.32, .13, IRON)
        if not m.detail:
            m.quad((b, y, z+.75), (a, y, z+.75), (a, y, z+.95), (b, y, z+.95), IRON)
            continue
        for h in (.18, .95):
            m.rail([(a, FRONT+.1, z+h), (a, y, z+h), (b, y, z+h), (b, FRONT+.1, z+h)], .035, IRON, 3)
        n = round(width/.62)
        for i in range(n):
            p, q = a+width*i/n, a+width*(i+1)/n
            m.wire((p, y, z+.18), (q, y, z+.95), .018, "b9ae9e")
            m.wire((q, y, z+.18), (p, y, z+.95), .018, "b9ae9e")
        if floor < 5:
            foot, head = mid+.85, mid-.55
            for off in (.62, 1.08):
                m.beam((foot, FRONT+off, z), (head, FRONT+off, z+STOREY-.13), .04, IRON, 3)
            for i in range(1, 9):
                t = i/9
                x = foot+(head-foot)*t
                m.wire((x, FRONT+.62, z+(STOREY-.13)*t), (x, FRONT+1.08, z+(STOREY-.13)*t), .022, "b9ae9e")
    if m.detail:
        for x in (mid-.25, mid+.25):
            m.beam((x, y, BASE+5*STOREY+.5), (x, y+.02, 23.7), .04, IRON, 3)


def facade(m):
    w = m.wall((EAST, FRONT), (WEST, FRONT))
    w.panel(w.length/2, BASE, w.length, 24.6-BASE, STONE, .02)
    for i, u in enumerate(BOWS):
        bow(m, u, i)
    for i, (u, width) in enumerate(FLAT):
        for floor in range(6):
            pane(m, w, EAST-u, BASE+.82+floor*STOREY, width, 1.75, (floor, i+20, 5))
            if m.detail:
                w.box(EAST-u, BASE+.6+floor*STOREY, width+.4, .22, .13, TRIM, .11)
    for a, b in ESCAPES:
        escape(m, a, b)
    for u in (-28, -21.3, -19.8, -16.1, -14.4, -10.6, -5.8, -1.8, .2, 4.2, 6.6, 10.5, 12.9, 16.8, 21.1):
        bracket(m, u, u in (-28, -21.3, -19.8, -10.6, -5.8, 4.2, 6.6, 16.8, 21.1))
    # Cornice, stepping outward. The broad crown owns the street edge.
    mid, width = (EAST+WEST)/2, EAST-WEST
    if m.detail:
        m.box(mid, FRONT+.45, 23.6, width, .9, .32, DEEP)
        for i in range(62):
            m.box(WEST+.4+i*.79, FRONT+1.0, 23.67, .34, .3, .25, RUST, top=False)
    m.box(mid, FRONT+.66, 23.92, width+.2, 1.45, .55, RUST)
    m.box(mid, FRONT+.76, 24.47, width+.4, 1.7, .55, metal("a35c45"))
    m.box(mid, FRONT+.7, 25.02, width+.3, 1.6, .28, TRIM)


def street(m):
    w = m.wall((EAST, FRONT), (WEST, FRONT))
    dark, stone = metal("51463f"), ashlar("cbbba5")
    w.panel(w.length/2, -1.2, w.length, BASE+1.2, stone, .04)
    # Seven shop bays, split by stone piers.
    bays = [(-28, -21.4), (-21, -14.2), (-13.8, -6), (-5, 1), (1.4, 7), (7.5, 14), (14.4, 21.2)]
    for i, (a, b) in enumerate(bays):
        s, width = EAST-(a+b)/2, b-a
        ground = -.03-.027*(a+b)/2
        w.panel(s, ground+.35, width-.5, 3.1-ground, dark, .08)
        n = 4 if m.detail else 2
        for j in range(n):
            t = s-width/2+.4+(width-.8)*(j+.5)/n
            on = i in (1, 3, 4) or (i+j) % 3 == 0
            w.panel(t, ground+.55, (width-.8)/n-.12, 2.2, warm("7d8686") if on else DARK, .13)
        if m.detail:
            w.box(s, ground+.1, width-.5, .16, .3, "8e8378", .1)
    # Ribbed fascia to the west and a pale entrance canopy. Signs stay blank.
    m.box(-16.7, FRONT+.55, 4.05, 23, 1.1, 1.3, metal("57483e"))
    if m.detail:
        for i in range(58):
            x = -28.05+i*.4
            m.box(x, FRONT+1.13, 4.1, .1, .08, 1.2, metal("75645a"), top=False, bottom=False)
    m.box(1.1, FRONT+1.85, 4.15, 12.2, 3.7, 1.2, PALE)
    if m.detail:
        m.box(1.1, FRONT+1.87, 4.02, 12.35, 3.8, .16, metal("8d8174"))
        for i in range(5):
            m.box(-3.5+i*2.3, FRONT+2.1, 3.97, .5, .5, .05, lit("ffd59a"))
    m.box(14.3, FRONT+.3, 4.2, 13.9, .6, 1.0, TRIM)
    m.light(1.1, FRONT+2.6, 3.6, 7, "ffc98c")
    m.box(4.1, 22.35, 8.3, .32, 1.9, 2.8, metal("ece8df"))
    if m.detail:
        for z in (8.7, 10.7):
            m.beam((4.1, FRONT+.9, z), (4.1, 21.45, z), .05, dark, 4)


def flanks(m):
    """Plain rendered walls above the lower neighbors, courts and rear."""
    runs = [((WEST, 18.2), (WEST, 11.2), 2, 9.4, 6), ((-25.8, 11.2), (-25.8, -3.7), 4, 9.4, 6),
            ((WEST, -3.7), (WEST, -8.8), 1, 9.4, 6), ((-20.6, -21.5), (-12, -21.5), 2, 13, 4),
            ((-4.6, -19.8), (8.8, -20), 5, 12, 4), ((13.7, -20.2), (20.2, -20.2), 2, 6.8, 6),
            ((20.2, -20.2), (20.1, 8.2), 8, 15.6, 3), ((-12, -21.5), (-12, -2.2), 5, 9.4, 5),
            ((-9.35, -10.2), (-9.35, -21.7), 3, 9.4, 5)]
    # Glazing inside the two east courts.
    for y0, y1 in ((4.1, 9), (-10.2, -5.5)):
        runs += [((13.05, y1), (2.95, y1), 3, 9.4, 5), ((2.95, y0), (13.05, y0), 3, 9.4, 5)]
    for i, (a, b, count, z, floors) in enumerate(runs):
        wall = m.wall(a, b)
        for floor in range(floors):
            for j in range(count):
                pane(m, wall, wall.length*(j+.5)/count, z+floor*STOREY, 1.05, 1.6, (floor, i+40, j))


def roofscape(m):
    for u, y in ((-16.7, 18.9), (17.8, 18.4)):
        m.beam((u, y, 24.6), (u, y, 35.9), .1, IRON, 5, .05)
    # A small flag on the west pole.
    for i in range(7):
        z = 33.2+i*.26
        m.quad((-16.6, 18.9, z), (-13.9, 19.2, z), (-13.9, 19.2, z+.26), (-16.6, 18.9, z+.26),
               "b54b4b" if i % 2 == 0 else "eee9e0")
    m.quad((-16.6, 18.95, 34), (-15.4, 19.09, 34), (-15.4, 19.09, 35.02), (-16.6, 18.95, 35.02), "40506f")
    if not m.detail:
        return
    gear, light = metal("b9bab5"), metal("d6d3ca")
    for i in range(10):
        m.box(-9+i*2.6, 16.4, 24.6, .55, .7, .55, light, bottom=False)
    for i in range(9):
        m.box(17.9, -10+i*2.5, 24.6, .7, .5, .5, light, bottom=False)
    for i in range(6):
        m.box(-3.6+i*2.35, -18.1, 24.6, .5, .6, .5, light, bottom=False)
    # Pale walkways between the roof vents.
    for x, y, w, d, z in [(4, 13.8, 21, .7, 24.64), (14.7, -2.6, .7, 32, 24.64), (3.7, -14.4, 21, .7, 24.64)]:
        m.quad((x-w/2, y-d/2, z), (x+w/2, y-d/2, z), (x+w/2, y+d/2, z), (x-w/2, y+d/2, z), metal("bdb6ab"))
    for x, y, w, d, h in [(-3, 3, 2.1, 1.5, .7), (0, 5.5, 1.6, 1.3, .8), (-4.6, -7.8, 1.2, 1.2, .8),
                          (.8, -4.2, 1.3, 1.6, .7), (-1.4, 8.6, 1.1, .9, .6)]:
        m.box(x, y, 27.1, w, d, h, gear, top=light, bottom=False)
    for x, y, w, d, h in [(-16.4, 4.8, 1.2, 1.4, .8), (-15, -4, 1.3, 1, .7), (-13.7, -19.4, 1.8, 2.2, 1.6),
                          (-23, 3, 1.1, 1.1, .7), (-14.2, -13.4, 1.8, 1.6, 1.5)]:
        m.box(x, y, 27.75, w, d, h, gear, top=light, bottom=False)
    m.rail([(-13.2, -11, 28.2), (-13.2, -4, 28.2), (-15.8, .8, 28.2)], .16, light, 5)
    # Escape ladders rising over the cornice.
    for x in (-25.6, -14.9, -.6, 11.8):
        for off in (-.24, .24):
            m.rail([(x+off, FRONT+1.3, 25.3), (x+off, FRONT+1.1, 26.4), (x+off, FRONT+.2, 26.4),
                    (x+off, FRONT+.1, 25.3)], .035, IRON, 3)


def build(m):
    shell(m)
    facade(m)
    street(m)
    flanks(m)
    roofscape(m)
