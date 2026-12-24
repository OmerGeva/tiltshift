"""A column screen across Centre Street, paired office bays, hipped wings and a tiered crown."""
from math import cos, pi, sin
from art import ashlar, brass, circle, edges, glass, rectangle, standing_seam, warm, washed
from details import hip

PLACE = dict(name="David N. Dinkins Manhattan Municipal Building", at=[-74.00364, 40.71296392], angle=-35.414,
             group="landmark", order=111, detail=84, view=[2.4, 0, 83, 17.16, 55.0, 102],
             anchor=[2.4, 0, 176.8], replace=[[0.19, 0.65, 9, 9]])

SITE = [(27.1, 8.8), (25.9, 29.2), (24.2, 29.2), (0.0, 59.3), (-27.1, 59.3), (-27.1, 32.7), (-16.7,
        32.7), (-10.7, 24.2), (-10.7, -24.1), (-16.7, -32.5), (-27.1, -32.5), (-27.1, -59.3),
        (-0.4, -59.3), (24.1, -24.1), (25.7, -24.1)]
WINGS = (3, 4, 10, 11)       # Three bays between broad corner piers.
CX = 2.4                     # Tower axis.
BASE, SHAFT, LOGGIA, ROOF = 22.6, 27.6, 87.6, 104
FLOORS = 17
GATE = 5.5                   # Half width of the central passage.

STONE = ashlar("e2ddce")
TRIM = "ece6d6"
SHADE = "c9c1af"
CROWN = washed("eee6d3")
PANE = glass("4b565c")
DEEP = glass("3c444a")
ROOM = warm("ffd08a")
METAL = standing_seam("b6c3ba")
GOLD = brass("f3c453")


def layout(i, w):
    """Number of bays, corner margin and bay width on one wall."""
    margin = 3.6 if i in WINGS else 1.1
    n = 3 if i in WINGS else max(1, round((w.length-2.2)/5.3))
    return n, margin, (w.length-2*margin)/n


def occupied(*key):
    h = 2166136261
    for k in key:
        h = ((h ^ (k+11))*16777619) & 0xffffffff
    h = ((h ^ (h >> 15))*0x85ebca6b) & 0xffffffff
    h = ((h ^ (h >> 13))*0xc2b2ae35) & 0xffffffff
    return (h >> 16) % 100 < 14


def order(m, x, y, r=.95):
    """Pedestal, tapered shaft and a flared capital under the entablature."""
    if not m.detail:
        m.column(x, y, 0, r*1.15, 18.5, TRIM, 5, cap=False)
        return
    n = 10
    m.box(x, y, 0, 2.5, 2.5, 2.2, STONE, bottom=False)
    m.column(x, y, 2.2, r, 14.4, TRIM, n, r*.86, cap=False)
    m.column(x, y, 16.6, r*.86, 1.9, TRIM, n, r*1.42, cap=False)
    m.column(x, y, 2.2, r*1.25, .5, TRIM, n)


def pierced(m, west, east, ya, yb, top, holes, paint):
    """A wall across the X axis with real arched openings (centre, radius, spring)."""
    n = 16 if m.detail else 8
    faces = ((west, 1), (east, -1))

    def face(x, s, y0, z0, y1, z1):
        a, b = (x(y0), y0), (x(y1), y1)
        ring = [(*b, z1), (*a, z0), (*a, top), (*b, top)]
        m.quad(*(ring if s > 0 else ring[::-1]), paint)

    y = ya
    for c, r, spring in holes:
        arc = [(c-r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(n+1)]
        path = [(c-r, 0)]+arc+[(c+r, 0)]
        for x, s in faces:
            face(x, s, y, 0, c-r, 0)
            for (a, b), (d, e) in zip(arc, arc[1:]):
                face(x, s, a, b, d, e)
        for (a, b), (d, e) in zip(path, path[1:]):
            m.quad((west(a), a, b), (west(d), d, e), (east(d), d, e), (east(a), a, b), SHADE)
        if m.detail and r > 3:
            for x, s in faces:
                m.rail([(x(a)-s*.1, a, b) for a, b in arc], .34, TRIM, 5)
        y = c+r
    for x, s in faces:
        face(x, s, y, 0, yb, 0)


def ground(m):
    """Street storeys follow the survey outline either side of the passage."""
    def front(y):
        return -10.7

    def back(y):
        return 25.7+1.4*(y+24.1)/32.9

    north = [(-10.7, GATE), (back(GATE), GATE)]+SITE[:8]
    south = SITE[8:]+[(back(-GATE), -GATE), (-10.7, -GATE)]
    for ring in (north, south):
        m.prism(ring, -3.4, BASE, STONE, cap=False)
    pierced(m, front, back, -GATE, GATE, BASE, [(0, 5.35, 9.6)], STONE)
    for ring in (north, south):
        for w in m.walls(ring):
            if w.length < 4 or abs(w.a[1]-w.b[1]) < .1 and abs(w.a[1]) == GATE:
                continue
            i = next((k for k, e in enumerate(edges(SITE)) if e == (w.a, w.b)), 20)
            n, margin, step = layout(i, w)
            for j in range(n):
                s = margin+(j+.5)*step
                w.arch(s, .2, 3.1, 8.3, DEEP, .09, 8 if m.detail else 3)
                for k in (-1, 1):
                    for f, z in enumerate((10.4, 14.4)):
                        w.panel(s+k*.95, z, 1.35, 2.7,
                                ROOM if occupied(i, j, k, f) else PANE, .09)
                if m.detail:
                    w.box(s, 9.2, 4.3, .4, .45, TRIM, .12)
            for j in range(n+1):
                s = margin+j*step
                if i in WINGS:
                    order(m, *w.xy(s, .55))
                elif m.detail:
                    w.box(s, 0, 1.15, .5, BASE-.7, STONE, .1)


def screen(m):
    """The open colonnade joins the wings in front of the recessed court."""
    pierced(m, lambda y: -27.2, lambda y: -23.8, -11.7, 11.7, 18.5,
            [(-8.6, 1.35, 5.2), (0, 5.35, 9.6), (8.6, 1.35, 5.2)], STONE)
    for s in (-1, 1):
        for y in (6.5, 10.7):
            order(m, -27.8, s*y)
        for y in (16.3, 21.6, 26.9):
            order(m, -26.4, s*y)
            if m.detail:
                order(m, -23.9, s*y, .7)
        if m.detail:
            w = m.wall((-27.2, s*8.6+2), (-27.2, s*8.6-2))
            w.box(2, 8.1, 3, .3, .4, TRIM, .1)
            w.panel(2, 9.2, 2.7, 3.4, SHADE, .1)
            m.beam((-27.15, s*8.6, 15), (-27.45, s*8.6, 15), 1.25, TRIM, 14)
        m.light(-20, s*21, 4, 9, "ffcf94")
    m.box(-25.9, .1, 18.5, 4.6, 65.2, 4.1, STONE)
    m.box(-26.1, .1, BASE-.7, 5.8, 65.2, .9, TRIM)
    if m.detail:
        m.box(-26, .1, 19.7, 5, 65.2, .3, TRIM)


def offices(m):
    m.prism(SITE, BASE, ROOF, STONE, "aaa79d")
    height = (LOGGIA-SHAFT)/FLOORS
    for i, w in enumerate(m.walls(SITE)):
        c, length = w.length/2, w.length
        if i in WINGS:
            w.box(c, 18.5, length+1.6, 1.7, 4.1, STONE, .75)
            w.box(c, BASE-.7, length+3, 2.5, .9, TRIM, .85)
        elif m.detail:
            w.box(c, BASE-.7, length+.6, 1.2, .9, TRIM, .3)
        else:
            w.panel(c, BASE-.7, length, .9, TRIM, .3)
        for z, depth, h in ((SHAFT-1, .9, .8), (LOGGIA-.3, 1.1, .9), (96.9, .8, .7)):
            if m.detail:
                w.box(c, z, length+depth*.55, depth, h, TRIM, depth*.25)
            else:
                w.panel(c, z, length, h, TRIM, .3)
        w.box(c, 101.6, length+1.9, 2, 1.1, TRIM, .55)
        if m.detail:
            w.box(c, 102.7, length+1, 1.1, 1.9, STONE, .1)
        if length < 4:
            continue
        n, margin, step = layout(i, w)
        for j in range(n):
            s = margin+(j+.5)*step
            for k in (-1, 1):
                u = s+k*1.02
                w.panel(u, SHAFT, 1.42, LOGGIA-SHAFT, PANE, .08)
                if m.detail:
                    w.panel(u, 98.3, 1.3, 2.1, PANE, .08)
                    w.panel(u, 23.6, 1.3, 2, PANE, .08)
                for f in range(FLOORS):
                    if occupied(i, j, k, f, 5):
                        w.panel(u, SHAFT+(f+.3)*height, 1.42, height*.62, ROOM, .13)
            # Two storeys of glass sit behind the upper order.
            w.panel(s, 88.5, step*.6, 8.2, DEEP, .08)
            if m.detail:
                w.panel(s, 92.2, step*.6, .55, SHADE, .14)
                w.panel(s, SHAFT, .5, LOGGIA-SHAFT, STONE, .3)
        for f in range(FLOORS):
            w.panel(c, SHAFT+(f-.08)*height, length, height*.38, STONE, .19)
        for j in range(n+1):
            s = margin+j*step
            if m.detail:
                w.box(s, SHAFT, 1.25, .5, LOGGIA-SHAFT, STONE, .16)
                m.column(*w.xy(s, .12), 88.5, .68, 8.4, TRIM, 8, .58, cap=False)
        if m.detail:
            count = round(length/2.7)
            for j in range(count):
                w.box((j+.5)*length/count, 104.6, .5, .45, .55, TRIM, .35)


def roofs(m):
    """Low hipped wings and the brown-decked plant rooms seen from overhead."""
    for s in (-1, 1):
        m.box(-14, s*46.1, ROOF, 20.6, 20, 1.6, STONE, bottom=False)
        hip(m, -14, s*46.1, ROOF+1.6, 21.4, 20.8, 6.6, METAL)
        a = s*2.24
        m.box(9.6, s*25.2, ROOF, 15, 10.5, 4.2, SHADE, a, top="8c7565", bottom=False)
        if m.detail:
            m.column(-14, s*46.1, ROOF+7.6, .5, 2, METAL, 8, .1)
            m.edge(rectangle(9.6, s*25.2, 15, 10.5, a), ROOF+4.25, .28, METAL, 4)
    for j in range(3):
        m.box(20.1, -6.4+6.6*j, ROOF, 4.2, 5.7, 2.8, "a9aeab", bottom=False)
    if m.detail:
        for x, y in ((-2.2, 35.2), (1.9, 37.6)):
            m.box(x, y, ROOF, 4, 4, 2.4, "b9bdb9", bottom=False)
            m.column(x, y, ROOF+2.4, 1.45, .35, "59636a", 10)


def ring_order(m, r, z, top, n, radius, paint):
    for x, y in circle(CX, 0, r, n, pi/n):
        m.column(x, y, z, radius, top-z, paint, 7 if m.detail else 3, radius*.86, cap=False)


def tower(m):
    square = rectangle(CX, 0, 26, 26)
    m.prism(square, ROOF, 115, STONE, "c3beb1")
    for w in m.walls(square):
        for j in range(5):
            s = 13+(j-2)*4.3
            w.panel(s, 105.8, 2.2, 6.6, DEEP, .09)
            if m.detail:
                w.panel(s, 108.8, 2.2, .5, SHADE, .15)
        if m.detail:
            for j in range(6):
                w.box(13+(j-2.5)*4.3, 105.2, 1, .6, 7.8, TRIM, .2)
        w.box(13, 113, 27.4, 1.5, .9, TRIM, .4)
    # Spired round turrets mark the corners at the foot of the drum.
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = CX+sx*9.6, sy*9.6
            m.box(x, y, 115, 5.4, 5.4, 2.8, STONE, bottom=False)
            m.column(x, y, 117.8, 2.05, 8, CROWN, 8, phase=pi/8, cap=False)
            for w in m.walls(circle(x, y, 2.05, 8, pi/8))[::1 if m.detail else 2]:
                w.panel(w.length/2, 119.2, .85, 4.7, DEEP, .09)
            if m.detail:
                m.column(x, y, 125.2, 2.6, .8, TRIM, 8, phase=pi/8)
            m.column(x, y, 125.8, 2.2, 6.8, STONE, 8, .3, phase=pi/8)
            if m.detail:
                m.ellipsoid(x, y, 133, .45, .45, .7, TRIM, 6, 4)
            if m.detail:
                m.box(CX+sx*6.9, sy*6.9, 115, 3.2, 1.5, 7.4, STONE, sx*sy*pi/4, bottom=False)
    n = 16 if m.detail else 10
    m.column(CX, 0, 115, 8.5, 13, CROWN, n)
    for w in m.walls(circle(CX, 0, 8.5, n)):
        for z in (117.2, 122.4):
            w.panel(w.length/2, z, 1.35, 3.6, DEEP, .1)
    for z, r, h, paint in ((127.4, 9.3, .9, TRIM), (138.2, 8.9, 2.2, CROWN),
                           (140.4, 9.4, .7, TRIM), (155.2, 5.8, 1.9, CROWN),
                           (157.1, 6.2, .7, TRIM)):
        m.column(CX, 0, z, r, h, paint, n+4 if m.detail else 10)
    m.column(CX, 0, 128.3, 6.7, 9.9, SHADE, n, cap=False)
    for w in m.walls(circle(CX, 0, 6.7, n)):
        w.panel(w.length/2, 129.4, 1.3, 7.2, DEEP, .1)
    ring_order(m, 8, 128.3, 138.2, 16 if m.detail else 10, .55, CROWN)
    m.column(CX, 0, 141.1, 7, 3, CROWN, n)
    m.column(CX, 0, 144.1, 6.1, 1.6, STONE, n)
    m.column(CX, 0, 145.7, 3.5, 9.5, SHADE, n, cap=False)
    ring_order(m, 5.05, 145.7, 155.2, 12 if m.detail else 8, .46, CROWN)
    for r, z, h, top in ((4.5, 157.8, 3, 4.2), (3.6, 160.8, 3.4, 2.6), (2.2, 164.2, 3, 1.3)):
        m.column(CX, 0, z, r, h, CROWN, n, top, cap=TRIM)
    if m.detail:
        for r, z, count in ((8.7, 141.1, 12), (5.6, 157.8, 10)):
            for x, y in circle(CX, 0, r, count):
                m.column(x, y, z, .32, 1.5, TRIM, 5, .2)
                m.ellipsoid(x, y, z+1.8, .42, .42, .42, TRIM, 6, 4)
    m.light(CX, 0, 129, 11, "ffdca5")
    m.light(CX, 0, 146, 8, "ffc879")


def civic_fame(m):
    """A simplified gilded figure on a globe, with a raised crown and a shield."""
    n = 9 if m.detail else 6
    m.ellipsoid(CX, 0, 168.2, 1.15, 1.15, 1.15, GOLD, n, 6 if m.detail else 4)
    m.lathe(CX, 0, [(1.15, 169.1), (.88, 170.3), (.62, 172.5), (.85, 173.1), (.78, 174),
                    (.25, 174.5)], GOLD, n)
    m.ellipsoid(CX, 0, 174.95, .42, .42, .55, GOLD, n, 4 if m.detail else 3)
    for a, b in (((CX, -.7, 173.9), (CX-.3, -1.45, 174.3)),
                 ((CX-.3, -1.45, 174.3), (CX-.4, -1.5, 175.9)),
                 ((CX, .7, 173.9), (CX-.6, 1.25, 172.8))):
        m.beam(a, b, .24, GOLD, 5 if m.detail else 3)
    m.column(CX-.4, -1.5, 175.9, .33, .7, GOLD, 6, .46)
    m.ellipsoid(CX-.2, 1.45, 172.7, .75, .25, .9, GOLD, *((8, 4) if m.detail else (5, 3)))
    m.light(CX, 0, 172, 6, "ffc65f")


def build(m):
    ground(m)
    screen(m)
    offices(m)
    roofs(m)
    tower(m)
    civic_fame(m)
