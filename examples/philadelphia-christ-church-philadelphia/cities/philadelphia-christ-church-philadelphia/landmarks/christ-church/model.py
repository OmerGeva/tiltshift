"""Christ Church, 20 North American Street, Philadelphia.

The origin is the middle of the west tower, X runs along the nave toward
Second Street, and Church Street is on the negative Y side. Extents and
heights follow the 2024 federal lidar, above the brick churchyard.
"""
from math import cos, pi, sin, tan, tau

from art import (ashlar, brass, brick, glass, masonry, metal, rectangle,
                 standing_seam, warm, washed)

PLACE = dict(
    name="Christ Church",
    at=[-75.14403237, 39.95074709],
    angle=-10.2,
    group="attraction",
    view=[11, 0, 25, 18.75, 60, -38],
    detail=70,
    replace=[[[-4.7, -4.7], [4.2, -4.7], [4.2, -9.6], [31.3, -9.6], [31.3, -4.8], [32.4, -4.8],
              [32.4, 4.8], [31.3, 4.8], [31.3, 9.6], [4.2, 9.6], [4.2, 4.7], [-4.7, 4.7]]],
    lot=dict(ground=[[-5.9, -5.9], [3.2, -5.9], [3.2, -10.7], [32.2, -10.7], [32.2, -5.8], [33.2, -5.8],
                     [33.2, 5.8], [32.2, 5.8], [32.2, 10.7], [3.2, 10.7], [3.2, 5.9], [-5.9, 5.9]],
             surface="plaza"),
)

BRICK = brick("87644f")
MOLDED = "705043"                  # molded brick pilasters and arches
BLIND = brick("785847")
STONE = ashlar("b3a997")
TRIM = "f1ece1"
STEEPLE = washed("ddd5c5")
SHADOW = "cfcabf"
COPPER = standing_seam("a3c4b2")
RIDGE = "8fb09f"
PANE = glass("3d4a53")
LAMP = warm("3d4a53")              # the same glass by day, lit at night
LOUVER = "4b4a46"
DOOR = "e6e0d3"
GOLD = brass("dfae3f")
IRON = metal("33363a")

WEST, EAST, SIDE = 4.2, 31.2, 9.4       # brick faces of the nave
CHANCEL, CHOIR = 32.2, 4.7              # east face and half width of the chancel
BAND, EAVE, RAIL = 5.5, 9.8, 11.7
PIERS = [4.55 + 3.29 * i for i in range(9)]
BAYS = [4.55 + 3.29 * (i + .5) for i in range(8)]


def octagon(apothem, x=0, y=0):
    r = apothem / cos(pi / 8)
    return [(x + r * cos(pi / 8 + tau * i / 8), y + r * sin(pi / 8 + tau * i / 8)) for i in range(8)]


def clipped(h, c):
    return [(-h + c, -h), (h - c, -h), (h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c)]


def profile(m, ring, steps, tint):
    """Stack one footprint shape through (size, height) steps."""
    for (a, za), (b, zb) in zip(steps, steps[1:]):
        m.sides(ring(a), za, ring(b), zb, tint)


def ledge(m, ring, z, h, tint):
    m.prism(ring, z, z + h, tint, bottom=True)


def disc(m, w, s, z, r, tint, out, n=16):
    n = n if m.detail else 8
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(s, z, out), w.pt(s + r * cos(a), z + r * sin(a), out),
              w.pt(s + r * cos(b), z + r * sin(b), out), tint)


def slab(m, x0, x1, line, base, tint, cap=None):
    """Extrude a skyline, given as (y, z) from south to north, along X."""
    for (a, za), (b, zb) in zip(line, line[1:]):
        m.quad((x1, a, base), (x1, b, base), (x1, b, zb), (x1, a, za), tint)
        m.quad((x0, b, base), (x0, a, base), (x0, a, za), (x0, b, zb), tint)
        m.quad((x1, a, za), (x1, b, zb), (x0, b, zb), (x0, a, za), cap or tint)
    (a, za), (b, zb) = line[0], line[-1]
    m.quad((x0, a, base), (x1, a, base), (x1, a, za), (x0, a, za), tint)
    m.quad((x1, b, base), (x0, b, base), (x0, b, zb), (x1, b, zb), tint)


def urn(m, x, y, z, h, tint=TRIM):
    """Pedestal urn with a flame top."""
    if m.detail:
        m.box(x, y, z, .42 * h, .42 * h, .16 * h, tint, bottom=False)
        m.lathe(x, y, [(.1 * h, z + .16 * h), (.24 * h, z + .38 * h), (.25 * h, z + .5 * h),
                       (.1 * h, z + .62 * h), (.12 * h, z + .75 * h), (0, z + h)], tint, 8)
    else:
        m.lathe(x, y, [(.17 * h, z), (.25 * h, z + .45 * h), (0, z + h)], tint, 4)


def muntins(w, s, z, width, h, across, up, out):
    for i in range(1, across):
        w.panel(s - width / 2 + width * i / across, z, .045, h, TRIM, out)
    for i in range(1, up):
        w.panel(s, z + h * i / up - .022, width, .045, TRIM, out + .004)


def arched(m, w, s, z, width, h, lit=False, across=6, up=5, ring=MOLDED):
    """Round-headed sash with a fanlight, white frame and molded brick arch."""
    n = 10 if m.detail else 4
    if m.detail:
        w.arch(s, z - .05, width + .7, h + .4, ring, .03, n)
    w.arch(s, z - .08, width + .26, h + .21, TRIM, .06, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .09, n)
    spring = z + h - width / 2
    if m.detail:
        w.panel(s, spring - .05, width, .1, TRIM, .115)
        muntins(w, s, z, width, spring - z, across, up, .12)
        for i in range(1, 5):
            a, r = pi * i / 5, width / 2
            c, d = .022 * sin(a), .022 * cos(a)
            u, v = r * cos(a), r * sin(a)
            m.quad(w.pt(s + c, spring - d, .12), w.pt(s + u + c, spring + v - d, .12),
                   w.pt(s + u - c, spring + v + d, .12), w.pt(s - c, spring + d, .12), TRIM)
        w.box(s, z - .2, width + .4, .3, .13, STONE)
        w.box(s, z + h + .02, .26, .24, .38, TRIM)


def blind(m, w, s, z, width, h, tint=BLIND):
    n = 10 if m.detail else 4
    if m.detail:
        w.arch(s, z - .05, width + .6, h + .35, MOLDED, .03, n)
    w.arch(s, z, width, h, tint, .05, n)


def door(m, w, s, width, h, spring):
    """Double door in a white frame below a fanlight."""
    n = 10 if m.detail else 5
    w.arch(s, 0, width + .5, h + .28, TRIM, .06, n)
    w.arch(s, spring + .16, width, h - spring - .16, LAMP, .09, n)
    w.panel(s, .1, width, spring - .1, DOOR, .09)
    w.box(s, spring, width + .4, .34, .16, TRIM)
    if m.detail:
        w.panel(s, .1, .05, spring - .1, "8d877b", .11)
        for side in (-1, 1):
            for z, k in ((.35, .27), (.35 + spring * .33, .34)):
                w.panel(s + side * width / 4, z, width * .34, spring * k, SHADOW, .11)
        w.box(s, 0, width + .9, 1.0, .12, STONE, out=.25)


def side_wall(m, side):
    """Eight bays of superimposed pilasters under a balustrade."""
    y = side * SIDE
    a, b = (WEST, y), (EAST, y)
    w = m.wall(a, b) if side < 0 else m.wall(b, a)

    def at(x):
        return x - WEST if side < 0 else EAST - x

    w.panel(w.length / 2, 0, w.length, EAVE, BRICK, 0)
    m.box((WEST + EAST) / 2, y, 0, EAST - WEST, .3, .55, MOLDED, bottom=False)
    lit_low, lit_high = ((2, 5), (3, 4)) if side < 0 else ((3, 7), (2, 5))
    for i, x in enumerate(BAYS):
        s = at(x)
        if i == 1 or (i == 6 and side < 0):
            door(m, w, s, 2.05, 4.5, 3.2)
        elif i == 0:
            blind(m, w, s, 1.1, 2.0, 3.65)
        else:
            arched(m, w, s, 1.1, 1.95, 3.65, i in lit_low)
        if i in (0, 7):
            blind(m, w, s, 6.0, 1.95, 2.4)
        else:
            arched(m, w, s, 6.0, 1.9, 2.4, i in lit_high, up=3)
    for x in PIERS:
        s = at(x)
        if not m.detail:
            w.box(s, .55, .48, .35, 8.1, MOLDED)
        else:
            w.box(s, .55, .5, .36, BAND - 1.05, MOLDED)
            w.box(s, BAND, .46, .34, 3.2, MOLDED)
            w.box(s, 4.35, .66, .5, .22, MOLDED)
            w.box(s, BAND, .64, .46, .3, MOLDED)
            w.box(s, 8.4, .62, .48, .2, MOLDED)
    # Brick entablature between the floors, then the wood cornice.
    if m.detail:
        m.box((WEST + EAST) / 2, y, 4.98, EAST - WEST + .3, .5, .3, MOLDED)
    m.box((WEST + EAST) / 2, y, 5.28, EAST - WEST + .5, .85, .2, MOLDED)
    m.box((WEST + EAST) / 2, y, 8.62, EAST - WEST + .3, .46, .55, TRIM)
    m.box((WEST + EAST) / 2, y, 9.38, EAST - WEST + 1.0, 1.36, .4, TRIM)
    if m.detail:
        for i in range(56):
            m.box(WEST + .1 + 26.8 * i / 55, y + side * .4, 9.17, .2, .44, .21, TRIM, top=False)
    # Roof balustrade. Turned balusters in the middle bays, panels at the ends.
    m.box((WEST + EAST) / 2, y, 9.78, EAST - WEST, .4, .62, TRIM, bottom=False)
    m.box((WEST + EAST) / 2, y, 11.5, EAST - WEST + .1, .5, .2, TRIM)
    for i, x in enumerate(BAYS):
        if i in (0, 7):
            m.box(x, y, 10.4, 2.8, .28, 1.1, TRIM, top=False, bottom=False)
            if m.detail:
                w.panel(at(x), 10.6, 2.1, .7, SHADOW, .16)
        elif m.detail:
            for j in range(9):
                u = x - 1.2 + .3 * j
                m.lathe(u, y, [(.05, 10.4), (.1, 10.7), (.05, 11.2), (.08, 11.5)], TRIM, 5)
        else:
            m.box(x, y, 10.4, 2.8, .07, 1.1, SHADOW, top=False, bottom=False)
    for x in PIERS:
        m.box(x, y, 9.78, .52, .58, RAIL - 9.78, TRIM, bottom=False)
        urn(m, x, y, RAIL, .78)


def roofs(m):
    e0, e1 = WEST + .3, EAST - .35
    for side in (-1, 1):
        def face(a, za, b, zb, x0, x1, tint):
            p = [(x0, side * a, za), (x1, side * a, za), (x1, side * b, zb), (x0, side * b, zb)]
            m.quad(*(p if side < 0 else p[::-1]), tint)
        face(9.25, 10.0, 4.75, 11.7, e0, e1, COPPER)           # gallery roof
        face(4.75, 11.7, 4.75, 13.2, e0, e1, TRIM)             # low clerestory
        face(5.0, 13.1, 0, 16.58, e0, 31, COPPER)              # nave roof
        face(5.0, 13.0, 5.0, 13.1, e0, 31, RIDGE)
    m.beam((e0, 0, 16.6), (28.6, 0, 16.6), .08, RIDGE, 4)


def west_wall(m):
    """Aisle ends beside the tower, with a parapet that sweeps up to it."""
    for side in (-1, 1):
        a, b = (WEST, side * 4.4), (WEST, side * SIDE)
        w = m.wall(a, b) if side < 0 else m.wall(b, a)
        w.panel(2.5, 0, 5.0, EAVE + .1, BRICK, 0)
        sweep = [(9.55, 11.7), (6.3, 11.7), (5.7, 11.95), (5.1, 12.6), (4.8, 13.3), (4.4, 13.45)]
        if not m.detail:
            sweep = [sweep[k] for k in (0, 1, 3, 5)]
        line = [(side * y, z) for y, z in sweep]
        slab(m, WEST - .1, WEST + .35, line if side < 0 else line[::-1], 9.8, BRICK, TRIM)
        s = 2.5 if side < 0 else 2.5
        arched(m, w, s, 1.1, 2.1, 3.65, side > 0)
        blind(m, w, s, 6.05, 1.8, 2.75)
        w.panel(s, 6.05, 1.4, 1.75, TRIM, .08)
        w.panel(s, 6.15, 1.2, 1.55, PANE, .11)
        if m.detail:
            muntins(w, s, 6.15, 1.2, 1.55, 4, 4, .14)
        disc(m, w, s, 8.15, .3, TRIM, .1, 10)
        m.box(WEST, side * 6.9, 4.98, .5, 5.2, .5, MOLDED)
        m.box(WEST, side * 7.0, 9.38, 1.1, 5.4, .4, TRIM)
        m.box(WEST, side * 6.9, 8.62, .3, 5.0, .55, TRIM)


def east_wall(m):
    for side in (-1, 1):
        a, b = (EAST, side * SIDE), (EAST, side * CHOIR)
        w = m.wall(a, b) if side < 0 else m.wall(b, a)
        mid = w.length / 2
        w.panel(mid, 0, w.length, EAVE, BRICK, 0)
        w.box(mid, 0, w.length, .3, .7, STONE)
        blind(m, w, mid, 1.5, 1.45, 3.1, "a98f7d")
        # Upper sash under its small pediment.
        w.panel(mid, 5.95, 2.05, 2.25, MOLDED, .05)
        arched(m, w, mid, 6.1, 1.1, 1.85, side > 0, across=4, up=4)
        m.tri(w.pt(mid - 1.25, 8.12, .2), w.pt(mid + 1.25, 8.12, .2), w.pt(mid, 8.68, .2), MOLDED)
        w.box(mid, 8.02, 2.6, .5, .12, MOLDED)
        for s in (.3, w.length - .3):
            w.box(s, .7, .48, .35, 7.95, MOLDED)
        y = side * (SIDE + CHOIR) / 2
        if m.detail:
            m.box(EAST, y, 4.98, .5, 4.9, .3, MOLDED)
        m.box(EAST, y, 5.28, .85, 5.2, .2, MOLDED)
        m.box(EAST, y, 8.62, .46, 4.9, .55, TRIM)
        m.box(EAST, side * 7.35, 9.38, 1.1, 5.4, .4, TRIM)
        m.box(EAST - .15, y, 9.78, .42, 4.6, 1.72, TRIM, bottom=False)
        m.box(EAST - .15, y, 11.5, .52, 4.7, .2, TRIM)
        if m.detail:
            w.panel(mid, 10.55, 3.2, .7, SHADOW, .1)
            for i in range(10):
                m.box(EAST + .35, side * (4.95 + .48 * i), 9.17, .34, .2, .21, TRIM, top=False)
    chancel(m)


def chancel(m):
    x, h = CHANCEL, CHOIR
    w = m.wall((x, -h), (x, h))
    mid = (EAST - .4 + x) / 2
    depth = x - EAST + .4
    m.box(mid, 0, 0, depth, 2 * h, 12, BRICK, top=False, bottom=False)
    m.box(mid + .1, 0, 0, depth + .2, 2 * h + .3, 2.5, STONE, bottom=False)
    for side in (-1, 1):
        m.box(mid + .08, side * (h - .55), 2.5, depth + .16, 1.25, 8.0, BRICK, top=False, bottom=False)
    # Entablature and main cornice.
    m.box(mid + .1, 0, 10.15, depth + .25, 2 * h + .35, .95, TRIM)
    m.box(mid + .15, 0, 11.1, depth + .55, 2 * h + .6, .4, TRIM)
    m.box(mid + .3, 0, 11.6, depth + 1.0, 2 * h + 1.15, .4, TRIM)
    if m.detail:
        for i in range(24):
            m.box(x + .42, -4.95 + 9.9 * i / 23, 11.42, .5, .2, .18, TRIM, top=False)
    palladian(m, w, h)
    attic(m)


def palladian(m, w, mid):
    n = 14 if m.detail else 7
    w.arch(mid, 2.7, 3.2, 6.3, TRIM, .14, n)
    w.arch(mid, 2.75, 2.35, 5.85, LAMP, .19, n)
    spring = 2.75 + 5.85 - 1.175
    for side in (-1, 1):
        s = mid + side * 2.02
        w.panel(s, 2.7, 1.05, 3.55, TRIM, .1)
        w.panel(s, 2.75, .85, 3.45, PANE, .15)
        for d in (-.66, .66):
            w.box(s + side * d, 2.6, .28, .4, 3.7, MOLDED)
        w.box(s, 6.25, 1.75, .5, .55, TRIM)
        w.box(s, 6.8, 2.0, .85, .3, MOLDED)
        if m.detail:
            muntins(w, s, 2.75, .85, 3.45, 3, 8, .18)
    w.box(mid, 2.5, 6.2, .5, .16, STONE)
    w.panel(mid, 1.0, 3.0, 1.2, "a39a89", .24)
    if m.detail:
        muntins(w, mid, 2.75, 2.35, spring - 2.75, 7, 10, .22)
        w.panel(mid, spring - .05, 2.35, .1, TRIM, .225)
        for i in range(1, 7):
            a, r = pi * i / 7, 1.175
            c, d = .024 * sin(a), .024 * cos(a)
            u, v = r * cos(a), r * sin(a)
            m.quad(w.pt(mid + c, spring - d, .22), w.pt(mid + u + c, spring + v - d, .22),
                   w.pt(mid + u - c, spring + v + d, .22), w.pt(mid - c, spring + d, .22), TRIM)
    w.box(mid, 8.75, .5, .6, .95, TRIM)


def attic(m):
    """Brick attic, open pediment, side scrolls and paired urns."""
    x, h = CHANCEL, 4.6
    back = 30.3
    m.box((back + x) / 2, 0, 12, x - back, 2 * h, 2.6, BRICK, top=False, bottom=False)
    m.box((back + x) / 2 + .05, 0, 14.4, x - back + .3, 2 * h + .4, .35, TRIM)
    m.tri((x, -h, 14.7), (x, h, 14.7), (x, 0, 16.65), BRICK)
    m.tri((back, h, 14.7), (back, -h, 14.7), (back, 0, 16.65), BRICK)
    for side in (-1, 1):
        def lay(p, tint):
            m.quad(*(p if side < 0 else p[::-1]), tint)
        e, k = 5.25 * side, x + .75
        lay([(back, e, 14.92), (k, e, 14.92), (k, 0, 17.13), (back, 0, 17.13)], COPPER)
        lay([(k, e, 14.62), (k, 0, 16.75), (k, 0, 17.13), (k, e, 14.92)], TRIM)
        lay([(back, 0, 16.75), (back, e, 14.62), (back, e, 14.92), (back, 0, 17.13)], TRIM)
        lay([(back, e, 14.62), (k, e, 14.62), (k, e, 14.92), (back, e, 14.92)], TRIM)
        lay([(k, e, 14.62), (back, e, 14.62), (back, 0, 16.75), (k, 0, 16.75)], TRIM)
        # Short length of the same roof over the nave ridge.
        s = 1.6 * side
        lay([(28.6, s, 16.42), (back, s, 16.42), (back, 0, 17.1), (28.6, 0, 17.1)], COPPER)
        lay([(28.6, s, 15.4), (back, s, 15.4), (back, s, 16.42), (28.6, s, 16.42)], RIDGE)
        lay([(28.6, 0, 16.5), (28.6, s, 15.4), (28.6, s, 16.42), (28.6, 0, 17.1)], RIDGE)
        scroll = [(6.4, 11.72), (6.2, 12.35), (5.85, 12.45), (5.5, 12.3), (5.2, 12.75), (5.0, 13.5), (4.6, 13.9)]
        line = [(side * y, z) for y, z in scroll]
        slab(m, 31.3, 31.9, line if side < 0 else line[::-1], 11.7, TRIM)
        for u in (31.0, 32.35):
            m.box(u, side * 4.75, 14.85, .55, .55, .5, TRIM, bottom=False)
            urn(m, u, side * 4.75, 15.35, 1.1)
    m.box(x + .1, 0, 16.75, .55, .5, .45, TRIM)
    urn(m, x + .1, 0, 17.2, 1.1)
    w = m.wall((x, -h), (x, h))
    # Plain oval panel in place of the carved cartouche.
    n = 16 if m.detail else 8
    for i in range(n):
        a, b = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(h, 13.2, .08), w.pt(h + 1.3 * cos(a), 13.2 + .62 * sin(a), .08),
              w.pt(h + 1.3 * cos(b), 13.2 + .62 * sin(b), .08), TRIM)
    disc(m, w, h, 15.5, .48, TRIM, .08)
    if m.detail:
        disc(m, w, h, 15.5, .33, SHADOW, .11)
        for s in (-2.9, 2.9):
            w.panel(h + s, 12.65, 1.6, 1.1, MOLDED, .03)


def tower(m):
    stages = [(4.62, 0, 5.2), (4.56, 5.2, 11.7), (4.48, 11.7, 16.4), (4.34, 16.4, 24.2)]
    for i, (h, z0, z1) in enumerate(stages):
        m.box(0, 0, z0, 2 * h, 2 * h, z1 - z0, BRICK, top=False, bottom=False)
        for x in (-1, 1):
            for y in (-1, 1):
                c = h - .72                      # clasping corner piers
                m.box(x * c, y * c, z0, 1.64, 1.64, z1 - z0, BRICK, top=False, bottom=False)
                if i == 0:
                    m.box(x * c, y * c, 0, 1.95, 1.95, 1.7, BRICK, bottom=False)
                if i == 3:
                    m.box(x * c, y * c, 16.4, 1.84, 1.84, 1.4, BRICK, bottom=False)
        if i < 3:
            m.box(0, 0, z1 - .14, 2 * h + .42, 2 * h + .42, .28, STONE if i == 0 else MOLDED)
    m.box(0, 0, 23.75, 8.95, 8.95, .35, TRIM)
    m.box(0, 0, 24.1, 9.3, 9.3, .3, TRIM)
    m.box(0, 0, 24.62, 10.3, 10.3, .22, TRIM)
    m.box(0, 0, 24.84, 10.56, 10.56, .18, TRIM)
    if m.detail:
        for i in range(15):
            u = -4.75 + 9.5 * i / 14
            for v in (-4.85, 4.85):
                m.box(u, v, 24.4, .24, .55, .22, TRIM, top=False)
                m.box(v, u, 24.4, .55, .24, .22, TRIM, top=False)
    for k in range(4):
        def wall(h):
            r = rectangle(0, 0, 2 * h, 2 * h)
            return m.wall(r[k], r[(k + 1) % 4])
        if k != 1:                               # the east face joins the nave
            w = wall(4.62)
            if k == 3:
                arched(m, w, 4.62, 1.4, 1.35, 3.2, True, 4, 5)
            else:
                door(m, w, 4.62, 1.75, 4.1, 2.8)
            arched(m, wall(4.56), 4.56, 6.9, 1.4, 3.3, k == 0, 4, 6)
        w = wall(4.48)
        if k != 1:
            disc(m, w, 4.48, 14.1, 1.0, STONE, .05)
            disc(m, w, 4.48, 14.1, .7, PANE, .09)
            if m.detail:
                for a in range(4):
                    w.box(4.48 + .85 * cos(tau * a / 4), 14.1 + .85 * sin(tau * a / 4) - .15, .28, .2, .3, STONE)
                w.panel(4.48, 13.4, .06, 1.4, TRIM, .12)
                w.panel(4.48, 14.07, 1.4, .06, TRIM, .125)
        w = wall(4.34)
        n = 10 if m.detail else 5
        w.arch(4.34, 19.1, 2.1, 4.2, MOLDED, .04, n)
        w.arch(4.34, 19.3, 1.5, 3.7, LOUVER, .08, n)
        w.box(4.34, 19.0, 2.2, .3, .2, STONE)
        if m.detail:
            for i in range(12):
                w.panel(4.34, 19.42 + i * .24, 1.44, .07, "77736a", .11)
            w.box(4.34, 23.0, .3, .25, .4, STONE)


def steeple(m):
    """White wood steeple: two clipped stages, open belfry, ogee roof, spire."""
    m.sides(rectangle(0, 0, 10.5, 10.5), 25.02, rectangle(0, 0, 8.5, 8.5), 25.55, STEEPLE)
    m.cap(rectangle(0, 0, 8.5, 8.5), 25.55, STEEPLE)
    cut = 1.7
    m.prism(clipped(3.95, cut), 25.5, 27.5, STEEPLE, cap=False)
    ledge(m, clipped(4.17, cut + .1), 27.5, .22, STEEPLE)
    m.prism(clipped(3.85, cut), 27.72, 30.5, STEEPLE, cap=False)
    walls = m.walls(clipped(3.85, cut))
    ledge(m, clipped(4.1, cut + .1), 30.2, .2, STEEPLE)
    ledge(m, clipped(4.35, cut + .15), 30.4, .22, STEEPLE)
    m.prism(clipped(3.9, cut), 30.62, 31.15, STEEPLE)
    for w in walls[::2]:
        s = w.length / 2
        # Pediment over each dial.
        k = s + .3
        a, b, c = (w.pt(s - k, 30.6, .5), w.pt(s + k, 30.6, .5), w.pt(s, 31.5, .5))
        d, e, f = (w.pt(s - k, 30.6, -.6), w.pt(s + k, 30.6, -.6), w.pt(s, 31.5, -.6))
        m.tri(a, b, c, STEEPLE)
        m.quad(b, e, f, c, STEEPLE)
        m.quad(d, a, c, f, STEEPLE)
        dial(m, w, s, 29.35)
        w.panel(s, 25.95, .8, .95, LOUVER, .04)
        for g in (-1.55, 1.55) if m.detail else ():
            w.box(s + g, 28.75, .3, .4, 1.35, STEEPLE)
    for w in walls[1::2]:                        # raised blocks on the corners
        w.box(w.length / 2, 30.62, w.length + .3, .8, .85, STEEPLE)
    for x in (-3.95, 3.95):
        for y in (-3.95, 3.95):
            m.box(x, y, 25.3, .8, .8, .5, STEEPLE, bottom=False)
            urn(m, x, y, 25.8, 1.15, STEEPLE)
    m.prism(octagon(3.25), 31.1, 33.62, STEEPLE, cap=False)
    ledge(m, octagon(3.42), 33.62, .2, STEEPLE)
    belfry(m)
    profile(m, octagon, [(3.57, 38.68), (3.2, 38.85), (2.72, 39.4), (2.5, 39.95), (2.25, 40.4), (1.85, 40.68)]
            if m.detail else [(3.57, 38.68), (2.72, 39.4), (2.4, 40.2), (1.85, 40.68)], STEEPLE)
    m.cap(octagon(1.85), 40.68, STEEPLE)
    m.prism(octagon(1.55), 40.68, 41.85, STEEPLE, cap=False)
    if m.detail:
        for w in m.walls(octagon(1.55)):
            w.panel(w.length / 2, 40.95, .85, .6, SHADOW, .03)
    ledge(m, octagon(1.72), 41.75, .17, STEEPLE)
    ledge(m, octagon(1.93), 41.92, .18, STEEPLE)
    profile(m, octagon, [(1.55, 42.1), (1.33, 43.2), (.62, 53.75)], STEEPLE)
    ledge(m, octagon(.86), 53.85, .22, STEEPLE)
    profile(m, octagon, [(.66, 53.5), (.86, 53.85)], STEEPLE)
    profile(m, octagon, [(.7, 54.07), (.38, 54.35), (.24, 54.95), (.05, 55.3)], STEEPLE)
    vane(m)


def dial(m, w, s, z):
    if m.detail:
        disc(m, w, s, z, .92, SHADOW, .05)
    disc(m, w, s, z, .78, STEEPLE, .09)
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            m.beam(w.pt(s + .58 * sin(a), z + .58 * cos(a), .11),
                   w.pt(s + .7 * sin(a), z + .7 * cos(a), .11), .028, IRON, 4)
    for a, r in ((tau * 10.15 / 12, .4), (tau * 9 / 60, .62)):
        m.beam(w.pt(s, z, .13), w.pt(s + r * sin(a), z + r * cos(a), .13), .035, IRON, 4 if m.detail else 3)


def belfry(m):
    """Eight real openings, so the sky shows through as it does from the street."""
    z0, z1, spring, half = 33.82, 38.1, 36.35, .62
    n = 8 if m.detail else 4
    outer, inner = octagon(3.1), octagon(2.72)
    m.cap(octagon(2.9), z0 + .02, SHADOW)
    m.cap(octagon(3.0)[::-1], 37.9, SHADOW)
    for w, q in zip(m.walls(outer), m.walls(inner)):
        for u, flip in ((w, False), (q, True)):
            s = u.length / 2

            def put(*p):
                m.quad(*[u.pt(*c) for c in (p[::-1] if flip else p)], SHADOW if flip else STEEPLE)
            put((0, z0), (s - half, z0), (s - half, z1), (0, z1))
            put((s + half, z0), (2 * s, z0), (2 * s, z1), (s + half, z1))
            arc = [(s - half * cos(pi * i / n), spring + half * sin(pi * i / n)) for i in range(n + 1)]
            for (a, za), (b, zb) in zip(arc, arc[1:]):
                put((a, za), (b, zb), (b, z1), (a, z1))
        s, t = w.length / 2, q.length / 2
        for d in (-1, 1):
            p = [w.pt(s + d * half, z0), q.pt(t + d * half, z0), q.pt(t + d * half, spring), w.pt(s + d * half, spring)]
            m.quad(*(p if d < 0 else p[::-1]), SHADOW)
        if m.detail:
            w.panel(s, z0, 2 * half, .75, STEEPLE, -.15)
            for d in (-1, 1):
                w.box(s + d * (half + .3), spring - .12, .72, .26, .16, STEEPLE)
    m.light(0, 0, 35.2, 5.5, "ffd9a0")
    ledge(m, octagon(3.22), 38.0, .22, STEEPLE)
    ledge(m, octagon(3.42), 38.22, .22, STEEPLE)
    ledge(m, octagon(3.6), 38.44, .24, STEEPLE)


def vane(m):
    """Gilded ball, banner, cardinal balls and the bishop's mitre."""
    n = 10 if m.detail else 6
    m.ellipsoid(0, 0, 56.1, .44, .44, .44, GOLD, n, 6 if m.detail else 4)
    m.beam((0, 0, 55.2), (0, 0, 59.3), .05, GOLD, 5 if m.detail else 3)
    z = 57.7
    for d in (-.025, .025):                      # plain swallow-tailed banner
        p = [(-.95, d, z - .17), (1.0, d, z - .24), (.7, d, z), (1.0, d, z + .24), (-.95, d, z + .17)]
        tris = [(0, 1, 2), (0, 2, 4), (4, 2, 3)]
        for a, b, c in tris:
            m.tri(*((p[a], p[b], p[c]) if d < 0 else (p[c], p[b], p[a])), GOLD)
    m.beam((-1.3, 0, z), (-.95, 0, z), .16, GOLD, 4, .05)
    for a in range(4):
        x, y = .62 * cos(tau * a / 4), .62 * sin(tau * a / 4)
        m.beam((0, 0, 58.75), (x, y, 58.75), .03, GOLD, 4 if m.detail else 3)
        m.ellipsoid(x, y, 58.75, .13, .13, .13, GOLD, 6 if m.detail else 4, 4 if m.detail else 2)
    m.lathe(0, 0, [(.17, 59.1), (.22, 59.35), (.03, 59.7)], GOLD, 6)


def build(m):
    for side in (-1, 1):
        side_wall(m, side)
    roofs(m)
    west_wall(m)
    east_wall(m)
    tower(m)
    steeple(m)
