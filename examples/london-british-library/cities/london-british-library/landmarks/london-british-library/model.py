"""The British Library at St Pancras. Original massing on two surveyed grid lines.

The west reading rooms and entrance follow Euston Road. The east wing follows
Midland Road. Heights are estimates around one published parapet level.
"""
from math import atan2, cos, hypot, pi, sin, tau
from art import brick, glass, leaf, metal, pavers, shingle, turf, warm, washed

# OS OpenMap Local C425FF00-BB01-4504-BC6C-471C34CF0ECC, less the separate
# Conservation Centre at the north. Metres from PLACE["at"], counterclockwise.
FOOT = [(-33.82, -65.45), (29.78, -25.39), (43.19, -102.17), (75.87, -80.86),
        (46.79, 86.68), (31.37, 84.06), (29.57, 94.48), (19.08, 92.66),
        (19.88, 88.11), (12.23, 83.02), (9.78, 86.9), (1.59, 81.73),
        (-35.49, 60.52), (-90.8, 25.72)]
# OS OpenMap Local 536536CF-72EB-4436-8E32-1619FE300366, the entrance portico.
GATE = [(2.28, -120.49), (5.7, -125.83), (19.07, -117.37), (15.66, -112.03)]

PLACE = dict(name="British Library", at=[-0.1276, 51.5299], angle=0,
             group="attraction", view=[8, -18, 13, 17.25, 58, 14], detail=150,
             replace=[[list(p) for p in FOOT], [list(p) for p in GATE]],
             lot=dict(surface="plaza", ground=[
                 [-92.3, 26.1], [-34.7, -66.0], [5.4, -127.3], [77.1, -81.4],
                 [47.7, 87.9], [32.3, 85.3], [30.5, 95.8], [17.8, 93.6],
                 [18.7, 88.6], [12.6, 84.6], [10.1, 88.4], [1.0, 82.6], [-36, 61.5]]))

BRICK = brick("b0603f")
SHADE = brick("964d35")
RED = metal("8f2b2f")
DEEP = metal("5d2225")
SLATE = shingle("63636b")
GREEN = metal("42675f")
DECK = "7d7a75"
TERRACE = "a06750"
PAVE = pavers("b1705a")
STONE = "d9cdb5"
PANE = glass("32414b")
LAMP = warm("a99872")
STEEL = metal("7f8587")
BAY = 7.8          # published structural grid


class Frame:
    """A local grid. u runs along the angle, v lies to its left."""
    def __init__(self, m, origin, angle):
        self.m, self.o, self.a = m, origin, angle
        self.c, self.s = cos(angle), sin(angle)

    def p(self, u, v):
        return (self.o[0]+u*self.c-v*self.s, self.o[1]+u*self.s+v*self.c)

    def ring(self, *points):
        return [self.p(*q) for q in points]

    def rect(self, u0, u1, v0, v1):
        return self.ring((u0, v0), (u1, v0), (u1, v1), (u0, v1))

    def block(self, u0, u1, v0, v1, z, top, tint=BRICK, cap=DECK, coping=True):
        ring = self.rect(u0, u1, v0, v1)
        self.m.prism(ring, z, top, tint, cap=cap)
        if coping:
            parapet(self.m, ring, top)
        return self.m.walls(ring)

    def shed(self, low, high, z0, z1, base, face=BRICK, tint=SLATE):
        """One slate slope over brick ends. low runs left to right seen from
        the eave. high continues around, so all four points are in order."""
        a, b = (self.p(*q) for q in low)
        c, d = (self.p(*q) for q in high)
        m = self.m
        m.quad((*a, z0), (*b, z0), (*c, z1), (*d, z1), tint)
        m.quad((*a, base), (*b, base), (*b, z0), (*a, z0), face)
        m.quad((*b, base), (*c, base), (*c, z1), (*b, z0), BRICK)
        m.quad((*c, base), (*d, base), (*d, z1), (*c, z1), BRICK)
        m.quad((*d, base), (*a, base), (*a, z0), (*d, z1), BRICK)
        for p, q in (((*a, z0+.12), (*d, z1+.12)), ((*b, z0+.12), (*c, z1+.12)),
                     ((*d, z1+.12), (*c, z1+.12))):
            m.beam(p, q, .3, RED, 4 if m.detail else 3)
        return m.wall(a, b)


def parapet(m, ring, z):
    """A thin red coping that stands just proud of the wall."""
    for w in m.walls(ring):
        w.box(w.length/2, z-.35, w.length+.24, .5, .6, RED, -.1)


def occupied(*key):
    n = 17
    for k in key:
        n = (n*31+int(k)*7+11) % 9973
    return n % 100 < 21


def strip(m, w, z, h, seed, s0=0, s1=None, shade=GREEN, reach=1.1, step=BAY/2):
    """A long dark window band, a few occupied rooms and its sun shade."""
    s1 = w.length if s1 is None else s1
    w.panel((s0+s1)/2, z, s1-s0-.7, h, PANE, .06)
    n = max(1, round((s1-s0)/step))
    d = (s1-s0)/n
    for i in range(n):
        s = s0+(i+.5)*d
        if occupied(seed, i, round(z)):
            w.panel(s, z+.12, min(d-.5, 2.5), h-.24, LAMP, .11)
        if m.detail and i:
            w.box(s-d/2, z, .3, .16, h, RED, .1)
    if shade:
        a, b, c, d = (w.pt(s0-.3, z+h+.75, .05), w.pt(s0-.3, z+h+.05, reach),
                      w.pt(s1+.3, z+h+.05, reach), w.pt(s1+.3, z+h+.75, .05))
        m.quad(a, b, c, d, shade)
        w.panel((s0+s1)/2, z+h-.22, s1-s0+.6, .29, shade, reach)
        if m.detail:
            m.quad(w.pt(s0-.3, z+h-.2, .05), w.pt(s1+.3, z+h-.2, .05),
                   w.pt(s1+.3, z+h-.2, reach), w.pt(s0-.3, z+h-.2, reach), DEEP)


def arcade(m, w, s0, s1, top, dark=False):
    """Clad columns under the overhang, on the published bay."""
    n = max(1, round((s1-s0)/BAY))
    for i in range(n+1):
        x, y = w.xy(s0+(s1-s0)*i/n, -.75)
        m.column(x, y, 0, .46, top, DEEP if dark and i % 2 else RED, 10 if m.detail else 4, cap=False)


def inset(ring, d):
    out = []
    for (a, b), (x, y), (c, e) in zip(ring[-1:]+ring[:-1], ring, ring[1:]+ring[:1]):
        l, k = hypot(x-a, y-b), hypot(c-x, e-y)
        n, q = (-(y-b)/l, (x-a)/l), (-(e-y)/k, (c-x)/k)
        f = d/(1+n[0]*q[0]+n[1]*q[1])
        out.append((x+f*(n[0]+q[0]), y+f*(n[1]+q[1])))
    return out


def rooflight(m, f, u, v, z, r):
    ring = f.rect(u-r, u+r, v-r, v+r)
    m.prism(ring, z, z+.5, STEEL, cap=False)
    m.prism(ring, z+.5, z+r*.62, "b9c4c7", roof=f.rect(u-.2, u+.2, v-.2, v+.2))


def podium(m):
    m.prism(inset(FOOT, 2.2), 0, 3.9, DEEP, cap=False)
    m.prism(FOOT, 3.8, 7, BRICK, cap=TERRACE, bottom=m.detail)
    for w in m.walls(FOOT):
        if w.length > 12:
            w.panel(w.length/2, 3.8, w.length, .75, RED, .07)


def west(m, f):
    """Two stepped slate ranges with a raised flat-roofed block between."""
    depth = 107.4
    # Front range. The brick storey carries a deep red eave.
    m.prism(f.rect(0, 47, 0, 60), 7, 11, BRICK, cap=False)
    m.prism(f.ring((0, 60), (48, 60), (65.5, depth), (0, depth)), 7, 11, BRICK, cap=False)
    m.cap(f.ring((12, 12), (47, 12), (47, 60), (48, 60), (62, 96), (12, 96)), 16, DECK)
    o = 1.15
    for ring in ([(-o, -o), (47, -o), (47, 13), (13, 13)],
                 [(-o, depth+o), (-o, -o), (13, 13), (13, depth-13)],
                 [(66, depth+o), (-o, depth+o), (13, depth-13), (61, depth-13)]):
        pts = f.ring(*ring)
        m.quad(*[(*p, z) for p, z in zip(pts, (11, 11, 16, 16))], SLATE)
        m.wall(pts[0], pts[1]).panel(m.wall(pts[0], pts[1]).length/2, 10.45, m.wall(pts[0], pts[1]).length, .62, RED, .02)
        if m.detail:
            m.quad((*pts[0], 10.45), (*pts[1], 10.45), *[(*p, 10.45) for p in
                   (((pts[1][0]+pts[2][0]*.09)/1.09, (pts[1][1]+pts[2][1]*.09)/1.09),
                    ((pts[0][0]+pts[3][0]*.09)/1.09, (pts[0][1]+pts[3][1]*.09)/1.09))], DEEP)
    a, b = f.ring((47, -o), (47, 13))
    m.quad((*a, 7), (*b, 7), (*b, 16), (*a, 11), BRICK)
    m.beam((*a, 11.15), (*b, 16.15), .3, RED, 4)
    a, b = f.ring((66, depth+o), (61, depth-13))
    m.quad((*b, 7), (*a, 7), (*a, 11), (*b, 16), BRICK)
    # Clerestory walls below the upper roofs.
    m.prism(f.rect(13, 47, 13, 47), 16, 17.5, BRICK, cap=DECK)
    m.prism(f.rect(13, 61, 72, depth-13), 16, 17.5, BRICK, cap=DECK)
    for w, seed in ((m.wall(f.p(13, 13), f.p(47, 13)), 3), (m.wall(f.p(13, 47), f.p(13, 13)), 4),
                    (m.wall(f.p(13, depth-13), f.p(13, 72)), 5), (m.wall(f.p(61, depth-13), f.p(13, depth-13)), 6)):
        strip(m, w, 16.25, .85, seed, shade=None, step=BAY)
    f.shed(((18, 13.3), (47, 13.3)), ((47, 28), (18, 28)), 17.5, 22.6, 16.2)
    f.shed(((13.3, 47), (13.3, 29)), ((26, 29), (26, 47)), 17.5, 21.4, 16.2)
    f.shed(((13.3, depth-15), (13.3, 72)), ((27, 72), (27, depth-15)), 17.5, 22.6, 16.2)
    f.shed(((58, depth-13.3), (28, depth-13.3)), ((28, 82), (58, 82)), 17.5, 21.4, 16.2)
    rooflight(m, f, 37.5, 37.5, 17.5, 4.3)
    rooflight(m, f, 42, 77, 17.5, 3.5)
    # Raised plant and stack block, and the brick stair on Ossulston Street.
    f.block(12, 53, 47, 72, 16, 26.6)
    f.block(18, 46, 52, 67, 26.6, 28, SHADE, coping=m.detail)
    f.block(-.7, 5.6, 49, 56, 7, 15.4)
    if m.detail:
        for u in (22, 29, 36, 42):
            f.block(u-1.6, u+1.6, 57, 62, 28, 28.9, STEEL, STEEL, False)
    front = m.wall(f.p(0, 0), f.p(47, 0))
    side = m.wall(f.p(0, depth), f.p(0, 0))
    back = m.wall(f.p(65.5, depth), f.p(0, depth))
    arcade(m, front, .8, 46.2, 3.9)
    arcade(m, side, .8, depth-.8, 3.9)
    arcade(m, back, .8, 64, 3.9)
    strip(m, side, 8.55, 1.15, 14, 2, 49, None)
    strip(m, side, 8.55, 1.15, 15, 60, depth-2, None)
    strip(m, back, 8.55, 1.15, 16, 2, 63, None)
    if m.detail:
        for w in (front, side):
            for i in range(1, int(w.length/BAY)+1):
                w.panel(i*BAY, 4.6, .13, 5.8, SHADE, .05)
        # Paired blank roundels on each exhibition bay.
        for i in range(12):
            disc(m, front, 1.95+i*3.9, 8.5, .62, RED, .1, 12)
            disc(m, front, 1.95+i*3.9, 8.5, .36, STEEL, .14, 10)
    # Radial brick escape stair on the rear elevation.
    x, y = f.p(20, depth+1.2)
    m.column(x, y, 0, 2.7, 13.4, BRICK, 18 if m.detail else 8, cap=SLATE)


def disc(m, w, s, z, r, tint, out, n):
    pts = [w.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for i in range(1, n-1):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def entrance(m, f):
    """Three slate roofs climb from the forecourt to the clock tower."""
    def end(v):          # west face of the angled east wing, plus an overlap
        return 77.2+.414*v
    for i, (v0, v1, z0, z1, base) in enumerate(((1.2, 13, 7.6, 12.2, 6.9),
                                               (13, 28, 14, 19.7, 6.9),
                                               (28, 44.5, 21.4, 27, 6.9))):
        w = f.shed(((47.2, v0), (end(v0), v0)), ((end(v1), v1), (47.2, v1)), z0, z1, base)
        if i:
            strip(m, w, z0-1.55, 1.15, 20+i, 0, w.length-2, STEEL, .8)
        else:
            w.panel(w.length/2, z0-.55, w.length, .7, RED, .3)
    # Front doors, the thin canopy, and a warm hall behind them.
    w = m.wall(f.p(47, 0), f.p(74.6, 0))
    w.panel(14, .1, 23, 3.6, PANE, -1.9)
    for i in range(9):
        if i in (1, 3, 4, 6):
            w.panel(3.8+i*2.55, .3, 1.7, 2.8, LAMP, -1.83)
        if m.detail:
            w.box(2.5+i*2.55, .1, .18, .2, 3.6, STEEL, -1.8)
    w.box(14.5, 4.25, 19, 5, .42, STEEL, 1.3)
    m.light(*w.xy(14, 2), 3.2, 11, "ffd49a")
    arcade(m, w, 1.5, 26.5, 4)
    # Atrium, King's Library and staff restaurant roofs step down behind.
    f.block(53, 89, 44.5, 60, 7, 20.6)
    walls = f.block(56, 92, 60, 74, 7, 16.2)
    strip(m, walls[2], 11.9, 2.1, 31, 1, 34, STEEL)
    walls = f.block(66, 96, 74, 86, 7, 11.4, cap=TERRACE)
    strip(m, walls[2], 7.9, 2.1, 32, 1, 28, STEEL)
    rooflight(m, f, 66, 52, 20.6, 3.1)


def east(m, f):
    """Six storeys on Midland Road, with green shades around a stepped deck."""
    width = 35.75
    street = m.wall(f.p(0, 0), f.p(170, 0))
    # Conference centre. Its roof rises toward Euston Road.
    ring = f.ring((0, 0), (23, 0), (23, width), (-15.3, width))
    z = (14.6, 11, 11, 14.6)
    for i in range(4):
        a, b = ring[i], ring[(i+1) % 4]
        m.quad((*a, 7), (*b, 7), (*b, z[(i+1) % 4]), (*a, z[i]), BRICK)
        m.beam((*a, z[i]+.05), (*b, z[(i+1) % 4]+.05), .32, RED, 4)
    m.quad(*[(*p, h-.5) for p, h in zip(ring, z)], DECK)
    if m.detail:
        for t, s in ((8, 9), (8, 18), (8, 27)):
            m.box(*f.p(t, s), 12.4, 1, 6.5, .75, STEEL, f.a)
    # The long brick base and lower terrace.
    f.block(23, 169.9, 0, width, 7, 10.4)
    euston = m.wall(f.p(-15.3, width), f.p(0, 0))
    corner = euston.length
    for z0 in (5.4, 9.1):
        strip(m, euston, z0, 1.25, 41+z0, corner-13, corner-.4)
        strip(m, street, z0, 1.25, 42+z0, .4, 11)
    # A blank sign panel, with no lettering.
    euston.box(8, 6.2, 3, .3, 5.8, washed("d8ad45"), .25)
    # Two green tiers, each with two shades.
    tiers = [(32, 165, 1, 33.8, 10.4, 14.3), (41, 150, 1, 31.8, 14.3, 18.4),
             (78, 146, 1.5, 31, 18.4, 22.5), (85, 143, 2.5, 30, 22.5, 26.4)]
    for i, (t0, t1, s0, s1, lo, hi) in enumerate(tiers):
        walls = f.block(t0, t1, s0, s1, lo, hi)
        rows = 2 if i < 2 else 1
        for r in range(rows):
            zz = lo+.35+r*1.98
            h = .95 if rows == 2 else 1.5
            strip(m, walls[0], zz, h, 50+i*4+r, 0, None, GREEN, 1.2)
            strip(m, walls[3], zz, h, 70+i*4+r, 0, None, GREEN, 1.2)
            # The entrance roofs meet the west face north of this point.
            strip(m, walls[2], zz, h, 90+i*4+r, max(0, t1-(72 if i < 2 else 90)),
                  None, GREEN, 1.2)
    # Upper reading room, brick with one pitched slate roof.
    m.prism(f.rect(92, 138, 5, 29), 26.4, 31.4, BRICK, cap=DECK)
    f.shed(((92, 29), (92, 5)), ((108, 5), (108, 29)), 31.4, 37, 26.4)
    f.block(108, 138, 5, 29, 31.4, 33.2)
    f.block(114, 131, 10, 24, 33.2, 35.2, SHADE, STEEL, m.detail)
    strip(m, m.wall(f.p(92, 5), f.p(138, 5)), 27.6, 1.4, 131, shade=GREEN)
    # Stepped north end.
    f.block(150, 161, 4, 26, 14.3, 18.6)
    f.block(143, 150, 6, 24, 18.4, 23)
    # Midland Road colonnade, granite plinth, and pointed stair oriel.
    arcade(m, street, 1, 169, 3.9, True)
    if m.detail:
        street.box(85, 0, 168, .35, .85, "777478", -.5)
    a, b, c = f.ring((74, .2), (78, -1.9), (82, .2))
    m.quad((*a, 5), (*b, 5), (*b, 20.5), (*a, 20.5), PANE)
    m.quad((*b, 5), (*c, 5), (*c, 20.5), (*b, 20.5), PANE)
    m.tri((*a, 20.5), (*b, 20.5), (*c, 20.5), RED)
    if m.detail:
        for z0 in (8, 11, 14, 17):
            m.beam((*a, z0), (*b, z0), .12, RED, 4)
            m.beam((*b, z0), (*c, z0), .12, RED, 4)
    # Forecourt face: red posts, vertical joints and one round window.
    court = m.wall(f.p(62, width), f.p(-15.3, width))
    arcade(m, court, 1, 76, 3.9)
    if m.detail:
        for i in range(1, 10):
            court.panel(i*BAY, 4.6, .13, 5.7, SHADE, .05)
        disc(m, court, 62, 8.4, 1.35, STEEL, .09, 24)
    disc(m, court, 62, 8.4, 1.1, PANE, .13, 18 if m.detail else 8)
    # Level 4 service enclosure and gridded walkway on the broad roof.
    if m.detail:
        f.block(47, 50, 13, 17, 18.4, 19.2, STEEL, STEEL, False)
        for s in (12.5, 17.5):
            m.rail([(*f.p(46.5, s), 20.3), (*f.p(50.5, s), 20.3)], .06, STEEL, 4)
            for t in (46.5, 50.5):
                m.beam((*f.p(t, s), 18.4), (*f.p(t, s), 20.3), .06, STEEL, 4)


def tower(m, f):
    """Service shafts carried up as a clock tower, stepped in red metal."""
    t, s = 95, 39
    f.block(t-3.3, t+3.3, s-3.3, s+3.3, 0, 36.6, coping=False)
    f.block(t-3.05, t+3.05, s-3.05, s+3.05, 36.6, 37.4, RED, RED, False)
    f.block(t-3.3, t+3.3, s-3.3, s+1.2, 37.4, 41, RED, RED, False)
    f.block(t-1, t+3.3, s-3.3, s+1.2, 41, 43, RED, RED, False)
    w = m.wall(f.p(t-3.3, s+3.3), f.p(t-3.3, s-3.3))
    disc(m, w, 3.3, 33.2, 1.75, STEEL, .1, 28 if m.detail else 10)
    disc(m, w, 3.3, 33.2, 1.5, washed("f4e4be"), .15, 28 if m.detail else 10)
    for a, l in ((2.05, .85), (.9, 1.25)):
        m.beam(w.pt(3.3, 33.2, .22), w.pt(3.3+l*sin(a), 33.2+l*cos(a), .22), .1, "2f3036", 4)
    if m.detail:
        for i in range(12):
            a = i*tau/12
            m.beam(w.pt(3.3+1.15*sin(a), 33.2+1.15*cos(a), .2),
                   w.pt(3.3+1.38*sin(a), 33.2+1.38*cos(a), .2), .05, "2f3036", 4)


def forecourt(m, w, e):
    """Brick paviours in a pale stone grid, a round garden, and the portico."""
    m.prism([(-33.3, -65.1), (4.7, -125.6), (43.6, -101.3), (29.9, -23.2)], .02, .07, PAVE)
    # Stone lines stop at the angled wing and the street wall.
    c = .414
    def right(v):        # east end of a row in the west grid
        return 74.6+c*v
    rows = range(1, 9 if m.detail else 9, 1 if m.detail else 2)
    for i in rows:
        v = -i*BAY+2
        r = right(v)-1
        m.quad(*[(*w.p(u, q), .1) for u, q in ((1.5, v-.3), (r, v-.3), (r, v+.3), (1.5, v+.3))], STONE)
    for i in range(1, 9, 1 if m.detail else 2):
        u = i*BAY
        end = max(-69, (u-73.6)/c) if u > 46 else -69
        m.quad(*[(*w.p(q, v), .1) for q, v in ((u-.3, end), (u+.3, end), (u+.3, -1), (u-.3, -1))], STONE)
    # Rotunda garden. The adjoining sculptures are left out.
    x, y = w.p(33, -50)
    m.column(x, y, .1, 8.6, .55, brick("a0563d"), 28 if m.detail else 12, cap=turf("6d8a4d"))
    m.column(x, y, .65, 5.4, .05, STONE, 28 if m.detail else 12)
    m.column(x, y, .7, 4.7, .04, PAVE, 28 if m.detail else 12)
    if m.detail:
        for i in range(8):
            q = i*tau/8+.2
            m.box(x+7.9*cos(q), y+7.9*sin(q), .65, .8, .8, .75, "aaa59c", q)
    # Low street walls with brick piers.
    west_wall = m.wall(w.p(1, -4), w.p(1, -58))
    south = m.wall(w.p(17, -71), w.p(43, -71))
    for q in (west_wall, south):
        q.box(q.length/2, 0, q.length, .5, 1.3, BRICK, 0, STONE)
        n = round(q.length/6)
        for i in range(n+1):
            q.box(q.length*i/n, 0, .9, .9, 2.5, BRICK, 0, STONE)
        if m.detail:
            q.box(q.length/2, 2.05, q.length, .08, .08, "2c2d32", 0)
            for i in range(int(q.length/.9)):
                q.box(.45+i*.9, 1.3, .06, .06, .8, "2c2d32", 0)
    portico(m)
    for u, v, h in ((21, -64, 11), (28, -65, 12), (35, -64.5, 12), (41, -63, 10),
                    (6, -18, 7), (6, -28, 8), (6, -38, 7)):
        m.tree(*w.p(u, v), .1, h, "plane")
    for u in (56, 61, 66):
        x, y = w.p(u, -12)
        m.column(x, y, .1, .11, 12.5, STEEL, 8 if m.detail else 3)
    for u, v in ((20, -14), (42, -14), (45, -38), (66, -8)):
        m.light(*w.p(u, v), 3.8, 9, "ffcf96", True)
        if m.detail:
            m.beam((*w.p(u, v), .1), (*w.p(u, v), 3.7), .07, "34353a", 6)


def portico(m):
    """A thick square brick gateway, with a blank stone panel over the gates."""
    top = 9.2
    south = [GATE[1], GATE[2]]
    f = Frame(m, GATE[1], atan2(south[1][1]-south[0][1], south[1][0]-south[0][0]))
    length = hypot(south[1][0]-south[0][0], south[1][1]-south[0][1])
    f.block(0, 4.1, 0, 6.33, 0, top, coping=False)
    f.block(length-4.1, length, 0, 6.33, 0, top, coping=False)
    f.block(4.1, length-4.1, 0, 6.33, 5.7, top, coping=False)
    parapet(m, f.rect(0, length, 0, 6.33), top)
    w = m.wall(f.p(0, 0), f.p(length, 0))
    w.panel(length/2, 6.3, 6.8, 1.9, STONE, .08)
    if m.detail:
        for i in range(10):
            w.box(4.5+i*.76, .1, .1, .1, 4.4, "343339", -1)
        for z in (.7, 2.5, 4.4):
            w.box(length/2, z, length-8.2, .1, .12, "343339", -1)
    m.light(*f.p(length/2, 3), 4.7, 7, "ffcf96")


def terraces(m, w):
    """Planting and a round timber pergola on the north terraces."""
    x, y = w.p(78, 95)
    n = 20 if m.detail else 8
    for r in (4.6, 3.1):
        for i in range(n):
            a, b = i*tau/n, (i+1)*tau/n
            m.beam((x+r*cos(a), y+r*sin(a), 9.7), (x+r*cos(b), y+r*sin(b), 9.7), .14, "8b6d50", 4 if m.detail else 3)
    if m.detail:
        for i in range(0, n, 2):
            a = i*tau/n
            m.beam((x+4.6*cos(a), y+4.6*sin(a), 7), (x+4.6*cos(a), y+4.6*sin(a), 9.7), .1, "8b6d50", 4)
            m.beam((x+3*cos(a), y+3*sin(a), 9.75), (x+4.8*cos(a), y+4.8*sin(a), 9.75), .08, "8b6d50", 4)
    for u0, u1, v0, v1 in ((68, 72, 88, 100), (84, 95, 100, 102), (84, 96, 88.5, 90)):
        w.block(u0, u1, v0, v1, 7, 7.8, SHADE, leaf("5d7b48"), False)


def build(m):
    a, b = FOOT[0], FOOT[1]
    w = Frame(m, a, atan2(b[1]-a[1], b[0]-a[0]))
    a, b = FOOT[3], FOOT[4]
    e = Frame(m, a, atan2(b[1]-a[1], b[0]-a[0]))
    podium(m)
    west(m, w)
    entrance(m, w)
    east(m, e)
    tower(m, e)
    terraces(m, w)
    forecourt(m, w, e)
