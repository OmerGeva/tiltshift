"""Mark Taper Forum, 1967: a round theater standing over a reflecting pool.

The origin is the center of the drum at plaza level. The Music Center plaza is
on the negative Y side, the Ahmanson Theatre on the positive Y side. Radii,
heights, pool edges and roof equipment follow the 2023 federal lidar. The
colonnade around the court belongs to the Ahmanson block and is left out.

The wall carries a cast relief by an artist. It is not reproduced here. Plain
folded panels, with their own regular pattern, stand in for its texture.
"""
from math import asin, atan2, cos, hypot, pi, radians, sin, tau

from art import (circle, curtain, glass, lit, metal, warm,
                 washed, water)

POOL = [-24.95, -24.3, 24.8, -3.4]        # west, south, east, north edges
BRIDGE = (-4.9, 4.4)                      # entrance crossing, west and east
R = 21.87                                 # outer face of the drum

PLACE = dict(
    name="Mark Taper Forum",
    at=[-118.2477742, 34.0578009],
    angle=-37.2,
    group="attraction",
    view=[0, -2, 6, 19.2, 60, 14],
    detail=60,
    replace=[circle(0, 0, R, 28)],
    lot=dict(ground=[-25.4, -25.1, 25.4, 26.8], surface="plaza"),
)

CREAM = "e6dfd0"
RIM = washed("e6dfd0")
WALL = washed("e4dccb")                   # folds that catch the uplights
FOLD = "ddd5c4"                           # folds that stay in shade at night
RIBS = washed("ddd6c5")
GRANITE = "6d7274"
SOFFIT = "8b8d8b"
MULLION = metal("4a4d4e")
PANE = glass("26333b")
ROOM = curtain("33424a")
LAMP = warm("3a464b")
ROOF = "d6d6d1"
GUTTER = "b9bab6"
DUCT = metal("c3c7c7")
UNIT = metal("aeb4b5")
STEEL = metal("9da3a5")
PAVING = "b5b0a6"
WATER = water("2a5f86")

HALF = radians(26.5)                      # half the width of the lobby window
FRONT = -pi / 2
PANELS, LITES = 49, 9
# Bearings of every vertical joint, starting at the window's west edge.
WINDOW = [FRONT - HALF + 2 * HALF * i / LITES for i in range(LITES + 1)]
RELIEF = [FRONT + HALF + (tau - 2 * HALF) * i / PANELS for i in range(PANELS + 1)]
TURN = WINDOW[:-1] + RELIEF[:-1]

# Measured roof shell, outside to center.
DOME = [(20.35, 11.65), (18, 11.7), (16.5, 12.06), (14.5, 12.68), (12.5, 13.28),
        (10, 13.92), (7, 14.41), (4, 14.72), (0, 14.92)]


def at(r, a, z=None):
    p = (r * cos(a), r * sin(a))
    return p if z is None else (*p, z)


def ring(r):
    return [at(r, a) for a in TURN]


def lathe(m, profile):
    """Bands on the drum's own joints. The profile runs up the outside and in."""
    for (r1, z1, _), (r2, z2, tint) in zip(profile, profile[1:]):
        if r2 == 0:
            low = ring(r1)
            for a, b in zip(low, low[1:] + low[:1]):
                m.tri((*a, z1), (*b, z1), (0, 0, z2), tint)
        else:
            m.sides(ring(r1), z1, ring(r2), z2, tint)


def roof_at(x, y):
    r = hypot(x, y)
    for (r1, z1), (r2, z2) in zip(DOME, DOME[1:]):
        if r2 <= r <= r1:
            return z1 + (z2 - z1) * (r1 - r) / (r1 - r2)
    return DOME[0][1]


def base(m):
    wall = ([(20.3, .16, CREAM), (19.7, .16, PAVING), (19.3, .55, GRANITE), (19.2, 2.9, GRANITE),
             (19.5, 3.5, SOFFIT)] if m.detail else [(19.7, .16, CREAM), (19.2, 2.9, GRANITE)])
    lathe(m, [(20.9, 0, None), (20.9, .16, CREAM)] + wall + [(20.3, 3.85, SOFFIT),
              (20.75, 3.85, CREAM), (20.75, 4.55, CREAM), (21.85, 4.88, RIM), (21.95, 4.9, RIM),
              (21.95, 5.3, RIM), (21.35, 5.3, CREAM)])
    # Pale ribs sweep from the curb up under the overhang.
    curve = [(20.3, .19), (19.62, .24), (19.2, .6), (19.1, 2.9), (19.4, 3.44), (20.28, 3.76)]
    count, half = 28, .36
    for i in range(count):
        a = FRONT + tau * (i + .5) / count
        def edge(side, r, z, proud):
            return at(r + proud, a + side * asin(half / r), z)
        for (r1, z1), (r2, z2) in zip(curve, curve[1:]):
            m.quad(edge(-1, r1, z1, .18), edge(1, r1, z1, .18),
                   edge(1, r2, z2, .18), edge(-1, r2, z2, .18), RIBS)
            if m.detail and z1 > .2 and z2 < 3.7:
                m.quad(edge(-1, r1, z1, -.05), edge(-1, r1, z1, .18),
                       edge(-1, r2, z2, .18), edge(-1, r2, z2, -.05), RIBS)
                m.quad(edge(1, r1, z1, .18), edge(1, r1, z1, -.05),
                       edge(1, r2, z2, -.05), edge(1, r2, z2, .18), RIBS)
        if m.detail:
            # Downlights in the soffit, above each rib and bay.
            for shift in (0, .5):
                b = a + tau * shift / count
                x, y = at(20.05, b)
                m.quad(*[(x + u, y + v, 3.66) for u, v in ((-.1, -.1), (-.1, .1), (.1, .1), (.1, -.1))],
                       lit("fff0cf"))
    for i in range(14):
        m.light(*at(20.1, FRONT + tau * (i + .5) / 14), 1.1, 3.2, "ffe3b5")


def relief(m):
    """49 precast panels. Folds lean one way, then the other, panel by panel."""
    low, high = 5.3, 13.3
    if not m.detail:
        for a, b in zip(RELIEF, RELIEF[1:]):
            c = [a + (b - a) * i / 4 for i in range(5)]
            for u, v, tint in zip(c, c[1:], (FOLD, WALL, FOLD, WALL)):
                m.quad(at(21.76, u, low), at(21.76, v, low), at(21.76, v, high), at(21.76, u, high), tint)
        return
    folds = 4
    for k, (a, b) in enumerate(zip(RELIEF, RELIEF[1:])):
        lean = (.09, -.05, -.09, .05)[k % 4]
        def cut(j, top):
            t = j / (2 * folds)
            shift = lean * sin(pi * t) * (1 if top else -1)
            return a + (b - a) * (t + shift)
        for j in range(2 * folds):
            r1, r2 = (21.62, 21.86) if j % 2 == 0 else (21.86, 21.62)
            m.quad(at(r1, cut(j, 0), low), at(r2, cut(j + 1, 0), low),
                   at(r2, cut(j + 1, 1), high), at(r1, cut(j, 1), high), WALL if j % 2 else FOLD)
    # Close the panel edges beside the window.
    for a, s in ((RELIEF[0], 1), (RELIEF[-1], -1)):
        p = [at(21.4, a, low), at(21.64, a, low), at(21.64, a, high), at(21.4, a, high)]
        m.quad(*(p if s > 0 else p[::-1]), CREAM)


def lobby(m):
    """The upper lobby looks over the plaza through nine tall bays."""
    r, low, mid, high = 21.38, 5.3, 9.9, 13.3
    occupied = {(1, 0), (4, 0), (7, 1), (3, 1)}
    for i, (a, b) in enumerate(zip(WINDOW, WINDOW[1:])):
        for tier, (z1, z2) in enumerate(((low, mid), (mid, high))):
            tint = LAMP if (i, tier) in occupied else ROOM if (i + tier) % 3 == 0 else PANE
            m.quad(at(r, a, z1), at(r, b, z1), at(r, b, z2), at(r, a, z2), tint)
        if m.detail:
            m.beam(at(r + .04, a, mid), at(r + .04, b, mid), .06, MULLION, 4)
    for i, a in enumerate(WINDOW):
        if m.detail or i % 3 == 0:
            m.box(*at(r + .08, a), low, .2 if i % 3 == 0 else .1, .18, high - low, MULLION,
                  a + pi / 2, top=False, bottom=False)


def roof(m):
    lathe(m, [(21.35, 13.3, None), (21.9, 13.3, CREAM), (21.9, 13.74, RIM), (21.05, 13.74, CREAM),
              (21.05, 12.45, GUTTER), (20.35, 12.45, GUTTER), (20.35, 11.65, GUTTER)]
          + [(r, z, GUTTER if r > 17 else ROOF) for r, z in (DOME[1:] if m.detail else DOME[1::2] + DOME[-1:])])

    def duct(path, width, top, tint=DUCT):
        for (x1, y1), (x2, y2) in zip(path, path[1:]):
            floor = min(roof_at(x1, y1), roof_at(x2, y2), roof_at((x1 + x2) / 2, (y1 + y2) / 2)) - .05
            m.box((x1 + x2) / 2, (y1 + y2) / 2, floor, hypot(x2 - x1, y2 - y1) + width * .6, width,
                  top - floor, tint, atan2(y2 - y1, x2 - x1), bottom=False)

    # Low curved screens on both flanks.
    duct([(-10.8, 9.5), (-13.1, 5.3), (-14.1, 0), (-13.5, -5.3)], .55, 14.14)
    duct([(11.2, 9.2), (13.5, 5.3), (14.3, 0), (13.4, -5.3)], .55, 14.12)
    # Winding ducts toward the plaza.
    duct([(-13.6, -8.4), (-10.8, -7.9), (-8.9, -10.8), (-6.6, -11.8), (-5.9, -14.8)], .95, 14.42)
    duct([(14.6, -6.9), (11.8, -7.9), (8.9, -10.8), (5.9, -12.2), (5.0, -15.2)], .95, 14.42)
    # Long air handlers around the gutter.
    duct([(-17.2, -9.4), (-13.3, -14.0)], 1.9, 13.88, UNIT)
    duct([(16.8, -9.9), (13.2, -13.9)], 1.7, 13.88, UNIT)
    duct([(-17.7, 7.6), (-13.5, 13.7)], 2.2, 14.1, UNIT)
    duct([(6.6, -19.2), (10.3, -17.5)], 1.5, 14.05, UNIT)
    duct([(-9.2, 17.6), (-6.7, 18.5)], 2.0, 13.55, UNIT)
    duct([(-3.0, 13.6), (-.1, 13.6)], 2.3, 14.23, UNIT)
    duct([(-17.7, -6.4), (-14.4, -5.4)], .8, 13.7)
    duct([(17.9, -7.2), (15.0, -6.2)], .8, 13.8)
    duct([(-12.7, -15.1), (-9.3, -12.3)], 1.1, 13.6)
    duct([(11.8, -15.1), (9.0, -11.9)], 1.1, 13.7)
    duct([(-17.9, 6.6), (-14.7, 5.6)], .8, 13.8)
    duct([(-5.5, 14.9), (-5.6, 19.1), (2.7, 19.1), (2.0, 15.2), (6.6, 12.9)], .9, 13.8)
    duct([(-3.3, -14.3), (-3.9, -18.9), (3.3, -18.9), (2.9, -15.4)], .9, 13.83)
    duct([(7.6, 18.0), (11.0, 15.9), (10.5, 13.1)], .9, 13.7)
    # A raised duct climbs over the shell.
    a, b, w = (10.5, 13.1), (3.7, 5.0), .42
    dx, dy = (b[1] - a[1]), -(b[0] - a[0])
    k = w / hypot(dx, dy)
    low = [(a[0] - dx * k, a[1] - dy * k), (a[0] + dx * k, a[1] + dy * k)]
    far = [(b[0] - dx * k, b[1] - dy * k), (b[0] + dx * k, b[1] + dy * k)]
    p = [(*low[0], 13.75), (*low[1], 13.75), (*far[1], 15.53), (*far[0], 15.53)]
    foot = [(x, y, roof_at(x, y) - .05) for x, y, _ in p]
    m.quad(*p[::-1], DUCT)
    for i in range(4):
        j = (i + 1) % 4
        m.quad(foot[j], foot[i], p[i], p[j], DUCT)
    # Vents on the crown and the tallest pipe on the roof.
    for x, y, z in ((-3.3, 8.2, 14.85), (3.3, 8.2, 14.85), (-9.0, 7.2, 13.95), (9.0, 7.0, 13.95)):
        m.box(x, y, roof_at(x, y) - .05, .9, .9, z - roof_at(x, y) + .05, UNIT, bottom=False)
    for x, y, z in ((-2.9, 12.1, 16.4), (0, 14.85, 15.85)):
        m.column(x, y, roof_at(x, y) - .05, .13, z - roof_at(x, y) + .05, STEEL, 6)


def basin(m):
    """Water on both sides of the entrance crossing, up to the drum's curb."""
    w, s, e, n = POOL
    level, r = .09, 20.85
    steps = 14 if m.detail else 9

    def shore(x_from, y_from, x_to, y_to):
        a, b = atan2(y_from, x_from), atan2(y_to, x_to)
        return [at(r, a + (b - a) * i / steps) for i in range(steps + 1)]

    left, right = BRIDGE
    for ring_ in ([(w, n), (w, s), (left, s)] + shore(left, -(r * r - left * left) ** .5, -(r * r - n * n) ** .5, n),
                  [(e, s), (e, n)] + shore((r * r - n * n) ** .5, n, right, -(r * r - right * right) ** .5) + [(right, s)]):
        m.cap(ring_, level, WATER)
    c = .3
    for x, y, a, b in ((w - c / 2, (s + n) / 2, c, n - s), (e + c / 2, (s + n) / 2, c, n - s),
                       ((w + left) / 2, s - c / 2, left - w + 2 * c, c), ((right + e) / 2, s - c / 2, e - right + 2 * c, c),
                       ((w - 20.6) / 2, n + c / 2, -20.6 - w + 2 * c, c), ((e + 20.6) / 2, n + c / 2, e - 20.6 + 2 * c, c),
                       (left + c / 2, (s - 20.4) / 2, c, -20.4 - s), (right - c / 2, (s - 20.4) / 2, c, -20.4 - s)):
        m.box(x, y, 0, a, b, .14, CREAM, bottom=False)
    for x in (-22, -14.5, 14.5, 22):
        m.light(x, -21.5, .2, 2.8, "8fd8e6")
    for x in (-22.9, 22.9):
        m.light(x, -11, .2, 2.4, "8fd8e6")
    if m.detail:
        for path in ([(left + .2, -24.4), (left + .2, -20.9)], [(right - .2, -24.4), (right - .2, -20.9)],
                     [(w, n + .2), (-21.0, n + .2)], [(21.0, n + .2), (e, n + .2)]):
            (x1, y1), (x2, y2) = path
            for h in (.6, 1.1):
                m.beam((x1, y1, h), (x2, y2, h), .03, STEEL, 4)
            for i in range(4):
                x, y = x1 + (x2 - x1) * i / 3, y1 + (y2 - y1) * i / 3
                m.beam((x, y, .1), (x, y, 1.1), .03, STEEL, 4)


def doors(m):
    # Plaza side: a flat canopy leads over the crossing to the lobby doors.
    m.box(0, -22.6, 3.36, 3.7, 5.0, .26, metal("a4a7a6"))
    for x in (-1.6, 1.6):
        m.box(x, -24.7, 0, .16, .16, 3.36, STEEL, top=False, bottom=False)
    for side, y, spans in ((-1, -19.62, (-3, -1, 1, 3)), (1, 19.62, (-3, -1, 1, 3))):
        m.box(0, y, .16, 8.2, .5, 2.75, GRANITE, bottom=False)
        for i, x in enumerate(spans):
            face = y + side * .28
            q = [(x - .92, face, .22), (x + .92, face, .22), (x + .92, face, 2.7), (x - .92, face, 2.7)]
            m.quad(*(q if side < 0 else [q[1], q[0], q[3], q[2]]), LAMP if i in (1, 2) else PANE)
            if m.detail:
                m.box(x, face + side * .03, .22, .07, .06, 2.48, MULLION, top=False, bottom=False)
    m.light(0, -21.3, 1.2, 2.6, "ffd9a0")
    m.light(0, 21.3, 1.2, 3, "ffd9a0")
    # Ahmanson side: a low landing with curved rails.
    m.box(0, 21.75, 0, 8.3, 2.2, .28, CREAM, bottom=False)
    m.box(0, 23.0, 0, 6.6, .4, .14, CREAM, bottom=False)
    if m.detail:
        for s in (-1, 1):
            path = [(s * (1.4 + i * 1.25), 22.75 - .055 * (i * 1.25) ** 1.6) for i in range(5)]
            for h in (.6, 1.15):
                m.rail([(x, y, h) for x, y in path], .03, STEEL, 4)
            for x, y in path:
                m.beam((x, y, 0), (x, y, 1.15), .03, STEEL, 4)


def build(m):
    base(m)
    relief(m)
    lobby(m)
    roof(m)
    basin(m)
    doors(m)
