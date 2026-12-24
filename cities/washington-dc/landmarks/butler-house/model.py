"""The House at 1229, the 1901 Butler House at 19th and N Streets.

A painted brick house one room deep, turned sideways to 19th Street, with a
canted N Street end, a slate mansard and a low sun porch on the garden side.
"""
from math import cos, pi, sin
from art import glass, metal, shingle, warm, along, edges

PLACE = dict(
    name="The House at 1229",
    at=[-77.0432246, 38.9070379],
    angle=0,
    group="landmark",
    order=140,
    detail=62,
    # Representative point of the survey house, clear of the storage building
    # to the south and the office block that shares the east wall.
    replace=[[-.6, -.8, 6.4, 20]],
    view=[-1.0, .6, 6.2, 19.85, 57, 143],
)

wall = plain = "e6decc"
trim = "f3efe4"
shade = "c9bda7"
slate = shingle("6d7279")
flat = "55585b"
dark = glass("39434a")
dim = glass("4a5358")
room = warm("5a5146")

BELT, SILL, EAVE, FLAT = 1.85, 6.7, 10.95, 13.7

# Wall line, counterclockwise. The survey records the eaves, so the walls sit
# about 0.45 m inside it. The last edge is the party wall.
NORTH, JOG = 14.65, 11.8
WALLS = [(4.93, JOG), (2.7, JOG), (2.5, 12.9), (1., NORTH), (-2.3, NORTH), (-3.9, 12.75),
         (-3.9, .42), (-5.08, .42), (-5.08, -5.15), (-3.9, -5.15), (-3.9, -12.15), (4.42, -12.15)]


def outset(ring, d):
    """Move each edge out by d. The party wall edge stays where it is."""
    out = []
    n = len(ring)
    for i in range(n):
        (px, py), (x, y), (qx, qy) = ring[i-1], ring[i], ring[(i+1) % n]
        a, b = (x-px, y-py), (qx-x, qy-y)
        la, lb = (a[0]**2+a[1]**2)**.5, (b[0]**2+b[1]**2)**.5
        da, db = (0 if i == 0 else d), (0 if i == n-1 else d)
        n1, n2 = (a[1]/la, -a[0]/la), (b[1]/lb, -b[0]/lb)
        c1 = n1[0]*x+n1[1]*y+da
        c2 = n2[0]*x+n2[1]*y+db
        det = n1[0]*n2[1]-n1[1]*n2[0]
        out.append(((c1*n2[1]-c2*n1[1])/det, (n1[0]*c2-n2[0]*c1)/det))
    return out


def opening(w, s, z, width, h, rise, tint, out):
    """A rectangle with a segmental or half-round head."""
    if not rise:
        w.panel(s, z, width, h, tint, out)
        return
    n = 8 if w.model.detail and rise > .5 else 4 if w.model.detail else 3
    spring = z+h-rise
    w.panel(s, z, width, spring-z, tint, out)
    c = w.pt(s, spring, out)
    p = [w.pt(s+width/2*cos(pi*i/n), spring+rise*sin(pi*i/n), out) for i in range(n+1)]
    for a, b in zip(p, p[1:]):
        w.model.tri(c, a, b, tint)


def sash(w, s, z, width, h, fill, rise=.14, cols=3, rows=4, frame=.12, key=True, out=.03):
    """White-framed multipane window with a sill and keystone."""
    m = w.model
    if m.detail:
        opening(w, s, z-.05, width+2*frame, h+.05+frame, rise and rise+frame*.4, trim, out)
    opening(w, s, z, width, h, rise, fill, out+.03)
    if not m.detail:
        return
    for i in range(1, cols):
        w.panel(s+width*(i/cols-.5), z, .035, h-rise*.4, trim, out+.05)
    for i in range(1, rows):
        w.panel(s, z+(h-rise)*i/rows, width, .075 if 2*i == rows else .035, trim, out+.055)
    w.box(s, z-.17, width+.42, .2, .13, trim, .08)
    if key:
        w.box(s, z+h+.02, .2, .14, .27, trim, .08)


def gable(w, s, z, width, rise, front, back, face, roof):
    """Triangular pediment with its roof running back into the slope."""
    m = w.model
    a, b, c = (w.pt(s-width/2, z, front), w.pt(s+width/2, z, front), w.pt(s, z+rise, front))
    d, e, f = (w.pt(s-width/2, z, back), w.pt(s+width/2, z, back), w.pt(s, z+rise, back))
    m.tri(a, b, c, face)
    m.quad(b, e, f, c, roof)
    m.quad(d, a, c, f, roof)
    if m.detail:
        for p, q in ((a, c), (c, b)):
            m.beam(p, q, .09, trim, 4)


def dormer(m, a, b, z, width, fill, *, h=1.45, back=-2.6, pair=False, rise=.6):
    """White timber dormer standing on the slope, faced along the line a-b."""
    w = m.wall(a, b)
    s = w.length/2
    w.box(s, z, width, -back, h, trim, back/2)
    if pair:
        for t in (-.42, .42):
            sash(w, s+t, z+.2, .62, 1.1, fill, 0, 2, 3, .05, False)
    else:
        sash(w, s, z+.2, width*.5, h-.33, fill, width*.2, 2, 3, .06, False)
    gable(w, s, z+h, width+.36, rise, .16, back, trim, slate)


def tripartite(w, s, z, fill):
    """The broad main-floor window under a blind segmental arch."""
    m = w.model
    opening(w, s, z-.05, 2.95, 3.45, .8, trim, .03)
    if m.detail:
        opening(w, s, z+2.5, 2.5, .72, .55, plain, .08)
    for t, wide, tint in ((-.93, .62, dark), (0, 1.02, fill), (.93, .62, dark)):
        w.panel(s+t, z+.05, wide, 1.62, tint, .07)
        w.panel(s+t, z+1.78, wide, .56, dark, .07)
        if m.detail:
            for k in (1, 2):
                w.panel(s+t+wide*(k/3-.5), z+.05, .03, 2.29, trim, .09)
            for k in (.55, 1.1):
                w.panel(s+t, z+k, wide, .03, trim, .095)
    if m.detail:
        w.box(s, z-.2, 3.3, .26, .16, trim, .1)
        w.box(s, z+3.38, .28, .18, .4, trim, .09)


def chimney(m, x, y, z, w, d, top, pots=0):
    m.box(x, y, z, w, d, top-z-.75, wall, top=False, bottom=False)
    if m.detail:
        for k, grow in enumerate((.12, .24, .36)):
            m.box(x, y, top-.75+.17*k, w+grow, d+grow, .17, trim)
        m.box(x, y, top-.24, w+.2, d+.2, .24, trim, top=flat)
        for j in range(pots):
            m.column(x, y+(j-(pots-1)/2)*.52, top, .17, .38, "5b5049", 8)
    else:
        m.box(x, y, top-.75, w+.28, d+.28, .75, trim, top=flat, bottom=False)


def entrance(m, w, s):
    """Bowed portico, balustrade and the tall arched stair window."""
    n = 10 if m.detail else 5
    def bow(r, d):
        return [w.xy(s+r*cos(pi+pi*i/n), d*sin(pi*i/n)) for i in range(n+1)]
    body, lip = bow(1.8, 1.15), bow(2.12, 1.45)
    m.prism(body, -1, 3.75, trim, cap=False)
    m.prism(lip, 3.75, 4.25, trim, "b8b4a9", bottom=True)
    # Door on a flat frontispiece, with sidelights on the returns.
    w.box(s, -.3, 1.95, .3, 3.9, trim, 1.12)
    opening(w, s, .12, 1.3, 2.05, 0, room, 1.3)
    opening(w, s, 2.32, 1.3, .68, .62, room, 1.3)
    if m.detail:
        for k in (-.65, -.33, 0, .33, .65):
            w.panel(s+k, .12, .07 if k else .11, 2.05, trim, 1.32)
        for k in range(1, 5):
            w.panel(s, .12+.41*k, 1.3, .05, trim, 1.325)
        for a in (.25, .5, .75):
            m.beam(w.pt(s, 2.38, 1.32), w.pt(s+.62*cos(pi*a), 2.38+.6*sin(pi*a), 1.32), .02, trim, 4)
        for i in (1, n-2):
            v = m.wall(body[i], body[i+1])
            v.panel(v.length/2, .95, v.length*.6, 1.75, dark, .03)
        for t in (-1.02, 1.02):
            m.column(*w.xy(s+t, 1.38), -.3, .13, 3.95, trim, 8)
        for i in range(17):
            a = pi*i/16
            m.column(*w.xy(s-2*cos(a), 1.33*sin(a)), 4.25, .075, .72, trim, 5, cap=False)
    top = bow(2.1, 1.43)
    inner = bow(1.9, 1.23)
    if m.detail:
        for i in range(n):
            m.quad((*top[i], 4.97), (*top[i+1], 4.97), (*top[i+1], 5.13), (*top[i], 5.13), trim)
            m.quad((*inner[i+1], 4.97), (*inner[i], 4.97), (*inner[i], 5.13), (*inner[i+1], 5.13), trim)
            m.quad((*top[i], 5.13), (*top[i+1], 5.13), (*inner[i+1], 5.13), (*inner[i], 5.13), trim)
    else:
        for a, b in zip(top, top[1:]):
            m.quad((*a, 4.25), (*b, 4.25), (*b, 5.13), (*a, 5.13), trim)
    # Stair window: glazed doors, a small pediment, and a half-round fanlight.
    opening(w, s, 4.25, 3.2, 5.75, 1.6, trim, .04)
    for t, wide, tint in ((-.98, .62, room), (0, 1.05, room), (.98, .62, dim)):
        w.panel(s+t, 4.6, wide, 2.15, tint, .08)
        if m.detail:
            for k in (1, 2):
                w.panel(s+t+wide*(k/3-.5), 4.6, .035, 2.15, trim, .1)
            for k in (.55, 1.1, 1.62):
                w.panel(s+t, 4.6+k, wide, .035, trim, .105)
    opening(w, s, 8.3, 2.6, 1.3, 1.3, dim, .08)
    if m.detail:
        w.box(s, 6.95, 2.95, .26, .18, trim, .12)
        a, b, c = w.pt(s-1.05, 7.15, .15), w.pt(s+1.05, 7.15, .15), w.pt(s, 7.8, .15)
        m.tri(a, b, c, shade)
        for p, q in ((a, c), (c, b)):
            m.beam(p, q, .07, trim, 4)
        opening(w, s, 8.3, 1.15, .58, .58, trim, .095)
        opening(w, s, 8.3, 1., .5, .5, dim, .105)
        for k in range(1, 6):
            a = pi*k/6
            m.beam(w.pt(s+.56*cos(a), 8.3+.56*sin(a), .1), w.pt(s+1.3*cos(a), 8.3+1.3*sin(a), .1), .025, trim, 4)
        w.box(s, 9.95, .3, .2, .5, trim, .1)


def porch(m):
    """Low sun porch facing the garden, under a shallow slate hip."""
    ring = [(-1.55, -12.15), (-1.55, -15.05), (-.95, -15.65), (3.2, -15.65), (3.65, -15.3), (3.65, -12.15)]
    eave = [(-1.86, -12.15), (-1.86, -15.21), (-1.1, -15.96), (3.32, -16), (3.95, -15.5), (3.95, -12.15)]
    m.prism(ring, -1, 5.05, trim, cap=False)
    m.prism(eave, 5.05, 5.3, trim, slate, bottom=True)
    ridge = [(-.2, -12.17), (-.2, -13.), (.1, -13.3), (2.3, -13.3), (2.6, -13.), (2.6, -12.17)]
    m.prism(eave, 5.3, 6.4, slate, slate, roof=ridge)
    for i, w in enumerate(m.walls(ring)[:5]):
        w.panel(w.length/2, -1, w.length, 3.4, wall, .025)
        n = {0: 4, 1: 1, 2: 5, 3: 0, 4: 3}[i]
        for j in range(n):
            step = (w.length-.3)/n
            fill = room if (i, j) in ((0, 1), (0, 2), (2, 3)) else dark
            w.panel(.15+step*(j+.5), 2.85, step-.16, 1.85, fill, .05)
            if m.detail:
                w.panel(.15+step*(j+.5), 4.1, step-.16, .06, trim, .07)
        if m.detail and w.length > 1:
            w.box(w.length/2, 2.4, w.length, .16, .14, trim, .06)
    # Garden wall that ties the house to the storage building on the lot line.
    a, b = (-1.72, -16.), (-2.3, -20.9)
    w = m.wall(a, b)
    w.box(w.length/2, -1, w.length, .3, 3.3, wall)
    w.box(w.length/2, 2.3, w.length+.02, .44, .14, trim)
    if m.detail:
        for j in range(4):
            w.panel(w.length*(j+.5)/4, .7, .85, 1.05, shade, .165)


def roof(m):
    eave = outset(WALLS, .45)
    m.prism(outset(WALLS, .1), EAVE-.62, EAVE-.3, trim, cap=False)
    m.prism(eave, EAVE-.3, EAVE, trim, "8d8f8e", bottom=True)
    # The mansard starts behind the canted bay, which keeps its own flat deck.
    low = [(4.94, 12.15), (-4.2, 12.15), (-4.2, -12.45), (4.42, -12.45)]
    high = [(4.88, 9.3), (.1, 9.3), (.1, -7.7), (4.53, -7.7)]
    m.prism(low, EAVE, FLAT, slate, flat, roof=high)
    for a, b in list(edges(high))[:3]:
        w = m.wall(a, b)
        w.box(w.length/2, FLAT-.05, w.length+.22, .24, .3, trim)
    # Stair head against the party wall and rows of condensers.
    m.box(2.95, 1., FLAT, 3.3, 2.15, 1.75, trim, top="d9d8d1", bottom=False)
    for j in range(4 if m.detail else 0):
        m.box(1.9, 7.6-1.25*j, FLAT, .85, .85, .8, "b6babb")
        m.column(1.9, 7.6-1.25*j, FLAT+.8, .33, .05, "4c5355", 8)
        m.box(3.7, 7.8-1.35*j, FLAT, .75, .75, .7, "a9aeb0")
    if m.detail:
        for x in (2.5, 4.):
            m.box(x, -4.9, FLAT, .85, .85, .8, "b6babb")
            m.column(x, -4.9, FLAT+.8, .33, .05, "4c5355", 8)
        m.box(2.4, -2.1, FLAT, .8, 2.6, .5, "9ba0a2")
        # Railed deck above the canted bay.
        path = [(2.4, 12.4), (2.4, 12.95), (.95, 14.6), (-2.25, 14.6), (-3.75, 12.9), (-3.75, 12.4)]
        iron = metal("343a3c")
        for h in (.5, .95):
            m.rail([(*p, EAVE+h) for p in path], .025, iron, 4)
        for a, b in zip(path, path[1:]):
            for t in (0, .5):
                x, y = along(a, b, t)
                m.beam((x, y, EAVE), (x, y, EAVE+.95), .025, iron, 4)
        # Brackets under the eaves.
        for i, w in enumerate(m.walls(WALLS)[:-1]):
            n = round(w.length/.62)
            for j in range(n if w.length > 1 else 0):
                w.box(w.length*(j+.5)/n, EAVE-.45, .15, .3, .15, trim, .25)


def build(m):
    m.prism(WALLS, -1, EAVE-.3, wall, cap=False)
    roof(m)
    w = m.walls(WALLS)
    # Continuous belts mark the raised basement and the bedroom floor.
    for i, side in enumerate(w[:-1]):
        for z, h in ((BELT, .16), (SILL, .13)):
            if m.detail:
                side.panel(side.length/2, z, side.length, h, trim if z == BELT else shade, .02)

    # N Street end: a window on each cant and a pair on the flat.
    for i, stops in ((0, [1.1]), (2, [1.15]), (3, [.85, 2.45]), (4, [1.25])):
        for j, s in enumerate(stops):
            sash(w[i], s, 2.65, .84, 2.75, room if (i, j) == (3, 0) else dark)
            sash(w[i], s, 7.55, .84, 1.95, room if i == 4 else dim)
            sash(w[i], s, .45, .84, 1.05, dark, 0, 3, 2, .08, False)

    # 19th Street, north part. Distances run south from the canted corner.
    west = w[5]
    for s, lower, upper in ((1.15, dark, dim), (5.55, room, dark)):
        sash(west, s, 2.65, .86, 2.75, lower)
        sash(west, s, 7.55, .86, 1.95, upper)
        sash(west, s, .4, .86, 1.15, dark, 0, 3, 2, .08, False)
    west.box(3.75, -1, 2.15, .36, EAVE+.68, wall, .18)
    if m.detail:
        for t in (-.6, -.2, .2, .6):
            west.panel(3.75+t, 7.2, .15, 2.4, shade, .375)
        # Round basement light at the foot of the chimney breast.
        for r, tint, d in ((.62, trim, .38), (.42, dark, .4)):
            p = [west.pt(3.75+r*cos(pi*i/8), 1+r*sin(pi*i/8), d) for i in range(17)]
            for a, b in zip(p, p[1:]):
                m.tri(west.pt(3.75, 1, d), a, b, tint)
    entrance(m, west, 9.55)

    # Pedimented pavilion.
    mid = w[7]
    c = mid.length/2
    tripartite(mid, c, 2.95, room)
    for t, fill in ((-1., dim), (1., room)):
        sash(mid, c+t, 7.55, .86, 1.95, fill)
        sash(mid, c+t, .4, .9, 1.1, dark, 0, 3, 2, .08, False)
    gable(mid, c, EAVE, mid.length+.7, 1.35, .42, -2., trim, slate)
    if m.detail:
        # A plain raised oval stands in for the carved ornament.
        for j in range(10):
            p, q = (mid.pt(c+.62*cos(pi*k/5), EAVE+.5+.3*sin(pi*k/5), .47) for k in (j, j+1))
            m.tri(mid.pt(c, EAVE+.5, .5), p, q, shade)

    # South part, with three bedroom windows over one broad window.
    south = w[9]
    tripartite(south, 3.35, 2.95, dark)
    for s, fill in ((1.05, dark), (3.35, dim), (5.5, room)):
        sash(south, s, 7.55, .86, 1.95, fill)
        sash(south, s, .4, .9, 1.1, dark, 0, 3, 2, .08, False)
    # Garden end above the porch.
    for s, fill in ((1.5, dark), (6.6, dim)):
        sash(w[10], s, 7.55, .86, 1.95, fill)

    # Chimneys and dormers.
    chimney(m, -3.35, 9., EAVE-.1, 1.05, 2., 16., 2)
    chimney(m, -.75, -9.85, 11.6, 1.65, .8, 15.7)
    for y, fill in ((10.45, dark), (7.5, dim)):
        dormer(m, (-3.45, y+.5), (-3.45, y-.5), 11.25, 1.05, fill, h=1.35, back=-1.9, rise=.45)
    dormer(m, (-3.55, -1.3), (-3.55, -3.4), 11.5, 2.15, room, h=1.65, back=-3.2, pair=True, rise=1.)
    dormer(m, (-3.5, -7.8), (-3.5, -9.2), 11.25, 1.4, dark, h=1.6, back=-2.9)
    for x, fill in ((-.65, dark), (2.15, dim)):
        dormer(m, (x+.6, 11.5), (x-.6, 11.5), 11.2, 1.25, fill, h=1.5, back=-2.5)
    porch(m)
