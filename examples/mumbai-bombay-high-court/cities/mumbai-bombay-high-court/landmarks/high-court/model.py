"""Bombay High Court, Fort, Mumbai. James A. Fuller, 1871-78.

+X runs south along the building and +Y runs east, so the Oval Maidan front
faces negative Y. The origin is under the central tower. The plan is mirrored
about X = 0 from the surveyed halves.
"""
from math import cos, pi, sin

from art import ashlar, circle, clay, glass, metal, rectangle, warm, washed

HALF = [(14.5, -16.8), (14.5, -7.5), (38.2, -7.5), (38.2, -11.4), (46.4, -11.4), (46.4, -14.2),
        (65, -14.2), (65, -4.5), (80, -4.5), (80, 25.7), (57.8, 25.7), (57.8, 6.8), (40.2, 6.8),
        (40.2, 12.2), (20.6, 12.2), (20.6, 6.8), (11, 6.8), (11, 11), (6.5, 11), (6.5, 15.6)]
OUTLINE = [(-x, y) for x, y in HALF[::-1]] + HALF
PORCH = [(-5.9, -16.8), (-5.9, -25.4), (-3.2, -28.2), (3.2, -28.2), (5.9, -25.4), (5.9, -16.8)]

PLACE = dict(
    name="Bombay High Court", at=[72.8303918, 18.9311303], angle=-97.2, group="attraction",
    view=[0, -4, 17, 18.05, 62, 62], detail=110,
    replace=[OUTLINE[:20] + PORCH[1:5] + OUTLINE[20:]],
    lot=dict(ground=[(-86.2, -10.5), (-66.2, -10.5), (-66.2, -15.6), (-20.8, -15.6), (-20.8, -20.8), (-7.1, -20.8), (-7.1, -29.4),
                     (7.1, -29.4), (7.1, -20.8), (20.8, -20.8), (20.8, -15.6), (66.2, -15.6), (66.2, -10.5), (86.2, -10.5),
                     (86.2, 27.2), (56.4, 27.2), (56.4, 16.8), (-56.4, 16.8), (-56.4, 27.2), (-86.2, 27.2)], surface="plaza"),
)

BASALT = ashlar("696560")
DARK = ashlar("57534f")
BUFF = "d3ad82"
STONE = washed("d8b995")
RED = "a75a43"
TILE = clay("a35a44")
SPIRE = "6d6862"
DECK = "8c8175"
PANE = glass("38393b")
LAMP = warm("51483d")
GABLE = warm("d9c6a4")
IRON = metal("4c4d4e")

TOP = 23.9
FLOORS = [(.9, 4.0, 1), (6.3, 4.6, 1), (12.3, 4.5, 1), (18.3, 3.0, 1.7)]


def point(m, w, s, z, width, h, tint, out):
    """A pointed opening. The head springs at just under two widths' radius."""
    r = width / 2
    rise = min(1.55 * r, h * .5)
    p = [(-r, 0), (r, 0), (r, h - rise)]
    if m.detail:
        p += [(.64 * r, h - .38 * rise), (0, h), (-.64 * r, h - .38 * rise)]
    else:
        p += [(0, h)]
    p += [(-r, h - rise)]
    p = [w.pt(s + a, z + b, out) for a, b in p]
    for a, b in zip(p[1:], p[2:]):
        m.tri(p[0], a, b, tint)


def occupied(seed, floor, i):
    return (seed * 7 + floor * 5 + i * 11 + i * i * 3) % 9 < 2


def arcade(m, w, s0, s1, floor, seed):
    """One group of verandah arches between two piers."""
    z, h, k = FLOORS[floor]
    n = max(1, round((s1 - s0) / 3.15 * k))
    step = (s1 - s0) / n
    if not m.detail:
        w.panel((s0 + s1) / 2, z - .3, s1 - s0, h + .3, BUFF, .05)
    for i in range(n):
        s = s0 + (i + .5) * step
        lamp = occupied(seed, floor, i)
        if m.detail:
            point(m, w, s, z, step * .98, h + .35, BUFF, .06)
            point(m, w, s, z, step * .70, h - .1, LAMP if lamp else PANE, .11)
            if i and floor:
                w.panel(s - step / 2, z, step * .17, h * .5, RED if floor == 2 else STONE, .15)
        elif lamp:
            w.panel(s, z, step * .7, h * .82, LAMP, .16)
    if m.detail and floor:
        w.panel((s0 + s1) / 2, z, s1 - s0, .75, STONE, .19)
    if not m.detail:
        w.panel((s0 + s1) / 2, z, (s1 - s0) * .93, h * .82, PANE, .11)


def facade(m, a, b, seed):
    w = m.wall(a, b)
    if w.length < 5:
        return
    margin = 3.4 if w.length > 14 else 1.1
    usable = w.length - 2 * margin
    groups = max(1, round(usable / 11.5))
    pier = 1.7
    size = (usable - pier * (groups - 1)) / groups
    for g in range(groups):
        s0 = margin + g * (size + pier)
        for floor in range(4):
            arcade(m, w, s0, s0 + size, floor, seed * 3 + g)
        if g and m.detail:
            w.box(s0 - pier / 2, 0, .9, .5, TOP - 1.2, DARK)
    if margin > 3 and m.detail:
        for s in (2.35, w.length - 2.35):
            for floor in range(1, 4):
                z, h, _ = FLOORS[floor]
                point(m, w, s, z + .7, 1.15, 2.5, BUFF, .06)
                point(m, w, s, z + .8, .65, 2.0, PANE, .11)


def courses(m, ring, levels):
    """Pale corbelled courses that tie the long fronts together."""
    for a, b in zip(ring, ring[1:] + ring[:1]):
        w = m.wall(a, b)
        for z, h, out in levels:
            w.panel(w.length / 2, z, w.length + 2 * out, h, BUFF, out)


def hip(m, x0, y0, x1, y1, z, top, tint=TILE):
    """A hipped roof with its ridge along the longer side."""
    w, d = x1 - x0, y1 - y0
    k = min(w, d) * .48
    if w > d:
        r0, r1 = (x0 + k, (y0 + y1) / 2, top), (x1 - k, (y0 + y1) / 2, top)
        a, b, c, e = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    else:
        r0, r1 = ((x0 + x1) / 2, y0 + k, top), ((x0 + x1) / 2, y1 - k, top)
        a, b, c, e = (x1, y0, z), (x1, y1, z), (x0, y1, z), (x0, y0, z)
    m.quad(a, b, r1, r0, tint)
    m.quad(c, e, r0, r1, tint)
    m.tri(b, c, r1, tint)
    m.tri(e, a, r0, tint)


def dormer(m, x, y, z, dx, dy, width, h, depth, face):
    """A steep triangular dormer. (dx, dy) points out from the roof."""
    r = width / 2
    a, b = (x - dy * -r, y + dx * -r, z), (x + dy * -r, y - dx * -r, z)
    top = (x, y, z + h)
    back = (x - dx * depth, y - dy * depth, z + h)
    m.tri(b, a, top, BASALT if face is GABLE else DARK)
    for p, q in ((a, back), (back, b)):
        m.tri(p, q, top, TILE)
    lift = .07
    k = .68
    inner = [(x + (p[0] - x) * k + dx * lift, y + (p[1] - y) * k + dy * lift, z + .12 * h) for p in (b, a)]
    m.tri(*inner, (x + dx * lift, y + dy * lift, z + h * .8), face)


def finial(m, x, y, z, h):
    m.column(x, y, z, .16, h, SPIRE, 4)
    m.box(x, y, z + h * .55, .8, .22, .26, SPIRE)
    m.box(x, y, z + h * .55, .22, .8, .26, SPIRE)


def octagon(m, x, y, z, r, h, tint, upper=None, cap=False):
    m.column(x, y, z, r, h, tint, 8, upper, None if cap else False, pi / 8)


def faces(m, x, y, r):
    return m.walls(circle(x, y, r, 8, pi / 8))


def stair_tower(m, side):
    """Judges' stair, with a glazed lantern, tall spire and standing figure."""
    x, y = side * 15.6, -15.8
    octagon(m, x, y, 0, 3.9, 20.6, BASALT)
    octagon(m, x, y, 20.6, 4.25, .5, BUFF, cap=True)
    octagon(m, x, y, 21.1, 3.7, 7.1, BASALT)
    for i, w in enumerate(faces(m, x, y, 3.7)):
        point(m, w, w.length / 2, 21.7, 2.35, 5.9, STONE, .05)
        point(m, w, w.length / 2, 21.9, 1.25, 4.4, LAMP if i % 3 == 0 else PANE, .10)
    if m.detail:
        for i, w in enumerate(faces(m, x, y, 3.9)):
            w.panel(w.length / 2, 5 + i % 4 * 3.2, .7, 1.9, BUFF, .05)
            w.panel(w.length / 2, 5.2 + i % 4 * 3.2, .4, 1.5, PANE, .09)
    octagon(m, x, y, 28.2, 4.35, .45, DARK, cap=True)
    octagon(m, x, y, 28.65, 4.2, 12.6, SPIRE, .45)
    octagon(m, x, y, 41.1, .75, .5, DARK, cap=True)
    # The figures are reduced to a robed outline.
    m.column(x, y, 41.6, .55, 2.3, SPIRE, 6, .34)
    m.column(x, y, 43.9, .25, .55, SPIRE, 6)


def end_tower(m, side):
    x, y = side * 81.4, -5.2
    octagon(m, x, y, 0, 3.55, 17.4, BASALT)
    octagon(m, x, y, 17.4, 3.85, .45, BUFF, cap=True)
    octagon(m, x, y, 17.85, 3.2, 7.4, BASALT)
    for i, w in enumerate(faces(m, x, y, 3.2)):
        point(m, w, w.length / 2, 18.4, 2.0, 6.0, STONE, .05)
        point(m, w, w.length / 2, 18.6, 1.1, 4.7, LAMP if i % 4 == 1 else PANE, .10)
        # Steep gables ring the foot of each spire.
        a, b = w.pt(-.05, 25.1, .12), w.pt(w.length + .05, 25.1, .12)
        top = w.pt(w.length / 2, 28.6, .12)
        m.tri(a, b, top, STONE if m.detail else BASALT)
        if m.detail:
            m.tri(w.pt(.35, 25.3, .17), w.pt(w.length - .35, 25.3, .17), w.pt(w.length / 2, 27.8, .17), DARK)
        back = (x, y, 28.6)
        m.tri(b, back, top, SPIRE)
        m.tri(back, a, top, SPIRE)
    octagon(m, x, y, 25.2, 3.0, 11.3, SPIRE, .22)
    finial(m, x, y, 36.4, 1.6)


def tower(m):
    r = 10.2
    ring = rectangle(0, 0, 2 * r, 2 * r)
    m.prism(ring, TOP, 36.9, BASALT, cap=False)
    for i, w in enumerate(m.walls(ring)):
        c = w.length / 2
        # Tall screen of columns beneath a saw-tooth frieze.
        w.panel(c, 26.2, 13.2, 7.9, STONE, .06)
        w.panel(c, 26.8, 12.0, 6.4, RED, .10)
        for j in range(8):
            s = c + (j - 3.5) * 1.5
            tint = LAMP if j not in (2, 5) else PANE
            if m.detail:
                point(m, w, s, 27.0, 1.02, 5.7, tint, .15)
            else:
                w.panel(s, 27.0, 1.0, 5.2, tint, .15)
        w.panel(c, 34.4, 2 * r, 1.9, STONE, .10)
        if m.detail:
            for j in range(16):
                s = 2.2 + (j + .5) * (2 * r - 4.4) / 16
                m.tri(w.pt(s - .36, 35.9, .15), w.pt(s, 34.7, .15), w.pt(s + .36, 35.9, .15), DARK)
    m.box(0, 0, 36.6, 22, 22, .6, STONE)
    e, t, z0, z1 = 10.7, 2.7, 37.2, 51.8
    m.prism(rectangle(0, 0, 2 * e, 2 * e), z0, z1, TILE, DECK, rectangle(0, 0, 2 * t, 2 * t))
    slope = (e - t) / (z1 - z0)
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        for s, z, width, h in ((-3.1, 39.9, 3.5, 3.5), (3.1, 39.9, 3.5, 3.5), (0, 44.9, 2.9, 3.0)):
            d = e - slope * (z - z0) + .15
            dormer(m, dx * d - dy * s, dy * d + dx * s, z, dx, dy, width, h, slope * h + .15, GABLE)
    for x in (-r, r):
        for y in (-r, r):
            octagon(m, x, y, TOP, 2.15, 13.3, BASALT)
            if m.detail:
                octagon(m, x, y, 29.6, 2.35, .4, BUFF, cap=True)
            octagon(m, x, y, 37.2, 2.4, .4, STONE, cap=True)
            octagon(m, x, y, 37.6, 2.3, 7.7, SPIRE, .16)
            finial(m, x, y, 45.2, 1.5)
    # Iron cresting around the flat crown reaches the published height.
    for x, y in rectangle(0, 0, 5.2, 5.2):
        m.beam((x, y, 51.8), (x, y, 54.4), .10, IRON, 4)
    for z in (52.9, 54.2):
        c = rectangle(0, 0, 5.2, 5.2)
        for (x, y), (u, v) in zip(c, c[1:] + c[:1]):
            m.wire((x, y, z), (u, v, z), .07, IRON)
            if m.detail and z > 53:
                for j in range(1, 6):
                    p, q = x + (u - x) * j / 6, y + (v - y) * j / 6
                    m.wire((p, q, 51.8), (p, q, 54.3), .045, IRON)


def carriage_arch(m, w, width, spring, crown, top):
    """An open arch through one wall of the porch, with its inner face."""
    c, r = w.length / 2, width / 2
    arc = [(-r, spring), (-.64 * r, spring + .62 * (crown - spring)), (0, crown),
           (.64 * r, spring + .62 * (crown - spring)), (r, spring)]
    for out in (0, -.7):
        def quad(*p):
            p = [w.pt(c + s, z, out) for s, z in p]
            m.quad(*(p if not out else p[::-1]), BASALT)
        quad((-c, 0), (-r, 0), (-r, top), (-c, top))
        quad((r, 0), (c, 0), (c, top), (r, top))
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            quad((a, za), (b, zb), (b, top), (a, top))
    path = [(-r, 0)] + arc + [(r, 0)]
    for (a, za), (b, zb) in zip(path, path[1:]):
        m.quad(w.pt(c + a, za), w.pt(c + a, za, -.7), w.pt(c + b, zb, -.7), w.pt(c + b, zb), BUFF)
        if m.detail:
            k = 1 + .3 / r
            lift = .3 if za >= spring else 0
            rise = .3 if zb >= spring else 0
            m.quad(w.pt(c + a, za, .06), w.pt(c + b, zb, .06),
                   w.pt(c + b * k, zb + rise, .06), w.pt(c + a * k, za + lift, .06), BUFF)


def porch(m):
    ring = PORCH
    m.prism(ring, 6.2, 27.0, BASALT, DECK)
    m.cap(ring[::-1], 6.2, STONE)
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        c = w.length / 2
        front = i == 2
        # The judges' drive runs beneath the porch from side to side.
        carriage_arch(m, w, 5.4 if w.length > 7 else w.length * .68, 3.0, 5.6, 6.2)
        n = 1 if w.length < 7 else 2
        for j in range(n):
            s = w.length * (j + .5) / n
            wide = min(3.2, w.length / n * .76)
            for z, h, lamp in ((8.2, 4.2, front), (14.0, 4.4, i == 3)):
                point(m, w, s, z, wide, h, BUFF, .06)
                point(m, w, s, z + .1, wide * .66, h - .7, LAMP if lamp else PANE, .11)
        if front or w.length > 7:
            w.panel(c, 19.2, w.length * .86, 6.1, STONE, .06)
            for j in range(4):
                s = c + (j - 1.5) * w.length * .2
                point(m, w, s, 19.9, w.length * .15, 3.2, LAMP if (i + j) % 4 == 0 else PANE, .11)
                if m.detail:
                    w.panel(s, 24.0, .6, .6, DARK, .11)
        for z in ((6.6, 12.8, 25.6) if m.detail else (25.6,)):
            w.panel(c, z, w.length + .2, .45, BUFF, .14)
    m.beam((0, -26.6, 27), (0, -26.6, 42), .13, "e5e2da", 5)
    for i, tint in enumerate(("2f7d46", "f2efe6", "e18a36")):
        z = 39.4 + i * .75
        for a, b in (((0, -26.6), (3.3, -26.2)), ((3.3, -26.2), (0, -26.6))):
            m.quad((*a, z), (*b, z), (*b, z + .75), (*a, z + .75), tint)


def build(m):
    m.prism(OUTLINE, 0, TOP, BASALT, DECK)
    ring = OUTLINE
    levels = [(22.5, .5, .16)] + ([(5.2, .38, .13), (11.4, .38, .13), (17.3, .34, .13), (23.6, .3, .13)]
                                  if m.detail else [])
    courses(m, ring, levels)
    for i, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1])):
        if a[1] == b[1] == -16.8:
            # The porch stands in the middle of the front block.
            facade(m, a, (-5.9, -16.8), 5)
            facade(m, (5.9, -16.8), b, 8)
        else:
            facade(m, a, b, i)
    for side in (-1, 1):
        def roof(x0, y0, x1, y1, top):
            hip(m, *((x0, y0, x1, y1) if side > 0 else (-x1, y0, -x0, y1)), TOP, top)
        roof(5, -6, 56, 5.4, 29.3)
        roof(21.8, -5.4, 39, 10.9, 30.3)
        roof(47.8, -12.8, 63.7, 6.5, 31.4)
        roof(59.2, -3.1, 78.6, 24.3, 31.6)
        for x, y in ((80, 25.7), (57.8, 25.7), (65, -14.2), (46.4, -14.2)):
            m.box(side * x, y, 0, 2.5, 2.5, 24.9, BASALT, bottom=False)
            if m.detail:
                m.box(side * x, y, 17.2, 2.8, 2.8, .4, BUFF)
                m.box(side * x, y, 24.9, 2.8, 2.8, .4, DARK)
        for x, y, dx, dy in [(17.4, -5.8, 0, -1), (43, -5.8, 0, -1), (26.5, -5.2, 0, -1), (34.3, -5.2, 0, -1),
                             (55.8, -12.6, 0, -1), (69, 24.1, 0, 1), (26.5, 10.7, 0, 1), (34.3, 10.7, 0, 1),
                             (78.4, 5, 1, 0), (78.4, 16, 1, 0), (59.4, 16, -1, 0), (47, 5.2, 0, 1)]:
            dormer(m, side * x, y, TOP, side * dx, dy, 2.6, 2.9, 3.0, PANE)
        stair_tower(m, side)
        end_tower(m, side)
    # Skylight over the public stair.
    hip(m, -4.6, 11.2, 4.6, 14.6, TOP, 25.8, glass("8296a0"))
    tower(m)
    porch(m)
    m.light(0, -22, 4.5, 8, "ffbf7c")
    for side in (-1, 1):
        m.light(side * 27, -10.5, 5, 9, "ffbf7c")
