"""Austin History Center · Austin, Texas.

The former public library of 1933. Heights are metres above the map's smoothed
grade at the centre, which lies .75 m below the real entrance terrace.
"""
from math import pi, cos, sin
from art import ashlar, glass, rectangle, warm
from details import roundel, shrub

PLACE = {'name': 'Austin History Center',
 'at': [-97.74588352, 30.27172217],
 'angle': -17.8,
 'group': 'attraction',
 'order': 65,
 'view': [0.2, 3.2, 3.6, 19.45, 50, -140],
 'detail': 67,
 'replace': [[0.05, 0.15, 3, 3]],
 'anchor': [0, 2, 12.6],
 'clear': [[0.6, 16.6, 19.48, 13.11]]}

STONE = ashlar("f0e6d1")
TRIM = "f3ead6"
WEATHERED = "d8ccb4"
ROOF = "b3afa6"
IRON = "3a3d3b"
DARK = glass("3d5361")
LIT = warm("4d5c60")
GRASS = "9dbd78"
IVY = "7fa562"

FLOOR = 2.45
CORNICE = 9.05
WING, TOP = 8.85, 10.25


def window(f, s, z, w, h, occupied=False, mullions=True):
    """Metal casement under a round arch. The same outline survives far away."""
    pane = LIT if occupied else DARK
    if not f.model.detail:
        f.arch(s, z, w, h, pane, .06, 4)
        return
    f.arch(s, z-.02, w+.5, h+.27, TRIM, .05, 10)
    f.arch(s, z, w, h, pane, .09, 10)
    f.box(s, z-.17, w+.62, .3, .17, TRIM, .1)
    if not mullions:
        return
    spring = h-w/2
    for u in (-.25, 0, .25):
        f.panel(s+u*w, z, .055, spring+(.43 if u else .5)*w, IRON, .115)
    for j in range(1, 5):
        f.panel(s, z+spring*j/4-.03, w, .06 if j < 4 else .1, IRON, .12)


def basement(f, places, z, w=1.15, h=.72):
    for s in places:
        f.panel(s, z, w, h, DARK, .05)
        if f.model.detail:
            f.panel(s, z+h, w+.3, .16, TRIM, .07)


def courses(m, f, a=0, b=0, belt=True):
    """The level entablature. a and b extend the lip around outer corners."""
    def band(z, h, out, tint):
        lo, hi = -out*a, f.length+out*b
        f.box((lo+hi)/2, z, hi-lo, out, h, tint, out/2)
    band(CORNICE-.17, .17, .44, WEATHERED)
    band(CORNICE-.36, .19, .3, TRIM)
    if belt:
        band(FLOOR+.18, .2, .08, TRIM)
    if m.detail:
        band(CORNICE-1.02, .13, .07, TRIM)
        n = round(f.length/.52)
        f.row(n, CORNICE-.57, .19, .27, TRIM, 0, .13)


def parapet(f, z, top, a=0, b=0, t=.42):
    """A solid upstand and slim coping. Trim one end so corners do not overlap."""
    lo, hi = a*t, f.length-b*t
    f.box((lo+hi)/2, z, hi-lo, t, top-z, STONE, -t/2, top=TRIM)


def wing(m, k):
    """k=1 is east. Infilled courtyards meet the recessed reading-room wall."""
    ring = [(8.2, -11.7), (20.2, -11.7), (20.2, -10.8), (29.6, -10.8),
            (29.6, 10.2), (20.2, 10.2), (20.2, 9.85), (8.2, 9.85)]
    if k < 0:
        ring = [(-x, y) for x, y in ring[::-1]]
    m.prism(ring, -3, WING, STONE, cap=ROOF)
    # Outward walls, named for the east side and mirrored for the west.
    def wall(p, q):
        return m.wall(p, q) if k > 0 else m.wall((-q[0], q[1]), (-p[0], p[1]))
    south = wall((8.2, -11.7), (20.2, -11.7))
    step = wall((20.2, -11.7), (20.2, -10.8))
    rear = wall((20.2, -10.8), (29.6, -10.8))
    side = wall((29.6, -10.8), (29.6, 10.2))
    front = wall((29.6, 10.2), (20.2, 10.2))
    notch = wall((20.2, 10.2), (20.2, 9.85))
    hall = wall((20.2, 9.85), (8.2, 9.85))
    flip = lambda a, b: (a, b) if k > 0 else (b, a)
    for f, a, b in ((south, 0, 1), (rear, 0, 1), (side, 1, 1), (front, 1, 1), (hall, 0, 0)):
        courses(m, f, *flip(a, b))
    for f, a, b in ((south, 0, 0), (rear, 0, 0), (side, 1, 0), (front, 1, 0), (hall, 0, 0)):
        parapet(f, WING, TOP, *flip(a, b))
    parapet(step, WING, TOP)
    parapet(notch, WING, TOP)
    # Distinct coping height where each old courtyard was roofed over.
    if k < 0:
        m.box(-14.2, -6.64, WING, 12, 9.28, 1.0, TRIM, top=ROOF)
    else:
        for x, y, w, d in ((14.2, -2.2, 12, .4), (20.2, -6.84, .4, 8.88)):
            m.box(x, y, WING, w, d, .34, TRIM)
    # Three reading-room windows, then a taller one with an iron balcony.
    for j in range(3):
        window(hall, 6+3.4*(j-1), 3.05, 1.6, 4.15, (k, j) in ((1, 1), (-1, 0)))
    basement(hall, [6+3.4*(j-1) for j in range(3)], 1.33)
    window(front, 4.7, 2.95, 1.9, 4.75, k < 0)
    front.box(4.7, 2.62, 2.7, .85, .16, WEATHERED, .42)
    if m.detail:
        for u in range(9):
            front.box(4.7+(u-4)*.32, 2.78, .05, .05, .92, IRON, .8)
        for s in (3.4, 6.0):
            front.box(s, 2.78, .05, .8, .92, IRON, .42)
        front.box(4.7, 3.68, 2.7, .09, .07, IRON, .8)
        for s in (3.75, 5.65):
            front.box(s, 2.17, .2, .5, .45, WEATHERED, .25)
    window(rear, 4.7, 3.05, 1.7, 4.3, k > 0)
    if k > 0:
        entrance(m, side)
        for j, s in enumerate((2.9, 6.3, 14.7, 18.1)):
            window(side, s, 3.05, 1.65, 4.15, j == 2)
        for s in (4.2, 6):
            window(south, s*2-2.4, 3.05, 1.6, 4.15, s == 6)
        basement(south, (3.2, 8.8), 1.5)
    else:
        for j in range(5):
            window(side, 10.5+3.65*(j-2), 3.05, 1.65, 4.15, j in (1, 4))
        basement(side, [10.5+3.65*(j-2) for j in range(5)], 1.05)
        # Offices in the west courtyard have two floors of plain casements.
        for j, s in enumerate((1.7, 4.6, 9.8)):
            for z in (3.05, 5.95):
                south.panel(s, z, 1.15, 1.75, LIT if (j, z) in ((1, 5.95), (2, 3.05)) else DARK, .06)
                if m.detail:
                    south.panel(s, z, .06, 1.75, IRON, .09)
                    south.panel(s, z+.88, 1.15, .06, IRON, .09)
                    south.box(s, z-.13, 1.4, .22, .13, TRIM, .08)
        basement(south, (1.7, 4.6, 9.8), 1.05)


def entrance(m, f):
    """Guadalupe Street door, plain tympanum and a straight walled stair."""
    f.arch(10.5, FLOOR, 2.7, 5.2, TRIM, .07, 10 if m.detail else 4)
    f.panel(10.5, FLOOR, 1.75, 3.2, "50392d", .11)
    if m.detail:
        f.arch(10.5, 6.0, 1.95, 1.4, WEATHERED, .1, 10)
        for u in (-.42, .42):
            f.panel(10.5+u, FLOOR+.35, .56, 1.9, DARK, .14)
        f.panel(10.5, FLOOR+2.45, 1.5, .55, DARK, .14)
        f.box(10.5, 5.72, 2.5, .3, .2, TRIM, .12)
        for u in (-2, 2):
            f.box(10.5+u, 4.45, .3, .34, .62, IRON, .22)
            m.light(*f.xy(10.5+u, .5), 4.7, 2.6, "ffca86", True)
    n = 7 if m.detail else 3
    m.box(30.4, -.3, -1, 1.6, 3.1, FLOOR+1, TRIM)
    for j in range(n):
        z = FLOOR-(j+1)*1.35/(n+1)
        m.box(31.2+2.8*(j+.5)/n, -.3, -1, 2.8/n, 3.1, z+1, TRIM)
    for sign in (-1, 1):
        cheek(m, [(29.6, FLOOR+.75), (31.3, FLOOR+.75), (33.9, 1.75), (34.5, 1.75)],
              -.3+sign*1.8, .5, along_x=True)


def cheek(m, profile, across, width, along_x=False, base=-3):
    """Solid stair wall with a raking coping. Each profile point is (run, z)."""
    def p(r, side, z):
        v = across+side*width/2
        return (r, v, z) if along_x else (v, r, z)
    def face(*q):
        m.quad(*(q if along_x else q[::-1]), TRIM)
    for (a, za), (b, zb) in zip(profile, profile[1:]):
        face(p(a, -1, za), p(b, -1, zb), p(b, 1, zb), p(a, 1, za))
        face(p(a, -1, base), p(b, -1, base), p(b, -1, zb), p(a, -1, za))
        face(p(b, 1, base), p(a, 1, base), p(a, 1, za), p(b, 1, zb))
    b, z = profile[-1]
    face(p(b, -1, base), p(b, 1, base), p(b, 1, z), p(b, -1, z))


def pavilion(m):
    y, back = 10.5, 6.7
    bay, r, spring, crown = 2.85, 1.3, 6.3, 7.85
    edge = 1.5*bay
    # The loggia is a real recess with a floor, side walls and ceiling.
    m.box(0, (back-12)/2, -3, 16.4, back+12, 13.25, STONE, top=ROOF)
    m.box(0, (y+back)/2, -3, 2*edge, y-back, FLOOR+3, "c9aaa0", bottom=False)
    for k in (-1, 1):
        m.box(k*(edge+8.2)/2, (y+back)/2, -3, 8.2-edge, y-back, 13.25, STONE, top=ROOF)
    m.box(0, (y+back)/2, crown, 2*edge, y-back, 10.25-crown, STONE, top=ROOF)
    face = m.wall((8.2, y), (-8.2, y))
    n = 12 if m.detail else 5
    for i in range(3):
        c = 8.2+(i-1)*bay
        def arc(j, rad=r, out=0):
            a = pi*j/n
            return face.pt(c+rad*cos(a), spring+rad*sin(a), out)
        for j in range(n):
            a, b = arc(j), arc(j+1)
            s0, s1 = (c+r*cos(pi*q/n) for q in (j, j+1))
            m.quad(b, a, face.pt(s0, crown), face.pt(s1, crown), STONE)
            m.quad(a, b, arc(j+1, r, -.5), arc(j, r, -.5), TRIM)
            if m.detail:
                m.quad(arc(j+1, r, .05), arc(j, r, .05), arc(j, r+.16, .05), arc(j+1, r+.16, .05), TRIM)
        for k in (-1, 1):
            face.panel(c+k*(r+bay/2)/2, spring, bay/2-r, crown-spring, STONE, 0)
    for x in (-bay/2, bay/2):
        col = 10 if m.detail else 6
        m.column(x, y-.27, FLOOR, .2, spring-FLOOR-.2, TRIM, col, .165, cap=False)
        m.box(x, y-.27, spring-.2, .5, .52, .2, TRIM)
        if m.detail:
            m.column(x, y-.27, FLOOR, .27, .16, TRIM, col)
            m.column(x, y-.27, spring-.62, .17, .42, WEATHERED, col, .3)
    inner = m.wall((edge, back), (-edge, back))
    inner.panel(edge, FLOOR, 2*edge, crown-FLOOR, "dcc4a0", .02)
    for i in range(3):
        s = edge+(i-1)*bay
        inner.panel(s, FLOOR, 1.75, 3.0, TRIM, .04)
        inner.panel(s, FLOOR, 1.45, 2.8, "50392d", .08)
        for u in (-.34, .34):
            inner.panel(s+u, FLOOR+.4, .42, 1.45, LIT if i == 1 else DARK, .11)
        inner.panel(s, FLOOR+2.12, 1.2, .5, LIT, .11)
        if m.detail and i != 1:
            roundel(inner, s, 6.35, .36, "b3644a", TRIM, .06, .1, 12)
    # One central iron lantern, as in the photographs.
    m.light(0, 8.6, 5.5, 6.5, "ffd79a", True)
    if m.detail:
        m.column(0, 8.6, 5.15, .13, .62, IRON, 6, .24)
        m.column(0, 8.6, 5.77, .26, .25, IRON, 6, .04)
        m.box(0, 8.6, 6.02, .05, .05, crown-6.02, IRON)
        for i in range(4):
            roundel(face, 8.2+(i-1.5)*bay, 7.62, .27, WEATHERED, TRIM, .06, .08, 12)
    for k in (-1, 1):
        s = 8.2+k*6.2
        face.panel(s, 3.45, 1.02, 2.15, TRIM, .05)
        face.panel(s, 3.55, .8, 1.95, DARK, .08)
        if m.detail:
            for u in (-.2, 0, .2):
                face.panel(s+u, 3.5, .045, 2.1, IRON, .16)
            for z in (3.5, 4.2, 4.9, 5.55):
                face.panel(s, z, .92, .05, IRON, .17)
    # The belt returns on each pier but leaves the arcade open.
    courses(m, face, 1, 1, belt=False)
    for s in ((8.2-edge)/2, 16.4-(8.2-edge)/2):
        face.box(s, FLOOR+.18, 8.2-edge, .08, .2, TRIM, .04)
    for x in (-8.2, 8.2):
        side = m.wall((x, 9.85), (x, y)) if x > 0 else m.wall((x, y), (x, 9.85))
        side.box(side.length/2, CORNICE-.17, side.length, .44, .17, WEATHERED, .22)
    # Stepped front parapet, blank name panel and scrolled shoulders.
    m.box(0, y-.3, 10.25, 16.4, .6, .5, STONE, top=TRIM)
    m.box(0, y-.3, 10.75, 9.8, .6, .65, STONE, top=TRIM)
    face.panel(8.2, 9.5, 6.3, 1.05, WEATHERED, .03)
    face.panel(8.2, 9.59, 6.1, .87, TRIM, .05)
    if m.detail:
        for k in (-1, 1):
            for x, r0, z in ((5.08, .19, 11.12), (5.62, .13, 10.87)):
                m.beam((k*x, y-.55, z), (k*x, y+.03, z), r0, TRIM, 8)
            m.box(k*5.3, y-.3, 10.75, .8, .4, .16, TRIM)
    for x in (-7.99, 7.99):
        m.box(x, -.75, 10.25, .42, 21.3, .5, STONE, top=TRIM)
    m.box(0, -11.79, 10.25, 15.56, .42, .5, STONE, top=TRIM)
    # Bookstack: six vertical bays and four storeys of narrow windows.
    stacks = m.wall((-8.2, -12), (8.2, -12))
    for i in range(6):
        s = 8.2+(i-2.5)*2.42
        stacks.panel(s, 1.15, 1.1, 7.95, "c9bea9", .03)
        for j in range(4):
            stacks.panel(s, 1.3+1.98*j, .92, 1.5, LIT if (i, j) in ((1, 2), (4, 1), (4, 3)) else DARK, .06)
            if m.detail:
                stacks.panel(s, 1.3+1.98*j, .05, 1.5, IRON, .08)
    if m.detail:
        for i in range(7):
            stacks.box(8.2+(i-3)*2.42, 1.15, .62, .16, 8.3, TRIM, .08)
    stacks.box(8.2, 9.7, 16.4, .16, .2, TRIM, .08)
    # Small penthouses sit where the laser survey records them.
    for x, y0, w, d, top in ((-5.55, -4.85, 3.7, 2.5, 11.75), (0, -1, 2.2, 2.4, 11.85),
                             (5.4, -8.6, 1.8, 1.6, 11.9), (1.1, -8, .8, .8, 11.35)):
        m.box(x, y0, 10.25, w, d, top-10.25, "cbc7bd", top="dad7cf")
        if m.detail and w > 1:
            for f in m.walls(rectangle(x, y0, w, d)):
                f.panel(f.length/2, 10.6, f.length*.6, .6, "8d918d", .04)


def stairs(m):
    def flight(top, bottom, y0, y1, half, n, tint):
        n = n if m.detail else 3
        for j in range(n):
            z = top+(bottom-top)*(j+1)/(n+1)
            m.box(0, y0+(y1-y0)*(j+.5)/n, -3, 2*half, (y1-y0)/n, z+3, tint)
    flight(FLOOR, .8, 10.5, 13.4, 4.7, 9, "c9aaa0")
    m.box(0, 14.1, -3, 10.6, 1.4, 3.8, TRIM)
    flight(.8, -.68, 14.8, 17.4, 4.1, 8, "cdb09b")
    # Below the sidewalk the smoothed map grade leaves room for a few treads.
    flight(-.42, -1.0, 20.3, 22.4, 5, 4, TRIM)
    for k in (-1, 1):
        cheek(m, [(10.5, 2.5), (11.0, 2.45), (13.5, 1.1), (13.9, 1.1)], k*4.98, .55)
        cheek(m, [(14.5, 1.55), (15.2, 1.5), (17.2, .2), (17.7, .2)], k*4.55, .9)
        cheek(m, [(20.2, -.2), (22.3, -.65), (22.7, -.65)], k*5.3, .6)
        if m.detail:
            m.lathe(k*5.9, 14.1, [(.32, .9), (.19, 1.24), (.52, 1.55), (.6, 1.7), (0, 1.62)], "dccbab", 10)
    if m.detail:
        for ys, zs in (((10.7, 13.4), (3.3, 1.75)), ((14.8, 17.3), (1.75, .4))):
            m.beam((0, ys[0], zs[0]), (0, ys[1], zs[1]), .03, IRON, 5)
            for y, z in zip(ys, zs):
                m.beam((0, y, z-1), (0, y, z), .028, IRON, 4)


def grounds(m):
    """Raised lawn and grassy banks. Edges tuck under the existing sidewalks."""
    def sheet(rows, tint):
        for low, high in zip(rows, rows[1:]):
            for a, b, c, d in zip(low, low[1:], high[1:], high):
                m.quad(a, b, c, d, tint)
    def lawn(xs, inner, foot):
        sheet([[(x, 9.7, z+.12) for x, z in zip(xs, inner)],
               [(x, 14.4, z) for x, z in zip(xs, inner)],
               [(x, 17.4, z) for x, z in zip(xs, foot)]], GRASS)
    lawn([-36, -32, -24, -16, -8, -4.8], [.3, .55, .85, .95, 1, 1], [-2.4, -2.15, -1.55, -.95, -.85, -.8])
    lawn([4.8, 8, 16, 24, 32, 39.8], [1, 1, 1.05, 1.1, 1.1, .95], [-.75, -.7, -.6, -.25, .05, .35])
    # Guadalupe side, stopping short of the paved court and its stairwells.
    sheet([[(29.4, 3.1, .5), (34, 3.1, .5), (39.8, 3.1, .6)],
           [(29.4, 3.8, 1.25), (34, 3.8, 1.2), (39.8, 3.8, 1.02)],
           [(29.4, 9.7, 1.22), (34, 9.7, 1.2), (39.8, 9.7, 1.07)]], GRASS)
    # San Antonio side, falling west.
    sheet([[(-40.5, y, z) for y, z in ((-10.8, -1.3), (0, -1.8), (9.7, -2.3), (14.4, -2.6), (17.4, -2.9))],
           [(-36, y, z) for y, z in ((-10.8, -.4), (0, .45), (9.7, .42), (14.4, .3), (17.4, -2.4))],
           [(-29.4, y, z) for y, z in ((-10.8, .1), (0, .75), (9.7, .75), (14.4, .6), (17.4, -2.0))]][::-1], GRASS)
    with m.drape():
        for a, b in ((-40, -5.7), (5.7, 37)):
            m.quad((a, 20.55, .2), (b, 20.2, .2), (b, 22.7, .2), (a, 22.7, .2), IVY)
    for x, y, h in ((-7.4, 12.6, 4.6), (-8.1, 15.6, 4.9), (7.4, 12.6, 4.8), (8.2, 15.6, 4.5)):
        m.tree(x, y, .65, h, "blossom")
    if m.detail:
        for i, x in enumerate((9.7, 12.6, 13.9, 18.9, 22.1, 27.9)):
            for k in (-1, 1):
                if i % 3 != 1 or k > 0:
                    shrub(m, k*(x+.35*k), 10.95+.2*(i % 2), .85+.03*i*k, .5+.13*((i*2+k) % 3),
                          ("6f9553", "829f5c", "5f8a50")[(i+k) % 3], 7)


def build(m):
    for k in (-1, 1):
        wing(m, k)
    pavilion(m)
    stairs(m)
    grounds(m)
