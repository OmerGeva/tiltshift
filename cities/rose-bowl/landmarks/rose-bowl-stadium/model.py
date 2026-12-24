"""Rose Bowl Stadium · Pasadena, California.

The bowl is a ruled surface between two measured ellipses. The local frame is
the football field: +Y runs up the field to the north end, z=0 is the grass.
"""
from math import atan2, cos, hypot, radians, sin
from art import (
    along, display, glass, lit, metal,
    rectangle, seats, standing_seam, turf, window,
)


def oval(cx, cy, rx, ry, tilt=0):
    c, s = cos(radians(tilt)), sin(radians(tilt))
    def at(t):
        u, v = rx*cos(radians(t)), ry*sin(radians(t))
        return cx+u*c-v*s, cy+u*s+v*c
    return at


# Least-squares fits to the survey: front row and rim parapet.
FRONT = oval(.99, .77, 49.7, 78.2)
RIM = oval(1.64, .03, 100.9, 135.2, 1.35)
WALK = .372               # the cross aisle, as a fraction of the rake
WALL = .945               # inner concourse wall, under the overhanging rows
# Bearings of the 28 numbered tunnels above the cross aisle, read off the survey.
TUNNELS = [4.9, 16.0, 26.7, 39.4, 51.6, 65.1, 80.6, 97.3, 113.4, 126.9, 139.9, 151.9, 162.7, 173.4,
           184.1, 194.7, 205.2, 216.5, 228.3, 244.3, 259.2, 274.1, 289.8, 306.2, 319.3, 331.2, 342.3, 353.6]
CLUB = (247, 294)         # field-level club between the two south ramps
RAMPS = (237, 300)        # field-level ramps, dark in the survey and overhead photo
CUT = [along(FRONT(t), RIM(t), .925) for t in range(0, 360, 9)]

PLACE = dict(
    name="Rose Bowl Stadium",
    at=[-118.16761848, 34.16132531],
    angle=7.5,
    group="attraction",
    order=1,
    detail=150,
    view=[-6, 0, 8, 17.02, 50, -30],
    anchor=[0, 0, 24],
    replace=[],
    cut=[CUT],
    clear=[[RIM(t) for t in range(0, 360, 12)]],
)

CONCRETE = "cfc6b5"
AISLE = "ded6c6"
CREAM = "e6dcc8"
WHITE = "efebe1"
STEEL = metal("8d989b")
DARK = "35383a"


def spot(t, s, lift=0.):
    """A point on the seating surface. The rake steepens towards the rim."""
    x, y = along(FRONT(t), RIM(t), s)
    return x, y, 1.0+18.6*(.76*s+.24*s*s)+lift


def patch(m, t0, t1, s0, s1, tint, lift=0.):
    m.quad(spot(t0, s0, lift), spot(t0, s1, lift), spot(t1, s1, lift), spot(t1, s0, lift), tint)


def strip(m, t, s0, s1, width, tint, lift):
    """A straight radial band of constant width."""
    a, b = spot(t, s0, lift), spot(t, s1, lift)
    k = width/2/hypot(b[0]-a[0], b[1]-a[1])
    dx, dy = -(b[1]-a[1])*k, (b[0]-a[0])*k
    m.quad((a[0]-dx, a[1]-dy, a[2]), (b[0]-dx, b[1]-dy, b[2]),
           (b[0]+dx, b[1]+dy, b[2]), (a[0]+dx, a[1]+dy, a[2]), tint)


def sector(t):
    """Red side stands, bare aluminium benches around both ends."""
    return seats("a86a62" if t < 39.4 or t > 319.3 or 139.9 < t < 216.5 else "b9bcba")


def in_club(t):
    return CLUB[0] < t < CLUB[1]


def tunnel(m, t):
    """A vomitory. Pale side walls and a head wall frame the dark opening."""
    s0, s1 = WALK+.012, WALK+.125
    strip(m, t, s0, s1, 2.5, DARK, .3)
    a, b = spot(t, s0), spot(t, s1)
    run = hypot(b[0]-a[0], b[1]-a[1])
    w = m.wall(a[:2], b[:2])
    for side in (-1, 1):
        lo, hi = side*1.45-.2, side*1.45+.2
        def p(s, out, z): return (*w.xy(s, out), z)
        za, zb = a[2]+1.15, b[2]+1.0
        m.quad(p(0, lo, za), p(0, hi, za), p(run, hi, zb), p(run, lo, zb), WHITE)
        if m.detail:
            m.quad(p(0, hi, a[2]), p(run, hi, b[2]), p(run, hi, zb), p(0, hi, za), WHITE)
            m.quad(p(run, lo, b[2]), p(0, lo, a[2]), p(0, lo, za), p(run, lo, zb), WHITE)
            m.quad(p(0, lo, a[2]), p(0, hi, a[2]), p(0, hi, za), p(0, lo, za), WHITE)
    if m.detail:
        m.box(*b[:2], b[2]-.2, .4, 3.3, 1.2, WHITE, w.angle, bottom=False)


def bowl(m):
    # Section edges sit on the aisles, so each colour ends on one.
    stops = []
    for i, t in enumerate(TUNNELS):
        n = (TUNNELS+[TUNNELS[0]+360])[i+1]
        parts = 3 if m.detail else 2
        stops += [t+(n-t)*k/parts for k in range(parts)]
    lower = [i/3*WALK for i in range(4)] if m.detail else [0, WALK]
    upper = [WALK+.014+(1-WALK-.014)*i/7 for i in range(8)] if m.detail else [WALK, 1]
    for t0, t1 in zip(stops, stops[1:]+[stops[0]+360]):
        mid = ((t0+t1)/2) % 360
        tint = sector(mid)
        for rows in (lower, upper):
            if rows is lower and in_club(mid):
                rows = [.2, .286, WALK] if m.detail else [.2, WALK]
            for s0, s1 in zip(rows, rows[1:]):
                if not m.detail:
                    patch(m, t0, t1, s0, s1, tint)
                    continue
                # A shallow tread and a riser per group of benches.
                a, b, c, d = spot(t0, s0), spot(t0, s1), spot(t1, s1), spot(t1, s0)
                z0, z1, r0, r1 = a[2], b[2], .22, .22
                rise = (z1-z0)*r0
                m.quad((*d[:2], z0), (*a[:2], z0), (*a[:2], z0+rise), (*d[:2], z0+rise), tint)
                m.quad((*d[:2], z0+rise), (*a[:2], z0+rise), b, c, tint)
        if m.detail:
            patch(m, t0, t1, WALK, WALK+.014, AISLE, .02)
        p, q = RIM(t0), RIM(t1)
        a, b = spot(t0, 1), spot(t1, 1)
        # Rim parapet, fascia, raked soffit and the concourse wall below it.
        inner0, inner1 = along(FRONT(t0), p, .993), along(FRONT(t1), q, .993)
        m.quad((*inner1, a[2]-.4), (*inner0, a[2]-.4), (*inner0, 20.9), (*inner1, 20.9), WHITE)
        m.quad((*inner0, 20.9), (*p, 20.9), (*q, 20.9), (*inner1, 20.9), WHITE)
        m.quad((*p, 17.7), (*q, 17.7), (*q, 20.9), (*p, 20.9), CREAM)
        u, v = along(FRONT(t0), p, WALL), along(FRONT(t1), q, WALL)
        m.quad((*u, 15.9), (*v, 15.9), (*q, 17.7), (*p, 17.7), "a49a89")
        m.quad((*u, -5), (*v, -5), (*v, 15.9), (*u, 15.9), CONCRETE)
        # Low wall around the field.
        if not in_club(mid):
            f, g = FRONT(t0), FRONT(t1)
            m.quad((*g, -.3), (*f, -.3), (*f, 1.0), (*g, 1.0), CONCRETE)
    for i, t in enumerate(TUNNELS):
        tunnel(m, t)
        n = (TUNNELS+[TUNNELS[0]+360])[i+1]
        for k, a in enumerate((t, (t+n)/2)):
            blocked = in_club(a % 360) or min(abs(a % 360-r) for r in RAMPS) < 5
            start = WALK+.13 if k == 0 else WALK+.014
            strip(m, a, start, .992, 1.15, AISLE, .34)
            if m.detail and not blocked:
                strip(m, a, .01, WALK, 1.0, AISLE, .34)
    # Round concrete columns carry the overhanging rows all the way around.
    count = 84 if m.detail else 42
    for i in range(count):
        t = 360*(i+.5)/count
        if 142 < t < 217:
            continue
        x, y = along(FRONT(t), RIM(t), .982)
        m.column(x, y, -5, .62, 22.6, CREAM, 7 if m.detail else 4, cap=False)
    if m.detail:
        # Dark tunnel mouths on the concourse. The west ones are inside the pavilion.
        for t in TUNNELS:
            if 140 < t < 218 or t < 40 or t > 335:
                continue
            a, b = (along(FRONT(t+d), RIM(t+d), WALL+.002) for d in (-1.1, 1.1))
            w = m.wall(a, b)
            g = 9 if t < 180 else 5
            w.panel(w.length/2, g-.2, 3.2, 3.3, window("55483a"), .1)
            w.panel(w.length/2, g+3.1, 3.9, .45, WHITE, .16)


def field(m):
    m.cap([FRONT(t) for t in range(0, 360, 6 if m.detail else 12)], 0, turf("5f8c43"),
          [rectangle(0, 0, 48.6, 109.5)])
    white = "f5f3e4"
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), .06, turf("679a48" if j % 2 else "5a8a40"))
    for side in (-1, 1):
        m.cap(rectangle(0, side*50.292, 48.77, 9.144), .06, turf("4c7a3b"))
        # A white border six feet wide surrounds the playing surface.
        m.cap(rectangle(side*25.3, 0, 1.83, 113.4), .24, white)
        m.cap(rectangle(0, side*55.78, 48.77, 1.83), .24, white)
        y = side*54.86
        gold = "f0cf55"
        m.column(0, side*56.6, 0, .2, 3.05, gold, 6)
        m.wire((0, side*56.6, 3), (0, y, 3.05), .14, gold)
        m.wire((-2.82, y, 3.05), (2.82, y, 3.05), .13, gold)
        for x in (-2.82, 2.82):
            m.wire((x, y, 3.05), (x, y, 12.1), .11, gold)
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .3 if j % 10 else .42), .24, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-23.6, -2.82, 2.82, 23.6):
                    m.cap(rectangle(x, j*.9144, .7, .16), .24, white)
    # The clipped hedges in front of both side stands.
    for lo, hi in ((-37, 38), (145, 215)):
        n = 12 if m.detail else 5
        for i in range(n):
            a, b = (along((0, 0), FRONT(lo+(hi-lo)*k/n), .945) for k in (i, i+1))
            m.box((a[0]+b[0])/2, (a[1]+b[1])/2, 0, hypot(b[0]-a[0], b[1]-a[1])+.15, 1.1, 1.05,
                  "3f6b36", atan2(b[1]-a[1], b[0]-a[0]), bottom=False)
    # Two ramps drop beneath the south stand on either side of the club.
    for t in RAMPS:
        a, b = spot(t, .0), spot(t, .27)
        strip(m, t, 0, .27, 4.6, DARK, .75)
        w = m.wall(a[:2], b[:2])
        for side in (-1, 1):
            c, d = w.xy(0, side*2.5), w.xy(w.length, side*2.5)
            m.prism(rectangle((c[0]+d[0])/2, (c[1]+d[1])/2, w.length, .4, w.angle), 0, 1.6, CONCRETE)
            m.quad((*w.xy(0, side*2.5-.22), 1.7), (*w.xy(0, side*2.5+.22), 1.7),
                   (*w.xy(w.length, side*2.5+.22), b[2]+1), (*w.xy(w.length, side*2.5-.22), b[2]+1), WHITE)


def club(m):
    """The 2026 field-level club. The survey predates it, so its depth and
    heights are estimates: patio, rows of chairs, and a glazed lounge."""
    n = 10 if m.detail else 5
    lo, hi = CLUB
    ts = [lo+(hi-lo)*i/n for i in range(n+1)]
    top = spot(0, .2)[2]+.9
    for i, (t0, t1) in enumerate(zip(ts, ts[1:])):
        f = [along(FRONT(t), RIM(t), s) for t, s in ((t0, .0), (t0, .205), (t1, .205), (t1, .0))]
        m.quad(*[(*p, .12) for p in f], "c9bba4")
        a, b = f[1], f[2]
        m.quad((*b, .1), (*a, .1), (*a, top), (*b, top), CONCRETE)
        c, d = along(FRONT(t0), RIM(t0), .235), along(FRONT(t1), RIM(t1), .235)
        m.quad((*a, top), (*c, top), (*d, top), (*b, top), WHITE)
        w = m.wall(b, a)
        w.panel(w.length/2, .3, w.length-.7, 2.9, window("6d5a40") if i in (1, 4, 5, 8) or not m.detail and i in (2,) else glass("3d4a4d"), .1)
        for r in range(3 if m.detail else 1):
            s = .035+r*.05
            p, q = (along(FRONT(t), RIM(t), s+(.028 if m.detail else .1)*k) for t, k in ((t0+.35, 0), (t0+.35, 1)))
            u, v = (along(FRONT(t), RIM(t), s+(.028 if m.detail else .1)*k) for t, k in ((t1-.35, 1), (t1-.35, 0)))
            if m.detail and i in (n//2-1, n//2):
                continue    # the team route stays open
            h = .75+r*.32
            m.quad((*p, h), (*q, h), (*u, h), (*v, h), seats("4b5358"))
            m.quad((*v, .12), (*p, .12), (*p, h), (*v, h), "6c6a64")


# Pavilion plan from the survey, north to south. Each pair is front and back.
HOUSE = [((-76.7, 85.6), (-93.9, 92.9)), ((-85.6, 69.1), (-101.3, 71.2)), ((-91.6, 52.2), (-106.5, 54.2)),
         ((-96.5, 30.9), (-110.8, 32.8)), ((-98.5, 15.3), (-113.1, 17.3)), ((-98.2, -7.4), (-114.0, -6.6)),
         ((-96.4, -27.8), (-111.6, -32.1)), ((-88.8, -60.3), (-105.4, -61.9)), ((-76.9, -84.6), (-94.2, -91.6))]


def pavilion(m):
    pane = glass("405158")
    front = [f for f, _ in HOUSE]
    back = [b for _, b in HOUSE]
    base = 17.2
    for i in range(len(HOUSE)-1):
        a, b, c, d = front[i], front[i+1], back[i+1], back[i]
        mid = 3 <= i <= 5
        top = 37.4 if mid else 33.9
        ring = [d, c, b, a]
        m.prism(ring, -5, top-.9, CREAM, cap=False)
        # Overhanging white roof slab.
        slab = [along(a, d, 1.02), along(b, c, 1.02), along(b, c, -.07), along(a, d, -.07)]
        m.prism(slab, top-.9, top, WHITE, cap=standing_seam("e4e3dd"), bottom=True)
        w = m.wall(b, a)      # towards the field
        floors = [19.4, 22.95, 26.5, 30.05] + ([33.6] if mid else [])
        bays = max(2, round(w.length/5.2))
        for k, z in enumerate(floors):
            tall = 2.35 if k else 2.1
            end = i in (0, 7)
            # The solid stair ends keep small openings, suites run between.
            span = w.length-(6.2 if end else 0)
            mid_s = w.length/2+(3.1 if i == 7 else -3.1 if i == 0 else 0)
            w.panel(mid_s, z, span, tall, pane, .1)
            for j in range(bays):
                if (i*5+j*j*3+j*2+k*5) % 7 in (0, 3):
                    w.panel(mid_s-span/2+span*(j+.5)/bays, z+.12, span/bays*.72, tall-.3, window("8c7a59"), .16)
            if m.detail:
                w.box(mid_s, z-.62, span, .9, .62, WHITE, .45)
                for j in range(1, bays):
                    w.panel(mid_s-span/2+span*j/bays, z, .22, tall, WHITE, .2)
        w = m.wall(d, c)      # towards the arroyo
        bays = max(2, round(w.length/5))
        for k, z in enumerate((7.3, 12.2, 19.2, 23.0, 26.8, 30.4)):
            tall = 3.6 if k < 2 else 2.1
            if not m.detail:
                w.panel(w.length/2, z, w.length*.86, tall, pane, .1)
            for j in range(bays):
                s = w.length*(j+.5)/bays
                on = (i*3+j*5+k*2) % 7 in (0, 4)
                if on or m.detail:
                    w.panel(s, z, w.length/bays*.66, tall, window("85755a") if on else pane, .16)
        if m.detail:
            for j in range(bays+1):
                w.box(min(w.length-.4, max(.4, w.length*j/bays)), -5, .75, .8, 37, WHITE, .4)
    # Elevator lobby and its two shoulders, on the axis of the field.
    for x, y, wd, dp, top in ((-126.7, .35, 19.4, 21.8, 34.2), (-117.2, 17.4, 7.6, 14, 34.0),
                              (-117.2, 27.5, 7.6, 6.2, 30.2), (-117, -18, 8, 15, 34.0), (-115.6, -28.6, 7.6, 6, 30.2)):
        ring = rectangle(x, y, wd, dp)
        m.prism(ring, -5, top, CREAM, cap="dcd9d0")
        if x < -120:
            m.box(x+1, y, top, 14.8, 15.6, 38.6-top, WHITE, bottom=False)
            for side in (0, 2, 3):
                w = m.walls(ring)[side]
                n = 5 if side == 3 else 3
                for k in range(7):
                    z = 7+k*3.75
                    for j in range(n):
                        on = (side+2*j+3*k) % 5 == 0
                        if m.detail or on:
                            w.panel(w.length*(j+.5)/n, z, w.length/n*.62, 2.5, window("8d7b5a") if on else pane, .1)
                    if not m.detail and side == 3:
                        w.panel(w.length/2, z+.2, w.length*.8, 2.1, pane, .06)
        elif m.detail:
            w = m.walls(ring)[3]
            for k in range(6):
                w.panel(w.length/2, 7+k*3.8, w.length*.55, 2.3, pane, .1)
    # Two long lighting racks on the roof wings.
    for a, b, inward in (((-93.3, 56.5), (-80.3, 84.4), 1), ((-81.4, -82.9), (-93.7, -55.3), 1)):
        w = m.wall(a, b)
        for j in range(6 if m.detail else 3):
            s = w.length*(j+.5)/(6 if m.detail else 3)
            m.column(*w.xy(s), 33.9, .22, 7.2, STEEL, 5)
        w.box(w.length/2, 40.6, w.length, .7, 1.7, STEEL)
        n = 14 if m.detail else 7
        for j in range(n):
            w.panel(w.length*(j+.5)/n, 40.8, w.length/n*.66, 1.3, lit("fff6dc"), .4)
        for j in (.25, .75):
            m.light(*w.xy(w.length*j, 1.2), 41, 20, "fff0cc")


def mast(m, x, y, base, top):
    """A tall floodlight mast behind the rim, aimed at midfield."""
    m.column(x, y, base, .62, top-base-6, STEEL, 7, upper=.4, cap=False)
    d = hypot(x, y)
    dx, dy = y/d*2.9, -x/d*2.9
    a, b = (x-dx, y-dy), (x+dx, y+dy)
    w = m.wall(a, b)
    if (w.sn*-x+-w.cs*-y) < 0:
        w = m.wall(b, a)
    w.box(w.length/2, top-6.6, w.length, .5, 6.6, STEEL)
    for k in range(4):
        z = top-6.3+k*1.62
        if m.detail:
            for j in range(4):
                w.panel(w.length*(j+.5)/4, z, 1.1, 1.05, lit("fffae8"), .3)
        else:
            w.panel(w.length/2, z, w.length*.86, .95, lit("fffae8"), .3)
    m.light(*w.xy(w.length/2, 1), top-3, 26, "fff2d2", True)


def boards(m):
    # North video board on its posts, blank.
    w = m.wall((-10.9, 134.9), (12.7, 134.6))
    m.box(.9, 135.9, 17, 31, 1.6, 6.2, CREAM, bottom=False)
    w.box(w.length/2, 24.6, w.length+.8, 1.5, 9.5, "3b4246", -.8)
    w.panel(w.length/2, 25, w.length-.4, 8.7, display("536e74"), .08)
    # Small board on the east rim.
    w = m.wall((103.6, -5.6), (103.6, 9.8))
    w = m.wall((103.6, 9.8), (103.6, -5.6)) if w.xy(0, 1)[0] > 103.6 else w
    w.box(7.7, 23.9, 15.4, 1.1, 6.7, "3b4246", -.6)
    w.panel(7.7, 24.3, 14.8, 5.9, display("4c656b"), .08)
    for j in (2, 13.4):
        m.column(*w.xy(j, -.6), 17, .3, 7, STEEL, 6)
    # Slender equipment poles either side of the north board.
    if m.detail:
        for x in (-30.2, 31.8):
            m.column(x, 128, 18.5, .3, 13.5, STEEL, 6)
            m.box(x, 127.8, 32, 1.4, 1.2, 3.7, "4b5255")


def frontispiece(m):
    """The south gate: a stepped, curved sign wall over the colonnade. Blank."""
    def face(x, out=0.):
        t = 270
        for _ in range(12):
            p = RIM(t)
            t += (x-p[0])/1.75
        p = RIM(t)
        return p[0]+out*(p[0]/160), p[1]-out
    green = metal("2f5a49")
    n = 10 if m.detail else 6
    def slab(x0, x1, z, top, tint, near=.25, far=-.85):
        k = max(1, round(n*(x1-x0)/34))
        xs = [x0+(x1-x0)*i/k for i in range(k+1)]
        ring = [face(x, near) for x in xs]+[face(x, far) for x in xs[::-1]]
        m.prism(ring, z, top, tint, bottom=True)
    slab(-15.6, 19.6, 17.2, 25.4, CREAM)
    slab(-5.2, 9.2, 25.4, 27.8, CREAM)
    slab(-14.6, 18.6, 18.4, 24.2, WHITE, .45, .2)
    slab(-15.9, 19.9, 25.2, 25.6, WHITE, .5, -1)
    for x in (-13, 17) if m.detail else ():
        slab(x-1.2, x+1.2, 25.4, 26.2, CREAM)
    # Four tall green grilles between two gate openings, on the concourse wall.
    a = along(FRONT(262.5), RIM(262.5), WALL-.006)
    b = along(FRONT(279.5), RIM(279.5), WALL-.006)
    w = m.wall(a, b)
    w.box(w.length/2, 2, w.length*.86, 2.6, 13.6, CREAM, .75)
    for j in range(4):
        w.panel(w.length/2+(j-1.5)*3.5, 5.6, 2.3, 7.8, green, 2.13)
        if m.detail:
            for k in range(-2, 3):
                w.panel(w.length/2+(j-1.5)*3.5+k*.42, 5.6, .09, 7.8, "84a08c", 2.2)
            w.panel(w.length/2+(j-1.5)*3.5, 13.4, 2.7, .28, WHITE, 2.2)
    for s in (-10.4, 10.4):
        w.panel(w.length/2+s, 3.8, 3.7, 4.3, window("6f5a3e"), 2.13)
        m.light(*w.xy(w.length/2+s, 4), 7, 7, "ffcf91")
    for x in (-9, 2, 13):
        m.light(*face(x, 3), 20, 9, "ffd9a6")


def build(m):
    field(m)
    bowl(m)
    club(m)
    pavilion(m)
    boards(m)
    frontispiece(m)
    for x, y, base in ((-77.6, 101.3, 6), (-74.5, -106.3, 4), (88.5, 91.4, 8), (117.2, 36, 6), (118.3, -36.4, 6), (85.2, -90.8, 5)):
        mast(m, x, y, base-2, 57.3)
