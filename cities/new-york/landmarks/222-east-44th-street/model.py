"""Summit. A six-sided glass shaft turned off the grid between two podium wings."""
from math import cos, hypot, pi, sin, tau
from art import (cascade, circle, edges, glass, metal, pavers, setts, silvered,
                 turf, warm, water, window)

PLACE = dict(name="Summit", at=[-73.972689, 40.751313], angle=0, group="tower",
             view=[0, 0, 90, 17.35, 58, 58], detail=62,
             replace=[[-5.9, -4.2, 7, 7]])


def at(*points):
    """Survey metres around the working origin, moved to the shaft centre."""
    return [(x-9.4, y-3.7) for x, y in points]


# Shaft: municipal outline on the north and east, 2017 slab returns elsewhere.
SW, S, E, NE, N, W = SHAFT = at((1.5, -21.9), (9.1, -26), (19.9, -5.2),
                                (17.5, 29.5), (10, 33.6), (-1.1, 12.7))
WEST = at((-24.8, -10.7), (0, -24.4), (1.5, -21.9), (-1.1, 12.7), (.1, 14.9), (-9.2, 17.6))
NORTH = at((-9.2, 17.6), (.1, 14.9), (6.4, 26.8), (-1.7, 31.3))
FRONT = at((0, -24.4), (15.1, -32.7), (16.5, -30.1), (9.1, -26), (1.5, -21.9))
EAST = at((9.1, -26), (16.5, -30.1), (27.8, -9.5), (19.9, -5.2))
COURT = at((19.9, -5.2), (27.8, -9.5), (33.5, 1), (42.9, 18.3), (43.4, 20.6),
           (17.9, 34.8), (17.5, 29.5))
POOL = at((-1.2, 31.6), (6.1, 27.6), (8.9, 32.9), (1.7, 36.9))

GRADE, LOBBY, HOMES, PENT, TERRACE, BAND, TOP = -3, 9.3, 22.3, 139.3, 151, 159.4, 169.5
LEVELS = ([LOBBY+i*(HOMES-LOBBY)/3 for i in range(3)] +
          [HOMES+i*3.25 for i in range(36)] + [PENT, 143.2, 147.1])
CROWN = [BAND, BAND+4.1]

ALLOY, PALE, DARK = metal("c3cfd5"), metal("d3dadd"), metal("39434c")
SKIN = [glass(c) for c in ("7ba3bd", "8fb4c9", "7099b6")]
PANES = [glass(c) for c in ("9dbfd0", "6089a8", "afcad6")]
ROOMS = [window(c) for c in ("9fbac6", "8dadbd", "adc0c5")]
CONCRETE, STONE = "a3a6a5", "b9b5aa"


def toward(a, b, d):
    n = hypot(b[0]-a[0], b[1]-a[1])
    return a[0]+(b[0]-a[0])*d/n, a[1]+(b[1]-a[1])*d/n


def inset(ring, d):
    """Move each edge of a convex counterclockwise ring inward by d."""
    out = []
    for i, p in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u, v = toward((0, 0), (p[0]-a[0], p[1]-a[1]), 1), toward((0, 0), (c[0]-p[0], c[1]-p[1]), 1)
        k = d/(1+u[0]*v[0]+u[1]*v[1])
        out.append((p[0]-(u[1]+v[1])*k, p[1]+(u[0]+v[0])*k))
    return out


def notch(a, b):
    """Terrace cut in a long face, deepest a third of the way along."""
    wall_length = hypot(b[0]-a[0], b[1]-a[1])
    first, last, mid = toward(a, b, 1), toward(a, b, wall_length-2.3), toward(a, b, wall_length*.35)
    nx, ny = (a[1]-b[1])/wall_length, (b[0]-a[0])/wall_length
    return [first, (mid[0]+4.5*nx, mid[1]+4.5*ny), last]


CUTS = [notch(W, SW), notch(E, NE)]


def shaft(m):
    m.prism(SHAFT, GRADE, LOBBY, glass("355468"), cap=False)
    for i, (a, b) in enumerate(edges(SHAFT)):
        wall, skin = m.wall(a, b), SKIN[(0, 1, 0, 2, 1, 0)[i]]
        m.quad((*a, LOBBY), (*b, LOBBY), (*b, TERRACE), (*a, TERRACE), skin)
        m.quad((*a, BAND), (*b, BAND), (*b, TOP), (*a, TOP), skin)
        bays = round(wall.length/1.45)
        step = wall.length/bays
        for row, z in enumerate(LEVELS + CROWN):
            upper = (LEVELS[row+1] if row+1 < len(LEVELS) else TERRACE) if row < len(LEVELS) else z+4.1
            wall.panel(wall.length/2, z-.19, wall.length, .38, ALLOY, .1)
            for j in range(0, bays-1, 2):
                # One room is two lights wide. The same rooms stay lit far away.
                key = (row*row*31 + row*57 + j*j*13 + j*37 + i*71) % 97
                s = (j+1)*step
                if key < 9 and row < len(LEVELS):
                    wall.panel(s, z+.24, step*2-.14, upper-z-.48, ROOMS[key % 3], .055)
                elif m.detail and key < 38:
                    wall.panel(s-step/2, z+.24, step-.1, upper-z-.48, PANES[key % 3], .055)
                if m.detail and key % 5 == 2 and row < len(LEVELS):
                    # Low rail of an opening sash.
                    wall.panel(s+step/2, z+.98, step, .1, ALLOY, .09)
        wall.panel(wall.length/2, TOP-.6, wall.length, .6, PALE, .12)
        if m.detail:
            for j in range(bays+1):
                s = min(max(j*step, .08), wall.length-.08)
                # A broader joint marks the party walls every few rooms.
                w = .2 if j % 5 == (i*2) % 5 else .1
                wall.panel(s, LOBBY, w, TERRACE-LOBBY, ALLOY, .13)
                wall.panel(s, BAND, w, TOP-BAND, ALLOY, .13)


def crown(m):
    w, e = CUTS
    ring = [SW, S, E, *e, NE, N, W, *w]
    m.prism(ring, TERRACE, BAND, SKIN[2], cap=False)
    for a, b, c in CUTS:                                   # Shaded inner glass
        for p, q in ((a, b), (b, c)):
            wall = m.wall(p, q)
            wall.panel(wall.length/2, TERRACE, wall.length, BAND-TERRACE, glass("456b85"), .02)
    for cut in CUTS:
        first, mid, last = cut
        deck = [first, last, mid]
        if (last[0]-first[0])*(mid[1]-first[1]) - (last[1]-first[1])*(mid[0]-first[0]) < 0:
            deck.reverse()
        m.cap(deck, TERRACE, pavers("7d8b91"))
        m.cap(deck[::-1], BAND, "87908f")
        rail = m.wall(first, last)
        rail.panel(rail.length/2, TERRACE, rail.length, 1.05, silvered("8eabb9"), .02)
        m.quad(rail.pt(rail.length, TERRACE, 0), rail.pt(0, TERRACE, 0),
               rail.pt(0, TERRACE+1.05, 0), rail.pt(rail.length, TERRACE+1.05, 0), silvered("8eabb9"))
        rail.panel(rail.length/2, TERRACE-.2, rail.length, .4, ALLOY, .1)
        for a, b in ((first, mid), (mid, last)):
            wall = m.wall(a, b)
            n = round(wall.length/2.9)
            for j in range(n):
                if j % 4 == 1:
                    wall.panel((j+.5)*wall.length/n, TERRACE+.3, wall.length/n-.2, 3.4, ROOMS[j % 3], .05)
            if m.detail:
                wall.panel(wall.length/2, TERRACE+4.1, wall.length, .2, ALLOY, .06)
                for j in range(1, 2*n):
                    wall.panel(j*wall.length/(2*n), TERRACE, .09, BAND-TERRACE, ALLOY, .08)
    for a, b in ((SW, S), (S, E), (e[-1], NE), (NE, N), (N, W), (w[-1], SW)):
        wall = m.wall(a, b)
        n = max(1, round(wall.length/1.45))
        wall.panel(wall.length/2, TERRACE-.19, wall.length, .38, ALLOY, .1)
        wall.panel(wall.length/2, TERRACE+4.1, wall.length, .38, ALLOY, .1)
        if m.detail:
            for j in range(n+1):
                wall.panel(min(max(j*wall.length/n, .08), wall.length-.08), TERRACE, .1, BAND-TERRACE, ALLOY, .13)


def balcony(m, prior, corner, following, back, front, z):
    """Tapers away along one face, turns the corner and stops square."""
    a, b = toward(corner, prior, back), toward(corner, following, front)
    u, v = toward((0, 0), (corner[0]-prior[0], corner[1]-prior[1]), 1), \
        toward((0, 0), (following[0]-corner[0], following[1]-corner[1]), 1)
    k = 1.75/(1+u[0]*v[0]+u[1]*v[1])
    tip = corner[0]+(u[1]+v[1])*k, corner[1]-(u[0]+v[0])*k
    end = b[0]+1.75*v[1], b[1]-1.75*v[0]
    ring = [a, tip, end, b, corner]
    m.prism(ring, z-.3, z, CONCRETE, bottom=True)
    for p, q in ((a, tip), (tip, end), (end, b)):
        for r, s in ((p, q), (q, p)):
            m.quad((*r, z), (*s, z), (*s, z+1.05), (*r, z+1.05), silvered("9ab5c1"))


def roof(m):
    rim = inset(SHAFT, .45)
    deck = 165.4
    m.cap(SHAFT, TOP, PALE, [rim[::-1]])
    for a, b in edges(rim):
        m.quad((*b, deck), (*a, deck), (*a, TOP), (*b, TOP), "a5abae")
    m.cap(rim, deck, pavers("8f918e"))
    tilt = .075

    def spot(u, v):
        return u*cos(tilt)-v*sin(tilt), u*sin(tilt)+v*cos(tilt)

    def box(u, v, z, w, d, h, paint, top=None):
        m.box(*spot(u, v), deck+z, w, d, h, paint, tilt, top, bottom=False)

    box(0, 5.2, 0, 7.2, 6.6, 3.8, "c9c2b2", "d2cbbb")      # Lift overrun
    box(1.6, -4.6, 0, 3, 13, 2.7, "b8b2a5", "cbc4b5")      # Service spine
    box(-4.4, -5, .35, 2.8, 13.2, 2.3, metal("d9dcda"))    # Long air handler
    box(1.1, 14.2, .4, 4.2, 7.4, 2.5, metal("8fa4af"))     # Twin-fan cooler
    box(2.3, 21, .3, 2.2, 1.7, 1.5, PALE)
    for v in (12.4, 16):
        x, y = spot(1.1, v)
        m.column(x, y, deck+2.9, 1.55, .32, metal("6c7d87"), 12, cap="37434b")
        if m.detail:
            for k in range(4):
                m.box(x, y, deck+3.23, 2.7, .24, .04, PALE, tau*k/8, bottom=False)
    for u, v in ((.6, -15.3), (-1.8, -19.3)):              # Timber house tanks
        x, y = spot(u, v)
        m.column(x, y, deck+.6, 2.1, 2.9, "927052", 14, cap=False)
        m.column(x, y, deck+3.5, 2.25, .95, "bd9771", 14, upper=0)
        if m.detail:
            for z in (.9, 1.7, 2.5, 3.2):
                m.column(x, y, deck+z, 2.13, .06, DARK, 14, cap=False)
            for k in range(4):
                m.box(x+1.4*cos(pi/4+k*pi/2), y+1.4*sin(pi/4+k*pi/2), deck, .2, .2, .6, DARK, bottom=False)
    if m.detail:
        for k in range(6):
            box(3.7, -9.6+k*2, 0, .8, 1.2, 1.1+.3*(k % 2), ALLOY)
            box(-1.2, -9+k*1.9, 0, .7, .8, .9, PALE)
        for v in (-1, 3, 8):
            box(-6.4, v, .3, .35, 3.2, .35, PALE)


def podium(m):
    grey = metal("b4bcc2")
    # The broad aluminium wing keeps the 43rd Street wall.
    m.prism(WEST, GRADE, 17.5, grey, cap=False)
    m.cap(WEST, 16.55, pavers("c5c6c1"))
    for a, b in ((WEST[5], WEST[0]), (WEST[0], WEST[1])):
        wall = m.wall(b, a)
        wall.panel(wall.length/2, 16.55, wall.length, .95, grey, 0)
        m.wall(a, b).box(hypot(a[0]-b[0], a[1]-b[1])/2, 17.35, wall.length, .5, .2, PALE, -.25)
    front = m.wall(WEST[0], WEST[1])
    span = front.length
    opening = span-3.8
    middle = span/2-.5
    front.panel(middle, 7.1, opening, 7.5, glass("2f4a50"), .06)
    front.box(middle, 6.75, opening+.6, .55, .35, PALE, .15)
    front.box(middle, 14.6, opening+.6, .55, .35, PALE, .15)
    for j in range(7):
        if j in (1, 4, 5):
            front.panel(middle-opening/2+(j+.5)*opening/7, 7.4, opening/7-.3, 3.1, window("6f8583"), .1)
    front.panel(span-.75, 3.2, 1.25, 14.1, "24282c", .14)     # Blank vertical sign
    for j in range(5):
        s = 2.8+j*4.9
        front.panel(s, -1.4, 4.2, 4.8, "3a4248" if j != 3 else window("6d7a7c"), .08)
        if m.detail and j != 3:
            for k in range(9):
                front.panel(s, -1.1+k*.5, 4.1, .12, "59636a", .11)
    if m.detail:
        for j in range(8):
            s = middle-opening/2+j*opening/7
            front.box(s, 7.1, .14, .2, 7.5, DARK, .13)
        front.panel(middle, 10.8, opening, .18, DARK, .13)
        for j in range(1, 14):
            for z, h in ((3.9, 2.75), (15, 2.3)):
                front.panel(j*(span-1.5)/14, z, .06, h, "87929a", .08)

    # Recessed centre and eastern glass wing above one continuous shopfront.
    m.prism(FRONT, GRADE, 7.6, metal("6b777d"), cap="8b9292")
    shop = m.wall(FRONT[0], FRONT[1])
    n = 8
    shop.panel(shop.length/2, 5.35, shop.length-.3, 1.75, glass("55786f"), .06)
    shop.box(shop.length/2, 7.4, shop.length, .5, .3, DARK, .1)
    for j in range(n):
        s = (j+.5)*shop.length/n
        shop.panel(s, -1.2, shop.length/n-.22, 4.9, window("7b8d8c") if j in (2, 5) else glass("354e54"), .07)
        if m.detail:
            shop.box(j*shop.length/n+.08, -1.2, .16, .24, 8.4, DARK, .1)
    m.prism(EAST, GRADE, 12.9, metal("717d83"), cap=False)
    m.cap(EAST, 12.1, "989c98")
    side = m.wall(EAST[0], EAST[1])
    side.panel(side.length/2, 7.75, side.length-.5, 4.6, glass("719b93"), .06)
    side.panel(side.length/2-1.7, 7.9, 1.5, 1.8, window("aeb39d"), .09)
    for a, b in ((EAST[0], EAST[1]), (EAST[1], EAST[2]), (EAST[2], EAST[3])):
        wall = m.wall(b, a)
        wall.panel(wall.length/2, 12.1, wall.length, .8, metal("717d83"), 0)
    if m.detail:
        for j in range(6):
            side.panel(.3+j*(side.length-.6)/5, 7.75, .13, 4.6, DARK, .12)
        side.panel(side.length/2, 9.9, side.length-.5, .12, DARK, .12)
    # Three round skylights over the pool hall.
    for t in (.24, .48, .72):
        x = EAST[0][0]+(EAST[3][0]-EAST[0][0])*t+4
        y = EAST[0][1]+(EAST[3][1]-EAST[0][1])*t-2.2
        m.column(x, y, 12.1, 1.75, .55, PALE, 16, cap=False)
        m.column(x, y, 12.65, 1.75, .3, glass("8fb0bd"), 16, upper=1.2)
        if m.detail:
            for k in range(3):
                m.box(x, y, 12.96, 2.3, .07, .05, PALE, k*pi/3, bottom=False)

    m.prism(NORTH, GRADE, 7.4, STONE, cap="7e8580")
    m.box(-9.5, 20.5, 7.4, 3.2, 2.4, 1.5, "c4c3bc", -.5, bottom=False)


def garden(m):
    """Residents' deck on the west wing."""
    z = 16.55
    lawn, soil = turf("6d9a4d"), "655c4c"
    m.prism(at((-12.3, 3), (-3, 3), (-3.5, 11.4), (-9.6, 11.4)), z, z+.16, lawn)
    # A deep planted border follows the neighbour's wall.
    m.prism(at((-23.8, -10.4), (-20.5, -11.8), (-11.1, 5), (-13.4, 9)), z, z+.65, "9b9e99", cap=soil)
    for x, y, a, b in ((-4.4, -18.2, 3.1, 2.4), (-3.4, -10.6, 1.8, 2.7)):
        x, y = at((x, y))[0]
        ring = [(x+a*cos(t*tau/16), y+b*sin(t*tau/16)) for t in range(16)]
        m.prism(ring, z, z+.3, "aeb0aa", cap=lawn)
    trees = [(-20, -8.4, 3.6), (-17.7, -4.2, 4.2), (-15.4, -.2, 3.4), (-13.4, 3.6, 4.3), (-3.6, -9.6, 3.8)]
    for x, y, h in trees:
        m.tree(*at((x, y))[0], z+.5, h, "Japanese maple")
    if not m.detail:
        return
    for k in range(7):
        y = -13.6+k*2.35
        a, b = at((-19.8+.55*(y+13), y), (-.6, y))
        wall = m.wall(a, b)
        c, d = wall.xy(0, .12), wall.xy(wall.length, .12)
        m.quad((*c, z+.025), (*d, z+.025), (*b, z+.025), (*a, z+.025), "666d6f")
    for x, y, w, d, h, paint in ((-11.5, -6.8, 3.2, .8, 1.7, DARK), (-9.4, 1.3, 3.1, .6, 1.9, "767c7b"),
                                 (-13.6, -11.7, 1.4, .8, .7, "c46b3a"), (-10.7, -12.6, 1.4, .8, .7, "c46b3a"),
                                 (-8.7, -3.2, 2.4, .9, .7, "4c4d4b"), (-5.5, -3.2, 1, 1, .7, "c46b3a"),
                                 (-8.7, -.9, 2.4, .9, .7, "4c4d4b"), (-4.9, .2, 1.5, .8, .7, "c46b3a"),
                                 (-5.4, -18.6, .8, 2, .55, "56564f"), (-3.8, -18.6, .8, 2, .55, "56564f")):
        m.box(*at((x, y))[0], z+.03, w, d, h, paint, -.5, bottom=False)
    for k in range(9):
        x, y = at((-22+k*1.05, -10.6+k*1.9))[0]
        m.ellipsoid(x, y, z+1, .8, .8, .6, "52733f" if k % 2 else "6c8248", 6, 3)


def lobby(m):
    """Thirty-foot glazed hall and its landscaped forecourt."""
    for i in (2, 3, 4):
        wall = m.wall(SHAFT[i], SHAFT[(i+1) % 6])
        n = round(wall.length/2.9)
        for j in range(n):
            s = (j+.5)*wall.length/n
            if (j+i) % 3 != 1:
                wall.panel(s, .5, wall.length/n-.5, 4.5 if j % 2 else 7.6, window("7f959b"), .06)
            if m.detail:
                wall.box(j*wall.length/n+.12, -.6, .24, .35, LOBBY+.4, ALLOY, .1)
        if m.detail:
            wall.panel(wall.length/2, 5.2, wall.length, .16, ALLOY, .14)
    door = m.wall(E, NE)
    door.box(19, 3.9, 7.5, 3.2, .3, PALE, 1.6)
    door.panel(19, 3.93, 6.5, .24, warm("ffdda3"), 3.23)
    x0, y0 = at((29.3, 14.2))[0]
    with m.drape():
        m.cap(COURT, .1, pavers("a7a7a1"))
        m.cap(at((-1.2, 31.4), (6.4, 26.8), (10, 33.6), (17.5, 29.5), (17.9, 34.8), (4.7, 42)),
              .1, pavers("a7a7a1"))
        m.cap(circle(x0, y0, 7.6, 32), .15, setts("777b7c"))
        m.cap(circle(x0, y0, 2.6, 20), .22, "667d47")
        m.cap(at((21, -4.6), (27.4, -8.3), (32.4, .8), (29.6, 5.2), (24.5, 5.2), (20.6, 2)), .17, "5f7b45")
        m.cap(at((36.8, 11.9), (39.4, 16.7), (37.4, 18.6), (35.8, 21.4)), .17, "5f7b45")
        m.cap(POOL, .2, water("456f7a"))
        if m.detail:
            for a, b in edges(POOL):
                m.wall(a, b).box(hypot(a[0]-b[0], a[1]-b[1])/2, 0, hypot(a[0]-b[0], a[1]-b[1]), .35, .4, STONE)
        for x, y in ((23.4, 1.4), (27.6, -3.2), (30.4, 1.8), (37.6, 16.8)):
            m.tree(*at((x, y))[0], .15, 4.8, "Japanese maple")
        for x, y in ((20.6, 27), (22.2, 8.5), (34.6, 23)):
            m.light(*at((x, y))[0], 1, 5, "ffc78a")
    m.column(x0, y0, -.8, 2.75, 1.25, "a09f98", 20, cap="667d47")
    m.tree(x0, y0, .45, 4.2, "Japanese maple")
    # East boundary wall, and falling water beside the reflecting pool.
    a, b = at((33.2, 1), (42.6, 18.3))
    wall = m.wall(b, a)
    wall.box(wall.length/2, -1.5, wall.length, .45, 9.2, STONE)
    if m.detail:
        for j in range(1, 8):
            wall.panel(j*wall.length/8, -.5, .06, 8, "8b8980", .25)
        for z in (2, 4.8):
            wall.panel(wall.length/2, z, wall.length, .06, "8b8980", .25)
    a, b = NORTH[2], NORTH[3]
    fall = m.wall(a, b)
    fall.box(fall.length/2, -1.5, fall.length, .5, 11.3, "777e7c", .1)
    fall.panel(fall.length/2, .3, fall.length-1.4, 9, cascade("92afb7"), .4)


def build(m):
    shaft(m)
    crown(m)
    roof(m)
    podium(m)
    garden(m)
    lobby(m)
    # Every third floor, with the kink stacks one floor above the corner ones.
    for k in range(12):
        z = HOMES+3.25*(3*k+1)
        balcony(m, W, SW, S, 6.2, 4.2, z)
        balcony(m, E, NE, N, 6.2, 4.2, z)
        balcony(m, N, W, SW, 5.4, 3.8, z+3.25)
        balcony(m, S, E, NE, 5.4, 3.8, z+3.25)
