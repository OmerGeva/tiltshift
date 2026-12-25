"""Willard Straight Hall, Cornell University. Original geometry in metres.

The frame turns two degrees with the surveyed roof ridges. Heights below are
USGS lidar elevations (NAVD88). Z() moves them to the pack's ground datum at
the anchor, so every level can be compared directly with the survey returns.
"""
from math import sin, pi
from art import (Paint, brick, glass, window, lit, metal, shingle,
                 standing_seam, pavers)

DATUM = 231.14
PLACE = dict(name="Willard Straight Hall", at=[-76.48562884, 42.44654162],
             angle=2, group="attraction", view=[5, -3, 7, 18.95, 55, -52],
             anchor=[0, 12, 27], detail=60, replace=[])

# The thin course pattern suits the split local bluestone.
STONE = brick("a59b87")
STONE2 = brick("998f7c")
SOOT = Paint("3b3b3d")
TRIM = Paint("d9cfba")
SLATE = shingle("687078")
LEAD = Paint("8b8f8d")
DARK = glass("37434e")
FLAGS = pavers("b8b2a5")
LAWN = Paint("7f9562")
IRON = metal("30353a")
BASE = 224.6


def Z(elevation):
    return elevation-DATUM


def build(m):
    def poly(points, out, tint):
        """A convex face, wound so that it looks toward `out`."""
        a, b, c = points[:3]
        p, q = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
        n = (p[1]*q[2]-p[2]*q[1], p[2]*q[0]-p[0]*q[2], p[0]*q[1]-p[1]*q[0])
        if sum(i*j for i, j in zip(n, out)) < 0:
            points = points[::-1]
        for i in range(1, len(points)-1):
            m.tri(points[0], points[i], points[i+1], tint)

    def slab(axis, lo, hi, profile, tint, top, back=True):
        """Extrude a gable profile (t, elevation) along u or v. The first two
        points are its foot. Later edges form the coping."""
        def at(d, t, z):
            return (d, t, Z(z)) if axis == "u" else (t, d, Z(z))
        def way(k):
            return (k, 0, 0) if axis == "u" else (0, k, 0)
        poly([at(hi, *p) for p in profile], way(1), tint)
        if back:
            poly([at(lo, *p) for p in profile], way(-1), tint)
        n = len(profile)
        mid = sum(t for t, _ in profile)/n
        for i in range(1, n):
            (t, z), (r, w) = profile[i], profile[(i+1) % n]
            upright = abs(t-r) < .01
            k = 1 if (t+r)/2 > mid else -1
            side = (0, k, 0) if axis == "u" else (k, 0, 0)
            poly([at(lo, t, z), at(hi, t, z), at(hi, r, w), at(lo, r, w)],
                 side if upright else (0, 0, 1), tint if upright else top)

    def block(u0, u1, v0, v1, z0, z1, tint, top=None):
        m.box((u0+u1)/2, (v0+v1)/2, Z(z0), u1-u0, v1-v0, z1-z0, tint,
              top=top, bottom=False)

    class Face:
        """An axis-aligned wall addressed by its u or v coordinate."""
        def __init__(self, side, plane, seed=0):
            self.side, self.seed, self.n = side, seed, 0
            far = 100
            ends = dict(E=((plane, -far), (plane, far)), W=((plane, far), (plane, -far)),
                        N=((far, plane), (-far, plane)), S=((-far, plane), (far, plane)))[side]
            self.w = m.wall(*ends)

        def s(self, c):
            return 100+c if self.side in "ES" else 100-c

        def panel(self, c, z, w, h, tint, out):
            self.w.panel(self.s(c), Z(z), w, h, tint, out)

        def box(self, c, z, w, h, depth, tint, out=0, top=None):
            """Depth projects outward from `out`."""
            self.w.box(self.s(c), Z(z), w, depth, h, tint, out+depth/2, top)

        def occupied(self):
            self.n += 1
            return (self.n*37+self.seed*53) % 11 < 3

        def bay(self, c, z, w, h, lights=2, rows=2):
            """Casements in a limestone surround."""
            warm = self.occupied()
            self.panel(c, z-.22, w+.5, h+.44, TRIM, .05)
            self.panel(c, z, w, h, window("49535c") if warm else DARK, .11)
            if m.detail:
                for i in range(1, lights):
                    self.panel(c-w/2+w*i/lights, z, .13, h, TRIM, .17)
                for i in range(1, rows):
                    self.panel(c, z+h*i/rows-.06, w, .12, TRIM, .165)
                self.box(c, z-.34, w+.7, .16, .2, TRIM)
                self.box(c, z+h+.2, w+.7, .13, .17, TRIM)

        def pointed(self, c, z, w, spring, rise, tint, out, n=4):
            """Low Tudor or tall Gothic arch over an upright opening."""
            s = self.s(c)
            def half(i):
                t = i/n
                return w/2*(1-t**1.75), spring+rise*sin(pi/2*t)**.9
            right = [half(i) for i in range(n+1)]
            outline = [(-w/2, 0), (w/2, 0)]+right+[(-x, y) for x, y in right[-2::-1]]
            pts = [self.w.pt(s+x, Z(z)+y, out) for x, y in outline]
            for i in range(1, len(pts)-1):
                m.tri(pts[0], pts[i], pts[i+1], tint)

        def arched(self, c, z, w, spring, rise, lights=3, rows=2):
            warm = self.occupied()
            self.pointed(c, z-.25, w+.7, spring+.25, rise+.35, TRIM, .05, 3)
            self.pointed(c, z, w, spring, rise, DARK, .11, 3)
            if warm:
                self.panel(c, z+.05, w-.1, spring-.1, window("4d565e"), .14)
            if m.detail:
                for i in range(1, lights):
                    x = -w/2+w*i/lights
                    self.panel(c+x, z, .13, spring+rise*.55, TRIM, .2)
                for i in range(1, rows+1):
                    self.panel(c, z+spring*i/rows-.07, w, .13, TRIM, .195)
                self.box(c, z-.38, w+.8, .18, .26, TRIM)

        def buttress(self, c, w, stages):
            """Stages run upward as (top elevation, projection)."""
            z = BASE
            for i, (top, depth) in enumerate(stages):
                after = stages[i+1][1] if i+1 < len(stages) else .06
                s = self.s(c)
                foot = [self.w.xy(s-w/2, depth), self.w.xy(s+w/2, depth),
                        self.w.xy(s+w/2, -.05), self.w.xy(s-w/2, -.05)]
                head = [self.w.xy(s-w/2, after), self.w.xy(s+w/2, after), foot[2], foot[3]]
                slope = min(.75, (depth-after)*1.2+.1)
                m.sides(foot, Z(z), foot, Z(top-slope), STONE2)
                m.prism(foot, Z(top-slope), Z(top), TRIM, roof=head)
                z = top-slope

    # ---- Great north range: ridge 256.3 m, gables at both ends ----
    W, E, S, N, RIDGE = -27.9, 26.7, 11.3, 25.2, 18.2
    m.prism([(W+.7, S), (E-.7, S), (E-.7, N), (W+.7, N)], Z(BASE), Z(247.6), STONE, cap=False)
    for v0, k in ((S-.25, -1), (N+.25, 1)):
        poly([(W+.6, v0, Z(247.4)), (E-.6, v0, Z(247.4)),
              (E-.6, RIDGE, Z(256.3)), (W+.6, RIDGE, Z(256.3))], (0, k, 1), SLATE)
    m.box((W+E)/2, RIDGE, Z(256.22), E-W-1.4, .34, .2, LEAD, bottom=False)
    for a, b, apex in ((W, W+.75, 256.75), (E-.75, E, 256.95)):
        slab("u", a, b, [(S-.1, BASE), (N+.1, BASE), (N+.1, 248.15), (RIDGE, apex), (S-.1, 248.15)], STONE, TRIM)
    # Plain finial over the entrance gable.
    block(E-.85, E+.05, RIDGE-.42, RIDGE+.42, 256.2, 257.5, TRIM)

    # ---- South wing and its two-ended gable block ----
    ridge, east, west = 12, 18.8, 4.9
    m.prism([(west, -20), (east, -20), (east, S), (west, S)], Z(BASE), Z(242.7), STONE, cap=False)
    fv = -20
    block(east-.5, east, fv, S, 242.6, 243.85, STONE, SLATE)
    poly([(ridge, -25, Z(252.85)), (ridge, 15.46, Z(252.85)), (16.07, S-.1, Z(247.5)),
          (east+.2, S-.1, Z(243.8)), (east+.2, -25, Z(243.8))], (1, 0, 1), SLATE)
    poly([(ridge, -25, Z(252.85)), (ridge, 15.46, Z(252.85)), (8.26, S-.1, Z(247.5)),
          (west-.1, S-.1, Z(242.6)), (west-.1, -25, Z(242.6))], (-1, 0, 1), SLATE)
    m.box(ridge, -4.8, Z(252.75), .3, 40, .18, LEAD, bottom=False)
    GW, GE, GS, GN, GR = .7, 20.9, -30.4, -19.3, -25
    m.prism([(GW+.6, GS), (GE-.6, GS), (GE-.6, GN), (GW+.6, GN)], Z(BASE), Z(245.5), STONE, cap=False)
    block(GW+.6, GE-.6, GS, GS+.5, 245.4, 246.1, STONE)
    for v0, z0, k in ((GS-.2, 245.95, -1), (GN+.2, 245.2, 1)):
        poly([(GW+.5, v0, Z(z0)), (GE-.5, v0, Z(z0)), (GE-.5, GR, Z(253)), (GW+.5, GR, Z(253))],
             (0, k, 1), SLATE)
    for a, b in ((GW, GW+.65), (GE-.65, GE)):
        slab("u", a, b, [(GS-.05, BASE), (GN+.05, BASE), (GN+.05, 245.75), (GR, 253.4), (GS-.05, 246.4)], STONE, TRIM)

    # ---- North cross gable, stair turret and four chimneys ----
    slab("v", N-.7, N+.35, [(2.4, BASE), (11.6, BASE), (11.6, 249.9), (7, 256.35), (2.4, 249.9)], STONE, TRIM)
    for edge, k in ((2.6, -1), (11.4, 1)):
        poly([(edge, N-.6, Z(249.8)), (7, N-.6, Z(256)), (7, RIDGE, Z(256)), (edge, RIDGE, Z(249.8))],
             (k, 0, 1), SLATE)
        x = edge
        poly([(x, N-.6, Z(247)), (x, N-.6, Z(249.8)), (x, 20, Z(249.8)), (x, 20, Z(247))], (k, 0, 0), STONE)
    block(-.1, 3.1, 24.5, 27.5, 242, 245.1, STONE2, TRIM)
    m.column(1.55, 25.9, Z(245.1), 1.5, 7.95, STONE2, 8, phase=pi/8, cap=False)
    m.column(1.55, 25.9, Z(253.05), 1.62, .5, TRIM, 8, phase=pi/8, cap=LEAD)

    def chimney(u0, u1, v0, v1, foot, top, shoulder=None):
        if shoulder:
            block(u0-.3, u1+.3, v0-.15, v1+.2, foot, shoulder, STONE2, TRIM)
            foot = shoulder
        block(u0, u1, v0, v1, foot, top-.45, STONE2)
        block(u0-.14, u1+.14, v0-.14, v1+.14, top-.45, top-.12, TRIM)
        block(u0+.35, u1-.35, v0+.35, v1-.35, top-.12, top, SOOT)
    chimney(.75, 2.5, 16.5, 19.6, 253.8, 259.4)
    chimney(-15.0, -11.8, 23.9, 25.9, 242, 256.8, 250.7)
    chimney(10.8, 13.7, -7.8, -6.3, 250.6, 256.2)
    chimney(15.1, 17, -20.9, -19.2, 244, 256.3, 249.5)

    # ---- Lower north service range, dining bay, stair link and terrace ----
    def flat(u0, u1, v0, v1, top, roof=LEAD):
        """A stone range with a raised coping and a roof just below it."""
        ring = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
        inner = [(u0+.4, v0+.4), (u1-.4, v0+.4), (u1-.4, v1-.4), (u0+.4, v1-.4)]
        m.prism(ring, Z(BASE), Z(top), STONE, cap=False)
        m.cap(ring, Z(top), TRIM, [inner])
        m.sides(inner[::-1], Z(top-.3), inner[::-1], Z(top), STONE)
        m.cap(inner, Z(top-.3), roof)
    flat(-12.6, .7, N-.3, 33.9, 242.35)
    flat(.7, 20.7, N-.3, 30.6, 242.35)
    flat(-1.2, 6.4, 4.6, S+.1, 247.5)
    block(-1.2, 5.3, -18.4, 4.6, 237, 242.2, STONE, standing_seam("737d7e"))
    m.prism([(-16.2, GS), (GW+.3, GS), (GW+.3, S), (-16.2, S)], Z(BASE), Z(238.9), STONE, cap=pavers("bda696"))
    block(-16.3, -15.85, GS, S, 238.7, 239.55, STONE, TRIM)
    block(-15.85, GW, GS-.05, GS+.4, 238.7, 239.55, STONE, TRIM)
    for i in range(14):
        block(-16.3, -15.85, GS+.5+i*2.95, GS+2.1+i*2.95, 239.55, 239.95, STONE, TRIM)
    for i in range(5):
        block(-15.2+i*3.05, -13.6+i*3.05, GS-.05, GS+.4, 239.55, 239.95, STONE, TRIM)

    # ---- East entrance: portal, traceried window, buttresses ----
    f = Face("E", E, 1)
    mid = RIDGE
    f.pointed(mid, 238.6, 6.5, 10.4, 4.05, TRIM, .08, 5)
    f.pointed(mid, 243.9, 4.9, 5.0, 3.1, DARK, .15, 5)
    # Three of twenty tracery rooms glow in both levels of detail.
    for i, r in ((-2, 1), (0, 0), (1, 2)):
        f.panel(mid+i*.98, 244+r*1.7, .82, 1.5, window("4d565e"), .19)
    for x in (-1.47, -.49, .49, 1.47):
        f.panel(mid+x, 243.9, .17 if abs(x) > 1 else .11, 6.4 if abs(x) > 1 else 7.0, TRIM, .25)
    if m.detail:
        for r in range(1, 4):
            f.panel(mid, 243.9+r*1.7, 4.9, .13, TRIM, .245)
        for x in (-.98, 0, .98):   # Branching heads at the apex.
            for k in (-1, 1):
                m.beam(f.w.pt(f.s(mid+x), Z(249.1), .25), f.w.pt(f.s(mid+x+k*.49), Z(250.2), .25), .055, TRIM, 3)
        f.box(mid, 242.35, 5.3, .25, .3, TRIM, .08)
        for x in range(-3, 4):
            f.panel(mid+x*.72, 242.7, .5, .75, Paint("bfb49d"), .13)
    f.box(mid, 243.55, 5.7, .3, .38, TRIM, .08)
    f.pointed(mid, 238.6, 4.3, 2.0, 1.45, Paint("bfb49d"), .16, 4)
    f.pointed(mid, 238.6, 3.5, 1.9, 1.15, Paint("3a302b"), .22, 4)
    f.panel(mid, 240.2, 1.7, .8, lit("ffc27c"), .28)
    for v in (mid-4.7, mid+4.7):
        f.panel(v, 239.9, 1.15, 4.0, TRIM, .05)
        f.panel(v, 240.1, .65, 1.35, DARK, .11)
        f.panel(v, 242.2, .65, 1.35, DARK, .11)
    f.panel(mid, 253.7, .5, 1.6, TRIM, .05)
    f.panel(mid, 253.85, .22, 1.25, DARK, .11)
    for v in (S+.7, N-.7):
        f.buttress(v, 1.35, [(242.4, 1.05), (248.6, .75)])

    # ---- West gable toward the slope ----
    f = Face("W", W, 2)
    f.pointed(mid, 243.3, 5.3, 6.2, 3.45, TRIM, .06, 5)
    f.pointed(mid, 243.75, 4.0, 5.7, 2.75, DARK, .13, 5)
    f.panel(mid-.66, 243.9, 1.1, 2.0, window("4d565e"), .17)
    for x in (-.67, .67):
        f.panel(mid+x, 243.75, .15, 7.3, TRIM, .22)
    if m.detail:
        for r in range(1, 4):
            f.panel(mid, 243.75+r*1.65, 4.0, .12, TRIM, .215)
    bow = [(W+.1, mid+1.8), (W-.95, mid+1.25), (W-.95, mid-1.25), (W+.1, mid-1.8)]
    m.prism([(W+.1, mid+1.2), (W-.4, mid+.9), (W-.4, mid-.9), (W+.1, mid-1.2)],
            Z(234.9), Z(235.8), TRIM, roof=bow, cap=False)
    m.prism(bow, Z(235.8), Z(241), TRIM, cap=LEAD)
    f.panel(mid, 236.9, 2.15, 2.8, DARK, 1.0)
    for a, b in (bow[:2], bow[2:]):
        w = m.wall(a, b)
        w.panel(w.length/2, Z(236.9), .75, 2.8, DARK, .05)
    for x in (-.54, 0, .54):
        f.panel(mid+x, 236.9, .11, 2.8, TRIM, 1.06)
    for x in (-1.05, -.35, .35, 1.05):
        f.panel(mid+x, 229.6, .48, 4.7, TRIM, .05)
        f.panel(mid+x, 229.8, .26, 4.3, DARK, .11)
    for v, top in ((S+.55, 247.3), (mid-3.2, 249.4), (mid+3.2, 249.4), (N-.55, 247.3)):
        f.buttress(v, 1.25, [(235.8, 1.35), (243.2, 1.0), (top, .62)])

    # ---- Tall bays along the north range ----
    f = Face("S", S, 3)
    for i, u in enumerate((-24.9, -21.1, -17.6, -13.7, -9.9, -6.0)):
        f.arched(u, 243.2, 2.25, 2.7, .8)
        f.arched(u, 239.15 if u > -16.5 else 236.8, 2.3, 1.7, .55)
        f.panel(u, 242.1, .4, .65, DARK, .06)
        if u < -16.5:
            f.bay(u, 232.8, 1.3, 1.6)
            f.bay(u, 228.7, 1.3, 1.7)
    for u in (-26.8, -23, -19.35, -15.7, -11.8, -7.95, -4.1):
        f.buttress(u, .85, [(242.7, .95), (247, .6)])
    f = Face("N", N, 4)
    for u in (-25, -21.5, -18, -9.3, -5.8, -2.4):
        f.arched(u, 243.2, 2.2, 2.7, .8)
        if u < -16:
            f.arched(u, 236.8, 2.2, 1.7, .55)
            f.bay(u, 233, 1.3, 1.6)
            f.bay(u, 229.0, 1.3, 1.6)
    for u in (-26.9, -23.25, -19.75, -16.2, -7.55, -4.1):
        f.buttress(u, .85, [(242.7, .8), (247, .5)])
    for u in (14.6, 18.6, 22.8):
        f.bay(u, 243.6, 1.9, 2.4, 3)
    f.bay(23, 239.3, 1.7, 2.2, 3)
    f = Face("N", N+.35, 5)
    f.pointed(7, 248.1, 3.1, 2.8, 1.95, TRIM, .05)
    f.pointed(7, 248.4, 2.3, 2.5, 1.6, DARK, .11)
    if m.detail:
        for x in (-.4, .4):
            f.panel(7+x, 248.4, .12, 3.7, TRIM, .17)
        f.panel(7, 249.7, 2.3, .12, TRIM, .165)
    f.bay(7, 245.2, 2.3, 1.9, 3)
    f.bay(7, 242.9, 1.7, 1.2)
    # Service range windows. Its top sits below the tall halls.
    f = Face("N", 33.9, 6)
    for u in (-10.4, -6.0, -1.6):
        f.bay(u, 239.4, 1.4, 1.5)
        f.arched(u, 235.5, 1.9, 1.5, .45)
        f.bay(u, 232.5, 1.1, 1.4)
    f = Face("N", 30.6, 7)
    for u in (3.3, 7.2, 11.1, 15, 18.7):
        f.bay(u, 239.4, 1.25, 1.5)
        f.bay(u, 235.9, 1.25, 1.7)
    f = Face("W", -12.6, 8)
    f.bay(29.8, 239.4, 1.4, 1.5)
    f.arched(29.8, 235.5, 1.9, 1.5, .45)
    f = Face("E", 20.7, 9)
    f.bay(28, 239.4, 1.3, 1.5)

    # ---- Terrace base, glazed dining bay and courtyard sides ----
    f = Face("W", -16.2, 10)
    for i in range(10):
        v = GS+2.1+4.15*i
        f.bay(v, 235.2, 2.2, 2.1, 3)
        if i % 2 or m.detail:
            f.bay(v, 230.1, .8, 1.7, 1)
        f.buttress(v+2.07, .75, [(235.2, .8)])
    f = Face("S", GS, 11)
    for u in (-13.2, -8.7, -4.2):
        f.bay(u, 235.2, 2.1, 2.1, 3)
        f.bay(u, 231.6, 1.2, 1.6)
    for u in (3.4, 7.1, 10.8, 14.5, 18.2):
        f.bay(u, 242.8, 1.9, 1.8, 3)
        f.bay(u, 238.8, 1.9, 2.3, 3)
        f.bay(u, 235, 1.6, 1.9)
        f.bay(u, 231.6, 1.6, 1.7)
    f = Face("W", -1.2, 12)
    for i in range(6):
        f.bay(-16.4+3.75*i, 239.35, 2.9, 2.2, 4)
    f.bay(8, 243.6, 2.2, 2.2, 3)
    f.pointed(8, 238.9, 2.3, 1.9, .5, TRIM, .05)
    f.pointed(8, 238.9, 1.6, 1.7, .4, Paint("4c4038"), .11)
    f = Face("W", GW, 13)
    f.pointed(GR, 239.7, 4.2, 3.1, 1.1, TRIM, .05)
    f.pointed(GR, 240, 3.5, 2.8, .85, DARK, .11)
    f.panel(GR-.9, 240.1, 1.3, 1.6, window("4d565e"), .15)
    if m.detail:
        for x in (-1.05, -.35, .35, 1.05):
            f.panel(GR+x, 240, .12, 3.3, TRIM, .2)
        f.panel(GR, 241.6, 3.5, .12, TRIM, .195)
    f.bay(GR, 246.7, 2.3, 1.6, 4, 1)
    f = Face("E", east, 14)
    for v in (8.4, 4.8, 1.2, -2.4, -6, -9.6):
        f.bay(v, 238.3, 1.8, 3.2, 3, 3)
    # South entrance in the re-entrant corner beside the chimney.
    f.box(-14.7, 233.4, 4.4, 8.2, .8, TRIM)
    f.pointed(-14.7, 236.95, 2.2, 1.9, .65, Paint("3a302b"), .86)
    f.panel(-14.7, 238.3, 1.2, .55, lit("ffc27c"), .92)
    f.bay(-14.7, 242.05, 1.6, 1.0)

    # ---- Dormers in two staggered rows ----
    def dormer(axis, c, eave, z, k, on):
        """The back of each small box runs into the roof plane."""
        depth, w, h = 1.5, 1.15, 1.1
        a, b = sorted((eave, eave-k*depth))
        if axis == "u":
            block(a, b, c-w/2, c+w/2, z, z+h, LEAD)
            f = Face("E" if k > 0 else "W", eave)
        else:
            block(c-w/2, c+w/2, a, b, z, z+h, LEAD)
            f = Face("S" if k < 0 else "N", eave)
        f.panel(c, z+.14, w-.22, h-.28, window("49535c") if on else DARK, .05)
        if m.detail:
            f.panel(c, z+.14, .08, h-.28, TRIM, .1)
    for i, v in enumerate((7.6, 3.4, -.8, -5, -9.2, -13.4)):
        dormer("u", v, 18, 245.0, 1, i in (1, 4))
        dormer("u", v, 6.2, 244.6, -1, i in (2,))
        dormer("u", v+1.9, 14.9, 249.1, 1, i == 3)
        dormer("u", v+1.9, 8.9, 248.6, -1, i in (0, 5))
    for i, u in enumerate((4.2, 10.8, 17.4)):
        dormer("v", u, -29.4, 247.1, -1, i == 1)
    for u in (7.5, 14.1):
        dormer("v", u, -27.1, 250.0, -1, False)

    # ---- Oriel facing the street from the south gable ----
    f = Face("E", GE, 15)
    foot = [(GE-.1, GR-2.9), (GE+1.15, GR-1.95), (GE+1.15, GR+1.95), (GE-.1, GR+2.9)]
    m.prism([(GE-.1, GR-2.2), (GE+.5, GR-1.5), (GE+.5, GR+1.5), (GE-.1, GR+2.2)],
            Z(237.7), Z(238.6), TRIM, roof=foot, cap=False)
    m.prism(foot, Z(238.6), Z(244.6), TRIM, cap=False)
    m.prism(foot, Z(244.6), Z(246.1), STONE, cap=LEAD)
    for a, b in zip(foot, foot[1:]):
        w = m.wall(a, b)
        n = 4 if w.length > 3 else 1
        w.panel(w.length/2, Z(239.7), w.length-.45, 4.5, DARK, .06)
        if n == 4:
            w.panel(w.length/2-.43, Z(241.3), .75, 1.35, window("4d565e"), .1)
        if m.detail:
            for i in range(1, n):
                w.panel(w.length*i/n, Z(239.7), .13, 4.5, TRIM, .15)
            for r in (1, 2):
                w.panel(w.length/2, Z(239.7+r*1.5), w.length-.45, .13, TRIM, .145)
        w.panel(w.length/2, Z(244.55), w.length, .2, TRIM, .05)
    f.bay(GR, 246.75, 3.1, 1.45, 4, 1)
    f.panel(GR, 249.7, .95, 1.75, TRIM, .05)
    f.panel(GR, 249.9, .5, 1.35, DARK, .11)

    # ---- Surveyed entrance court, steps and planted yards ----
    # The pack's 32 m terrain grid falls below the real plaza here, so the
    # paving ends in a short slope that meets it.
    block(E, 34.2, 11.9, 25, 233, 238.0, STONE, FLAGS)
    def approach(u0, u1, v0, v1, z, z0, z1):
        """Paving from a surveyed level down to the pack's street edge."""
        poly([(u0, v0, Z(z)), (u0, v1, Z(z)), (u1, v1, Z(z1)), (u1, v0, Z(z0))], (0, 0, 1), FLAGS)
        for v, end, k in ((v0, z0, -1), (v1, z1, 1)):
            poly([(u0, v, Z(z)), (u1, v, Z(end)), (u1, v, Z(end-1)), (u0, v, Z(z-3))], (0, k, 0), STONE)
    approach(34.2, 45.8, 11.9, 25, 238, 237.95, 238.3)
    approach(34, 43.9, -16.5, -12.9, 236.9, 236.3, 236.52)
    for i in range(3):
        block(E, 29.7+(2-i)*.42, mid-3.3-(2-i)*.42, mid+3.3+(2-i)*.42, 238+.2*i, 238.2+.2*i, Paint("aaa69b"))
    for v in (12.15, 24.75):
        block(27.8, 34.2, v-.28, v+.28, 238, 238.75, STONE, TRIM)
        block(33.4, 34.7, v-.6, v+.6, 233.5, 238.95, STONE, TRIM)
        m.column(34.05, v, Z(238.95), .2, .35, IRON, 6)
        m.column(34.05, v, Z(239.3), .07, 1.75, IRON, 5)
        m.column(34.05, v, Z(241.05), .17, .55, lit("ffd59b"), 6, .27)
        m.column(34.05, v, Z(241.6), .3, .3, IRON, 6, 0)
        m.light(34.05, v, Z(241.3), 7, "ffbf84")
    def yard(u1, v0, v1, z):
        block(east, u1, v0, v1, 231, z, STONE, LAWN)
        block(u1-.4, u1, v0, v1, z, z+.6, STONE, TRIM)
    yard(33, -12.9, 11.2, 236.45)
    yard(32.2, -30.2, -16.5, 235.15)
    block(east, 34, -16.5, -12.9, 231, 236.9, STONE, FLAGS)
    for v in (-16.5, -12.9):
        block(21, 34, v-.2, v+.2, 236.9, 237.5, STONE, TRIM)

    if m.detail:
        # Rafter feet, kneelers, rainwater pipes and portal quoins.
        for i in range(27):
            u = W+1.6+i*2
            block(u-.1, u+.1, S-.32, S, 246.95, 247.2, TRIM)
            if not 2 < u < 12:
                block(u-.1, u+.1, N, N+.32, 246.95, 247.2, TRIM)
        for u in (W+.37, E-.37):
            for v in (S-.05, N+.05):
                block(u-.45, u+.45, v-.35, v+.35, 247.7, 248.45, TRIM)
        for u in (-.55, 11.9, 20.9):
            block(u-.08, u+.08, N, N+.16, 242.4, 247, IRON)
        for v in (10.3, -11.6):
            block(east, east+.16, v-.08, v+.08, 236.5, 243.7, IRON)
        q = Face("E", E)
        for i in range(10):
            for k in (-1, 1):
                q.panel(mid+k*(3.35 if i % 2 else 3.25), 238.9+i, .5 if i % 2 else .3, .5, TRIM, .055)
        q = Face("E", east)
        q.box(-14.7, 241.55, 4.8, .25, 1.0, TRIM)
        for v in (-16.4, -13):
            q.box(v, 236.9, .5, 4.6, .95, TRIM)

    # Slanted entrance flag. Broad cloth panels only.
    foot, tip = (E+.4, mid, Z(243.9)), (E+3.0, mid, Z(248.7))
    m.beam(foot, tip, .07, IRON, 4)
    def cloth(a, b, z0, z1, tint):
        p = [(E+a, mid+.02, Z(z0)), (E+b, mid+.02, Z(z0)), (E+b, mid+.02, Z(z1)), (E+a, mid+.02, Z(z1))]
        poly(p, (0, 1, 0), tint)
        poly([(x, y-.05, z) for x, y, z in p], (0, -1, 0), tint)
    for i in range(5):
        cloth(1.95+.21*i, 2.16+.21*i, 245.1, 247.35 if i < 3 else 248.3, "c04743" if i % 2 == 0 else "ece7dc")
    cloth(1.95, 2.58, 247.35, 248.0, "33466f")

    # Terrace umbrellas seen in the current overhead photograph.
    for i in range(6):
        for j in range(3):
            u, v = -12.9+j*4.0, 1.6-3.25*i
            m.column(u, v, Z(240.9), 1.35, .55, Paint("eee9dd"), 6, 0)
            if m.detail:
                m.column(u, v, Z(238.9), .05, 2.1, IRON, 3, cap=False)
                m.column(u, v, Z(239.55), .6, .07, LEAD, 6)
