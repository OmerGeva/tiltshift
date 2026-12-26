"""British Museum, London. The Great Russell Street front is on the negative Y side.

Plan extents follow a generalized Ordnance Survey outline. Heights combine a few
published figures with estimates, listed in source.json.
"""
from math import cos, hypot, sin, tau

from art import brick, glass, metal, pavers, warm, washed

# The museum without the separate Bloomsbury Street and Montague Street terraces.
SITE = [
    (-57, -100.5), (-30.5, -100.5), (-30.5, -87), (30.5, -87), (30.5, -100.5), (57, -100.5),
    (57, -92), (73, -92), (73, -124), (91, -124), (90.6, -45.5), (57.1, -45.5), (56.4, 66),
    (53.8, 112.3), (-84.5, 112.3), (-84.5, 88.6), (-94.3, 88.6), (-94.3, 65), (-81, 65),
    (-81, 40), (-103.8, 36.3), (-103.2, -45.2), (-97.3, -48.8), (-97.3, -87.1),
    (-87.6, -87.1), (-87.5, -124.2), (-73.2, -124.2), (-73.2, -90.6), (-57, -90.6),
]

PLACE = dict(
    name="British Museum",
    at=[-0.1269382, 51.5194408],
    angle=34.7,
    group="attraction",
    view=[0, -26, 8, 16.93, 52, -8],
    detail=52,
    replace=[SITE],
    lot=dict(
        surface="plaza",
        ground=[(-88.4, -124.5), (91.8, -124.5), (91.4, -44.3), (66, -44.3), (57.4, -36), (57.2, 66),
                (55, 112.7), (-85.7, 112.7), (-95.5, 89.8), (-105, 37.5), (-104.4, -46),
                (-98.5, -49.5), (-98.5, -88.3), (-88.7, -88.3)],
    ),
)

STONE = "ddd3bf"
PALE = "e9e1d0"
SHADE = washed("9d9486")
BRICK = brick("9a7a58")
LEAD = "8d959b"
DARK = "656b6c"
COPPER = "9fc4a8"
DOME = "b3dcc4"
SKY = glass("7f929b")
WHITE = "e8edee"
PANE = glass("3b4852")
STEEL = metal("48525a")

FLOOR, NECK, CORNICE, TOP = 1.9, 15.6, 18.9, 20.0
COURT = (-36, -49, 36, 47)
CENTRE = (0, 4)
DRUM = 22.4

SOUTH = [
    (-57, -49), (-57, -100), (-30.4, -100), (-30.4, -80.8), (-17.3, -80.8), (-17.3, -85.4),
    (17.3, -85.4), (17.3, -80.8), (30.4, -80.8), (30.4, -100), (57, -100), (57, -49),
]
CELLA = [
    (-56, -49), (-56, -84.8), (-51.6, -84.8), (-51.6, -94.4), (-35.8, -94.4), (-35.8, -74.6),
    (35.8, -74.6), (35.8, -94.4), (51.6, -94.4), (51.6, -84.8), (56, -84.8), (56, -49),
]
RANGES = [
    (57, -49), (57, 66), (-80.8, 66), (-80.8, 40), (-57, 40), (-57, -49),
    (-36, -49), (-36, 47), (36, 47), (36, -49),
]


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def grow(ring, d):
    """Move every edge of a counterclockwise, right-angled outline outward."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        u, v = hypot(x - a, y - b), hypot(c - x, e - y)
        out.append((x + d * ((y - b) / u + (e - y) / v), y - d * ((x - a) / u + (c - x) / v)))
    return out


def block(m, ring, z, top, wall, roof=LEAD, lip=.9, trim=None):
    """Walls, a flat roof and a raised parapet that keeps the same height far away."""
    m.prism(ring, z, top, wall, cap=False)
    inner = grow(ring, -.7)
    m.cap(ring, top, trim or wall, [inner[::-1]])
    m.sides(inner[::-1], top - lip, inner[::-1], top, trim or wall)
    m.cap(inner, top - lip, roof)


def lantern(m, x, y, z, w, d, h, paint=SKY, curb=True):
    """A hipped rooflight, or a flat white blind on a low curb when h is small."""
    base = rect(x - w / 2, y - d / 2, x + w / 2, y + d / 2)
    if curb and m.detail:
        m.prism(grow(base, .25), z, z + .5, PALE)
    s = min(w, d) * .46
    peak = rect(x - w / 2 + s, y - d / 2 + s, x + w / 2 - s, y + d / 2 - s)
    if h < 1:
        m.prism(base, z + .5, z + .5 + h, paint)
    else:
        m.prism(base, z + .5, z + .5 + h, paint, roof=peak)


def ionic(m, x, y, z, h, r, turn=0):
    if not m.detail:
        m.column(x, y, z, r, h, STONE, 5, r * .9, cap=False)
        return
    m.column(x, y, z, r * 1.25, .45, PALE, 8, r * 1.12, cap=False)
    m.column(x, y, z + .45, r, h - 1.35, STONE, 9, r * .84, cap=False)
    # Two scrolls read as the wide Ionic capital from map height.
    w, d = (2.75 * r, 2 * r) if not turn else (2 * r, 2.75 * r)
    m.box(x, y, z + h - .95, w, d, .62, PALE, bottom=False)
    m.box(x, y, z + h - .33, 2.2 * r, 2.2 * r, .33, PALE, top=False, bottom=False)


def windows(m, a, b, n, z, w, h, seed, frame=True):
    """The same few occupied rooms glow at both detail levels."""
    wall = m.wall(a, b)
    for i in range(n):
        s = wall.length * (i + .5) / n
        on = (i * 7 + seed * 5) % 11 in (2, 6)
        if m.detail and frame:
            wall.panel(s, z - .3, w + .6, h + .6, PALE, .06)
        if m.detail or on:
            wall.panel(s, z, w, h, warm("8c8371") if on else PANE, .12)
    if not m.detail:
        wall.panel(wall.length / 2, z + h * .2, wall.length * .92, h * .6, PANE, .06)


def front(m):
    m.prism(grow(SOUTH, .7), 0, FLOOR, STONE)
    m.prism(CELLA, FLOOR, NECK, SHADE, cap=False)
    # Entablature in three steps, shared by the wings, colonnade and portico.
    m.prism(SOUTH, NECK, 18.1, STONE, cap=False)
    if m.detail:
        m.prism(grow(SOUTH, .16), 16.75, 16.95, PALE)
    eave = grow(SOUTH, .65)
    m.prism(eave, 18.1, CORNICE, PALE)
    # The parapet stops where the pediment roof runs back over the entrance hall.
    behind = SOUTH[:4] + [(-18.4, -80.8), (-18.4, -71.5), (18.4, -71.5), (18.4, -80.8)] + SOUTH[8:]
    block(m, grow(behind, -.5), CORNICE, TOP, STONE, DARK)

    for side in (-1, 1):
        for i in range(6):                                   # wing front
            ionic(m, side * (31.6 + i * 4.84), -98.9, FLOOR, NECK - FLOOR, .9)
        for i in range(1, 6):                                # courtyard return
            ionic(m, side * 31.6, -98.9 + i * 3.4, FLOOR, NECK - FLOOR, .9, 1)
        for i in range(1, 4):                                # outer return
            ionic(m, side * 55.8, -98.9 + i * 3.4, FLOOR, NECK - FLOOR, .9, 1)
        for i in range(3):                                   # recessed colonnade
            ionic(m, side * (19.75 + i * 3.95), -79.7, FLOOR, NECK - FLOOR, .9)
        ionic(m, side * 16.1, -79.7, FLOOR, NECK - FLOOR, .9)
    for i in range(8):
        ionic(m, -16.1 + i * 4.6, -84.2, FLOOR, NECK - FLOOR, .92)

    # Pediment and the low roof running back from it.
    y0, y1, w, z, apex = -85.4, -72, 17.95, CORNICE, 23.7
    m.tri((-w, y0, z), (w, y0, z), (0, y0, apex - .3), SHADE)
    m.tri((w, y1, z), (-w, y1, z), (0, y1, apex - .3), STONE)
    for s in (-1, 1):
        lo, hi = (s * (w + .3), z), (0, apex)
        a, b = (lo, hi) if s < 0 else (hi, lo)
        m.quad((a[0], y0 - .7, a[1]), (b[0], y0 - .7, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1]), COPPER)
        m.quad((a[0], y0 - .7, a[1] - .75), (b[0], y0 - .7, b[1] - .75),
               (b[0], y0 - .7, b[1]), (a[0], y0 - .7, a[1]), PALE)
    if m.detail:
        # Abstract masses stand for the 1852 figure group.
        for i in range(-6, 7):
            h = (apex - z - 1.1) * (1 - abs(i) / 7.4) * (.93 if i % 2 else 1)
            m.column(i * 2.05, y0 - .05, z + .05, .62, max(h, .6), PALE, 5, .3)
    m.column(0, -70, 19, .16, 14.5, "e7e6df", 5, .08)        # flagpole, no flag

    # Broad steps to the portico, with cheek blocks.
    for i in range(5):
        m.box(0, -86.6 - i * .55, 0, 33.5, 1.4, FLOOR * (1 - (i + .5) / 5.5), PALE, bottom=False)
    for s in (-1, 1):
        m.box(s * 17.7, -88, 0, 1.5, 4, 1.7, STONE, bottom=False)

    # Entrance and tall gallery windows inside the shaded colonnade.
    wall = m.wall((-35.8, -74.6), (35.8, -74.6))
    wall.panel(35.8, FLOOR, 5.4, 9.8, PALE, .08)
    wall.panel(35.8, FLOOR, 3.7, 8.6, warm("6f5b45"), .16)
    for s in (12.8, 19.4, 26.5, 45.1, 52.2, 58.8):
        wall.panel(s, FLOOR + 2.2, 2.3, 6.2, warm("71695c") if s in (26.5, 52.2) else PANE, .1)

    # Copper strips and rooflights seen in the aerial view.
    for s in (-1, 1):
        m.quad(*[(*p, 19.2) for p in rect(min(s * 18.6, s * 30), -79, max(s * 18.6, s * 30), -74.5)], COPPER)
    m.quad(*[(*p, 19.2) for p in rect(33, -98, 55, -92)], COPPER)
    m.quad(*[(*p, 19.2) for p in rect(33, -92, 38, -76)], COPPER)
    lantern(m, -43.7, -91, 19.1, 7.5, 5.5, 2)
    lantern(m, -47.5, -77, 19.1, 5, 13, .3, WHITE)
    lantern(m, -40, -77, 19.1, 4.5, 13, 1.6)
    for y in (-88.5, -83.5):
        lantern(m, 46, y, 19.1, 4, 3.4, 1.5)
    for x in (39, 44.5, 50):
        lantern(m, x, -70.5, 19.1, 4.3, 7, 1.8)
    for i, x in enumerate((-29, -20, -11, 11, 20, 29)):
        lantern(m, x, -67, 19.1, 6, 4, .35, WHITE)
        lantern(m, x, -57, 19.1, 6.4, 6.4 if i % 2 else 9, *((.35, WHITE) if i % 2 else (2,)))
    lantern(m, 0, -62, 19.1, 9, 13, 2)


def roof_height(x, y):
    """Great Court glazing swells from the parapet toward the Reading Room."""
    u, v = x / 36, (y + 1) / 48
    return 19.9 + 6.6 * max(0, (1 - u * u) * (1 - v * v)) ** .5


def great_court(m):
    x0, y0, x1, y1 = COURT
    cx, cy = CENTRE
    n, rows = (56, 6) if m.detail else (28, 3)
    # Corners must be shared points, so angles are spaced evenly along each side.
    k = n // 4
    corners = [(x1, y0), (x1, y1), (x0, y1), (x0, y0)]
    edge = [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k)
            for a, b in zip(corners, corners[1:] + corners[:1]) for i in range(k)]
    grid = []
    for j in range(rows + 1):
        t = j / rows
        ring = []
        for x, y in edge:
            d = hypot(x - cx, y - cy)
            u, v = cx + (x - cx) / d * DRUM, cy + (y - cy) / d * DRUM
            p = x + (u - x) * t, y + (v - y) * t
            ring.append((*p, roof_height(*p)))
        grid.append(ring)
    tints = glass("47786f"), glass("43726a")
    for j in range(rows):
        for i in range(n):
            h = (i + 1) % n
            a, b, c, d = grid[j][i], grid[j][h], grid[j + 1][h], grid[j + 1][i]
            if (i + j) % 2 == 0:              # split along the steel net
                m.quad(a, b, c, d, tints[0])
            else:
                m.tri(a, b, d, tints[1])
                m.tri(b, c, d, tints[1])
    if m.detail:
        # A sparse version of the triangular steel net.
        up = lambda p: (p[0], p[1], p[2] + .07)
        for j in range(rows):
            for i in range(j % 2, n, 2):
                m.wire(up(grid[j][i]), up(grid[j + 1][(i + 1) % n]), .05, "a9c4bb")
                m.wire(up(grid[j][i]), up(grid[j + 1][i - 1]), .05, "a9c4bb")

    # Reading Room: drum collar, shallow copper dome, broad glazed lantern.
    sides = 40 if m.detail else 20
    m.lathe(cx, cy, [(DRUM, 24), (DRUM, 26.6), (21.4, 26.6), (21.4, 26.1)], PALE, sides)
    steps = 7 if m.detail else 4
    profile = []
    for i in range(steps + 1):
        q = i / steps
        r = 21.4 + (6.2 - 21.4) * q
        profile.append((r, 26.1 + 9.0 * (1 - (r / 21.4) ** 2) ** .88))
    m.lathe(cx, cy, profile, DOME, sides)
    z = profile[-1][1]
    m.column(cx, cy, z, 6.2, 1.1, glass("5e6f72"), 20 if m.detail else 10, cap=False)
    m.column(cx, cy, z + 1.1, 6.7, 1.3, "aab4b2", 20 if m.detail else 10, 1.2)
    if m.detail:
        for i in range(20):
            a = tau * i / 20
            pts = [(cx + (r + .12) * cos(a), cy + (r + .12) * sin(a), h + .12) for r, h in profile]
            for p, q in zip(pts, pts[1:]):
                m.wire(p, q, .07, "8fbfa6")


def ranges(m):
    m.prism(RANGES, 0, 17.7, BRICK, cap=False)
    m.prism(grow(RANGES, .35), 17.7, CORNICE, STONE)
    block(m, RANGES, CORNICE, TOP, STONE, LEAD)
    # West range has a rhythm of small rooflights, east range broad white blinds.
    for i in range(12):
        lantern(m, -46, -44 + i * 7.4, 19.1, 11, 5.2, 1.7)
    for i in range(10):
        lantern(m, 46.5, -43 + i * 9.2, 19.1, 10, 6, .35, WHITE)
        if m.detail:
            m.box(39, -43 + i * 9.2, 19.1, 2.2, 5.5, .8, LEAD, bottom=False)
    for i, x in enumerate((-70, -50, -29, -8, 13, 34)):
        lantern(m, x, 57.5, 19.1, 17, 7, *((.35, WHITE) if i < 4 else (2,)))
    windows(m, (57, -44), (57, 64), 18, 11.4, 1.7, 3.6, 1)
    windows(m, (57, -44), (57, 64), 18, 4.2, 1.7, 4, 3)
    windows(m, (-57, 38), (-57, -44), 13, 12, 1.6, 3.6, 2)
    windows(m, (-80.8, 65), (-80.8, 41), 3, 9, 2.2, 4.5, 4)


def west_galleries(m):
    m.box(-72.5, -4.5, 0, 31, 81, 9.2, BRICK, top=LEAD, bottom=False)
    # The long sculpture gallery and its two hipped transepts.
    m.prism(rect(-103.4, -28, -88, 20), 0, 9.8, BRICK, cap=False)
    m.prism(rect(-103.4, -28, -88, 20), 9.8, 13.6, SKY, roof=rect(-96.2, -28, -95.2, 20))
    for y0, y1 in ((-45, -28), (20, 36.2)):
        ring = rect(-103.4, y0, -84, y1)
        m.prism(ring, 0, 10.6, BRICK, cap=False)
        m.prism(grow(ring, .3), 10.6, 11.1, STONE)
        m.prism(ring, 11.1, 15, SKY, roof=rect(-96, (y0 + y1) / 2 - .5, -91.4, (y0 + y1) / 2 + .5))
    m.box(-68.5, -8, 9.2, 12, 14, 5.4, BRICK, top=DARK, bottom=False)
    m.box(-59.7, 6, 9.2, 5.4, 6, 7, glass("3f8b99"), top=DARK, bottom=False)
    for i in range(5):
        lantern(m, -80.5, -38 + i * 15, 9.2, 9, 9, 1.8)
    for y in (14, 27):
        lantern(m, -67, y, 9.2, 13, 7, 1.8)
    lantern(m, -66, -30, 9.2, 12, 9, 1.8)
    # Exposed service ducts.
    for a, b in (((-76, 24), (-76, -20)), ((-76, 4), (-62, 4)), ((-76, -18), (-62, -18))):
        m.beam((*a, 11.9), (*b, 11.9), .65, "4d4b49", 4)
    m.column(-82.5, -47, 0, .75, 17.5, "a34a4c", 8 if m.detail else 5)
    # Southwest block, the dark modern wing and its pale roof.
    block(m, rect(-90, -73, -57, -48.8), 0, 17.6, STONE, LEAD)
    windows(m, (-90, -50), (-90, -72), 6, 12.6, 1.6, 2.4, 5, False)
    for i in range(2):
        for j in range(3):
            m.box(-84 + j * 4, -66 + i * 4.4, 16.7, 3.2, 3.4, 1.9, WHITE, bottom=False)
    lantern(m, -66, -61, 16.7, 9, 9, 1.8)
    m.box(-77.2, -80.2, 0, 40, 13.6, 11.6, glass("39434b"), top="d5d5cf", bottom=False)
    if m.detail:
        for x in range(-95, -58, 4):
            m.box(x, -87.05, .4, .25, .2, 10.8, STEEL, bottom=False, top=False)


def houses(m):
    for x0, x1, seed in ((-87.4, -73.4, 1), (73.4, 90.8, 4)):
        ring = rect(x0, -123.8, x1, -87.2 if x0 < 0 else -92)
        north = ring[2][1]
        m.prism(ring, 0, 13, STONE, cap=False)
        m.prism(grow(ring, .45), 13, 13.6, PALE)
        m.prism(ring, 13.6, 16.4, LEAD, roof=grow(ring, -5))
        for z in (1.6, 6, 10):
            windows(m, (x0, -123.8), (x1, -123.8), 4, z, 1.4, 2.7 if z < 9 else 2, seed)
            inner = ((x1, -123), (x1, north)) if x0 < 0 else ((x0, north), (x0, -123))
            outer = ((x0, north), (x0, -123)) if x0 < 0 else ((x1, -123), (x1, north))
            windows(m, *inner, 8, z, 1.3, 2.7 if z < 9 else 2, seed + 2, False)
            windows(m, *outer, 8, z, 1.3, 2.7 if z < 9 else 2, seed + 5, False)
            seed += 1
        for y in (-115, -100):
            m.box((x0 + x1) / 2, y, 14.5, 5, 1.2, 4, STONE, bottom=False)
    # White Wing on the Montague Street side.
    ring = rect(57, -91.8, 90.6, -45.7)
    block(m, ring, 0, 18, STONE, LEAD)
    for y in (-84, -76, -68, -60, -52):
        lantern(m, 66, y, 17.1, 10, 5, 1.7)
    lantern(m, 82, -68, 17.1, 7, 32, .4, WHITE)
    for z in (3, 11):
        windows(m, (90.6, -91.8), (90.6, -45.7), 9, z, 1.6, 3.6, int(z))


def north(m):
    # Link behind the north range.
    block(m, rect(-14.9, 66, 56.4, 93), 0, 17.6, BRICK, LEAD)
    for x in (-5, 8, 21, 34, 47):
        lantern(m, x, 79, 16.7, 9, 19, 2)
    # King Edward VII Galleries, facing Montague Place.
    m.prism(rect(-59.8, 93, 53.8, 111), 0, 21.6, STONE, cap=False)
    m.prism(rect(-60.3, 92.6, 54.3, 111.8), 21.6, 22.4, PALE)
    block(m, rect(-59.8, 93, 53.8, 111), 22.4, 24.4, STONE, LEAD)
    for x in (-54.8, 48.8):
        m.box(x, 111.2, 0, 10, 1.8, 24.4, STONE, bottom=False)
    lantern(m, -30, 102, 23.5, 42, 9, .5, WHITE)
    lantern(m, 24, 102, 23.5, 42, 9, 2.2)
    m.box(-3, 102, 23.4, 11, 14, 2.6, STONE, top=LEAD, bottom=False)
    wall = m.wall((48.8, 111), (-54.8, 111))
    wall.box(wall.length / 2, 0, 88, 1.6, 5.2, STONE, .5)
    for i in range(20):
        s = 9.8 + i * 4.42
        x, y = wall.xy(s, .25)
        if m.detail:
            m.column(x, y, 5.2, .95, 14.2, PALE, 7, .82, cap=False)
            m.box(x, y, 19.4, 2.4, 1.9, .9, PALE, bottom=False, top=False)
        else:
            m.column(x, y, 5.2, .95, 15.1, PALE, 4, .85, cap=False)
    m.box(-3, 111.4, 20.3, 88, 1.8, 1.3, STONE, bottom=False)
    for z, h, seed in ((6.6, 4.6, 2), (13.6, 3.8, 5)):
        windows(m, (39, 111), (-45, 111), 19, z, 1.7, h, seed, False)
    # World Conservation and Exhibitions Centre pavilions.
    panel, core = glass("6e7c84"), "d9d3c6"
    for x0, y0, x1, y1 in ((-94, 68, -57, 88), (-55.6, 68, -17.4, 88), (-84.2, 94.8, -64, 112)):
        m.prism(rect(x0, y0, x1, y1), 0, 19.4, panel, cap="a98d76")
        m.quad(*[(*p, 19.55) for p in rect(x0 + 3, y0 + 4, x1 - 3, y1 - 4)], glass("39495a"))
        lantern(m, (x0 + x1) / 2, (y0 + y1) / 2, 19.3, (x1 - x0) * .4, 9, .4, "b9c4c9")
        if m.detail:
            for z in (.2, 4.9, 9.6, 14.3, 18.9):
                m.prism(grow(rect(x0, y0, x1, y1), .14), z, z + .3, STEEL, cap=False)
        m.box(x1 - 5, y1 - 2.4, 19.4, 5, 3.4, 2.6, STEEL, bottom=False)
    m.box(-56.3, 78, 0, 1.6, 16, 18.6, PANE, bottom=False)
    m.box(-79, 91.4, 0, 9.6, 6.8, 18.4, PANE, bottom=False)
    for y in (71, 77.5):
        m.box(-94.2, y, 0, 1.6, 3, 21, core, bottom=False)
    m.box(-84.3, 103, 0, 1.4, 3, 21, core, bottom=False)


def forecourt(m):
    for s in (-1, 1):
        x0, x1 = sorted((s * 13, s * 60))
        m.prism(rect(x0 - .5, -121.5, x1 + .5, -107.5), 0, .1, PALE)
        m.prism(rect(x0, -121, x1, -108), .1, .14, "7f9b58")
        m.quad(*[(*p, .06) for p in rect(min(s * 6, s * 8), -124, max(s * 6, s * 8), -92)], pavers("c5baa7"))
        m.light(s * 10.5, -106, 4.5, 11, "ffd19a", True)
        m.light(s * 24, -83, 4, 13, "ffd19a")
        m.light(s * 44, -102.5, 3, 14, "ffd19a")
        if m.detail:
            m.column(s * 10.5, -106, 0, .13, 4.3, "2f3432", 5)
            # Railings toward the street, open at the central gate.
            for z in (.35, 2.1):
                m.wire((s * 8, -124.1, z), (s * 72, -124.1, z), .06, "2f3432")
            for i in range(17):
                m.box(s * (8 + i * 4), -124.1, 0, .28, .28, 2.5, "2f3432", bottom=False)
    m.light(0, -88, 5, 16, "ffd9a8")


def build(m):
    front(m)
    ranges(m)
    great_court(m)
    west_galleries(m)
    houses(m)
    north(m)
    forecourt(m)
