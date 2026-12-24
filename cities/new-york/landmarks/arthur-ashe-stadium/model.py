"""Arthur Ashe Stadium · Flushing Meadows, Queens.

Local +Y follows the long axis of the court, about 23.5 degrees west of north.
The moving roof is drawn open, as it is for play in dry weather.
"""
from math import pi
from art import (
    along, brick, display, edges, glass, lit, metal, rectangle, seats, turf, warm, washed,
)

PLACE = dict(
    name="Arthur Ashe Stadium", at=[-73.84704253, 40.74988118], angle=23.5,
    group="attraction", view=[0, -2, 16, 16.95, 44, -58], detail=150,
    anchor=[0, 0, 60], replace=[[0, 0, 24, 24]],
    clear=[[(-34, -69), (34, -69), (69, -34), (69, 34), (34, 69), (-34, 69), (-69, 34), (-69, -34)]],
)

BLUE = metal("465a87")
STEEL = metal("d3d5cf")
MEMBRANE = "f3f2ea"
CONCRETE = "bfb9aa"
BRICK = brick("9a5140")
GREY = metal("9eaab0")
OPEN = 38.5          # half the square opening
EAVE = 80.           # half the roof across the flats


def octagon(a, k, b=None):
    """A chamfered rectangle, counterclockwise. Edges run S, SE, E, NE, N, NW, W, SW."""
    b = a if b is None else b
    return [(-a+k, -b), (a-k, -b), (a, -b+k), (a, b-k), (a-k, b), (-a+k, b), (-a, b-k), (-a, -b+k)]


def tier(m, near, far, z, top, rows, color, aisles, portals=False):
    """A complete ring of seating. Risers, treads and pale aisles close up."""
    count = rows if m.detail else 1
    paint = seats(color)
    for e, ((a, b), (c, d)) in enumerate(zip(edges(near), edges(far))):
        for i in range(count):
            s, t = i/count, (i+1)/count
            p, q, u, v = along(a, c, s), along(b, d, s), along(a, c, t), along(b, d, t)
            lo, hi = z+s*(top-z), z+t*(top-z)
            if m.detail:
                m.quad((*p, lo), (*q, lo), (*q, hi), (*p, hi), paint)
                lo = hi
            m.quad((*p, lo), (*q, lo), (*v, hi), (*u, hi), paint)
        if not m.detail:
            continue
        n = aisles[e % 2]
        rise = (top-z)/rows+.07
        inner, outer = m.wall(a, b), m.wall(c, d)
        for j in range(n+1):
            f = j/n
            g = min(max(f, .55/outer.length), 1-.55/outer.length)
            h = min(max(f, .55/inner.length), 1-.55/inner.length)

            def at(t, side):
                p = inner.xy(h*inner.length+side*.5)
                q = outer.xy(g*outer.length+side*.5)
                return (*along(p, q, t), z+t*(top-z)+rise)
            m.quad(at(0, -1), at(0, 1), at(1, 1), at(1, -1), "cbc4b3")
            if portals and 0 < j < n and j % 2:
                w = 2.6
                m.quad(at(.03, -w), at(.03, w), at(.17, w), at(.17, -w), "34383c")


def crown(x):
    """Height of a fixed roof slope at mid-edge, by distance from the centre."""
    for (a, h), (b, k) in zip(((38.5, 53.4), (50, 50.3), (60, 47.), (70.5, 43.2)),
                              ((50, 50.3), (60, 47.), (70.5, 43.2), (99, 33))):
        if x <= b:
            return h+(k-h)*(x-a)/(b-a)


def panel(x, y):
    """Travelling panel, continued along the measured curve of the closed roof."""
    return 62.3-3*(x/38.5)**2-7.2*(y/43)**2-1.3*max(0, x/38.5-1)**2


def turned(i, x, y):
    for _ in range(i):
        x, y = -y, x
    return x, y


def court(m):
    m.cap(rectangle(0, 0, 33, 39.6), .42, turf("5d8f58"))
    m.cap(rectangle(0, 0, 10.97, 23.77), .5, "3767a6")
    white = "f6f7f1"

    def line(x, y, w, d):
        m.cap(rectangle(x, y, w, d), .56, white)
    w = .11 if m.detail else .2
    for s in (-1, 1):
        line(s*5.43, 0, w, 23.77)
        line(s*4.115, 0, w, 23.77)
        line(0, s*11.83, 10.75, w)
        line(0, s*6.4, 8.1, w)
    line(0, 0, w, 12.7)
    m.box(0, 0, .5, 12.8, .09, 1.0, "39444e", top=white, bottom=False)
    if m.detail:
        # Umpire's chair and player benches, west of the net.
        m.box(-7.7, 0, .42, 1.0, .9, 2.1, "2e4d86", bottom=False)
        for s in (-1, 1):
            m.box(-8.4, s*3.3, .42, .8, 3.3, .7, "2e4d86", bottom=False)


def suites(m, ring, z):
    """Two recessed suite levels with ribbon boards. Only some rooms are occupied."""
    for e, w in enumerate(m.walls(ring)):
        w.panel(w.length/2, z, w.length, 4.2, "3b4148", 0)
        # The bowl faces inward, so relief is on the negative side of each wall.
        for j in range(2):
            y = z+1.72+j*2.0
            w.box(w.length/2, y, w.length, .7, .55, washed("2f58ad"), -.3)
            n = 8 if e % 2 == 0 else 4
            for i in range(n):
                if (i*5+j*3+e*7) % 4 == 0:
                    w.panel((i+.5)*w.length/n, z+.5+j*2, w.length/n-.7, 1.0, warm("d9b683"), -.05)


def bowl(m):
    field = octagon(16.5, 3.5, 19.8)
    lower = octagon(30.6, 11.4)
    loge = octagon(32.4, 13.2)
    walk = octagon(45.2, 20.1)
    upper = octagon(49.4, 23)
    rim = octagon(69.3, 34.8)
    navy = "2c4a85"
    m.sides(field, -.3, field, 1.6, washed("28467f"))
    tier(m, field, lower, 1.6, 5.4, 12, navy, (6, 2))
    suites(m, lower, 5.4)
    m.cap(loge, 9.6, CONCRETE, [lower[::-1]])
    tier(m, loge, walk, 9.6, 17.7, 11, navy, (10, 6))
    m.cap(upper, 17.75, "b5ac9c", [walk[::-1]])
    m.sides(upper, 17.75, upper, 20.4, BRICK)
    tier(m, upper, rim, 20.4, 33.5, 17, "355a9c", (8, 5), True)

    # Stepped concrete soffit, carried by blue rakers on round concourse columns.
    foot = octagon(53.4, 25.4)
    rows = 9 if m.detail else 1
    for i in range(rows):
        s, t = i/rows, (i+1)/rows
        a = [along(p, q, s) for p, q in zip(foot, rim)]
        b = [along(p, q, t) for p, q in zip(foot, rim)]
        lo, hi = 14+18*s, 14+18*t
        if m.detail:
            m.sides(a, lo, a, hi, "d2cab5")
            m.cap(b, hi, "8f897d", [a[::-1]])
        else:
            m.sides(a, lo, b, hi, "bfb7a3")
    m.sides(rim, 32, rim, 34.3, "cfc9ba")
    if m.detail:
        m.cap(rim, 34.3, "cfc9ba", [octagon(68.7, 34.5)[::-1]])
        m.sides(octagon(68.7, 34.5), 33.5, octagon(68.7, 34.5), 34.3, "b5ae9f")
    post = octagon(58.4, 28.4)
    for e, (p, q, r) in enumerate(zip(m.walls(post), m.walls(foot), m.walls(rim))):
        n = 7 if e % 2 == 0 else 5
        for i in range(n):
            f = (i+.5)/n
            x, y = p.xy(f*p.length)
            m.column(x, y, -1, .75, 15, "c9c3b4", 8 if m.detail else 5, cap=False)
            if not m.detail:
                continue
            m.beam(q.pt(f*q.length, 13.6), r.pt(f*r.length, 31.6, .1), .34, BLUE, 4)
            for s in (-.5, .5):
                m.beam((x, y, 14), r.pt((f+s/n)*r.length, 31.2, -.6), .24, BLUE, 4)


def broadcast(m):
    """Press and broadcast rooms replace the back rows on the south side."""
    ring = [(-48.6, -55.2), (-34.5, -69.4), (34.5, -69.4), (48.6, -55.2)]
    m.prism(ring, 32.0, 35, GREY, "dedfd8")
    front = m.wall((48.6, -55.2), (-48.6, -55.2))
    m.quad((29, -55.2, 23.5), (-29, -55.2, 23.5), (-48.6, -55.2, 34), (48.6, -55.2, 34), GREY)
    for j, (z, width) in enumerate(((25.8, 64), (29.6, 78), (32.4, 90))):
        front.panel(front.length/2, z, width, 1.5, glass("31485a"), .1)
        for i in range(12):
            if (i*7+j*5) % 5 == 0 and abs(i-5.5)*7.8+3 < width/2:
                front.panel(6+i*7.8, z+.15, 5.4, 1.2, warm("ddbd8b"), .16)
    m.box(1, -63.6, 35, 26, 10, 2.8, GREY, top="cfd3d0", bottom=False)
    m.box(1.8, -64, 37.8, 17, 8, 2.7, GREY, top="cfd3d0", bottom=False)


def podium(m):
    """Brick service buildings beneath the open promenade."""
    base = octagon(56.4, 27)
    m.sides(base, -1.5, base, 13.4, BRICK)
    # Shaded opening of the promenade, closed up to the soffit.
    m.sides(base, 13.4, base, 17.6, "57524d")
    deck = octagon(60.2, 29.4)
    inside = octagon(56, 26.8)
    m.sides(deck, 10.1, deck, 10.8, "c8c1b1")
    for z in (10.1, 10.8):
        m.cap(deck, z, "c8c1b1", [inside])
    if m.detail:
        top = octagon(59.9, 29.2)
        m.sides(top, 10.8, top, 11.9, metal("73808a"))

    def block(x0, x1, y0, y1, top, floors, sides, bay=5.):
        cx, cy = (x0+x1)/2, (y0+y1)/2
        ring = rectangle(cx, cy, x1-x0, y1-y0)
        m.prism(ring, -1.5, top, BRICK, "b3a797")
        for e, w in enumerate(m.walls(ring)):
            if e not in sides:
                continue
            if m.detail:
                w.box(w.length/2, top-.45, w.length+.3, .3, .5, "c9bca8", .1)
            n = max(1, round(w.length/bay))
            for j in range(floors):
                z = 1.1+j*(top-1.2)/floors
                for i in range(n):
                    on = (i*5+j*7+e*3) % 6 == 0
                    if not m.detail and not on:
                        continue
                    s = (i+.5)*w.length/n
                    w.panel(s, z, 3.1, 2.1, warm("e2c193") if on else glass("6f8792"), .07)
                    if m.detail:
                        w.panel(s, z, .14, 2.1, "e6e2d6", .13)
                        w.panel(s, z+1.02, 3.1, .14, "e6e2d6", .13)
                if not m.detail:
                    w.panel(w.length/2, z, w.length-2, 2.1, glass("6d6a68"), .035)
    block(55, 74.5, -16, 26, 11.8, 3, (0, 1, 2))
    block(-69, -55, -32, 28, 11.8, 3, (0, 2, 3))
    block(-14, 17, 55, 70, 13.6, 2, (1, 3))
    block(-13.5, 16.5, 69.5, 77.5, 9.2, 2, (1, 2, 3))
    block(-34, -14, 57, 73.4, 6, 1, (2, 3))
    block(17, 34, 57, 73.4, 6, 1, (1, 2))
    # Low terrace following the northeast bevel.
    m.prism([(60, 30), (71.5, 36), (36, 71.5), (30, 60)], -1.5, 5.8, BRICK, "b9ad9c")

    # South entrance: grey lift core, paired stairs and a gate canopy.
    m.box(1.5, -63.2, -1, 11, 7, 25, GREY, bottom=False)
    south = m.wall((-27, -56.5), (27, -56.5))
    south.row(6, .1, 8.8, 7.4, glass("2f3c46"), out=.12)
    for s in (-1, 1):
        a, b = (1.5+s*21, 10.5), (1.5+s*12.5, 5.3)
        for y in (-77.6, -80.8):
            m.quad((a[0], y, a[1]-.9), (b[0], y, b[1]-.9), (b[0], y, b[1]+1.1), (a[0], y, a[1]+1.1), GREY)
        m.quad((a[0], -80.8, a[1]), (b[0], -80.8, b[1]), (b[0], -77.6, b[1]), (a[0], -77.6, a[1]), CONCRETE)
        m.box(1.5+s*23.5, -69.9, 9.6, 5, 21.8, .9, CONCRETE)
        for y in (-79.2, -69):
            m.column(1.5+s*23.5, y, -1, .6, 10.7, CONCRETE, 7, cap=False)
    m.box(1.5, -78.6, 5.3, 28, 6., .75, BLUE)
    for i in range(5):
        x = 1.5+(i-2)*6.3
        m.box(x, -79.6, -1, 1.5, 1.7, 6.3, BRICK, bottom=False)
        if m.detail and i < 4:
            for j in range(1, 5):
                m.wire((x+j*1.24, -80, 0), (x+j*1.24, -80, 4.2), .05, BLUE)
            m.light(x+3.1, -82.2, 3.4, 4.5, "e0a865", True)


def fixed_roof(m):
    """Four measured fabric slopes and four corner sheets around the opening."""
    stations = [(38.5, 38.5, 3.4), (50, 37.4, 2.3), (60, 36.5, 1.1), (70.5, 35.5, 0)]
    n = 8 if m.detail else 2
    for i in range(4):
        def at(k, f):
            a, half, drop = stations[k]
            return (*turned(i, a, f*half), crown(a)-drop*f*f)
        for k in range(3):
            for j in range(n):
                f, g = 2*j/n-1, 2*(j+1)/n-1
                m.quad(at(k, f), at(k+1, f), at(k+1, g), at(k, g), MEMBRANE)
        if m.detail:
            for j in range(n+1):
                f = 2*j/n-1
                for k in range(3):
                    p, q = at(k, f), at(k+1, f)
                    m.wire((*p[:2], p[2]+.12), (*q[:2], q[2]+.12), .09, "c9cbc4")
        c, p, q = at(0, 1), at(3, 1), (*turned(i, 35.5, 70.5), 43.2)
        mid = (*turned(i, 54, 54), 44.4)
        m.tri(c, p, mid, MEMBRANE)
        m.tri(c, mid, q, MEMBRANE)
        # Pale expansion strip where a corner sheet meets each slope.
        if m.detail:
            for e in (p, q):
                m.beam((*c[:2], c[2]+.1), (*e[:2], e[2]+.1), .28, "d6cfba", 4)


def eave(m):
    inner, outer = octagon(70.5, 35), octagon(EAVE, 40.8)
    m.sides(outer, 40.1, inner, 43.1, metal("a4abad"))
    m.sides(outer, 38.9, outer, 40.25, BLUE)
    ring = octagon(EAVE-1.4, 40.1)
    m.sides(ring, 38.9, ring, 40, BLUE)
    m.cap(outer, 38.9, BLUE, [ring[::-1]])
    m.edge(inner, 43.4, .42, "f1eee2", 4)
    if not m.detail:
        return
    for e, (p, q) in enumerate(zip(m.walls(outer), m.walls(inner))):
        n = 10 if e % 2 == 0 else 7
        for i in range(n):
            f, g = i/n, (i+1)/n
            a, b = p.pt(f*p.length, 40.5), q.pt(f*q.length, 43.6)
            m.beam(a, b, .2, STEEL, 4)
            m.wire(a, q.pt(g*q.length, 43.6), .13, STEEL)
            # Rafters continue below the deck to the stadium side.
            m.beam(p.pt(f*p.length, 39.1), q.pt(f*q.length, 38.0), .23, BLUE, 4)
            if (i*3+e) % 4 == 1:
                def cell(u, v):
                    s = f+(g-f)*u
                    r = along(p.pt(s*p.length, 40.18), q.pt(s*q.length, 43.18), v)
                    return r
                m.quad(cell(.14, .2), cell(.86, .2), cell(.86, .85), cell(.14, .85), "4c555b")


def trusses(m):
    """Four primary trusses cross at the corners of the opening."""
    def top(t):
        t = abs(t)
        return 52.6-3.3*(t/OPEN)**2 if t <= OPEN else 49.3+(t-OPEN)*(39.8-49.3)/(EAVE-1.5-OPEN)

    def low(t):
        return max(top(t)-6, 45.2-(max(0, abs(t)-OPEN))*.16) if abs(t) < 70 else top(t)-1
    marks = [-78.5, -64, -51, -38.5, -25.7, -12.8, 0, 12.8, 25.7, 38.5, 51, 64, 78.5]
    if not m.detail:
        marks = marks[::3]
    for i in range(4):
        def at(t, z):
            return (*turned(i, OPEN+.4, t), z)
        for a, b in zip(marks, marks[1:]):
            m.beam(at(a, top(a)), at(b, top(b)), .42, STEEL, 4)
            if m.detail:
                m.beam(at(a, low(a)), at(b, low(b)), .34, STEEL, 4)
                c = (a+b)/2
                m.beam(at(a, low(a)), at(c, top(c)), .2, STEEL, 4)
                m.beam(at(c, top(c)), at(b, low(b)), .2, STEEL, 4)
        # Sports lights hang inside the opening.
        for t in (-29, -10, 10, 29):
            x, y = turned(i, OPEN-.7, t)
            m.box(x, y, top(t)-2.2, 5.2, .6, 1.1, lit("fff3d9"), pi/2*(i+1))
    if m.detail:
        m.edge(octagon(65.8, 32.6), 38.2, .85, metal("4b5358"), 6)
    for x in (-1, 1):
        for y in (-1, 1):
            m.light(x*8, y*10, 2.6, 21, "f4ecd2")
            m.light(x*30, y*30, 12, 26, "d8d4c4")


def moving_roof(m):
    """Two arched fabric panels parked over the east and west slopes."""
    nx, ny = (5, 10) if m.detail else (2, 6)
    for s in (-1, 1):
        def at(i, j, lift=0.):
            x, y = 39.+39.3*i/nx, 43*(2*j/ny-1)
            return s*x, s*y, panel(x, y)+lift
        for i in range(nx):
            for j in range(ny):
                m.quad(at(i, j), at(i+1, j), at(i+1, j+1), at(i, j+1), MEMBRANE)
        for j in range(ny):
            # A white fascia hides the bogies at the outside end.
            a, b = at(nx, j), at(nx, j+1)
            m.quad((*a[:2], a[2]-2), (*b[:2], b[2]-2), b, a, "e7e6dc")
        for j in (0, ny):
            for i in range(nx):
                a, b = at(i, j), at(i+1, j)
                m.quad((*a[:2], a[2]-1.5), (*b[:2], b[2]-1.5), b, a, "dcdbd1")
        if not m.detail:
            continue
        for j in range(ny+1):
            for i in range(nx):
                m.wire(at(i, j, .1), at(i+1, j, .1), .09, "c9cbc4")
        # Lattice bow truss along the meeting edge.
        for j in range(ny):
            a, b = at(0, j), at(0, j+1)
            c, d = (*a[:2], a[2]-2.8), (*b[:2], b[2]-2.8)
            m.beam(c, d, .24, STEEL, 4)
            m.beam(at(0, j, -.1), at(0, j+1, -.1), .24, STEEL, 4)
            m.wire(c, b, .16, STEEL)
            m.wire(a, c, .13, STEEL)


def supports(m):
    ring = octagon(EAVE-4, 38.8)
    walls = m.walls(ring)
    for e, (x, y) in enumerate(ring):
        m.column(x, y, -1.5, .85, 40.6, BLUE, 8 if m.detail else 5, cap=False)
        m.column(x, y, -1.5, 1.3, 3, CONCRETE, 8 if m.detail else 5)
        for w, s in ((walls[e], 1), (walls[e-1], -1)):
            near = 2.6 if s > 0 else w.length-2.6
            reach = w.length*(.31 if s > 0 else .69)
            m.beam(w.pt(near, 0), w.pt(reach, 39), .62, BLUE, 6 if m.detail else 4)


def screens(m):
    for i in range(3):
        x, y = turned(i, 64, 0)
        w = m.wall(turned(i, 64, 7.2), turned(i, 64, -7.2))
        m.box(x, y, 34, 14.4, 1, 7.6, metal("3c454b"), pi/2*(i+1))
        w.panel(w.length/2, 34.5, 13.4, 6.6, display("3d70b8"), .6)
    south = m.wall((8.5, -58), (-5.5, -58))
    south.box(7, 35, 14, 1, 7, metal("3c454b"))
    south.panel(7, 35.4, 13, 6.2, display("3d70b8"), .6)


def build(m):
    court(m)
    bowl(m)
    broadcast(m)
    podium(m)
    supports(m)
    eave(m)
    fixed_roof(m)
    trusses(m)
    moving_roof(m)
    screens(m)
