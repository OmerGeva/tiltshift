"""Miami Beach Post Office, 1937, at Washington Avenue and 13th Street.

The origin is the center of the round lobby. 13th Street is on the negative Y
side and Washington Avenue is on +X. The entrance looks southeast to the
corner. Extents and heights follow the 2024 federal lidar. Openings are by eye.
"""
from math import cos, hypot, pi, radians, sin, sqrt, tau

from art import ashlar, circle, glass, leaf, metal, rectangle, shingle, standing_seam, warm, washed

OUTLINE = [[-19.5, -10.9], [0.1, -10.9], [0.1, -7.25], [2.8, -6.7], [5.1, -5.1], [6.7, -2.8], [7.2, 0.75],
           [8.7, 0.75], [8.7, 6.1], [11.6, 6.1], [11.6, 28.4], [17.1, 28.4], [17.1, 39.55], [-8.8, 39.55],
           [-8.8, 29.4], [-32, 29.4], [-32, 13.95], [-19.5, 13.95]]

PLACE = dict(
    name="Miami Beach Post Office",
    at=[-80.13244373, 25.78438851],
    angle=1.65,
    group="attraction",
    view=[-4, 9, 4, 19.55, 58, -40],
    detail=60,
    replace=[OUTLINE],
    lot=dict(ground=[[-33, 13.2], [-20.5, 13.2], [-20.5, -14.6], [3, -14.6], [9.5, -11.6], [13, -6.5], [14, 1],
                     [18.9, 4.5], [18.9, 40.2], [-9.6, 40.2], [-9.6, 32.6], [-33, 32.6]], surface="plaza"),
)

STUCCO = "efe9dc"
SHADE = "d5cdbd"
JOINT = "cfc7b6"
KEYSTONE = ashlar("c6bca8")
MARBLE = ashlar("c99a82")
PAVING = "cf9f92"
TILE = shingle("6fa9ad")
SEAM = "5b9499"
DECK = "d9d9d3"
CURB = "eceae3"
IRON = metal("25282b")
BRONZE = metal("3a332c")
PANE = glass("35444d")
LAMP = warm("35444d")               # the same glass by day, lit at night
BLOCK = warm("7f959b")              # glass block over the entrance
UNIT = metal("a9aeae")
LAWN = "78955a"

ROOF, COPE = 7.15, 7.7              # deck and parapet of the main block
REAR, REARCOPE = 8.1, 8.75
DRUM, RIM = 7.22, 11.0
FLOOR = .93                         # entrance landing
SKEW = pi / 4                       # the entrance sits on the diagonal


def coping(m, a, b, top, h=.55, thick=.45, tint=KEYSTONE):
    """A stone parapet on the wall from a to b, a little proud of the face."""
    w = m.wall(a, b)
    m.box(*w.xy(w.length / 2, .05 - thick / 2), top - h, w.length + .1, thick, h, tint, w.angle)


def tall(m, w, s, z, width, h, across=3, up=5, lit=False, frame=.2):
    """A steel window in a plain keystone frame."""
    w.panel(s, z - frame, width + 2 * frame, h + 2 * frame, KEYSTONE, .06)
    w.panel(s, z, width, h, LAMP if lit else PANE, .1)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .05, h, "8f9794", .13)
        for i in range(1, up):
            w.panel(s, z + h * i / up, width, .05, "8f9794", .134)


def blocks(m):
    main = [(-19.55, -11), (.15, -11), (.15, -5), (5, .7), (8.75, .7), (8.75, 28.35), (12.6, 28.35),
            (12.6, 39.65), (-8.85, 39.65), (-8.85, 25), (-19.55, 25)]
    m.prism(main, 0, ROOF, STUCCO, DECK)
    for a, b in (((-19.55, -11), (.15, -11)), ((.15, -11), (.15, -7)), ((7, .7), (8.75, .7)),
                 ((8.75, .7), (8.75, 28.35)), ((8.75, 28.35), (12.6, 28.35)), ((12.6, 28.35), (12.6, 39.65)),
                 ((12.6, 39.65), (-8.85, 39.65)), ((-8.85, 39.65), (-8.85, 29.55)), ((-19.55, 13.8), (-19.55, -11))):
        coping(m, a, b, COPE)
    rear = [(-32.1, 13.85), (-18.4, 13.85), (-18.4, 21.3), (-8.1, 21.3), (-8.1, 29.5), (-32.1, 29.5)]
    m.prism(rear, 0, REAR, STUCCO, DECK)
    for a, b in zip(rear, rear[1:] + rear[:1]):
        coping(m, a, b, REARCOPE, .65, .5, CURB)

    # 13th Street
    w = m.wall((-19.55, -11), (.15, -11))
    for i in range(5):
        tall(m, w, 3.9 + 2.91 * i, 1.3, 1.2, 3.8, lit=i in (1, 4))
    # Parking court
    w = m.wall((-19.55, 13.85), (-19.55, -11))
    for i in range(5):
        tall(m, w, 5.45 + 3.65 * i, 1.9, 1.45, 3.2, 4, 4, lit=i == 2, frame=.08)
    w = m.wall((-32.1, 29.5), (-32.1, 13.85))
    for i, s in enumerate((3.3, 6.2, 10.6, 13.55)):
        tall(m, w, s, 5.7, .9, 1.1, 2, 2, lit=i == 1, frame=.08)
    w = m.wall((-8.85, 39.65), (-8.85, 29.5))
    for s in (3.1, 6.4):
        tall(m, w, s, 4.4, .9, 1.1, 2, 2, frame=.08)
    # Small service door beside the entrance
    m.wall((.15, -11), (.15, -7)).panel(1.45, FLOOR, .95, 2.15, SHADE, .04)

    # Loading canopies, with plain shutters below
    m.box(-20.5, 30.65, 3.75, 23.2, 2.3, .35, CURB)
    m.box(-23.3, 12.85, 3.75, 7.5, 2, .35, CURB)
    w = m.wall((-8.85, 29.5), (-32.1, 29.5))
    for i in range(4):
        w.panel(4.2 + 4.9 * i, 0, 2.8, 3.1, "8d9290", .06)
    m.wall((-32.1, 13.85), (-19.55, 13.85)).panel(8.8, 0, 2.8, 3.1, "8d9290", .06)


def rooftop(m):
    for x, rows in ((-11.4, (16.05, 8.95, 1.95)), (-3.1, (26.3, 19.45, 12.4))):
        for y in rows:                              # capped skylights
            m.box(x, y, ROOF, 5.8, 3.5, .5, CURB, bottom=False)
    for x, y in ((-13.6, -5.2), (3, 12.4), (3, 23.2), (-13.7, 12.6), (3, 34.1)):
        m.box(x, y, ROOF, .9, .9, .85, UNIT, bottom=False)
    m.box(1.4, 35, ROOF, 1.1, 1.1, 1.3, UNIT, bottom=False)
    for x, y, a, b, h in ((-15.7, 26.6, 2.5, 2.2, 2.3), (-15.7, 22.8, 2.5, 1.7, 2.1), (-24.4, 18.5, 1.2, 1.2, .7),
                          (-26.4, 19.3, .8, .8, .6)):
        m.box(x, y, REAR, a, b, h, UNIT, bottom=False)
        if m.detail and h > 2:
            m.column(x, y, REAR + h, .7, .12, "565c5c", 12)


def loggia(m):
    """The open arcade on Washington Avenue, under a shallow blue tile roof."""
    inner, face, south, north = 8.75, 11.65, 6.0, 28.35
    head = 4.3
    pier, bay = 2.23, 2.75
    m.box((inner + face) / 2, (south + north) / 2, 0, face - inner, north - south, .95, MARBLE)
    edges = [south + .3]
    for i in range(4):
        a = south + 1.7 + i * (bay + pier)
        edges += [a, a + bay]
    edges.append(north)
    depth = .55
    for a, b in zip(edges[::2], edges[1::2]):
        m.box(face - depth / 2, (a + b) / 2, .95, depth, b - a, head - .95, STUCCO, top=False, bottom=False)
    m.box(face - depth / 2, (south + .3 + north) / 2, head, depth, north - south - .3, .75, STUCCO, top=False)
    # South end, with its own framed doorway
    m.box((inner + face) / 2, south + .15, .95, face - inner, .3, 4.1, STUCCO, top=False, bottom=False)
    w = m.wall((inner, south), (face, south))
    w.panel(1.4, .95, 1.75, 2.95, KEYSTONE, .04)
    w.panel(1.4, .95, 1.2, 2.65, BRONZE, .08)
    # Ceiling, dark reveals and the doors at the back
    m.quad((inner, south, head), (inner, north, head), (face, north, head), (face, south, head), SHADE)
    w = m.wall((inner, south), (inner, north))
    for i in range(4):
        s = 1.7 + i * (bay + pier) + bay / 2
        w.panel(s, .95, 2.1, 2.9, SHADE, .03)
        w.panel(s, .95, 1.15, 2.7, LAMP if i in (0, 3) else PANE, .06)
        if m.detail:
            w.panel(s, 3.0, 1.15, .07, BRONZE, .09)
            y = south + s
            for k in range(8):                      # folded iron gates
                for side in (-1, 1):
                    m.beam((face - .3, y + side * (1.34 - .07 * k), .95), (face - .3, y + side * (1.34 - .07 * k), head),
                           .018, IRON, 4)
            for k in range(9):                      # small blocks under the eave
                m.box(face + .04, y - 1.2 + .3 * k, head + .3, .1, .14, .14, KEYSTONE)
        if i in (1, 3):
            m.light(10.3, south + s, 3.8, 3.2, "ffc987")
    m.box(face + .08, (south + north) / 2, 4.82, .36, north - south + .2, .25, KEYSTONE)
    e, s = 11.95, south - .15
    m.quad((inner, s, 5.8), (e, s, 5.07), (e, north, 5.07), (inner, north, 5.8), TILE)
    m.quad((e, s, 4.95), (e, north, 4.95), (e, north, 5.07), (e, s, 5.07), SEAM)
    m.tri((inner, s, 5.05), (e, s, 5.05), (inner, s, 5.8), STUCCO)
    if m.detail:
        for i in range(29):
            y = s + .15 + i * (north - s - .2) / 28
            m.beam((inner, y, 5.82), (e, y, 5.09), .035, SEAM, 4)


def gable(m):
    """The tiled north wing that comes forward to the avenue."""
    a, b, x0, x1 = 28.35, 39.65, 12.6, 17.15
    mid, eave, ridge = (a + b) / 2, 5.92, 7.15
    low, high = eave - .16, ridge - .16
    m.quad((x0, a, 0), (x1, a, 0), (x1, a, low), (x0, a, low), STUCCO)
    m.quad((x1, b, 0), (x0, b, 0), (x0, b, low), (x1, b, low), STUCCO)
    m.quad((x1, a, 0), (x1, b, 0), (x1, b, low), (x1, a, low), STUCCO)
    m.tri((x1, a, low), (x1, b, low), (x1, mid, high), STUCCO)
    e, o = 17.42, .25
    for side, y in ((-1, a - o), (1, b + o)):
        roof = [(x0, y, eave), (e, y, eave), (e, mid, ridge), (x0, mid, ridge)]
        m.quad(*(roof if side < 0 else roof[::-1]), TILE)
        edge = [(x0, y, eave - .2), (e, y, eave - .2), (e, y, eave), (x0, y, eave)]
        m.quad(*(edge if side < 0 else edge[::-1]), KEYSTONE)
        rake = [(e, y, eave - .36), (e, mid, ridge - .36), (e, mid, ridge), (e, y, eave)]
        m.quad(*(rake if side < 0 else rake[::-1]), KEYSTONE)
        under = [(x1, y, eave - .36), (x1, mid, ridge - .36), (e, mid, ridge - .36), (e, y, eave - .36)]
        m.quad(*(under if side < 0 else under[::-1]), SHADE)
        if m.detail:
            for i in range(10):
                x = x0 + .2 + i * .51
                m.beam((x, y, eave + .02), (x, mid, ridge + .02), .035, SEAM, 4)
    m.beam((x0, mid, ridge), (e, mid, ridge), .09, SEAM, 5)
    w = m.wall((x1, a), (x1, b))
    s = w.length / 2
    w.panel(s, 0, 2.7, 1.75, KEYSTONE, .05)
    w.box(s, 1.75, 2.85, .34, .14, KEYSTONE)
    w.box(s, 4.85, 2.85, .34, .22, KEYSTONE)
    for d in (-1.2, 0, 1.2):
        w.box(s + d, 1.89, .3, .26, 2.96, KEYSTONE)
    for d in (-.6, .6):
        w.panel(s + d, 1.89, .9, 2.96, LAMP if d > 0 else PANE, .05)
        if m.detail:
            w.panel(s + d, 3.32, .9, .08, "e8e4da", .08)
            w.panel(s + d, 1.89, .04, 2.96, "e8e4da", .075)
            for z in (2.6, 4.1):
                w.panel(s + d, z, .9, .04, "e8e4da", .08)
    n = 20 if m.detail else 10                      # blank roundel
    for i in range(n):
        p, q = tau * i / n, tau * (i + 1) / n
        m.tri(w.pt(s, 5.85, .08), w.pt(s + .52 * cos(p), 5.85 + .52 * sin(p), .08),
              w.pt(s + .52 * cos(q), 5.85 + .52 * sin(q), .08), KEYSTONE)
    tall(m, m.wall((x0, a), (x1, a)), 2.1, 2.1, 1.2, 2.9, 3, 5)


def cone(r):
    """Height of the lobby roof at a distance from its center."""
    return RIM + (7.25 - r) * 1.65 / 5.95


def rotunda(m):
    n = 72 if m.detail else 36
    m.column(0, 0, 0, DRUM, 10.5, STUCCO, n, cap=False)
    m.column(0, 0, 10.45, 7.38, .5, KEYSTONE, n, cap=False)
    ring = circle(0, 0, DRUM, n)
    m.cap(circle(0, 0, 7.38, n)[::-1], 10.45, SHADE, [ring[::-1]])
    m.column(0, 0, 10.95, 7.38, .05, SEAM, n, 7.25, cap=False)
    m.column(0, 0, RIM, 7.25, 1.65, TILE, n, 1.3, cap=False)
    if m.detail:
        for i in range(36):
            a = tau * i / 36
            m.beam((7.25 * cos(a), 7.25 * sin(a), RIM + .02), (1.4 * cos(a), 1.4 * sin(a), cone(1.4) + .02), .03, SEAM, 4)
        for i in range(12):                         # stucco joints, 30 degrees apart
            a = -SKEW + tau * (i + .5) / 12
            r = DRUM + .012
            t = .035 / r
            m.quad(*[(r * cos(a + d), r * sin(a + d), z) for d, z in
                     ((-t, 0), (t, 0), (t, 10.45), (-t, 10.45))], JOINT)
    for i in range(6):                              # square tile panels in the roof
        a = radians(5) + tau * i / 6
        c, s = cos(a), sin(a)
        pts = []
        for u, v in ((-.68, 0), (0, -.68), (.68, 0), (0, .68)):
            x, y = (5.1 + u) * c - v * s, (5.1 + u) * s + v * c
            pts.append((x, y, cone(hypot(x, y)) + .09))
        m.quad(*pts, "e6e6dd")
        for p, q in zip(pts, pts[1:] + pts[:1]):
            m.beam(p, q, .07, SEAM, 4)

    # Lantern
    k = 24 if m.detail else 12
    m.column(0, 0, 12.35, 1.45, .55, STUCCO, k)
    m.column(0, 0, 12.9, 1.2, 3.5, STUCCO, k, cap=False)
    m.column(0, 0, 16.35, 1.3, .22, STUCCO, k, cap=False)
    m.cap(circle(0, 0, 1.3, k)[::-1], 16.35, SHADE)
    m.column(0, 0, 16.57, 1.3, .22, CURB, k, 0)
    for i in range(6):
        a = -SKEW + tau * (i + .5) / 6
        c, s = cos(a), sin(a)
        w = m.wall((1.2 * c + .4 * s, 1.2 * s - .4 * c), (1.2 * c - .4 * s, 1.2 * s + .4 * c))
        w.panel(.4, 13.45, .72, 2.5, SHADE, .02)
        w.panel(.4, 13.55, .55, 2.3, LAMP, .05)
        if m.detail:
            for j in range(4):
                z = 13.55 + .575 * j
                for p, q in (((.13, z), (.67, z + .575)), ((.67, z), (.13, z + .575))):
                    m.beam(w.pt(*p, .07), w.pt(*q, .07), .018, IRON, 4)
    m.edge(circle(0, 0, 1.2, k), 17.18, .04, IRON, 4)
    posts = 12 if m.detail else 6
    for i in range(posts):
        a, b = tau * i / posts, tau * (i + .5) / posts
        m.beam((1.2 * cos(a), 1.2 * sin(a), 16.55), (1.2 * cos(a), 1.2 * sin(a), 17.18), .03, IRON, 4)
        if m.detail:
            for d in (a, a + tau / posts):
                m.beam((1.2 * cos(b), 1.2 * sin(b), 16.6), (1.2 * cos(d), 1.2 * sin(d), 17.16), .018, IRON, 4)


def entrance(m):
    h = 1 / sqrt(2)

    def at(t, out):
        return h * (out + t), h * (t - out)

    def slab(t, out, z, w, d, tall_, tint, **k):
        m.box(*at(t, out), z, w, d, tall_, tint, SKEW, **k)

    top = 7.6
    for s in (-1, 1):
        slab(s * 1.72, 7.2, FLOOR, .3, 1.5, top - .25 - FLOOR, STUCCO)
        slab(s * 1.27, 7.15, FLOOR, .6, 1.4, top - .8 - FLOOR, MARBLE)
    slab(0, 7.2, top - .5, 3.14, 1.5, .25, STUCCO)
    slab(0, 7.15, top - .85, 3.14, 1.4, .4, MARBLE)
    slab(0, 7.25, top - .25, 3.95, 1.75, .25, KEYSTONE)
    slab(0, 7.6, top, .95, .5, .3, KEYSTONE)        # plain base, its carved eagle left out
    w = m.wall(at(-.97, 7.3), at(.97, 7.3))
    w.panel(.97, FLOOR, 1.94, 2.65, BRONZE, 0)
    w.panel(.97, FLOOR + 2.65, 1.94, 3.2, BLOCK, 0)
    for s in (.5, 1.44):
        w.panel(s, FLOOR + 1.1, .66, 1.1, LAMP, .03)
    if m.detail:
        for i in range(1, 7):
            w.panel(1.94 * i / 7, FLOOR + 2.65, .045, 3.2, "4f5d61", .03)
        for i in range(12):
            w.panel(.97, FLOOR + 2.65 + 3.2 * i / 12, 1.94, .045, "4f5d61", .034)
        w.panel(.97, FLOOR, .05, 2.6, "15181a", .04)
    x, y = at(0, 8.9)
    m.light(x, y, 3.2, 5, "ffcf94")

    # Planters follow the curve of the lobby on each side
    n = 7 if m.detail else 4
    for a, b in ((-84, -59.5), (-30.5, -4)):
        arc = [radians(a + (b - a) * i / n) for i in range(n + 1)]
        ring = [(8.5 * cos(t), 8.5 * sin(t)) for t in arc] + [(7 * cos(t), 7 * sin(t)) for t in arc[::-1]]
        m.prism(ring, FLOOR, 2.6, STUCCO, leaf("6f8a4d"))
    for x, y, z in ((3.3, -7.2, 3.6), (1.9, -7.7, 2.9), (7.35, -3.1, 2.9), (7.85, -1.9, 3.2)):
        m.tree(x, y, 2.6, z, "palm")

    # Broad marble steps, four risers around the corner
    n = 32 if m.detail else 16
    for i in range(4):
        r = 11.4 - .35 * i
        arc = [(1 + r * cos(radians(-100 + 142 * j / n)), -1 + r * sin(radians(-100 + 142 * j / n))) for j in range(n + 1)]
        m.prism(arc + [(1, 2), (-.5, -6)], 0, FLOOR * (i + 1) / 4, MARBLE, PAVING if i == 3 else None)
    if m.detail:
        for a in (-78, -40):
            c, s = cos(radians(a)), sin(radians(a))
            p, q = [(1 + r * c, -1 + r * s) for r in (10.2, 11.7)]
            m.beam((*p, FLOOR + .9), (*q, .9), .03, IRON, 5)
            m.beam((*p, FLOOR), (*p, FLOOR + .9), .03, IRON, 5)
            m.beam((*q, 0), (*q, .9), .03, IRON, 5)


def railing(m, a, b, n, h=.95):
    for i in range(n + 1):
        p = [u + (v - u) * i / n for u, v in zip(a, b)]
        m.beam(p, (p[0], p[1], p[2] + h), .03, IRON, 4)
        if i:
            for u, v in ((0, 1), (1, 0)):
                m.beam((old[0], old[1], old[2] + .1 + u * (h - .15)), (p[0], p[1], p[2] + .1 + v * (h - .15)), .015, IRON, 4)
        old = p
    for z in (.1, h):
        m.beam((*a[:2], a[2] + z), (*b[:2], b[2] + z), .025, IRON, 4)


def grounds(m):
    # Ramp along 13th Street
    x0, x1, s, n = -10.3, -.2, -12.7, -11
    m.quad((x0, s, .1), (x1, s, FLOOR), (x1, n, FLOOR), (x0, n, .1), PAVING)
    m.quad((x0, s, 0), (x1, s, 0), (x1, s, FLOOR), (x0, s, .1), MARBLE)
    m.quad((x0, n, 0), (x0, s, 0), (x0, s, .1), (x0, n, .1), MARBLE)
    # Raised walk before the arcade
    m.box(14.75, 16.7, 0, 6.3, 23.2, .55, MARBLE, top=PAVING)
    m.box(11.98, 17.2, .55, .7, 22.2, .2, MARBLE)
    for i in range(2):
        m.box(18.05 + .16 * (1 - i), 24.2, 0, .3 + .32 * (1 - i), 3.4, .18 * (i + 1), MARBLE)
    for a, b in ((6.6, 13.2), (14.6, 21.4)):
        m.box(15.6, (a + b) / 2, .55, 3.2, b - a, .06, LAWN)
    m.box(-15.2, -12.75, 0, 8.6, 3.1, .13, LAWN)
    m.box(18.0, 34, 0, 1.5, 11, .13, LAWN)
    for x, y, z in ((16.2, 11.6, 6.2), (16.3, 21.2, 6.0)):
        m.tree(x, y, .55, z)
    if m.detail:
        railing(m, (x0, s + .05, .1), (x1, s + .05, FLOOR), 7)
        railing(m, (17.8, 5.3, .55), (17.8, 22.3, .55), 11)
        for y in (29.6, 38.2):
            m.dome(18, y, 0, .6, 1.0, leaf("5b7a43"), 8, 3)
    # Flagpole
    x, y, top = -6.6, -13.6, 14
    m.column(x, y, 0, .35, .35, KEYSTONE, 10)
    m.beam((x, y, .3), (x, y, top), .075, metal("d5d8d8"), 6, .045)
    m.dome(x, y, top, .12, .2, metal("d9b75e"), 8, 3)
    for i in range(7):
        a, b = top - .25 - .2 * i, top - .45 - .2 * i
        t = washed("b8464a" if i % 2 == 0 else "f1ede4")
        for d in (-.012, .012):
            p = [(x + .08, y + d, b), (x + 2.6, y + d, b), (x + 2.6, y + d, a), (x + .08, y + d, a)]
            m.quad(*(p if d < 0 else p[::-1]), t)
    for d in (-.03, .03):
        p = [(x + .08, y + d, top - 1.05), (x + 1.1, y + d, top - 1.05), (x + 1.1, y + d, top - .25), (x + .08, y + d, top - .25)]
        m.quad(*(p if d < 0 else p[::-1]), washed("3f5378"))


def build(m):
    blocks(m)
    rooftop(m)
    loggia(m)
    gable(m)
    rotunda(m)
    entrance(m)
    grounds(m)
