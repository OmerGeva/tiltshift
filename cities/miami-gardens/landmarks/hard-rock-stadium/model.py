"""Hard Rock Stadium · Miami Gardens, Florida.

Local +X runs along the football field toward the southeast, +Y toward the
northeast. The canopy, mast positions and heights follow the USGS survey.
"""
from math import atan2, cos, hypot, pi, sin
from art import (
    along, circle, curtain, display, edges, glass, lit, metal,
    pavers, rectangle, seats, turf, washed,
)

PLACE = {'name': 'Hard Rock Stadium',
 'at': [-80.23884594, 25.95792941],
 'angle': -31.5,
 'group': 'attraction',
 'order': 1,
 'view': [0, 0, 22, 17.12, 54, 24],
 'detail': 130,
 'replace': [],
 'anchor': [0, 0, 60],
 'area': [(-137, -124), (137, -124), (137, 124), (-137, 124)]}

WHITE = washed("f3f4f1")
ROOF = "f1f2ee"
SOFFIT = "c9ccca"
STEEL = metal("dfe3e2")
CONCRETE = "bdbab1"
AQUA = "168f96"
# Canopy sections, from the outer edge to the field opening: half sizes, height.
ROOFLINE = [(136.9, 124.1, 49.1), (120, 108, 48.7), (92, 78, 49.4),
            (80, 58, 50.1), (76, 54, 50.7), (67.5, 40.1, 51.1)]
MASTS = [(94*i, 81.4*j) for i in (-1, 1) for j in (-1, 1)]


def rounded(a, b, r, n=4):
    """A counterclockwise rounded rectangle with matching vertex counts."""
    ring = []
    for x, y, q in [(a-r, -b+r, -1), (a-r, b-r, 0), (-a+r, b-r, 1), (-a+r, -b+r, 2)]:
        for i in range(n+1):
            t = (q+i/n)*pi/2
            ring.append((x+r*cos(t), y+r*sin(t)))
    return ring


def band(m, ring, z, h, tint):
    m.sides(ring, z, ring, z+h, tint)


def annulus(m, inner, outer, z, tint):
    for (a, b), (c, d) in zip(edges(inner), edges(outer)):
        m.quad((*c, z), (*d, z), (*b, z), (*a, z), tint)


def tier(m, inner, outer, z, top, rows, tint, aisles):
    """One continuous seating deck, with aisles pointing toward the field."""
    count = rows if m.detail else 1
    paint = seats(tint)
    pairs = zip(edges(inner), edges(outer)) if len(inner) > 2 else [(inner, outer)]
    for (a, b), (c, d) in pairs:
        for i in range(count):
            s, t = i/count, (i+1)/count
            p, q = along(a, c, s), along(b, d, s)
            u, v = along(a, c, t), along(b, d, t)
            low, high = z+(top-z)*s, z+(top-z)*t
            if m.detail:
                m.quad((*q, low), (*p, low), (*p, high), (*q, high), paint)
                low = high
            m.quad((*q, low), (*p, low), (*u, high), (*v, high), paint)
        if m.detail:
            width = hypot(d[0]-c[0], d[1]-c[1])
            n = max(1, round(width/aisles))
            rise = (top-z)/count+.07
            for j in range(n):
                k, e = j/n, .55/width
                p, q = along(a, b, max(0, k-e)), along(a, b, k+e)
                u, v = along(c, d, max(0, k-e)), along(c, d, k+e)
                m.quad((*q, z+rise), (*p, z+rise), (*u, top+rise), (*v, top+rise), "cfccc1")


def gridiron(m, z):
    """A regulation field with plain end zones and no painted marks."""
    white = "f8f8ec"
    m.cap(rounded(61.6, 41.5, 12, 4 if m.detail else 3), z-.14, turf("4d8445"))
    for j in range(10):
        m.cap(rectangle((j-4.5)*9.144, 0, 9.144, 48.77), z,
              turf("629950" if j % 2 else "558c48"))
    for s in (-1, 1):
        m.cap(rectangle(s*50.292, 0, 9.144, 48.77), z, turf("2f7f82"))
        m.cap(rectangle(0, s*25.2, 113.3, 1.7), z+.07, white)
        m.cap(rectangle(s*55.8, 0, 1.7, 48.8), z+.07, white)
        m.wire((s*56.9, 0, z), (s*56.9, 0, z+3.05), .15, "f0c84a")
        m.wire((s*56.9, 0, z+3.05), (s*54.9, 0, z+3.05), .13, "f0c84a")
        m.wire((s*54.9, -2.82, z+3.05), (s*54.9, 2.82, z+3.05), .12, "f0c84a")
        for y in (-2.82, 2.82):
            m.wire((s*54.9, y, z+3.05), (s*54.9, y, z+13.7), .1, "f0c84a")
    for j in range(-10, 11):
        m.cap(rectangle(j*4.572, 0, .24 if j % 10 else .4, 48.77), z+.06, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for y in (-23.6, -2.82, 2.82, 23.6):
                    m.cap(rectangle(j*.9144, y, .13, .66), z+.07, white)


def canopy(m):
    """A broad white square with a knife edge and an open rectangular centre."""
    rings = [(rectangle(0, 0, 2*a, 2*b), z) for a, b, z in ROOFLINE]
    for i, ((a, z), (b, h)) in enumerate(zip(rings, rings[1:])):
        for (p, q), (u, v) in zip(edges(a), edges(b)):
            m.quad((*p, z), (*q, z), (*v, h), (*u, h), "c9d9de" if i == 4 else ROOF)
    # Soffit: smooth sloping panels outside, a flat truss zone inside.
    edge, z = rings[0]
    band(m, edge, 48.35, .75, WHITE)
    lip = rectangle(0, 0, 2*113.5, 2*100.2)
    m.sides(lip, 44.2, edge, 48.35, SOFFIT)
    hole = rings[-1][0]
    mid = rectangle(0, 0, 2*80, 2*54)
    m.sides(mid, 46, lip, 44.2, "a9aeae")
    m.sides(hole, 46.9, mid, 46, "b9c4c6")
    # Inner truss, visible from the opposite stands through the opening.
    inner = rectangle(0, 0, 2*67.5, 2*40.1)
    for (a, b) in edges(inner):
        m.quad((*b, 46.9), (*a, 46.9), (*a, 51.1), (*b, 51.1), "d4dad9")
        if m.detail:
            n = round(hypot(b[0]-a[0], b[1]-a[1])/6)
            for j in range(n):
                p, q, r = along(a, b, j/n), along(a, b, (j+.5)/n), along(a, b, (j+1)/n)
                p, q, r = [(x*.996, y*.993) for x, y in (p, q, r)]
                m.wire((*p, 46.9), (*q, 51), .16, "7d898c")
                m.wire((*q, 51), (*r, 46.9), .16, "7d898c")
    # Joints in the glazed border.
    if m.detail:
        for s in (-1, 1):
            for j in range(-14, 15):
                m.wire((j*4.7, s*40.3, 51.2), (j*4.7, s*53.8, 50.82), .09, "8fa6ad")
            for j in range(-8, 9):
                m.wire((s*67.7, j*4.7, 51.2), (s*75.8, j*4.7, 50.82), .09, "8fa6ad")
        for a, b, z in ((120, 108, 48.75), (92, 78, 49.45)):
            r = rectangle(0, 0, 2*a, 2*b)
            for p, q in edges(r):
                m.wire((*p, z), (*q, z), .06, "cdd1ce")


def arches(m):
    """Bowed trusses standing above all four sides of the opening."""
    for s in (-1, 1):
        for axis, half, place, base, top in [(0, 60, s*61.4, 50, 61.7), (1, 39.5, s*70, 50.8, 58.9)]:
            n = (14 if axis == 0 else 10) if m.detail else 8
            def at(j, z=None):
                t = 2*j/n-1
                h = base+(top-base)*(1-t*t)
                return (half*t, place, h if z is None else z) if axis == 0 else (place, half*t, h if z is None else z)
            for j in range(n):
                m.beam(at(j), at(j+1), .4, WHITE, 5 if m.detail else 3)
                if j and (m.detail or j % 2 == 0):
                    m.wire(at(j, base), at(j), .16, WHITE)
                if m.detail and 0 < j < n-1:
                    a, b = (j, j+1) if j < n/2 else (j+1, j)
                    m.wire(at(a, base), at(b), .1, WHITE)


def masts(m):
    n = 16 if m.detail else 8
    for x, y in MASTS:
        i, j = (1 if x > 0 else -1), (1 if y > 0 else -1)
        m.lathe(x, y, [(12, 49.1), (6, 51.2), (3.7, 52.6)], "dfe5e5", n)
        m.lathe(x, y, [(3.7, 52.2), (3.1, 66), (1.85, 87), (1.2, 98), (.62, 102.5)], WHITE, n)
        m.lathe(x, y, [(.62, 102.5), (.9, 103), (.28, 104), (.1, 108.9)], STEEL, 8)
        # Sixteen cables from each mast land in the four surveyed anchor groups.
        for u, v, z in ((117.5*i, 106*j, 48.7), (72.3*i, 103.7*j, 48.7),
                        (115*i, 60.2*j, 48.7), (72*i, 60.4*j, 49.8)):
            for k in range(4):
                if not m.detail and k % 3:
                    continue
                w = (k-1.5)*1.25
                a = atan2(v-y, u-x)+pi/2
                m.wire((x, y, 92+k*2.7), (u+w*cos(a), v+w*sin(a), z+.9), .11, "e6eae8")
            if m.detail:
                m.box(u, v, z, 5, 1.1, 1.2, STEEL, atan2(v-y, u-x)+pi/2)
        m.light(x, y, 54, 17, "bfe6ee")
        m.light(x, y, 108.7, 3, "ff5a48", True)


def supports(m):
    """Eight super columns. A truss between each pair carries one mast."""
    n = 6 if m.detail else 4
    for i in (-1, 1):
        for j in (-1, 1):
            a, b = (66*i, 114.7*j), (122*i, 48.1*j)
            m.box(*a, 0, 4.4, 4.4, 46, CONCRETE, bottom=False)
            m.box(*b, 0, 4.4, 4.4, 46, CONCRETE, bottom=False)
            x, y = 94*i, 81.4*j
            m.column(x, y, 25, 1.5, 24, WHITE, 8, cap=False)
            m.column(x, y, 22.8, .5, 2.2, WHITE, 8, 1.5)
            for u, v in (a, b):
                m.beam((x, y, 26), (u, v, 43.8), .85, WHITE, n)
                m.beam((x, y, 45), (u, v, 45), .75, WHITE, n)
                if m.detail:
                    m.beam((x, y, 45), (*along((x, y), (u, v), .5), 34.9), .4, WHITE, 5)


def bow(m):
    """Curved steel hanging beneath each roof edge, with upright hangers."""
    for s in (-1, 1):
        for half, place, across in ((64, 118*s, True), (46, 126*s, False)):
            n = 16 if m.detail else 8
            def at(j, z=None):
                t = 2*j/n-1
                h = 33.4+10.8*t*t if z is None else z
                return (half*t, place, h) if across else (place, half*t, h)
            for j in range(n):
                m.beam(at(j), at(j+1), .38, WHITE, 5 if m.detail else 3)
                if j and (m.detail or j % 2 == 0):
                    m.wire(at(j), at(j, 45), .2, WHITE)


def deck(m, front, back, z, top, rows, aisles):
    """A straight upper stand with an exposed sloping underside."""
    tier(m, front, back, z, top, rows, AQUA, aisles)
    (a, b), (c, d) = front, back
    m.quad((*a, z-1.9), (*b, z-1.9), (*b, z+.3), (*a, z+.3), "26363d")
    m.quad((*a, z-1.9), (*b, z-1.9), (*d, top-4.8), (*c, top-4.8), "a5a49d")
    m.quad((*c, top-4.8), (*d, top-4.8), (*d, top+1.1), (*c, top+1.1), "cfcec7")
    for p, q in ((a, c), (b, d)):
        m.quad((*p, z-1.9), (*q, top-4.8), (*q, top+.5), (*p, z+.3), CONCRETE)
    if m.detail:
        n = round(hypot(d[0]-c[0], d[1]-c[1])/10)
        for j in range(n+1):
            p, q = along(a, b, j/n), along(c, d, j/n)
            m.beam((*along(p, q, .15), z), (*q, top-5.2), .55, CONCRETE, 4)
            m.beam((*along(p, q, .82), 20), (*along(p, q, .82), top-7.5), .5, CONCRETE, 4)


def bowl(m):
    """Continuous lower and club decks, with four separate upper stands."""
    n = 4 if m.detail else 3
    a, b, c = rounded(61.6, 41.5, 12, n), rounded(79, 58, 23, n), rounded(95, 75, 35, n)
    d, e, f = rounded(92, 72, 34, n), rounded(104, 84, 43, n), rounded(108, 92, 52, n)
    band(m, a, .5, 1.3, "ecece5")
    tier(m, a, b, 1.8, 6.6, 13, "1e9ba0", 8)
    tier(m, b, c, 6.6, 13.4, 14, "1b9499", 9)
    band(m, c, 13.4, 1.4, "3b474c")
    band(m, d, 14.2, 1.2, "e7e6df")
    annulus(m, d, c, 14.2, CONCRETE)
    tier(m, d, e, 15.4, 19.4, 7, "2a9da0", 9)
    annulus(m, e, f, 19.4, CONCRETE)
    band(m, f, 0, 19.4, "8f908a")
    if m.detail:
        for z in (5.7, 11.7, 17.4):
            annulus(m, f, rounded(109.4, 93.4, 53, n), z+.9, "d9d8d0")
            band(m, rounded(109.4, 93.4, 53, n), z, .9, "d9d8d0")
    for s in (-1, 1):
        deck(m, [(-62*s, -72*s), (62*s, -72*s)], [(-62*s, -107*s), (62*s, -107*s)], 22.2, 37.4, 22, 9.5)
        deck(m, [(93*s, -44*s), (93*s, 44*s)], [(120.5*s, -44*s), (120.5*s, 44*s)], 22.2, 35.4, 18, 9.7)


def front(m, plan, top, sides, bay):
    """Glazed club floors above a recessed, colonnaded entrance level."""
    m.prism(plan, 8.6, top, curtain("6d8f9c"), "c6c5bd")
    m.cap(plan, 8.6, "b5b4ac")
    walls = m.walls(plan)
    for k in sides:
        w = walls[k]
        w.panel(w.length/2, top-1.1, w.length, 1.8, WHITE, .3)
        w.panel(w.length/2, 8.4, w.length, 1.2, WHITE, .3)
        n = max(1, round(w.length/bay))
        for j in range(n):
            x = w.length*(j+.5)/n
            w.box(x, 0, .9, .9, 8.6, CONCRETE, -.7, False)
            if m.detail:
                for q in range(3):
                    w.panel(w.length*(j+q/3)/n, 9.6, .16, top-10.7, "d9e1e1", .16)
        if m.detail:
            for z in (12.7, 16.2):
                w.panel(w.length/2, z, w.length, .4, "d9e1e1", .18)


def clubs(m):
    """Curved long fronts, southeast terrace and the four stair towers."""
    for s in (-1, 1):
        n = 8
        arc = [(s*u, -s*(131.7-10*(u/68)**2)) for u in (-61+122*j/n for j in range(n+1))]
        front(m, arc+[(61*s, -92*s), (-61*s, -92*s)], 22.1, range(n), 7.6)
        lobby = [(-56*s, -112*s), (56*s, -112*s), (56*s, -92*s), (-56*s, -92*s)]
        m.prism(lobby, 0, 8.6, glass("41555c"), cap=False)
        w = m.wall(*lobby[:2])
        for j in range(16):
            w.panel(3.5+j*7, .3, 5.6, 5.2, curtain("7b98a0") if j % 5 in (1, 2) else glass("354a52"), .12)
        # Main doors with a thin entrance canopy. No lettering is shown.
        m.box(0, -s*127.8, 6.2, 22, 7, .55, WHITE)
        w.panel(56, .2, 13, 5.7, lit("ffd9a0"), .2)
        m.light(0, -s*126, 5.2, 17, "ffdca8", True)
        for u in (-55, 55):
            m.box(u, -s*117.6, 22, 13.6, 5, 3.4, "deded8")
        end = 134.4 if s > 0 else 125
        plan = [(108*s, -44.5*s), (end*s, -44.5*s), (end*s, 44.5*s), (108*s, 44.5*s)]
        front(m, plan, 22.8 if s > 0 else 21, [1], 7.4)
        m.prism([(108*s, -43*s), (116*s, -43*s), (116*s, 43*s), (108*s, 43*s)], 0, 8.6, glass("3f535a"), cap=False)
        w = m.wall((116*s, -43*s), (116*s, 43*s))
        w.panel(43, .2, 13, 5.7, lit("ffd9a0"), .2)
        m.box((end-2)*s, 0, 6.2, 8, 20, .55, WHITE)
        m.light((end-4)*s, 0, 5.2, 16, "ffdca8", True)


def ramps(m):
    """Paired spiral ramps and a straight stair at every corner."""
    turns, top = 3, 17.6
    n = 24 if m.detail else 8
    for i in (-1, 1):
        for j in (-1, 1):
            for x, y in ((90*i, 108.6*j), (120.5*i, 77.5*j)):
                start = atan2(y-81.4*j, x-94*i)+pi
                def at(k, r, z=0):
                    t = start+2*pi*k/n
                    return x+r*cos(t), y+r*sin(t), top*k/(n*turns)+z
                for k in range(n*turns):
                    m.quad(at(k, 11), at(k, 17), at(k+1, 17), at(k+1, 11), "aaa9a2")
                    m.quad(at(k, 17, -.5), at(k+1, 17, -.5), at(k+1, 17, 1.1), at(k, 17, 1.1), WHITE)
                    if m.detail:
                        m.quad(at(k, 11, -.5), at(k+1, 11, -.5), at(k+1, 11, 1.1), at(k, 11, 1.1), WHITE)
                for k in range(0, n, 3 if m.detail else 4):
                    u, v, _ = at(k, 14)
                    m.column(u, v, 0, .5, top*(turns-1)/turns+top*k/(n*turns), CONCRETE, 6 if m.detail else 4, cap=False)
                if m.detail:
                    for k in range(3):
                        u, v, z = at(n*k+n//2, 14)
                        m.light(u, v, z+2.6, 9, "ffe3b5", True)
            # The stair runs outward between the two ramps.
            p, q = (98*i, 85.5*j), (124*i, 112*j)
            dx, dy = (q[1]-p[1]), -(q[0]-p[0])
            k = 2.2/hypot(dx, dy)
            dx, dy = dx*k, dy*k
            for z, h, tint in ((17.6, .3, "b9b8b0"),):
                m.quad((p[0]-dx, p[1]-dy, z), (p[0]+dx, p[1]+dy, z), (q[0]+dx, q[1]+dy, h), (q[0]-dx, q[1]-dy, h), tint)
                for e in (-1, 1):
                    a, b = (p[0]+e*dx, p[1]+e*dy), (q[0]+e*dx, q[1]+e*dy)
                    m.quad((*a, z-.8), (*b, h-.3), (*b, h+1.2), (*a, z+1.2), WHITE)


def screens(m):
    """Four blank video boards under the inner roof corners, and field lights."""
    for i in (-1, 1):
        for j in (-1, 1):
            a = atan2(-j*47, -i*74)+pi/2
            m.box(77*i, 49.5*j, 32.4, 24, 1.8, 11, "273036", a)
            p, q = (cos(a)*11.5, sin(a)*11.5), (77*i-i*.88*1.2, 49.5*j-j*.55*1.2)
            m.wall((q[0]-p[0], q[1]-p[1]), (q[0]+p[0], q[1]+p[1])).panel(11.5, 32.9, 23, 10, display("2f8f99"), 0)
        for u in (-46, -23, 0, 23, 46):
            m.box(u, i*42.6, 45.3, 8, .8, 1, lit("fff6dc"))
            m.light(u, i*37, 44, 30, "f4f3e4")
        for v in (-24, 0, 24):
            m.box(i*70, v, 45.3, .8, 8, 1, lit("fff6dc"))


def setting(m):
    """A narrow apron and individual palms located from survey returns."""
    with m.drape():
        m.cap(rectangle(0, 0, 278, 252), .06, pavers("cfc9bb"))
        for v, h in ((46, 14.1), (38, 13), (30, 12.6), (24, 13.8), (16, 14.7),
                     (-16, 13.8), (-24, 13.7), (-30, 14.5), (-38, 14.1), (-46, 13.6)):
            m.tree(140, v, .1, h, "palm")
        for u, v, h in ((-102, -138, 14.3), (-102, -130, 13), (-96, -138, 12.7), (-86, -138, 14),
                        (-78, -138, 14.6), (72, -140, 14.5), (78, -140, 15.2), (86, -140, 15.8),
                        (94, -140, 15.1), (102, -140, 15.4)):
            m.tree(u, v, .1, h, "palm")


def build(m):
    setting(m)
    supports(m)
    canopy(m)
    arches(m)
    masts(m)
    bow(m)
    bowl(m)
    clubs(m)
    ramps(m)
    screens(m)
    gridiron(m, .7)
