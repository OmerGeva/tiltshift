"""Tan Dinh Church, Ho Chi Minh City. Pink bell tower, stepped front and two domed chapels.

The spire and cross heights are published and the plan follows an Open Buildings outline.
Other heights and the chapels are rounded estimates judged by eye. Metres, with the
Hai Ba Trung Street front on -Y.
"""
from math import cos, pi, sin, tau
from art import glass, lit_stone, metal, pavers, rectangle, shingle, warm, washed
from details import roundel

SPIRE, CROSS = 52.6, 3.0
TOWER, FRONT, FACE, BACK = 3.55, -29.4, -23.2, 24.3
NAVE, AISLE, EAVES, RIDGE = 5.6, 11.0, 19.3, 25.6
SIDE = (14.8, 3.7, 20.0)         # half width and extent of the rear side rooms

PLACE = dict(name="Tan Dinh Church", at=[106.69066591, 10.7883281], angle=145,
             group="attraction", view=[0, -10, 17, 17.5, 62, 250], detail=62,
             replace=[[[-4.2, FRONT], [4.2, FRONT], [4.2, FACE-.6], [AISLE, FACE-.6], [AISLE, SIDE[1]],
                       [SIDE[0], SIDE[1]], [SIDE[0], SIDE[2]], [AISLE, SIDE[2]], [AISLE, BACK], [5.2, 27.3],
                       [-5.2, 27.3], [-AISLE, BACK], [-AISLE, SIDE[2]], [-SIDE[0], SIDE[2]],
                       [-SIDE[0], SIDE[1]], [-AISLE, SIDE[1]], [-AISLE, FACE-.6], [-4.2, FACE-.6]]],
             lot=dict(ground=[-16.6, -37, 16.6, 28.5], surface="plaza"))

PINK = washed("ee929b")
DEEP = washed("dd7884")
TRIM = lit_stone("fbf1ea")
GOLD = "b69a4c"
SCREEN = washed("e6d9d2")
TILE = shingle("a85a41")
SLATE = shingle("a4abb0")
DARK = glass("4a2f35")
STONE = "c9c0b6"


def profile(m, top, y0, y1, base, paint, cap=TRIM):
    """A wall between two planes whose top follows a line of (x, z) points."""
    for (a, za), (b, zb) in zip(top, top[1:]):
        if b-a > .001:
            m.quad((a, y0, base), (b, y0, base), (b, y0, zb), (a, y0, za), paint)
            m.quad((b, y1, base), (a, y1, base), (a, y1, za), (b, y1, zb), paint)
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), cap)
    for (x, z), flip in ((top[0], 1), (top[-1], 0)):
        q = [(x, y0, base), (x, y1, base), (x, y1, z), (x, y0, z)]
        m.quad(*(q[::-1] if flip else q), paint)


def lancet(m, wall, s, z, w, h, fill, out=.06):
    """Paired lights under one round arch."""
    if m.detail:
        wall.arch(s, z-.2, w+.8, h+.6, TRIM, out, 10)
        wall.arch(s, z, w, h, PINK, out+.04, 10)
        for d in (-1, 1):
            wall.arch(s+d*w*.25, z, w*.42, h-w*.3, fill, out+.08, 6)
    else:
        wall.arch(s, z, w, h, fill, out, 5)


def turret(m, x, y, z, r, shaft, tip, paint=PINK):
    """Octagonal shaft, open lantern and a small stone cone ending at tip."""
    n = 8 if m.detail else 4
    lantern = (tip-shaft)*.3
    m.column(x, y, z, r, shaft-z, paint, n, cap=False)
    m.column(x, y, shaft, r*1.25, .35, TRIM, n)
    m.column(x, y, shaft+.35, r*.86, lantern, paint, n, cap=False)
    m.column(x, y, shaft+.35+lantern, r*1.2, .35, TRIM, n)
    m.column(x, y, shaft+.7+lantern, r*.9, (tip-shaft)*.7-1.5, SLATE, n, .1)
    m.box(x, y, tip-.95, .16, .16, .95, TRIM)
    if m.detail:
        m.box(x, y, tip-.5, .6, .16, .16, TRIM)
        for i in range(8):
            a = tau*(i+.5)/8
            m.box(x+r*.84*cos(a), y+r*.84*sin(a), shaft+.5, .1, r*.34, lantern-.3, SCREEN, a)


def band(m, half, z, h=.5, grow=.35):
    y = (FRONT+FACE)/2-.05
    d = FACE-FRONT
    m.box(0, y, z, 2*half+grow, d+grow, h, TRIM)


def tower(m):
    y, d = (FRONT+FACE)/2, FACE-FRONT
    levels = [(0, 10.4, 3.55), (10.4, 17.6, 3.45), (17.6, 28.2, 3.3), (28.2, 37.8, 3.15)]
    for k, (z0, z1, half) in enumerate(levels):
        m.box(0, y, z0, 2*half, d+2*(half-3.3), z1-z0, PINK, top=False, bottom=False)
        for sx in (-1, 1):
            for sy in (-1, 1):
                w = 1.35-.1*k
                m.box(sx*(half-.35), y+sy*(d/2+half-3.65), z0, w, w, z1-z0-.9, PINK, bottom=False, top=TRIM)
        band(m, half+.35, z1-.55, .55, .6)
        if m.detail:
            band(m, half+.12, z1-1.3, .22, .5)
    faces = []
    for half in (3.55, 3.45, 3.3, 3.15):
        e = d/2+half-3.3
        faces.append([m.wall((-half, y-e), (half, y-e)), m.wall((half, y-e), (half, y+e)),
                      m.wall((-half, y+e), (-half, y-e)), m.wall((half, y+e), (-half, y+e))])
    for wall in faces[0][:3]:
        c = wall.length/2
        # Open porch arches read as deep, softly lit recesses.
        wall.arch(c, .4, 4.5, 8.2, TRIM, .06, 14 if m.detail else 7)
        wall.arch(c, .4, 3.6, 7.6, DARK, .1, 14 if m.detail else 7)
        if m.detail:
            wall.arch(c, .4, 2.3, 5.6, warm("a5673f"), .14, 10)
    for k, wall in enumerate(faces[1][:3]):
        c = wall.length/2
        if k == 0:
            roundel(wall, c, 13.9, 2.25, TRIM, TRIM, .12, .3, 24 if m.detail else 12)
            if m.detail:
                wall.clock(c, 13.9, 1.75, .2)
        else:
            roundel(wall, c, 13.9, 2.1, SCREEN, TRIM, .12, .4, 20 if m.detail else 10)
            if m.detail:
                for i in range(12):
                    a = tau*i/12
                    m.beam(wall.pt(c, 13.9, .18), wall.pt(c+1.6*cos(a), 13.9+1.6*sin(a), .18), .06, DEEP, 3)
                roundel(wall, c, 13.9, .5, DEEP, TRIM, .2, .12, 10)
    for row, z, h in ((2, 18.6, 7.9), (3, 29.1, 7)):
        for wall in faces[row] if row == 3 else faces[row][:3]:
            c = wall.length/2
            if m.detail:
                wall.arch(c, z+h-3, 4, 3.6, TRIM, .05, 12)
                wall.arch(c, z+h-3, 3.5, 3.3, PINK, .08, 12)
                roundel(wall, c, z+h-.55, .42, DEEP, TRIM, .12, .12, 10)
            for s in (-.92, .92):
                wall.arch(c+s, z, 1.42, h-.9, TRIM, .1, 8 if m.detail else 4)
                wall.arch(c+s, z+.1, 1.14, h-1.15, GOLD, .14, 8 if m.detail else 4)
                if m.detail:
                    for i in range(11):
                        wall.panel(c+s, z+.3+i*(h-2.2)/11, 1.14, .16, "6e5a30", .17)
    # Octagonal spire, four gablets and four corner turrets.
    base = 37.8
    n = 8
    m.column(0, y, base, 3.05, SPIRE-base, SLATE, n, .16, phase=pi/8)
    if m.detail:
        for i in range(8):
            a = pi/8+tau*i/8
            m.beam((3.05*cos(a), y+3.05*sin(a), base), (.16*cos(a), y+.16*sin(a), SPIRE), .09, TRIM, 3)
    for i, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
        px, py = dx*2.75, y+dy*2.75
        ax, ay = -dy, dx
        def g(u, out, z):
            return (px+ax*u+dx*out, py+ay*u+dy*out, z)
        m.tri(g(-1.1, .25, base), g(1.1, .25, base), g(0, .25, base+4.4), PINK)
        m.tri(g(-1.1, .25, base), g(0, .25, base+4.4), g(0, -2, base+4.4), TRIM)
        m.tri(g(1.1, .25, base), g(0, -2, base+4.4), g(0, .25, base+4.4), TRIM)
        if m.detail:
            m.rail([g(-1.1, .28, base), g(0, .28, base+4.4), g(1.1, .28, base)], .11, TRIM, 4)
            m.quad(g(-.5, .3, base+.3), g(.5, .3, base+.3), g(.35, .3, base+1.9), g(-.35, .3, base+1.9), GOLD)
    for sx in (-1, 1):
        for sy in (-1, 1):
            turret(m, sx*2.95, y+sy*2.95, base, .62, base+1.4, base+7)
    gilt = metal("b9a27a")
    m.box(0, y, SPIRE-.2, .24, .24, CROSS+.2, gilt)
    m.box(0, y, SPIRE+CROSS*.58, 1.7, .22, .24, gilt)


def front(m):
    """Three steps down each side, with curling shoulders and slender turrets."""
    def shoulder(x0, z0, x1, z1):
        # A hollow curve from the outer turret up to the inner one.
        return [(x0+(x1-x0)*t, z0+(z1-z0)*t**1.8) for t in (0, .3, .55, .8, 1)]
    left = shoulder(-10.6, 11, -7.9, 14.6)+shoulder(-7.7, 17, -4.8, 21.4)+[(-4.2, 25)]
    top = left+[(-x, z) for x, z in left[::-1]]
    profile(m, top, FACE-.4, FACE+.8, 0, PINK)
    for x, z, r, shaft, tip in ((10.7, 0, .72, 13.6, 19.9), (7.8, 0, .72, 19.2, 26.2), (4.75, 0, .95, 23.8, 31.6)):
        for s in (-1, 1):
            turret(m, s*x, FACE-.5, z, r, shaft, tip)
    for s in (-1, 1):
        a, b = sorted((s*3.7, s*10.9))
        wall = m.wall((a, FACE-.4), (b, FACE-.4))
        def at(x):
            return s*x-a
        wall.box(wall.length/2, 10.2, wall.length, .5, .45, TRIM, .1)
        inner = m.wall(tuple([min(s*3.7, s*7.9), FACE-.4]), tuple([max(s*3.7, s*7.9), FACE-.4]))
        inner.box(inner.length/2, 16.5, inner.length, .5, .45, TRIM, .1)
        for x in (9.25, 6.25):
            lancet(m, wall, at(x), 1.6, 1.75, 6.9, SCREEN)
        lancet(m, wall, at(6.25), 11.4, 1.6, 4.3, SCREEN)
        wall.box(wall.length/2, 0, wall.length+.3, .5, 1, STONE, .1)
        if m.detail:
            for x, z in ((9.2, 11.6), (6.3, 17.7)):
                roundel(wall, at(x-.35), z+.5, .55, DEEP, TRIM, .1, .16, 12)


def body(m):
    y, d = (FACE+BACK)/2, BACK-FACE
    m.box(0, y, 0, 2*AISLE, d, 8.6, PINK, top=False, bottom=False)
    m.box(0, y, 0, 2*NAVE, d, EAVES, PINK, top=False, bottom=False)
    for s in (-1, 1):
        a = [(s*(AISLE+.5), FACE+.8, 8.5), (s*(AISLE+.5), BACK, 8.5), (s*NAVE, BACK, 12.2), (s*NAVE, FACE+.8, 12.2)]
        m.quad(*(a if s > 0 else a[::-1]), TILE)
        b = [(s*(NAVE+.6), FACE+.8, EAVES-.3), (s*(NAVE+.6), BACK, EAVES-.3), (0, BACK, RIDGE), (0, FACE+.8, RIDGE)]
        m.quad(*(b if s > 0 else b[::-1]), TILE)
    for v, o in ((BACK, 1), (FACE+.8, -1)):
        t = [(-NAVE, v, EAVES), (NAVE, v, EAVES), (0, v, RIDGE)]
        m.tri(*(t[::-1] if o > 0 else t), PINK)
        for s in (-1, 1):
            t = [(s*NAVE, v, 8.6), (s*AISLE, v, 8.6), (s*NAVE, v, 12.2)]
            m.tri(*(t if (s > 0) != (o > 0) else t[::-1]), PINK)
    m.beam((0, FACE+.8, RIDGE), (0, BACK, RIDGE), .22, TRIM, 4)
    for s in (-1, 1):
        def side(x):
            return m.wall((x, FACE), (x, BACK)) if s > 0 else m.wall((-x, BACK), (-x, FACE))
        def at(v):
            return v-FACE if s > 0 else BACK-v
        high, low = side(NAVE), side(AISLE)
        high.box(d/2, EAVES-.75, d, .7, .45, TRIM, .15)
        high.panel(d/2, EAVES-1.9, d, .7, GOLD, .05)
        low.box(d/2, 7.9, d, .7, .4, TRIM, .15)
        for i in range(9):
            v = FACE+4.2+i*5.2
            if v > BACK-1.5:
                break
            lancet(m, high, at(v), 13.1, 1.7, 3.7, SCREEN)
            if not (abs(v+12) < 3.8 or SIDE[1]-1 < v < SIDE[2]+1):
                low.arch(at(v), 2.6, 2, 3.9, warm("b87a4a") if i % 3 == 1 else DARK, .06, 8 if m.detail else 4)
                if m.detail:
                    m.rail([low.pt(at(v)+1.25*cos(pi*j/8), 5.5+1.25*sin(pi*j/8), .12) for j in range(9)], .12, TRIM, 4)
            if m.detail:
                if v+2.6 < BACK-1:
                    high.box(at(v+2.6), 12.4, .5, .3, EAVES-13.2, DEEP, .1)
                    low.box(at(v+2.6), 0, .6, .4, 7.9, DEEP, .1)
    chapels(m)
    # Rear side rooms and the round apse.
    half, y0, y1 = SIDE
    for s in (-1, 1):
        x = s*(half+AISLE-1)/2
        w = half-AISLE+1
        m.box(x, (y0+y1)/2, 0, w, y1-y0, 7.2, PINK, bottom=False, top=TILE)
        a = [(s*(half+.4), y0-.3, 7.1), (s*(half+.4), y1+.3, 7.1), (s*AISLE, y1+.3, 8.7), (s*AISLE, y0-.3, 8.7)]
        m.quad(*(a if s > 0 else a[::-1]), TILE)
        wall = m.wall((half, y0), (half, y1)) if s > 0 else m.wall((-half, y1), (-half, y0))
        for i in range(4):
            wall.arch(wall.length*(i+.5)/4, 2.4, 1.6, 3.3, warm("b87a4a") if i == 2 else DARK, .06, 6 if m.detail else 4)
        wall.box(wall.length/2, 6.7, wall.length, .5, .4, TRIM, .1)
    n = 12 if m.detail else 7
    ring = [(5.2*cos(pi*i/n), BACK+3*sin(pi*i/n)) for i in range(n+1)]
    m.prism(ring, 0, 15.5, PINK, cap=False)
    m.prism([(x*1.06, BACK+(v-BACK)*1.1) for x, v in ring], 15.3, 15.8, TRIM, bottom=True)
    for a, b in zip(ring, ring[1:]):
        m.tri((*a, 15.8), (*b, 15.8), (0, BACK, 20), TILE)


def chapels(m):
    """An eight-sided domed chapel on each side, just behind the front."""
    n = 8
    for s in (-1, 1):
        x, y = s*12.3, -12.0
        m.column(x, y, 0, 3.5, 8.4, PINK, n, phase=pi/8, cap=False)
        m.column(x, y, 8.3, 3.8, .45, TRIM, n, phase=pi/8)
        m.dome(x, y, 8.7, 3.25, 4.1, SLATE, 16 if m.detail else 8, 6 if m.detail else 3)
        turret(m, x, y, 12.5, .75, 13.6, 19.2)
        for i in range(n):
            a = tau*i/n
            c, t = (cos(a), sin(a)), (-sin(a), cos(a))
            def p(u, out, z):
                return (x+c[0]*(3.23+out)+t[0]*u, y+c[1]*(3.23+out)+t[1]*u, z)
            if c[0]*s < -.8:
                continue
            m.tri(p(-1.35, .3, 8.7), p(1.35, .3, 8.7), p(0, .3, 10.4), PINK)
            m.tri(p(-1.35, .3, 8.7), p(0, .3, 10.4), p(0, -1.2, 10.4), TRIM)
            m.tri(p(1.35, .3, 8.7), p(0, -1.2, 10.4), p(0, .3, 10.4), TRIM)
            w = m.wall(p(-1.3, 0, 0)[:2], p(1.3, 0, 0)[:2])
            w.arch(1.3, 2.4, 1.1, 4.6, SCREEN, .08, 8 if m.detail else 4)
            if m.detail:
                w.box(1.3, 7.1, 2.5, .3, .25, TRIM, .08)


def forecourt(m):
    m.box(0, -33, 0, 34, 7.4, .08, pavers("b7a79c"), bottom=False)
    # Pink gate piers and low railing on the street side.
    for i in range(9):
        x = -16+4*i
        m.box(x, -36.2, 0, .8, .8, 2.1, PINK, bottom=False)
        m.box(x, -36.2, 2.1, 1.05, 1.05, .25, TRIM)
        if m.detail and i < 8 and i not in (3, 4):
            m.box(x+2, -36.2, 0, 3.2, .3, .6, DEEP, bottom=False)
            m.beam((x+.4, -36.2, 1.6), (x+3.6, -36.2, 1.6), .06, GOLD, 4)
            for k in range(6):
                m.beam((x+.7+k*.52, -36.2, .6), (x+.7+k*.52, -36.2, 1.6), .03, GOLD, 3)
    if m.detail:
        for s in (-1, 1):
            m.tree(s*8.5, -31.5, 0, 7, "palm")


def build(m):
    tower(m)
    front(m)
    body(m)
    forecourt(m)
    for x, y, z, r in ((0, -33, 4, 9), (-8, -28, 3, 8), (8, -28, 3, 8), (0, -31.5, 20, 9), (0, -31.5, 32, 8),
                       (-15.5, -12, 3, 7), (15.5, -12, 3, 7)):
        m.light(x, y, z, r, "ffd3b0")
