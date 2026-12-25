"""Charing Cross Station. Barry's hotel on the Strand, the platforms behind it
and Farrell's Embankment Place offices over the tracks.

-Y is the Strand forecourt, +Y the river, -X Villiers Street."""
from math import atan2, cos, sin, pi, sqrt
from art import (ashlar, brick, curtain, edges, glass, metal, standing_seam, warm)

W, S, N = 34.2, -91.35, 91.4
OUTLINE = [(-W, S), (W, S), (W, 84), (28, N), (-22, N), (-W, 83.5)]
PLACE = dict(name="Charing Cross Station", at=[-0.1241151, 51.5077917], angle=-131.4,
             group="attraction", view=[0, 14, 17, 17.55, 57, -82], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[(-35.2, -96), (35.2, -96), (35.2, 84.6), (28.5, 92.4), (-22.4, 92.4),
                              (-35.2, 84)], surface="plaza"))

STOCK = brick("b9a578")
ATTIC = brick("c4b48b")
STONE = "d3c7ad"
TRIM = "ddd4c0"
GRANITE = ashlar("cfcdc6")
PALE = "d3d2cc"
BLACK = metal("35373b")
PANE = glass("3d4c58")
OFFICE = glass("2f4654")
ROOM = warm("8f8064")
TEAL = metal("558c81")
GREEN = metal("2f6652")
LEAD = standing_seam("7e888c")
ROOF = "85857f"
ORANGE = brick("b9683f")


def occupied(face, bay, floor):
    return (face*7 + bay*11 + floor*5 + bay*floor*3) % 19 < 3


def extrude(m, shape, y0, y1, paint, top=None, ends=True):
    """An X/Z profile carried along Y. Faces with an upward normal take `top`."""
    if sum(a*d-c*b for (a, b), (c, d) in edges(shape)) < 0:
        shape = shape[::-1]
    for (a, b), (c, d) in edges(shape):
        if b == d and a < c:
            continue  # underside
        m.quad((a, y0, b), (c, y0, d), (c, y1, d), (a, y1, b), (top or paint) if c < a else paint)
    if ends:
        a = shape[0]
        for b, c in zip(shape[1:-1], shape[2:]):
            m.tri((a[0], y0, a[1]), (b[0], y0, b[1]), (c[0], y0, c[1]), paint)
            m.tri((a[0], y1, a[1]), (c[0], y1, c[1]), (b[0], y1, b[1]), paint)


def arc(half, spring, crown, n):
    rise = crown-spring
    r = (half*half+rise*rise)/(2*rise)
    c = crown-r
    a = atan2(spring-c, half)
    return [(r*cos(a+(pi-2*a)*i/n), c+r*sin(a+(pi-2*a)*i/n)) for i in range(n+1)]


def windows(m, wall, spots, z, w, h, face, floor, arched=False, frame=False, pane=PANE):
    for i, s in enumerate(spots):
        paint = ROOM if occupied(face, i, floor) else pane
        if m.detail and frame:
            wall.panel(s, z-.3, w+.7, h+.75, TRIM, .07)
        if m.detail and arched:
            wall.arch(s, z, w, h, paint, .13, 5)
        else:
            wall.panel(s, z, w, h, paint, .13)


def hotel_face(m, a, b, spots, face, ground=True):
    wall = m.wall(a, b)
    mid = wall.length/2
    if ground:
        windows(m, wall, spots, .3, 2.1, 4, face, 0, True)
    for f, (z, h, w, arched) in enumerate(((6.5, 3.3, 1.45, True), (11.5, 2.4, 1.6, False),
                                         (15.4, 2.5, 1.3, False), (19.4, 2.1, 1.5, True)), 1):
        windows(m, wall, spots, z, w, h, face, f, arched, True)
    windows(m, wall, spots, 24.2, 1.35, 1.8, face, 5, frame=True)
    windows(m, wall, spots, 27.3, 1.25, 1.6, face, 6)
    # Bands carry the long horizontal rhythm, the main cornice sits below the 1950s floors.
    for z, h, d in ((5.35, .45, .5), (22.5, .85, 1.5)):
        wall.box(mid, z, wall.length+.3, d, h, TRIM)
    if m.detail:
        for z in (10.6, 14.6, 18.5):
            wall.panel(mid, z, wall.length, .32, TRIM, .2)
        for s, t in zip(spots, spots[1:]):
            if t-s < 4.2:
                wall.panel((s+t)/2, 5.8, .42, 16.7, STONE, .16)


def bays(start, pitch, n):
    return [start+pitch*i for i in range(n)]


def hotel(m):
    back = -75.6
    m.box(0, (S+back)/2, 0, 2*W, back-S, 30, STOCK, top=ROOF, bottom=False)
    m.box(-26.7, (back-28)/2, 0, 15, -28-back, 30, STOCK, top=ROOF, bottom=False)
    m.box(27, -65, 0, 14.4, 21.2, 27, STOCK, top=ROOF, bottom=False)
    # Pavilions at both ends of the Strand front, and at the south end of Villiers Street.
    for x in (-28.35, 28.35):
        m.box(x, -84, 0, 11.9, 15.8, 31.6, STOCK, top=ROOF, bottom=False)
        m.box(x, -84, 31.6, 12.4, 16.3, .5, TRIM, top=ROOF, bottom=False)
    m.box(-28.4, -33.6, 0, 12.2, 11.6, 32.6, STOCK, top=ROOF, bottom=False)
    for x0, x1, spots, face in ((-34.3, -22.4, bays(2.65, 3.3, 3), 1), (22.4, 34.3, bays(2.65, 3.3, 3), 3)):
        hotel_face(m, (x0, -91.9), (x1, -91.9), spots, face, False)
    hotel_face(m, (-22.4, S), (22.4, S), bays(1.87, 3.733, 12), 2)
    hotel_face(m, (-34.5, -27.8), (-34.5, -91.9), bays(2.5, 3.28, 19), 4)
    # Pale 1950s storeys above the old cornice.
    m.box(0, S+.1, 23.35, 44.6, .3, 6.65, ATTIC, bottom=False)
    m.box(0, (S+back)/2, 30, 44, 15.2, .55, TRIM, top=ROOF, bottom=False)
    # Plainer windows look over the platform roof and Craven Street.
    for a, b, face, low in (((-19.2, back), (-19.2, -28), 14, 2), ((19.8, back), (-19.2, back), 15, 2),
                            ((W, S), (W, -54.4), 16, 0), ((W, -54.4), (19.8, -54.4), 17, 2)):
        wall = m.wall(a, b)
        n = round(wall.length/3.6)
        for f, z in enumerate((2, 6.5, 14.8, 18.8, 23)):
            if f >= low:
                windows(m, wall, bays(wall.length/n/2, wall.length/n, n), z, 1.4, 2.1, face, f)
    if m.detail:
        for x in (-12, 6, 17):
            m.box(x, -82, 30.5, 3.8, 2.4, 1.6, ATTIC, bottom=False)
    # Station veranda with its cast iron balcony.
    m.box(0, -92.9, 5.0, 44.8, 3.1, .55, PALE)
    m.wall((-22.3, -94.4), (22.3, -94.4)).panel(22.3, 5.6, 44.6, 1.05, GREEN, .03)
    if m.detail:
        front = m.wall((-22.3, -94.4), (22.3, -94.4))
        front.row(24, 5.75, .7, 1.25, PALE, .3, .08)
        for x in bays(-18.7, 7.47, 6):
            m.column(x, -94, 0, .13, 5, GREEN, 5, cap=False)
    m.light(0, -93, 4, 12, "ffd59a")
    for sx in (-1, 1):
        porch(m, 28.35*sx, sx < 0)
    # Plain flag, no emblem.
    m.beam((25.5, -86, 32), (25.5, -86, 38.6), .13, "e8e8e4", 4)
    for flip in (0, 1):
        p = [(25.6, -86, 36.4), (28.2, -86.3, 36.3), (28.2, -86.3, 38.1), (25.6, -86, 38.3)]
        m.quad(*(p[::-1] if flip else p), "8f3a44")


def porch(m, x, entrance):
    """Rusticated arch, granite columns and the glazed barrel loggia above."""
    y = -93.45
    for dx in (-4.75, 4.75):
        m.box(x+dx, y, 0, 2.3, 3.1, 5.2, STONE, top=False, bottom=False)
    m.box(x, -92.2, 0, 7.3, .4, 5.2, PANE, top=False, bottom=False)
    m.box(x, y, 5.2, 12.2, 3.5, .7, TRIM)
    m.box(x, y+.1, 5.9, 10.8, 3, 3.9, PALE, top=False, bottom=False)
    wall = m.wall((x-5.4, y-1.4), (x+5.4, y-1.4))
    for i in range(5):
        s = 1.4+2*i
        paint = ROOM if entrance and i in (1, 3) else PANE
        (wall.arch(s, 6.5, 1.5, 2.6, paint, .06, 4) if m.detail else wall.panel(s, 6.5, 1.5, 2.5, paint, .06))
    wall.panel(5.4, 5.9, 10.8, .55, GREEN, .05)
    wall.panel(5.4, 9.3, 10.8, .5, GREEN, .05)
    if m.detail:
        for dx in (-2.9, 2.9):
            m.column(x+dx, y-1.1, 0, .38, 5.2, "7d5148", 8, cap=False)
        for i in range(6):
            wall.panel(.4+2*i, 6.4, .2, 3, GREEN, .07)
    # Barrel roof runs along the front.
    k = 5 if m.detail else 3
    pts = [(y+.1-1.75*cos(pi*i/k), 9.8+1.45*sin(pi*i/k)) for i in range(k+1)]
    for (a, z), (b, t) in zip(pts, pts[1:]):
        m.quad((x-5.7, a, z), (x+5.7, a, z), (x+5.7, b, t), (x-5.7, b, t), metal("46484a"))
    for i in range(1, k):
        for e in (-1, 1):
            tri = [(x+5.7*e, *pts[0]), (x+5.7*e, *pts[i]), (x+5.7*e, *pts[i+1])]
            m.tri(*(tri if e < 0 else tri[::-1]), metal("46484a"))


def shed(m):
    """The retained ridge and furrow roof between the hotel and the offices."""
    x0, x1, y0, y1 = -19.2, W, -54.4, -8
    m.box((x0+x1)/2, (y0+y1)/2, 0, x1-x0, y1-y0, 9.6, STOCK, top=ROOF, bottom=False)
    m.box((x0+19.8)/2, -65, 0, 19.8-x0, 21.2, 9.6, STOCK, top=ROOF, bottom=False)
    m.box(-26.7, -18, 0, 15, 20, 17.5, PALE, top=ROOF, bottom=False)
    n, step = 6, (x1-x0)/6
    for i in range(n):
        a = x0+i*step
        extrude(m, [(a+.1, 9.6), (a+step-.1, 9.6), (a+step/2, 12.4)], -75.4 if a+step < 19.8 else y0, y1,
                glass("738087"), ends=True)
    side = m.wall((W, y0), (W, y1))
    for i in range(9):
        s = 2.6+i*5.15
        side.arch(s, 0, 3.7, 6.2, BLACK, .08, 5) if m.detail else side.panel(s, 0, 3.7, 5.8, BLACK, .08)
    street = m.wall((-W, -8), (-W, -28))
    for f in range(3):
        windows(m, street, bays(2.4, 3.04, 6), 5.2+f*4, 2.1, 2.4, 6, f)
    street.panel(10, .3, 18, 3.6, OFFICE, .08)


def vault(m, y0, y1, half, spring, crown, base, faces):
    n = 16 if m.detail else 10
    outer = arc(half, spring, crown, n)
    inner = arc(half-1.9, spring, crown-2, n)
    for (a, z), (b, t) in zip(outer, outer[1:]):
        m.quad((a, y0, z), (a, y1, z), (b, y1, t), (b, y0, t), LEAD)
    for sx in (-1, 1):
        q = [(sx*half, y0, base), (sx*half, y1, base), (sx*half, y1, spring), (sx*half, y0, spring)]
        m.quad(*(q if sx > 0 else q[::-1]), GRANITE)
    for e in faces:
        y = y1 if e > 0 else y0
        rim, pane = y+1.5*e, y-.6*e
        def face(pts, at, tint):
            q = [(p, at, z) for p, z in pts]
            for i in range(1, len(q)-1):
                m.tri(*((q[0], q[i+1], q[i]) if e > 0 else (q[0], q[i], q[i+1])), tint)
        w = half-1.9
        # inner runs from +X over the crown to -X.
        face([(w, base)]+inner+[(-w, base)] if e > 0 else [(w, base)]+inner+[(-w, base)], pane, curtain("35505f"))
        for i in range(n):
            o, p, q, r = outer[i], outer[i+1], inner[i+1], inner[i]
            quad = [(*o[:1], rim, o[1]), (r[0], rim, r[1]), (q[0], rim, q[1]), (p[0], rim, p[1])]
            m.quad(*(quad if e > 0 else quad[::-1]), PALE)
            top = [(o[0], y, o[1]), (o[0], rim, o[1]), (p[0], rim, p[1]), (p[0], y, p[1])]
            m.quad(*(top if e > 0 else top[::-1]), PALE)
            under = [(r[0], rim, r[1]), (r[0], pane, r[1]), (q[0], pane, q[1]), (q[0], rim, q[1])]
            m.quad(*(under if e > 0 else under[::-1]), PALE)


def lattice(m, y, z0, crown):
    """Pale V bracing in front of the great river window."""
    r = arc(18.9, 28, crown, 24)
    def limit(x):
        return next(z+(t-z)*(x-a)/(b-a) for (a, z), (b, t) in zip(r[::-1], r[-2::-1]) if a <= x <= b)
    def strip(a, z, b, t, w):
        m.quad((a, y, z-w), (b, y, t-w), (b, y, t+w), (a, y, z+w), "cfd8cf") if a > b else \
            m.quad((b, y, t-w), (a, y, z-w), (a, y, z+w), (b, y, t+w), "cfd8cf")
    for sx in (-1, 1):
        for foot in (0, 5, 10):
            x, z = foot*1.0, z0+7
            while x < 18.4 and z < limit(x)-.4:
                x += .3
                z += .3
            strip(sx*foot, z0+7, sx*x, z, .19)
        for foot in (6, 12):
            strip(sx*foot, limit(foot)-.4, sx*17.9, max(z0+1, limit(foot)-.4-(17.9-foot)), .15)
    for z in (25, 29, 33, 37):
        w = 18.8 if z <= 28 else next(x/10 for x in range(188, 0, -1) if limit(x/10) > z)
        strip(w, z, -w, z, .13)


def core(m, sx, y0, y1, high, low, fin):
    """Granite service tower, cut down towards the vault and crested in copper."""
    p = [(22*sx, 13), (34.2*sx, 13), (34.2*sx, high), (29*sx, high), (22*sx, low)]
    extrude(m, p, y0, y1, GRANITE, PALE)
    if m.detail:
        flank = m.wall((W, y0), (W, y1)) if sx > 0 else m.wall((-W, y1), (-W, y0))
        for z in range(18, int(high), 5):
            flank.panel(flank.length/2, z, flank.length, .13, ROOF, .03)
    if fin:
        n = 5 if m.detail else 3
        c = [(sx*(28.6+7.0*sin(1.45*i/n)), high+3.7*cos(1.45*i/n)-.6) for i in range(n+1)]
        for (a, z), (b, t) in zip(c, c[1:]):
            q = [(a, y0+1, z), (b, y0+1, t), (b, y1-1, t), (a, y1-1, z)]
            m.quad(*q, TEAL)
            m.quad(*q[::-1], TEAL)
        m.box(28.8*sx, (y0+y1)/2, high, 3.6, y1-y0-3, 2.9, GRANITE, top=TEAL, bottom=False)


def offices(m):
    # Deck, side blocks and a recessed window wall between the cores.
    for sx in (-1, 1):
        x = 27.4*sx
        m.box(x, 37.5, 0, 13.6, 91, 13, PALE if sx < 0 else STOCK, top=False, bottom=False)
        m.box(27*sx, 32, 13, 10.6, 80, 20, PALE, top=ROOF, bottom=False)
        flank = m.wall((32.3, 6), (32.3, 50)) if sx > 0 else m.wall((-32.3, 50), (-32.3, 6))
        for f in range(sx < 0, 5):  # Villiers Street fronts hide the lowest floor
            z = 14.2+f*3.8
            for i in range(11):
                paint = ROOM if occupied(8+sx, i, f) else OFFICE
                flank.panel(2+4*i, z, 3.1, 2.4, paint, .08)
        for y0, y1, high, low, fin in ((-8, 6, 45.5, 39, True), (50, 65, 45.5, 39, True), (65, 83.5, 38.5, 30.5, False)):
            core(m, sx, y0, y1, high, low, fin)
        m.box(27*sx, 28, 33, 9, 40, 1.7, metal("6e7474"), bottom=False)
    m.box(0, 36, 0, 41.2, 88, 13.4, BLACK, top=ROOF, bottom=False)
    m.box(0, 38, 13.4, 43.8, 91.8, 7, GRANITE, top=ROOF, bottom=False)
    vault(m, 58, 84, 21.5, 28, 43, 20.4, (1,))
    vault(m, 12, 58, 21.5, 35.5, 50.5, 20.4, (1, -1))
    vault(m, -8, 12, 21.5, 28, 43, 20.4, (-1,))
    # Rooftop plant and the maintenance rail over the crown.
    m.box(13.5, 3, 34, 11, 9, 17.6, metal("34383b"), bottom=False)
    m.box(0, 35, 50.9, .9, 42, .35, BLACK)
    if m.detail:
        for y in range(16, 57, 5):
            m.box(0, y, 50.2, .25, .25, 2, BLACK, bottom=False)
        m.box(0, 35, 52.1, .15, 42, .12, BLACK)
    river(m)
    villiers(m)
    craven(m)


def river(m):
    y = 90.6
    lattice(m, 84.9, 20.6, 41)
    for sx in (-1, 1):
        # Stepped shoulder under each core, with the round opening above.
        x = 25.4*sx
        m.box(x, 85.6, 0, 8, 7.4, 20.6, GRANITE, top=PALE, bottom=False)
        m.column(22*sx, 86, 20.6, 1.85, 9.4, PALE, 14 if m.detail else 8)
        end = m.wall((sx*28+6, 83.5), (sx*28-6, 83.5))
        cx = 6-sx*2.7
        n = 12 if m.detail else 8
        for r, tint, out in ((1.75, ROOF, .06), (1.35, BLACK, .1)):
            q = [end.pt(cx+r*cos(2*pi*i/n), 33.6+r*sin(2*pi*i/n), out) for i in range(n)]
            for i in range(1, n-1):
                m.tri(q[0], q[i], q[i+1], tint)
        for i in range(2):
            end.panel(6-sx*(-1.3+3.1*i), 22.4, 2.5, 6.8, ROOM if (i, sx) == (1, 1) else OFFICE, .08)
    # Piers stand each side of the tracks, and a deep slab closes the portal.
    for x in (-20.3, -7, 7, 20.3):
        m.box(x, y-.7, 0, 1.7, 2.8, 9.6, GRANITE, top=False, bottom=False)
    for x in (-13.6, 0, 13.6):
        m.box(x, 85.2, 0, 5.2, 10.4, 1.05, STONE, bottom=False)
    m.box(0, 87.6, 9.6, 43, 7.2, 10.8, PALE)
    m.box(0, 91.15, 13.1, 43, .3, .4, ROOF, bottom=False)
    face = m.wall((21.5, 91.2), (-21.5, 91.2))
    face.panel(13.2, 15.4, 13, 3.7, GRANITE, .1)  # blank sign panel
    for i, s in enumerate((2.1, 4.4, 22.8, 25.1, 27.4, 31.8, 34.1, 38.6, 40.9)):
        face.panel(s, 14.6, 1.7, 4.4, ROOM if i in (1, 5) else OFFICE, .08)
    face.box(21.5, 20.4, 43, .5, .5, TRIM, -.2)
    # The bow projecting through the great window.
    n = 16 if m.detail else 10
    m.column(0, 85.4, 20.4, 5.7, 3.9, PALE, n)
    m.column(0, 85.4, 24.3, 4.9, 5.4, glass("41717a"), n, cap=False)
    m.column(0, 85.4, 29.7, 5.6, .8, TEAL, n)
    if m.detail:
        for i in range(17):
            a = pi*i/16
            c, s = cos(a), sin(a)
            m.beam((4.95*c, 85.4+4.95*s, 24.3), (4.95*c, 85.4+4.95*s, 29.7), .1, TEAL, 3)
        bow = [(5.8*cos(pi*i/12), 85.4+5.8*sin(pi*i/12)) for i in range(13)]
        for a, b in zip(bow, bow[1:]):
            w = m.wall(b, a)
            for z in (20.9, 22.1, 23.3):
                w.panel(w.length/2, z, w.length*.6, .75, OFFICE, .06)
        for a, b in zip((-21, -14, -7, 0, 7, 14), (-14, -7, 0, 7, 14, 21)):
            m.beam((a, 90.9, 21.9), (b, 90.9, 21.9), .08, PALE, 3)
            m.box(a, 90.9, 20.9, .12, .12, 1, PALE, bottom=False)
    for x in (-13.5, 0, 13.5):
        m.light(x, 88, 6, 9, "ffdca8")


def villiers(m):
    """Street front from the hotel to the river, right to left."""
    s = m.wall((-W, 83), (-W, -8))
    s.panel(3, 0, 6, 13, GRANITE, .06)
    # Black granite with two portholes and drum columns, blue glass above.
    s.panel(17.5, 0, 23, 13, BLACK, .06)
    s.panel(17.5, 11.5, 23, 9.5, curtain("376383"), .32)
    s.box(17.5, 13, 23, .3, 8.2, OFFICE, .1)
    for t in (11.5, 24.6):
        n = 16 if m.detail else 8
        for r, tint, out in ((2.7, PALE, .36), (2.2, OFFICE, .42)):
            q = [s.pt(t+r*cos(2*pi*i/n), 9+r*sin(2*pi*i/n), out) for i in range(n)]
            for i in range(1, n-1):
                m.tri(q[0], q[i], q[i+1], tint)
        x, y = s.xy(t+3.9 if t < 20 else t-4.3, -.25)
        m.column(x, y, 0, 1.0, 5.6, GRANITE, 10 if m.detail else 6)
    s.panel(24.6, 0, 6.2, 5.4, "17191c", .1)
    # Orange brick bays under round glass canopies.
    s.box(43.5, 0, 27, .5, 17.7, ORANGE, .1)
    for i in range(6):
        t = 32.3+4.5*i
        for f, z in enumerate((5.4, 9.6, 13.8)):
            s.panel(t, z, 2.6, 2.9, ROOM if occupied(11, i, f) else glass("39617a"), .4)
        s.panel(t, .3, 3, 3.6, ROOM if i in (1, 4) else BLACK, .4)
        if i % 2 == 0:
            x, y = s.xy(t+2.2, .1)
            m.column(x, y, 12.8, 1.45, .25, TEAL, 10 if m.detail else 6)
    # White infill meeting the hotel.
    s.box(74, 0, 34, .4, 17.5, PALE, .1)
    for i in range(8):
        for f in range(3):
            s.panel(59.5+4.15*i, 5.2+4*f, 2.7, 2.3, ROOM if occupied(13, i, f) else OFFICE, .36)
        if m.detail:
            s.panel(59.5+4.15*i, .4, 3.2, 3.5, OFFICE, .36)
    for t in (12, 40, 70):
        m.light(*s.xy(t, 1), 3.6, 7, "ffd59a")


def craven(m):
    s = m.wall((W, -8), (W, 83))
    for i in range(14):
        t = 4+6.4*i
        s.arch(t, 0, 4.4, 7, BLACK, .08, 5) if m.detail else s.panel(t, 0, 4.4, 6.6, BLACK, .08)
    s.box(45.5, 8.3, 91, .5, .6, STONE)


def build(m):
    hotel(m)
    shed(m)
    offices(m)
