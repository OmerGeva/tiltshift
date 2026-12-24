"""Arizona Stadium (Casino Del Sol Stadium since 2025), Tucson.

Vertices below are written in the arizona pack frame, metres east and north of
the pack origin, as read from the USGS survey. S() moves them to the field centre.
Z is metres above the playing surface, 741.4 m in the survey. The streets west
and south lie about 1.5 m lower and the ground to the east 1.8 m higher.
"""
from math import asin, atan2, cos, hypot, pi, sin

from art import along, curtain, display, glass, lit, metal, rectangle, seats, turf, window

CX, CY = 110.0, -351.1
PLACE = {'name': 'Casino Del Sol Stadium (Arizona Stadium)',
         'at': [-110.95 + CX/94254.43404407731, 32.232 + CY/110890.87749621614],
         'angle': 0, 'group': 'attraction', 'order': 9,
         'view': [2, -2, 14, 17.55, 50, 31], 'detail': 120,
         'replace': [], 'anchor': [0, 0, 56]}

CONCRETE, SHADE, PALE = "c8bba6", "8f8779", "ddd3c1"
BENCH, BENCH2 = "cbcfce", "bbc2c6"
RED, NAVY, BROWN = "a53a3c", "31415f", "74443c"
STEEL, ROOF = metal("98a1a5"), "e3e2dc"
DECO = "cdbfa5"
DARK = "3d4144"


def S(p):
    return (p[0]-CX, p[1]-CY, *p[2:])


def face(m, a, b, c, d, tint, toward):
    """A quad with its visible side toward a direction. The first edge stays put."""
    u = [q-p for p, q in zip(a, c)]
    v = [q-p for p, q in zip(b, d)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, toward)) < 0:
        a, b, c, d = b, a, d, c
    m.quad(a, b, c, d, tint)


def ring(points):
    return [S(p) for p in points]


def mirror(p):
    """The horseshoe is symmetric about x = 109.6."""
    return (219.2-p[0], *p[1:])


def at(profile, t):
    """A point along a multi-part section, 0 at the front and 1 at the back."""
    t = min(max(t, 0), 1)*(len(profile)-1)
    i = min(int(t), len(profile)-2)
    return along3(profile[i], profile[i+1], t-i)


def along3(a, b, t):
    return tuple(p+(q-p)*t for p, q in zip(a, b))


def deck(m, stations, rows, tint, soffit=0):
    """Seating between neighbouring sections. Real risers near, inclines far."""
    count = rows if m.detail else len(stations[0])-1
    for a, b in zip(stations, stations[1:]):
        for i in range(count):
            p, q = at(a, i/count), at(b, i/count)
            r, s = at(a, (i+1)/count), at(b, (i+1)/count)
            if m.detail:
                back = (p[0]-r[0], p[1]-r[1], 0)
                p2, q2 = (*p[:2], r[2]), (*q[:2], s[2])
                face(m, p, q, q2, p2, tint, back)
                p, q = p2, q2
            face(m, p, q, s, r, tint, (0, 0, 1))
        if soffit:
            for i in range(len(a)-1):
                low = [(*v[:2], v[2]-soffit) for v in (a[i], b[i], b[i+1], a[i+1])]
                face(m, *low, SHADE, (0, 0, -1))


def aisle(m, profile, rows, width=1.1, tint=PALE, start=0, stop=1):
    if not m.detail:
        return
    f, b = profile[0], profile[-1]
    d = hypot(b[0]-f[0], b[1]-f[1])
    nx, ny = -(b[1]-f[1])/d*width/2, (b[0]-f[0])/d*width/2
    parts = len(profile)-1
    for i in range(parts):
        p, q = (at(profile, start+(stop-start)*(i+j)/parts) for j in (0, 1))
        lift = abs(b[2]-f[2])/rows+.12
        face(m, (p[0]-nx, p[1]-ny, p[2]+lift), (p[0]+nx, p[1]+ny, p[2]+lift),
             (q[0]+nx, q[1]+ny, q[2]+lift), (q[0]-nx, q[1]-ny, q[2]+lift), tint, (0, 0, 1))


def portal(m, profile, t, size=2.9):
    """A stair mouth cut in the seats, with painted side walls."""
    x, y, z = at(profile, t)
    f, b = profile[0], profile[-1]
    a = atan2(b[1]-f[1], b[0]-f[0])
    if not m.detail:
        m.cap(rectangle(x, y, size, 2.5, a), z+1.25, "5b3638")
        return
    m.box(x, y, z-.6, size, 2.5, 1.7, RED, a, top=DARK, bottom=False)


def beam(m, points, depth, width):
    """A deep concrete rib under a raked deck."""
    f, b = points[0], points[-1]
    d = hypot(b[0]-f[0], b[1]-f[1])
    nx, ny = -(b[1]-f[1])/d, (b[0]-f[0])/d
    def v(p, side, drop):
        return (p[0]+nx*side*width/2, p[1]+ny*side*width/2, p[2]-drop)
    for p, q in zip(points, points[1:]):
        for s in (-1, 1):
            face(m, v(p, s, 0), v(q, s, 0), v(q, s, depth), v(p, s, depth), CONCRETE, (nx*s, ny*s, 0))
        face(m, v(p, -1, depth), v(q, -1, depth), v(q, 1, depth), v(p, 1, depth), CONCRETE, (0, 0, -1))
    ex, ey = (b[0]-f[0])/d, (b[1]-f[1])/d
    face(m, v(b, -1, 0), v(b, 1, 0), v(b, 1, depth), v(b, -1, depth), CONCRETE, (ex, ey, 0))


def slab(m, plan, z, h, side, top=None):
    m.prism(ring(plan), z-h, z, side, top or side, bottom=True)


def field(m):
    white = "f7f6ee"
    edge = [(76, -416.3), (143.4, -416.3), (146.4, -412.5), (146.4, -293), (143, -289.2),
            (76.4, -289.2), (73, -293), (73, -412.5)]
    m.prism(ring(edge), -.4, .4, SHADE, turf("47743a"))
    for j in range(10):
        m.cap(rectangle(0, (j-4.5)*9.144, 48.77, 9.144), .5, turf("568a45" if j % 2 else "4f8140"))
    for s in (-1, 1):
        m.cap(rectangle(0, s*50.292, 48.77, 9.144), .5, turf(RED))
        m.cap(rectangle(0, s*50.292, 45.9, 6.5), .58, turf(NAVY))
        m.cap(rectangle(s*24.75, 0, .7, 111), .6, white)
        m.cap(rectangle(0, s*55.2, 49.8, .7), .62, white)
        # The survey returns put the two crossbars 109.6 m apart.
        gold = "efc64c"
        m.column(0, s*56.6, .1, .2, 2.9, gold, 6)
        m.wire((0, s*56.6, 2.9), (0, s*54.86, 3.15), .15, gold)
        m.wire((-2.82, s*54.86, 3.15), (2.82, s*54.86, 3.15), .13, gold)
        for t in (-1, 1):
            m.wire((t*2.82, s*54.86, 3.15), (t*2.82, s*54.86, 10.2), .12, gold)
    for j in range(-10, 11):
        m.cap(rectangle(0, j*4.572, 48.77, .22 if j % 10 else .4), .6, white)
    if m.detail:
        for j in range(-49, 50):
            if j % 5:
                for x in (-6.1, 6.1):
                    m.cap(rectangle(x, j*.9144, .7, .15), .6, white)


def bowl(m):
    """The continuous lower horseshoe, plus the 2013 seats at the north end."""
    sw = [[(72.5, -300, 1.3), (60, -300, 5.2), (49.2, -300, 9.8)],
          [(72.5, -404, 1.3), (60, -404, 5.2), (49.2, -404, 9.8)],
          [(73, -409, 1.3), (60, -415.4, 6.1), (49.2, -415.6, 10.4)],
          [(75, -413, 1.2), (61, -424, 7.2), (49.2, -427, 12.3)],
          [(78, -415.4, 1.1), (65, -430.5, 8), (50.4, -437, 13.7)],
          [(82, -416.4, 1), (71, -432, 7.6), (60, -437.6, 12.6)],
          [(86, -416.5, .9), (78, -433, 7), (72.3, -443.3, 12.2)],
          [(90, -416.5, .9), (87, -433, 6.9), (84.2, -449.8, 13.8)]]
    north = [[(72.5, -300, 1.3), (60, -300, 5.2), (49.2, -300, 9.8)],
             [(73.6, -293.5, 1.6), (62, -290, 6.3), (49.6, -287.4, 10.9)],
             [(79, -289.6, 2.4), (67.5, -284, 6.6), (55, -281, 10.8)],
             [(85, -289, 2.6), (75, -282.2, 5.6), (61, -274.6, 9)],
             [(134.2, -289, 2.6), (144.2, -282.2, 5.6), (158.2, -274.6, 9)]]
    west = sw+[[mirror(p) for p in row] for row in sw[::-1]][:-2]
    west = [[S(p) for p in row] for row in west]
    deck(m, west[:], 20, seats(BENCH))
    e = [[S(p) for p in row] for row in
         [[(146.2, -404, 1.4), (158, -404, 4.3), (167.6, -404, 8.6)],
          [(146.2, -300, 1.4), (158, -300, 4.3), (167.6, -300, 8.6)]]]
    deck(m, [west[-1], e[0], e[1]], 20, seats(BENCH))
    top = [[S(p) for p in row] for row in north]
    deck(m, top, 20, seats(BENCH2))
    ne = [e[1], *[[S(mirror(p)) for p in row] for row in north[1:4]]]
    deck(m, ne, 20, seats(BENCH2))
    # A coloured wall around the field ties the four sides together.
    front = [r[0] for r in west]+[e[0][0], e[1][0]]+[r[0] for r in ne[1:]][:2]+[r[0] for r in top[::-1]][:-1]
    # Stand the wall just clear of the first riser.
    front = [(x*(1-.2/hypot(x, y)), y*(1-.2/hypot(x, y)), z) for x, y, z in front]
    for a, b in zip(front, front[1:]+front[:1]):
        mid = (-(a[0]+b[0]), -(a[1]+b[1]), 0)
        face(m, (*a[:2], -.2), (*b[:2], -.2), (*b[:2], b[2]+.7), (*a[:2], a[2]+.7), NAVY, mid)
        face(m, (*a[:2], a[2]+.7), (*b[:2], b[2]+.7), (*b[:2], b[2]+1), (*a[:2], a[2]+1), RED, mid)
    for i, row in enumerate(west[1:-1]):
        # The straight sides have their own even spacing.
        if i not in (0, 6, 7, 13):
            aisle(m, row, 20)
    for x in (92, 100, 109.6, 119.2, 127.2):
        aisle(m, [S((x, -416.5, .9)), S((x, -433, 6.9)), S((x, -449.8, 13.8))], 20)
        aisle(m, [S((x, -289, 2.6)), S((x, -282.2, 5.6)), S((x, -274.6, 9))], 20)
    for row in top[1:4]+ne[1:3]:
        aisle(m, row, 20)
    for x in (82, 98, 121, 137):
        portal(m, [S((x, -416.5, .9)), S((x, -449.8, 13.8))], .3)
    for j in range(8):
        y = -302-j*14.3
        portal(m, [S((72.5, y, 1.3)), S((49.2, y, 9.8))], .5)
        aisle(m, [S((72.5, y-4, 1.3)), S((60, y-4, 5.2)), S((49.2, y-4, 9.8))], 20)
        aisle(m, [S((146.2, y-4, 1.4)), S((158, y-4, 4.3)), S((167.6, y-4, 8.6))], 20)
        if j % 2 == 0:
            portal(m, [S((146.2, y-3, 1.4)), S((167.6, y-3, 8.6))], .32, 4.2)


def west_stand(m):
    """Upper half of the west side, on open concrete frames."""
    prof = [(49.2, 9.8), (43.8, 12.2), (36.2, 16.4), (28.2, 21.2), (21.4, 25.7)]
    y0, y1 = -415.5, -287.5
    def section(y, drop=0):
        return [S((x, y, z-drop)) for x, z in prof]
    deck(m, [section(y0), section(y1)], 24, seats(BENCH), soffit=1)
    for y, d in ((y0, -1), (y1, 1)):
        a = section(y)
        for p, q in zip(a, a[1:]):
            face(m, (*p[:2], p[2]+.9), (*q[:2], q[2]+.9), (*q[:2], q[2]-1), (*p[:2], p[2]-1), CONCRETE, (0, d, 0))
            face(m, (*p[:2], p[2]+.9), (*q[:2], q[2]+.9), (q[0], q[1]-d*.4, q[2]+.9), (p[0], p[1]-d*.4, p[2]+.9),
                 PALE, (0, 0, 1))
    x, y = S((21.2, -351.5))
    m.box(x, y, 21.2, .7, 128, 5.6, CONCRETE, top=PALE)
    x, y = S((43, -351.5))
    m.box(x, y, -2.6, 8, 126, 12.6, SHADE, top=False, bottom=False)
    slab(m, [(22.5, -414.6), (40, -414.6), (40, -288.4), (22.5, -288.4)], 10.9, .9, CONCRETE, PALE)
    x, y = S((22.45, -351.5))
    m.box(x, y, 10.9, .12, 126, 1.05, RED, bottom=False)
    n = 15
    for i in range(n):
        yy = y0+.8+i*(y1-y0-1.6)/(n-1)
        if m.detail or i % 2 == 0:
            beam(m, section(yy, 1)[::1 if m.detail else 2], 1.7, .9)
            for cx, top in ((24.2, 21.2), (34.6, 14.6)):
                a, b = S((cx, yy))
                m.box(a, b, -2.6, 1.7, .9, top+2.6, CONCRETE, top=False, bottom=False)
    w = m.wall(S((39, y1)), S((39, y0)))
    if m.detail:
        for i in range(14):
            w.panel(5+i*9.05, -1.2, 5, 4, glass(DARK), .08)
            w.panel(5+i*9.05, 5.4, 6, 2.6, window("51493d") if i % 5 == 1 else glass(DARK), .08)
    for j in range(9):
        yy = -296-j*13.6
        portal(m, section(yy), .42)
        aisle(m, section(yy-3.4), 24)


def press_box(m):
    """The 1988 sky boxes, raised clear of the stand on four sculpted towers."""
    y0, y1 = -388.7, -313.7
    def plan(dx, shrink=0):
        n = 8 if m.detail else 4
        out = []
        for i in range(n+1):
            t = i/n
            y = y0+shrink+(y1-y0-2*shrink)*t
            out.append(S((26+1.3*(2*t-1)**2+dx, y)))
        return out+[S((14.2, y1-shrink)), S((14.2, y0+shrink))]
    levels = [26.6, 30.7, 34.1, 37.5, 41.1]
    tone = "56665f"
    for i, (a, b) in enumerate(zip(levels, levels[1:])):
        lo, hi = -1.5+i*.38, -1.5+(i+1)*.38
        m.prism(plan(lo, .25), a, a+1.05, metal(tone), cap=PALE if i == 0 else False, bottom=i == 0)
        m.prism(plan(lo-.3, .4), a+1.05, b, curtain("5f9189"), cap=False, roof=plan(hi-.15, .3))
    m.prism(plan(.1), 40.55, 41.2, metal("c7c8c1"), ROOF, bottom=True)
    if m.detail:
        front = plan(-1.4, .3)[:9]
        for i, a in enumerate(levels[:-1]):
            for p, q in zip(front, front[1:]):
                for j in (0,):
                    x, y = along(p, q, j)
                    m.wire((x+(i+.5)*.38-.32, y, a+1.05), (x+(i+1)*.38, y, levels[i+1]), .06, "a9b5b0")
    # Rounded west ends and sloping tops, read directly in the point section.
    for yc, x0 in ((-381.1, 13), (-361.2, 12.1), (-341.3, 12.1), (-321.4, 13)):
        cx = x0+3
        bend = 6 if m.detail else 4
        curve = [S((cx+3*cos(pi/2+pi*k/bend), yc+3*sin(pi/2+pi*k/bend))) for k in range(bend+1)]
        m.prism([S((21, yc-3)), S((21, yc+3))]+curve, -2.6, 41.2, PALE, cap=False)
        out = [S((25.4, yc-3)), S((25.4, yc+3))]+curve
        tops = [46.6-max(0, p[0]+CX-16)*.4 for p in out]
        for j, (p, q) in enumerate(zip(out, out[1:]+out[:1])):
            m.quad((*p, 41.2), (*q, 41.2), (*q, tops[(j+1) % len(out)]), (*p, tops[j]), PALE)
        for j in range(1, len(out)-1):
            m.tri(*[(*out[v], tops[v]) for v in (0, j, j+1)], "ece5d7")
    # Lift lobby, cantilevered between the two middle towers.
    lobby = rectangle(*S((8.8, -351.2)), 8.6, 25.6)
    m.prism(lobby, 26.7, 38, metal("a9b0ad"), ROOF, bottom=True)
    for i, w in enumerate(m.walls(lobby)):
        for z in (28, 31.4, 34.8):
            if i == 3 and m.detail:
                for j in range(8):
                    w.panel(1.8+j*3.14, z, 2.7, 2, window("74694f") if (j*3+int(z)) % 7 == 0 else glass("40575a"))
            elif i == 3:
                w.panel(w.length/2, z, 24.7, 2, glass("40575a"))
    m.edge(lobby, 38.5, .13, STEEL, 4) if m.detail else None
    for y, d in ((-331.4, 12), (-351.2, 14), (-371.2, 12)):
        a, b = S((21.8, y))
        m.box(a, b, 41.2, 5, d, 2.3, metal("b9bcb8"), top="cfd0ca", bottom=False)
        if m.detail:
            for k in (-1, 0, 1):
                m.column(a, b+k*d*.3, 43.5, 1.1, .5, DARK, 10)
    # Two field-light batteries span the gaps between the tower tops.
    for lo, hi in ((-378.8, -363.3), (-339.4, -323.6)):
        battery(m, S((15.2, lo)), S((15.2, hi)), 49.9, 53, 41.2, 1)


def battery(m, a, b, z, top, foot, side, count=16):
    """A horizontal truss of lamps. side is +1 when it faces east."""
    w = m.wall(a, b) if side > 0 else m.wall(b, a)
    n = w.length
    w.box(n/2, z, n, 1.3, .3, STEEL)
    w.box(n/2, top-.3, n, .5, .3, STEEL)
    for k in (.06, .35, .65, .94):
        w.box(n*k, foot, .4, .4, top-foot-.3, STEEL)
    h = (top-z-.9)/2
    for r in (0, 1):
        zz = z+.4+r*(h+.1)
        w.box(n/2, zz, n, .25, h, "6d7478", .1)
        if m.detail:
            for i in range(count):
                w.panel(n*(i+.5)/count, zz+.1, n/count*.7, h-.2, lit("fff4d8"), .32)
        else:
            w.panel(n/2, zz+h*.25, n*.95, h*.5, lit("fff4d8"), .32)
    m.light(*w.xy(n/2, 3), z+1, 24, "fff0d0")


def east_side(m):
    """The 1976 upper deck. Two flat arcs, fitted to its front and back edges."""
    n = 24
    def arc(t, back):
        c, r, half = (-41.6, 257, 73.6) if back else (-58, 239.7, 64)
        mid = -350.8 if back else -350
        a = asin(half/r)*(2*t-1)
        return c+r*cos(a), mid+r*sin(a)
    def section(t, drop=0):
        f, b = arc(t, False), arc(t, True)
        pts = []
        for k, z in ((0, 20.8), (.19, 24), (.38, 27.9), (.56, 31.7), (.75, 36.1), (1, 41.1)):
            pts.append(S((*along(f, b, k), z-drop)))
        return pts
    def spot(t, k):
        return S(along(arc(t, False), arc(t, True), k))
    if not m.detail:
        n = 12
    ts = [i/n for i in range(n+1)]
    deck(m, [section(t) for t in ts], 25, seats(BENCH), soffit=1.1)
    # Front fascia, back parapet and closed ends.
    for a, b in zip(ts, ts[1:]):
        p, q = spot(a, 0), spot(b, 0)
        face(m, (*p, 19.7), (*q, 19.7), (*q, 21), (*p, 21), NAVY, (-1, 0, 0))
        face(m, (*p, 21), (*q, 21), (*q, 21.75), (*p, 21.75), RED, (-1, 0, 0))
        face(m, (*q, 21), (*p, 21), (*p, 21.75), (*q, 21.75), RED, (1, 0, 0))
        p, q, r, s = spot(a, 1), spot(b, 1), spot(b, 1.015), spot(a, 1.015)
        face(m, (*p, 41), (*q, 41), (*q, 43.4), (*p, 43.4), PALE, (-1, 0, 0))
        face(m, (*s, 39.4), (*r, 39.4), (*r, 43.4), (*s, 43.4), CONCRETE, (1, 0, 0))
        face(m, (*p, 43.4), (*q, 43.4), (*r, 43.4), (*s, 43.4), PALE, (0, 0, 1))
    for t, d in ((0, -1), (1, 1)):
        pts = section(t)
        for p, q in zip(pts, pts[1:]):
            face(m, (*p[:2], p[2]+1), (*q[:2], q[2]+1), (*q[:2], q[2]-1.1), (*p[:2], p[2]-1.1), CONCRETE, (0, d, 0))
            face(m, (*q[:2], q[2]+1), (*p[:2], p[2]+1), (*p[:2], p[2]), (*q[:2], q[2]), CONCRETE, (0, -d, 0))
    # Seats and a cross-aisle below the overhang.
    mid = []
    for t in ts[::2 if m.detail else 1]:
        x, y = arc(t, False)
        mid.append([S((x-6, y, 11.2)), S((x+.6, y, 13.7))])
    deck(m, mid, 7, seats(BENCH2))
    walk = [S((167.6, -414)), *[p[0][:2] for p in mid], S((167.6, -286))]
    m.cap(walk, 9.4, PALE)
    face(m, (*walk[0], 7), (*walk[-1], 7), (*walk[-1], 9.4), (*walk[0], 9.4), CONCRETE, (-1, 0, 0))
    for a, b in zip(mid, mid[1:]):
        p, q = a[0], b[0]
        face(m, (*p[:2], 9.4), (*q[:2], 9.4), (*q[:2], 12), (*p[:2], 12), RED, (-1, 0, 0))
        p, q = a[1], b[1]
        face(m, p, q, (*q[:2], 19.8), (*p[:2], 19.8), DARK, (-1, 0, 0))
    # The enclosed concourse behind the frames, with walkways hung outside it.
    step = 2 if m.detail else 1
    for a, b in zip(ts[::step], ts[step::step]):
        p, q = spot(a, .42), spot(b, .42)
        face(m, (*p, -.5), (*q, -.5), (*q, 27.7), (*p, 27.7), SHADE, (1, 0, 0))
        for z, k in ((9.4, 1.0), (18.6, .82)):
            u, v = spot(a, k), spot(b, k)
            face(m, (*p, z), (*q, z), (*v, z), (*u, z), PALE, (0, 0, 1))
            face(m, (*p, z-1), (*q, z-1), (*v, z-1), (*u, z-1), SHADE, (0, 0, -1))
            face(m, (*u, z-1), (*v, z-1), (*v, z+.4), (*u, z+.4), CONCRETE, (1, 0, 0))
            face(m, (*u, z+.4), (*v, z+.4), (*v, z+1.2), (*u, z+1.2), RED if z > 12 else PALE, (1, 0, 0))
        if m.detail:
            w = m.wall(p, q)
            for j, z in enumerate((2.6, 11, 20)):
                k = int(a*24)
                w.panel(w.length/2, z, w.length*.58, 3.7, window("5c5140") if (k+j*5) % 8 == 0 else glass(DARK), .1)
    for t, d in ((0, -1), (1, 1)):
        a, b = S((168, arc(t, False)[1])), spot(t, 0)
        c = spot(t, .42)
        face(m, (*a, -.5), (*b, -.5), (*b, 19.7), (*a, 9.4), CONCRETE, (0, d, 0))
        face(m, (*b, -.5), (*c, -.5), (*c, 27.6), (*b, 19.7), CONCRETE, (0, d, 0))
    for i, t in enumerate(ts):
        if not m.detail and i % 2:
            continue
        beam(m, section(t, 1.1)[1:] if m.detail else section(t, 1.1)[1::2], 1.8, .8)
        a, b = spot(t, .7)
        ang = atan2(b-spot(t, 0)[1], a-spot(t, 0)[0])
        m.box(a, b, -.5, 1.5, .9, 34, CONCRETE, ang, top=False, bottom=False)
        a, b = spot(t, 1.02)
        m.box(a, b, 39, .7, .8, 4.6, CONCRETE, ang, top=PALE)
    for i in range(9):
        t = (i+.5)/9
        portal(m, section(t), .27, 3)
        for k in (-.028, .028):
            aisle(m, section(t+k), 25)
        x, y = arc(t, False)
        a, b = S((x-6.3, y))
        m.box(a, b, 9.4, 1.6, 2.6, 3.1, RED, top=DARK, bottom=False)
    # Lamps along the rim. The survey has 29 m runs on either side of centre.
    battery(m, S((209.7, -398)), S((211.4, -368.7)), 46.6, 48.9, 40.5, -1, 24)
    battery(m, S((211.2, -333)), S((207.7, -303.4)), 46.6, 48.9, 40.5, -1, 24)
    # Curved entrance ramps climb from both ends to the gatehouse.
    for path in ([(211.5, -279, 2.2), (213.4, -288, 4), (214.8, -300, 6.7), (216.2, -312, 7.9), (217.2, -322, 9.2)],
                 [(211.5, -422, 2.2), (213.4, -412, 5), (214.8, -400, 6.9), (216.2, -390, 8.1), (217.2, -381, 9.2)]):
        for p, q in zip(path, path[1:]):
            p, q = S(p), S(q)
            for dx, h, z in ((0, 0, 0), (2.1, 1, 0)):
                if h == 0:
                    face(m, (p[0]-2, *p[1:]), (q[0]-2, *q[1:]), (q[0]+2, *q[1:]), (p[0]+2, *p[1:]), PALE, (0, 0, 1))
                else:
                    face(m, (p[0]+dx, p[1], p[2]-1.2), (q[0]+dx, q[1], q[2]-1.2), (q[0]+dx, q[1], q[2]+h),
                         (p[0]+dx, p[1], p[2]+h), CONCRETE, (1, 0, 0))
                    face(m, (p[0]+dx, p[1], p[2]-.1), (q[0]+dx, q[1], q[2]-.1), (q[0]+dx, q[1], q[2]+h),
                         (p[0]+dx, p[1], p[2]+h), CONCRETE, (-1, 0, 0))
            if m.detail:
                m.box(p[0], p[1], -.5, 1, 1, p[2]-.6, CONCRETE, bottom=False, top=False)
    gatehouse(m)


def gatehouse(m):
    a = rectangle(*S((222, -351.5)), 11.6, 60)
    m.prism(a, -.5, 19.3, "cfcac0", ROOF)
    b = rectangle(*S((235.4, -368)), 15.2, 33)
    m.prism(b, -.5, 15.9, "e0ddd5", ROOF)
    for plan, top in ((a, 19.3), (b, 15.9)):
        for i, w in enumerate(m.walls(plan)):
            if i == 3:
                continue
            w.panel(w.length/2, top-.9, w.length, .9, PALE, .1)
            w.panel(w.length/2, top-4.6, w.length, .22, SHADE, .08)
            if m.detail:
                count = max(2, round(w.length/6))
                for j in range(count):
                    s = w.length*(j+.5)/count
                    w.panel(s, .2+1.8, 3.3, 3, window("6a5b43") if j % 4 == 1 else glass("4a565c"), .09)
    x, y = S((219.8, -359.6))
    m.column(x, y, 19.3, 5, 12, "ddd6c8", 8, 3.7, phase=pi/8)
    x, y = S((227.4, -336))
    m.box(x, y, 16.6, .3, 24, .8, RED)


def south_front(m):
    """The 1950 concrete horseshoe front, its block towers and the raised board."""
    half = [(49.2, -415.6), (49.2, -438), (60, -438), (66.2, -441.4), (72.4, -443.4)]
    path = half+[(84.2, -450.2), (135, -450.2)]+[mirror(p) for p in half[::-1]]
    for i, (a, b) in enumerate(zip(path, path[1:])):
        if i in (4, 6):
            continue
        w = m.wall(S(a), S(b))
        w.box(w.length/2, -2.6, w.length+.3, .7, 16.7, DECO, -.35, PALE)
        w.panel(w.length/2, 13.3, w.length, .45, PALE, .08)
        bays = max(1, round(w.length/6.4))
        for j in range(bays+1):
            if m.detail or j in (0, bays):
                w.box(min(max(w.length*j/bays, .5), w.length-.5), -2.6, 1, .6, 17, DECO, .1, PALE)
        for j in range(bays):
            s = w.length*(j+.5)/bays
            if m.detail:
                for k, z in enumerate((3.1, 6.5, 9.9)):
                    w.panel(s, z-.25, 2.7, 2.1, PALE, .05)
                    w.panel(s, z, 2.3, 1.6, window("7b6c4c") if (i*5+j*3+k*4) % 9 == 0 else glass("475158"), .1)
            w.panel(s, -1.4, 3.6, 3.2, glass(DARK), .1)
    for flip in (False, True):
        f = mirror if flip else (lambda p: p)
        # Outer L-shaped towers.
        for x, y, w, d in ((49.7, -432.2, 3, 12.4), (54.6, -436.4, 12.2, 3.6)):
            m.box(*S(f((x, y))), -2.6, w, d, 20.7, DECO, top=PALE, bottom=False)
        # Principal towers with their stepped crowns.
        cx, cy = S(f((78.3, -448.1)))
        plan = rectangle(cx, cy, 11.9, 11.2)
        m.prism(plan, -2.6, 18.1, DECO, PALE)
        for i, w in enumerate(m.walls(plan)):
            if i == 2:
                continue
            c = w.length/2
            w.panel(c, 17.3, w.length, .35, PALE, .07)
            w.panel(c, -1.4, 2.6, 3.2, glass(DARK), .1)
            if m.detail:
                for width, z in ((3.8, 13), (2.7, 13.8), (1.5, 14.6)):
                    w.panel(c, z, width, .5, "b7a78c", .08)
                for k, z in enumerate((3.1, 6.3, 9.5)):
                    w.panel(c, z, 2, 1.7, window("7b6c4c") if (i+k*2+flip) % 5 == 0 else glass("475158"), .1)
        m.box(*S(f((80, -446))), 18.1, 8, 4.4, 4.8, "e6e4dd", bottom=False, top=ROOF)
    # Large display, held over the wall on paired steel legs.
    grey = metal("bfc3c3")
    x, y = S((110.5, -452.3))
    m.box(x, y, 19.4, 41.8, 4.4, 17.2, grey, top="d0d2d0")
    m.box(x, y, 15.6, 36, 3.6, 3.8, metal("aeb4b5"), top=False)
    m.box(x, y, 36.6, 38.3, 4.4, 2.7, grey, top="d0d2d0", bottom=False)
    screen = m.wall((x+20.9, y+2.2), (x-20.9, y+2.2))
    screen.panel(20.9, 19.6, 41.2, 16.8, "24282d", .06)
    screen.panel(20.9, 20.6, 29.6, 14.6, display("4d78a6"), .16)
    for s in (3.1, 38.7):
        for k in range(3):
            screen.panel(s, 20.6+k*4.95, 4.7, 4.5, display(("a8464a", "43618c", "b58a4a")[k]), .16)
    m.wall((x+18, y+1.8), (x-18, y+1.8)).panel(18, 16.6, 27, 1.9, "24282d", .1)
    back = m.wall((x-20.9, y-2.2), (x+20.9, y-2.2))
    if m.detail:
        for z in (23.6, 28, 32.3):
            back.panel(20.9, z, 41.4, .14, "969ea1", .05)
        for s in range(1, 7):
            back.panel(s*5.97, 19.5, .12, 17, "a5acae", .04)
    for i in range(6):
        sx = x-15.5+i*6.2
        for dy in (-1.4, 1.2):
            if m.detail or dy < 0:
                m.column(sx, y+dy, -2.6, .55, 18.4, STEEL, 8 if m.detail else 5, cap=False)
    for dx in (-14.1, 0, 14.1):
        m.column(x+dx, y, 39.3, .1, 4.2, "e9e6dd", 5)


def north_end(m):
    """The 2013 football building, its bridge terraces and the round stair towers."""
    main = [(60, -268.6), (163, -268.6), (163, -248.6), (60, -248.6)]
    m.prism(ring(main), -1.6, 22.2, metal("b7bec0"), ROOF)
    # Thin roof planes project over the club seats and practice-field terrace.
    slab(m, [(60, -274.7), (158.5, -274.7), (158.5, -268.5), (60, -268.5)], 21, .7, metal("cfd2ce"), ROOF)
    slab(m, [(67.7, -248.7), (162, -248.7), (162, -245.4), (67.7, -245.4)], 21.4, .7, metal("cfd2ce"), ROOF)
    slab(m, [(60, -274.7), (158.5, -274.7), (158.5, -268.5), (60, -268.5)], 9.2, 1, CONCRETE, PALE)
    inner = m.wall(S((60, -268.6)), S((158.5, -268.6)))
    inner.panel(49.2, 10.2, 97, 9, curtain("506a78"), .1)
    outer = m.wall(S((163, -248.6)), S((60, -248.6)))
    outer.panel(51.5, 17, 100, 3.4, glass("394e59"), .1)
    outer.panel(48, 11.2, 93, 4.6, curtain("4a83a0"), .16)
    outer.panel(48, 5.9, 93, 3.9, glass("4a83a0"), .16)
    outer.panel(48, -1.2, 93, 6, glass(DARK), .1)
    outer.panel(62, 11.2, 26, 4.6, glass("2e3436"), .24)
    if m.detail:
        for z in (5.1, 10.2, 16.2):
            outer.panel(51.5, z, 103, .7, "d3d6d3", .3)
        for i in range(17):
            outer.panel(2.2+i*6.1, -1.4, .5, 21.8, "d3d6d3", .34)
        for i in range(12):
            inner.box(3+i*8.4, 9.2, .4, .4, 11.1, STEEL, 5.6)
        for i in range(1, 16):
            inner.panel(i*6.2, 10.2, .14, 9, "d3d6d3", .2)
    wing = rectangle(*S((54.2, -255.1)), 12.4, 16.6)
    m.prism(wing, -1.6, 17.1, metal(BROWN), "a99f95")
    west = m.walls(wing)[3]
    north = m.walls(wing)[2]
    for w in (west, north):
        for j in range(3):
            w.panel(w.length/2+(j-1)*1.9, 8.6, 1.2, 4.4, glass("33383b"))
        if m.detail:
            w.panel(w.length/2, 7, w.length, .1, "603831", .05)
    east = [(163, -266.2), (185.3, -266.2), (185.3, -254.6), (163, -252.6)]
    m.prism(ring(east), -.6, 18.1, metal("aab2b5"), "c6c8c3")
    for i, w in enumerate(m.walls(ring(east))):
        if i in (1, 2):
            count = round(w.length/4)
            for z in (3.4, 8, 12.6):
                if m.detail:
                    for j in range(count):
                        w.panel(w.length*(j+.5)/count, z, 2.8, 2.2, window("6d6047") if (i+j*3+int(z)) % 8 == 0 else glass("41525b"))
                else:
                    w.panel(w.length/2, z, w.length*.86, 2.2, glass("41525b"))
    x, y = S((179.5, -260.4))
    m.box(x, y, 18.1, 9, 8, .15, "8d9391", bottom=False)
    if m.detail:
        for dx in (-2.6, 0, 2.6):
            m.box(x+dx, y, 18.2, 1.8, 5, .9, STEEL, bottom=False)
    m.box(*S((159.2, -261.3)), 22.2, 8.3, 9.9, 3.4, "eceae4", bottom=False, top=ROOF)
    left = [(30.4, -286.4), (50, -286.4), (54.7, -281), (60, -275.2), (60, -263.4), (48, -263.4), (31.6, -273.6)]
    right = [(158.6, -275), (164, -280.4), (169.4, -285.4), (175, -281.6), (187, -278.6), (187, -266.2), (158.6, -266.2)]
    for plan, open_ in ((left, (0, 5, 6)), (right, (3, 4))):
        pts = ring(plan)
        m.prism(pts, 9.7, 10.9, CONCRETE, PALE, bottom=True)
        walls = m.walls(pts)
        for i in open_:
            walls[i].panel(walls[i].length/2, 10.3, walls[i].length, 1.7, BROWN, .08)
            walls[i].model.quad(walls[i].pt(walls[i].length, 10.9), walls[i].pt(0, 10.9), walls[i].pt(0, 12),
                                walls[i].pt(walls[i].length, 12), BROWN)
    for x, y in ((33, -284.5), (45.5, -284.5), (47.5, -266), (57, -266), (57, -276), (165, -278), (176, -279.4), (185, -268)):
        m.column(*S((x, y)), -1.6, .6, 11.4, CONCRETE, 8, cap=False)
    # A short return of the canopy follows the angled northwest seats.
    slab(m, [(50.6, -281.4), (52.8, -283.4), (62, -274.7), (60, -272.4)], 20.2, .6, metal("cfd2ce"), ROOF)
    m.column(*S((53, -281.2)), 10.9, .22, 8.8, STEEL, 6, cap=False)
    for x, y, bx, by, bw, bd, bh in ((24.2, -279.6, 20.4, -285, 4, 12, 24.6), (191.8, -274.4, 188.6, -278, 3, 11, 23.8)):
        a, b = S((x, y))
        m.column(a, b, -1.6, 6.15, 31.6, metal(BROWN), 20 if m.detail else 12, cap="50413b")
        m.box(a, b-1.6, 30, 4.4, 3.4, .25, PALE, bottom=False)
        m.box(*S((bx, by)), -1.6, bw, bd, bh+1.6, CONCRETE, top=PALE, bottom=False)
        if m.detail:
            for k in range(1, 6):
                m.lathe(a, b, [(6.24, k*5.2-.3), (6.24, k*5.2)], "8d5a4e", 20)


def masts(m):
    """Corner floodlights. Head centres and tops come from separate lidar returns."""
    for x, y, top in ((48.3, -284, 44.3), (172.6, -285.3, 44.3), (48.1, -420.9, 43.6), (173.1, -420.8, 43.7)):
        a, b = S((x, y))
        bearing = atan2(-b, -a)
        m.column(a, b, -1.6, .55, top-.1, STEEL, 8, .3)
        dx, dy = -sin(bearing)*3.5, cos(bearing)*3.5
        w = m.wall((a-dx, b-dy), (a+dx, b+dy))
        for r in range(3):
            z = top-4+r*1.5
            w.box(3.5, z, 7, .4, .95, "6d7478", .45)
            if m.detail:
                for j in range(7):
                    w.panel(.5+j, z+.1, .72, .76, lit("fff4d8"), .7)
            else:
                w.panel(3.5, z+.25, 6.6, .45, lit("fff4d8"), .7)
        m.light(*w.xy(3.5, 3), top-3, 22, "fff0d0")


def build(m):
    field(m)
    bowl(m)
    west_stand(m)
    press_box(m)
    east_side(m)
    south_front(m)
    north_end(m)
    masts(m)
    # Broad pools on the grass keep the playing surface readable after dark.
    for x in (-13, 13):
        for y in (-38, 0, 38):
            m.light(x, y, 5, 34, "fff3da")
