"""National Hotel, 1677 Collins Avenue, Miami Beach. Roy F. France, 1940.

The origin is on the dome axis. Collins Avenue is on the negative Y side, so
+X points south and +Y points to the ocean. Tiers follow the 2024 federal lidar.
"""
from math import cos, pi, sin
from zlib import crc32

from art import (glass, metal, pavers, rectangle, warm, washed, water)

SKEW = -.009                       # the cabana wing turns half a degree off the tower


def wing(u, y):
    return u + SKEW * (y - 42), y


PLACE = dict(
    name="National Hotel",
    at=[-80.129464156, 25.791834657],
    angle=-88.88,
    group="attraction",
    view=[1, 12, 20, 19.05, 61, 58],
    detail=70,
    replace=[[(-13.9, -4.05), (13.9, -4.05), (13.9, 39.6), (-13.9, 39.6)],
             [(-13.9, 39.6), (-6.6, 39.6), (-4.3, 41.9), wing(-4.25, 101.2),
              wing(-12.9, 101.2), wing(-14.85, 99), (-14.85, 41.9)]],
    lot=dict(ground=[(-14.8, -20.8), (14.6, -25.5), (14.6, 109.8), (-7, 109.8), (-7, 103),
                     (-16, 103), (-16, 38), (-14.8, 38)], surface="plaza"),
)

CREAM = "ebe2d0"
SHADE = "d3c7b3"                   # the tan center between the two wings
TRIM = "f4eee2"
LEDGE = "c5b9a6"
WINE = "762f30"
WHITE = "f3f2ec"
ROOF = "d9d6cd"
PALE = "dfe0dc"
GREY = "a9aba8"
FRAME = "e3e6e4"
PANE = glass("33434d")
LAMP = warm("3b4a54")              # the same pane by day, lit at night
IRON = metal("8d9496")

FLOOR = 3.1                        # eleven rows share the measured 35.6 m
FIRST = 2.5
SILL = [FIRST + FLOOR * k for k in range(11)]
HIGH = 1.45
TOP, CREST = 35.6, 35.95
PYLON, CROWN = 41.4, 42.05


def occupied(face, bay, floor):
    return crc32(bytes([101, 0, face, bay, floor])) % 100 < 24


def sash(m, w, s, z, width, h=HIGH, on=False, across=2, up=3):
    """A steel-style window with pale bars, set just proud of its wall."""
    if m.detail:
        w.panel(s, z - .07, width + .14, h + .14, FRAME, .04)
    w.panel(s, z, width, h, LAMP if on else PANE, .08)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .09, h, FRAME, .11)
        for i in range(1, up):
            w.panel(s, z + h * i / up - .025, width, .05, FRAME, .115)


def corner(m, front, side, s, t, face, bay, wide, turn, floors):
    """One stack of windows that wraps a corner, with ledged spandrels."""
    for k in floors:
        z, on = SILL[k], occupied(face, bay, k)
        sash(m, front, s, z, wide, on=on)
        sash(m, side, t, z, turn, on=on, across=1 if turn < 1 else 2)
        if m.detail:
            front.box(s, z - .32, wide + .1, .16, .16, TRIM, .06)
            front.panel(s, z - .4, wide + .1, .08, LEDGE, .05)
            side.box(t, z - .32, turn + .1, .16, .16, TRIM, .06)


def tower(m):
    # One H-shaped shell. The front center sits a metre behind the two wings.
    ring = [(-13.9, -4.05), (-5.35, -4.05), (-5.35, -3.05), (5.35, -3.05), (5.35, -4.05),
            (13.9, -4.05), (13.9, 14.3), (-13.9, 14.3)]
    for i, w in enumerate(m.walls(ring)):
        a, b = w.a, w.b
        m.quad((*a, 0), (*b, 0), (*b, CREST), (*a, CREST), SHADE if i == 2 else CREAM)
    m.cap(ring, TOP, ROOF)
    lip = .28
    for x, y, wide, deep in [(-9.62, -3.91, 8.55, lip), (9.62, -3.91, 8.55, lip), (0, 14.16, 27.8, lip),
                             (-13.76, 5.12, lip, 17.8), (13.76, 5.12, lip, 17.8)]:
        m.box(x, y, TOP, wide, deep, CREST - TOP, CREAM, bottom=False)

    north, inner_n, center, inner_s, south, right, back, left = m.walls(ring)
    high = range(11)
    # Outer and inner corner stacks on both street wings.
    corner(m, north, left, 1.2, 18.35 - 1.05, 0, 0, 2.0, 1.7, high)
    corner(m, north, inner_n, 8.55 - 1.12, .5, 0, 1, 1.9, .7, high)
    corner(m, south, inner_s, 1.12, .5, 0, 2, 1.9, .7, high)
    corner(m, south, right, 8.55 - 1.2, 1.05, 0, 3, 2.0, 1.7, high)
    # Plain panels with a wine-colored drop and a blank plaque.
    for w, s in ((north, 4.25), (south, 4.3)):
        w.panel(s, 32.5, .46, 1.75, WINE, .06)
        plaque = [(.36, 0), (.62, .3), (.62, 1.0), (.36, 1.3), (-.36, 1.3), (-.62, 1.0), (-.62, .3), (-.36, 0)]
        if m.detail:
            for p, q in zip(plaque, plaque[1:] + plaque[:1]):
                m.tri(w.pt(s, 31.95, .12), w.pt(s + p[0], 31.3 + p[1], .12), w.pt(s + q[0], 31.3 + q[1], .12), TRIM)
            w.panel(s, 31.62, .6, .66, "a5594d", .15)
        else:
            w.panel(s, 31.3, 1.1, 1.3, "c9a08f", .08)

    # Recessed center: three window stacks and a striped middle bay.
    mid = center.length / 2
    for k in range(2, 11):
        for bay, s in enumerate((mid - 3.85, mid, mid + 3.85)):
            sash(m, center, s, SILL[k], 1.95, on=occupied(1, bay, k))
        z = SILL[k] - FLOOR + HIGH
        center.panel(mid, z + .1, 2.0, FLOOR - HIGH - .2, TRIM, .05)
        center.panel(mid, z + .1, .4, FLOOR - HIGH - .2, WINE, .09)
        if m.detail:
            for t in (-.66, .66):
                center.panel(mid + t, z + .1, .13, FLOOR - HIGH - .2, WINE, .09)
    for t in (-3.85, 3.85):
        center.box(mid + t, SILL[10] - .72, 2.9, .75, .5, TRIM, .38)
        if m.detail:
            center.box(mid + t, SILL[10] - .9, 2.4, .5, .18, LEDGE, .25)

    # Ocean face, above the low rear block.
    for k in range(2, 11):
        for bay, x in enumerate((-12.6, -7.9, -4.05, 0, 4.05, 7.9, 12.6)):
            sash(m, back, 13.9 - x, SILL[k], 2.2 if abs(x) > 12 else 1.75, on=occupied(2, bay, k))
        for w, s, bay in ((left, 1.05, 0), (right, 18.35 - 1.05, 6)):
            sash(m, w, s, SILL[k], 1.7, on=occupied(2, bay, k))
        for w, spots, face in ((left, (7.1, 11.3), 3), (right, (5.0, 10.4, 13.2), 4)):
            for bay, s in enumerate(spots):
                sash(m, w, s, SILL[k] + .2, .75, 1.1, occupied(face, bay, k), 1, 2)


def flutes(m, w, z, h, pitch, tint=SHADE):
    if m.detail:
        n = round(w.length / pitch)
        w.row(n, z, h, pitch * .42, tint, out=.05)


def pylon(m):
    ring = rectangle(0, 1.1, 12.15, 8.3)
    m.prism(ring, TOP, CROWN, CREAM, cap=False)
    # Its street face continues the tan center wall without a joint.
    m.quad((-6.075, -3.06, TOP), (6.075, -3.06, TOP), (6.075, -3.06, CROWN), (-6.075, -3.06, CROWN), SHADE)
    m.cap(ring, PYLON, ROOF)
    for x, y, w, d in ((0, -3.0, 12.2, .18), (0, 5.2, 12.2, .18), (-6.03, 1.1, .18, 8.02), (6.03, 1.1, .18, 8.02)):
        m.box(x, y, CROWN - .02, w, d, .14, WINE)
    for i, w in enumerate(m.walls(ring)):
        w.panel(w.length / 2, CROWN - .95, w.length, .93, TRIM, .03)
        flutes(m, w, CROWN - .95, .93, .42)
    front = m.wall((-6.075, -3.06), (6.075, -3.06))
    for t in (-3.85, 3.85):
        front.panel(6.075 + t, SILL[10] + HIGH + .25, .22, 41 - SILL[10] - HIGH - .25, WINE, .05)

    # Fluted half-round, stepped down on each side against the belfry.
    n, r, y = (18 if m.detail else 8), 1.3, -3.0
    def rim(i, radius):
        a = pi + pi * i / n
        return radius * cos(a), y + radius * sin(a)
    for i in range(n):
        tint = SHADE if i % 2 and m.detail else TRIM
        a, b, c, d = rim(i, r), rim(i + 1, r), rim(i, r * .72), rim(i + 1, r * .72)
        m.quad((*a, 37.3), (*b, 37.3), (*b, 43.7), (*a, 43.7), tint)
        m.quad((*c, 36.75), (*d, 36.75), (*b, 37.3), (*a, 37.3), LEDGE)
    m.cap([rim(i, r) for i in range(n + 1)], 43.7, TRIM)
    m.cap([rim(i, r * .72) for i in range(n + 1)][::-1], 36.75, LEDGE)
    for side in (-1, 1):
        m.box(side * 1.95, -2.98, 40.9, 1.3, .75, 2.2, TRIM)
        if m.detail:
            w = m.wall((side * 1.95 - .65, -3.355), (side * 1.95 + .65, -3.355))
            flutes(m, w, 40.9, 2.2, .32)

    # The empty sign frame that carries no lettering.
    m.wire((-3.9, -4.7, 39.2), (3.9, -4.7, 39.2), .06, IRON)
    m.wire((-3.9, -4.7, 40.1), (3.9, -4.7, 40.1), .05, IRON)
    if m.detail:
        for x in (-3.9, -2.6, 2.6, 3.9):
            m.wire((x, -4.7, 39.2), (x, -4.7, 40.1), .04, IRON)
            m.wire((x, -4.7, 39.2), (x, -3.06, 38.4), .04, IRON)
            m.wire((x, -4.7, 39.2), (x, -3.06, 39.2), .04, IRON)


def belfry(m):
    def quarter(i, points):
        c, s = ((1, 0), (0, 1), (-1, 0), (0, -1))[i]
        return [(x * c - y * s, x * s + y * c) for x, y in points]

    h, cut, gap, t = 2.55, .5, .85, .42
    octagon = [p for i in range(4) for p in quarter(i, [(-h + cut, -h), (h - cut, -h)])]
    m.prism(octagon, PYLON, 43.3, CREAM, cap="8f8779")
    pier = [(gap, -h), (h - cut, -h), (h, -h + cut), (h, -gap), (h - t, -gap), (h - t, -h + t), (gap, -h + t)]
    for i in range(4):
        m.prism(quarter(i, pier), 43.3, 46.7, CREAM, cap=False)
        if m.detail:
            for side in (-1, 1):
                x = side * (gap - .14)
                corbel = quarter(i, [(x - .16, -h - .04), (x + .16, -h - .04), (x + .16, -h + t), (x - .16, -h + t)])
                m.prism(corbel, 46.2, 46.7, LEDGE, bottom=True)
    m.prism(octagon, 46.7, 48.4, CREAM, cap=False)
    m.cap(octagon[::-1], 46.7, "a39a8a")
    m.cap(octagon, 48.2, ROOF)
    for i in range(4):
        a, b = quarter(i, [(-h + cut, -h), (h - cut, -h)])
        w = m.wall(a, b)
        w.panel(w.length / 2, 47.55, w.length, .85, TRIM, .04)
        flutes(m, w, 47.55, .85, .36)
    m.column(0, 0, 48.2, 2.12, .7, "b9bcbd", 24 if m.detail else 14, cap=False)
    m.dome(0, 0, 48.9, 2.12, 2.1, "ced2d4", 24 if m.detail else 14, 7 if m.detail else 4)
    # Lidar misses the thin staff. Its height is estimated from photographs.
    m.beam((0, 0, 50.9), (0, 0, 55), .055 if m.detail else .08, WHITE, 5 if m.detail else 3, .03)
    if m.detail:
        m.ellipsoid(0, 0, 55, .13, .13, .13, "ced2d4", 6, 4)


def rooftop(m):
    m.box(11.35, 6.25, TOP, 5.0, 6.1, 3.95, CREAM, top=PALE, bottom=False)
    m.box(11.35, 2.88, TOP, 5.0, .64, 2.6, CREAM, top=PALE, bottom=False)
    m.box(-11.45, 4.7, TOP, 4.9, 4.8, 2.7, CREAM, top=PALE, bottom=False)
    m.box(-11.45, 9.4, TOP, 4.9, .4, 2.6, CREAM, bottom=False)
    m.box(3.3, 5.95, TOP, 5.4, 1.4, 2.1, CREAM, top=PALE, bottom=False)
    m.box(14.25, 3.5, 0, .7, 1.9, 38.2, CREAM, bottom=False)       # south wall riser
    n = 20 if m.detail else 10
    m.column(11.35, 6.25, TOP + 3.95, 2.1, .28, GREY, n, cap="54595a")
    m.column(11.35, 6.25, TOP + 4.23, .45, .1, GREY, 8)
    if m.detail:
        for i in range(6):
            a = pi * i / 3
            m.beam((11.35, 6.25, TOP + 4.27), (11.35 + 1.95 * cos(a), 6.25 + 1.95 * sin(a), TOP + 4.27), .1, GREY, 3)
        m.box(-8.1, 1.15, TOP, 3.2, .7, 1.9, GREY, bottom=False)
        m.box(-4.5, 9.2, TOP, 2.2, 1.4, 1.0, GREY, bottom=False)
        m.box(4.2, 9.6, TOP, 1.6, 1.6, .9, GREY, bottom=False)


def rear(m):
    """Lobby, dining room and terrace roofs behind the tower."""
    ring = [(-13.9, 14.3), (13.65, 14.3), (13.6, 39.6), (-14.05, 39.6)]
    faces = m.walls(ring)
    for i in (1, 2, 3):
        a, b = ring[i], ring[(i + 1) % 4]
        m.quad((*a, 0), (*b, 0), (*b, 5.8), (*a, 5.8), CREAM)
    m.cap(ring, 5.8, PALE)
    m.box(-8.35, 23.65, 5.8, 11.1, 18.7, 1.0, CREAM, top=PALE, bottom=False)
    m.box(5.4, 19.4, 5.8, 16.4, 10.2, 1.0, CREAM, top=PALE, bottom=False)
    m.box(.8, 31.3, 5.8, 7.2, 13.6, .45, CREAM, top=PALE, bottom=False)
    if m.detail:
        for x, y in ((-10, 20), (9, 18), (9, 31)):
            m.box(x, y, 6.8 if y < 24 else 5.8, 1.7, 1.2, .8, GREY, bottom=False)
    # Garden front of the dining room, estimated.
    for i, x in enumerate((-3.6, .2, 4.0, 7.8, 11.6)):
        sash(m, faces[2], 13.6 - x, .55, 2.9, 3.1, i in (1, 2), 3, 3)
    m.box(4.0, 40.3, 4.25, 19, 1.4, .22, WHITE)


def entrance(m):
    # Broad porch: a slab with a wine lip, four piers and a flight of steps.
    m.box(.12, -6.4, 0, 20.6, 6.65, 1.1, "cfc6b6", bottom=False)
    for i in range(6 if m.detail else 3):
        n = 6 if m.detail else 3
        h = 1.1 * (n - i) / (n + 1)
        m.box(0, -9.72 - .17 * 6 / n * (i + .5), 0, 10.2, .17 * 6 / n, h, "e4ddd0", bottom=False)
    m.box(.12, -6.68, 5.45, 21.3, 7.26, .36, WINE, top=WINE)
    m.box(.12, -6.55, 5.81, 20.3, 7.0, 1.24, CREAM, top=PALE, bottom=False)
    for x in (-8.9, -3.05, 3.3, 9.15):
        m.box(x, -9.35, 0, 1.0, .85, 5.45, CREAM, top=False, bottom=False)
        if m.detail:
            m.box(x, -9.79, 4.1, .74, .06, 1.1, WINE)
            m.box(x, -9.84, 4.32, .36, .05, .62, TRIM)
    # Lobby doors and side lights.
    porch = m.wall((-5.35, -3.05), (5.35, -3.05))
    for i, s in enumerate((1.4, 3.95, 6.75, 9.3)):
        sash(m, porch, s, 1.15, 2.1, 2.9, i in (1, 2), 2, 3)
    for x in (-6, 0, 6):
        m.light(x, -7.6, 1.6, 4.2, "ffc98a")
        if m.detail:
            m.quad((x - .3, -7.9, 5.43), (x - .3, -7.3, 5.43), (x + .3, -7.3, 5.43), (x + .3, -7.9, 5.43), warm("f3ddb6"))
    m.wire((-3.7, -9.95, 7.4), (3.7, -9.95, 7.4), .05, IRON)       # second blank sign rail
    if m.detail:
        for x in (-3.7, 0, 3.7):
            m.wire((x, -9.95, 7.04), (x, -9.95, 7.4), .04, IRON)
        for x in (-1.6, 1.6):
            m.wire((x, -9.7, 2.0), (x, -10.8, .95), .035, IRON)
            m.wire((x, -9.7, 1.1), (x, -9.7, 2.0), .035, IRON)
            m.wire((x, -10.8, .1), (x, -10.8, .95), .035, IRON)


def cabanas(m):
    """Four floors of nine rooms with balconies over the pool."""
    y0, y1, front, wall, back = 41.9, 101.2, -4.25, -6.15, -14.85
    ring = [wing(wall, y0), wing(wall, y1), wing(-12.9, y1), wing(-12.9, 99), wing(back, 99), wing(back, y0)]
    m.prism(ring, 0, 12.3, WHITE, cap=False)
    m.box(-10.18, 40.35, 0, 7.25, 3.1, 12.3, WHITE, top=False, bottom=False)
    roof = [(-13.8, 38.8), (-6.55, 38.8), (-6.55, y0), wing(front, y0), wing(front, y1), wing(-12.9, y1),
            wing(-12.9, 99), wing(back, 99), wing(back, y0), (-13.8, y0)]
    m.prism(roof, 12.2, 12.5, WHITE, cap=PALE, bottom=True)
    face = m.wall(wing(wall, y0), wing(wall, y1))
    edge = m.wall(wing(front, y0), wing(front, y1))
    bay = face.length / 9
    for k in range(4):
        z = 3.1 * k
        if k:
            face.box(face.length / 2, z - .1, face.length, 1.9, .26, WHITE, .95)
        for i in range(9):
            s = bay * (i + .5)
            on = occupied(5, i, k)
            face.panel(s - .75, z + .22, 3.6, 2.25, LAMP if on else PANE, .05)
            if m.detail:
                for t in (-1.35, -.15):
                    face.panel(s + t, z + .22, .08, 2.25, FRAME, .09)
                face.panel(s + 2.0, z + .2, .95, 2.15, "b9bcb9", .05)
            if k and (i + k) % 2:
                edge.panel(s, z + .16, bay - .3, .95, WHITE, .02)
                b = edge
                m.quad(b.pt(s + bay / 2 - .15, z + .16), b.pt(s - bay / 2 + .15, z + .16),
                       b.pt(s - bay / 2 + .15, z + 1.11), b.pt(s + bay / 2 - .15, z + 1.11), WHITE)
            elif k:
                for h in ((.4, .64, .88, 1.12) if m.detail else (.64, 1.12)):
                    m.wire(edge.pt(s - bay / 2, z + h), edge.pt(s + bay / 2, z + h), .025, IRON)
    for i in range(10):
        s = min(max(bay * i, .12), face.length - .12)
        face.box(s, 0, .14, 1.86, 12.2, WHITE if i in (0, 9) else "dfe6e6", .93, top=False)
    # Low scalloped crests above alternating rooms.
    n = 6 if m.detail else 3
    for i in range(0, 9, 2):
        for j in range(n):
            a, b = (bay * (i + q / n) for q in (j, j + 1))
            ha, hb = (12.5 + .62 * sin(pi * q / n) for q in (j, j + 1))
            m.quad(edge.pt(a, 12.4, .02), edge.pt(b, 12.4, .02), edge.pt(b, hb, .02), edge.pt(a, ha, .02), WHITE)
            m.quad(edge.pt(b, 12.4, .02), edge.pt(a, 12.4, .02), edge.pt(a, ha, .02), edge.pt(b, hb, .02), WHITE)
    # North corridor side, estimated.
    side = m.wall(wing(back, 99), wing(back, y0))
    for k in range(4):
        for i in range(9):
            side.panel(side.length * (i + .5) / 9, 3.1 * k + 1.1, 1.1, 1.1, PANE, .05)
    m.box(-9.2, 72, 12.5, 2.4, 2.4, .8, GREY, bottom=False)


def garden(m):
    # Paving, lawn and the long pool. All flat, a few centimetres above grade.
    brick, tan = pavers("a47d6c"), pavers("c7ab95")
    m.cap([(-12.6, -21.1), (14.0, -25.3), (14.0, -10.8), (-12.6, -10.8)], .04, brick)
    m.cap([(-3.4, 41), (14.2, 41), (14.2, 109.4), (-3.9, 109.4)], .04, tan)
    m.cap([(-3.5, 47), (-1.5, 47), (-1.6, 104), (-3.9, 104)], .07, "708d50")
    m.box(1.7, 78, 0, 4.7, 62.6, .1, "4d5357", bottom=False)
    m.quad((-.3, 47, .13), (3.7, 47, .13), (3.7, 109, .13), (-.3, 109, .13), water("3fa9b8"))
    # Planted island inside the curved drive, and beds beside the steps.
    n = 14 if m.detail else 8
    island = [(-7.0, -22.0), (0, -23.1), (7.2, -24.2)]
    island += [(.1 + 7.1 * cos(pi * i / n), -23.1 - .16 * 7.1 * cos(pi * i / n) + 4.1 * sin(pi * i / n)) for i in range(1, n)]
    m.prism(island, 0, .32, "8d5f55", cap="5d7a48")
    beds = [(-12.0, -18.0, 1.6, 4.2), (-8.0, -11.9, 4.2, 1.8), (8.3, -11.9, 4.2, 1.6), (12.4, -14.0, 2.8, 6.4)]
    for x, y, w, d in beds:
        m.box(x, y, 0, w, d, .75, "56733f", bottom=False)
    for y, d in ((50, 13), (65.5, 14), (81.5, 14), (97.5, 14)):       # grove underplanting
        m.box(10.6, y, 0, 4.6, d, .7, "5d7d45", bottom=False)
    for x, y, h in [(-7.5, -11.9, 15), (7.9, -11.9, 14.4),
                    (-3.6, -21.4, 3.6), (-.4, -20.6, 4.0), (2.7, -21.7, 3.8), (4.6, -22.9, 3.2), (12.4, -13.6, 5.6),
                    (-2.4, 47.9, 8.4), (-2.6, 54.6, 6.0), (-2.7, 62.5, 5.4), (-2.7, 77.9, 5.6), (-2.7, 85.8, 7.0),
                    (-2.8, 92.9, 7.4), (-2.9, 100.8, 6.0), (5.4, 55.4, 8.5), (5.8, 63.3, 6.5), (5.8, 70.4, 8.2),
                    (5.8, 85.8, 6.8), (6.0, 93.3, 5.6), (5.8, 100.8, 6.8), (6.2, 107.6, 6.0),
                    (10.4, 45.8, 9.8), (11.0, 52.6, 11.2), (10.0, 59.4, 10.6), (11.8, 66.0, 11.0), (10.2, 73.8, 10.2),
                    (11.6, 81.0, 11.5), (10.2, 88.6, 10.8), (11.4, 96.0, 10.4), (10.6, 104.0, 10.8)]:
        m.tree(x, y, 0, h, "palm")
    if m.detail:
        for x, y in ((-10.6, -20.6), (9.6, -23.6)):
            m.box(x, y, 0, .6, .6, 1.5, "8a6a60")
            m.box(x, y, 1.5, .4, .4, .7, warm("e8d6b2"))
        for i in range(6):
            m.light(1.7, 50 + i * 11, .4, 3.4, "8fd6dc")


def build(m):
    garden(m)
    tower(m)
    pylon(m)
    belfry(m)
    rooftop(m)
    rear(m)
    entrance(m)
    cabanas(m)
