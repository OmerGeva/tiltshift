"""Oasia Hotel Downtown. A red mesh sleeve wrapped in creepers, with sky
terraces cut through alternating pairs of faces and an open, tapering crown.

Local axes. -Y faces Peck Seah Street (east), +X north, +Y west, -X south.
The east and north faces share one pattern of openings, west and south the
other. Published: 190.15 m top, 42.9 m crown, 47 m square site, 27 storeys.
"""
from math import atan2, cos, pi, radians, sin, tan
from random import Random

from art import glass, leaf, metal, pavers, warm, water, window

PLACE = dict(
    name="Oasia Hotel Downtown",
    at=[103.84433, 1.27588],
    angle=80,
    group="building",
    view=[0, 0, 98, 17.45, 60, 142],
    detail=60,
    replace=[[-20.5, -20.5, 20.5, 20.5]],
    lot=dict(ground=[-21.5, -21.5, 21.5, 21.5], surface="plaza"),
)

HALF, R, FLAT = 20.5, 7.5, 13.0
SKIRT, DECK, TOP = 5.4, 147.25, 190.15
OPEN = 9.0

REDS = ["c0352f", "a92c33", "cf5239", "b03350", "cb6f64", "b93a30", "9a2932"]
GREENS = [leaf(c) for c in ("68863a", "7a903b", "5d7c37", "6f8a37")]
DARK = "33363b"
STEEL = metal("3c3f47")
CONCRETE = "8d8f90"

# Elevation of every mesh row, with the openings snapped to it.
ROWS = [SKIRT + (33 - SKIRT) * i / 7 for i in range(7)]
ROWS += [33 + 4.5 * i for i in range(8)]
ROWS += [69 + 4 * i for i in range(10)]
ROWS += [109 + (DECK - 109) * i / 10 for i in range(11)]
G1, G2 = (37.5, 64.5), (73, 105)
G3 = (ROWS[27], ROWS[33])
EAST = [(G1, "rooms"), (G2, "void"), (G3, "rooms")]
WEST = [(G1, "void"), (G2, "rooms"), (G3, "void")]
FACES = [EAST, EAST, WEST, WEST]


def spin(k, x, y):
    for _ in range(k):
        x, y = -y, x
    return x, y


def corner(k, i, n, out=0.0):
    """Point on the rounded corner that follows face k, counterclockwise."""
    a = -pi / 2 + pi / 2 * i / n
    c = HALF - R
    return spin(k, c + (R + out) * cos(a), -c + (R + out) * sin(a))


def outline(n, out=0.0):
    return [corner(k, i, n, out) for k in range(4) for i in range(n + 1)]


def kind_at(face, z):
    for (a, b), what in FACES[face]:
        if a - 0.01 <= z < b - 0.01:
            return what
    return None


def creeper(s, z, k):
    """Vines hide the lower mesh and trail in from the corners in drifts."""
    drift = sin(0.31 * s + 1.7 * k + 0.05 * z) + sin(0.17 * z + 2.1 * k - 0.23 * s)
    if z < 33:
        return drift > -1.25
    return drift + 0.21 * abs(s) > 2.75


def sleeve(m):
    rng = Random(27)
    levels = ROWS if m.detail else sorted(
        {ROWS[0], ROWS[3], ROWS[-1], 33, 69, 109, *G1, *G2, *G3, 51, 89, G3[0] + 11.475})
    for k in range(4):
        wall = m.wall(spin(k, -FLAT, -HALF), spin(k, FLAT, -HALF))
        for z, top in zip(levels, levels[1:]):
            spans = [(-FLAT, -OPEN), (OPEN, FLAT)] if kind_at(k, z) else [(-FLAT, FLAT)]
            for a, b in spans:
                n = round((b - a) / (1.45 if m.detail else 4.33))
                w = (b - a) / n
                run = None
                for i in range(n):
                    s = a + (i + 0.5) * w
                    green = creeper(s, z, k)
                    tint = GREENS[(i // 3 + k) % 4] if green else rng.choice(REDS)
                    if run and run[2] == tint:
                        run[1] = s + w / 2
                        continue
                    if run:
                        wall.panel((run[0] + run[1]) / 2 + FLAT, z, run[1] - run[0], top - z, run[2], 0)
                    run = [s - w / 2, s + w / 2, tint]
                wall.panel((run[0] + run[1]) / 2 + FLAT, z, run[1] - run[0], top - z, run[2], 0)
        # Creepers bulge off the four rounded corners.
        n = 4 if m.detail else 3
        zs = ROWS + [DECK + 1.6] if m.detail else levels + [DECK + 1.6]
        grid = []
        for j, z in enumerate(zs):
            row = []
            for i in range(n + 1):
                edge = i in (0, n)
                puff = 0 if edge or j == 0 else rng.choice((0, 0.35, 0.7))
                row.append((*corner(k, i, n, puff), z))
            grid.append(row)
        for low, high in zip(grid, grid[1:]):
            for i in range(n):
                tint = rng.choice(GREENS if rng.random() < 0.95 or not m.detail else REDS)
                m.quad(low[i], low[i + 1], high[i + 1], high[i], tint)
    # Soffit over the arrival court.
    m.cap(outline(3)[::-1], SKIRT, CONCRETE)


def rooms(m, k, z0, z1, floors):
    """Window wall behind loose mesh fins, one row for each storey."""
    rng = Random(100 * k + int(z0))
    wall = m.wall(spin(k, -OPEN, -HALF), spin(k, OPEN, -HALF))
    wide, h = 2 * OPEN, (z1 - z0) / floors
    wall.panel(OPEN, z0, wide, z1 - z0, glass("35485a"), -0.7)
    a, b = (lambda s, z, o: wall.pt(s, z, o)), wide
    m.quad(a(0, z0, 0), a(0, z0, -.7), a(0, z1, -.7), a(0, z1, 0), DARK)
    m.quad(a(b, z0, -.7), a(b, z0, 0), a(b, z1, 0), a(b, z1, -.7), DARK)
    m.quad(a(0, z0, 0), a(b, z0, 0), a(b, z0, -.7), a(0, z0, -.7), DARK)
    m.quad(a(0, z1, -.7), a(b, z1, -.7), a(b, z1, 0), a(0, z1, 0), DARK)
    cell = wide / 12
    for f in range(floors):
        z = z0 + f * h
        # Same occupied rooms at both levels of detail.
        for bay in range(6):
            if rng.random() < 0.24:
                light = warm("8c8478") if rng.random() < 0.6 else window("7f8790")
                wall.panel((bay * 2 + 1) * cell, z + 0.75, 2 * cell - 0.5, h - 1.3, light, -0.62)
        fins = [i for i in range(12) if i not in (4, 5, 7) and rng.random() < 0.66]
        tints = [rng.choice(REDS) for _ in fins]
        for i, tint in zip(fins, tints):
            if m.detail:
                wall.panel((i + 0.5) * cell, z + 0.3, cell * 0.72, h - 0.3, tint, -0.05)
            elif i % 2 == 0:
                wall.panel((i + 0.7) * cell, z + 0.3, cell, h - 0.3, tint, -0.05)
        if m.detail:
            wall.box(OPEN, z, wide, 0.5, 0.3, "c98078", -0.2)
        else:
            wall.panel(OPEN, z, wide, 0.4, "b5605a", 0)


def terrace(m, k, z0, z1, floors, name):
    """A sky garden open on two sides, sheltered by the block above.

    k is 0 for the north-east garden and 2 for the south-west ones. The L of
    rooms wraps the far sides and its ends reach the mesh.
    """
    rng = Random(int(z0) + k)

    def p(x, y, z):
        return (*spin(k, x, y), z)

    inner, face = -2.5, HALF - 0.6
    # Garden floor and pale ceiling, both inside the mesh.
    ring = [spin(k, *q) for q in ((-FLAT, -face), (FLAT, -face), (face, -FLAT),
                                  (face, FLAT), (-FLAT, FLAT))]
    m.cap(ring, z0 + 0.05, pavers("a59c8c"))
    m.cap(ring[::-1], z1 - 0.05, "c9c8c2")
    # Two inward facades of the L, then its two ends.
    walls = [m.wall(p(inner, -face, 0)[:2], p(inner, -inner, 0)[:2]),
             m.wall(p(inner, -inner, 0)[:2], p(face, -inner, 0)[:2])]
    ends = [m.wall(p(-FLAT, -face, 0)[:2], p(inner, -face, 0)[:2]),
            m.wall(p(face, -inner, 0)[:2], p(face, FLAT, 0)[:2])]
    h = (z1 - z0) / floors
    for wall in walls + ends:
        wall.panel(wall.length / 2, z0, wall.length, z1 - z0, glass("394651"), 0)
        for f in range(floors):
            if m.detail:
                wall.panel(wall.length / 2, z0 + f * h, wall.length, 0.32, "777b7e", 0.06)
        if wall in walls:
            for f in range(1, floors):
                for bay in range(5):
                    if rng.random() < 0.2:
                        wall.panel(wall.length * (bay + 0.5) / 5, z0 + f * h + 0.7,
                                   2.3, h - 1.2, warm("8f8574"), 0.1)
    # Lift and stair core behind the creepers, and the back of the mesh.
    x, y = spin(k, 15.2, -15.2)
    m.box(x, y, z0, 6.4, 6.4, z1 - z0, CONCRETE, top=False, bottom=False)
    back = [spin(k, *q) for q in ((OPEN, -HALF + .5), (FLAT, -HALF + .5),
                                  (HALF - .5, -FLAT), (HALF - .5, -OPEN))]
    for a, b in zip(back, back[1:]):
        m.quad((*b, z0), (*a, z0), (*a, z1), (*b, z1), "6d2a2e")
    for x, y in ((-6.2, -17.6), (17.6, 6.2)):
        x, y = spin(k, x, y)
        m.column(x, y, z0, 0.75, z1 - z0, "c6c5be", 8 if m.detail else 5, cap=False)
    # Reveals and planting along both open edges.
    for j in (k, k + 1):
        wall = m.wall(spin(j, -OPEN, -HALF), spin(j, OPEN, -HALF))
        b = 2 * OPEN
        q = wall.pt
        m.quad(q(0, z0, 0), q(0, z0, -.9), q(0, z1, -.9), q(0, z1, 0), "a63a35")
        m.quad(q(b, z0, -.9), q(b, z0, 0), q(b, z1, 0), q(b, z1, -.9), "a63a35")
        m.quad(q(0, z1, -.9), q(b, z1, -.9), q(b, z1, 0), q(0, z1, 0), "a63a35")
        wall.box(OPEN, z0, b, 1.5, 1.1, GREENS[0], -0.75)
        for s in (3.4, 7.2, 11.6, 15.0):
            x, y = wall.xy(s, -3.1 - rng.random())
            m.tree(x, y, z0, rng.uniform(5.2, 8), "oak")
    if name == "pool":
        x, y = spin(k, 6, -10)
        m.box(x, y, z0 + 0.05, 13, 6, 0.3, water("4d9fae"))
    x, y = spin(k, 5, -7)
    m.light(x, y, z0 + 4, 15, "ffc98c")


def rim(t, a):
    """Crown radius at height fraction t, a radians from a face centre."""
    c = HALF - R
    a = abs(a)
    flat = HALF / cos(a)
    if HALF * tan(a) > FLAT:
        d = c * (cos(a) + sin(a))
        flat = d + (d * d - 2 * c * c + R * R) ** 0.5
    round_ = min(1, t * 1.25)
    return (flat * (1 - round_) + HALF * round_) * (1 - 0.38 * t ** 3.1)


def crown(m):
    """Four petals of mesh curve in to a circular rim, split at the corners."""
    rng = Random(429)
    rows, cols = (11, 14) if m.detail else (6, 5)
    base = atan2(FLAT, HALF)

    def reach(t):
        return base + (pi / 4 - base) * min(1, t / 0.98) ** 2.7

    def at(k, u, t, inset=0.0):
        a = u * reach(t)
        r = rim(t, a) - inset
        b = -pi / 2 + k * pi / 2 + a
        return (r * cos(b), r * sin(b), DECK + (TOP - DECK) * t)

    for k in range(4):
        for j in range(rows):
            t, v = j / rows, (j + 1) / rows
            for i in range(cols):
                u, w = 2 * i / cols - 1, 2 * (i + 1) / cols - 1
                climb = 0.3 + 0.14 * sin(5 * u + 2 * k) + 0.09 * sin(13 * u + k)
                tint = GREENS[(i // 3 + j // 2) % 4] if t < climb else rng.choice(REDS)
                m.quad(at(k, u, t), at(k, w, t), at(k, w, v), at(k, u, v), tint)
        # The mesh is seen from inside through the open top and corners.
        n = 4 if m.detail else 3
        for j in range(rows):
            t, v = j / rows, (j + 1) / rows
            for i in range(n):
                u, w = 2 * i / n - 1, 2 * (i + 1) / n - 1
                m.quad(at(k, w, t, .3), at(k, u, t, .3), at(k, u, v, .3),
                       at(k, w, v, .3), "8a3234" if (i + j) % 2 else "9b3d3a")
        # Trussed ties cross the pointed opening on each corner.
        ties = (0.16, 0.32, 0.48, 0.64, 0.8) if m.detail else (0.22, 0.46, 0.7)
        last = None
        for t in ties:
            a, b = at(k, 1, t, 0.5), at((k + 1) % 4, -1, t, 0.5)
            m.beam(a, b, 0.2, STEEL, 3)
            if m.detail:
                low = tuple(q - (1.5 if i == 2 else 0) for i, q in enumerate(b))
                m.beam((a[0], a[1], a[2] - 1.5), low, 0.15, STEEL, 3)
                mid = tuple((p + q) / 2 for p, q in zip(a, b))
                m.beam((a[0], a[1], a[2] - 1.5), mid, 0.12, STEEL, 3)
                m.beam(low, mid, 0.12, STEEL, 3)
                if last:
                    m.beam(last[0], b, 0.1, STEEL, 3)
            last = a, b
    # Continuous hoops: one low walkway canopy and the upper rim.
    n = 24 if m.detail else 12
    for t, inset, r in ((0.36, 2.2, 0.42), (1, 0.12, 0.3)):
        pts = []
        for i in range(n):
            a = 2 * pi * i / n
            f = (a + pi / 4) % (pi / 2) - pi / 4
            q = rim(t, f) - inset
            z = DECK + (TOP - DECK) * t - (r if t == 1 else 0)
            pts.append((q * cos(a), q * sin(a), z))
        m.rail(pts, r, STEEL, 3, True)


def roof(m):
    """Level 27 deck. The two pools, planting and core tops are estimated."""
    m.cap(outline(3, -0.2), DECK + 0.1, pavers("b3a184"))
    for x in (-6.5, 6.5):
        m.box(x, -2, DECK + 0.1, 4.2, 17, 0.5, water("4aa3b5"))
    m.box(0, 10.5, DECK + 0.1, 15, 4.2, 4.1, "9b9c98", top="b9b7ae")
    m.box(0, -13.5, DECK + 0.1, 14, 2.6, 1.3, GREENS[2])
    for k in range(4):
        x, y = spin(k, 12.6, -12.6)
        m.column(x, y, DECK, 4.7, 7.2, "777a7d", 14 if m.detail else 8, cap="696c6e")
        for i in range(3 if m.detail else 0):
            a = radians(-78 + 33 * i)
            c = HALF - R
            u, v = spin(k, c + 6.6 * cos(a), -c + 6.6 * sin(a))
            m.dome(u, v, DECK + 1, 1.5, 1.9, GREENS[i % 4], 7, 3)
    m.light(0, -3, DECK + 5, 17, "ffb884")


def ground(m):
    m.box(0, 0, 0.02, 44.4, 44.4, 0.08, pavers("b9b3a8"))
    m.box(0, 0, 0.1, 31, 31, SKIRT - 0.1, glass("3a4a55"), top=False, bottom=False)
    for k in range(4):
        wall = m.wall(spin(k, -15.5, -15.5), spin(k, 15.5, -15.5))
        for s in (6, 11, 20) if k != 3 else (9, 23):
            wall.panel(s, 0.5, 3.4, 3.7, warm("9b8a70"), 0.06)
        for s in (-13, 0, 13):
            x, y = spin(k, s, -18.6)
            m.box(x, y, 0.1, 1.1, 1.1, SKIRT - 0.1, "84827e", top=False, bottom=False)
        # Planting buffer, left open at the middle for arrivals.
        for s in (-15.2, 15.2):
            x, y = spin(k, s, -21.35)
            m.box(x, y, 0.1, 11, 1.5, 0.75, GREENS[2], angle=k * pi / 2)
            for d in (-3.4, 3.2):
                x, y = spin(k, s + d, -21.35)
                m.tree(x, y, 0.1, 7.4 + (s * d) % 1.7, "oak")
    m.light(0, -18.5, 4.4, 9, "ffcc94")
    m.light(0, 18.5, 4.4, 9, "ffcc94")


def build(m):
    ground(m)
    sleeve(m)
    for k in range(4):
        for (z0, z1), what in FACES[k]:
            if what == "rooms":
                rooms(m, k, z0, z1, 6 if z0 != G2[0] else 8)
    terrace(m, 0, *G2, 8, "garden")
    terrace(m, 2, *G1, 6, "office")
    terrace(m, 2, *G3, 6, "pool")
    # Blank fascias where the real tower carries its name.
    for k in (0, 1):
        wall = m.wall(spin(k, -FLAT, -HALF), spin(k, FLAT, -HALF))
        wall.box(FLAT, G3[1] + 1.1, 15, 0.35, 2.8, "a83a36", 0.1)
    crown(m)
    roof(m)
