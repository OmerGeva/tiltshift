"""The Bond, a 44-storey residential tower behind 1110 Brickell Avenue, Miami.

Local X runs south along the street and local Y runs east, so the street
facade is on negative Y. Levels are metres above grade from the 2024 survey.
"""
from art import glass, leaf, metal, warm, water


PLACE = dict(name="The Bond on Brickell", at=[-80.19256571, 25.76279989],
             group="attraction", angle=-103.07, view=[0, -4, 74, 17.95, 58, 38],
             detail=62, replace=[[-26.3, -24.3, 26.6, 24.2]],
             lot=dict(ground=[-27.4, -26.4, 27.7, 24.9], surface="plaza"))

WHITE = "eeefec"
SLAB = "dfe2e0"
GREY = "8b8d95"
CONCRETE = "c3c7ca"
ROOF = "cdc7ba"
DECK = "9a8472"
TEAL = glass("3b9493")
DEEP = glass("2d6c70")
BLUE = glass("245b7c")
DARK = glass("30383f")
RAIL = "a9c6c1"
LOUVRE = metal("34373d")
STEEL = metal("a8adb0")
ROOMS = (warm("6d9a90"), warm("7ea396"), warm("639088"))
SHAFT = glass("344d5f")

# Surveyed slab levels. The two breaks in the 3.05 m rhythm are real.
FLOORS = [42.6, 45.65, 48.7, 51.75, 54.8, 57.85, 60.9, 63.9, 66.95, 70., 73.05,
          76.1, 79.15, 82.2, 85.25, 88.55, 91.6, 94.65, 97.7, 100.75, 103.85,
          106.9, 109.9, 112.95, 116., 119.05, 122.1, 125.15, 128.15, 131.7]
TOP, SOFFIT, FLAT = 135.25, 138.2, 140.6
LOFTS = [6.05, 9.05, 15.15, 21.25, 27.35, 33.45, 39.55]
LEVELS = [2.95, 6.05, 9.05, 12.1, 15.15, 18.2, 21.25, 24.3, 27.35, 30.4, 33.45, 36.5, 39.55] + FLOORS
W, E, N, S = -22.7, -.1, -25.8, 26.


def span(m, x0, x1, y0, y1, z, top, tint, cap=None, bottom=False):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, tint, top=cap, bottom=bottom)


def occupied(floor, bay, side):
    return (floor*7+bay*11+side*5+floor*bay*3) % 17 < 2


def room(floor, bay):
    return ROOMS[(floor*2+bay) % 3]


def end_wall(m, face, side, columns, levels, first=0):
    """Flat ends: broad teal panes, narrow dark ones and white piers."""
    end = TOP if levels[-1] == FLOORS[-1] else FLOORS[0]
    ends = levels[1:]+[end]
    for b, (s, width) in enumerate(columns):
        pane = DEEP if width < 1.5 else TEAL
        if not m.detail:
            face.panel(s, levels[0], width, end-levels[0], pane, .05)
        for f, (z, up) in enumerate(zip(levels, ends)):
            on = occupied(f+first, b, side)
            if m.detail:
                face.panel(s, z+.12, width, up-z-.5, room(f, b) if on else pane, .05)
                if width > 1.5:
                    face.panel(s, z+1.05, width, .09, SLAB, .09)
            elif on:
                face.panel(s, z+.12, width, up-z-.5, room(f, b), .12)
    if not m.detail:
        length = sum(w for _, w in columns)
        lo, hi = columns[0][0]-columns[0][1]/2, columns[-1][0]+columns[-1][1]/2
        for z in ends[:-1]:
            face.panel((lo+hi)/2, z-.38, hi-lo, .5, WHITE, .09)


def balconies(m, side, bays, levels, first=0):
    """Glass behind a slab and a glazed rail at every surveyed level."""
    wall, sign, out = (W, -1, -24.35) if side == 0 else (E, 1, 1.4)
    face = m.wall((N, W), (S, W)) if side == 0 else m.wall((S, E), (N, E))
    along = (lambda x: x-N) if side == 0 else (lambda x: S-x)
    ends = levels[1:]+[TOP]
    for b, (x0, x1) in enumerate(bays):
        mid, width = (x0+x1)/2, x1-x0
        face.panel(along(mid), levels[0]+.1, width-.3, TOP-levels[0]-.4, TEAL, .04)
        rooms = max(1, round(width/4.2))
        for f, (z, up) in enumerate(zip(levels, ends)):
            front = m.wall((x0, out), (x1, out)) if side == 0 else m.wall((x1, out), (x0, out))
            if m.detail:
                span(m, x0, x1, min(wall, out), max(wall, out), z-.24, z, WHITE, SLAB, True)
            else:
                lo, hi = min(wall, out), max(wall, out)
                front.panel(width/2, z-.24, width, .24, WHITE, 0)
                m.quad((x0, lo, z), (x1, lo, z), (x1, hi, z), (x0, hi, z), SLAB)
            front.panel(width/2, z, width, 1.12, RAIL, 0)
            if m.detail:
                front.panel(width/2, z+1.06, width, .1, STEEL, .04)
                for x, flip in ((x0, 0), (x1, 1)):
                    a, c = (x, wall), (x, out)
                    if flip ^ (side == 1):
                        a, c = c, a
                    m.wall(a, c).panel(abs(out-wall)/2, z, abs(out-wall), 1.12, RAIL, 0)
            if m.detail and up-z > 4:
                face.panel(along(mid), z+3.02, width-.3, .3, SLAB, .12)
            for r in range(rooms):
                u = x0+(r+.5)*width/rooms
                if occupied(f+first, b*4+r, side+2):
                    face.panel(along(u), z+.1, width/rooms-.7, min(up-z, 3.05)-.5, room(f, r), .1)
                if m.detail:
                    face.panel(along(u+width/rooms*.36), z+.06, .55, up-z-.34, WHITE, .14)


def tower(m):
    span(m, N, S, W, E, 0, TOP, WHITE, ROOF)
    # South and north ends. Lofts line the street below the pool deck, with parking behind.
    south = m.wall((S, W), (S, E))
    cols = [(1.6, 2.7), (4.6, 1.1), (7.6, 2.8), (12.25, 2.1), (15.7, 1.1), (18.2, 1.5), (20.9, 2.5)]
    end_wall(m, south, 0, cols[:3], LEVELS[1:-len(FLOORS)], 3)
    end_wall(m, south, 0, cols, FLOORS)
    garage(m, south, 11.5, 22.6)
    north = m.wall((N, E), (N, W))
    end_wall(m, north, 1, [(1.7, 2.7), (4.8, 1.1), (7.8, 2.8), (11.3, 1.1), (14.7, 2.8), (17.8, 1.1), (20.9, 2.7)], FLOORS)
    end_wall(m, north, 1, [(17.8, 1.1), (20.9, 2.7)], LEVELS[1:-len(FLOORS)], 5)
    garage(m, north, 0., 16.2)

    west = [(-25., -14.2), (-12.1, -6.5), (1.4, 12.), (14.2, 25.2)]
    balconies(m, 0, west, LOFTS[1:]+FLOORS)
    east = [(-25., -12.9), (-9.3, -5.), (-4.1, 3.7), (4.7, 9.4), (13.1, 25.2)]
    balconies(m, 1, east, FLOORS[1:], 6)
    # White fins separate the bays and stop the balconies short of each corner.
    for x0, x1 in ((-14.2, -12.1), (12., 14.2)):
        span(m, x0, x1, -23.3, W, 6.05, TOP, WHITE)
    for x0, x1 in ((-12.9, -12.), (12.2, 13.1)):
        span(m, x0, x1, E, .6, 42.6, TOP, WHITE)
    for x0, x1 in ((-12., -9.3), (9.4, 12.2)):
        m.wall((x1, .3), (x0, .3)).panel((x1-x0)/2, 42.6, x1-x0, TOP-42.6, TEAL, 0)
        if m.detail:
            for z in FLOORS[1:]:
                m.wall((x1, .3), (x0, .3)).panel((x1-x0)/2, z-.3, x1-x0, .34, SLAB, .04)
    for x0, x1 in ((-5., -4.1), (3.7, 4.7)):
        span(m, x0, x1, E, 1.5, 42.6, SOFFIT, GREY)

    # The glazed lift shaft on the street side rises into the roof lantern.
    for x0, x1 in ((-6.5, -5.3), (.2, 1.4)):
        span(m, x0, x1, -23.6, W, 6.05, SOFFIT, GREY)
    shaft = m.wall((-5.3, -23.2), (.2, -23.2))
    shaft.panel(2.75, 6.05, 5.5, 132.2, SHAFT, 0)
    if m.detail:
        for z in LEVELS[2:]:
            shaft.panel(2.75, z-.16, 5.5, .16, LOUVRE, .05)

    # Offset grey ribbons fold around the south end.
    def ribbon(s, z, w, h):
        south.box(s, z, w, .5, h, GREY, .22)
    ribbon(9.95, 92.2, 1.45, SOFFIT-92.2)
    ribbon(4.85, 91.2, 11.65, 1.)
    ribbon(-.4, 40.2, 1.15, 51.)
    ribbon(4.85, 39.2, 11.65, 1.)
    ribbon(9.95, 0, 1.45, 39.2)
    ribbon(13.95, 39.2, 1.3, 67.2)
    ribbon(18.8, 106.4, 11., 1.)
    span(m, 14.2, 26., -24.6, -24.3, 91.2, 92.2, GREY)
    span(m, 13.1, 26., 1.35, 1.65, 106.4, 107.4, GREY)
    span(m, -26., -13.1, 1.35, 1.65, 109.4, 110.4, GREY)
    span(m, -26., -13.1, 1.35, 1.65, 69.5, 70.5, GREY)
    span(m, -13.6, -12.8, 1.35, 1.65, 70.5, 109.4, GREY)


def crown(m):
    # Recessed penthouses below a deep grey canopy.
    for ring in ([(3., -21.), (22.8, -21.), (22.8, -12.8), (18.6, -12.8), (18.6, -8.7), (22.8, -8.7), (22.8, -2.2),
                  (3., -2.2)], [(-23.3, -12.8), (-3., -12.8), (-3., -2.2), (-23.3, -2.2)]):
        m.prism(ring, TOP, SOFFIT, TEAL, cap=False)
    span(m, -3., 3., -12.8, -.6, TOP, SOFFIT, GREY)
    canopy = [(3., -23.6), (26.4, -23.6), (26.4, -12.6), (20.3, -12.6), (20.3, -8.9), (26.4, -8.9),
              (26.4, 1.5), (2.8, 1.5), (2.8, 0.), (-2.8, 0.), (-2.8, 1.5), (-26., 1.5), (-26., -13.2),
              (-7., -13.2), (-7., -12.4), (3., -12.4)]
    m.prism(canopy, SOFFIT, FLAT, GREY, cap=ROOF)
    m.cap([(x, y) for x, y in canopy[::-1]], SOFFIT, WHITE)
    heights = [142.7]*5+[141.8]*4+[142.7]*7
    for i, wall in enumerate(m.walls(canopy)):
        if i in (12, 13, 14):
            continue
        wall.box(wall.length/2, FLAT, wall.length, .3, heights[i]-FLAT, GREY, -.15)
    span(m, -26., -7., -13.35, -13.05, TOP, 142.7, GREY)
    # Terrace rails and slim posts.
    south = m.wall((26.2, -23.4), (26.2, 1.2))
    south.panel(5.4, TOP, 10.8, 1.1, RAIL, 0)
    south.panel(19.5, TOP, 10.2, 1.1, RAIL, 0)
    m.wall((26.2, 1.4), (3., 1.4)).panel(11.6, TOP, 23.2, 1.1, RAIL, 0)
    m.wall((-3., 1.4), (-26., 1.4)).panel(11.5, TOP, 23., 1.1, RAIL, 0)
    m.wall((1.4, -24.3), (25.2, -24.3)).panel(11.9, TOP, 23.8, 1.1, RAIL, 0)
    span(m, 25.2, 26.4, -24.35, 1.4, TOP-.3, TOP, WHITE)
    span(m, 1.4, 25.2, -24.35, W, TOP-.3, TOP, WHITE)
    span(m, -25.8, 25.2, E, 1.4, TOP-.3, TOP, WHITE)
    for x, y in ((25.6, -22.9), (25.6, -13.4), (25.6, -8.2), (25.6, .7), (13.6, -22.9), (13.6, .8), (-13., .8), (-25.3, .8)):
        m.box(x, y, TOP, .55, .55, SOFFIT-TOP, WHITE, top=False, bottom=False)

    # Open cooling well at the north-west, solid below and louvred above.
    for x0, x1, y0, y1 in ((-26., -6.6, -23.6, -23.3), (-26., -25.7, -23.3, -13.35)):
        span(m, x0, x1, y0, y1, 134.6, 138.2, GREY)
        span(m, x0, x1, y0, y1, 138.6, 142.55, LOUVRE, bottom=True)
    if m.detail:
        for z in range(9):
            h = 138.8+z*.42
            m.wall((-26., -23.6), (-6.6, -23.6)).panel(9.7, h, 19.4, .11, GREY, .06)
            m.wall((-26., -13.35), (-26., -23.6)).panel(5.12, h, 10.25, .11, GREY, .06)
        for x in (-24.4, -19.6, -14.8, -10.):
            m.box(x, -23.45, 138.2, .3, .3, .4, LOUVRE, top=False, bottom=False)
    span(m, -22.4, -10.9, -19.9, -15.9, TOP, 141.2, STEEL)
    for x in (-20.4, -16.65, -12.9):
        m.column(x, -17.9, 141.2, 1.65, .3, LOUVRE, 12 if m.detail else 6)
        if m.detail:
            m.column(x, -17.9, 141.5, .45, .12, STEEL, 6)
            for u, v in ((3., .22), (.22, 3.)):
                m.box(x, -17.9, 141.5, u, v, .06, STEEL, bottom=False)

    # Blue lift lantern, stair and the surveyed plant.
    span(m, -6.6, 3., -23.3, -16.9, TOP, 147.1, BLUE, ROOF)
    span(m, -6.7, 3.1, -23.4, -16.8, 147.1, 147.6, GREY, LOUVRE)
    if m.detail:
        for ring in ([(-6.6, -23.3), (3., -23.3), (3., -16.9), (-6.6, -16.9)],):
            for wall in m.walls(ring):
                n = round(wall.length/1.6)
                for i in range(1, n):
                    wall.panel(i*wall.length/n, FLAT, .1, 6.5, LOUVRE, .05)
                wall.panel(wall.length/2, 143.8, wall.length, .14, LOUVRE, .06)
    span(m, -6.6, -3., -16.8, -12.4, TOP, 143.2, WHITE, ROOF)
    m.column(-1.8, -20.1, 147.6, .07, 2.2, STEEL, 4)
    m.box(1.9, -17.9, 147.6, .4, .4, .55, "c0432f", bottom=False)
    for x0, x1, y0, y1, h in ((-17.6, -14.9, -5.7, -.6, 143.4), (-18.4, -12.4, -10.9, -7.4, 144.1),
                              (-.9, 1.8, -10.7, -1.3, 143.6), (10.1, 12.8, -13.9, -8.7, 143.4)):
        span(m, x0, x1, y0, y1, FLAT, h, STEEL if h != 144.1 else WHITE)
        if m.detail:
            m.box((x0+x1)/2, (y0+y1)/2, h, 1.5, 1.5, .25, LOUVRE, bottom=False)
    if m.detail:
        for x0, x1, y0, y1, h in ((-20.4, -19.6, -11.6, -3.4, 142.1), (-14.3, -8.4, -6.6, -5.2, 142.4),
                                  (13., 19.2, -11.8, -10.9, 142.1), (13.2, 14.9, -6.9, -4., 142.9),
                                  (3.2, 4.4, -13., -6.4, 142.), (-1., 4., -14.3, -13., 142.2)):
            span(m, x0, x1, y0, y1, FLAT, h, STEEL)


def garage(m, wall, start, stop):
    """Pale spandrels with open parking behind, ten decks high."""
    for i in range(10):
        z = 6.9+i*3.05
        wall.panel((start+stop)/2, z, stop-start, 1.35, DARK, .06)
    if m.detail:
        n = round((stop-start)/5.6)
        for i in range(1, n):
            wall.panel(start+i*(stop-start)/n, 6.5, .5, 31., CONCRETE, .12)


def podium(m):
    x0, x1, y1, deck = -26.1, 26.5, 24.1, 38.35
    ring = [(x0, E), (x1, E), (x1, y1), (x0, y1)]
    m.sides(ring, 0, ring, deck, CONCRETE)
    m.cap(ring, deck, DECK)
    walls = m.walls(ring)
    garage(m, walls[1], 1.5, 22.9)
    garage(m, walls[2], 1.4, 51.2)
    garage(m, walls[3], 1.3, 22.8)
    span(m, x0, x1, y1-.3, y1, deck, 40.4, WHITE)
    span(m, x1-.3, x1, 5.5, y1-.3, deck, 39.5, WHITE)
    span(m, x0, x0+.3, 5.5, y1-.3, deck, 39.4, WHITE)
    # Lounge and gym wings either side of the glazed pool lobby.
    for a, b in ((-26.1, -12.2), (13.1, 26.5)):
        span(m, a, b, E, 5.45, deck, 42.6, DARK, DECK)
        m.wall((b, 5.45), (a, 5.45)).panel((b-a)/2, 42.1, b-a, 1.55, SLAB, .06)
        end = m.wall((b, E), (b, 5.45)) if b > 20 else m.wall((a, 5.45), (a, E))
        end.panel(2.78, 38.35, 5.55, 1., CONCRETE, .06)
        end.panel(2.78, 42.1, 5.55, 1.55, SLAB, .06)
    m.wall((13.1, 0), (-12.2, 0)).panel(12.65, deck, 25.3, 3.7, DEEP, 0)
    for i in (1, 4, 6):
        m.wall((13.1, 0), (-12.2, 0)).panel(1.8+i*3.6, deck+.15, 2.7, 3., ROOMS[i % 3], .05)
    if m.detail:
        for i in range(1, 7):
            m.wall((13.1, 0), (-12.2, 0)).panel(i*3.6, deck, .16, 3.7, WHITE, .07)

    # T-shaped pool in its white surround.
    span(m, -13.6, 14.1, 11.2, 20.2, deck, deck+.12, WHITE)
    span(m, -4.7, 5.3, 1.6, 11.2, deck, deck+.12, WHITE)
    pool = water("50bccd")
    m.cap([(-11.4, 13.4), (-2.4, 13.4), (-2.4, 3.6), (2.9, 3.6), (2.9, 13.4), (11.8, 13.4), (11.8, 18.), (-11.4, 18.)],
          deck+.18, pool)
    # North pergola and green arbour, planting at the south and east.
    timber = "815a45"
    span(m, -25.6, -18.6, 6., 17.6, 41.1, 41.35, timber, bottom=True)
    span(m, -25.2, -20., 18.4, 23.6, 41.8, 42.05, leaf("56733f"), bottom=True)
    if m.detail:
        for x, y, h in ((-25.2, 6.4, 41.1), (-19., 6.4, 41.1), (-25.2, 17.2, 41.1), (-19., 17.2, 41.1),
                        (-24.8, 23.2, 41.8), (-20.4, 23.2, 41.8)):
            m.box(x, y, deck, .25, .25, h-deck, timber, top=False, bottom=False)
        for i in range(11):
            m.box(-22.1, 6.7+i*1.02, 41.35, 6.8, .22, .16, "a5765b", bottom=False)
        for i in range(9):
            m.box(-10.5+i*2.8, 21.6, deck, .8, 1.9, .42, WHITE, bottom=False)
        for i in range(4):
            for x in (-11.2+i*1.8, 6.6+i*1.8):
                m.box(x, 8.6, deck, .8, 1.9, .42, WHITE, bottom=False)
    hedge = leaf("4f7142")
    span(m, 24.4, 26.1, 6., 23.7, deck, 40.6, hedge)
    span(m, 15., 24.4, 22., 23.7, deck, 40.2, hedge)
    span(m, -18., 15., 22.9, 23.7, deck, 39.6, hedge)
    for x, y, h in ((16.6, 20.1, 8.4), (16.8, 11.3, 7.8)):
        m.tree(x, y, deck, h, "palm")


def street(m):
    """Glazed ground floor below a full-width canopy. Its layout is estimated."""
    face = m.wall((N, W), (S, W))
    # Vehicle entry in the north bay, matching the apron seen from above.
    face.panel(6.5, .06, 7.2, 4.5, DARK, .08)
    face.panel(6.5, 4.56, 7.2, .5, GREY, .12)
    m.light(-19.3, -24.4, 4.2, 5., "ffe0b4")
    for i in range(9):
        if i in (0, 1):
            continue
        s = 3.1+i*5.7
        door = i == 4
        face.panel(s, .25, 4.7, 5.1, ROOMS[1] if door or i in (3, 6) else DARK, .08)
        if m.detail:
            face.panel(s, 3.2, 4.7, .14, STEEL, .13)
            face.panel(s, .25, .12, 5.1, STEEL, .13)
    span(m, -25.6, 26., -24.3, W, 5.7, 6.05, WHITE, SLAB, True)
    if m.detail:
        for x in (-25., -13.1, -6., .8, 13.1, 25.4):
            m.box(x, -23.7, 0, .7, .7, 5.7, WHITE, top=False, bottom=False)
    m.light(-2.5, -24.6, 4.8, 9., "ffd6a0")


def build(m):
    podium(m)
    tower(m)
    crown(m)
    street(m)
