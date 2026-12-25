"""Pennsylvania Convention Center, seen from its 2011 Broad Street entrance.

-Y faces Broad Street, -X Race Street and +X Arch Street. The halls run back
over 13th and 12th streets to 11th Street. Extents and heights follow federal
lidar, with zero at the Broad Street pavement. Bay patterns are estimates.
"""
from math import cos, pi, sin

from art import (ashlar, brick, clear_glass, curtain, glass, metal, warm)

# The curved glass wall, from its Race Street end to the stone pier.
CURVE = [(-83.5, -9.8), (-76, -11.8), (-68, -13.9), (-60, -15.8), (-52, -17.3), (-46, -18.4), (-39.5, -19.4),
         (-32, -20.7), (-24, -21.5), (-16, -22.1), (-8, -22.5), (0, -22.7), (6, -22.75), (12, -22.5),
         (20, -22.1), (29, -21.6), (36, -20.9), (43.5, -19.7)]
MASK = [[-83.6, -10], [-67.1, -14], [-67.1, -23.2], [-39.6, -23.2], [-39.6, -28.9], [43.6, -28.9], [43.6, -19.6],
        [54.7, -18.3], [54.7, -1.7], [89, -1.7], [89, 236], [94, 238], [94, 312], [94, 373], [89, 376], [89, 403],
        [68.6, 411.6], [-46, 411.6], [-46, 408.6], [-93, 408.6], [-96, 386], [-96, 85.5], [-92.2, 85.5], [-92.2, 10],
        [-86.6, 10], [-86.6, -1.8], [-83.6, -1.8]]

PLACE = dict(
    name="Pennsylvania Convention Center",
    at=[-75.1625, 39.9553],
    angle=-99.5,
    group="attraction",
    view=[-8, 6, 14, 17.75, 60, 122],
    detail=190,
    replace=[MASK],
    lot=dict(ground=[[-88, -11], [-68, -15], [-68, -24.2], [-41, -24.2], [-41, -29.5], [45, -29.5], [45, -20.6],
                     [55.7, -19.3], [55.7, -2.7], [90, -2.7], [90, 235], [95, 237], [95, 374], [90, 377], [90, 404],
                     [69.6, 412.6], [-47, 412.6], [-47, 409.6], [-94, 409.6], [-97, 387], [-97, 84.5],
                     [-93.2, 84.5], [-93.2, 9], [-88, 9]], surface="plaza"),
)

LIME = ashlar("e2dccf")
CAST = ashlar("d6cfc3")
JOINT = "b3aa9c"
GRANITE = ashlar("aaa9a5")
RED = brick("a4614c")
ROOF = "e4e6e5"
WHITE = "eef0ee"
DECK = "bcb8ae"
STEEL = metal("a9b1b8")
PALE = metal("cfd4d6")
DARK = metal("6e7881")
PANE = glass("37505c")
FRONT = curtain("648491")
LOBBY = glass("45606b")
LAMP = warm("56707a")
SHADE = "4d4b49"
TOP, MAIN, CROWN = 36.4, 31.0, 33.7
SILL = 9.25


def slab(m, x0, y0, x1, y1, z0, z1, tint, top=ROOF, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=bottom)


def south(m, x, y0, y1):
    """A wall facing Arch Street. Distances run along +Y."""
    return m.wall((x, y0), (x, y1))


def vault(m, x0, x1, line, low, tint, ends, sides=(True, True)):
    """A roof drawn by a (y, z) profile and extruded along X."""
    for (a, p), (b, q) in zip(line, line[1:]):
        m.quad((x0, a, p), (x1, a, p), (x1, b, q), (x0, b, q), tint)
        if sides[1]:
            m.quad((x1, a, low), (x1, b, low), (x1, b, q), (x1, a, p), ends)
        if sides[0]:
            m.quad((x0, b, low), (x0, a, low), (x0, a, p), (x0, b, q), ends)


def arc(a, b, low, high, n):
    """Shallow parabolic vault from a to b, including both springings."""
    return [(a + (b - a) * i / n, low + (high - low) * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]


def strip(m, path, z0, z1, tint, out=0):
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad((a, b - out, z0), (c, d - out, z0), (c, d - out, z1), (a, b - out, z1), tint)


def rails(m, path, z, h=.17, out=.42):
    """One projecting louver along the front, open at the back."""
    strip(m, path, z, z + h, PALE, out)
    for (a, b), (c, d) in zip(path, path[1:]):
        m.quad((a, b - out, z + h), (c, d - out, z + h), (c, d, z + h), (a, b, z + h), PALE)
        if m.detail:
            m.quad((a, b, z), (c, d, z), (c, d - out, z), (a, b - out, z), STEEL)


def broad(m):
    path = CURVE if m.detail else CURVE[::3] + CURVE[-1:]
    opening = [p for p in path if -26 <= p[0] <= 30]
    left = [p for p in path if p[0] <= opening[0][0]]
    right = [p for p in path if p[0] >= opening[-1][0]]
    a, b = opening[0][0], opening[-1][0]
    # Roofs. The middle rises above the wings and carries the canopy.
    ring = CURVE + [(43.5, -1.6), (-83.5, -1.6)]
    m.cap(ring, MAIN, ROOF)
    m.cap(ring[::-1], SILL - .75, "c3c5c3")
    slab(m, -39.5, -19, 43.5, 1.7, MAIN, TOP, PALE)
    # Glass skin, set back behind the free-standing columns at the entrance.
    for part in (left, right):
        strip(m, part, SILL, CROWN, FRONT)
    strip(m, opening, 31.7, CROWN, FRONT)
    strip(m, path, SILL - .75, SILL, PALE, .1)
    m.quad((a, -17.6, SILL), (b, -17.6, SILL), (b, -17.6, 31.7), (a, -17.6, 31.7), LOBBY)
    for x, y in (opening[0], opening[-1]):
        s = 1 if x < 0 else -1
        q = [(x, y, SILL), (x, y, 31.7), (x, -17.6, 31.7), (x, -17.6, SILL)]
        m.quad(*(q if s > 0 else q[::-1]), DARK)
    m.quad((-83.5, -1.6, SILL - .75), (-83.5, -9.8, SILL - .75), (-83.5, -9.8, CROWN), (-83.5, -1.6, CROWN), FRONT)
    n = 13 if m.detail else 5
    for i in range(n):
        rails(m, path, SILL + (CROWN - .17 - SILL) * i / (n - 1), h=.17 if m.detail else .24)
    # Occupied parts of the tall lobby, the same panes at both distances.
    bays = [-21 + 9.2 * i for i in range(6)]
    for i in range(5):
        for j in range(5):
            if (i * 3 + j * 2) % 5 < 2:
                for k in (0, 1):
                    x = bays[i] + 1.1 + 3.6 * k
                    z = SILL + .6 + 4.4 * j
                    m.quad((x, -17.66, z), (x + 3.2, -17.66, z), (x + 3.2, -17.66, z + 1.7), (x, -17.66, z + 1.7), LAMP)
    sides = 12 if m.detail else 6
    for x in bays:
        m.column(x, -19.1, 0, .72, 31.7, STEEL, sides, cap=False)
    for x in (-34.8, 36.8):
        m.column(x, -18.4, 0, .6, SILL - .7, STEEL, sides, cap=False)
    for x, y in ((-77, -9), (-71.5, -9)):
        m.column(x, y, 0, .6, SILL - .7, STEEL, sides, cap=False)
    # Recessed ground floor beneath the overhang.
    m.quad((-39.5, -14.6, 0), (43.5, -14.6, 0), (43.5, -14.6, SILL), (-39.5, -14.6, SILL), PANE)
    w = m.wall((-39.5, -14.6), (43.5, -14.6))
    for i in range(18):
        s = 2.3 + 4.61 * i
        if i % 5 in (0, 2):
            w.panel(s, 3.1, 3.6, 2.3, LAMP, .05)
        if m.detail:
            w.box(s + 2.3, 0, .16, .3, SILL - .7, PALE, .1)
    if m.detail:
        for z in (2.9, 5.7):
            w.panel(41.5, z, 83, .13, PALE, .12)
        for x in (-7.1, 1.9, 11.1):
            for k in (-1, 0, 1):
                w.panel(39.5 + x + k * 1.9, 0, 1.6, 2.5, clear_glass("7fa3ad"), .14)
    for x in (-7.1, 1.9, 11.1):
        # Upswept canopies over the three pairs of doors.
        y0, y1, z = -27.6, -18.3, 6.0
        m.quad((x - 3.7, y0, z + .4), (x + 3.7, y0, z + .4), (x + 3.7, y1, z + .3), (x - 3.7, y1, z + .3), WHITE)
        m.quad((x - 3.7, y0, z + .1), (x - 3.7, y1, z - .4), (x + 3.7, y1, z - .4), (x + 3.7, y0, z + .1), PALE)
        m.quad((x - 3.7, y0, z + .1), (x + 3.7, y0, z + .1), (x + 3.7, y0, z + .4), (x - 3.7, y0, z + .4), WHITE)
        m.quad((x - 3.7, y1, z - .4), (x - 3.7, y0, z + .1), (x - 3.7, y0, z + .4), (x - 3.7, y1, z + .3), WHITE)
        m.quad((x + 3.7, y0, z + .1), (x + 3.7, y1, z - .4), (x + 3.7, y1, z + .3), (x + 3.7, y0, z + .4), WHITE)
        m.light(x, -22, 4.8, 6, "ffd2a0")


def canopy(m):
    """The steel trellis, nineteen tapered ribs with purlins across them."""
    for i in range(19):
        x = -39.3 + 82.6 * i / 18
        for s in (-1, 1):
            p = [(x + s * .13, -19, 35.0), (x + s * .13, -28.8, 36.65), (x + s * .13, -28.8, 37.0), (x + s * .13, -19, 36.6)]
            m.quad(*(p if s < 0 else p[::-1])[::-1], DARK)
        m.quad((x - .13, -28.8, 37), (x + .13, -28.8, 37), (x + .13, -19, 36.6), (x - .13, -19, 36.6), PALE)
        m.quad((x + .13, -28.8, 36.65), (x - .13, -28.8, 36.65), (x - .13, -19, 35), (x + .13, -19, 35), DARK)
    for y, z in ((-28.9, 36.95), (-26.9, 36.9), (-24.9, 36.8), (-22.9, 36.75), (-20.9, 36.65)):
        slab(m, -39.5, y - .1, 43.5, y + .1, z, z + .18, STEEL, STEEL, True)


def stonework(m):
    """The limestone box and pier that frame the glass, and the tall fin."""
    slab(m, -67, -23.1, -39.5, -13, 7.2, 27.3, LIME, top=LIME, bottom=True)
    slab(m, -66.2, -22.4, -39.9, -13, 0, 7.2, GRANITE, False)
    m.prism([(43.5, -19.2), (50, -18.4), (50, -1.6), (43.5, -1.6)], 0, 34.2, LIME, ROOF)
    m.prism([(50, -18.9), (54.6, -18.2), (54.6, -1.6), (50, -1.6)], 0, 34.2, LIME, ROOF)
    slab(m, -86.5, -1.7, -39.5, 0, 0, 34.8, CAST, CAST)
    w = m.wall((-67, -23.1), (-39.5, -23.1))
    for s in (11.3, 17, 22.2):
        w.panel(s, 8.4, .32, 18.9, JOINT, .03)
    for i in range(7):
        w.panel(2.2 + 3.7 * i, .2, 1.7, 3.5, DARK, -.63)
    if m.detail:
        for i in range(1, 9):
            w.panel(13.75, 7.2 + 2.2 * i, 27.5, .07, JOINT, .045)
        for (a, b, length) in (((50, -18.9), (54.6, -18.2), 4.65), ((54.6, -18.2), (54.6, -1.6), 16.6),
                               ((43.5, -19.2), (50, -18.4), 6.55)):
            v = m.wall(a, b)
            for i in range(1, 9):
                v.panel(length / 2, 3.9 * i - .5, length, .08, JOINT, .03)


BALL = [(8.5, 41.6), (11, 41.9), (14, 42.55), (19, 43.55), (25, 44.45), (31, 45.1), (37, 45.38), (43, 45.27),
        (49, 44.8), (55, 43.95), (61, 42.8), (66, 41.7), (70, 41.6)]


def upper(m):
    # Main body behind the lobby, from Race Street to the Arch Street bays.
    slab(m, -82, -1.6, 68.5, 85, 0, MAIN, CAST)
    slab(m, -92.1, 10.1, -82, 85.5, 0, 24.5, CAST)
    vault(m, -67.5, 53.5, BALL if m.detail else BALL[::2], MAIN, WHITE, PALE)
    m.quad((-67.5, 8.5, MAIN), (53.5, 8.5, MAIN), (53.5, 8.5, 41.6), (-67.5, 8.5, 41.6), PALE)
    m.quad((53.5, 70, MAIN - 9), (-67.5, 70, MAIN - 9), (-67.5, 70, 41.6), (53.5, 70, 41.6), PALE)
    # Plant roof along the Race Street side.
    slab(m, -77.5, 84, -45.8, 157, 7.5, MAIN + .1, CAST)
    slab(m, -81.5, 157, -69, 168, 7.5, 30.9, CAST)
    slab(m, -69, 157, -57, 168, 7.5, 35.2, CAST)
    for y in (114, 124, 134):
        slab(m, -54.2, y - 4, -47, y + 4, MAIN, 35.7, STEEL, PALE)
        m.column(-50.6, y, 35.7, 3, .9, DARK, 14 if m.detail else 8)
    slab(m, -53, 92, -46.5, 107, MAIN, 33.6, PALE, PALE)
    for x, y, a, b, h in ((-70, 97, 7, 5, 2.2), (-62, 108, 5, 8, 1.6), (-71, 122, 4, 9, 2.6), (-63, 142, 6, 5, 2)):
        m.box(x, y, MAIN + .1, a, b, h, PALE, bottom=False)
    for y in (11.5, 56):
        slab(m, 68.5, y, 75, y + 12, 17, 28, CAST)
    for i in range(5):
        # Lights and fans in the gutter behind the entrance roof.
        m.box(-31 + 15.8 * i, 4.6, MAIN, 3, 2.2, 3.3, STEEL, bottom=False)
    # Race Street openings in the stone, mostly dark.
    w = m.wall((-92.1, 85.5), (-92.1, 10.1))
    for i in range(12):
        for j, z in enumerate((9.5, 16.5)):
            w.panel(4 + 6.1 * i, z, 3.4, 3.2, LAMP if (i * 5 + j * 7) % 11 < 2 else PANE, .06)
        if m.detail:
            w.panel(4 + 6.1 * i, 0, 4.2, 4.4, DARK, .06)
            w.panel(4 + 6.1 * i, 14.2, 6.1, .12, JOINT, .05)


VALLEYS = [157, 192, 228, 264, 300.5, 337, 373.5, 409]


def halls(m):
    n = 10 if m.detail else 6
    west = arc(70, 101.8, 22.1, 25.05, n) + arc(103.5, 138, 21.8, 25.1, n) + [(157, 21.6)]
    vault(m, -45.8, 68.5, west, 16, WHITE, CAST)
    east = []
    for a, b in zip(VALLEYS, VALLEYS[1:]):
        east += arc(a + .6, b - .6, 22, 25.1, n)
    east += [(411.5, 22.5)]
    vault(m, -45.8, 68.5, east, 15, WHITE, CAST)
    slab(m, -45.8, 156.5, 68.5, 157.4, 21, 22.9, PALE, PALE)
    # Skylights and the paired seams on the older roof.
    for a, b in zip(VALLEYS, VALLEYS[1:]):
        for x in (-7.5, 30.5):
            if m.detail:
                for d in (-1.6, 1.6):
                    line = [(y, z + .1) for y, z in arc(a + .6, b - .6, 22, 25.1, n)]
                    vault(m, x + d - .2, x + d + .2, line, 0, "b9bcb9", ROOF, (False, False))
            m.box(x + 3.4, (a + b) / 2, 25, 2, 2, .7, STEEL, bottom=False)
    for x in (-32, -12, 34, 53):
        for y in (86, 120):
            m.box(x, y, 24.9, 2, 2, .7, STEEL, bottom=False)
    # 11th Street end.
    m.quad((68.5, 411.5, 0), (-45.8, 411.5, 0), (-45.8, 411.5, 22.5), (68.5, 411.5, 22.5), RED)
    w = m.wall((68.5, 411.5), (-45.8, 411.5))
    for i in range(13):
        s = 4.4 + 8.79 * i
        for j, (z, h) in enumerate(((1, 5), (10, 6.5))):
            w.panel(s, z, 5, h, LAMP if (i * 5 + j * 4) % 9 < 2 else PANE, .06)
        w.box(s + 4.4, 0, 1.1, .7, 22.5, CAST)
    for z in (8, 18.5):
        w.panel(57, z, 114.3, .8, CAST, .1)


def corner(m):
    """The 11th Street end of the Arch Street wing."""
    w = m.wall((88.5, 403), (68.5, 403))
    for i in range(2):
        for z, h in ((1, 5), (10, 6.5)):
            w.panel(5.5 + 9 * i, z, 5, h, LAMP if (i, z) == (1, 10) else PANE, .06)
        w.box(1 + 9 * i, 0, 1.1, .7, 20.8, CAST)
    for z in (8, 18.5):
        w.panel(10, z, 20, .8, CAST, .1)


def race(m):
    """Truck deck, docks and plant on the Race Street side of the halls."""
    # The deck bridges 13th and 12th streets.
    for a, b in ((85.5, 139), (154, 278), (292, 386)):
        slab(m, -96, a, -45.8, b, 0, 6.4, CAST, False)
    slab(m, -96, 85.5, -57, 386, 6.4, 7.5, CAST, DECK, True)
    slab(m, -96, 85.5, -95.5, 386, 7.5, 8.5, CAST, CAST)
    slab(m, -57, 168, -45.8, 386, 6.4, 15.5, CAST)
    for a, b in ((169, 178), (204, 215), (241, 253), (313, 325), (351, 361), (387, 397)):
        slab(m, -57, a, -45.9, b, 15.5, 21.5, CAST)
    slab(m, -75, 168, -57, 180, 7.5, 15.5, CAST)
    slab(m, -75, 180, -57, 192, 7.5, 21.1, CAST)
    slab(m, -75, 373, -45.9, 384, 7.5, 21.1, CAST)
    m.prism([(-93, 386), (-45.8, 386), (-45.8, 408.5), (-93, 408.5)], 0, 15.5, RED, ROOF)
    slab(m, -75, 264, -64, 302, 7.5, 27.7, CAST)
    slab(m, -64, 264, -45.9, 302, 7.5, 22, CAST)
    for y in (270.5, 283, 295.5):
        slab(m, -60, y - 4.8, -49, y + 4.8, 22, 28, STEEL, PALE)
        m.column(-54.5, y, 28, 4, .9, DARK, 14 if m.detail else 8)
    # Dock doors, then a run of openings along the street wall.
    w = m.wall((-57, 386), (-57, 168))
    for i in range(24):
        y = 176 + 8.4 * i
        if not (262 < y < 304 or y < 194 or y > 371):
            w.panel(386 - y, 7.6, 4.4, 4.6, DARK, .06)
    for a, b in ((85.5, 139), (154, 278), (292, 386)):
        w = m.wall((-96, b), (-96, a))
        count = round((b - a) / 9)
        for i in range(count):
            w.panel((i + .5) * w.length / count, .9, 5, 3.6, LAMP if (i * 7 + round(a)) % 8 == 0 else PANE, .06)
    w = m.wall((-45.8, 408.5), (-93, 408.5))
    for i in range(6):
        w.panel(4 + 7.8 * i, 2, 4.2, 3, PANE, .06)
        w.panel(4 + 7.8 * i, 9, 4.2, 3.4, LAMP if i in (1, 4) else PANE, .06)


NEW = [25.2 + 9.13 * i for i in range(12)]
OLD = [168.4 + 9.13 * i for i in range(12)] + [282.4, 296, 307, 355.6, 368, 378.4, 387.6, 397]


def dormers(m, crests, y0, y1, low, high):
    """A row of small vaults crossing one long ridge."""
    line = [(y0, low)]
    for c in crests:
        r = 3.6
        shape = ((-r, 0), (-1.9, .72), (0, 1), (1.9, .72), (r, 0)) if m.detail else ((-r, 0), (-1.2, .95), (1.2, .95), (r, 0))
        line += [(c + d, low + (high - low) * t) for d, t in shape]
    line += [(y1, low)]
    vault(m, 78, 88.9, line, low - 1.2, PALE, PANE)
    ridge = high + .8
    m.quad((80.6, y0, low), (83.4, y0, ridge), (83.4, y1, ridge), (80.6, y1, low), PALE)
    m.quad((83.4, y0, ridge), (86.2, y0, low), (86.2, y1, low), (83.4, y1, ridge), PALE)
    m.tri((80.6, y0, low), (86.2, y0, low), (83.4, y0, ridge), PALE)
    m.tri((86.2, y1, low), (80.6, y1, low), (83.4, y1, ridge), PALE)
    for c in crests:
        # Pale frame around each arched window.
        pts = [(c - 3.6, low), (c - 1.9, low + (high - low) * .72), (c, high), (c + 1.9, low + (high - low) * .72), (c + 3.6, low)]
        if m.detail:
            for (a, p), (b, q) in zip(pts, pts[1:]):
                m.quad((88.95, a, p - .5), (88.95, b, q - .5), (88.95, b, q + .1), (88.95, a, p + .1), WHITE)
            for d in (-1.2, 1.2):
                slab(m, 88.9, c + d - .06, 89, c + d + .06, low - 1.2, high - .3 - .2, WHITE, WHITE)


def bays(m, crests, base, x=88.5, seed=0):
    """Brick bays with paired windows between limestone piers."""
    for i, c in enumerate(crests):
        w = south(m, x, c - 4.57, c + 4.57)
        for j, (z, h) in enumerate(((1, 5.6), (9.4, 6.6))):
            for k in (0, 1):
                s = 2.75 + 3.64 * k
                on = (i * 5 + j * 3 + k * 4 + seed) % 11 < 2
                w.panel(s, z, 2.35, h, LAMP if on else PANE, .05)
                if m.detail:
                    w.panel(s, z, .1, h, WHITE, .09)
                    for t in (.3, .8):
                        w.panel(s, z + h * t, 2.35, .1, WHITE, .1)
        w.box(0, 0, 1, .7, base, CAST)
        if m.detail:
            w.box(0, base - 1.3, 1.5, 1.4, 1.3, LIME)
            w.panel(4.57, 7.4, 8.2, .5, LIME, .06)
            w.panel(4.57, 16.4, 8.2, .4, LIME, .06)


def oriel(m, y, x=88.5):
    """A round bay over the pavement."""
    n = 8 if m.detail else 4
    ring = [(x + 2.9 * sin(pi * i / n), y - 4.4 * cos(pi * i / n)) for i in range(n + 1)]
    m.prism(ring, 7.6, 9.2, CAST, False, bottom=True)
    m.prism(ring, 9.2, 15.4, PANE, False)
    m.prism(ring, 15.4, 17.3, CAST, ROOF)
    if m.detail:
        for a, b in ring:
            m.box(a, b, 9.2, .22, .22, 6.2, WHITE, top=False, bottom=False)


def portal(m, x, y0, y1, top, north):
    """A low arch over a cross street, with a broad window above it."""
    mid, half, n = (y0 + y1) / 2, (y1 - y0) / 2, 8 if m.detail else 4
    pts = [(mid - half * cos(pi * i / n), 4.7 + 2 * sin(pi * i / n)) for i in range(n + 1)]
    for (a, p), (b, q) in zip(pts, pts[1:]):
        m.quad((x, a, p), (x, b, q), (x, b, top), (x, a, top), LIME)
    w = south(m, x, y0, y1)
    s = w.length / 2
    w.panel(s, 9, w.length * .6, 5.4, PANE, .06)
    for i in (0, 3):
        w.panel(s + w.length * .12 * (i - 2), 9.2, w.length * .1, 2.4, LAMP, .1)
    if m.detail:
        for i in range(7):
            w.panel(s + w.length * .1 * (i - 3), 9, .12, 5.4, WHITE, .12)
        for z in (10.6, 13.2):
            w.panel(s, z, w.length * .6, .12, WHITE, .13)
    # Side walls and ceiling of the street below the halls.
    m.quad((north, y0, 0), (x, y0, 0), (x, y0, 6.8), (north, y0, 6.8), SHADE)
    m.quad((x, y1, 0), (north, y1, 0), (north, y1, 6.8), (x, y1, 6.8), SHADE)
    m.quad((north, y0, 6.4), (north, y1, 6.4), (x - .3, y1, 6.4), (x - .3, y0, 6.4), SHADE)


def arch(m):
    # The stone corner by the old office tower at Broad Street.
    slab(m, 68.5, -1.6, 88.5, 20.4, 0, 17.2, LIME)
    w = south(m, 88.5, -1.6, 20.4)
    m.box(89.2, 2.6, 5, 1.6, 6.4, .5, PALE)
    w.panel(4.2, 5.6, 6, 11, FRONT, .06)
    w.panel(4.2, 0, 3.4, 3, LAMP, .06)
    for i in range(4):
        w.panel(10.4 + 2.9 * i, 6.4, 1.4, 1.4, PANE, .06)
        w.panel(10.4 + 2.9 * i, .8, 1.4, 2.6, PANE, .06)
    if m.detail:
        for i in range(6):
            w.panel(4.2, 6.8 + 1.8 * i, 6.2, .16, PALE, .25)
    # Expansion bays, 13th Street, then the older bays to 11th Street.
    slab(m, 68.5, 20.4, 88.5, 131, 0, 20.9, RED)
    bays(m, NEW, 20.9)
    dormers(m, NEW, 20.6, 131, 20.9, 24.1)
    for y in (NEW[3] - 4.57, NEW[7] - 4.57):
        oriel(m, y)
    slab(m, 68.5, 131, 88.5, 138.6, 0, 17.2, LIME)
    slab(m, 68.5, 154.4, 88.5, 163.8, 0, 17.2, LIME)
    portal(m, 79, 138.6, 154.4, 17.2, -96)
    slab(m, 68.5, 138.6, 79, 154.4, 17.1, 17.2, LIME)
    for y0, y1 in ((131.6, 138), (155, 163)):
        w = south(m, 88.5, y0, y1)
        for j, (z, h) in enumerate(((1.4, 4), (6.4, 1.6), (9, 6))):
            w.panel(w.length / 2, z, w.length - 1.6, h, LAMP if j == 1 else PANE, .06)
            if m.detail:
                for k in (-1, 1):
                    w.panel(w.length / 2 + k, z, .14, h, WHITE, .1)
    slab(m, 68.5, 163.8, 88.5, 278, 0, 20.8, RED)
    slab(m, 68.5, 292, 88.5, 403, 0, 20.8, RED)
    slab(m, 68.5, 278, 88.5, 292, 6.4, 20.8, LIME)
    bays(m, OLD[:8], 20.8, seed=4)
    bays(m, OLD[17:], 20.8, seed=2)
    dormers(m, OLD, 162, 402, 21.9, 23.9)
    slab(m, 78, 162, 88.6, 402, 20.7, 21.9, CAST, False)
    oriel(m, OLD[4] + 4.57)
    # Projecting fronts on both sides of 12th Street.
    m.prism([(88.5, 236.5), (94, 238), (94, 275), (89.5, 278), (88.5, 278)], 0, 17.1, LIME, ROOF)
    m.prism([(88.5, 292), (89.5, 292), (94, 297), (94, 372), (88.5, 375)], 0, 17.1, LIME, ROOF)
    for a, b, k in ((238, 275, 4), (297, 311, 2), (352, 372, 2)):
        w = south(m, 94, a, b)
        for i in range(k):
            s = (i + .5) * w.length / k
            for j, (z, h) in enumerate(((1, 5.2), (8.6, 6.4))):
                w.panel(s, z, w.length / k - 2, h, LAMP if (i * 3 + j + k) % 5 == 0 else PANE, .06)
                if m.detail:
                    for d in (-1.2, 1.2):
                        w.panel(s + d, z, .14, h, WHITE, .1)
                    w.panel(s, z + h * .7, w.length / k - 2, .14, WHITE, .11)
    portal(m, 88.6, 278, 292, 20.8, -96)
    # Mouth of the footbridge to the old train shed, cut at the street line.
    slab(m, 88.5, 312, 94.1, 350.5, 6.4, 21.6, CAST, ROOF, True)
    w = south(m, 94.1, 312, 350.5)
    for i in range(6):
        w.panel(4 + 6.1 * i, 9.5, 4.4, 7, LAMP if i in (1, 4) else PANE, .06)
    for y in (20.4, 164):
        m.beam((86.5, y, 21), (86.5, y, 31), .09, PALE, 5 if m.detail else 3, .03)


def build(m):
    broad(m)
    canopy(m)
    stonework(m)
    upper(m)
    halls(m)
    race(m)
    arch(m)
    corner(m)
