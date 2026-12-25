"""384 Post Street, the former Saks Fifth Avenue store on Union Square.

Local metres, +X along Post Street, +Y up Powell Street. Heights are survey
elevations less the map's ground at the origin. See source.json.
"""
from math import cos, hypot, pi, radians, sin

from art import edges, glass, metal, window

DATUM = 26.79
DRUM = (-18.6, -14.9, 6.3)
NOOK = .45   # panels and windows sit this far behind the belts and columns

PRECAST = 'd6cbbb'
PANEL = 'ddd3c4'
SHADE = '8d857b'
DARK = glass('33414a')
WORKLIGHT = window('47525a')
FRAME = '3a3833'
BRONZE = metal('a98a55')
ROOF = 'dedbd2'
CURB = 'c9c6bd'
UNIT = metal('a5a9a8')


def z_(elevation):
    return elevation - DATUM


def arc(x, y, r, start, stop, n):
    return [(x + r * cos(radians(start + (stop - start) * i / n)),
             y + r * sin(radians(start + (stop - start) * i / n))) for i in range(n + 1)]


# Street frontages first, counterclockwise from the Powell side of the drum.
STREET = arc(*DRUM, 142, 309, 24) + [
    (-14.6, -18.3), (-13.4, -18.3), (-13.4, -21.05), (2.4, -21.05), (2.4, -19.85),
    (6.8, -19.85), (6.8, -21.05), (23.9, -21.05), (23.9, -20)]
PARTY = [(25, -20), (25, 21.2), (10.9, 21.35), (-23.1, 21.35), (-23.1, 20.1)]
POWELL = [(-24.4, 20.1), (-24.4, 8.1), (-23.2, 8.1), (-23.2, .1), (-24.4, .1),
          (-24.4, -10.2), (-22.4, -10.2), (-22.4, -11.02)]
PLAN = STREET + PARTY + POWELL
# The cornice sails past the drum and both recesses in a single sweep.
CORNICE = arc(-19.3, -16, 6, 180, 270, 12) + [
    (23.7, -22), (24.2, -21.5), (25, -20.6), (25, 21.2), (10.9, 21.35), (-23.1, 21.35),
    (-23.1, 20.4), (-24.7, 20.3), (-25.3, 19.7)]

PLACE = dict(name='384 Post Street', at=[-122.4080927, 37.7886236], angle=9.2,
             group='building', order=110, detail=60,
             view=[-3, -10, 12, 19.0, 50, -2],
             replace=[[(-25.3, 19), (-25.3, -15.1), (-24, -18.9), (-21.2, -21), (-19.7, -21.5),
                       (23.1, -21.6), (24, -20.2), (25, -19.3), (25, 21.2), (10.9, 21.4),
                       (-23.1, 21.4), (-23.1, 20.2)]])


def inset(ring, amounts):
    """Move each edge inward by its own distance and mitre the corners."""
    lines = []
    for (a, b), d in zip(edges(ring), amounts):
        dx, dy = b[0] - a[0], b[1] - a[1]
        k = hypot(dx, dy)
        lines.append((a[0] - dy / k * d, a[1] + dx / k * d, dx / k, dy / k))
    out = []
    for i, (x, y, u, v) in enumerate(lines):
        px, py, pu, pv = lines[i - 1]
        cross = pu * v - pv * u
        t = ((x - px) * v - (y - py) * u) / cross
        out.append((px + pu * t, py + pv * t))
    return out


# PLAN edge i starts at point i. Party walls and their returns stay in place.
FIRST, LAST = len(STREET) - 1, len(STREET) + len(PARTY) - 1
BACK = inset(PLAN, [0 if FIRST <= i <= LAST else NOOK for i in range(len(PLAN))])


def flat(ax, ay, bx, by):
    """Coordinates on a straight frontage: distance along, elevation, projection."""
    k = hypot(bx - ax, by - ay)
    u, v = (bx - ax) / k, (by - ay) / k

    def point(s, z, out=0):
        return (ax + s * u + (out - NOOK) * v, ay + s * v - (out - NOOK) * u, z_(z))
    return point


def drum(s, z, out=0):
    """The same coordinates around the corner. Distance s is measured from south-west."""
    x, y, r = DRUM
    a = radians(225) + s / (r - NOOK)
    return (x + (r - NOOK + out) * cos(a), y + (r - NOOK + out) * sin(a), z_(z))


POST = flat(0, -21.05, 1, -21.05)
POST_NICHE = flat(0, -19.85, 1, -19.85)
# Along Powell the direction of travel is south, so s runs from -y.
SIDE = flat(-24.4, 0, -24.4, -1)
SIDE_NICHE = flat(-23.2, 0, -23.2, -1)

BELTS = [(30.9, 32.75), (36.0, 37.85), (41.2, 42.95), (46.3, 48.15), (51.15, 52.3)]
STOREYS = [(32.75, 36.0), (37.85, 41.2), (42.95, 46.3), (48.15, 51.15)]


def ground(x, y):
    """Sloping pavement around the corner, as an elevation."""
    return DATUM - .04 - .02 * (x + 25) + .039 * (y + 22)


def patch(m, at, s0, s1, z0, z1, paint, out=0, n=1):
    for i in range(n):
        a, b = s0 + (s1 - s0) * i / n, s0 + (s1 - s0) * (i + 1) / n
        m.quad(at(a, z0, out), at(b, z0, out), at(b, z1, out), at(a, z1, out), paint)


def opening(m, at, s, width, z0, z1, pane, n=1, bars=2, splay=.36, rim=.34, color=PANEL):
    """A dark window behind the splayed precast surround used on each frontage."""
    a, b = s - width / 2, s + width / 2
    patch(m, at, a, b, z0, z1, pane, .05, n)
    c, d, lo, hi = a - splay, b + splay, z0 - splay, z1 + splay
    m.quad(at(c, lo, rim), at(a, z0, .05), at(a, z1, .05), at(c, hi, rim), color)
    m.quad(at(b, z0, .05), at(d, lo, rim), at(d, hi, rim), at(b, z1, .05), color)
    for i in range(n):
        p, q = a + width * i / n, a + width * (i + 1) / n
        j, k = c + (d - c) * i / n, c + (d - c) * (i + 1) / n
        m.quad(at(j, lo, rim), at(k, lo, rim), at(q, z0, .05), at(p, z0, .05), color)
        m.quad(at(p, z1, .05), at(q, z1, .05), at(k, hi, rim), at(j, hi, rim), color)
    if m.detail:
        # Outer edges give the surround its narrow shadow against the wall.
        m.quad(at(c, lo, 0), at(c, lo, rim), at(c, hi, rim), at(c, hi, 0), color)
        m.quad(at(d, lo, rim), at(d, lo, 0), at(d, hi, 0), at(d, hi, rim), color)
        for i in range(1, bars + 1):
            t = a + width * i / (bars + 1)
            patch(m, at, t - .05, t + .05, z0, z1, FRAME, .1)


def blank(m, at, s, width, z0, z1):
    """A raised, windowless precast panel with an open joint on every side."""
    a, b, lo, hi, out = s - width / 2, s + width / 2, z0 + .1, z1 - .1, .3
    patch(m, at, a, b, lo, hi, PANEL, out)
    if m.detail:
        m.quad(at(a, lo, 0), at(a, lo, out), at(a, hi, out), at(a, hi, 0), PANEL)
        m.quad(at(b, lo, out), at(b, lo, 0), at(b, hi, 0), at(b, hi, out), PANEL)
        m.quad(at(a, hi, out), at(b, hi, out), at(b, hi, 0), at(a, hi, 0), PANEL)


def shopfront(m, at, s, width, base, pane, n=1, bars=2, top=30.45):
    """Bronze framed glass that follows the slope at its foot."""
    a, b = s - width / 2, s + width / 2
    patch(m, at, a, b, base - .5, top, BRONZE, .08, n)
    patch(m, at, a + .16, b - .16, base + .75, top - .2, pane, .14, n)
    if m.detail:
        patch(m, at, a, b, top - 1.35, top - 1.12, BRONZE, .2, n)
        for i in range(1, bars + 1):
            t = a + width * i / (bars + 1)
            patch(m, at, t - .05, t + .05, base + .75, top - .2, BRONZE, .2)


def awning(m, at, a, b):
    ink = '2b2b2c'
    m.quad(at(a, 29.45, 1.75), at(b, 29.45, 1.75), at(b, 30.3, .3), at(a, 30.3, .3), ink)
    m.quad(at(a, 30.24, .3), at(b, 30.24, .3), at(b, 29.39, 1.75), at(a, 29.39, 1.75), ink)
    m.quad(at(a, 29.15, 1.77), at(b, 29.15, 1.77), at(b, 29.47, 1.77), at(a, 29.47, 1.77), ink)


def rooms(key):
    """The store is empty. A few work lights stay on, the same ones at every distance."""
    lit = {'d1-0', 'd4-1', 'p2-1', 'p5-0', 'p5-4', 'n3', 's5-3'}
    return WORKLIGHT if key in lit else DARK


def frontages(m):
    piers = (-12.85, -8.5, -3.3, 1.85, 7.35, 12.2, 17.3, 23.3)
    bays = (-10.7, -5.9, -.75, 9.75, 14.75, 20.2)
    for i, s in enumerate(bays):
        opening(m, POST, s, 3.0, 33.1, 35.65, rooms(f'p2-{i}'))
        for z0, z1 in STOREYS[1:3]:
            blank(m, POST, s, 3.95, z0, z1)
        opening(m, POST, s, 3.0, 48.5, 50.8, rooms(f'p5-{i}'))
        shopfront(m, POST, s, 3.8, ground(s, -21), DARK)
    for i, (z0, z1) in enumerate(STOREYS):
        opening(m, POST_NICHE, 4.6, 3.0, z0 + .36, z1 - .36, rooms(f'n{i + 2}'))
    shopfront(m, POST_NICHE, 4.6, 3.6, ground(4.6, -20), DARK)
    awning(m, POST, -13, 2.2)
    awning(m, POST, 7, 23.7)

    # Two bays either side of a tall glazed recess on Powell Street.
    south, north = (2.45, 7.55), (-11.2, -17.0)
    for i, s in enumerate(south + north):
        if s > 0:
            opening(m, SIDE, s, 3.0, 33.1, 35.65, rooms(f's2-{i}'))
        else:
            blank(m, SIDE, s, 4.6, *STOREYS[0])
        for z0, z1 in STOREYS[1:3]:
            blank(m, SIDE, s, 3.95 if s > 0 else 4.6, z0, z1)
        opening(m, SIDE, s, 3.0, 48.5, 50.8, rooms(f's5-{i}'))
        shopfront(m, SIDE, s, 3.6, ground(-24.4, -s), DARK)
    awning(m, SIDE, .1, 10)
    for z0, z1 in ((33.1, 35.65), (38.2, 40.85), (43.3, 50.8)):
        opening(m, SIDE_NICHE, -4.1, 6.2, z0, z1, DARK, bars=6)
    shopfront(m, SIDE_NICHE, -4.1, 6.2, ground(-23.2, 4.1), DARK, bars=3)

    pitch = radians(60) * (DRUM[2] - NOOK)
    for i in (-1, 0, 1):
        for f, (z0, z1) in enumerate(STOREYS):
            opening(m, drum, i * pitch, 3.5, z0 + .36, z1 - .36, rooms(f'd{f + 1}-{i + 1}'), n=4, bars=3)
        shopfront(m, drum, i * pitch, 4.5, ground(-23, -19), WORKLIGHT if not i else DARK, n=4, bars=3)

    # Engaged round columns divide the bays from pavement to cornice.
    for at, spots in ((POST, piers), (SIDE, (.0, 5.0, 10.05, -8.25, -14.1, -19.9)),
                      (drum, (-pitch / 2, pitch / 2))):
        for s in spots:
            x, y, _ = at(s, 0, NOOK - .56)
            foot = z_(ground(x, y)) - 1
            m.column(x, y, foot, .5, z_(52.55) - foot, PRECAST, 12 if m.detail else 6, cap=False)


def roof(m):
    top, deck = z_(55.65), z_(52.9)
    m.sides(CORNICE, z_(52.55), CORNICE, top, PRECAST)
    m.cap([p for p in reversed(CORNICE)], z_(52.55), SHADE)
    m.cap(CORNICE, deck, ROOF)
    # The parapet slopes inward from a narrow lip. Flat canopies cover the
    # rounded corner and the Powell recess.
    lip = metal('cfcbc1')
    a, b = -13.5, 24.1
    m.quad((a, -21.98, top), (b, -21.98, top), (b, -17.6, deck + .06), (a, -17.6, deck + .06), ROOF)
    m.tri((b, -21.98, deck), (b, -17.6, deck), (b, -21.98, top), CURB)
    for a, b in ((-9.1, 0), (9.4, 20)):
        m.quad((-25.28, a, top), (-21.6, a, deck + .06), (-21.6, b, deck + .06), (-25.28, b, top), ROOF)
    m.tri((-21.6, 20, deck), (-25.28, 20, deck), (-25.28, 20, top), CURB)
    corner = [(-25.28, -9.1)] + arc(-19.3, -16, 5.98, 180, 270, 12) + [(-13.5, -21.98), (-13.5, -18.6), (-22.4, -9.1)]
    m.prism(corner, deck, top + .015, CURB, ROOF)
    m.box(-21.4, 4.7, deck, 7.76, 9.4, top + .015 - deck, CURB, top=ROOF, bottom=False)
    m.box(-14.6, 18.7, deck, 6.6, 4.4, z_(55.6) - deck, CURB, top=ROOF, bottom=False)

    # C-shaped plant storey, open to a sunken cooling unit on the west.
    house = [(7.5, -5.4), (24.95, -5.4), (24.95, 21.1), (7.4, 21.1), (7.4, 16.5), (15.8, 16.5),
             (15.8, 6.6), (7.5, 6.6)]
    high = z_(58)
    m.prism(house, deck, high, CURB, ROOF)
    m.box(10.75, 18.8, high, 6.7, 4.5, 2.6, CURB, top=ROOF, bottom=False)
    m.box(20.3, 13, high, 6.4, 3.1, 2.2, CURB, top=ROOF, bottom=False)
    m.box(12.2, 10.1, deck, 4.6, 4.9, z_(57.3) - deck, UNIT, bottom=False)
    if m.detail:
        for a, b in edges(house):
            x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            dx, dy = b[0] - a[0], b[1] - a[1]
            k = hypot(dx, dy)
            m.box(x - dy / k * .16, y + dx / k * .16, high, abs(dx) / k * (k - .02) + abs(dy) / k * .3,
                  abs(dy) / k * (k - .02) + abs(dx) / k * .3, .85, CURB, top=lip, bottom=False)
        m.column(12.2, 10.1, z_(57.3), 1.7, .7, UNIT, 16, cap='4c5558')

    # Ribbed round skylight over the middle of the sales floors.
    x, y, r = 3.5, -.3, 3.6
    n = 24 if m.detail else 12
    m.column(x, y, deck, r, .5, CURB, n, cap=False)
    m.lathe(x, y, [(r, deck + .5), (r * .62, deck + 1.0), (r * .2, deck + 1.25)], glass('8fa3a6'), n)
    m.column(x, y, deck + 1.2, r * .21, .12, lip, 12)
    if m.detail:
        for i in range(n):
            c, s = cos(2 * pi * i / n), sin(2 * pi * i / n)
            path = [(x + c * k * r, y + s * k * r, deck + z) for k, z in ((1, .54), (.62, 1.04), (.2, 1.29))]
            for a, b in zip(path, path[1:]):
                m.beam(a, b, .06, 'eeebe2', 3)
        # Small fans and vents in the open deck, and a low expansion curb.
        for a, b, w, d, h in ((-12.4, -12.2, 2.2, 2.2, 1.3), (-8.5, -13.4, 1.1, 1.0, .75),
                              (-13, -6.6, 1.5, 2.2, 1.4), (-4.2, -6, .8, .8, .8)):
            m.box(a, b, deck, w, d, h, UNIT, bottom=False)
        m.box(-5.1, 7.4, deck, 24.6, .3, .28, CURB, bottom=False)


def build(m):
    m.sides(BACK, -3, BACK, z_(52.55), PRECAST)
    street = range(0, len(STREET) - 1), range(len(STREET) + len(PARTY) - 1, len(PLAN))
    for z0, z1 in BELTS:
        lo, hi = z_(z0), z_(z1)
        for part in street:
            for i in part:
                j = (i + 1) % len(PLAN)
                a, b, c, d = PLAN[i], PLAN[j], BACK[j], BACK[i]
                m.quad((*a, lo), (*b, lo), (*b, hi), (*a, hi), PRECAST)
                m.quad((*a, hi), (*b, hi), (*c, hi), (*d, hi), PRECAST)
                if m.detail:
                    m.quad((*d, lo), (*c, lo), (*b, lo), (*a, lo), PRECAST)
    frontages(m)
    roof(m)
