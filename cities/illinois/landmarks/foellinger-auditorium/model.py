"""Domed brick rotunda with an Ionic porch at the head of the main quad.

Heights are metres above the surveyed ground at the centre of the dome. The
north forecourt lies 1.2 m lower and the south terrace nearly 1 m higher.
"""
from math import sin, cos, pi, tau, radians, hypot
from art import (brick, ashlar, washed, metal, glass, warm, window, lit, brass,
                 standing_seam, pavers, edges)

PLACE = dict(name='Foellinger Auditorium', at=[-88.22718062, 40.10593335], angle=0,
             group='theater', view=[0, 7, 9, 18.95, 58, 157], detail=62, replace=[],
             anchor=[0, 0, 29])

BRICK = brick("ab7461")
PANEL = brick("9d6856")
STONE = ashlar("ddd2ba")
TRIM = "eee4cd"
BASE = ashlar("c6beac")
TILE = "f0e3b6"
GOLD = "c9a45c"
GREEN = metal("6cab95")
DARK = metal("4a5a58")
DOME = "98b1ae"
RIB = metal("6d8786")
WOOD = "b98a5f"
PANE = glass("3b4a55")
ROOM = warm("4a5358")

W, N, S = 14.65, 26.4, -25.8      # half width and the two end walls
C, INNER = 9.35, 26.0             # the centre stands back between end pavilions
R = 18.1                          # circular hall
FLOOR, BEAM, CORNICE, TOP = 1.25, 10.2, 13.05, 16.35
PORCH = 23.9
DRUM = 15.4                       # top of brick around hall


def bow():
    """East stair wing. Three flat window bays alternate with narrow piers."""
    a, out = -30., []
    for step in (0, 7.5, 10, 7.5, 10, 7.5, 10, 7.5):
        a += step
        out.append((10.54+10.36*cos(radians(a)), 19.6+10.36*sin(radians(a))))
    return [(W, 14.4)] + out + [(W, 24.8)]


def outline(n, wings=True, recess=None):
    """The union of hall, end blocks and stair wings, counterclockwise."""
    t = radians(35.96)
    arc = [(R*cos(t*(2*i/n-1)), R*sin(t*(2*i/n-1))) for i in range(n+1)]
    wing = bow() if wings else []
    y = INNER if recess is None else recess
    right = arc + wing + [(W, N), (C, N), (C, y)]
    return right + [(-x, y) for x, y in reversed(right)] + [(-W, S), (W, S)]


def offset(path, d, loop=True):
    out = []
    for i, (x, y) in enumerate(path):
        ns = []
        for a, b in (((path[i-1], (x, y)) if i or loop else (None, None)),
                     ((x, y), path[(i+1) % len(path)]) if i < len(path)-1 or loop else (None, None)):
            if a is not None:
                q = hypot(b[0]-a[0], b[1]-a[1])
                ns.append(((b[1]-a[1])/q, (a[0]-b[0])/q))
        u, v = sum(p[0] for p in ns), sum(p[1] for p in ns)
        k = 2*d/(u*u+v*v) if len(ns) == 2 else d
        out.append((x+u*k, y+v*k))
    return out


def course(m, path, z, top, out, paint, inner=0., loop=True, under=True):
    """A mitred string course with only its exposed faces."""
    a, b = offset(path, inner, loop), offset(path, out, loop)
    n = len(path)
    for i in range(n if loop else n-1):
        j = (i+1) % n
        m.quad((*b[i], z), (*b[j], z), (*b[j], top), (*b[i], top), paint)
        m.quad((*b[i], top), (*b[j], top), (*a[j], top), (*a[i], top), paint)
        if under:
            m.quad((*a[i], z), (*a[j], z), (*b[j], z), (*b[i], z), paint)


def disc(w, s, z, r, paint, out, n=12):
    c = w.pt(s, z, out)
    p = [w.pt(s+r*cos(tau*i/n), z+r*sin(tau*i/n), out) for i in range(n)]
    for a, b in edges(p):
        w.model.tri(c, a, b, paint)


def tile(w, s, z, width, h):
    """A pale terracotta inset with one central medallion and side diamonds."""
    w.panel(s, z, width, h, TILE, .06)
    if not w.model.detail:
        return
    disc(w, s, z+h/2, h*.40, GOLD, .09, 10)
    for k in (-1, 1):
        u, r = s+k*width*.31, h*.36
        w.model.quad(w.pt(u, z+h/2-r, .09), w.pt(u+r, z+h/2, .09),
                     w.pt(u, z+h/2+r, .09), w.pt(u-r, z+h/2, .09), "b79a78")


def opening(w, s, z, width, h, paint):
    w.panel(s, z-.1, width+.32, h+.24, TRIM, .06)
    w.panel(s, z, width, h, paint, .1)
    if w.model.detail:
        w.panel(s, z+h*.49, width, .1, WOOD, .14)
        w.box(s, z-.32, width+.6, .3, .22, TRIM, .12)


def blank(w, s, z, width, h, round_=True):
    """Limestone panel with a raised frame and circle or diamond."""
    w.panel(s, z, width, h, TRIM, .06)
    if w.model.detail:
        w.panel(s, z+.16, width-.32, h-.32, "d8ccb3", .09)
        n = 16 if round_ else 4
        disc(w, s, z+h/2, h*.31, TRIM, .12, n)
        disc(w, s, z+h/2, h*.25, "d8ccb3", .15, n)


def lyre(m, x, y, z, h, turn=0):
    c, s = cos(turn), sin(turn)

    def p(u, v):
        return (x+u*c, y+u*s, z+v)
    m.box(x, y, z, h*.75, .34, h*.18, GREEN, turn, bottom=False)
    if not m.detail:
        m.box(x, y, z+h*.18, h*.52, .2, h*.66, GREEN, turn, bottom=False)
        return
    for k in (-1, 1):
        m.rail([p(k*h*u, h*v) for u, v in ((.09, .18), (.31, .35), (.21, .66), (.36, .93))],
               h*.065, GREEN, 4)
    m.beam(p(-.25*h, .7*h), p(.25*h, .7*h), h*.045, GREEN, 4)
    m.beam(p(0, .18*h), p(0, h), h*.055, GREEN, 4)


def ionic(m, x, y):
    n = 14 if m.detail else 6
    h = BEAM-FLOOR
    m.column(x, y, FLOOR+.3, .62, h-.75, "e0d6c0", n, .53, cap=False)
    m.box(x, y, FLOOR, 1.55, 1.55, .17, TRIM, bottom=False)
    m.box(x, y, BEAM-.2, 1.36, 1.3, .2, TRIM)
    if m.detail:
        m.lathe(x, y, [(.76, FLOOR+.17), (.76, FLOOR+.3), (.63, FLOOR+.4)], TRIM, n)
        m.box(x, y, BEAM-.45, 1.1, 1.08, .25, TRIM, top=False)
        for k in (-1, 1):
            a, b = (x+k*.57, y-.6, BEAM-.47), (x+k*.57, y+.6, BEAM-.47)
            m.beam(a, b, .27, TRIM, 10)
            f = [(a[0]+.27*cos(tau*i/10), y+.6, a[2]+.27*sin(tau*i/10)) for i in range(10)]
            for i in range(1, 9):
                m.tri(f[0], f[i+1], f[i], TRIM)


def porch(m):
    # Exposed floor, ceiling and brick entrance wall.
    m.quad((-C, PORCH, FLOOR), (C, PORCH, FLOOR), (C, N, FLOOR), (-C, N, FLOOR), BASE)
    m.quad((-C, PORCH, BEAM), (-C, INNER, BEAM), (C, INNER, BEAM), (C, PORCH, BEAM), STONE)
    for x in (-8.55, -3.88, -2.22, 2.22, 3.88, 8.55):
        ionic(m, x, 25.2)
    w = m.wall((C, PORCH), (-C, PORCH))
    if m.detail:
        w.panel(C, 6.7, 2*C, .26, TRIM, .05)
        w.panel(C, 4.45, 2*C, .16, TRIM, .04)
    for i in range(3):
        s = C+(i-1)*6.12
        w.arch(s, FLOOR, 3.7, 5.05, "c37a61", .06, 14 if m.detail else 6)
        w.arch(s, FLOOR, 3.1, 4.75, WOOD, .1, 14 if m.detail else 6)
        w.arch(s, 4.62, 2.8, 1.24, ROOM, .14, 12 if m.detail else 5)
        for k in (-1, 0, 1):
            w.panel(s+k*.96, FLOOR+.2, .72, 2.72, PANE, .14)
        blank(w, s, 7.45, 2.9, 2.05)
        if m.detail:
            w.panel(s, 4.35, 3.1, .22, WOOD, .17)
            for k in range(1, 6):
                a = pi*k/6
                m.beam(w.pt(s, 4.62, .18), w.pt(s+1.38*cos(a), 4.62+1.24*sin(a), .18), .035, WOOD, 3)
            w.box(s, 6.0, .55, .35, .72, TRIM, .16)
            for k in (-1, 0, 1):
                w.panel(s+k*.96, 3.35, .72, .09, WOOD, .17)
        m.light(s-C, 24.9, 5.4, 6.5, "ffca86")


def pavilions(m):
    for w, k in ((m.wall((W, N), (C, N)), 0), (m.wall((-C, N), (-W, N)), 1)):
        s = w.length/2
        opening(w, s, 7.8, 1.55, 2.0, ROOM if k else PANE)
        opening(w, s, 2.0, 1.55, 2.5, ROOM if not k else PANE)
        tile(w, s, 5.55, 1.6, .62)
        w.panel(s, 6.7, 3.0, .26, TRIM, .05)
        if m.detail:
            w.box(s, 4.72, .42, .22, .5, TRIM, .09)
            for u in (.5, w.length-.5):
                w.panel(u, FLOOR, .75, BEAM-FLOOR, brick("b17a67"), .06)
            for u in (.75, w.length-.75):       # plain wreath-like discs
                disc(w, u, 11.6, .34, "c5b99f", .04)
                disc(w, u, 11.6, .2, TRIM, .07)


def attic(m):
    """Tile frieze and the copper parapet on the quad front."""
    for a, b, spots in (((W, N), (C, N), (2.65,)), ((C, INNER), (-C, INNER), (3.23, 9.35, 15.47)),
                        ((-C, N), (-W, N), (2.65,))):
        w = m.wall(a, b)
        for s in spots:
            tile(w, s, 14.22, 2.9 if len(spots) > 1 else 2.0, .72)
        if len(spots) > 1 and m.detail:
            for s in (6.3, 12.4):
                disc(w, s, 14.58, .33, TILE, .06)
    for x, y in ((W-.35, N), (C+.2, N), (3.05, INNER), (-3.05, INNER), (-C-.2, N), (-W+.35, N)):
        lyre(m, x, y+.05, TOP, 1.0)
    if m.detail:
        for x, y in ((12, N), (6.1, INNER), (0, INNER), (-6.1, INNER), (-12, N)):
            m.column(x, y+.05, TOP, .34, .42, GREEN, 6, .08)


def wings(m):
    for sign in (1, -1):
        ring = [(sign*x, y) for x, y in bow()]
        if sign < 0:
            ring.reverse()
        # Pale seamed roof descends from a short ridge against the attic wall.
        eave = offset(ring, .55)
        apex = [(sign*(W-.05), y, 14.95) for y in (18.1, 21.1)]
        pts = [(sign*W, 13.85), *(eave[1:-1] if sign > 0 else eave[-2:0:-1]), (sign*W, 25.35)]
        half = len(pts)//2
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            q = apex[0] if i < half else apex[1]
            f = [(*a, CORNICE), (*b, CORNICE), q]
            m.tri(*(f if sign > 0 else f[::-1]), standing_seam("cbd5d5"))
        f = [apex[0], (*pts[half], CORNICE), apex[1]]
        m.tri(*(f if sign > 0 else f[::-1]), standing_seam("cbd5d5"))
        for i, w in enumerate(m.walls(ring)[:-1]):
            s = w.length/2
            if i in (2, 4, 6):
                opening(w, s, 7.75, 1.25, 2.1, ROOM if i == (4 if sign > 0 else 2) else PANE)
                w.panel(s, 5.75, 1.3, .55, TRIM, .06)
                if i == 4:
                    # Side entrance below a small stone gable.
                    w.panel(s, -.4, 1.7, 3.0, TRIM, .09)
                    w.panel(s, -.4, 1.15, 2.55, PANE, .13)
                    a, b, c = w.pt(s-1.1, 2.7, .4), w.pt(s+1.1, 2.7, .4), w.pt(s, 3.35, .4)
                    m.tri(a, b, c, TRIM)
                    m.box(*w.xy(s, .2), 2.5, 2.25, .45, .2, TRIM, w.angle)
                    m.quad(b, w.pt(s+1.1, 2.7), w.pt(s, 3.35), c, STONE)
                    m.quad(w.pt(s-1.1, 2.7), a, c, w.pt(s, 3.35), STONE)
            elif i in (0, 8):
                blank(w, s, 7.7, 2.5, 1.95, False)
                tile(w, s, 5.55, 1.7, .62)
                if m.detail:
                    w.panel(s, 1.8, 2.3, 3.0, PANEL, .03)


def blind_walls(m, plan):
    """Restrained brick bays on hall and stage. Their spacing is estimated."""
    rear = m.wall((-W, S), (W, S))
    for i in range(5):
        s = rear.length*(i+.5)/5
        rear.panel(s, 2.0, 4.2, 4.4, PANEL, .03)
        rear.panel(s, 7.5, 4.2, 2.1, PANEL, .03)
        if m.detail:
            tile(rear, s, 14.22, 2.0, .72)
            rear.box(rear.length*i/5+(.55 if not i else 0), FLOOR, .8, .24, BEAM-FLOOR, BRICK, .1)
    if m.detail:
        rear.box(rear.length-.55, FLOOR, .8, .24, BEAM-FLOOR, BRICK, .1)
    for x in (-1, 1):
        a, b = (x*W, S), (x*W, -10.7)
        w = m.wall(a, b) if x > 0 else m.wall(b, a)
        for i in range(3):
            s = w.length*(i+.5)/3
            w.panel(s, 2.0, 3.5, 4.4, PANEL, .03)
            w.panel(s, 7.5, 3.5, 2.1, PANEL, .03)
            if m.detail:
                tile(w, s, 14.22, 1.8, .72)
        for i in range(8):
            t = radians(-35.96+71.92*i/8)
            u = radians(-35.96+71.92*(i+1)/8)
            a, b = (R*cos(t), R*sin(t)), (R*cos(u), R*sin(u))
            if x < 0:
                a, b = (-b[0], b[1]), (-a[0], a[1])
            w = m.wall(a, b)
            if m.detail:
                w.panel(w.length/2, 2.0, w.length*.72, 4.4, PANEL, .05)
                w.panel(w.length/2, 7.5, w.length*.72, 2.1, PANEL, .05)
                if i % 2:
                    tile(w, w.length/2, 14.22, 1.65, .72)


CURVE = [(13.55, 19.72), (12.5, 20.8), (11.25, 21.95), (10, 22.76), (8.75, 23.45),
         (7.5, 24.04), (5.75, 24.75)]


def dome(m):
    n = 48 if m.detail else 24
    # Stepped copper skirt, then the measured shallow curve.
    m.lathe(0, 0, [(17.95, 15.6), (17.9, 16.4)], GREEN, n)
    m.lathe(0, 0, [(17.9, 16.4), (17.5, 17.15), (17.12, 17.2)], DOME, n)
    m.lathe(0, 0, [(17.12, 17.2), (17.12, 17.76)], DARK, n)
    m.lathe(0, 0, [(17.12, 17.76), (16.3, 17.93), (15.15, 18.5)], DOME, n)
    m.lathe(0, 0, [(15.15, 18.5), (15.15, 19.3), (14.7, 19.38)], DARK, n)
    m.lathe(0, 0, [(14.7, 19.38), *CURVE], DOME, n)
    # Broad cresting around the crown, a shallow cap and pineapple finial.
    m.lathe(0, 0, [(5.75, 24.7), (5.72, 25.05), (5.98, 25.85), (6.05, 26.1), (5.75, 26.15)], DARK, n)
    m.lathe(0, 0, [(5.75, 26.15), (2.7, 26.68), (.55, 26.95)], DOME, n)
    m.lathe(0, 0, [(.55, 26.95), (.3, 27.12), (.34, 27.25), (.52, 27.55), (.45, 27.95), (0, 28.25)],
            GREEN, 10 if m.detail else 6)
    for i in range(24):
        t = tau*(i+.5)/24
        c, s = cos(t), sin(t)
        major = i % 3 == 1
        if m.detail or major:
            path = [(r*c, r*s, z+.05) for r, z in CURVE]
            m.rail(path if m.detail else path[::3], .13 if major else .075,
                   DARK if major else RIB, 4 if m.detail else 3)
        if m.detail:
            for k in (-1, 1):      # crossed members of the crown screen
                a, b = t-k*tau/60, t+k*tau/60
                m.beam((5.83*cos(a), 5.83*sin(a), 25.1), (6.03*cos(b), 6.03*sin(b), 25.8),
                       .045, metal("a6bbb5"), 3)
            m.beam((5.8*c, 5.8*s, 25.0), (6.1*c, 6.1*s, 26.15), .11, DARK, 4)
    # Two rings of small lamps, reduced to larger beads at a distance.
    for r, z, count in ((15.24, 18.95, 72), (6.12, 25.96, 36)):
        count = count if m.detail else count//3
        size = .1 if m.detail else .17
        for i in range(count):
            t = tau*(i+.5)/count
            x, y = r*cos(t), r*sin(t)
            u, v = -sin(t)*size, cos(t)*size
            m.quad((x-u, y-v, z-size), (x+u, y+v, z-size), (x+u, y+v, z+size),
                   (x-u, y-v, z+size), lit("ffdf9b"))


def lamp(m, x, y):
    m.lathe(x, y, [(.28, 1.5), (.2, 1.85), (.09, 2.1), (.075, 4.0)], metal("7f9f8a"), 7)
    for i in range(5 if m.detail else 1):
        t = tau*i/4
        d = 0 if i == 4 or not m.detail else .46
        u, v, z = x+d*cos(t), y+d*sin(t), 4.42 if i == 4 or not m.detail else 4.12
        if d:
            m.beam((x, y, 3.8), (u, v, 3.9), .04, metal("7f9f8a"), 4)
        r = .23 if m.detail else .45
        m.ellipsoid(u, v, z, r, r, r, lit("fff0cb"), 7, 4)
    m.light(x, y, 4.3, 8, "ffd08a")


def approach(m):
    """Raised entrance landing, falling stair and curved stone forecourt."""
    m.box(0, 27.0, -2.4, 18.1, 1.3, FLOOR+2.4, BASE, bottom=False)
    count = 14 if m.detail else 4
    for i in range(count):
        wide = 18.1 if (i+.5)/count < .74 else 21.0
        z = FLOOR-2.4*(i+1)/count
        if abs(z) < .12:       # the map buries vertices within 10 cm of zero
            z = .12
        d = 6.4/count
        m.box(0, 27.65+d*(i+.5), -2.4, wide, d, z+2.4, "c9c3b4" if i % 2 else "d1cbbc", bottom=False)
    for x in (-9.8, 9.8):
        m.box(x, 29.45, -2.4, 1.5, 6.1, 3.72, BASE, top=False, bottom=False)
        m.box(x, 29.45, 1.32, 1.7, 6.3, .2, TRIM)
        lamp(m, x, 31.2)
    if m.detail:
        for x in (-3.05, 3.05):
            pts = [(x, 28.0, 2.1), (x, 33.6, -.16)]
            m.rail(pts, .035, DARK, 4)
            for y, z in ((28.0, 2.1), (33.6, -.16)):
                m.beam((x, y, z-1.2), (x, y, z), .03, DARK, 4)
    cx, cy, r = -.55, 39.0, 11.75
    n = 20 if m.detail else 12
    arc = [(cx+r*cos(pi*i/n), cy+r*sin(pi*i/n)) for i in range(n+1)]
    with m.drape():
        m.cap([(-12.3, 33.35), (11.2, 33.35)] + arc, .135, pavers("cfc8b8"))
    for path in ([(23.2, cy), arc[0]], arc, [arc[-1], (-24, cy)]):
        balustrade(m, path)


def balustrade(m, path):
    """Path runs with the forecourt to its left."""
    for z, top, half in ((-2.3, -1.12, .24), (-.38, -.17, .22)):
        course(m, path, z, top, half, STONE if z < -1 else TRIM, -half, False)
        inside = offset(path, -half, False)
        for a, b in zip(inside, inside[1:]):
            m.quad((*b, z), (*a, z), (*a, top), (*b, top), STONE if z < -1 else TRIM)
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        if not m.detail:
            w.panel(w.length/2, -1.12, w.length, .74, "c9bfa9", 0)
            back = m.wall(b, a)
            back.panel(w.length/2, -1.12, w.length, .74, "c9bfa9", 0)
            continue
        k = max(1, round(w.length/.68))
        for i in range(k):
            x, y = w.xy(w.length*(i+.5)/k)
            m.column(x, y, -1.12, .13, .74, TRIM, 4, .075, cap=False)
    step = max(1, (len(path)-1)//6)
    for x, y in path[::step]:
        m.box(x, y, -2.3, .66, .66, 2.17, TRIM, bottom=False)


def build(m):
    n = 16 if m.detail else 8
    full = outline(n)
    notched = outline(n, recess=PORCH)
    upper = outline(n, wings=False)
    m.sides(full, -3, full, FLOOR, BASE)
    m.sides(notched, FLOOR, notched, BEAM, BRICK)
    m.sides(full, BEAM, full, CORNICE, STONE)
    m.sides(upper, CORNICE, upper, 15.6, BRICK)
    # Continuous limestone entablature and copper parapet.
    course(m, full, 12.5, CORNICE, .58, TRIM)
    course(m, upper, 13.1, 13.72, .1, STONE, under=False)
    course(m, upper, 15.55, 15.85, .22, GREEN)
    course(m, upper, 15.85, TOP, .4, GREEN, -.3)
    if m.detail:
        course(m, full, 10.95, 11.08, .07, TRIM)
        course(m, full, 12.12, 12.27, .14, TRIM)
        course(m, full, 1.05, FLOOR, .12, TRIM)
        for w in m.walls(full):
            k = int(w.length/.64)
            for i in range(k):
                w.panel(w.length*(i+.5)/k, 12.29, .33, .2, TRIM, .19)
    # String course misses the open porch.
    i, j = notched.index((C, PORCH)), notched.index((-C, PORCH))
    course(m, notched[j+1:]+notched[:i], 6.7, 6.96, .06, TRIM, loop=False, under=False)
    for y, d, z in ((17.2, 18.0, 15.82), (-17.2, 16.8, 16.0)):
        m.quad((-W, y-d/2, z), (W, y-d/2, z), (W, y+d/2, z), (-W, y+d/2, z), "817b79")
    # Inner parapet faces of the two low roofs.
    for y, z in ((N, 15.82), (S, 16.0)):
        e = -1 if y > 0 else 1
        inner = y+e*(.3 if y < 0 else .7)
        m.box(0, inner, z, 2*W-.6, .12, TOP-z-.02, "8e8982", bottom=False)
        for x in (-W+.34, W-.34):
            m.box(x, (y+e*8), z, .12, 15.5, TOP-z-.02, "8e8982", bottom=False)
    for x in (-10.75, 2.7, 10.45):
        m.box(x, -20.85, 16.0, 2.05, 3.1, .27, "e5e6e0", bottom=False)
    porch(m)
    pavilions(m)
    attic(m)
    wings(m)
    blind_walls(m, full)
    dome(m)
    approach(m)
