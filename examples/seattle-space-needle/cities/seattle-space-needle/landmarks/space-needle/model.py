"""Space Needle, 400 Broad Street. Local z = 0 is the plaza at 41.8 m NAVD88.

Heights and radii follow USGS 2021 lidar. Three pairs of legs stand on axes at
30, 150 and 270 degrees. The three SkyLine wings and the lifts face between them.
"""
from math import cos, sin, radians, pi, tau
from art import circle, clear_glass, edges, glass, lit, metal, washed, window

PLACE = dict(name="Space Needle", at=[-122.34928374, 47.62050386], angle=0,
             group="attraction", view=[0, 0, 90, 17.3, 64, 24], anchor=[0, 0, 186],
             replace=[circle(0, 0, 20.9, 24)],
             lot=dict(ground=circle(0, 0, 26.5, 32), surface="plaza"))

CREAM = washed("f3e6c8")
WHITE = washed("f4ecd9")
ROOF = metal("e9e7df")
BRONZE = metal("77705a")
STEEL = metal("3c3a38")
BRACE = metal("69635b")
DARK = metal("30343a")
GLASS = glass("344a58")
PANE = glass("4a6470")
ROOM = window("ffd6a0")
CAB = metal("c1a066")
DECK = "aaa79e"

# height, outer face from the axis, outer edge of the pair, width of one leg
LEG = [(0, 16.1, 3.6, 1.75), (15, 14.6, 3.4, 1.7), (30, 12.65, 3.2, 1.65),
       (45, 10.95, 3.05, 1.6), (60, 9.25, 2.9, 1.55), (72, 7.8, 2.75, 1.5),
       (84, 6.5, 2.6, 1.45), (94, 5.5, 2.5, 1.4), (101, 4.9, 2.4, 1.35),
       (108, 4.75, 2.35, 1.3), (117, 4.75, 2.35, 1.3), (124, 5.05, 2.55, 1.25),
       (131, 5.9, 3.15, 1.1), (138, 7.3, 4.1, 1), (146.4, 9.4, 5.2, .9)]
RUNGS = (20.3, 30.4, 40.5, 50.7, 61.4, 71.6, 82.1)
AXES = [radians(a) for a in (30, 150, 270)]


def at(axis, u, v):
    return u*cos(axis)-v*sin(axis), u*sin(axis)+v*cos(axis)


def leg(z):
    for a, b in zip(LEG, LEG[1:]):
        if z <= b[0]:
            t = (z-a[0])/(b[0]-a[0])
            return [p+(q-p)*t for p, q in zip(a[1:], b[1:])]
    return LEG[-1][1:]


def loft(m, rings, paint):
    for (a, z), (b, top) in zip(rings, rings[1:]):
        m.sides(a, z, b, top, paint)


def under(m, ring, z, paint):
    """A ceiling, seen from below. The ring surrounds the center."""
    for a, b in edges(ring):
        m.tri((0, 0, z), (*b, z), (*a, z), paint)


def bar(m, a, b, z, wide, high, paint):
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = (dx*dx+dy*dy)**.5
    x, y = -dy/n*wide/2, dx/n*wide/2
    ring = [(a[0]-x, a[1]-y), (b[0]-x, b[1]-y), (b[0]+x, b[1]+y), (a[0]+x, a[1]+y)]
    m.prism(ring, z-high, z, paint, bottom=True)


def legs(m):
    stations = LEG if m.detail else [LEG[i] for i in (0, 3, 5, 7, 8, 10, 12, 14)]
    for axis in AXES:
        for side in (-1, 1):
            rings = []
            for z, u, v, w in stations:
                p, q = sorted((side*v, side*(v-w)))
                rings.append(([at(axis, *c) for c in
                               ((u-1.1, p), (u, p), (u, q), (u-1.1, q))], z))
            loft(m, rings, CREAM)
        for z in RUNGS:
            u, v, w = leg(z-.7)
            m.box(*at(axis, u-.62, 0), z-1.4, .9, 2*(v-w)+.1, 1.4, CREAM, axis)
        # The pair joins in a solid plate, with an arch below and a fork above.
        web = [z for z in (91, 101, 108, 117, 125)]
        rings = []
        for z in web:
            u, v, w = leg(z)
            rings.append(([at(axis, *c) for c in ((u-.8, w-v), (u-.13, w-v), (u-.13, v-w), (u-.8, v-w))], z))
        loft(m, rings, CREAM)
        for z, sign in ((91, -1), (125, 1)):
            u, v, w = leg(z)
            uu, vv, ww = leg(z+sign*3)
            for s in (-1, 1):
                for d in (.13, .8):
                    a, b, c = ((*at(axis, u-d, 0), z), (*at(axis, u-d, s*(v-w)), z),
                               (*at(axis, uu-d, s*(vv-ww)), z+sign*3))
                    m.tri(*((a, b, c) if s*sign*(1 if d < .5 else -1) > 0 else (b, a, c)), CREAM)
    for z, high in ((61.4, 1.5), (28.6, 1.5)):
        u, v, _ = leg(z)
        points = [at(a, u-.7, s*(v-.4)) for a in AXES for s in (-1, 1)]
        for i in (1, 3, 5):
            bar(m, points[i], points[(i+1) % 6], z, .7, high, CREAM)
        if z > 50:
            m.prism(points, z-.5, z-.25, DECK, bottom=m.detail)


def core(m):
    m.prism(circle(0, 0, 2.7, 6), 5, 147.2, STEEL, cap=False)
    if m.detail:
        ring = circle(0, 0, 3.05, 6)
        levels = [10.9+9.7*i for i in range(15)]
        for i, (a, b) in enumerate(edges(ring)):
            m.beam((*a, 8), (*a, 147), .2, STEEL, 4)
            for j, (z, top) in enumerate(zip(levels, levels[1:])):
                m.beam((*a, top), (*b, top), .12, BRACE, 3)
                p, q = (a, b) if (i+j) % 2 else (b, a)
                m.beam((*p, z), (*q, top), .11, BRACE, 3)
    for axis, z in zip((pi/2, pi*7/6, pi*11/6), (118, 66, 14)):
        x, y = at(axis, 3.75, 0)
        m.box(x, y, z, 1.7, 2.5, 3.3, CAB, axis)
        m.box(x, y, z+1.35, 1.78, 2.2, 1.1, GLASS, axis, top=False, bottom=False)


def wings(out, half):
    """Three square-ended wings. Neighbors meet at a notch on each leg axis."""
    ring = []
    for axis in (pi/2, pi*7/6, pi*11/6):
        ring += [at(axis, out, -half), at(axis, out, half), at(axis+pi/3, half/cos(pi/6), 0)]
    return ring


def skyline(m):
    soffit = [(9.9, 28.2), (12.6, 29.1), (13.8, 30.1), (14.2, 31.2)]
    under(m, wings(9.9, 8), 28.2, CREAM)
    loft(m, [(wings(r, 8), z) for r, z in soffit], CREAM)
    m.sides(wings(14.05, 7.95), 31.2, wings(14.4, 8), 33.7, GLASS)
    loft(m, [(wings(14.65, 8.15), 33.7), (wings(14.65, 8.15), 34.25), (wings(9, 7.6), 36.1)], WHITE)
    m.cap(wings(9, 7.6), 36.1, WHITE)
    for k, axis in enumerate((pi/2, pi*7/6, pi*11/6)):
        for i in range(8):
            v = -7+2*i
            if (i*5+k*3) % 7 in (1, 4):
                a, b = at(axis, 14.16, v-.8), at(axis, 14.16, v+.8)
                c, d = at(axis, 14.42, v-.8), at(axis, 14.42, v+.8)
                m.quad((*a, 31.5), (*b, 31.5), (*d, 33.5), (*c, 33.5), ROOM)
        if m.detail:
            for i in range(9):
                v = -7.8+1.95*i
                for (r, z), (s, top) in zip(soffit, soffit[1:]):
                    a, b = (*at(axis, r, v), z-.45), (*at(axis, s+.3, v), top-.35)
                    c, d = (*at(axis, s, v), top), (*at(axis, r, v), z)
                    m.quad(a, b, c, d, CREAM)
                    m.quad(d, c, b, a, CREAM)
                m.beam((*at(axis, 14.12, v), 31.2), (*at(axis, 14.45, v), 33.7), .07, WHITE, 3)


def saucer(m):
    n = 48 if m.detail else 24
    def turn(profile, paint):
        m.lathe(0, 0, profile, paint, n)

    under(m, circle(0, 0, 9.4, n), 147, DARK)
    turn([(9.4, 147), (9.3, 146.2), (10.3, 146.2), (10.4, 147.3)], CREAM)
    turn([(10.4, 147.3), (16.3, 150.7)], GLASS)
    turn([(16.3, 150.7), (16.7, 154.4)], GLASS)
    # Fins under the restaurant, 48 in the photos.
    for i in range(n):
        a = tau*(i+.5)/n
        d = .09 if m.detail else .14
        def p(r, z, s=0):
            return *at(a, r, s*d), z
        root, tip, top, back = (10.2, 146.3), (17.5, 150.6), (17.5, 150.95), (10.4, 147.5)
        m.quad(p(*root, -1), p(*tip, -1), p(*top, -1), p(*back, -1), CREAM)
        m.quad(p(*back, 1), p(*top, 1), p(*tip, 1), p(*root, 1), CREAM)
        if m.detail:
            m.quad(p(*root, 1), p(*tip, 1), p(*tip, -1), p(*root, -1), CREAM)
        # A scatter of tables by the glass.
        if i*48//n % 48 in (2, 3, 10, 16, 17, 26, 32, 40, 41):
            b = tau*(i+1)/n
            e = tau*i/n
            m.quad((16.42*cos(e), 16.42*sin(e), 151.3), (16.42*cos(b), 16.42*sin(b), 151.3),
                   (16.7*cos(b), 16.7*sin(b), 153.7), (16.7*cos(e), 16.7*sin(e), 153.7), ROOM)
    turn([(16.7, 154.4), (17.15, 154.5), (17.3, 157.4), (14.5, 157.4)], WHITE)
    # The halo is an open grille held off the deck.
    turn([(20.35, 156.95), (20.45, 156.1), (21, 156.25), (21.03, 157), (20.35, 156.95)], BRONZE)
    for r in ((17.9, 18.65, 19.4) if m.detail else (18.6,)):
        z = 156.05+(r-17.3)*.21
        w = .16 if m.detail else .3
        turn([(r+w, z+.04), (r-w, z)], BRONZE)
        turn([(r-w, z-.02), (r+w, z+.02)], BRONZE)
    for i in range(n):
        x, y = cos(tau*i/n), sin(tau*i/n)
        a, b = (17.25*x, 17.25*y, 156), (20.45*x, 20.45*y, 156.6)
        if m.detail:
            m.beam(a, b, .1, BRONZE, 3)
        else:
            m.wire(a, b, .1, BRONZE)
    # Open deck, leaning glass barrier and roof.
    turn([(14.5, 157.4), (14.5, 160.4)], PANE)
    turn([(16.95, 157.45), (17.4, 160.75)], clear_glass("b9d4dc"))
    turn([(14.5, 160.4), (15.9, 160.5), (15.9, 160.85), (6.2, 164)], ROOF)
    for i in range(0, 24, 3):
        a, b = tau*i/24, tau*(i+1)/24
        m.quad((14.56*cos(a), 14.56*sin(a), 157.7), (14.56*cos(b), 14.56*sin(b), 157.7),
               (14.56*cos(b), 14.56*sin(b), 160), (14.56*cos(a), 14.56*sin(a), 160), ROOM)
    # Mechanical crown and mast.
    turn([(6.2, 163.9), (6.1, 164.7), (8.7, 166.9), (8.7, 167.4), (5.1, 167.85)], ROOF)
    m.column(0, 0, 167.8, 5, 1.4, DARK, n//2, cap=DECK)
    m.column(0, 0, 169.2, 1.7, 2.2, WHITE, 12)
    if m.detail:
        rail = circle(0, 0, 8.45, 24)
        for a, b in edges(rail):
            m.wire((*a, 168.4), (*b, 168.4), .04, BRACE)
            m.wire((*a, 167.4), (*a, 168.4), .04, BRACE)
        for (a, d), (b, e) in edges(list(zip(circle(0, 0, 1, 3), circle(0, 0, .22, 3)))):
            m.beam((*a, 171.4), (*d, 181.6), .13, WHITE, 4, .09)
            for j in range(6):
                s, t = j/6, (j+1)/6
                p = [(x+(u-x)*s) for x, u in zip(a, d)]
                q = [(x+(u-x)*t) for x, u in zip(b, e)]
                m.beam((*p, 171.4+10.2*s), (*q, 171.4+10.2*t), .06, WHITE, 3)
    else:
        m.column(0, 0, 171.4, .8, 10.2, WHITE, 4, .25)
    m.column(0, 0, 181.5, .4, .7, lit("ff4a38"), 8)
    m.column(0, 0, 182.2, .13, 2.2, WHITE, 4, .06)


SPIRAL = [(10, 5.4), (48, 9.25), (90, 9.05), (120, 8.8), (150, 8.4), (180, 7.95), (210, 7.55),
          (240, 7.3), (270, 7), (300, 6.4), (330, 5.9), (370, 5.35)]


def climb(t):
    for (a, z), (b, y) in zip(SPIRAL[1:], SPIRAL[2:]):
        if t <= b:
            return z+(y-z)*(t-a)/(b-a)
    return SPIRAL[-1][1]


def sector(m, start, stop, count, inner, outer, base, top, wall, roof):
    """A curved strip. The last four radii and heights are functions of the angle."""
    def ring(i):
        t = start+(stop-start)*i/count
        x, y = cos(radians(t)), sin(radians(t))
        a, b, z = inner(t), outer(t), top(t)
        low = base(t) if callable(base) else base
        return [(a*x, a*y, low), (b*x, b*y, low), (b*x, b*y, z), (a*x, a*y, z)]
    rows = [ring(i) for i in range(count+1)]
    for p, q in zip(rows, rows[1:]):
        m.quad(p[1], q[1], q[2], p[2], wall)
        m.quad(p[2], q[2], q[3], p[3], roof)
        m.quad(p[3], q[3], q[0], p[0], wall)
        if callable(base) or base > .1:
            m.quad(p[0], q[0], q[1], p[1], wall)
    m.quad(*rows[0], wall)
    m.quad(*rows[-1][::-1], wall)


def pavilion(m):
    n = 40 if m.detail else 20
    fixed = lambda v: lambda t: v
    m.column(0, 0, 0, 9.6, 10.9, PANE, 24 if m.detail else 12, cap=DECK)
    sector(m, 48, 368, n, fixed(9.6), fixed(17), 0, climb, GLASS, "c9ccc8")
    sector(m, 48, 368, n, fixed(17), fixed(20.6), 0, lambda t: climb(t)+.6, GLASS, PANE)
    sector(m, 48, 368, n, fixed(20.6), fixed(20.8), lambda t: climb(t)+.1,
           lambda t: climb(t)+.85, BRACE, BRACE)
    # The spiral runs on outside itself, down the east side.
    low = lambda t: 5.35-(t+4)*.0225
    sector(m, -4, 64, n//4, lambda t: 20.9+max(t, 0)/64*2, lambda t: 24.3+max(t, 0)/64*1.7, 0, low, GLASS, PANE)
    sector(m, 292, 356, n//4, fixed(20.8), fixed(25), 0, lambda t: 2.9-(t-292)*.013, "8d918f", DECK)
    # Entrance canopies.
    sector(m, 80, 98, 3, fixed(20.8), fixed(25), 3.4, fixed(3.7), DARK, PANE)
    sector(m, 256, 284, 4, fixed(20.8), fixed(22.6), 3.05, fixed(3.35), DARK, PANE)
    for i in range(40):
        t = 48+8*i
        a, b = radians(t), radians(t+8)
        if i % 9 in (1, 5) or i in (26, 27):
            p, q = [(20.64*cos(c), 20.64*sin(c)) for c in (a, b)]
            m.quad((*p, .5), (*q, .5), (*q, 3), (*p, 3), ROOM)
        if m.detail:
            x, y = 20.7*cos(a), 20.7*sin(a)
            m.beam((x, y, 0), (x, y, climb(t)+.7), .08, DARK, 3)


def build(m):
    legs(m)
    core(m)
    skyline(m)
    saucer(m)
    pavilion(m)
