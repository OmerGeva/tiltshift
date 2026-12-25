"""Seattle Opera Center, 363 Mercer Street, 2018.

Mercer Street is on the negative Y side and 4th Avenue North on the negative X
side. Outline and roof heights follow the 2021 federal lidar. The facade
divisions and the scrim pattern are original estimates.
"""
from hashlib import blake2b
from math import hypot

from art import clear_glass, glass, leaf, metal, standing_seam, warm, washed

EAST, NORTH, SOUTH, WEST = -26.4, -37.8, 37.5, 26.7
MAIN, UPPER, HIGH, LOW = 14.4, 18.0, 20.4, 5.7
STEP = 7.7
FOLD, BEND = (STEP, -38.0), (WEST, -42.5)

PLACE = dict(
    name="Seattle Opera Center",
    at=[-122.34944661, 47.62407542],
    angle=179.6,
    group="attraction",
    view=[-2, -2, 5, 18.3, 62, 212],
    detail=60,
    replace=[
        [(EAST, NORTH), FOLD, BEND, (WEST, 37.5), (EAST, 37.5)],
        [(15, 37.5), (26.4, 37.5), (26.4, 61), (15, 61)],
    ],
)

NAVY = metal("38414e")
BLUE = standing_seam("626d7c")
SCRIM = [metal(c) for c in ("66717f", "5d6877", "717c8b", "57616f")]
SILVER = metal("b3bbc2")
FIN = metal("d3d8dc")
WHITE = washed("ece8e0")
CONCRETE = "bcb8af"
PAVING = "c9c5bb"
ROOF = "e9e9e4"
CURB = "cfd1cf"
PANE = glass("36485a")
OFFICE = glass("5c7183")
UNIT = metal("a9afb2")


def chance(*key):
    digest = blake2b("/".join(map(str, key)).encode(), digest_size=4).digest()
    return int.from_bytes(digest, "big") / 2**32


def sheet(wall, ring, tint, out=0.):
    """A flat convex piece of facade, counterclockwise in (along, up)."""
    p = [wall.pt(s, z, out) for s, z in ring]
    for a, b in zip(p[1:], p[2:]):
        wall.model.tri(p[0], a, b, tint)


def within(ring, s, z):
    return all((c - a) * (z - b) - (d - b) * (s - a) >= -1e-6
               for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1]))


def scrim(m, wall, key, regions, open_near):
    """Metal tiles in vertically shifted columns in front of a dark wall. Some gaps are lit.

    open_near is the wall position where the tiles are loosest.
    """
    for ring in regions:
        sheet(wall, ring, NAVY, .03)
    w, h = 1.12, .74
    for col in range(int(wall.length / w)):
        s, drop = (col + .5) * wall.length / int(wall.length / w), h * chance(key, "drop", col)
        for row in range(int(HIGH / h) + 1):
            z = drop + (row + .5) * h
            if not all(any(within(r, s, q) for r in regions) for q in (z - .27, z + .27)):
                continue
            r = chance(key, row, col)
            gap = .46 - .011 * min(26, abs(s - open_near))
            if r < gap:
                if r < gap * .36:
                    wall.panel(s, z - .24, .66, .48, warm("d8c39a"), .06)
                elif m.detail:
                    wall.panel(s, z - .3, .9, .6, OFFICE, .06)
                continue
            tone = SCRIM[int(chance(row, col, key) * 4)]
            if not m.detail:
                if tone in (SCRIM[0], SCRIM[2]):
                    wall.panel(s, z - .3, .98, .6, tone, .14)
                continue
            out = .14 + .24 * chance(col, key, row)
            wall.panel(s, z - .3, 1.04, .6, tone, out)
            if out > .26:
                a, b = s - .52, s + .52
                m.quad(wall.pt(a, z + .3, out), wall.pt(b, z + .3, out),
                       wall.pt(b, z + .3, 0), wall.pt(a, z + .3, 0), SCRIM[0])


def glazing(m, wall, key, s0, s1, levels, n, share, colors=("e8c793", "dfb27c")):
    """Mullioned glass. The same bays are lit at both levels of detail."""
    z0, z1 = levels[0], levels[-1]
    wall.panel((s0 + s1) / 2, z0, s1 - s0, z1 - z0, PANE, .03)
    bay = (s1 - s0) / n
    for i in range(n):
        for j, (a, b) in enumerate(zip(levels, levels[1:])):
            r = chance(key, i, j)
            if r < share:
                wall.panel(s0 + (i + .5) * bay, a + .12, bay - .24, b - a - .24,
                           warm(colors[int(r * 100) % len(colors)]), .07)
    if m.detail:
        for i in range(n + 1):
            wall.box(s0 + i * bay, z0, .11, .24, z1 - z0, FIN, .1)
        for z in levels:
            wall.box((s0 + s1) / 2, z - .05, s1 - s0, .14, .1, NAVY, .09)
    else:
        for i in range(0, n + 1, 2):
            wall.panel(s0 + i * bay, z0, .2, z1 - z0, FIN, .1)


def masses(m):
    # Main block, with the public hall and entrance set back under it.
    main = [(EAST + .35, NORTH + .35), (STEP, NORTH + .35), (STEP, -23.2), (-3, -23.2),
            (-3, SOUTH), (-12.2, SOUTH), (-12.2, 32), (EAST + .35, 25.3)]
    m.cap(main, MAIN, ROOF)
    corner = [(EAST + .35, NORTH + .35), (STEP, NORTH + .35), (STEP, -32.5), (EAST + .35, -32.5)]
    m.cap(corner[::-1], 8.9, WHITE)
    # Roof terrace at the southeast corner.
    terrace = [(EAST, 25.3), (-12.2, 32), (-12.2, SOUTH), (EAST, SOUTH)]
    m.cap(terrace, LOW, "b9b5aa")
    diagonal = m.wall((-12.2, 32), (EAST + .35, 25.3))
    diagonal.panel(diagonal.length / 2, LOW, diagonal.length, MAIN - LOW, SILVER, 0)
    for j, z in enumerate((6.1, 10.3)):
        glazing(m, diagonal, f"terrace{j}", .8, diagonal.length - .8, [z, z + 3.1], 6, .34)
    side = m.wall((-12.2, SOUTH), (-12.2, 32))
    side.panel(side.length / 2, LOW, side.length, MAIN - LOW, BLUE, 0)
    # Rehearsal and assembly block, its fold toward McCaw Hall and the south wing.
    block = [(STEP, -36.9), (WEST, -36.9), (WEST, SOUTH), (26.4, SOUTH), (26.4, 61),
             (15, 61), (15, SOUTH), (-3, SOUTH), (-3, -23.2), (STEP, -23.2)]
    m.cap(block, UPPER, ROOF)
    ends = ((block[9], block[0], MAIN), (block[8], block[9], MAIN), (block[7], block[8], MAIN),
            (block[6], block[7], 0), (block[5], block[6], 0), (block[4], block[5], 0),
            (block[1], (WEST, 61), 0))
    for a, b, z in ends:
        w = m.wall(a, b)
        w.panel(w.length / 2, z, w.length, UPPER - z, BLUE, 0)
    rear = m.wall((-3, SOUTH), (EAST, SOUTH))
    rear.panel(4.6, 0, 9.2, MAIN, BLUE, 0)
    rear.panel(9.2 + 7.1, 0, 14.2, LOW, NAVY, 0)
    # The fold rises above the rest and closes against its neighbor.
    fold = [FOLD, BEND, (WEST, -36.9), (STEP, -36.9)]
    m.cap(fold, HIGH, ROOF)
    for a, b, z in (((STEP, -36.9), FOLD, MAIN), ((WEST, -36.9), (STEP, -36.9), UPPER), (BEND, (WEST, -36.9), 0)):
        w = m.wall(a, b)
        w.panel(w.length / 2, z, w.length, HIGH - z, BLUE, 0)
    # Raised parapets are part of the silhouette at every scale.
    for ring, top in ((main, MAIN), (block, UPPER), (fold, HIGH), (terrace, LOW)):
        if m.detail:
            for a, b in zip(ring, ring[1:] + ring[:1]):
                m.wall(a, b).box(hypot(b[0] - a[0], b[1] - a[1]) / 2, top,
                                 hypot(b[0] - a[0], b[1] - a[1]), .28, .22, CURB, -.14)


def mercer(m):
    wall = m.wall((EAST, NORTH + .3), (STEP, NORTH + .3))
    end = wall.length
    x = lambda v: v - EAST
    upper = [(0, 8.9), (end, 8.9), (end, 14.75), (0, 14.75)]
    solid = [(x(2.8), 1.7), (x(5.2), .7), (end, .7), (end, 8.9), (x(2.8), 8.9)]
    sill = [(x(-9), 4.25), (x(2.8), 1.7), (x(2.8), 5.1), (x(-9), 5.1)]
    scrim(m, wall, "mercer", [upper, solid, sill], 0)
    # Performance hall behind drapes at the corner.
    hall = m.wall((EAST + .6, -33.3), (-10, -33.3))
    glazing(m, hall, "hall", 0, hall.length, [.7, 3.4, 6.1, 8.9], 8, .52, ("d99572", "e4ab7c", "ebc995"))
    m.box(-9.6, -33.4, .7, .8, .8, 8.2, CONCRETE)
    back = m.wall((-10, -32.6), (STEP, -32.6))
    back.panel(back.length / 2, .7, back.length, 8.2, NAVY, -.1)
    glazing(m, back, "lobby", .9, 13.5, [.7, 3.9], 7, .6, ("e9b979", "dd8f63"))
    # Second-floor gallery projecting over the entrance.
    gallery = m.wall((-9, -36.7), (2.8, -36.7))
    glazing(m, gallery, "gallery", 0, gallery.length, [5.1, 8.9], 6, .5)
    m.quad((-9, -32.6, 5.1), (-9, -36.7, 5.1), (-9, -36.7, 8.9), (-9, -32.6, 8.9), PANE)
    m.quad((-9, -32.6, 4.3), (2.8, -32.6, 4.3), (2.8, -37.4, 4.3), (-9, -37.4, 4.3), WHITE)
    m.quad((-9, -32.6, 4.3), (-9, -37.5, 4.3), (-9, -37.5, 5.1), (-9, -32.6, 5.1), SCRIM[1])
    # Bright edge where the scrim folds down to the pavement.
    edge = [wall.pt(x(-9), 4.2, .1), wall.pt(x(2.8), 1.65, .1), wall.pt(x(5.2), .65, .1)]
    m.rail(edge, .1, FIN, 4)
    for px in (-20.5, -14, -4, 1):
        m.light(px, -34.8, 3.4, 4.2, "ffc98b")


def fold(m):
    wall = m.wall(FOLD, BEND)
    n = wall.length
    top, lip = HIGH, 14.8
    foot = [(0, .3), (2.1, .3), (9.6, 5.7), (0, 5.7)]
    lower = [(0, 5.7), (n, 5.7), (n, lip), (0, lip)]
    right = [(12.4, lip), (n, lip), (n, 18.2), (13.4, 18.2)]
    crown = [(0, 18.2), (n, 18.2), (n, top), (0, top)]
    scrim(m, wall, "fold", [foot, lower, right, crown], -4)
    # Long opening above the scrim, with clerestory glass set behind it.
    glazing(m, wall, "clerestory", .3, 13.2, [lip + .3, 17.2], 8, .5)
    wall.box(6.3, lip, 12.6, .5, .3, FIN, .15)
    wall.box(6.7, 17.9, 13.4, .5, .3, FIN, .15)
    # Covered way beside McCaw Hall.
    p = [wall.pt(s, 5.7) for s in (9.6, n)]
    m.quad(p[0], (*wall.xy(9.6, -5)[:2], 5.7), (WEST, -36.9, 5.7), p[1], WHITE)
    inner = m.wall((STEP, -36.9), (WEST, -36.9))
    inner.panel(inner.length / 2, 0, inner.length, 5.7, NAVY, 0)
    glazing(m, inner, "way", 7.2, 17.6, [.4, 4.3], 6, .5)
    m.box(WEST - .8, -41.6, 0, .85, .85, 5.7, SCRIM[1])
    m.rail([wall.pt(s, z, .1) for s, z in ((2.1, .3), (9.6, 5.7), (n, 5.7))], .1, FIN, 4)
    m.light(20, -39.2, 4.6, 5, "ffc98b")


def avenue(m):
    # Positions along this wall count from its south end.
    wall = m.wall((EAST, SOUTH), (EAST, NORTH))
    y = lambda v: SOUTH - v
    inner = m.wall((EAST + .6, SOUTH), (EAST + .6, NORTH + 4.5))
    # Offices: pale metal, narrow windows and upright fins.
    inner.panel((y(25.3) + y(-14)) / 2, LOW, 39.3, MAIN - LOW, SILVER, 0)
    inner.panel(y(12), 0, 51, LOW, NAVY, 0)
    glazing(m, inner, "stage", y(-2), y(-33.3), [.7, 3.4, 6.1, 8.9], 15, .46,
            ("e8c793", "e0a377", "ebcf9f"))
    for floor, z in enumerate((6.2, 10.4)):
        for i in range(17):
            s = y(24) + i * 2.3
            if floor == 0 and s > y(-2) - .5 or s > y(-13):
                continue
            lit = chance("office", floor, i) < .4
            inner.panel(s, z, 1.25, 2.9, warm("e6cea0") if lit else OFFICE, .05)
            if m.detail:
                inner.box(s + .78, z - .3, .1, .42, 3.5, FIN, .2)
                inner.panel(s, z + 2.05, 1.25, .07, NAVY, .08)
    if m.detail:
        inner.box((y(25.3) + y(-14)) / 2, 9.65, 39.3, .12, .14, FIN, .05)
    # Costume shop windows at the pavement.
    glazing(m, inner, "shop", y(9), y(-2), [.7, 3.8], 5, .6)
    glazing(m, inner, "electrics", y(36), y(25), [.8, 3.2], 5, .4)
    # Scrim band at the corner, falling to a low screen at the south.
    regions = [
        [(y(-9), 8.9), (y(NORTH), 8.9), (y(NORTH), 14.75), (y(-9), 14.75)],
        [(y(18), 1.0), (y(9), 1.0), (y(-9), 8.9), (y(-9), 14.75), (y(16), 5.9)],
        [(y(24), 3.4), (y(18), 1.0), (y(16), 5.9), (y(24), 5.9)],
        [(y(37.5), 3.4), (y(24), 3.4), (y(24), 5.9), (y(37.5), 5.9)],
    ]
    scrim(m, wall, "avenue", regions, wall.length)
    m.quad((EAST + .6, -9, 8.9), (EAST + .6, NORTH + .3, 8.9), (EAST, NORTH + .3, 8.9), (EAST, -9, 8.9), WHITE)
    # Sloping brace that follows the hall's raked seating.
    sheet(inner, [(y(-15.1), .7), (y(-17.1), .7), (y(-9), 5.0), (y(-9), 3.9)], WHITE, .32)
    sheet(inner, [(y(9), 3.9), (y(-9), 3.9), (y(-9), 5.0), (y(9), 5.0)], WHITE, .32)
    # Low concrete base, planted toward the avenue.
    m.box(EAST - .2, 0, 0, .5, 75, .7, CONCRETE)


def grounds(m):
    m.box(-9.4, -36.3, 0, 34, 7.4, .7, PAVING, bottom=False)
    for i in range(4):
        front = -41.1 + .3 * i
        m.box(-15.8, (front - 39.9) / 2, .14 * i, 17.6, -39.9 - front, .14, PAVING, bottom=False)
    # Corner wall left blank, then planting along 4th Avenue North.
    m.box(-25.7, -40.4, 0, 2.2, .4, 1.25, CONCRETE)
    m.box(-26.8, -26.5, 0, .4, 28.2, 1.0, CONCRETE)
    m.box(-28.4, -.3, 0, 2.6, 75.6, .12, "687a4c", bottom=False)
    m.box(-1.2, -40.1, 0, 10.6, 1.3, .35, CONCRETE, top="687a4c", bottom=False)
    if m.detail:
        for i in range(30):
            m.dome(-28.4 + .6 * (chance("x", i) - .5), -36 + i * 2.45, .1, .75,
                   .55 + .35 * chance("h", i), leaf("5f7a45" if i % 3 else "7a8a4e"), 7, 3)
        for x in (-22, -16, -10):
            m.rail([(x, -40.7, .9), (x, -39.4, 1.6)], .035, FIN, 4)
            for py, z in ((-40.7, 0), (-39.4, .6)):
                m.beam((x, py, z), (x, py, z + 1), .03, FIN, 4)


def service(m):
    """Loading doors around the rear yard."""
    rear, wing = m.wall((15, SOUTH), (-3, SOUTH)), m.wall((15, 61), (15, SOUTH))
    for wall, places in ((rear, (4, 9.5)), (wing, (6, 12, 18))):
        for s in places:
            wall.panel(s, .1, 3.7, 4.3, CURB, .06)
            wall.box(s, 4.5, 4.2, .8, .16, FIN, .4)
            if m.detail:
                for i in range(1, 6):
                    wall.panel(s, .1 + i * .7, 3.7, .06, "8d959c", .08)
    for s, z in ((3, 11), (12, 7.5)):
        rear.panel(s, z, 1.3, 2.4, warm("e6cea0") if s == 3 else OFFICE, .06)


def roof(m):
    # Extents and tops from the lidar. Equipment types are simplified.
    for x0, x1, y0, y1, base, top in (
            (-10.9, -4.4, -23.2, -12.6, MAIN, 17.5), (-3, 4.5, -23.6, -23.2, MAIN, 16.2),
            (-7.5, -3.7, 18.2, 26.5, MAIN, 18.0), (-8.9, -3.9, 30.1, 36.6, MAIN, 16.2),
            (-8.0, -4.2, -9.8, -3.6, MAIN, 16.4), (-8.0, -4.2, -1.8, 3.6, MAIN, 16.6),
            (-7.6, -4.4, 6.2, 14.8, MAIN, 16.3),
            (17.3, 20.4, 21.9, 25.8, UPPER, 19.8), (13.1, 16.0, 2.4, 6.3, UPPER, 19.8),
            (22.7, 25.2, 3.3, 7.8, UPPER, 20.2), (17.6, 20.4, 35.5, 36.8, UPPER, 19.8),
            (17.9, 19.2, 41.5, 42.8, UPPER, 19.7)):
        x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        m.box(x, y, base, w, d, top - base, UNIT, bottom=False)
        if m.detail and d > 3 and y0 > -20:
            n = max(1, round(d / 2.8))
            for i in range(n):
                m.column(x, y0 + (i + .5) * d / n, top - .25, min(w, d / n) * .3, .27, "7d868b", 10)
            for i in range(1, 5):
                for side in (-1, 1):
                    m.box(x + side * w / 2, y, base + i * (top - base) / 5, .05, d - .4, .07, "7d858a")
    # Tall thin screens, and the curb beside the plant.
    m.box(8.05, 2.7, UPPER, .18, 52, 2.5, UNIT, bottom=False)
    m.box(14.1, 28.6, UPPER, 12.1, .18, 2.5, UNIT, bottom=False)
    m.box(-11.3, 7, MAIN, .2, 60, .55, CURB, bottom=False)


def build(m):
    masses(m)
    mercer(m)
    fold(m)
    avenue(m)
    grounds(m)
    service(m)
    roof(m)
