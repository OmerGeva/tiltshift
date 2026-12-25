"""Independence Hall, Philadelphia, with its arcades and wing buildings.

The origin is under the steeple. Chestnut Street is on the negative Y side,
so +X runs west and +Y runs south into Independence Square. Outlines, roof
planes and tower stages follow the 2015 federal lidar.
"""
from math import cos, pi, sin, tau

from art import (ashlar, brass, brick, circle, glass, metal,
                 rectangle, shingle, warm, washed)

PLACE = dict(
    name="Independence Hall",
    at=[-75.150047280, 39.948796187],
    angle=170.257,
    group="attraction",
    view=[0, -8, 15, 18.35, 60, 148],
    detail=70,
    replace=[
        [[-16.6, -18.8], [16.6, -18.8], [16.6, -3.3], [5.8, -3.3], [5.8, 5.9], [-5.8, 5.9], [-5.8, -3.3], [-16.6, -3.3]],
        [[16.6, -17.4], [26.8, -17.4], [26.8, -13.1], [16.6, -13.1]],
        [[-26.8, -17.4], [-16.6, -17.4], [-16.6, -13.1], [-26.8, -13.1]],
        [[26.8, -19.2], [42.1, -19.2], [42.1, -9.6], [26.8, -9.6]],
        [[-42.1, -19.2], [-26.8, -19.2], [-26.8, -9.6], [-42.1, -9.6]],
    ],
    lot=dict(ground=[[-43.1, -20.2], [-3.2, -20.2], [-3.2, -22], [3.2, -22], [3.2, -20.2], [43.1, -20.2],
                     [43.1, -8.4], [18, -8.4], [18, -1.9], [7.2, -1.9], [7.2, 7.8], [-7.2, 7.8],
                     [-7.2, -0.9], [-18, -1.9], [-18, -8.4], [-43.1, -8.4]], surface="plaza"),
)

BRICK = brick("9c6350")
DEEP = brick("7d4c3e")
RUBBED = "b0604a"
TRIM = "ebe5d6"
WHITE = "f1ecdf"
STEEPLE = washed("efe9db")
SHADE = "cfc8b8"
MARBLE = ashlar("c9c8c2")
QUOIN = ashlar("a3a39d")
SHAKE = shingle("81776c")
COPPER = "93a599"
PANE = glass("3d4a52")
LAMP = warm("3d4a52")
DARK = "33363a"
IRON = metal("2b2d30")
GOLD = brass("e0b040")
DIAL = washed("c5d6cb")

E, N, S = 16.6, -18.8, -3.3       # main block walls
EAVE = 12.85
RAILS = (-14.25, -8.25)           # roof balustrades
BAYS = [3.45 * i for i in range(-4, 5)]
C = -11.3                         # middle of the gable ends


def block(w, s, z, width, depth, h, tint, out=0, top=None):
    """A box against a wall. The map never looks up at its underside."""
    w.model.box(*w.xy(s, out), z, width, depth, h, tint, w.angle, top, bottom=False)


def strip(m, w, z, h, out, tint, a=0., b=None):
    """A projecting course along part of a wall, from its face outwards."""
    if not m.detail and h < .21:
        return
    b = w.length if b is None else b
    if tint is DEEP:                  # flush brick belts
        w.panel((a + b) / 2, z, b - a, h, tint, .03)
        return
    m.box(*w.xy((a + b) / 2, out / 2), z, b - a, out, h, tint, w.angle, bottom=False)


def sash(m, w, s, z, width, h, lit=False, across=4, up=6, key=True):
    w.panel(s, z - .12, width + .3, h + .24, TRIM, .04)
    w.panel(s, z, width, h, LAMP if lit else PANE, .08)
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, .045, h, TRIM, .11)
        for i in range(1, up):
            w.panel(s, z + h * i / up - .025, width, .08 if i * 2 == up else .045, TRIM, .115)
        block(w, s, z - .26, width + .45, .3, .14, TRIM)
        w.panel(s, z + h + .12, width + .5, .36, RUBBED, .03)
        if key:
            block(w, s, z + h + .1, .28, .2, .48, MARBLE)


def pierced(m, w, z0, z1, holes, depth, tint, inner, n):
    """A wall standing on open arches. Holes are (middle, half width, spring)."""
    def face(a, b, c, d, out, back):
        p = [w.pt(*a, out), w.pt(*b, out), w.pt(*c, out), w.pt(*d, out)]
        m.quad(*(p[::-1] if back else p), tint)
    cuts = [0.] + [e for s, r, _ in holes for e in (s - r, s + r)] + [w.length]
    for out, back in ((0, False), (-depth, True)):
        for a, b in zip(cuts[::2], cuts[1::2]):
            if b - a > .001:
                face((a, z0), (b, z0), (b, z1), (a, z1), out, back)
        for s, r, spring in holes:
            arc = [(s - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)]
            for (a, za), (b, zb) in zip(arc, arc[1:]):
                face((a, za), (b, zb), (b, z1), (a, z1), out, back)
    for s, r, spring in holes:
        path = [(s - r, z0)] + [(s - r * cos(pi * i / n), spring + r * sin(pi * i / n))
                                for i in range(n + 1)] + [(s + r, z0)]
        for (a, za), (b, zb) in zip(path, path[1:]):
            m.quad(w.pt(a, za, -depth), w.pt(b, zb, -depth), w.pt(b, zb), w.pt(a, za), inner)


def balustrade(m, a, b, z, base, h, posts, tint=WHITE, gap=.36):
    w = m.wall(a, b)
    mid = w.length / 2
    if not m.detail:
        posts = min(posts, 2)
    block(w, mid, z, w.length, .3, base, tint)
    block(w, mid, z + base + h - .18, w.length, .3, .18, tint)
    at = [w.length * i / posts for i in range(posts + 1)]
    for s in at:
        block(w, s, z + base, .34, .34, h - .18, tint)
    if m.detail:
        for s0, s1 in zip(at, at[1:]):
            n = max(1, round((s1 - s0) / gap) - 1)
            for i in range(n):
                x, y = w.xy(s0 + (s1 - s0) * (i + 1) / (n + 1))
                m.column(x, y, z + base, .075, h - .18, tint, 4, cap=False, phase=w.angle + pi / 4)
    else:
        block(w, mid, z + base, w.length, .05, h - .18, SHADE)


def urn(m, x, y, z, k=1.):
    if m.detail:
        m.box(x, y, z, .5 * k, .5 * k, .35 * k, STEEPLE)
        m.lathe(x, y, [(.1 * k, z + .35 * k), (.27 * k, z + .75 * k), (.2 * k, z + 1.0 * k), (0, z + 1.4 * k)],
                STEEPLE, 6)
    else:
        m.column(x, y, z, .28 * k, 1.4 * k, STEEPLE, 4, .08 * k, cap=False)


def dentils(m, w, z, a, b, gap, out=.42, tint=TRIM):
    if m.detail:
        n = round((b - a) / gap)
        for i in range(n):
            block(w, a + (i + .5) * (b - a) / n, z, .2, out, .2, tint, out=out / 2, top=False)


def main_block(m):
    m.prism([(-E, N), (E, N), (E, S), (-E, S)], 0, 12.2, BRICK, cap=False)
    north, south = m.wall((-E, N), (E, N)), m.wall((E, S), (-E, S))
    # Chestnut Street front: nine bays, stone belts and a panel under each upper window.
    strip(m, north, 0, 1.0, .1, QUOIN)
    for i, x in enumerate(BAYS):
        s = E + x
        if i != 4:
            sash(m, north, s, 1.65, 1.35, 3.0, i in (1, 6))
            if m.detail:
                north.panel(s, .25, 1.1, .5, DARK, .13)
        north.panel(s, 5.85, 1.55, 1.05, MARBLE, .06)
        sash(m, north, s, 7.9, 1.35, 3.0, i in (2, 3, 7))
    for z, h in ((5.1, .24), (7.4, .22)):
        strip(m, north, z, h, .09, MARBLE)
        for a, b in ((0, E - 6.5), (E + 6.5, 2 * E)):
            strip(m, south, z, h * .8, .06, DEEP, a, b)
    # Door and steps.
    north.panel(E, 1.0, 2.0, 4.0, TRIM, .12)
    north.panel(E, 1.0, 1.3, 2.75, "e2dccd", .16)
    north.panel(E, 3.9, 1.3, .75, LAMP, .16)
    block(north, E, 4.85, 2.4, .5, .22, TRIM, out=.2)
    for i in range(5):
        d = .4 * (5 - i)
        m.box(0, N - d / 2 - .1, .2 * i, 3.6 + .16 * (4 - i), d, .2, MARBLE, bottom=False)
    # Alternating quoins at the street corners.
    for i in range(24 if m.detail else 0):
        long = .85 if i % 2 else .5
        for x in (-1, 1):
            m.box(x * (E + .05 - long / 2), N + .2, 1.02 + i * .455, long + .04, .56, .4, QUOIN)
    if not m.detail:
        for s in (.35, 2 * E - .35):
            north.panel(s, 1.0, .7, 11, QUOIN, .05)
    for i in (0, 1, 2, 6, 7, 8):
        s = E - BAYS[i]
        sash(m, south, s, 1.65, 1.4, 2.8, i in (1, 7), key=False)
        sash(m, south, s, 7.9, 1.4, 2.7, i in (6,), key=False)
    # Cornices.
    for w, spans in ((north, [(-.12, 2 * E + .12)]), (south, [(-.12, E - 6.47), (E + 6.47, 2 * E + .12)])):
        for a, b in spans:
            strip(m, w, 11.75, .4, .16, TRIM, a, b)
            strip(m, w, 12.15, .35, .3, TRIM, a, b)
            strip(m, w, 12.5, .33, .62, TRIM, a, b)
            dentils(m, w, 12.29, a, b, .72, .52)
    if m.detail:
        for x in (-15.4, -5.2, 5.2, 15.4):
            m.beam((x, N - .2, .3), (x, N - .2, 12.1), .07, TRIM, 4)
    roof(m)
    for side in (-1, 1):
        gable(m, side)


def roof(m):
    e = E - .4
    a, b = RAILS
    y0, y1 = N - .62, S + .62
    m.quad((-e, y0, EAVE), (e, y0, EAVE), (e, a - .15, 14.9), (-e, a - .15, 14.9), SHAKE)
    m.quad((e, y1, EAVE), (-e, y1, EAVE), (-e, b + .15, 14.9), (e, b + .15, 14.9), SHAKE)
    for p, q in ((a, C), (C, b)):
        za, zb = (15.6, 16.05) if p == a else (16.05, 15.6)
        m.quad((-e, p, za), (e, p, za), (e, q, zb), (-e, q, zb), COPPER)
    for y in RAILS:
        balustrade(m, (-14.9, y), (14.9, y), 14.85, .7, 1.2, 10)


def gable(m, side):
    """Stepped parapet, a pair of chimneys joined by arches, and the west clock."""
    w = m.wall((side * E, N if side > 0 else S), (side * E, S if side > 0 else N))
    profile = [(N, 14.15), (-17.4, 14.15), (-17.4, 13.85), (-14.5, 15.15),
               (-8.0, 15.15), (-4.8, 13.85), (-4.8, 14.15), (S, 14.15)]
    outer, inner = side * E, side * (E - .5)
    for (a, za), (b, zb) in zip(profile, profile[1:]):
        if b > a:
            f = [(outer, a, 12.2), (outer, b, 12.2), (outer, b, zb), (outer, a, za)]
            r = [(inner, a, 12.2), (inner, a, za), (inner, b, zb), (inner, b, 12.2)]
            m.quad(*(f if side > 0 else f[::-1]), BRICK)
            m.quad(*(r if side > 0 else r[::-1]), BRICK)
        t = [(max(outer, inner), a, za), (max(outer, inner), b, zb), (min(outer, inner), b, zb), (min(outer, inner), a, za)]
        m.quad(*t, QUOIN)
    for y, d in ((N, -1), (S, 1)):
        f = [(min(outer, inner), y, 12.2), (max(outer, inner), y, 12.2),
             (max(outer, inner), y, 14.15), (min(outer, inner), y, 14.15)]
        m.quad(*(f if d < 0 else f[::-1]), BRICK)
    # Chimney screen, 6.4 m long. Its three arches are open to the sky.
    y0, y1, deep = -14.5, -8.1, 1.6
    s = m.wall((side * (E + .02), y0 if side > 0 else y1), (side * (E + .02), y1 if side > 0 else y0))
    holes = [(k, .55, 17.35) for k in (1.45, 3.2, 4.95)]
    pierced(m, s, 15.0, 18.6, holes, deep, BRICK, DEEP, 8 if m.detail else 4)
    x = side * (E + .02 - deep / 2)
    for y, sign in ((y0, 1), (y1, -1)):
        p = [(x - deep / 2, y, 15), (x + deep / 2, y, 15), (x + deep / 2, y, 18.6), (x - deep / 2, y, 18.6)]
        m.quad(*(p if sign > 0 else p[::-1]), BRICK)
    m.box(x, (y0 + y1) / 2, 18.6, deep + .2, y1 - y0 + .2, .3, DEEP)
    m.box(x, (y0 + y1) / 2, 14.9, deep, y1 - y0, .12, DEEP)
    for z in (5.1, 7.4):
        strip(m, w, z, .2, .07, DEEP)
    if side > 0:
        west_clock(m, w, abs(C - N))


def west_clock(m, w, s):
    """The rebuilt tall-case clock: stone case, wooden hood, broad dial."""
    block(w, s, 0, 2.7, .9, 1.6, MARBLE, out=.45)
    block(w, s, 1.6, 2.3, .75, 7.0, MARBLE, out=.375)
    if m.detail:
        for i in range(14):
            for side in (-1, 1):
                block(w, s + side * .98, 1.75 + i * .48, .42 if i % 2 else .3, .84, .36, QUOIN, out=.42)
    for i in range(3):
        block(w, s, 8.6 + i * .3, 2.6 + i * .55, .85 + i * .2, .3, TRIM, out=.42 + i * .1)
    block(w, s, 9.5, 4.3, 1.2, 4.0, TRIM, out=.6)
    block(w, s, 13.5, 5.0, 1.55, .3, TRIM, out=.77)
    p = [(s - 2.5, 13.8), (s + 2.5, 13.8), (s, 15.05)]
    m.tri(*[w.pt(*q, 1.5) for q in p], TRIM)
    for q, r in ((p[1], p[2]), (p[2], p[0])):
        m.quad(w.pt(*q, 1.5), w.pt(*q, 0), w.pt(*r, 0), w.pt(*r, 1.5), SHAKE)
    if m.detail:
        for side in (-1, 1):
            block(w, s + side * 2.0, 9.7, .5, .3, 3.6, WHITE, out=1.3)
    n = 28 if m.detail else 12
    for r, out, tint in ((1.72, 1.25, WHITE), (.72, 1.29, "b9694d")):
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            m.tri(w.pt(s, 11.5, out), w.pt(s + r * cos(a), 11.5 + r * sin(a), out),
                  w.pt(s + r * cos(b), 11.5 + r * sin(b), out), tint)
    for a, r in ((.9, 1.05), (4.4, 1.45)):
        m.beam(w.pt(s, 11.5, 1.36), w.pt(s + r * sin(a), 11.5 + r * cos(a), 1.36), .06, DARK, 4)
    if m.detail:
        for i in range(12):
            c, d = sin(tau * i / 12), cos(tau * i / 12)
            m.beam(w.pt(s + 1.3 * c, 11.5 + 1.3 * d, 1.28), w.pt(s + 1.55 * c, 11.5 + 1.55 * d, 1.28), .04, DARK, 4)


def arcade(m, side):
    a, b = sorted((side * E, side * 26.8))
    y0, y1 = -17.4, -13.1
    n = 10 if m.detail else 4
    holes = [(1.85 + 3.25 * i, 1.12, 3.15) for i in range(3)]
    for p, q in (((a, y0), (b, y0)), ((b, y1), (a, y1))):
        w = m.wall(p, q)
        spots = holes if q[0] > p[0] else [(w.length - s, r, z) for s, r, z in holes[::-1]]
        if side < 0:
            spots = [(w.length - s, r, z) for s, r, z in spots[::-1]]
        pierced(m, w, 0, 5.75, spots, .55, BRICK, DEEP, n)
        strip(m, w, 5.6, .35, .15, TRIM)
        strip(m, w, 5.95, .32, .45, TRIM)
        if m.detail:
            edges = [0] + [e for s, r, _ in spots for e in (s - r, s + r)] + [w.length]
            for c, d in zip(edges[::2], edges[1::2]):
                block(w, (c + d) / 2, 2.92, d - c + .08, .68, .28, MARBLE, out=-.24)
            for s, r, z in spots:
                block(w, s, z + r - .02, .28, .14, .5, MARBLE, out=.05)
    x, d = (a + b) / 2, b - a
    m.box(x, (y0 + y1) / 2, 0, d, y1 - y0 + .2, .1, "8d5a4b", bottom=False)
    m.quad((a, y0, 5.3), (a, y1, 5.3), (b, y1, 5.3), (b, y0, 5.3), TRIM)
    mid = -15.25
    m.quad((a, y0 - .45, 6.27), (b, y0 - .45, 6.27), (b, mid, 7.2), (a, mid, 7.2), SHAKE)
    m.quad((b, y1 + .45, 6.27), (a, y1 + .45, 6.27), (a, mid, 7.2), (b, mid, 7.2), SHAKE)
    m.light(x, mid, 4.6, 5, "ffc98a")


def wing(m, side):
    a, b = sorted((side * 26.8, side * 42.1))
    y0, y1 = -19.2, -9.6
    ring = [(a, y0), (b, y0), (b, y1), (a, y1)]
    m.prism(ring, 0, 5.9, BRICK, cap=False)
    walls = m.walls(ring)
    for k, w in enumerate(walls):
        strip(m, w, 5.6, .3, .16, TRIM)
        if k % 2 == 0:
            for i in range(6):
                s = w.length * (i + .5) / 6
                sash(m, w, s, 3.75, .95, 1.4, (i * 5 + k + side) % 7 == 1, 3, 4)
                if i in (0, 5):
                    w.panel(s, .1, 1.5, 2.6, TRIM, .05)
                    w.panel(s, .12, 1.15, 2.35, "ddd6c6", .09)
                else:
                    sash(m, w, s, 1.15, 1.05, 1.5, (i * 3 + k + side) % 5 == 2, 3, 4)
    x, y = (a + b) / 2, (y0 + y1) / 2
    # Overhanging eaves and a hipped shingle roof.
    m.box(x, y, 5.9, b - a + 1.0, y1 - y0 + 1.1, .4, TRIM)
    o = [(a - .5, y0 - .55), (b + .5, y0 - .55), (b + .5, y1 + .55), (a - .5, y1 + .55)]
    p, q = (x - 3.45, y), (x + 3.45, y)
    z, top = 6.31, 8.95
    m.quad((*o[0], z), (*o[1], z), (*q, top), (*p, top), SHAKE)
    m.quad((*o[2], z), (*o[3], z), (*p, top), (*q, top), SHAKE)
    m.tri((*o[1], z), (*o[2], z), (*q, top), SHAKE)
    m.tri((*o[3], z), (*o[0], z), (*p, top), SHAKE)
    for c in CHIMNEYS[side]:
        m.box(c, -10.0, 6.3, 1.45, .95, 4.75, BRICK, bottom=False)
        m.box(c, -10.0, 11.05, 1.6, 1.1, .25, DEEP)


CHIMNEYS = {1: (32.1, 36.8), -1: (-33.6, -38.3)}


def tower(m):
    # Brick base, joined to the south side of the hall.
    t = 5.8
    m.quad((t, S, 0), (t, 5.9, 0), (t, 5.9, 12.2), (t, S, 12.2), BRICK)
    m.quad((t, 5.9, 0), (-t, 5.9, 0), (-t, 5.9, 12.2), (t, 5.9, 12.2), BRICK)
    m.quad((-t, 5.9, 0), (-t, S, 0), (-t, S, 12.2), (-t, 5.9, 12.2), BRICK)
    south = m.wall((t, 5.9), (-t, 5.9))
    sides = [m.wall((t, S), (t, 5.9)), m.wall((-t, 5.9), (-t, S))]
    for w in [south] + sides:
        strip(m, w, 0, 1.0, .12, BRICK)
        for z in (5.1, 8.6):
            strip(m, w, z, .16, .05, DEEP, 0, 3.0 if w is south else None)
            if w is south:
                strip(m, w, z, .16, .05, DEEP, 8.6, w.length)
        dentils(m, w, 12.27, 0, w.length, .75, .55)
    # One closed cornice that also roofs the base.
    m.box(0, 1.35, 11.75, 2 * t + .3, 9.4, .4, TRIM)
    m.box(0, 1.55, 12.45, 2 * t + 1.3, 10.0, .42, TRIM)
    m.box(0, 1.35, 12.15, 2 * t + .5, 9.5, .3, TRIM)
    m.prism(rectangle(0, .4, 2 * t + 1.1, 12.2), 12.88, 13.35, SHAKE, roof=rectangle(0, -.1, 10.5, 10.5))
    palladian(m, south)
    shaft(m)


def palladian(m, w):
    s, n = w.length / 2, 12 if m.detail else 6
    # Door with columns and entablature.
    w.panel(s, .3, 2.6, 3.7, TRIM, .1)
    w.panel(s, .3, 1.35, 2.8, "4a4038", .15)
    for d in (-1.2, 1.2):
        m.column(*w.xy(s + d, .5), .3, .2, 3.35, WHITE, 8 if m.detail else 5, .17, cap=False)
    block(w, s, 3.65, 3.1, 1.0, .5, TRIM, out=.5)
    block(w, s, 4.15, 3.5, 1.25, .22, TRIM, out=.6)
    for i in range(2):
        block(w, s, .15 * i, 3.8 - .4 * i, 1.6 - .4 * i, .15, MARBLE, out=.8 - .2 * i)
    # Venetian window: a tall arch between two narrow lights.
    block(w, s, 5.25, 6.5, .36, .28, TRIM, out=.12)
    w.arch(s, 5.5, 2.6, 5.35, TRIM, .09, n)
    w.arch(s, 5.6, 1.85, 4.85, LAMP, .15, n)
    for d in (-1, 1):
        w.panel(s + d * 2.12, 5.5, 1.75, 3.15, TRIM, .08)
        w.panel(s + d * 2.05, 5.65, .85, 2.85, LAMP, .14)
        block(w, s + d * 2.15, 8.6, 2.15, .4, .5, TRIM, out=.14)
    block(w, s, 10.55, .75, .4, .75, TRIM, out=.14)
    if m.detail:
        for d in (-3.0, -1.2, 1.2, 3.0):
            block(w, s + d, 5.53, .26, .32, 3.1, WHITE, out=.12)
        for i in range(1, 4):
            w.panel(s - .925 + 1.85 * i / 4, 5.6, .05, 4.3 if i != 2 else 4.8, TRIM, .18)
        for i in range(1, 8):
            w.panel(s, 5.6 + i * .52, 1.85, .05, TRIM, .19)
            if i < 6:
                for d in (-1, 1):
                    w.panel(s + d * 2.05, 5.65 + i * .475, .85, .05, TRIM, .17)
        for d in (-1, 1):
            w.panel(s + d * 2.05, 5.65, .05, 2.85, TRIM, .175)


def shaft(m):
    """Two brick stages with pilasters, under the wooden steeple."""
    h = 5.1
    m.prism(rectangle(0, 0, 2 * h, 2 * h), 12.9, 21.0, BRICK, cap=False)
    for k, w in enumerate(m.walls(rectangle(0, 0, 2 * h, 2 * h))):
        s = w.length / 2
        for z, top in ((13.35, 17.3), (18.0, 20.6)):
            for d in (-4.75, -2.45, 2.45, 4.75):
                if not m.detail:
                    w.panel(s + d, z, .62, top - z, DEEP, .05)
                else:
                    block(w, s + d, z, .62, .22, top - z, BRICK, out=.09)
                    block(w, s + d, z, .8, .34, .3, DEEP, out=.12)
                    block(w, s + d, top - .3, .78, .34, .3, TRIM if z > 15 else DEEP, out=.12)
        for z, out, t in ((17.3, .3, .3), (17.6, .6, .28), (20.6, .25, .4), (21.0, .62, .45)):
            strip(m, w, z, t, out, TRIM, -out, w.length)
        n = 16 if m.detail else 8
        if k != 0:
            # Round window with four keystones, below a shallow pediment.
            for r, out, tint in ((.98, .06, TRIM), (.68, .1, PANE)):
                for i in range(n):
                    a, b = tau * i / n, tau * (i + 1) / n
                    m.tri(w.pt(s, 15.4, out), w.pt(s + r * cos(a), 15.4 + r * sin(a), out),
                          w.pt(s + r * cos(b), 15.4 + r * sin(b), out), tint)
            if m.detail:
                for i in range(4):
                    a = pi * i / 4
                    m.beam(w.pt(s - .66 * cos(a), 15.4 - .66 * sin(a), .13),
                           w.pt(s + .66 * cos(a), 15.4 + .66 * sin(a), .13), .025, TRIM, 4)
                for c, d in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    block(w, s + c * 1.02, 15.4 + d * 1.02 - .17, .34, .2, .34, TRIM, out=.08)
        p = [(s - 2.95, 17.88), (s + 2.95, 17.88), (s, 19.0)]
        m.tri(*[w.pt(*q, .42) for q in p], DEEP)
        for q, r in ((p[1], p[2]), (p[2], p[0])):
            m.quad(w.pt(*q, .66), w.pt(*q, 0), w.pt(*r, 0), w.pt(*r, .66), SHAKE)
            m.beam(w.pt(*q, .56), w.pt(*r, .56), .13, TRIM, 4)
        sash(m, w, s, 19.05, 1.35, 1.45, k == 2, 4, 3, key=False)
    m.box(0, 0, 21.4, 11.1, 11.1, .12, metal("7c8587"))


def clock_stage(m):
    m.box(0, 0, 21.5, 8.9, 8.9, .85, STEEPLE)
    m.box(0, 0, 22.35, 8.5, 8.5, .3, STEEPLE)
    h = 3.88
    ring = rectangle(0, 0, 2 * h, 2 * h)
    m.prism(ring, 22.65, 28.0, STEEPLE, cap=False)
    for w in m.walls(ring):
        s = w.length / 2
        for d in (-3.55, 3.55):
            block(w, s + d, 22.65, .55, .2, 5.0, STEEPLE, out=.1)
            if m.detail:
                block(w, s + d, 27.2, .72, .36, .5, STEEPLE, out=.12)
        if m.detail:
            # Plain ring of leaves around the dial, simplified from the carved wreath.
            for i in range(15):
                a = pi * (.97 + 1.06 * i / 14)
                m.ellipsoid(*w.pt(s + 1.72 * cos(a), 25.25 + 1.72 * sin(a), .1), .25, .1, .2, STEEPLE, 5, 3, w.angle)
            w.clock(s, 25.25, 1.35, .08, DIAL, "ece6d4", 10, 10)
        else:
            for r, out, tint in ((1.42, .06, SHADE), (1.27, .1, DIAL)):
                for i in range(12):
                    a, b = tau * i / 12, tau * (i + 1) / 12
                    m.tri(w.pt(s, 25.25, out), w.pt(s + r * cos(a), 25.25 + r * sin(a), out),
                          w.pt(s + r * cos(b), 25.25 + r * sin(b), out), tint)
        dentils(m, w, 28.35, 0, w.length, .55, .5, STEEPLE)
    for z, r, t in ((28.0, 4.05, .35), (28.55, 4.62, .5)):
        m.box(0, 0, z, 2 * r, 2 * r, t, STEEPLE)
    m.box(0, 0, 28.35, 8.1, 8.1, .2, STEEPLE)
    c = rectangle(0, 0, 8.4, 8.4)
    for a, b in zip(c, c[1:] + c[:1]):
        balustrade(m, a, b, 29.05, .2, 1.05, 2, STEEPLE, .4)
        urn(m, *a, 30.3, .85)
        urn(m, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 30.3, .8)
    outer = [-5.1, -2.5, 2.5, 5.1]
    for x in outer:
        for y in outer:
            if max(abs(x), abs(y)) > 5:
                urn(m, x, y, 21.52, 1.05)


def octagon(r):
    """Flat faces towards the four fronts. The radius is to the faces."""
    return circle(0, 0, r / cos(pi / 8), 8, pi / 8)


def belfry(m):
    m.box(0, 0, 29.05, 6.6, 6.6, 1.9, STEEPLE)
    m.box(0, 0, 30.95, 5.9, 5.9, 1.15, STEEPLE)
    m.prism(octagon(2.75), 32.1, 32.4, STEEPLE)
    ring = octagon(2.5)
    for w in m.walls(ring):
        pierced(m, w, 32.4, 36.05, [(w.length / 2, .58, 34.7)], .35, STEEPLE, SHADE, 8 if m.detail else 4)
        if m.detail:
            block(w, .03, 32.4, .34, .34, 3.65, STEEPLE)
            w.panel(w.length / 2, 32.5, 1.16, .06, IRON, -.15)
            w.panel(w.length / 2, 33.25, 1.16, .06, IRON, -.15)
            for i in range(4):
                w.panel(w.length / 2 - .43 + i * .29, 32.5, .035, .8, IRON, -.15)
    # The bell, under a plain ceiling.
    m.lathe(0, 0, [(.95, 33.4), (.75, 33.75), (.55, 34.6), (.25, 34.95), (0, 35)], metal("5b4a35"),
            12 if m.detail else 6)
    m.column(0, 0, 34.9, .12, 1.15, DARK, 4, cap=False)
    for r, z, t in ((2.65, 36.05, .3), (3.0, 36.35, .55)):
        m.prism(octagon(r), z, z + t, STEEPLE, bottom=True)
    m.light(0, 0, 35.6, 3.5, "ffd9a0")
    a = pi / 8
    curve = [(3.0, 36.9), (2.85, 37.5), (2.35, 38.2), (1.4, 38.8)]
    for (r0, z0), (r1, z1) in zip(curve, curve[1:]):
        m.prism(octagon(r0), z0, z1, SHAKE, cap=False, roof=octagon(r1))
    # Lantern, spire and weathervane.
    m.prism(octagon(1.3), 38.7, 39.1, STEEPLE)
    core = octagon(.92)
    m.prism(core, 39.1, 40.95, STEEPLE, cap=False)
    for w in m.walls(core):
        w.arch(w.length / 2, 39.25, .42, 1.5, DARK, .03, 6 if m.detail else 3)
    m.prism(octagon(1.12), 40.95, 41.2, STEEPLE, bottom=True)
    m.prism(octagon(1.42), 41.2, 41.6, STEEPLE, bottom=True)
    n = 12 if m.detail else 6
    m.lathe(0, 0, [(1.3, 41.6), (.95, 41.95), (.62, 42.5), (.55, 43.0)], STEEPLE, n)
    m.column(0, 0, 43.0, .68, .2, STEEPLE, n)
    m.column(0, 0, 43.2, .46, 4.0, STEEPLE, n, .24)
    m.column(0, 0, 47.2, .36, .16, STEEPLE, n)
    if m.detail:
        for i in range(8):
            z = 43.6 + i * .45
            m.column(0, 0, z, .52 - .025 * i, .1, STEEPLE, 8)
    m.ellipsoid(0, 0, 47.8, .4, .4, .42, GOLD, 10 if m.detail else 6, 6 if m.detail else 4)
    m.column(0, 0, 48.15, .06, 3.24, GOLD, 5, .025)
    ca, sa = cos(.6), sin(.6)
    m.box(0, 0, 49.12, 2.5, .07, .12, GOLD, .6)
    m.box(-.85 * ca, -.85 * sa, 48.95, .75, .06, .46, GOLD, .6)
    m.column(1.2 * ca, 1.2 * sa, 49.0, .16, .36, GOLD, 4)
    if m.detail:
        m.ellipsoid(0, 0, 50.35, .17, .17, .18, GOLD, 6, 4)


def build(m):
    main_block(m)
    for side in (-1, 1):
        arcade(m, side)
        wing(m, side)
    tower(m)
    clock_stage(m)
    belfry(m)
