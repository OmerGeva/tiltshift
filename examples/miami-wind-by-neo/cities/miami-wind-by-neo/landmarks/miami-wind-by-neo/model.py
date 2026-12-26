"""Wind by Neo, 350 South Miami Avenue. Metres from the lidar site origin."""
from math import cos, hypot, radians, sin
from art import glass, leaf, metal, turf, warm, water


POD = [(-39.7, -26), (-34.4, -26), (-34.4, -27.9), (-28.7, -27.9), (-28.7, -30.3),
       (41.8, -28.2), (40.9, 27), (-13.7, 24.4), (-13.7, 9.6), (-39.7, 9.6)]
SITE = [(-42.5, -26.1), (-34.5, -26.1), (-34.5, -28), (-28.8, -28), (-28.8, -30.4),
        (42, -28.3), (41.3, 27.2), (-13.8, 24.6), (-18, 21), (-24.5, 22.9), (-28.6, 23.7),
        (-32.7, 22.9), (-36.5, 19.8), (-39.1, 15.7), (-40.4, 11), (-42.5, 9.7)]
PLACE = dict(name="Wind by Neo", at=[-80.19416, 25.77056], group="attraction", angle=0,
             view=[0, -2, 60, 18.05, 60, -32], detail=70, replace=[SITE],
             lot=dict(ground=[(-43.6, -27.2), (-35.6, -27.2), (-35.6, -29.1), (-29.9, -29.1),
                              (-29.9, -31.5), (43.1, -29.4), (42.4, 28.3), (-14.5, 25.8),
                              (-28.6, 24.9), (-33.4, 24), (-37.5, 20.6), (-40.2, 16.2),
                              (-41.5, 10.8), (-43.6, 10.8)], surface="plaza"))

WHITE, SHADE, EDGE = "f1f2ee", "d5d9d8", "fbfbf7"
GREY, DECK, ROOF = "a3a7ab", "cfcbc2", "c9cdcc"
TEAL, PANE, DARK = glass("4d9396"), glass("3b6f76"), glass("343f45")
RAIL, GREEN_RAIL = metal("b4babd"), glass("8fc4c1")
STEEL, LOUVER = metal("aeb5b7"), metal("3c4144")
LAMP = warm("8b8f84")
MIST = glass("a9bfbf")  # window and wall together, seen from afar

FLOOR, FIRST, FLOORS, DECK_Z, ROOF_Z = 2.97, 28.3, 31, 26.7, 120.7
TURN = radians(33)


def T(u, v):
    """Bays step along two axes, 33 degrees from the street grid."""
    return u*cos(TURN)-v*sin(TURN), u*sin(TURN)+v*cos(TURN)


# Counterclockwise outer line. Each corner names the edge that follows it:
# w white wall, b balcony, c curved balcony, g ribbon of glass.
SOUTH = [(-18.2, 12.7), (-18.2, 6.7), (-14.8, 6.7), (-14.8, 2.65), (-8.2, 2.65),
         (-8.2, -.9), (-5.1, -.9), (-5.1, -7.5), (.85, -7.5), (.85, -13.6),
         (6.65, -13.6), (6.65, -18.7), (9.25, -18.7), (9.25, -22.5), (16.35, -22.5)]
NORTH = [(36.6, -10.5), (29.05, -10.5), (29.05, -3.5), (25.2, -3.5), (25.2, -.7),
         (20.6, -.7), (20.6, 5.3), (14.4, 5.3), (14.4, 11.5), (8.1, 11.5), (8.1, 14.7),
         (4.7, 14.7), (4.7, 21.7), (.9, 21.7), (.9, 25.2), (-5, 25.2)]
OUTER = ([(T(*p), "wb"[i % 2]) for i, p in enumerate(SOUTH)] +
         [(T(16.35, -30.4), "c"), ((33.9, -14.8), "c"), ((37.3, -11.8), "g"),
          ((39.6, -8), "g"), ((40.9, -4), "g"), ((41.2, 0), "g"), ((40.6, 4.5), "c"),
          ((39.2, 8), "c")] +
         [(T(*p), "wb"[i % 2]) for i, p in enumerate(NORTH[:-1])] +
         [(T(*NORTH[-1]), "w"), ((-21.3, 20.7), "c"), ((-24.5, 22.7), "c"),
          ((-28.6, 23.5), "w"), ((-32.6, 22.7), "g"), ((-36.3, 19.6), "g"),
          ((-38.9, 15.6), "g"), ((-40.2, 11), "g"), ((-39.6, 7), "g"), ((-38, 3.9), "w"),
          ((-35, 1.3), "c"), ((-30.6, -.2), "c"), ((-26.5, -.5), "c")])
RING = [p for p, _ in OUTER]
N = len(OUTER)


def inward(ring, d):
    """Move every edge inward by d and join the edges again."""
    result = []
    for i, p in enumerate(ring):
        (ax, ay), (bx, by) = ring[i-1], ring[(i+1) % len(ring)]
        a, b = hypot(p[0]-ax, p[1]-ay), hypot(bx-p[0], by-p[1])
        n1 = (-(p[1]-ay)/a, (p[0]-ax)/a)
        n2 = (-(by-p[1])/b, (bx-p[0])/b)
        k = d/max(.35, 1+n1[0]*n2[0]+n1[1]*n2[1])
        result.append((p[0]+(n1[0]+n2[0])*k, p[1]+(n1[1]+n2[1])*k))
    return result


def recess(i):
    """The room wall behind balcony edge i. Neighboring curves share a joint."""
    a, b = RING[i], RING[(i+1) % N]
    length = hypot(b[0]-a[0], b[1]-a[1])
    nx, ny = -(b[1]-a[1])/length*1.7, (b[0]-a[0])/length*1.7
    a, b = (a[0]+nx, a[1]+ny), (b[0]+nx, b[1]+ny)
    if OUTER[i][1] == "c":
        joint = inward(RING, 1.7)
        if OUTER[i-1][1] == "c":
            a = joint[i]
        if OUTER[(i+1) % N][1] == "c":
            b = joint[(i+1) % N]
    return a, b


BACK = {i: recess(i) for i in range(N) if OUTER[i][1] in "bc"}


def occupied(floor, bay):
    n = (floor*7919+bay*104729+floor*bay*31+977) & 0xffff
    n = (n ^ n >> 7)*40503 & 0xffff
    return (n ^ n >> 5) % 100 < 14


def upright(m, a, b, z, top, tint):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def screen(m, path, z, top, tint=WHITE, t=.4, loop=False):
    """A thin wall with two faces and a coping. Outside is on the right."""
    for a, b in zip(path, path[1:]+(path[:1] if loop else [])):
        d = hypot(b[0]-a[0], b[1]-a[1])
        nx, ny = -(b[1]-a[1])/d*t, (b[0]-a[0])/d*t
        c, e = (a[0]+nx, a[1]+ny), (b[0]+nx, b[1]+ny)
        upright(m, a, b, z, top, tint)
        upright(m, e, c, z, top, SHADE)
        m.quad((*a, top), (*b, top), (*e, top), (*c, top), EDGE)


def openings(i, length):
    """Window center and width along a wall. Center 0 to 1."""
    kind = OUTER[i][1]
    if kind == "g":
        return [(.5, length-.75)]
    if kind == "w":
        if length < 2.6:
            return []
        return [(.72 if i < 16 else .3, 1.45)] if length < 5 else [(.3, 1.45), (.72, 1.45)]
    return [(.5, length*(.78 if kind == "b" else .9))]


def tower(m):
    bays = 0
    for i, (p, kind) in enumerate(OUTER):
        q = RING[(i+1) % N]
        balcony = kind in "bc"
        a, b = BACK[i] if balcony else (p, q)
        low = 0 if min(p[0], q[0]) < -14.5 and (p[1]+q[1])/2 > 9.7 else DECK_Z
        first = -8 if low == 0 else 0
        if balcony:
            upright(m, a, b, low, ROOF_Z, GREY if kind == "b" else SHADE)
            if OUTER[i-1][1] != "c":
                upright(m, p, a, low, ROOF_Z, WHITE)
            if OUTER[(i+1) % N][1] != "c":
                upright(m, b, q, low, ROOF_Z, WHITE)
        else:
            upright(m, a, b, low, ROOF_Z, WHITE)
        face = m.wall(a, b)
        tint = PANE if kind == "b" else TEAL
        for t, width in openings(i, face.length):
            bays += 1
            s = face.length*t
            if not m.detail:
                face.panel(s, low+1, width, ROOF_Z-low-1.8, MIST if kind == "w" else tint, .06)
            for f in range(first, FLOORS):
                z = FIRST+f*FLOOR
                lit = occupied(f, bays)
                h = 2.2 if kind != "w" else 1.75
                sill = .12 if balcony else .42 if kind == "g" else .66
                if kind == "g" and lit:
                    # One room behind part of a wide ribbon.
                    face.panel(s-width*.25, z+sill, width*.46, h, LAMP, .11)
                elif lit:
                    face.panel(s, z+sill, width*(.55 if balcony else 1), h, LAMP, .11)
                if m.detail:
                    face.panel(s, z+sill, width, h, tint, .06)
                    if kind == "g":
                        face.panel(s, z+sill, .13, h, WHITE, .14)
        for f in range(first, FLOORS):
            z = FIRST+f*FLOOR
            if balcony:
                if m.detail:
                    m.quad((*p, z), (*q, z), (*b, z), (*a, z), SHADE)
                    upright(m, p, q, z-.3, z+.02, EDGE)
                    upright(m, p, q, z+.12, z+1.08, RAIL if kind == "b" else GREEN_RAIL)
                else:
                    upright(m, p, q, z-.3, z+.7, SHADE if kind == "b" else GREEN_RAIL)
            elif kind == "g" and (m.detail or f % 2):
                h = .27 if m.detail else .6
                face.panel(face.length/2, z+.03-h, face.length, h, EDGE, .16)
    # The top slab closes the bays, with a step to the parapet behind it.
    m.sides(RING, ROOF_Z-.35, RING, ROOF_Z, EDGE)
    m.cap(RING, ROOF_Z, ROOF)


WEST = [(-29.4, 23), (-33.2, 21), (-36.3, 17.5), (-38.2, 13.5), (-38.8, 10),
        (-38.2, 6.3), (-36.8, 3.6), (-34.8, 1.7)]
WEST_LIP = [(-29.6, 23.5), (-33.5, 22), (-36.9, 18.7), (-39.2, 14.7), (-40.2, 11),
            (-39.6, 7), (-38, 3.9), (-35, 1.3)]
EAST = [(28.5, -13.5), (31.3, -13), (34.2, -11.2), (37, -7.8), (38.9, -4), (39.5, -.5),
        (38.9, 3.5), (37.3, 6.6), (34.4, 9.4)]
EAST_LIP = [(30, -15.6), (32.8, -15.2), (36, -13), (39.2, -8.8), (40.9, -4), (41.2, 0),
            (40.6, 4.5), (39.2, 8), (36, 10.5)]


def shed(m, ring, low, high):
    """A long equipment cover. It rises gently toward the east."""
    a, b, c, d = ring
    inner = inward(ring, .5)
    zs = (low, high, high, low)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*inner[i], ROOF_Z), (*inner[j], ROOF_Z), (*inner[j], zs[j]-.3),
               (*inner[i], zs[i]-.3), GREY)
        m.quad((*ring[i], zs[i]-.35), (*ring[j], zs[j]-.35), (*ring[j], zs[j]),
               (*ring[i], zs[i]), STEEL)
    m.quad((*a, low), (*b, high), (*c, high), (*d, low), metal("dde2e3"))
    if m.detail:
        # The open joint down the middle.
        def mid(p, q, t):
            return p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
        m.quad((*mid(a, d, .47), low+.05), (*mid(b, c, .47), high+.05),
               (*mid(b, c, .53), high+.05), (*mid(a, d, .53), low+.05), "565d61")


def crown(m):
    parapet = inward(RING, 2.1)
    # Straight stepped parapets between the two curved screens.
    south = parapet[1:14]
    north = parapet[24:38]
    for path in (south, north):
        screen(m, path, ROOF_Z, 123.35, t=.3)
    for arc, lip, loops in ((WEST, WEST_LIP, [[(-34.8, 1.7), (-26.9, 5.8)], [(-24.8, 15.8), (-29.4, 23)]]),
                            (EAST, EAST_LIP, [[(34.4, 9.4), (25.6, 3.75)], [(23.75, -5), (28.5, -13.5)]])):
        screen(m, arc, ROOF_Z, 129)
        for path in loops:
            screen(m, path, ROOF_Z, 129)
        for j, (a, b) in enumerate(zip(arc, arc[1:])):
            c, d = lip[j], lip[j+1]
            m.quad((*c, 125.5), (*d, 125.5), (*b, 125.5), (*a, 125.5), EDGE)
            upright(m, c, d, 125.1, 125.5, EDGE)
            face = m.wall(a, b)
            face.panel(face.length/2, ROOF_Z+.7, face.length-.7, 3.4, TEAL, .08)
    # Folded screens midway along the roof.
    screen(m, [(-6.2, -4), (6.2, 3.8), (-1.2, 16), (-7.6, 11.9)], ROOF_Z, 125.1, t=.35)
    screen(m, [(20, 6.8), (16.2, 12.4), (8.8, 7), (10.2, 4.6)], ROOF_Z, 124.6, t=.35)
    screen(m, [(9.3, .9), (7, -.6), (11.3, -8), (18, -3.9)], ROOF_Z, 124.6, t=.35)
    shed(m, [(-26.5, 6.3), (-3.8, 1.2), (-2.4, 10), (-25.3, 15.5)], 127.1, 129)
    shed(m, [(10, -1.2), (29, -5.9), (30.3, 2.4), (11.3, 6.6)], 126.9, 128.6)
    slope = -.22
    m.box(-30.4, 12.2, ROOF_Z, 5.2, 4.6, 3.8, GREY, slope, "d9d3bf", bottom=False)
    m.box(1, 5.3, ROOF_Z, 4.6, 4.2, 3.7, GREY, slope, "d9d3bf", bottom=False)
    m.box(33.3, -2.8, 123, 3.6, 13.2, 4.7, STEEL, slope, bottom=False)
    for t in (-4.1, 0, 4.1):
        x, y = 33.3-t*sin(slope), -2.8+t*cos(slope)
        m.column(x, y, 127.7, 1.6, .25, "41484c", 12 if m.detail else 6)
        if m.detail:
            m.column(x, y, 127.95, .4, .12, STEEL, 6)
            for a in range(5):
                m.box(x+.8*cos(a*1.257), y+.8*sin(a*1.257), 127.97, 1.3, .3, .05, STEEL,
                      a*1.257, bottom=False)


def lofts(m, a, b, top, seed, bays):
    """Three double-height stories with ledges and tall glazing."""
    face = m.wall(a, b)
    step = (face.length-1.6)/bays
    for level, z in enumerate((5.2, 11.6, 18)):
        h = min(5.2, top-z-.8)
        for i in range(bays):
            s = .8+(i+.5)*step
            width = step-(1.3 if i % 3 else 2)
            face.panel(s, z+.35, width, h, TEAL, .06)
            if occupied(level*3+seed, i):
                face.panel(s-width*.23, z+.4, width*.44, 2.2, LAMP, .11)
            if m.detail:
                face.panel(s, z+2.9, width, .35, WHITE, .14)
                face.panel(s, z+.35, .13, h, WHITE, .15)
                if (i+level) % 3 == 1:
                    face.box(s, z+2.95, width, .9, .2, EDGE, .45)
                    face.panel(s, z+3.15, width, .9, GREEN_RAIL, .9)
        face.box(face.length/2, z-.1, face.length, 1.1, .3, EDGE, .5)
        face.panel(face.length/2, z+.2, face.length, .95, GREEN_RAIL, 1)
    for i in range(bays):
        face.panel(.8+(i+.5)*step, .3, step-1, 3.7, DARK, .06)


def podium(m):
    for i, a in enumerate(POD):
        if i not in (7, 8, 9):
            upright(m, a, POD[i+1], 0, DECK_Z, WHITE)
    upright(m, POD[9], POD[0], 0, DECK_Z, WHITE)
    upright(m, POD[7], (-17.6, 20.8), 0, DECK_Z, WHITE)
    m.cap(POD[:8]+[(-17.6, 20.8)]+POD[8:], DECK_Z, DECK)
    # Lower ledge on the west front.
    m.box(-41.1, -8.2, 0, 2.8, 35.6, 23.8, WHITE, top=EDGE, bottom=False)
    screen(m, [(-39.7, 1), *POD[:8]], DECK_Z, 27.7, t=.3)
    lofts(m, (-42.5, 9.6), (-42.5, -26), 23.8, 41, 8)
    lofts(m, POD[5], POD[6], 26.7, 67, 12)
    # Garage and shops on the north side. Distances run from the east corner.
    north = m.wall(POD[6], POD[7])
    for r in range(7):
        z = 5.9+r*2.97
        for s in (26.2, 35.2):
            north.panel(s, z, 8.4, 1.65, LOUVER, .07)
            if m.detail:
                for t in (-2.1, 0, 2.1):
                    north.panel(s+t, z, .13, 1.65, GREY, .12)
        if m.detail:
            north.panel(18.8, z+.2, 1.1, 1.1, SHADE, .07)
            north.panel(north.length/2, z-.62, north.length, .09, SHADE, .05)
    north.panel(3.4, 5.9, 4.6, 19, TEAL, .07)
    north.panel(13.4, 5.9, 3.2, 17.2, TEAL, .07)
    if m.detail:
        for r in range(1, 6):
            for s, w in ((3.4, 4.6), (13.4, 3.2)):
                north.panel(s, 5.6+r*3.1, w, .4, WHITE, .13)
    north.panel(30.7, .3, 17.5, 4, TEAL, .07)
    north.panel(9, .2, 13.5, 4.2, DARK, .07)
    # South garage face. A restrained pattern stands in for its concrete panels.
    south = m.wall(POD[4], POD[5])
    south.panel(33, 5.4, 48, 20, "e3e5e1", .06)
    if m.detail:
        for k in range(1, 8):
            south.panel(9+k*6, 5.4, .09, 20, "c6cac8", .1)
        for k in range(1, 7):
            south.panel(33, 5.4+k*2.86, 48, .09, "c6cac8", .1)
    for s in (14, 23, 32, 41):
        south.panel(s, .4, 6.4, 3.4, DARK, .07)


POOL = [(-12.5, -16.3), (-8.1, -22.9), (-3.5, -20.9), (0, -26.3), (3.8, -24.6), (6.3, -26.3),
        (11, -20.6), (5.9, -12.5), (0, -15.9), (-3.8, -10.9)]
LAWNS = [[(-37.8, -5), (-37.8, 2), (-33.5, -.8), (-34.2, -3.2)],
         [(-28.3, -4.8), (-23.6, -11.3), (-20.2, -9.6), (-24.5, -2.6), (-26, -2.4)],
         [(-22.4, -14.8), (-19.2, -18.8), (-15.6, -16.3), (-18.8, -12)],
         [(-26, -28.3), (-15, -27.8), (-12.8, -26.2), (-17, -19.2)],
         [(-17.5, -4.6), (-9.6, -9.6), (-4.4, -6.2), (-6.4, -5.8), (-12.6, -6.4)]]


def garden(m):
    z = DECK_Z
    m.cap(inward(POOL, -.45), z+.07, EDGE)
    m.cap(POOL, z+.14, water("63cbd6"))
    for ring in LAWNS:
        m.cap(ring[::-1] if area(ring) < 0 else ring, z+.08, turf("7f9b5a"))
    m.box(13, 23.2, z, 40, 4.2, .6, WHITE, .047, leaf("5f7d47"), bottom=False)
    m.box(-34, -18, z, 5, 6, 2.7, WHITE, .5, "a98260", bottom=False)
    m.box(-32.2, -25.8, z, 3.6, 3, 4.5, WHITE, 0, SHADE, bottom=False)
    m.box(34, -24.6, z, 3.4, 5.4, 4.6, WHITE, 0, SHADE, bottom=False)
    m.box(25, -21, z, 9, 2.6, .8, WHITE, .5, leaf("5f7d47"), bottom=False)
    for i in range(9 if m.detail else 5):
        x = -3+i*(3.1 if m.detail else 6.2)
        m.tree(x, 22.6+(i % 2)*1.1, z+.5, 7.1+(i*5 % 4)*.6, "palm")
    for x, y, h in ((-31.5, -9, 5), (-28.8, -22, 5.2), (28, -18.2, 4.6), (22, -22.8, 4.3)):
        m.tree(x, y, z+.2, h, "palm")
    if m.detail:
        for x, y, n in ((-27.2, -7.2, 5), (-21.2, -15.6, 3), (-20.5, -23.8, 5), (16.5, -14.5, 6)):
            for k in range(n):
                m.box(x+k*.86, y-k*1.32, z+.3, 2, .7, .2, "efe6cf", .58, bottom=False)
        for k in range(6):
            m.box(35.8, -13-k*1.25, z+.3, 2, .7, .2, "5a86b8", 0, bottom=False)
    for x, y in ((-6, -18.5), (4, -19.5)):
        m.light(x, y, z+.6, 8, "7fdfe8")
    for x, y in ((-24, -13), (22, -17), (-34, -6)):
        m.light(x, y, z+2, 6, "ffcf96")


def area(ring):
    return sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(ring, ring[1:]+ring[:1]))


def build(m):
    tower(m)
    crown(m)
    podium(m)
    garden(m)
    for x in (0, 10, 32):
        m.light(x, 27, 2.6, 7, "ffd29a")
