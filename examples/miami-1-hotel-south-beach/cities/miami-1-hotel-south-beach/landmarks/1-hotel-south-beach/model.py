"""1 Hotel South Beach, between 23rd and 24th Streets on the Miami Beach oceanfront.

A long white slab bends along Collins Avenue. Two wings run from it to the
beach, stacked with blue balconies, around a raised pool court. The survey shows
two square layouts turned 6.6 degrees apart, one for each wing. N() and S()
place their grids, and C() is the grid halfway between, used for the terraces.
All three share one origin. Zero is street level on Collins Avenue.
"""
from math import cos, sin, radians, pi
from art import glass, lit, metal, pavers, warm, water, window

HALF = 3.3
OX, OY = 65, -8


def frame(degrees):
    c, s = cos(radians(degrees)), sin(radians(degrees))
    return lambda x, y: (x*c-y*s-OX, x*s+y*c-OY)


N, S, C = frame(HALF), frame(-HALF), frame(0)


def meet(n, s):
    """Where a wall at x=n on the north grid reaches x=s on the south grid."""
    c, t = cos(radians(HALF)), sin(radians(HALF))
    return N(n, ((n-s)*c/t-(n+s)*t/c)/2)


WEST, EAST = meet(6.9, 8.1), meet(32.8, 33.8)
SLAB = [N(6.9, 77.7), WEST, S(8.1, -95), S(23.5, -95), S(23.5, -93.6), S(33.8, -93.6),
        S(33.8, -50), S(125.3, -50), S(125.3, -26.2), S(33.8, -26.2), EAST,
        N(32.8, 32.2), N(124.2, 32.2), N(124.2, 55.6), N(32.8, 55.6), N(32.8, 76.3),
        N(22, 76.3), N(22, 77.7)]

PAVILION = [C(72, -5), C(86, -5), C(86, 15), C(72, 15)]

PLACE = dict(name="1 Hotel South Beach", at=[-80.12687032, 25.7990278], angle=-20.4,
             group="attraction", view=[2, -4, 22, 17.75, 57, -52], anchor=[0, 48, 60],
             detail=84, replace=[SLAB, PAVILION],
             lot=dict(ground=[C(-7.8, -97.5), C(30.5, -97.5), C(30.5, -85), C(41.5, -89.5), C(44, -77),
                              C(54, -77), C(54, -108.5), C(138.2, -107.5), C(138.2, 81), C(55, 81),
                              C(55, 59.5), C(31.5, 59.5), C(31.5, 80.5), C(-1, 80.5), C(-7.8, 45)], surface="plaza"))

WHITE, SHADE, TRIM = "f0eee8", "d9d8d2", "fbfaf6"
ROOF, GRAVEL = "e9e8e3", "d3d1ca"
RAIL = glass("3f7ca8")
CLEAR = glass("a7c3cc")
RAIL_FAR = "5b87a6"
ROOM = glass("3a4a56")
PANE = glass("45586a")
PANE_FAR = glass("65747f")
SEA = glass("35617f")
DARK = metal("4a4f52")
WOOD = "a5835f"
STONE, SAND = pavers("dcd6ca"), pavers("cdc4b4")
LAWN = "7f9c5f"
POOL = water("4fb9c4")
NIGHTS = (warm("7d705c"), window("6b6a62"), warm("857052"))

DECK, COURT, LOW, TOP = 6.5, 10.95, 47.75, 51.05
FLOOR, RISE = 10.35, 2.67          # first guest floor and storey height
HIGH, SHORT = 15, 14               # guest floors below each roof

# Balcony stacks, read from the edges of the survey returns.
NORTH_WING = [(37.9, 49.2), (52.5, 63.8), (70, 81), (87, 99.3), (99.3, 111.6), (111.6, 123.9)]
COURT_NORTH = [(35, 46.5), (52.5, 63.8), (70, 81), (86.9, 98.4), (104.4, 114.1), (114.1, 123.9)]
COURT_SOUTH = [(39, 50), (53.4, 64.8), (70.9, 82.1), (88.3, 102.6), (102.6, 116.9)]
SOUTH_WING = [(36.3, 47.5), (53.4, 64.8), (70.9, 82.1), (88.3, 99.6), (105.7, 116.9)]


def room(floor, bay, salt):
    """The same occupied rooms at both levels of detail."""
    n = (floor*floor*7+floor*31+bay*47+salt*19+floor*bay*13) % 97
    return NIGHTS[n % 3] if n < 15 else None


def box(m, f, x0, x1, y0, y1, z0, z1, tint, top=None):
    ring = [f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)]
    m.prism(ring, z0, z1, tint, cap=top)


def flat(m, f, x0, x1, y0, y1, z, tint):
    m.cap([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], z, tint)


def stack(m, wall, s, width, floors, salt, bay, out=1.55, foot=FLOOR):
    """One column of balconies. Two rooms wide, with a white wall between them."""
    height = floors*RISE
    wall.panel(s, foot, width-.3, height, ROOM, .05)
    for k in range(floors):
        z = FLOOR+k*RISE
        for side in (0, 1):
            glow = room(k, bay*2+side, salt)
            if glow:
                wall.panel(s+(side-.5)*width*.5, z+.25, width*.25, 2.05, glow, .12)
        if m.detail:
            a, b = s-width/2, s+width/2
            for low, high, tint in ((z-.12, z+.16, TRIM), (z+.16, z+1.08, RAIL)):
                m.quad(wall.pt(a, low, out), wall.pt(b, low, out),
                       wall.pt(b, high, out), wall.pt(a, high, out), tint)
            m.quad(wall.pt(a, z+.16, out), wall.pt(b, z+.16, out),
                   wall.pt(b, z+.16, .06), wall.pt(a, z+.16, .06), GRAVEL)
            m.quad(wall.pt(a, z-.12, .06), wall.pt(b, z-.12, .06),
                   wall.pt(b, z-.12, out), wall.pt(a, z-.12, out), SHADE)
        else:
            wall.panel(s, z, width, 1.08, RAIL_FAR, out*.6)
    if m.detail:
        for t in (-width/2, 0, width/2):
            wall.box(s+t, foot, .24, out-.12, height, WHITE, out/2-.05, top=False)
    wall.box(s, FLOOR+height-.22, width+.3, out+.1, .26, TRIM, out/2)


def punched(m, wall, spots, floors, salt, width=.98):
    """Small dark windows in the plain white wall. Joined in strips far away."""
    for j, s in enumerate(spots):
        if not m.detail:
            wall.panel(s, FLOOR+.7, width*.55, floors*RISE-1, PANE_FAR, .05)
        for k in range(floors):
            glow = room(k, j+40, salt)
            if m.detail or glow:
                wall.panel(s, FLOOR+k*RISE+.78, width, 1.4, glow or PANE, .07)


def elevation(m, wall, stacks, floors, salt, foot=FLOOR, out=1.55, end=0):
    """Balcony stacks with a pair of windows in each white pier."""
    edges = [0]+[v for pair in stacks for v in pair]+[wall.length-end]
    for i, (a, b) in enumerate(stacks):
        stack(m, wall, (a+b)/2, b-a, floors, salt, i, out, foot)
    spots = []
    for a, b in zip(edges[::2], edges[1::2]):
        if b-a > 5.2:
            spots += [(a+b)/2-1.5, (a+b)/2+1.5]
        elif b-a > 2.6:
            spots += [(a+b)/2-.78, (a+b)/2+.78]
    punched(m, wall, spots, floors, salt)


def along_x(pairs, start, back=False):
    """Survey positions as distances along a wall that starts at `start`."""
    return [(start-b, start-a) for a, b in reversed(pairs)] if back else [(a-start, b-start) for a, b in pairs]


def grid(m, wall, a, b, floors, salt, columns=3, foot=FLOOR):
    """The fully glazed bays at the beach end of the north wing."""
    wide, s = b-a, (a+b)/2
    wall.panel(s, foot, wide, FLOOR+floors*RISE-foot, SEA, .06)
    for k in range(floors):
        z = FLOOR+k*RISE
        wall.panel(s, z-.17, wide, .38 if m.detail else .5, TRIM, .2)
        for j in range(columns):
            glow = room(k, j+salt, salt+3)
            if glow:
                wall.panel(a+wide*(j+.5)/columns, z+.35, wide/columns-.5, 2, glow, .13)
    if m.detail:
        for j in range(columns+1):
            wall.panel(a+wide*j/columns, foot, .2, FLOOR+floors*RISE-foot, TRIM, .24)


def shopfront(m, wall, a, b, z, h, bays, salt):
    """Tall glazing between white columns. A few bays glow."""
    wall.panel((a+b)/2, z, b-a, h, PANE, .06)
    for i in range(bays):
        s = a+(b-a)*(i+.5)/bays
        if (i*5+salt) % 4 == 0:
            wall.panel(s, z+.15, (b-a)/bays-1.3, h-.5, warm("a78c66"), .12)
        if m.detail:
            wall.box(a+(b-a)*i/bays, z, .7, .5, h, WHITE, .25, top=False)


def masses(m):
    tall = [N(6.9, 38.5), WEST, S(8.1, -56), S(33.8, -56), S(33.8, -26.2), EAST, N(32.8, 38.5)]
    m.prism(tall, 0, TOP, WHITE, cap=ROOF)
    m.prism([N(6.9, 77.7), N(6.9, 38.5), N(32.8, 38.5), N(32.8, 76.3), N(22, 76.3), N(22, 77.7)],
            0, LOW, WHITE, cap=GRAVEL)
    m.prism([S(8.1, -56), S(8.1, -95), S(23.5, -95), S(23.5, -93.6), S(33.8, -93.6), S(33.8, -56)],
            0, LOW, WHITE, cap=GRAVEL)
    box(m, N, 32.8, 124.2, 32.2, 55.6, DECK, TOP, WHITE, TRIM)
    box(m, S, 33.8, 125.3, -50, -26.2, DECK, TOP, WHITE, ROOF)
    box(m, S, 20.3, 33.6, -67.8, -56, LOW, TOP, WHITE, ROOF)


def terraces(m):
    base = [C(32, -84), C(42, -88), C(43, -76), C(55, -76), C(55, -107), C(136.5, -106),
            C(136.5, 79.5), C(118, 79.5), C(70, 76), C(56, 78), C(56, 50), C(32, 50)]
    m.prism(base, 0, DECK, SHADE, cap=STONE)
    # The court is one storey higher, with broad steps down to the beach terrace.
    court = [C(33.5, -31), C(121, -36), C(121, 38), C(33.5, 33)]
    m.prism(court, DECK, COURT, WHITE, cap=STONE)
    flat(m, C, 36, 55.5, 2, 30, COURT+.08, LAWN)
    pool = [C(95.5, -4.5), C(102.5, -4.5), C(102.5, .7), C(111.7, .7), C(111.7, 20),
            C(104.7, 20), C(104.7, 15), C(95.5, 15)]
    m.cap(pool, COURT+.1, POOL)
    flat(m, C, 95.5, 103, -14.8, -10.7, COURT+.1, POOL)
    flat(m, C, 130.9, 134.2, -15, 15, DECK+.1, POOL)
    # Pavilion with a planted roof, and the pale vaulted shelter beside the slab.
    m.prism(PAVILION, COURT, 14.8, WOOD, cap=WHITE)
    flat(m, C, 73.4, 84.6, -3.6, 13.6, 14.9, LAWN)
    n = 8 if m.detail else 5
    arch = [(-8.8-7.6*cos(pi*i/n), COURT+5.4*sin(pi*i/n)) for i in range(n+1)]
    for (y0, z0), (y1, z1) in zip(arch, arch[1:]):
        a, b, c, d = C(37, y0), C(57, y0), C(57, y1), C(37, y1)
        m.quad((*a, z0), (*b, z0), (*c, z1), (*d, z1), "e6decb")
        for x in (37, 57):
            p, q, o = (*C(x, y0), z0), (*C(x, y1), z1), (*C(x, -8.8), COURT)
            m.tri(*((o, p, q) if x == 37 else (o, q, p)), SHADE)
    # North event lawn, and the empty pool basin on the south deck.
    flat(m, C, 112, 135, 59.5, 78, DECK+.08, LAWN)
    flat(m, C, 57, 134.5, -104.5, -60, DECK+.06, SAND)
    flat(m, C, 96, 118.5, -88.5, -79, DECK+.12, "b9c4c4")
    # White beach cabanas on the lower and upper terraces.
    for i, y in enumerate((-32, -24.5, -17, 9, 16.5, 24, 31.5)):
        box(m, C, 117.4, 120.4, y, y+5.6, COURT+2.35, COURT+2.6, TRIM)
        if m.detail:
            box(m, C, 117.5, 117.8, y+.1, y+5.5, COURT, COURT+2.35, WOOD, False)
            for p in (y+.2, y+5.2):
                box(m, C, 120, 120.25, p, p+.25, COURT, COURT+2.35, WHITE, False)
    if m.detail:
        for x, y in ((90, 18), (90, 9), (90, 0), (115, 6), (115, -6), (108, 26), (99, 26), (108, -9),
                     (127, 22), (127, 12), (127, 2), (127, -8), (127, -18), (127, -28), (127, 32)):
            z = COURT if x < 120 else DECK
            p = C(x, y)
            m.column(*p, z+2.15, 1.7, .6, TRIM, 6, .08)
            for t in (-1.6, 1.6):
                flat(m, C, x-1, x+1, y+t-.4, y+t+.4, z+.35, TRIM)
        rim = [C(121, -36), C(121, 38)]
        m.wall(*rim).panel(74/2, COURT, 74, 1.05, CLEAR, .06)
        m.wall(C(136.5, -106), C(136.5, 79.5)).panel(92.75, DECK, 185, 1.05, CLEAR, .06)
    for x, y, h in ((62, 35, 8), (62, 28, 9), (63, 20, 8), (63, 12, 7), (64, -12, 8), (68, -17, 9),
                    (76, -21, 8), (85, -24, 9), (94, -26, 7), (104, -27, 8), (113, -29, 9),
                    (70, 27, 9), (79, 29, 8), (88, 28, 9), (97, 30, 7), (107, 31, 9), (90, -8, 7)):
        m.tree(*C(x, y), COURT, h, "palm")
    for x, y, h in ((128, 42, 9), (131, 48, 10), (127, 35, 8), (47, -68, 5), (38, -80, 6)):
        m.tree(*C(x, y), DECK, h, "palm")
    for x, y in ((92, -10), (92, 22), (124, 0), (62, 0)):
        m.light(*C(x, y), COURT+1.5 if x < 120 else DECK+1.5, 12, "ffd09a")


def facades(m):
    # Both sides of the north wing.
    w = m.wall(N(124.2, 55.6), N(32.8, 55.6))
    elevation(m, w, along_x(NORTH_WING, 124.2, True), HIGH, 1)
    shopfront(m, w, 2, w.length-2, DECK, 3.4, 12, 1)
    w = m.wall(N(32.8, 32.2), N(124.2, 32.2))
    elevation(m, w, along_x(COURT_NORTH, 32.8), HIGH, 2, COURT)
    # Beach end of the north wing: two blue glass bays beside a white stair tower.
    w = m.wall(N(124.2, 32.2), N(124.2, 55.6))
    grid(m, w, .7, 9.1, HIGH, 3)
    grid(m, w, 14.2, 22.8, HIGH, 7)
    w.box(11.65, DECK, 4.6, .5, TOP-DECK, WHITE, .2, TRIM)
    w.panel(5, DECK, 8.2, 3.5, ROOM, .06)
    w.panel(18.4, DECK, 8.4, 3.5, ROOM, .06)

    # Both sides of the south wing.
    w = m.wall(S(125.3, -26.2), S(33.8, -26.2))
    elevation(m, w, along_x(COURT_SOUTH, 125.3, True), HIGH, 4, COURT)
    w = m.wall(S(33.8, -50), S(125.3, -50))
    elevation(m, w, along_x(SOUTH_WING, 33.8), HIGH, 5)
    shopfront(m, w, 2, w.length-2, DECK, 3.4, 12, 2)
    w = m.wall(S(125.3, -50), S(125.3, -26.2))
    w.box(12, DECK, 14.4, .4, TOP-DECK, WHITE, .2, ROOF)
    punched(m, w, (1.9, 3.1, 21.3, 22.5), HIGH, 6)
    face = m.wall(w.xy(0, .4), w.xy(w.length, .4))
    punched(m, face, (6.8, 8, 16, 17.2), HIGH, 8)
    face.panel(12, FLOOR, .9, HIGH*RISE, GRAVEL, .06)
    shopfront(m, w, 1, 4.4, DECK, 3, 1, 0)
    shopfront(m, w, 19.6, 22.8, DECK, 3, 1, 0)

    # The bent slab, seen from the court. Three stacks span its middle.
    w = m.wall(S(33.8, -26.2), EAST)
    elevation(m, w, [(5.6, 16.8)], HIGH, 9, COURT)
    w = m.wall(EAST, N(32.8, 32.2))
    y = w.length
    elevation(m, w, [(.6, 8), (y-29.1, y-17.9), (y-22.9+11.3, y-1.8)], HIGH, 10, COURT, end=1)
    # The low ends beside 24th and 23rd Streets.
    w = m.wall(N(32.8, 55.6), N(32.8, 76.3))
    elevation(m, w, [(5.6, 17.1)], SHORT, 11)
    w = m.wall(N(22, 77.7), N(6.9, 77.7))
    grid(m, w, 10.6, 14.7, SHORT, 5, 2)
    punched(m, w, (2.2, 3.7, 7.4), SHORT, 12)
    w = m.wall(N(32.8, 76.3), N(22, 76.3))
    punched(m, w, (2.4, 3.9, 7.2, 8.7), SHORT, 13)
    w = m.wall(S(33.8, -93.6), S(33.8, -56))
    elevation(m, w, [(.4, 11.7), (14, 25.3), (26.4, 37.4)], SHORT, 14)
    w = m.wall(S(8.1, -95), S(23.5, -95))
    grid(m, w, .6, 4.7, SHORT, 9, 2)
    punched(m, w, (8, 11.4, 12.9), SHORT, 15)
    w = m.wall(S(23.5, -93.6), S(33.8, -93.6))
    punched(m, w, (2.4, 3.9, 6.7, 8.2), SHORT, 16)

    # Collins Avenue. The balconies are shallower on this side.
    north, south = m.wall(N(6.9, 77.7), WEST), m.wall(WEST, S(8.1, -95))
    grid(m, north, .5, 5, SHORT, 11, 2)
    shift = 77.7
    upper = [(shift-b, shift-a) for a, b in ((55.5, 67), (41, 52.5))]
    elevation(m, m.wall(north.xy(0), north.xy(39.2)), upper, SHORT, 17, out=.8)
    lower = m.wall(north.xy(39.2), WEST)
    elevation(m, lower, [(38.5-33.6, 38.5-22.1), (38.5-16.2, 38.5-3.8), (38.5+3.8, lower.length-.5)],
              HIGH, 18, out=.8, end=.5)
    # One stack turns the corner at the bend, so each wall holds part of it.
    top = south.length-39
    elevation(m, m.wall(WEST, south.xy(top)), [(.3, 3.7), (10.9, 22.5), (28.4, 40)],
              HIGH, 19, out=.8)
    elevation(m, m.wall(south.xy(top), south.xy(south.length)), [(3, 14.3), (20.4, 31.7)], SHORT, 20, out=.8)
    grid(m, south, south.length-4.6, south.length-.5, SHORT, 13, 2)
    for wall, bays, salt in ((north, 14, 3), (south, 14, 0)):
        shopfront(m, wall, 1.5, wall.length-1, .15, 4.4, bays, salt)
        wall.panel(wall.length/2, 6.7, wall.length-4, 2.1, PANE, .06)
        if m.detail:
            for i in range(bays*2):
                wall.panel(3+(wall.length-6)*(i+.5)/(bays*2), 6.7, 1.3, 2.1, WHITE, .1)
        for i in range(1, 6):
            m.light(*wall.xy(wall.length*i/6, 2.5), 2.4, 8, "ffc98a")


def entrance(m):
    """The long canopy over the hotel forecourt. Its sign face is blank."""
    ring = [C(3.9, 41), C(-5.8, 41), C(-6.6, 12), C(-4.6, -16), C(6, -16), C(6.4, 12)]
    m.prism(ring, 4.65, 5.25, TRIM, cap=GRAVEL, bottom=True)
    for y in range(-14, 41, 9):
        box(m, C, -5, -4.2, y, y+.8, 0, 4.65, WHITE, False)
    flat(m, C, -3.2, 4.4, -13, 38, .1, STONE)
    if m.detail:
        for y in range(-12, 38, 6):
            x, h = C(-1, y), 4.6
            m.quad((*C(-2.6, y), h), (*C(-2.6, y+.5), h), (*C(2.6, y+.5), h), (*C(2.6, y), h), lit("ffdca6"))


def rooftops(m):
    # North wing: timber deck, long pool, palms and a run of cabanas.
    flat(m, N, 53.2, 122.4, 33.6, 54.2, 51.85, WOOD)
    rail = [N(53.2, 33.6), N(122.4, 33.6), N(122.4, 54.2), N(53.2, 54.2)]
    m.sides(rail, TOP, rail, 52.9, CLEAR)
    m.sides(rail[::-1], 51.85, rail[::-1], 52.9, CLEAR)
    box(m, N, 65.5, 102, 37.6, 45.4, 51.85, 52.3, STONE)
    flat(m, N, 67.5, 100, 39.35, 43.6, 52.42, POOL)
    box(m, N, 63.6, 110, 51, 54.1, 54.45, 54.8, TRIM)
    box(m, N, 63.6, 110, 53.8, 54.1, 51.85, 54.45, WOOD, False)
    for x in ([63.6+5.77*i for i in range(9)] if m.detail else [63.6, 109.76]):
        box(m, N, x, x+.24, 51, 53.8, 51.85, 54.45, WHITE, False)
    for x in (56.3, 71.3, 77.6, 83.9, 90.2, 96.4):
        for y in (46.1, 36.2):
            m.tree(*N(x, y), 51.9, 5.6, "palm")
    if m.detail:
        for i in range(11):
            for y in (47.6, 35):
                flat(m, N, 66+i*3.2, 67.8+i*3.2, y, y+.8, 52.3, TRIM)
        for x, y in ((58.5, 41), (62, 46), (62, 36), (105, 47), (105, 36), (110, 41)):
            m.column(*N(x, y), 53.9, 1.7, .6, TRIM, 6, .08)
    box(m, N, 113, 124.4, 41.6, 46, TOP, 55.3, WHITE, ROOF)
    box(m, N, 116.7, 122.2, 34.6, 39.7, 51.85, 54.8, WHITE, ROOF)
    for x in (68, 84, 100):
        m.light(*N(x, 41.5), 53, 10, "9fe3e6")
    # Rooftop hall, lift tower and the enclosed terrace behind them.
    box(m, N, 32.2, 53, 32.8, 54.9, TOP, 55.95, WHITE, ROOF)
    hall = m.wall(N(53, 32.8), N(53, 54.9))
    hall.panel(11, 51.95, 19, 3, PANE, .06)
    hall.panel(5.5, 51.95, 4, 2.6, warm("a78c66"), .12)
    box(m, N, 20, 31, 20.6, 36, TOP, 55.25, WHITE, ROOF)
    box(m, N, 19.6, 32, 36.2, 61.9, LOW, 58.1, WHITE, GRAVEL)
    box(m, N, 21.6, 31.7, 39.8, 49.5, 58.1, 60, SHADE, ROOF)
    box(m, N, 24, 28.6, 41.5, 46, 60, 62, DARK)
    # South wing: lift tower and a screened mechanical yard.
    box(m, S, 20.2, 33, -50, -26.3, TOP, 57.55, WHITE, ROOF)
    box(m, S, 24, 30, -36.6, -34.8, 57.55, 59.6, DARK)
    yard = [S(33, -43.8), S(55, -43.8), S(55, -32.6), S(33, -32.6)]
    m.sides(yard, TOP, yard, 58.35, SHADE)
    m.sides(yard[::-1], TOP, yard[::-1], 58.35, SHADE)
    m.quad(*[(*p, 58.35) for p in (S(54.4, -43.8), S(55, -43.8), S(55, -32.6), S(54.4, -32.6))], TRIM)
    box(m, S, 43, 53, -41.6, -34.8, TOP, 58.8, DARK, GRAVEL)
    if m.detail:
        for x in (45.5, 50.5):
            m.column(*S(x, -38.2), 58.8, 1.9, .55, DARK, 10)
    box(m, S, 114.2, 125.6, -40.6, -36, TOP, 54.4, WHITE, ROOF)
    box(m, S, 67, 72, -32.6, -31.6, TOP, 52.4, SHADE)
    # Raised parapets along Collins Avenue and a service block near the bend.
    for f, x, a, b in ((N, 6.9, 3.8, 16.2), (N, 6.9, 22.1, 33.6), (S, 8.1, -13.7, -2.5), (S, 8.1, -32.5, -20.9)):
        box(m, f, x+.15, x+2.6, a, b, TOP, 52.1, WHITE, TRIM)
    box(m, N, 10, 18.2, -10.5, -7.2, TOP, 53.6, SHADE, ROOF)
    # Open white frames around the penthouse terraces at both low ends.
    paths = [[N(9.4, 39), N(9.4, 75.6), N(31, 75.6), N(31, 62)],
             [S(10.8, -56.4), S(10.8, -92.6), S(32.2, -92.6), S(32.2, -68)]]
    for f, path in zip((N, S), paths):
        for a, b in zip(path, path[1:]):
            w = m.wall(a, b)
            w.box(w.length/2, 50.05, w.length+.4, .45, .4, TRIM)
            posts = max(2, round(w.length/6)) if m.detail else 2
            for i in range(posts+1):
                w.box(w.length*i/posts, LOW, .35, .35, 2.3, TRIM, top=False)
    box(m, N, 14.5, 21.8, 74, 77.5, LOW, 50.7, WHITE, ROOF)
    box(m, S, 13.4, 23.4, -94.8, -92, LOW, 50.4, WHITE, ROOF)
    flat(m, S, 12, 21, -90, -72, LOW+.1, LAWN)
    flat(m, N, 11, 18.5, 60, 73, LOW+.1, WOOD)


def build(m):
    masses(m)
    terraces(m)
    facades(m)
    entrance(m)
    rooftops(m)
