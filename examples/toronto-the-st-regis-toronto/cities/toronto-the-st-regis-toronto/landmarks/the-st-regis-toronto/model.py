"""The St. Regis Toronto, 325 Bay Street. +Y faces Adelaide Street, -X faces Bay Street."""
from math import cos, pi, sin

from art import ashlar, edges, glass, lit, metal, pavers, warm

# Building line, extended north to the surveyed edge of the Adelaide canopy.
BASE = [(-21, -16.6), (17, -16.6), (17, -7.7), (23.7, -7.7), (23.7, 19.7), (-21, 19.7)]
PLACE = dict(name="The St. Regis Toronto", at=[-79.3803172, 43.649756], angle=16.8,
             group="attraction", view=[0, 0, 138, 16.75, 62, 101], detail=90,
             replace=[BASE],
             lot=dict(ground=[(-22, -17), (17.6, -17), (17.6, -8.6), (24.7, -8.6),
                              (24.7, 20), (-22, 20)], surface="plaza"))

STONE = ashlar("b7b0a4")
TRIM = ashlar("cdc6b9")
JOINT = ashlar("8b857b")
PLINTH = ashlar("3c3b3e")
GLASS = glass("41727a")
PANE = glass("3a626b")
TEAL = glass("6fb5aa")
FRAME = metal("47575d")
SAIL = metal("7f898f")
CROWN = metal("8d8786")
LOUVRE = metal("5c5859")
MAST = metal("a3b8b2")
ROOF = pavers("b9b5ac")
ROOM = warm("f0c078")

LOW, SHOULDER, GLASS_TOP = 22, 134, 225.9
STONE_FLOOR = (SHOULDER - LOW) / 29
FLOOR = (GLASS_TOP - SHOULDER) / 24
TIP = 281.5

# The north wall bows outward between the corner bay and the east shoulder.
BOW = [(13.4, 16), (5, 16.6), (-3.5, 16.7), (-11.4, 16.2)]
LOWER = [(-20.8, -13.8), (14.9, -13.8), (14.9, -4.5), (23.4, -4.5), (23.4, 14.5),
         *BOW, (-20.5, 16.1)]
MIDDLE = [(-20.8, -13.8), (14.9, -13.8), (14.9, -4.5), (16.4, -4.5), (17.4, 3.5),
          (17.9, 11), (13.4, 11.4), *BOW, (-20.5, 16.1)]
UPPER = [(-16, -13.8), (14.9, -13.8), (14.9, -4.5), (16.4, -4.5), (17.4, 3.5),
         (17.9, 11), (10, 11.7), (1, 12), (-9, 11.8), (-16, 11.8)]
STEP = SHOULDER + 21 * FLOOR


def chance(*key):
    """Repeatable scatter for occupied rooms, the same at both detail levels."""
    n = 2166136261
    for k in key:
        n = ((n ^ int(k) + 1) * 16777619) & 0xffffffff
        n ^= n >> 13
        n = (n * 1540483477) & 0xffffffff
        n ^= n >> 15
    return n / 2 ** 32


def curtain_floors(m, ring, low, count, seed, skip=()):
    """Teal spandrels over dark glass. A few separate rooms are occupied."""
    for k, (a, b) in enumerate(edges(ring)):
        if k in skip:
            continue
        wall = m.wall(a, b)
        bays = max(1, round(wall.length / 3.1))
        for i in range(count):
            z = low + i * FLOOR
            wall.panel(wall.length / 2, z, wall.length, 1.2, TEAL, .06)
            for j in range(bays):
                if wall.length > 3 and chance(seed, k, i, j) < .09:
                    wall.panel((j + .5) * wall.length / bays, z + 1.35,
                               wall.length / bays - .5, 2.1, ROOM, .07)
        if m.detail:
            for j in range(1, bays):
                wall.panel(j * wall.length / bays, low, .12, count * FLOOR, FRAME, .1)


def stone_face(m, a, b, low, high, bays, seed, width=2.1):
    """Stone skin with punched windows, standing just proud of the glass shaft."""
    wall = m.wall(a, b)
    s = wall.length
    wall.box(s / 2, low, s, .3, high - low, STONE, out=.02)
    rows = round((high - low) / STONE_FLOOR)
    for i in range(rows):
        z = low + i * (high - low) / rows
        if m.detail:
            wall.panel(s / 2, z, s, .13, JOINT, .2)
        for j in range(bays):
            c = (j + .5) * s / bays
            occupied = chance(seed, i, j) < .13
            wall.panel(c, z + 1.05, width, 1.95, ROOM if occupied else PANE, .2)
            if m.detail:
                wall.panel(c, z + 1.05, .1, 1.95, FRAME, .23)


def shaft(m):
    m.prism(LOWER, 5.6, SHOULDER, GLASS, ROOF)
    m.prism(MIDDLE, SHOULDER, STEP, GLASS, ROOF)
    m.prism(UPPER, STEP, GLASS_TOP, GLASS, ROOF)
    curtain_floors(m, MIDDLE, SHOULDER, 21, 3)
    curtain_floors(m, UPPER, STEP, 3, 5, skip=(8,))
    for ring, z in ((MIDDLE, STEP), (UPPER, GLASS_TOP), (LOWER, SHOULDER)):
        for a, b in edges(ring):
            w = m.wall(a, b)
            if m.detail or w.length > 5:
                w.box(w.length / 2, z, w.length, .3, 1.1, TRIM if z == SHOULDER else TEAL, out=-.12)


def lower_facades(m):
    west_top = LOW + 19 * STONE_FLOOR
    north_top = LOW + 11 * STONE_FLOOR
    # Bay Street, then the south wall with its glazed corner above the hotel rooms.
    stone_face(m, (-20.8, 8.2), (-20.8, -13.8), LOW, west_top, 5, 11)
    stone_face(m, (-20.8, -13.8), (-9.4, -13.8), LOW, west_top, 3, 12, 2.4)
    stone_face(m, (-9.4, -13.8), (14.9, -13.8), LOW + 7 * STONE_FLOOR, SHOULDER, 6, 13)
    stone_face(m, (14.9, -13.8), (14.9, -4.5), LOW, SHOULDER, 2, 14)
    stone_face(m, (23.4, -4.5), (23.4, 14.5), LOW, SHOULDER, 4, 15)
    stone_face(m, (14.9, -4.5), (23.4, -4.5), LOW, SHOULDER, 2, 16)
    # Adelaide Street steps upward toward the east shoulder.
    stone_face(m, (23.4, 14.5), (13.4, 16), LOW, SHOULDER, 2, 17, 2.4)
    for k, (a, b) in enumerate(zip(BOW, BOW[1:])):
        stone_face(m, a, b, LOW, north_top + (2 - k) * 2 * STONE_FLOOR if k < 2 else north_top, 2, 18 + k, 2.4)

    def bands(a, b, low, high, seed):
        wall = m.wall(a, b)
        s, n = wall.length, round((high - low) / STONE_FLOOR)
        bays = max(1, round(s / 3.1))
        for i in range(n):
            z = low + i * (high - low) / n
            wall.panel(s / 2, z, s, 1.2, TEAL, .06)
            for j in range(bays):
                if chance(seed, i, j) < .1:
                    wall.panel((j + .5) * s / bays, z + 1.35, s / bays - .5, 2.1, ROOM, .07)
    bands((-20.8, 8.2), (-20.8, -13.8), west_top, SHOULDER, 31)
    bands((-20.8, -13.8), (-9.4, -13.8), west_top, SHOULDER, 32)
    for k, (a, b) in enumerate(zip(BOW, BOW[1:])):
        bands(a, b, north_top + (2 - k) * 2 * STONE_FLOOR if k < 2 else north_top, SHOULDER, 33 + k)
    # The glass corner bay begins at the street.
    bands((-20.5, 16.1), (-20.8, 8.2), 6.5, SHOULDER, 36)
    bands((-11.4, 16.2), (-20.5, 16.1), 6.5, SHOULDER, 37)


def podium(m):
    m.prism(LOWER, 0, .12, pavers("8d8580"))
    # South and southeast base, with the taller blank wall behind the low neighbor.
    m.prism([(-20.8, -16.5), (17, -16.5), (17, -7.7), (23.5, -7.7), (23.5, -4.5), (14.9, -4.5),
             (14.9, -13.8), (-20.8, -13.8)], 0, LOW + 1.5, STONE, ROOF)
    m.box(1.45, -15.15, LOW + 1.5, 26.9, 2.7, 27, STONE)
    m.box(1.45, -15.15, LOW + 28.5, 27.1, 2.8, .5, TRIM)
    # Recessed ground floor behind the Adelaide arcade.
    inner = [(-19.6, -13.8), (23.3, -13.8 + 9.3), (23.3, 11.4), (-19.6, 11.4)]
    m.prism(inner, .12, 5.6, glass("4d4a45"), cap=False)
    lobby = m.wall((23.3, 11.4), (-19.6, 11.4))
    for s in (12.5, 17, 27, 31.5):
        lobby.panel(s, .3, 3.6, 4.2, warm("f2bd74"), .08)
    for x in (22.3, 17.1, 7.25, -2.65, -12.1):
        m.box(x, 15.2, 0, 2, 2, 5.7, STONE, top=False)
        if m.detail:
            m.box(x, 15.2, 0, 2.06, 2.06, .9, PLINTH, top=False)
    for y in (8.2, -.95, -7, -13):
        m.box(-20.1, y, 0, 1.7, 2, 5.7, STONE, top=False)
        if m.detail:
            m.box(-20.1, y, 0, 1.76, 2.06, .9, PLINTH, top=False)
    # Broad double-height windows between stone piers, below the glass canopies.
    runs = [((23.4, 14.5), (13.4, 16), 2), (BOW[0], BOW[1], 2), (BOW[1], BOW[2], 2),
            (BOW[2], BOW[3], 2), ((-20.8, 8.2), (-20.8, -13.8), 5), ((23.4, -4.5), (23.4, 14.5), 4)]
    for r, (a, b, n) in enumerate(runs):
        wall = m.wall(a, b)
        s = wall.length
        wall.box(s / 2, 5.6, s, .3, LOW - 5.6, STONE, out=.02)
        for j in range(n):
            c, w = (j + .5) * s / n, s / n * .62
            wall.panel(c, 6.7, w, 3.4, PANE if chance(r, j) > .35 else ROOM, .2)
            wall.panel(c, 11.8, w, 7.8, PANE, .2)
            if m.detail:
                wall.panel(c, 14.8, w, 1.3, TEAL, .23)
            if chance(41, r, j) < .4:
                wall.panel(c - w / 4, 16.4, w / 2 - .2, 2.8, ROOM, .23)
            if m.detail:
                for t in (-w / 6, w / 6):
                    wall.panel(c + t, 6.7, .1, 12.9, FRAME, .26)
        if m.detail:
            for z in (10.7, 20.6):
                wall.panel(s / 2, z, s, .3, TRIM, .22)
    # Canopies use the surveyed extents. Their signs are left blank.
    for x, y, w, d in ((5.2, 18.1, 36, 3), (-22.5, -1.9, 3, 24.6)):
        m.box(x, y, 21.3, w, d, .4, glass("89aaa6"))
        side = (x, y + d / 2, w, .25) if w > d else (x - w / 2, y, .25, d)
        m.box(side[0], side[1], 21.1, side[2], side[3], .8, FRAME)
        if m.detail:
            n = 13 if w > d else 9
            for j in range(n):
                t = (j + .5) / n - .5
                m.box(x + (t * w if w > d else 0), y + (0 if w > d else t * d), 21.72,
                      .16 if w > d else w, d if w > d else .16, .14, FRAME)
    m.box(10.2, 17.9, 5.5, 27, 2.4, .25, glass("7fa39f"))
    m.box(10.2, 19.1, 5.4, 27, .3, .9, FRAME)
    for j, x in enumerate((-1, 7.2, 15.4, 22.5)):
        m.beam((x, 17.4, 6.2), (x, 20.2, 12.2), .1 if m.detail else .16, FRAME, 4 if m.detail else 3)
        color = ("b83a3c", "e9e6dd")[j % 2]
        m.quad((x + .1, 19.2, 10), (x + .1, 20.1, 12), (x + 2, 19.8, 11.1), (x + 1.7, 19, 9.3), color)
        m.quad((x + 1.7, 19, 9.3), (x + 2, 19.8, 11.1), (x + .1, 20.1, 12), (x + .1, 19.2, 10), color)
    for x in (-2.65, 7.25, 17.1):
        m.light(x, 17.6, 4.6, 6, "ffca88")


def terraces(m):
    """Two bowed hotel terraces wrap from the stone wall across the glass corner."""
    n = 10 if m.detail else 4
    for z in (113.4, 121.2):
        front = []
        for i in range(n + 1):
            x = -13.4 + 27.6 * i / n
            front.append((x, -14.3 - 2.3 * sin(pi * (.12 + .88 * i / n)) ** .7 if i < n else -14.3))
        slab = [*front, (14.2, -13.7), (-13.4, -13.7)]
        m.prism(slab, z, z + 1.5, TRIM, ROOF, bottom=True)
        if m.detail:
            for a, b in zip(front, front[1:]):
                m.beam((*a, z + 2.3), (*b, z + 2.3), .05, FRAME, 3)


CORNER = (-20.5, 16.1)
RIDGE = [(0, 256), (.8, 251.5), (2, 247.6), (4, 243.8), (6.5, 241), (9.5, 238.8), (13, 237.2)]
EAVE = [(0, 256), (.8, 250.5), (2, 245.6), (4, 242), (6.5, 239.4), (9.5, 236), (12, 229.5)]


def crown(m):
    """An ogee quarter tent rises from the penthouse to the corner mast."""
    n = 8 if m.detail else 4

    def point(j, k):
        t = k / n * pi / 2
        mix = sin(2 * t) ** .8 if 0 < k < n else 0
        r = EAVE[j][0] * (1 - mix) + RIDGE[j][0] * mix
        z = EAVE[j][1] * (1 - mix) + RIDGE[j][1] * mix
        return (CORNER[0] + r * sin(t), CORNER[1] - r * cos(t), z)

    base = STEP
    last = len(RIDGE) - 1
    for j in range(last):
        for k in range(n):
            a, b, c, d = point(j, k), point(j + 1, k), point(j + 1, k + 1), point(j, k + 1)
            if j:
                m.quad(a, b, c, d, SAIL)
            else:
                m.tri(a, b, c, SAIL)
        # Glazed street walls follow the curved roof edge.
        for k, turn in ((0, False), (n, True)):
            a, b = point(j, k), point(j + 1, k)
            foot = [(*b[:2], base), (*a[:2], base), a, b]
            m.quad(*(foot[::-1] if turn else foot), GLASS)
            out = (0, .15, 0) if turn else (-.15, 0, 0)
            p, q = (tuple(u + v for u, v in zip(t, out)) for t in (a, b))
            m.beam(p, q, .3, SAIL, 4 if m.detail else 3)
    for k in range(n):
        a, b = point(last, k), point(last, k + 1)
        m.quad((*a[:2], base), (*b[:2], base), b, a, CROWN)
        if k % 2 == 0:
            w = m.wall(a[:2], b[:2])
            for z in (219, 224):
                w.panel(w.length / 2, z, w.length * .55, 2.2, PANE, .08)
    # The glazed corner grid, split into the narrow bays seen from both streets.
    top = lambda r: next(z + (r - s) / (t - s) * (h - z)
                         for (s, z), (t, h) in zip(EAVE, EAVE[1:]) if s <= r <= t)
    for turn in (False, True):
        def wall_point(r, z, out=.12):
            return ((CORNER[0] + r, CORNER[1] + out, z) if turn
                    else (CORNER[0] - out, CORNER[1] - r, z))
        for r in (4, 8):
            m.beam(wall_point(r, LOW if r == 8 else 6), wall_point(r, top(r)), .17, FRAME, 4 if m.detail else 3)
        for i in range(7):
            z = base + i * FLOOR
            reach = 8 if z < 236 else 4
            if z + .9 < top(reach):
                f = [wall_point(0, z, .07), wall_point(reach, z, .07),
                     wall_point(reach, z + .9, .07), wall_point(0, z + .9, .07)]
                m.quad(*(f[::-1] if turn else f)[::-1], TEAL)


def mast(m):
    x, y = CORNER
    x, y = x - .15, y + .15
    n = 12 if m.detail else 6
    m.column(x, y, 0, .62, 256, MAST, n)
    m.column(x, y, 254.6, 1.0, 1.5, MAST, n, 2.1, cap=False)
    m.column(x, y, 256.1, 2.1, 1.3, MAST, 8)
    m.column(x, y, 257.4, .95, 21.8, MAST, n, .72)
    m.column(x, y, 279.2, .95, .4, FRAME, 8)
    m.column(x, y, 279.6, .16, TIP - 279.6, MAST, 5)
    m.light(x, y, 280.4, 4, "ff5745", True)
    # Maintenance steps run down the sail ridge.
    path = [(x + r * .7071, y - r * .7071, z + .45) for r, z in RIDGE[2:]]
    for a, b in zip(path, path[1:]):
        m.beam(a, b, .42, FRAME, 4 if m.detail else 3)


def penthouse(m):
    """The screened plant room is a pair of blocks around the crane well."""
    z, top = GLASS_TOP, 236.5
    m.prism([(-13.5, -9.4), (-6.4, -9.4), (-6.4, 9.1), (-13.5, 9.1)], z, top, CROWN, metal("d3d2cd"))
    m.prism([(1.3, -9.4), (13.4, -9.4), (13.4, 4.8), (9.6, 4.8), (9.6, 9.1), (1.3, 9.1)],
            z, top, CROWN, metal("d3d2cd"))
    m.box(-2.55, 0, z, 7.7, 17.9, 5.5, CROWN, top=ROOF)
    m.box(-2.55, -9.2, z, 7.7, .4, top - z, CROWN)
    m.box(-2.55, 8.9, z, 7.7, .4, top - z, CROWN)
    m.box(11.5, 6.9, z, 3.6, 4, 3, glass("6d8a92"))
    south = m.wall((-13.5, -9.4), (13.4, -9.4))
    west = m.wall((-13.5, 9.1), (-13.5, -9.4))
    east = m.wall((13.4, -9.4), (13.4, 4.8))
    for wall, spots in ((south, ((15.5, 6), (22.5, 7))), (west, ((14, 6),)), (east, ((6, 6),))):
        wall.panel(wall.length / 2, z + 4.6, wall.length, .25, LOUVRE, .06)
        for s, w in spots:
            wall.panel(s, z + .9, w, 3.2, LOUVRE, .06)
    # Blank panel in the position of the rooftop sign.
    south.box(17.5, z + 6, 15, .16, 2.8, metal("989291"), out=.08)
    # Parked facade crane in the open well.
    m.box(-2.55, 1.5, z + 5.5, 3, 4, 3.6, FRAME)
    m.beam((-2.55, 3, top), (-2.55, -8, top + .5), .45, metal("b9b9b2"), 4)


def build(m):
    podium(m)
    shaft(m)
    lower_facades(m)
    terraces(m)
    crown(m)
    mast(m)
    penthouse(m)
