"""Ivy at Riverfront: a bowed 45-storey tower set diagonally on its garage and lofts.

X is east, Y is north. The tower has its own axes: U runs northeast along the
building and V points southeast, toward the pool deck.
"""

from math import cos, sin, radians

from art import glass, leaf, metal, warm, water

PODIUM = [
    (-36.8, -15), (-35.1, -21), (-34.6, -24.5), (-28.8, -34.3), (-24.6, -35.5),
    (-24.6, -38.5), (32.4, -38.5), (42.1, -38.5), (41, 14), (40.6, 22),
    (39.2, 27.6), (36.6, 31.8), (33.9, 33.7), (30.9, 29.5), (23.9, 33.5), (19.9, 35.5),
    (10.4, 37), (5.4, 35.5), (-33.1, 34.2), (-33.1, 28.5), (-36.6, 28.5),
]

GROUND = [
    (-37.05, -15), (-35.6, -22.6), (-30, -35.6), (-25.6, -38.9), (42.8, -38.9), (42.2, 14),
    (41.8, 23), (40, 29), (35.5, 35), (10.6, 38.2), (-34, 35.2), (-37.1, 29.4),
]

PLACE = dict(
    name="Ivy at Riverfront",
    at=[-80.19522468, 25.77033568],
    angle=0,
    view=[2, -2, 68, 17.5, 60, -38],
    replace=[PODIUM],
    lot=dict(ground=GROUND, surface="plaza"),
)

WHITE = "eef0ec"
SOFT = "dde2df"
SHADE = "b9c3c4"
GLASS = glass("3f7a80")
PANE = glass("5b9a9d")
DARK = glass("2b444c")
RAIL = glass("a5c4c5")
ROOM = warm("6f9a98")
HEDGE = leaf("5c8a45")

FLOOR = 2.944
FIRST = 32.0
LEVELS = [FIRST + FLOOR * i for i in range(34)]
DECK = 27.0
ROOF = 135.9
CANOPY = 140.05
TURN = radians(44.5)

# Balcony edges at both levels of detail, then the glass line behind them.
SOUTH = [
    (-44.9, 3.6), (-39.5, 6), (-33.6, 7.6), (-25.5, 8.6), (-17, 9.2), (-8.5, 9.2),
    (0, 9.1), (9.2, 8.3), (18.7, 7.2), (25.8, 5.9), (33.5, 3.8), (39, 2.1), (43, 0.4),
]
NORTH = [
    (42.1, -8), (38.7, -8.8), (37, -13.5), (34, -13.5), (33.2, -18.7), (25.4, -17.8),
    (15.4, -15.6), (11, -15.1), (0.9, -15.2), (-6.6, -15.4), (-14.6, -14.2),
    (-18.2, -13.4), (-25.4, -13.6), (-29, -14.4), (-37.2, -15.7), (-37, -10.4),
    (-39.8, -9.6), (-39.8, -7.2), (-42.2, -6.6), (-44.2, -3),
]
CORE = [
    (-42.4, 1.7), (-33.6, 5.6), (-25.5, 6.7), (-17, 7.3), (-8.5, 7.3), (0, 7.2),
    (9.2, 6.4), (18.7, 5.3), (25.8, 4), (33.5, 1.9), (40.8, -0.9), (39.9, -6.9),
    (36.6, -7.6), (35, -11.8), (32, -12.5), (31.4, -16.7), (25.4, -16), (15.4, -13.8),
    (11, -13.3), (0.9, -13.4), (-6.6, -13.6), (-14.6, -12.4), (-18.2, -11.6),
    (-25.4, -11.8), (-29, -12.6), (-35.3, -13.6), (-35.1, -9), (-38, -8),
    (-38, -5.4), (-41.8, -2.6),
]
# Solid white strips and open balcony bays on the city side, as U ranges.
SOLID = [(-29.4, -25.3), (-18.4, -14.5), (-5.8, 2.3), (12, 15.6), (22, 25.6)]
OPEN = [(-36.6, -29.4), (-25.3, -18.4), (-14.5, -5.8), (2.3, 12), (15.6, 22), (25.6, 32.6)]
FINS = [-32.8, -24, 24, 32.6]


def at(u, v):
    return u * cos(TURN) + v * sin(TURN), u * sin(TURN) - v * cos(TURN)


def ring(points):
    return [at(*p) for p in points]


def line(points, u):
    """V on an edge that runs along U in either direction."""
    path = sorted(points)
    for (a, b), (c, d) in zip(path, path[1:]):
        if a <= u <= c:
            return b + (d - b) * (u - a) / max(c - a, 1e-6)
    return path[0][1] if u < path[0][0] else path[-1][1]


def south(u, back=0):
    return line(SOUTH, u) - back


def north(u, back=0):
    return line([p for p in NORTH if p[1] < -13.3], u) + back


def block(m, u0, u1, v0, v1, z, top, tint, cap=None):
    m.prism(ring([(u0, v0), (u1, v0), (u1, v1), (u0, v1)][::-1]), z, top, tint, cap)


def occupied(floor, bay):
    n = (floor * 374761 + bay * 668265 + floor * bay * 9176) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return (n >> 16) % 100 < 21


def trim(points, high):
    """The two ends step in by about a metre above the fortieth metre of slabs."""
    if not high:
        return points
    return [(max(-43.9, min(42, u)), v) for u, v in points]


def slabs(m):
    if m.detail:
        outline = SOUTH + NORTH
    else:
        outline = [SOUTH[i] for i in (0, 2, 5, 7, 10, 12)]
        outline += [NORTH[i] for i in (0, 2, 4, 6, 9, 11, 14, 17, 19)]
    # Below the deck only the two narrow ends stand clear of the garage.
    for z in (6, 12, 18, 24):
        for end in ([(33.5, 3.8), (39, 2.1), (43, 0.4), (42.1, -8), (38.7, -8.8), (33.5, -8)],
                    [(-34, -8), (-39.8, -7.2), (-42.2, -6.6), (-44.2, -3), (-44.9, 3.6), (-39.5, 6), (-34, 7.4)]):
            m.prism(ring(end), z - 0.34, z, WHITE, SOFT, bottom=m.detail)
    for z in LEVELS:
        edge = ring(trim(outline, z > 90))
        m.prism(edge, z - 0.34, z, WHITE, SOFT, bottom=m.detail)
        if m.detail:
            m.sides(edge, z + 0.12, edge, z + 1.08, RAIL)
    edge = ring(trim(outline, True))
    m.prism(edge, ROOF - 0.5, ROOF + 0.05, WHITE, "d3d5cf", bottom=m.detail)
    if m.detail:
        m.sides(edge, ROOF + 0.1, edge, ROOF + 1.1, RAIL)


def glazing(m):
    m.prism(ring(CORE), 0, ROOF - 0.4, GLASS, False)
    if m.detail:
        # Full-height mullions read as frames between the floor slabs.
        for u in [-30.7, -28.4, -26.2] + [k * 2.4 + 1.2 for k in range(-10, 10)] + [26.2, 28.4, 30.6]:
            pier = u in (-28.4, 28.4) or abs(abs(u) - 13.2) < 0.1
            w = 0.62 if pier else 0.16
            p, q = at(u - w, line(CORE[:11], u - w) + 0.07), at(u + w, line(CORE[:11], u + w) + 0.07)
            m.quad((*p, DECK), (*q, DECK), (*q, ROOF - 0.5), (*p, ROOF - 0.5), WHITE)
        for a, b in OPEN:
            for t in (0.28, 0.52, 0.76):
                u, w = a + (b - a) * t, 0.5 if t == 0.52 else 0.12
                v = line(CORE[14:26], u) - 0.08
                p, q = at(u + w, v), at(u - w, v)
                m.quad((*p, DECK), (*q, DECK), (*q, ROOF - 0.5), (*p, ROOF - 0.5), WHITE)
    # Party walls between the paired apartments.
    for u in (-12, 12):
        block(m, u - 0.09, u + 0.09, south(u, 1.9), south(u, 0.25), DECK, ROOF - 0.5, SOFT, False)


def rooms(m):
    """Individual occupied rooms, identical in both levels of detail."""
    bays = [-38.6, -29.2, -21.2, -15.6, -9, -3.2, 3.2, 9, 15.6, 21.2, 29.2, 37]
    for i, z in enumerate([DECK] + LEVELS):
        for j, u in enumerate(bays):
            if occupied(i, j):
                w = 1.02
                p, q = [at(k, line(CORE[:11], k) + 0.12) for k in (u - w, u + w)]
                m.quad((*p, z + 0.1), (*q, z + 0.1), (*q, z + 2.52), (*p, z + 2.52), ROOM)
        for j, (a, b) in enumerate(OPEN):
            if occupied(i + 7, j + 3):
                u, w = a + (b - a) * 0.4, (b - a) * 0.11
                p, q = [at(k, line(CORE[14:26], k) - 0.12) for k in (u + w, u - w)]
                m.quad((*p, z + 0.1), (*q, z + 0.1), (*q, z + 2.52), (*p, z + 2.52), ROOM)


def frames(m):
    # Tall white blades on the bowed side.
    for u in FINS:
        w = 0.75 if abs(u) < 30 else 0.65
        block(m, u - w, u + w, south(u, 2.4), south(u) + 0.3, 0, CANOPY + 0.3 if abs(u) < 30 else 138.6, WHITE)
    # A strip of small windows stands beside each outer blade.
    for u0, u1 in ((-37, -33.45), (33.25, 36.6)):
        a, b = at(u0, south(u0) + 0.12), at(u1, south(u1) + 0.12)
        c, d = at(u1, south(u1, 2.6)), at(u0, south(u0, 2.6))
        m.prism([a, b, c, d], 0, ROOF + 1, WHITE)
        wall = m.wall(a, b)
        for i, z in enumerate(LEVELS):
            tint = ROOM if occupied(i, 19 if u0 < 0 else 24) else PANE
            if m.detail or tint is ROOM:
                wall.panel(wall.length / 2, z + 0.75, 1.9, 1.55, tint)
    # The city side alternates solid walls with balconies.
    for j, (u0, u1) in enumerate(SOLID):
        a, b = at(u1, north(u1) - 0.14), at(u0, north(u0) - 0.14)
        c, d = at(u0, north(u0, 2.4)), at(u1, north(u1, 2.4))
        m.prism([a, b, c, d], 0, ROOF + 1.1, WHITE)
        wall = m.wall(a, b)
        spots = (0.27, 0.73) if u1 - u0 > 5 else (0.5,)
        for i, z in enumerate(LEVELS):
            for k, t in enumerate(spots):
                tint = ROOM if occupied(i + 3, j + k * 9 + 11) else PANE
                if m.detail or tint is ROOM:
                    wall.panel(wall.length * t, z + 0.6, 1.8, 1.7, tint)
        if not m.detail and len(spots) == 1:
            wall.panel(wall.length / 2 + 1.15, FIRST, 0.45, 103, SHADE)
    # Solid cores show on both narrow ends, with one window on each floor.
    for ends in ([(39.3, -8.95), (36.9, -13.3), (33.6, -11.5), (36.4, -6.5)],
                 [(-37.1, -13.8), (-40, -7.1), (-36.8, -5.4), (-34.2, -12)]):
        path = ring(ends)
        m.prism(path, 0, ROOF + 1.1, WHITE)
        wall = m.wall(path[0], path[1])
        for i, z in enumerate(LEVELS):
            tint = ROOM if occupied(i, 31 if ends[0][0] > 0 else 38) else PANE
            if m.detail or tint is ROOM:
                wall.panel(wall.length / 2, z + 0.6, 1.7, 1.7, tint)
    # Round columns carry the curved corner balconies.
    for u, v in ((-43.1, 3.1), (-40, 4.6), (39.3, 0.9), (41.3, -0.4), (40.8, -7.1), (-36.2, -14.8), (32.4, -17.6)):
        m.column(*at(u, v), 0, 0.62, ROOF, WHITE, 10 if m.detail else 4, cap=False)


def crown(m):
    # A flat canopy on the bowed side frames the top terraces.
    us = [-24, -17, -8.5, 0, 9.2, 18.7, 24]
    path = [(u, south(u) + 0.12) for u in us] + [(u, south(u, 4)) for u in us[::-1]]
    m.prism(ring(path), CANOPY - 0.75, CANOPY, WHITE, bottom=True)
    for u in (-12, 12):
        block(m, u - 0.55, u + 0.55, south(u, 3.6), south(u, 2.5), ROOF, CANOPY - 0.7, WHITE, False)
    for u0, u1 in ((-32.8, -24), (24, 32.6)):
        path = [(u0, south(u0)), (u1, south(u1)), (u1, south(u1, 2.2)), (u0, south(u0, 2.2))]
        m.prism(ring(path), 138, 138.6, WHITE, bottom=True)
    # Enclosed upper rooms, plant and screen walls follow the surveyed tops.
    for u0, u1, v0, v1, top in [
        (-42, -28, -6.2, -0.4, 138.5), (27, 39.6, -9, -2.6, 138.5),
        (-28, -21, -8.4, -0.3, 142.2), (21, 26.8, -9.4, -1.2, 142.4),
        (-6.5, 4.6, -15.4, 2.8, 141.75),
        (-21, -6.5, -2.4, 0, 138.6), (4.6, 21, -2.6, -0.4, 138.5),
    ]:
        block(m, u0, u1, v0, v1, ROOF, top, WHITE, SOFT)
    for u0, u1, v0, v1 in [
        (-21, -6.5, -0.3, 0), (4.6, 21, -0.7, -0.4), (-21, -13.5, -8.3, -8), (13.5, 21, -9.2, -8.9),
    ]:
        block(m, u0, u1, v0, v1, ROOF, 141.3, WHITE)
    for u0, u1, top in ((-20.5, -6.5, 140.8), (4.6, 18.6, 141)):
        m.prism(ring([(u1, north(u1)), (u0, north(u0)), (u0, north(u0, 1.4)), (u1, north(u1, 1.4))]),
                ROOF, top, WHITE)
        if m.detail:
            wall = m.wall(at(u1, north(u1)), at(u0, north(u0)))
            for k in range(3):
                wall.panel(wall.length * (k + 0.5) / 3, ROOF + 1, 3.3, 2.9, glass("7e8c8e"), 0.18)
    for u in (-10.4, 7.6):
        block(m, u - 3, u + 3, -9.6, -3.6, ROOF, 140.2, metal("aeb6b6"), "8d9696")
        for du in (-1.4, 1.4):
            m.column(*at(u + du, -6.6), 140.2, 1.15, 0.45, metal("6e797c"), 12 if m.detail else 6)
    # Terrace partitions divide the penthouse decks.
    for u in (-29, -19, -7, 6, 17, 28):
        block(m, u - 0.12, u + 0.12, -0.2, south(u, 1.4), ROOF, ROOF + 2.1, WHITE)
    if m.detail:
        for u in (-24.5, -13, 11, 23):
            block(m, u - 2.6, u + 2.6, 0.3, 2.6, ROOF + 0.05, ROOF + 0.14, "b6a98d")
        for u, v in ((-15.5, 3), (9, 2.6), (12, 1.8)):
            m.dome(*at(u, v), ROOF, 1, 1.7, HEDGE, 7, 3)
    # The center spine crosses the roof and rises to a point over the pool side.
    profile = [(-16.3, 142.6), (-9, 142.1), (2, 142.7), (9.5, 145)]
    for (v0, z0), (v1, z1) in zip(profile, profile[1:]):
        a, b, c, d = [at(*p) for p in ((-0.95, v0), (-0.05, v0), (-0.05, v1), (-0.95, v1))]
        m.quad((*b, ROOF), (*c, ROOF), (*c, z1), (*b, z0), WHITE)
        m.quad((*d, ROOF), (*a, ROOF), (*a, z0), (*d, z1), WHITE)
        m.quad((*a, z0), (*b, z0), (*c, z1), (*d, z1), WHITE)
    a, b, c, d = [at(u, v) for u, v in ((-1.05, 9.5), (0.05, 9.5), (0.05, 6.4), (-1.05, 6.4))]
    m.prism([a, b, c, d], DECK, 142.6, WHITE)
    m.quad((*a, 142.6), (*b, 142.6), (*b, 145), (*a, 145), WHITE)
    a, b = at(-0.05, -16.4), at(-0.95, -16.4)
    m.prism([a, b, at(-0.95, -13), at(-0.05, -13)], 0, 142.6, WHITE)
    # Slim lightning rods set the surveyed high points.
    for u, v, z in ((-0.5, 2.3, 142.4), (-0.5, -9.8, 142), (-26.7, -1.8, 142.1), (24.3, -4, 142.3)):
        m.beam((*at(u, v), z), (*at(u, v), 146.1), 0.07, metal("c7cdcd"), 3)


def garage(m):
    # The garage block ends at the lofts. Its deck is the pool terrace.
    body = [(-36.6, -13), (-24.6, -38.5), (32.4, -38.5), (32.4, 25), (23, 33.4), (10.4, 36.4),
            (5.4, 35.5), (-33.1, 34.2), (-33.1, 28.5), (-36.6, 28.5)]
    m.prism(body, 0, DECK, WHITE, "dfe0d8")
    for a, b, lo, hi in (((5.4, 35.5), (-33.1, 34.2), 0.04, 0.87), ((-24.6, -38.5), (32.4, -38.5), 0.05, 0.95)):
        wall = m.wall(a, b)
        s, w = wall.length * (lo + hi) / 2, wall.length * (hi - lo)
        for k in range(7):
            wall.panel(s, 4.7 + k * 2.95, w, 1.45, DARK, 0.06)
        if m.detail:
            wall.panel(s, 0.4, w, 2.7, DARK, 0.06)
            for k in range(12):
                wall.panel(s + w * ((k + 0.5) / 12 - 0.5), 0.4, 0.55, 24.2, WHITE, 0.09)
    # A stair volume rises beside the low northwest corner.
    m.box(-31, 31.2, DECK, 3.9, 6, 3.4, WHITE)
    # Parapets and planting at the deck edge.
    for x, y, w, d in ((-36.4, 7.8, 0.35, 41), (-10, 34.7, 38, 0.35), (4, -38.3, 56.6, 0.35)):
        m.box(x, y, DECK, w, d, 1.05, WHITE)
    m.box(-34.7, 6, DECK, 2.2, 36, 1.5, "cdd1c9", top=HEDGE)
    m.box(-10, 32.6, DECK, 34, 2.4, 1.5, "cdd1c9", top=HEDGE)
    m.box(-21.5, 18, DECK, 21, 23, 0.12, leaf("6f9a55"))
    m.box(31, -7, DECK, 2.6, 58, 1.7, WHITE, top=HEDGE)
    # Pool deck.
    z = DECK + 0.1
    m.cap([(1.2, -28.6), (15.9, -28.6), (15.9, -10.4), (12, -11.4), (7, -15.8), (3, -20.6)], z, water("43b7c2"))
    m.box(21.1, -19.3, DECK, 4.6, 18.6, 0.1, water("66ccd1"))
    timber = [(-19, 11.2), (-9, 11.6), (0, 11.5), (9, 10.7), (17, 9.6), (15, 13.6), (9.5, 16.6),
              (4.4, 16.8), (0.6, 14.9), (-6, 14.7), (-12.5, 15.3), (-17.5, 14.4)]
    m.cap(ring(timber[::-1]), DECK + 0.05, "8b7059")
    for i in range(4):
        m.box(1.6 + i * 5.1, -32.4, DECK, 2.9, 4, 0.16, leaf("6f9f4d"))
        if m.detail:
            for dx in (-0.75, 0.75):
                m.box(1.6 + i * 5.1 + dx, -32.4, DECK + 0.16, 0.7, 1.9, 0.35, "f4f3ee")
    if m.detail:
        m.box(26.9, -17.5, DECK, 3, 4, 2.7, "d9d2c4", top="f1efe8")
        for i in range(6):
            m.box(24.8, -27 + i * 2.9, DECK + 0.05, 1.8, 0.7, 0.35, "f4f3ee")
    for x, y, h in [
        (31.4, 23, 8), (33, 5.5, 8.4), (30.4, -1, 8), (24.4, -1.5, 7), (31.2, -13.6, 9), (33, -17.5, 8.6),
        (31.4, -23.5, 8), (32.2, -31, 8.4), (31, -35, 9), (1.4, -35.6, 7), (6, -35.6, 7.6), (-22, -35.6, 6.6),
    ]:
        m.tree(min(x, 31.3), y, DECK + 1.2, h, "palm")
    for y in (17.5, 11.6, 6, 1, -4.6):
        m.tree(-31, y, DECK, 4.4, "oak")
    for x in (-24, -16, -8, 0):
        m.tree(x, 29.4, DECK, 4.6, "oak")


def lofts(m):
    """Three tiers of double-height lofts along the inner drive."""
    front = [(42.1, -38.5), (41.4, -14), (41, 14), (40.6, 22), (39.2, 27.6), (36.6, 31.8), (33.6, 33.7)]
    inner = [(x - 2, y) for x, y in front[:-1]] + [(32.4, 32)]
    m.prism([(32.4, -38.2)] + [(x, max(y, -38.2)) for x, y in inner], 0, 24, GLASS, "dad9d2")
    for z in (6, 12, 18, 24):
        m.prism([(32.4, -38.5)] + front + [(32.4, 33.7)], z - 0.5, z, WHITE, SOFT, bottom=True)
        if m.detail:
            path = [(*p, z) for p in front]
            for (x, y, _), (u, v, _) in zip(path, path[1:]):
                m.quad((x, y, z + 0.1), (u, v, z + 0.1), (u, v, z + 1.05), (x, y, z + 1.05), RAIL)
    m.box(37, -38.35, 0, 9.2, 0.35, 24, WHITE)
    if m.detail:
        # Frames follow the curved north end.
        for (x0, y0), (x1, y1) in zip(inner[3:], inner[4:]):
            wall = m.wall((x0, y0), (x1, y1))
            for t in (0.03, 0.5):
                wall.panel(wall.length * t + 0.2, 0, 0.4, 24, WHITE, 0.06)
            for z in (6, 12, 18):
                wall.panel(wall.length / 2, z + 2.95, wall.length, 0.22, WHITE, 0.08)
    edge = sorted((y, x) for x, y in front)
    for k in range(8):
        y = -38.1 + k * 8.64
        x = line(edge, y)
        # Party walls step up between the roof terraces.
        m.box((x + 32.4) / 2 - 0.8, y, 24, x - 34, 0.3, 1.9, WHITE)
        m.column(x - 0.75, y, 0, 0.55, 24, WHITE, 10 if m.detail else 4, cap=False)
        if k == 7:
            break
        c = y + 4.32
        x = line(edge, c) - 1.9
        if m.detail:
            m.column(line(edge, c) - 0.75, c, 0, 0.4, 24, WHITE, 8, cap=False)
            m.box(x - 0.5, c, 6, 0.95, 1.1, 18, SOFT, top=False, bottom=False)
            for z in (6, 12, 18):
                m.box(x - 0.45, c, z + 2.95, 1, 8.3, 0.22, WHITE)
            m.box(36.4, c, 24, 6.4, 7.6, 0.1, ("c9bfae", "8fa56b", "9ea5a6", "c4b59d")[k % 4])
        for t, z in enumerate((6, 12, 18)):
            for s in (-1, 1):
                if occupied(t * 3 + k, 5 + s + k):
                    m.box(x - 0.4, c + s * 2.4, z + 0.2, 1, 2.6, 2.7, ROOM, top=False, bottom=False)


def entrance(m):
    # The covered drop-off under the northeast end.
    a, b = at(42, 0.4), at(41, -8.2)
    wall = m.wall(a, b)
    wall.panel(wall.length / 2, 0.3, wall.length - 2, 5, PANE, -0.5)
    for s in (0.25, 0.75):
        wall.panel(wall.length * s, 0.3, 1.5, 3, ROOM, -0.42)
    m.light(*at(40, -3), 4.6, 11, "ffcf97")
    for y in (-28, -8, 12):
        m.light(40.6, y, 4.8, 6, "ffcf97")
    m.light(13, -20, DECK + 0.8, 13, "79dfe0")
    m.light(23, -20, DECK + 0.8, 8, "79dfe0")


def build(m):
    slabs(m)
    glazing(m)
    rooms(m)
    frames(m)
    crown(m)
    garage(m)
    lofts(m)
    entrance(m)
