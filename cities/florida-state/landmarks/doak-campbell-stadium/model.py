"""Doak S. Campbell Stadium · Tallahassee, Florida.

Local +Y follows the field to the north end zone. Heights are metres above
the playing surface. Plan corners and roof levels come from USGS lidar.
"""
from math import atan2, hypot
from art import (
    along, brick, circle, curtain, display, edges, glass, lit, lit_stone, metal,
    rectangle, seats, shingle, turf, window,
)

PLACE = {'name': 'Doak Campbell Stadium',
 'at': [-84.30440996, 30.43814108],
 'angle': 44.73,
 'group': 'attraction',
 'order': 9,
 'view': [-14, 0, 14, 16.75, 50, 28],
 'detail': 150,
 'replace': [],
 'anchor': [-108, 0, 46]}

BRICK = brick("9d614d")
DARK = brick("87503f")
CREAM = lit_stone("e2d6be")
ROOF = "c9c7c0"
TILE = shingle("a4533f")
CONCRETE = "b9b4aa"
ALU = seats("b9bec2")
MESH = seats("565a62")
GARNET = "74283a"
STEEL = metal("d8dcdd")
PANE = glass("3b4a56")
ROOM = window("ffd392")
VOID = "38332f"


def mir(ring):
    """The same footprint on the west side, still counterclockwise."""
    return [(-x, y) for x, y in ring][::-1]


def up(m, pts, tint):
    """A roughly level quad or triangle, wound to face the sky."""
    a, b, c = pts[:3]
    if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
        pts = pts[::-1]
    for i in range(1, len(pts)-1):
        m.tri(pts[0], pts[i], pts[i+1], tint)


def upright(m, a, b, z0, z1, tint, z2=None):
    """A vertical sheet, facing right of A to B. Its top can slope."""
    m.quad((*a, z0), (*b, z0), (*b, z1 if z2 is None else z2), (*a, z1), tint)


# Bowl --------------------------------------------------------------------

def rise(t):
    return .8*t+.2*t*t


def sector(m, near, far, z0, z1, z2, tint, aisles=0, portals=(), cuts=3, start=0):
    """One bank of seats. Far corners may differ in height."""
    (a, b), (c, d) = near, far
    def pt(s, t, lift=0):
        p, q = along(a, c, t), along(b, d, t)
        return (*along(p, q, s), z0+rise(t)*(z1+(z2-z1)*s-z0)+lift)
    cuts = cuts if m.detail else 1 if z1 < 17 else 2
    for i in range(cuts):
        s, t = (start+(1-start)*j/cuts for j in (i, i+1))
        up(m, [pt(0, s), pt(1, s), pt(1, t), pt(0, t)], tint)
    if not m.detail:
        return
    def strip(s, t0, t1, w, tint, lift):
        for i in range(2):
            u, v = t0+(t1-t0)*i/2, t0+(t1-t0)*(i+1)/2
            e = []
            for t in (u, v):
                wide = hypot(*(q-p for p, q in zip(pt(0, t), pt(1, t))))
                e.append(w/2/wide)
            up(m, [pt(s-e[0], u, lift), pt(s+e[0], u, lift),
                   pt(s+e[1], v, lift), pt(s-e[1], v, lift)], tint)
    for j in range(aisles):
        strip(j/aisles+.004, start, 1, .8, "a9aaa8", .14)
    for s, t in portals:
        strip(s, t, t+.055, 2.1, VOID, .3)
        strip(s, t+.055, t+.066, 2.5, "e4e1d8", .75)


SIDE = [((25.5, -67), (79.5, -89.5), 23.3), ((29, -60), (87, -61), 22.2),
        ((36.5, -40), (90.6, -40), 21.3), ((40.5, -20), (93.8, -20), 21.3),
        ((42.2, 0), (95, 0), 21.3), ((40.8, 20), (93.8, 20), 21.3),
        ((36.8, 40), (90.6, 40), 21.3), ((29.3, 60), (87, 61), 22.2),
        ((25.5, 69), (77, 92), 23.3)]


def bowl(m):
    ring = [(25.2, -68), *[s[0] for s in SIDE[1:-1]], (25.2, 69.5)]
    floor = [(-7, -79.5), (7, -79.5), (7, -68), *ring]
    floor += [(-x, y) for x, y in ring[::-1]] + [(-7, -68)]
    m.cap(floor, .72, turf("66874a"))
    for sx in (-1, 1):
        for i, ((a, c, h), (b, d, k)) in enumerate(zip(SIDE, SIDE[1:])):
            p = [(sx*x, y) for x, y in (a, b, c, d)]
            # Mesh chairbacks at midfield, aluminium benches toward the corners.
            mesh = 1 <= i <= 5 if sx < 0 else 2 <= i <= 6
            club = sx < 0 and i in (3, 4)
            sector(m, p[:2], p[2:], 1.35, h, k, MESH if mesh else ALU,
                   3 if i in (0, 7) else 2,
                   [(.25, .27), (.75, .27), (.5, .62)], start=.2 if club else 0)
            # A narrow walkway closes the joint below the suites.
            up(m, [(*p[2], h), (*p[3], k), (p[3][0]+sx*2.4, p[3][1], k), (p[2][0]+sx*2.4, p[2][1], h)], CONCRETE)
            w = (p[0], p[1]) if sx < 0 else (p[1], p[0])
            upright(m, *w, -.6, 1.35, DARK)
            if m.detail:
                upright(m, *w, 1.35, 1.6, CREAM)
            if club:
                # Level field club terrace, set into the rebuilt west stand.
                q = [along(p[0], p[2], .2), along(p[1], p[3], .2)]
                e = [along(p[0], p[2], .11), along(p[1], p[3], .11)]
                hi = [1.35+rise(.2)*(z-1.35) for z in (h, k)]
                up(m, [(*p[0], 1.36), (*p[1], 1.36), (*e[1], 1.36), (*e[0], 1.36)], "d9d5ca")
                up(m, [(*e[0], 4.35), (*e[1], 4.35), (*q[1], 4.35), (*q[0], 4.35)], "e3e0d7")
                upright(m, *e, 1.36, 3.7, glass("4c6470"))
                upright(m, *e, 3.7, 4.35, CREAM)
                upright(m, *q, 4.34, max(hi)+.25, metal("8b8f90"))
        # The stands end in brick cheek walls beside the two end zones.
        for near, far, h, flip in ((SIDE[0][0], SIDE[0][1], 23.3, 1), (SIDE[-1][0], SIDE[-1][1], 23.3, -1)):
            a, b = [(sx*x, y) for x, y in (near, far)]
            if sx*flip < 0:
                upright(m, b, a, 0, h, BRICK, 1.4)
            else:
                upright(m, a, b, 0, 1.4, BRICK, h)
    # North bank. Lower and shallower than the sides.
    north = [((25.4, 69.1), (54.5, 82.1), 12), ((23.4, 70), (50, 85), 11.5), ((19, 70), (38.3, 94.2), 11.7), ((11, 70), (23, 98.3), 12)]
    north += [((-a[0], a[1]), (-b[0], b[1]), h) for a, b, h in north[::-1]]
    for i, ((a, c, h), (b, d, k)) in enumerate(zip(north, north[1:])):
        sector(m, (a, b), (c, d), 1.9, h, k, ALU, 4 if i == 3 else 0 if i in (0, 6) else 2, [(.5, .06)] if i == 3 else [])
        upright(m, b, a, -.6, 1.9, DARK)
    # South bank below the club level, split by the field entrance.
    south = [((25.5, -67), (58, -80.6), 14.6), ((21, -68.3), (50, -94), 14.6),
             ((14, -68.3), (39, -101.9), 14.8), ((7, -68.3), (24, -106.2), 16)]
    for sx in (-1, 1):
        for i, ((a, c, h), (b, d, k)) in enumerate(zip(south, south[1:])):
            p = [(sx*x, y) for x, y in (a, b, c, d)]
            sector(m, p[:2], p[2:], 1.4, h, k, ALU, 2)
            upright(m, *((p[0], p[1]) if sx > 0 else (p[1], p[0])), -.6, 1.4, DARK)
        a, b = (sx*7, -68.3), (sx*12.02, -79.5)
        top = 1.4+rise(.295)*14.6
        up(m, [(*b, top), (sx*24, -106.2, 16), (0, -106.2, 16), (0, -79.5, top)], ALU)
        up(m, [(*a, 1.4), (*b, top), (sx*7, -79.5, top)], CONCRETE)
        c = (sx*7, -79.5)
        upright(m, *((c, a) if sx > 0 else (a, c)), 0, top if sx > 0 else 1.4,
                BRICK, 1.4 if sx > 0 else top)
        # Dark ramps through both northern corners.
        g = [(sx*x, y) for x, y in ((24.5, 69.7), (26.3, 68.1), (38.8, 75.5), (37.2, 78.2))]
        up(m, [(*p, z) for p, z in zip(g, (2.05, 2.05, 6.7, 6.7))], VOID)
        up(m, [(*p, z) for p, z in zip([(sx*37, 79), (sx*39.2, 75), (sx*40, 75.6), (sx*37.8, 79.7)],
                                      (6.9, 6.9, 7, 7))], CREAM)
    m.quad((-7, -79.5, 0), (7, -79.5, 0), (7, -79.5, 4), (-7, -79.5, 4), VOID)
    m.quad((7, -79.44, 5.1), (-7, -79.44, 5.1), (-7, -79.44, 3.2), (7, -79.44, 3.2), CREAM)


def field(m):
    """College gridiron with plain, unlettered end zones."""
    x, y, z, white = .3, .6, .82, "f4f1e2"
    for j in range(10):
        m.cap(rectangle(x, y+(j-4.5)*9.144, 48.77, 9.144), z, turf("6f9450" if j % 2 else "638746"))
    for s in (-1, 1):
        m.cap(rectangle(x, y+s*50.292, 48.77, 9.144), z, turf("8a3041"))
        m.cap(rectangle(x+s*24.9, y, .9, 111.6), z+.05, white)
        m.cap(rectangle(x, y+s*55.3, 50.6, .9), z+.06, white)
        gy = y+s*56.4
        m.column(x, gy, z, .2, 3.1, "e8c743", 6)
        m.wire((x, gy, z+3), (x, y+s*54.9, z+3.1), .13, "f3d24c")
        m.wire((x-2.82, y+s*54.9, z+3.1), (x+2.82, y+s*54.9, z+3.1), .13, "f3d24c")
        for q in (-1, 1):
            m.wire((x+q*2.82, y+s*54.9, z+3.1), (x+q*2.82, y+s*54.9, z+12.1), .13, "f3d24c")
    for j in range(-10, 11):
        if m.detail or j % 2 == 0:
            m.cap(rectangle(x, y+j*4.572, 48.77, .36 if j % 10 == 0 else .22), z+.04, white)
    if m.detail:
        for j in range(-24, 25):
            for u in (-6.1, 6.1):
                m.cap(rectangle(x+u, y+j*1.8288, .7, .16), z+.05, white)


# Brickwork ---------------------------------------------------------------

def rooms(m, w, z, floors, storey, bays, width, height, seed=0, margin=1.2, pane=PANE, trim=True):
    """Punched windows. The same few rooms are occupied at both scales."""
    step = (w.length-2*margin)/bays
    for k in range(bays):
        s = margin+step*(k+.5)
        dark = []
        for j in range(floors):
            on = (k*37+j*23+seed*13+(k*j)*7) % 11 == 0
            if on:
                w.panel(s, z+j*storey, width, height, ROOM, .1)
            else:
                dark.append(j)
            if m.detail and trim:
                w.panel(s, z+j*storey-.24, width+.35, .24, CREAM, .12)
        if not m.detail:
            # One muted strip averages brick and dark glass from far away.
            w.panel(s, z, width*.8, (floors-1)*storey+height, "6b4d44", .06)
            continue
        for j in dark:
            w.panel(s, z+j*storey, width, height, pane, .08)


def openings(m, w, z, h, bay, width, tint=VOID, trim=True):
    """Tall, arched concourse openings, plain at a distance."""
    n = max(1, round(w.length/bay))
    for k in range(n):
        s = w.length*(k+.5)/n
        if m.detail:
            if trim:
                w.arch(s, z-.1, width+.9, h+.55, CREAM, .07, 6)
            w.arch(s, z, width, h, tint, .13, 6)
        else:
            w.panel(s, z, width, h-width*.2, tint, .1)


def hall(m, ring, z, top, tint, cap=ROOF, base=-3):
    m.prism(ring, base if z is None else z, top, tint, cap)


def gable(m, x0, x1, y, half, base, eave, ridge, sx, back=None):
    """A brick gable facing outward along X, with a tiled roof behind it."""
    pts = lambda x: [(x, y-half, eave), (x, y+half, eave), (x, y, ridge)]
    f, b = pts(sx*x1), pts(sx*(back or x0))
    if sx > 0:
        m.tri(f[0], f[1], f[2], BRICK)
    else:
        m.tri(f[1], f[0], f[2], BRICK)
    up(m, [f[0], b[0], b[2], f[2]], TILE)
    up(m, [f[1], b[1], b[2], f[2]], TILE)
    ring = [(x0, y-half), (x1, y-half), (x1, y+half), (x0, y+half)]
    m.prism(ring if sx > 0 else mir(ring), base, eave, BRICK, cap=False)
    if m.detail:
        x = sx*(x1+.12)
        for v in (-1, 1):
            m.beam((x, y+v*half, eave), (x, y, ridge+.15), .3, CREAM, 4)


OUT = [(87, -95), (94.2, -76), (101.6, -58.5), (104, -52.5)]


def side(m, sx):
    """One sideline range, with offices, towers and the suites above."""
    west = sx < 0
    roof = 39.6 if west else 35.3
    flip = (lambda r: mir(r)) if west else (lambda r: r)
    def wall(a, b):
        return m.wall((-b[0], b[1]), (-a[0], a[1])) if west else m.wall(a, b)
    # Curving concourses around the bowl.
    for sy in (-1, 1):
        o = [(x, sy*y*-1) for x, y in OUT]
        inner = [(79.5, 89.5), (83.5, 74), (87, 61), (90, 52.5)]
        i = [(x, sy*y) for x, y in inner]
        ring = o+i[::-1]
        if sy > 0:
            ring = ring[::-1]
        m.prism(flip(ring), -3, 26.2, BRICK, "ac8074")
        for a, b in zip(o, o[1:]):
            w = wall(a, b) if sy < 0 else wall(b, a)
            openings(m, w, .3, 8.6, 6.8, 4.3)
            openings(m, w, 11, 5.3, 6.8, 3.7, trim=False)
            rooms(m, w, 19, 2, 3.1, max(2, round(w.length/3.4)), 1.25, 1.35, 3+sy, .8)
            w.panel(w.length/2, 25.35, w.length, .85, CREAM, .16)
            if m.detail:
                w.panel(w.length/2, 17.4, w.length, .32, CREAM, .1)
        # Square corner turret and the stepped shoulder beside the suites.
        cx, cy, ct = (79.4, 94, 30.5) if sy > 0 else (78.6, -91.7, 32.6)
        hall(m, rectangle(sx*cx, cy, 6.2, 6.2, sx*sy*-.42), None, ct, BRICK, CREAM)
        hall(m, flip([(102, 44), (111, 44), (111, 52.3), (102, 52.3)] if sy > 0 else
                     [(102, -52.3), (111, -52.3), (111, -44), (102, -44)]), None, 27.4, BRICK, CREAM)
    # Long straight middle block with its tiled ledge.
    m.prism(flip([(100, -44.5), (110.8, -44.5), (110.8, 44.5), (100, 44.5)]), -3, 26.2, BRICK, cap=False)
    up(m, [(sx*111.1, -35, 26.2), (sx*111.1, 35, 26.2), (sx*107, 35, 28.5), (sx*107, -35, 28.5)], TILE)
    for sy in (-1, 1):
        g = 19 if west else 13.5
        a, b = ((110.8, g), (110.8, 34)) if sy > 0 else ((110.8, -34), (110.8, -g))
        w = wall(a, b)
        n = 4 if west else 5
        rooms(m, w, 1.5, 6, 3.95, n, 2.15, 2.05, 5+sy, .5)
        for k in range(n+1):
            if m.detail:
                w.panel(w.length*k/n if 0 < k < n else .2 if k == 0 else w.length-.2, 0, .34, 25.4, DARK, .05)
        w.panel(w.length/2, 25.45, w.length, .75, CREAM, .16)
        w.panel(w.length/2, 13, w.length, .4, CREAM, .1)
        # Arched pairs in the wall above the ledge.
        q = 107 if west else 108
        v = wall((q, g), (q, 34)) if sy > 0 else wall((q, -34), (q, -g))
        for k in range(n):
            for d in (-.95, .95):
                s, z, h = v.length*(k+.5)/n+d, 29.6, 5.6 if west else 4.3
                if m.detail:
                    v.arch(s, z, 1.05, h, ROOM if (k*3+sy+d > 7) else PANE, .1, 4)
                else:
                    v.panel(s, z, 1.05, h, ROOM if (k*3+sy+d > 7) else PANE, .1)
    # Entrance frontispiece. Three gables face the west court, a glazed
    # oriel between two gables faces the east lawn.
    if west:
        gable(m, 104, 112.4, 0, 6.4, -3, 37.7, 42.8, sx)
        for sy in (-1, 1):
            gable(m, 106, 111.5, sy*12.4, 5.9, -3, 31, 35.3, sx)
            w = wall((111.5, sy*12.4-5.9), (111.5, sy*12.4+5.9))
            openings(m, w, .2, 8.4, 12, 6.2)
            for q in (-2.6, 2.6):
                w.panel(5.9+q, 12.2, 2.9, 14.3, CREAM, .1)
                for z in (12.7, 17.3, 21.9):
                    w.panel(5.9+q, z, 2.1, 3.8, ROOM if z == 17.3 and q*sy > 0 else PANE, .17)
            w.panel(5.9, 10.2, 11.8, .5, CREAM, .13)
        w = wall((112.4, -6.4), (112.4, 6.4))
        openings(m, w, .2, 8.9, 14, 6.8)
        for q in (-3, 3):
            w.panel(6.4+q, 12.2, 3.2, 16.4, CREAM, .1)
            for z in (12.8, 18.2, 23.6):
                w.panel(6.4+q, z, 2.4, 4.3, ROOM if z > 23 and q > 0 else PANE, .17)
        for q in (-3.6, -1.8, 0, 1.8, 3.6):
            w.panel(6.4+q, 32.3, 1, 3.2, PANE, .1)
        w.panel(6.4, 10.3, 12.8, .5, CREAM, .13)
    else:
        hall(m, [(106, -5), (111, -5), (111, 5), (106, 5)], None, 26.7, CREAM, CREAM)
        w = wall((111, -5), (111, 5))
        openings(m, w, .2, 8.4, 12, 7, trim=False)
        w.box(5, 10.5, 8.2, 1.4, 15.2, curtain("5b7284"), .7, CREAM)
        if m.detail:
            for z in (14, 17.8, 21.6):
                w.panel(5, z, 8.3, .35, CREAM, 1.5)
        w2 = wall((108, -5), (108, 5))
        hall(m, [(105, -5), (108, -5), (108, 5), (105, 5)], 26, 35.6, BRICK, CREAM)
        for q in (-2.4, 2.4):
            w2.arch(5+q, 27.2, 3.4, 6.6, PANE, .12, 6 if m.detail else 3)
        gable(m, 100, 108.1, 0, 4, 34, 35.3, 38.1, sx)
        for sy in (-1, 1):
            gable(m, 106, 112.2, sy*8.9, 3.9, -3, 31.2, 34, sx)
            w = wall((112.2, sy*8.9-3.9), (112.2, sy*8.9+3.9))
            w.panel(3.9, .2, 4.2, 8.2, VOID, .1)
            w.panel(3.9, 9, 7.8, .5, CREAM, .13)
            rooms(m, w, 11, 4, 3.8, 1, 1.5, 1.9, 8+sy)
            # Blank rose in place of the clock face and seal.
            c = w.pt(3.9, 28.4, .2)
            n = 16 if m.detail else 8
            for rad, tint, lift in ((2.75, CREAM, 0), (2.4, glass("33485a"), .08)):
                p = [(c[0]+sx*lift, c[1]+y, c[2]+z) for y, z in circle(0, 0, rad, n)]
                for i in range(1, n-1):
                    m.tri(p[0], p[i], p[i+1], tint)
    # Suites and press level. A shallow arc faces the field.
    if west:
        front = [(90.3, -48.4), (93.3, -30), (95.8, -10), (95.8, 14), (93.6, 30), (90.3, 49)]
        back = [(107, 44.5), (101.7, 44.5), (100, 50.5)]
        ends = [[(83.2, -68.3), (94, -71.7), (100.3, -50.2), (90.3, -48.4)],
                [(90.3, 49), (100.1, 50.8), (95, 71.7), (83.7, 68.8)]]
        for ring in ends:
            hall(m, flip(ring), 20, 34.8, BRICK, ROOF)
        for y in (-61, 62):
            m.box(sx*91.3, y, 34.8, 3.4, 5.4, 7.8, metal("a5a9a9"), -.23*sx*(1 if y > 0 else -1), ROOF)
    else:
        front = [(85.8, -57.5), (91.5, -36), (94.7, -8), (94.7, 12), (91.6, 36), (85.8, 58.7)]
        back = [(108, 43.5), (104, 45), (99.2, 62.5)]
        ends = []
    rear = [(98.9, -62.8) if not west else (100.2, -50.2)]
    rear += [(104, -45) if not west else (101.7, -44.5), (108 if not west else 107, -44)]
    ring = front[:1]+rear+back+front[:0:-1]
    m.prism(flip(ring), 20, roof, BRICK, ROOF)
    faces = [(a, b) for a, b in zip(front, front[1:])]
    if west:
        faces = [((83.2, -68.3), front[0])]+faces+[(front[-1], (83.7, 68.8))]
    for i, (a, b) in enumerate(faces):
        # The inside face turns toward the field, so walk it the other way.
        w = wall(b, a)
        top = 34.8 if west and i in (0, len(faces)-1) else roof
        w.panel(w.length/2, 21, w.length, top-21, CREAM, .05)
        floors = 4 if top > 38 else 3
        h = (top-22.4)/floors
        n = max(2, round(w.length/3.6))
        for j in range(floors):
            z = 22.2+j*h
            w.panel(w.length/2, z, w.length-.5, h*.68, glass("43535d"), .12)
            for k in range(n):
                if (k*5+j*7+i*3) % 9 == 0:
                    w.panel(w.length*(k+.5)/n, z+.15, w.length/n-.5, h*.68-.3, ROOM, .2)
                if m.detail and k:
                    w.panel(w.length*k/n, z, .2, h*.68, CREAM, .24)
        w.panel(w.length/2, top-.75, w.length, .75, GARNET, .16)
        # Field lighting along the front of the roof.
        d = w.angle
        for t in ((.25, .75) if w.length > 15 else (.5,)):
            x, y = w.xy(w.length*t, -.9)
            if m.detail:
                m.box(x, y, top+.55, 6.4, .5, 1.7, "5a6066", d)
                for k in range(5):
                    q = (k-2)*1.22
                    m.box(x+q*w.cs+.12*w.sn, y+q*w.sn-.12*w.cs, top+.78, .95, .55, 1.25, lit("fff6de"), d)
                for q in (-2.4, 2.4):
                    m.box(x+q*w.cs, y+q*w.sn, top, .2, .3, .6, "5a6066", d)
            else:
                m.box(x+.12*w.sn, y-.12*w.cs, top+.55, 6.4, .5, 1.7, lit("a9a393"), d, bottom=False)
            m.light(x, y, top+1.4, 13, "fff1d2", True)
    # Outer edge of the suite roof.
    w = wall((107 if west else 108, -44), (107 if west else 108, 44))
    w.panel(w.length/2, roof-.8, w.length, .8, CREAM, .12)
    # Four faceted stair towers. Each carries a diamond of pale coping.
    for sy, y in ((-1, -38.8), (1, 39.2)):
        tower(m, sx*114.9, y, roof, west, sy, sx)


def tower(m, x, y, roof, west, sy, sx):
    h, rim, tip = (43.5, 47, 48.6) if west else (40.6, 43.1, 45.1)
    r = 5.15
    plan = rectangle(x, y, 2*r, 2*r)
    m.prism(plan, -3, h, BRICK, ROOF)
    diamond = [(x+r*1.02, y), (x, y+r*1.02), (x-r*1.02, y), (x, y-r*1.02)]
    inner = [(x+(a-x)*.86, y+(b-y)*.86) for a, b in diamond]
    m.sides(diamond, h, diamond, rim, BRICK)
    m.sides(inner[::-1], h, inner[::-1], rim, DARK)
    for (a, b), (c, d) in zip(edges(diamond), edges(inner)):
        m.quad((*a, rim), (*b, rim), (*d, rim), (*c, rim), CREAM)
    for w in m.walls(diamond):
        w.panel(w.length/2, rim-.8, w.length, .8, CREAM, .1)
    for a, b in diamond:
        m.box(a, b, h-2.4, 1.05, 1.05, rim+.2-h+2.4, CREAM, bottom=False)
        m.column(a, b, rim+.2, .42, tip-rim-.2, CREAM, 4, .1)
    for a, b in plan:
        m.box(a, b, h-1.6, 1, 1, 2.6, CREAM, bottom=False)
    for i, w in enumerate(m.walls(plan)):
        w.panel(r, h-1, 2*r, .7, CREAM, .1)
        # Slot windows sit on either side of the outer corner.
        for s in (2.9, 7.4):
            w.panel(s, 24.5, 1.15, h-28.5, glass("3f5c74"), .14)
            if m.detail:
                w.panel(s, 24, 1.6, .5, CREAM, .2)
                for z in range(28, int(h)-5, 3):
                    w.panel(s, z, 1.15, .17, CREAM, .2)
        if m.detail:
            rooms(m, w, 4, 5, 4, 2, 1.1, 1.8, i+sy, 1.5, trim=False)


def mansard(m, ring, inset, eave, top, seed, base=-3, floors=5, bay=3.7):
    """Tiled skirt around the flat roof of a lower academic wing."""
    m.prism(ring, base, eave, BRICK, cap=False)
    m.prism(ring, eave, top, TILE, ROOF, roof=inset)
    for i, w in enumerate(m.walls(ring)):
        if w.length < 6:
            continue
        w.panel(w.length/2, eave-.55, w.length, .55, CREAM, .14)
        if not m.detail and w.length < 14:
            continue
        rooms(m, w, 1.6, floors, (eave-1.4)/floors, max(1, round((w.length-1.5)/bay)),
              1.6, 1.9, seed+i, .9)
        if m.detail:
            w.panel(w.length/2, .6, w.length, .35, CREAM, .1)


def wings(m):
    """Three L-shaped wings and the stepped northeast one."""
    def ell(sx, x0, x1, far, turn, link, seed):
        # Long arm from FAR to TURN, then a short link back to the tower.
        s = 1 if far > turn else -1
        ring = [(x0, turn), (x1, turn), (x1, far), (x0, far)]
        ins = [(x0+4.6, turn+s*4.6), (x1-4.6, turn+s*4.6), (x1-4.6, far-s*4.6), (x0+4.6, far-s*4.6)]
        if s < 0:
            ring, ins = ring[::-1], ins[::-1]
        if sx < 0:
            ring, ins = mir(ring), mir(ins)
        mansard(m, ring, ins, 18.7, 22.8, seed)
        r = [(110, link[0]), (x0+.2, link[0]), (x0+.2, link[1]), (110, link[1])]
        m.prism(r if sx > 0 else mir(r), -3, 18.7, BRICK, cap=False)
        mid = sum(link)/2
        for q in link:
            up(m, [(sx*110, q, 18.7), (sx*(x0+4.6), q, 18.7), (sx*(x0+4.6), mid, 22.8), (sx*110, mid, 22.8)], TILE)
        # A cross gable marks the middle of the outside elevation.
        for f in ((.24, .76) if s > 0 else (.24, .76)):
            y = turn+(far-turn)*f
            gable(m, x1-4.6, x1+.7, y, 3.2, -3, 18.9, 22.6, sx)
            a, b = (sx*(x1+.7), y-3.2), (sx*(x1+.7), y+3.2)
            w = m.wall(a, b) if sx > 0 else m.wall(b, a)
            w.panel(3.2, 2, 3.3, 14.8, CREAM, .1)
            for j in range(4):
                w.panel(3.2, 2.5+j*3.7, 2.5, 2.5, ROOM if j == seed % 4 else PANE, .17)
    ell(-1, 119.6, 138.2, 80.3, 33.9, (44, 53), 1)
    ell(-1, 119.2, 138, -71.6, -33.8, (-53, -45), 2)
    ell(1, 120.3, 138.9, -89, -33, (-52, -44), 6)
    ring = [(110, 35), (138.9, 35), (138.9, 49.6), (133.8, 49.6), (133.8, 67.7), (129, 67.7),
            (129, 81.2), (124.8, 81.2), (124.8, 95.2), (107, 95.2), (107, 81.2), (110, 81.2)]
    ins = [(114.4, 39.4), (134.5, 39.4), (134.5, 45.2), (129.4, 45.2), (129.4, 63.3), (124.6, 63.3),
           (124.6, 76.8), (120.4, 76.8), (120.4, 90.8), (111.4, 90.8), (111.4, 85.6), (114.4, 85.6)]
    mansard(m, ring, ins, 18.6, 22.8, 9)


# End zones ---------------------------------------------------------------

def board(m, x, y, half, thick, z0, z1, crest, face):
    """A blank video wall in a garnet case, facing the field."""
    m.box(x, y, z0, 2*half, thick, z1-z0, GARNET)
    a, b = ((x-half, y-thick/2), (x+half, y-thick/2)) if face < 0 else ((x+half, y+thick/2), (x-half, y+thick/2))
    w = m.wall(a, b)
    w.panel(half, z0+1.3, 2*half-5.6, z1-z0-2.5, display("35495e"), .12)
    m.box(x, y, z1, half*1.1, thick*.45, crest-z1, "d8c69d")


def north(m):
    # Glass-fronted suites sweep around both corners.
    for sx in (-1, 1):
        o = [(23, 118.5), (32.5, 118), (46.7, 111.7), (56.7, 105), (66.3, 97.5)]
        i = [(50, 85), (44.7, 90.2), (38.3, 94.2), (31.7, 97.3), (23, 98.4)]
        ring = (o+i)[::-1]
        ring = ring if sx > 0 else mir(ring)
        m.prism(ring, -3, 23, BRICK, "dcdad3")
        for a, b in zip(i, i[1:]):
            w = m.wall((-b[0], b[1]), (-a[0], a[1])) if sx < 0 else m.wall(b, a)
            if (w.xy(0, 1)[1]) > (w.xy(0, 0)[1]):
                w = m.wall(w.b, w.a)
            w.panel(w.length/2, 11.4, w.length, 11.6, GARNET, .06)
            for z in (12.5, 16.6):
                w.panel(w.length/2, z, w.length, 2.7, glass("3d4c56"), .13)
                if z > 16:
                    w.panel(w.length*.3, z+.2, w.length*.34, 2.2, ROOM, .2)
        for a, b in zip(o[1:], o[2:]):
            w = m.wall(a, b) if sx < 0 else m.wall(b, a)
            w = m.wall((sx*b[0], b[1]), (sx*a[0], a[1])) if sx > 0 else m.wall((-a[0], a[1]), (-b[0], b[1]))
            openings(m, w, .8, 8, 6.2, 4)
            rooms(m, w, 12.5, 3, 3.3, 3, 1.5, 1.8, 4)
            w.panel(w.length/2, 22.3, w.length, .7, CREAM, .12)
        # Low stair between the suites and the taller sideline stand.
        r = [(49.6, 86), (54.8, 81), (77, 92.6), (65.6, 98.4)]
        m.prism(r if sx > 0 else mir(r), -3, 14.6, BRICK, CONCRETE)
    # Service court and the raked legs under the video board.
    m.prism(rectangle(0, 111.6, 46, 26.4), -3, 17.7, BRICK, ROOF)
    w = m.wall((-23, 98.4), (23, 98.4))
    w.panel(23, 11.6, 46, 6.1, CREAM, .1)
    w.panel(23, 13, 45, 2.9, glass("3d4c56"), .16)
    board(m, 0, 103, 23.1, 3.7, 27, 43.6, 44.7, -1)
    for x in (-20, -10, 0, 10, 20):
        m.beam((x, 104, 17.7), (x, 104, 27), .3, GARNET, 4)
        m.beam((x, 113.5, 17.7), (x, 105, 37), .28, GARNET, 4)
        if m.detail and x < 20:
            m.beam((x, 102.4, 17.7), (x+10, 102.4, 27), .2, GARNET, 4)
            m.beam((x+10, 102.4, 17.7), (x, 102.4, 27), .2, GARNET, 4)
    # The athletic center behind has one long tiled ridge and cross gables.
    m.prism(rectangle(0, 122.5, 65, 13), -3, 22, BRICK, ROOF)
    m.prism(rectangle(0, 134.8, 83.4, 15.4), -3, 21.8, BRICK, cap=False)
    for y in (127.1, 142.5):
        up(m, [(-41.7, y, 21.8), (41.7, y, 21.8), (41.7, 134.8, 27.3), (-41.7, 134.8, 27.3)], TILE)
    m.tri((41.7, 127.1, 21.8), (41.7, 142.5, 21.8), (41.7, 134.8, 27.3), BRICK)
    m.tri((-41.7, 142.5, 21.8), (-41.7, 127.1, 21.8), (-41.7, 134.8, 27.3), BRICK)
    for x, half, reach, ridge in ((0, 4.6, 145.6, 28.8), (-9.4, 4.2, 144.2, 26), (9.4, 4.2, 144.2, 26)):
        e = 22
        m.prism(rectangle(x, reach-3, 2*half, 6), -3, e, BRICK, cap=False)
        m.tri((x+half, reach, e), (x-half, reach, e), (x, reach, ridge), BRICK)
        for q in (-1, 1):
            up(m, [(x+q*half, reach, e), (x+q*half, 134.8, e), (x, 134.8, ridge), (x, reach, ridge)], TILE)
        w = m.wall((x+half, reach), (x-half, reach))
        w.arch(half, 15.8, 2.8, 5.6, PANE, .1, 6 if m.detail else 3)
    for sx in (-1, 1):
        r = rectangle(sx*51, 138.5, 18.8, 23)
        hall(m, r, None, 11.6, BRICK, ROOF)
        q = rectangle(sx*32, 149.6, 19, 14.6)
        m.prism(q, -3, 9.6, BRICK, ROOF)
        for y in (142.4, 156.9):
            up(m, [(sx*22.5, y, 9.6), (sx*41.5, y, 9.6), (sx*41.5, 149.6, 13.3), (sx*22.5, 149.6, 13.3)], TILE)
        for face, tag in ((r, 2), (q, 5)):
            for i, w in enumerate(m.walls(face)):
                if i in (1, 2, 3):
                    rooms(m, w, 1.8, 3 if tag == 2 else 2, 3.2, round(w.length/3.8), 1.7, 1.9, tag+i)
                    w.panel(w.length/2, (11.6 if tag == 2 else 9.6)-.5, w.length, .5, CREAM, .13)
        w = m.wall((41.7, 142.5), (14.4, 142.5)) if sx > 0 else m.wall((-14.4, 142.5), (-41.7, 142.5))
        rooms(m, w, 14.6, 2, 3.4, 8, 1.6, 2, 7)
    hall(m, rectangle(0, 148, 45, 11.5), None, 10, BRICK, ROOF)
    w = m.wall((22.5, 153.75), (-22.5, 153.75))
    openings(m, w, 1.9, 6.4, 6.4, 4)
    gable_y(m, 0, 145, 155.2, 7.4, 11.8, 16.2)


def gable_y(m, x, y0, y1, half, eave, ridge):
    m.prism(rectangle(x, (y0+y1)/2, 2*half, y1-y0), -3, eave, BRICK, cap=False)
    m.tri((x+half, y1, eave), (x-half, y1, eave), (x, y1, ridge), BRICK)
    for q in (-1, 1):
        up(m, [(x+q*half, y0, eave), (x+q*half, y1, eave), (x, y1, ridge), (x, y0, ridge)], TILE)
    w = m.wall((x+half, y1), (x-half, y1))
    w.arch(half, 1.8, 7, 10.5, CREAM, .1, 8 if m.detail else 4)
    w.arch(half, 1.8, 6, 9.8, PANE, .16, 8 if m.detail else 4)


def canopy(m, sx):
    """Four tensile cones on masts, scalloped along the field edge."""
    cloth, shade = lit_stone("f0efe9"), "d7d6d0"
    mast = [(56, -90), (47.5, -97), (37.5, -102.6), (27, -106.4)]
    peak = [(66, -96), (55.5, -106), (43, -113.7), (28.5, -117.5)]
    tip = [(51, -86), (44.7, -93.3), (36, -98), (26.9, -100.4)]
    rear = [(77, -104), (66, -116.5), (49.5, -125.5), (31.5, -130)]
    def mid(p, q, pull, to):
        a = along(p, q, .5)
        return along(a, to, pull)
    front = [(70, -90.4)]+[mid(mast[i], mast[i+1], .11, along(peak[i], peak[i+1], .5)) for i in range(3)]+[(21.8, -118.2)]
    back = [(76.5, -96.5)]+[mid(rear[i], rear[i+1], .09, along(peak[i], peak[i+1], .5)) for i in range(3)]+[(23.7, -127)]
    for i in range(4):
        rim = [(*mast[i], 34.9), (*front[i+1], 34.1), (*back[i+1], 32.7),
               (*rear[i], 33), (*back[i], 32.7), (*front[i], 34.1)]
        px, py = peak[i]
        neck = [(px+(x-px)*.32, py+(y-py)*.32, 35.2) for x, y, z in rim]
        top = [(px+(x-px)*.075, py+(y-py)*.075, 37.2) for x, y, z in rim]
        for low, high in ((rim, neck), (neck, top)):
            for (a, b), (c, d) in zip(edges(low), edges(high)):
                up(m, [tuple((sx*p[0], *p[1:])) for p in (a, b, d, c)], cloth)
        for (a, b), (c, d) in zip(edges(rim), edges(neck)):
            # The underside catches the bowl lighting.
            q = [(sx*p[0], p[1], p[2]-.16) for p in (a, b, d, c)]
            x = (q[1][0]-q[0][0])*(q[2][1]-q[0][1])-(q[1][1]-q[0][1])*(q[2][0]-q[0][0])
            if m.detail:
                m.quad(*(q[::-1] if x > 0 else q), shade)
        m.column(sx*px, py, 37.1, .95, .6, cloth, 8, .7)
        m.beam((sx*px, py, 27), (sx*px, py, 37.2), .24, STEEL, 5)
        tx, ty = tip[i]
        m.beam((sx*px, py, 34.4), (sx*tx, ty, 35.3), .17, STEEL, 4)
        a = atan2(ty-mast[i][1], sx*(tx-mast[i][0]))
        if m.detail:
            m.box(sx*tx, ty, 34.9, 2.4, .75, .6, "4b5558", a)
        m.box(sx*tx, ty, 34.72, 1.9, .55, .19, lit("fff3d6"), a)
        m.light(sx*tx, ty, 34.6, 9, "fff1d2", True)


def south(m):
    near = [(58, -80.8), (50, -94), (39, -101.9), (24, -106.2), (0, -106.2)]
    far = [(78, -89.2), (68, -104), (53, -114), (30, -120.8), (0, -120.8)]
    outer = [(23.5, -137), (33, -136.2), (52, -130.4), (71, -117.4), (80, -107.4), (87, -97)]
    for sx in (-1, 1):
        for i in range(4):
            a, b, c, d = [(sx*x, y) for x, y in (near[i], near[i+1], far[i], far[i+1])]
            sector(m, (a, b), (c, d), 20.6, 26.6, 26.6, MESH, 2, cuts=2)
            w = m.wall(b, a) if sx > 0 else m.wall(a, b)
            # Recessed club glazing between the bowl and the upper tier.
            w.panel(w.length/2, 14, w.length, 5.3, glass("3b4950"), 0)
            for k in range(3):
                if (k+2*i+(sx > 0)) % 4 == 0:
                    w.panel(w.length*(k+.5)/3, 16, w.length/3-.7, 2.6, ROOM, .1)
            w.panel(w.length/2, 19.2, w.length, 1.45, CREAM, .12)
            w = m.wall(d, c) if sx > 0 else m.wall(c, d)
            w.panel(w.length/2, 26.4, w.length, 3.9, glass("4a5a62"), 0)
        # Solid cheek at the end of the raised club stand.
        a, b = (sx*58, -80.8), (sx*78, -89.2)
        for p, q in ((a, b), (b, a)):
            m.quad((*p, 13 if p == a else 22), (*q, 13 if q == a else 22),
                   (*q, 21.2 if q == a else 27.5), (*p, 21.2 if p == a else 27.5), CREAM)
        # Brick outer curve with tall open concourse bays.
        ring = outer+[(78, -89.2), (68, -104), (53, -114), (30, -120.8), (23.5, -120.8)]
        m.prism(ring if sx > 0 else mir(ring), -3, 30.2, BRICK, ROOF)
        for i, (a, b) in enumerate(zip(outer[1:], outer[2:])):
            w = m.wall(a, b) if sx > 0 else m.wall((-b[0], b[1]), (-a[0], a[1]))
            openings(m, w, .3, 9.2, 6.6, 4.3)
            n = max(1, round(w.length/6.6))
            for k in range(n):
                s = w.length*(k+.5)/n
                w.panel(s, 12, 4.4, 5.6, PANE if (k+i) % 4 else ROOM, .1)
                w.panel(s, 20, 4.4, 6.6, VOID, .1)
                if m.detail:
                    w.panel(s, 21.1, 4.4, .16, CREAM, .18)
                    w.panel(s, 14.8, 4.4, .2, CREAM, .18)
                    w.panel(s, 12, .16, 5.6, CREAM, .19)
            for z in (10.6, 18.3):
                w.panel(w.length/2, z, w.length, .4, CREAM, .13)
            w.panel(w.length/2, 29.3, w.length, .9, CREAM, .16)
        canopy(m, sx)
        entry(m, sx)
    # Terraced headhouse, with a square brick pavilion on each corner.
    m.prism([(-23.4, -143), (23.4, -143), (23.4, -120.9), (-23.4, -120.9)], -3, 32, BRICK, ROOF)
    for sx in (-1, 1):
        ring = [(13.6, -145.8), (23.7, -145.8), (23.7, -136.3), (13.6, -136.3)]
        ring = ring if sx > 0 else mir(ring)
        m.prism(ring, -3, 35.3, BRICK, ROOF)
        for w in m.walls(ring):
            w.panel(w.length/2, 34.4, w.length, .9, CREAM, .15)
        for x, y in ring:
            m.box(x, y, 33.2, 1.15, 1.15, 3.6, CREAM, bottom=False)
            m.column(x, y, 36.8, .42, 1, CREAM, 4, .12)
        w = m.wall(*(ring[:2] if sx > 0 else ring[2:]))
        for s in (3, 7.1):
            for j, z in enumerate((2, 7.2, 13.5, 21, 25.4)):
                if j < 3:
                    w.panel(s, z, 3, 4.5, CREAM, .1)
                    w.panel(s, z+.5, 2.3, 3.2, ROOM if j == 1 and s*sx > 5 else PANE, .17)
                else:
                    w.panel(s, z, 1.4, 2.3, PANE, .1)
        c = w.pt(5.05, 31, .12)
        p = [(c[0]+x, c[1], c[2]+z) for x, z in circle(0, 0, 1.65, 12 if m.detail else 8)]
        for i in range(1, len(p)-1):
            m.tri(p[0], p[i], p[i+1], PANE)
        q = rectangle(sx*15, -131, 16.4, 8)
        hall(m, q, 32, 34, metal("b2aea4"), ROOF)
        ring = (4, 13.6) if sx > 0 else (-13.6, -4)
        m.prism([(ring[0], -145), (ring[1], -145), (ring[1], -143), (ring[0], -143)], -3, 32, BRICK, CREAM)
        w = m.wall((ring[0], -145), (ring[1], -145))
        for q in (2.7, 6.9):
            w.panel(q, 1.6, 3.2, 15.6, CREAM, .05)
        rooms(m, w, 2.4, 3, 5.4, 2, 2.4, 3.5, 3+sx, .6)
        rooms(m, w, 20.4, 3, 4, 3, 1.3, 2.3, 6+sx, .6)
        w.panel(4.8, 18.9, 9.6, .45, CREAM, .12)
    m.prism(rectangle(0, -144, 8, 2), -3, 18, BRICK, CREAM)
    for i, tint in enumerate((CREAM, PANE)):
        p = [(x, -145.1-.08*i, 12.6+z) for x, z in circle(0, 0, 2.5-.35*i, 14 if m.detail else 8)]
        for j in range(1, len(p)-1):
            m.tri(p[0], p[j], p[j+1], tint)
    m.wall((-4, -145), (4, -145)).panel(4, .2, 5.4, 6.4, VOID, .1)
    w = m.wall((-4, -143), (4, -143))
    rooms(m, w, 20.4, 3, 4, 2, 1.3, 2.3, 2, .6)
    board(m, .8, -124, 14.1, 3.6, 35.6, 48.6, 49.3, 1)
    for x in (-11, 0.8, 12.6):
        m.beam((x, -124, 31.8), (x, -124, 35.7), .35, GARNET, 4)
        if m.detail:
            m.beam((x, -128.5, 32), (x, -125, 42), .24, GARNET, 4)


def entry(m, sx):
    """Tall glazed stair beside a cut-out brick frame."""
    def put(ring, z, top, tint, cap=ROOF):
        ring = ring if sx > 0 else mir(ring)
        m.prism(ring, z, top, tint, cap)
        return m.walls(ring)
    put([(27.2, -147), (32, -147), (32, -135.5), (27.2, -135.5)], -3, 35, BRICK)
    put([(23.3, -159.4), (27.2, -159.4), (27.2, -136), (23.3, -136)], -3, 30.6, BRICK)
    w = put([(35.4, -159.4), (40.8, -159.4), (40.8, -146), (35.4, -146)], -3, 31, BRICK, CREAM)
    for i in ((0, 1) if sx > 0 else (2, 1)):
        for z in (.4, 9, 17.5, 26):
            w[i].panel(w[i].length/2, z, min(3.6, w[i].length-1.6), 6.4 if z < 25 else 3, VOID, .1)
            if m.detail:
                w[i].panel(w[i].length/2, z+1.1, min(3.6, w[i].length-1.6), .16, CREAM, .18)
    m.box(sx*35.2, -158.9, -3, 1.6, 1.8, 39.4, BRICK, top=CREAM)
    m.box(sx*35.2, -158.9, 34.8, 1.9, 2.1, 2, CREAM)
    w = put([(27, -159.9), (34.4, -159.9), (34.4, -146.5), (27, -146.5)], 1.2, 35.1, curtain("56717f"), ROOF)[0 if sx > 0 else 2]
    for k in range(6 if m.detail else 3):
        w.panel(7.4*(k+.5)/(6 if m.detail else 3), 1.2, .15, 34.6, STEEL, .35)
    if m.detail:
        for z in range(5, 34, 4):
            w.panel(3.7, z, 7.4, .2, STEEL, .2)


def build(m):
    bowl(m)
    field(m)
    for sx in (-1, 1):
        side(m, sx)
    wings(m)
    north(m)
    south(m)
