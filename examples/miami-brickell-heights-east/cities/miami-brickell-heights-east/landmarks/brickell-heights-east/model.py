"""Brickell Heights East. A soft-cornered tower wrapped in continuous balconies."""
from math import cos, pi, sin
from zlib import crc32

from art import glass, leaf, metal, pavers, silvered, warm, washed, water

EAST, NORTH, WEST, SOUTH = 21.5, 16.0, -21.2, -15.6
DECK, ROOF = 36.5, 161.5
# East section of the podium. The shared pool deck begins at its west edge.
PW, PS, PE, PN = -28.5, -17.6, 23.35, 25.4


def corner(cx, cy, rx, ry, start, n):
    return [(cx+rx*cos(start+pi/2*i/n), cy+ry*sin(start+pi/2*i/n)) for i in range(n+1)]


def podium(n=6, grow=0):
    # The rear wall stands on the alley, so the paving stops there.
    r = 7
    north = PN+min(grow, .05)
    return [(PE+grow, north), (PW-grow, north), (PW-grow, PS-grow),
            *corner(PE-r, PS+r, r+grow, r+grow, -pi/2, n)]


PLACE = dict(name="Brickell Heights East", at=[-80.19364858, 25.76569556], angle=1.85,
             group="building", view=[0, 0, 86, 17.5, 60, -32], detail=75,
             replace=[podium(4)], lot=dict(ground=podium(4, 1), surface="plaza"))

SLAB = washed("f6f3ec")
FASCIA = washed("f4f2ec")
SOFFIT = washed("cbc7bf")
WALL = glass("2b3542")
RAIL = glass("52616f")
PIER = washed("9c9994")
FIN = metal("4a5059")
FLASH = silvered("b9d2e6")
CURTAIN = glass("27313e")
BAND = metal("a7abae")
CONCRETE = "d8d4ca"
JOINT = "bab6ad"
LOUVER = metal("81868a")
TIMBER = washed("b9925f")
PAVING = pavers("cdc7bb")
POOL = water("6cc8d2")
HEDGE = leaf("5d8650")
WHITE = "f3f2ee"
PLANT = metal("c3c6c5")
ROOMS = [warm("ffd7a0"), warm("f3c98f"), warm("ffe3bd")]

# Slab tops from the survey. 2.95 m floors, then taller ones near the top.
FLOORS = [40.7, 43.65, 46.6, 49.5, 52.4, 55.4, 58.3, 61.3, 64.2, 67.2, 70.1, 73.0, 76.0,
          78.9, 81.9, 84.8, 87.8, 90.7, 93.7, 96.6, 99.5, 102.5, 105.4, 108.4, 111.3,
          114.3, 117.2, 120.2, 123.1, 126.1, 129.0, 132.3, 135.5, 138.8, 142.0, 145.6,
          149.1, 152.7, 156.6]
# Height, then northwest and southeast corner radii. These two relax into long curves.
CORNERS = [(0, 7.3, 6.8, 7.3, 6.5), (126, 7.3, 6.8, 7.3, 6.5), (134, 8.9, 7.4, 9.7, 6.5),
           (144, 11.4, 9, 11.5, 8.5), (154, 14.5, 13.1, 16.7, 14.5), (161.5, 15.9, 15.5, 18.5, 16)]


def radii(z):
    for a, b in zip(CORNERS, CORNERS[1:]):
        if z <= b[0]:
            t = (z-a[0])/(b[0]-a[0])
            return [p+(q-p)*t for p, q in zip(a[1:], b[1:])]
    return CORNERS[-1][1:]


def outline(z, n, inset=0, jog=None):
    """Counterclockwise from the east end of the northeast corner."""
    ax, ay, bx, by = radii(z)
    d = inset
    tight = max(2, n-1)
    ring = corner(EAST-7, NORTH-7, 7-d, 7-d, 0, tight)
    if jog:
        a, b = jog
        ring += [(b, NORTH), (b-.5, NORTH+.5), (a+.5, NORTH+.5), (a, NORTH)]
    ring += corner(WEST+ax, NORTH-ay, ax-d, ay-d, pi/2, n)
    ring += corner(WEST+7.2, SOUTH+7, 7.2-d, 7-d, pi, tight)
    if jog:
        a, b = jog
        ring += [(a, SOUTH), (a+.5, SOUTH-.5), (b-.5, SOUTH-.5), (b, SOUTH)]
    ring += corner(EAST-bx, SOUTH+by, bx-d, by-d, -pi/2, n)
    return ring


def wave(i):
    """The stepped balcony ends climb the facade as a shallow zigzag."""
    t = i % 12
    return min(t, 12-t)


def faces(m, z, d):
    """Four straight runs of recessed wall, each walking counterclockwise."""
    ax, ay, bx, by = radii(z)
    n, w, s, e = NORTH-d, WEST+d, SOUTH+d, EAST-d
    return [m.wall((WEST+7.2, s), (EAST-bx, s)), m.wall((e, SOUTH+by), (e, NORTH-7)),
            m.wall((EAST-7, n), (WEST+ax, n)), m.wall((w, NORTH-ay), (w, SOUTH+7))]


def floor(m, i, z, top):
    n = 5 if m.detail else 3
    a, b = -12.6+1.5*wave(i), 2.4+1.25*wave(i+5)
    if b > EAST-radii(z)[2]-.3:
        b = EAST-radii(z)[2]-.3
    jog = (a, b) if m.detail and b-a > 3 and a > WEST+radii(z)[0] else None
    edge = outline(z, n, 0, jog)
    m.prism(edge, z-.6, z, SLAB, SOFFIT)
    m.sides(edge, z, edge, z+.98, RAIL)
    # Bright glazed ends where one balcony steps past the next.
    for x in (a, b):
        for y in (SOUTH-.56, NORTH+.56):
            if y > 0 and not m.detail:
                continue
            u, v = (x-.55, x+.55) if y < 0 else (x+.55, x-.55)
            m.quad((u, y, z+.02), (v, y, z+.02), (v, y, z+1.04), (u, y, z+1.04), FLASH)
    if m.detail:
        ring = outline(z, n, 1.9)
        m.sides(ring, z, ring, top-.6, WALL)
    height = top-z-.7
    for j, face in enumerate(faces(m, z, 1.9)):
        if face.length < 3:
            continue
        bays = max(1, round(face.length/4.1))
        for k in range(bays):
            s = face.length*(k+.5)/bays
            seed = crc32(bytes((i, j, k, 7))) % 101
            if seed < 16:
                face.panel(s-.35, z+.1, 2.35, height, ROOMS[seed % 3], .09)
            if m.detail:
                face.panel(s+face.length/bays/2-.5, z, 1.02, height+.1, PIER, .06)
                if (k+j) % 2 and k < bays-1:
                    q = s+face.length/bays/2
                    m.quad(face.pt(q, z), face.pt(q, z, 1.75), face.pt(q, z+height, 1.75),
                           face.pt(q, z+height), FIN)


def tower(m):
    for i, z in enumerate(FLOORS):
        floor(m, i, z, (FLOORS+[ROOF])[i+1])
    if not m.detail:
        for low, high in ((DECK, 126), (126, 144), (144, ROOF-.6)):
            m.sides(outline(low, 3, 1.9), low, outline(high, 3, 1.9), high, WALL)
    else:
        ring = outline(DECK, 5, 2.4)
        m.sides(ring, DECK, ring, FLOORS[0]-.6, WALL)
        for face in faces(m, DECK, 2.4):
            face.row(max(1, round(face.length/5)), DECK, 3.8, .9, PIER)


def base(m):
    n = 6 if m.detail else 4
    ring = podium(n)
    # Set-back entrance loggia on Southwest 9th Street, below the parking levels.
    street = [(PE, PN), (PW, PN), (PW, PS+4), (-3, PS+4), (-3, PS), *ring[3:]]
    m.prism(street, 0, 6.2, CONCRETE, cap=False)
    m.prism(ring, 6.2, DECK, CONCRETE, PAVING, bottom=True)
    m.sides(ring, DECK, ring, DECK+1.1, RAIL)
    door = m.wall((PW, PS+4), (-3, PS+4))
    door.panel(door.length/2, .3, door.length-1.4, 5.3, CURTAIN, .08)
    for k in range(5):
        if k in (1, 2):
            door.panel(3+k*4.9, .4, 3.7, 4.6, ROOMS[2], .14)
        m.box(-26.9+k*5.7, PS+.75, 0, 1.25, 1.25, 6.2, TIMBER, top=False, bottom=False)
    m.light(-16, PS+1.5, 3.6, 8, "ffd59c")
    # The mural wall stays blank. It steps back as the corner glazing widens upward.
    step = [2, 2, 2, -1, -1, -5, -9, -9]
    for level in range(1, 8):
        z = max(6.4, level*4.56)
        x = min(step[level], -3) if level == 1 else step[level]
        field = m.wall((PW, PS), (x, PS))
        s, w = field.length/2, field.length
        field.panel(s, z+.08, w-.5, (level+1)*4.56-z-.16, "e3dfd5" if level % 2 else "dcd7cc", .06)
        if m.detail and level < 7:
            field.panel(3+(level*7 % 4)*4.2, z+1.6, 2, .9, LOUVER, .12)

    # Curtain wall steps down toward the corner and turns onto South Miami Avenue.
    arc = [(x*1.0, y) for x, y in ring[3:]]
    for level, start in enumerate(step):
        z, h = level*4.56, 4.56
        path = [(start, PS), *arc, (PE, PN)]
        for k, face in enumerate(m.walls(path)[:-1]):
            face.panel(face.length/2, z+.05, face.length, h-.1, CURTAIN, .1)
            face.panel(face.length/2, z+h-.42, face.length, .42, BAND, .16)
            if k in (0, len(path)-2):
                bays = round(face.length/4.3)
                for b in range(bays):
                    if crc32(bytes((level, b, k, 3))) % 23 < 4:
                        face.panel(face.length*(b+.5)/bays, z+.5, 2.7, 3.4, ROOMS[b % 3], .13)
    if m.detail:
        east = m.wall(arc[-1], (PE, PN))
        for k in range(1, 22):
            east.panel(k*east.length/22, 0, .13, 36.4, BAND, .19)
        for face in m.walls(arc):
            face.panel(0, 0, .13, 36.4, BAND, .19)
        south = m.wall((-9, PS), arc[0])
        for k in range(16):
            x = -9+k*1.6
            low = next(i for i, a in enumerate(step) if a <= x+.01)*4.56
            south.panel(k*1.6, low, .13, 36.4-low, BAND, .19)
        north = m.wall((PE, PN), (PW, PN))
        for z in range(2, 8):
            north.panel(north.length/2, z*4.4, north.length-5, 1.1, LOUVER, .08)
    # North terrace with its long pool.
    m.box(10.5, 20.1, DECK, 21.2, 4.9, .16, WHITE, bottom=False)
    m.box(10.5, 20.1, DECK+.17, 20.2, 3.9, .04, POOL, bottom=False)
    m.light(10.5, 20.1, DECK+1.2, 9, "8fd9e6")
    m.box(-15, 23.4, DECK, 21, 1.6, 1.3, HEDGE, bottom=False)
    for x, y, h in ((-23.7, 20.6, 3.6), (-18.8, 21.3, 4.3), (-14.2, 20.7, 4), (-9.4, 21.2, 3.2)):
        m.tree(x, y, DECK, h)


# Rooftop enclosure, measured as a rounded leaf with a straight east end.
DRUM = [(11.7, 12.2), (10.6, 14.2), (8.4, 15), (1.8, 15), (-4, 14.75), (-9.3, 14.2), (-12.4, 13),
        (-15.3, 11), (-17.6, 8.4), (-18.9, 5.6), (-19.2, 2.6), (-18.2, -.4), (-15.4, -2.3),
        (-11, -3), (8.8, -3), (10.8, -1.9), (11.7, .3)]


def roof(m):
    n = 5 if m.detail else 4
    edge = outline(ROOF, n)
    m.prism(edge, ROOF-1.05, ROOF, FASCIA, PAVING)
    glassline = outline(ROOF, n, .55)
    m.sides(glassline, ROOF, glassline, ROOF+1.15, RAIL)
    # Terrace pool and its pale coping.
    m.box(.3, -9.2, ROOF, 13.6, 4.4, .16, WHITE, bottom=False)
    m.box(.3, -9.2, ROOF+.17, 12.5, 3.3, .04, POOL, bottom=False)
    m.light(.3, -9.2, ROOF+1.3, 7, "8fd9e6")
    # Recessed terrace rooms under the projecting enclosure.
    under = [(10.6, 13.4), (-9, 13.4), (-14, 10.4), (-16.6, 5), (-15.6, 1.2), (10.6, -.6)]
    m.sides(under, ROOF, under, 166, washed("5c7f96"))
    top = 171.25
    m.sides(DRUM, 165.4, DRUM, top, WHITE)
    m.cap([(x, y) for x, y in DRUM][::-1], 165.4, SOFFIT)
    # Projecting lip along the south side.
    m.box(-1.5, -3.5, 165.4, 23, 1.5, .5, WHITE)
    # South plant deck and northeast roof surround the open cooling well.
    south = [(11.5, .3), (11.5, 5.8), (-18.8, 5.8), (-19, 2.6), (-18, -.3), (-15.3, -2.1),
             (-11, -2.8), (8.7, -2.8), (10.6, -1.8)]
    m.cap(south, top-.1, WHITE)
    m.cap([(11.5, 5.8), (11.5, 12.1), (10.5, 14), (8.3, 14.8), (1, 14.8), (1, 5.8)], top-.12, WHITE)
    m.quad((-18.8, 5.8, 166), (1, 5.8, 166), (1, 5.8, top-.1), (-18.8, 5.8, top-.1), PIER)
    m.quad((1, 5.8, 166), (1, 14.8, 166), (1, 14.8, top-.1), (1, 5.8, top-.1), PIER)
    m.cap([(1, 5.8), (1, 14.7), (-4, 14.6), (-9.2, 14.1), (-15.2, 10.9), (-18.7, 5.8)], 165.6, metal("6f7579"))
    m.box(-6.2, 9.8, 165.6, 9.6, 6.9, 3.3, PLANT, bottom=False)
    for x in (-8.7, -3.8):
        m.column(x, 9.8, 168.9, 1.95, .5, FIN, 14 if m.detail else 8, cap=metal("555b60"))
        if m.detail:
            for a in (0, pi/3, 2*pi/3):
                m.box(x, 9.8, 169.42, 3.5, .32, .05, PLANT, a, bottom=False)
    # Low plant on the south deck reaches the surveyed high point.
    for x, y, w, d, h in ((-7.5, .3, 7.4, 4, 2.3), (.9, 1.6, 3.2, 5.2, 2.55), (5.5, -.3, 5, 3, 2.75),
                          (6, 3.6, 7.6, 1.9, 1.9)):
        m.box(x, y, top-.1, w, d, h, PLANT, top=WHITE, bottom=False)
    if m.detail:
        # Slatted rim. The gaps read against the sky from the terrace side.
        for face in m.walls(DRUM):
            count = max(1, round(face.length/.95))
            for k in range(count):
                face.panel(face.length*(k+.5)/count, top, .42, 1.05, WHITE, 0)
        m.edge(DRUM, top+1.08, .09, WHITE, 3)
        for x in (-9.6, -7.4, -5.2):
            m.column(x, .4, top+2.2, .7, .42, FIN, 8)
    else:
        m.sides(DRUM, top, DRUM, top+.6, WHITE)
    # White trellis over the east terrace.
    for x in (14.3, 19.4):
        m.box(x, 5.8, 164.6, .28, 11.2, .24, WHITE)
        for y in (.5, 11.1):
            m.box(x, y, ROOF, .26, .26, 3.1, WHITE, top=False, bottom=False)
    for k in range(11 if m.detail else 5):
        m.box(16.85, .4+k*(1.08 if m.detail else 2.7), 164.66, 5.2, .24, .16, WHITE, bottom=False)
    # Planted ends, palms on the southeast curve.
    m.box(16.2, 13.6, ROOF, 5.4, 1.5, 1.1, HEDGE, bottom=False)
    m.prism([(-15.4, -8), (-17.6, -9.6), (-19.3, -8.6), (-20.1, -5), (-20.1, -1), (-18.3, -1.6)][::-1],
            ROOF, ROOF+1.2, HEDGE)
    for x, y, h in ((-18.3, -3.4, 4), (-18.2, -7.4, 4.6), (14.6, 13.6, 4.2), (18, 13.2, 4.4)):
        m.tree(x, y, ROOF, h)
    for x, y, h in ((13.6, -5.6, 7.4), (16.2, -5, 7.9)):
        m.tree(x, y, ROOF, h, "palm")
    if m.detail:
        for k in range(9):
            for y in (-12.7, -5.7):
                m.box(-5.4+k*1.4, y, ROOF, .62, 1.7, .32, WHITE, bottom=False)


def build(m):
    base(m)
    tower(m)
    roof(m)
