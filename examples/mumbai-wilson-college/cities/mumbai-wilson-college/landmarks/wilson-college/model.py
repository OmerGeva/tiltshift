"""Wilson College, Mumbai: the 1889 building with its 1922, 1934 and 1943 extensions.

Two straight ranges meet at a slight bend. Frame A is the extension range on the
west, frame B the original building on the east. In each, u runs east along the
seaward front and v runs back from it. The sea is on the negative Y side.
"""
from math import cos, pi, radians, sin

from art import ashlar, circle, glass, metal, shingle, warm

def spot(frame, u, v):
    """Site position of a point given along and behind one of the two fronts."""
    turn = radians(1.75 if frame == "A" else -5.8)
    x, y = (-63.2, -9.8) if frame == "A" else spot("A", 63.0, 0)
    return (x + u * cos(turn) - v * sin(turn), y + u * sin(turn) + v * cos(turn))


def outline(*path):
    return [spot(*p) for p in path]


PLACE = dict(
    name="Wilson College",
    at=[72.81090896, 18.95639155],
    angle=0,
    group="attraction",
    view=[0, -4, 7, 18.0, 56, 16],
    detail=70,
    replace=[
        outline(("A", 0, 0), ("A", 63, 0), ("B", 19.4, 0), ("B", 19.4, -7), ("B", 29, -7), ("B", 29, 0),
                ("B", 46.9, 0), ("B", 46.9, -2.5), ("B", 61, -2.5), ("B", 61, 21.3), ("B", 46.9, 21.3),
                ("B", 46.9, 11.8), ("B", 33.8, 11.8), ("B", 33.8, 33.3), ("B", 19, 33.3), ("B", 19, 11.8),
                ("B", 9.1, 11.8), ("B", 9.1, 17.6), ("B", .5, 17.6), ("A", 62, 14.6), ("A", 51.2, 14.6),
                ("A", 51.2, 21.8), ("A", 37.4, 21.2), ("A", 14, 21.2), ("A", 14, 25.6), ("A", 3.3, 25.6),
                ("A", 3.3, 12.5), ("A", 0, 12.5)),
    ],
    lot=dict(surface="plaza", ground=outline(
        ("A", -1.2, -4.4), ("A", 62.5, -4.4), ("B", 18, -4.4), ("B", 18, -8.8), ("B", 30.4, -8.8),
        ("B", 30.4, -4.4), ("B", 63, -4.4), ("B", 63, 22.6), ("B", 45.6, 22.6), ("B", 45.6, 13), ("B", 35, 13),
        ("B", 35, 34.6), ("B", 17.8, 34.6), ("B", 17.8, 13), ("B", 10.3, 13), ("B", 10.3, 18.8), ("B", -.6, 18.8),
        ("A", 62.4, 15.8), ("A", 52.4, 15.8), ("A", 52.4, 23), ("A", 15.2, 22.4), ("A", 15.2, 26.8),
        ("A", 2.1, 26.8), ("A", 2.1, 13.7), ("A", -1.2, 13.7))),
)

BASALT = ashlar("77766f")
SAND = ashlar("c7a67c")
CREAM = "e9dcc0"
STUCCO = "d8cbb0"
WHITE = "efe9da"
TILE = shingle("96655a")
RED = "983d32"
TIMBER = "d9b98f"
VOID = "2a2625"
PANE = glass("39444b")
LAMP = warm("4a4640")
DECK = "a9a297"

GROUND, SILL, STRING, RAIL, EAVE, RIDGE = 4.9, 6.0, 9.2, 10.2, 12.2, 15.8


class Frame:
    """Positions along and behind one straight front."""

    def __init__(self, m, x, y, degrees):
        self.m, self.x, self.y = m, x, y
        self.c, self.s = cos(radians(degrees)), sin(radians(degrees))

    def at(self, u, v):
        return (self.x + u * self.c - v * self.s, self.y + u * self.s + v * self.c)

    def pt(self, u, v, z):
        return (*self.at(u, v), z)

    def ring(self, u0, v0, u1, v1):
        return [self.at(*p) for p in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]

    def block(self, u0, v0, u1, v1, z, top, tint, cap=False):
        self.m.prism(self.ring(u0, v0, u1, v1), z, top, tint, cap=cap)

    def south(self, u0, u1, v):
        return self.m.wall(self.at(u0, v), self.at(u1, v))

    def north(self, u0, u1, v):
        return self.m.wall(self.at(u1, v), self.at(u0, v))

    def east(self, u, v0, v1):
        return self.m.wall(self.at(u, v0), self.at(u, v1))

    def west(self, u, v0, v1):
        return self.m.wall(self.at(u, v1), self.at(u, v0))

    def face(self, points, tint):
        a = [self.pt(*p) for p in points]
        for i in range(1, len(a) - 1):
            self.m.tri(a[0], a[i], a[i + 1], tint)


def pointed(m, w, s, z, width, h, tint, out):
    """A pointed-arch panel. The distant one keeps only the point."""
    r = width / 2
    spring = z + h - width * .72
    p = [(s - r, z), (s + r, z), (s + r, spring)]
    if m.detail:
        p += [(s + r * .76, spring + width * .4), (s, z + h), (s - r * .76, spring + width * .4)]
    else:
        p += [(s, z + h)]
    p += [(s - r, spring)]
    q = [w.pt(a, b, out) for a, b in p]
    for i in range(1, len(q) - 1):
        m.tri(q[0], q[i], q[i + 1], tint)


def opening(m, w, s, z, width, h, tint, band=.28, stone=SAND):
    pointed(m, w, s, z, width + 2 * band, h + band * 1.3, stone, .05)
    pointed(m, w, s, z, width, h, tint, .1)


def arcade(m, w, s0, s1, n, z, h, fill=.72, seed=0, stone=SAND, dark=VOID):
    step = (s1 - s0) / n
    for i in range(n):
        lamp = (i * 5 + seed) % 9 == 0
        opening(m, w, s0 + step * (i + .5), z, step * fill, h, LAMP if lamp else dark,
                min(.3, step * (1 - fill) * .42), stone)


def balustrade(m, w, s0, s1, z=GROUND + .12, h=.95, holes=True):
    w.panel((s0 + s1) / 2, z, s1 - s0, h, CREAM, .13)
    if m.detail and holes:
        n = int((s1 - s0) / .85)
        for i in range(n):
            w.panel(s0 + (s1 - s0) * (i + .5) / n, z + .28, .42, .4, "8a8071", .16)


def string(w, z, s0=None, s1=None, h=.2):
    s0, s1 = s0 or 0, s1 or w.length
    w.panel((s0 + s1) / 2, z, s1 - s0, h, CREAM, .08)


def gable(f, u0, u1, v0, v1, eave, ridge, tint=BASALT, front=True, back=True, over=.7, reach=.8, timber=.42):
    """A tiled roof with its ridge running back from the front."""
    m, mid = f.m, (u0 + u1) / 2
    fall = (ridge - eave) / (mid - u0) * over
    a, b = v0 - (reach if front else 0), v1 + (reach if back else 0)
    lo, w0, w1 = eave - fall, u0 - over, u1 + over
    f.face([(w0, b, lo), (w0, a, lo), (mid, a, ridge), (mid, b, ridge)], TILE)
    f.face([(w1, a, lo), (w1, b, lo), (mid, b, ridge), (mid, a, ridge)], TILE)
    for on, v, d in ((front, v0, -1), (back, v1, 1)):
        if not on:
            continue
        p = [(u0, v, eave - .05), (u1, v, eave - .05), (mid, v, ridge - .12)]
        f.face(p if d < 0 else [p[1], p[0], p[2]], tint)
        # Slatted timber fills the head of each gable, above a red tie beam.
        k = 1 - timber
        z = eave + (ridge - eave) * k
        p = [(u0 + (mid - u0) * k, v + d * .1, z), (u1 + (mid - u1) * k, v + d * .1, z), (mid, v + d * .1, ridge - .15)]
        f.face(p if d < 0 else [p[1], p[0], p[2]], TIMBER)
        wall = f.south(p[0][0], p[1][0], v + d * .1) if d < 0 else f.north(p[0][0], p[1][0], v + d * .1)
        wall.panel(wall.length / 2, z - .12, wall.length, .24, RED, .05)
        if m.detail:
            half = wall.length / 2
            for i in range(-3, 4):
                s = i * half / 4
                wall.panel(half + s, z, .11, (ridge - .3 - z) * (1 - abs(s) / half), RED, .05)
        v = a if d < 0 else b
        for e in (w0, w1):
            m.beam(f.pt(e, v, lo + .02), f.pt(mid, v, ridge + .02), .17, RED, 4 if m.detail else 3)
        m.beam(f.pt(mid, v, ridge), f.pt(mid, v, ridge + 1.1), .09, RED, 4 if m.detail else 3, .03)
    for e, wall in ((w0, f.west(w0, a, b)), (w1, f.east(w1, a, b))):
        wall.panel(wall.length / 2, lo - .2, wall.length, .24, RED, .01)


def range_roof(f, u0, u1, depth, hip=0):
    """The long roof over an open timber verandah."""
    mid, low = depth / 2, EAVE - .4
    f.face([(u0, -.8, low), (u1, -.8, low), (u1, mid, RIDGE), (u0 + hip, mid, RIDGE)], TILE)
    f.face([(u1, depth + .5, low + .15), (u0, depth + .5, low + .15), (u0 + hip, mid, RIDGE), (u1, mid, RIDGE)], TILE)
    if hip:
        f.face([(u0, depth + .5, low), (u0, -.8, low), (u0 + hip, mid, RIDGE)], TILE)
        w = f.west(u0, -.8, depth + .5)
        w.panel(w.length / 2, low - .2, w.length, .22, RED, .01)
    w = f.south(u0, u1, -.8)
    w.panel(w.length / 2, low - .2, w.length, .22, RED, .01)


def front(f, u0, u1, depth, seed=0):
    """Basalt wall, string courses and the set-back second-floor verandah."""
    m = f.m
    f.block(u0, 0, u1, depth, 0, RAIL, BASALT)
    f.face([(u0, 0, RAIL), (u1, 0, RAIL), (u1, 1.5, RAIL), (u0, 1.5, RAIL)], CREAM)
    f.block(u0, 1.5, u1, depth, RAIL, EAVE + .1, "4b4540")
    w = f.south(u0, u1, 0)
    string(w, GROUND)
    string(w, STRING)
    n = round((u1 - u0) / 2.3)
    back = f.south(u0, u1, 1.5)
    for i in range(n):
        if (i * 4 + seed) % 11 == 0:
            back.panel((u1 - u0) * (i + .5) / n, RAIL + .1, 1.3, 1.5, LAMP, .05)
        if m.detail:
            m.beam(f.pt(u0 + (u1 - u0) * i / n, .15, RAIL), f.pt(u0 + (u1 - u0) * i / n, .15, EAVE), .09, WHITE, 4)
            if i % 2:
                for d in (-.3, 0, .3):
                    w.panel((u1 - u0) * (i + .5) / n + d, STRING + .3, .15, .5, VOID, .05)
    return w


def dormer(f, u, v, side, z=9.7, width=2.5, top=13.4, into=3.6):
    """A gabled dormer that breaks the eave, with a pair of pointed lights."""
    m, h = f.m, width / 2
    eave = top - 1.5
    wall = f.east(u, v - h, v + h) if side > 0 else f.west(u, v - h, v + h)
    wall.panel(h, z, width, eave - z, CREAM, .12)
    m.tri(wall.pt(0, eave, .12), wall.pt(width, eave, .12), wall.pt(h, top, .12), TIMBER)
    for s in (h - .5, h + .5):
        pointed(m, wall, s, z + .3, .75, 2.2, PANE, .17)
    out, a, b, lo = .75, -.45, width + .45, eave - .55
    m.quad(wall.pt(a, lo, out), wall.pt(h, top + .1, out), wall.pt(h, top + .1, -into), wall.pt(a, lo, -into), TILE)
    m.quad(wall.pt(h, top + .1, out), wall.pt(b, lo, out), wall.pt(b, lo, -into), wall.pt(h, top + .1, -into), TILE)
    for e in (a, b):
        m.beam(wall.pt(e, lo, out), wall.pt(h, top + .1, out), .12, RED, 3)
    if m.detail:
        m.beam(wall.pt(h, top, out), wall.pt(h, top + .9, out), .06, RED, 4, .02)


def rose(m, w, s, z, r):
    n = 18 if m.detail else 8
    for k, tint, out in ((1, CREAM, .1), (.78, SAND, .13), (.62, VOID, .16)):
        ring = [w.pt(s + r * k * cos(2 * pi * i / n), z + r * k * sin(2 * pi * i / n), out) for i in range(n)]
        for i in range(1, n - 1):
            m.tri(ring[0], ring[i], ring[i + 1], tint)
    if m.detail:
        for i in range(6):
            a = pi * i / 3 + pi / 6
            ring = [w.pt(s + r * .36 * cos(a) + r * .17 * cos(b), z + r * .36 * sin(a) + r * .17 * sin(b), .19)
                    for b in [2 * pi * j / 6 for j in range(6)]]
            for j in range(1, 5):
                m.tri(ring[0], ring[j], ring[j + 1], LAMP)


def rear(m, w, s0, s1, n, floors, seed=0, tint=CREAM):
    for k, z in enumerate(floors):
        for i in range(n):
            s = s0 + (s1 - s0) * (i + .5) / n
            opening(m, w, s, z, 1.15, 2.5, LAMP if (i * 3 + k * 4 + seed) % 8 == 0 else PANE, .25, tint)


def hall(f):
    """College Hall: rose window to the sea, arcaded verandah to the east."""
    m, u0, u1, e, v0, v1 = f.m, 46.9, 57.6, 61.0, -2.5, 21.3
    f.block(u0, v0, u1, v1, 0, 11.0, BASALT)
    gable(f, u0, u1, v0, v1, 11.0, 16.8)
    w = f.south(u0, u1, v0)
    mid = w.length / 2
    for i in (-1, 0, 1):
        opening(m, w, mid + i * 3.3, .2, 2.35, 4.1, WHITE, .32)
        pointed(m, w, mid + i * 3.3, 2.75, 2.1, 1.5, LAMP if i == 0 else PANE, .14)
    string(w, GROUND)
    balustrade(m, w, .3, w.length - .3)
    arcade(m, w, .55, w.length - .55, 6, SILL, 2.55, .66, 5)
    rose(m, w, mid, 10.9, 1.65)
    for side in (-1, 1):
        for i in range(3):
            s = mid + side * (2.7 + i * .75)
            w.panel(s, 9.7, .46, 1.75, CREAM, .06)
            w.panel(s, 9.9, .26, 1.35, VOID, .1)
    # East verandah, glazed on the upper floor under its own lean-to roof.
    f.block(u1, v0 + .5, e, v1, 0, 8.3, BASALT)
    w = f.east(e, v0 + .5, v1)
    arcade(m, w, .4, w.length - .4, 8, .15, 4.1, .74, 3)
    string(w, GROUND - .1)
    w.panel(w.length / 2, GROUND + .12, w.length, 3.25, STUCCO, .06)
    balustrade(m, w, .3, w.length - .3)
    w.panel(w.length / 2, 6.45, w.length - .8, 1.6, RED, .1)
    for i in range(14 if m.detail else 7):
        n = 14 if m.detail else 7
        w.panel(.4 + (w.length - .8) * (i + .5) / n, 6.6, (w.length - .8) / n - .3, 1.3,
                LAMP if i % 7 == 3 else PANE, .14)
    for x in ([w.length * i / 4 for i in range(1, 4)] if m.detail else []):
        w.panel(x, GROUND + .12, .7, 3.2, BASALT, .17)
    w = f.south(u1, e, v0 + .5)
    opening(m, w, 1.7, .15, 1.9, 4.0, VOID)
    w.panel(1.7, 6.5, 2.2, 1.5, PANE, .1)
    balustrade(m, w, .1, 3.3)
    f.face([(e + .8, v0 - .2, 8.1), (e + .8, v1 + .6, 8.1), (u1, v1 + .6, 9.5), (u1, v0 - .2, 9.5)], TILE)
    f.face([(u1, v0 - .2, 8.1), (e + .8, v0 - .2, 8.1), (u1, v0 - .2, 9.5)], RED)
    f.face([(e + .8, v1 + .6, 8.1), (u1, v1 + .6, 8.1), (u1, v1 + .6, 9.5)], RED)
    w = f.east(e + .8, v0 - .2, v1 + .6)
    w.panel(w.length / 2, 7.9, w.length, .22, RED, .01)
    for v in (3.6, 9.4, 15.2):
        dormer(f, u1, v, 1)
    rear(m, f.north(u0, u1, v1), 1, 9.7, 3, (.9, 5.9), 2)
    rear(m, f.west(u0, 13, v1), 1, 7.5, 2, (.9, 5.9), 5)


def centre(f):
    """The tallest gable, with the entrance porch in front of it."""
    m, u0, u1, v1 = f.m, 19.4, 29.0, 14.0
    f.block(u0, -.4, u1, v1, 0, 16.4, BASALT)
    gable(f, u0, u1, -.4, v1, 16.4, 21.4, timber=.34, reach=1.0)
    w = f.south(u0, u1, -.4)
    mid = w.length / 2
    for i in (-1, 0, 1):
        opening(m, w, mid + i * 2.75, 9.9, 1.55, 2.4, LAMP if i == 1 else PANE)
    string(w, 13.1)
    balustrade(m, w, .3, w.length - .3, 13.25, .7)
    for i in range(4):
        opening(m, w, mid + (i - 1.5) * 1.9, 14.0, 1.25, 2.2, LAMP if i == 1 else PANE, .25, CREAM)
    for i in range(5):
        w.panel(mid + (i - 2) * 1.2, 16.75, .62, 1.35, CREAM, .06)
        w.panel(mid + (i - 2) * 1.2, 16.9, .3, 1.05, VOID, .1)
    for side, u in ((1, u1), (-1, u0)):
        w = f.east(u, -.4, v1) if side > 0 else f.west(u, -.4, v1)
        string(w, 13.1)
        s = 2.6 if side > 0 else w.length - 2.6
        opening(m, w, s, 13.6, 1.2, 1.9, PANE, .25, CREAM)
        dormer(f, u, 6.8, side, 14.4, 2.4, 18.2, 3.0)
    # Porch: three arches to the road, one wide carriage arch on each side.
    a, b, p = 19.6, 28.8, -7.0
    f.block(a, p, b, -.4, 0, 8.1, BASALT)
    w = f.south(a, b, p)
    arcade(m, w, .5, 8.7, 3, .1, 4.0, .78, 1)
    w.panel(4.6, 4.75, 9.0, .6, CREAM, .08)
    w.panel(2.7, 5.5, 4.2, .8, WHITE, .1)
    balustrade(m, w, 4.95, 8.7, 5.45, .85)
    for s in (2, 4.6, 7.2):
        w.panel(s, 6.45, 1.35, 1.45, RED, .06)
        w.panel(s, 6.55, 1.1, 1.25, PANE, .1)
    for w in (f.east(b, p, -.4), f.west(a, p, -.4)):
        opening(m, w, 3.3, .1, 4.4, 4.2, VOID, .4)
        balustrade(m, w, 1.4, 5.2, 5.3, .85)
        for s in (1.8, 4.6):
            w.panel(s, 6.35, 1.35, 1.45, RED, .06)
            w.panel(s, 6.45, 1.1, 1.25, PANE, .1)
    q = [(a - .8, p - .8, 7.9), (b + .8, p - .8, 7.9), (b + .8, -.45, 7.9), (a - .8, -.45, 7.9)]
    r = [(a + 2.6, p + 3.0, 9.4), (b - 2.6, p + 3.0, 9.4), (b - 2.6, -.45, 9.4), (a + 2.6, -.45, 9.4)]
    for i, j in ((0, 1), (1, 2), (3, 0)):
        f.face([q[i], q[j], r[j], r[i]], TILE)
    f.face(r, TILE)
    for w in (f.south(a - .8, b + .8, p - .8), f.east(b + .8, p - .8, -.45), f.west(a - .8, p - .8, -.45)):
        w.panel(w.length / 2, 7.72, w.length, .22, RED, .01)
    m.light(*f.pt(24.2, -3.5, 3.6), 7, "ffc987")
    # The 1943 rear wing, stuccoed on its long sides.
    c, d, n = 19.0, 33.8, 33.3
    f.block(c, v1, d, n, 0, 12.0, STUCCO)
    gable(f, c, d, v1, n, 12.0, 16.6, STUCCO, front=False)
    f.face([(c, v1, 12), (d, v1, 12), (26.4, v1, 16.5)], STUCCO)
    rear(m, f.east(d, v1, n), 1, 18, 5, (.9, 5.2, 9.0), 1, WHITE)
    rear(m, f.west(c, v1, n), 1, 18, 5, (.9, 5.2, 9.0), 4, WHITE)
    rear(m, f.north(c, d, n), 1, 13.8, 4, (.9, 5.2, 9.0), 6, WHITE)


def tower(f, u):
    """Crenellated octagonal stair tower between the twin gables."""
    m, r, v = f.m, 2.55, -.5
    turn = pi / 8 + radians(1.75)
    x, y = f.at(u, v)
    base = circle(x, y, r, 8, turn)
    m.prism(base, 0, 13.8, BASALT, cap=False)
    m.prism(base, 13.8, 14.5, CREAM, cap=False)
    m.prism(circle(x, y, r + .18, 8, turn), 14.5, 15.3, SAND, cap=DECK)
    walls = m.walls(circle(x, y, r + .18, 8, turn))
    for w in walls:
        for s in (.32, w.length - .32):
            w.box(s, 15.3, .62, .3, .75, SAND, -.17)
    for w in m.walls(base):
        for z in (GROUND, STRING):
            string(w, z)
    half = r * cos(pi / 8)
    w = f.south(u - 1, u + 1, v - half)
    opening(m, w, 1, .2, 1.3, 3.9, VOID, .2)
    opening(m, w, 1, 6.0, 1.2, 2.7, VOID, .22, CREAM)
    opening(m, w, 1, 10.8, .95, 2.5, LAMP, .24, CREAM)
    w.box(1, 5.0, 2.1, .9, 1.0, WHITE, .45)


def west(f, end):
    m, depth = f.m, 12.5
    w = front(f, 0, end, depth, 3)
    range_roof(f, 0, end, depth, 6.5)
    end_wall = f.west(0, 1.5, depth)
    end_wall.panel(5.5, RAIL, 11.0, EAVE - .4 - RAIL, BASALT, .03)
    for i in range(4):
        end_wall.panel(1.6 + i * 2.6, RAIL + .25, 1.1, 1.15, LAMP if i == 2 else PANE, .08)
    # Ground and first floors, either side of the mullioned bay.
    arcade(m, w, 5.6, 28.4, 8, .15, 4.0, .72, 2)
    w.panel(3.0, 5.7, 2.9, 2.5, CREAM, .06)
    for s in (2.05, 3.0, 3.95):
        w.panel(s, 5.9, .72, 2.1, PANE, .1)
        w.panel(s, 1.2, .72, 2.2, PANE, .1)
    balustrade(m, w, 5.6, 28.4)
    arcade(m, w, 5.6, 28.4, 13, SILL, 2.5, .66, 4)
    arcade(m, w, 36.6, 49.8, 5, .15, 4.0, .74, 6)
    balustrade(m, w, 36.6, 49.8)
    arcade(m, w, 36.6, 49.8, 7, SILL, 2.5, .68, 7)
    arcade(m, w, 50.2, 58.3, 3, .15, 4.1, .78, 5)
    balustrade(m, w, 50.2, 58.3)
    arcade(m, w, 50.2, 58.3, 3, SILL, 2.75, .8, 8)
    a, b = 29.1, 35.9
    ring = [f.at(*p) for p in ((a, 0), (a + 1.2, -1.7), (b - 1.2, -1.7), (b, 0))]
    m.prism(ring, 0, 10.5, BASALT, cap=DECK)
    for w in m.walls(ring)[:3]:
        string(w, GROUND)
        string(w, STRING)
        string(w, 10.2, h=.34)
    w = m.walls(ring)[1]
    w.panel(2.2, 5.6, 2.9, 3.1, CREAM, .06)
    for s in (1.35, 2.2, 3.05):
        w.panel(s, 5.8, .68, 1.6, PANE, .1)
        w.panel(s, 7.55, .68, .95, PANE, .1)
    pointed(m, w, 2.2, 1.6, 1.3, 1.9, PANE, .08)
    gable(f, 50.1, 58.9, 1.2, 10.6, 13.0, 17.2, over=.5, timber=.55)
    # Rear stair block and roof tanks.
    f.block(56.6, 8.8, 62.0, 14.6, 0, 16.6, BASALT, DECK)
    f.block(57.0, 9.3, 59.2, 11.6, 16.6, 18.0, STUCCO, DECK)
    f.block(60.0, 12.0, 61.6, 13.8, 16.6, 17.7, "3c4043", "3c4043")
    rear(m, f.north(56.6, 62.0, 14.6), .3, 5.1, 2, (1, 5.6, 10.2, 13.2), 2)
    # Chapel and library wing at the west end.
    f.block(3.3, depth, 14.0, 25.6, 0, EAVE, BASALT)
    gable(f, 3.3, 14.0, 6.5, 25.6, EAVE, 15.75, front=False)
    rear(m, f.west(3.3, depth, 25.6), .8, 12.4, 4, (.9, 5.6, 9.0), 1)
    rear(m, f.west(0, 0, depth), .8, 11.8, 4, (.9, 5.6), 3)
    rear(m, f.north(3.3, 14.0, 25.6), .8, 9.9, 3, (.9, 5.6, 9.0), 4)
    # Later low addition in the court, then the 1922 rear wing.
    f.block(14.0, depth, 37.4, 21.2, 0, 8.8, STUCCO, DECK)
    f.block(37.4, depth, 51.2, 21.8, 0, EAVE, BASALT)
    gable(f, 37.4, 51.2, 6.5, 21.8, EAVE, 15.75, front=False)
    rear(m, f.north(14.0, 37.4, 21.2), .8, 22.6, 7, (.9, 5.2), 3, WHITE)
    rear(m, f.north(37.4, 51.2, 21.8), .8, 13, 4, (.9, 5.4, 9.0), 6)
    rear(m, f.east(51.2, depth, 21.8), .8, 8.5, 2, (.9, 5.4, 9.0), 2)
    for u, v in ((19, 16), (28, 18), (33, 15.5)):
        f.block(u, v, u + 1.8, v + 1.2, 8.8, 9.9, metal("b5b8b6"), metal("b5b8b6"))


def east(f):
    m, depth = f.m, 11.8
    w = front(f, 0, 19.4, depth, 6)
    range_roof(f, 0, 19.4, depth)
    arcade(m, w, 1.2, 9.2, 3, .15, 4.1, .78, 7)
    balustrade(m, w, 1.2, 9.2)
    arcade(m, w, 1.2, 9.2, 3, SILL, 2.75, .8, 3)
    arcade(m, w, 9.6, 19.1, 3, .15, 4.0, .76, 2)
    balustrade(m, w, 9.6, 19.1)
    arcade(m, w, 9.6, 19.1, 6, SILL, 2.5, .68, 5)
    gable(f, .5, 9.1, 1.2, 17.6, 13.0, 17.2, over=.5, timber=.55)
    f.block(.5, depth, 9.1, 17.6, 0, 13.0, BASALT)
    rear(m, f.north(.5, 9.1, 17.6), .6, 8, 3, (.9, 5.4, 9.6), 1)
    rear(m, f.north(9.1, 19.0, depth), .5, 9.4, 3, (.9, 5.4, 9.0), 3)
    w = front(f, 29.0, 46.9, depth, 2)
    range_roof(f, 29.0, 51.4, depth)          # runs into the hall's west slope
    arcade(m, w, .4, 17.6, 5, .15, 4.0, .76, 4)
    balustrade(m, w, .4, 17.6)
    arcade(m, w, .4, 17.6, 10, SILL, 2.5, .68, 1)
    rear(m, f.north(33.8, 46.9, depth), .5, 12.6, 4, (.9, 5.4, 9.0), 7)


def bend(a, b, end):
    """Close the wedge that opens behind the bend between the two ranges."""
    m, low = a.m, EAVE - .4
    front, ridge, back = a.pt(end, -.8, low), a.pt(end, 6.25, RIDGE), a.pt(end, 13, low + .15)
    top, foot = b.pt(0, 5.9, RIDGE), b.pt(0, 12.3, low + .15)
    m.tri(front, top, ridge, TILE)
    m.quad(ridge, top, foot, back, TILE)
    p, q = b.at(0, 11.8), a.at(end, 12.5)
    m.wall(p, q).panel(m.wall(p, q).length / 2, 0, m.wall(p, q).length, low + .3, BASALT, 0)


def build(m):
    a = Frame(m, -63.2, -9.8, 1.75)
    end = 63.0
    b = Frame(m, *a.at(end, 0), -5.8)
    west(a, end)
    east(b)
    bend(a, b, end)
    tower(a, 60.9)
    centre(b)
    hall(b)
