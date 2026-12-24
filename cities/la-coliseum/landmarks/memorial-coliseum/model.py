"""Los Angeles Memorial Coliseum, Exposition Park.

An elliptical concrete bowl dug about 12 m below its concourse. Bowl rings,
decks, tower roofs, screens, masts and the peristyle are fitted to USGS lidar.
E() converts a surveyed elevation (NAVD88 metres) to local height.
"""
from math import atan2, cos, hypot, pi, radians, sin
from art import clay, curtain, display, lit, metal, rectangle, seats, turf

BASE = 54.13   # map terrain at the placement point
AXIS = -171.0  # local east of the placement point in the survey frame


def E(z): return z-BASE
def P(x, y): return x-AXIS, y-4.3


# Survey contour fits: level, centre east, half length, half width, exponent.
FIELD = (43.4, -171.0, 91.3, 42.0, 2.62)
LOWER = [FIELD, (45.0, -171.0, 98.6, 48.8, 2.68), (48.0, -171.0, 107.2, 57.9, 2.72),
         (51.0, -170.5, 116.5, 65.9, 2.60), (53.9, -170.4, 123.1, 72.6, 2.60)]
MIDDLE = [(55.2, -170.4, 125.9, 75.6, 2.56), (58.0, -170.3, 131.9, 81.8, 2.55),
          (62.0, -170.0, 140.2, 89.7, 2.50), (65.1, -169.8, 146.0, 95.3, 2.48)]
UPPER = [(65.8, -169.7, 147.4, 96.7, 2.48), (70.0, -169.5, 154.7, 103.3, 2.47),
         (73.0, -169.8, 159.6, 108.4, 2.46), (75.8, -170.2, 163.9, 113.2, 2.44)]
RIM = UPPER[-1]
WALL = (72.2, -170.2, 160.9, 110.2, 2.44)
# Where the raised decks stop beside the peristyle (north side, mirrored south).
STOPS = [(-57.5, 47), (-54, 51), (-47, 56.6), (-43.2, 60.6), (-42.4, 61.4), (-42.9, 74.6), (-39.4, 78.2), (-36.6, 80)]
CHEEK = [(-57.5, 47, 56.3), (-49.5, 54.5, 61.6), (-36.5, 64.2, 72.7), (-42.5, 70, 71.6),
         (-41, 74, 73.2), (-35.5, 80.8, 77.6)]


def on(ring, a):
    """The point of a superellipse whose outward normal has bearing a."""
    _, cx, w, d, n = ring
    q = 1/(n-1)
    u, v = abs(w*cos(a))**q, abs(d*sin(a))**q
    k = (u**n+v**n)**(1/n)
    return (cx-AXIS+w*u/k*(1 if cos(a) >= 0 else -1), d*v/k*(1 if sin(a) >= 0 else -1))


def lerp(a, b, t): return tuple(p+(q-p)*t for p, q in zip(a, b))


def spaced(ring, start, stop, n):
    """Bearings that divide a ring into equal lengths."""
    a = [start+(stop-start)*i/720 for i in range(721)]
    pts = [on(ring, t) for t in a]
    run = [0]
    for p, q in zip(pts, pts[1:]):
        run.append(run[-1]+hypot(q[0]-p[0], q[1]-p[1]))
    out, j = [], 0
    for i in range(n+1):
        want = run[-1]*i/n
        while j < 719 and run[j+1] < want:
            j += 1
        out.append(a[j]+(a[j+1]-a[j])*(want-run[j])/max(1e-9, run[j+1]-run[j]))
    return out


def sweep(ring, start, n):
    """Matching stations on every ring: equal lengths within each quadrant."""
    side = round(n*(.21 if start else .25))
    full = n//2-side
    a = spaced(ring, start, pi/2, side)[:-1]+spaced(ring, pi/2, pi, full)
    return a+[2*pi-t for t in a[-2::-1]]


def stop_angle(ring, xy):
    """Bearing of the ring point nearest a survey position."""
    x, y = P(*xy)
    return min((radians(k/4) for k in range(40, 361)),
               key=lambda a: hypot(on(ring, a)[0]-x, on(ring, a)[1]-y))


CUT = [on((55.5, -170.4, 126.4, 76.3, 2.56), 2*pi*i/48) for i in range(48)]
SITE = [on((0, -170.2, 168, 117, 2.44), 2*pi*i/40) for i in range(40)]
PLACE = dict(name="Los Angeles Memorial Coliseum", at=[-118.28785126, 34.01403877], angle=0,
             group="attraction", order=1, view=[4, 0, 0, 17.25, 52, -66], detail=130,
             replace=[], cut=[CUT], clear=[SITE], anchor=[142.3, 0, 38])

CONCRETE = "bdb2a1"
PALE = "dcd6ca"
STONE = "ece4d5"
WHITE = "ebe8e0"
STEEL = metal("7d868c")
DARK = "3b3936"


def band(m, a, b, z, t, paint):
    """One strip of deck between matching inner and outer points."""
    for j in range(len(a)-1):
        m.quad((*a[j+1], z), (*a[j], z), (*b[j], t), (*b[j+1], t), paint(j) if callable(paint) else paint)


def fence(m, a, z, t, paint, outward=False):
    """A vertical strip along a counterclockwise path."""
    for p, q in zip(a, a[1:]):
        if not outward:
            p, q = q, p
        m.quad((*p, z), (*q, z), (*q, t), (*p, t), paint)


def rows(m, rings, count, paint):
    """Seating: grouped risers and treads up close, one slope far away."""
    for (z0, a), (z1, b) in zip(rings, rings[1:]):
        n = count if m.detail else 1
        for i in range(n):
            s, t = i/n, (i+1)/n
            low, top = E(z0+(z1-z0)*s), E(z0+(z1-z0)*t)
            u = [lerp(p, q, s) for p, q in zip(a, b)]
            v = [lerp(p, q, t) for p, q in zip(a, b)]
            for j in range(len(a)-1):
                tint = paint(z0, j)
                if tint is None:
                    continue
                if m.detail:
                    m.quad((*u[j+1], low), (*u[j], low), (*u[j], top), (*u[j+1], top), tint)
                    m.quad((*u[j+1], top), (*u[j], top), (*v[j], top), (*v[j+1], top), tint)
                else:
                    m.quad((*u[j+1], low), (*u[j], low), (*v[j], top), (*v[j+1], top), tint)


def aisle(m, rings, j, width, paint, count=1):
    """A pale stair on the rows along one station."""
    for (z0, a), (z1, b) in zip(rings, rings[1:]):
        p, q = a[j], b[j]
        d = hypot(q[0]-p[0], q[1]-p[1])
        ux, uy = (q[0]-p[0])/d, (q[1]-p[1])/d
        nx, ny = -uy*width/2, ux*width/2

        def pt(t, side, z, back=.05):
            x, y = lerp(p, q, t)
            return x+side*nx-back*ux, y+side*ny-back*uy, E(z)+.05
        if not m.detail:
            m.quad(pt(0, 1, z0), pt(0, -1, z0), pt(1, -1, z1), pt(1, 1, z1), paint)
            continue
        for i in range(count):
            s, t = i/count, (i+1)/count
            low, top = z0+(z1-z0)*s, z0+(z1-z0)*t
            m.quad(pt(s, 1, low), pt(s, -1, low), pt(s, -1, top), pt(s, 1, top), paint)
            m.quad(pt(s, 1, top), pt(s, -1, top), pt(t, -1, top), pt(t, 1, top), paint)


def field(m):
    z = E(42.45)
    ring = [on(FIELD, 2*pi*i/64) for i in range(64)]
    m.cap(ring, z, clay("a2705b"))
    grass = [(x, max(-32.4, min(32.2, y))) for x, y in
             (on((0, -171, 87.4, 39.4, 2.6), 2*pi*i/48) for i in range(48))]
    m.cap(grass, z+.05, turf("5f9450"))
    # The seasonal pitch, located by the bright rectangle in lidar intensity.
    fx = -188.5-AXIS
    for i in range(12):
        m.cap(rectangle(fx+(i-5.5)*9.75, 0, 9.75, 62.4), z+.11, turf("548a45" if i % 2 else "5d944c"))
    chalk = "f4f2e4"
    for s in (-1, 1):
        m.cap(rectangle(fx, s*25.3, 113.4, 1.83), z+.18, chalk)
        m.cap(rectangle(fx+s*55.78, 0, 1.83, 48.77), z+.18, chalk)
        x = fx+s*56.6
        gold = "ecc34d"
        m.column(x+s*1.4, 0, z, .17, 3.05, gold, 6)
        m.wire((x+s*1.4, 0, z+3.05), (x, 0, z+3.05), .13, gold)
        m.wire((x, -2.82, z+3.05), (x, 2.82, z+3.05), .12, gold)
        for t in (-2.82, 2.82):
            m.wire((x, t, z+3.05), (x, t, z+12.2), .1, gold)
    for i in range(-10, 11, 1 if m.detail else 2):
        m.cap(rectangle(fx+i*4.572, 0, .3 if i % 2 else .42, 48.77), z+.18, chalk)
    if m.detail:
        for i in range(-49, 50):
            if i % 5:
                for y in (-6.1, 6.1):
                    m.cap(rectangle(fx+i*.9144, y, .13, .75), z+.18, chalk)
    # Protective paving at the open east end.
    m.cap(rectangle(-106.2-AXIS, .2, 27, 48.5), z+.13, "c9c3b4")


def bowl(m):
    red, wine = seats("a8413f"), seats("9a3939")
    cover, lawn = "d5d2c8", turf("66934a")
    k = 64 if m.detail else 32
    low = [(r[0], [on(r, t) for t in sweep(r, 0, k)]) for r in LOWER]
    centre = [lerp(p, q, .5) for p, q in zip(low[1][1], low[1][1][1:])]
    court = P(-258, -25)
    open_ = {j for j, p in enumerate(centre) if hypot(p[0]-court[0], p[1]-court[1]) < (10.5 if m.detail else 11)}

    def tint(z, j):
        x, y = centre[j]
        if j in open_ and z < 47:
            return None
        if x > 63 and z < 47:
            return lawn
        if x > 72:
            return cover
        return red if (j//2) % 2 else wine
    rows(m, low, 3, tint)
    first = low[0][1]
    fence(m, first, E(42.4), E(43.4), PALE)
    # A service court is notched into the southwest corner at field level.
    if open_:
        i, j = min(open_), max(open_)+1
        back = low[2][1]
        for n in range(i, j):
            m.quad((*first[n+1], E(42.44)), (*first[n], E(42.44)), (*back[n], E(42.44)), (*back[n+1], E(42.44)), "a49b8c")
        fence(m, back[i:j+1], E(42.4), E(48), CONCRETE)
        for n, flip in ((i, False), (j, True)):
            for (z0, r0), (z1, r1) in zip(low[:2], low[1:3]):
                p, q = r0[n], r1[n]
                f = [(*p, E(42.4)), (*q, E(42.4)), (*q, E(z1)), (*p, E(z0))]
                m.quad(*(f if flip else f[::-1]), CONCRETE)
    if m.detail:
        for j in range(k):
            if centre[j][0] > 74 or j in open_ or (j-1) in open_:
                continue
            aisle(m, low, j, .95, PALE, 3)
    # Five broad stairs descend through the open east end.
    for t in (-52, -27, 0, 27, 52):
        ramp = [(r[0], [on(r, radians(t))]) for r in LOWER]
        aisle(m, ramp, 0, 5.4 if t == 0 else 3.6, "e6dfd0", 3)
    # Concourse at the top of the original excavation, and the lower field tunnel.
    walk = [on(MIDDLE[0], t) for t in sweep(MIDDLE[0], 0, k)]
    fence(m, low[-1][1], E(53.9), E(54.7), PALE)
    band(m, low[-1][1], walk, E(54.7), E(54.7), "cbc9c2")
    x, y = P(-267, 4.3)
    m.box(x, y, E(42.4), 7, 8.4, 3.4, PALE)
    m.quad((x+3.56, y-3, E(42.5)), (x+3.56, y+3, E(42.5)), (x+3.56, y+3, E(45)), (x+3.56, y-3, E(45)), DARK)

    # The raised decks end on each side of the peristyle.
    n = 56 if m.detail else 32

    def deck(ring, stop):
        return [on(ring, t) for t in sweep(ring, stop_angle(ring, stop), n)]
    mid = [(r[0], deck(r, s)) for r, s in zip(MIDDLE, STOPS)]
    top = [(r[0], deck(r, s)) for r, s in zip(UPPER, STOPS[4:])]
    alternate = lambda z, j: red if (j//2) % 2 else wine
    fence(m, mid[0][1], E(54.7), E(55.2), PALE)
    rows(m, mid, 3, alternate)
    band(m, mid[-1][1], top[0][1], E(65.1), E(65.1) if m.detail else E(65.8), "cbc9c2")
    if m.detail:
        fence(m, top[0][1], E(65.1), E(65.8), PALE)
    rows(m, top, 3, alternate)
    # Aisles and the two rings of tunnel mouths.
    for j in range(2, n, 2 if m.detail else 4):
        for deckrings, level in ((mid, 55.2), (top, 65.8)):
            if m.detail:
                aisle(m, deckrings, j, 1.15, PALE, 3)
            p, q = deckrings[0][1][j], deckrings[1][1][j]
            u = atan2(q[1]-p[1], q[0]-p[0])
            c = (p[0]+2.3*cos(u), p[1]+2.3*sin(u))
            if c[1] < -60 and level < 60 and -82 < c[0] < 46:
                continue  # beneath the tower
            m.box(*c, E(level), 3.7, 3.3, 2.5, "a59c8f", u, top="8f3b39", bottom=False)
            if m.detail:
                f = (c[0]-1.9*cos(u), c[1]-1.9*sin(u))
                w = (-sin(u)*1.05, cos(u)*1.05)
                m.quad((f[0]+w[0], f[1]+w[1], E(level)), (f[0]-w[0], f[1]-w[1], E(level)),
                       (f[0]-w[0], f[1]-w[1], E(level+2)), (f[0]+w[0], f[1]+w[1], E(level+2)), DARK)
    shell(m, top[-1][1], n)


def shell(m, rim, n):
    """Cantilevered cornice, concrete frame, planted berm and gates."""
    a0, a1 = stop_angle(RIM, STOPS[-1]), 2*pi-stop_angle(RIM, STOPS[-1])
    rust, gold = "a04c40", "c79c58"
    lip = [(p[0], p[1]) for p in rim]
    m_in = [lerp(p, (0, 0), .55/hypot(*p)) for p in lip]
    fence(m, m_in, E(75.7), E(77.4), rust)
    band(m, m_in, lip, E(77.4), E(77.4), rust)
    fence(m, lip, E(75.5), E(77.4), rust, True)
    fence(m, lip, E(74.7), E(75.5), gold, True)
    total = 112 if m.detail else 56
    base = spaced(WALL, a0, a1, total)
    wall = [on(WALL, t) for t in base]
    edge = [on(RIM, t) for t in base]
    fence(m, wall, E(53), E(72.2), CONCRETE, True)
    for p, q, r, s in zip(wall, wall[1:], edge[1:], edge):
        m.quad((*p, E(72.2)), (*q, E(72.2)), (*r, E(74.7)), (*s, E(74.7)), "a3998a")
    foot = [on((0, -170.2, 167.5, 116.8, 2.44), t) for t in base]
    for p, q, r, s in zip(foot, foot[1:], wall[1:], wall):
        m.quad((*p, E(54.2)), (*q, E(54.2)), (*r, E(58.9)), (*s, E(58.9)), "77834f")
    for j, w in enumerate(m.wall(p, q) for p, q in zip(wall, wall[1:])):
        mid = w.length/2
        gate = j % 8 == 4 if m.detail else j % 4 == 2
        width = w.length-1.25 if m.detail else w.length*.72
        w.panel(mid, E(60.2), width, 9.4, DARK, .06)
        if m.detail:
            w.panel(mid, E(62.6), width, .75, CONCRETE, .12)
            w.box(0, E(53), 1.15, 1.1, 18.2, "c9bfae", .4)
            # Tapered fins carry the last rows past the frame.
            c = w.pt(0, E(74.6), 3.1)
            for off in (-.28, .28):
                u, v = w.pt(off, E(69.6), .3), w.pt(off, E(72.3), .3)
                o = w.pt(off, E(74.6), 3.1)
                m.tri(*((u, o, v) if off > 0 else (v, o, u)), "b0a593")
            m.quad(w.pt(-.28, E(69.6), .3), w.pt(.28, E(69.6), .3), w.pt(.28, c[2], 3.1), w.pt(-.28, c[2], 3.1), "9b9182")
        if gate:
            g = min(6.2, w.length*.8)
            w.box(mid, E(53.6), g, 6.6, 5.9, PALE, 3.1)
            w.panel(mid, E(54.9), g-1.5, 3.5, DARK, 6.46)


def cheeks(m):
    """White stepped walls that hide the ends of the 1931 rows."""
    for s in (1, -1):
        path = [(*(lambda q: (q[0], s*q[1]))(P(x, y)), E(z)) for x, y, z in CHEEK]
        for a, b in zip(path, path[1:]):
            d = hypot(b[0]-a[0], b[1]-a[1])
            nx, ny = (b[1]-a[1])/d*.45, -(b[0]-a[0])/d*.45
            ring = [(a[0]-nx, a[1]-ny), (a[0]+nx, a[1]+ny), (b[0]+nx, b[1]+ny), (b[0]-nx, b[1]-ny)]
            tops = [a[2], a[2], b[2], b[2]]
            if s < 0:
                ring.reverse()
                tops.reverse()
            lo = E(54)
            for i in range(4):
                j = (i+1) % 4
                m.quad((*ring[i], lo), (*ring[j], lo), (*ring[j], tops[j]), (*ring[i], tops[i]), STONE)
            m.quad(*[(*p, t) for p, t in zip(ring, tops)], WHITE)
        # Fill the small landings behind the stepped line.
        for tri in (((-42.6, 61.2, 65.6), (-37.7, 64.4, 69.6), (-43, 69.4, 69.2)),
                    ((-49.7, 54.9, 59.8), (-43.4, 60.2, 65), (-50.5, 56, 60.3))):
            q = [(*(lambda c: (c[0], s*c[1]))(P(x, y)), E(z)) for x, y, z in tri]
            m.tri(*(q if s > 0 else q[::-1]), "9a3939")
        # Square pylons end the arcade.
        x, y = P(-44.2, 53.3)
        a = s*radians(39)
        m.box(x, s*y, E(54), 7.9, 7.6, 15.7, STONE, a, top=WHITE)
        m.box(x, s*y, E(69.7), 6.3, 6, .5, STONE, a, top="cfc9bc")
        if m.detail:
            m.wire((x, s*y, E(70)), (x, s*y, E(78)), .07, "d8d8d4")
        # Low gate buildings on the outer face.
        plan = [(-38.5, 53.4), (-26.5, 61.8), (-32, 71), (-38.6, 65.5)] if s > 0 else \
               [(-29, -63), (-22.8, -54), (-32.5, -46.8), (-38.4, -54.8)]
        ring = [P(*q) for q in plan]
        m.prism(ring, E(54), E(62.2), STONE, "d6d1c5")
        for w in m.walls(ring):
            if m.detail:
                w.panel(w.length/2, E(61.3), w.length, .9, WHITE, .1)
            count = max(2, round(w.length/3.2))
            if w.length > 8:
                w.row(count, E(57.4), 2.3, 1.5, lambda i: lit("e8c78f") if i == 1 else DARK, .8)


def opening(m, wall, width, spring, top, paint, trim, depth, n, z0, both=True):
    """A bay with a real arched opening, two faces and its vault."""
    mid, r = wall.length/2, width/2
    curve = [(mid+r, z0), (mid+r, spring)]+[(mid+r*cos(pi*i/n), spring+r*sin(pi*i/n)) for i in range(1, n)]
    curve += [(mid-r, spring), (mid-r, z0)]

    def faces(out, flip):
        quads = [((0, z0), (mid-r, z0), (mid-r, top), (0, top)),
                 ((mid+r, z0), (wall.length, z0), (wall.length, top), (mid+r, top))]
        quads += [(q, p, (p[0], top), (q[0], top)) for p, q in zip(curve[1:-1], curve[2:-1])]
        for q in quads:
            pts = [wall.pt(s, z, out) for s, z in q]
            m.quad(*(pts[::-1] if flip else pts), paint)
    faces(0, False)
    faces(-depth, True)
    for p, q in zip(curve, curve[1:]):
        m.quad(wall.pt(*p, 0), wall.pt(*p, -depth), wall.pt(*q, -depth), wall.pt(*q, 0), trim)


def peristyle(m):
    """Seven arches on each side of a tall central arch and torch."""
    floor = E(55.45)
    # Concourse between the bowl and the arcade.
    s = stop_angle(MIDDLE[0], STOPS[0])
    inner = [on(MIDDLE[0], -s+2*s*i/16) for i in range(17)]
    cx = -104-AXIS

    def arc(r, deg): return cx+r*cos(radians(deg)), r*sin(radians(deg))
    outer = [arc(82.5, -37.5+75*i/16) for i in range(17)]
    fence(m, inner, E(54.7), floor, PALE)
    band(m, inner, outer, floor, floor, "d3ccbd")
    fence(m, outer, E(54), floor, "c9c1b1", True)
    for i in range(16):
        if i in (3, 8, 12):
            continue
        w = m.wall(inner[i], inner[i+1])
        w.box(w.length/2, floor, w.length, .35, .85, WHITE, .3)
    cream, vault = STONE, "dcc7a3"
    ri, ro, z1 = 72.8, 80.2, E(65.7)
    for side in (1, -1):
        for j in range(7):
            a, b = side*(5.75+j*4.41), side*(5.75+(j+1)*4.41)
            if side < 0:
                a, b = b, a
            w = m.wall(arc(ro, a), arc(ro, b))
            # The bay tapers slightly toward the bowl, hidden inside the piers.
            opening(m, w, 3.75, floor+5.25, z1, cream, vault, ro-ri, 8 if m.detail else 4, floor)
            m.quad((*arc(ri, a), z1), (*arc(ro, a), z1), (*arc(ro, b), z1), (*arc(ri, b), z1), "c8c2b5")
            for r, t in ((ro, .3), (ri+.55, .3)):
                v = m.wall(arc(r, a), arc(r, b))
                v.box(v.length/2, z1-.45, v.length+.12, .75, 2.65, WHITE, -.15)
            if m.detail:
                w.panel(w.length/2, E(64.3), w.length, .4, WHITE, .1)
                w.box(0, floor, .8, .5, 8.9, cream, .15)
                m.light(*arc((ri+ro)/2, (a+b)/2), floor+5.5, 7, "ffc98a")
    # Central arch: a block with a through passage along the axis.
    x0, x1 = -34-AXIS, -23.5-AXIS
    w = m.wall((x1, -7.5), (x1, 7.5))
    crown, z2 = E(68.5), E(76)
    opening(m, w, 5.5, floor+10.2, z2, cream, vault, x1-x0, 12 if m.detail else 6, floor)
    for y in (-7.5, 7.5):
        f = [(x0, y, floor-1), (x1, y, floor-1), (x1, y, z2), (x0, y, z2)]
        m.quad(*(f if y < 0 else f[::-1]), cream)
        # Concave shoulders ease the block down to the arcade parapet.
        s = 1 if y > 0 else -1
        prev = None
        for t in range(6):
            u = t/5
            here = (y+s*2.6*(1-u)**2.2, E(67.8)+u*6.4)
            if prev:
                (ya, za), (yb, zb) = prev, here
                for x, front in ((x1-.8, True), (x0+.8, False)):
                    f = [(x, y, za), (x, ya, za), (x, yb, zb), (x, y, zb)]
                    m.quad(*(f if front == (s > 0) else f[::-1]), cream)
                f = [(x1-.8, ya, za), (x0+.8, ya, za), (x0+.8, yb, zb), (x1-.8, yb, zb)]
                m.quad(*(f if s < 0 else f[::-1])[::-1], WHITE)
            prev = here
    m.cap([(x0, -7.5), (x1, -7.5), (x1, 7.5), (x0, 7.5)], z2, WHITE)
    xc = (x0+x1)/2
    m.box(xc, 0, z2, 9.6, 12.6, .8, cream, top=WHITE)
    if m.detail:
        for x in (x0, x1):
            for y in (-5.1, 5.1):
                m.box(x, y, floor, 1.7, 2.5, 2.3, cream, top=WHITE)
        for x, out in ((x1, .1), (x0, -.1)):
            m.box(x+out, 0, E(74.6), .3, 15, .5, WHITE)
        # Raised trim around the opening, drawn plain without lettering.
        for i in range(12):
            a, b = pi*i/12, pi*(i+1)/12
            f = [(x1+.12, r*cos(t), floor+10.2+r*sin(t)) for t, r in ((a, 2.75), (a, 3.45), (b, 3.45), (b, 2.75))]
            m.quad(*f, "f6efdf")
    tx = -28.7-AXIS
    m.box(tx, 0, E(76.8), 5.4, 5.4, 2.6, cream, top=WHITE)
    m.box(tx, 0, E(79.4), 3.5, 3.5, 1.1, cream, top=WHITE)
    sides = 12 if m.detail else 8
    m.column(tx, 0, E(80.5), 1.3, 7, cream, sides, .92, cap=False)
    m.lathe(tx, 0, [(.95, E(87.5)), (1.05, E(88)), (.88, E(88.6)), (1.28, E(90.2)), (.9, E(90.1)), (0, E(89.6))],
            metal("6f7a63"), sides)
    m.light(tx, 0, E(82), 9, "ffd9a0")
    m.light(xc, 0, floor+5, 9, "ffcf94")


def tower(m):
    """The 2019 south tower, with terraces stepping toward the pitch."""
    def ring(points): return [P(*p) for p in points][::-1]
    pane = curtain("5d7383")
    front = [(-254, -74.5), (-236.5, -66.2), (-213, -69), (-190, -71), (-144.5, -71), (-125.5, -80.8)]
    tiers = [(front, 54.4, 65.2),
             ([(-248, -76.4), (-237.5, -71.6), (-213, -74.4), (-190, -76.4), (-143.5, -76.2), (-131, -81)], 65.2, 68.8),
             ([(-245, -78), (-236.8, -75), (-213, -78), (-190, -80), (-143, -79.8), (-133, -82.4)], 68.8, 71.7)]
    for i, (line, z, t) in enumerate(tiers):
        # Order the outline from west to east, then close it under the tower.
        plan = ring(line+[(-124, -90), (-190, -92), (-256, -84)])
        m.prism(plan, E(z), E(t), WHITE, ("b9b8b4", "a9423f", "a9423f")[i])
        for w in m.walls(plan)[3:8]:
            if w.length < 7:
                continue
            w.panel(w.length/2, E(t-2.7 if i else 60.2), w.length-.7, 2 if i else 3.8, pane, .1)
            if m.detail:
                for k in range(1, max(2, round(w.length/5.5))):
                    w.panel(k*w.length/max(2, round(w.length/5.5)), E(t-2.8 if i else 60.2), .4, 2.3 if i else 3.8, WHITE, .16)
    roof = [(-259, -73.5), (-247, -77.3), (-216, -82), (-190, -84.3), (-165.5, -84.6), (-135, -82),
            (-118.5, -81), (-117, -93), (-170, -97), (-206, -96), (-258, -87), (-261.5, -83)]
    plan = ring(roof)
    m.prism(plan, E(56), E(86.4), WHITE, "d9d9d5")
    for w in m.walls(plan):
        if w.length < 9:
            continue
        blank = w.length < 14  # the end walls stay mostly solid
        for z, h in ((72.6, 3.6), (77.4, 3.4), (81.9, 2.9)):
            if blank:
                w.panel(w.length*.5, E(z), w.length*.34, h, pane, .08)
            else:
                w.panel(w.length/2, E(z), w.length-.5, h, pane, .08)
        if m.detail and not blank:
            for z in (71.9, 76.4, 81):
                w.box(w.length/2, E(z), w.length, 1, .35, WHITE, .4)
            for k in range(1, round(w.length/6)):
                w.panel(k*w.length/round(w.length/6), E(72.6), .28, 12.2, "cfd3d3", .14)
    terrace = [(-262.5, -82), (-265.3, -92.5), (-244, -98.2), (-243.6, -102.2), (-219, -105.6), (-218, -102.6),
               (-175, -105), (-116.5, -101.6), (-117, -91), (-190, -93), (-258, -84)]
    m.prism([P(*q) for q in terrace], E(75.2), E(81), WHITE, "bcbcb8", bottom=True)
    m.prism([P(*q) for q in ((-261.5, -82), (-262.5, -90), (-244, -95), (-218, -99), (-175, -100.5),
                              (-118, -97.5), (-118, -90), (-190, -92))],
            E(58), E(75.3), WHITE, cap=False)
    for q, z in (([(-257, -79.6), (-206, -88.6), (-206, -95.8), (-258.3, -86.6)], 87.7),
                 ([(-170.4, -90), (-123, -87.8), (-122.6, -93.2), (-170, -96.6)], 87.7)):
        m.prism(ring(q), E(86.4), E(z), "c9cac8", "b4b7b7")
    for x, y, w, d, a, z, t, c in ((-241, -88, 7, 5.6, -.17, 87.7, 89, "a7adaf"), (-221.8, -90.2, 4.4, 3.4, -.17, 87.7, 89, "a7adaf"),
                                  (-138.8, -93, 10.2, 3.8, .06, 87.7, 88.9, "a7adaf"), (-236, -95.6, 16, 6, -.17, 81, 83.4, "c4c5c1"),
                                  (-147.2, -101, 12.5, 4.4, .05, 81, 83.3, "c4c5c1"), (-122.6, -97.8, 9, 6, .05, 81, 83.6, "c4c5c1"),
                                  (-205, -99, 14, 4, -.05, 81, 82.4, "a7adaf"), (-164, -101, 10, 4, .03, 81, 82.4, "a7adaf")):
        m.box(*P(x, y), E(z), w, d, t-z, c, a, bottom=False)
    # Bridge and lifts on the outer rim.
    m.box(*P(-178.2, -102.6), E(79), 4.4, 13.4, 4, WHITE)
    m.box(*P(-177.9, -111.6), E(54), 3.6, 4.9, 36.9, WHITE)
    m.box(*P(-182.1, -112), E(54), 4.9, 4.2, 29.2, "d2d0c9")
    m.wall(P(-179.7, -114.05), P(-176.1, -114.05)).panel(1.8, E(56), 1.4, 33, pane, .06)
    # Long light racks above the two wings of the front edge.
    for a, b, z in (((-245.5, -75.9), (-216, -80.6), 87.4), ((-165, -83), (-135, -81), 87.4)):
        w = m.wall(P(*b), P(*a))
        w.box(w.length/2, E(z), w.length, .7, 1.5, STEEL)
        count = 14 if m.detail else 7
        w.row(count, E(z+.35), .85, w.length/count*.6, lit("fff4d8"), .5, .42)
        for t in (.2, .5, .8):
            m.light(*w.xy(w.length*t, 1), E(z+.6), 16, "fff1d2")


def screens(m):
    """Unlettered boards at the west rim and beside the arches."""
    x, y = P(-338.5, 3.9)
    m.box(x, y, E(79.2), 4.6, 56, 13.2, "30353a", top="4a5055")
    m.wall((x+2.3, y-28), (x+2.3, y+28)).panel(28, E(80.6), 53.4, 10.4, display("34506a"), .1)
    m.box(x, y+1.5, E(92.4), .3, .3, 2.4, STEEL)
    for i in range(6):
        v = y-25+i*10
        for dx in (-1.9, 1.6):
            m.beam((x+dx, v, E(53.5)), (x+dx, v, E(79.3)), .3, STEEL, 5 if m.detail else 3)
        if m.detail and i < 5:
            m.beam((x-1.9, v, E(56)), (x-1.9, v+10, E(78.5)), .15, STEEL, 4)
            m.beam((x-1.9, v+10, E(56)), (x-1.9, v, E(78.5)), .15, STEEL, 4)
    for s in (1, -1):
        a, b = P(-69.4, 100.2), P(-43.8, 82.9)
        a, b = (a[0], s*a[1]), (b[0], s*b[1])
        w = m.wall(a, b) if s < 0 else m.wall(b, a)
        w.box(w.length/2, E(75), w.length, 2.5, 9.2, WHITE, 0, top="d2d2cd")
        # The picture faces the bowl.
        if w.xy(1, 5)[0]**2+w.xy(1, 5)[1]**2 > w.xy(1, -5)[0]**2+w.xy(1, -5)[1]**2:
            w = m.wall(w.b, w.a)
        w.panel(w.length/2, E(75.7), w.length-1.4, 7.7, display("34506a"), 1.32)


def masts(m):
    for x, y, a in ((-219.1, 117.9, .12), (-154.4, 120.7, .03)):
        x, y = P(x, y)
        m.column(x, y, E(53.5), .62, 48, STEEL, 8 if m.detail else 5, .4)
        w = m.wall((x+3.45*cos(a), y+3.45*sin(a)), (x-3.45*cos(a), y-3.45*sin(a)))
        for i in range(6):
            z = E(91.6)+i*1.75
            w.box(3.45, z, 6.9, .5, 1.2, "6b747a", .5)
            w.row(6 if m.detail else 3, z+.2, .85, .8 if m.detail else 1.7, lit("fff6dd"), .1, .8)
        m.light(x, y-1, E(97), 26, "fff3d8", True)
    for x, y in ((-60, 0), (-18, -14), (-18, 14), (25, 0), (55, 0)):
        m.light(x, y, E(44), 34, "fff2d6")


def build(m):
    field(m)
    bowl(m)
    cheeks(m)
    peristyle(m)
    tower(m)
    screens(m)
    masts(m)
