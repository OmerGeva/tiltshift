"""Price Center, UC San Diego. West building (1989) around its plaza, and the
folded east expansion (2008).

Plan points are metres in the ucsd pack frame (east, north of its origin) and
heights are metres above the 112 m survey datum. Both come from USGS lidar.
Site() moves them to the local frame of PLACE.
"""
from math import cos, pi, sin, radians
import numpy as np
import mapbox_earcut as earcut
from art import (ashlar, curtain, edges, glass, metal, pavers,
                 standing_seam, window)
from details import cafe

AX, AY, AZ = -119.969, -19.962, .946

PLACE = dict(name="Price Center", at=[-117.236282, 32.87982], angle=0,
             group="building", view=[-20, -14, 5, 17.72, 54, 28], detail=70,
             anchor=[38, 18, 23], replace=[])

STUCCO = "e4dcc8"
SOFFIT = "cfc6b1"
MEMBRANE = "ece9df"
TRAVERTINE = ashlar("d8c8a9")
PALE = "ebe1cb"
WHITE = metal("e9ebe7")
SHADE = "dfe0da"
STEEL = metal("9ba4a6")
DARK = glass("38525c")
TEAL = curtain("4f7680")
LIT = window("6b7f7c")
BASE = -4.6


def ccw(ring):
    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in edges(ring))
    return list(ring) if area > 0 else list(ring)[::-1]


class Site:
    """Pack-frame drawing on a local model."""
    def __init__(self, m):
        self.m, self.detail = m, m.detail

    def p(self, x, y, z):
        return (x-AX, y-AY, z-AZ)

    def ring(self, ring):
        return [(x-AX, y-AY) for x, y in ccw(ring)]

    def block(self, ring, z, top, paint, cap=MEMBRANE, bottom=False):
        self.m.prism(self.ring(ring), z-AZ, top-AZ, paint, cap=cap, bottom=bottom)

    def box(self, x0, x1, y0, y1, z0, z1, paint, cap=None):
        self.m.box((x0+x1)/2-AX, (y0+y1)/2-AY, z0-AZ, x1-x0, y1-y0, z1-z0, paint, top=cap,
                   bottom=False)

    def wall(self, a, b):
        return self.m.wall((a[0]-AX, a[1]-AY), (b[0]-AX, b[1]-AY))

    def quad(self, a, b, c, d, paint):
        self.m.quad(self.p(*a), self.p(*b), self.p(*c), self.p(*d), paint)

    def roof(self, ring, f, paint, holes=()):
        """A roof surface at height f(x,y). Inner rings stay open."""
        rings = [ccw(ring)]+[ccw(h) for h in holes]
        pts = [q for r in rings for q in r]
        ends = np.cumsum([len(r) for r in rings], dtype=np.uint32)
        out = [self.p(x, y, f(x, y)) for x, y in pts]
        for i, j, k in earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3):
            self.m.tri(out[i], out[j], out[k], paint)

    def skirt(self, ring, z, f, paint, inward=False, skip=()):
        """Walls from z to the roof surface."""
        r = ccw(ring)
        for i, (a, b) in enumerate(edges(r)):
            if i in skip:
                continue
            q = [(*a, z), (*b, z), (*b, f(*b)), (*a, f(*a))]
            self.quad(*(q if not inward else [q[1], q[0], q[3], q[2]]), paint)

    def well(self, ring, floor, f, paint=SOFFIT, deck="c9c8c1"):
        self.skirt(ring, floor, f, paint, True)
        self.roof(ring, lambda x, y: floor, deck)

    def monitor(self, x0, x1, y0, y1, deck, rise, paint=MEMBRANE):
        """A sawtooth rooflight. The lidar ridge is always along the north edge."""
        t, low = deck+rise, deck+rise*.45
        self.quad((x0, y0, low), (x1, y0, low), (x1, y1, t), (x0, y1, t), paint)
        self.quad((x1, y1, deck), (x0, y1, deck), (x0, y1, t), (x1, y1, t), DARK)
        self.quad((x0, y0, deck), (x1, y0, deck), (x1, y0, low), (x0, y0, low), PALE)
        self.quad((x1, y0, deck), (x1, y1, deck), (x1, y1, t), (x1, y0, low), PALE)
        self.quad((x0, y1, deck), (x0, y0, deck), (x0, y0, low), (x0, y1, t), PALE)


def glazing(s, a, b, z, top, bay=1.6, rows=2, paint=TEAL, frame=STEEL, out=.05):
    """Curtain wall with procedural rooms. Mullions only up close."""
    w = s.wall(a, b)
    w.panel(w.length/2, z-AZ, w.length, top-z, paint, out)
    if s.detail:
        n = max(1, round(w.length/bay))
        for i in range(n+1):
            w.panel(min(max(w.length*i/n, .06), w.length-.06), z-AZ, .12, top-z, frame, out+.05)
        for j in range(1, rows):
            w.panel(w.length/2, z-AZ+(top-z)*j/rows, w.length, .12, frame, out+.07)


def slots(s, a, b, items):
    """Scattered slot windows. (fraction, z, width, height, occupied)"""
    w = s.wall(a, b)
    for t, z, wide, high, on in items:
        w.panel(w.length*t, z-AZ, wide, high, LIT if on else DARK, .05)


def bays(s, a, b, z, high, pitch, seed, wide=.72, margin=.8):
    """Repeated window bays, about one in four occupied."""
    w = s.wall(a, b)
    n = max(1, round((w.length-2*margin)/pitch))
    step = (w.length-2*margin)/n
    if not s.detail:
        w.panel(w.length/2, z-AZ, w.length-2*margin, high, DARK, .04)
    for i in range(n):
        on = (i*5+seed*3) % 7 in (0, 3)
        if s.detail or on:
            w.panel(margin+step*(i+.5), z-AZ, step*wide, high, LIT if on else DARK, .09)
        if s.detail and i:
            w.box(margin+step*i, z-AZ, .32, .3, high, PALE, .12)


def rail(s, pts, z, high=1.0, paint=STEEL):
    for a, b in zip(pts, pts[1:]):
        s.m.beam(s.p(*a, z+high), s.p(*b, z+high), .05, paint, 4)
        n = max(1, round(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5/2.4))
        for i in range(n+1):
            x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
            s.m.beam(s.p(x, y, z), s.p(x, y, z+high), .035, paint, 3)


def flight(s, a, b, c, d, z0, z1, n, paint):
    """Steps between the low edge a-b and the high edge d-c. A ramp far away."""
    low = min(z0, z1)-2.2
    if not s.detail:
        s.quad((*a, z0), (*b, z0), (*c, z1), (*d, z1), paint)
    else:
        def at(p, q, t):
            return (p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t)
        for i in range(n):
            p, q = at(a, d, i/n), at(b, c, i/n)
            u, v = at(a, d, (i+1)/n), at(b, c, (i+1)/n)
            h0, h1 = z0+(z1-z0)*i/n, z0+(z1-z0)*(i+1)/n
            s.quad((*p, h0), (*q, h0), (*q, h1), (*p, h1), "b3a68c")
            s.quad((*p, h1), (*q, h1), (*v, h1), (*u, h1), paint)
    s.quad((*b, low), (*c, low), (*c, z1), (*b, z0), TRAVERTINE)
    s.quad((*d, low), (*a, low), (*a, z0), (*d, z1), TRAVERTINE)


# --- West building -------------------------------------------------------

NORTH_W = [(-229.4, 6.5), (-228.7, -1.2), (-209.4, -19), (-205, -19), (-205.9, -10),
           (-205.9, 12), (-222, 12)]
SPINE = [(-205.9, 19.4), (-205.9, -10), (-199, -10), (-195.6, -5.6), (-195.6, 19.4)]
NORTH_E = [(-195.6, 16.6), (-195.6, -2.5), (-165.6, -2.5), (-153, 11), (-156.3, 16.6)]
EAST = [(-131.9, 14.4), (-136.3, 12.5), (-147.5, 4.4), (-155, -5), (-152.5, -10),
        (-149.2, -13), (-149.2, -35), (-133.8, -41.3), (-124.9, -41.3), (-124.9, -28),
        (-124, -20.4), (-128.8, -20.4), (-128.8, 6.9)]
ARC = [(-152+13.6*cos(radians(a)), -48.6+13.6*sin(radians(a))) for a in range(90, 181, 9)]
HALL = ARC+[(-165.6, -50.6), (-163.8, -60.6), (-156.9, -60.6), (-156.9, -79.4), (-128.8, -79.4),
            (-128.8, -60.6), (-126.3, -60.6), (-126.3, -41.3), (-133.8, -41.3), (-133.8, -35)]
SOUTH = [(-203, -50.6), (-203, -77), (-222.8, -78), (-222.8, -95.6), (-168, -86.3),
         (-167.9, -79.6), (-165.4, -79.4), (-165.4, -72.5), (-156.9, -72.5), (-156.9, -60.6),
         (-163.8, -60.6), (-165.6, -50.6)]


def west(s):
    m = s.m
    flat = lambda z: (lambda x, y: z)
    s.block(NORTH_W, BASE, 8.2, TRAVERTINE)
    s.block(SPINE, BASE, 10.1, TRAVERTINE)
    s.block(NORTH_E, BASE, 8.4, TRAVERTINE)
    s.block(EAST, BASE, 11.2, TRAVERTINE)
    m.column(-158.6-AX, -10.9-AY, BASE-AZ, 2.0, 12.65-BASE, TRAVERTINE, 14, cap=MEMBRANE)

    # Hall behind the curved glass, with two sunken roof troughs.
    troughs = [[(-155, -37.2), (-155, -41), (-134.4, -41), (-134.4, -37.2)],
               [(-163.6, -47), (-162.4, -60), (-159.6, -60), (-159.6, -47)]]
    s.skirt(HALL, BASE, flat(14.1), TRAVERTINE)
    s.roof(HALL, flat(14.1), MEMBRANE, troughs)
    for t in troughs:
        s.well(t, 11.2, flat(14.1))

    patio = [(-216, -80.6), (-216, -88), (-213, -85), (-209.4, -85), (-209.4, -80.6)]
    s.skirt(SOUTH, BASE, flat(11.15), TRAVERTINE)
    s.roof(SOUTH, flat(11.15), MEMBRANE, [patio])
    s.well(patio, 7.5, flat(11.15), TRAVERTINE, "b8ae99")
    s.block([(-203, -51.8), (-203, -77), (-231, -76.8)], BASE, 7.65, TRAVERTINE)
    s.box(-165.4, -156.9, -79.4, -72.5, BASE, 4.15, TRAVERTINE, "bfb8a8")

    # Louvred plant screen on the low southwest roof.
    pen = [(-214.5, -76.3), (-203.2, -76.3), (-203.2, -61.2), (-214.5, -61.2)]
    inner = [(-213.7, -75.5), (-204, -75.5), (-204, -62), (-213.7, -62)]
    s.skirt(pen, 7.65, flat(9.9), STEEL)
    s.roof(pen, flat(9.9), STEEL, [inner])
    s.skirt(inner, 7.65, flat(9.9), STEEL, True)
    for y in (-73.6, -69.2, -65):
        s.box(-211.5, -206.4, y, y+2.5, 7.65, 9.5, "b9bdba")

    # Rooflights on every roof, drawn at both scales.
    for x0, x1, y0, y1 in [(-181.5, -169, 11, 13.4), (-166, -157, 11, 13.4),
                           (-184, -161.6, 5.3, 8.4), (-186.3, -166.5, .2, 3.4),
                           (-193.4, -190, .5, 3.4)]:
        s.monitor(x0, x1, y0, y1, 8.4, 1.3)
    for x0, x1, y0, y1 in [(-217, -209.4, 4.1, 6.2), (-215.3, -207.5, -1.6, 1.2),
                           (-223.5, -218.8, -1.3, 1.4), (-218, -207.3, -7.8, -5),
                           (-213.7, -207.6, -13.2, -10.3)]:
        s.monitor(x0, x1, y0, y1, 8.2, 1.2)
    for x0, x1, y0, y1 in [(-145.6, -139, .6, 3.7), (-137, -130.3, -.7, 2),
                           (-150.4, -138.8, -4.8, -1.5), (-150.6, -132, -9.7, -6.5),
                           (-148, -135.7, -14.4, -11.5), (-148, -137, -20, -18.5),
                           (-148, -136.2, -25.9, -22.5), (-147.4, -141.2, -31, -27.9)]:
        s.monitor(x0, x1, y0, y1, 11.2, 1.4)
    for x0, x1, y0, y1 in [(-156.8, -148.2, -48.8, -44.4), (-145, -130.3, -48.8, -44.4),
                           (-156.8, -147, -56.8, -52.5), (-144.4, -128.9, -56.8, -52.5),
                           (-153.2, -131, -65.6, -60.7), (-153.2, -131.3, -72.6, -67.8),
                           (-153.2, -131.9, -76.4, -74)]:
        s.monitor(x0, x1, y0, y1, 14.1, 1.85)
    for x0, x1, y0, y1 in [(-198.7, -179.2, -56.9, -52.9), (-177, -172.5, -56, -52.9),
                           (-201.2, -176.9, -60.2, -57.8), (-172.5, -167.5, -59.4, -57.8),
                           (-196, -191, -66, -62.8), (-186.3, -180.7, -65.8, -62.6),
                           (-177, -172.5, -66, -62.6), (-201.2, -174, -70.6, -67.2),
                           (-201.2, -169.4, -75.6, -72.2), (-201.2, -174, -84.4, -80.7)]:
        s.monitor(x0, x1, y0, y1, 11.15, 1.45)

    # Plaza terraces one floor up.
    terrace = "cbbd9f"
    s.box(-195.6, -160, -9.6, -2.6, BASE, 4.15, TRAVERTINE, terrace)
    s.block([(-156.3, -8), (-156.3, -35), (-149.2, -35), (-149.2, -8)], BASE, 4.15, TRAVERTINE, terrace)
    s.block([(-203, -46.4), (-203, -50.6), (-164, -50.6), (-164, -46.4)], BASE, 4.15, TRAVERTINE, terrace)
    apron = [(-152+17.4*cos(radians(a)), -48.6+17.4*sin(radians(a))) for a in range(104, 173, 8)]
    s.block(apron+[(-165, -46.4), (-152, -35)], BASE, 4.15, TRAVERTINE, terrace)
    s.block([(-128.8, 5), (-128.8, -41), (-120.6, -41), (-116.7, 5)], BASE, 4.15, TRAVERTINE, terrace)
    s.block([(-124, -20.4), (-124, -27.6), (-119.6, -27.6), (-119, -20.4)], 4, 8.4, STUCCO)
    s.block([(-124.9, -28), (-124.9, -41.3), (-120.8, -41.3), (-119.6, -28)], BASE, 12.75, TRAVERTINE)

    # Steps from the plaza to the curved glass hall. Two flights hug the drum.
    def drum(r, a):
        return (-152+r*cos(radians(a)), -48.6+r*sin(radians(a)))
    stone = "d3c5a8"
    s.block([drum(20.4, 124), drum(20.4, 148), drum(17.4, 148), drum(17.4, 124)], BASE, 2.2, TRAVERTINE, stone)
    flight(s, drum(17.4, 124), drum(20.4, 124), drum(20.4, 107), drum(17.4, 107), 2.2, 4.15, 11, stone)
    flight(s, drum(20.4, 148), drum(17.4, 148), drum(17.4, 165), drum(20.4, 165), 2.2, 4.15, 11, stone)
    flight(s, drum(24, 126), drum(24, 146), drum(20.4, 146), drum(20.4, 126), .7, 2.2, 8, stone)

    # The faceted glass front and its white ribs.
    for i, (a, b) in enumerate(zip(ARC[:-1], ARC[1:])):
        if not 1 <= i <= 8:
            continue
        # The ring runs counterclockwise, so a-b already faces the plaza.
        glazing(s, a, b, 4.3, 12.2, .8, 6, TEAL, WHITE)
        lean = [(-152+(q[0]+152)*1.003, -48.6+(q[1]+48.6)*1.003) for q in (a, b)]
        out = [(-152+(q[0]+152)*1.014, -48.6+(q[1]+48.6)*1.014) for q in (a, b)]
        s.quad((*out[0], 12.2), (*out[1], 12.2), (*lean[1], 14.05), (*lean[0], 14.05), glass("8fb4b4"))
    for a in range(99, 172, 9 if s.detail else 18):
        path = [s.p(*drum(r, a), z) for r, z in [(14.1, 4.2), (14.1, 12.5), (13.85, 13.7), (13.1, 14.32), (11.8, 14.32)]]
        m.rail(path, .2, WHITE, 6 if s.detail else 4)

    # Two storeys of bays face the plaza, one above each terrace.
    for k, (a, b) in enumerate([((-195, -9.6), (-160.4, -9.6)), ((-156.3, -9), (-156.3, -34)),
                                ((-166, -46.4), (-202.6, -46.4))]):
        bays(s, a, b, .9 if k != 2 else 1.9, 2.5 if k != 2 else 1.7, 3.6, k+1)
    for k, (a, b) in enumerate([((-195.6, -2.5), (-165.6, -2.5)), ((-149.2, -13), (-149.2, -34.4)),
                                ((-166.4, -50.6), (-203, -50.6))]):
        # Rows face the terraces.
        bays(s, a, b, 4.5, 2.7, 3.2, k+2)
        if k == 1:
            bays(s, a, b, 8, 2.1, 3.2, k+5)
    bays(s, (-147.5, 4.4), (-155, -5), 5, 2.4, 3, 3)
    # Outer elevations. Broad travertine with a calmer window rhythm.
    for k, (a, b, z, high) in enumerate([
            ((-156.3, 16.6), (-195.6, 16.6), 1.3, 2.2), ((-156.3, 16.6), (-195.6, 16.6), 5.1, 1.9),
            ((-228.7, -1.2), (-209.4, -19), 4.9, 2), ((-222.8, -95.6), (-168, -86.3), 4.4, 2.1),
            ((-222.8, -95.6), (-168, -86.3), 8, 1.7), ((-156.9, -79.4), (-128.8, -79.4), 8.3, 1.7),
            ((-231, -76.8), (-222.8, -76.8), 5, 1.7), ((-222.8, -78), (-222.8, -95.6), 7.7, 1.8),
            ((-203, -51.8), (-231, -76.8), 4.8, 1.8),
            ((-128.8, 6.9), (-131.9, 14.4), 5, 3), ((-131.9, 14.4), (-147.5, 4.4), 6.8, 2.5)]):
        bays(s, a, b, z, high, 4.3, k, .62, 1.3)

    # White louvred sunshades shelter the upper terraces.
    n = 1 if not s.detail else 5
    for i in range(n):
        d = 3.3/n
        s.box(-193.4, -167.5, -6+d*i, -6+d*(i+(.62 if n > 1 else 1)), 7.7, 7.86, SHADE)
        s.box(-152.6+d*i, -152.6+d*(i+(.62 if n > 1 else 1)), -34.4, -13.6, 10.4, 10.58, SHADE)
    if s.detail:
        for x in range(-193, -166, 5):
            m.beam(s.p(x, -5.9, 4.1), s.p(x, -5.9, 7.7), .13, WHITE, 6)
        for y in range(-34, -13, 5):
            m.beam(s.p(-152.4, y, 4.1), s.p(-152.4, y, 10.4), .13, WHITE, 6)
        rail(s, [(-195, -9.4), (-160.2, -9.4)], 4.15)
        rail(s, [(-156.1, -9), (-156.1, -30.8)], 4.15)
        rail(s, [(-202.8, -46.6), (-169.4, -46.6)], 4.15)
        rail(s, [(-128.6, 4.8), (-117, 4.8)], 4.15)
        # Pale courses in the stone.
        for ring, tops in [(HALL, (12.6, 13.6)), (SOUTH, (7.3, 10.5)), (EAST, (7.6, 10.6)),
                           (NORTH_E, (4.2, 7.9)), (NORTH_W, (4.2, 7.7)), (SPINE, (9.5,))]:
            r = ccw(ring)
            for a, b in edges(r):
                w = s.wall(a, b)
                for z in tops:
                    if w.length > 2.5:
                        w.panel(w.length/2, z-AZ, w.length, .34, PALE, .03)
        # Round louvres beside the glass hall.
        w = s.wall((-166.4, -50.6), (-203, -50.6))
        for q in (3.4, 7):
            for i in range(14):
                a, b = 2*pi*i/14, 2*pi*(i+1)/14
                m.tri(w.pt(q, 9.4-AZ, .14), w.pt(q+1.05*cos(a), 9.4+1.05*sin(a)-AZ, .14),
                      w.pt(q+1.05*cos(b), 9.4+1.05*sin(b)-AZ, .14), "a99f8a")
    # Blue canvas awnings along the shopfronts.
    for a, b, z in [((-195, -9.6), (-160.4, -9.6), 3.55), ((-156.3, -9), (-156.3, -34), 3.55)]:
        w = s.wall(a, b)
        k = int(w.length//5)
        for i in range(k):
            c = w.length*(i+.5)/k
            m.quad(w.pt(c-1.9, z-.9-AZ, 1.5), w.pt(c+1.9, z-.9-AZ, 1.5),
                   w.pt(c+1.9, z-AZ, .1), w.pt(c-1.9, z-AZ, .1), "2f5f9e")


def plaza(s):
    m = s.m
    edge = [(-205, -19), (-195.6, -9.6), (-156.3, -9.6), (-156.3, -34), (-168, -42), (-169.4, -46.4),
            (-203, -46.4), (-212, -40), (-212, -26)]
    with m.drape():
        m.cap(s.ring(edge), .1, pavers("d8b79a"))
        # Low curved seat steps on the open west side.
        for j in range(4):
            r = 7+j*1.9
            path = [(-186+r*cos(radians(a)), -27+r*sin(radians(a))) for a in range(105, 256, 15 if s.detail else 30)]
            for a, b in zip(path, path[1:]):
                q = [(-186+(x+186)*(r+.55)/r, -27+(y+27)*(r+.55)/r) for x, y in (a, b)]
                m.prism(s.ring([a, b, q[1], q[0]]), .1, .5, "c49a80", cap="e0c4a8")
        for i, (x, y) in enumerate([(-190, -14), (-184, -13.4), (-178, -14), (-172, -12.6), (-166, -13),
                                    (-160.4, -14), (-159.6, -20), (-160, -26), (-176, -40), (-182, -41.6),
                                    (-188, -41), (-194, -42), (-181, -20.4), (-186.4, -34.6)]):
            if s.detail:
                cafe(m, x-AX, y-AY, .16, "3a72b5", i*.9)
            elif i % 2 == 0:
                m.column(x-AX, y-AY, 2.2, 1.6, .5, "3a72b5", 6, .3)
        for x, y, h in [(-193.5, -21.5, 4.6), (-192.5, -35, 4.4), (-199, -38, 4.2), (-176, -18.5, 3.6)]:
            m.tree(x-AX, y-AY, .1, h, "pear")
    # Three fabric shades appear in the lidar, stepping across the plaza.
    for x0, x1, y0, y1 in [(-168.6, -160.2, -23.4, -15.2), (-174.8, -166.8, -30, -21.6), (-181, -173.2, -32.6, -27.6)]:
        a, b, c, d = (x0, y0+.8, 4.6), (x1, y0, 4.1), (x1, y1-.8, 4.7), (x0, y1, 4.2)
        s.quad(a, b, c, d, "e9e4d4")
        s.quad(d, c, b, a, "d5cfbd")
        for q in (a, b, c, d):
            m.beam(s.p(q[0], q[1], -1), s.p(*q), .1, WHITE, 5 if s.detail else 3)
    for x, y in [(-190, -20), (-178, -36), (-161, -29), (-200, -30)]:
        m.light(x-AX, y-AY, 3.2-AZ, 9, "ffc98a")


# --- East expansion ------------------------------------------------------

def rise(x, y):
    """The ballroom roof climbs steadily south, 10.2 m to 20.1 m."""
    return 10.2+(23.4-y)*.1535


def bar_roof(x, y):
    return min(22.5, 21+.0675*(y+27))


BALLROOM = [(-113.8, 23.4), (-114.6, 13), (-119.4, -23), (-121.3, -41.3), (-91.5, -41.3), (-92.3, 23.4)]
BAR = [(-72.5, 7.3), (-76.6, -5), (-83.6, -26.5), (-98.1, -70.9), (-86, -70.6), (-75.6, -41.3),
       (-70.6, -26.3), (-63.7, -5), (-59.6, 7.8)]
TAIL = [(-59.6, 7.4), (-63.7, -5), (-70.6, -26.3), (-75.6, -41.3), (-64.4, -41.5), (-63, -52.1), (-50.4, -51.6)]
LOW = [(-76.3, -42.5), (-84.8, -69), (-78.4, -68.8), (-70.3, -42.3)]


def portal(s, a, b, back, z, tops, glass_fn, wall_z=BASE):
    """A deep plaster frame at one end of a bar, a-b seen from outside.

    `back` is the recess vector from the face to the glass plane.
    """
    t = .75
    w = s.wall(a, b)
    ux, uy = w.cs, w.sn
    A, B = (a[0]+ux*t, a[1]+uy*t), (b[0]-ux*t, b[1]-uy*t)
    def deep(p):
        return (p[0]+back[0], p[1]+back[1])
    ta, tb = tops
    # Front rim.
    s.quad((*a, z), (*A, z), (*A, ta), (*a, ta), STUCCO)
    s.quad((*B, z), (*b, z), (*b, tb), (*B, tb), STUCCO)
    s.quad((*A, z), (*B, z), (*B, z+t), (*A, z+t), STUCCO)
    s.quad((*A, ta-t), (*B, tb-t), (*B, tb), (*A, ta), STUCCO)
    # Reveal, seen obliquely from the street.
    s.quad((*A, z+t), (*B, z+t), (*deep(B), z+t), (*deep(A), z+t), SOFFIT)
    s.quad((*deep(A), ta-t), (*deep(B), tb-t), (*B, tb-t), (*A, ta-t), SOFFIT)
    s.quad((*A, z+t), (*deep(A), z+t), (*deep(A), ta-t), (*A, ta-t), SOFFIT)
    s.quad((*deep(B), z+t), (*B, z+t), (*B, tb-t), (*deep(B), tb-t), SOFFIT)
    # Underside of the overhang.
    s.quad((*deep(a), z), (*deep(b), z), (*b, z), (*a, z), SOFFIT)
    glass_fn(deep(A), deep(B), z+t, min(ta, tb)-t)


def east(s):
    m = s.m
    # Ballroom. The roof well holds the plant beneath the high south parapet.
    well = [(-118.6, -23.2), (-119.4, -37.4), (-98.2, -37.4), (-93.4, -23.2)]
    light = [(-106.4, 7.4), (-106.4, 11.6), (-93.8, 11.6), (-93.8, 7.4)]
    s.roof(BALLROOM, rise, MEMBRANE, [well, light])
    s.well(well, 12.5, rise)
    s.well(light, 10.8, rise, STUCCO, glass("5d8a8f"))
    ring = ccw(BALLROOM)
    for a, b in edges(ring):
        if a[1] == b[1] == 23.4:
            continue
        # Side walls hang over the recessed ground floor at the north end.
        if 23.4 in (a[1], b[1]):
            c = a if a[1] == 23.4 else b
            d = b if c is a else a
            k = 2.6/abs(c[1]-d[1])
            e = (c[0]+(d[0]-c[0])*k, 20.8)
            s.quad(*[(*p, z) for p, z in ((a, 4.1), (b, 4.1), (b, rise(*b)), (a, rise(*a)))], STUCCO)
            u, v = (e, d) if c is a else (d, e)
            s.quad((*u, BASE), (*v, BASE), (*v, 4.1), (*u, 4.1), STUCCO)
        else:
            s.quad((*a, BASE), (*b, BASE), (*b, rise(*b)), (*a, rise(*a)), STUCCO)
    def lounge(a, b, z, top):
        s.quad((*a, z), (*b, z), (*b, top), (*a, top), SOFFIT)
        glazing(s, a, b, z, top, 1.5, 1, curtain("7f8f78"), metal("596363"))
    portal(s, (-92.3, 23.4), (-113.8, 23.4), (0, -2.6), 4.1, (10.2, 10.2), lounge)
    s.quad((-92.4, 20.8, BASE), (-114, 20.8, BASE), (-114, 20.8, 4.1), (-92.4, 20.8, 4.1), "6d746d")
    glazing(s, (-92.4, 20.8), (-114, 20.8), -.4, 4.1, 1.8, 1)
    # Plant and its crosswalk in the roof well.
    s.box(-105.4, -102.2, -37.4, -23.2, 12.5, 16.2, SOFFIT)
    for x0, x1, y0, y1, z in [(-117.6, -113, -27.6, -24.6, 16.3), (-111.6, -106.6, -28.4, -24.6, 16.1),
                              (-117.2, -110, -33.4, -30, 14.6), (-101, -96.4, -30.4, -26, 15.6)]:
        s.box(x0, x1, y0, y1, 12.5, z, STEEL, "c5cac8")

    # Atrium roof, folding down at both ends between the ballroom and the bar.
    def atrium(x, y):
        return rise(x, y)-.35
    def fold(x, y):
        return 12.6-.44*(y-3.4)
    body = [(-91.5, 3.4), (-91.5, -26.5), (-83.7, -26.5), (-76.6, -5), (-73.9, 3.4)]
    lights = [[(-90.4, -6), (-90.4, -2.6), (-79.5, -2.6), (-79.5, -6)],
              [(-90.4, -15), (-90.4, -11.6), (-82.5, -11.6), (-82.5, -15)]]
    s.roof(body, atrium, MEMBRANE, lights)
    for r in lights:
        s.roof(r, lambda x, y: atrium(x, y)-.05, glass("5d8a8f"))
        if s.detail:
            x0, x1 = r[0][0], r[2][0]
            for i in range(1, 6):
                x = x0+(x1-x0)*i/6
                m.beam(s.p(x, r[0][1], atrium(x, r[0][1])+.06), s.p(x, r[1][1], atrium(x, r[1][1])+.06), .07, WHITE, 4)
    tip = [(-91.5, -26.5), (-91.5, -41), (-88.4, -41), (-83.7, -26.5)]
    s.roof(tip, lambda x, y: 16.5+(y+26.5)*.245, MEMBRANE)
    s.quad((-91.5, -41, BASE), (-88.2, -41, BASE), (-88.2, -41, 13), (-91.5, -41, 13), STUCCO)
    glazing(s, (-91.4, -41), (-88.4, -41), 4.3, 12.4, 1.5, 4)
    wedge = [(-91.7, 20), (-91.7, 3.4), (-83.8, 3.4)]
    s.roof(wedge, fold, standing_seam("e6e2d6"))
    s.quad((-83.8, 3.4, 11.4), (-91.7, 20, 4.1), (-91.7, 20, 5.3), (-83.8, 3.4, 12.6), STUCCO)
    s.quad((-83.8, 3.4, 11.4), (-91.7, 3.4, 11.4), (-91.7, 20, 4.1), (-91.7, 20, 4.1), SOFFIT)
    s.quad((-73.9, 3.4, BASE), (-91.6, 3.4, BASE), (-91.6, 3.4, 12.7), (-73.9, 3.4, 12.7), "6d746d")
    glazing(s, (-73.9, 3.4), (-91.6, 3.4), -.6, 12.3, 1.7, 5)
    # Raised north entrance, its white balustrade and open stair.
    s.box(-88.6, -74.4, 3.5, 5.8, 3.75, 4.15, STUCCO, "cbc7bb")
    s.box(-85.4, -74.4, 5.7, 5.85, 4.15, 5.25, WHITE)
    for x in (-75.4, -84.8):
        m.column(x-AX, 5.2-AY, BASE-AZ, .32, 3.75-BASE, "bfc0b8", 8)
    flight(s, (-85.6, 13), (-88.5, 13), (-88.5, 5.8), (-85.6, 5.8), -.2, 4.15, 22, "a9a79e")
    if s.detail:
        for x in (-85.6, -88.5):
            m.beam(s.p(x, 13, .8), s.p(x, 5.8, 5.15), .06, STEEL, 4)

    # Long tapering bar, with its roof well behind the north parapet.
    deck = [(-71, 4.6), (-74.6, -5), (-81.2, -25.6), (-72.8, -25.6), (-65.9, -5), (-62.6, 4.6)]
    s.roof(BAR, bar_roof, MEMBRANE, [deck])
    s.well(deck, 16.9, bar_roof)
    for x, y, w, d, z in [(-68.4, -.4, 3.5, 5.6, 20.2), (-71.6, -9.2, 4, 6, 20.3), (-74.8, -17.6, 4.4, 5.4, 20.1),
                          (-76.6, -23, 4, 2.6, 19.2)]:
        m.box(x-AX, y-AY, 16.9-AZ, w, d, z-16.9, STEEL, -.31, "c5cac8", False)
    # Bar walls. Both ends oversail a glazed ground floor.
    west_edge = [(-72.5, 7.3), (-76.6, -5), (-83.6, -26.5), (-98.1, -70.9)]
    for i, (a, b) in enumerate(zip(west_edge, west_edge[1:])):
        z0 = 4.2
        s.quad((*a, z0), (*b, z0), (*b, bar_roof(*b)), (*a, bar_roof(*a)), STUCCO)
    east_edge = [(-86, -70.6), (-75.6, -41.3), (-70.6, -26.3), (-63.7, -5), (-59.6, 7.8)]
    for i, (a, b) in enumerate(zip(east_edge, east_edge[1:])):
        s.quad((*a, 4.2), (*b, 4.2), (*b, bar_roof(*b)), (*a, bar_roof(*a)), STUCCO)
    under = [(-73.4, 4.6), (-76.8, -5), (-83.8, -26.5), (-97, -67.6), (-85.2, -67.6), (-75.8, -41.3), (-70.8, -26.3), (-61, 4.6)]
    s.block(under, BASE, 4.2, "6d746d", cap=False)
    glazing(s, (-61, 4.6), (-73.4, 4.6), -.9, 4.1, 1.7, 2)
    glazing(s, (-97, -67.6), (-85.2, -67.6), -1.6, 4.1, 1.7, 2)
    glazing(s, (-83.8, -26.5), (-97, -67.6), 1.6, 4.1, 2.2, 1)
    for x, y in [(-61.5, 6.9), (-71.6, 6.6), (-96.6, -70), (-87.3, -69.9)]:
        m.column(x-AX, y-AY, BASE-AZ, .36, 4.2-BASE, "bfc0b8", 8)

    def shelf(a, b, items):
        """Projecting window boxes on a glass end wall. (from, to, z, top)"""
        w = s.wall(a, b)
        for t0, t1, z, top in items:
            c, wide = w.length*(t0+t1)/2, w.length*(t1-t0)
            w.panel(c, z-AZ, wide, top-z, DARK, 1.35)
            for q in (z-.12, top):
                w.box(c, q-AZ, wide+.3, 1.5, .16, STEEL, .75)
            for q in (c-wide/2, c+wide/2):
                w.box(q, z-AZ, .16, 1.5, top-z, STEEL, .75)

    def north_end(a, b, z, top):
        glazing(s, a, b, z, top, 1.35, 7)
        shelf(a, b, [(.02, .62, 6.2, 9.8)])
        w = s.wall(a, b)
        w.box(w.length*.34, 10.2-AZ, .3, 1.7, top-10.4, STEEL, .85)

    def south_end(a, b, z, top):
        glazing(s, a, b, z, top, 1.35, 6)
        shelf(a, b, [(.04, .4, 11.6, 15.5), (.45, .98, 6.6, 9.2)])
    portal(s, (-59.6, 7.8), (-72.5, 7.3), (-.7, -2.8), 4.2, (22.5, 22.5), north_end)
    portal(s, (-98.1, -70.9), (-86, -70.6), (.95, 2.8), 4.2, (bar_roof(0, -70.9), bar_roof(0, -70.6)), south_end)

    # The second bar is lower, with a parapet around a flat roof.
    top = lambda x, y: 17.9
    inner = [(-59.75, 4), (-63.7, -5), (-70.6, -26.3), (-75.5, -41), (-63.8, -41.1), (-62.4, -51.5), (-51.05, -51)]
    s.roof(inner, lambda x, y: 17.1, MEMBRANE)
    for i, (p, q, u, v) in enumerate([((-59.6, 7.4), (-50.4, -51.6), (-51.05, -51), (-59.75, 4)),
                                      ((-50.4, -51.6), (-63, -52.1), (-62.4, -51.5), (-51.05, -51)),
                                      ((-63, -52.1), (-64.4, -41.5), (-63.8, -41.1), (-62.4, -51.5)),
                                      ((-64.4, -41.5), (-75.6, -41.3), (-75.5, -41), (-63.8, -41.1))]):
        s.roof([p, q, u, v], top, STUCCO)
        s.quad((*v, 17.1), (*u, 17.1), (*u, 17.9), (*v, 17.9), SOFFIT)
    s.block([(-63.4, -4), (-67.4, -17), (-61.3, -17)], 17.1, 19.4, STUCCO)
    s.quad((-50.4, -51.6, 2.6), (-59.6, 7.4, 2.6), (-59.6, 7.4, 17.9), (-50.4, -51.6, 17.9), STUCCO)
    s.quad((-64.4, -41.5, 2.6), (-63, -52.1, 2.6), (-63, -52.1, 17.9), (-64.4, -41.5, 17.9), STUCCO)
    s.quad((-75.6, -41.3, BASE), (-64.4, -41.5, BASE), (-64.4, -41.5, 17.9), (-75.6, -41.3, 17.9), STUCCO)
    glazing(s, (-75.6, -41.3), (-64.4, -41.5), -.3, 17, 1.6, 7)
    s.block([(-60.2, 4.5), (-64.2, -41.5), (-63.2, -49.2), (-51.4, -48.8)], BASE, 2.6, "6d746d", cap=False)
    glazing(s, (-63.2, -49.2), (-51.4, -48.8), -.4, 2.5, 1.9, 1)
    glazing(s, (-51.4, -48.8), (-60.2, 4.5), -2.6, 2.5, 2.4, 1)
    for x, y in [(-62, -51.2), (-51.6, -50.8), (-54.2, -26), (-57.4, -6)]:
        m.column(x-AX, y-AY, BASE-AZ, .36, 2.6-BASE, "b7c3b8", 8)

    def grove(a, b, z, top):
        """Glass with pale fritted panes, in an original staggered rhythm."""
        glazing(s, a, b, z, top, 1.4, 6)
        w = s.wall(a, b)
        n, rows = 8, 6
        for j in range(rows):
            for i in range(n):
                if (i*3+j*5+i*j) % 7 in (0, 2, 5):
                    w.panel(w.length*(i+.5)/n, z+(top-z)*(j+.12)/rows-AZ, w.length/n*.86,
                            (top-z)/rows*.8, glass("b9cfc6"), .13)
        for t, q, wide in [(.3, 5.6, .5), (.72, 8.2, .5), (.5, 10.2, .9), (.62, 14.2, .55), (.25, 13.2, .3)]:
            w.box(w.length*t, q-AZ, w.length*wide, 1.1, .16, SHADE, .6)
    portal(s, (-63, -52.1), (-50.4, -51.6), (-.35, 2.4), 2.6, (17.9, 17.9), grove)

    # Solid cafe block beside the south stair, above a dark glass storefront.
    s.block(LOW, 3.3, 12.7, STUCCO, bottom=True)
    foot = [(-76.6, -43.5), (-84.4, -68), (-78.9, -67.8), (-71.2, -43.4)]
    s.block(foot, BASE, 3.3, "6d746d", cap=False)
    glazing(s, foot[1], foot[2], -1.4, 3.2, 1.7, 1)
    glazing(s, foot[2], foot[3], -1.1, 3.2, 2.3, 1)
    for x, y in [(-79.2, -68.2), (-84, -68.5)]:
        m.column(x-AX, y-AY, BASE-AZ, .34, 3.3-BASE, "9fb1a8", 8)

    # Slot windows scatter over the plaster in two loose families.
    slots(s, LOW[2], LOW[3], [(.12, 9.6, 3, .85, 1), (.29, 9.4, 2.9, .85, 0), (.45, 9.3, 2.8, .8, 0),
                              (.6, 9.1, 2.5, .8, 1), (.76, 9, 2.8, .8, 0), (.91, 8.9, 2.6, .8, 0),
                              (.09, 5.3, 2.5, 2.7, 0), (.33, 7.2, 2.9, .4, 0), (.27, 5.2, 2, .4, 0),
                              (.55, 7, 2.8, .4, 0), (.71, 5.3, 2.4, .4, 1), (.88, 6.7, 2.4, .4, 0)])
    slots(s, LOW[1], LOW[2], [(.5, 9.5, 3.4, .95, 1), (.4, 5.2, 2.2, .45, 0)])
    slots(s, west_edge[0], west_edge[1], [(.55, 18.2, 3.2, .5, 0), (.38, 17.1, 2.6, .5, 0)])
    slots(s, west_edge[1], west_edge[2], [(.1, 17.7, 3.2, .5, 1)])
    slots(s, west_edge[2], west_edge[3], [(.12, 18.4, 3, .5, 0), (.35, 14.6, 3, .5, 1), (.52, 11.4, 3.2, .6, 0),
                                         (.66, 13.6, 2.7, .5, 0), (.8, 9.7, 3.4, .6, 1), (.9, 13, 2.5, .5, 0)])
    e = []
    for j, z in enumerate((5.2, 8.4, 11.3, 14.2)):
        for i in range(11):
            k = (i*7+j*5) % 11
            if k in (2, 8):
                continue
            e.append(((i+.5+(j % 2)*.24)/11.4, z+(.8 if k % 3 == 0 else 0), 1.7+(k % 4)*.55, .6, k in (1, 6)))
    slots(s, TAIL[6], TAIL[0], e)
    slots(s, (-64.4, -41.5), (-63, -52.1), [(.5, 12.6, 2.6, .6, 0), (.4, 8, 2.4, .6, 1)])
    slots(s, BALLROOM[1], BALLROOM[2], [(.2, 5.6, 2.8, .6, 0), (.44, 9.2, 3, .6, 1), (.7, 6.8, 2.6, .6, 0)])
    slots(s, BALLROOM[3], BALLROOM[4], [(.56, 9.4, 3, .6, 1), (.72, 13.4, 3.4, .6, 0), (.88, 10.7, 2.6, .6, 0)])
    if s.detail:
        # Fine panel joints on the broad plaster walls.
        for a, b, f, z0, step in [((-119.4, -23), (-121.3, -41.3), rise, 13, 4.6),
                                  (west_edge[2], west_edge[3], bar_roof, 4.4, 5.1),
                                  (TAIL[6], TAIL[0], top, 2.8, 5.4), (LOW[2], LOW[3], lambda x, y: 12.7, 3.4, 4.6),
                                  (BALLROOM[3], BALLROOM[4], rise, 8.6, 5)]:
            w = s.wall(a, b)
            n = round(w.length/step)
            for i in range(1, n):
                x, y = a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n
                w.panel(w.length*i/n, z0-AZ, .07, f(x, y)-z0-.1, "bdb5a1", .03)


def grand_stair(s):
    """The west service roof and the public steps climbing to the food court."""
    m = s.m
    flank = [(-126.3, -41.3), (-126.3, -78), (-116.9, -78), (-106.3, -41.3)]
    inner = [(-125.7, -41.3), (-125.7, -77.4), (-117.5, -77.4), (-106.9, -41.3)]
    lip = lambda x, y: 11.4
    s.skirt(flank, BASE, lip, TRAVERTINE, skip=(3,))
    s.roof([flank[0], flank[1], flank[2], flank[3], inner[3], inner[2], inner[1], inner[0]], lip, PALE)
    s.skirt([inner[0], inner[1], inner[2], inner[3]], 8.05, lip, TRAVERTINE, True, skip=(3,))
    s.roof(inner, lambda x, y: 8.05, "cfcabd")
    s.block([(-128.8, -60.6), (-128.8, -78), (-126.3, -78), (-126.3, -60.6)], BASE, 11.1, TRAVERTINE)
    for x0, x1, y0, y1, z in [(-123, -117.4, -56.4, -51, 10.8), (-123, -118.4, -63.6, -58, 10.6),
                              (-123.4, -119, -70, -65.4, 10.8), (-114.2, -112.8, -53, -49.6, 10)]:
        s.box(x0, x1, y0, y1, 8.05, z, STEEL, "c5cac8")
    stone = "d6c9ae"
    a, b = (-114, -69), (-97.6, -69)
    c, d = (-93.2, -55.6), (-110.4, -55.6)
    s.block([d, c, (-88.6, -41.3), (-106.3, -41.3)], BASE, 4.1, TRAVERTINE, stone)
    flight(s, a, b, c, d, -.2, 4.1, 26, stone)
    glazing(s, (-106, -41.3), (-91.8, -41.3), 4.2, 8, 1.6, 2)
    if s.detail:
        for t in (.2, .5, .8):
            p = (a[0]+(b[0]-a[0])*t, a[1])
            q = (d[0]+(c[0]-d[0])*t, d[1])
            m.beam(s.p(p[0]+(q[0]-p[0])*.12, p[1]+(q[1]-p[1])*.12, 1.3), s.p(*q, 5.1), .05, STEEL, 4)
            for k in (.12, .56, 1):
                x, y, z = p[0]+(q[0]-p[0])*k, p[1]+(q[1]-p[1])*k, -.2+4.3*k
                m.beam(s.p(x, y, z), s.p(x, y, z+1), .045, STEEL, 4)
    for i, (x, y) in enumerate([(-104, -47), (-99, -50.4), (-94.6, -47)]):
        if s.detail:
            cafe(m, x-AX, y-AY, 4.12-AZ, "3a72b5", i)
        else:
            m.column(x-AX, y-AY, 6.2-AZ, 1.6, .5, "3a72b5", 6, .3)
    m.light(-101-AX, -49-AY, 7-AZ, 10, "ffd09a")


def build(m):
    s = Site(m)
    west(s)
    plaza(s)
    east(s)
    grand_stair(s)
    for x, y, z, r in [(-103, 26, 2.5, 10), (-80, 9, 3, 9), (-66, 10.5, 2, 8), (-91, -74, 1.5, 8), (-57, -55, 1, 9)]:
        m.light(x-AX, y-AY, z-AZ, r, "ffcf96")
