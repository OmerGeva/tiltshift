"""Shangri-La Toronto, 188 University Avenue. Glass sails over a split podium."""
from art import (along, brick, ceramic, clear_glass, curtain, glass,
                 metal, pavers, standing_seam, warm)


def site(points):
    """Survey offsets, recentred on the tower."""
    return [(round(x-20.5, 2), round(y+5, 2)) for x, y in points]


# Plan corners simplified from City of Toronto 3D Massing record 2623.
HOTEL = site([(1.3, 10.1), (1.9, -4.9), (4.8, -15), (12.6, -28.3), (18.3, -26.6),
              (19.1, -29.3), (33.6, -24.9), (32.8, -22.2), (40.2, -20), (37.7, -5.2),
              (34.5, 4.8), (28.8, 18.4), (21.3, 16.2), (20.5, 18.9), (6, 14.5), (6.9, 11.8)])
# Each recess starts and ends behind the neighbouring glass blade.
HOMES = site([(1.3, 10.1), (1.9, -5.1), (5, -5.1), (7.5, -13.5), (5, -15), (12.6, -28.3),
              (12.3, -26.6), (17.8, -25), (19.1, -29.3), (33.6, -24.9), (32.3, -20.6),
              (39.7, -18.4), (40.2, -20), (37.9, -5.2), (34.6, -5.4), (32.1, 3.1),
              (34.6, 4.8), (28.8, 18.4), (29.1, 16.8), (21.8, 14.6), (20.5, 18.9),
              (6, 14.5), (7.4, 10.2), (1.7, 8.5)])
BLADES = [0, 4, 8, 12, 16, 20]                         # broad glass faces of HOMES
BAYS = [site(p) for p in (
    [(1.7, -5.2), (4.7, -14.9), (7.4, -13.6), (4.9, -5.2)],
    [(12.7, -28.2), (18.2, -26.6), (17.7, -25), (12.3, -26.6)],
    [(32.8, -22.1), (40, -19.9), (39.6, -18.4), (32.3, -20.6)],
    [(37.7, -5.3), (34.5, 4.6), (32.1, 3.1), (34.6, -5.4)],
    [(28.7, 18.3), (21.4, 16.1), (21.8, 14.6), (29, 16.8)],
    [(6.8, 11.7), (1.4, 10), (1.7, 8.5), (7.4, 10.2)])]
CROWN = site([(7.6, 7.7), (6, -5), (9.4, -12.6), (16.7, -22.6), (19.2, -21.9), (20, -24.5),
              (30.2, -21.4), (29.4, -18.8), (32, -18.1), (33.6, -5.4), (30.2, 2.2),
              (22.9, 12.3), (20.4, 11.5), (19.6, 14.1), (9.4, 11), (10.2, 8.4)])
PLANT = site([(11.7, 5.2), (11.2, -7.8), (15, -13.1), (25.8, -9.9), (22.4, 2.6), (21, 8)])
BALLROOM = site([(-32, 38.6), (-28.7, 26.1), (-8.1, 32.3), (.9, 34.8), (-2.4, 45.9)])
LINK = site([(-15.5, 28.7), (-1.7, -17.5), (4.6, -15.6), (2.5, -10), (2.3, 11), (7.6, 14.7), (2.5, 33.6)])
LOBBY = site([(31.5, -21.8), (49.3, -18.2), (17.5, 33.6), (11.4, 31.9), (3.4, 29.5), (8, 13), (30, 9)])
JEWEL = site([(32.6, -22.6), (39.2, -22.6), (51.2, -19), (38.5, 2.2), (36, 4.6), (31, 1)])
CUBE_LOW = site([(-2.7, 46.1), (1.1, 33.5), (12.9, 35.3), (9.7, 49.8)])
CUBE_TOP = site([(-2.7, 46.1), (1.1, 33.5), (14.5, 34.8), (11, 50.2)])
MARBLE = site([(5.9, -16.2), (9.6, -28.4), (13, -30.2), (18.5, -28.5), (18.5, -20), (9, -13)])
GRANITE = site([(18.6, -29.75), (34, -25.1), (33, -21), (18.6, -24)])
HERITAGE = site([(-17.6, -12.1), (-11.7, -30.2), (.7, -26.5), (-4.6, -8.4)])
GABLED = site([(-9.1, -38.8), (3.3, -35.1), (.7, -26.5), (-11.7, -30.2)])

PLACE = dict(name="Shangri-La Toronto", at=[-79.3861455, 43.64905501], angle=0, group="attraction",
             view=[0, 0, 96, 17.05, 58, 48], detail=80, anchor=[0, 0, 214],
             replace=[site([(-32, 38.6), (-28.7, 26.1), (-17.7, 29.4), (-6.3, -8.7), (-5, -9),
                            (5.5, -15.3), (9.6, -28.4), (13, -30.2), (34, -25), (51.2, -19),
                            (17.5, 33.8), (14.5, 34.8), (11, 50.2)]),
                      site([(-17.6, -12.1), (-9.3, -38.8), (3.3, -35.1), (-4.8, -8)]),
                      # Motor court and entrance canopy, both drawn below.
                      site([(-23.4, 26.7), (-12.6, -9.7), (-6.6, -8.2), (-17.4, 28.4)])],
             lot=dict(ground=site([(-9.9, -40.1), (53.1, -21.1), (52.9, -19.3), (19.6, 35.6),
                                   (15.8, 36), (12.2, 51.7), (-33.5, 39.7), (-29.8, 25)]),
                      surface="plaza"))

SHOULDER, TERRACE, TOP = 196.6, 204.4, 213.6
HOTEL_TOP, FLOORS = 57.6, 47
STOREY = (SHOULDER-HOTEL_TOP)/FLOORS

BLUE = curtain("6f9cb8")
DEEP = curtain("56819f")
RECESS = curtain("405a69")
SAIL = clear_glass("a9cddd")
SPANDREL = metal("a9c3d0")
FRAME = metal("cbd8de")
SLAB = metal("c9cdca")
STONE = ceramic("e6e3dc")
JOINT = metal("b9b5ac")
LIMESTONE = ceramic("cdc3b3")
BASALT = metal("4b4e52")
LOUVER = metal("2c3034")
DARK = glass("334853")
FRIT = glass("a9c4c8")
MILK = glass("cbd8da")
SKYLIGHT = metal("a6bdc0")
ROOF = "c9c6be"
PALE = "dedbd2"
GREEN = "71845a"
RED = brick("9c5746")
TIMBER = metal("5f4c40")
SLATE = standing_seam("6d7376")
LINTEL = "cfc4b2"


def prism(m, ring, z, top, tint, cap=None):
    m.prism(ring, z, top, tint, cap=cap)


def soffit(m, ring, z, tint):
    """Downward face of an overhanging volume."""
    start = len(m.faces)
    m.cap(ring, z, tint)
    m.faces[start:] = [(a, c, b, paint) for a, b, c, paint in m.faces[start:]]


def sail(m, a, b, z, left, right, tint=SAIL):
    """Raked glass blade that carries a facade above its roof."""
    w = m.wall(a, b)
    n = w.length
    m.quad(w.pt(0, z), w.pt(n, z), w.pt(n, right), w.pt(0, left), tint)
    m.quad(w.pt(n, z, -.3), w.pt(0, z, -.3), w.pt(0, left, -.3), w.pt(n, right, -.3), tint)
    for s, h in ((0, left), (n, right)):
        m.beam(w.pt(s, z, -.15), w.pt(s, h, -.15), .16, FRAME, 4)
    m.beam(w.pt(0, left, -.15), w.pt(n, right, -.15), .17, FRAME, 4)
    if m.detail:
        k = max(2, round(n/3))
        for i in range(1, k):
            h = left+(right-left)*i/k
            m.beam(w.pt(n*i/k, z, -.15), w.pt(n*i/k, h, -.15), .07, FRAME, 4)
        for level in range(1, 5):
            h = z+level*STOREY
            lo, hi = min(left, right), max(left, right)
            if h >= hi-.4:
                break
            t = 1 if h <= lo else (hi-h)/(hi-lo)
            s0, s1 = (0, n*t) if left >= right else (n*(1-t), n)
            m.quad(w.pt(s0, h-.14, .06), w.pt(s1, h-.14, .06),
                   w.pt(s1, h+.14, .06), w.pt(s0, h+.14, .06), SPANDREL)


def shaft(m):
    # Hotel floors fill the corners. Homes above are cut by balcony bays.
    prism(m, HOTEL, 0, HOTEL_TOP, DEEP, "9da6a7")
    prism(m, HOMES, HOTEL_TOP, SHOULDER, RECESS, ROOF)
    hotel_floors = 14
    for j, w in enumerate(m.walls(HOTEL)):
        if w.length < 4:
            continue
        for i in range(1, hotel_floors+1):
            if m.detail or i % 3 == 0:
                w.panel(w.length/2, 15+i*3.04-.4, w.length, .42, SPANDREL, .05)
        if m.detail:
            n = max(2, round(w.length/2.9))
            for i in range(n+1):
                w.panel(w.length*i/n, 6, .13, HOTEL_TOP-6, FRAME, .07)
    walls = m.walls(HOMES)
    for j in BLADES:
        w = walls[j]
        n = w.length
        w.panel(n/2, HOTEL_TOP, n, SHOULDER-HOTEL_TOP, BLUE, .06)
        for i in range(FLOORS+1):
            if m.detail or i % 3 == 0:
                w.panel(n/2, HOTEL_TOP+i*STOREY-.2, n, .4 if m.detail else .5, SPANDREL, .11)
        if m.detail:
            k = max(3, round(n/2.4))
            for i in range(k+1):
                w.panel(n*i/k, HOTEL_TOP, .1, SHOULDER-HOTEL_TOP, FRAME, .13)
    # Twin white mullions run up the middle of the north and south faces.
    for j in (8, 20):
        w = walls[j]
        for s in (-.45, .45):
            w.box(w.length/2+s, 17.6, .2, .4, SHOULDER-17.6, FRAME, .2)


def balconies(m):
    for k, bay in enumerate(BAYS):
        front = m.wall(bay[0], bay[1])
        n = front.length
        for i in range(FLOORS):
            z = HOTEL_TOP+i*STOREY
            if k == 0 and 31 <= i < 42:
                continue
            front.panel(n/2, z-.13, n, .32 if m.detail else .5, SLAB, 0)
            if m.detail:
                m.cap(bay, z+.19, SLAB)
                soffit(m, bay, z-.13, "a8aaa5")
                front.panel(n/2, z+.24, n, .92, clear_glass("b8d2d8"), -.04)
                front.panel(n/2, z+1.13, n, .07, FRAME, -.02)
        m.cap(bay, SHOULDER+.02, PALE)
        front.panel(n/2, SHOULDER-1.2, n, 1.22, SPANDREL, 0)
    # Four double-height glass rooms cantilever from the west recess.
    box = site([(.5, -5.4), (3.6, -15.6), (7.5, -14.4), (4.9, -5.2)])
    lo, hi = HOTEL_TOP+31*STOREY, HOTEL_TOP+42*STOREY
    prism(m, box, lo, hi, curtain("9fc0bd"), PALE)
    soffit(m, box, lo, SLAB)
    w = m.wall(box[0], box[1])
    for i in range(5):
        w.panel(w.length/2, lo+(hi-lo-.5)*i/4, w.length, .5, FRAME, .07)
    if m.detail:
        for i in range(7):
            w.panel(w.length*i/6, lo, .11, hi-lo, FRAME, .09)


def crown(m):
    walls = m.walls(HOMES)
    # Raked blades step around the roof. The south-west one is the summit.
    for j, left, right in ((0, 200.5, 206.8), (4, TOP-.17, 206.2), (8, 211, 201.6),
                           (12, 201, 206.8), (16, 209, 201.4), (20, 209, 201)):
        sail(m, walls[j].a, walls[j].b, SHOULDER, left, right)
    prism(m, CROWN, SHOULDER, TERRACE, DEEP, PALE)
    faces = m.walls(CROWN)
    for w in faces:
        if w.length > 4:
            for z in (SHOULDER+3.6, TERRACE-.45):
                w.panel(w.length/2, z, w.length, .45, FRAME, .07)
    sail(m, faces[0].a, faces[0].b, TERRACE, 206.2, 211.8)
    sail(m, faces[8].a, faces[8].b, TERRACE, 206.2, 211.8)
    prism(m, PLANT, TERRACE, 211.6, metal("aeb9bd"), "d3d0c8")
    if m.detail:
        for w in m.walls(PLANT):
            k = max(2, round(w.length/2.2))
            for i in range(k):
                w.panel(w.length*(i+.5)/k, TERRACE+.8, w.length/k-.35, 5.4, SKYLIGHT, .06)
    # Cooling plant in an open steel pen, south of the lift overrun.
    pen = m.wall(PLANT[2], PLANT[3])
    pen.box(pen.length/2, TERRACE, 10.4, 5.4, 4.6, metal("7f898d"), 2.9, metal("596267"))
    for s in (-2.55, 2.55):
        x, y = pen.xy(pen.length/2+s, 2.9)
        m.column(x, y, TERRACE+4.6, 2.2, .5, metal("cfd4d4"), 16 if m.detail else 8, cap=LOUVER)
        if m.detail:
            m.column(x, y, TERRACE+5.1, .5, .22, FRAME, 8)
            for d in ((1.9, 0), (0, 1.9)):
                m.beam((x-d[0], y-d[1], TERRACE+5.2), (x+d[0], y+d[1], TERRACE+5.2), .12, FRAME, 4)
    # Window-cleaning crane on the north-west terrace.
    x, y = site([(10.4, 5.8)])[0]
    m.box(x, y, TERRACE, 1.8, 2.4, 2.1, metal("d8d9d4"), .3)
    m.beam((x, y, TERRACE+2.1), (x, y, TERRACE+5.2), .28, FRAME, 6)
    m.beam((x-3, y-3.8, TERRACE+4.4), (x+2.2, y+2.8, TERRACE+5.6), .24, FRAME, 5)
    if m.detail:
        for px, py in site([(17, 1), (19.4, -4), (14.4, -5)]):
            m.box(px, py, 211.6, 1.3, 1.3, .55, "eeece5", .3)


def stripes(m, ring, z, top, step, tint, width=.12, which=None, out=.05):
    for j, w in enumerate(m.walls(ring)):
        if which is not None and j not in which:
            continue
        for i in range(1, int((top-z)/step)+1):
            if z+i*step < top-.1:
                w.panel(w.length/2, z+i*step, w.length, width, tint, out)


def mullions(m, ring, z, top, spacing, tint, which, width=.1, out=.07):
    for j in which:
        w = m.walls(ring)[j]
        n = max(2, round(w.length/spacing))
        for i in range(n+1):
            w.panel(w.length*i/n, z, width, top-z, tint, out)


def parapet(m, ring, z, tint, which):
    for j in which:
        w = m.walls(ring)[j]
        w.box(w.length/2, z, w.length, .35, .75, tint, -.18)


def rooms(m, ring, j, z, h, count, lit_bays, inset=.4, out=.09):
    """The same few occupied bays at both levels of detail."""
    w = m.walls(ring)[j]
    pitch = w.length/count
    for i in lit_bays:
        w.panel(pitch*(i+.5), z, pitch-inset, h, warm("a99b83"), out)


def podium(m):
    # Low glass lobby with a planted roof along University Avenue.
    prism(m, LOBBY, 0, 7.4, DARK, PALE)
    parapet(m, LOBBY, 7.4, FRIT, (1, 2))
    rooms(m, LOBBY, 1, .6, 3.6, 18, (3, 4, 9, 14))
    # Corner restaurant volume, a fritted prism floating over the pavement.
    prism(m, JEWEL, 4.8, 16.6, FRIT, PALE)
    soffit(m, JEWEL, 4.8, SLAB)
    parapet(m, JEWEL, 16.6, SKYLIGHT, (0, 1, 2))
    rooms(m, JEWEL, 1, 6, 4.4, 5, (1, 3))
    rooms(m, JEWEL, 2, 11, 4.2, 9, (0, 2, 5))
    m.prism(site([(41, -19.7), (48.6, -17.8), (40.2, -4), (39.6, -10)]), 16.6, 17, "6b6c62", cap=GREEN)
    # Marble box over a clear corner, then the louvred granite service wall.
    prism(m, MARBLE, 5.2, 17.8, STONE, ROOF)
    soffit(m, MARBLE, 5.2, LIMESTONE)
    prism(m, site([(6.6, -16), (10, -27.6), (13.1, -29.2), (18.5, -27.6), (18.5, -20), (9, -13)]),
          0, 5.2, DARK, False)
    prism(m, GRANITE, 0, 17.2, BASALT, "85878a")
    g = m.wall(GRANITE[0], GRANITE[1])
    for s in (4.1, 11.9):
        g.panel(s, 7.6, 4.8, 7.6, LOUVER, .05)
        if m.detail:
            for i in range(9):
                g.panel(s, 7.8+i*.85, 4.8, .3, BASALT, .12)
    # Fritted glass gallery bridges the motor court and its entrance.
    prism(m, LINK, 6, 14.4, MILK, "aeb1ad")
    soffit(m, LINK, 6, SLAB)
    prism(m, site([(-9.5, 27), (-.5, 4.8), (4.8, -13.5), (8, 0), (7, 16), (3, 29)]), 0, 6, DARK, False)
    rooms(m, site([(-9.5, 27), (-.5, 4.8), (4.8, -13.5)]), 0, .5, 3.4, 7, (2, 3, 5))
    w = m.wall(LINK[0], LINK[1])
    roof = m.wall(*[along(LINK[0], LINK[1], t) for t in (.13, .93)])
    a, b = roof.xy(0, -1.1), roof.xy(roof.length, -1.1)
    c, d = roof.xy(roof.length, -5.2), roof.xy(0, -5.2)
    m.prism([a, b, c, d], 14.4, 15, metal("d6dbda"), cap=SKYLIGHT)
    canopy = [w.xy(9, 3.6), w.xy(30, 3.6), w.xy(30, 0), w.xy(9, 0)]
    m.prism(canopy, 5.6, 5.85, FRAME, cap=SKYLIGHT, bottom=True)
    for s in (6, 15, 24, 33):
        x, y = w.xy(s, -1.3)
        m.column(x, y, 0, .65, 6, STONE, 10 if m.detail else 6, cap=False)
    x, y = w.xy(20, 1)
    m.light(x, y, 4, 9, "ffcc8c")
    # Ballroom wing with its long rooflight, then the tilted glass cube.
    prism(m, BALLROOM, 0, 13.6, LIMESTONE, "8d8f8b")
    parapet(m, BALLROOM, 13.6, LIMESTONE, (0, 1, 2))
    m.prism(site([(-22.5, 38.6), (-20.6, 31.8), (-2.6, 37), (-4.6, 43.8)]), 13.6, 14.5, FRAME, cap=SKYLIGHT)
    prism(m, site([(-2.2, 45.2), (1.4, 34.2), (11.6, 35.8), (8.8, 48.4)]), 0, 5.4, DARK, False)
    m.prism(CUBE_LOW, 5.4, 18, FRIT, cap=SKYLIGHT, roof=CUBE_TOP)
    soffit(m, CUBE_LOW, 5.4, STONE)
    north = m.wall(CUBE_LOW[3], CUBE_LOW[0])
    north.box(north.length/2, 0, north.length+.3, 1.7, 12.2, LIMESTONE, .1)
    # Timber screens and tables glow in a few bays behind the glass.
    for i, z in ((0, 6.2), (1, 10.4), (3, 6.2), (4, 10.4), (2, 13.8)):
        t0, t1 = (z-5.4)/12.6, (z+2.7-5.4)/12.6
        low, high = [m.wall(along(CUBE_LOW[2], CUBE_TOP[2], t), along(CUBE_LOW[3], CUBE_TOP[3], t))
                     for t in (t0, t1)]
        s0, s1 = [low.length*(i+q)/5 for q in (.08, .92)]
        r0, r1 = [high.length*(i+q)/5 for q in (.08, .92)]
        m.quad(low.pt(s0, z, .08), low.pt(s1, z, .08), high.pt(r1, z+2.7, .08), high.pt(r0, z+2.7, .08),
               warm("b98a58"))
    for (p, q) in zip(CUBE_LOW, CUBE_TOP):
        m.beam((*p, 5.4), (*q, 18), .17, FRAME, 4)
    m.edge(CUBE_TOP, 18, .17, FRAME, 4)
    if not m.detail:
        return
    mullions(m, LOBBY, 0, 7.4, 2.4, FRAME, (0, 1, 2))
    mullions(m, JEWEL, 4.8, 16.6, 1.5, FRAME, (0, 1, 2))
    stripes(m, JEWEL, 4.8, 16.6, 3.9, FRAME, .16, (0, 1, 2), .1)
    stripes(m, MARBLE, 5.2, 17.8, 1.4, JOINT, .14, (0, 1, 2))
    mullions(m, LINK, 6, 14.4, .85, STONE, (0, 1), .12)
    stripes(m, BALLROOM, 0, 13.6, 1.7, JOINT, .07, (0, 1, 4), .04)
    for j in (1, 2):
        for i in range(1, 6):
            p, q = [along(r[j], r[(j+1) % 4], i/6) for r in (CUBE_LOW, CUBE_TOP)]
            m.beam((*p, 5.4), (*q, 18), .06, FRAME, 4)
    for t in (1/3, 2/3):
        m.edge([along(p, q, t) for p, q in zip(CUBE_LOW, CUBE_TOP)], 5.4+12.6*t, .08, FRAME, 4)
    for i in range(1, 12):
        p, q = along(a, b, i/12), along(d, c, i/12)
        m.beam((*p, 15.02), (*q, 15.02), .07, FRAME, 4)


def heritage(m):
    """Rebuilt brick row houses at Simcoe and Adelaide."""
    prism(m, HERITAGE, 0, 9.8, RED, "a9a69f")
    parapet(m, HERITAGE, 9.8, LINTEL, (0, 2))
    prism(m, GABLED, 0, 9.8, RED, False)
    s, e, n, w = GABLED
    west, east = along(s, w, .5), along(e, n, .5)
    ridge = 13.4
    m.quad((*s, 9.8), (*e, 9.8), (*east, ridge), (*west, ridge), SLATE)
    m.quad((*n, 9.8), (*w, 9.8), (*west, ridge), (*east, ridge), SLATE)
    m.tri((*e, 9.8), (*n, 9.8), (*east, ridge), TIMBER)
    m.tri((*w, 9.8), (*s, 9.8), (*west, ridge), TIMBER)
    # Contemporary white glazed rooftop room set back over the Simcoe front.
    m.prism(site([(-15.6, -13.5), (-11.4, -27.6), (-6, -26), (-10.2, -11.9)]), 9.8, 12.8,
            glass("aebfc1"), cap="e5e6e1")
    for k, (wall, count) in enumerate(((m.wall(s, e), 5), (m.wall(w, s), 3),
                                       (m.wall(*HERITAGE[:2]), 7), (m.wall(e, n), 3))):
        pitch = wall.length/count
        for f in range(3):
            for i in range(count):
                on = (k*3+f*5+i*4) % 11 < 2
                if not (m.detail or on):
                    continue
                c, z = pitch*(i+.5), 1.1+f*3.05
                wall.panel(c, z, 1.05, 1.75, warm("a99b7f") if on else DARK, .08)
                if m.detail:
                    wall.panel(c, z+1.75, 1.35, .24, LINTEL, .1)
                    wall.panel(c, z-.14, 1.2, .14, LINTEL, .1)
                    wall.panel(c, z+.85, 1.05, .07, LINTEL, .1)
        wall.panel(wall.length/2, 9.45, wall.length, .35, TIMBER, .1)


def court(m):
    """Motor court off Simcoe Street, inside the property line."""
    m.cap(site([(-28.2, 25), (-17.9, -11), (-6.6, -8.2), (-17.4, 28.4)]), .05, pavers("8d908f"))
    bed = site([(-23.6, 18), (-17.4, -3.6), (-15.2, -3), (-21.2, 18.7)])
    m.prism(bed, .05, .5, "a5a7a3", cap=GREEN)
    if m.detail:
        for i in range(7):
            x, y = along(along(bed[0], bed[1], (i+.5)/7), along(bed[3], bed[2], (i+.5)/7), .5)
            m.ellipsoid(x, y, .8, .85, .85, .75, "5b7046", 7, 4)
    for t in (.25, .75):
        x, y = along(along(bed[0], bed[1], t), along(bed[3], bed[2], t), .5)
        m.tree(x, y, .5, 4.6, "pine")


def build(m):
    shaft(m)
    balconies(m)
    crown(m)
    podium(m)
    heritage(m)
    court(m)
