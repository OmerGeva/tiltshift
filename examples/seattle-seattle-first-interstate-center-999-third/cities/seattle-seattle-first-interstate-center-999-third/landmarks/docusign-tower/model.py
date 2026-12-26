"""999 Third Avenue, Seattle. Opened as First Interstate Center in 1983.

Local +X follows Third Avenue toward Marion Street. The avenue is on -Y.
Zero is the Third Avenue plaza, 33.6 m NAVD88.
"""
from math import cos, hypot, sin

from art import edges, glass, metal, rectangle, warm, washed

TOWER = [(28.86, -3.61), (-5.17, 29.67), (-24.08, 29.55),
         (-23.84, -5.25), (-5.99, -22.92), (28.85, -22.92)]

# The stepped base: each terrace, its roof height and the risers left exposed.
LOW = [(36.23, 23.39), (24.80, 23.61), (40.22, 8.13), (40.48, -1.19), (39.47, -4.55),
       (40.92, -3.34), (45.66, 1.50), (46.40, 3.28), (46.20, 13.84)]
MIDDLE = [(24.80, 23.61), (12.70, 23.89), (34.73, 1.88), (34.93, -8.69),
          (39.47, -4.55), (40.48, -1.19), (40.22, 8.13)]
HIGH = [(12.70, 23.89), (.65, 24.14), (28.58, -3.73), (28.70, -16.13),
        (34.93, -8.69), (34.73, 1.88)]
WEST_LIGHT = [(46.20, 13.84), (46.0, 23.0), (36.23, 23.39)]
NORTH_LIGHT = [(45.66, 1.50), (40.92, -3.34), (45.9, -3.6)]

SOFFIT = 8.5
ROOF = 173.9
PARAPET = 175.0

PLACE = dict(
    name="Docusign Tower", at=[-122.334011991, 47.605002695], angle=121.6,
    group="attraction", view=[6, 0, 82, 17.05, 58, 100], detail=60,
    replace=[TOWER, [(36.23, 23.39), (.65, 24.14), (28.70, -16.13), (34.93, -8.69),
                     (40.92, -3.34), (45.66, 1.50), (46.40, 3.28), (46.0, 23.0)]],
    lot=dict(surface="plaza",
             ground=[(-27, -7), (-7.2, -25.2), (46.5, -25.2), (46.5, 24.6),
                     (3.5, 25.5), (-4, 32.6), (-27, 32.6)]))

GRANITE = "a8948d"
TRIM = metal("8f7c77")
PANE = glass("333c45")
FRAME = metal("23272b")
BLACK = metal("2c2d30")
CEILING = washed("c9b58f")
ROOFING = "a3a5a3"
PENTHOUSE = "c4c3bd"
PIT = "3b3e40"
DECK = "8c7c6e"


def shrink(ring, d):
    """Move every side of a convex counterclockwise ring inward."""
    lines = []
    for (x, y), (u, v) in edges(ring):
        n = hypot(u-x, v-y)
        nx, ny = -(v-y)/n, (u-x)/n
        lines.append((nx, ny, nx*x+ny*y+d))
    out = []
    for (a, b, c), (e, f, g) in zip(lines[-1:]+lines[:-1], lines):
        k = a*f-b*e
        out.append(((c*f-b*g)/k, (a*g-c*e)/k))
    return out


def storeys():
    """Bottom and top of the 43 granite bands, from the facade returns."""
    bands = [(8.5+3.704*i, 10.72+3.704*i) for i in range(39)]
    return bands + [(152.9, 155.2), (157.1, 160.1), (162.0, 165.0), (167.0, PARAPET)]


def shaft(m):
    bands = storeys()
    for i, (low, high) in enumerate(bands):
        m.prism(TOWER, low, high, GRANITE, cap=False)
        if i+1 < len(bands):
            m.prism(TOWER, high, bands[i+1][0], PANE, cap=False)
    a, b, c, d, e, f = [(*p, SOFFIT) for p in TOWER]
    m.quad(f, e, d, c, CEILING)
    m.quad(f, c, b, a, CEILING)

    for side, wall in enumerate(m.walls(TOWER)):
        n = round(wall.length/3.02)
        step = wall.length/n
        for floor, ((_, sill), (head, _)) in enumerate(zip(bands, bands[1:])):
            h = head-sill
            for bay in range(n):
                s = (bay+.5)*step
                # Occupied rooms, in short uneven runs. Same rooms at a distance.
                key = (side*37+floor*floor*13+(bay//2)*29+floor*(bay//2)*7) % 41
                if key < 3 and (bay+floor+side) % 5:
                    wide = step*(.94 if (bay+floor) % 3 else .47)
                    wall.panel(s, sill+.12, wide, h-.24,
                               warm("8a7a64" if key else "7d7568"), .05)
                if m.detail:
                    wall.panel(bay*step+.05, sill, .1, h, FRAME, .085)


def crown(m):
    inner = shrink(TOWER, .55)
    m.cap(TOWER, PARAPET, TRIM, [inner[::-1]])
    m.prism(inner[::-1], ROOF, PARAPET, TRIM, cap=False)
    turn = .792
    pits = [rectangle(.36, 12.52, 7.0, 4.1, turn), rectangle(-5.75, -.82, 6.2, 3.1, turn)]
    m.cap(inner, ROOF, ROOFING, [p[::-1] for p in pits])
    for pit in pits:
        m.prism(pit[::-1], 169.0, ROOF, PIT, cap=False)
        m.cap(pit, 169.0, PIT)
    house = [(14.17, -4.26), (8.48, 1.95), (-1.91, 1.29), (-5.02, -4.54),
             (4.16, -13.48), (11.70, -13.42), (15.78, -10.41)]
    m.prism(house, ROOF, 175.1, PENTHOUSE)
    # Two louvred units beside the lift house, then the pale hatch.
    for x, y in ((17.1, -2.2), (10.6, 4.4)):
        m.box(x, y, ROOF, 7.5, 3.0, .75, metal("4d5356"), turn+1.571, bottom=False)
        if m.detail:
            for i in range(-3, 4):
                u, v = -sin(turn)*i, cos(turn)*i
                m.box(x+u, y+v, ROOF+.75, .12, 2.7, .08, metal("868c8d"), turn+1.571, bottom=False)
    m.box(-11.64, 10.68, ROOF, 4.5, 3.1, 1.85, "d2d4d2", turn, bottom=False)
    # Whip antennas and the open pipe frame. These set the full height.
    for x, y, top in ((2.04, 17.99, 178.5), (4.90, 14.26, 178.2), (22.03, -7.33, 178.4),
                      (-17.78, 3.54, 178.5), (-1.82, -16.15, 176.5)):
        m.beam((x, y, ROOF), (x, y, top), .07, FRAME, 4)
        if m.detail:
            for a in (0, 2.1, 4.2):
                m.beam((x+.7*cos(a), y+.7*sin(a), ROOF), (x, y, top-1.9), .04, FRAME, 3)
                m.box(x+.32*cos(a), y+.32*sin(a), top-1.1, .16, .16, .9, "c6c8c6", a)
    p, q = (3.3, 7.3, 177.1), (6.9, 10.9, 177.1)
    m.beam(p, q, .08, FRAME, 4)
    for x, y, z in (p, q):
        m.beam((x, y, ROOF), (x, y, z), .08, FRAME, 4)
    if m.detail:
        for x, y in ((12.6, -20.0), (17.6, -15.2), (-13.0, -5.8), (-17.5, 21.0), (20.6, -13.0)):
            m.box(x, y, ROOF, 1.2, .9, .7, "b9bbb8", turn, bottom=False)


def lobby(m):
    room = shrink(TOWER, 5.0)
    m.prism(room, 0, SOFFIT, PANE, cap=False)
    for side, wall in enumerate(m.walls(room)):
        n = max(3, round(wall.length/2.4))
        step = wall.length/n
        for i in range(n):
            if (i*5+side*3) % 7 < 2:
                wall.panel((i+.5)*step, .3, step*.92, 2.9, warm("b5946a"), .05)
                if i % 2:
                    wall.panel((i+.5)*step, 3.5, step*.92, 2.3, warm("9c8465"), .05)
            if m.detail:
                wall.panel(i*step+.07, 0, .14, SOFFIT, FRAME, .1)
        if m.detail:
            for z in (3.3, 5.9):
                wall.panel(wall.length/2, z, wall.length, .16, FRAME, .12)
        if side:
            m.light(*wall.xy(wall.length/2, 2.4), 6.6, 9, "ffd39a")
    line = shrink(TOWER, .85)
    bays = (5, 2, 4, 3, 4, 2)
    for side, ((a, b), wall) in enumerate(zip(edges(line), m.walls(line))):
        k = bays[side]
        for i in range(k):
            x, y = wall.xy(wall.length*i/k)
            m.column(x, y, 0, .52, SOFFIT, BLACK, 12 if m.detail else 6, cap=False)
        if k == 2:
            mid = wall.pt(wall.length/2, .35)
            for s in (.35, wall.length-.35):
                m.beam(wall.pt(s, SOFFIT-.15), mid, .3, BLACK, 8 if m.detail else 4)
    # The Third Avenue entrance is a low dark canopy with a blank fascia.
    wall = m.walls(room)[4]
    wall.box(wall.length*.5, 3.15, 7.6, 2.6, .34, BLACK, 1.3)
    if m.detail:
        for t in (-2.4, 0, 2.4):
            wall.panel(wall.length*.5+t, .05, 1.9, 2.75, warm("a88c67") if t else FRAME, .14)


def terraces(m):
    def riser(a, b, low, high, ribbon):
        wall = m.wall(a, b)
        z, h = ribbon
        s, w = wall.length/2, wall.length
        wall.panel(s, low, w, z-low, GRANITE, 0)
        wall.panel(s, z, w, h, PANE, 0)
        wall.panel(s, z+h, w, high-z-h, GRANITE, 0)
        if w < 5:
            return
        n = round(w/2.5)
        for i in range(n):
            if (i*3+round(w)) % 7 == 1:
                wall.panel((i+.5)*w/n, z+.1, w/n*.86, h-.2, warm("9b8263"), .04)
            if m.detail:
                wall.panel(i*w/n+.07, z, .13, h, FRAME, .07)

    for ring, base, top in ((LOW, 0, 4.6), (MIDDLE, 4.6, 7.1), (HIGH, 7.1, 9.5)):
        m.cap(ring, top-.25, DECK)
    # West and north faces meet the plaza. Inner risers clear the roof below.
    for a, b in ((LOW[0], LOW[1]), *zip(LOW[5:], LOW[6:]), (LOW[8], LOW[0])):
        riser(a, b, 0, 4.6, (.45, 2.95))
    riser(LOW[4], LOW[5], 0, 4.6, (.45, 2.95))
    riser(MIDDLE[0], MIDDLE[1], 0, 7.1, (3.9, 2.0))
    riser(MIDDLE[3], MIDDLE[4], 0, 7.1, (3.9, 2.0))
    riser(HIGH[0], HIGH[1], 0, 9.5, (6.2, 2.0))
    riser(HIGH[3], HIGH[4], 0, 9.5, (6.2, 2.0))
    for i in (4, 5, 6):
        riser(MIDDLE[i], MIDDLE[(i+1) % 7], 4.35, 7.1, (4.95, 1.1))
    for i in (4, 5):
        riser(HIGH[i], HIGH[(i+1) % 6], 6.85, 9.5, (7.45, 1.1))
    for a, b in zip(HIGH[1:], HIGH[2:4]):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 0, wall.length, SOFFIT, GRANITE, 0)
    # Pale copings mark the stepped edges from above.
    for ring, top in ((LOW, 4.6), (MIDDLE, 7.1), (HIGH, 9.5)):
        for i, (a, b) in enumerate(edges(ring)):
            if (ring is LOW and i in (1, 2, 3)) or (ring is MIDDLE and i in (1, 2)) or \
                    (ring is HIGH and i in (1, 2)):
                continue
            wall = m.wall(a, b)
            wall.box(wall.length/2, top-.3, wall.length, .5, .34, TRIM, -.25)
    for ring, top in ((WEST_LIGHT, 3.45), (NORTH_LIGHT, 3.8)):
        m.prism(ring, 0, top, PANE, cap=glass("4a5963"))
        if m.detail:
            for a, b in edges(ring):
                m.beam((*a, top), (*b, top), .1, FRAME, 4)
                m.beam((*a, 0), (*a, top), .1, FRAME, 4)


def court(m):
    """The level garden court at Third and Marion, and rails above Second."""
    for x, y, w, d in ((37.6, -11.8, 8.4, 2.6), (43.2, -18.6, 3.0, 8.0), (36.0, -20.6, 7.0, 2.2)):
        m.box(x, y, 0, w, d, .45, "716e6a", bottom=False)
        m.box(x, y, .45, w-.5, d-.5, .3, "667a4b", bottom=False)
        if m.detail:
            for i in range(4):
                t = (i-1.5)/4
                m.ellipsoid(x+t*w*.8, y+t*d*.6, .95, .55, .5, .45,
                            ("7d8f55", "94975a", "5f7848")[i % 3], 6, 4)
    if m.detail:
        path = [(1.5, 25.0), (-4.4, 31.8), (-25.7, 31.8), (-26.0, 8)]
        for a, b in zip(path, path[1:]):
            n = round(hypot(b[0]-a[0], b[1]-a[1])/2.4)
            m.beam((*a, 1.05), (*b, 1.05), .035, metal("b6bcbd"), 4)
            for i in range(n+1):
                x, y = (a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n)
                m.beam((x, y, 0), (x, y, 1.05), .03, metal("8c9294"), 3)


def build(m):
    shaft(m)
    crown(m)
    lobby(m)
    terraces(m)
    court(m)
