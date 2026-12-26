"""Escala, a 2009 condominium tower on Fourth Avenue at Virginia Street, Seattle.

Fourth Avenue lies on the negative Y side and Virginia Street on negative X.
"""
from math import cos, pi, sin
from art import ashlar, glass, metal, silvered, warm

MASK = [[-24.6, -16.5], [24.6, -16.5], [39.4, -16.5], [39.4, 16.2], [-24.6, 16.2],
        [-29.2, 11.8], [-32.2, 5], [-32.6, 0], [-32.2, -5], [-29.2, -11.8]]
PLACE = dict(name="Escala", at=[-122.339337494, 47.613014658], angle=-41.3,
             group="tower", view=[0, 0, 47, 17.35, 60, 16], detail=54,
             replace=[MASK],
             lot=dict(ground=[-34.2, -18, 40, 16.9], surface="plaza"))

STONE = ashlar("ded8ca")
TRIM = "f0ece2"
WHITE = "e9ebe8"
PANEL = metal("ccd1d2")
SLAB = "9ca7ab"
RAIL = metal("4b5a62")
TEAL = glass("2b6d70")
NAVY = glass("243f5c")
PALE = silvered("5b9d9a")
BLUE = silvered("416d8b")
DARK = glass("25333b")
SPANDREL = metal("234c52")
NIGHTBLUE = metal("1c3047")
AWNING = "93aaa6"
ROOF = "c3c5c0"
UNIT = metal("a3abad")
LAMP = warm("5b7a78")
SHOP = warm("8a8069")

BASE, FLOORS, ROOFTOP, CROWN = 10.75, 28, 100.45, 107.9
STEP = 3.172


def level(f):
    return BASE + f * STEP


def mirror(path, sx, sy):
    """Reflect an open path. The result always runs counterclockwise."""
    out = [(x * sx, y * sy) for x, y in path]
    return out if sx * sy > 0 else out[::-1]


def quadrants(front):
    """Close a path, given from the front centre to the end, over both axes."""
    ring = front + mirror(front, 1, -1) + mirror(front, -1, -1) + mirror(front, -1, 1)
    return [p for i, p in enumerate(ring) if p != ring[i - 1]]


# One quarter of each outline, from the front centre round to the end wall.
GLAZING = [(6.8, -13), (13.9, -13), (13.9, -16.4), (24.4, -16.4), (24.9, -13.2),
           (27.3, -10.8), (27.3, -7.4), (31.3, -7.4), (32.2, -3.8), (32.45, 0)]
CORNICE = [(6.8, -13), (13.9, -13), (13.9, -16.6), (25.2, -16.6), (27.2, -14.7),
           (29.2, -12), (31.2, -7.8), (32.4, -3.9), (32.8, 0)]
WRAP = [(24.4, -16.55), (25.2, -16.55), (27.2, -14.7), (29.2, -12), (31.35, -7.4)]
SHORT = [(24.4, -16.5), (25.8, -16.1), (27.5, -14.1), (28.3, -12), (28.3, -7.4)]

# Back along the glass, from the end wall to the front.
BEHIND = [(27.3, -7.4), (27.3, -10.8), (24.9, -13.2)]


def bow(n, out=0):
    """The shallow central bay, west to east. It projects 3.5 m at the middle."""
    return [(-6.8 + 13.6 * i / n, -13.4 - out - 3.1 * sin(pi * i / n))
            for i in range(n + 1)]


def strip(m, path, z, h, tint):
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, z + h), (*a, z + h), tint)


def balcony(m, path, wall, z, h, edge):
    """A thin floor plate and rail. `wall` leads back along the glass."""
    strip(m, path, z - h, h, edge)
    if m.detail:
        plate = path + wall
        m.cap(plate, z, SLAB)
        m.cap(plate[::-1], z - h, SLAB)
        strip(m, path, z + .72, .3, RAIL)


def rooms(m, face, n, tint, seed, pale, first=0):
    """Mullions and rooms. The same few rooms are lit in both versions."""
    w = face.length / n
    for f in range(first, FLOORS):
        z = level(f)
        for i in range(n):
            k = (f * f * 7 + f * 13 + i * 29 + seed * 17 + i * f * 5) % 41
            if k < 4:
                face.panel(w * (i + .5), z + .62, w - .3, 2.2, LAMP, .07)
            elif m.detail and k % 5 == 0:
                face.panel(w * (i + .5), z + .62, w - .3, 2.2, pale, .06)
        if m.detail:
            face.panel(face.length / 2, z - .22, face.length, .6, tint, .04)
    if m.detail:
        for i in range(n + 1):
            face.panel(min(max(w * i, .06), face.length - .06), level(first), .12,
                       ROOFTOP - level(first), RAIL, .1)


def tower(m):
    ring = quadrants(GLAZING)
    # Match each wall to a colour, from its own direction and position.
    for j, face in enumerate(m.walls(ring)):
        (ax, ay), (bx, by) = face.a, face.b
        recess = max(abs(ay), abs(by)) < 13.1 and abs(ay) == abs(by) == 13
        body = NAVY if recess else TEAL
        m.quad((*face.a, BASE - .4), (*face.b, BASE - .4), (*face.b, ROOFTOP), (*face.a, ROOFTOP), body)
        middle = recess and abs(ax) < 7 and abs(bx) < 7
        if face.length < 2.6:
            continue
        n = 4 if middle else max(1, round(face.length / 2.6))
        rooms(m, face, n, NIGHTBLUE if recess else SPANDREL, j, BLUE if recess else PALE)
    roof = quadrants(CORNICE)
    m.prism(roof, ROOFTOP - .55, ROOFTOP, WHITE, cap=ROOF, bottom=True)
    # The rim stands just above the roof membrane, seen from both sides.
    strip(m, roof + roof[:1], ROOFTOP, .42, WHITE)
    if m.detail:
        inner = [(x * .987, y * .975) for x, y in roof]
        strip(m, (inner + inner[:1])[::-1], ROOFTOP, .42, WHITE)
        for a, b, c, d in zip(roof, roof[1:] + roof[:1], inner[1:] + inner[:1], inner):
            m.quad((*a, ROOFTOP + .42), (*b, ROOFTOP + .42), (*c, ROOFTOP + .42), (*d, ROOFTOP + .42), WHITE)


def balconies(m):
    arc = bow(8 if m.detail else 5)
    for f in range(FLOORS):
        z = level(f)
        for s in (1, -1):
            balcony(m, mirror(arc, s, s), mirror([(6.8, -13), (-6.8, -13)], s, s), z, .42, WHITE)
        # The top eight homes on each corner have broad white wraparound decks.
        high = f >= 20
        for sx in (1, -1):
            for sy in (1, -1):
                balcony(m, mirror(WRAP if high else SHORT, sx, sy), mirror(BEHIND, sx, sy), z, .5 if high else .34,
                        WHITE if high else SLAB)
    for sx in (-1, 1):
        for sy in (-1, 1):
            m.box(sx * 6.95, sy * 13.75, BASE, .55, 1.7, ROOFTOP - BASE, WHITE, top=False, bottom=False)
            # Slender fins mark the ends of the flat glass wings.
            m.box(sx * 24.35, sy * 16.4, BASE, .3, .5, ROOFTOP - .5 - BASE, WHITE, top=False, bottom=False)
            # Pale masonry climbs the first floors beside the central bay.
            inner, outer = sorted((sx * 7.25, sx * 10.6))
            wall = m.wall((inner, -13), (outer, -13)) if sy < 0 else m.wall((outer, 13), (inner, 13))
            top = level(8) - .3
            wall.box(wall.length / 2, BASE, wall.length, .5, top - BASE, STONE, .1)
            for f in range(8):
                for u in (.95, 2.4):
                    wall.panel(u, level(f) + .55, 1.05, 2, DARK, .4)
            if m.detail:
                wall.box(wall.length / 2, top, wall.length + .2, .7, .3, TRIM, .1)


def crown(m):
    front = bow(8 if m.detail else 5)
    ring = front + mirror(front, -1, -1)
    inner = [(x * .94, y * .972) for x, y in ring]
    z = ROOFTOP
    strip(m, ring + ring[:1], z, CROWN - z, PANEL)
    strip(m, (inner + inner[:1])[::-1], z, CROWN - z, PANEL)
    for a, b, c, d in zip(ring, ring[1:] + ring[:1], inner[1:] + inner[:1], inner):
        m.quad((*a, CROWN), (*b, CROWN), (*c, CROWN), (*d, CROWN), WHITE)
    if m.detail:
        for path in (front, mirror(front, -1, -1)):
            for k in range(5):
                strip(m, [(x * 1.006, y * 1.004) for x, y in path], z + 1.1 + k * 1.35, .12, UNIT)
            m.wall(path[3], path[5]).box(1.7, z + .1, .75, .4, CROWN - z - .1, WHITE, .12)
    # Machine rooms and the lift overrun, which is the highest point.
    m.box(0, -1.65, z, 4.4, 7.3, 8.95, WHITE, top=ROOF, bottom=False)
    m.box(0, 10, z, 12.3, 8.2, 3.9, PANEL, top=ROOF, bottom=False)
    for s in (-1, 1):
        m.box(s * 4.35, -.1, z, 3.9, 4.2, 3.15, UNIT, bottom=False)
        m.box(s * 9.75, -.05, z, 5.4, 9.1, 6.4, WHITE, top=ROOF, bottom=False)
        m.box(s * 16.1, 0, z, 7.3, 3.6, 4, WHITE, top=UNIT, bottom=False)
        m.box(s * 21.5, 0, z, 3.4, 5.3, 1.75, WHITE, top=UNIT, bottom=False)
        m.box(s * 15.1, 0, z, 5.2, 9.6, 1.85, WHITE, top=ROOF, bottom=False)
        for t in (-1, 1):
            m.box(s * 13.4, t * 6.95, z, 4.7, 4.3, .95, WHITE, top=UNIT, bottom=False)
            if m.detail:
                for u in (-1, 1):
                    m.column(s * 13.4 + u * 1.05, t * 7.2, z + .95, .62, .75, UNIT, 8, cap=RAIL)
        if m.detail:
            m.column(s * 15.2, 3.3, z + 1.85, .7, .8, UNIT, 8, cap=RAIL)
            m.column(s * 15.2, -3.3, z + 1.85, .7, .8, UNIT, 8, cap=RAIL)
    # Two cooling units behind the Fourth Avenue screen.
    for x in (-1.5, 2.7):
        m.box(x, -10.7, z, 2.5, 4.3, 4.45, UNIT, bottom=False)
        if m.detail:
            m.column(x, -10.7, z + 4.45, 1.05, .22, WHITE, 12, cap=RAIL)
    m.box(-4.6, -8, z, 2.6, 5, 3.2, UNIT, bottom=False)
    if m.detail:
        m.box(-4, 8, z + 3.9, 3, 2.8, 2.3, WHITE, top=UNIT, bottom=False)
        for s in (-1, 1):
            m.beam((-6.3, s * 11.4, CROWN - .5), (-1.8, s * 16, CROWN - .5), .13, WHITE, 4)
            m.beam((6.3, s * 11.4, CROWN - .5), (1.8, s * 16, CROWN - .5), .13, WHITE, 4)
        for y in (-6.4, 3.7):
            m.beam((-6.3, y, CROWN - .5), (6.3, y, CROWN - .5), .13, WHITE, 4)


def podium(m):
    # Fourth Avenue sweeps in beside the round entrance. The alley side is full.
    sweep = [(7, -13.7), (10.4, -14), (12.6, -15), (13.9, -16.8)]
    corner = [(25.2, -16.8), (27.4, -14.8), (29.4, -12), (31.4, -7.8), (32.6, -3.9), (33, 0)]
    right = sweep + corner + mirror(corner, 1, -1)
    ring = right + mirror(right, -1, 1)
    ring = [p for i, p in enumerate(ring) if p != ring[i - 1]]
    m.prism(ring, -.3, BASE - .5, STONE, cap=False)
    lip = [(x * 1.007, y * 1.014) for x, y in ring]
    m.prism(lip, BASE - .5, BASE + .35, TRIM, cap=SLAB)
    for j, face in enumerate(m.walls(ring)):
        if abs(face.a[0]) <= 7.1 and abs(face.b[0]) <= 7.1:
            continue
        if face.a[1] > 16 and face.b[1] > 16:
            # The alley side has plain service doors and high windows.
            for i in range(9):
                s = face.length * (i + .5) / 9
                face.panel(s, 5.6, 2.9, 2.7, DARK)
                if i in (2, 3, 6):
                    face.panel(s, .1, 3.9, 3.6, UNIT)
            continue
        n = max(1, round(face.length / 3.7))
        w = face.length / n
        for i in range(n):
            s = w * (i + .5)
            shop = (i * 3 + j) % 4 != 1
            face.panel(s, .5, w - .85, 3.1, SHOP if shop else DARK, .06)
            face.panel(s, 5.3, w - .85, 3.2, DARK, .06)
            if m.detail:
                face.panel(s, 6.85, w - .85, .13, TRIM, .1)
                face.panel(s, .5, .12, 3.1, RAIL, .1)
                face.panel(s, 5.3, .12, 3.2, TRIM, .1)
                face.box(s, 8.75, w - .5, .4, .28, TRIM, .1)
        if m.detail:
            face.panel(face.length / 2, 4.45, face.length, .35, TRIM, .09)
    entrance(m)
    # Thin glass awnings along Virginia Street and beside the entrance.
    side = mirror(corner[2:], -1, -1) + mirror(corner[2:], -1, 1)[1:]
    outer = [(x * 1.055, y * 1.04) for x, y in side]
    awning(m, side, outer, 3.35, 3.05)
    for a, b in ((-24.8, -15.2), (15.2, 24.8), (27.6, 38.8)):
        awning(m, [(a, -16.8), (b, -16.8)], [(a, -18.7), (b, -18.7)], 3.95, 3.6)


def awning(m, back, front, z, low):
    for (a, b), (c, d) in zip(zip(back, back[1:]), zip(front, front[1:])):
        m.quad((*a, z), (*c, low), (*d, low), (*b, z), AWNING)
    strip(m, front, low - .1, .2, RAIL)
    if m.detail:
        for a, c in zip(back, front):
            m.beam((*a, z), (*c, low), .07, RAIL, 4)


def entrance(m):
    n = 8 if m.detail else 5
    arc = bow(n)
    strip(m, arc, -.3, 4.9, warm("a08d6c"))
    strip(m, arc, 4.6, 4.5, DARK)
    strip(m, bow(n, .12), 9.1, 1.65, STONE)
    m.cap(bow(n, .12), BASE, SLAB)
    canopy = [(x * 1.13, y - 3.4 + abs(x) * .13) for x, y in arc]
    awning(m, arc, canopy, 5.35, 4.5)
    if m.detail:
        for x, y in arc:
            m.column(x, y - .12, 0, .3, 8.5, TRIM, 8, .25, cap=False)
            # A plain flared capital suggests the classical order.
            m.column(x, y - .12, 8.5, .26, .6, TRIM, 8, .48)
        for z in (6.1, 7.6):
            strip(m, bow(n, .05), z, .13, TRIM)
    m.light(0, -19, 1.5, 10, "ffc983")
    m.light(-20, -18.3, 1.5, 7, "ffc27a")
    m.light(20, -18.3, 1.5, 7, "ffc27a")
    m.light(-34.2, 0, 1.5, 8, "ffc27a")


def courtyard(m):
    """The raised garden between the tower and the older block next door."""
    m.box(35.5, 0, -.3, 8.6, 28, 6.2, STONE, top="b9b2a4", bottom=False)
    m.box(33.1, -15.4, -.3, 13.4, 2.8, 11.1, STONE, top=TRIM, bottom=False)
    m.box(35.3, 15.2, -.3, 9, 3, 9.2, STONE, top=ROOF, bottom=False)
    front = m.wall((27.2, -16.8), (39.8, -16.8))
    for i in range(3):
        s = 2.3 + i * 4
        front.panel(s, .5, 3.1, 3.1, SHOP if i != 1 else DARK, .06)
        front.panel(s, 5.3, 3.1, 3.2, DARK, .06)
        if m.detail:
            front.panel(s, 6.85, 3.1, .13, TRIM, .1)
            front.panel(s, .5, .12, 3.1, RAIL, .1)
    if m.detail:
        front.panel(6.3, 4.45, 12.6, .35, TRIM, .09)
        front.box(6.3, BASE - .5, 12.6, .5, .4, TRIM, .1)
        m.box(37.4, -11.2, 5.9, 3.4, 2.6, .6, STONE, top="59764d", bottom=False)
        m.box(37, 10.9, 5.9, 4, 3, .6, STONE, top="59764d", bottom=False)
        m.tree(37, 10.9, 6.4, 3.8)
        m.tree(37.6, -11.2, 6.4, 3)
    m.light(36, -9.5, 6.5, 5, "ffc27a")
    # Stretched canopy with scalloped edges.
    n = 6 if m.detail else 3
    near, far = [], []
    for i in range(n + 1):
        t = i / n
        dip = sin(pi * t)
        near.append((32.6 + .7 * dip, -7.2 + 14.4 * t, 10.75))
        far.append((39.6 - 1.5 * dip, -11.4 + 20 * t, 9.7 + .35 * dip))
    for a, b, c, d in zip(near, far, far[1:], near[1:]):
        m.quad(a, b, c, d, "f1ede4")
        m.quad(*[(x, y, z - .06) for x, y, z in (d, c, b, a)], "e4ded2")


def build(m):
    podium(m)
    courtyard(m)
    tower(m)
    balconies(m)
    crown(m)
