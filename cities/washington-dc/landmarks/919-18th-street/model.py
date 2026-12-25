"""919 18th Street NW. Concrete street front with splayed window pockets."""
from art import brick, glass, metal, pavers, window

PLACE = dict(name="919 18th Street NW", at=[-77.0413041, 38.9018893], angle=0,
             group="landmark", detail=58, replace=[[0, 0, 5, 5]],
             view=[-15, 0, 20, 19.2, 45, 97])

CONCRETE = "cbc3b3"
SHADE = "b9b09f"
BRICK = brick("9c8064")
COPING = "eeebe2"
GRAVEL = "c6b79d"
FRAME = metal("3d3a33")
DARK = [glass("5d5c4c"), glass("6d6a53"), glass("4c524f"), glass("646350")]
LIT = [window("8b7d58"), window("7d7356")]

# Survey roof line, rounded to 5 cm. West is the 18th Street front.
F, E1, E2, E3 = -20.3, 15.6, 17.4, 23.35
S, N, MID = -12.9, 12.7, -.1
HALF = (N-S)/2
B = F+1.5                                   # back of the window pockets
GROUND, STOREY, FLOORS = 4.2, 3.2, 9
SILL, HEAD = 1.15, 2.8
DECK, TOP = 33.0, 33.7


def level(k):
    return GROUND+STOREY*k


def pane(k, i, side):
    """The same occupied rooms are used at both levels of detail."""
    n = (k*37+i*23+side*41+k*i*7) % 19
    return LIT[n % 2] if n < 4 else DARK[n % 4]


def strip(m, path, z, top, paint):
    """Vertical faces along an open path. The outside is on the right."""
    for a, b in zip(path, path[1:]):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint)


def flat(m, ring, z, paint, down=False):
    """A counterclockwise ring, turned over for a soffit."""
    pts = [(*p, z) for p in ring]
    for i in range(1, len(pts)-1):
        m.tri(*((pts[0], pts[i+1], pts[i]) if down else (pts[0], pts[i], pts[i+1])), paint)


def plate(m, x0, x1, y0, y1, z, paint, down=False):
    flat(m, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, paint, down)


def glazing(m, a, b, z, top, n, k, side, mullion=.11):
    w = m.wall(a, b)
    for i in range(n):
        p, q = w.xy(w.length*i/n), w.xy(w.length*(i+1)/n)
        strip(m, [p, q], z, top, pane(k, i, side))
    if m.detail:
        for i in range(n+1):
            s = min(max(w.length*i/n, mullion/2), w.length-mullion/2)
            w.panel(s, z, mullion, top-z, FRAME, .05)
        w.panel(w.length/2, z, w.length, .09, FRAME, .035)
        w.panel(w.length/2, top-.09, w.length, .09, FRAME, .035)


def y(u):
    return MID+u


# The entrance court folds back to an off-centre corner.
COURT = [(F, y(4.6)), (F+2.6, y(4.3)), (F+6.5, y(-.6)), (F+4.2, y(-4.3)), (F, y(-4.6))]


def side_bay(m, k, sign):
    """Three flush panes, then one pane folded into a deep outer pocket."""
    z, top = level(k)+SILL, level(k)+HEAD
    g = F+.12
    corner = [(F, y(sign*HALF)), (F, y(sign*11.7)), (B, y(sign*11.4))]
    pier = [(g, y(sign*5.5)), (F, y(sign*5.5)), (F, y(sign*4.6))]
    fold, flush = [(B, y(sign*11.4)), (g, y(sign*10))], [(g, y(sign*10)), (g, y(sign*5.5))]
    if sign < 0:
        corner, pier, fold, flush = [p[::-1] for p in (corner, pier, fold, flush)]
    strip(m, corner, z, top, CONCRETE)
    strip(m, pier, z, top, CONCRETE)
    glazing(m, *fold, z, top, 1, k, 2+sign)
    glazing(m, *flush, z, top, 3, k, 3+sign)


def street_front(m):
    north, south = y(HALF), y(-HALF)
    for k in range(FLOORS):
        z, top = level(k)+SILL, level(k)+HEAD
        for sign in (-1, 1):
            side_bay(m, k, sign)
        if k:
            # One concrete band owns the front, its sill and its soffit.
            low = level(k)-STOREY+HEAD
            strip(m, [(F, north), (F, south)], low, z, CONCRETE)
            plate(m, F, B, south, north, z, SHADE)
            if k > 1:
                plate(m, F, B, south, north, low, SHADE, True)
            strip(m, [(F, y(4.6)), (B, y(3.9))], z, top, CONCRETE)
            strip(m, [(B, y(-3.9)), (F, y(-4.6))], z, top, CONCRETE)
            glazing(m, (B, y(3.9)), (B, y(-3.9)), z, top, 6, k, 1)
    low = level(FLOORS-1)+HEAD
    strip(m, [(F, north), (F, south)], low, TOP, CONCRETE)
    plate(m, F, B, south, north, low, SHADE, True)

    # Second floor: concrete side bays and a recessed centre.
    low, sill, head = 3.75, GROUND+SILL, GROUND+HEAD
    for a, b in ((north, y(4.6)), (y(-4.6), south)):
        strip(m, [(F, a), (F, b)], low, sill, CONCRETE)
        plate(m, F, B, b, a, sill, SHADE)
        plate(m, F, B, b, a, head, SHADE, True)
    strip(m, COURT, low, sill, CONCRETE)
    flat(m, COURT[::-1][-1:]+COURT[1:][::-1], head, "d8d2c4", True)
    strip(m, COURT[:2], sill, head, CONCRETE)
    strip(m, COURT[3:], sill, head, CONCRETE)
    glazing(m, COURT[1], COURT[2], sill, head, 4, 0, 5)
    glazing(m, COURT[2], COURT[3], sill, head, 3, 0, 6)

    # Ground floor: north shop, entrance court, and south vehicle portal.
    shop, gate = F+1.2, F+6
    strip(m, [(F, north), (F, y(11.7)), (shop, y(11.7))], -2, low, CONCRETE)
    strip(m, [(shop, y(5.5)), (F, y(5.5)), *COURT[:2]], -2, low, CONCRETE)
    strip(m, [*COURT[3:], (F, y(-5.5)), (gate, y(-5.5))], -2, low, CONCRETE)
    strip(m, [(gate, y(-5.5)), (gate, y(-11.7))], -2, low, "ddd0ae")
    strip(m, [(gate, y(-11.7)), (F, y(-11.7)), (F, south)], -2, low, CONCRETE)
    plate(m, F, shop, y(5.5), y(11.7), low, SHADE, True)
    plate(m, F, gate, y(-11.7), y(-5.5), low, "ddd5c2", True)
    glazing(m, (shop, y(11.7)), (shop, y(5.5)), -2, low, 4, 2, 7)
    glazing(m, COURT[1], COURT[2], -2, low, 4, 3, 8)
    glazing(m, COURT[2], COURT[3], -2, low, 3, 1, 4)
    w = m.wall((gate, y(-5.5)), (gate, y(-11.7)))
    w.panel(4.1, -.4, 3.3, 3.2, "38372f", .05)
    w.panel(1.1, -.4, 1.2, 2.9, "4a453a", .05)
    with m.drape():
        flat(m, COURT[::-1][-1:]+COURT[1:][::-1], .05, pavers("9b7060"))
        plate(m, F, gate, y(-11.7), y(-5.5), .05, "aaa79f")
        plate(m, F, shop, y(5.5), y(11.7), .05, "aaa79f")
    # Plain navy awning. The shop's lettering and signs are omitted.
    a, b = y(11.6), y(5.6)
    m.quad((F, a, 3.7), (F-1.35, a, 2.85), (F-1.35, b, 2.85), (F, b, 3.7), "293249")
    m.quad((F-1.35, a, 2.85), (F-1.35, a, 2.55), (F-1.35, b, 2.55), (F-1.35, b, 2.85), "222a40")
    if m.detail:
        m.quad((F, a, 3.7), (F, b, 3.7), (F-1.35, b, 2.85), (F-1.35, a, 2.85), "293249")
        e = m.wall(COURT[2], COURT[3])
        e.panel(e.length/2, 2.35, e.length, .4, FRAME, .07)
        for u in (5.05, -5.05):
            m.column(F-.75, y(u), -.4, .5, 1.05, "bcae98", 10, .62)
            m.dome(F-.75, y(u), .65, .62, .95, "587346", 8, 3)


def openings(m, w, start, stop, side, pitch=3.4, width=2.25):
    n = max(1, round((stop-start)/pitch))
    for k in range(FLOORS):
        z = level(k)+SILL
        for i in range(n):
            s = start+(stop-start)*(i+.5)/n
            w.panel(s, z, width, 1.65, pane(k, i, side), .05)
            if m.detail:
                w.panel(s, z, .1, 1.65, FRAME, .08)
                w.panel(s, z-.12, width+.16, .12, "b99c77", .09)
        if m.detail:
            w.panel((start+stop)/2, z+1.72, stop-start, .1, "8a6a49", .04)


def other_sides(m):
    # Concrete turns the alley corner before the brick elevation begins.
    turn = F+10.4
    strip(m, [(E2, N), (turn, N)], -2, TOP, BRICK)
    strip(m, [(turn, N), (F, N)], -2, TOP, CONCRETE)
    alley = m.wall((E2, N), (F, N))
    openings(m, alley, .4, E2-turn-.3, 9)
    for k in range(FLOORS):
        z = level(k)+SILL
        for i in range(4):
            s = alley.length-9.3+2.05*(i+.5)
            alley.panel(s, z, 2.05, 1.65, pane(k, i, 10), .05)
            if m.detail:
                alley.panel(s-1.025, z, .1, 1.65, FRAME, .08)
    alley.panel(alley.length-2.1, -.3, 1.5, 3.1, "35342f", .05)
    if m.detail:
        x = E2-turn-3
        alley.panel(x, 1.9, 3.5, 1.7, "786a55", .05)
        for i in range(6):
            alley.panel(x, 2.0+i*.27, 3.3, .1, "b8aa91", .08)
    # The rear steps around the service yard. Its openings are estimated.
    rear = [(E1, S), (E1, -6.6), (E3, -6.6), (E3, 6.9), (E2, 6.9), (E2, N)]
    strip(m, rear, -2, TOP, BRICK)
    for i, (a, b) in enumerate(zip(rear, rear[1:])):
        w = m.wall(a, b)
        openings(m, w, .3, w.length-.3, 11+i)
    # The west part of this face meets 1775 I Street and stays blank.
    strip(m, [(F, S), (E1, S)], -2, TOP, BRICK)


def roof(m):
    ring = [(F, S), (E1, S), (E1, -6.6), (E3, -6.6), (E3, 6.9), (E2, 6.9), (E2, N), (F, N)]
    t = .38
    inner = [(F+t, S+t), (E1-t, S+t), (E1-t, -6.6+t), (E3-t, -6.6+t),
             (E3-t, 6.9-t), (E2-t, 6.9-t), (E2-t, N-t), (F+t, N-t)]
    m.cap(ring, TOP, COPING, holes=[inner])
    strip(m, [*inner[::-1], inner[-1]], DECK, TOP, SHADE)
    m.cap(inner, DECK, GRAVEL)

    # Penthouse, with an open cooling well in its southeast corner.
    x0, x1, y0, y1, z, top = -14, 11, -7.2, 6.9, 38.1, 38.7
    house = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    well = [(6.1, y0+.5), (x1-.5, y0+.5), (x1-.5, -.4), (6.1, -.4)]
    lip = [(x0+.3, y0+.3), (x1-.3, y0+.3), (x1-.3, y1-.3), (x0+.3, y1-.3)]
    m.sides(house, DECK, house, top, "b5a78f")
    m.cap(house, top, COPING, holes=[lip])
    strip(m, [*lip[::-1], lip[-1]], z, top, SHADE)
    m.cap(lip, z, GRAVEL, holes=[well])
    strip(m, [*well[::-1], well[-1]], 34.8, z, "756e61")
    m.cap(well, 34.8, "57544d")
    for v in (-5.1, -2.2):
        m.box(8.35, v, 34.8, 2.9, 2.5, 2.4, "77817f", top="343c3e", bottom=False)
        if m.detail:
            m.column(8.35, v, 37.2, .95, .16, "8f9895", 12, cap="2c3335")
    m.box(-9.4, -10.1, DECK, 2.4, 1.6, 1.25, "d9dad4", bottom=False)
    m.box(-16, -5.2, DECK, 1.2, 1.9, 1.3, "aeb0a9", bottom=False)
    if m.detail:
        for v in (-.6, .6):
            m.column(-9.4+v, -10.1, DECK+1.25, .45, .1, "808783", 10, cap="363c3d")
        m.column(-.6, -10.8, DECK, .5, .5, "d6d5ca", 10)
        m.dome(-.6, -10.8, DECK+.5, .72, .45, "eeeeea", 10, 3)
        for a, b in ((-16.2, .9), (-15.5, 5.2), (-.9, 8), (13.1, 1.2)):
            m.column(a, b, DECK, .3, .65, "cfccc0", 8)
        m.box(11.9, 2.7, DECK, 1, .9, .9, "b2b1a8", bottom=False)
        m.box(2.6, -5.9, z, 5.8, .75, .55, "98705c", bottom=False)
        m.box(1.4, -4.6, z, .95, .95, 1.2, "c4c3b9", bottom=False)
        m.box(8, 1.7, z, .9, .9, .4, "7e7869", bottom=False)
        m.box(-3.9, -7.7, DECK, 1.4, .9, .8, "dedbd0", bottom=False)
        m.rail([(-13.2, -7.3, 33.5), (-13.2, -8.8, 33.5), (-8.5, -8.8, 33.5)], .13, "e5e2d8", 5)
        for i in range(9):
            m.box(-7+i*1.05, -9.2, DECK, .7, .7, .06, "d9cfb9", bottom=False)


def build(m):
    street_front(m)
    other_sides(m)
    roof(m)
