"""Lumen Field, Seattle. Twin tied arches, two lens roofs and an open north end.

x is measured from the axis between the arches, y from the middle of the roof.
Heights in the tables are metres above 5.2 m NAVD88, the survey's outside grade.
"""
from bisect import bisect_right
from math import atan2, hypot
from art import (along, ashlar, brick, curtain, display, glass, lit, metal, rectangle,
                 seats, standing_seam, turf)

PLACE = dict(name='Lumen Field', at=[-122.33162225, 47.59514962], angle=0,
             group='stadium', order=8, detail=150, replace=[],
             view=[0, 4, 24, 16.95, 57, 156], anchor=[0, 0, 84])

GRADE = -.3                      # the anchor sits at 5.5 m NAVD88
ARCH = 58.8                      # arch plane, both sides
BAY = 13.1                       # hangers, rakers and west piers

# |y|, inner x, inner z, outer x, outer z of the roof surface
ROOF = [(0, 52.4, 62.2, 114.4, 53.1), (12, 52.5, 62, 114, 53), (28, 52.7, 61.1, 112.2, 52.1),
        (44, 53.1, 59.4, 108.9, 50.8), (60, 53.7, 57.2, 104.1, 48.9), (76, 54.5, 54.3, 97.6, 46.6),
        (92, 55.8, 51.8, 86.7, 44.8), (104, 56.4, 48.8, 73.8, 44.6), (114, 57.4, 45.6, 61.2, 44.8)]
RISE = [(0, 80.2), (12, 79.9), (28, 78.5), (44, 75.8), (60, 72), (76, 66.8), (92, 60.1),
        (108, 51.8), (116, 47), (121, 43.9)]

# Seating edges on the east half, south to north: x, y, z
RAIL = [(0, -62.5, 1), (20, -62, 1), (34, -60, 1), (38.5, -48, 1), (40.6, -20, 1), (41, 0, 1),
        (40.6, 20, 1), (38.5, 48, 1), (36, 60, 1), (21, 64, 1), (0, 65, 1)]
WALK = [(0, -83.5, 7.6), (20, -83, 7.6), (43, -77.5, 7.5), (57.5, -61, 7.5), (61.7, -28, 7.4),
        (63, 0, 7.3), (61.7, 28, 7.4), (58, 58, 7.5), (47, 66, 7), (22, 71.5, 6.3), (0, 72.5, 5.9)]
BACK = [(0, -98, 12.3), (18, -97, 12.2), (48, -87.5, 11.8), (74, -60, 12.9), (78, -30, 12.8),
        (79.3, 0, 12.7), (78, 30, 12.8), (74, 60, 12.9), (66, 75, 16.6), (47, 84, 15.4)]
# The high tier. South ends are surveyed; the back under each roof is an estimate.
FRONT = [(15.5, -100.5, 23.6), (32, -94, 23.6), (53, -84, 23.6), (73, -60, 23.6), (77, -30, 23.6),
         (78, 0, 23.6), (77, 30, 23.6), (73, 60, 23.6), (60, 76, 23.6), (47, 85, 23.6)]
TOP = [(19.5, -125, 41), (32, -122, 41.6), (51.5, -114, 41.6), (92, -82, 41.8), (107.5, -44, 46),
       (112, 0, 48.2), (107.5, 44, 46), (92, 82, 41.8), (70, 102, 40), (55, 101, 39)]
# Outer walls and the terrace on top of them
EDGE = [(47, -122.5, 23.2), (64, -115.5, 23), (86, -99, 23.6), (101, -83, 25.2), (107, -63, 25.9),
        (111.4, -36, 25.9), (112.4, 0, 25.9), (111.4, 36, 25.9), (107, 63, 25.9), (101, 83, 25.2),
        (86, 99, 23.6), (64, 115.5, 23), (57, 121, 23.4)]
INNER = [(44, -113, 23.2), (57, -106, 23), (76, -88, 23.6), (88, -76, 25.2), (93, -60, 25.9),
         (98, -34, 25.9), (100, 0, 25.9), (98, 34, 25.9), (93, 60, 25.9), (88, 76, 25.2),
         (76, 88, 23.6), (57, 106, 23), (52, 109, 23.4)]

navy = seats("37506e")
slate = seats("48637f")
bench = seats("b9bec0")
roofing = standing_seam("4a5f7d")
white = metal("eef1f1")
steel = metal("a9b1b5")
dark = "3a4148"
concrete = "b9b4aa"
terra = brick("a9604c")
panel = ashlar("bfb8aa")
glazing = curtain("587f86")


def table(rows, y):
    y = abs(y)
    k = min(max(bisect_right([r[0] for r in rows], y)-1, 0), len(rows)-2)
    a, b = rows[k], rows[k+1]
    t = (y-a[0])/(b[0]-a[0])
    return [p+(q-p)*t for p, q in zip(a[1:], b[1:])]


def roof_z(x, y):
    a, za, b, zb = table(ROOF, y)
    return za+(zb-za)*(abs(x)-a)/(b-a)


def orient(a, b, c, d, toward):
    """Order a quad so its normal follows `toward`. Edge a-b stays the seat row."""
    u = [q-p for p, q in zip(a, c)]
    v = [q-p for p, q in zip(b, d)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, toward)) < 0:
        a, b, c, d = b, a, d, c
    return a, b, c, d


def face(m, a, b, c, d, paint, toward):
    m.quad(*orient(a, b, c, d, toward), paint)


def flip(path, s):
    return [(s*x, y, z) for x, y, z in path]


def lift(path, z):
    """Constant elevation when z is a number, otherwise relative to the path."""
    return [(x, y, z) for x, y, _ in path]


def strip(m, low, high, paint, toward):
    for a, b, c, d in zip(low, low[1:], high[1:], high):
        way = toward(a, b) if callable(toward) else toward
        face(m, a, b, c, d, paint(a, b) if callable(paint) else paint, way)


def inward(a, b):
    return (-(a[0]+b[0]), -(a[1]+b[1]), 0)


def outward(a, b):
    return (a[0]+b[0], a[1]+b[1], 0)


UP = (0, 0, 1)
DOWN = (0, 0, -1)


def aisles(m, low, high, step):
    """Narrow stair runs laid on the two flat halves of each rake."""
    for q in zip(low, low[1:], high[1:], high):
        a, b, c, d = orient(*q, UP)
        width = hypot(b[0]-a[0], b[1]-a[1])
        n = max(1, round(width/step))

        def run(t):
            """Front, crossing of the fold a-c, and back of one straight edge."""
            p, q = along(a, b, t), along(d, c, t)
            ux, uy, vx, vy = q[0]-p[0], q[1]-p[1], c[0]-a[0], c[1]-a[1]
            k = ((p[0]-a[0])*uy-(p[1]-a[1])*ux)/(vx*uy-vy*ux)
            return [(x, y, z+.14) for x, y, z in (p, along(a, c, k), q)]
        for i in range(n):
            t, e = (i+.5)/n, .5/width
            l, r = run(t-e), run(t+e)
            for j in (0, 1):
                face(m, l[j], r[j], r[j+1], l[j+1], "a8a9a5", UP)


def bowl(m):
    ring = [(x, y) for x, y, _ in RAIL] + [(-x, y) for x, y, _ in RAIL[-2:0:-1]]
    m.cap(ring, .62, turf("3f7a45"))
    for s in (-1, 1):
        rail, walk, back, front, top = (flip(p, s) for p in (RAIL, WALK, BACK, FRONT, TOP))
        strip(m, lift(rail, .3), rail, "2f4c78", inward)
        strip(m, rail, walk, navy, UP)
        deck = [(x, y, z+1) for x, y, z in walk]
        # The walkway wraps to the start of the open north concourse.
        strip(m, walk[:9], deck[:9], concrete, inward)
        strip(m, deck[:9], back[:8]+back[9:10], slate, UP)
        face(m, back[7], back[8], back[9], deck[8], slate, UP)
        # Suites and club behind the lower tiers, below the high deck.
        strip(m, back, lift(back, 21.8), glazing, inward)
        strip(m, lift(front, 21.4), front, "e4e6e3", inward)
        strip(m, lift(front, 21.4), lift(back, 21.4), dark, DOWN)
        strip(m, lift(back[:3], 21.8), lift(front[:3], 21.8), concrete, UP)
        rear = [(x*1.012, y*1.012, z) for x, y, z in back[6:]]
        strip(m, lift(rear, 7), lift(rear, 21.3), concrete, outward)
        strip(m, front, top, navy, UP)
        # Close the cut ends of the high tier.
        for a, b, way in ((front[0], top[0], (-s, 0, 0)), (front[-1], top[-1], (-s, 1, 0))):
            face(m, (a[0], a[1], 21.4), (b[0], b[1], 21.4), b, a, concrete, way)
        # Concourse floor and rear wall behind the two southern wedges.
        inner = flip(INNER, s)
        floor = [p[:2] for p in (*front[:3], inner[1], inner[0], (s*15.5, -113))]
        m.cap(floor if s < 0 else floor[::-1], 22.9, "aaa69d")
        strip(m, lift(top[:3], 23), top[:3], "8d9396", (0, -1, 0))
        a, b = back[-1], walk[8]
        face(m, (b[0], b[1], 1), (a[0], a[1], 1), a, (b[0], b[1], b[2]+1), concrete, (-s, 1, 0))
        if m.detail:
            aisles(m, rail, walk, 11)
            aisles(m, deck[:7], back[:7], 12)
            aisles(m, front, top, 12)


def gridiron(m):
    z = .74
    line = "f3f5ec"
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), z, turf("4d9150" if j % 2 else "458748"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), z, turf("27477b"))
        m.cap(rectangle(s*25.3, 0, 1.83, 113.4), z+.06, line)
        m.cap(rectangle(0, s*55.78, 48.77, 1.83), z+.06, line)
        m.beam((0, s*57.4, z), (0, s*57.4, z+3.05), .16, "ecc447", 4)
        m.wire((-2.82, s*55.2, z+3.05), (2.82, s*55.2, z+3.05), .13, "ecc447")
        m.wire((0, s*57.4, z+3.05), (0, s*55.2, z+3.05), .13, "ecc447")
        for k in (-2.82, 2.82):
            m.wire((k, s*55.2, z+3.05), (k, s*55.2, z+13.7), .1, "ecc447")
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .36 if j % 2 == 0 else .24), z+.07, line)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-2.82, 2.82):
                    m.cap(rectangle(x, j*.9144, .62, .16), z+.07, line)


def roof(m, s):
    ys = [-y for y, *_ in ROOF[:0:-1]] + [r[0] for r in ROOF]
    inner, outer = [], []
    for y in ys:
        a, za, b, zb = table(ROOF, y)
        inner.append((s*a, y, za))
        outer.append((s*b, y, zb))
    strip(m, inner, outer, roofing, UP)
    drop = lambda path, d: [(x, y, z-d) for x, y, z in path]
    strip(m, drop(inner, 1), drop(outer, 1), "5d6468", DOWN)
    strip(m, drop(inner, 1), inner, white, (-s, 0, 0))
    strip(m, drop(outer, 1), outer, white, outward)
    # A dark ventilation gap above the pale rim of the high tier.
    rim = [(s*(abs(x)-1.2), y, z-1) for x, y, z in outer[1:-1]]
    strip(m, drop(rim, 3.2), rim, "24292e", outward)
    # Arch, a flat-sided box section with pointed overhanging toes.
    arc = [-y for y, _ in RISE[:0:-1]] + [y for y, _ in RISE]
    if not m.detail:
        arc = arc[::2]+([] if len(arc) % 2 else arc[-1:])
    a = s*ARCH
    def section(y):
        z = table(RISE, y)[0]
        toe = abs(y) > 119
        w, h = (.35, .4) if toe else (1.15, 2.7)
        return [(a-w, y, z-h), (a+w, y, z-h), (a+w, y, z), (a-w, y, z)]
    for y, v in zip(arc, arc[1:]):
        p, q = section(y), section(v)
        for i, way in enumerate((DOWN, (1, 0, 0), UP, (-1, 0, 0))):
            j = (i+1) % 4
            face(m, p[i], q[i], q[j], p[j], white, way)
    # Transverse pairs of hangers at every survey peak.
    for k in range(-8, 8):
        y = (k+.5)*BAY
        top = table(RISE, y)[0]-2.4
        for x in (53.9 if abs(y) < 90 else 56.8, 64.8):
            foot = (s*x, y, roof_z(x, y))
            if top-foot[2] > 1.2:
                m.beam((a, y, top), foot, .42, white, 4 if m.detail else 3)
    # Deep truss that ties the field edge of the roof.
    low = []
    for k in range(-8, 9):
        y = k*BAY
        x, z = table(ROOF, y)[:2]
        low.append((s*(x+2), y, z-1-5*max(.12, 1-(y/118)**2)))
    for i, (p, q) in enumerate(zip(low, low[1:])):
        m.beam(p, q, .38, steel, 4 if m.detail else 3)
        y = (p[1]+q[1])/2
        peak = (s*(table(ROOF, y)[0]+.7), y, table(ROOF, y)[1]-1)
        if m.detail:
            m.beam(p, peak, .25, steel, 3)
            m.beam(peak, q, .25, steel, 3)
        # Separate banks of sports lights, dark between them.
        if 2 <= i <= 13:
            x, z = s*(table(ROOF, y)[0]+4.5), peak[2]-2.4
            m.box(x, y, z, .7, 5.6, .9, lit("fff6df"), top=False)
            if i % 3 == 1:
                m.light(s*33, y, 4, 30, "f4f4e6")
    if m.detail:
        for k in range(-6, 6):
            y = (k+.5)*BAY
            m.box(s*77, y, roof_z(77, y)-.1, .9, .9, .8, steel, bottom=False)


def shell(m, s):
    """Brick base, glass clubs, terrace and the exposed rakers above it."""
    edge, inner = flip(EDGE, s), flip(INNER, s)
    strip(m, edge, inner, "aaa69d", UP)
    top = flip(TOP, s)
    soffit = [top[2], (s*74, -96, 42), top[3], (s*101, -60, 44.2), *top[4:7], (s*101, 60, 44.2),
              top[7], (s*74, 98, 41), top[9]]
    foot = [(x, y, z+4) for x, y, z in inner[1:12]]
    strip(m, foot, soffit, "8d9396", outward)
    strip(m, [(x, y, z-4) for x, y, z in foot], foot, panel, outward)
    strip(m, soffit, [(x, y, z+1.2) for x, y, z in soffit], "d9dad5", outward)
    for i, (a, b) in enumerate(zip(edge, edge[1:])):
        if a[0]*b[1]-a[1]*b[0] < 0:
            a, b = b, a                      # walk counterclockwise, outside to the right
        middle = 4 <= i <= 7
        w = m.wall(a[:2], b[:2])
        base = -1.2
        za, zb = a[2], b[2]
        L = w.length
        n = max(2, round(L/6.55))
        if not middle:
            m.quad(w.pt(0, base), w.pt(L, base), w.pt(L, zb), w.pt(0, za), terra)
            h = min(za, zb)-6
            for j in range(n):
                x = (j+.5)*L/n
                w.panel(x, 2, L/n*.62, h, "2d3135", .06)
                if m.detail:
                    for k in range(1, 5):
                        w.panel(x, 2+k*h/5, L/n*.62, .5, "8f918e", .13)
            if m.detail:
                for j in range(n):
                    if (j*5+i*3+(s > 0)) % 4 == 0:
                        w.panel((j+.5)*L/n, 2.6+(j*2+i) % 4*h/5, L/n*.5, 1.6, lit("e8b277"), .1)
            continue
        # Mid-side: dark open concourse, glass club levels, pale terrace edge.
        out = 0 if s > 0 else -5            # the west piers stand clear of the glass
        m.quad(w.pt(0, base, out), w.pt(L, base, out), w.pt(L, 11.6, out), w.pt(0, 11.6, out), "50504d")
        m.quad(w.pt(0, 11.6, out), w.pt(L, 11.6, out), w.pt(L, 23.7, out), w.pt(0, 23.7, out), glazing)
        m.quad(w.pt(0, 23.7), w.pt(L, 23.7), w.pt(L, zb), w.pt(0, za), "c9c6bd")
        if s < 0:
            face(m, w.pt(0, 23.7), w.pt(L, 23.7), w.pt(L, 23.7, out), w.pt(0, 23.7, out), "77797a", DOWN)
        w.box(L/2, 11.2, L, .7, .8, "c9c6bd", out+.2)
        if m.detail:
            for j in range(n):
                w.panel((j+.5)*L/n, 11.9, .24, 11.8, white, out+.12)
            for z in (15.7, 19.7):
                w.panel(L/2, z, L, .26, white, out+.1)
    # Rakers, struts and terrace columns share the hanger grid.
    for k in range(-7, 7):
        y = (k+.5)*BAY
        ry = table([(0, 100), (34, 98), (60, 93), (76, 88), (88, 76), (106, 57)], y)[0]
        hx, hz = table([(0, 112, 48.2), (44, 107.5, 46), (82, 92, 41.8), (96, 74, 41.5), (114, 51.5, 42)], y)
        a = (s*(ry+1), y, 26)
        b = (s*(hx+.3), y, hz-.4)
        m.beam(a, b, .46, white, 4 if m.detail else 3)
        if m.detail:
            c = (s*(ry+1), y+BAY, 26) if k < 6 else None
            mid = along(a, b, .55)
            m.beam((s*(ry+9 if abs(y) < 70 else ry+5), y, 25), mid, .3, white, 4)
            if c and abs(y) < 60:
                m.beam(mid, c, .22, steel, 3)
        if k % 2:
            m.light(s*(ry+3), y, 30, 10, "ff9d4a")
        if s < 0 and abs(y) < 62:
            m.box(-112.9, y, -1.2, 2.9, 2.7, 26.6, terra, bottom=False)
    if s < 0:
        # Terrace projection carried by the west piers.
        pts = [(-114.4, -62, 25.9), (-114.4, 62, 25.9)]
        near = [e for e in edge if abs(e[1]) <= 63]
        ring = [p[:2] for p in pts]+[p[:2] for p in near[::-1]]
        area = sum(p[0]*q[1]-p[1]*q[0] for p, q in zip(ring, ring[1:]+ring[:1]))
        m.prism(ring if area > 0 else ring[::-1], 24.4, 25.98, "c9c6bd", bottom=True)
    # Red anchor pylons carry the arch toes.
    for t in (-1, 1):
        low = rectangle(s*58.8, t*110.5, 8, 11)
        high = rectangle(s*58.8, t*111.5, 5.4, 6.5)
        m.prism(low, -1.2, 45.4, terra, roof=high)
        m.box(s*62.6, t*114.5, 25, 6.6, 6, 6.4, "aeb0ac")
    # North gatehouses on either side of the open concourse.
    m.box(s*48.6, 113.2, -1.2, 16.4, 19.4, 27.2, terra, top="b7b3a9", bottom=False)
    w = m.wall((s*48.6+8.2, 122.9), (s*48.6-8.2, 122.9))
    for z in (3, 8.6, 14.2, 19.8):
        w.panel(4.2, z, 5, 3.4, "2d3135", .06)
        if m.detail:
            w.box(4.2, z-.2, 5.6, 1.3, .9, "c9c6bd", .5)
    if m.detail:
        w.panel(4.2, 8.8, 3.2, 1.9, lit("f0c086"), .12)


def north(m):
    """Stairs, the steep bleacher wedge and the scoreboard tower."""
    deck = [(-37, 106), (37, 106), (50, 104), (53, 90), (47, 68), (22, 73.2), (-22, 73.2),
            (-47, 68), (-53, 90), (-50, 104)]
    ring = deck[::-1] if sum(p[0]*q[1]-p[1]*q[0] for p, q in zip(deck, deck[1:]+deck[:1])) < 0 else deck
    m.prism(ring, -1, 7.75, concrete, cap="c4bfb4")
    for s in (-1, 1):
        # The concourse continues beneath the open ends of the high tier.
        floor = [(48.5, 104), (48.5, 85), (62, 79), (76, 62), (92, 60), (88, 76), (76, 88), (57, 106)]
        m.cap([(s*x, y) for x, y in (floor if s > 0 else floor[::-1])], 7.7, "c4bfb4")
    count = 14 if m.detail else 4
    for i in range(count):
        t = i/count
        y, v = 125-19*t, 106
        w = 30+7*t
        z = 1.2+6.5*(i+1)/count
        below = -1 if i == 0 else 1.2+6.5*i/count
        nxt = 125-19*(i+1)/count
        m.quad((w, y, below), (-w, y, below), (-w, y, z), (w, y, z), "a9a499")
        m.quad((-w, nxt, z), (w, nxt, z), (w, y, z), (-w, y, z), "cbc6bb")
        for s in (-1, 1):
            face(m, (s*w, y, -1), (s*w, nxt, -1), (s*w, nxt, z), (s*w, y, z), "a9a499", (s, 0, 0))
    # Wedge. Field-level suites are under its front edge.
    a, b = (-24.5, 74.5), (24.5, 74.5)
    c, d = (9, 107), (-9, 107)
    m.quad((*a, 5.9), (*b, 5.9), (*b, 10.4), (*a, 10.4), glazing)
    rows = 16 if m.detail else 1
    for i in range(rows):
        t, u = i/rows, (i+1)/rows
        p, q, r, o = along(a, d, t), along(b, c, t), along(b, c, u), along(a, d, u)
        z, h = 10.4+20.8*t, 10.4+20.8*u
        if m.detail:
            m.quad((*p, z), (*q, z), (*q, h), (*p, h), "a1a7a9")
            z = h
        m.quad((*p, z), (*q, z), (*r, h), (*o, h), bench)
    screen = metal("7d7a76")
    for p, q in ((b, c), (d, a)):
        zp, zq = (10.4, 31.2) if p is b else (31.2, 10.4)
        m.quad((*p, 9.5), (*q, 9.5), (*q, zq+1), (*p, zp+1), screen)
        m.quad((*q, 9.5), (*p, 9.5), (*p, zp+1), (*q, zq+1), dark)
        for t in (.25, .75):
            x, y = along(p, q, t)
            m.light(x, y, 12, 9, "ffa35c")
    if m.detail:
        for x in (-12, -4, 4, 12):
            e = .5
            top = x*9/24.5
            face(m, (x-e, 74.5, 10.75), (x+e, 74.5, 10.75), (top+.4, 107, 32), (top-.4, 107, 32), "8f9698", UP)
        for s in (-1, 1):
            for t in (.1, .3, .5, .7, .9):
                x, y = along((s*24.6, 74.5), (s*9.1, 107), t)
                m.beam((x, y, 7.7), (x, y, 11.4+20.8*t), .16, steel, 3)
    # Tower: two solid fins, an open steel bay between them and a south screen.
    charcoal = metal("59616a")
    for s in (-1, 1):
        m.box(s*6.6, 109, 4.5, 3.2, 7.8, 59.4, charcoal, bottom=False)
        if m.detail:
            w = m.wall((s*6.6+1.6, 112.9), (s*6.6-1.6, 112.9))
            for j in range(9):
                w.panel(1.6, 9+j*6.1, 2.5, 5.2, "7b848c", .06)
    m.box(0, 107.4, 31, 10, 3.4, 32.8, "434b54", bottom=False)
    m.box(0, 111.6, 60.2, 10, 2.2, 3.7, "2c343d")
    m.box(0, 110.4, 7.7, 10, 1, 24, "8d6a55", top=False)
    n = 6 if m.detail else 3
    for j in range(n+1):
        z = 9+51*j/n
        m.box(0, 112, z, 10, .5, .5, steel)
        if j < n and m.detail:
            m.beam((-5, 112, z), (0, 112, z+51/n), .16, steel, 3)
            m.beam((5, 112, z), (0, 112, z+51/n), .16, steel, 3)
    # Plain active panels, no signs or artwork.
    m.quad((-6.8, 105, 37), (6.8, 105, 37), (6.8, 105, 53), (-6.8, 105, 53), display("5b8fb5"))
    m.quad((-6.8, 105, 55), (6.8, 105, 55), (6.8, 105, 61), (-6.8, 105, 61), "39495c")
    m.beam((0, 109, 63.8), (0, 109, 75.5), .14, white, 4, .07)
    for z in (20, 34, 48):
        m.light(0, 114.5, z, 9, "ffc48b")


def south(m):
    """Blocky concourse behind the two high wedges, with a second scoreboard."""
    m.box(0, -111.8, 11, 31.4, 26.4, 21.2, panel, top="a9a69e", bottom=False)
    w = m.wall((-15.7, -98.6), (15.7, -98.6))
    m.quad((15.5, -98.5, 14), (-15.5, -98.5, 14), (-15.5, -98.5, 21), (15.5, -98.5, 21), glazing)
    ring = [(-47, -122.5), (-30, -127), (0, -128.2), (30, -127), (47, -122.5), (47, -112), (-47, -112)]
    m.prism(ring, -1.2, 30.4, terra, cap="aaa69d")
    for a, b in zip(ring[:4], ring[1:5]):
        w = m.wall(a, b)
        n = round(w.length/5.7)
        for j in range(n):
            x = (j+.5)*w.length/n
            w.panel(x, 16.5, 3.4, 10.5, glass("3d474e"), .06)
            if m.detail and (j*3+round(a[0])) % 5 == 0:
                w.panel(x, 17, 3, 2.8, lit("e8b277"), .12)
    m.box(0, -108.4, 32.2, 16.4, 14.6, 5, "a4a69f", bottom=False)
    m.box(0, -103, 32.2, 16.4, 3.2, 13.6, "4a525a", bottom=False)
    m.quad((7.4, -101.35, 35.5), (-7.4, -101.35, 35.5), (-7.4, -101.35, 44.8), (7.4, -101.35, 44.8),
           display("5b8fb5"))
    for s in (-1, 1):
        # Light racks along the back rail of each wedge.
        for t in (.12, .37, .62, .87):
            x, y, _ = along((s*20.5, -124, 0), (s*50.5, -113.6, 0), t)
            t0 = atan2(10.4, s*30)
            m.box(x, y, 41.4, 6.2, .7, .5, steel, t0)
            m.box(x, y, 44, 6.2, .8, 2.6, lit("fff6df"), t0, top=steel)
            if m.detail:
                for e in (-.4, .4):
                    m.beam((x+s*e*5, y+e*1.7, 41.4), (x+s*e*5, y+e*1.7, 44.1), .15, steel, 3)


def build(m):
    bowl(m)
    gridiron(m)
    for s in (-1, 1):
        shell(m, s)
        roof(m, s)
    north(m)
    south(m)
    m.faces = [tuple((x, y, z+GRADE) for x, y, z in f[:3])+(f[3],) for f in m.faces]
    m.lights = [(x, y, z+GRADE, *rest) for x, y, z, *rest in m.lights]
    m.wires = [((*a[:2], a[2]+GRADE), (*b[:2], b[2]+GRADE), r, tint) for a, b, r, tint in m.wires]
