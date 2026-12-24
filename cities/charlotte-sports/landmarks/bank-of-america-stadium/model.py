"""Bank of America Stadium. Uptown Charlotte, North Carolina.

Local axes follow the field: +Y runs toward the railway end, +X toward the
uptown sideline. Zero is the sunken playing surface, about five metres below
the entrance plazas. Contours were read from the 2016 USGS returns.
"""
from math import atan2, cos, hypot, pi, radians, sin

from art import (along, display, edges, glass, glow, lit, metal, rectangle,
                 seats, standing_seam, turf, warm, window)

PLACE = dict(
    name="Bank of America Stadium",
    at=[-80.85283704, 35.22582158],
    angle=39.9,
    group="stadium",
    order=1,
    detail=110,
    replace=[],
    view=[0, 0, 16, 16.75, 50, -12],
    anchor=[0, -132, 38],
)

BLUE, BLUE2 = "3d8fd4", "4799dc"
CLUB = "a5a5a4"
CONCRETE = "bdb9af"
SHADE = "918e87"
BLACK = "30343a"
STEEL = metal("98a1a6")
WHITE = "eceeec"
DARK = glass("4a6474")
SHADOW = "3b3f43"

# Quarter plan sampled every six degrees from the sideline to the goal line.
FIELD = [40.5, 40.7, 41.5, 42.8, 45, 48, 50.8, 54.6, 60, 65, 66, 65.4, 63.4, 61.3, 60, 59.5]
SPLIT = [72, 72.3, 73.1, 75, 78.2, 82.5, 86.6, 90.8, 94, 96.1, 96.8, 95.7, 94.4, 91.6, 89.6, 88.8]
RIM = [107.5, 108.4, 110.2, 113, 116.4, 120.4, 124.1, 127.8, 131.3, 131.2, 129.2, 125.4,
       118.8, 113.6, 111.4, 110.8]
TOP = [44.8, 44.8, 44.8, 44.7, 44.6, 44.6, 44.6, 44.6, 44.4, 43.4, 41.9, 40.3, 37.6, 36.1, 35.2, 35]


def quarter(values, i):
    i %= 60
    return values[[i, 30-i, i-30, 60-i][i//15]]


def loop(values, inset=0):
    return [((quarter(values, i)-inset)*cos(i*pi/30), (quarter(values, i)-inset)*sin(i*pi/30))
            for i in range(60)]


def mirror(points):
    return points + [(-x, y) for x, y in points[::-1]]


def lift(p, z):
    return (*p, z)


def tier(m, near, far, low, high, rows, paint):
    """A closed rake. low and high may vary from section to section."""
    count = rows if m.detail else 1
    for i in range(60):
        j = (i+1) % 60
        # Walk clockwise, so the risers face the field.
        a, b, p, q = near[j], near[i], far[j], far[i]
        za, zb, zp, zq = low[j], low[i], high[j], high[i]
        tint = seats(paint(i))
        if not m.detail:
            m.quad(lift(a, za), lift(b, zb), lift(q, zq), lift(p, zp), tint)
            continue
        for k in range(count):
            s, t = k/count, (k+1)/count
            l, r, u, v = along(a, p, s), along(b, q, s), along(a, p, t), along(b, q, t)
            zl, zr = za+(zp-za)*s, zb+(zq-zb)*s
            zu, zv = za+(zp-za)*t, zb+(zq-zb)*t
            m.quad(lift(l, zl), lift(r, zr), lift(r, zv), lift(l, zu), tint)
            m.quad(lift(l, zu), lift(r, zv), lift(v, zv), lift(u, zu), tint)


def aisle(m, near, far, low, high, rows, i, s, t, width, tint, over, shift=0.):
    """A strip up the rake at a section line."""
    a, b = lift(near[i], low[i]), lift(far[i], high[i])
    j = (i+1) % 60
    a = along(a, lift(near[j], low[j]), shift)
    b = along(b, lift(far[j], high[j]), shift)
    dx, dy = b[0]-a[0], b[1]-a[1]
    n = hypot(dx, dy)
    ox, oy = dy/n*width/2, -dx/n*width/2
    up = (b[2]-a[2])/rows+over
    def at(k, side):
        x, y, z = along(a, b, k)
        return (x+ox*side, y+oy*side, z+up)
    m.quad(at(s, -1), at(s, 1), at(t, 1), at(t, -1), tint)


def field(m):
    # The map terrain rises .72 m inside one corner, so the turf sits just above it.
    m.cap(loop(FIELD), .92, turf("4d8145"))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), .98, turf("5d9950" if j % 2 else "528c48"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), .98, turf("2f79b4"))
        m.cap(rectangle(s*25.2, 0, 1.6, 113), 1.04, WHITE)
        m.cap(rectangle(0, s*55.7, 48.8, 1.6), 1.04, WHITE)
        m.column(0, s*57.2, .92, .17, 3, "efc84a", 6)
        m.beam((0, s*57.2, 3.8), (0, s*54.9, 4.03), .13, "efc84a", 4)
        m.beam((-2.82, s*54.9, 4.03), (2.82, s*54.9, 4.03), .1, "efc84a", 4)
        for e in (-1, 1):
            m.beam((e*2.82, s*54.9, 4.03), (e*2.82, s*54.9, 14.7), .08, "efc84a", 4)
    if m.detail:
        for j in range(-10, 11):
            m.cap(rectangle(0, j*4.572, 48.77, .22 if j % 10 else .36), 1.05, WHITE)
        for j in range(-48, 49, 2):
            for x in (-2.82, 2.82):
                m.cap(rectangle(x, j*.9144, .62, .16), 1.06, WHITE)


def bowl(m):
    front, split, rim = loop(FIELD), loop(SPLIT), loop(RIM, .8)
    outer, wall = loop(RIM), loop(RIM, 7.5)
    top = [quarter(TOP, i) for i in range(60)]
    middle = [along(a, b, .52) for a, b in zip(front, split)]
    lane = [along(a, b, .55) for a, b in zip(front, split)]
    flat = lambda z: [z]*60
    # Blue field sections, a grey club belt on both sidelines, blue behind the goals.
    tier(m, front, middle, flat(2), flat(6.3), 6, lambda i: BLUE if i % 2 else BLUE2)
    tier(m, lane, split, flat(6.5), flat(11.6), 6,
         lambda i: CLUB if min(i % 30, 29-i % 30) < 8 else BLUE)
    for i in range(60):
        j = (i+1) % 60
        m.quad(lift(front[j], .5), lift(front[i], .5), lift(front[i], 2), lift(front[j], 2), BLACK)
        m.quad(lift(middle[j], 6.3), lift(middle[i], 6.3), lift(lane[i], 6.5), lift(lane[j], 6.5), CONCRETE)
    low = flat(24.03)
    high = [z-1.55 for z in top]
    tier(m, split, rim, low, high, 14, lambda i: BLUE if i % 2 else BLUE2)
    # Glazed suites and a continuous dark ribbon board under the upper deck.
    for i in range(60):
        j = (i+1) % 60
        w = m.wall(split[j], split[i])
        n = w.length
        w.panel(n/2, 11.6, n, 12.65, CONCRETE, 0)
        w.panel(n/2, 12.2, n, 2.7, DARK, .08)
        w.panel(n/2, 16.2, n, 2.5, DARK, .08)
        w.panel(n/2, 19.7, n, 1.9, display("275c8c"), .12)
        if m.detail:
            for k in (1, 2):
                w.panel(n*k/3, 12.2, .3, 6.5, SHADE, .14)
        if i % 5 in (1, 3) or i % 7 == 2:
            w.panel(n*(.18 if i % 2 else .5), 16.4, n*.27, 2, window("e8c088"), .16)
        # Back of the front rail, seen from the upper rows.
        m.quad(lift(split[i], 24.03), lift(split[j], 24.03), lift(split[j], 24.25), lift(split[i], 24.25), CONCRETE)
    # Parapet, sloping precast underside and the arcaded upper concourse.
    for i in range(60):
        j = (i+1) % 60
        a, b, c, d = outer[i], outer[j], rim[i], rim[j]
        zi, zj = top[i], top[j]
        m.quad(lift(a, zi-2.7), lift(b, zj-2.7), lift(b, zj), lift(a, zi), CONCRETE)
        m.quad(lift(d, zj-1.55), lift(c, zi-1.55), lift(c, zi), lift(d, zj), CONCRETE)
        m.quad(lift(a, zi), lift(b, zj), lift(d, zj), lift(c, zi), "cfccc3")
        p, q = wall[i], wall[j]
        m.quad(lift(p, zi-8), lift(q, zj-8), lift(b, zj-2.7), lift(a, zi-2.7), SHADE)
        m.quad(lift(p, -1), lift(q, -1), lift(q, zj-8), lift(p, zi-8), CONCRETE)
        w = m.wall(p, q)
        crown = min(zi, zj)-8.9
        w.arch(w.length/2, 23.3, w.length-2, crown-23.3, SHADOW, .07, 8 if m.detail else 3)
        if m.detail:
            # Raker and column at each section line.
            x, y = cos(i*pi/30), sin(i*pi/30)
            tx, ty = -y*.45, x*.45
            pts = [(*p, 23.1), (p[0]+x*1.3, p[1]+y*1.3, 23.1), (p[0]+x*1.5, p[1]+y*1.5, zi-9),
                   (a[0]+x*.25, a[1]+y*.25, zi-3.4), (a[0]+x*.25, a[1]+y*.25, zi-.4), (*p, zi-6)]
            for sign in (-1, 1):
                r = [(X+tx*sign, Y+ty*sign, Z) for X, Y, Z in pts]
                r = r if sign < 0 else r[::-1]
                for k in ((0, 1, 2), (0, 2, 5), (2, 3, 4), (2, 4, 5)) if sign < 0 else ((5, 4, 3), (5, 3, 0), (3, 2, 1), (3, 1, 0)):
                    m.tri(*(r[e] for e in k), CONCRETE)
            for k in (1, 2, 3):
                u, v = pts[k], pts[k+1]
                m.quad((u[0]-tx, u[1]-ty, u[2]), (u[0]+tx, u[1]+ty, u[2]),
                       (v[0]+tx, v[1]+ty, v[2]), (v[0]-tx, v[1]-ty, v[2]), CONCRETE)
    if m.detail:
        for i in range(60):
            aisle(m, split, rim, low, high, 14, i, 0, 1, 1.15, "cbc4b4", .05)
            aisle(m, front, middle, flat(2), flat(6.3), 6, i, 0, 1, .9, "cbc4b4", .05)
            aisle(m, lane, split, flat(6.5), flat(11.6), 6, i, 0, 1, .9, "cbc4b4", .05)
            if i % 2:
                aisle(m, split, rim, low, high, 14, i, .12, .24, 2.7, CONCRETE, .12)
                aisle(m, split, rim, low, high, 14, i, .14, .22, 1.7, SHADOW, .17)
                aisle(m, lane, split, flat(6.5), flat(11.6), 6, i, .06, .32, 1.9, SHADOW, .12)
    # Low field suites at the railway end.
    m.box(0, 63.6, .5, 45, 4.6, 3.7, WHITE, top=BLACK)
    m.wall((22.5, 61.3), (-22.5, 61.3)).panel(22.5, 1.9, 44, 1.6, DARK, .08)


HALF = [(39, -134), (40.5, -141), (45, -141), (56, -138.5), (66, -134), (75, -129), (81, -117.5), (87, -110),
        (93, -102), (99, -95), (105, -88), (114, -84.5), (118.5, -73), (121.5, -62), (123.5, -50),
        (123.5, -38), (117, -33), (117, 33), (114, 41), (113, 50), (112, 60), (109, 69), (105, 78),
        (97, 86), (86, 94), (82, 104), (75, 111), (67, 116), (58, 119.5), (50, 122.5), (44, 121),
        (43, 109)]


def podium(m):
    """Dark brick piers, dark glazing and pale belts around the lower concourses."""
    plan = mirror(HALF)
    m.sides(plan, -1, plan, 24.2, CONCRETE)
    m.cap(plan, 23.1, "c6c1b5", [loop(RIM, 7.6)[::-1]])
    n = len(HALF)
    for k, (a, b) in enumerate(edges(plan)):
        # Inside face of the terrace parapet.
        m.quad(lift(b, 23.1), lift(a, 23.1), lift(a, 24.2), lift(b, 24.2), CONCRETE)
        w = m.wall(a, b)
        if w.length < 4 or k in (n-1, 2*n-1, 16, 2*n-2-16):
            continue
        rail = (a[1]+b[1])/2 > 78
        base = 5.5 if rail else 9.3
        w.panel(w.length/2, base, w.length, 21.8-base, DARK, .06)
        for z in (13.4, 17.7):
            w.panel(w.length/2, z, w.length, 1.3, "cfccc3", .13)
        count = max(1, round(w.length/6.4))
        for j in range(count):
            s = w.length*(j+.5)/count
            if m.detail:
                w.box(w.length*j/count, -1, 1.25, 1.3, 24.4, BLACK, .3)
            else:
                w.panel(w.length*j/count, -1, 1.25, 24.4, BLACK, .5)
            if m.detail:
                w.panel(s, base, .2, 21.8-base, SHADE, .12)
            if (k*5+j*3) % 7 in (0, 3):
                w.panel(s+1.1, (14.7, 18.9, 10.1)[(k+j) % 3], 1.6, 2.4, window("e6bf86"), .17)


def canopy(m, outside, inside):
    """A shallow curved metal roof over an escalator hall."""
    roof = standing_seam("a9b0b3")
    profile = [(0, 27.2), (.3, 28.9), (.62, 29.5), (1, 28.4)]
    for (a, b), (p, q) in zip(zip(outside, outside[1:]), zip(inside, inside[1:])):
        for (s, y), (t, z) in zip(profile, profile[1:]):
            face = [lift(along(a, p, s), y), lift(along(b, q, s), y), lift(along(b, q, t), z), lift(along(a, p, t), z)]
            m.quad(*face, roof)
        m.quad(lift(a, 24.2), lift(b, 24.2), lift(b, 26.4), lift(a, 26.4), DARK)
        m.quad(lift(a, 26.4), lift(b, 26.4), lift(b, 27.25), lift(a, 27.25), WHITE)
        m.quad(lift(q, 23.1), lift(p, 23.1), lift(p, 28.4), lift(q, 28.4), CONCRETE)
    for a, p, flip in ((outside[0], inside[0], False), (outside[-1], inside[-1], True)):
        r = [lift(a, 23.1), *[lift(along(a, p, s), z) for s, z in profile], lift(p, 23.1)]
        r = r if flip else r[::-1]
        for i in range(1, len(r)-1):
            m.tri(r[0], r[i], r[i+1], CONCRETE)


def entrance(m, front, turn):
    """Paired domes and an arched glazed hall. The same gate is used three times."""
    c, s = cos(turn), sin(turn)
    def p(x, out):
        return (x*c+out*s, x*s-out*c)
    def ring(x0, x1, back, face):
        return [p(x0, face), p(x1, face), p(x1, back), p(x0, back)]
    # Curved roof of the central hall, highest over the doorway.
    steps = 10 if m.detail else 6
    curve = [(-16+32*j/steps, 27.2+3.9*sin(pi*j/steps)) for j in range(steps+1)]
    back, face = front-17, front-1.4
    for (x, z), (u, v) in zip(curve, curve[1:]):
        m.quad(lift(p(x, face), z), lift(p(u, face), v), lift(p(u, back), v), lift(p(x, back), z), "d4d4cf")
        m.quad(lift(p(x, face), -1), lift(p(u, face), -1), lift(p(u, face), v), lift(p(x, face), z), BLACK)
        m.quad(lift(p(u, back), 22), lift(p(x, back), 22), lift(p(x, back), z), lift(p(u, back), v), CONCRETE)
        if abs(x+u) < 27:
            m.quad(lift(p(x, face-1), z+.12), lift(p(u, face-1), v+.12),
                   lift(p(u, face-6), v+.12), lift(p(x, face-6), z+.12), glass("26313b"))
            m.quad(lift(p(x, face+.1), 14.8), lift(p(u, face+.1), 14.8),
                   lift(p(u, face+.1), v-2.1), lift(p(x, face+.1), z-2.1), glass("4b7187"))
    w = m.wall(p(-16, face), p(16, face))
    w.arch(16, 5, 23, 7.4, SHADOW, .1, 8)
    for j in (1, 2, 4):
        w.panel(4.5+j*4.6, 5.3, 2.3, 3.1, warm("ffd39a"), .16)
    w.box(16, 12.7, 27, 1.5, 1.5, "c9ccca", .5)
    if m.detail:
        for j in range(1, 8):
            x = -16+4*j
            w.panel(16+x, 14.8, .22, 10.2+3.9*cos(pi*x/32), "c3cacb", .2)
        for z in (18, 21.2, 24.4):
            w.panel(16, z, 25.6, .2, "c3cacb", .2)
    for j in (1, 4):
        w.panel(6+4*j, 18.4, 3, 2.5, window("e6c48e"), .15)
    for side in (-1, 1):
        x = side*23.3
        m.prism(ring(x-8.2, x+8.2, front-17.2, front+.4), -1, 13, BLACK, False,
                ring(x-7.4, x+7.4, front-16.6, front-.6))
        m.prism(ring(x-7.4, x+7.4, front-16.6, front-.6), 13, 28.6, BLACK, CONCRETE)
        u, v = p(x, front-9)
        n = 16 if m.detail else 10
        m.column(u, v, 28.6, 7.9, 1.6, CONCRETE, n, phase=turn+pi/n)
        # Pale lantern glass: the domes glow, the brick tower does not.
        m.column(u, v, 30.2, 7.2, 2.4, glow("9fcfd6"), n, cap=False, phase=turn+pi/n)
        r, rows = 7.7, 4 if m.detail else 3
        m.column(u, v, 32.6, r, .5, metal("b9c9c8"), n, phase=turn+pi/n)
        m.dome(u, v, 33.1, r-.2, 4.8, glow("86bfc2"), n, rows)
        if m.detail:
            for i in range(16):
                a = turn+pi*i/8
                path = [(u+(r-.1)*cos(t)*cos(a), v+(r-.1)*cos(t)*sin(a), 33.13+4.83*sin(t))
                        for t in (0, .42, .84, 1.26)]
                m.rail(path, .09, "e1ebe8", 3)
        f = m.wall(p(x-7.4, front-.6), p(x+7.4, front-.6))
        f.panel(7.4, 15.4, 8.4, 8.6, "2478ae", .12)
        f.panel(7.4, 5.4, 3, 3.6, DARK, .7)
        m.light(u, v, 34, 12, "4c9fd8")
    m.light(*p(0, front+3), 8, 17, "ffd7a0")


def boards(m):
    for s in (-1, 1):
        y = s*114.9
        m.box(0, y, 38.4, 68, 7.4, 19.3, metal("a4a9ab"), top=BLACK)
        for e in (-1, 1):
            m.box(e*37, y, 37.6, 6, 8.2, 20.1, BLACK)
            for x in (e*30, e*12):
                m.box(x, s*112.5, 26, 1, 2, 12.6, STEEL)
        w = m.wall((s*34, s*111.2), (-s*34, s*111.2))
        w.panel(34, 40.4, 61, 16.8, display("2a506e"), .15)
        w.panel(34, 38.5, 66, 1.5, BLACK, .12)
        # A bowed lattice truss carries the lamps and flag masts.
        crown = [(-34+68*j/8, 58+5.6*sin(pi*j/8)) for j in range(9)]
        for d in ((-1.8, 1.8) if m.detail else (0,)):
            m.rail([(x, y+d, z) for x, z in crown], .3, BLACK, 4)
            if m.detail:
                for j, (x, z) in enumerate(crown[1:-1], 1):
                    m.beam((x, y+d, 57.6), (x, y+d, z), .16, BLACK, 4)
                    q = crown[j+1 if j < 4 else j-1]
                    m.beam((x, y+d, 57.6), (*[q[0], y+d], q[1]), .14, BLACK, 4)
        for x, h, tint in ((-6.5, 72, "3c6799"), (0, 74.6 if s < 0 else 73.5, "c24b48"), (6.5, 72, "e8e9e6")):
            m.column(x, y, 57.6, .22, h-57.6, WHITE, 6, .13)
            m.quad((x, y, h-2.8), (x+3.7, y+.8, h-2.9), (x+3.7, y+.8, h-.5), (x, y, h-.4), tint)
            m.quad((x, y, h-.4), (x+3.7, y+.8, h-.5), (x+3.7, y+.8, h-2.9), (x, y, h-2.8), tint)


def lights(m):
    """Four racks cantilevered over the corner stands on three pale arms."""
    for sx in (-1, 1):
        for sy in (-1, 1):
            a, b = (sx*90, sy*44.5), (sx*78.5, sy*81)
            for rear, t in (((104.5, 53), .12), ((99, 67), .5), ((92.5, 82), .88)):
                tip = along(a, b, t)
                root = (sx*rear[0], sy*rear[1])
                m.beam((*root, 42.6), (*root, 47.1), .6, WHITE, 4)
                m.beam((*root, 46.9), (*tip, 51.2), .62, WHITE, 4)
            # Orient the lamp face toward midfield.
            w = m.wall(*((b, a) if sx*sy > 0 else (a, b)))
            w.box(w.length/2, 50.8, w.length, 1.6, .5, STEEL)
            w.box(w.length/2, 51.3, w.length, .5, 1.85, BLACK)
            if m.detail:
                for row in (0, 1):
                    for j in range(19):
                        w.panel(1+j*(w.length-2)/18, 51.42+row*.86, 1.25, .66, lit("fff6dc"), .3)
            else:
                w.panel(w.length/2, 51.6, w.length-1, 1.1, lit("fff6dc"), .3)
            for t in (.2, .8):
                m.light(*along(a, b, t), 51.8, 14, "fff1d2", True)
            m.light(sx*34, sy*30, 9, 48, "fff4dc")
            masts = [(107.1, 13.3, 53.2), (107.8, 26, 53.2), (108.1, 40, 53.2),
                     (87.9, 97.2, 53.2), (76, 105.4, 51.7), (62, 111.8, 50), (48, 115, 48.5)]
            for x, y, h in masts:
                m.column(sx*x, sy*y, 38, .2, h-38, WHITE, 5 if m.detail else 3, .13)
                if m.detail:
                    m.box(sx*x, sy*y, h-.75, .9, .9, .55, STEEL, atan2(sy*y, sx*x))
        m.column(sx*107, 0, 38, .2, 15.2, WHITE, 5 if m.detail else 3, .13)


def build(m):
    field(m)
    bowl(m)
    podium(m)
    for s in (-1, 1):
        def side(points):
            return [(s*x, y) for x, y in points]
        def roof(outer, inner):
            outer, inner = side(outer), side(inner)
            canopy(m, *(outer, inner) if s > 0 else (outer[::-1], inner[::-1]))
        roof([(40.8, -141), (45, -141), (56, -138.5), (66, -134), (75, -129)],
             [(40.8, -129), (45, -129), (52.5, -127.5), (60, -124.5), (68, -119.5)])
        roof([(114, -84.5), (118.5, -73), (121.5, -62), (123.5, -50), (123.5, -38)],
             [(102.5, -78.5), (107, -69), (109.7, -59.5), (111, -50), (111, -38)])
        # White-roofed rooms on the terrace between the two escalator halls.
        block = side([(82, -115.7), (87, -109.5), (93, -101.5), (99, -94.5), (104, -87.5),
                      (98.5, -83), (93, -89.7), (87.5, -96.7), (81.8, -104), (76.7, -110.5)])
        m.prism(block if s > 0 else block[::-1], 23.2, 26.7, "aaa9a2", "dfdfd9")
    entrance(m, 141.5, 0)
    entrance(m, 122.4, pi/2)
    entrance(m, 122.4, -pi/2)
    # Rounded service block outside the railway end.
    round_end = [(16, 109), *[(16*cos(pi*j/10), 117+13.6*sin(pi*j/10)) for j in range(11)], (-16, 109)]
    m.prism(round_end, -1, 32, CONCRETE, "c9c7c0")
    for w in m.walls(round_end)[1:-1]:
        for z in (6, 13, 20, 26):
            w.panel(w.length/2, z, w.length, 2.4, DARK, .08)
    for s in (-1, 1):
        m.box(s*18.8, 116.5, -1, 6, 15, 28, BLACK, top=CONCRETE)
    boards(m)
    lights(m)
