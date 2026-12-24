"""Interlocking glass prisms: two sloping shafts, two faceted wings and a low avenue block."""
from math import hypot, sqrt
from art import curtain, edges, glass, metal, scale, window

PLACE = dict(name="Prism Tower", at=[-73.9845717, 40.7432579], angle=-29,
             group="tower", detail=60, view=[-1, 0, 70, 17.7, 57, 238],
             anchor=[4, -1, 146], replace=[[0, 0, 12, 12]])

LOBBY, STOREY = 6.0, 3.18
FRAME = metal("a9c4d1")
EDGE = metal("d3e2e8")
DECK = "8d979b"
BLUE, PALE, TEAL, DEEP = (curtain(c) for c in ("4a7ea6", "6b9dbd", "467c8b", "38658a"))
SHOP = glass("2f4552")
CROWN = glass("6795ac")
PARTY = glass("38586c")  # Faces buried in a neighboring prism or a narrow gap.


def cut(poly, value, limit, keep):
    """Clip a convex polygon at a linear coordinate. keep is +1 or -1."""
    out = []
    for p, q in zip(poly, poly[1:]+poly[:1]):
        a, b = keep*(value(p)-limit), keep*(value(q)-limit)
        if a >= 0:
            out.append(p)
        if (a > 0 > b) or (a < 0 < b):
            t = a/(a-b)
            out.append(tuple(x+(y-x)*t for x, y in zip(p, q)))
    return out


class Facet:
    """A flat, possibly leaning pane with level floors and upright bays."""
    def __init__(self, m, pts):
        (ax, ay, az), (bx, by, bz), (cx, cy, cz) = pts[:3]
        u, v = (bx-ax, by-ay, bz-az), (cx-ax, cy-ay, cz-az)
        n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
        size = sqrt(sum(i*i for i in n))
        self.n = tuple(i/size for i in n)
        flat = hypot(*self.n[:2])
        self.h = (-self.n[1]/flat, self.n[0]/flat)
        self.m, self.pts = m, pts

    def along(self, p):
        return p[0]*self.h[0]+p[1]*self.h[1]

    def paint(self, poly, tint, out=0):
        if len(poly) < 3:
            return
        p = [tuple(a+out*b for a, b in zip(q, self.n)) for q in poly]
        for i in range(1, len(p)-1):
            self.m.tri(p[0], p[i], p[i+1], tint)

    def band(self, poly, value, low, high, tint, out):
        self.paint(cut(cut(poly, value, low, 1), value, high, -1), tint, out)

    def dress(self, tint, deck, bay=2.9):
        level = lambda p: p[2]
        for low, high, paint in ((-3, LOBBY, SHOP), (LOBBY, deck, tint), (deck, 999, CROWN)):
            self.band(self.pts, level, low, high, paint, 0)
        if tint is PARTY:
            return
        self.band(self.pts, level, LOBBY-.45, LOBBY+.45, FRAME, .1)
        if not self.m.detail:
            return
        top = max(p[2] for p in self.pts)
        z = LOBBY+STOREY
        while z < top-.5:
            self.band(self.pts, level, z-.21, z+.21, FRAME, .06)
            z += STOREY
        us = [self.along(p) for p in self.pts]
        n = max(1, round((max(us)-min(us))/bay))
        for i in range(1, n):
            u = min(us)+(max(us)-min(us))*i/n
            self.band(self.pts, self.along, u-.055, u+.055, FRAME, .09)


def shell(m, faces, deck):
    """Dress quads as two triangles when a twist makes a real fold."""
    for *pts, tint in faces:
        if len(pts) == 4:
            f = Facet(m, pts[:3])
            off = sum(n*(a-b) for n, a, b in zip(f.n, pts[3], pts[0]))
            if abs(off) > .06:
                Facet(m, [pts[0], pts[1], pts[2]]).dress(tint, deck)
                Facet(m, [pts[0], pts[2], pts[3]]).dress(tint, deck)
                continue
        Facet(m, pts).dress(tint, deck)


def loft(base, top, tints):
    """Matched counterclockwise rings of 3D points."""
    return [(a, b, d, c, t) for (a, b), (c, d), t in zip(edges(base), edges(top), tints)]


def roof(m, top, deck, rim=.94):
    """Coping follows the sloping edge. The service deck sits below the glass."""
    plan = [p[:2] for p in top]
    x, y = (sum(c)/len(c) for c in zip(*plan))
    inner = scale(plan, rim, x, y)
    for (a, b), (c, d) in zip(edges(top), edges(inner)):
        za, zb = a[2], b[2]
        m.quad(a, b, (*d, zb), (*c, za), EDGE)
        m.quad((*d, deck), (*c, deck), (*c, za), (*d, zb), glass("7894a0"))
    m.cap(inner, deck, DECK)


def ribs(m, paths):
    for path in paths:
        m.rail(path, .15, EDGE, 4)


def at(ring, z):
    return [(x, y, z) for x, y in ring]


def fan(m, x, y, z, r):
    m.column(x, y, z, r, .5, "aab2b3", 12)
    m.column(x, y, z+.52, r*.8, .06, "47535a", 12)
    for a in (0, 1.5708):
        m.box(x, y, z+.59, r*1.55, .2, .08, "c3c8c8", a, bottom=False)


def build(m):
    # Tall shaft. The avenue corner opens into a triangular chamfer near the ground.
    south, east, north = (14, -13.3, -3), (17, 11.5, -3), (14.3, 17.4, -3)
    back, west, notch = (-5, 6, -3), (-9.6, -7.6, -3), (-4.3, -12, -3)
    knee = (15.3, 12.6, 46)
    crown = [(12, -12.4, 134.2), (13.6, 9.6, 143.9), (-5, 4, 133.4), (-9, -6.6, 131.4), (-5, -11, 131.6)]
    lower = tuple(a+(b-a)*49/137.2 for a, b in zip(south, crown[0]))
    inner = tuple(a+(b-a)*49/136.4 for a, b in zip(back, crown[2]))
    shell(m, [(south, east, knee, lower, BLUE), (lower, knee, crown[1], crown[0], PALE),
              (east, north, knee, PALE), (north, back, inner, knee, TEAL),
              (knee, inner, crown[2], crown[1], TEAL), (back, west, crown[3], crown[2], DEEP),
              (west, notch, crown[4], crown[3], DEEP), (notch, south, crown[0], crown[4], BLUE)], 128.8)
    roof(m, crown, 128.8)
    ribs(m, [[south, crown[0]], [east, knee, crown[1]], [north, knee], [west, crown[3]], [notch, crown[4]]])

    # Thinner prism along 28th Street, highest at its acute eastern edge.
    base = at([(-12.9, -2.4), (-3, -2.4), (6.2, 9.4), (9, 18.2), (-12.9, 18.2)], -3)
    top = [(-12.9, -2.4, 118.6), (-3, -2.4, 121.2), (2.6, 7.4, 124.8), (9, 18.2, 129), (-12.9, 18.2, 120.6)]
    shell(m, loft(base, top, (DEEP, PARTY, PALE, BLUE, DEEP)), 116.6)
    roof(m, top, 116.6)
    ribs(m, [[base[i], top[i]] for i in (0, 3, 4)])

    # The two lower wings twist from the survey outline into independent crystals.
    plan = [(-24, -2.3), (-12.9, -2.3), (-12.9, 8), (-14.4, 14.4), (-22, 13), (-24.4, 5.5)]
    high = [(-24.4, -2.3), (-12.9, -2.3), (-12.9, 7), (-17.2, 14), (-21.4, 14.7), (-25.4, 5.3)]
    top = at(high, 80)
    shell(m, loft(at(plan, -3), top, (DEEP, PARTY, TEAL, PALE, BLUE, TEAL)), 77.4)
    roof(m, top, 77.4)
    ribs(m, [[(*plan[i], -3), top[i]] for i in (0, 3, 4, 5)])

    plan = [(-6.2, -14.4), (-4, -22.6), (4.2, -25.3), (9, -23.8), (14, -20.4), (11.5, -15.4), (5.8, -13.8)]
    high = [(-6.4, -14), (-5.2, -21.8), (2.4, -25.2), (10, -24), (17, -20.8), (14.9, -18), (5.8, -14.2)]
    top = [(x, y, 102+.44*(x+6.4)) for x, y in high]
    shell(m, loft(at(plan, -3), top, (TEAL, DEEP, BLUE, PALE, PALE, PARTY, PARTY)), 98.8)
    roof(m, top, 98.8)
    ribs(m, [[(*plan[i], -3), top[i]] for i in (0, 1, 2, 3, 4, 5)])

    # Avenue block, stepping down beside the chamfered corner.
    for ring, height, first in (([(8, -14.4), (17.1, -14.4), (17.1, 1.6), (8, 1.6)], 46.2, 0),
                                ([(8, 1.6), (17.1, 1.6), (17.1, 9), (8, 9)], 22.6, 1)):
        top = at(ring, height)
        shell(m, loft(at(ring, -3), top, (PARTY, BLUE, TEAL, PARTY))[first:3], height-1.1)
        roof(m, top, height-1.1, .95)
        ribs(m, [[(*ring[1], -3), top[1]], [(*ring[2], -3), top[2]]])

    # A few lobby and shop bays stay warm at both scales.
    for a, b, lights in (((17.1, -14.4), (17.1, 9), (1, 2, 6)), ((9, 18.2), (-12.9, 18.2), (1, 4, 5))):
        w = m.wall(a, b)
        n = round(w.length/3.1)
        for j in range(n):
            s = w.length*(j+.5)/n
            if j in lights:
                w.panel(s, .5, w.length/n-.5, 4.4, window("8fa6a5"), .07)
            if m.detail:
                w.box(s-w.length/n/2+.13, 0, .24, .34, LOBBY-.4, FRAME, .1)
                w.panel(s, 3.7, w.length/n, .14, FRAME, .12)
    m.box(17.5, -5, 4.4, 1.5, 5.2, .32, EDGE)
    m.box(-3, 18.9, 4.4, 5.2, 1.7, .32, EDGE)

    services(m)


def services(m):
    # Rooftop plant kept inside the glass crowns.
    m.box(-3.4, -5.2, 128.8, 6.2, 6.2, 2.9, "9da7aa")
    m.column(6.8, 3.4, 128.8, 1.75, 4.1, "a57f5b", 12)
    m.column(6.8, 3.4, 132.9, 1.95, 1.1, "8d6e53", 12, .1)
    m.box(1.2, 1.4, 128.8, 5.2, 3.6, 3.4, "bcc2c1")
    m.box(-4, 9.5, 116.6, 6.5, 5, 2.6, "a5adae")
    m.box(-19.5, 1.4, 77.4, 7, 4.6, 1.5, "b9bfbd")
    m.box(1, -19, 98.8, 8, 4, 2.2, "a8b0b1")
    if not m.detail:
        return
    for x in (-4.9, -1.9):
        for y in (-6.7, -3.7):
            fan(m, x, y, 131.7, 1.25)
    # Folded facade crane.
    m.box(4.7, -1.6, 128.8, 1.8, 1.8, 5.5, metal("c5cccd"))
    m.beam((-1.6, -3.4, 134.8), (9.4, .2, 134.8), .27, metal("d3d8d8"), 4)
    m.box(4.5, -8.3, 128.8, 5.6, 2.6, 1.5, "7f8b90")
    for x, y in ((1.2, 12.6), (-9.2, 4.2), (-8.8, 13.6)):
        m.box(x, y, 116.6, 2.6, 1.8, 1.5, "c0c5c4")
    for x in (-21.6, -19.4, -17.2):
        m.box(x, 1.4, 78.9, 1.2, 3.6, .7, "8a9498")
    m.box(-19, 9.6, 77.4, 4, 2.4, 1.3, "8a9498")
    for x in (-1.2, 1.2, 3.2):
        m.column(x, -19, 101, .75, .4, "59666c", 10)
    m.box(9.6, -20.4, 98.8, 3, 2, 1.8, "8a9498")
    # Private terraces divide the low roof.
    for y in (-9.2, -3.8):
        m.box(14.7, y, 45.1, 4, .16, 1.7, "e1e5e2")
    for y in (-11.8, -6.4, -1.2):
        m.box(15, y, 45.1, 3.2, 3.6, .12, "b49b7b")
    m.box(15, 5.2, 21.5, 3, 5, .12, "b49b7b")
