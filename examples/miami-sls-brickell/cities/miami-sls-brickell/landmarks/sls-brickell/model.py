"""DUA Miami, opened in 2016 as SLS Brickell. 1300 South Miami Avenue.

A tapering slab of balconies beside its own garage podium and pool deck. Every
fifth level throws out a row of wedge balconies. X runs along Southeast 13th
Street, Y towards north. Heights are metres above the surrounding street.
"""
from zlib import crc32

from art import glass, leaf, lit, metal, pavers, turf, warm, water

# Slab levels from the survey.
LOW = [5.1, 8.3, 11.2, 14.1, 17.1, 20.0, 22.9, 25.9, 28.9]
HIGH = [35.1, 39.8] + [round(42.8 + 2.945 * i, 2) for i in range(39)] + [158.6, 162.1, 165.6, 170.3]
DECK, ROOF = 35.1, 170.3

PLACE = dict(
    name="DUA Miami (formerly SLS Brickell)",
    at=[-80.1937992, 25.7610766],
    angle=2.0,
    view=[4, 2, 82, 17.5, 60, -138],
    anchor=[12, 8, 184],
    detail=84,
    replace=[
        [(-32, -40.4), (6.8, -40.4), (6.8, -21.8), (18.73, -21.8), (35.77, 38.4), (3.4, 38.4), (3.4, 41.6), (-32, 41.6)]
    ],
    lot=dict(
        ground=[(-32.7, -41.5), (8, -41.5), (8, -23.2), (20, -23.2), (37.6, 39.8), (37.6, 42.6), (-32.7, 42.6)],
        surface="plaza",
    ),
)

WHITE = "f3f2ee"
SOFT = "dedcd6"
FRAME = "59646a"
PANE = glass("3f6470")
PANE_LIGHT = glass("6f959c")
RAIL = glass("bcd3d9")
LIT = (warm("8b8a78"), warm("7f8880"))
LED = lit("3f55ff")
WOOD = pavers("a58d78")
STONE = pavers("cfc9bf")
PODIUM = "e4e0d8"
JOINT = "cfcac0"
LOUVRE = "8d9192"
POOL = water("4fc3dc")
UNIT = metal("a9b0b2")


def outline(d, wing=False):
    """Tower plan moved in by d. The east side leans 15.8 degrees off north."""
    e = lambda y: 24.9 + 0.283 * y - 1.04 * d
    s, n, w = -21.8 + d, 38.4 - d, -0.6 + d
    # Below the deck, the podium covers the west side and part of both ends.
    west_s, west_n = (6.8, 3.4) if wing else (w, w)
    ring = [(west_s, s), (e(s), s), (e(n), n), (west_n, n)]
    return ring


# Side: name, bays, tooth count, high end of the wedge.
SIDES = [("S", 4, 0), ("E", 13, 0), ("N", 7, 1), ("W", 12, 0)]
SLAB = 0.3
REACH = 1.15


def has_wedge(side, i, floor):
    if side in "NW":
        # Level rows. Alternate rows on the pool side shift by half a bay.
        return floor % 5 == 2 and 0 < i
    return (floor + 3 * i) % 5 == 0 and (side == "S" or i < 12)


def wedge(m, wall, a, b, flip, z):
    """One pointed balcony. a is the square end and b the tapered end."""
    if flip:
        a, b = b, a
    tip = a + (0.45 if b > a else -0.45)
    p, q, r = wall.pt(a, z), wall.pt(tip, z, REACH), wall.pt(b, z)
    drop = lambda v, h: (v[0], v[1], v[2] + h)
    m.tri(p, q, r, SOFT)
    m.quad(drop(q, -SLAB), drop(r, -SLAB), r, q, WHITE)
    if m.detail:
        m.quad(drop(p, -SLAB), drop(q, -SLAB), q, p, WHITE)
        m.tri(drop(p, -SLAB), drop(r, -SLAB), drop(q, -SLAB), SOFT)
        m.quad(q, r, drop(r, 1.05), drop(q, 1.05), RAIL)
        m.quad(p, q, drop(q, 1.05), drop(p, 1.05), RAIL)
    # A small blue lamp at each point is the tower's evening signature.
    c = wall.pt(tip, z, REACH + 0.05)
    s = 0.3 if m.detail else 0.42
    u, v = wall.cs * s, wall.sn * s
    m.quad((c[0] - u, c[1] - v, z - s), (c[0] + u, c[1] + v, z - s), (c[0] + u, c[1] + v, z + s * 0.4), (c[0] - u, c[1] - v, z + s * 0.4), LED)


def floor(m, number, z, top, wing=False):
    outer, inner = outline(0, wing), outline(1.7, wing)
    walls, cores = m.walls(outer), m.walls(inner)
    for k, (side, bays, flip) in enumerate(SIDES):
        if wing and side == "W":
            continue
        wall, core = walls[k], cores[k]
        L = wall.length
        a, b = outer[k], outer[(k + 1) % 4]
        c, d = inner[k], inner[(k + 1) % 4]
        m.quad((*a, z - SLAB), (*b, z - SLAB), (*b, z), (*a, z), WHITE)
        if z == ROOF:
            continue
        m.quad((*a, z), (*b, z), (*d, z), (*c, z), SOFT)
        if wing and side in "SN":
            bays = 3 if side == "S" else 6
        step = L / bays
        spans, at = [], 0
        for i in range(bays):
            if not has_wedge(side, i, number) or (wing and i % 2):
                continue
            s = i * step
            if side == "W" and number % 10 == 7:
                s -= step * 0.45
            wedge(m, wall, s, s + step * 0.92, flip, z)
            if s > at:
                spans.append((at, s))
            at = s + step * 0.92
        spans.append((at, L))
        if m.detail:
            for s, e in spans:
                if e - s > 0.1:
                    wall.panel((s + e) / 2, z, e - s, 1.05, RAIL, 0)
        # Rooms. The same few are occupied at both levels of detail.
        h = top - z - SLAB
        pitch = core.length / bays
        for i in range(bays):
            seed = crc32(f"{number}/{side}/{i}".encode()) % 101
            s = (i + 0.5) * pitch
            if seed < 11:
                core.panel(s, z + 0.1, pitch * 0.62, h - 0.4, LIT[seed % 2], 0.06)
            elif m.detail and seed > 48:
                core.panel(s, z + 0.1, pitch * 0.7, h - 0.3, PANE_LIGHT, 0.06)


def tower(m):
    # Glass body, floor by floor slabs outside it.
    low, high = outline(1.7, True), outline(1.7)
    m.sides(low[:], 5.1, low, 28.6, PANE)
    m.sides(low, 28.6, low, DECK, glass("34505a"))
    m.sides(high, DECK, high, ROOF - 0.05, PANE)
    levels = LOW + HIGH + [ROOF + 3]
    for i, z in enumerate(levels[:-1]):
        floor(m, i, z, levels[i + 1], z < DECK)
    if m.detail:
        # Narrow dividers between the homes run behind the slab edges.
        for ring, z, h in ((low, 5.1, DECK - 5.4), (high, DECK, ROOF - DECK - 0.4)):
            for k, wall in enumerate(m.walls(ring)):
                if ring is low and k == 3:
                    continue
                n = SIDES[k][1]
                for i in range(n + 1):
                    s = min(max(wall.length * i / n, 0.12), wall.length - 0.12)
                    wall.panel(s, z, 0.34, h, FRAME, 0.08)
                    if 0 < i < n:
                        a, b = wall.pt(s, z, 0.08), wall.pt(s, z, 1.25)
                        m.quad(a, b, (b[0], b[1], z + h), (a[0], a[1], z + h), glass("6d8b90"))
    # Street level: set-back glass hall, a terrace above it and round columns.
    hall = outline(2.6, True)
    m.sides(hall, 0, hall, 5.1, glass("30484e"))
    walls = m.walls(hall)
    for k, n in ((0, 3), (1, 13), (2, 7)):
        for i in range(n):
            s = walls[k].length * (i + 0.5) / n
            if (i * 5 + k) % 3 == 0:
                walls[k].panel(s, 0.25, 2.6, 3.7, warm("9c8f74"), 0.05)
            if m.detail:
                walls[k].panel(walls[k].length * i / n + 0.1, 0, 0.2, 4.8, "343c3e", 0.09)
    walls[2].box(walls[2].length * 0.55, 4.0, 7.5, 3.4, 0.35, FRAME, 1.7)
    # Blank panel where the entrance sign hangs.
    walls[2].box(walls[2].length * 0.55, 4.35, 4.2, 0.2, 0.6, "2e3436", 3.2)
    if m.detail:
        ring = outline(1.25, True)
        for wall, n in ((m.wall(ring[0], ring[1]), 2), (m.wall(ring[1], ring[2]), 8), (m.wall(ring[2], ring[3]), 4)):
            for i in range(n + 1):
                x, y = wall.xy(wall.length * min(max(i / n, 0.02), 0.98))
                m.column(x, y, 0, 0.42, 4.8, SOFT, 8, cap=False)
    m.light(31, 40.5, 3.6, 9, "ffd09a")
    m.light(29, 18, 3.4, 8, "ffd09a")


def roof(m):
    ring = outline(0)
    inner = outline(0.35)
    m.cap(outline(0), ROOF, STONE, [[(3, -18.8), (16, -18.8), (16, -14), (3, -14)]])
    m.cap([(3, -18.8), (16, -18.8), (16, -14), (3, -14)], ROOF - 0.1, POOL)
    for (a, b), (c, d) in zip(zip(ring, ring[1:] + ring[:1]), zip(inner, inner[1:] + inner[:1])):
        m.quad((*a, ROOF), (*b, ROOF), (*b, ROOF + 0.75), (*a, ROOF + 0.75), WHITE)
        m.quad((*d, ROOF), (*c, ROOF), (*c, ROOF + 0.75), (*d, ROOF + 0.75), WHITE)
        m.quad((*a, ROOF + 0.75), (*b, ROOF + 0.75), (*d, ROOF + 0.75), (*c, ROOF + 0.75), WHITE)
    # Plant rooms and stair cores, each a surveyed block.
    for x0, y0, x1, y1, top, tint in (
        (0.8, 26.2, 8.9, 36.4, 180, WHITE),
        (8.2, 15.6, 15, 25, 180, WHITE),
        (8.2, -4.2, 15, 6.1, 180, WHITE),
        (8.9, 25, 21.6, 30.6, 175.6, SOFT),
        (10.2, 6.1, 18.8, 15.6, 177.2, SOFT),
        (15, 15.6, 18.2, 25, 176.6, SOFT),
        (15, -7, 18.5, 6.1, 174.2, SOFT),
        (4.4, -9.8, 15, -4.2, 174.2, SOFT),
        (4.4, -4.2, 8.2, -0.8, 174.2, SOFT),
        (18.8, 13, 21, 18.6, 175.2, SOFT),
    ):
        x, y, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
        m.box(x, y, ROOF, w, d, top - ROOF, tint, bottom=False)
        if top == 180:
            # Raised parapet with a sunken grey roof.
            for bx, by, bw, bd in ((x, y0 + 0.2, w, 0.4), (x, y1 - 0.2, w, 0.4), (x0 + 0.2, y, 0.4, d - 0.8), (x1 - 0.2, y, 0.4, d - 0.8)):
                m.box(bx, by, top, bw, bd, 1.0, WHITE, bottom=False)
    # Slanted screen beside the pool terrace.
    m.prism([(0.6, -11.6), (4.4, -11.6), (4.4, -0.8), (3.6, -0.8)], ROOF, 174.0, SOFT)
    # Open yard with a line of cooling units under a white frame.
    m.box(4.5, 15.2, ROOF, 6.6, 21, 4.2, "6c7476", bottom=False)
    for x in (1.05, 7.9):
        m.box(x, 15.2, 178.3, 0.5, 22, 0.6, WHITE)
    for i in range(6):
        y = 4.6 + 4.25 * i
        m.box(4.5, y, 178.3, 6.4, 0.45, 0.6, WHITE)
        if m.detail:
            for x in (1.05, 7.9):
                m.box(x, y, ROOF, 0.4, 0.4, 8, WHITE, top=False, bottom=False)
        if i < 5:
            m.box(4.5, y + 2.12, 174.5, 4.4, 3.1, 2.4, UNIT, bottom=False)
            if m.detail:
                m.column(4.5, y + 2.12, 176.9, 1.25, 0.35, "50585b", 10)
    if m.detail:
        # Glass rail and loungers around the terrace.
        for i in range(7):
            m.box(3.5 + i * 1.9, -12.9, ROOF, 0.75, 1.9, 0.38, "e8e3da", bottom=False)
        for x, y in ((10.2, 31), (12.6, 33.5), (24.5, 27), (23, 20.5)):
            m.box(x, y, ROOF, 1.5, 1.2, 1.1, UNIT, bottom=False)


def podium(m):
    ring = [(-31.1, -40.4), (6.8, -40.4), (6.8, -20.1), (1.1, -20.1), (1.1, 38.4), (3.4, 38.4), (3.4, 41.6), (-31.1, 41.6)]
    pools = [
        [(-11.6, 13), (-2.4, 13), (-2.4, 34.8), (-11.6, 34.8)],
        [(-11.6, -5.2), (-2.4, -5.2), (-2.4, 11), (-11.6, 11)],
        [(-11.6, -35.2), (-2.4, -35.2), (-2.4, -7), (-11.6, -7)],
        [(-11, 36.2), (-7.2, 36.2), (-7.2, 39), (-11, 39)],
    ]
    m.sides(ring, 0, ring, DECK, PODIUM)
    m.cap(ring, DECK, WOOD, pools)
    for i, p in enumerate(pools):
        m.cap(p, DECK - 0.18, water("a9dfe6") if i == 1 else POOL)
    # The public faces carry a painted mural, left out here as artwork. Plain
    # panels, louvres and the top overhang stay.
    south, north = m.wall((-31.1, -40.4), (6.8, -40.4)), m.wall((3.4, 41.6), (-31.1, 41.6))
    for wall in (south, north):
        wall.box(wall.length / 2, DECK - 1.6, wall.length, 0.9, 1.6, WHITE, 0.45)
        wall.panel(wall.length / 2, 0, wall.length, 4.2, "6f7473", 0.05)
        if m.detail:
            for i in range(1, 9):
                wall.panel(wall.length * i / 9, 4.2, 0.12, DECK - 5.8, JOINT, 0.05)
            for i in range(4):
                wall.panel(wall.length * (i + 0.5) / 4, 0.3, wall.length / 4 - 0.8, 3.5, glass("3b4a4c"), 0.09)
    for i in range(8):
        s = 4.0 + 4.25 * i
        lamp = i in (2, 5)
        if m.detail or lamp:
            south.panel(s, 27.6, 2.9, 2.6, LIT[0] if lamp else PANE, 0.08)
    for i in range(5):
        north.panel(2.4, 7.6 + i * 5.1, 3.6, 2.6, LOUVRE, 0.08)
        south.panel(33.8, 6.4 + i * 4.1, 3.4, 2.2, LOUVRE, 0.08)
    # Balconies wrap the southeast corner under the pool terrace.
    east = m.wall((6.8, -40.4), (6.8, -22.2))
    east.panel(9.1, 4.8, 17.4, 25.8, PANE, 0.04)
    for i, z in enumerate(LOW[1:]):
        east.box(9.1, z - SLAB, 18.2, 1.2, SLAB, WHITE, 0.6)
        if m.detail:
            east.panel(9.1, z, 18.2, 1.05, RAIL, 1.2)
        for j in range(4):
            if (i * 3 + j * 5) % 11 == 0:
                east.panel(2.4 + 4.4 * j, z + 0.1, 2.7, 2.1, LIT[1], 0.09)
    # West screen wall. A white beam on posts stands above the deck.
    m.box(-31.55, 0.6, 0, 0.9, 82, DECK + 0.6, WHITE, bottom=False)
    m.box(-31.55, 0.6, 40.7, 0.9, 82, 1.0, WHITE)
    for i in range(12):
        m.box(-31.55, -39.6 + i * 7.31, DECK + 0.6, 0.9, 1.1, 5.0, WHITE, top=False, bottom=False)
    # Shade roofs along it and a pavilion on the terrace.
    for y0, y1, w, top in ((32.2, 41, 3, 39.0), (14.4, 32, 4.6, 38.2), (-10.8, 13.6, 4.8, 38.9), (-29, -11.2, 5.4, 38.2)):
        n = max(1, round((y1 - y0) / 4.4))
        for i in range(n):
            y = y0 + (y1 - y0) * (i + 0.5) / n
            d = (y1 - y0) / n - 0.35
            m.box(-31.1 + w / 2, y, top - 0.3, w, d, 0.3, WHITE)
            if m.detail:
                m.box(-30.9, y, DECK, 0.3, d, top - DECK - 0.3, SOFT, top=False, bottom=False)
                for s in (-1, 1):
                    m.box(-31.2 + w, y + s * (d / 2 - 0.15), DECK, 0.16, 0.16, top - DECK - 0.3, WHITE, top=False, bottom=False)
    m.box(-21, 1, DECK, 4.0, 7.2, 2.9, "f0ede4", top=False, bottom=False)
    eaves = [(-23.6, -3.4), (-18.4, -3.4), (-18.4, 5.4), (-23.6, 5.4)]
    m.prism(eaves, 38.0, 40.1, metal("a3adb0"), cap=False, roof=[(-21.1, -0.6), (-20.9, -0.6), (-20.9, 2.6), (-21.1, 2.6)])
    m.beam((-21, -0.6, 40.1), (-21, 2.6, 40.1), 0.15, SOFT, 4)
    for x, y, w, d in ((-20.4, 24, 3.2, 21), (-20.4, -20.5, 3.6, 25)):
        m.box(x, y, DECK, w, d, 0.09, turf("6d9a4b"), bottom=False)
    # Bridge over the shallow basin.
    m.quad((-15.5, -8.3, 35.3), (-0.4, -5.6, 35.3), (-0.4, -4.2, 35.3), (-15.5, -6.9, 35.3), "b0665c")
    # North hedge and potted trees at their surveyed spots.
    m.box(-14.4, 40.3, DECK, 32, 1.1, 1.3, leaf("5c7f42"), bottom=False)
    for x in (-24.4, -19.4, -14.4):
        for y in (32.4, 27.5, 23, 18.4, 14.2, -12.6, -17.5, -21.8, -27, -31.4):
            if m.detail:
                m.column(x, y, DECK, 0.45, 0.85, "b9643f", 6, 0.6)
            m.tree(x, y, DECK + 0.6, 3.6 if x < -20 else 2.8, "")
    # Deck rail and loungers.
    for wall, off in ((south, 0.8), (north, 0.8)):
        wall.panel(wall.length / 2, DECK, wall.length, 1.1, RAIL, off)
    m.wall((6.8, -40.4), (6.8, -22)).panel(9.2, DECK, 18.4, 1.1, RAIL, 0.02)
    if m.detail:
        for i in range(16):
            y = (15 + i * 2.3) if i < 8 else (-34 + (i - 8) * 3.1)
            m.box(-13, y, DECK, 1.8, 0.7, 0.4, "f0e6d2", bottom=False)
        for i in range(6):
            m.box(2.6 if i % 2 else 5, -37 + (i // 2) * 4.6, DECK, 0.8, 1.9, 0.4, "f0e6d2", bottom=False)
    m.light(-7, 24, DECK + 1, 9, "8fdcf0")
    m.light(-7, -21, DECK + 1, 11, "8fdcf0")


def build(m):
    tower(m)
    roof(m)
    podium(m)
    m.cap([(-32.6, -41.4), (7.9, -41.4), (7.9, -23.1), (19.9, -23.1), (37.4, 39.8), (37.4, 42.5), (-32.6, 42.5)], 0.03, STONE)
