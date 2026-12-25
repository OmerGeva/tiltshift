"""EY Tower, 100 Adelaide Street West: a folded glass tower over the rebuilt Concourse facades."""
from math import sqrt

from art import ashlar, brass, brick, glass, lit, metal, warm, washed, window

# Survey outline at the ground: tower, four-storey north bustle, low west wing and Concourse base.
BASE = [(-17.5, -26.3), (-12.5, -32.1), (-3, -32.1), (-3, -38.1), (17.65, -38.1),
        (17.65, 27.6), (14.7, 30.2), (14.7, 45.3), (-22.9, 45.3), (-22.9, 15.1), (-17.5, 15.1)]

PLACE = dict(name="EY Tower", at=[-79.38259098, 43.64996503], group="tower",
             angle=16.7, view=[0, -4, 90, 16.9, 58, 30], detail=60,
             replace=[BASE],
             lot=dict(ground=[(-18.5, -27.3), (-13.2, -33.1), (-4, -33.1), (-4, -39.1), (18.65, -39.1),
                              (18.65, 28.2), (15.7, 31), (15.7, 46.3), (-23.9, 46.3), (-23.9, 14.1),
                              (-18.5, 14.1)], surface="plaza"))

TOP = 188.
STONE_TOP, PARAPET = 16.2, 61.6      # Concourse storey heights are estimates
FLOOR = 4.4

GLASS = glass("74878d")
SHADE = glass("61757d")
PALE = glass("b4c3c7")
CROWN = glass("98abb0")
BAND = metal("a9bbc3")
FIN = metal("c5d2d7")
EDGE = metal("d3dde0")
ROOM = window("8a8f86")
STONE = ashlar("b9b8b1")
STONE_EDGE = ashlar("cfcdc4")
BUFF = brick("c8aa83")
BUFF_PIER = brick("d4b993")
GREEN = metal("6f9179")
PANE = glass("2f3d47")
OFFICE = warm("8c7a63")
GOLD = brass("d8a93a")
BLUE = "2f4f9c"
RED = "b8432f"


class Plane:
    """A flat facade. Points are (x, y, z), u points right as seen from outside."""

    def __init__(self, m, points, u):
        self.m, self.points = m, points
        k = sqrt(u[0]**2+u[1]**2)
        self.u = (u[0]/k, u[1]/k)
        self.low, self.high = min(p[2] for p in points), max(p[2] for p in points)
        self.z0 = (self.low+self.high)/2
        a, b = self.span(self.z0)
        c = self.span(self.z0+.5)[0]
        # Horizontal edge crossed with an upward vector in the plane.
        h = [q-p for p, q in zip(a, b)]
        v = [q-p for p, q in zip(a, c)]
        n = (h[1]*v[2]-h[2]*v[1], h[2]*v[0]-h[0]*v[2], h[0]*v[1]-h[1]*v[0])
        k = sqrt(sum(t*t for t in n))
        self.n = tuple(t/k for t in n)

    def along(self, p):
        return p[0]*self.u[0]+p[1]*self.u[1]

    def span(self, z):
        """Left and right ends of the plane at one height."""
        z = min(self.high-1e-6, max(self.low+1e-6, z))
        hit = []
        for a, b in zip(self.points, self.points[1:]+self.points[:1]):
            if min(a[2], b[2]) <= z <= max(a[2], b[2]) and a[2] != b[2]:
                t = (z-a[2])/(b[2]-a[2])
                hit.append(tuple(p+(q-p)*t for p, q in zip(a, b)))
        hit.sort(key=self.along)
        return hit[0], hit[-1]

    def at(self, s, z, out):
        """The point s metres along u from the origin, if the plane reaches it."""
        a, b = self.span(z)
        i, j = self.along(a), self.along(b)
        t = 0 if j-i < 1e-6 else min(1, max(0, (s-i)/(j-i)))
        return tuple(p+(q-p)*t+out*n for p, q, n in zip(a, b, self.n))

    def fill(self, tint, z=None, top=None, out=0):
        """Stack trapezoids between the corner heights."""
        z, top = self.low if z is None else z, self.high if top is None else top
        cuts = [z]+sorted({p[2] for p in self.points if z < p[2] < top})+[top]
        for lo, hi in zip(cuts, cuts[1:]):
            (a, b), (d, c) = self.span(lo), self.span(hi)
            a, b, c, d = [tuple(p+out*n for p, n in zip(q, self.n)) for q in (a, b, c, d)]
            if abs(self.along(b)-self.along(a)) > .02:
                self.m.tri(a, b, c, tint)
            if abs(self.along(c)-self.along(d)) > .02:
                self.m.tri(a, c, d, tint)

    def strip(self, z, h, tint, out):
        if z > self.low and z+h < self.high:
            self.fill(tint, z, z+h, out)

    def upright(self, s, width, tint, out, z=None, top=None):
        """A fin that stops where a fold crosses it."""
        inside = []
        lo, hi = self.low if z is None else z, self.high if top is None else top
        n = 96
        for i in range(n+1):
            q = lo+(hi-lo)*i/n
            a, b = self.span(q)
            if self.along(a)+width < s < self.along(b)-width:
                inside.append(q)
        if len(inside) > 3:
            a, b = inside[0], inside[-1]
            w = width/2
            self.m.quad(self.at(s-w, a, out), self.at(s+w, a, out),
                        self.at(s+w, b, out), self.at(s-w, b, out), tint)


def occupied(face, floor, bay):
    """Small clusters of rooms, the same at both scales."""
    n = (face*7919+floor*104729+(bay//2)*1299709) & 0xffffffff
    n = ((n ^ (n >> 13))*1274126177) & 0xffffffff
    n ^= n >> 16
    return n % 100 < (15 if floor % 9 else 26) and (n >> 9)+bay & 3 != 0


def tower(m):
    w, e, s, n = -17.5, 17.6, -32.1, 30.9
    chamfer = (w, -26.3, 0), (-12.5, s, 0)
    square, prow = (w, s, 74), (w, -38.1, 150)
    south_fold, tip, shoulder = (-12.2, s, 150), (-10.6, -33, TOP), (-9.9, s, TOP)
    nw, nw_top = (w, n, 0), (w, n, TOP)
    ne_low, ne_in, ne = (e, 27.6, 0), (13.6, n, 0), (e, n, 85)
    beak, north_fold = (e, 34.6, TOP), (7.2, n, TOP)
    split = PARAPET-1.6

    def cut(a, b, z):
        t = (z-a[2])/(b[2]-a[2])
        return tuple(p+(q-p)*t for p, q in zip(a, b))
    kink = cut(chamfer[1], square, split)
    bend = cut(ne_low, ne, split)

    faces = [
        # points, right-hand direction, glass, fins every n metres, room width
        ([chamfer[1], (-3, s, 0), (-3, s, split), kink], (1, 0), GLASS, 3, 3),
        ([kink, (e, s, split), (e, s, TOP), shoulder, south_fold, square], (1, 0), GLASS, 3, 3),
        ([(e, -9, 0), ne_low, bend, (e, -9, split)], (0, 1), GLASS, 3, 3),
        ([(e, s, split), bend, ne, beak, (e, s, TOP)], (0, 1), GLASS, 3, 3),
        ([ne_in, nw, nw_top, north_fold, ne], (-1, 0), SHADE, 3, 3),
        ([nw, chamfer[0], square, prow, nw_top], (0, -1), SHADE, 3, 3),
        ([nw_top, prow, tip], (0, -1), PALE, 1.8, 3),
        ([chamfer[0], chamfer[1], square], (5, -5.8), GLASS, 3, 3),
        ([square, south_fold, prow], (5.3, 6), PALE, 2.4, 3),
        ([prow, south_fold, shoulder, tip], (5.3, 6), PALE, 2.4, 3),
        ([ne_low, ne_in, ne], (-4, 3.3), GLASS, 3, 3),
        ([ne, beak, north_fold], (-10.4, -3.7), PALE, 2.4, 3),
    ]
    for f, (points, u, tint, fins, bay) in enumerate(faces):
        p = Plane(m, points, u)
        screen = 176.5
        if p.high > screen:
            p.fill(tint, None, screen)
            p.fill(CROWN if tint is not PALE else PALE, screen)
        else:
            p.fill(tint)
        for i in range(43):
            z = 5.6+i*FLOOR
            if z > TOP-1.5:
                break
            if m.detail or i % 2 == 0:
                p.strip(z-.35, .72 if m.detail else 1.05, FIN if tint is PALE else BAND, .1)
            if m.detail and z < screen:
                p.strip(z+1.0, .15, BAND, .1)
            if z+3.6 > screen or z+3.5 > p.high or z+.8 < p.low:
                continue
            a, b = p.span(z+.8), p.span(z+3.5)
            left = max(p.along(a[0]), p.along(b[0]))
            right = min(p.along(a[1]), p.along(b[1]))
            for j in range(-14, 14):
                x = j*bay
                if x > left+.1 and x+bay < right-.1 and occupied(f, i, j):
                    x0, x1 = x+.18, x+bay-.18
                    m.quad(p.at(x0, z+1.2, .06), p.at(x1, z+1.2, .06),
                           p.at(x1, z+3.5, .06), p.at(x0, z+3.5, .06), ROOM)
        if m.detail:
            for j in range(-24, 24):
                p.upright(j*fins, .13, FIN if tint is PALE else BAND, .16)

    # Crisp seams make the folds readable from far away.
    seams = [(chamfer[0], square), (chamfer[1], square), (square, prow), (square, south_fold),
             (prow, nw_top), (prow, tip), (south_fold, shoulder), (ne, beak), (ne, north_fold),
             (ne_low, ne), (ne_in, ne), ((e, s, split), (e, s, TOP)), (nw, nw_top)]
    for a, b in seams:
        m.beam(a, b, .2, EDGE, 4 if m.detail else 3)
    return [(e, s), (e, 34.6), (7.2, n), (w, n), (-10.6, -33), (-9.9, s)]


def crown(m, ring):
    """Open screen, steel lattice and planted roof below it."""
    roof = 177.4
    inner = [(13.8, -27.6), (13.8, 27.3), (6.2, 26.4), (-12.9, 26.4), (-6.3, -27.6)]
    outer = [(17.6, -32.1), (17.6, 34.6), (7.2, 30.9), (-17.5, 30.9), (-10.6, -33), (-9.9, -32.1)]
    m.cap(outer, TOP, metal("92a4aa"), [inner[::-1]])
    for a, b in zip(inner, inner[1:]+inner[:1]):
        m.quad((*b, roof), (*a, roof), (*a, TOP), (*b, TOP), CROWN)
    m.cap(inner, roof, "748b57")
    if m.detail:
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.beam((*a, TOP-.15), (*b, TOP-.15), .2, EDGE, 4)
        # Joints across the tilted glass collar.
        for i in range(19):
            y = -26+i*2.8
            m.box(15.7, y, TOP, 3.6, .14, .05, BAND, bottom=False)
            t = (y+27.6)/54
            m.box((-6.3-6.6*t-10.6-6.9*t)/2, y, TOP, 4.1, .14, .05, BAND, bottom=False)
    for x, y, w, d, h in [(3.8, 18, 11, 8, 3.6), (2.6, 3, 5, 13, 2.8), (9.6, 0, 4, 24, 2.2), (4.6, -20, 12, 7, 3.9)]:
        m.box(x, y, roof, w, d, h, metal("aab2b1"), top=metal("c3c8c5"), bottom=False)
        if m.detail:
            for k in (-1, 1):
                if w > 8:
                    m.column(x+k*w*.25, y, roof+h, 1.7, .55, metal("7f8988"), 12, cap=metal("59615f"))

    def west(y):
        return -6.3-6.6*min(1, max(0, (y+27.6)/54))
    rows = [-27.6, -16.8, -6, 4.8, 15.6, 26.4]
    r = .23 if m.detail else .3
    z = TOP-1.1
    for y in rows[1:-1]:
        m.beam((west(y), y, z), (13.8, y, z), r, EDGE, 4 if m.detail else 3)
    for a, b in zip(rows, rows[1:]):
        middle = (west(a)+13.8)/2, (west(b)+13.8)/2
        m.beam((west(a), a, z), (middle[1], b, z), r, EDGE, 4 if m.detail else 3)
        m.beam((13.8, a, z), (middle[1], b, z), r, EDGE, 4 if m.detail else 3)
        if m.detail:
            m.beam((middle[0], a, z), (west(b), b, z), r, EDGE, 4)
            m.beam((middle[0], a, z), (13.8, b, z), r, EDGE, 4)


def bustle(m):
    """Four storeys facing the passage on the north, with a one-storey west wing."""
    ring = [(14.7, 30.6), (14.7, 45.1), (-17.5, 45.1), (-17.5, 30.6)]
    m.prism(ring, 0, 19, SHADE, cap="8d9691")
    m.prism([(-17.5, 15.1), (-17.5, 45.1), (-22.9, 45.1), (-22.9, 15.1)], 0, 5.6, SHADE, cap="9aa19d")
    m.box(-4.1, 45.6, 5.3, 37.4, 1.6, .5, BAND)
    for k, wall in enumerate(m.walls(ring)[:3]):
        for i in range(4):
            wall.panel(wall.length/2, 4.7+i*4.45, wall.length, .65, BAND, .08)
        for i in range(3):
            for j in range(int(wall.length/3)):
                if occupied(20+k, i, j):
                    wall.panel(1.6+j*3, 6.2+i*4.45, 2.6, 2.4, ROOM, .06)
        if m.detail:
            wall.row(int(wall.length/3), 0, 19, .13, BAND, 0, .13)


def concourse(m):
    """The 1928 street walls, rebuilt at 13 taller storeys. Ornament is reduced to plain colour."""
    x0, x1, y0, y1 = -3, 17.65, -38.1, -9
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 0, STONE_TOP, STONE, cap=False)
    m.prism(ring, STONE_TOP, PARAPET-1.6, BUFF, cap="a9a79f")
    front, side, _, back = m.walls(ring)
    # Parapet on the three open sides of the terrace.
    for wall, length in ((front, front.length), (side, side.length), (back, 6)):
        s = wall.length-length/2 if wall is back else length/2
        wall.box(s, PARAPET-1.6, length, .5, 1.6, BUFF, -.25)

    # Window centre, width. Three bays either side of a four-part middle on Adelaide.
    adelaide = [(2.05, 1.25), (4.05, 1.9), (6.05, 1.25), (8.45, 1.2), (9.75, 1.0),
                (11.05, 1.0), (12.35, 1.2), (14.6, 1.25), (16.6, 1.9), (18.6, 1.25)]
    sheppard = []
    for i in range(6):
        c = 2.75+i*4.72
        sheppard += [(c-.98, 1.35), (c+.98, 1.35)]
    pitch = (PARAPET-2.6-STONE_TOP)/10
    for k, (wall, bays) in enumerate(((front, adelaide), (side, sheppard))):
        for i, (s, width) in enumerate(bays):
            wall.panel(s, STONE_TOP+.5, width, PARAPET-3.1-STONE_TOP, GREEN, .05)
            wall.panel(s, PARAPET-2.3, width, 1.5, "315a47", .07)
            for f in range(10):
                z = STONE_TOP+.5+f*pitch
                on = occupied(30+k, f, i)
                wall.panel(s, z, width, pitch*.62, OFFICE if on else PANE, .1)
                if m.detail:
                    wall.panel(s, z, .07, pitch*.62, "26302f", .13)
                    wall.panel(s, z+pitch*.42, width, .07, "26302f", .13)
            for z, h in ((6.9, 2.6), (11.3, 2.9)):
                if k == 0 and z < 8 and 8 < s < 13:
                    continue
                on = occupied(40+k, int(z), i)
                wall.panel(s, z, width, h, OFFICE if on else PANE, .07)
                if m.detail:
                    wall.panel(s, z, .07, h, "26302f", .1)
                    wall.panel(s, z+h*.66, width, .07, "26302f", .1)
            if m.detail:
                wall.box(s, 14.65, width*.62, .16, .8, STONE_EDGE, .06)
        # Slim brick piers inside each group give the wall its vertical rhythm.
        gaps = [(a[0]+a[1]/2+b[0]-b[1]/2)/2 for a, b in zip(bays, bays[1:])]
        for i, s in enumerate(gaps):
            major = i in (2, 6) if k == 0 else i % 2 == 1
            if m.detail or major:
                wall.box(s, STONE_TOP, .62 if not major else (1.1 if k == 0 else .95), .3,
                         PARAPET-STONE_TOP-(1.0 if not major else 0), BUFF_PIER, .1)
        # Gold and coloured caps, in a simple stepped pattern.
        caps = [.7, 7.25, 13.48, front.length-.7] if k == 0 else [.7]+[5.11+i*4.72 for i in range(5)]+[side.length-.7]
        for s in caps:
            wall.box(s, PARAPET-4.4, 1.25, .5, 5.5, GOLD, .12)
            wall.box(s, PARAPET+1.1, .6, .4, .75, GOLD, .12)
            wall.panel(s, PARAPET-.9, .62, 1.6, BLUE, .41)
            wall.panel(s, PARAPET-3.7, .52, 1.6, RED, .41)
            if m.detail:
                wall.panel(s, PARAPET-1.8, .52, .7, "f1ead6", .41)
                wall.panel(s, PARAPET-5.6, .55, 1.2, BLUE, .29)
        wall.box(wall.length/2, PARAPET-.75, wall.length, .3, .6, GOLD, .08)
        if m.detail:
            for i in range(int(wall.length/1.3)):
                wall.panel(.65+i*1.3, PARAPET-.7, .5, .5, BLUE, .25)
        wall.box(wall.length/2, STONE_TOP-.25, wall.length, .5, .4, STONE_EDGE, .05)
        wall.box(wall.length/2, 0, wall.length, .3, .75, ashlar("93948f"), .06)
        if m.detail:
            groups = ((4.05, 6.2), (10.4, 5.8), (16.6, 6.2)) if k == 0 else [(2.75+i*4.72, 4) for i in range(6)]
            for s, width in groups:
                wall.box(s, 10.85, width, .5, .35, STONE_EDGE, .12)

    # Shopfronts and the arched door. The mosaic panel stays blank.
    shops = [(front, 4.05, 5.0), (front, 16.6, 5.0)]+[(side, 2.75+i*4.72, 3.3 if i else 2.4) for i in range(6)]
    for i, (wall, s, width) in enumerate(shops):
        wall.panel(s, .95, width, 3.9, PANE, .07)
        if i in (0, 2, 5):
            wall.panel(s, 1.0, width*.9, 2.3, OFFICE, .1)
        wall.box(s, 3.4, width, .16, .22, metal("38413f"), .1)
        if m.detail:
            for t in (-.25, .25):
                wall.panel(s+width*t, .95, .09, 3.9, "2b3331", .14)
    s = front.length/2
    front.arch(s, 0, 4.9, 9.6, STONE_EDGE, .12, 14 if m.detail else 8)
    front.arch(s, 0, 3.5, 8.8, metal("4a4334"), .16, 14 if m.detail else 8)
    front.panel(s, 6.0, 2.9, 1.3, warm("c79a4e"), .2)
    front.panel(s, 4.4, 3.3, 1.3, "6d7480", .2)
    front.panel(s, .1, 3.1, 3.9, GOLD, .2)
    if m.detail:
        for t in (-1, 0, 1):
            front.panel(s+t, .5, .72, 2.5, warm("5d5038"), .23)
        for t in (-4.0, 4.0):
            front.box(s+t, 3.6, .3, .3, 1.5, lit("ffd9a0"), .2)
        # Facade floodlights on short arms near the tenth floor.
        for i in range(8):
            q = 1.4+i*2.55
            m.beam(front.pt(q, 47, .1), front.pt(q, 47.2, 1.2), .05, "343937", 3)
            front.box(q, 47.1, .35, .35, .3, "343937", 1.3)
    m.light(*front.xy(s, 1.6), 3, 7, "ffd08a")


def entrance(m):
    """Recessed glass lobby at the southwest corner under a thin canopy."""
    wall = m.wall((-12.5, -32.1), (-3, -32.1))
    wall.box(wall.length/2, 5.2, wall.length, 1.4, .4, BAND, .6)
    for i in (0, 2):
        wall.panel(1.7+i*3.1, .3, 2.7, 4.2, OFFICE, .2)
    wall.panel(4.8, .3, 2.4, 3.1, PANE, .2)
    chamfer = m.wall((-17.5, -26.3), (-12.5, -32.1))
    chamfer.panel(chamfer.length/2, .3, 3.4, 4.2, OFFICE, .3)
    m.light(*wall.xy(4.5, 1.8), 3, 7, "ffd9a6")


def build(m):
    m.cap([(-18.4, -27.2), (-13.1, -33), (-3.9, -33), (-3.9, -39), (18.55, -39), (18.55, 28.1),
           (15.6, 30.9), (15.6, 46.2), (-23.8, 46.2), (-23.8, 14.2), (-18.4, 14.2)], .06, "aaa9a3")
    ring = tower(m)
    crown(m, ring)
    bustle(m)
    concourse(m)
    entrance(m)
