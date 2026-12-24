"""Gilman Hall, Johns Hopkins University, Baltimore.

Plan and roof levels come from the 2014 USGS lidar grid. X runs from the
Bowman Drive apse to the portico on the quad, Y along the front. Heights are
written on a site level of 70 m and lowered to the local ground at the end.
"""
from math import asin, cos, sin, pi, radians
from art import brick, ashlar, glass, warm, metal, shingle, lit_stone, pavers, circle, rectangle

PLACE = dict(name="Gilman Hall", at=[-76.62157989, 39.32898199], angle=2.73,
             group="attraction", view=[6, 0, 15, 19.0, 60, -52], detail=60,
             replace=[], anchor=[21.3, 0, 45])

GRADE = 2.125                       # displayed ground here, above the 70 m level
W, E, N, S = -26, 25.7, 25.9, -27.8       # eaves of the main ring
BW, BE, BN, BS = -16.2, 20, 32, -32.8     # north and south blocks
RN, RS, RE = 16.65, -17.45, 16.5          # ridge lines
EAVE, RIDGE = 18.9, 24.35

RED = brick("a55c49")
MARBLE = ashlar("ddd8cb")
WHITE = "f1efe7"
TRIM = lit_stone("f1ede2")
SLATE = shingle("85837d")
DARK = metal("4b4744")
COPPER = metal("65503f")
DECK = "dbdad4"
PANE = glass("40505c")
ROOM = warm("51555a")


def up(m, points, paint):
    """A roof plane, always wound to face the sky."""
    a, b, c = points[:3]
    if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
        points = points[::-1]
    for i in range(1, len(points)-1):
        m.tri(points[0], points[i], points[i+1], paint)


def occupied(*key):
    n = 17
    for k in key:
        n = (n*31+int(k)*47+11) % 101
    return n < 20


def opening(f, s, z, w, h, key, *, arched=False, sill=True, stone=False):
    """White timber sash with a keystone, one lit room in five."""
    m = f.model
    pane = ROOM if occupied(*key) else PANE
    out = .14 if stone else 0
    if arched:
        n = 8 if m.detail else 4
        f.arch(s, z-.12, w+.36, h+.3, WHITE, .05, n)
        f.arch(s, z, w, h, pane, .1, n)
    else:
        f.panel(s, z-.12, w+.34, h+.28, WHITE, .05+out)
        f.panel(s, z, w, h, pane, .1+out)
    if not m.detail:
        return
    f.panel(s, z, .07, h-.02, WHITE, .14+out)
    for t in ((.3, .62) if arched else (.5,)):
        f.panel(s, z+h*t-.04, w, .09, WHITE, .15+out)
    if sill:
        f.box(s, z-.3, w+.62, .3, .2, TRIM, .12+out)
    if not stone:
        f.panel(s, z+h+.14, .34, .5, TRIM, .13)


def dormer(f, s, inset, z):
    """Round-headed dormer. It runs back until it meets the slates."""
    m = f.model
    r, body, back = .72, 1.15, 3.1
    n = 6 if m.detail else 2
    ring = [(r, 0)]+[(r*cos(pi*i/n), body+r*sin(pi*i/n)) for i in range(n+1)]+[(-r, 0)]
    front = [f.pt(s+a, z+b, -inset) for a, b in ring]
    rear = [f.pt(s+a, z+b, -inset-back) for a, b in ring]
    for i in range(len(ring)-1):
        m.quad(front[i], rear[i], rear[i+1], front[i+1], DARK)
    for i in range(1, len(ring)-1):
        m.tri(front[0], front[i], front[i+1], WHITE)
    f.arch(s, z+.18, .92, 1.45, PANE, .04-inset, n)
    if m.detail:
        f.panel(s, z+.18, .06, 1.4, WHITE, .07-inset)
        f.panel(s, z+.95, .9, .07, WHITE, .07-inset)


def balustrade(m, x, y, side, z, h, urn):
    """Square roof railing with corner pedestals and plain urns."""
    for f in m.walls(rectangle(x, y, side, side)):
        f.box(side/2, z+h-.17, side, .2, .17, WHITE)
        f.box(side/2, z, side, .2, .16, WHITE)
        n = round(side/.42)
        if m.detail:
            for i in range(1, n):
                f.panel(i*side/n, z+.16, .13, h-.33, WHITE, 0)
        f.box(0, z, .5, .5, h+.08, WHITE)
        if m.detail:
            m.lathe(*f.xy(0), [(.13, z+h+.08), (.27, z+h+.08+urn*.55), (.1, z+h+.08+urn*.8),
                               (0, z+h+.08+urn)], WHITE, 6)


def shell(m):
    i = .55
    w, e, n, s = W+i, E-i, N-i, S+i
    bw, be, bn, bs = BW+i, BE-i, BN-i, BS+i
    plan = [(e, s), (e, n), (be, n), (be, bn), (bw, bn), (bw, n), (w, n), (w, 7.4+i),
            (-13, 7.4+i), (-13, -7.1-i), (w, -7.1-i), (w, s), (bw, s), (bw, bs), (be, bs), (be, s)]
    m.prism(plan, -1.6, 18.3, RED, cap=False)
    walls = m.walls(plan)
    for k, f in enumerate(walls):
        L = f.length
        if k in (7, 8, 9):
            f.box(L/2, 18.1, L, .3, .8, WHITE)
            continue
        base = 8.2 if k == 0 else 5.05
        f.box(L/2, -1.6, L+.32, .32, base+1.6, MARBLE, 0)
        f.panel(L/2, 13.75, L, .3, TRIM, .1)
        f.box(L/2, 17.75, L+.5, .5, .36, WHITE, 0)
        f.box(L/2, 18.4, L+1.12, 1.12, .5, WHITE, 0)
        if m.detail:
            f.box(L/2, base-.04, L+.5, .5, .24, TRIM, 0)
            c = max(2, round(L/1.35))
            for j in range(c):
                f.box((j+.5)*L/c, 18.1, .42, .5, .3, WHITE, .27)
    # Quad front: five bays each side of the portico, two storeys.
    f = walls[0]
    for side in (-1, 1):
        for j in range(5):
            u = -s+side*(8.95+3.72*j)
            opening(f, u, 9.55, 1.75, 2.95, (1, side+1, j))
            opening(f, u, 14.55, 1.75, 2.8, (2, side+1, j))
            if m.detail:
                f.panel(u, 13.1, 1.5, .5, TRIM, .06)
    # Bowman Drive wings, above the marble basement.
    for k in (6, 10):
        f = walls[k]
        for j in range(4):
            u = f.length*(j+.5)/4
            opening(f, u, 1.75, 1.75, 2.45, (3, k, j), stone=True)
            opening(f, u, 5.75, 2.1, 2.85, (4, k, j))
            opening(f, u, 9.75, 2.35, 3.75, (5, k, j), arched=True)
            opening(f, u, 14.75, 1.45, 2.5, (6, k, j))
            if m.detail:
                f.panel(u, 8.93, 2.1, .52, TRIM, .06)
    # Side blocks and the short returns beside them.
    for k, count in ((3, 9), (13, 9), (5, 2), (11, 2), (4, 1), (12, 1)):
        f = walls[k]
        for j in range(count):
            u = f.length*(j+.5)/count
            if f.xy(u)[0] < -2:
                opening(f, u, 1.75, 1.6, 2.45, (3, k, j), stone=True)
            opening(f, u, 5.75, 1.75, 2.85, (4, k, j))
            opening(f, u, 10.1, 1.75, 2.9, (5, k, j))
            opening(f, u, 14.75, 1.65, 2.6, (6, k, j))
    # Low flat links at the two quad corners, where the arcades begin.
    for x, y, dx, dy in ((22.2, 28, 4.4, 5.4), (22.8, -29.9, 4.8, 5.8)):
        m.box(x, y, -1.6, dx, dy, 15.4, RED, top=DECK)
        m.box(x, y, 13.75, dx+.5, dy+.5, .6, WHITE)
        g = m.wall((x+dx/2, y-dy/2), (x+dx/2, y+dy/2))
        opening(g, dy/2, 9.55, 1.6, 2.7, (7, y > 0, 0))
        far = m.wall((x+dx/2, y+dy/2), (x-dx/2, y+dy/2)) if y > 0 else m.wall((x-dx/2, y-dy/2), (x+dx/2, y-dy/2))
        for g in (g, far):
            g.box(g.length/2, -1.6, g.length+.2, .3, 9.8, MARBLE)
        opening(far, dx/2, 9.55, 1.6, 2.7, (7, y > 0, 1))
    for k, count in ((3, 5), (13, 5)):
        for j in range(count):
            f = walls[k]
            dormer(f, f.length*(.17+.66*j/(count-1)), .75, 19.75)
    for k in (6, 10):
        for j in (.33, .67):
            dormer(walls[k], walls[k].length*j, .9, 19.75)
    for side in (-1, 1):
        for v in (8.4, 14.4, 20.4):
            dormer(walls[0], -s+side*v, .9, 19.75)


def roofs(m):
    e, r = EAVE, RIDGE
    wn, ws = W+9.3, W+10.3
    # Outer slopes of the ring.
    up(m, [(W, N, e), (W, 7.4, e), (wn, RN, r)], SLATE)
    up(m, [(E, N, e), (W, N, e), (wn, RN, r), (RE, RN, r)], SLATE)
    up(m, [(E, S, e), (E, N, e), (RE, RN, r), (RE, RS, r)], SLATE)
    up(m, [(W, S, e), (E, S, e), (RE, RS, r), (ws, RS, r)], SLATE)
    up(m, [(W, -7.1, e), (W, S, e), (ws, RS, r)], SLATE)
    # Inner slopes, stopped by the white deck round the skylight.
    d, x0, x1, y0, y1 = 21.9, -13, 12.2, -13, 12.45
    up(m, [(W, 7.4, e), (x0, 7.4, e), (x0, RN, r), (wn, RN, r)], SLATE)
    up(m, [(W, -7.1, e), (ws, RS, r), (x0, RS, r), (x0, -7.1, e)], SLATE)
    up(m, [(x0, RN, r), (x0, y1, d), (x1, y1, d), (RE, RN, r)], SLATE)
    up(m, [(x1, y1, d), (x1, y0, d), (RE, RS, r), (RE, RN, r)], SLATE)
    up(m, [(x1, y0, d), (x0, y0, d), (x0, RS, r), (RE, RS, r)], SLATE)
    m.cap([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], d, DECK)
    m.box(x0, -.25, 15, .5, 25.2, 7.35, "c9c5bb", top=WHITE)
    m.box(-2, 14, d, 16, 4.6, 2.25, DECK)
    m.box(-2, -16.3, d, 16, 2.4, 2.2, DECK)
    # North and south blocks: steep slates round a flat white top.
    for top, ey, fy, my in ((22.6, BN, 26.4, 19.5), (22.55, BS, -28, -20.8)):
        a, b = -10.6, 14.4
        up(m, [(BW, ey, e), (BE, ey, e), (b, fy, top), (a, fy, top)], SLATE)
        up(m, [(BW, ey, e), (a, fy, top), (a, my, top), (BW, my, e)], SLATE)
        up(m, [(BE, ey, e), (BE, my, e), (b, my, top), (b, fy, top)], SLATE)
        up(m, [(a, fy, top), (b, fy, top), (b, my, top), (a, my, top)], DECK)
    # Chimneys measured above the ridges.
    for x, y, w, l in ((-10.4, 15.2, 2.7, 1.5), (-9.8, -16.2, 2.7, 1.5), (19.2, 24.2, 2.5, 1.5),
                       (21.8, -25.2, 1.5, 2.3), (13, 8.2, 1.7, 1.3), (12.2, -9.6, 1.7, 1.3)):
        m.box(x, y, 19, w, l, 6.75, RED)
        m.box(x, y, 25.75, w+.26, l+.26, .35, TRIM, top="6b625a")


def skylight(m):
    """Barrel of glass over the courtyard, with its axis across the ring."""
    x0, x1, yc, half, z0, rise = -8.6, 9, -.4, 8.6, 22.9, 2.45
    m.box((x0+x1)/2, yc, 21.9, x1-x0+.5, 2*half+.5, 1, WHITE)
    n = 10 if m.detail else 6
    R = (half*half+rise*rise)/(2*rise)
    span = asin(half/R)
    arc = [(yc+R*sin(span*(2*i/n-1)), z0+rise-R+R*cos(span*(2*i/n-1))) for i in range(n+1)]
    blue = glass("7c9cab")
    for (a, p), (b, q) in zip(arc, arc[1:]):
        up(m, [(x0, a, p), (x1, a, p), (x1, b, q), (x0, b, q)], blue)
        m.tri((x1, a, z0), (x1, b, z0), (x1, b, q), blue)
        m.tri((x1, a, z0), (x1, b, q), (x1, a, p), blue)
        m.tri((x0, b, z0), (x0, a, z0), (x0, a, p), blue)
        m.tri((x0, b, z0), (x0, a, p), (x0, b, q), blue)
    ribs = 8 if m.detail else 2
    for j in range(ribs+1):
        x = x0+(x1-x0)*j/ribs
        for (a, p), (b, q) in zip(arc, arc[1:]):
            m.wire((x, a, p+.05), (x, b, q+.05), .06, WHITE)
    for a, p in arc[1:-1]:
        m.wire((x0, a, p+.05), (x1, a, p+.05), .05, WHITE)
    if m.detail:
        for j in range(5):
            m.column(-10.9, -4.4+2.2*j, 21.9, .62, .55, "8f918f", 8, cap="4c5052")


def apse(m):
    """Library reading room on Bowman Drive, over a marble terrace."""
    cx, cy, r = -25, .15, 7.7
    # Wide facets take the windows and narrow ones turn the curve.
    turns = [90]
    for bay in range(5):
        turns += [90+36*bay+9.5, 90+36*bay+26.5]
    turns += [270]
    ring = [(cx+r*cos(radians(t)), cy+r*sin(radians(t))) for t in turns]
    smooth = lambda q, n=18: [(cx+q*cos(pi/2+pi*i/n), cy+q*sin(pi/2+pi*i/n)) for i in range(n+1)]
    n = 18 if m.detail else 9
    m.prism(ring, 3.5, 16.3, RED, cap=False)
    m.prism(smooth(r+.12, n), 15.85, 16.3, WHITE, cap=False)
    m.prism(smooth(r+.12, n), 16.3, 16.65, WHITE, cap=False, roof=smooth(r+.62, n))
    m.prism(smooth(r+.62, n), 16.65, 17, WHITE)
    m.prism(smooth(r-.35, n), 17, 17.85, DARK, cap=False)
    m.prism(smooth(r-.35, n), 17.85, 19.1, DARK, roof=smooth(1.4, n))
    terrace = smooth(10.9, n)
    m.prism(terrace, -1.6, 4.45, MARBLE, cap=pavers("bdb3a5"))
    for f in m.walls(terrace):
        f.box(f.length/2, 4.2, f.length+.05, .36, .28, TRIM, .02)
        if m.detail:
            f.box(f.length/2, 5.2, f.length, .09, .09, "35383a", -.15)
            for j in range(4):
                f.panel(f.length*(j+.5)/4, 4.45, .06, .75, "35383a", -.15)
    for bay, f in enumerate(m.walls(ring)[1:10:2]):
        L = f.length
        opening(f, L/2, 5.75, 1.75, 2.85, (8, bay, 1))
        opening(f, L/2, 9.9, 1.98, 4.45, (9, bay, 2), arched=True)
        if m.detail:
            f.panel(L/2, 8.95, 1.8, .52, TRIM, .06)
    for bay in range(5):
        a = pi/2+pi*(bay+.5)/5
        x, y = cx+10.9*cos(a), cy+10.9*sin(a)
        t = (-sin(a), cos(a))
        f = m.wall((x-t[0]*1.1, y-t[1]*1.1), (x+t[0]*1.1, y+t[1]*1.1))
        opening(f, 1.1, 1.75, 1.45, 2.05, (10, bay, 3), stone=True, sill=False)
    # Low gabled hall joining the apse to the ring.
    y0, y1, yr = -7.6, 7.9, .15
    m.box(-19.2, yr, -1.6, 12.6, y1-y0, 17.6, RED, top=False)
    m.box(-25.4, yr, 15.75, .5, y1-y0, .7, WHITE)
    for a in (y0, y1):
        up(m, [(-25.5, a, 16), (-13, a, 16), (-13, yr, 18.9), (-25.5, yr, 18.9)], DARK)
    for x in (-25.65, -25.3):
        for g in ([(x, y1, 16.2), (x, y0, 16.2), (x, y0, 17.5)],
                  [(x, y1, 16.2), (x, y0, 17.5), (x, yr, 20)],
                  [(x, y1, 16.2), (x, yr, 20), (x, y1, 17.5)]):
            m.tri(*(g if x < -25.5 else g[::-1]), RED)
    m.beam((-25.48, y0, 17.5), (-25.48, yr, 20.05), .2, TRIM, 4)
    m.beam((-25.48, yr, 20.05), (-25.48, y1, 17.5), .2, TRIM, 4)


def tower(m):
    x, y = 21.3, 0
    m.box(x, y, 18, 8.5, 8.5, 8.3, RED, top=False)
    m.box(x, y, 26.1, 8.9, 8.9, .4, WHITE)
    m.box(x, y, 26.75, 9.9, 9.9, .55, WHITE)
    for k, f in enumerate(m.walls(rectangle(x, y, 8.5, 8.5))):
        opening(f, 4.25, 22.1 if k != 3 else 23, 1.55, 2.85 if k != 3 else 2.3, (11, k, 1), arched=True)
        if m.detail:
            for j in range(9):
                f.box(8.5*(j+.5)/9, 26.5, .4, .55, .25, WHITE, .3)
            for a in (.55, 7.95):
                f.box(a, 21, .5, .16, 5.1, RED, .04)
    balustrade(m, x, y, 8.7, 27.3, 1.05, 1.15)
    # White clock stage.
    m.box(x, y, 27.3, 6.3, 6.3, 1.1, WHITE)
    m.box(x, y, 28.4, 5.9, 5.9, 5.3, WHITE, top=False)
    m.box(x, y, 33.5, 6.3, 6.3, .35, WHITE)
    m.box(x, y, 33.85, 6.95, 6.95, .45, WHITE)
    for f in m.walls(rectangle(x, y, 5.9, 5.9)):
        for a in (.42, 1.12, 4.78, 5.48) if m.detail else (.7, 5.2):
            f.box(a, 28.4, .42, .2, 5.1, WHITE, .06)
        if m.detail:
            f.box(2.95, 28.95, 2.3, .12, .5, WHITE, .05)
            f.clock(2.95, 31.35, .92, .1, ink="33383c", hour=10, minute=10)
            for i in range(20):
                a, b = 2*pi*i/20, 2*pi*(i+1)/20
                m.beam(f.pt(2.95+1.15*cos(a), 31.35+1.15*sin(a), .06),
                       f.pt(2.95+1.15*cos(b), 31.35+1.15*sin(b), .06), .07, "dedbd0", 4)
        else:
            c = f.pt(2.95, 31.35, .1)
            for i in range(8):
                a, b = 2*pi*i/8, 2*pi*(i+1)/8
                m.tri(c, f.pt(2.95+cos(a), 31.35+sin(a), .1), f.pt(2.95+cos(b), 31.35+sin(b), .1), "b9babb")
    balustrade(m, x, y, 6.1, 34.3, .95, .85)
    # Octagonal belfry and copper dome.
    m.box(x, y, 34.3, 4.9, 4.9, 1.4, WHITE)
    q = pi/8
    m.prism(circle(x, y, 2.5, 8, q), 35.7, 36.7, WHITE)
    drum = circle(x, y, 2.12, 8, q)
    m.prism(drum, 36.7, 40.3, WHITE, cap=False)
    for f in m.walls(drum):
        f.arch(f.length/2, 37.15, .82, 2.55, "2f3436", .05, 6 if m.detail else 3)
        if m.detail:
            f.box(0, 36.7, .26, .26, 3.5, WHITE, .03)
            f.box(f.length/2, 37.1, .8, .1, .1, WHITE, .08)
            f.box(f.length/2, 37.75, .8, .1, .1, WHITE, .08)
    m.prism(circle(x, y, 2.3, 8, q), 40.2, 40.5, WHITE)
    m.prism(circle(x, y, 2.6, 8, q), 40.5, 40.85, WHITE)
    m.dome(x, y, 40.85, 2.2, 1.9, COPPER, 16 if m.detail else 8, 5 if m.detail else 3)
    m.column(x, y, 42.6, .5, .9, COPPER, 8)
    m.lathe(x, y, [(.66, 43.5), (.5, 43.75), (.12, 44.3), (.06, 45.9)], COPPER, 8 if m.detail else 4)
    if m.detail:
        m.box(x, y, 44.95, 1.15, .07, .07, COPPER)
        m.box(x, y, 44.95, .07, 1.15, .07, COPPER)
        m.box(x, y, 45.75, .1, 1.3, .34, COPPER)


def portico(m):
    f = m.wall((25.2, -10), (25.2, 10))
    floor, top = 8.2, 16.75
    m.box(29.7, 0, 2, 9, 12.6, floor-2, MARBLE, top=TRIM)
    n = 12 if m.detail else 6
    for x, y in [(33.1, v) for v in (-5.35, -2.1, 2.1, 5.35)]+[(29.4, -5.35), (29.4, 5.35)]:
        m.column(x, y, floor+.3, .52, top-floor-.75, WHITE, n, .43, cap=False)
        m.box(x, y, floor, 1.3, 1.3, .16, WHITE)
        m.column(x, y, floor+.16, .62, .16, WHITE, n)
        m.column(x, y, top-.47, .44, .25, WHITE, n, .6)
        m.box(x, y, top-.22, 1.22, 1.22, .22, WHITE)
    m.box(29.5, 0, top, 8.6, 12, 1.35, WHITE)
    m.box(29.6, 0, 18.1, 9, 12.8, .55, WHITE)
    x0, x1, z, peak = 20, 34.1, 18.65, 21.3
    for a in (-6.4, 6.4):
        up(m, [(x0, a, z), (x1, a, z), (x1, 0, peak), (x0, 0, peak)], SLATE)
        m.beam((x1-.02, a, z+.03), (x1-.02, 0, peak+.03), .2, WHITE, 5)
    m.tri((33.8, -6.4, z), (33.8, 6.4, z), (33.8, 0, peak), WHITE)
    if m.detail:
        g = m.wall((34.1, -6.2), (34.1, 6.2))
        for j in range(14):
            g.box(12.4*(j+.5)/14, 17.9, .36, .4, .24, WHITE, -.1)
    # Marble doorcase, balcony and the tall window over it.
    f.box(10, floor, 3.7, .35, 5, TRIM, .12)
    f.arch(10, floor, 2.3, 3.9, WHITE, .33, 10 if m.detail else 4)
    f.arch(10, floor+2.55, 1.9, 1.2, ROOM, .38, 8 if m.detail else 4)
    for s in (-1, 1):
        f.panel(10+.5*s, floor+.95, .7, 1.4, ROOM, .38)
        opening(f, 10+3.5*s, floor+1.5, .9, 1.7, (12, s+1, 0))
    f.box(10, 13.2, 4, 1.1, .24, TRIM, .5)
    f.box(10, 14.3, 3.9, .07, .08, "35383a", 1)
    if m.detail:
        for j in range(17):
            f.panel(10+3.8*(j/16-.5), 13.44, .05, .86, "35383a", 1)
    opening(f, 10, 13.7, 1.7, 2.9, (12, 5, 2))
    # Eight risers to the quad level, then a landing down to displayed ground.
    k = 8 if m.detail else 4
    for j in range(k):
        m.box(34.2+3.6*(j+.5)/k, 0, 2, 3.6/k, 12.6, floor-2-1.3*(j+1)/(k+1), TRIM)
    m.box(38.1, 0, 2, 7.8, 17, 4.88, MARBLE, top=pavers("d9d4c8"))
    k = 9 if m.detail else 4
    for j in range(k):
        m.box(42+3.2*(j+.5)/k, 0, 2, 3.2/k, 17, 4.88-2.1*(j+1)/(k+1), TRIM)
    # Ramp terraces along the front, with their iron guard rails.
    for s, end in ((-1, 26.9), (1, 25)):
        l = end-8.5
        y = s*(8.5+l/2)
        m.box(27.1, y, 1, 3.8, l, 5.9, MARBLE, top=pavers("b99a86"))
        g = m.wall((28.9, y-l/2), (28.9, y+l/2))
        for h in (7.35, 7.85):
            g.box(l/2, h, l, .07, .07, "35383a")
        if m.detail:
            for j in range(20):
                g.panel(l*(j+.5)/20, 6.9, .07, .95, "35383a", 0)
    for y in (-3.7, 3.7):
        m.light(31.3, y, 15.6, 7, "ffcf94")
    for y in (-9.4, 9.4):
        m.column(40.6, y, 2, .24, 3.7, "35383a", 6)
        m.column(40.6, y, 5.7, .08, 3.4, "35383a", 6)
        m.column(40.6, y, 9.1, .22, .6, warm("fff0cc"), 6, .28)
        m.column(40.6, y, 9.7, .34, .3, "35383a", 6, .05)
        m.light(40.6, y, 9.4, 8, "ffcf94", True)


def build(m):
    shell(m)
    roofs(m)
    skylight(m)
    apse(m)
    tower(m)
    portico(m)
    def low(p):
        return p[0], p[1], p[2]-GRADE
    m.faces = [(low(a), low(b), low(c), t) for a, b, c, t in m.faces]
    m.wires = [(low(a), low(b), r, t) for a, b, r, t in m.wires]
    m.lights = [(x, y, z-GRADE, *rest) for x, y, z, *rest in m.lights]
