"""951 Brickell Avenue. Local +X runs south along the tower, +Y runs east.

The avenue is on the negative Y side. Heights count from the west sidewalk.
"""
from math import hypot
from art import circle, glass, metal, warm


PLACE = dict(name="The Plaza on Brickell, West Tower", at=[-80.19071776, 25.76462071],
             group="building", angle=-103.3, view=[0, 0, 68, 17.95, 62, 150], detail=70,
             # The mask ends at the east wall line. The shared garage beyond it stays on the map.
             replace=[[(-31.4, -5.9), (-30.2, -9.9), (-20.4, -9.9), (-20.4, -14.3), (19.4, -14.3),
                       (26.1, -13.3), (26.1, -9.8), (29.9, -9.7), (31.7, 0), (29.9, 9.7),
                       (-30.2, 9.7), (-31.4, 5.9)]],
             lot=dict(ground=[(-32.6, -7), (-31.3, -12.4), (-21.4, -16.6), (20.4, -16.6), (27.2, -14.2),
                              (30.9, -10.6), (32.2, 0), (30.9, 10.2), (-31, 10.2), (-32.6, 7)],
                      surface="plaza"))

WHITE = "eff1ed"
SHADE = "d9dedc"
SOFFIT = "ccd3d2"
ROOF = "b9bcb7"
PAVING = "c3bfb6"
TEAL = glass("3b8584")
DOOR = glass("36595d")
RAIL = glass("7dbab6")
LOUVER = metal("8c9899")
PLANT = metal("c5cac9")
DARK = metal("39434a")
ROOM = [warm(c) for c in ("8d8068", "867a70", "938268")]

# Slab tops seen by the laser survey. The loggia spans the first seven storeys above the shops.
LOW = [6.3, 9.8, 12.95, 15.95, 18.95, 21.95, 24.95, 27.95]
HIGH = [31.0, 34.3] + [37.3 + 2.946*i for i in range(29)]
NORTH, MIDDLE, SOUTH, CROWN = 123.5, 130.6, 133.9, 140.95
FLOORS = LOW + HIGH + [123.3, 126.8, 130.4]


def mirrored(path):
    """Take a west-side path to the east side. Keep its outward direction."""
    return [(x, -y) for x, y in path[::-1]]


def symmetric(west):
    return west + mirrored(west)


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        p, q = hypot(x-a[0], y-a[1]), hypot(b[0]-x, b[1]-y)
        n1 = (-(y-a[1])/p, (x-a[0])/p)
        n2 = (-(b[1]-y)/q, (b[0]-x)/q)
        k = d/(1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((x+k*(n1[0]+n2[0]), y+k*(n1[1]+n2[1])))
    return out


def block(m, west, deck, top):
    """One full-height part of the tower with a roof sunk behind its parapet."""
    ring = symmetric(west)
    m.prism(ring, 0, top, WHITE, cap=False)
    if m.detail:
        inner = inset(ring, .28)
        m.cap(ring, top, WHITE, [inner])
        m.sides(inner[::-1], deck, inner[::-1], top, SHADE)
        m.cap(inner, deck, ROOF)
    else:
        m.cap(ring, top, ROOF)


def strip(m, path, z, h, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, z+h), (*a, z+h), tint)


def balcony(m, path, z, rail=True):
    """A shallow white slab and a tinted glass guard. The open side stays inside the wall."""
    if not m.detail and z < 130 and abs(path[0][1]) > 10:
        path = path[1:-1] if len(path) > 3 else path[1:] if path[0][1] < 0 else path[:-1]
    strip(m, path, z-.3, .34, WHITE)
    if m.detail:
        m.cap(path, z+.04, SHADE)
        m.quad(*[(*p, z-.3) for p in (path[-1], path[-2], path[1], path[0])], SOFFIT)
        for a, b in zip(path[1:-2], path[2:-1]) if len(path) > 4 else ():
            if (a, b) != (path[1], path[-2]):
                m.tri((*path[1], z-.3), (*b, z-.3), (*a, z-.3), SOFFIT)
    if rail:
        strip(m, path if m.detail or z > 130 or len(path) < 5 else path[1:-1], z+.1, .9, RAIL)
        if m.detail:
            strip(m, path, z+1.0, .09, WHITE)


# Outward paths. West side paths run south. The two ends curve toward the plaza and the bank.
BAY = [(-10.3, -10.9), (-10.3, -12.95), (-6.2, -13.4), (-2, -13.65), (2.4, -13.42), (6.75, -13.05), (6.75, -10.9)]
BAY_FAR = [(-10.3, -10.9), (-10.3, -12.95), (-2, -13.65), (6.75, -13.05), (6.75, -10.9)]
SMALL = [(-19.7, -10.3), (-19.7, -11.88), (-15.35, -11.88), (-15.35, -10.3)]
CORNER = [(13.15, -11.6), (13.15, -13.6), (18.95, -13.6)]
NORTH_END = [(-29.1, 5.95), (-30.95, 5.95), (-31.55, 3), (-31.79, 0), (-31.55, -3), (-30.95, -5.95), (-29.1, -5.95)]
NORTH_FAR = [(-29.1, 5.95), (-30.95, 5.95), (-31.79, 0), (-30.95, -5.95), (-29.1, -5.95)]
SOUTH_END = [(26, -9.75), (29.85, -9.75), (31.05, -5.2), (31.75, 0), (31.05, 5.2), (29.85, 9.75), (26, 9.75)]
SOUTH_FAR = [(26, -9.75), (29.85, -9.75), (31.75, 0), (29.85, 9.75), (26, 9.75)]


def shaft(m):
    block(m, [(-29.2, -5.95), (-30.22, -5.95), (-30.22, -9.92), (-19.75, -9.92), (-19.75, -10.45),
              (-15.3, -10.45), (-15.3, -11.72), (-14.15, -11.72)], NORTH, 124.45)
    block(m, [(-14.15, -11.72), (-10.3, -11.72), (-10.3, -11), (6.75, -11), (6.75, -11.72),
              (10.1, -11.72)], MIDDLE, 131.7)
    block(m, [(10.1, -11.72), (18.95, -11.72), (18.95, -13.32), (26.13, -13.32), (26.13, -8.85),
              (28.6, -8.85)], SOUTH, 134.95)
    # The top slab makes a shallow brow over the last curved balcony.
    brow = [(28.5, -8.85), (28.9, -8.85), (30.3, -4.2), (30.3, 4.2), (28.9, 8.85), (28.5, 8.85)]
    m.prism(brow, 133.5, 134.1, WHITE, bottom=m.detail)


def balconies(m):
    bay, north, south = (BAY, NORTH_END, SOUTH_END) if m.detail else (BAY_FAR, NORTH_FAR, SOUTH_FAR)
    for z in FLOORS:
        above = z > 30.9
        if z < NORTH:
            balcony(m, north, z, z < 123)
        balcony(m, south, z)
        for side in ((lambda p: p), mirrored):
            if not above:
                continue
            if z < 130:
                balcony(m, side(bay), z)
            balcony(m, side(CORNER), z)
            if z < NORTH:
                balcony(m, side(SMALL), z, z < 123)
    # Privacy walls between neighboring homes run through every balcony.
    for s in (-1, 1):
        m.box(-2, s*12.2, 31, .22, 2.6, 97, WHITE, bottom=False)
    m.box(-30.3, 0, 6.3, 2.3, .22, 117, WHITE, bottom=False)
    m.box(29.9, 0, 6.3, 2.9, .22, 127.4, WHITE, bottom=False)


def glazing(m):
    west = m.wall((-32, -11.72), (32, -11.72))
    east = m.wall((32, 11.72), (-32, 11.72))
    north = m.wall((-30.22, 14), (-30.22, -14))
    south = m.wall((26.13, -14), (26.13, 14))
    sides = [(west, lambda x: x+32, 0), (east, lambda x: 32-x, 1)]

    def occupied(f, bay):
        n = (f*7919+bay*104729) ^ (f*bay*613+977)
        n = (n ^ (n >> 7))*48271 % 2147483647
        return (n >> 9) % 100 < 13

    # Dark rooms run the full height behind the balcony slabs. Small lit panes mark occupied homes.
    tall = []
    for wall, at, east_side in sides:
        base = 31.3
        tall += [(wall, at(x), w, out, base, top, k+20*east_side) for k, (x, w, out, top) in enumerate([
            (-6.2, 5.6, -.66, 129.8), (2.4, 6.2, -.66, 129.8), (-17.5, 3.1, -1.21, 122.8), (16, 4.1, .05, 133)])]
    tall += [(north, 14+s*3, 4.4, -.96, 6.6, 122.8, 40+s) for s in (-1, 1)]
    tall += [(south, 14+s*4.5, 6.6, 2.53, 6.6, 133, 45+s) for s in (-1, 1)]
    for wall, s, w, out, z, top, bay in tall:
        wall.panel(s, z, w, top-z, DOOR, out)
        for f, level in enumerate(FLOORS):
            if z-1 < level < top-2 and occupied(f, bay):
                wall.panel(s-w/4, level+.2, w*.42, 2.1, ROOM[(f+bay) % 3], out+.08)

    # The four glass corners read as continuous vertical bands with a white line at each floor.
    corners = []
    for wall, at, east_side in sides:
        low = 31.3 if east_side else 6.3
        corners += [(wall, at(-29), 2.2, -1.75, low, 123, 60+east_side),
                    (wall, at(24.65), 2.75, 1.65, low, 133.2, 62+east_side),
                    (wall, at(20.55), 1.9, 1.65, low, 133.2, 64+east_side)]
    corners += [(north, 14+s*7.95, 3.5, .05, 6.3, 123, 66+s) for s in (-1, 1)]
    corners += [(south, 14+s*11.6, 3.05, .05, 6.3, 133.2, 70+s) for s in (-1, 1)]
    for wall, s, w, out, z, top, bay in corners:
        wall.panel(s, z, w, top-z, TEAL, out)
        for f, level in enumerate(FLOORS):
            if not z-.1 <= level < top-2:
                continue
            if m.detail or w > 2.5:
                wall.panel(s, level-.18, w+.02, .5, WHITE, out+.07)
            if occupied(f, bay):
                wall.panel(s-w/4, level+.45, w*.44, 1.9, ROOM[(f+bay) % 3], out+.07)
        if m.detail:
            wall.panel(s, z, .11, top-z, WHITE, out+.12)

    # Single windows sit between the balcony stacks.
    for wall, at, east_side in sides:
        for k, (x, w, out, top) in enumerate([(-22.75, 1.45, -1.75, 122), (-13, 1.7, .05, 129),
                                             (10, 2.6, .05, 129)]):
            for f, level in enumerate(FLOORS):
                hidden = level < 30.9 and (east_side or k)
                if level > top or hidden:
                    continue
                bay = 80+k+east_side*7
                wall.panel(at(x), level+.75, w, 1.65, ROOM[f % 3] if occupied(f, bay) else TEAL, out)
                if m.detail:
                    wall.panel(at(x), level+.75, .08, 1.65, WHITE, out+.05)


def loggia(m):
    """The seven-storey white frame along Brickell Avenue."""
    columns = [-20.05, -14.1, -8.1, -1.9, 4.4, 10.7, 19.1]
    for x in columns:
        m.box(x, -13.95, 0, .62, .8, 32.1, WHITE, bottom=False)
    for x in (-20.2, 19.25):
        m.box(x, -12.6, 6.3, .3, 2.2, 25.8, WHITE, bottom=False)
    for z in LOW+[31.0]:
        if not m.detail and z < 31:
            m.wall((-20.18, -14.23), (19.22, -14.23)).panel(19.7, z-.42, 39.4, .46, WHITE, 0)
            continue
        m.box(-.48, -12.93, z-.42, 39.4, 2.6, .46, WHITE, top=SHADE)
    face = m.wall((-20.35, -14.05), (19.4, -14.05))
    back = m.wall((-20.35, -11.72), (19.4, -11.72))
    for i, (a, b) in enumerate(zip(columns, columns[1:])):
        s, w = (a+b)/2+20.35, b-a
        # Glazing stays in front of the shallow recesses in the upper shaft.
        back.panel(s, 6.7, w-1.1, 24, DOOR, .08)
        for f, z in enumerate(LOW+[31.0]):
            face.panel(s, z+.1, w-.62, .95, RAIL, 0)
            if m.detail:
                face.panel(s, z+1.05, w-.62, .1, WHITE, .02)
            if f < 8 and (f*7+i*11+f*i) % 17 < 3:
                back.panel(s-w/5, z+.25, w*.3, 2.1, ROOM[(f+i) % 3], .17)


def street(m):
    m.cap(PLACE["lot"]["ground"], .05, PAVING)
    front = m.wall((-20.35, -11.72), (19.4, -11.72))
    m.box(-6.6, -15.1, 5.85, 27.2, 1.9, .42, WHITE)
    m.box(-23.9, -10.75, 4.1, 6.8, 1.9, .35, WHITE)
    bays = [-17.1, -11.1, -5, 1.25, 7.55, 14.9]
    for i, x in enumerate(bays):
        w = 7.3 if i == 5 else 5.1
        front.panel(x+20.35, .3, w, 4.9, DOOR, .1)
        if i in (0, 2, 5):
            front.panel(x+20.35-.9, .45, w*.52, 3.1, ROOM[i % 3], .2)
        if m.detail:
            front.panel(x+20.35, 3.75, w, .14, WHITE, .24)
            for t in (-.25, .25):
                front.panel(x+20.35+t*w, .3, .1, 4.9, WHITE, .24)
        if i % 2 == 0:
            m.light(x, -14.7, 3.8, 6.5, "ffd19a")
    for x, y, w, side in ((-25.3, -9.92, 7.6, 0), (22.5, -13.32, 5.8, 0)):
        m.wall((x-w/2, y), (x+w/2, y)).panel(w/2, .3, w, 3.7, DOOR, .08)
    m.wall((-30.22, 9.6), (-30.22, 6.2)).panel(1.7, .3, 3.2, 4.6, DOOR, .08)
    m.wall((-30.22, -6.2), (-30.22, -9.6)).panel(1.7, .3, 3.2, 4.6, DOOR, .08)
    m.wall((-29.2, 5.7), (-29.2, -5.7)).panel(5.7, .3, 10.6, 4.9, DOOR, .08)
    m.wall((28.6, -8.4), (28.6, 8.4)).panel(8.4, .3, 15.6, 4.6, DOOR, .08)


def hollow(m, x0, x1, half, floor, tint):
    """The inside faces and floor of an opening in the crown."""
    ring = [(x0, -half), (x1, -half), (x1, half), (x0, half)]
    m.sides(ring[::-1], floor, ring[::-1], CROWN, SHADE)
    m.cap(ring, floor, tint)
    return ring


def rooftop(m):
    outer = [(-20.3, -4.62), (15.25, -4.62), (15.25, 4.62), (-20.3, 4.62)]
    m.prism(outer, 122.8, CROWN, WHITE, cap=False)
    pits = [hollow(m, -19.5, -17.35, 4.0, MIDDLE, DARK), hollow(m, -16.45, -5, 4.0, MIDDLE, DARK),
            hollow(m, -4.55, 14.8, 4.25, 138.05, ROOF)]
    m.cap(outer, CROWN, WHITE, pits)
    # A paired cooling tower fills the open north half of the crown.
    m.box(-12.3, 0, MIDDLE, 7.5, 5.8, 9.45, PLANT, bottom=False)
    for x in (-14.15, -10.45):
        m.column(x, 0, 140.05, 1.65, .55, PLANT, 16 if m.detail else 8, cap=DARK)
        if m.detail:
            for a in range(3):
                m.box(x, 0, 140.61, 2.9, .3, .05, PLANT, a*1.047, bottom=False)
            m.column(x, 0, 140.61, .35, .14, LOUVER, 8)
    # Ventilated panels around the crown.
    for (a, b), first, n in (((outer[0], outer[1]), 0, 11), ((outer[2], outer[3]), 0, 11),
                             ((outer[3], outer[0]), 0, 3)):
        wall = m.wall(a, b)
        for i in range(n):
            s = wall.length*(i+.5)/n
            if m.detail:
                for z in (135.3, 138.1):
                    wall.panel(s, z, wall.length/n-.8, 2.2, LOUVER, .06)
            else:
                wall.panel(s, 135.3, wall.length/n-.8, 5, LOUVER, .06)
    # The open steel blade over the north face.
    for y in (-.48, .48):
        m.box(-18.95, y, 145.5, 4.9, .16, .27, DARK)
        m.box(-18.95, y, 143.0, 4.9, .16, .22, DARK)
        for x in (-21.25, -16.65):
            m.box(x, y, 123.6 if x < -20 else CROWN, .24, .16, 145.5-(123.6 if x < -20 else CROWN), DARK)
        if m.detail:
            for x in (-20.1, -18.95, -17.8):
                m.box(x, y, 143.2, .14, .12, 2.3, DARK)
    if m.detail:
        for x in (-21.25, -20.1, -18.95, -17.8, -16.65):
            m.box(x, 0, 145.56, .14, .9, .15, DARK)
        for i in range(8):
            m.box(-21.25, 0, 125+i*2.4, .14, .9, .14, DARK)
    # Air handlers on the middle roof and the long exhaust duct at the south end.
    m.box(-6, 8.25, MIDDLE, 4.2, 2.9, 3.1, PLANT, bottom=False)
    m.box(-7.3, -8.2, MIDDLE, 3.9, 2.9, 3.1, PLANT, bottom=False)
    m.box(23.05, -.6, 135.4, 3, 11.2, 1.75, WHITE)
    m.box(19.2, 0, SOUTH, 4.8, 1.8, 1.9, PLANT, bottom=False)
    m.box(13.2, 8, SOUTH, 7, 1.3, 2, PLANT, bottom=False)
    if m.detail:
        for y in (-5, 4):
            m.box(23.05, y, SOUTH, 2.2, .3, 1.5, LOUVER, bottom=False)
        m.box(23.05, 4.2, 137.16, 2.3, 1.3, .06, DARK)
        for x, y in ((-6, 8.25), (-7.3, -8.2)):
            for i in (-1, 0, 1):
                for j in (-.7, .7):
                    m.cap(circle(x+i*1.25, y+j, .48, 8), 133.75, DARK)
        m.box(-10.9, 7.2, MIDDLE, 5.6, 1, 1.9, PLANT, bottom=False)
        m.box(-10.9, -7.2, MIDDLE, 3.3, 1, 1.9, PLANT, bottom=False)
        m.box(16.1, 9.7, SOUTH, 1.2, 4, 1.4, PLANT, bottom=False)


def build(m):
    shaft(m)
    glazing(m)
    balconies(m)
    loggia(m)
    street(m)
    rooftop(m)
