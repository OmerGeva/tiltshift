"""Philadelphia's former Family Court Building, 1801 Vine Street, 1938-1941.

The origin is the center of the block. Vine Street and Logan Square are on the
negative Y side. Heights and extents follow the 2015 federal lidar, measured
from the Vine Street sidewalk. The ground is modeled flat.
"""
from math import cos, pi, sin

from art import (ashlar, brick, glass, leaf, metal,
                 standing_seam, warm)

PLACE = dict(
    name="Family Court Building",
    at=[-75.16948020, 39.95939403],
    angle=-9.15,
    group="attraction",
    view=[0, -4, 11, 18.15, 60, -32],
    detail=70,
    replace=[[-46.9, -32.0, 46.9, 31.9]],
    lot=dict(ground=[-58.6, -35.7, 60.4, 33.2], surface="plaza"),
)

STONE = ashlar("d3cab8")
BLOCK = ashlar("cbc1ae")          # rusticated ground floor
TRIM = "d9d1c0"
SHADE = "b9af9d"
JOINT = "a0967f"
GRANITE = "a8a49b"
RECESS = "8f8778"
FRAME = "b3a27c"                  # painted wood casements
PANE = glass("3d4850")
LAMP = warm("3d4850")             # the same glass by day, lit at night
GLOBE = warm("e9ddbd")
IRON = metal("23282a")
VERDIGRIS = metal("5f9d8c")
COPPER = standing_seam("9cc3b6")
DECK = "c3c3bf"
BUFF = brick("b8a27a")
LAWN = "7d9358"
PAVE = "bdb6a8"
STEEL = metal("a7acad")

W = 46.0                          # face of the upper entablature, east and west
SC, SK, SP = -29.6, -30.3, -31.15  # Vine Street: center, corners, pediments
NC, NP = 30.45, 31.05             # Wood Street: center, pavilions
IN = 24.2                         # inner edge of the pavilions
PED = 35.25                       # pediment and gable axis
P0, P1 = 28.6, 41.9               # projecting middle of each south pavilion
BELT, ORDER, CORNICE, RAIL = 9.2, 20.1, 23.2, 24.9
FLOOR = .7
BAY = 4.255                       # loggia
SIDE0, SIDEBAY = -25.1, 51 / 11   # 18th and 19th Street bays
BACK = -25.0                      # rear wall of the loggia
DECKZ = 22.3


def outline(d):
    """The upper wall line, moved outward by d, counterclockwise from the southwest."""
    south = [(-W - d, SK - d), (-P1 - d, SK - d), (-P1 - d, SP - d), (-P0 + d, SP - d), (-P0 + d, SK - d),
             (-IN + d, SK - d), (-IN + d, SC - d)]
    east = [(-x, y) for x, y in south[::-1]]
    north = [(W + d, NP + d), (IN - d, NP + d), (IN - d, NC + d)]
    return south + east + north + [(-x, y) for x, y in north[::-1]]


def sweep(m, profile, tint):
    for (d, z), (e, y) in zip(profile, profile[1:]):
        m.sides(outline(d), z, outline(e), y, tint)


def window(m, w, s, z, wide, high, lit=False, rows=4, out=.05, hood=False, swag=False, trim=.2):
    w.panel(s, z, wide, high, LAMP if lit else PANE, out + .06)
    if not m.detail:
        return
    w.panel(s, z - trim, wide + 2 * trim, high + 2 * trim, TRIM, out)
    w.panel(s, z, .13, high, FRAME, out + .1)
    for i in range(1, rows):
        w.panel(s, z + high * i / rows - .04, wide, .08, FRAME, out + .1)
    if hood:
        w.box(s, z + high + .42, wide + 1.0, .55, .22, TRIM, out=.2)
    if swag:
        w.box(s, z - .32, wide + .6, .4, .16, TRIM, out=.12)
        for i in range(3):
            a, b = [(-.62 + .4133 * (i + j)) * wide for j in (0, 1)]
            dip = [z - .5 - .4 * (1 - ((i + j) / 1.5 - 1) ** 2) for j in (0, 1)]
            m.quad(w.pt(s + a, dip[0] - .2, .1), w.pt(s + b, dip[1] - .2, .1),
                   w.pt(s + b, dip[1], .1), w.pt(s + a, dip[0], .1), SHADE)


def arched(m, w, s, z, wide, high, lit=False, out=.05):
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, z, wide + .9, high + .45, TRIM, out, n)
    w.arch(s, z, wide, high, LAMP if lit else PANE, out + .06, n)
    if m.detail:
        spring = high - wide / 2
        w.panel(s, z, .14, high - .1, FRAME, out + .1)
        for h in (spring * .34, spring * .67, spring):
            w.panel(s, z + h - .05, wide, .1, FRAME, out + .1)
        fan(m, w, s, z + spring, wide / 2 + .45, out + .02)
        w.box(s, z - .28, wide + .7, .35, .24, TRIM)


def fan(m, w, s, z, r, out):
    """Stepped wedge stones around an arch, drawn as their joints."""
    for i in range(7):
        a = pi * (i + .5) / 7
        c, d = cos(a), sin(a)
        p = [(r * c + .035 * d, r * d - .035 * c), ((r + .75) * c + .035 * d, (r + .75) * d - .035 * c),
             ((r + .75) * c - .035 * d, (r + .75) * d + .035 * c), (r * c - .035 * d, r * d + .035 * c)]
        m.quad(*[w.pt(s + u, z + v, out) for u, v in p], JOINT)


def column(m, x, y, r=.56):
    """A Corinthian column with its pedestal."""
    m.box(x, y, BELT, 1.45, 1.45, 1.05, TRIM, top=None if m.detail else False, bottom=False)
    if m.detail:
        m.column(x, y, 10.25, .74, .4, TRIM, 8, .62, cap=False)
        m.column(x, y, 10.65, r, 8.25, TRIM, 9, r * .86, cap=False)
        m.column(x, y, 18.9, r * .84, .5, SHADE, 7, r * 1.12, cap=False)
        m.column(x, y, 19.4, r * .92, .5, SHADE, 7, r * 1.38, cap=False)
        m.box(x, y, 19.86, 1.55, 1.55, .24, TRIM, top=False)
    else:
        m.column(x, y, 10.25, r, 8.65, TRIM, 5, r * .9, cap=False)
        m.box(x, y, 18.9, 1.35, 1.35, 1.2, SHADE, top=False, bottom=False)


def pilaster(m, w, s, wide=1.0, out=.22):
    if not m.detail:
        w.panel(s, BELT, wide, 9.7, TRIM, out)
        w.panel(s, 18.9, wide + .2, 1.2, SHADE, out)
        return
    w.panel(s, 10.5, wide, 8.4, TRIM, out)
    w.box(s, BELT, wide + .3, 2 * out + .3, 1.3, TRIM)
    if m.detail:
        for d in (-1, 1):
            a, b = w.pt(s + d * wide / 2, 10.5, 0), w.pt(s + d * wide / 2, 10.5, out)
            a, b = (b, a) if d > 0 else (a, b)
            m.quad(a, b, (*b[:2], 18.9), (*a[:2], 18.9), SHADE)
        for i in range(3):
            w.panel(s + (i - 1) * wide * .28, 10.9, .05, 7.8, JOINT, out + .02)
    w.box(s, 18.9, wide + .2, 2 * out + .15, 1.2, SHADE)


def balusters(m, w, a, b, z, h, out=0, step=.62, both=False):
    """Turned balusters as slim posts. From afar, one quiet recessed band."""
    if m.detail:
        n = max(2, round((b - a) / step))
        for i in range(n):
            s = a + (i + .5) * (b - a) / n
            if both:
                m.box(*w.xy(s, out), z, .26, .26, h, TRIM, w.angle, top=False, bottom=False)
            else:
                w.panel(s, z, .27, h, TRIM, out + .13)
    else:
        w.box((a + b) / 2, z, b - a, .12, h, SHADE, out=out)


def low_rail(m, w, s, wide, out):
    """The balustrade below each second-floor window."""
    if not m.detail:
        w.panel(s, BELT, wide, 1.02, SHADE, out)
        return
    w.box(s, BELT + .82, wide, .34, .2, TRIM, out=out)
    w.panel(s, BELT, wide, .82, RECESS, out - .1)
    balusters(m, w, s - wide / 2, s + wide / 2, BELT, .82, out, .62)


def storeys(m, w, s, lit):
    """The two main floors of one bay."""
    window(m, w, s, 10.55, 1.75, 3.5, lit[0], 3, hood=True)
    window(m, w, s, 16.35, 1.6, 2.35, lit[1], 3, swag=True)


def corner(m, w, s):
    """Blind niche, tablet and blank medallion on a plain corner bay."""
    w.arch(s, 10.8, 1.4, 3.6, RECESS, .08, 8 if m.detail else 3)
    if not m.detail:
        w.panel(s, 15.35, 2.0, .8, SHADE, .1)
        w.panel(s, 16.9, 1.6, 2.0, SHADE, .1)
        return
    w.panel(s, 10.6, 2.0, 4.1, TRIM, .04)
    w.box(s, 15.95, 2.0, .5, .24, TRIM)
    w.panel(s, 15.35, 1.5, .5, SHADE, .06)
    n = 12
    for r, tint, out in ((1.0, TRIM, .1), (.68, SHADE, .15)):
        for i in range(n):
            a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n
            m.tri(w.pt(s, 17.9, out), w.pt(s + r * .85 * cos(a), 17.9 + r * 1.15 * sin(a), out),
                  w.pt(s + r * .85 * cos(b), 17.9 + r * 1.15 * sin(b), out), tint)


def masonry(m):
    """Ground floor, main walls, belt course and entablature."""
    base = outline(.6)
    for i, (a, b) in enumerate(zip(base, base[1:] + base[:1])):
        if i == 6:                       # the open loggia
            continue
        m.quad((*a, 0), (*b, 0), (*b, 8.6), (*a, 8.6), BLOCK)
        w = m.wall(a, b)
        w.panel(w.length / 2, 0, w.length, 1.5, GRANITE, .1)
        if m.detail and w.length > 1.2:
            for k in range(9):
                w.panel(w.length / 2, 2.15 + .72 * k, w.length, .07, JOINT, .025)
    sweep(m, [(.6, 8.6), (1.2, 8.85), (1.2, BELT), (-1.4, BELT)], TRIM)
    for side in (-1, 1):
        def face(p, q, tint=STONE):
            p, q = ((side * p[0], p[1]), (side * q[0], q[1]))
            p, q = (p, q) if side > 0 else (q, p)
            m.quad((*p, BELT), (*q, BELT), (*q, ORDER), (*p, ORDER), tint)
        n0, n1 = SIDE0, SIDE0 + 51
        face((IN, BACK), (IN, SK))
        face((IN, SK), (W, SK))
        face((W, SK), (W, n0))
        face((W, n0), (W - .7, n0))
        face((W - .7, n0), (W - .7, n1))
        face((W - .7, n1), (W, n1))
        face((W, n1), (W, NP))
        face((W, NP), (IN, NP))
        face((IN, NP), (IN, NC))
    m.quad((IN, NC, BELT), (-IN, NC, BELT), (-IN, NC, ORDER), (IN, NC, ORDER), STONE)
    if m.detail:
        sweep(m, [(-1.4, ORDER), (0, ORDER), (0, 20.55), (.08, 20.55), (.08, 21.1), (.25, 21.1), (.25, 21.28),
                  (0, 21.28), (0, 22.0), (.35, 22.2), (.35, 22.5), (1.1, 22.5), (1.1, 22.8), (1.4, CORNICE),
                  (-1.6, CORNICE)], TRIM)
        ring = outline(.35)
        for a, b in zip(ring, ring[1:] + ring[:1]):
            w = m.wall(a, b)
            n = round(w.length / 1.75)
            for i in range(n if w.length > 2 else 0):
                s = w.length * (i + .5) / n
                w.panel(s, 22.26, .42, .24, TRIM, .6)
                p = [w.pt(s + u, 22.26, o) for u, o in ((-.21, 0), (.21, 0), (.21, .6), (-.21, .6))]
                m.quad(*p, SHADE)
                for u in (-.21, .21):
                    c, d = w.pt(s + u, 22.26, 0), w.pt(s + u, 22.26, .6)
                    c, d = (d, c) if u > 0 else (c, d)
                    m.quad(c, d, (*d[:2], 22.5), (*c[:2], 22.5), SHADE)
    else:
        sweep(m, [(-1.4, ORDER), (0, ORDER), (0, 22.1), (1.1, 22.5), (1.4, CORNICE), (-1.6, CORNICE)], TRIM)


def loggia(m):
    """Eleven open arches, with a deep columned porch above them."""
    y, half, spring, n = SC - .6, 1.5, 5.5, 8 if m.detail else 4
    w = m.wall((-IN, y), (IN, y))
    end = 5.5 * BAY
    for x in (-1, 1):                    # solid ends beside the pavilions
        a, b = sorted((x * end, x * IN))
        m.quad((a, y, 0), (b, y, 0), (b, y, 8.6), (a, y, 8.6), BLOCK)
    for i in range(11):
        x = (i - 5) * BAY
        for a, b in ((x - BAY / 2, x - half), (x + half, x + BAY / 2)):
            m.quad((a, y, 0), (b, y, 0), (b, y, 8.6), (a, y, 8.6), BLOCK)
            if m.detail:
                for k in range(5):
                    w.panel((a + b) / 2 + IN, 1.95 + .72 * k, b - a, .07, JOINT, .025)
            if m.detail:
                w.box((a + b) / 2 + IN, spring - .32, b - a + .1, .3, .32, TRIM)
        arc = [(x + half * cos(pi * k / n), spring + half * sin(pi * k / n)) for k in range(n + 1)]
        for (a, za), (b, zb) in zip(arc, arc[1:]):
            m.quad((b, y, zb), (a, y, za), (a, y, 8.6), (b, y, 8.6), BLOCK)
            m.quad((a, y, za), (b, y, zb), (b, y + 1.3, zb), (a, y + 1.3, za), SHADE)
        for d in (-1, 1):
            e = x + d * half
            p = [(e, y, FLOOR), (e, y + 1.3, FLOOR), (e, y + 1.3, spring), (e, y, spring)]
            m.quad(*(p if d < 0 else p[::-1]), SHADE)
        if m.detail:
            fan(m, w, x + IN, spring, half + .05, .03)
            w.box(x + IN, spring + half, .5, .3, 1.1, TRIM)
            m.beam((x, y + 1.6, 7.6), (x, y + 1.6, 5.9), .035, IRON, 4)
        m.column(x, y + 1.6, 5.2, .2, .7, GLOBE, 6 if m.detail else 4, .3, cap=None if m.detail else False)
        if abs(i - 5) > 1 and m.detail:  # iron gates in eight of the arches
            g = m.wall((x - half, y + .5), (x + half, y + .5))
            for k in range(9):
                g.panel(.14 + k * .34, FLOOR, .06, 2.35, IRON, 0)
            for h in (.3, 1.9):
                g.panel(half, FLOOR + h, 2 * half, .07, IRON, .02)
    # Ground-floor hall behind the arches.
    m.quad((-IN, y, FLOOR), (IN, y, FLOOR), (IN, BACK, FLOOR), (-IN, BACK, FLOOR), GRANITE)
    m.quad((-IN, BACK, 8.2), (IN, BACK, 8.2), (IN, y, 8.2), (-IN, y, 8.2), SHADE)
    m.quad((-IN, BACK, 0), (IN, BACK, 0), (IN, BACK, 8.2), (-IN, BACK, 8.2), STONE)
    m.quad((-IN, y, 0), (-IN, BACK, 0), (-IN, BACK, 8.2), (-IN, y, 8.2), STONE)
    m.quad((IN, BACK, 0), (IN, y, 0), (IN, y, 8.2), (IN, BACK, 8.2), STONE)
    # Upper porch.
    m.quad((-IN, y, BELT), (IN, y, BELT), (IN, BACK, BELT), (-IN, BACK, BELT), PAVE)
    m.quad((-IN, BACK, BELT), (IN, BACK, BELT), (IN, BACK, ORDER), (-IN, BACK, ORDER), STONE)
    m.quad((-IN, BACK, ORDER), (IN, BACK, ORDER), (IN, SC, ORDER), (-IN, SC, ORDER), SHADE)
    rear = m.wall((-IN, BACK), (IN, BACK))
    front = m.wall((-IN, SC + .25), (IN, SC + .25))
    for i in range(12):
        x = (i - 5.5) * BAY
        column(m, x, SC + .25, .58)
        if m.detail:
            pilaster(m, rear, x + IN, .95, .15)
            m.box(x, (BACK + SC) / 2, 19.6, .8, SC - BACK, .5, TRIM, top=False)
    for i in range(11):
        x = (i - 5) * BAY + IN
        storeys(m, rear, x, (i in (2, 7), i in (4, 9)))
        low_rail(m, front, x, BAY - 1.45, 0)
        if m.detail:                     # blank coffers
            m.quad(*[(x - IN + u, -27.3 + v, 20.04) for u, v in ((-1.2, 1.4), (1.2, 1.4), (1.2, -1.4), (-1.2, -1.4))], RECESS)
        if abs(i - 5) < 2:
            rear.panel(x, FLOOR, 2.6, 5.0, TRIM, .04)
            rear.panel(x, FLOOR, 2.0, 2.9, "4a3c2f", .1)
            rear.panel(x, FLOOR + 3.05, 2.0, 1.6, LAMP, .1)
        else:
            arched(m, rear, x, 1.9, 1.9, 4.6, i in (1, 8))
    for x in (-2, 0, 2):
        m.light(x * BAY * 2, y + 1.6, 4.9, 6.5, "ffc987")


def south_pavilions(m):
    for side in (-1, 1):
        c = side * PED
        w = m.wall((c - 10, SK), (c + 10, SK))
        for k in (-1.5, -.5, .5, 1.5):
            column(m, c + k * 3.94, SP + .5, .58)
        for k in (-1, 0, 1):
            storeys(m, w, 10 + 3.94 * k, (side * k > 0, k == 0 and side < 0))
            low_rail(m, w, 10 + 3.94 * k, 2.45, .85)
        for e in (IN + 2.2, W - 2.05):
            corner(m, w, 10 + side * e - c)
        g = m.wall((c - 7, SP - .6), (c + 7, SP - .6))
        for k in (-1, 1):
            window(m, g, 7 + 3.94 * k, 2.2, 1.7, 2.5, False, 3)
            window(m, g, 7 + 3.94 * k, 6.0, 1.5, 1.4, side * k < 0, 2)
        g = m.wall((c - 10, SK - .6), (c + 10, SK - .6))
        for e in (IN + 2.0, W - 1.75):
            window(m, g, 10 + side * e - c, 3.0, 1.6, 3.4, False, 4)
        g = m.wall((c - 7, SP - .6), (c + 7, SP - .6))
        entrance(m, g, 7)


def entrance(m, w, s):
    """Tall ground-floor opening under a bracketed balcony."""
    w.panel(s, .3, 3.4, 7.0, TRIM, .07)
    w.panel(s, .3, 2.3, 5.9, PANE, .13)
    if m.detail:
        for h in (2.4, 4.2):
            w.panel(s, h, 2.3, .16, FRAME, .17)
        for d in (-.55, .55):
            w.panel(s + d, .3, .12, 5.9, FRAME, .17)
    for d in (-1.75, 1.75):
        w.box(s + d, 6.0, .65, 1.2, 2.6, TRIM, out=.3)
    w.box(s, 8.6, 4.5, 1.6, BELT - 8.6, TRIM, out=.45)
    w.box(s, BELT + .82, 4.4, .34, .2, TRIM, out=1.05)
    for d in (-2.0, 2.0):
        w.box(s + d, BELT, .45, .5, .82, TRIM, out=1.0)
    balusters(m, w, s - 1.75, s + 1.75, BELT, .82, 1.0, .5)


def sides(m):
    """18th and 19th Street, eleven engaged bays between plain corners."""
    for side in (-1, 1):
        def wall(x):
            a, b = (side * x, SK), (side * x, NP)
            return m.wall(a, b) if side > 0 else m.wall(b, a)

        def at(y):
            return y - SK if side > 0 else NP - y
        upper, lower, pier, rail = wall(W - .7), wall(W + .6), wall(W), wall(W + .1)
        for i in range(12):
            column(m, side * (W - .25), SIDE0 + SIDEBAY * i, .58)
        for i in range(11):
            y = SIDE0 + SIDEBAY * (i + .5)
            j = i if side > 0 else 10 - i
            storeys(m, upper, at(y), (j in (1, 6), j in (3, 4, 9)))
            low_rail(m, rail, at(y), SIDEBAY - 1.5, 0)
            arched(m, lower, at(y), 2.6, 1.9, 4.7, j in (5, 8))
            if m.detail:
                for d in (-.95, .95):
                    lower.panel(at(y) + d, .45, .95, .75, PANE, .15)
        for y in (SK + 2.55, NP - 2.55):
            corner(m, pier, at(y))
            window(m, lower, at(y), 3.0, 1.6, 3.4, False, 4)


def wood_street(m):
    w = m.wall((IN, NC), (-IN, NC))
    g = m.wall((IN, NC + .6), (-IN, NC + .6))
    for i in range(11):
        s = IN + (i - 5) * BAY
        window(m, w, s, 10.55, 1.75, 3.5, i in (3, 9), 3, hood=True)
        window(m, w, s, 16.35, 1.6, 2.35, i in (0, 6), 3, swag=i % 2 == 0)
        window(m, g, s, 6.0, 1.5, 1.3, i in (2, 7), 2)
        if i == 5:
            g.panel(s, 1.5, 2.3, 3.6, TRIM, .12)
            g.panel(s, 1.5, 1.7, 3.0, "4a3c2f", .17)
        else:
            window(m, g, s, 2.4, 1.6, 2.4, False, 3, swag=False)
    for side in (-1, 1):
        c = side * PED
        w = m.wall((c + 10, NP), (c - 10, NP))
        for k in (-1.5, -.5, .5, 1.5):
            pilaster(m, w, 10 + k * 3.94, 1.05, .3)
        for k in (-1, 0, 1):
            storeys(m, w, 10 + 3.94 * k, (k == -1 and side > 0, k == 1))
            low_rail(m, w, 10 + 3.94 * k, 2.3, .4)
        for e in (IN + 2.2, W - 2.05):
            corner(m, w, 10 - (side * e - c))
        g = m.wall((c + 10, NP + .6), (c - 10, NP + .6))
        for k in (-1, 1):
            window(m, g, 10 + 3.94 * k, 2.4, 1.7, 2.4, False, 3)
            window(m, g, 10 + 3.94 * k, 6.0, 1.5, 1.4, False, 2)
        for e in (IN + 2.0, W - 1.75):
            window(m, g, 10 - (side * e - c), 3.0, 1.6, 3.4, False, 4)
        entrance(m, g, 10)


def pediments(m):
    """Raking cornices with plain fields. The 1940 relief sculpture is left out."""
    h, apex = 7.45, 26.35
    for side in (-1, 1):
        c = side * PED
        for d, wall, back in ((-1, SP, -29.0), (1, NP, 28.9)):
            front = wall + d * 1.4
            def tri(y, drop, tint, away):
                k = drop / (apex - CORNICE)
                p = [(c - h * (1 - k), y, CORNICE), (c + h * (1 - k), y, CORNICE), (c, y, apex - drop)]
                m.tri(*(p if away < 0 else p[::-1]), tint)
            tri(wall + d * .1, .55, SHADE, d)
            tri(back, 0, BUFF, -d)
            for s in (-1, 1):
                p = [(c + s * h, front, CORNICE), (c, front, apex), (c, back, apex), (c + s * h, back, CORNICE)]
                m.quad(*(p if s * d > 0 else p[::-1]), STONE)
                low = [(c + s * (h - 1.3), front, CORNICE), (c, front, apex - .55)]
                f = [p[0], p[1], low[1], low[0]]
                m.quad(*(f if s * d < 0 else f[::-1]), TRIM)
                q = [low[0], low[1], (c, wall, apex - .55), (c + s * (h - 1.3), wall, CORNICE)]
                m.quad(*(q if s * d < 0 else q[::-1]), SHADE)
                if m.detail:
                    for i in range(6):
                        t = (i + .6) / 6.6
                        x, z = c + s * (h - 1.3) * (1 - t), CORNICE + (apex - .55 - CORNICE) * t
                        m.box(x, wall + d * .75, z - .26, .4, .7, .3, TRIM, top=False)


def parapet(m):
    def run(a, b, bays=0, ends=0):
        """A stone balustrade between solid blocks, or one solid block."""
        w = m.wall(a, b)
        n = w.length
        if not bays:
            w.box(n / 2, CORNICE, n, 1.15, RAIL - CORNICE, TRIM)
            return
        step = (n - 2 * ends) / bays
        if not m.detail:                 # one wall with the open bays shown in shade
            w.box(n / 2, CORNICE, n, 1.0, RAIL - CORNICE, TRIM)
            for i in range(bays):
                w.panel(ends + step * (i + .5), CORNICE + .42, step - 1.4, .96, RECESS, .55)
            return
        w.box(n / 2, CORNICE, n, 1.15, .42, TRIM)
        w.box(n / 2, RAIL - .32, n, 1.15, .32, TRIM)
        z, h = CORNICE + .42, RAIL - CORNICE - .74
        piers = [(0, ends + .7)] + [(ends + step * i - .7, ends + step * i + .7) for i in range(1, bays)] + [(n - ends - .7, n)]
        for p, q in piers:
            w.box((p + q) / 2, z, q - p, .95, h, TRIM, top=False)
        for (_, p), (q, _) in zip(piers, piers[1:]):
            balusters(m, w, p, q, z, h, 0, .85, True)
    run((-IN + .6, SC), (IN - .6, SC), 11, .3)
    run((IN - .6, NC), (-IN + .6, NC), 11, .3)
    for side in (-1, 1):
        x = side * W
        a, b = (x, SK - .58), (x, NP + .58)
        run(*((a, b) if side > 0 else (b, a)), 11, 5.4)
        for y in (SK, NP):
            for p, q in ((IN - .6, PED - 7.0), (PED + 7.0, W - .58)):
                e = sorted((side * p, side * q), reverse=y > 0)
                run((e[0], y), (e[1], y))
                if m.detail:             # stone swag on each block
                    w = m.wall((e[0], y), (e[1], y))
                    s = w.length / 2
                    for i in range(4):
                        u = [-1.1 + .55 * (i + j) for j in (0, 1)]
                        z = [24.3 - .5 * (1 - (v / 1.1) ** 2) for v in u]
                        m.quad(w.pt(s + u[0], z[0] - .2, .64), w.pt(s + u[1], z[1] - .2, .64),
                               w.pt(s + u[1], z[1] + .06, .64), w.pt(s + u[0], z[0] + .06, .64), SHADE)


def block(m, x0, x1, y0, y1, z0, z1, wall, top):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, wall, top=top, bottom=False)


def flat(m, x0, x1, y0, y1, z, tint):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def roofs(m):
    g0, g1, eave, ridge = 31.45, 39.25, 24.7, 26.35
    s, n = -6.4, 13.2                    # long edges of the light court
    flat(m, -g0, g0, SC, s, DECKZ, DECK)
    flat(m, -g0, g0, n, NC, DECKZ, DECK)
    m.quad((g0, s, 6.3), (-g0, s, 6.3), (-g0, s, DECKZ), (g0, s, DECKZ), BUFF)
    m.quad((-g0, n, 6.3), (g0, n, 6.3), (g0, n, DECKZ), (-g0, n, DECKZ), BUFF)
    for y in (s, n):
        m.box(0, y, DECKZ, 2 * g0, .35, .55, TRIM, bottom=False)
    for side in (-1, 1):
        a, b = sorted((side * g1, side * W))
        flat(m, a, b, SK, NP, DECKZ + .1, DECK)
        c = side * PED
        for d in (-1, 1):
            x = c + d * (g1 - g0) / 2
            y0, y1 = -29.0, 28.9
            p = [(x, y0, eave), (x, y1, eave), (c, y1, ridge), (c, y0, ridge)]
            m.quad(*(p if d > 0 else p[::-1]), COPPER)
            low = .2 if d * side < 0 else DECKZ
            p = [(x, y0, low), (x, y1, low), (x, y1, eave), (x, y0, eave)]
            m.quad(*(p if d > 0 else p[::-1]), BUFF)
            if m.detail:
                m.beam((x, y0, eave), (x, y1, eave), .12, "7fa89b", 4)
                w = m.wall((x, y0), (x, y1)) if d > 0 else m.wall((x, y1), (x, y0))
                for i in range(9):
                    if d * side > 0 or i not in (3, 4, 5):
                        w.panel(4 + i * 6.2, 22.95, 1.1, 1.2, PANE, .05)
        if m.detail:
            m.beam((c, -29, ridge), (c, 28.9, ridge), .1, "7fa89b", 4)
        # Low roofs around the light court, its floor, and the stair head.
        x0, x1 = sorted((side * 7.2, side * g0))
        flat(m, x0, x1, s, -2.2, 6.3, DECK)
        flat(m, x0, x1, 8.4, n, 6.3, DECK)
        p0, p1 = sorted((side * 15.3, side * 30.4))
        flat(m, p0, p1, -2.2, 8.4, .2, GRANITE)
        m.quad((p1, -2.2, .2), (p0, -2.2, .2), (p0, -2.2, 6.3), (p1, -2.2, 6.3), BUFF)
        m.quad((p0, 8.4, .2), (p1, 8.4, .2), (p1, 8.4, 6.3), (p0, 8.4, 6.3), BUFF)
        a, b = sorted((side * 30.4, side * 33.4))
        block(m, a, b, -2.3, 8.6, .2, 25.3, BUFF, DECK)
        for y, face in ((s, 1), (n, -1)):
            w = m.wall((x1, y), (x0, y)) if face > 0 else m.wall((x0, y), (x1, y))
            for z in (8.4, 12.8, 17.2):
                for i in range(6):
                    lit = (i * 5 + round(z) + side + face) % 9 == 0
                    if m.detail or lit:
                        w.panel(2.2 + i * 4, z, 1.5, 2.3, LAMP if lit else PANE, .05)
    # Penthouse with canted east corners and two lower wings.
    ring = [(-15.5, -2.2), (12.9, -2.2), (15.2, .1), (15.2, 6.1), (12.9, 8.4), (-15.5, 8.4)]
    m.prism(ring, .2, 27.2, BUFF, cap=False)
    m.prism([(x * 1.012, 3.1 + (y - 3.1) * 1.03) for x, y in ring], 27.2, 27.5, TRIM, cap=DECK)
    for y0, y1, sign in ((-6.9, -2.2, -1), (8.4, 13.4, 1)):
        block(m, -7.2, 7.2, y0, y1, 6.3, 25.9, BUFF, DECK)
        w = m.wall((-7.2, y0), (7.2, y0)) if sign < 0 else m.wall((7.2, y1), (-7.2, y1))
        for i in range(4 if m.detail else 0):
            w.panel(2.4 + 3.2 * i, 23.3, 1.3, 1.6, PANE, .05)
    for a, b in ((ring[0], ring[1]), (ring[4], ring[5]), (ring[5], ring[0]), (ring[2], ring[3])):
        w = m.wall(a, b)
        for z in (9.0, 14.0, 19.0, 24.0) if m.detail else ():
            for i in range(max(2, int(w.length // 4.8))):
                s_ = 2.0 + i * (w.length - 4) / max(1, int(w.length // 4.8) - 1)
                x = w.xy(s_)[0]
                if abs(x) > 8.2:
                    w.panel(s_, z, 1.4, 1.9, PANE, .05)
    block(m, 6.0, 8.6, .0, 6.4, 27.5, 27.95, STEEL, STEEL)
    # Cooling tower on the north deck.
    block(m, 2.6, 8.4, 15.6, 20.6, 23.2, 26.6, STEEL, "8b9090")
    for x in (3.0, 8.0):
        for y in (16.0, 20.2):
            m.box(x, y, DECKZ, .3, .3, .9, IRON, top=False, bottom=False)
    for x in (4.1, 6.9):
        m.column(x, 18.1, 26.6, 1.15, .35, "6b7072", 10 if m.detail else 6, cap="33383a")
    if m.detail:
        block(m, 9.1, 11.2, 15.9, 19.4, DECKZ, 23.2, STEEL, STEEL)
        for x, y in ((-26, -14), (-19, -16), (-12, -18), (-4, -19), (5, -17), (14, -15), (23, -13),
                     (-24, 22), (-14, 24), (-6, 22), (16, 23), (25, 21)):
            m.column(x, y, DECKZ, .22, .5, "e2e1dc", 6)
        flat(m, -30, 30, -9.6, -8.7, DECKZ + .06, "8d776a")
        flat(m, -30, 30, 15.0, 15.5, DECKZ + .06, "8d776a")


def grounds(m):
    """Terrace, planting, drives, site walls, bronze lamps and flagpoles."""
    flat(m, -58, 59.8, -35.1, 33.0, .03, PAVE)
    for y, z in ((-35.3, .15), (-34.8, .3), (-31.6, .42), (-31.1, .56), (-30.7, FLOOR)):
        m.box(0, (y - 30.1) / 2, 0, 46, -30.1 - y, z, GRANITE, bottom=False)
    for x0, x1 in ((-57.6, -54.8), (-50.4, -47.2), (47.2, 50.8), (55.2, 59.4)):
        flat(m, x0, x1, -34.6, 32.6, .1, LAWN)
    for x0, x1 in ((-46.8, -25.2), (25.2, 46.8)):
        flat(m, x0, x1, -34.7, -32.0, .1, LAWN)
    for x in (-52.6, 53.0):
        m.box(x, -1, .03, 4.2, 67.2, .06, "a9a59b", bottom=False)
    for x in (-58.1, 59.9):
        m.box(x, -1.2, 0, .55, 67.2, 1.15, GRANITE, bottom=False)
    for x0, x1 in ((-58.3, -55), (-50.2, -25.1), (25.1, 50.6), (55.4, 60.1)):
        m.box((x0 + x1) / 2, -35.0, 0, x1 - x0, .55, .75, GRANITE, bottom=False)
    for side in (-1, 1):
        x = side * 24.1
        m.box(x, -32.95, 0, 2.1, 4.7, 1.15, GRANITE, bottom=False)
        n = 8 if m.detail else 4
        x = side * 23.8
        m.box(x, -34.4, 1.15, .95, .95, .4, VERDIGRIS)
        m.lathe(x, -34.4, [(.42, 1.55), (.2, 2.0), (.27, 2.25), (.13, 2.5), (.11, 3.9), (.2, 4.0)] if m.detail
                else [(.35, 1.55), (.13, 4.0)], VERDIGRIS, n)
        m.lathe(x, -34.4, [(.17, 4.0), (.3, 4.6)], GLOBE, n)
        m.lathe(x, -34.4, [(.36, 4.6), (.12, 4.9), (0, 5.1)], VERDIGRIS, n)
        m.light(x, -34.4, 4.4, 5, "ffcb8a", True)
        x = 58.0 if side > 0 else -56.6
        m.column(x, -32.6, 0, .85, .8, GRANITE, n)
        m.lathe(x, -32.6, [(.6, .8), (.25, 1.4), (.35, 1.9), (.16, 2.3), (.16, 4.4), (.12, 4.5)] if m.detail
                else [(.45, .8), (.12, 4.5)], VERDIGRIS, n)
        m.beam((x, -32.6, 4.4), (x, -32.6, 17), .1, metal("c9ccca"), 6 if m.detail else 4, .05)
        m.column(x, -32.6, 17, .13, .2, metal("d8c17a"), 6)
        # A plain waving field. No emblem is drawn.
        points = [(x + .1 + .85 * i, -32.6 + .22 * sin(i * 1.6)) for i in range(4)]
        for (a, b), (c, d) in zip(points, points[1:]):
            for sgn in (1, -1):
                q = [(a, b, 14.7), (c, d, 14.6), (c, d, 16.3), (a, b, 16.4)]
                m.quad(*(q if sgn > 0 else q[::-1]), "a5545a")
        if m.detail:
            for i in range(9):
                m.dome(side * (26.5 + i * 2.4), -33.6 + .3 * sin(i * 2), .08, .75, .95 + .2 * cos(i), leaf("55713f"), 7, 2)


def build(m):
    masonry(m)
    loggia(m)
    south_pavilions(m)
    sides(m)
    wood_street(m)
    pediments(m)
    parapet(m)
    roofs(m)
    grounds(m)
