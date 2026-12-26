"""Mahalakshmi Temple, Mumbai. The entrance is on the negative Y side, which faces east."""

from math import cos, pi, sin, sqrt

from art import brass, circle, glass, metal, scale, warm

PLACE = dict(
    name="Mahalakshmi Temple",
    at=[72.8062985, 18.9773917],
    angle=94.7,
    group="attraction",
    view=[0, -7, 5.5, 20.1, 63, -52],
    anchor=[0, 3.2, 15],
    detail=52,
    replace=[
        [
            (-9.65, -1.3), (-6.4, -1.3), (-6.4, -14.6), (-3.9, -14.6), (-3.9, -19.5),
            (3.9, -19.5), (3.9, -14.6), (6.4, -14.6), (6.4, -1.3), (9.65, -1.3),
            (9.65, 8.05), (-9.65, 8.05),
        ]
    ],
    lot=dict(
        surface="plaza",
        ground=[
            (-10.6, 9), (-10.6, -15.6), (-6.4, -15.6), (-6.4, -30), (6.4, -30),
            (6.4, -15.6), (10.6, -15.6), (10.6, 9),
        ],
    ),
)

RED = "a4432f"
DEEP = "84301f"
CORNICE = "e2ae76"
PEACH = "e9c79b"
LOBE = "e2b984"
WALL = "dfc7a4"
COPPER = "b9694b"
GOLD = brass("e3b341")
SILVER = metal("cdd2d6")
MARBLE = "dccdb8"
MAROON = "6b3226"
CREAM = "ece2ce"

# The bell shaped tower over the sanctum.
AXIS = 3.2
SPRING, NECK = 5.6, 12.05
BROAD, NARROW = 4.05, 1.68


def tower_half(z):
    t = (z - SPRING) / (NECK - SPRING)
    return BROAD - (BROAD - NARROW) * t**1.5


def hall(o):
    """The hall and its narrower porch, pushed out by `o`."""
    side, front, porch, tip = 5.4 + o, -13.6 - o, 2.9 + o, -18.5 - o
    return [
        (-side, -1.3), (-side, front), (-porch, front), (-porch, tip),
        (porch, tip), (porch, front), (side, front), (side, -1.3),
    ]


def cupola(m, x, y, z, r, h):
    """Ribbed bell with a stacked finial."""
    n = 12 if m.detail else 6 if r > 0.45 else 4
    if m.detail:
        shape = [(1, 0), (1.04, 0.1), (0.82, 0.18), (0.76, 0.36), (0.5, 0.52), (0.26, 0.58),
                 (0.34, 0.66), (0.3, 0.74), (0.12, 0.79), (0.17, 0.86), (0, 1)]
    else:
        shape = [(1, 0), (0.78, 0.34), (0.3, 0.6), (0, 1)] if r > 0.45 else [(1, 0), (0.7, 0.4), (0, 1)]
    m.lathe(x, y, [(r * a, z + h * b) for a, b in shape], COPPER, n)


def kalash(m, x, y, z, r, h):
    if m.detail:
        shape = [(0.6, 0), (1, 0.1), (0.5, 0.2), (0.85, 0.32), (0.4, 0.42), (0.65, 0.53),
                 (0.28, 0.64), (0.36, 0.72), (0, 1)]
    else:
        shape = [(0.8, 0), (0.7, 0.35), (0.35, 0.65), (0, 1)]
    m.lathe(x, y, [(r * a, z + h * b) for a, b in shape], GOLD, 10 if m.detail else 5)


def tower(m):
    rows = 14 if m.detail else 7

    def at(turn, s, z, out=0.0):
        x, y = s, -(tower_half(z) + out)
        for _ in range(turn):
            x, y = -y, x
        return (x, y + AXIS, z)

    levels = [SPRING + (NECK - SPRING) * i / rows for i in range(rows + 1)]
    for turn in range(4):
        for a, b in zip(levels, levels[1:]):
            ra, rb = tower_half(a), tower_half(b)
            m.quad(at(turn, -ra, a), at(turn, ra, a), at(turn, rb, b), at(turn, -rb, b), PEACH)
        # Two nested pointed lobes climb each face, each ending in a small spire.
        for broad, crest, out, tint in ((2.6, 10.45, 0.26, LOBE), (1.45, 8.7, 0.52, PEACH)):
            steps = 8 if m.detail else 4
            zs = [SPRING + (crest - SPRING) * i / steps for i in range(steps + 1)]
            ws = [max(0.16, broad * sqrt(1 - (i / steps) ** 2.2)) for i in range(steps + 1)]
            for (a, wa), (b, wb) in zip(zip(zs, ws), zip(zs[1:], ws[1:])):
                m.quad(at(turn, -wa, a, out), at(turn, wa, a, out),
                       at(turn, wb, b, out), at(turn, -wb, b, out), tint)
                m.quad(at(turn, wa, a, out), at(turn, wa, a), at(turn, wb, b), at(turn, wb, b, out), CORNICE)
                m.quad(at(turn, -wa, a), at(turn, -wa, a, out), at(turn, -wb, b, out), at(turn, -wb, b), CORNICE)
            x, y, z = at(turn, 0, crest, out * 0.6)
            n = 10 if m.detail else 5
            m.lathe(x, y, [(0.5, z - 0.22), (0.46, z), (0.2, z + 0.3), (0.17, z + 0.62)], PEACH, n)
            kalash(m, x, y, z + 0.6, 0.17, 0.6)

    # Square slab, ribbed cap and the gold kalash. The published height is 15 m.
    m.box(0, AXIS, NECK, 3.75, 3.75, 0.2, CORNICE)
    ring = [(x, y + AXIS) for x, y in
            ((-1.7, -1.7), (0, -1.78), (1.7, -1.7), (1.78, 0), (1.7, 1.7), (0, 1.78), (-1.7, 1.7), (-1.78, 0))]
    z = NECK + 0.2
    for k, top in ((0.86, 12.62), (0.6, 12.95), (0.24, 13.14)):
        base = scale(ring, {12.62: 1, 12.95: 0.86, 13.14: 0.6}[top], 0, AXIS)
        m.sides(base, z, scale(ring, k, 0, AXIS), top, PEACH)
        z = top
    kalash(m, 0, AXIS, 13.1, 0.46, 1.9)
    m.beam((-0.95, AXIS + 0.5, 12.6), (-0.95, AXIS + 0.5, 15.1), 0.045, "6d6f70", 4)
    m.beam((-0.95, AXIS + 0.5, 15.1), (-0.5, AXIS + 0.4, 15.2), 0.045, "6d6f70", 4)
    if m.detail:
        for turn in range(4):
            for i in range(-2, 3):
                x, y = i * 0.6, -1.8
                for _ in range(turn):
                    x, y = -y, x
                m.beam((x, y + AXIS, 12.28), (x * 0.5, y * 0.5 + AXIS, 13.0), 0.045, CORNICE, 4)


def band(m, x, y, z, w, d, h, count=0):
    """A red carved course under a pale cornice."""
    m.box(x, y, z, w, d, h, RED, top=False, bottom=False)
    m.box(x, y, z + h, w + 0.34, d + 0.34, 0.2, CORNICE)
    if m.detail and count:
        ring = [(x - w / 2, y - d / 2), (x + w / 2, y - d / 2), (x + w / 2, y + d / 2), (x - w / 2, y + d / 2)]
        for wall in m.walls(ring):
            wall.row(max(2, round(wall.length / count)), z + 0.12, h - 0.22, count * 0.72, DEEP, out=0.03)


def pillar(m, x, y):
    m.box(x, y, 0.45, 0.62, 0.62, 3.75, RED, top=False, bottom=False)
    m.box(x, y, 4.12, 1.3, 1.3, 0.55, RED, top=False)
    if m.detail:
        m.box(x, y, 0.45, 0.86, 0.86, 0.55, DEEP, bottom=False)
        m.box(x, y, 2.7, 0.7, 0.7, 0.14, DEEP)
        m.box(x, y, 3.78, 0.92, 0.92, 0.34, DEEP)
        for a in (-0.18, 0, 0.18):
            for s in (-1, 1):
                m.box(x + a, y + s * 0.315, 1.1, 0.07, 0.03, 1.5, DEEP)


def mandapa(m):
    m.prism(hall(0.75), 0, 0.45, MARBLE)
    m.box(0, -19.55, 0, 5.2, 0.6, 0.3, MARBLE)
    m.box(0, -20.0, 0, 5.2, 0.4, 0.15, MARBLE)
    for side in (-1, 1):
        for y in (-13.6, -10.6, -7.6, -4.6):
            pillar(m, side * 5.0, y)
        pillar(m, side * 2.75, -18.1)
        pillar(m, side * 2.75, -13.6)
        if m.detail:
            pillar(m, side * 2.75, -8.6)

    # Ceiling, sloping eave and the carved red frieze that wraps hall and porch.
    m.box(0, -7.9, 4.66, 12.6, 13.2, 0.16, CREAM, top=False)
    m.box(0, -16.9, 4.66, 7.6, 5.0, 0.16, CREAM, top=False)
    m.sides(hall(1.0), 4.66, hall(1.0), 4.86, CORNICE)
    m.sides(hall(1.0), 4.86, hall(0.3), 5.25, CORNICE)
    m.sides(hall(0.25), 5.2, hall(0.25), 6.0, RED)
    m.prism(hall(0.45), 6.0, 6.2, CORNICE, PEACH)
    if m.detail:
        for wall in m.walls(hall(0.25))[:7]:
            n = max(1, round(wall.length / 0.95))
            wall.row(n, 5.34, 0.54, 0.7, DEEP, out=0.03)
            for i in range(n):
                wall.panel(wall.length * (i + 0.5) / n, 5.47, 0.28, 0.28, "bd6148", out=0.06)

    for w, d, z in ((8.9, 8.5, 6.2), (7.1, 6.7, 6.8), (5.3, 4.9, 7.4)):
        band(m, 0, -8.5, z, w, d, 0.42, 0.9)
        for sx in (-1, 1):
            for sy in (-1, 1):
                cupola(m, sx * (w / 2 - 0.2), -8.5 + sy * (d / 2 - 0.2), z + 0.62, 0.32, 0.7)
    square = [(-2.4, -10.7), (2.4, -10.7), (2.4, -6.3), (-2.4, -6.3)]
    m.sides(square, 8.02, scale(square, 0.3, 0, -8.5), 8.4, PEACH)
    m.cap(scale(square, 0.3, 0, -8.5), 8.4, PEACH)
    cupola(m, 0, -8.5, 8.4, 0.86, 1.4)

    # Octagonal lantern on the porch roof.
    m.prism(circle(0, -16.1, 1.3, 8, pi / 8), 6.2, 6.72, RED, cap=False)
    m.prism(circle(0, -16.1, 1.5, 8, pi / 8), 6.72, 6.9, CORNICE)
    m.sides(circle(0, -16.1, 1.4, 8, pi / 8), 6.9, circle(0, -16.1, 0.6, 8, pi / 8), 7.12, PEACH)
    cupola(m, 0, -16.1, 7.1, 0.66, 1.2)
    if m.detail:
        for wall in m.walls(circle(0, -16.1, 1.3, 8, pi / 8)):
            wall.panel(wall.length / 2, 6.32, 0.32, 0.3, "3a2018")
    for sx in (-1, 1):
        cupola(m, sx * 2.55, -18.1, 6.2, 0.56, 1.1)
        cupola(m, sx * 5.05, -13.2, 6.2, 0.5, 1.0)

    # Temple flag on the hall roof.
    m.beam((-2.2, -10.4, 8.0), (-2.2, -10.4, 10.7), 0.035, "b9b3a6", 4)
    for a, b, c in (((-2.2, -10.4, 10.6), (-2.2, -10.4, 9.95), (-2.95, -10.15, 10.15)),):
        m.tri(a, b, c, "c5321f")
        m.tri(a, c, b, "c5321f")


def sanctum(m):
    """Broad rear block. Its two shoulders stand either side of the tower."""
    m.box(0, 3.4, 0, 18.1, 8.1, 4.75, WALL, top=False, bottom=False)
    m.box(0, 3.4, 0, 18.4, 8.4, 0.55, MARBLE, bottom=False)
    outer = [(-9.65, -1.25), (9.65, -1.25), (9.65, 8.05), (-9.65, 8.05)]
    inner = [(-9.0, -0.6), (9.0, -0.6), (9.0, 7.4), (-9.0, 7.4)]
    m.box(0, 3.4, 4.66, 19.3, 9.3, 0.18, CORNICE, top=False)
    m.sides(outer, 4.84, inner, 5.15, CORNICE)
    band(m, 0, 3.4, 5.1, 18.0, 8.0, 0.65, 0.95)
    for sx in (-1, 1):
        band(m, sx * 6.8, 3.4, 5.95, 3.7, 5.6, 0.55, 0.9)
        band(m, sx * 6.8, 3.4, 6.7, 2.5, 4.2, 0.4, 0.8)
        cupola(m, sx * 6.8, 3.4, 7.3, 0.7, 1.2)
        for y in (-0.1, 6.9):
            cupola(m, sx * 8.5, y, 5.95, 0.4, 0.85)

    # Openings. A few rooms are occupied after dark, the rest stay dark.
    dark = glass("3c4247")
    ring = [(-9.05, -0.65), (9.05, -0.65), (9.05, 7.45), (-9.05, 7.45)]
    front, north, back, south = m.walls(ring)
    for wall, spots, lit in ((north, (1.6, 4.05, 6.5), 1), (south, (1.6, 4.05, 6.5), 2),
                             (back, (1.8, 4.7, 7.6, 10.5, 13.4, 16.3), 4)):
        for i, s in enumerate(spots):
            wall.panel(s, 1.75, 1.1, 1.7, warm("a08a68") if i == lit else dark, out=0.05)
            if m.detail:
                wall.box(s, 1.6, 1.45, 0.22, 0.14, CORNICE, out=0.06)
                wall.box(s, 3.47, 1.45, 0.26, 0.16, RED, out=0.06)
                wall.box(s, 1.75, 0.06, 0.05, 1.7, CREAM, out=0.07)
        for i in range(len(spots) + 1):
            s = wall.length * i / len(spots)
            wall.box(min(max(s, 0.25), wall.length - 0.25), 0.55, 0.4, 0.14, 4.1, RED, out=0.04)
    # Doorway from the hall to the three shrines.
    for s, w, tint in ((9.05, 2.3, warm("c08a4e")), (5.95, 1.6, "3d2a22"), (12.15, 1.6, "3d2a22")):
        front.panel(s, 0.55, w, 2.75, tint, out=0.05)
        front.box(s, 3.3, w + 0.5, 0.2, 0.25, CORNICE, out=0.05)
        for e in (-1, 1):
            front.box(s + e * (w / 2 + 0.14), 0.5, 0.26, 0.18, 2.8, RED, out=0.05)
    for s in (1.7, 16.4):
        front.panel(s, 1.75, 1.1, 1.7, dark, out=0.05)


def flagstaff(m):
    """Silver dhwaja stambha, 10.6 m tall, with three arms facing the shrine."""
    y, n = -22.4, 12 if m.detail else 6
    m.prism(circle(0, y, 1.0, 8, pi / 8), 0, 0.45, MAROON)
    if m.detail:
        body = [(0.62, 0.45), (0.66, 0.65), (0.42, 0.95), (0.3, 1.1), (0.46, 1.35), (0.46, 1.55),
                (0.28, 1.75), (0.28, 2.75), (0.23, 2.9), (0.21, 9.0), (0.34, 9.2), (0.2, 9.35),
                (0.15, 10.2), (0.24, 10.3), (0, 10.6)]
    else:
        body = [(0.62, 0.45), (0.36, 1.1), (0.24, 2.9), (0.21, 9.1), (0.15, 10.2), (0, 10.6)]
    m.lathe(0, y, body, SILVER, n)
    m.box(0, y, 1.8, 0.84, 0.84, 0.46, SILVER)
    if m.detail:
        m.box(0, y, 2.42, 0.62, 0.62, 0.36, SILVER)
        for i in range(12):
            m.lathe(0, y, [(0.22, 3.2 + i * 0.48), (0.265, 3.25 + i * 0.48), (0.22, 3.3 + i * 0.48)], SILVER, 10)
    for i in range(3):
        m.box(0, y + 0.5, 9.42 + i * 0.32, 0.4, 1.15 - i * 0.12, 0.13, metal("d9d1b4"))
        if m.detail:
            m.box(0, y + 1.0 - i * 0.06, 9.3 + i * 0.32, 0.3, 0.1, 0.12, SILVER)
    if m.detail:
        posts = [(-1.5, y - 1.5), (1.5, y - 1.5), (1.5, y + 1.5), (-1.5, y + 1.5)]
        for z in (0.45, 1.0):
            m.edge(posts, z, 0.035, RED, 4)
        for x, v in posts:
            m.box(x, v, 0, 0.09, 0.09, 1.08, RED)


def lotus_lamps(m):
    n = 12 if m.detail else 6
    for x in (-3.5, 3.5):
        y = -26.9
        m.prism(circle(x, y, 1.6, 8, pi / 8), 0, 0.42, CREAM, cap=False)
        m.prism(circle(x, y, 1.66, 8, pi / 8), 0.42, 0.66, MAROON, CREAM)
        m.box(x, y, 0.66, 0.85, 0.85, 1.05, MAROON, bottom=False)
        m.column(x, y, 1.71, 0.36, 2.55, CREAM, 8, 0.33, cap=False)
        m.column(x, y, 4.26, 0.33, 0.7, MAROON, 8, 0.4, cap=False)
        for z, a, b, h in ((4.96, 0.42, 1.02, 0.5), (5.6, 0.36, 0.62, 0.34), (6.04, 0.26, 0.42, 0.24)):
            m.column(x, y, z, a, h, CREAM, n, b, cap=False)
            m.column(x, y, z + h, b, 0.12, RED, n, b * 0.92, cap=CREAM)
        m.lathe(x, y, [(0.4, 6.4), (0.24, 6.56), (0, 6.78)], COPPER, n)
        if m.detail:
            for i in range(10):
                a = 2 * pi * i / 10
                m.beam((x + 0.42 * cos(a), y + 0.42 * sin(a), 4.98),
                       (x + 1.03 * cos(a), y + 1.03 * sin(a), 5.46), 0.03, "cbb99c", 4)
            m.box(x, y, 1.1, 0.9, 0.9, 0.14, CREAM)


def court(m):
    ring = [(-10.1, 8.5), (-10.1, -15.1), (-5.9, -15.1), (-5.9, -29.5), (5.9, -29.5),
            (5.9, -15.1), (10.1, -15.1), (10.1, 8.5)]
    m.prism(ring, 0, 0.06, MARBLE)
    for x in (-4.9, 4.9):
        m.box(x, -24.8, 0.06, 0.45, 8.2, 0.03, MAROON, bottom=False)
    m.box(0, -28.7, 0.06, 9.35, 0.45, 0.03, MAROON, bottom=False)


def rails(m):
    """Steel queue rails between the outer pillars, left open at the front steps."""
    if not m.detail:
        return
    steel = metal("aeb4b8")
    spans = []
    for side in (-1, 1):
        spans += [((side * 5.0, a), (side * 5.0, a + 3)) for a in (-13.6, -10.6, -7.6)]
        spans += [((side * 2.75, -18.1), (side * 2.75, -13.6)), ((side * 2.75, -13.6), (side * 5.0, -13.6))]
    for (a, b), (c, d) in spans:
        for z in (0.7, 1.4):
            m.beam((a, b, z), (c, d, z), 0.03, steel, 4)
        for i in range(1, 6):
            t = i / 6
            m.box(a + (c - a) * t, b + (d - b) * t, 0.45, 0.035, 0.035, 0.95, steel, top=False, bottom=False)


def build(m):
    court(m)
    sanctum(m)
    tower(m)
    mandapa(m)
    flagstaff(m)
    lotus_lamps(m)
    rails(m)
    for y in (-16, -11, -6):
        m.light(0, y, 4.3, 5.5, "ffc788", True)
    for x, y in ((-3.5, -26.9), (3.5, -26.9)):
        m.light(x, y, 4.6, 3.2, "ffcf98")
    # Floodlights on the shoulder roofs wash the tower.
    for x, y in ((-5.2, -0.4), (5.2, -0.4), (-5.2, 6.8), (5.2, 6.8)):
        m.light(x, y, 6.6, 4.5, "ffd9a0")
