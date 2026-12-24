"""Knight Library, Eugene. Original geometry in the USGS survey's local frame.

Site coordinates below are metres east/north of the Oregon pack origin and
survey elevations (NAVD88). S() and Z() move them to the object anchor.
"""
from math import cos, pi, sin, sqrt, tau
from art import brick, glass, lit, metal, standing_seam, window

OX, OY, OZ = -382.0, -202.0, 138.97
PLACE = dict(name='Knight Library', at=[-123.07776633, 44.04318203], angle=0,
             group='attraction', view=[0, 4, 6, 17.75, 52, 152], detail=70,
             replace=[], anchor=[11, 48, 17])

OLD = brick("795047")          # 1937 brick
NEW = brick("85524a")          # 1966 and 1994 brick
CAST = "c0917e"       # pink cast stone
PALE = "d2ac96"       # upper stage of the additions
CREAM = "dcd6c2"
SASH = "ece5d0"
GREEN = metal("437a6c")
TEAL = standing_seam("6fa596")
GREY = "b4b3ad"
WHITE = "dedfda"
DARK = "39444b"
GRAVEL = "88705a"
DOOR = "3b3a33"


def S(ring):
    return [(x-OX, y-OY) for x, y in ring]


def Z(z):
    return z-OZ


def rect(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def inset(ring, d):
    """Mitred inward offset for a counterclockwise footprint."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        u, v = bx-ax, by-ay
        k = sqrt(u*u+v*v); u, v = u/k, v/k
        p, q = cx-bx, cy-by
        k = sqrt(p*p+q*q); p, q = p/k, q/k
        t = 1+u*p+v*q
        out.append((bx+d*(-v-q)/t, by+d*(u+p)/t))
    return out


def block(m, ring, base, deck, top, wall, roof, cope=None, t=.38, hole=None):
    """Walls, coping and a recessed roof deck. Elevations are absolute."""
    ring = S(ring)
    inner = inset(ring, t)
    m.sides(ring, Z(base), ring, Z(top), wall)
    m.cap(ring, Z(top), cope or CAST, [inner[::-1]])
    m.sides(inner[::-1], Z(deck), inner[::-1], Z(top), wall)
    m.cap(inner, Z(deck), roof, [S(hole)[::-1]] if hole else [])


def face(m, a, b):
    """Wall from a to b with the exterior on its right."""
    return m.wall(*S([a, b]))


def solid(m, x0, x1, y0, y1, z0, z1, tint, top=None):
    m.box((x0+x1)/2-OX, (y0+y1)/2-OY, Z(z0), x1-x0, y1-y0, z1-z0, tint, top=top, bottom=False)


def band(m, f, z, h, depth, tint, s0=0, s1=None):
    s1 = f.length if s1 is None else s1
    if m.detail or depth > .25:
        f.box((s0+s1)/2, Z(z), s1-s0, depth*2, h, tint)
    else:
        f.panel((s0+s1)/2, Z(z), s1-s0, h, tint, depth)


def lit_room(key, i):
    return (key*37+i*i*13+i*29) % 11 < 3


def pane(key, i):
    return window("e8bd7c") if lit_room(key, i) else glass("33444b")


def opening(m, f, s, z, w, h, fill, frame=SASH, cols=3, rows=5, sill=True):
    if m.detail or frame == SASH:
        f.panel(s, Z(z), w, h, frame, .07)
    f.panel(s, Z(z)+.11, w-.24, h-.22, fill, .15)
    if m.detail:
        for j in range(1, cols):
            f.panel(s-w/2+w*j/cols, Z(z)+.1, .055, h-.2, frame, .19)
        for j in range(1, rows):
            f.panel(s, Z(z)+h*j/rows, w-.2, .10 if j*2 in (rows, rows+1) else .05, frame, .20)
        if sill:
            f.box(s, Z(z)-.13, w+.24, .36, .13, CAST)


def modern(m, f, s, z, w, h, fill):
    opening(m, f, s, z, w, h, fill, GREEN, 2 if w < 2.6 else 4, 2 if h < 3 else 4, False)


def diamond(m, f, s, z, w, h):
    """The square relief panels between the attic windows."""
    if not m.detail:
        return
    for u, v, ww, hh in ((0, 0, w, .1), (0, h-.1, w, .1), (-w/2+.05, 0, .1, h), (w/2-.05, 0, .1, h)):
        f.panel(s+u, Z(z)+v, ww, hh, "b98970", .06)
    c, k, d = Z(z)+h/2, .30, .1
    m.quad(f.pt(s-k, c, d), f.pt(s, c-k, d), f.pt(s+k, c, d), f.pt(s, c+k, d), "a97764")


def attic(m, f, n, key, margin=1.2, z=149.4):
    """Pale upper stage: two string courses, windows alternating with panels."""
    band(m, f, z-.15, .5, .20, CAST)
    band(m, f, z+.75, .22, .12, CAST)
    band(m, f, 153.75, .28, .14, CAST)
    band(m, f, 154.42, .25, .24, GREEN)
    step = (f.length-2*margin)/n
    for i in range(n):
        s = margin+(i+.5)*step
        if i % 2 == 0:
            modern(m, f, s, 150.75, min(1.9, step*.62), 2.6, pane(key, i))
        else:
            diamond(m, f, s, 150.75, min(2.8, step*.75), 2.6)


def low_front(m, f, n, key, basement=False, skip=(), panels=True):
    """Ground-floor order that ties the 1937 wings and front together."""
    # Keep trim over .1 m from local zero, where the map grounds vertices.
    band(m, f, 139.13, .45, .13, CAST)
    band(m, f, 143.25, .22, .16, CAST)
    band(m, f, 145.12, .42, .24, CAST)
    if m.detail:
        # Tan rowlock courses alternate with the darker brick.
        for z in (140.05, 140.75, 141.45, 142.15, 142.85):
            f.panel(f.length/2, Z(z), f.length, .11, "ad7a59", .035)
    step = f.length/n
    for i in range(n):
        s = (i+.5)*step
        if i in skip:
            continue
        opening(m, f, s, 140.3, min(1.55, step*.58), 2.7, pane(key, i))
        if panels:
            f.panel(s, Z(143.72), min(1.9, step*.66), 1.05, CAST, .07)
            if m.detail:
                f.panel(s, Z(143.90), min(1.6, step*.54), .69, "b47c69", .10)
        if basement:
            opening(m, f, s, 137.35, min(1.55, step*.58), 1.3, pane(key+3, i), rows=3)


def cornice(m, f, crest=False):
    """Corbel arcade, tile squares and cresting. Portrait heads are omitted."""
    L = f.length
    band(m, f, 152.98, .22, .30, CAST)
    band(m, f, 154.08, .25, .34, CAST)
    band(m, f, 154.45, .25, .22, CAST)
    if not m.detail:
        f.panel(L/2, Z(152.4), L, .58, "a56f5f", .10)
        return
    n = round(L/.86)
    f.panel(L/2, Z(152.34), L, .64, "5f3c36", .05)
    for i in range(n+1):
        s = min(max(i*L/n, .12), L-.12)
        f.box(s, Z(152.40), .30, .44, .58, CAST)
    for i in range(n):
        s = (i+.5)*L/n
        f.panel(s, Z(153.52), .27, .27, "ded6bd", .06)
    if crest:
        for i in range(8):
            f.box(.2+i*(L-.4)/7, Z(154.7), .55, .3, .3, CAST, -.2)


def entrance(m, f, s):
    """Deep cast-stone portal with bronze grille doors and stepped landing."""
    f.box(s, Z(138.7), 4.3, .32, 4.35, CAST)
    f.panel(s, Z(139.45), 3.1, 3.25, "77483d", .20)
    f.panel(s, Z(139.45), 2.25, 3.05, "474a40", .26)
    f.panel(s, Z(141.75), 1.95, .62, window("e3b06b"), .32)
    for i in (-1, 1):
        f.panel(s+i*.52, Z(139.55), .88, 2.02, glass("4b5650"), .32)
        if m.detail:
            for j in range(-1, 2):
                f.panel(s+i*.52+j*.25, Z(139.55), .05, 2.02, DOOR, .37)
            for j in range(5):
                f.panel(s+i*.52, Z(139.75)+j*.4, .88, .05, DOOR, .38)
    f.panel(s, Z(143.72), 3.9, 1.05, CAST, .1)
    # Landing, broad treads, and brick cheek walls carrying bronze lanterns.
    f.box(s, Z(137.4), 6.2, 3.6, 2.0, "b9b1a2", 1.8)
    for j in range(5 if m.detail else 2):
        k = j if m.detail else j*2.2
        f.box(s, Z(137.4), 5.0, .46 if m.detail else 1.05, 1.72-.28*k, "aaa395", 3.83+.42*k)
    for i in (-1, 1):
        f.box(s+i*3.15, Z(137.4), .8, 4.1, 2.75, OLD, 2.2, top=CAST)
        x, y = f.xy(s+i*3.15, 3.8)
        m.box(x, y, Z(140.15), .52, .52, .85, lit("ffe0a0"), top="4f6b5d", bottom=False)
        m.box(x, y, Z(141.0), .66, .66, .16, "4f6b5d")
        m.light(x, y, Z(140.7), 6, "ffc27a")


def balcony(m, f, s):
    rings = []
    for d, z in ((.35, 144.05), (.95, 144.5), (.95, 145.82)):
        k = .72 if d < .5 else 1.12
        rings.append([f.pt(s-k, Z(z), 0), f.pt(s-k*.55, Z(z), d), f.pt(s+k*.55, Z(z), d), f.pt(s+k, Z(z), 0)])
    for a, b in zip(rings, rings[1:]):
        for i in range(3):
            m.quad(a[i], a[i+1], b[i+1], b[i], CAST)
    m.quad(*rings[-1], CAST)
    m.quad(*rings[0][::-1], CAST)


def historic(m):
    west = [(-408.6, -175.9), (-380.3, -175.9), (-380.3, -150), (-393.5, -150), (-393.5, -147.5),
            (-397.4, -147.5), (-397.4, -140.7), (-408.6, -140.7)]
    east = [(-361.4, -176.6), (-343.4, -176.6), (-343.4, -172), (-332.6, -172), (-332.6, -140.75),
            (-344.4, -140.75), (-344.4, -147.5), (-348.2, -147.5), (-348.2, -150), (-361.4, -150)]
    block(m, west, 135.8, 144.5, 145.55, OLD, GREY)
    block(m, east, 135.8, 144.5, 145.55, OLD, GREY)
    core = [(-394.1, -161.4), (-380.9, -161.4), (-380.9, -171.9), (-360.8, -171.9), (-360.8, -166.3),
            (-347.6, -166.3), (-347.6, -146.8), (-357.1, -146.8), (-357.1, -147.6), (-384.7, -147.6),
            (-384.7, -146.8), (-394.1, -146.8)]
    court = rect(-374.9, -366.9, -170.9, -161.6)
    block(m, core, 136, 153, 153.8, OLD, GREY, hole=court)
    well = S(court)[::-1]
    m.sides(well, Z(149.9), well, Z(153), CREAM)
    m.cap(S(court), Z(149.9), GREY)
    # Taller parapet follows the ornamental north block only.
    for x0, x1, y0, y1 in ((-394.1, -384.7, -147.26, -146.8), (-384.7, -357.1, -148.06, -147.6),
                           (-357.1, -347.6, -147.26, -146.8), (-394.1, -393.64, -161.4, -147.26),
                           (-348.06, -347.6, -161.4, -147.26)):
        solid(m, x0, x1, y0, y1, 153.8, 154.7, CAST)
    block(m, rect(-394.05, -380.3, -166.3, -160.8), 143, 149, 149.8, OLD, GREY)

    nw = face(m, (-384.7, -146.8), (-394.1, -146.8))
    ne = face(m, (-347.6, -146.8), (-357.1, -146.8))
    mid = face(m, (-357.1, -147.6), (-384.7, -147.6))
    for f, key in ((nw, 2), (ne, 5)):
        low_front(m, f, 1, key, skip=(0,))
        entrance(m, f, f.length/2)
        cornice(m, f)
        c = f.length/2
        opening(m, f, c, 146.55, 1.9, 1.9, pane(key, 1))
        opening(m, f, c, 150.15, 1.9, 1.75, pane(key, 2))
        for i in (-1, 1):
            opening(m, f, c+i*1.75, 150.15, .8, 1.75, pane(key, 2), cols=2)
    # Seven tall reading-room windows under blank plaques.
    low_front(m, mid, 7, 7)
    cornice(m, mid, True)
    band(m, mid, 145.6, .2, .2, CAST)
    step = mid.length/7
    for i in range(7):
        s = (i+.5)*step
        lamp = i in (1, 3, 4)
        mid.panel(s, Z(145.8), 2.45, 5.35, CAST, .07)
        mid.panel(s, Z(145.9), 1.85, 4.95, window("e2b474") if lamp else glass("2f4448"), .13)
        if m.detail:
            for u in (-.62, -.42, .42, .62):
                mid.panel(s+u, Z(145.9), .065, 4.95, "6f827a", .18)
            for z in (146.9, 147.1, 149.2, 149.95, 150.3):
                mid.panel(s, Z(z), 1.85, .065, "6f827a", .19)
            for u in (-1.08, 1.08):
                mid.box(s+u, Z(145.8), .25, .42, 5.3, CAST)
            mid.box(s, Z(151.0), 2.45, .42, .22, CAST)
        mid.panel(s, Z(151.42), 2.3, .72, CAST, .09)
        if m.detail:
            mid.panel(s, Z(151.51), 2.08, .54, "d6a28b", .12)
        if i in (2, 3, 4):
            balcony(m, mid, s)

    # Outer wing elevations and their inner returns.
    f = face(m, (-408.6, -140.7), (-408.6, -175.3))
    low_front(m, f, 11, 1, basement=True, skip=())
    f.box(17.3, Z(136.3), 3.1, .5, 2.55, CAST)
    f.panel(17.3, Z(136.4), 2.2, 2.2, SASH, .30)
    for u in (-.5, .5):
        f.panel(17.3+u, Z(137.05), .72, 1.35, glass("4d5655"), .36)
    low_front(m, face(m, (-397.4, -140.7), (-408.6, -140.7)), 3, 4, basement=True)
    low_front(m, face(m, (-332.6, -140.75), (-344.4, -140.75)), 3, 8)
    low_front(m, face(m, (-332.6, -172), (-332.6, -140.75)), 10, 6)
    low_front(m, face(m, (-397.4, -147.5), (-397.4, -140.7)), 2, 9)
    low_front(m, face(m, (-344.4, -140.75), (-344.4, -147.5)), 2, 3)
    low_front(m, face(m, (-343.4, -172), (-332.6, -172)), 3, 2)
    for f, key in ((face(m, (-394.1, -146.8), (-394.1, -161.4)), 4),
                   (face(m, (-347.6, -161.4), (-347.6, -146.8)), 7)):
        cornice(m, f)
        for i, s in enumerate((2.6, 7.3, 12.0)):
            opening(m, f, s, 146.5, 1.6, 1.8, pane(key, i))
            if i == 1:
                for u, w in ((-1.55, .75), (0, 1.7), (1.55, .75)):
                    opening(m, f, s+u, 150.15, w, 1.7, pane(key, 4), cols=2)
            else:
                opening(m, f, s, 150.15, 1.5, 1.7, pane(key, i+5))
    f = face(m, (-394.1, -161.4), (-380.9, -161.4))
    for i in range(4):
        opening(m, f, 3+i*2.4, 150.35, 1.25, 1.7, pane(8, i))
    f = face(m, (-360.8, -166.3), (-347.6, -166.3))
    for i in range(4):
        opening(m, f, 2.7+i*2.6, 150.2, 1.25, 1.9, pane(3, i))
        opening(m, f, 2.7+i*2.6, 146.5, 1.25, 1.9, pane(5, i))

    # Dish on the west roof. Its bowl is an open, tilted, faceted disc.
    cx, cy = S([(-404.6, -164.7)])[0]
    m.column(cx, cy, Z(144.5), .22, 1.7, "8a8d8a", 7)
    c = (cx+.35, cy+.25, Z(146.0))
    rim = []
    n = 16 if m.detail else 10
    for i in range(n):
        a = tau*i/n
        u, v = 1.9*cos(a), 1.9*sin(a)
        # Plane normal points southwest and upward.
        rim.append((cx-.15+.707*u-.40*v, cy-.15-.707*u-.40*v, Z(146.45)+.825*v))
    for a, b in zip(rim, rim[1:]+rim[:1]):
        m.tri(c, a, b, "a39a8d")
        m.tri(c, b, a, "a87964")
    feed = (cx-1.2, cy-1.2, Z(147.55))
    for i in (0, n//3, 2*n//3):
        m.wire(rim[i], feed, .04, "777a77")


def stack(m):
    """1950 stack volume and the 1966 block with its 1990s rooftop storey."""
    main = [(-420, -225.3), (-333.7, -225.3), (-333.7, -176), (-370, -176), (-370, -175.3), (-420, -175.3)]
    m.sides(S(main), Z(135.8), S(main), Z(149.2), NEW)
    m.cap(S(main), Z(149.2), WHITE)
    upper = [(-420, -225.3), (-333.7, -225.3), (-333.7, -176), (-348.3, -176), (-348.3, -195.9),
             (-354.9, -195.9), (-354.9, -204.4), (-405.2, -204.4), (-405.2, -175.3), (-420, -175.3)]
    block(m, upper, 149.2, 153.8, 154.65, PALE, DARK, GREEN, t=.6)
    if m.detail:
        # Pale membrane joints, read on the overhead image and spaced by eye.
        for i in range(27):
            x = -418+i*3.15
            y1 = -176.6 if x < -406 or x > -347.5 else -196.8 if x > -354.1 else -205.2
            solid(m, x-.07, x+.07, -224.6, y1, 153.8, 153.86, "a9b2b1")
    # Historic rear mass, elevator tower and stack extension.
    block(m, rect(-380.85, -360.85, -183.1, -171.3), 143, 151.2, 151.9, OLD, GREY)
    block(m, rect(-385.5, -380.3, -182.8, -174.8), 144, 151.6, 152.0, OLD, GREY)
    solid(m, -374.8, -367.0, -176.2, -170.7, 149.9, 155.95, CREAM, GREY)
    f = face(m, (-374.8, -176.2), (-367, -176.2))
    for z in (152.1, 154.1):
        opening(m, f, 3.9, z, 1.0, 1.2, glass("3e5054"), sill=False, rows=2)
    block(m, rect(-392.6, -375.0, -194.0, -182.2), 149.1, 153.3, 153.7, OLD, GREY)
    dark = [(-375.6, -195.8), (-348.0, -195.8), (-348.0, -182.5), (-361.5, -182.5), (-361.5, -188), (-375.6, -188)]
    block(m, dark, 149.1, 153.1, 154.05, OLD, "77736c")
    for x0, x1, y0, y1, z0, z1 in ((-373.7, -370.6, -187.2, -183.5, 151.2, 154.2),
                                   (-368.1, -365.2, -187.2, -183.5, 151.2, 154.2),
                                   (-364.6, -362.2, -186.5, -183.7, 151.2, 153.2),
                                   (-377.5, -364, -181.3, -178.8, 151.2, 152.4),
                                   (-355.5, -352.8, -191.0, -188.2, 153.1, 154.6),
                                   (-357.8, -353.9, -170.3, -167.6, 144.5, 146.4),
                                   (-359.9, -349.9, -174.6, -171.6, 144.5, 146.0)):
        solid(m, x0, x1, y0, y1, z0, z1, metal("a9b2b3"), "c9cecb")
        if m.detail:
            cx, cy = S([((x0+x1)/2, (y0+y1)/2)])[0]
            m.column(cx, cy, Z(z1), .75, .12, "5a6467", 10)
    # Measured shaft rising from the east wall.
    solid(m, -334.3, -330.3, -191.9, -185.7, 138.5, 157.1, NEW, GREY)
    solid(m, -334.5, -330.15, -192.05, -185.55, 156.6, 157.15, PALE, GREY)

    # Three glazed tiers beside the west garden.
    f = face(m, (-408.6, -175.3), (-420, -175.3))
    for i, s in enumerate((2.0, 5.3, 8.8)):
        for j, z in enumerate((138.0, 141.7, 145.5)):
            modern(m, f, s, z, 1.8 if i != 1 else .85, 2.5, pane(6+j, i))
    attic(m, f, 3, 4, .5)
    attic(m, face(m, (-420, -175.3), (-420, -225.3)), 11, 5)
    attic(m, face(m, (-333.7, -176), (-343.4, -176)), 2, 2, .5)
    f = face(m, (-333.7, -176), (-343.4, -176))
    for j, z in enumerate((141.4, 145.3)):
        modern(m, f, 5.0, z, 1.8, 2.4, pane(9, j))
    f = face(m, (-333.7, -225.3), (-333.7, -192.05))
    attic(m, f, 7, 8)
    attic(m, face(m, (-333.7, -185.55), (-333.7, -176)), 2, 3, .5)
    # Brick recessed panels and plinth openings on the cemetery side.
    for i in range(5):
        s = 3.7+i*6.4
        for z in (143.0, 146.2):
            f.panel(s, Z(z), 5.1, 2.6, "6d433c", .05)
            f.box(s, Z(z)-.2, 5.3, .32, .2, CAST)
        if i % 2 == 0:
            modern(m, f, s, 143.15, 3.0, 1.8, pane(4, i))
    for a, b in (((-420, -225.3), (-411.9, -225.3)), ((-347.1, -225.3), (-333.7, -225.3))):
        attic(m, face(m, a, b), 2, 6, .5)
    for a, b in (((-405.2, -204.4), (-354.9, -204.4)),):
        f = face(m, b, a)
        for i in range(9):
            modern(m, f, 3+i*5.5, 150.4, 1.7, 2.1, pane(3, i))
    f = face(m, (-405.2, -204.4), (-405.2, -175.3))
    for i in range(5):
        modern(m, f, 3+i*5.6, 150.4, 1.7, 2.1, pane(8, i))


def kincaid(m):
    """1994 west pavilion: a brick bar and its octagonal north stair hall."""
    bar = rect(-433.0, -419.4, -221.9, -178.1)
    block(m, bar, 135.5, 148.7, 150.0, NEW, "bba58c", PALE)
    f = face(m, (-433, -193.8), (-433, -221.9))
    for z, h in ((148.5, .8), (149.55, .45)):
        band(m, f, z, h, .2, PALE)
    band(m, f, 141.8, .25, .12, CAST)
    for i in range(6):
        s = 2.4+i*4.65
        modern(m, f, s, 142.5, 2.3, 2.2, pane(2, i))
        modern(m, f, s, 145.6, 2.3, 2.2, pane(5, i))
        if i < 4:
            modern(m, f, s, 138.55, 2.3, 2.4, pane(7, i))
        else:
            f.panel(s, Z(138.7), 3.3, 2.8, "63716a", .08)
            if m.detail:
                for j in range(5):
                    f.panel(s, Z(139.1)+j*.48, 3.3, .06, "47544f", .12)
    for a, b, n in (((-419.4, -178.1), (-433, -178.1), 3), ((-433, -221.9), (-420, -221.9), 3)):
        f = face(m, a, b)
        band(m, f, 148.5, .8, .2, PALE)
        band(m, f, 149.55, .45, .2, PALE)
        for i in range(n):
            s = f.length*(i+.5)/n
            for j, z in enumerate((139.3, 142.5, 145.6)):
                modern(m, f, s, z, 1.7, 2.1, pane(j+4, i))
    cx, cy = -426.4, -187.5
    def octagon(r):
        return [(cx+r*cos(pi/8+i*pi/4), cy+r*sin(pi/8+i*pi/4)) for i in range(8)]
    # Only the west facets emerge from the bar, so the shared walls stay buried.
    hall = [(-431, -194.3), (-431, -180.9), (-433.1, -180.9), (-434.8, -183.3), (-434.8, -191.9), (-433.1, -194.3)]
    m.prism(S(hall), Z(135.5), Z(150.0), NEW, "bba58c")
    for a, b, w in ((hall[3], hall[4], 1.9), (hall[2], hall[3], 1.3), (hall[4], hall[5], 1.3)):
        f = face(m, a, b)
        band(m, f, 148.5, .8, .16, PALE)
        for u in ((-2.4, 0, 2.4) if w > 1.5 else (0,)):
            for j, z in enumerate((138.7, 142.5, 145.6)):
                modern(m, f, f.length/2+u, z, w, 2.5, pane(j+3, int(u)+3))
    r0, r1 = S(octagon(6.0)), S(octagon(3.4))
    m.sides(r0, Z(148.7), r0, Z(150.6), PALE)
    m.sides(r0, Z(150.6), r1, Z(152.45), standing_seam("5c6a6c"))
    m.cap(r1, Z(152.45), "6e7a7b")
    x, y = cx-OX, cy-OY
    m.column(x, y, Z(152.45), .75, 1.6, metal("5b696b"), 8, .6)
    m.column(x, y, Z(154.05), .16, 2.65, metal("85908f"), 6, .06)


def south(m):
    """1994 reading rooms: paired pavilions, low bay front and seam-clad attic."""
    for x0, x1 in ((-411.9, -408.4), (-350.6, -347.1)):
        block(m, rect(x0, x1, -246.3, -224.7), 137.5, 149.2, 150.0, NEW, WHITE, PALE)
    block(m, rect(-409, -350, -254.7, -224.7), 138, 153.8, 154.6, PALE, WHITE, PALE)
    block(m, rect(-397, -362, -262.9, -254.1), 138.5, 149.2, 150.0, NEW, "b7a48d", PALE)
    # The broad central clerestory is a flat roof behind seam-metal walls.
    block(m, rect(-404.9, -354.2, -247.5, -224.7), 153.7, 159.35, 159.9, TEAL, GRAVEL, GREEN)
    f = face(m, (-404.9, -247.5), (-354.2, -247.5))
    for i in range(5):
        modern(m, f, f.length/2+(i-2)*2.3, 155.4, 2.15, 2.0, pane(4, i))
    for x0, x1 in ((-411.9, -396.4), (-362.6, -347.1)):
        c = 2.5
        plan = [(x0, -245.7), (x0, -266+c), (x0+c, -266), (x1-c, -266), (x1, -266+c), (x1, -245.7)]
        block(m, plan, 138.5, 153.8, 154.6, NEW, WHITE, PALE)
        key = 3 if x0 < -400 else 6
        for k, (a, b) in enumerate(zip(plan, plan[1:])):
            f = face(m, a, b)
            L = f.length
            band(m, f, 142.75, .3, .12, CAST)
            band(m, f, 148.05, .5, .16, PALE)
            band(m, f, 152.15, 1.5, .10, PALE)
            band(m, f, 153.65, .95, .26, PALE)
            wide = [(L/2, 4.2)] if L < 12 else [(L*.25, 4.2), (L*.72, 4.2)]
            if L < 5:
                wide = [(L/2, 1.9)]
            for j, z in enumerate((143.25, 148.8)):
                h = 4.2 if j == 0 else 3.0
                for i, (s, w) in enumerate(wide):
                    modern(m, f, s, z, w, h, pane(key+j*2, k*2+i))
                    if L >= 9 and L < 12:
                        for u in (-3.45, 3.45):
                            modern(m, f, s+u, z, .8, h, pane(key+j*2, k*2+i))
        # Shallow square hip, ventilator and lightning mast above each room.
        cx = -404.4 if x0 < -400 else -354.9
        x, y = cx-OX, -257.2-OY
        base = [(x-5.4, y-5.4), (x+5.4, y-5.4), (x+5.4, y+5.4), (x-5.4, y+5.4)]
        top = [(x+(a-x)*.12, y+(b-y)*.12) for a, b in base]
        m.sides(base, Z(153.8), base, Z(154.9), PALE)
        m.sides(base, Z(154.9), top, Z(158.2), standing_seam("56636a"))
        m.box(x, y, Z(158.15), 1.3, 1.3, 1.3, metal("4c5659"), bottom=False)
        m.column(x, y, Z(159.4), .09, 3.5, metal("9ba5a5"), 6, .05)
    # Five glazed bays alternating with four deep, brick-framed recesses.
    f = face(m, (-396.4, -262.9), (-362.6, -262.9))
    band(m, f, 148.9, .55, .2, PALE)
    band(m, f, 149.7, .32, .25, PALE)
    for i in range(9):
        s = f.length*(i+.5)/9
        if i % 2 == 0:
            modern(m, f, s, 143.2, 2.7, 4.4, pane(9, i//2))
        else:
            for u in (-1.35, 1.35):
                f.box(s+u, Z(141.5), .65, 1.8, 6.9, NEW, .85, top=PALE)
            f.box(s, Z(147.6), 2.05, 1.8, .8, NEW, .85, top=PALE)
            f.panel(s, Z(142.4), 2.05, 5.2, glass("26343a"), .08)
    f = face(m, (-396.4, -254.7), (-362.6, -254.7))
    band(m, f, 153.7, .3, .18, CAST)
    for i in range(5):
        modern(m, f, f.length*(i+.5)/5, 150.65, 2.1, 1.7, pane(5, i))
        if i:
            diamond(m, f, f.length*i/5, 150.6, 2.6, 2.0)
    # Side strips: vertical openings below, small attic lights above.
    for a, b, c, d, key in (((-347.1, -245.7), (-347.1, -225.3), (-350, -245.7), (-350, -225.3), 4),
                            ((-411.9, -225.3), (-411.9, -245.7), (-409, -225.3), (-409, -245.7), 8)):
        f, g = face(m, a, b), face(m, c, d)
        band(m, f, 148.9, 1.1, .16, PALE)
        for i in range(3):
            s = f.length*(i+.5)/3
            modern(m, f, s, 143.1, 1.8, 5.0, pane(key, i))
            modern(m, g, s, 150.7, 1.9, 1.7, pane(key+2, i))
        band(m, g, 153.7, .3, .16, CAST)


def build(m):
    historic(m)
    stack(m)
    kincaid(m)
    south(m)
