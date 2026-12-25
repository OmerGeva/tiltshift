"""St. James the Greater, 125 Harrison Avenue. +X runs up the nave to the street front."""
from math import cos, sin, pi, hypot
from art import brick, ashlar, shingle, glass, warm, metal

PLACE = dict(name="St. James the Greater Church", group="civic", order=60,
             at=[-71.0621199, 42.3503277], angle=-21.1,
             view=[17, -1.5, 9, 19.6, 41, 318],
             # The church has two survey records. One is replaced whole. The other also
             # holds two medical buildings, so only the church plan is clipped from it.
             replace=[[0, 0, 6, 6]],
             buildingCut=[[(-27.5, -13), (-12.95, -13), (-12.95, 14.78), (-27.5, 14.78)],
                          [(-12.95, -13), (18.7, -13), (18.7, 12.15), (-12.95, 12.15)],
                          [(18.7, -13.85), (27.25, -13.85), (27.25, 12.85), (18.7, 12.85)]],
             detail=48)

BRICK = brick("a9594d")
DEEP = brick("91493f")
STONE = ashlar("e6e0d2")
TRIM = "ded8ca"
SHADE = "b9b3a6"
GRANITE = ashlar("b9b7b0")
ROOF = shingle("7f8785")
LEAD = metal("8b9291")
DOOR = "74272a"
TILE = "b99a78"
BLUE = "6a7f93"
DARK = glass("34434b")
GLOW = warm("8a6a4c")

FRONT, BACK = 26.75, -17.4
SOUTH, NORTH = -7.45, 6.9
MID = (SOUTH+NORTH)/2
EAVE, RIDGE = 20.4, 25.79
SLOPE = (RIDGE-EAVE)/(NORTH-MID)
APSE = [(-21.4, 5.9), (-24, 2.2), (-23.9, -2.3), (-21.1, -6)]


def up(m, *points, tint):
    """A roof plane, always facing the sky."""
    (a, b, _), (c, d, _), (e, f, _) = points[:3]
    if (c-a)*(f-b)-(d-b)*(e-a) < 0:
        points = points[::-1]
    for i in range(1, len(points)-1):
        m.tri(points[0], points[i], points[i+1], tint)


def band(w, s, z, r0, r1, tint, out, a0=0., a1=pi, n=10):
    """Part of a flat ring in the plane of a wall."""
    def p(i, r):
        a = a0+(a1-a0)*i/n
        return w.pt(s+r*cos(a), z+r*sin(a), out)
    for i in range(n):
        w.model.quad(p(i, r0), p(i, r1), p(i+1, r1), p(i+1, r0), tint)


def disc(w, s, z, r, tint, out, n=16):
    c = w.pt(s, z, out)
    for i in range(n):
        a, b = 2*pi*i/n, 2*pi*(i+1)/n
        w.model.tri(c, w.pt(s+r*cos(a), z+r*sin(a), out), w.pt(s+r*cos(b), z+r*sin(b), out), tint)


def opening(w, s, z, width, h, fill, border=.36):
    """Round-headed window with a pale surround, keystone and sill."""
    m, n = w.model, 10 if w.model.detail else 5
    w.arch(s, z, width+2*border, h+border, TRIM, .05, n)
    w.arch(s, z+.05, width, h-.05, fill, .1, n)
    if m.detail:
        w.panel(s, z+.05, .08, h-.1, SHADE, .13)
        w.panel(s, z+h-width/2-.05, width, .09, SHADE, .13)
        w.box(s, z+h-.08, .36, .3, border+.22, STONE, .12)
        w.box(s, z-.2, width+2*border+.2, .4, .24, STONE, .12)


def round_window(w, s, z, r, fill):
    n = 18 if w.model.detail else 10
    w.panel(s, z-r-.42, 2*r+.84, 2*r+.84, TRIM, .06)
    if w.model.detail:
        w.panel(s, z-r-.22, 2*r+.44, 2*r+.44, BLUE, .09)
    disc(w, s, z, r+.12, STONE, .12, n)
    disc(w, s, z, r-.16, fill, .16, n)
    if w.model.detail:
        w.panel(s, z-r+.16, .1, 2*r-.32, TRIM, .19)
        w.panel(s, z-.05, 2*r-.32, .1, TRIM, .19)


def modillions(w, z, step=.72, out=.24, margin=.2):
    if w.model.detail:
        n = max(1, round((w.length-2*margin)/step))
        for i in range(n):
            w.box(margin+(w.length-2*margin)*(i+.5)/n, z, .27, .46, .3, SHADE, out)


def pavilion_face(w, lit=()):
    """The same three storeys repeat on the street and flank of each corner block."""
    s, L = w.length/2, w.length
    opening(w, s, 3.75, 1.65, 4.05, GLOW if 0 in lit else DARK, .48)
    opening(w, s, 10.2, 1.25, 3.05, GLOW if 1 in lit else DARK)
    round_window(w, s, 16.95, 1.02, GLOW if 2 in lit else DARK)
    for x in (.48, L-.48):
        w.box(x, 2.3, .82, .3, 6.2, BRICK, .1)
        w.box(x, 9.75, .82, .3, 3.95, BRICK, .1)
        w.box(x, 7.8, .98, .44, .55, STONE, .15)
        w.box(x, 13.05, .98, .44, .5, STONE, .15)
    if w.model.detail:
        w.panel(s, 2.65, 2.2, .62, TRIM, .05)
        w.panel(s, 2.76, 1.95, .4, DEEP, .08)
        w.arch(s, .35, 1.35, 1.05, DARK, .3, 8)
        for x in (1.35, L-1.35):
            w.panel(x, 11.75, .85, .24, TRIM, .06)
            w.panel(x, 5.95, .85, .24, TRIM, .06)
        w.panel(s, 18.75, L-1.2, .16, DEEP, .05)


def pavilion(m, x0, x1, y0, y1, south):
    x, y, w, d = (x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0
    m.box(x, y, 0, w, d, EAVE, BRICK, top=False, bottom=False)
    for z, h, k, c in ((0, 2.15, .22, GRANITE), (8.65, .55, .16, STONE), (9.2, .4, .34, TRIM),
                       (13.8, .4, .16, STONE), (14.2, .38, .32, TRIM),
                       (19.35, .35, .12, STONE), (19.98, .42, .4, TRIM)):
        m.box(x, y, z, w+2*k, d+2*k, h, c, bottom=z > 0)
    street = m.wall((x1, y0), (x1, y1))
    flank = m.wall((x0, y0), (x1, y0)) if south else m.wall((x1, y1), (x0, y1))
    rear = m.wall((x0, y1), (x0, y0))
    pavilion_face(street, (2,) if south else (1,))
    pavilion_face(flank, () if south else (2,))
    for wall in (street, flank, rear):
        modillions(wall, 19.68)
    # Shallow roof climbs from the parapet into the main slope.
    outer, inner = (y0-.2, SOUTH+1.65) if south else (y1+.2, NORTH-1.65)
    low, high = 20.72, EAVE+1.65*SLOPE+.04
    a, b = x0-.2, x1+.2
    up(m, (a, outer, low), (b, outer, low), (b, inner, high), (a, inner, high), tint=ROOF)
    for px, flip in ((a, south), (b, not south)):
        p, q, r, s = (px, outer, EAVE), (px, inner, EAVE), (px, inner, high), (px, outer, low)
        m.quad(*((p, s, r, q) if flip else (p, q, r, s)), LEAD)
    ends = ((a, outer, EAVE), (b, outer, EAVE), (b, outer, low), (a, outer, low))
    m.quad(*(ends if south else (ends[1], ends[0], ends[3], ends[2])), LEAD)
    m.box(x+1, y+(-.3 if south else .3), 20.7, .85, 1.05, .72, LEAD)


def street_front(m):
    w = m.wall((FRONT, SOUTH), (FRONT, NORTH))
    s, L = w.length/2, w.length
    n = 14 if m.detail else 7
    w.box(s, 0, L, .5, 1.75, GRANITE, .02)
    for z, h, k, c in ((8.65, .55, .25, STONE), (9.2, .4, .48, TRIM),
                       (13.8, .4, .25, STONE), (14.2, .38, .46, TRIM)):
        w.box(s, z, L+.2, k*2, h, c, 0)
    # Three doors below traceried fanlights, divided by banded stone piers.
    w.panel(s, 1.75, L-.4, 6.9, STONE, .06)
    for i in (-1, 0, 1):
        x = s+i*4.35
        w.panel(x, 1.75, 2.95, 4.25, DOOR, .1)
        band(w, x, 6.35, 1.48, 1.98, TRIM, .2, n=n)
        band(w, x, 6.35, 0, 1.48, GLOW, .11, n=n)
        w.box(x, 6, 3, .36, .32, TRIM, .12)
        if m.detail:
            band(w, x, 6.35, 1.98, 2.1, BLUE, .19, n=n)
            w.box(x, 8.2, .42, .46, .48, STONE, .2)
            for a in (.15, .325, .5, .675, .85):
                disc(w, x+1.08*cos(pi*a), 6.42+1.02*sin(pi*a), .27, DARK, .16, 9)
            band(w, x, 6.35, .62, .74, TRIM, .15, n=10)
            for a in (.24, .41, .59, .76):
                p, q = (x+.7*cos(pi*a), 6.35+.7*sin(pi*a)), (x+1.45*cos(pi*a), 6.35+1.45*sin(pi*a))
                m.beam(w.pt(*p, .15), w.pt(*q, .15), .05, TRIM, 4)
            for j in range(4):
                u = x+(j-1.5)*.7
                w.panel(u, 4.55, .48, 1.1, "8d383a", .13)
                w.panel(u, 2.05, .48, 1.95, "61191e" if j in (1, 2) else "8d383a", .13)
            w.panel(x, 1.8, .05, 2.5, "3f1518", .15)
            w.panel(x, 4.3, 2.95, .13, "5a1c20", .15)
    for i in (-1.5, -.5, .5, 1.5):
        x = s+i*4.35
        w.box(x, 0, 1.28, 1.1, 3.05, GRANITE, .12)
        w.box(x, 3.05, 1.36, 1.2, .26, TRIM, .12)
        w.box(x, 3.31, .98, .72, 4.9, STONE, .12)
        w.box(x, 8.1, 1.25, .95, .56, TRIM, .12)
        if m.detail:
            for z in (4.05, 5.35, 6.65):
                w.box(x, z, 1.12, .88, .62, STONE, .12)
        # Brick pilasters of the middle storey stand over the piers.
        w.box(x, 9.6, .92, .36, 3.7, BRICK, .1)
        w.box(x, 13.2, 1.12, .54, .6, STONE, .13)
    # Statue niches are kept empty.
    for i in (-1, 0, 1):
        x = s+i*4.35
        w.arch(x, 9.75, 2.15, 3.6, TRIM, .08, n)
        w.arch(x, 10.15, 1.35, 2.75, "77726b", .13, n)
        if m.detail:
            w.arch(x+.12, 10.15, 1.02, 2.5, "96908a", .15, n)
            w.box(x, 9.9, 1.6, .6, .26, STONE, .2)
            w.box(x, 12.95, .34, .34, .72, STONE, .15)
            for q in (-1, 1):
                w.panel(x+q*1.37, 12, .56, .24, TRIM, .07)
    # Great lunette, with alternating brick and stone voussoirs.
    z = 14.6
    for i in range(13):
        a, b = pi*i/13, pi*(i+1)/13
        band(w, s, z, 4.3, 5.25, STONE if i % 3 == 0 else DEEP, .13, a, b, 2 if m.detail else 1)
    band(w, s, z, 0, 4.3, TRIM, .09, n=n)
    if m.detail:
        band(w, s, z, 3.95, 4.08, BLUE, .12, n=n)
    for a, b in ((.05, .29), (.71, .95)):
        band(w, s, z, 2.45, 3.75, TILE, .13, pi*a, pi*b, 5 if m.detail else 3)
    disc(w, s, z+2.12, 2.02, STONE, .2, 2*n)
    disc(w, s, z+2.12, 1.42, GLOW, .25, 2*n)
    if m.detail:
        band(w, s, z+2.12, 1.62, 1.74, SHADE, .24, 0, 2*pi, 28)
        for k in (-.47, .47):
            w.panel(s+k, z+.82, .13, 2.6, TRIM, .3)
            w.panel(s, z+2.05+k, 2.6, .13, TRIM, .31)
    # Gable, medallion and bracketed raking cornice.
    m.tri(w.pt(0, EAVE), w.pt(L, EAVE), w.pt(s, RIDGE-.1), BRICK)
    w.panel(s, 20.75, 11.6, .24, TRIM, .06)
    w.panel(s, 22.35, 4.5, .17, TRIM, .06)
    r = .86
    m.quad(*[w.pt(s+a*r*1.35, 22.43+b*r, .1) for a, b in ((-1, 0), (0, -1), (1, 0), (0, 1))], TRIM)
    if m.detail:
        disc(w, s, 22.43, .36, BLUE, .14, 12)
        disc(w, s, 22.43, .2, TRIM, .17, 10)
    run = hypot(s, RIDGE-EAVE)
    for sign in (-1, 1):
        a, b = (s+sign*(s+.35), EAVE+.02), (s, RIDGE+.2)
        lower, upper = ((a, b) if sign < 0 else (b, a))
        for drop, thick, out, c in ((.78, .4, .3, STONE), (.38, .4, .62, TRIM)):
            f = [w.pt(lower[0], lower[1]-drop, out), w.pt(upper[0], upper[1]-drop, out),
                 w.pt(upper[0], upper[1]-drop+thick, out), w.pt(lower[0], lower[1]-drop+thick, out)]
            k = [w.pt(q[0], q[1]-drop+t, .12) for q, t in ((lower, 0), (upper, 0), (upper, thick), (lower, thick))]
            m.quad(*f, c)
            m.quad(f[3], f[2], k[2], k[3], c)
            m.quad(k[0], k[1], f[1], f[0], c)
        if m.detail:
            count = round(run/.72)
            for i in range(1, count):
                t = i/count
                w.box(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t-.8, .27, .5, .36, SHADE, .3)
        # Short level returns finish the open base of the pediment.
        x = .75 if sign < 0 else L-.75
        w.box(x, 19.35, 1.6, .5, .35, STONE, 0)
        w.box(x, 19.98, 2, 1.1, .42, TRIM, .05)
        if m.detail:
            for q in (-.55, 0, .55):
                w.box(x+q, 19.68, .27, .5, .3, SHADE, .22)
    # Gable cross. Its height is estimated.
    x, y = w.xy(s, .1)
    m.box(x, y, RIDGE, .55, .55, .35, STONE)
    m.box(x, y, RIDGE+.35, .17, .17, 1.2, TRIM)
    m.box(x, y, RIDGE+.98, .17, .76, .17, TRIM)
    # Granite stair and iron handrails.
    steps = 6 if m.detail else 3
    for i in range(steps):
        t = 1.75*(steps-i)/steps
        depth = .75+1.95*(i+1)/steps
        w.box(s, 0, 13.1, depth, t, GRANITE, depth/2+.1)
    if m.detail:
        for i in (-1.42, -.58, -.42, .42, .58, 1.42):
            x = s+i*4.35
            low, high = w.pt(x, 1.05, 2.7), w.pt(x, 2.7, .95)
            m.beam(low, high, .035, "2e3234", 4)
            m.beam((*low[:2], .1), low, .035, "2e3234", 4)
            m.beam((*high[:2], 1.5), high, .035, "2e3234", 4)
    x, y = w.xy(s, 1.6)
    m.light(x, y, 2.2, 6.5, "ffbf84")


def flank(m, south):
    y, inside, top = (-12.5, SOUTH, 15.17) if south else (11.7, NORTH, 14.22)
    a, b = BACK, 19.3
    lower = m.wall((a, y), (b, y)) if south else m.wall((b, y), (a, y))
    upper = m.wall((a, inside), (b, inside)) if south else m.wall((b, inside), (a, inside))
    L = lower.length
    m.quad(lower.pt(0, 0), lower.pt(L, 0), lower.pt(L, 12.5), lower.pt(0, 12.5), BRICK)
    # End wall of the aisle, beside the choir.
    p = [(a, y, 0), (a, inside, 0), (a, inside, top), (a, y, 12.5)]
    m.quad(*(p[::-1] if south else p), BRICK)
    edge = y-.25 if south else y+.25
    up(m, (a-.2, edge, 12.55), (b, edge, 12.55), (b, inside, top), (a-.2, inside, top), tint=ROOF)
    lower.box(L/2, 0, L, .3, 1.7, GRANITE, .05)
    lower.box(L/2, 11.75, L, .3, .4, STONE, .05)
    lower.box(L/2, 12.12, L, .62, .42, TRIM, .02)
    upper.box(L/2, 19.4, L, .3, .4, STONE, .05)
    upper.box(L/2, 19.95, L, .7, .45, TRIM, .02)
    modillions(upper, 19.72, 1.05, .2)
    modillions(lower, 11.95, 1.05, .2)
    bays = 7
    for i in range(bays):
        s = L*(i+.5)/bays
        opening(lower, s, 4, 1.65, 5.6, DARK)
        opening(upper, s, 15.75, 1.75, 3, GLOW if i in ((1, 4) if south else (2, 5)) else DARK, .3)
    for i in range(1, bays):
        lower.box(L*i/bays, 1.7, .8, .5, 10.05, BRICK, .05)
        if m.detail:
            upper.box(L*i/bays, top, .62, .26, 19.4-top, BRICK, .03)
            lower.box(L*i/bays, 10.9, .96, .66, .4, STONE, .05)


def choir(m):
    # Low sacristy and passage wrap the five-sided apse.
    low = [(BACK, -12.7), (-13.1, 11.7), (-13.1, 14.55), (-26.15, 14.55), (-26.15, -12.7)]
    for a, b in zip(low[1:], low[2:]+low[:1]):
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, 8.6, BRICK, 0)
        w.box(w.length/2, 0, w.length, .24, 1.2, GRANITE, .04)
        w.box(w.length/2, 8.2, w.length+.2, .5, .42, TRIM, .02)
        if w.length > 20:
            for i in range(7):
                if i == 3:
                    w.panel(w.length/2, .1, 1.5, 2.7, DOOR, .18)
                else:
                    opening(w, w.length*(i+.5)/7, 3.2, 1.25, 3.4, GLOW if i == 5 else DARK, .24)
        elif w.length > 8 and b[1] < 0:
            for i in range(2):
                opening(w, w.length*(i+.5)/2, 3.2, 1.25, 3.4, DARK, .24)
    o = [(*p, 8.62) for p in ((BACK, -12.7), (-26.2, -12.7), (-26.2, 14.6), (-13.1, 14.6))]
    k = [(BACK, SOUTH, 11), (-21.1, -6, 11), (-23.9, -2.3, 11), (-24, 2.2, 11), (-21.4, 5.9, 11), (BACK, NORTH, 11)]
    p, q = (BACK, 11.7, 9.9), (-13.1, 11.7, 9.9)
    for f in ((o[0], k[0], k[1]), (o[0], k[1], o[1]), (o[1], k[1], k[2]), (o[1], k[2], k[3]),
              (o[1], k[3], o[2]), (o[2], k[3], k[4]), (o[2], k[4], p), (k[4], k[5], p),
              (o[2], p, q), (o[2], q, o[3])):
        up(m, *f, tint=ROOF)
    m.tri((-13.1, 11.7, 8.6), (-13.1, 14.6, 8.6), q, BRICK)
    ring = [(BACK, NORTH), *APSE, (BACK, SOUTH)]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        w.box(w.length/2, 19.4, w.length, .3, .4, STONE, .05)
        w.box(w.length/2, 19.95, w.length+.12, .7, .45, TRIM, .02)
        modillions(w, 19.72, 1.05, .2)
        if i in (1, 2, 3):
            opening(w, w.length/2, 14.2, 1.45, 3.9, DARK, .28)
    for x, y, a in ((-21.9, 5.35, -.24), (-21.4, -5.5, .4)):
        m.box(x, y, 9, 1.85, 1.08, 15.05, BRICK, a, top=DEEP)
        m.box(x, y, 24.05, 2.08, 1.3, .3, STONE, a)
        m.box(x, y, 24.35, 1.85, 1.08, .34, DEEP, a)


def build(m):
    body = [(FRONT, SOUTH), (FRONT, NORTH), (BACK, NORTH), *APSE, (BACK, SOUTH)]
    m.prism(body, 0, EAVE, BRICK, cap=False)
    # A single ridge ends in five hips above the altar.
    peak, tip = (BACK, MID, RIDGE), (FRONT+.45, MID, RIDGE)
    out = 1.045
    e = [(BACK+(x-BACK)*out, MID+(y-MID)*out, EAVE) for x, y in body[2:]]
    up(m, e[0], (FRONT+.45, e[0][1], EAVE), tip, peak, tint=ROOF)
    up(m, e[-1], (FRONT+.45, e[-1][1], EAVE), tip, peak, tint=ROOF)
    for a, b in zip(e, e[1:]):
        up(m, a, b, peak, tint=ROOF)
    m.beam(peak, tip, .1, LEAD, 4)
    pavilion(m, 19.15, 26, -13.3, SOUTH, True)
    pavilion(m, 19.15, 26.5, NORTH, 12.3, False)
    flank(m, True)
    flank(m, False)
    choir(m)
    street_front(m)
