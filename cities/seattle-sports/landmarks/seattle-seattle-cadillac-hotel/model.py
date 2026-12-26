"""Cadillac Hotel, 319 2nd Avenue South, Seattle.

Red brick corner block of 1889. South Jackson Street is on the negative Y
side and 2nd Avenue South on the positive X side. An alley runs along the
west wall and a separate building adjoins the north party wall.
"""

from math import cos, pi, sin

from art import brick, glass, metal, warm

PLACE = dict(
    name="Cadillac Hotel",
    at=[-122.33197440, 47.59937425],
    angle=0,
    view=[1, -1, 6.2, 19.75, 61, -40],
    replace=[[(-16.5, -9.05), (16.5, -9.05), (16.5, 9.0), (-16.5, 9.0)]],
)

BRICK = brick("b0674f")
COURSE = "9a5340"
HOOD = "b8705a"
STONE = "aaa59b"
FRAME = "40576a"
PANEL = "7890a5"
PANE = glass("26323d")
LIT = warm("8b8574")
COPING = "74392f"
ROOF = "b9b8b0"
UNIT = "c9cbc8"

X, Y = 16.3, 8.85  # brick face; the coping reaches the surveyed edge
BELT = 4.55
SILLS = (5.35, 9.05)
TALL = 2.35  # to the crown of the segmental arch
WEST_ROOF, EAST_ROOF = 12.35, 13.2
PARAPET = 13.8

# Distance along each wall, width and sash pairs.
EAST = [
    (2.35, 0.95, 1), (3.85, 0.95, 1), (5.25, 0.95, 1),
    (8.15, 1.75, 2), (10.75, 1.75, 2),
    (13.75, 0.85, 1), (15.1, 0.85, 1), (16.4, 0.85, 1),
]
EAST_PIERS = [6.5, 12.25, 17.35]
# Jackson Street counted from the 2nd Avenue corner, then flipped.
SOUTH = [(32.6 - d, w, n) for d, w, n in [
    (1.95, 1.0, 1), (4.7, 1.0, 1), (7.9, 1.65, 2), (11.55, 1.65, 2),
    (16.0, 1.5, 2), (18.9, 1.5, 2), (21.2, 0.75, 1),
    (24.6, 1.5, 2), (28.3, 1.2, 2), (30.7, 1.2, 2),
]]
SOUTH_PIERS = [32.6 - d for d in (3.25, 14.0, 22.4, 26.7, 32.2)]

LIT_EAST = {(0, 1), (0, 4), (1, 3), (1, 6)}
LIT_SOUTH = {(0, 2), (0, 6), (0, 8), (1, 0), (1, 5)}


def arc(s, z, width, rise, n):
    """Points of a shallow arch from the right springing to the left."""
    return [
        (s + width / 2 * cos(pi * i / n), z + rise * sin(pi * i / n))
        for i in range(n + 1)
    ]


def arched(m, wall, s, z, width, h, rise, tint, out, n):
    ring = [(s - width / 2, z), (s + width / 2, z)]
    ring += arc(s, z + h - rise, width, rise, n)
    for (a, b), (c, d) in zip(ring[1:], ring[2:]):
        m.tri(wall.pt(*ring[0], out), wall.pt(a, b, out), wall.pt(c, d, out), tint)


def window(m, wall, s, z, width, pairs, light):
    rise = 0.2 + width * 0.09
    steps = 6 if m.detail else 3
    tint = LIT if light else PANE
    arched(m, wall, s, z, width, TALL, rise, FRAME, 0.04, steps)
    if not m.detail:
        wall.panel(s, z + 0.12, width - 0.22, TALL - rise - 0.1, tint, 0.09)
        return
    leaf = (width - 0.12 * (pairs + 1)) / pairs
    for i in range(pairs):
        x = s + (i - (pairs - 1) / 2) * (leaf + 0.12)
        wall.panel(x, z + 0.12, leaf, 0.88, tint, 0.075)
        wall.panel(x, z + 1.09, leaf, TALL - rise - 1.12, tint, 0.075)
    # Brick hood over the arch, with its lit upper edge.
    low = arc(s, z + TALL - rise + 0.02, width + 0.05, rise, 6)
    high = arc(s, z + TALL - rise + 0.02, width + 0.55, rise + 0.27, 6)
    for a, b, c, d in zip(low, high, high[1:], low[1:]):
        m.quad(wall.pt(*a, 0.13), wall.pt(*b, 0.13), wall.pt(*c, 0.13), wall.pt(*d, 0.13), HOOD)
        m.quad(wall.pt(*c, 0.13), wall.pt(*b, 0.13), wall.pt(*b, 0), wall.pt(*c, 0), COURSE)


def course(wall, a, b, z, h, out, tint=COURSE):
    wall.box((a + b) / 2, z, b - a, out + 0.1, h, tint, out / 2 - 0.05)


def upper(m, wall, openings, piers, lights, corner):
    """Two window floors, stringcourses, pilasters and the brick cornice."""
    end = wall.length
    for floor, sill in enumerate(SILLS):
        for i, (s, width, pairs) in enumerate(openings):
            window(m, wall, s, sill, width, pairs, (floor, i) in lights)
        course(wall, 0, end, sill - 0.2, 0.2, 0.15)
        if m.detail:
            # The hoods spring from a band that stops at each window.
            stops = [0] + [v for s, w, _ in sorted(openings)
                           for v in (s - w / 2 - 0.26, s + w / 2 + 0.26)] + [end]
            for a, b in zip(stops[::2], stops[1::2]):
                if b - a > 0.12:
                    course(wall, a, b, sill + TALL - 0.42, 0.2, 0.12)
                    course(wall, a, b, sill + 0.95, 0.09, 0.05)
    course(wall, 0, end, BELT, 0.3, 0.14)
    course(wall, 0, end, 12.05, 0.18, 0.1)
    course(wall, 0, end, 12.95, 0.32, 0.15)
    if m.detail:
        course(wall, 0, end, BELT - 0.22, 0.1, 0.08)
        course(wall, 0, end, 12.78, 0.09, 0.08)
        count = int(end / 0.42)
        for i in range(count):
            wall.panel((i + 0.5) * end / count, 12.3, 0.17, 0.3, COURSE, 0.05)
    for s in piers:
        wall.box(s, BELT + 0.3, 0.62, 0.32, 9.1, BRICK, 0.02)
        wall.box(s, 13.55, 0.78, 0.46, 0.54, COURSE, 0.02, COPING)
    wall.box(corner, BELT + 0.3, 1.15, 0.32, 9.1, BRICK, 0.02)


def pier(m, x, y, width, depth, z=BELT):
    """Ground floor pier with a stone foot, stone band and corbelled head."""
    m.box(x, y, 0, width + 0.12, depth + 0.12, 0.72, STONE)
    m.box(x, y, 0.72, width, depth, z - 0.72, BRICK, top=False)
    if m.detail:
        m.box(x, y, 1.75, width + 0.12, depth + 0.12, 0.13, COURSE)
        m.box(x, y, 1.95, width + 0.06, depth + 0.06, 0.24, STONE)
        for i in range(3):
            grow = 0.08 + i * 0.07
            m.box(x, y, 3.65 + i * 0.13, width + grow, depth + grow, 0.13, COURSE)
        m.box(x, y, 4.04, width + 0.16, depth + 0.16, 0.24, STONE)


def shopfront(m, wall, a, b, lights, door=None):
    """Slate blue frame with a transom row, tall glass and panelled base."""
    width = b - a
    wall.panel((a + b) / 2, 0, width, BELT - 0.05, FRAME, 0.03)
    count = max(1, round(width / 1.25))
    step = width / count
    for i in range(count):
        s = a + (i + 0.5) * step
        tint = LIT if i in lights else PANE
        wall.panel(s, 3.3, step - 0.16, 0.86, PANE, 0.075)
        if i == door:
            wall.panel(s, 0.25, step - 0.3, 2.65, tint, 0.075)
            continue
        wall.panel(s, 0.78, step - 0.13, 2.25, tint, 0.075)
        if m.detail:
            wall.panel(s, 0.2, step - 0.2, 0.38, PANEL, 0.075)
    if m.detail:
        course(wall, a, b, 3.07, 0.14, 0.12, FRAME)
        course(wall, a, b, 0.64, 0.09, 0.12, FRAME)


def ground_floor(m, south, east):
    # The corner is cut away behind a freestanding brick pier.
    ring = [(-X, -Y), (13.3, -Y), (13.3, -8.3), (14.1, -8.3),
            (15.8, -6.45), (15.8, Y), (-X, Y)]
    paints = [BRICK, FRAME, FRAME, FRAME, FRAME, BRICK, BRICK]
    for (a, b), tint in zip(zip(ring, ring[1:] + ring[:1]), paints):
        m.quad((*a, 0), (*b, 0), (*b, BELT), (*a, BELT), tint)
    m.quad((13.3, Y, BELT), (X, Y, BELT), (X, -Y, BELT), (13.3, -Y, BELT), FRAME)
    # Paving of the recessed entrance and shopfronts, inside the building line.
    m.box(14.95, -7.65, 0, 3.3, 2.8, 0.04, "c9c4b8", bottom=False)
    m.box(16.2, 1.35, 0, 0.8, 15.2, 0.04, "c9c4b8", bottom=False)
    pier(m, X - 0.58, -Y + 0.58, 1.18, 1.18)
    for s in EAST_PIERS:
        pier(m, 16.1, s - Y, 0.6, 0.72)
    entry = m.wall((14.1, -8.3), (15.8, -6.45))
    entry.panel(entry.length / 2, 0.12, 1.15, 2.75, LIT, 0.05)
    entry.panel(entry.length / 2, 3.2, 1.9, 0.95, PANE, 0.05)
    front = m.wall((15.8, -Y), (15.8, Y))
    shopfront(m, front, 2.5, 6.1, {1})
    shopfront(m, front, 6.9, 11.85, {0, 2})
    shopfront(m, front, 12.65, 16.95, {1}, door=2)
    m.column(15.98, 9.4 - Y, 0.12, 0.11, BELT - 0.12, FRAME, 8)

    # Jackson Street: brick with slim windows, the hotel door and one shop bay.
    for i, d in enumerate((6.8, 10.9, 15.7, 21.35, 28.4, 30.8)):
        s = 32.6 - d
        arched(m, south, s, 0.55, 0.82, 3.0, 0.16, FRAME, 0.04, 4)
        south.panel(s, 0.95, 0.58, 1.85, LIT if i == 2 else PANE, 0.085)
        if m.detail:
            south.panel(s, 2.9, 0.58, 0.42, PANE, 0.085)
            course(south, s - 0.6, s + 0.6, 3.6, 0.16, 0.1, HOOD)
    south.panel(32.6 - 18.75, 0.05, 1.45, 3.35, FRAME, 0.04)
    south.panel(32.6 - 18.75, 0.15, 1.05, 2.3, PANE, 0.085)
    south.panel(32.6 - 18.75, 2.6, 1.05, 0.6, LIT, 0.085)
    shopfront(m, south, 6.3, 9.5, {1})
    for s in SOUTH_PIERS:
        south.box(s, 0, 0.62, 0.32, BELT, BRICK, 0.02)
        if m.detail:
            for i in range(3):
                south.box(s, 3.55 + i * 0.16, 0.7 + i * 0.08, 0.4 + i * 0.06, 0.16, COURSE, 0.02)
    # Blade sign over the hotel door, kept blank.
    x = X - 17.9
    m.box(x, -Y - 1.05, 4.95, 0.24, 1.75, 0.72, "24483f")
    m.box(x, -Y - 1.0, 5.67, 0.2, 1.4, 0.42, "d8cfb8")
    m.beam((x, -Y, 6.3), (x, -Y - 1.8, 6.1), 0.04, "38444a", 4)


def roof_z(x):
    return WEST_ROOF + (x + X) / (2 * X) * (EAST_ROOF - WEST_ROOF)


def rooftop(m):
    m.quad((-X, -Y, WEST_ROOF), (X, -Y, EAST_ROOF), (X, Y, EAST_ROOF), (-X, Y, WEST_ROOF), ROOF)
    # Parapets: full height on both streets and the party wall, low on the alley.
    m.box(0, -Y + 0.19, 12.3, 2 * X, 0.38, PARAPET - 12.3, BRICK, top=False)
    m.box(X - 0.19, 0.19, 12.3, 0.38, 2 * Y - 0.38, PARAPET - 12.3, BRICK, top=False)
    m.box(-0.19, Y - 0.12, 12.3, 2 * X - 0.38, 0.24, 13.6 - 12.3, BRICK, top=COPING)
    m.box(-X + 0.15, 0, 12.3, 0.3, 2 * Y - 0.8, 0.85, BRICK, top=COPING)
    m.box(0, -Y + 0.12, PARAPET, 2 * X + 0.4, 0.64, 0.15, COPING)
    m.box(X - 0.12, 0.22, PARAPET, 0.64, 2 * Y - 0.44, 0.15, COPING)
    m.box(X - 0.45, -Y + 0.45, PARAPET, 1.35, 1.35, 0.28, COURSE, top=COPING)

    # Long solar array facing Jackson Street.
    a, b, low, high = -9.75, 6.65, -5.1, -3.95
    panel = glass("263f5c")
    za, zb = roof_z(a), roof_z(b)
    m.quad((a, low, za + 0.22), (b, low, zb + 0.22), (b, high, zb + 0.82), (a, high, za + 0.82), panel)
    m.quad((b, high, zb), (a, high, za), (a, high, za + 0.82), (b, high, zb + 0.82), "7c858a")
    for x, z in ((a, za), (b, zb)):
        ends = [(x, low, z), (x, high, z), (x, high, z + 0.82), (x, low, z + 0.22)]
        m.quad(*(ends if x == b else ends[::-1]), "7c858a")
    if m.detail:
        for i in range(1, 10):
            x = a + (b - a) * i / 10
            z = roof_z(x)
            m.beam((x, low, z + 0.24), (x, high, z + 0.84), 0.025, "a9b4ba", 4)

    # Tall stair and shaft enclosure, then the pair of mechanical units.
    m.box(-4.55, 6.45, 12.5, 1.45, 4.2, 3.65, "a8a69c", top="8e8d86")
    m.box(-4.5, 3.95, 12.5, 1.1, 0.8, 1.9, UNIT)
    for x, y, w, d, top in ((0.9, -1.45, 2.2, 2.1, 14.1), (3.1, -2.0, 2.2, 1.9, 14.2),
                            (-12.7, 4.25, 2.4, 1.6, 13.6)):
        m.box(x, y, 12.5, w, d, top - 12.5, UNIT, top="a4a8a7")
        if m.detail:
            m.column(x, y, top, 0.55, 0.1, metal("6b7376"), 10)
            m.box(x, y - d / 2 - 0.02, 13.1, w - 0.4, 0.04, top - 13.3, "7f8688")
    # Raised skylights over the light wells.
    for x, w in ((-8.45, 4.4), (-0.55, 0.7), (0.75, 1.1), (2.75, 1.5), (5.25, 1.8)):
        z = roof_z(x)
        m.box(x, 2.05, z - 0.1, w, 1.45, 0.55, UNIT, top=False)
        lift = 0.75 if x < -5 else 1.0
        for y0, y1, z0, z1 in ((1.325, 2.05, z + 0.45, z + lift), (2.05, 2.775, z + lift, z + 0.45)):
            m.quad((x - w / 2, y0, z0), (x + w / 2, y0, z0), (x + w / 2, y1, z1), (x - w / 2, y1, z1), PANE)
        for e in (-w / 2, w / 2):
            t = [(x + e, 1.325, z + 0.45), (x + e, 2.775, z + 0.45), (x + e, 2.05, z + lift)]
            m.tri(*(t if e > 0 else t[::-1]), UNIT)
    m.box(-6.5, 8.35, 12.5, 1.0, 0.7, 1.65, BRICK, top=COPING)
    m.box(7.1, 8.2, 12.8, 1.7, 0.9, 0.75, UNIT)
    if m.detail:
        for x, y in ((1.2, 6.3), (4.0, 5.6), (10.8, 4.3), (10.8, -3.2), (-9.9, 5.3)):
            m.column(x, y, roof_z(x), 0.22, 0.65, UNIT, 8)


def build(m):
    south = m.wall((-X, -Y), (X, -Y))
    east = m.wall((X, -Y), (X, Y))
    m.prism([(-X, -Y), (X, -Y), (X, Y), (-X, Y)], BELT, 12.3, BRICK, cap=False)
    ground_floor(m, south, east)
    upper(m, south, SOUTH, SOUTH_PIERS, LIT_SOUTH, 32.6 - 0.55)
    upper(m, east, EAST, EAST_PIERS, LIT_EAST, 0.55)
    rooftop(m)
    # Plain alley wall. Openings are an estimate.
    alley = m.wall((-X, Y), (-X, -Y))
    for floor, z in enumerate(SILLS):
        for i in range(5):
            alley.panel(2.4 + i * 3.25, z, 0.95, 1.9, FRAME, 0.03)
            alley.panel(2.4 + i * 3.25, z + 0.1, 0.73, 1.7,
                        LIT if (floor, i) == (1, 3) else PANE, 0.075)
    if m.detail:
        m.light(15.2, -7.6, 3.6, 5, "ffbf84")
