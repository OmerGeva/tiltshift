"""Royalton Park Avenue, a stacked glass hotel with a luminous street corner.

Local +X runs along East 29th Street towards Park Avenue South, +Y faces
East 29th Street. Terrace levels come from classified USGS lidar.
"""
from art import glass, lit, metal, rectangle, warm, water, window

PLACE = dict(name="Royalton Park Avenue", at=[-73.9841358, 40.7439271],
             angle=-28.9, group="hotel", view=[2, 1, 38, 18.45, 47, -115],
             detail=70, anchor=[0, 0, 74], replace=[[0, 0, 10, 10]])

STONE = "bdb6ab"     # warm grey panels, piers and crown frame
BAND = "8f8a83"
CHAR = "41444b"      # projecting picture frames
GRANITE = "34353a"
BROWN = "594943"     # roof lounge and plant screens
SOFFIT = "a38873"
MULL = metal("5b6066")
PANE = glass("7d929b")
DEEP = glass("35454f")
RAIL = "8a9ba1"
DECK = "8a7d73"
ROOF = "55575a"
WHITE = "c9c5bc"
LED = lit("b7d4ff")
ROOM = [window("d9ae72"), window("c99a68"), window("e0bd88")]

BASE, FLOOR = 11.2, 3.145   # eleven hotel floors end at the 45.8 m terrace
TERRACE, SHELF, POOL, LOUNGE, TOP = 45.8, 55.1, 60.0, 64.3, 70.1


def level(i):
    return BASE+i*FLOOR


def bay(m, wall, a, b, z, floors, height, panes, seed, band=.42, lights=5):
    """A strip of windows. Dark panes merge, lit rooms stay separate."""
    mid, width = (a+b)/2, b-a
    wall.panel(mid, z, width, floors*height, PANE, .06)
    step = width/panes
    for j in range(floors):
        for i in range(panes):
            k = (j*37+i*23+seed*19+i*j*7+j*j*5) % 31
            if k < lights:
                wall.panel(a+(i+.5)*step, z+j*height+band+.06, step-.24,
                           height-band-.14, ROOM[k % 3], .11)
        wall.panel(mid, z+j*height, width, band, BAND, .17)
    if m.detail:
        for i in range(1, panes):
            wall.panel(a+i*step, z, .11, floors*height, MULL, .21)
        for j in range(floors):
            wall.panel(mid, z+j*height+height*.76, width, .08, MULL, .19)


def pier(wall, a, b, z, top, depth=.42, tint=STONE):
    """A flush-backed pilaster whose rear face stays hidden in the wall."""
    wall.box((a+b)/2, z, b-a, depth+.2, top-z, tint, (depth-.2)/2)


def frame(wall, a, b, z, top, thick=.75, depth=.95):
    out = (depth-.1)/2
    for s in (a+thick/2, b-thick/2):
        wall.box(s, z, thick, depth+.1, top-z, CHAR, out)
    for h in (z, top-thick):
        wall.box((a+b)/2, h, b-a-2*thick, depth+.1, thick, CHAR, out)


def balcony(m, wall, a, b, z, depth=1.25):
    wall.box((a+b)/2, z-.12, b-a, depth, .24, BAND, depth/2+.2)
    wall.panel((a+b)/2, z+.12, b-a, 1, RAIL, depth+.2)
    if m.detail:
        wall.box((a+b)/2, z+1.12, b-a, .07, .07, MULL, depth+.2)
        for s in (a, b):
            m.quad(wall.pt(s, z+.12, .22), wall.pt(s, z+.12, depth+.2),
                   wall.pt(s, z+1.12, depth+.2), wall.pt(s, z+1.12, .22), RAIL)
            m.quad(wall.pt(s, z+.12, depth+.18), wall.pt(s, z+.12, .22),
                   wall.pt(s, z+1.12, .22), wall.pt(s, z+1.12, depth+.18), RAIL)


def fence(m, path, z, height=1.1, tint=RAIL):
    """Thin deck screens, visible from either side."""
    for a, b in zip(path, path[1:]):
        for wall in (m.wall(a, b), m.wall(b, a)):
            wall.panel(wall.length/2, z, wall.length, height, tint, .03)
        if m.detail:
            wall.box(wall.length/2, z+height, wall.length, .12, .08, MULL)


def parapet(m, x0, y0, x1, y1, z, top, tint, coping=WHITE, t=.35):
    """An open rectangular screen. Its roof is drawn by the caller."""
    for x, y, w, d in [((x0+x1)/2, y0+t/2, x1-x0, t), ((x0+x1)/2, y1-t/2, x1-x0, t),
                       (x0+t/2, (y0+y1)/2, t, y1-y0-2*t), (x1-t/2, (y0+y1)/2, t, y1-y0-2*t)]:
        m.box(x, y, z, w, d, top-z, tint, top=coping, bottom=False)


def podium(m):
    lot = [(1.2,-17.8), (19.9,-17.8), (19.9,14.1), (-22.6,14.1),
           (-22.6,-10.6), (1.2,-10.6)]
    m.prism(lot, 0, BASE, GRANITE, cap=DECK)
    walls = m.walls(lot)
    # Three tall storeys: a shop and lobby storey below the glazed upper room.
    for side, spans in [(1, [(1.2,7.2),(8.8,16.2),(17.8,23.4),(24.8,30.2)]),
                        (2, [(1.7,6.6),(8,13.2),(14.2,19.4),(20.8,26.4),(28,33),(34.6,41)])]:
        wall = walls[side]
        for i, (a, b) in enumerate(spans):
            mid = (a+b)/2
            n = max(3, round((b-a)/1.7))
            step = (b-a)/n
            for z, h, k in [(.55, 3.7, 0), (4.95, 4.1, 1)]:
                wall.panel(mid, z, b-a, h, DEEP, .06)
                for q in range(n):
                    if (q*5+i*3+k*4+side*2) % 7 < 3:
                        wall.panel(a+(q+.5)*step, z+.1, step-.2, h-.95, ROOM[(q+i)%3], .11)
                if m.detail:
                    wall.panel(mid, z+h-.8, b-a, .1, CHAR, .17)
                    for q in range(1, n):
                        wall.panel(a+q*step, z, .12, h, CHAR, .19)
        wall.box(wall.length/2, BASE-.35, wall.length, .5, .45, CHAR, .1)
    # The plain entrance canopy measured above the 29th Street pavement.
    north = walls[2]
    north.box(16.8, 4.25, 8.6, 2.15, .5, CHAR, 1.05)
    if m.detail:
        north.panel(16.8, 4.72, 8.4, .05, warm("ffe1b4"), 2.15)
        for s in (15.2, 18.4):
            north.panel(s, .1, .16, 3.4, STONE, .24)
        for q in range(5):
            x, y = north.xy(13.6+q*1.6, 1.2)
            m.box(x, y, 4.2, .22, .22, .05, lit("ffd9a0"))
    # Two lit pieces mark the corner below the main shaft.
    for z, h in [(.5, 4.4), (5.2, 4.3)]:
        m.box(19.65, 13.85, z, 1, 1, h, LED)


def shaft(m):
    top7, top9 = level(7), level(9)
    outer = [(1.2,-17.8), (19.9,-17.8), (19.9,9.1)]
    inner = [(14.9,14.1), (-9.4,14.1), (-9.4,-10.6), (1.2,-10.6)]
    shallow = outer+[(18.4,9.1), (18.4,12.6), (14.9,12.6)]+inner
    deep = outer+[(14.9,9.1)]+inner
    m.prism(shallow, BASE, top7, BAND, cap=DECK)
    m.prism(deep, top7, top9, BAND, cap=False)
    m.prism(shallow, top9, TERRACE, BAND, cap=False)
    terrace = [(1.2,-17.8), (19.9,-17.8), (19.9,14.1), (-9.4,14.1),
               (-9.4,-10.6), (1.2,-10.6)]
    m.cap(terrace, TERRACE, DECK)

    east = m.wall((19.9,-17.8), (19.9,9.1))
    north = m.wall((14.9,14.1), (-9.4,14.1))
    south = m.wall((-9.4,-10.6), (1.2,-10.6))
    court = m.wall((1.2,-10.6), (1.2,-17.8))
    for wall, bays in [
            (east, [(1.4,7.8,4,1), (9.3,17.9,5,2), (19.3,26.9,5,3)]),
            (north, [(0,11.4,7,4), (13,16.1,2,5), (17.6,21,2,6)]),
            (south, [(1.2,4,2,7), (6,9,2,8)]), (court, [(2,5.2,2,9)])]:
        for a, b, panes, seed in bays:
            bay(m, wall, a, b, BASE, 11, FLOOR, panes, seed)
        # Stone piers fill every gap and run up to the terrace edge.
        cuts = [0]+[v for b in bays for v in b[:2]]+[wall.length]
        for a, b in zip(cuts[::2], cuts[1::2]):
            if b-a > .2:
                pier(wall, a, b, BASE, TERRACE, .42 if wall in (east, north) else .24)
    # Corner rooms sit behind the balcony line on both streets.
    for a, b, seed in [((18.4,9.1),(18.4,12.6),10), ((18.4,12.6),(14.9,12.6),11)]:
        wall = m.wall(a, b)
        for z, count in [(BASE, 7), (top9, 2)]:
            bay(m, wall, 0, wall.length, z, count, FLOOR, 2, seed, lights=8)
    for a, b, seed in [((14.9,9.1),(14.9,14.1),12), ((19.9,9.1),(14.9,9.1),13)]:
        wall = m.wall(a, b)
        bay(m, wall, 0, wall.length, top7, 2, FLOOR, 3, seed, lights=11)

    for i in range(12):
        z = level(i)
        if i == 8:
            continue
        ring = [(14.9,9.1), (20.35,9.1), (20.35,14.55), (14.9,14.55)]
        tint = CHAR if i in (7,9) else BAND
        thick = .3 if i in (7,9) else .15
        if i < 11:
            m.prism(ring, z-thick, z+.12, tint, cap=DECK, bottom=True)
            # Clear guards stop at the light column.
            for a, b in [((20.35,9.1),(20.35,13.3)), ((19.1,14.55),(14.9,14.55))]:
                wall = m.wall(a, b)
                wall.panel(wall.length/2, z+.12, wall.length, 1, RAIL, -.05)
                if m.detail:
                    wall.box(wall.length/2, z+1.12, wall.length, .07, .07, MULL, -.05)
        if i < 11:
            h = 2*FLOOR if i == 7 else FLOOR
            m.box(19.72, 13.92, z+.2, 1.12, 1.12, h-.55, LED)
            if m.detail and i == 7:
                m.box(19.72, 13.92, z+FLOOR, 1.2, 1.2, .16, BAND)

    # Small terraces repeat in the two Park Avenue South bays.
    for i in range(1, 11):
        z = level(i)
        balcony(m, east, 4.7, 7.6, z)
        balcony(m, east, 9.6, 13.2, z)
        balcony(m, east, 14.1, 17.6, z)
        if i not in (7,8):
            balcony(m, east, 19.6, 22.1, z)
    # Interlocking charcoal frames bridge several storeys.
    frame(north, 0, 10.6, top7-.65, top9+.35)
    frame(east, 20.4, 26.9, top7-.65, top9+.35)
    frame(north, 6.9, 11.2, level(1)-.3, level(5)+.15)
    for wall, a in [(east, 0), (north, 0)]:
        wall.box(wall.length/2, TERRACE-1.05, wall.length, .8, 1.7, STONE, .28)
    # Join the stone parapet around the open corner.
    m.box(20.18, 11.6, TERRACE-1.05, .8, 5, 1.7, STONE)
    m.box(17.34, 14.38, TERRACE-1.05, 4.88, .8, 1.7, STONE)
    m.box(20.18, 14.44, TERRACE-1.05, .8, .68, 1.7, STONE)
    m.box(17.4, 11.6, TERRACE-.3, 4.9, 4.9, .25, BAND)
    fence(m, [(20.1,-17.4), (20.1,14.35), (-9.1,14.35)], TERRACE+.65, .7)


def west_wing(m):
    ring = [(-22.6,-10.6), (-9.4,-10.6), (-9.4,10.2), (-22.6,10.2)]
    m.prism(ring, BASE, POOL, STONE, cap=DECK)
    south, _, north, west = m.walls(ring)
    height = (POOL-BASE)/15
    bay(m, north, .9, 11.9, BASE, 15, height, 6, 14)
    bay(m, south, 1.5, 4.5, BASE, 15, height, 2, 15)
    bay(m, south, 7.8, 10.8, BASE, 15, height, 2, 16)
    # Windows begin where the older neighbour's roof ends.
    for a, seed in ((4, 17), (14, 18)):
        bay(m, west, a, a+2.8, BASE+9*height, 6, height, 2, seed)
    for i in range(1, 14):
        z = BASE+i*height
        balcony(m, north, 1, 5.9, z, 1.4)
        balcony(m, north, 6.9, 11.8, z, 1.4)
    north.box(12.75, BASE, .9, 2, POOL-BASE, STONE, .95)
    # The deck projects over the upper rooms as a dark visor.
    north.box(6.6, POOL-.95, 13.2, 2.1, .94, CHAR, 1.05, top=DECK)
    fence(m, [(-9.6,12), (-22.3,12), (-22.3,3.4)], POOL, 1.2)

    m.box(-14.4, 1.9, POOL, 5, 8.4, .16, WHITE, bottom=False)
    pool = rectangle(-14.4, 1.9, 4, 7.4)
    m.cap(pool, POOL+.22, water("55aaa9"))
    if m.detail:
        for i in range(5):
            m.box(-10.6, -.6+i*1.5, POOL, 1.8, .65, .38, "566f9b", bottom=False)
            m.box(-21+i*2.2, 10.9, POOL, .7, 1.7, .38, WHITE, bottom=False)
        for x in (-20.4, -17.8, -11.6):
            m.column(x, 7.9, POOL, .08, 2.1, MULL, 5)
            m.column(x, 7.9, POOL+2.1, .55, .12, WHITE, 8)
        m.box(-11.7, 5.8, POOL, .1, .1, .9, WHITE)
        m.box(-11.7, 4.9, POOL, .1, .1, .9, WHITE)

    # Two open plant enclosures stand behind the pool.
    m.box(-15.5, -7, POOL, 13.8, 7.6, 6, BROWN, top=ROOF, bottom=False)
    parapet(m, -22.4, -10.8, -8.6, -3.2, POOL+6, 68.1, BROWN)
    m.box(-21.2, .7, POOL, 2.6, 5, 6, BROWN, top=ROOF, bottom=False)
    parapet(m, -22.5, -1.8, -19.9, 3.2, POOL+6, 66.8, BROWN, t=.25)
    m.box(-14.7, -8, 66, 6.4, 2.2, 1.4, WHITE)
    m.box(-20.2, -7.2, 66, 1.9, 4.6, 1.5, WHITE)
    m.box(-11.5, -5.2, 66, 1.8, 1.4, 1, WHITE)
    if m.detail:
        for x in (-16.2, -13.4):
            m.column(x, -8, 67.4, .72, .12, "34383b", 10)


def crown(m):
    upper = [(1.2,-17.8), (18.4,-17.8), (18.4,9), (-9.4,9), (-9.4,-10.6), (1.2,-10.6)]
    m.prism(upper, TERRACE, SHELF, STONE, cap=DECK)
    south, east, north, _, rear, court = m.walls(upper)
    height = (SHELF-TERRACE)/3
    bay(m, east, 1.5, 26.2, TERRACE, 3, height, 14, 20)
    bay(m, north, .7, 26.8, TERRACE, 3, height, 15, 21)
    for a, seed in ((1.2, 22), (6, 23)):
        bay(m, rear, a, a+3, TERRACE, 3, height, 2, seed)
    for i in (1, 2):
        balcony(m, east, 2, 7.2, TERRACE+i*height)
        balcony(m, east, 21.7, 26.4, TERRACE+i*height)
        balcony(m, north, .4, 5.4, TERRACE+i*height)

    # Twin tall floors above fill a pale picture frame on each street.
    m.box(15.5, -14.65, SHELF, 5.8, 6.3, POOL-SHELF, STONE, top=DECK, bottom=False)
    body = [(1.2,-17.8), (12.6,-17.8), (12.6,-11.5), (17.6,-11.5), (17.6,9),
            (-9.4,9), (-9.4,-10.6), (1.2,-10.6)]
    m.prism(body, SHELF, LOUNGE, STONE, cap=DECK)
    walls = m.walls(body)
    for wall, panes, seed in [(walls[3], 11, 24), (walls[4], 14, 25)]:
        n = wall.length
        bay(m, wall, .6, n-.8, SHELF, 2, (LOUNGE-SHELF)/2, panes, seed, .3, 6)
        wall.box(n/2, LOUNGE-.8, n, 1.1, 1.6, STONE, .45)
    walls[4].box(26.6, SHELF, .8, 1.1, LOUNGE-.8-SHELF, STONE, .45)
    walls[3].box(.4, SHELF, .8, 1.1, LOUNGE-.8-SHELF, STONE, .45)
    side = m.wall((18.4,-17.8), (18.4,-11.5))
    bay(m, side, .7, 5.7, SHELF, 1, POOL-SHELF-.5, 3, 26, .3)
    side.box(3.15, POOL-.5, 6.3, .7, .9, STONE, .2)

    # The measured 55 m shelf shades the street terrace.
    m.box(.4, 10.45, SHELF-.75, 15.4, 2.9, .95, CHAR, top=DECK)
    fence(m, [(8,11.7), (-7.2,11.7)], SHELF+.2, .9)
    m.box(19.4, -14.6, 49, 2.4, 5.2, .35, BAND)

    # The corner canopy has square openings through its soffit.
    ell = [(17.6,2.7), (20.4,2.7), (20.4,12.1), (9.6,12.1), (9.6,9), (17.6,9)]
    holes = [rectangle(x, y, 1.05, 1.05) for x, y in
             [(19.1,4.5), (19.1,6.7), (19.1,8.9), (16.6,10.7), (14.3,10.7), (12,10.7)]]
    low, high = POOL-.85, POOL+.15
    m.sides(ell, low, ell, high, STONE)
    m.cap(ell, high, WHITE, holes)
    start = len(m.faces)
    m.cap(ell, low, SOFFIT, holes)
    m.faces[start:] = [(a, c, b, t) for a, b, c, t in m.faces[start:]]  # face down
    for hole in holes:
        ring = hole[::-1]
        m.sides(ring, low, ring, high, SOFFIT)
    fence(m, [(17.4,-11.3), (17.4,8.8), (-9.2,8.8)], LOUNGE+.8, .7)
    fence(m, [(1.4,-17.6), (12.4,-17.6), (12.4,-11.3), (17.4,-11.3)], LOUNGE, 1.2)


def roof(m):
    # Glass lounge, dark roof and its lower service bay.
    m.box(5.05, -1.5, LOUNGE, 10.1, 13.4, TOP-LOUNGE-.35, BROWN, top=ROOF, bottom=False)
    parapet(m, 0, -8.2, 10.1, 5.2, TOP-.35, TOP+.1, BROWN, t=.3)
    for wall, n, seed in [(m.wall((10.1,-8.2),(10.1,5.2)), 7, 27),
                          (m.wall((10.1,5.2),(0,5.2)), 5, 28)]:
        bay(m, wall, .6, wall.length-.6, LOUNGE+.1, 1, 4.6, n, seed, .2, 11)
    m.box(10.65, .4, 66.35, 1.1, 5.4, .3, CHAR)
    m.box(6.3, -9.6, LOUNGE, 7.4, 2.8, 3.5, BROWN, top="c4aa86", bottom=False)
    # Bare rails of the retractable terrace roof.
    for x in (2.8, 6.3, 9.8):
        m.box(x, -14.1, 67.3, .2, 6.2, .22, WHITE)
        m.box(x, -17.1, LOUNGE, .2, .2, 3, WHITE, bottom=False)
    m.box(6.3, -17.2, 67.3, 7.2, .2, .22, WHITE)

    # A tall screen conceals the paired cooling fans from the street.
    m.cap(rectangle(-3.75, -7.75, 9.7, 5.7), LOUNGE+.05, ROOF)
    parapet(m, -8.6, -10.8, 0, -4.7, LOUNGE, 71.6, BROWN)
    m.box(-3.75, -7, LOUNGE+.05, 6.5, 3.7, 5.4, WHITE, bottom=False)
    for x in (-5.4, -2.1):
        m.column(x, -7, 69.75, 1.5, .55, "b9beba", 14 if m.detail else 8, cap="3d4447")
        if m.detail:
            for a in range(3):
                m.box(x, -7, 70.32+a*.03, 2.6, .24, .05, WHITE, a*1.047)

    if m.detail:
        for i in range(5):
            m.column(14.1, -8.6+i*3.1, LOUNGE, .5, .7, WHITE, 8)
            for dx in (-.95, .95):
                m.box(14.1+dx, -8.6+i*3.1, LOUNGE, .55, .55, .45, "4c5358", bottom=False)
        for i in range(5):
            m.box(-7+i*3.6, 7.6, LOUNGE, 2.2, .7, .75, "516447", bottom=False)
        for x in (5, 9):
            m.box(x, -14.5, LOUNGE, 1.3, 1.3, .55, WHITE, bottom=False)
    m.box(7.6, -5.8, TOP-.35, 1.2, 1.2, .5, "91594a", bottom=False)
    m.box(2.5, 2.8, TOP-.35, 1.4, .8, .7, WHITE, bottom=False)


def build(m):
    podium(m)
    shaft(m)
    west_wing(m)
    crown(m)
    roof(m)
