"""The Ritz-Carlton rotunda, built 1905-07 as the Girard Trust Company bank.

The origin is under the oculus. +Y runs north along Broad Street, so Chestnut
Street is on the negative Y side and the main portico faces +X. Plan and roof
levels follow the 2015 federal lidar. The tower to the north is not included.
"""
from math import cos, pi, sin, sqrt, tau

from art import ashlar, brass, circle, glass, metal, pavers, warm

PLACE = dict(
    name="Ritz-Carlton Philadelphia Rotunda",
    at=[-75.16431321, 39.95118558],
    angle=-9.1,
    group="attraction",
    view=[2, -2, 13, 18.75, 60, -48],
    detail=70,
    replace=[[[-22.4, -20.7], [-11.3, -20.7], [-11.3, -21.6], [11.3, -21.6], [11.3, -20.7],
              [19.7, -20.7], [19.7, -11.5], [21.9, -11.5], [21.9, 11.5], [19.7, 11.5],
              [19.7, 19.2], [-14.3, 19.2], [-14.3, 11.5], [-16.2, 11.5], [-16.2, 6.5], [-22.4, 6.5]]],
    lot=dict(ground=[[-23.6, -23], [23.4, -23], [23.4, 19.5], [-14.4, 19.5], [-14.4, 12],
                     [-16.4, 12], [-16.4, 7], [-23.6, 7]], surface="plaza"),
)

MARBLE = "ddd8cd"
JOINT = "c9c4b9"
TRIM = "e6e1d6"
SHADOW = "a9a59c"
SHELL = "dcd9d1"
SHELL2 = "d2cfc7"
DECK = "96948f"
WING = ashlar("cfcabf")          # rendered walls of the later plant rooms
PLANT = metal("a7aaab")
FRAME = metal("2f302e")
PANE = glass("2e3b42")
ROOM = warm("3d4648")
BRONZE = brass("a8813f")
LANTERN = warm("f3d9a6")

SOUTH, EAST, WEST, NORTH = 20.7, 19.7, 22.4, 19.4
FLOOR, CAPITAL, CORNICE, ROOF = .9, 13.2, 17.0, 17.45
BAY = 4.28


def outline(o):
    """The entablature line around both porticos, pushed out by o metres."""
    w, s, e, p = -WEST - o, -SOUTH - o, EAST + o, 11.3 + o
    q = 11.5 + o
    return [(w, s), (-p, s), (-p, s - .9), (p, s - .9), (p, s), (e, s), (e, -q), (e + 2.2, -q),
            (e + 2.2, q), (e, q), (e, NORTH), (-14.3, NORTH), (-14.3, 11.5), (-16.2, 11.5),
            (-16.2, 6.5), (w, 6.5)]


def attic(half, arm, r):
    """A square with cut corners and four shallow projecting arms."""
    k = sqrt(2) * r - arm
    corner = [(half, arm), (k, arm), (arm, k), (arm, half)]
    out = []
    for i in range(4):
        for x, y in corner:
            for _ in range(i):
                x, y = -y, x
            out.append((x, y))
    return out


class Front:
    """One street front. u runs right as seen from the street, o runs outward."""
    def __init__(self, m, east):
        self.m, self.east = m, east

    def p(self, u, o, z):
        return (o, u, z) if self.east else (u, -o, z)

    def quad(self, pts, tint):
        self.m.quad(*[self.p(*q) for q in pts], tint)

    def box(self, u, o0, o1, w, z0, z1, tint, **k):
        o, d = (o0 + o1) / 2, o1 - o0
        x, y, _ = self.p(u, o, 0)
        self.m.box(x, y, z0, *((d, w) if self.east else (w, d)), z1 - z0, tint, **k)

    def panel(self, u, o, w, z0, z1, tint):
        self.quad([(u - w / 2, o, z0), (u + w / 2, o, z0), (u + w / 2, o, z1), (u - w / 2, o, z1)], tint)

    def disc(self, u, o, z, r, tint, n):
        for i in range(n):
            a, b = tau * i / n, tau * (i + 1) / n
            self.m.tri(self.p(u, o, z), self.p(u + r * cos(a), o, z + r * sin(a)),
                       self.p(u + r * cos(b), o, z + r * sin(b)), tint)

    def window(self, u, o, w, z0, z1, lit=False, hood=False, rows=2):
        self.box(u, o - .1, o + .12, w + .75, z0 - .35, z1 + .38, TRIM, bottom=False)
        self.panel(u, o + .14, w, z0, z1, ROOM if lit else PANE)
        if self.m.detail:
            self.panel(u, o + .17, .09, z0, z1, FRAME)
            for i in range(rows + 1):
                z = z0 + (z1 - z0 - .1) * i / rows
                self.panel(u, o + .175, w, z, z + .1, FRAME)
            for s in (-1, 1):
                self.panel(u + s * (w / 2 - .05), o + .175, .1, z0, z1, FRAME)
            self.box(u, o - .1, o + .26, w + .95, z0 - .45, z0 - .27, TRIM)
        if hood:
            self.box(u, o - .1, o + .7, w + 1.7, z1 + 1.15, z1 + 1.42, TRIM)
            self.box(u, o - .1, o + .4, w + 1.2, z1 + .85, z1 + 1.15, TRIM)
            if self.m.detail:
                for s in (-1, 1):
                    self.box(u + s * (w / 2 + .5), o - .1, o + .42, .26, z1 - .15, z1 + .9, TRIM)

    def pilaster(self, u, o, w=1.5, d=.18):
        self.box(u, o - .1, o + d, w, 1.3, 12.55, MARBLE, top=False, bottom=False)
        self.box(u, o - .1, o + d + .12, w + .22, 12.55, 12.8, TRIM)
        self.box(u, o - .1, o + d + .22, w + .42, 12.92, CAPITAL, TRIM)

    def column(self, u, o):
        """A fluted Ionic column on an Attic base, volutes toward the street."""
        m = self.m
        x, y, _ = self.p(u, o, 0)
        z = FLOOR
        self.box(u, o - .92, o + .92, 1.84, z, z + .3, TRIM, bottom=False)
        if not m.detail:
            m.column(x, y, z + .3, .76, 11.35, MARBLE, 10, upper=.66, cap=False)
            self.box(u, o - .72, o + .72, 1.75, 12.45, CAPITAL, TRIM)
            return
        m.lathe(x, y, [(.9, z + .3), (.92, z + .42), (.82, z + .52), (.86, z + .64), (.76, z + .72)], TRIM, 18)
        def ring(r):
            return [(x + r * k * cos(tau * i / 40), y + r * k * sin(tau * i / 40))
                    for i in range(40) for k in [1 if i % 2 else .915]]
        low, mid, high = ring(.755), ring(.74), ring(.655)
        m.sides(low, z + .72, mid, 5.2, TRIM)
        m.sides(mid, 5.2, high, 12.25, TRIM)
        m.column(x, y, 12.25, .67, .3, TRIM, 18, upper=.8, cap=False)
        self.box(u, o - .78, o + .78, 1.72, 12.98, CAPITAL, TRIM)
        self.box(u, o - .66, o + .66, 1.3, 12.62, 12.98, TRIM)
        for s in (-1, 1):
            c = u + s * .7
            m.beam(self.p(c, o - .8, 12.62), self.p(c, o + .8, 12.62), .36, TRIM, 12)
            self.disc(c, o + .8, 12.62, .36, TRIM, 12)
            self.disc(c, o + .815, 12.62, .23, SHADOW, 10)
            self.disc(c, o + .83, 12.62, .14, TRIM, 8)

    def pediment(self, half, top, face, back):
        """Gable roof, raking cornice and a plain tympanum above a portico."""
        m, front, z = self.m, face + .87, CORNICE
        k = (top - z) / half
        self.m.tri(self.p(-half, face, z), self.p(half, face, z), self.p(0, face, top - .15), MARBLE)
        for s in (-1, 1):
            def face_quad(a, b, c, d, tint):
                q = [a, b, c, d]
                self.quad(q if s > 0 else q[::-1], tint)
            def line(u, drop):
                return top - k * abs(u) - drop
            e = s * half
            face_quad((0, front, top), (0, back, top), (e, back, z), (e, front, z), SHELL2)
            face_quad((0, front, line(0, .42)), (0, front, top), (e, front, z), (e, front, line(e, .42)), TRIM)
            face_quad((0, face + .32, line(0, .62)), (0, front, line(0, .42)), (e, front, line(e, .42)),
                      (e, face + .32, line(e, .62)), TRIM)
            face_quad((0, face + .32, line(0, 1.0)), (0, face + .32, line(0, .62)),
                      (e, face + .32, line(e, .62)), (e, face + .32, line(e, 1.0)), TRIM)
            face_quad((0, face, line(0, 1.0)), (0, face + .32, line(0, 1.0)),
                      (e, face + .32, line(e, 1.0)), (e, face, line(e, 1.0)), SHADOW)
            if m.detail:
                n = 19
                for i in range(n):
                    a = s * (.3 + (half - 3.6) * i / n)
                    b = a + s * .26
                    face_quad((a, face + .335, line(a, .95)), (a, face + .335, line(a, .68)),
                              (b, face + .335, line(b, .68)), (b, face + .335, line(b, .95)), SHADOW)
        # A blank roundel stands in for the carved portrait and its lettering.
        n = 24 if m.detail else 12
        self.disc(0, face + .05, z + 1.5, 1.05, TRIM, n)
        self.disc(0, face + .08, z + 1.5, .78, "d3cec3", n)

    def courses(self, a, b, o, gaps=()):
        """Faint joints between large marble blocks, broken around openings."""
        for i in range(8):
            z = 2.45 + 1.36 * i
            at = a
            for u, half, z0, z1 in sorted(gaps) + [(b, 0, 0, 99)]:
                if z0 < z < z1:
                    self.panel((at + u - half) / 2, o + .012, u - half - at, z, z + .045, JOINT)
                    at = u + half

    def dentils(self, a, b, o):
        n = round((b - a) / .56)
        for i in range(n):
            self.panel(a + (b - a) * (i + .5) / n, o + .265, .25, 15.76, 16.06, SHADOW)

    def parapet(self, a, b, spans, o):
        """Balustrade with panelled pedestals. Spans hold the open bays."""
        d0, d1, m = o - .2, o + .2, self.m
        self.box((a + b) / 2, d0 - .06, d1 + .06, b - a, CORNICE, 17.95, TRIM, bottom=False)
        self.box((a + b) / 2, d0 - .08, d1 + .08, b - a, 19.38, 19.65, TRIM)
        at = a
        for u, v in spans + [(b, b)]:
            if u - at > .01:
                self.box((at + u) / 2, d0, d1, u - at, 17.95, 19.38, TRIM, top=False, bottom=False)
            at = v
        for u, v in spans:
            if m.detail:
                n = round((v - u) / .42)
                for i in range(n):
                    x, y, _ = self.p(u + (v - u) * (i + .5) / n, o, 0)
                    m.lathe(x, y, [(.09, 17.95), (.17, 18.35), (.08, 18.95), (.13, 19.38)], TRIM, 6)
            else:
                self.box((u + v) / 2, o - .07, o + .07, v - u, 17.95, 19.38, "c3beb4", top=False, bottom=False)


def walls(m):
    # Lower walls step back behind the columns. The entablature runs straight.
    m.prism([(-WEST, -SOUTH), (-10, -SOUTH), (-10, -19.9), (10, -19.9), (10, -SOUTH), (EAST, -SOUTH),
             (EAST, -9.6), (17.3, -9.6), (17.3, 9.6), (EAST, 9.6), (EAST, NORTH), (-14.3, NORTH),
             (-14.3, 11.5), (-16.2, 11.5), (-16.2, 6.5), (-WEST, 6.5)], 0, CAPITAL, MARBLE, cap=False)
    ring = outline(0)
    m.prism(ring, CAPITAL, 16.1, MARBLE, cap=False)
    m.quad((17.3, -11.5, CAPITAL), (17.3, 11.5, CAPITAL), (21.9, 11.5, CAPITAL), (21.9, -11.5, CAPITAL), "bdb8ad")
    m.quad((-11.3, -21.6, CAPITAL), (-11.3, -19.9, CAPITAL), (11.3, -19.9, CAPITAL), (11.3, -21.6, CAPITAL), "bdb8ad")
    m.prism(outline(.12), 14.25, 14.5, TRIM)
    m.prism(outline(.25), 15.7, 16.12, TRIM, cap=False)
    m.prism(outline(.25), 16.12, 16.45, TRIM, cap=False, roof=outline(.82))
    m.prism(outline(.88), 16.45, CORNICE, TRIM, cap=SHELL2)
    m.cap([(-WEST + .3, -SOUTH + .5), (EAST - .4, -SOUTH + .5), (EAST - .4, NORTH), (-14.3, NORTH),
           (-14.3, 11.5), (-16.2, 11.5), (-16.2, 6.5), (-WEST + .3, 6.5)], ROOF, DECK)
    if m.detail:
        m.prism(outline(.06), 13.72, 13.8, TRIM, cap=False)


def openings(u):
    """The two stacked windows of a wing, for the joints to stop at."""
    return [(u, 1.45, 1.5, 6.98), (u, 2.0, 6.98, 8.1), (u, 1.25, 8.8, 12.15)]


def south(m):
    f = Front(m, False)
    for a, b in ((-WEST, -10), (10, EAST)):
        f.box((a + b) / 2, SOUTH - .1, SOUTH + .4, b - a + .3, 0, .95, MARBLE, bottom=False)
        f.box((a + b) / 2, SOUTH - .1, SOUTH + .25, b - a + .2, .95, 1.3, TRIM, bottom=False)
    f.box(0, 19.8, 22.1, 23.2, 0, FLOOR, MARBLE, bottom=False)
    for u in (-10.7, 10.7):
        f.box(u, SOUTH - .8, 21.5, 1.45, FLOOR, 12.55, MARBLE, top=False, bottom=False)
        f.box(u, SOUTH - .8, 21.75, 1.8, FLOOR, 1.35, TRIM, bottom=False)
        f.box(u, SOUTH - .8, 21.68, 1.75, 12.55, CAPITAL, TRIM)
    for i in range(4):
        f.column((i - 1.5) * BAY, 20.85)
    for i in range(5):
        u = (i - 2) * BAY
        f.window(u, 19.9, 1.75, 1.35, 6.3, i in (1, 2, 4), rows=3)
        f.window(u, 19.9, 1.55, 8.7, 11.2, i == 3)
    for u, a, b in ((-15.7, 0, 1), (15.2, 1, 0)):
        f.window(u, SOUTH, 2.05, 2.0, 6.6, a, True, 3)
        f.window(u, SOUTH, 1.65, 9.3, 11.75, b)
    f.pilaster(18.85, SOUTH)
    f.pilaster(-20.9, SOUTH)
    if m.detail:
        f.pilaster(12.0, SOUTH, .8, .12)
        f.courses(12.4, 18.1, SOUTH, openings(15.2))
        f.courses(-20.15, -12.4, SOUTH, openings(-15.7))
        f.courses(-10, 10, 19.9, [((i - 2) * BAY, h, a, b) for i in range(5)
                                  for h, a, b in ((1.27, .9, 6.7), (1.17, 8.2, 11.6))])
        f.pilaster(-12.0, SOUTH, .8, .12)
        f.dentils(-WEST, -11.7, SOUTH)
        f.dentils(-11.3, 11.3, 21.6)
        f.dentils(11.7, EAST, SOUTH)
    f.pediment(11.95, 20.8, 21.6, 15.9)
    f.parapet(-WEST, EAST - .2, [(-20.9, -17.2), (-16.4, -13), (13, 17.9)], 20.2)


def east(m):
    f = Front(m, True)
    for a, b in ((-SOUTH, -9.6), (9.6, NORTH)):
        f.box((a + b) / 2, EAST - .1, EAST + .4, b - a, 0, .95, MARBLE, bottom=False)
        f.box((a + b) / 2, EAST - .1, EAST + .25, b - a, .95, 1.3, TRIM, bottom=False)
    # The porch floor opens for the steps in the middle bay.
    for s in (-1, 1):
        f.box(s * 6.45, 17.3, 22.4, 10.5, 0, FLOOR, MARBLE, bottom=False)
    f.box(0, 17.3, 20.8, 2.4, 0, FLOOR, MARBLE, bottom=False)
    for i in range(4):
        f.box(0, 20.7, 22.3 - .38 * i, 2.4, .18 * i, .18 * (i + 1), TRIM, bottom=False)
    for i in range(6):
        f.column((i - 2.5) * BAY, 21.05)
    # Entrance, with a tall glazed bay and one window above.
    f.box(0, 17.2, 17.5, 4.2, FLOOR, 7.3, TRIM, bottom=False)
    f.panel(0, 17.53, 2.7, FLOOR, 6.5, ROOM)
    f.box(0, 17.2, 18.35, 5.2, 7.75, 8.1, TRIM)
    f.box(0, 17.2, 17.9, 4.6, 7.3, 7.75, TRIM)
    f.window(0, 17.3, 1.5, 9.0, 11.2, rows=2)
    f.box(0, 17.2, 17.62, 2.9, 11.6, 11.85, TRIM)
    for u in (-BAY, BAY):
        f.window(u, 17.3, 1.5, 9.0, 11.2, u > 0)
    if m.detail:
        for u in (-1.3, -.45, .45, 1.3):
            f.panel(u, 17.56, .1, FLOOR, 2.95, BRONZE)
        f.panel(0, 17.565, 2.7, 2.95, 3.15, BRONZE)
        f.panel(0, 17.56, 2.7, 4.75, 4.85, FRAME)
        for u in (-.68, .68, 0):
            f.panel(u, 17.56, .08, 3.15, 6.5, FRAME)
        for s in (-1, 1):
            f.box(s * 2.1, 17.2, 17.85, .3, 6.2, 7.35, TRIM)
            f.box(s * 9.0, 17.2, 18.0, 1.2, FLOOR, CAPITAL, MARBLE, top=False, bottom=False)
            m.beam(f.p(s * 1.05, 22.2, 1.0), f.p(s * 1.05, 20.9, 1.75), .035, BRONZE)
            m.beam(f.p(s * 1.05, 22.2, 0), f.p(s * 1.05, 22.2, 1.0), .035, BRONZE)
    for s in (-1, 1):
        f.box(s * 2.75, 17.35, 17.8, .32, 3.9, 4.6, LANTERN)
        m.light(18.7, s * 3.4, 4.4, 6.5, "ffc987")
        f.window(s * 15.2, EAST, 2.05, 2.0, 6.6, s > 0, True, 3)
        f.window(s * 15.2, EAST, 1.65, 9.3, 11.75, s < 0)
        # Flags on angled poles above the hoods.
        a, b = f.p(s * 15.2, EAST + .1, 8.3), f.p(s * 15.2, EAST + 2.3, 10.7)
        m.beam(a, b, .05, metal("c9c6bd"), 5 if m.detail else 3)
        flag(m, f, s * 15.2, s < 0)
    f.pilaster(-19.75, EAST)
    f.pilaster(18.55, EAST)
    if m.detail:
        f.pilaster(-12.1, EAST, .8, .12)
        f.courses(12.5, 17.8, EAST, openings(15.2))
        f.courses(-19, -12.5, EAST, openings(-15.2))
        f.courses(-8.4, 8.4, 17.3, [(0, 2.6, .9, 8.1), (0, 1.5, 8.5, 11.9),
                                    (-BAY, 1.15, 8.5, 11.6), (BAY, 1.15, 8.5, 11.6)])
        f.pilaster(12.1, EAST, .8, .12)
        f.dentils(-SOUTH, -11.9, EAST)
        f.dentils(-11.5, 11.5, 21.9)
        f.dentils(11.9, NORTH, EAST)
    f.pediment(12.38, 21.0, 21.9, 15.9)
    f.parapet(-SOUTH + .2, NORTH, [(-18.9, -13.3), (13.3, 18.2)], 19.3)


def flag(m, f, u, stripes):
    """A limp flag below its pole, seen from both sides."""
    def at(s, t):                    # s along the pole, t down the cloth
        return (u + .12 * sin(5 * t + 3 * s), EAST + .1 + 2.2 * s, 8.3 + 2.4 * s - t)
    def cloth(s0, s1, t0, t1, tint):
        q = [at(s0, t0), at(s1, t0), at(s1, t1), at(s0, t1)]
        f.quad(q, tint)
        f.quad(q[::-1], tint)
    if not stripes:
        for i in range(3):
            cloth(.45, .97, i * .6, (i + 1) * .6, "263a66")
        return
    n = 7 if m.detail else 3
    for i in range(n):
        a, b = .45 + .52 * i / n, .45 + .52 * (i + 1) / n
        tint = "f0ebe2" if i % 2 else "ab3038"
        cloth(a, b, .75, 1.8, tint)
        cloth(a, b, 0, .75, "2c3c66" if i >= n // 2 else tint)


def dome(m):
    m.prism(attic(16.0, 9.17, 17.8), ROOF, 19.1, MARBLE, cap=SHELL2)
    m.prism(attic(15.95, 8.0, 15.6), 19.1, 22.5, MARBLE, cap=False)
    m.prism(attic(15.95, 8.0, 15.6), 22.5, 22.8, TRIM, cap=False, roof=attic(16.5, 8.5, 16.1))
    m.prism(attic(16.55, 8.55, 16.15), 22.8, 23.1, TRIM, cap=SHELL2)
    m.prism(attic(16.2, 8.2, 15.8), 23.1, 24.15, MARBLE, cap=SHELL2)
    n = 56 if m.detail else 28
    m.lathe(0, 0, [(14.95, 24.1), (14.95, 25.95), (14.85, 26.17), (13.75, 26.22), (13.55, 26.5)], SHELL2, n)
    # Lidar sphere: 15.08 m radius, centred 19.69 m above the street.
    radii = [13.35, 12.7, 11.8, 10.7, 9.4, 7.9, 6.6, 5.45] if m.detail else [13.35, 12, 10, 7.8, 5.45]
    m.lathe(0, 0, [(13.55, 26.5)] + [(r, 19.69 + sqrt(15.08 ** 2 - r * r)) for r in radii], SHELL, n)
    m.lathe(0, 0, [(5.45, 33.75), (5.4, 33.95), (5.1, 33.98)], FRAME, n)
    glazing = [(5.1, 33.98), (3.4, 34.62), (1.7, 35.2), (.4, 35.45)]
    m.lathe(0, 0, glazing, glass("596a6c"), n // 2)
    m.column(0, 0, 35.3, .42, .22, FRAME, 10)
    if m.detail:
        for i in range(28):
            a = tau * i / 28
            pts = [(r * cos(a), r * sin(a), z + .05) for r, z in glazing[:3 if i % 2 else 4]]
            m.rail(pts, .045, FRAME, 3)
        for r, z in glazing[1:3]:
            m.edge(circle(0, 0, r, 28), z + .05, .045, FRAME, 3)
        for i in range(16):
            a = tau * (i + .5) / 16
            w = m.wall((14.97 * cos(a - .05), 14.97 * sin(a - .05)), (14.97 * cos(a + .05), 14.97 * sin(a + .05)))
            w.panel(w.length / 2, 24.75, w.length, .5, PANE, .04)


def roofs(m):
    """Later plant rooms on the west wing and against the tower."""
    m.box(-19.0, -1.75, ROOF, 7.0, 16.5, 25.15 - ROOF, WING, top=DECK, bottom=False)
    m.prism([(-14.3, 11.5), (-9, 11.5), (-5, 14), (8.0, 14), (8.0, NORTH), (-14.3, NORTH)],
            ROOF, 23.4, WING, cap=DECK)
    for x, y, z, w, d, h in ((-18.4, -3, 25.15, 5.2, 3.0, 2.35), (-19, 2, 25.15, 3.0, 6.0, 2.35),
                             (-19.6, -12.3, ROOF, 5.0, 3.6, 2.9), (-15.4, -15.4, ROOF, 5.4, 2.6, 3.65),
                             (-11.7, 18.1, 23.4, 5.0, 2.4, 10.1), (4.9, 18.1, 23.4, 6.0, 2.4, 4.45)):
        m.box(x, y, z, w, d, h, PLANT if h < 4 else WING, top="8b8e8e", bottom=False)
    if m.detail:
        for x, y, z in ((-19.7, -3, 27.5), (-17.1, -3, 27.5), (-19, .7, 27.5), (-19, 3.3, 27.5),
                        (-16.7, -15.4, 21.1), (-14.1, -15.4, 21.1)):
            m.column(x, y, z, .85, .12, "4a4d4e", 12)


def build(m):
    walls(m)
    south(m)
    east(m)
    dome(m)
    roofs(m)
