"""Old Billingsgate, Horace Jones's 1870s riverside market hall.

The street front (north) is on the negative Y side and the Thames front is on
positive Y, so +X runs west. Placement follows a generalized OS outline.
Heights, bays and roof forms are estimates made by eye from public photographs.
"""
from math import cos, pi, sin

from art import (ashlar, brass, brick, glass, metal, pavers, shingle,
                 standing_seam, warm)

GROUND = [[-27.75, -29.05], [33.7, -29.05], [33.7, -20.2], [27.8, -20.2], [27.8, 29.6], [-27.75, 29.6]]
PLACE = dict(
    name="Old Billingsgate",
    at=[-0.0840416, 51.5089076],
    angle=172.8,
    group="attraction",
    view=[0, 4, 7, 18.1, 58, -27],
    detail=60,
    replace=[[[-27.25, -28.65], [33.3, -28.65], [33.3, -20.65], [27.25, -20.65],
              [27.25, 28.65], [-27.25, 28.65]]],
    lot=dict(ground=GROUND, surface="plaza"),
)

BRICK = brick("c39d58")
SIDE = brick("a98854")
STONE = ashlar("ddd4c1")
TRIM = "e3dbc9"
LEAD = standing_seam("98a4b0")
CAP = "a9b4be"
SLATE = shingle("5d6069")
TILE = shingle("83705f")
DECK = "777a7c"
STEEL = metal("4d5a6c")
PLANT = "aeb6bb"
PALE = "e9ebe8"
PANE = glass("35434c")
LAMP = warm("3b4950")
GOLD = brass("e2b44a")
LOUVRE = "4b4d4e"

E, W, N, S = -27.25, 27.25, -28.65, 28.65
NW = 33.3                         # outer side of the north-west pavilion
TOWER = 8.6
ARCADE0, ARCADE1 = -17.5, 23.8    # street arcade between its pavilions
BAY = (ARCADE1 - ARCADE0) / 13
MID = (ARCADE0 + ARCADE1) / 2


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def grow(ring, d):
    """Offset a convex anticlockwise ring outward, with mitred corners."""
    out = []
    for p, q, r in zip(ring[-1:] + ring[:-1], ring, ring[1:] + ring[:1]):
        def normal(a, b):
            x, y = b[0] - a[0], b[1] - a[1]
            k = (x * x + y * y) ** .5
            return y / k, -x / k
        (a, b), (c, e) = normal(p, q), normal(q, r)
        k = d / (1 + a * c + b * e)
        out.append((q[0] + (a + c) * k, q[1] + (b + e) * k))
    return out


def band(m, ring, z, h, out, tint=TRIM):
    m.prism(grow(ring, out), z, z + h, tint, bottom=m.detail)


def hip(m, x0, y0, x1, y1, z, top, tint, end=None):
    """A hipped roof with its ridge along the longer side."""
    a, b, c, d = [(*p, z) for p in rect(x0, y0, x1, y1)]
    if x1 - x0 >= y1 - y0:
        e = end or (y1 - y0) / 2
        p, q = (x0 + e, (y0 + y1) / 2, top), (x1 - e, (y0 + y1) / 2, top)
        m.quad(a, b, q, p, tint)
        m.quad(c, d, p, q, tint)
        m.tri(b, c, q, tint)
        m.tri(d, a, p, tint)
    else:
        e = end or (x1 - x0) / 2
        p, q = ((x0 + x1) / 2, y0 + e, top), ((x0 + x1) / 2, y1 - e, top)
        m.quad(b, c, q, p, tint)
        m.quad(d, a, p, q, tint)
        m.tri(a, b, p, tint)
        m.tri(c, d, q, tint)


def sash(m, w, s, z, h, lit=False, width=1.1, key=True):
    w.panel(s, z - .15, width + .5, h + .4, TRIM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .13)
    if m.detail:
        w.panel(s, z + h / 2 - .05, width, .1, TRIM, .17)
        w.box(s, z - .28, width + .6, .4, .16, TRIM)
        if key:
            w.box(s, z + h + .02, .34, .36, .45, TRIM)


def arch(m, w, s, spring, bay, lit=False):
    """One bay of the open arcade, with its stone archivolt and iron fanlight."""
    r = bay * .345
    n = 10 if m.detail else 5
    w.arch(s, 0, 2 * r + .7, spring + r + .35, TRIM, .05, n)
    w.arch(s, .1, 2 * r, spring + r - .1, LAMP if lit else PANE, .13, n)
    if m.detail:
        w.panel(s, spring - .08, 2 * r, .16, LOUVRE, .17)
        for u in (-.5, 0, .5):
            w.panel(s + u * r, .1, .07, spring - .1, LOUVRE, .17)
        for a in (pi / 4, pi / 2, 3 * pi / 4):
            c, d = cos(a), sin(a)
            m.beam(w.pt(s, spring, .17), w.pt(s + r * c, spring + r * d, .17), .04, LOUVRE, 3)
        w.box(s, spring + r - .05, .42, .5, .75, TRIM)


def piers(m, w, at, bay, spring):
    for s in at:
        if m.detail:
            w.box(s, 0, bay * .31, .5, spring - .2, STONE)
        else:
            m.box(*w.xy(s), 0, bay * .31, .5, spring - .2, STONE, w.angle, False, False)
        w.box(s, spring - .2, bay * .31 + .22, .72, .28, TRIM)


def bullseye(m, x, y, z, side, k=1.0):
    """A stone roof dormer with a round window. `side` is +1 for the river."""
    m.box(x, y, z, 1.75 * k, 1.5 * k, 1.75 * k, TRIM, bottom=False)
    w = (m.wall((x + 1.1 * k, y + .75 * k), (x - 1.1 * k, y + .75 * k)) if side > 0 else
         m.wall((x - 1.1 * k, y - .75 * k), (x + 1.1 * k, y - .75 * k)))
    n = 12 if m.detail else 6
    c = 1.1 * k
    def disc(r, out, tint):
        ring = [(c + r * cos(2 * pi * i / n), z + .95 * k + r * 1.15 * sin(2 * pi * i / n)) for i in range(n)]
        for i in range(1, n - 1):
            m.tri(*[w.pt(*ring[j], out) for j in (0, i, i + 1)], tint)
    disc(.5 * k, .06, PANE)
    if m.detail:
        w.box(c, z, 2.3 * k, .3, .35 * k, TRIM)
    # A low curved cap over the opening.
    p = [(-1.05, 1.75), (1.05, 1.75), (.62, 2.18), (-.62, 2.18)]
    a, b = y - .75 * k, y + .9 * k
    if side < 0:
        a, b = y - .9 * k, y + .75 * k
    lo = rect(x - 1.05 * k, a, x + 1.05 * k, b)
    hi = rect(x - .6 * k, a, x + .6 * k, b)
    m.prism(lo, z + 1.75 * k, z + 2.2 * k, TRIM, roof=hi)
    m.column(x, y + side * .3, z + 2.2 * k, .22 * k, .65 * k, TRIM, n=5, upper=.06)


def urn(m, x, y, z):
    m.column(x, y, z, .28, .45, TRIM, n=6 if m.detail else 3, upper=.2, cap=False)
    m.column(x, y, z + .45, .38, .75, TRIM, n=6 if m.detail else 3, upper=.1)


def river_tower(m, sgn):
    x0, x1 = sorted((sgn * (W - TOWER), sgn * W))
    y0, y1 = S - TOWER, S
    ring = rect(x0, y0, x1, y1)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    m.sides(ring, 0, ring, 3.6, STONE)
    m.sides(ring, 3.6, ring, 15.1, BRICK)
    for z, h, out in ((3.55, .3, .2), (7.1, .32, .22), (11.05, .4, .38), (14.95, .55, .55)):
        band(m, ring, z, h, out)
    front = m.wall((x1, y1), (x0, y1))
    outer = m.wall((x0, y0), (x0, y1)) if sgn > 0 else m.wall((x1, y1), (x1, y0))
    outer = m.wall((x1, y0), (x1, y1)) if sgn > 0 else m.wall((x0, y1), (x0, y0))
    levels = ((.7, 2.1), (4.45, 1.95), (7.95, 2.3), (11.95, 2.25))
    for j, (z, h) in enumerate(levels):
        for i, s in enumerate((2.0, 4.3, 6.6)):
            sash(m, front, s, z, h, (i * 3 + j * 5 + (sgn > 0)) % 7 == 1, 1.2)
        for i, s in enumerate((2.0, 6.6)):
            sash(m, outer, s, z, h, (i * 3 + j * 4 + (sgn > 0)) % 9 == 2, 1.1)
        if j:
            # The carved panels stay as blank frames.
            outer.panel(4.3, z - .1, 1.2, h + .2, TRIM, .06)
            for w in (front, outer):
                for s in (.42, w.length - .42):
                    w.box(s, z - .55, .62, .24, h + 1.0, TRIM)
    # Balustrade, square dome, louvred lantern and golden fish vane.
    if m.detail:
        for a, b in ((front, 13), (outer, 13)):
            for i in range(b):
                a.box(.5 + (a.length - 1) * i / (b - 1), 15.5, .16, .16, .55, TRIM, -.15)
            a.box(a.length / 2, 16.05, a.length, .3, .18, TRIM, -.15)
    else:
        for a in (front, outer):
            a.panel(a.length / 2, 15.5, a.length, .7, TRIM, .02)
    base = grow(ring, -.75)
    old, z = base, 15.5
    for t in ((.35, .7, 1) if not m.detail else (.2, .4, .6, .8, 1)):
        a = t * pi / 2 * .82
        new, top = grow(base, -2.35 * (1 - cos(a)) / (1 - cos(pi / 2 * .82))), 15.5 + 3.0 * sin(a) / sin(pi / 2 * .82)
        m.sides(old, z, new, top, LEAD)
        old, z = new, top
    m.cap(old, z, CAP)
    top = grow(old, -.25)
    m.sides(top, z, top, z + .55, LOUVRE)
    eave = grow(old, .12)
    m.prism(eave, z + .55, z + 1.55, CAP, roof=grow(old, -1.05), bottom=True)
    m.box(cx, y1 - .75, 15.5, 1.15, 1.3, 1.95, TRIM)
    m.prism(rect(cx - .8, y1 - 1.45, cx + .8, y1 + .05), 17.45, 17.95, TRIM,
            roof=rect(cx - .1, y1 - 1.45, cx + .1, y1 + .05))
    river = m.wall((cx + .6, y1 - .1), (cx - .6, y1 - .1))
    river.panel(.6, 15.95, .6, 1.2, PANE, .05)
    for x in (x0 + .65, x1 - .65):
        m.box(x, y0 + 2.3, 15.4, 1.0, 2.6, 3.1, STONE)
        m.box(x, y0 + 2.3, 18.5, 1.25, 2.85, .3, TRIM)
    for x in (x0, x1):
        urn(m, x + (.3 if x == x0 else -.3), y1 - .3, 15.5)
    v = 20.05
    m.beam((cx, cy, v), (cx, cy, 22.45), .07, LOUVRE, 4)
    n, r = (7, 5) if m.detail else (4, 3)
    m.ellipsoid(cx, cy, 22.6, .95, .2, .3, GOLD, n, r)
    for q in (1, -1):
        m.tri((cx + .75, cy + .02 * q, 22.6), (cx + 1.35, cy + .02 * q, 22.6 + .42 * q),
              (cx + 1.15, cy + .02 * q, 22.6), GOLD)
        m.tri((cx + 1.15, cy - .02 * q, 22.6), (cx + 1.35, cy - .02 * q, 22.6 + .42 * q),
              (cx + .75, cy - .02 * q, 22.6), GOLD)
    m.box(cx, cy, 21.35, 1.7, .08, .08, GOLD)
    m.box(cx, cy, 21.35, .08, 1.7, .08, GOLD)
    for a in (-1, 1):
        m.column(cx + a * 1.75, y1 - 3.1, z, .24, .85, GOLD, n=5, upper=.08)


def river_range(m):
    x0, x1, y0, y1 = -W + TOWER, W - TOWER, 19.3, 28.15
    m.quad((x1, y1, 0), (x0, y1, 0), (x0, y1, 11.1), (x1, y1, 11.1), BRICK)
    m.quad((x0, y0, 9.4), (x1, y0, 9.4), (x1, y0, 11.5), (x0, y0, 11.5), SIDE)
    w = m.wall((x1, y1), (x0, y1))
    bay = w.length / 11
    for i in range(11):
        s = bay * (i + .5)
        arch(m, w, s, 3.85, bay, i in (1, 4, 5, 9))
        sash(m, w, s, 7.85, 2.25, i in (2, 7), 1.1)
    piers(m, w, [bay * i for i in range(1, 11)] + [.32, w.length - .32], bay, 3.85)
    c = w.length / 2
    w.box(c, 7.05, w.length, .4, .32, TRIM)
    w.box(c, 11.0, w.length, .9, .5, TRIM)
    # The curved lead roof turns down at both ends.
    n = 7 if m.detail else 4
    def ring(a):
        d, e = 4.2 * (1 - cos(a)), 3.7 * (1 - cos(a))
        return rect(x0 + .1 + e, y0 + d, x1 - .1 - e, 28.05 - d), 11.5 + 3.55 * sin(a)
    for i in range(n):
        (a, u), (b, v) = ring(pi / 2 * i / n), ring(pi / 2 * (i + 1) / n)
        m.sides(a, u, b, v, LEAD)
    a, u = ring(pi / 2)
    m.cap(a, u, CAP)
    if m.detail:                  # raised rolls between the lead sheets
        for i in range(1, 22):
            x = x0 + 3.9 + (x1 - x0 - 7.8) * i / 22
            for j in range(n):
                p, q = pi / 2 * j / n, pi / 2 * (j + 1) / n
                f = lambda t: (28.09 - 4.2 * (1 - cos(t)), 11.54 + 3.55 * sin(t))
                (ya, za), (yb, zb) = f(p), f(q)
                m.quad((x + .05, ya, za), (x - .05, ya, za), (x - .05, yb, zb), (x + .05, yb, zb), "7f8b98")
    for i in (-4, -2, 0, 2, 4):
        bullseye(m, i * bay, 27.35, 11.5, 1, 1.45 if i == 0 else 1.0)


def pavilion_ring(sgn):
    """Street pavilion with its outer corner rounded in three facets."""
    r = 3.2
    if sgn < 0:                   # north-east
        x, inner = E, ARCADE0
        arc = [(x + r - r * cos(a), N + r - r * sin(a)) for a in (0, 25 * pi / 180, 65 * pi / 180, pi / 2)]
        return arc + [(inner, N), (inner, N + 8), (x, N + 8)]
    x, inner = NW, ARCADE1
    arc = [(x - r + r * sin(a), N + r - r * cos(a)) for a in (0, 25 * pi / 180, 65 * pi / 180, pi / 2)]
    return arc + [(x, N + 8), (inner, N + 8), (inner, N)]


def street_pavilion(m, sgn):
    ring = pavilion_ring(sgn)
    m.sides(ring, 0, ring, 4.3, STONE)
    m.sides(ring, 4.3, ring, 12.5, BRICK)
    band(m, ring, 4.2, .35, .18)
    band(m, ring, 7.65, .35, .3)
    band(m, ring, 11.1, .9, .12)
    band(m, ring, 12.0, .55, .5)
    x0, x1 = min(p[0] for p in ring), max(p[0] for p in ring)
    front = m.wall((x0, N), (x1, N))
    corner = m.wall(ring[1], ring[2])
    side = m.wall((E, N + 8), (E, N)) if sgn < 0 else m.wall((NW, N), (NW, N + 8))
    f = (5.0, 7.7) if sgn < 0 else (front.length - 7.7, front.length - 5.0)
    d = 2.6 if sgn < 0 else 5.4
    for j, (z, h) in enumerate(((5.05, 2.1), (8.45, 2.2))):
        spots = [(front, f[0]), (front, f[1]), (corner, corner.length / 2), (side, d)]
        for i, (w, s) in enumerate(spots):
            sash(m, w, s, z, h, (i + 3 * j + (sgn > 0)) % 5 == 1, 1.15)
        ends = (3.5, front.length - .4) if sgn < 0 else (.4, front.length - 3.5)
        for w, s in ((front, ends[0]), (front, ends[1]), (side, 4.5 if sgn < 0 else 3.5),
                     (side, .4 if sgn < 0 else 7.6)):
            w.box(s, z - .45, .6, .24, h + 1.0, TRIM)
    if m.detail:
        for s in f:
            front.panel(s, .7, 1.5, 2.6, "cbc2b0", .05)
        for z in (.9, 1.7, 2.5, 3.3):
            for a, b in ((ring[0], ring[1]), (ring[1], ring[2]), (ring[2], ring[3])):
                q = m.wall(a, b)
                q.panel(q.length / 2, z, q.length, .07, "b9b09f", .04)
    # Slate mansard with a small upper hip.
    base = rect(x0 + .8, N + .8, x1 - .8, N + 7.8)
    up = grow(base, -1.25)
    m.sides(base, 12.5, up, 15.4, SLATE)
    m.prism(grow(up, .1), 15.4, 15.6, CAP)
    hip(m, up[0][0], up[0][1], up[2][0], up[2][1], 15.6, 16.4, SLATE)
    bullseye(m, front.xy(sum(f) / 2)[0], N + 1.05, 12.5, -1, 1.05)
    cx = x0 + 1.8 if sgn < 0 else x1 - 1.8
    bullseye(m, cx, N + 1.8, 12.5, -1, 1.05)
    for p in ((x0 + .5 if sgn > 0 else x1 - .5, N + .4), (front.xy(ends[0] if sgn < 0 else ends[1])[0], N + .4)):
        urn(m, *p, 12.5)


def street_range(m):
    x0, x1, y = ARCADE0, ARCADE1, N + .3
    m.quad((x0, y, 0), (x1, y, 0), (x1, y, 10.7), (x0, y, 10.7), BRICK)
    w = m.wall((x0, y), (x1, y))
    c = w.length / 2
    for i in range(13):
        if 5 <= i <= 7:
            continue
        s = BAY * (i + .5)
        arch(m, w, s, 4.1, BAY, i in (2, 9))
        sash(m, w, s, 7.4, 2.2, i in (1, 8, 11), 1.05)
    piers(m, w, [BAY * i for i in (1, 2, 3, 4, 9, 10, 11, 12)] + [.35, w.length - .35], BAY, 4.1)
    part = 5 * BAY
    for a, b in ((0, part), (w.length - part, w.length)):
        w.box((a + b) / 2, 6.55, b - a, .36, .35, TRIM)
        w.box((a + b) / 2, 10.55, b - a, .7, .55, TRIM)
    # Three-bay centre, stone below, with pediment and seated figure.
    a, b = MID - 1.5 * BAY - .35, MID + 1.5 * BAY + .35
    front = N - .1
    ring = rect(a, front, b, N + 3)
    m.sides(ring, 0, ring, 6.7, STONE)
    m.sides(ring, 6.7, ring, 11.2, BRICK)
    band(m, ring, 6.55, .4, .25)
    band(m, ring, 10.9, .6, .4)
    v = m.wall((a, front), (b, front))
    for i in range(3):
        s = .35 + BAY * (i + .5)
        arch(m, v, s, 4.1, BAY, i == 1)
        sash(m, v, s, 7.4, 2.2, i == 2, 1.05)
    piers(m, v, [.35 + BAY * i for i in (1, 2)] + [.45, v.length - .45], BAY, 4.1)
    for s in (.4, v.length - .4):
        v.box(s, 7.0, .65, .26, 3.9, TRIM)
    p, q = a - .35, b + .35
    y0, y1, z0, z1 = front - .35, N + 7.5, 11.5, 13.75
    m.tri((p, y0, z0), (q, y0, z0), (MID, y0, z1), TRIM)
    m.quad((q, y0, z0), (q, y1, z0), (MID, y1, z1), (MID, y0, z1), CAP)
    m.quad((p, y1, z0), (p, y0, z0), (MID, y0, z1), (MID, y1, z1), CAP)
    m.tri((q, y1, z0), (p, y1, z0), (MID, y1, z1), SIDE)
    if m.detail:                  # blank tympanum inside the raking cornice
        m.tri((p + 1.7, y0 - .06, z0 + .25), (q - 1.7, y0 - .06, z0 + .25), (MID, y0 - .06, z1 - .45), "bfb5a2")
    m.box(MID, y0 + .9, 12.9, 1.9, 1.5, 1.25, TRIM)
    n = 8 if m.detail else 5
    m.column(MID, y0 + .9, 14.15, .72, 1.0, TRIM, n=n, upper=.5)
    m.column(MID, y0 + .9, 15.15, .48, .8, TRIM, n=n, upper=.26)
    m.ellipsoid(MID, y0 + .9, 16.2, .24, .27, .34, TRIM, 6 if m.detail else 4, 4 if m.detail else 3)
    m.beam((MID + .75, y0 + .8, 14.15), (MID + .85, y0 + .8, 16.75), .05, LOUVRE, 3)
    for x in (p + .5, q - .5):
        m.column(x, y0 + .6, 11.5, .5, 1.6, TRIM, n=5, upper=.12)
    # Long slate roofs behind the street parapet.
    for u, v in ((x0, a), (b, x1)):
        m.quad((u, y, 10.75), (v, y, 10.75), (v, -20.0, 10.75), (u, -20.0, 10.75), DECK)
        hip(m, u + .3, N + 1.6, v - .3, -20.2, 10.8, 13.3, SLATE, 2.6)


def market_roof(m):
    """Six hipped bays each side of the raised central avenue."""
    y0, y1 = -20.0, 19.3
    pitch = (y1 - y0) / 6
    m.quad((-19.5, y0 - .65, 9.6), (W - .35, y0 - .65, 9.6), (W - .35, y1, 9.6), (-19.5, y1, 9.6), DECK)
    m.quad((W, y0 - .65, 9.6), (ARCADE0, y0 - .65, 9.6), (ARCADE0, y0 - .65, 10.75), (W, y0 - .65, 10.75), SIDE)
    for x0, x1 in ((-19.0, -3.7), (10.0, 26.5)):
        for i in range(6):
            a = y0 + pitch * i + .2
            b = a + pitch - .75
            r = rect(x0 + .35, a + .35, x1 - .35, b - .35)
            m.sides(r, 9.6, r, 10.45, PALE)
            hip(m, x0, a, x1, b, 10.4, 12.5, TILE)
            mid = (a + b) / 2
            for k in (-1, 0, 1):  # white vents face the river
                x = (x0 + x1) / 2 + k * 3.6
                f, g, z, t = mid + 1.75, mid - .5, 11.05, 12.05
                m.quad((x + .8, f, z), (x - .8, f, z), (x - .8, f, t), (x + .8, f, t), PALE)
                m.tri((x + .8, f, t), (x - .8, f, t), (x, f, t + .6), PALE)
                m.quad((x + .95, f + .1, t), (x + .95, g, t), (x, g, t + .75), (x, f + .1, t + .75), TILE)
                m.quad((x - .95, g, t), (x - .95, f + .1, t), (x, f + .1, t + .75), (x, g, t + .75), TILE)
                if m.detail:
                    m.tri((x - .8, mid + .4, t), (x - .8, f, z), (x - .8, f, t), PALE)
                    m.tri((x + .8, f, z), (x + .8, mid + .4, t), (x + .8, f, t), PALE)
    c, y0, y1 = MID, -19.8, 18.3
    foot, head = rect(c - 6.2, y0, c + 6.2, y1), rect(c - 4.5, y0, c + 4.5, y1)
    m.sides(foot, 9.6, head, 13.1, glass("71818a"))
    for i in range(24 if m.detail else 8):
        y = y0 + (y1 - y0) * (i + .5) / (24 if m.detail else 8)
        t = .24 if m.detail else .42
        for q in (1, -1):
            v = [(c + q * 6.26, y - t * q, 9.6), (c + q * 6.26, y + t * q, 9.6),
                 (c + q * 4.56, y + t * q, 13.1), (c + q * 4.56, y - t * q, 13.1)]
            m.quad(*v, PALE)
    hip(m, c - 5, y0 - .2, c + 5, y1 + .4, 13.1, 15.6, TILE)
    for i in range(4):
        y = y0 + 6.5 + 7.7 * i
        for q in (1, -1):
            x, k = c + q * 3.7, c + q * .5
            m.box(c + q * 2.3, y, 13.2, 2.8, 2.0, 1.25, "8996a0", bottom=False)
            u = [(x + q * .15, y - 1.2, 14.4), (x + q * .15, y + 1.2, 14.4)]
            r0, r1 = (x + q * .15, y, 15.15), (k, y, 15.15)
            for s in (-1, 1):
                e, g = (x + q * .15, y + s * 1.2, 14.4), (k, y + s * 1.2, 14.4)
                m.quad(*((e, g, r1, r0) if s * q > 0 else (g, e, r0, r1)), TILE)
            m.tri(*(u + [r0] if q > 0 else u[::-1] + [r0]), "8996a0")


def sides(m):
    # East wall to Custom House, with slate slope and a flat plant deck behind.
    y0, y1 = N + 8, S - TOWER
    m.quad((E, y1, 0), (E, y0, 0), (E, y0, 10.1), (E, y1, 10.1), SIDE)
    m.quad((E, y1, 10.4), (E, y0, 10.4), (E + 1.5, y0, 13.3), (E + 1.5, y1, 13.3), SLATE)
    m.quad((-19.5, y0, 9.6), (-19.5, y1, 9.6), (-19.5, y1, 13.3), (-19.5, y0, 13.3), STEEL)
    m.quad((E + 1.5, y0, 13.3), (-19.5, y0, 13.3), (-19.5, y1, 13.3), (E + 1.5, y1, 13.3), DECK)
    m.quad((E, y0, 10.4), (-19.5, y0, 9.6), (-19.5, y0, 13.3), (E + 1.5, y0, 13.3), SLATE)
    m.quad((-19.5, y1, 9.6), (E, y1, 10.4), (E + 1.5, y1, 13.3), (-19.5, y1, 13.3), SLATE)
    for x in (E + 1.7, -19.65):
        m.box(x, -9.5, 13.3, .15, 21, .95, STEEL)
    for i, (d, h) in enumerate(((3.6, 1.5), (3.4, 1.2), (3.4, 1.35), (3.8, 1.6))):
        m.box(-22.4, -17.6 + 4.4 * i, 13.3, 4.4, d, h, PLANT)
        if m.detail:
            for q in (-1, 1):
                m.column(-22.4 + q * 1.1, -17.6 + 4.4 * i, 13.3 + h, .75, .18, LOUVRE, n=8)
    e, w = m.wall((E, y1), (E, y0)), m.wall((W, y0), (W, y1))
    for v in (e, w):
        v.box(v.length / 2, 6.55, v.length, .24, .3, TRIM)
        v.box(v.length / 2, 10.0, v.length, .5, .42, TRIM)
        for i in range(8):
            s = 2.6 + (v.length - 5.2) * i / 7
            for j, (z, h) in enumerate(((3.6, 2.2), (7.3, 2.1))):
                v.panel(s, z, 1.4, h, LAMP if (i * 3 + j * 5 + (v is w)) % 11 == 4 else LOUVRE, .07)
                if m.detail:
                    v.box(s, z + h, 1.7, .22, .22, TRIM)
    m.quad((W, y0, 0), (W, y1, 0), (W, y1, 10.42), (W, y0, 10.42), SIDE)
    m.quad((W - .35, y1, 9.6), (W - .35, y0, 9.6), (W - .35, y0, 10.42), (W - .35, y1, 10.42), SIDE)


def build(m):
    m.cap(list(map(tuple, GROUND)), .04, pavers("a59c8d"))
    sides(m)
    market_roof(m)
    street_range(m)
    river_range(m)
    for sgn in (-1, 1):
        street_pavilion(m, sgn)
        river_tower(m, sgn)
    for x in (-13.5, -4.5, 4.5, 13.5):
        m.light(x, S + .6, 2.6, 5, "ffc27a")
