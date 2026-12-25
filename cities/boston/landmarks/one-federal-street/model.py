"""One Federal Street, a 1975 granite and glass tower on a full block podium.

The local frame is unrotated: +x east, +y north, from the centre of the block.
Corners and roof levels come from the city's two survey volumes. Bay counts,
window bands and the entrance follow public photos and are drawn by eye.
"""
from math import hypot, pi
from zlib import crc32

from art import along, curtain, edges, glass, lit, metal, window

PLACE = dict(name="One Federal Street", at=[-71.0569, 42.35608], angle=0,
             group="tower", view=[-3, -16, 62, 17.05, 58, 47], detail=60,
             replace=[[(-25.4, -62.6), (20.2, -56.6), (16.9, -7), (14, 17),
                       (3.4, 66.4), (-28.2, 62.4)]])

# Tower corners, counterclockwise from the southwest.
T = [(-27.21, -12.49), (13.79, -6.93), (6.07, 50.55), (-28.65, 45.79)]
# The podium is flush with the tower on Federal and Devonshire streets.
SW, SE, NE, NW = (-25.9, -63.5), (20.75, -57.35), (3.95, 67.15), (-28.85, 63.15)
P = [SW, SE, T[1], T[2], NE, NW, T[3], T[0]]
BAYS = (7, 10, 6, 10)

GRANITE = "cdbba5"
BAND = "c2af99"
PODIUM = "c8b49e"
COPING = "dedad1"
JOINT = "57493f"
PANE = glass("567590")
SKY = glass("6487a3")
DEEP = glass("35475a")
TEAL = glass("78a5a7")
LOUVER = "85786b"
ROOM = window("5d7a94")
MULLION = metal("56616b")

FLOOR = 3.6
LOW, LOUVERS, MAIN, RECESS, CROWN, TOP = 39.2, 50.0, 57.2, 147.2, 152.2, 159.6
SPANDREL = 1.3
TERRACE = 34.7


def inset(ring, d):
    """Offset every side of a counterclockwise ring inward by d metres."""
    out = []
    n = len(ring)
    for i in range(n):
        a, b, c = ring[i-1], ring[i], ring[(i+1) % n]
        ux, uy = b[0]-a[0], b[1]-a[1]
        vx, vy = c[0]-b[0], c[1]-b[1]
        p, q = hypot(ux, uy), hypot(vx, vy)
        ux, uy, vx, vy = ux/p, uy/p, vx/q, vy/q
        k = d/(1+ux*vx+uy*vy)
        out.append((b[0]+k*(-uy-vy), b[1]+k*(ux+vx)))
    return out


def ledge(m, ring, inner, z, tint, down=False):
    """A flat margin between two rings, seen from above or below."""
    for (a, b), (c, d) in zip(edges(ring), edges(inner)):
        if down:
            m.quad((*b, z), (*a, z), (*c, z), (*d, z), tint)
        else:
            m.quad((*a, z), (*b, z), (*d, z), (*c, z), tint)


def occupied(face, floor, bay):
    """The same few rooms are lit at each scale."""
    return crc32(f"{face}/{floor}/{bay}".encode()) % 100 < 15


def band(m, ring, inner, z, top, tint):
    m.sides(ring, z, ring, top, tint)
    if m.detail:
        ledge(m, ring, inner, top, tint)
        ledge(m, ring, inner, z, tint, True)


def tower(m):
    core = inset(T, .34)
    deep = inset(T, 2.1)
    # The planted ninth floor sits behind a row of deep openings.
    m.prism(T, 30.4, 35.2, GRANITE, cap=BAND)
    m.prism(deep, 35.2, LOW, DEEP, cap=False)
    ledge(m, T, core, LOW, BAND, True)
    m.prism(core, LOW, RECESS, PANE, cap=False)
    levels = [LOW+FLOOR*i for i in range(3)]+[MAIN+FLOOR*i for i in range(25)]
    for z in levels:
        band(m, T, core, z, z+SPANDREL, GRANITE)
    band(m, T, core, LOUVERS, LOUVERS+1.2, GRANITE)
    grille = inset(T, .2)
    m.sides(grille, LOUVERS+1.2, grille, MAIN, LOUVER)
    # Deep top storey, then a solid crown with a narrow grille.
    m.prism(T, RECESS-.05, RECESS+.4, GRANITE, cap=BAND)
    m.prism(deep, RECESS+.4, CROWN, TEAL, cap=False)
    m.cap(T[::-1], CROWN, BAND)
    m.sides(T, CROWN, T, TOP, GRANITE)

    walls = m.walls(T)
    for f, (w, n) in enumerate(zip(walls, BAYS)):
        step = w.length/n
        for i in range(n+1):
            s = min(max(step*i, .43), w.length-.43)
            for z, top in ((35.2, LOW), (RECESS+.4, CROWN)):
                w.box(s, z, .86, 2.1, top-z, GRANITE, -1.05)
            if m.detail:
                w.box(s, LOW, .8, .3, RECESS-LOW, GRANITE, .0)
                w.panel(s, 35.2, .13, TOP-35.2, JOINT, .19)
            else:
                w.panel(s, LOW, .8, RECESS-LOW, GRANITE, .15)
        w.panel(w.length/2, CROWN+1, w.length-.5, 2.1, "85786b", .07)
        for k, z in enumerate(levels):
            for i in range(n):
                if occupied(f, k, i):
                    half = 1 if (k+i+f) % 2 else -1
                    w.panel(step*(i+.5)+half*step*.215, z+SPANDREL+.1,
                            step*.385, FLOOR-SPANDREL-.2, ROOM, -.2)
        if m.detail:
            for i in range(n):
                w.panel(step*(i+.5), LOW, .09, LOUVERS-LOW, MULLION, -.17)
                w.panel(step*(i+.5), MAIN, .09, RECESS-MAIN, MULLION, -.17)
            for j in range(11):
                w.panel(w.length/2, LOUVERS+1.42+j*.52, w.length-.9, .2, "a69685", -.1)
        # Steel braces show behind the mechanical louvers on the short sides.
        if f in (0, 2):
            for i in (1, n-1):
                a = w.pt(step*i, MAIN-.25, 0)
                for j in (-1, 1):
                    b = w.pt(step*(i+j*.92), LOUVERS+1.35, 0)
                    m.beam(b, a, .2, "a08d79", 4)


def crown(m):
    rim = inset(T, .55)
    roof = TOP-1
    ledge(m, T, rim, TOP, COPING)
    for (a, b) in edges(rim[::-1]):
        m.quad((*a, roof), (*b, roof), (*b, TOP), (*a, TOP), COPING)
    well = [(-23.81, -5.61), (-21.09, -8.09), (7.11, -4.13), (9.35, -1.29),
            (8.43, 5.87), (-24.45, 1.47)]
    m.cap(rim, roof, COPING, holes=[well[::-1]])
    # A tan membrane with clipped corners and a pale walkway at the hoist.
    field = [(-24.5, 2.1), (8.35, 6.5), (6.95, 16.3), (4.9, 18.7), (-6.4, 17.1),
             (-6.8, 20.3), (4.4, 21.9), (5.8, 24.2), (3.5, 43.6), (.4, 46.4),
             (-21.9, 43.4), (-25.4, 40)]
    m.cap(field, roof+.07, "b9ad9e")
    # The open cooling well. Survey floor and fan heights.
    floor = 152.7
    for a, b in edges(well[::-1]):
        m.quad((*a, floor), (*b, floor), (*b, roof), (*a, roof), "8a8177")
    m.cap(well, floor, "4a4d4c")
    turn = .14
    for x, y in ((-10.2, -2.1), (-3.1, -1.2), (4.35, -.2)):
        m.box(x, y, floor, 6.4, 6.6, 158-floor, "bdb7ac", turn, bottom=False)
        m.column(x, y, 158, 2.36, 1.85, "c5beb3", 16 if m.detail else 10, cap="37393a")
        if m.detail:
            for i in range(4):
                m.box(x, y, 159.86, 4.4, .42, .07, "a79a8b", i*pi/4+.2, bottom=False)
            m.column(x, y, 159.86, .5, .2, "857a70", 8)
    m.box(-17.5, -2.5, floor, 2.8, 3.5, 3, "aaa8a0", turn, bottom=False)
    if m.detail:
        for x in (-20.7, -14.9, -6.6, .65):
            m.box(x, -2.35+.14*(x+7), 157.7, .4, 8, .5, "b5a28d", turn)
        # Window hoist parked on its rails, plus small hatches and vents.
        m.box(-1.2, 19.6, roof+.05, 11, .32, .3, "8f9698", turn)
        m.box(-1, 21, roof+.05, 11, .32, .3, "8f9698", turn)
        m.box(-.6, 20.4, roof+.35, 9.6, 1.5, 1.35, "7f898d", turn)
        for x, y, u, v, h in ((-9.3, 31, 2.4, 1.6, 1), (-9.8, 24.7, 2.2, 2.4, .5),
                              (-15.4, 23.2, 1.5, 1.5, .8), (-10.6, 18, 1.4, 1, .8),
                              (-10.4, 37.1, 1.3, 1.3, .7), (.8, 12.5, 2, 1.2, .5)):
            m.box(x, y, roof+.05, u, v, h, "cfc5ae", turn, bottom=False)
    for p in inset(T, 1.4):
        m.column(*p, roof, .11, 1.9, lit("ff5a4b"), 6)
        m.light(*p, roof+1.9, 4, "ff5a4b", True)


def notch(ring):
    """Cut the open Franklin and Federal corner out of the street storey."""
    a, b, c = ring[0], ring[1], ring[2]
    south = along(b, a, 13.3/hypot(a[0]-b[0], a[1]-b[1]))
    east = along(b, c, 5.4/hypot(c[0]-b[0], c[1]-b[1]))
    corner = (south[0]+east[0]-b[0], south[1]+east[1]-b[1])
    return [a, south, corner, east]+ring[2:]


def podium(m):
    street = notch(inset(P, .55))
    m.prism(street, -1.6, 13.4, curtain("465a66"), cap=False)
    m.prism(P, -1.6, .35, "8f8174", cap=BAND)
    strip = inset(P, 1.15)
    upper = inset(P, .28)
    m.prism(P, 13.4, 15.7, PODIUM, bottom=True)
    m.prism(strip, 15.7, 19.3, DEEP, cap=False)
    m.prism(P, 19.3, 20.6, PODIUM, bottom=True)
    m.prism(upper, 20.6, 30.4, SKY, cap=False)
    m.sides(P, 30.4, P, 31.2, PODIUM)
    ledge(m, P, upper, 30.4, BAND, True)

    walls = m.walls(P)
    panes = (16, 18, 20, 6, 12, 6, 20, 18)
    for f, (w, n) in enumerate(zip(walls, panes)):
        step = w.length/n
        beside = f in (2, 6)       # the tower stands directly over these
        for i in range(1, n):
            if m.detail:
                w.panel(step*i, 20.6, .12, 9.8, MULLION, -.12)
                if not (f == 0 and i > n-5 or f == 1 and step*i < 5.6):
                    w.panel(step*i, .35, .13, 13.05, MULLION, -.36)
                w.panel(step*i, 15.7, .12, 3.6, "46505a", -.99)
            if beside and i % 2 == 0:
                w.box(step*i, .35, .8, .55, 13.05, PODIUM, -.27)
                w.box(step*i, 15.7, .8, 1.2, 3.6, PODIUM, -.6)
                w.box(step*i, 20.6, .7, .3, 9.8, PODIUM, -.14)
        if m.detail:
            for z in (23.85, 27.1):
                w.panel(w.length/2, z, w.length-.8, .13, MULLION, -.11)
            for z in (4.1, 8.6):
                if f:
                    start = 5.6 if f == 1 else .7
                    w.panel((start+w.length-.7)/2, z, w.length-.7-start, .16, MULLION, -.35)
        # Scattered rooms in the glazed floors.
        for k in range(3):
            for i in range(1, n-1):
                if f == 0 and not 2 <= i <= n-3:
                    continue
                if crc32(f"podium {f}/{k}/{i}".encode()) % 100 < 14:
                    w.panel(step*(i+.5), 20.75+3.25*k, step-.3, 2.95, ROOM, -.24)
        # Stone returns at the block corners.
        for s in ([.6] if f in (1, 5) else [w.length-.6] if f in (3, 7) else
                  [.6, w.length-.6] if f == 4 else []):
            low = 11 if f == 1 else .35
            w.box(s, low, 1.2, 1.1, 13.4-low, PODIUM, -.55)
            w.box(s, 15.7, 1.2, 1.1, 3.6, PODIUM, -.55)
            w.box(s, 20.6, 1.2, 1.1, 9.8, PODIUM, -.55)

    # Franklin Street: solid ends, a long clerestory and a retail opening.
    s = walls[0]
    n = s.length
    for a, b, z, top in ((n-4.2, n, 20.6, 30.4), (0, 4.8, 20.6, 30.4),
                         (n-16.2, n, 15.7, 19.3), (n-13.2, n, 11, 13.4),
                         (n-16.8, n-13.2, .35, 13.4), (0, 4.4, .35, 13.4)):
        s.box((a+b)/2, z, b-a, 1.2, top-z, PODIUM, -.6)
    # The recessed corner entrance with its single round column.
    m.column(*s.xy(n-.95, -.95), .35, .62, 10.65, metal("a9a6a0"), 12)
    x, y = s.xy(n-6.2, -3.6)
    m.column(x, y, .35, 2.75, 10.6, curtain("6d8490"), 18 if m.detail else 10,
             cap="9da3a5")
    if m.detail:
        # Wide granite panels on the solid parts of the Franklin Street wall.
        for a, b, courses, joints in ((n-13.2, n, (13.4, 15.7, 18.15), 4),
                                      (n-4.2, n, (20.6, 23.85, 27.1, 30.4), 1),
                                      (0, 4.8, (20.6, 23.85, 27.1, 30.4), 1),
                                      (0, n, (32.7,), 14)):
            for z in courses:
                s.panel((a+b)/2, z-.04, b-a-.1, .08, "9d8b79", .07)
            low, top = min(courses)-(2.3 if joints == 4 else 1.4 if joints == 14 else 0), max(courses)+1.9
            for i in range(1, joints+1):
                x0 = a+(b-a)*i/(joints+1)
                s.panel(x0, low, .08, top-low, "9d8b79", .07)
        for z in (3.3, 6.6, 9.9):
            m.column(x, y, z, 2.86, .2, metal("aab4b8"), 18)
        m.light(x, y-1, 3.4, 9, "ffd59a")
        for i in range(2):
            s.box(n-6.8, -.6, 12.2+.7*i, .5, .8-.25*i, "b5aca1", .24+.45*i)
        # Retail glazing: a transom and a low rail, with blank panels.
        s.box((4.4+n-16.8)/2, 8.7, n-21.2, .4, .5, MULLION, -.4)
        s.box((4.4+n-16.8)/2, 1.3, n-21.2, .1, .1, metal("8f989c"), .5)
        # Low granite landing beside the north bays of Federal Street.
        walls[2].box(walls[2].length*.75, -.9, 17.4, 1.5, 1.75, "c5baab", .77)
        for i in range(4):
            walls[2].box(walls[2].length*.75-8.9-.35*i, -.9, .36, 1.4, 1.5-.32*i,
                         "b5aa9c", .77)


def garden(m):
    """Podium roof: sloping side ledges, stone end walls and planted beds."""
    def offset(a, b, d):
        w = m.wall(a, b)
        return w.xy(0, -d), w.xy(w.length, -d)

    def deck(a, b, c, d, z, hole=None):
        # a-b is the street end, c-d follows the tower. b-c and d-a slope.
        b1, c1 = offset(b, c, 1.75)
        d1, a1 = offset(d, a, 1.75)
        ring = [a1, b1, c1, d1]
        m.quad((*b, 31.2), (*c, 31.2), (*c1, z), (*b1, z), BAND)
        m.quad((*d, 31.2), (*a, 31.2), (*a1, z), (*d1, z), BAND)
        m.cap(ring, z, "c3b8a7", holes=[hole[::-1]] if hole else ())
        # The street wall rises past the slopes as a squared fin.
        w = m.wall(a, b)
        w.box(w.length/2, 31.2, w.length, 1.25, z+.45-31.2, PODIUM, -.625, COPING)

    void = [(2.45, -54.05), (3.0, -58.5), (11.85, -57.25), (11.3, -52.85)]
    deck(SW, SE, T[1], T[0], TERRACE, void)
    deck(NE, NW, T[3], T[2], TERRACE)
    for a, b in edges(void[::-1]):
        m.quad((*a, 31.3), (*b, 31.3), (*b, TERRACE), (*a, TERRACE), BAND)
    m.cap(void, 31.3, DEEP)
    # Planting beds and the lawn. Their outlines are simplified.
    soil, lawn = "7d7a55", "6f9450"
    beds = [[(-23.7, -58.6), (-16.9, -52.4), (-17.9, -14.2), (-24.7, -15.1)],
            [(16.9, -55.8), (18.2, -55.6), (12.3, -11.4), (8.4, -11.9), (13.9, -50)],
            [(-22.5, -61), (1.8, -57.9), (1.5, -55.5), (-18, -57.9)],
            [(2.2, 54.6), (.4, 64.4), (-2.6, 64), (-.9, 54.2)],
            [(-26.6, 50.3), (-23.6, 50.7), (-23.7, 61.2), (-26.7, 60.9)]]
    for ring in beds:
        m.prism(ring, TERRACE, TERRACE+.5, "a99c8b", cap=soil)
    m.cap([(-12.2, -42.3), (6.8, -39.9), (4.1, -18.2), (-12.4, -20.3)], TERRACE+.06, lawn)
    if m.detail:
        # Slats over the ledge on Devonshire Street.
        w = m.wall(T[0], SW)
        for i in range(24):
            s = w.length*(i+.5)/24
            m.beam(w.pt(s, 31.35, -.05), w.pt(s, 34.55, -1.6), .1, "8d7d6c", 4)
    trees = [(-21, -18, 4.6), (-21, -23, 5.6), (-20.3, -28, 6.1), (-21, -33.5, 7),
             (-20.6, -39.5, 7.8), (-21.2, -45, 7.2), (-20.6, -50, 8),
             (15.7, -48.6, 7.8), (13.4, -39.4, 3.9), (12, -33, 3.2)]
    trees += [(11.1, -26, 2), (10, -18, 1.8), (-15.5, -58.3, 3), (-10.4, -57.9, 3.2),
              (-5.2, -57, 3.4), (-.3, -56.6, 3.3), (0, 59, 2.1), (-25.1, 55, 1.8)]
    for x, y, h in trees:
        m.tree(x, y, TERRACE+.45, h, "oak")


def build(m):
    podium(m)
    garden(m)
    tower(m)
    crown(m)
