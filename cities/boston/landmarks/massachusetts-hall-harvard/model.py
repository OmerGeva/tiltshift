"""Massachusetts Hall, 1718-1720. Brick gambrel, six chimneys and a gable clock.

Local +x runs along the ridge toward the Yard, +y faces Harvard Hall. Plan and
roof levels come from laser returns. Window sizes and trim are drawn by eye.
"""
from art import brass, brick, glass, lit, metal, rectangle, shingle, standing_seam, warm
from details import pediment

PLACE = dict(name="Massachusetts Hall", group="civic", at=[-71.11828703, 42.37444030],
             angle=-13, view=[0, 0, 6.5, 19.4, 47, 136], replace=[[0, 0, 24, 9]], detail=46)

BRICK = brick("a05646")
BELT = "8d4539"
HEADER = "b4634d"
CAP = "7b4a40"
WHITE = "f1eadb"
SHADE = "d9d2c3"
SLATE = shingle("6f7078")
COPPER = standing_seam("8caa9d")
LEAD = metal("66757c")
GLASS = glass("46525e")
LIT = warm("57595a")
DOOR = "2f4a40"
GRANITE = "b3aea4"
GOLD = brass("e8b95a")

L, W = 15.4, 6.4            # half length and half depth of the brick walls
EAVE = 8.88
SLOPE = [(6.78, EAVE), (6.0, 9.55), (3.5, 12.45)]
RIDGE = 13.72
BAYS = [-12.45, -10.1, -7.6, -5.1, -2.87, -.95, .95, 2.87, 5.1, 7.6, 10.1, 12.45]
DORMERS = [-12.45, -10.1, -7.6, -5.1, -2.83, 0, 2.9, 5.1, 7.65, 10.15, 12.45]
STOREYS = [(1.0, 1.82), (3.68, 1.88), (6.42, 1.6)]
GABLE = [-4.4, -1.47, 1.47, 4.4]


def face(m, points, normal, tint):
    """Fan a convex polygon so that it looks along the given direction."""
    a, b, c = points[:3]
    u = [q-p for p, q in zip(a, b)]
    v = [q-p for p, q in zip(a, c)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, normal)) < 0:
        points = points[::-1]
    for b, c in zip(points[1:], points[2:]):
        m.tri(points[0], b, c, tint)


def occupied(side, floor, bay):
    return (bay*5+floor*8+side*3) % 13 in (0, 6, 9)


def sash(w, s, z, width, h, on, across=4, down=6, arched=False, out=0):
    m = w.model
    pane = LIT if on else GLASS
    if not m.detail:
        w.panel(s, z-.1, width+.26, h+.2, WHITE, out+.05)
        w.panel(s, z, width, h, pane, out+.1)
        return
    w.box(s, z-.1, width+.26, .16, h+.2, WHITE, out)
    w.box(s, z-.17, width+.4, .3, .09, WHITE, out)
    w.panel(s, z, width, h, pane, out+.105)
    for i in range(1, across):
        w.panel(s+width*(i/across-.5), z, .036, h, WHITE, out+.13)
    for i in range(1, down):
        t = .075 if i*2 == down else .036
        w.panel(s, z+h*i/down-t/2, width, t, WHITE, out+.14)
    if arched:
        # A shallow relieving arch over each gable opening.
        half = width/2+.13
        top = z+h+.1
        curve = [(-half, 0), (-half*.5, .1), (half*.5, .1), (half, 0)]
        for (a, p), (b, q) in zip(curve, curve[1:]):
            m.quad(w.pt(s+a, top, .08), w.pt(s+b, top, .08),
                   w.pt(s+b, top+q, .08), w.pt(s+a, top+p, .08), WHITE)
            m.quad(w.pt(s+a, top+p, .045), w.pt(s+b, top+q, .045),
                   w.pt(s+b*1.05, top+q+.2, .045), w.pt(s+a*1.05, top+p+.2, .045), HEADER)


def door(w, s, floor, hood):
    z = floor
    w.box(s, z, 1.8, .24, 2.62, WHITE)
    w.panel(s, z+.02, 1.12, 2.02, DOOR, .15)
    w.panel(s, z+2.12, 1.12, .24, LIT, .15)
    if hood:
        w.box(s, z+2.62, 2.0, .4, .22, WHITE)
        w.box(s, z+2.84, 2.3, .74, .13, WHITE)
    if w.model.detail:
        for d in (-.27, .27):
            for a, h in ((.2, .68), (1.04, .8)):
                w.panel(s+d, z+a, .38, h, "3d5c50", .17)
        for i in range(1, 5):
            w.panel(s-.56+1.12*i/5, z+2.12, .035, .24, WHITE, .17)
    w.box(s, -.9, 2.2, 1.7, .9+z, GRANITE)
    w.box(s, -.9, 2.8, 2.5, .78+z, GRANITE)


def dormer(m, x, side, on):
    half, front, eave = .6, 5.6, 11.36
    def p(u, v, z): return (x+u, side*v, z)
    back = 6-2.5*(eave-9.55)/2.9
    face(m, [p(-half, front, 9.93), p(half, front, 9.93), p(half, front, eave), p(-half, front, eave)],
         (0, side, 0), WHITE)
    for s in (-1, 1):
        face(m, [p(s*half, front, 9.93), p(s*half, front, eave), p(s*half, back-.05, eave)], (s, 0, 0), SHADE)
        face(m, [p(s*.75, front+.16, eave), p(s*.75, back-.1, eave), p(0, 3.98, 11.86), p(0, 5.05, 11.86)],
             (s, 0, 1), SLATE)
    face(m, [p(-.75, front+.16, eave), p(.75, front+.16, eave), p(0, 5.05, 11.86)], (0, side, 1), SLATE)
    a, b = p(half*side, front, 0)[:2], p(-half*side, front, 0)[:2]
    w = m.wall(a, b)
    if m.detail:
        w.box(half, eave-.12, 1.48, .3, .12, WHITE)
    sash(w, half, 10.18, .76, 1.0, on, 3, 4)


def balustrade(m, side):
    y = side*3.32
    for a, b in ((-14.15, -.78), (.78, 14.15)):
        mid, width = (a+b)/2, b-a
        m.box(mid, y, 12.4, width, .22, .22, WHITE, bottom=False)
        m.box(mid, y, 13.26, width, .2, .12, WHITE)
        if not m.detail:
            m.box(mid, y, 12.62, width, .05, .64, SHADE, top=False, bottom=False)
            continue
        for i in range(4):
            m.box(a+.11+(width-.22)*i/3, y, 12.4, .22, .24, 1.02, WHITE, bottom=False)
        n = 48
        for i in range(n):
            if i % 16:
                m.box(a+width*i/n, y, 12.62, .09, .09, .64, WHITE, top=False, bottom=False)


def roof(m):
    for side in (-1, 1):
        for (v0, z0), (v1, z1) in zip(SLOPE, SLOPE[1:]):
            face(m, [(-L, side*v0, z0), (L, side*v0, z0), (L, side*v1, z1), (-L, side*v1, z1)],
                 (0, side, 1), SLATE)
        face(m, [(-L+.4, side*3.5, 12.45), (L-.4, side*3.5, 12.45), (L-.4, 0, RIDGE), (-L+.4, 0, RIDGE)],
             (0, side, 1), COPPER)
        m.box(0, side*6.58, 8.42, 2*L+.1, .38, .46, WHITE)        # wooden eaves cornice
        balustrade(m, side)
        for i, x in enumerate(DORMERS):
            dormer(m, x, side, occupied(side+3, 3, i))
        for end in (-1, 1):                                       # raked boards on the gables
            for (v0, z0), (v1, z1) in zip(SLOPE, SLOPE[1:]):
                x0, x1 = end*(L-.02), end*(L+.1)
                q = [(x1, side*v0, z0-.24), (x1, side*v0, z0+.06), (x1, side*v1, z1+.06), (x1, side*v1, z1-.24)]
                face(m, q, (end, 0, 0), WHITE)
                face(m, [q[1], q[2], (x0, side*v1, z1+.06), (x0, side*v0, z0+.06)], (0, side, 1), WHITE)
                face(m, [q[0], q[3], (x0, side*v1, z1-.24), (x0, side*v0, z0-.24)], (0, -side, -1), WHITE)


def chimney(m, x, y, width, depth, base, top):
    m.box(x, y, base, width, depth, top-base-.12, BRICK, bottom=False, top=False)
    m.box(x, y, top-.22, width+.12, depth+.12, .22, CAP)
    if m.detail:
        m.box(x, y, top, width-.4, depth-.4, .04, "3c3636", bottom=False)


def gable(m, end):
    """Brick end wall. The parapet joins a pair of chimneys flush with it."""
    x, back = end*L, end*(L-.42)
    face(m, [(x, -W, EAVE-.5), (x, W, EAVE-.5), (x, W, 9.2), (x, 6.0, 9.55), (x, 3.5, 12.45),
             (x, -3.5, 12.45), (x, -6.0, 9.55), (x, -W, 9.2)], (end, 0, 0), BRICK)
    m.box(end*(L-.21), 0, 12.45, .42, 3.92, 1.93, BRICK, bottom=False)
    m.box(end*(L-.21), 0, 14.38, .54, 3.92, .09, LEAD)
    for side in (-1, 1):
        y = side*2.72
        chimney(m, end*(L-.62), y, 1.04, 1.52, 12.2, 16.66)
        # Paired shafts leave a recessed channel on the outer face.
        m.box(end*(L-.05), y, 12.45, .1, 1.52, .55, BRICK, bottom=False)
        for d in (-.53, .53):
            m.box(end*(L-.05), y+d, 13, .1, .46, 3.44, BRICK, bottom=False)


def clock(w):
    """Wooden case on the west gable. Plain strokes replace the numerals."""
    m, s, z = w.model, w.length/2, 9.24
    w.box(s, 8.82, 3.5, .8, .42, WHITE)
    w.box(s, z, 2.96, .56, 2.4, WHITE)
    w.panel(s, z+.06, 2.36, 2.3, "46525f", .32)
    for d in (-1, 1):
        w.box(s+d*1.33, z, .34, .72, 2.4, WHITE)
    w.box(s, z+2.4, 3.2, .8, .26, WHITE)
    pediment(w, s, z+2.94, 3.44, .62, SHADE, WHITE, .42)
    for d in (-1, 1):                                             # sloping cover over the pediment
        a, b = w.pt(s+d*1.76, z+2.95, .5), w.pt(s, z+3.6, .5)
        c, e = w.pt(s, z+3.6, 0), w.pt(s+d*1.76, z+2.95, 0)
        face(m, [a, b, c, e], (0, 0, 1), LEAD)
    c = z+1.21
    if m.detail:
        w.clock(s, c, 1.08, .36, "46525f", GOLD, 2, 24)
    else:
        for r, tint in ((1.1, GOLD), (.99, "46525f")):
            ring = [w.pt(s+r*u, c+r*v, .36 if r > 1 else .4) for u, v in
                    ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707))]
            face(m, ring, (-1, 0, 0), tint)
        w.panel(s, c, .09, .72, GOLD, .44)
        w.panel(s+.25, c-.05, .5, .1, GOLD, .44)


def lantern(m, w, s, z):
    w.box(s, z+.62, .07, .6, .07, "2f3636", .3)
    x, y = w.xy(s, .55)
    m.column(x, y, z, .12, .42, lit("ffd9a0"), 6, .19)
    m.column(x, y, z+.42, .25, .24, "2f3636", 6, .03)
    m.light(x, y, z+.2, 5.5, "ffbf84", True)


def build(m):
    shell = rectangle(0, 0, 2*L, 2*W)
    m.prism(shell, -1.2, 8.42, BRICK, cap=False)
    south, east, north, west = m.walls(shell)
    roof(m)
    for end in (-1, 1):
        gable(m, end)
    for y in (-2.66, 2.66):
        chimney(m, .01, y, 1.5, 1.56, 12.3, 17.56)

    for k, w in enumerate((south, east, north, west)):
        w.box(w.length/2, -1.2, w.length+.16, .16, 1.72, BRICK)   # water table
        for z in (3.08, 5.88) if k % 2 == 0 else (3.08, 5.88, 8.42):
            w.box(w.length/2, z, w.length+.1, .16, .2, BELT)

    for k, w in ((0, south), (2, north)):
        for i, x in enumerate(BAYS):
            s = L+x if k == 0 else L-x
            for f, (z, h) in enumerate(STOREYS):
                narrow = i in (5, 6)
                if f == 0 and i in (2, 9):
                    door(w, s, .34, True)
                else:
                    sash(w, s, z, .58 if narrow else 1.06, h, occupied(k, f, i), 2 if narrow else 4)
        for x in (-14.75, 0, 14.75):
            w.box(L+x, .1, .12, .14, 8.2, LEAD, .1)
            if m.detail:
                w.box(L+x, 7.75, .34, .3, .42, LEAD, .14)

    for k, w in ((1, east), (3, west)):
        for i, y in enumerate(GABLE):
            for f, (z, h) in enumerate(STOREYS):
                if k == 1 and f == 0 and i == 2:
                    door(w, W+y, .3, False)
                else:
                    sash(w, W+y, z, 1.0, h, occupied(k, f, i), arched=True)
            if i in (0, 3):
                sash(w, W+y*.95, 9.36, .7, 1.1, occupied(k, 3, i), 4, 4)
            else:
                sash(w, W+y, 9.3, 1.0, 1.6, occupied(k, 3, i), arched=k == 1)
        if k == 1:
            w.box(W, 11.55, 7.3, .16, .16, BELT)
    clock(west)
    east.panel(W+5.62, 1.5, .5, 1.15, "373d3d", .06)               # blank tablet
    lantern(m, east, W+5.95, 2.95)

    # Lift enclosure and hatch visible above the copper roof.
    m.box(-11.4, .8, 13.2, 1.2, 1.3, 1.9, "6d7071", bottom=False)
    m.box(7.75, -1.85, 12.9, .75, .7, 1.12, "c9cdc8", bottom=False)
