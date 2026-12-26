"""Philadelphia Marriott Downtown. Market Street is on the negative Y side.

Wall lines, setbacks and roof heights come from USGS lidar. The two wings
mirror each other, so most parts are written once for the 12th Street side.
Window bays, glazing and materials are drawn by eye.
"""

from math import cos, pi, sin
from zlib import crc32

from art import glass, leaf, metal, pavers, rectangle, warm

PLACE = dict(
    name="Philadelphia Marriott Downtown",
    at=[-75.16061821, 39.95245279],
    angle=-9.25,
    view=[0, 4, 30, 17.85, 60, 150],
    replace=[[
        [-55.2, -33.6], [55.2, -33.6], [55.2, -24], [56.7, -24], [56.7, 31.6],
        [53, 31.6], [53, 37], [38.2, 37], [38.2, 39.1], [7.7, 39.1], [7.7, 54],
        [-8.1, 54], [-8.1, 39.1], [-39.2, 39.1],
        [-39.2, 36.9], [-53.2, 36.9], [-53.2, 31.6], [-56.7, 31.6],
        [-56.7, -24], [-55.2, -24],
    ]],
    lot=dict(
        ground=[
            [-57.7, -34.6], [57.7, -34.6], [57.7, 38], [55, 57.5],
            [-55, 57.5], [-57.7, 38],
        ],
        surface="plaza",
    ),
)

ROSE = "ae9282"
BELT = "c6b09f"
BASE = "d2c3ae"
PLINTH = "85705f"
PANEL = "c9c6c3"
PALE = "d5d5d8"
ROOF = "66625f"
GRAVEL = "7b706a"
FRAME = metal("4f7f78")
PANE = glass("4a7f7a")
DARK = glass("2c4a4c")
ROOM = warm("94b3a2")
TAN = "c8b5a9"
BRONZE = metal("4a4340")
STEEL = metal("a9adb0")

FLOOR = 2.72
FIRST = 13.25
PITCH = 4.25


def occupied(*key):
    return crc32(repr(key).encode()) % 100 < 23


def span(m, side, a, b):
    """A wall seen from outside, mirrored to the 13th Street wing."""
    if side < 0:
        a, b = (-b[0], b[1]), (-a[0], a[1])
    return m.wall(a, b)


def rooms(m, wall, low, high, margin=1.6, skip=()):
    """One window per bay. The same rooms are lit at both levels of detail."""
    count = max(1, round((wall.length - 2 * margin) / PITCH))
    step = (wall.length - 2 * margin) / count
    floors = [i for i in range(20)
              if FIRST + i * FLOOR >= low + 0.3 and FIRST + i * FLOOR + 1.7 <= high - 2]
    for bay in range(count):
        s = margin + step * (bay + 0.5)
        if any(a < s < b for a, b in skip):
            continue
        x, y = wall.xy(s)
        dark = []
        for floor in floors:
            z = FIRST + floor * FLOOR
            on = occupied(round(x), round(y), floor)
            if m.detail:
                wall.panel(s, z - 0.14, 1.94, 1.94, TAN, 0.04)
                wall.panel(s, z, 0.09, 1.68, FRAME, 0.12)
            if m.detail or on:
                wall.panel(s, z, 1.6, 1.68, ROOM if on else PANE, 0.09)
            else:
                dark.append(floor)
        # From afar two dark rooms share a slimmer pane of the same area.
        while dark:
            floor = dark.pop(0)
            z = FIRST + floor * FLOOR
            if dark and dark[0] == floor + 1:
                dark.pop(0)
                wall.panel(s, z, 1.22, 1.68 + FLOOR, PANE, 0.09)
            else:
                wall.panel(s, z, 1.6, 1.68, PANE, 0.09)


def glazed(m, wall, s, z, width, height, columns=2, rows=1, seed=0, light=True, out=0.1):
    """A framed glass panel, with a few lit rooms and thin mullions."""
    wall.panel(s, z, width, height, PANE, out)
    for i in range(rows):
        for j in range(columns):
            if light and occupied(seed, round(s), round(z), i, j):
                w, h = width / columns, height / rows
                wall.panel(s - width / 2 + w * (j + 0.5), z + h * i + 0.25,
                           w - 0.2, h - 0.5, ROOM, out + 0.04)
    if m.detail:
        for j in range(columns + 1):
            wall.panel(s - width / 2 + width * j / columns, z, 0.13, height, FRAME, out + 0.08)
        for i in range(rows + 1):
            wall.panel(s, z + height * i / rows - 0.07, width, 0.14, FRAME, out + 0.08)


def corner(m, side, x, y, dx, dy, z, height, seed):
    """A green glass bay wrapped around a corner. dx, dy point outward."""
    size, out = 3.5, 0.4
    cx, cy = x - dx * (size - out) / 2, y - dy * (size - out) / 2
    rows = max(1, round(height / FLOOR))
    half = size / 2
    corners = rectangle(side * cx, cy, size, size)
    m.cap(corners, z + height, FRAME)
    m.cap(corners[::-1], z, FRAME)
    for k, wall in enumerate(m.walls(corners)):
        nx, ny = ((0, -1), (1, 0), (0, 1), (-1, 0))[k]
        if nx * side * dx < 0 or ny * dy < 0:
            continue
        wall.panel(half, z, size, height, PANE, 0)
        for i in range(rows):
            if occupied(seed, side, k, i):
                wall.panel(half, z + height * i / rows + 0.4, size - 0.4,
                           height / rows - 0.6, ROOM, 0.05)
        if m.detail:
            for i in range(rows + 1):
                wall.panel(half, z + height * i / rows - 0.09, size, 0.18, FRAME, 0.09)
            for s in (0.07, half, size - 0.07):
                wall.panel(s, z, 0.13, height, FRAME, 0.1)


def belt(m, ring, z, height=0.4, out=0.12):
    """A thin projecting course around a mass."""
    for wall in m.walls(ring):
        a, b = wall.pt(0, z, out), wall.pt(wall.length, z, out)
        c, d = wall.pt(wall.length, z + height, out), wall.pt(0, z + height, out)
        m.quad(a, b, c, d, BELT)


def parapet(m, ring, z, height=0.55, thick=0.45, tint=BELT):
    """A low rim. The inner line is drawn as a return face."""
    for wall in m.walls(ring):
        n = wall.length
        m.quad(wall.pt(0, z), wall.pt(n, z), wall.pt(n, z + height), wall.pt(0, z + height), tint)
        m.quad(wall.pt(0, z + height), wall.pt(n, z + height),
               wall.pt(n, z + height, -thick), wall.pt(0, z + height, -thick), tint)
        if m.detail:
            m.quad(wall.pt(n, z, -thick), wall.pt(0, z, -thick),
                   wall.pt(0, z + height, -thick), wall.pt(n, z + height, -thick), tint)


MAIN = [
    (-46.5, -33.5), (-28.5, -33.5), (-28.5, -28.5), (28.5, -28.5), (28.5, -33.5),
    (46.5, -33.5), (46.5, -23), (53.5, -23), (53.5, -19.5), (56.5, -19.5),
    (56.5, 15), (37.5, 15), (37.5, -14), (34, -14), (34, -9.8), (-34, -9.8),
    (-34, -14), (-37.5, -14), (-37.5, 15), (-56.5, 15), (-56.5, -19.5),
    (-53.5, -19.5), (-53.5, -23), (-46.5, -23),
]


def tower(m):
    m.prism(MAIN, 0, 11.6, BASE, cap=False)
    m.prism(MAIN, 11.6, 67.1, ROSE, cap=ROOF)
    parapet(m, MAIN, 67.1)
    if m.detail:
        for z in (11.5, 24.1, 51.3, 64.9):
            belt(m, MAIN, z)

    # Market Street and the courtyard side of the crossbar.
    rooms(m, m.wall((-28.5, -28.5), (28.5, -28.5)), 24.6, 67.4, 0.8)
    rooms(m, m.wall((34, -9.8), (-34, -9.8)), 32, 67.4, 1)
    for x in (-13.5, -8, -2.7, 2.7, 8, 13.5):
        for y in (-28.7, -9.55):
            m.box(x, y, 28, 0.55, 0.5, 39.5, BELT, bottom=False)

    for k in (-1, 1):
        rooms(m, span(m, k, (28.5, -33.5), (46.5, -33.5)), 11.6, 67.4, 1.2,
              skip=((13.6, 19),) if k > 0 else ((-1, 4.4),))
        rooms(m, span(m, k, (56.5, -19.5), (56.5, 15)), 11.6, 67.4, 1)
        rooms(m, span(m, k, (37.5, 15), (37.5, -14)), 28, 67.4, 1)
        corner(m, k, 46.5, -33.5, 1, -1, 55.6, 8.4, "high")
        corner(m, k, 53.5, -23, 1, -1, 54.2, 11.2, "slot")

        # The lower Market Street corner.
        m.box(k * 50.75, -28.25, 0, 8.5, 10.5, 11.6, BASE, top=False, bottom=False)
        m.box(k * 50.75, -28.25, 11.6, 8.5, 10.5, 41.3, ROSE, top=ROOF, bottom=False)
        ring = rectangle(k * 50.75, -28.25, 8.5, 10.5)
        parapet(m, ring, 52.9)
        if m.detail:
            for z in (11.5, 24.1, 50.6):
                belt(m, ring, z)
        rooms(m, span(m, k, (46.5, -33.5), (55, -33.5)), 11.6, 53.2, 0,
              skip=((4.2, 9),) if k > 0 else ((-1, 4.2),))
        rooms(m, span(m, k, (55, -33.5), (55, -23)), 11.6, 53.2, 1,
              skip=((-1, 4),) if k > 0 else ((6.6, 11),))
        corner(m, k, 55, -33.5, 1, -1, 18.4, 11.2, "low")
        corner(m, k, 55, -33.5, 1, -1, 35, 11.2, "mid")

        # A short glass bay fills the notch in the side elevation.
        m.box(k * 55, -21.75, 0, 3, 4.5, 24.7, PANE, top=ROOF, bottom=False)
        glazed(m, span(m, k, (56.5, -24), (56.5, -19.5)), 2.25, 0.5, 4.4, 23.8, 2, 7, "notch")

        # Three setbacks step down toward Filbert Street.
        for low, high, front, back, top in (
            (15, 23.5, 23.5, 17.5, 53.2), (23.5, 31.5, 31.5, 25.7, 40.0),
        ):
            m.box(k * 47, (low + high) / 2, 0, 19, high - low, 11.6, BASE, top=False, bottom=False)
            m.box(k * 47, (low + high) / 2, 11.6, 19, high - low, top - 11.9, ROSE,
                  top=ROOF, bottom=False)
            parapet(m, rectangle(k * 47, (low + high) / 2, 19, high - low), top - 0.3)
            if m.detail:
                belt(m, rectangle(k * 47, (low + high) / 2, 19, high - low), top - 2.7)
            rooms(m, span(m, k, (56.5, low), (56.5, high)), 11.6, top, 0,
                  skip=((4.5, 9),) if k > 0 else ((-1, 4),))
            rooms(m, span(m, k, (37.5, high), (37.5, low)), 24.5, top, 0,
                  skip=((-1, 4),) if k > 0 else ((4.5, 9),))
        for y, z, h in ((31.5, 25.2, 10.8), (23.5, 41.4, 8.4), (15, 54.6, 8.6)):
            corner(m, k, 56.5, y, 1, 1, z, h, ("outer", y))
            corner(m, k, 37.5, y, -1, 1, z, h, ("inner", y))
            wall = span(m, k, (56.5, y), (37.5, y))
            for s in (1.8, 17.2):
                wall.panel(s, z + h + 0.9, 1.5, 1.4, PANE, 0.09)
        towerlets(m, k)

        # Elevator and plant rooms along the inside of each wing.
        m.box(k * 42.2, -7, 67.1, 9.4, 34, 6.1, ROSE, top=ROOF, bottom=False)
        parapet(m, rectangle(k * 42.2, -7, 9.4, 34), 73.2, 0.4)
        m.box(k * 42.2, -18, 73.2, 3.6, 4.2, 2.6, STEEL, bottom=False)
        m.column(k * 41.4, 4.5, 73.2, 1.1, 2.1, STEEL, 10)
        m.beam((k * 43.9, 1.5, 73.2), (k * 43.9, 1.5, 77.2), 0.11, STEEL, 4)
        if m.detail:
            for y in (-10, -5, 0):
                m.box(k * 42.4, y, 73.2, 2.6, 2, 0.9, PALE, bottom=False)
        for y in (-13, -2, 7):
            m.box(k * 51.5, y, 67.1, 3.2, 5.2, 2.1, PALE, bottom=False)


def towerlets(m, k):
    """Square shafts with pale glazed lanterns at each setback."""
    for front, back, base, top in ((34.2, 25.7, 0, 43.7), (25.7, 17.5, 40, 56.8),
                                   (17.5, 10, 53.2, 71)):
        y, depth = (front + back) / 2, front - back
        if front < 30:
            back, depth = front - 4.2, 4.2
            y = front - 2.1
            if base < 53:
                m.box(k * 43.5, front - 6.1, base, 4, 4, top - base - 0.4, ROSE,
                      top=ROOF, bottom=False)
        else:
            y, depth = 32.1, 4.2
            m.box(k * 43.5, 28, 39.7, 4, 4, 3.6, ROSE, top=ROOF, bottom=False)
        m.box(k * 45.5, y, base, 8, depth, top - 3.4 - base, ROSE, top=ROOF, bottom=False)
        m.box(k * 45.5, y, top - 3.4, 7.6, depth - 0.4, 3.1, warm("dcdccb"),
              top=False, bottom=False)
        m.box(k * 45.5, y, top - 0.3, 7.9, depth, 0.3, STEEL)
        ring = rectangle(k * 45.5, y, 7.6, depth - 0.4)
        if m.detail:
            for wall in m.walls(ring):
                n = 5 if wall.length > 5 else 3
                for i in range(n + 1):
                    wall.panel(wall.length * i / n, top - 3.4, 0.16, 3.1, STEEL, 0.05)
                wall.panel(wall.length / 2, top - 1.9, wall.length, 0.14, STEEL, 0.06)
            shaft = rectangle(k * 45.5, y, 8, depth)
            belt(m, shaft, top - 6.4)
            belt(m, shaft, top - 3.8)


def crown(m):
    """The open cooling tower enclosure over the crossbar. Its sign is blank."""
    m.box(0, -26, 67.1, 27, 4.9, 2.4, ROSE, top=ROOF, bottom=False)
    for y in (-23.3, -10):
        m.box(0, y, 67.1, 27, 0.5, 7.5, BELT, bottom=False)
    for x in (-13.25, 13.25):
        m.box(x, -16.65, 67.1, 0.5, 12.8, 7.5, BELT, bottom=False)
    for wall in (m.wall((13.5, -9.75), (-13.5, -9.75)), m.wall((-13.5, -23.55), (13.5, -23.55))):
        wall.panel(13.5, 68.4, 18, 5.6, "8f6257", 0.08)
        for s in (2.2, 24.8):
            wall.panel(s, 68, 3.9, 6.2, PANE, 0.08)
            if m.detail:
                for t in (-1.95, 0, 1.95):
                    wall.panel(s + t, 68, 0.14, 6.2, FRAME, 0.13)
                for z in (68, 70, 72, 74):
                    wall.panel(s, z, 3.9, 0.14, FRAME, 0.13)
    for x in (-9, -1.6, 3.6):
        m.box(x, -16.7, 67.1, 4.7, 7.8, 5.2, PALE, bottom=False)
        m.column(x, -16.7, 72.3, 2, 0.9, STEEL, 14, cap="3f4448")
        if m.detail:
            for a in range(4):
                t = pi * a / 4
                m.box(x, -16.7, 73.22, 3.7, 0.28, 0.06, STEEL, t, bottom=False)
    for a, b in (((7, -23), (13, -10.3)), ((13, -23), (7, -10.3)), ((6.8, -23), (6.8, -10.3))):
        m.beam((*a, 74), (*b, 74), 0.17, PALE, 4)
    m.beam((12.6, -11, 74.6), (12.6, -11, 77.4), 0.1, STEEL, 4)


def podium(m):
    """Ballrooms fill the court between the wings and look out to Filbert Street."""
    m.box(0, 12.35, 20, 76, 44.3, 4.1, PALE, top=GRAVEL, bottom=False)
    m.box(0, 19.3, 24.1, 59.5, 30.4, 5.3, PALE, top=GRAVEL, bottom=False)
    m.box(0, 19.2, 29.4, 27, 30.2, 2.3, PALE, top=GRAVEL, bottom=False)
    m.box(0, -0.3, 24.1, 59.5, 8.6, 3, PALE, top=ROOF, bottom=False)
    if m.detail:
        for x in (-20.5, 20.5):
            m.box(x, 0, 27.1, 1.4, 6, 0.8, STEEL, bottom=False)
        for y in (9, 29):
            m.column(0, y, 31.7, 0.8, 0.9, STEEL, 10)

    # Upper floors overhang the recessed entrance level.
    m.box(-0.5, 36.75, 5.8, 77, 4.5, 14.8, PANEL, top=ROOF)
    m.box(-0.5, 35.6, 0, 77, 2.6, 5.8, PLINTH, top=False, bottom=False)
    for k in (-1, 1):
        m.box(k * 45.5, 34.1, 10.2, 15, 5.4, 10.4, PANEL, top=ROOF)
        m.box(k * 45.5, 33.4, 0, 14, 4, 10.2, BASE, top=False, bottom=False)
        m.box(k * 45.5, 35.44, 0, 14, 0.1, 3.4, PLINTH, bottom=False)
    front = m.wall((38, 39), (-39, 39))
    for i in range(16):
        s = 38 + (i - 7.5) * 4.62
        if i not in (7, 8):
            glazed(m, front, s, 15.6, 4.05, 3.9, 2, 2, "top", i % 5 == 2)
        if 5 <= i <= 10:
            glazed(m, front, s, 10.8, 3.6, 4, 2, 2, "middle", i % 2 == 0)
        if i in (7, 8):
            glazed(m, front, s, 15.6, 4.3, 2.2, 2, 1, "round", False)
            glazed(m, front, s, 7.5, 3, 2.5, 2, 1, "door", True)
        if m.detail:
            front.box(s - 2.31, 5.8, 0.38, 0.22, 14.5, PALE, out=0.12)
    if m.detail:
        front.panel(38.5, 10.2, 77, 0.2, "a9a5a1", 0.05)
        front.panel(38.5, 14.95, 77, 0.2, "a9a5a1", 0.05)
        front.panel(38.5, 20.2, 77, 0.4, PALE, 0.06)
    eye(m, -0.5, 39.35, 20.5, 3.4)
    louver = m.wall((13.5, 34.3), (-13.5, 34.3))
    ends = m.wall((29.75, 34.5), (-29.75, 34.5))
    for s in (22.75, 36.75):
        ends.panel(s, 25.3, 7.2, 3.6, "716f70", 0.08)
        if m.detail:
            for i in range(7):
                ends.panel(s, 25.5 + i * 0.5, 7.1, 0.12, PALE, 0.12)

    # Ground level doors and warm sconces beneath the overhang.
    ground = m.wall((38, 36.9), (-39, 36.9))
    for s in (30, 34, 38, 42, 46):
        ground.panel(s, 0.15, 3.3, 3.7, warm("a49178") if s in (34, 42) else DARK, 0.08)
    for i in range(9):
        s = 4 + i * 8.6
        ground.box(s, 0, 1.3, 1.6, 5.8, BASE, out=0.8)
        if m.detail:
            ground.panel(s, 2.2, 0.3, 1.1, warm("e8c48f"), 1.65)
    for s in (31, 46):
        m.light(38 - s, 40.5, 3.3, 5, "ffc890")


def eye(m, x, y, z, r):
    """The round window that breaks the Filbert Street parapet."""
    n = 28 if m.detail else 16
    rim = [(x - r * cos(2 * pi * i / n), z + r * sin(2 * pi * i / n)) for i in range(n)]
    for i, (a, c) in enumerate(rim):
        b, d = rim[(i + 1) % n]
        if c > 20 or d > 20:
            m.quad((a, y, c), (b, y, d), (b, 34.4, d), (a, 34.4, c), PALE)
            m.quad((b, y, d), (a, y, c), (a, 34.4, c), (b, 34.4, d), PALE)
        m.tri((x, y, z), (b, y, d), (a, y, c), FRAME)
        s = 0.92
        m.tri((x, y + 0.06, z), (x + (b - x) * s, y + 0.06, z + (d - z) * s),
              (x + (a - x) * s, y + 0.06, z + (c - z) * s), PANE)
    wall = m.wall((x + r, y), (x - r, y))
    for t in (-1.1, 1.1):
        wall.panel(r + t, z - 2.9, 0.16, 5.8, FRAME, 0.12)
    wall.panel(r, z - 0.08, 6.1, 0.16, FRAME, 0.13)


def market(m):
    """The street wall on Market Street, with a stepped glass entrance."""
    m.box(0, -31, 0, 41, 5, 8.6, BASE, top=ROOF, bottom=False)
    for k in (-1, 1):
        m.box(k * 24.25, -31, 0, 8.5, 5, 24.4, BASE, top=ROOF, bottom=False)
        wall = span(m, k, (20, -33.5), (28.5, -33.5))
        glazed(m, wall, 4.25, 10.4, 7.6, 13, 4, 4, "bay")
        side = span(m, k, (20, -28.5), (20, -33.5))
        glazed(m, side, 2.5, 10.4, 4.3, 13, 2, 4, "bay side")
    for half, low, high in ((13.6, 8.6, 15.9), (9.6, 15.9, 19.5), (4.7, 19.5, 21.8)):
        m.box(0, -31, low, 2 * half, 5, high - low, PANE, top=STEEL, bottom=False)
        glazed(m, m.wall((-half, -33.5), (half, -33.5)), half, low, 2 * half,
               high - low, round(half / 1.35), round((high - low) / 2.4), "atrium")

    street = m.wall((-55, -33.5), (55, -33.5))
    storefront(m, street, 13, 0)
    for k in (-1, 1):
        storefront(m, span(m, k, (56.5, -19.5), (56.5, 31.5)), 6, 1)
        storefront(m, span(m, k, (55, -33.5), (55, -24)), 1, 2)
        for x in (16.7, 25.2, 33.7, 42.2):
            awning(m, k * x, 6.4, 2.6, 3.7, 4.7, "2f3136")
    awning(m, 0, 8, 5, 4.1, 4.9, "3c5650")
    for x in (-3.7, 3.7):
        m.column(x, -38.1, 0, 0.13, 4.1, BRONZE, 6)


def storefront(m, wall, count, seed):
    """Shop windows between stone piers, with small panes above."""
    step = wall.length / count
    for i in range(count):
        s = step * (i + 0.5)
        lit = occupied("shop", seed, i) or i % 4 == 1
        wall.panel(s, 0.5, step - 2.2, 3.3, warm("a99a80") if lit else DARK, 0.07)
        for t in (-0.25, 0.25):
            if not m.detail and not occupied("mezzanine", seed, i, t):
                continue
            if seed or abs(s - 55) > 20.5:
                on = occupied("mezzanine", seed, i, t)
                wall.panel(s + t * step, 6.8, 1.6, 2.4, ROOM if on else PANE, 0.07)
        if m.detail:
            wall.panel(s, 0, step - 2, 0.5, PLINTH, 0.08)
            for t in (-1, 0, 1):
                wall.panel(s + t * (step - 2.2) / 3.2, 0.5, 0.12, 3.3, FRAME, 0.11)
    if m.detail:
        wall.panel(wall.length / 2, 5.3, wall.length, 0.35, "bba991", 0.1)


def awning(m, x, width, depth, low, high, tint):
    a, b = x - width / 2, x + width / 2
    y, back = -33.62 - depth, -33.62
    m.quad((a, y, low), (b, y, low), (b, back, high), (a, back, high), tint)
    m.quad((a, back, high), (b, back, high), (b, y, low), (a, y, low), tint)
    m.quad((a, y, low - 0.3), (b, y, low - 0.3), (b, y, low), (a, y, low), tint)


def canopy(m):
    """The Filbert Street carriage entrance, with a vault along its center."""
    m.box(-0.2, 46.5, 4.45, 15.6, 15, 0.8, BRONZE, top="34343a")
    m.box(-0.2, 46.2, 5.25, 10.4, 13.6, 0.75, BRONZE, top="34343a", bottom=False)
    m.box(-0.2, 46.5, 4.38, 13.5, 13, 0.06, warm("e1bd8d"), top=False)
    n = 10 if m.detail else 6
    arc = [(-0.2 + 2.3 * cos(pi * i / n), 6 + 2.2 * sin(pi * i / n)) for i in range(n + 1)]
    for (a, c), (b, d) in zip(arc, arc[1:]):
        m.quad((a, 53.9, c), (a, 39, c), (b, 39, d), (b, 53.9, d), STEEL)
        m.tri((-0.2, 53.7, 6), (b, 53.7, d), (a, 53.7, c), glass("51635f"))
        if m.detail:
            m.beam((a, 53.9, c), (b, 53.9, d), 0.13, STEEL, 4)
    for x in (-5.4, 5):
        for y in (43.2, 51.2):
            m.box(x, y, 0, 1.2, 1.2, 4.45, "37322f", top=False, bottom=False)
    for x in (-3.4, 3):
        m.light(x, 47, 4, 6, "ffc98d")


def court(m):
    """Forecourt paving, clipped beds and three plain flags."""
    m.box(-0.2, 48.2, 0.02, 60, 17.2, 0.05, pavers("8f7466"), bottom=False)
    for x, w in ((-21, 13), (-38, 13), (21, 13), (38, 13)):
        m.box(x, 55.2, 0.02, w, 3, 0.38, "a08876", bottom=False)
        m.box(x, 55.2, 0.4, w - 0.6, 2.4, 0.05, "5b4c3b", bottom=False)
        if m.detail:
            for i in range(6):
                m.dome(x + (i - 2.5) * 1.95, 55.2 + 0.3 * (-1) ** i, 0.42, 0.85,
                       0.95 + 0.15 * (i % 3), leaf("627f41"), 8, 3)
        else:
            m.box(x, 55.2, 0.42, w - 1.4, 1.5, 0.95, leaf("627f41"), bottom=False)
    for i, tint in enumerate(("8e4147", "35507a", "dcd9d0")):
        x = 14 + i * 4
        m.column(x, 47.5, 0, 0.09, 10.5, STEEL, 6)
        m.quad((x, 47.5, 8.6), (x + 1.9, 47.7, 8.4), (x + 1.9, 47.7, 9.8), (x, 47.5, 10.1), tint)
        m.quad((x + 1.9, 47.7, 8.4), (x, 47.5, 8.6), (x, 47.5, 10.1), (x + 1.9, 47.7, 9.8), tint)
    for x, y, h in ((-45, 49, 7), (-36, 47, 6), (34, 48.5, 6.5), (45, 48, 7)):
        m.tree(x, y, 0, h, "oak")


def build(m):
    tower(m)
    crown(m)
    podium(m)
    market(m)
    canopy(m)
    court(m)
