"""Northwest Stadium, Landover. Original geometry fitted to local lidar contours.

Local +X follows the field toward the southeast end zone. Zero is the playing
surface survey level. The surrounding plaza is about 7.1 m higher.
"""
from math import cos, sin, hypot, radians, pi
from art import (along, curtain, glass, lit, metal, display, rectangle, seats, turf, warm)

PLACE = dict(
    name="Northwest Stadium", at=[-76.86448421, 38.90767572], angle=-30,
    group="stadium", order=9, detail=100, replace=[],
    view=[0, 0, 20, 17.0, 50, -38], anchor=[0, 0, 56],
)

WHITE = metal("e6e8e6")
STEEL = metal("9aa3a8")
CONCRETE = "cbc4b6"
SHADE = "8b867e"
DARK = "3b3a3d"
BURGUNDY = "6d2029"
SEAT = "983a3b"
GOLD = "c39a45"
PLAZA, TERRACE = 7.1, 31.0

# Contour radii in metres every ten degrees, 0 at an end zone, 90 at midfield.
# Medians of the four survey quadrants. FRONT is an estimate below grade.
FRONT = (60, 61.5, 65.5, 63, 54, 46.5, 41.5, 38.5, 36.5, 36)
CLUB = (91, 91, 91, 90.5, 84.5, 75.5, 69.5, 66.5, 64.5, 64)
UPPER = (99.5, 100, 103, 104, 99, 91.5, 84, 80.5, 78.3, 77.8)
RING = (126, 126.5, 130, 130.5, 127.5, 121, 114.5, 109.5, 106.5, 105.5)
OUTER = (139, 141, 144, 144.5, 142, 138, 134, 130, 126, 124)

COUNT = 72
ANGLE = [2.5+5*i for i in range(COUNT)]


def radius(table, a):
    """Smooth, mirrored interpolation of a quarter contour."""
    a = a % 180
    t = (180-a if a > 90 else a)/10
    i = min(8, int(t))
    f = t-i
    def at(k):
        k = abs(k)
        return table[18-k if k > 9 else k]
    p, q, r, s = at(i-1), at(i), at(i+1), at(i+2)
    return q+.5*f*(r-p+f*(2*p-5*q+4*r-s+f*(3*(q-r)+s-p)))


def polar(r, a):
    return (r*cos(radians(a)), r*sin(radians(a)))


# The survey ground dips under the seats. Open it where the lower tier covers it.
PLACE["cut"] = [[polar(radius(CLUB, a)*.965, a) for a in range(0, 360, 15)]]


def contour(table, add=0):
    return [polar(radius(table, a)+add, a) for a in ANGLE]


def offset(path):
    """Unit outward normals of a counterclockwise contour."""
    out = []
    for i in range(COUNT):
        a, b = path[i-1], path[(i+1) % COUNT]
        d = hypot(b[0]-a[0], b[1]-a[1])
        out.append(((b[1]-a[1])/d, (a[0]-b[0])/d))
    return out


def push(p, n, d):
    return (p[0]+n[0]*d, p[1]+n[1]*d)


def middle(i):
    """Angle from the field axis of segment i, folded to a quadrant."""
    a = (5*(i+1)) % 180
    return min(a, 180-a)


def upper_size(i):
    """Depth and top height. The sidelines rise in steps above the ends."""
    a = middle(i)
    if a >= 65:
        return 24., 43.6
    if a >= 60:
        return 18., 39.4
    if a >= 55:
        return 15.5, 38.4
    return 13., 37.7


def rake(m, a, b, c, d, z, top, rows, color, aisle=True, portal=False):
    """One tapered seating section. a,b are the field edge, c,d the back."""
    paint = seats(color)
    if not m.detail:
        m.quad((*a, z), (*b, z), (*d, top), (*c, top), paint)
        return
    rise = (top-z)/rows
    for j in range(rows):
        s, t = j/rows, (j+1)/rows
        # Center each tread on the surveyed incline.
        low, high = z+rise*max(0, j-.5), z+rise*(j+.5)
        p, q = along(a, c, s), along(b, d, s)
        u, v = along(a, c, t), along(b, d, t)
        m.quad((*p, low), (*q, low), (*q, high), (*p, high), paint)
        m.quad((*p, high), (*q, high), (*v, high), (*u, high), paint)
    m.quad((*c, top-rise/2), (*d, top-rise/2), (*d, top), (*c, top), paint)
    if aisle:
        def mark(s, t, w, tint, up):
            pts = []
            for k, side in ((s, -1), (s, 1), (t, 1), (t, -1)):
                p, q = along(a, c, k), along(b, d, k)
                f = .5+side*w/hypot(q[0]-p[0], q[1]-p[1])
                pts.append((*along(p, q, f), z+(top-z)*k+rise/2+up))
            m.quad(*pts, tint)
        mark(0, 1-1/rows, .5, CONCRETE, .06)
        if portal:
            mark(.3, .5, 1.5, DARK, .14)


def wall(m, a, b, z, top, tint, inward=False):
    if inward:
        a, b = b, a
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def gridiron(m, z):
    chalk = "f4f2e6"
    for j in range(10):
        m.cap(rectangle((j-4.5)*9.144, 0, 9.144, 48.77), z, turf("5f9448" if j % 2 else "548841"))
    for s in (-1, 1):
        m.cap(rectangle(s*50.292, 0, 9.144, 48.77), z, turf("7a2f35"))
        m.cap(rectangle(0, s*24.9, 111.6, 1.2), z+.06, chalk)
        m.cap(rectangle(s*55.4, 0, 1.2, 48.6), z+.06, chalk)
        # Offset pedestal, crossbar and two uprights.
        x = s*54.86
        m.wire((s*56.8, 0, z), (s*56.8, 0, z+2.4), .17, "e9c74d")
        m.wire((s*56.8, 0, z+2.4), (x, 0, z+3.05), .15, "e9c74d")
        m.wire((x, -2.82, z+3.05), (x, 2.82, z+3.05), .14, "e9c74d")
        for y in (-2.82, 2.82):
            m.wire((x, y, z+3.05), (x, y, z+13.7), .13, "e9c74d")
    for j in range(-10, 11):
        m.cap(rectangle(j*4.572, 0, .36 if j % 10 == 0 else .22, 48.3), z+.05, chalk)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for y in (-2.82, 2.82):
                    m.cap(rectangle(j*.9144, y, .13, .66), z+.05, chalk)


def bowl(m):
    front, club, upper = contour(FRONT), contour(CLUB), contour(UPPER)
    n = offset(upper)
    club_back = [push(p, q, -.7) for p, q in zip(upper, n)]
    lower_back = [push(p, q, -.35) for p, q in zip(club, offset(club))]
    m.cap(front, .85, turf("4c7a40"))
    gridiron(m, .95)
    ledge = contour(RING, -1.5)
    # Two survey intervals share one inner face at a distance. Rims never change.
    step = 1 if m.detail else 2
    for i in range(0, COUNT, step):
        j = (i+step) % COUNT
        a = middle(i)
        # Field wall and the lower tier.
        if m.detail:
            wall(m, front[i], front[j], .7, 1.3, BURGUNDY, True)
            m.quad((*lower_back[i], 8), (*lower_back[j], 8), (*club[j], 8), (*club[i], 8), SHADE)
            m.quad((*club_back[i], 19.8), (*club_back[j], 19.8), (*upper[j], 19.8), (*upper[i], 19.8), SHADE)
        near, far = (lower_back, club_back) if m.detail else (club, upper)
        rake(m, front[i], front[j], near[i], near[j], 1.3 if m.detail else .8, 8, 7, SEAT)
        # Club tier with its lit ribbon. Sideline seats are dark, ends are gold.
        wall(m, club[i], club[j], 8, 13, DARK, True)
        rake(m, club[i], club[j], far[i], far[j], 13, 19.8, 4,
             "6b6262" if a >= 70 else GOLD, portal=i % 2 == 0)
        # Suites and press boxes sit in the shadow under the upper deck.
        wall(m, upper[i], upper[j], 19.8, 27.7, glass("39434b"), True)
        wall(m, upper[i], upper[j], 27.7, 31, BURGUNDY, True)
        for path, z, h in ((club, 11.4, .8), (upper, 28.4, .8)):
            nx = [push(path[k], n[k], -.12) for k in (i, j)]
            wall(m, *nx, z, z+h, lit("b9474a"), True)
        # Exterior concourse wall.
        r, s = ledge[i], ledge[j]
        wall(m, r, s, 3.5, 13, CONCRETE)
        wall(m, r, s, 13, 29.3, curtain("4b7c76"))
    for i in range(COUNT):
        j = (i+1) % COUNT
        a = middle(i)
        depth, top = upper_size(i)
        if (i*7+i//5) % 4 == 0:
            p = [push(along(upper[i], upper[j], f), n[i], -.45) for f in (.18, .62)]
            wall(m, *p, 22.0, 24.1, warm("e9bd82"), True)
        if m.detail:
            p = [push(upper[k], n[k], -.1) for k in (i, j)]
            wall(m, *p, 24.6, 25.2, CONCRETE, True)
        # Upper tier, flat rim walk and rear parapet.
        c, d = push(upper[i], n[i], depth-3.5), push(upper[j], n[j], depth-3.5)
        e, f = push(upper[i], n[i], depth), push(upper[j], n[j], depth)
        rake(m, upper[i], upper[j], c, d, TERRACE, top, 8 if a >= 65 else 5, SEAT,
             portal=i % 2 == 1)
        m.quad((*c, top), (*d, top), (*f, top), (*e, top), "743138")
        wall(m, e, f, top, top+1, BURGUNDY, True)
        # Raked underside, seen from the plaza as pale horizontal louvres.
        back = 9.5 if a >= 65 else 4.5
        g, h = push(upper[i], n[i], depth-back), push(upper[j], n[j], depth-back)
        m.quad((*g, TERRACE), (*h, TERRACE), (*f, top+1), (*e, top+1), "b9b6ad")
        if m.detail:
            for k in range(1, 4):
                t = k/4
                p, q = along(g, e, t), along(h, f, t)
                z = TERRACE+(top+1-TERRACE)*t
                m.quad((*push(p, n[i], .15), z), (*push(q, n[j], .15), z),
                       (*push(q, n[j], .2), z+.4), (*push(p, n[i], .2), z+.4), WHITE)
        # Close the stepped rim where neighbouring sections differ.
        other, other_top = upper_size(j)
        if other != depth:
            big, small = (depth, other) if depth > other else (other, depth)
            hi = max(top, other_top)
            back = 9.5 if big > 20 else 4.5
            inner = small-3.5
            side = [(inner, TERRACE), (big-back, TERRACE), (big, hi+1), (big-3.5, hi+.1),
                    (inner, TERRACE+(hi-TERRACE)*inner/(big-3.5))]
            pts = [(*push(upper[j], n[j], q), z) for q, z in side]
            for k in (1, 2, 3):
                m.tri(pts[0], pts[k], pts[k+1], "b9b6ad")
                m.tri(pts[0], pts[k+1], pts[k], "b9b6ad")
        # Main concourse roof and its glazed outside wall.
        r, s = ledge[i], ledge[j]
        lip, lop = polar(radius(RING, ANGLE[i])+1.2, ANGLE[i]), polar(radius(RING, ANGLE[j])+1.2, ANGLE[j])
        t, u = push(upper[i], n[i], 8), push(upper[j], n[j], 8)
        m.quad((*t, TERRACE), (*lip, TERRACE), (*lop, TERRACE), (*u, TERRACE), "c4c8c8")
        wall(m, lip, lop, 29.3, TERRACE+.9, WHITE)
        if m.detail:
            m.quad((*lip, 29.3), (*r, 29.3), (*s, 29.3), (*lop, 29.3), SHADE)
            w = m.wall(r, s)
            for z in (13, 18.3, 23.7):
                w.panel(w.length/2, z, w.length, .5, WHITE, .12)
            w.panel(w.length/2, 13, .32, 16.3, WHITE, .16)
            w.panel(0.3, 13, .32, 16.3, WHITE, .16)
            # Gate openings at plaza level.
            w.panel(w.length/2, 7.2, w.length*.62, 4.2, DARK, .12)
    # Concourse and gate lighting stays in a few small pools.
    for a in range(20, 380, 40):
        m.light(*polar(radius(RING, a)+3, a), 11, 15, "ffd9a0")


def ring(m):
    """White tubular crown on V struts, tied back to the seating deck."""
    sides = 5 if m.detail else 3
    upper = contour(UPPER)
    n = offset(upper)
    crown = contour(RING, -.3)
    foot = contour(RING, -2.2)
    for i in range(0, COUNT, 2):
        a = crown[i]
        m.beam((*a, 45.5), (*crown[(i+2) % COUNT], 45.5), .55, WHITE, sides)
        for k in (i-1, (i+1) % COUNT):
            m.beam((*foot[k], TERRACE), (*a, 45.5), .42, WHITE, sides)
        depth, top = upper_size(i)
        if depth < 20:
            m.beam((*push(upper[i], n[i], depth), top), (*a, 45.5), .33, WHITE, sides)
            if m.detail:
                m.beam((*push(upper[i], n[i], depth-1), TERRACE), (*a, 45.5), .24, WHITE, 4)


def corners(m):
    """Four broad ramp and concourse blocks around the glazed drum."""
    for first in (2, 26, 38, 62):
        west_south = first == 38
        roof = 35.4 if west_south else 29.8
        inner = [polar(radius(RING, ANGLE[(first+k) % COUNT])-1, ANGLE[(first+k) % COUNT]) for k in range(8)]
        outer = [polar(radius(OUTER, ANGLE[(first+k) % COUNT])+(2 if west_south else 0),
                       ANGLE[(first+k) % COUNT]) for k in range(8)]
        for k in range(7):
            a, b, c, d = inner[k], outer[k], outer[k+1], inner[k+1]
            m.quad((*a, roof), (*b, roof), (*c, roof), (*d, roof), "59626b" if west_south else "c9c2b2")
            wall(m, b, c, 3, roof, "55514e")
            w = m.wall(b, c)
            # Open levels, then a blank wind screen in burgundy or charcoal.
            for z in (12.2, 28.4) if not m.detail else (12.2, 17.6, 23, 28.4):
                if m.detail:
                    w.box(w.length/2, z, w.length, .7, 1.3, CONCRETE, .15)
                else:
                    w.panel(w.length/2, z, w.length, 1.3, CONCRETE, .5)
            if k not in (0, 6):
                w.panel(w.length/2, 14.1, w.length*.84, 13.4,
                        BURGUNDY if k % 2 else "34373d", .75)
            if west_south:
                w.box(w.length/2, 34.7, w.length, .8, .9, WHITE, .15)
        for k, (p, q) in enumerate(zip(inner, outer)):
            if k in (0, 7):
                u, v = (p, q) if k == 0 else (q, p)
                wall(m, u, v, 3, roof, CONCRETE)
                if m.detail:
                    e = m.wall(u, v)
                    for z in (12.5, 18, 23.5):
                        e.panel(e.length/2, z, e.length*.8, 2.8, DARK, .08)
            # Tall fins with arms returning to the drum make the scalloped crown.
            tip = roof+(1 if west_south else 3.4)
            if k % 2 == 0 or m.detail or k == 7:
                size = hypot(*q)
                o = (q[0]*(1+.7/size), q[1]*(1+.7/size))
                m.beam((*o, 4), (*o, tip), .45, WHITE, 4)
                m.beam((*o, tip), (*p, max(tip-.8, TERRACE+1)), .32, WHITE, 4)


def ends_and_gates(m):
    # Low, glazed southeast hall under a shallow white vault.
    path = [ANGLE[-3+k] for k in range(6)]
    inner = [polar(radius(RING, a)-1, a) for a in path]
    outer = [polar(radius(OUTER, a), a) for a in path]
    for k in range(5):
        a, b, c, d = inner[k], outer[k], outer[k+1], inner[k+1]
        u, v = along(a, b, .5), along(d, c, .5)
        m.quad((*a, 21.3), (*u, 22.6), (*v, 22.6), (*d, 21.3), "e9eae6")
        m.quad((*u, 22.6), (*b, 20.4), (*c, 20.4), (*v, 22.6), "e9eae6")
        wall(m, b, c, 3, 11, CONCRETE)
        wall(m, b, c, 11, 20.4, curtain("527f7c"))
        if m.detail:
            w = m.wall(b, c)
            for x in (.02, .33, .67):
                w.panel(w.length*x+.2, 11, .3, 9.4, WHITE, .1)
            w.panel(w.length/2, 15.4, w.length, .4, WHITE, .12)
            w.panel(w.length/2, 7.2, w.length*.6, 3.1, DARK, .1)
    # Curved entrance canopy on the southwest sideline.
    for k in range(6):
        x, y = -37+k*14.4, -37+(k+1)*14.4
        roof = [(-103.8, 18.9), (-111, 18.6), (-117.6, 16.9)]
        for (p, z), (q, t) in zip(roof, roof[1:]):
            m.quad((x, q, t), (y, q, t), (y, p, z), (x, p, z), "eceeec")
            m.quad((x, p, z-.5), (y, p, z-.5), (y, q, t-.5), (x, q, t-.5), SHADE)
        m.quad((x, -117.6, 16.4), (y, -117.6, 16.4), (y, -117.6, 16.9), (x, -117.6, 16.9), WHITE)
        if m.detail:
            m.box(x+.5, -115.8, 5, .6, .6, 11.6, WHITE, top=False, bottom=False)
        m.box((x+y)/2, -109, 5, 14.4, 9, 7.8, glass("506a6b"))
        if m.detail:
            m.box((x+y)/2, -113.6, 11.2, 13, .2, .5, lit("ffe2ae"))
    m.box(48.9, -115.8, 5, .6, .6, 11.6, WHITE, top=False, bottom=False)
    # The two elevator and suite-gate towers are point-symmetric.
    for s in (-1, 1):
        x, y = s*45.5, s*110
        m.box(x, y, 3, 14, 17, 38.6, "c9c1b1", bottom=False)
        m.box(x, y, 41.6, 15.6, 18.6, 1.1, WHITE)
        for dx in (-9, 9):
            m.box(x+dx, s*114.5, 34.2, 4, 3, .7, WHITE)
        out = m.wall((x-7*s, y+8.5*s), (x+7*s, y+8.5*s))
        if s > 0:
            out = m.wall((x+7, y+8.5), (x-7, y+8.5))
        out.panel(7, 8, 5.2, 32, glass("3b474e"), .12)
        out.box(7, 12.4, 16, 5, .7, WHITE, 2.4)
        for z in (15, 21, 33):
            out.panel(7, z, 3.6, 1.7, warm("e8c48f"), .2)
        if m.detail:
            for z in range(12, 40, 4):
                out.panel(7, z, 5.2, .35, WHITE, .24)
            for dx in (1.6, 12.4):
                out.panel(dx, 8, .5, 33, SHADE, .1)
        m.light(x, y+s*12, 10, 13, "ffd9a0")
    # Service cabin hung behind the crown at the northwest end.
    m.box(-128.5, 2.5, 37.5, 5, 14, 6, STEEL)
    for y in (-3.5, 8.5):
        m.beam((-128.5, y, 4), (-128.5, y, 37.5), .4, WHITE, 4)


def scoreboard(m):
    """Blank video wall in front of the northwest club seats."""
    x = -90.2
    m.box(x, 0, 12.1, 1.5, 39, 9.8, DARK)
    m.box(x-.2, 0, 21.9, 2.2, 40, .7, BURGUNDY)
    m.quad((x+.82, -18.8, 12.9), (x+.82, 18.8, 12.9), (x+.82, 18.8, 21.2), (x+.82, -18.8, 21.2), display("596b86"))
    for y in (-15, -5, 5, 15):
        m.beam((x-.3, y, 7.8), (x-.3, y, 12.1), .3, STEEL, 4)


def lighting(m):
    """Eight cantilevered truss frames carry the floodlights over the rims."""
    n = 5 if m.detail else 3
    for s in (-1, 1):
        for (u0, f0, b0), (u1, f1, b1) in (
                ((-81, 88.2, 97), (-51, 95.6, 106)), ((-37, 98.4, 108.6), (-6, 99.6, 109.6)),
                ((6, 99.6, 109.6), (37, 98.4, 108.6)), ((51, 95.6, 106), (81, 88.2, 97))):
            def at(t, line, z):
                f, b = (f0, b0) if line else (0, 0)
                front = f0+(f1-f0)*t
                back = b0+(b1-b0)*t
                return ((u0+(u1-u0)*t)*s, (front+(back-front)*line)*s, z)
            for t in (0, .5, 1):
                m.beam(at(t, .72, TERRACE), at(t, 1, 55.2), .46, WHITE, n, .3)
                m.beam(at(t, .93, 51.8), at(t, 0, 52.2), .3, WHITE, n)
                if m.detail:
                    m.beam(at(t, 1, 55.1), at(t, 0, 52.6), .2, WHITE, 3)
            for line, z in ((.93, 51.8), (0, 52.2)):
                m.beam(at(0, line, z), at(1, line, z), .27, WHITE, n)
            for a, b in ((0, .5), (.5, 1)):
                m.beam(at(a, .93, 51.8), at(b, 0, 52.2), .2, WHITE, 3)
                if m.detail:
                    m.beam(at(a, 0, 52.2), at(b, .93, 51.8), .2, WHITE, 3)
            # Long lamp gantry, facing down into the bowl.
            p, q = at(.02, -.03, 0)[:2], at(.98, -.03, 0)[:2]
            if s < 0:
                p, q = q, p
            # Local wall orientation puts its outside toward midfield.
            if (q[0]-p[0]) < 0:
                p, q = q, p
            if s < 0:
                p, q = q, p
            w = m.wall(p, q)
            w.box(w.length/2, 51.5, w.length, 1.1, .4, STEEL)
            w.box(w.length/2, 52.6, w.length, .3, 1.7, "59636a")
            if m.detail:
                for k in range(14):
                    w.panel(w.length*(k+.5)/14, 52.75, 1.35, 1.35, lit("fff3d4"), .22)
            else:
                for k in range(4):
                    w.panel(w.length*(k+.5)/4, 52.75, w.length*.17, 1.35, lit("fff3d4"), .22)
            m.light(*w.xy(w.length/2, 6), 50, 34, "fff0d0")


def build(m):
    bowl(m)
    ring(m)
    corners(m)
    ends_and_gates(m)
    scoreboard(m)
    lighting(m)
