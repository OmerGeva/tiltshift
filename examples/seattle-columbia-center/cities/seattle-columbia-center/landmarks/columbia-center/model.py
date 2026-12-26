"""Columbia Center, Seattle. Three black glass slabs stepping up around curved walls.

Heights are metres above Fourth Avenue. Outlines and levels come from USGS lidar.
"""
from math import atan2, cos, hypot, sin, tau
from art import ashlar, glass, metal, pavers, warm


def arc(a, mid, b, n):
    """Points from a to b on the circle through mid, both ends included."""
    (ax, ay), (bx, by), (cx, cy) = a, mid, b
    d = 2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    p, q, r = ax*ax+ay*ay, bx*bx+by*by, cx*cx+cy*cy
    ox = (p*(by-cy)+q*(cy-ay)+r*(ay-by))/d
    oy = (p*(cx-bx)+q*(ax-cx)+r*(bx-ax))/d
    s, m, e = (atan2(y-oy, x-ox) for x, y in (a, mid, b))
    turn = (e-s) % tau
    if (m-s) % tau > turn:
        turn -= tau
    radius = hypot(ax-ox, ay-oy)
    return [(ox+radius*cos(s+turn*i/n), oy+radius*sin(s+turn*i/n)) for i in range(n+1)]


# Roof levels of the three slabs, and the raised roofs set inside the upper two.
LOW, MID, TOP = 160.1, 223.2, 279.6
MID_ROOF, TOP_ROOF = 227.1, 284.0
DECK, WING, UPPER, PLANT = 14.5, 21.8, 24.8, 27.3
LOBBY = DECK+8.6
FLOOR = 3.717

WEST = arc((-24.2, 8.3), (-17.5, -9.3), (-21.7, -23.4), 10)
EAST = arc((2, -35.9), (8.9, -9), (-1.7, 22), 12)
NORTH = arc((23, 7.6), (12, 10.8), (5, 17.4), 8)
SOUTH = arc((3.3, -40.6), (11, -28.5), (22.5, -22.9), 8)
TALL = WEST[:-1]+[(-21.7, -23.4)]+EAST
MIDDLE = [(-13.7, -27.3), (-15.6, -30.6)]+SOUTH+[(28.9, -22.6), (28.4, 3.9), (20, 3.3), (12, 1.6), (6, .9), (0, -10)]
LOWEST = [(0, 2), (31, 2), (31, -13.6), (32.2, -13.6), (31.8, 7.6)]+NORTH+[(0, 17.8)]

WING_RING = [(-51.9, 5.2), (-32.2, -26.1), (-14.5, -21), (-14.5, 14.6), (-11.9, 15), (-6.1, 19.4),
             (-11.9, 29.1), (-22.8, 22.8), (-20.6, 19.2), (-38.3, 13.3)]
DECK_RING = [(-32.2, -26.1), (-16.1, -35), (5, -46.1), (38.3, -26.1), (36.6, -9), (34.6, 9.8),
             (24, 10.6), (15, 13.6), (8.4, 20.2), (-1, 25), (-6.1, 19.4), (-14, 0)]
STEP_A = [(-16.1, -35), (-21, -42.9), (-12.8, -55.4), (-4.4, -50.4)]
STEP_B = [(-16.1, -35), (-4.4, -50.4), (5, -46.1)]
COURT = [(-38.3, -.3), (-34.4, -5.9), (-29.2, -2.2), (-32.2, .8)]

PLACE = dict(name="Columbia Center", at=[-122.3307, 47.6046], angle=0, group="attraction",
             view=[-3, -10, 138, 16.6, 57, 38], detail=60,
             replace=[[(-51.9, 5.2), (-21, -42.9), (-12.8, -55.4), (38.3, -26.1), (36.6, -9),
                       (34.6, 9.8), (24, 10.6), (15, 13.6), (8.4, 20.2), (-1, 25), (-11.9, 29.1),
                       (-22.8, 22.8), (-38.3, 13.3)]],
             lot=dict(ground=[(-53.3, 5.2), (-22, -43.2), (-13.1, -56.8), (39.5, -26.7), (37.7, -9),
                              (35.6, 10.8), (24.3, 11.7), (15.6, 14.5), (9, 21.1), (-.8, 26.2), (-11.5, 30.5),
                              (-23.4, 23.7), (-38.8, 14.4)], surface="plaza"))

BLACK = glass("20232b")
SHADE = glass("2b2f38")
GRID = metal("5c616b")
BAND = metal("686a72")
ROOF = "85888b"
CROWN = metal("33363d")
GRANITE = ashlar("80625b")
GRANITE_LIGHT = ashlar("9d7d73")
PAVING = pavers("a08f86")
WHITE = metal("c6cbcc")
WING_ROOF = "b2b4b2"
STEEL = metal("a9afb3")
LEAF = "56764a"
OCCUPIED = [warm("47423d"), warm("514a42"), warm("3e3c3b")]


def occupied(face, bay, floor):
    """Same occupied rooms at both levels. Tenancies cluster on a few floors."""
    v = (face*7919+(bay//2)*104729+floor*15485863+bay*floor*31) % 1009
    busy = (floor*37+face*11) % 9 == 0
    return v < (170 if busy else 42)


def shell(m, key, ring, base, top, curved=False):
    """One run of facade. `ring` is an open path walked with the outside on its right."""
    first = int((base-LOBBY)/FLOOR+.999) if base > DECK else 0
    floors = [f for f in range(first, 80) if LOBBY+(f+1)*FLOOR < top-.6]
    start = LOBBY+first*FLOOR
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        s = w.length/2
        w.panel(s, base, w.length, top-base, BLACK, 0)
        w.panel(s, top-1.15, w.length, 1.15, CROWN, .06)
        bays = max(1, round(w.length/3.04))
        if curved:
            # The sweeping walls alternate a pale sill band with dark ribbon glass.
            step = 1 if m.detail else 2
            for f in floors[::step]:
                w.panel(s, LOBBY+f*FLOOR, w.length, 1.62*step**.5, BAND, .07)
        else:
            # The flat and convex walls carry one fine, even grid.
            step = 1 if m.detail else 5
            for f in floors[::step]:
                w.panel(s, LOBBY+f*FLOOR-.1, w.length, .2 if m.detail else .36, GRID, .08)
            if m.detail:
                for j in range(bays+1):
                    w.panel(min(max(j*w.length/bays, .11), w.length-.11), start, .19, top-start-1.15, GRID, .1)
        for f in floors:
            for j in range(bays):
                if occupied(key*17+i, j, f):
                    w.panel((j+.5)*w.length/bays, LOBBY+f*FLOOR+1.72, w.length/bays*.82, 1.55,
                            OCCUPIED[(f+j+i) % 3], .12)


def lobby(m, ring, tall=8.6, every=1):
    """Granite piers in front of a deep glazed ground storey."""
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        w = m.wall(a, b)
        s = w.length/2
        w.panel(s, DECK+tall-1.9, w.length, 1.9, GRANITE, .22)
        n = max(1, round(w.length/6))
        for j in range(n):
            t = (j+.5)*w.length/n
            if (i+j) % 3 == 1:
                w.panel(t, DECK+.5, w.length/n*.6, 3.1, warm("62564a"), .07)
            if i % every == 0:
                w.box(j*w.length/n+.7, DECK, 1.35, 1.1, tall-1.8, GRANITE_LIGHT, .3)


def tower(m):
    m.cap(TALL, TOP, ROOF)
    m.cap(MIDDLE, MID, ROOF)
    m.cap(LOWEST, LOW, ROOF)
    shell(m, 1, WEST, DECK, TOP, True)
    shell(m, 2, [EAST[-1], WEST[0]], DECK, TOP)
    shell(m, 3, [WEST[-1], (-13.7, -27.65)], DECK, TOP)
    shell(m, 4, [(-13.7, -27.65), EAST[0]], MID, TOP)
    for i, (a, b) in enumerate(zip(EAST, EAST[1:])):
        y = (a[1]+b[1])/2
        shell(m, 5+i, [a, b], MID if y < 1 else LOW if y < 17 else DECK, TOP)
    shell(m, 20, [(-13.7, -27.3), (-15.6, -30.6)], DECK, MID)
    shell(m, 21, [(-15.6, -30.6), SOUTH[0]], DECK, MID)
    shell(m, 22, SOUTH, DECK, MID, True)
    shell(m, 23, [SOUTH[-1], (28.9, -22.6)], DECK, MID)
    shell(m, 24, [(28.9, -22.6), (28.7, -13.6)], DECK, MID)
    shell(m, 25, [(28.7, -13.6), (28.4, 3.9)], LOW, MID)
    shell(m, 26, [(28.4, 3.9), (20, 3.3), (12, 1.6), (6, .9)], LOW, MID, True)
    shell(m, 27, [(28.7, -13.6), (32.2, -13.6)], DECK, LOW)
    shell(m, 28, [(32.2, -13.6), (31.8, 7.6)], DECK, LOW)
    shell(m, 29, [(31.8, 7.6), NORTH[0]], DECK, LOW)
    shell(m, 30, NORTH, DECK, LOW, True)
    shell(m, 31, [NORTH[-1], (0, 17.8)], DECK, LOW)
    for path in ([EAST[-1], WEST[0]], SOUTH, [SOUTH[-1], (28.9, -22.6), (28.7, -13.6)],
                 [(32.2, -13.6), (31.8, 7.6), NORTH[0]], NORTH, [WEST[-1], (-13.7, -27.65)]):
        lobby(m, path, every=1 if m.detail else 2)
    # The south slab stands on a low granite plinth instead of open piers.
    plinth = m.wall((-15.6, -30.6), SOUTH[0])
    plinth.panel(plinth.length/2, DECK, plinth.length, 2.5, GRANITE, .2)
    for z in (DECK+2.5, LOBBY-FLOOR):
        plinth.panel(plinth.length/2, z, plinth.length, .2, GRID, .21)
    if m.detail:
        for j in range(8):
            plinth.panel(min(max(j*plinth.length/7, .11), plinth.length-.11), DECK+2.5, .19, 6.1, GRID, .1)


def crown(m):
    upper = arc((-19.6, 6.4), (-13.4, -9), (-16.7, -21.8), 5) + arc((.3, -30.6), (5.4, -9), (-2.6, 16.9), 7)
    m.prism(upper, TOP, TOP_ROOF, CROWN, ROOF)
    m.prism([(11, -20.8), (18, -18.6), (25, -18.4), (24.8, .3), (12, -1.6), (11, -9)], MID, MID_ROOF, CROWN, ROOF)
    # Rooftop frame, dishes and masts. The highest return is 290.6 m.
    m.box(-4.5, -22.6, TOP_ROOF, 5.2, 5, 2.3, STEEL, -.5)
    m.box(-4.5, -22.6, 286.3, 3.4, 3.2, .35, CROWN, -.5)
    for x, y, h, r in ((-3.1, -22.6, 6.6, .17), (-5.5, -21.2, 6.3, .15), (-12.6, -25.4, 5.5, .15),
                       (-15.9, -6.6, 4.6, .14), (3.4, -23.4, 5, .14)):
        m.column(x, y, TOP_ROOF, r, h, STEEL, 4)
    for x, y, r in ((-11, -25, 1.05), (-8.2, -28.4, .95), (-9, -14, 1.1), (-15, -8.4, .9)):
        m.column(x, y, TOP_ROOF, .16, 1.1, STEEL, 4, cap=False)
        m.column(x, y, TOP_ROOF+1.05, .25, .75, WHITE, 8 if m.detail else 5, upper=r)
    for x, y, z in ((-3.1, -22.6, 290.35), (-12.6, -25.4, 289.3)):
        m.box(x, y, z, .45, .45, .25, warm("b24a3c"))
    if m.detail:
        # Window washing track round the raised roof, and its parked carriage.
        for a, b in zip(TALL, TALL[1:]+TALL[:1]):
            inner = [(x+(-6-x)*.13, y+(-8-y)*.1) for x, y in (a, b)]
            m.wire((*inner[0], TOP+.4), (*inner[1], TOP+.4), .12, STEEL)
        m.box(1.4, 12.2, TOP_ROOF, 2.6, 1.7, 1.2, STEEL, 1.2)
        for x, y in ((-12, 9), (-8.5, 4), (-9, -19)):
            m.box(x, y, TOP_ROOF, 2.4, 1.8, .7, ROOF, .5)


def storefront(m, a, b, z, top, key, bay=5.4, skin=GRANITE):
    """Granite wall with recessed-looking glass bays along a street."""
    w = m.wall(a, b)
    w.panel(w.length/2, z, w.length, top-z, skin, 0)
    n = max(1, round(w.length/bay))
    levels = max(1, int((top-z)/4.4))
    for j in range(n):
        t = (j+.5)*w.length/n
        for k in range(levels):
            h = (top-z)/levels
            on = (j*5+k*3+key) % 7 == 0
            w.panel(t, z+k*h+.55, w.length/n*.76, h-1.35, warm("5f5448") if on else SHADE, .06)
            if m.detail:
                w.panel(t, z+k*h+.55, .13, h-1.35, STEEL, .11)
        if m.detail:
            w.box(j*w.length/n+.45, z, .8, .5, top-z-.3, GRANITE_LIGHT, .08, top=False)


def base(m):
    # Terrace round the tower, and the two lower steps at Fourth and Cherry.
    m.cap(DECK_RING, DECK, PAVING)
    m.prism(STEP_A, 0, 4.6, GRANITE, PAVING)
    m.prism(STEP_B, 0, 9.6, GRANITE, PAVING)
    storefront(m, STEP_A[1], STEP_A[2], .2, 4.4, 2)
    storefront(m, STEP_A[2], STEP_A[3], .2, 4.4, 5)
    storefront(m, STEP_B[0], STEP_B[1], 4.7, 9.4, 3)
    street = DECK_RING[:11]
    for i, (a, b) in enumerate(zip(street, street[1:])):
        storefront(m, a, b, 9.6 if i == 1 else 0, DECK, i)
    for i, (a, b) in enumerate(zip(street, street[1:])):
        w = m.wall(a, b)
        w.box(w.length/2, DECK-.35, w.length, .55, 1.25, GRANITE_LIGHT, -.2)
        if m.detail and w.length > 10:
            w.box(w.length/2, DECK, w.length-3, 1.5, .85, GRANITE, -1.6, top=LEAF)
    # Sloping skylight beside Cherry Street.
    m.box(17.8, -31.7, DECK, 12.6, 3, 3.6, SHADE, .49, top=glass("66747d"))
    # The low wing on Fourth Avenue, with an open court.
    m.cap(WING_RING, WING, WING_ROOF, [COURT[::-1]])
    m.cap(COURT, DECK, PAVING)
    for a, b in zip(COURT, COURT[1:]+COURT[:1]):
        w = m.wall(b, a)
        w.panel(w.length/2, DECK, w.length, WING-DECK, SHADE, 0)
    for i in (0, 5, 6, 8, 9):
        a, b = WING_RING[i], WING_RING[(i+1) % len(WING_RING)]
        storefront(m, a, b, 0, DECK, i+1)
    wing_a, wing_b = m.wall(WING_RING[1], (-22.3, -23.25)), m.wall(WING_RING[7], WING_RING[8])
    for w in (wing_a, wing_b):
        w.panel(w.length/2, 0, w.length, WING, GRANITE, 0)
    # White trussed gallery over the granite. Its panels are plain, without signs.
    for i in (0, 5, 6, 8, 9):
        w = m.wall(WING_RING[i], WING_RING[(i+1) % len(WING_RING)])
        s = w.length/2
        w.panel(s, DECK, w.length, WING-DECK, SHADE, .02)
        w.panel(s, DECK, w.length, .75, WHITE, .1)
        w.panel(s, WING-1.2, w.length, 1.25, WHITE, .1)
        n = max(1, round(w.length/6.2))
        for j in range(n+1):
            w.panel(min(max(j*w.length/n, .2), w.length-.2), DECK, .4, WING-DECK, WHITE, .12)
        if (i == 0) and m.detail:
            for j in range(n):
                p, q = j*w.length/n, (j+1)*w.length/n
                m.beam(w.pt(p, DECK+.7, .16), w.pt(q, WING-1.2, .16), .13, WHITE, 4)
        for j in range(n):
            if (j+i) % 4 == 1:
                w.panel((j+.5)*w.length/n, DECK+1.1, w.length/n*.8, 4.4, warm("5f5448"), .07)
    m.prism([(-37.8, 13.1), (-29.4, -2.2), (-21, 3), (-14.2, 14.5), (-19.5, 22.9)], WING, UPPER, GRANITE, WING_ROOF)
    m.prism([(-30, 9.9), (-25.4, 1.8), (-19.4, 5.2), (-21, 15.2)], UPPER, PLANT, STEEL, ROOF)
    if m.detail:
        for x, y, w, d in ((-29, -13, 6.5, 2.3), (-26.8, -20, 6.8, 2.6), (-29.6, -16.7, 2.4, 2)):
            m.box(x, y, WING, w, d, 1.6, STEEL, .52)
    for x, y in ((-24, -27), (-6, -39), (10, -37), (32, -20), (34, 0), (14, 16)):
        m.light(x, y, DECK+3, 7, "ffcf98")
    for x, y in ((-45, -7), (-17, -50), (14, -42)):
        m.light(x, y, 3, 8, "ffcf98")


def build(m):
    base(m)
    tower(m)
    crown(m)
