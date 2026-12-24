"""300 Colorado · Austin, Texas."""
from art import curtain, glass, lit, metal, rectangle, warm

PLACE = {'name': '300 Colorado',
 'at': [-97.7454746, 30.2660303],
 'angle': -18.09,
 'group': 'building',
 'order': 92,
 'view': [0, -2, 64, 17.72, 55, 47],
 'detail': 52,
 'replace': [[0, 0, 6, 6]],
 'anchor': [-4, -1, 131.35]}

# Surveyed outline, turned to the street grid. The south side faces West Third.
W, E, S, N = -26.88, 18.69, -19.39, 18.73
WING_E, WING_S, WING_N = 28.22, -14.13, 17.86
SOFFIT, PODIUM, SKY, CROWN, TOP = 9.4, 49.8, 54.6, 121.1, 131.35
DECK, WING_TOP = 126.1, 113.2
BAYS = 10
OPEN = 5                     # bays of the sky terrace, from the west corner
BAY = (E-W)/BAYS

DARK = metal("2f3943")
LINE = metal("465766")
PALE = lit("e9ebe4")
WOOD = "b27a48"
ROOF = "dddcd5"


def rect(x0, x1, y0, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def slab(m, ring, hole, z, top, side, under, above):
    """Flat canopy with an open cut through it."""
    m.sides(ring, z, ring, top, side)
    m.sides(hole[::-1], z, hole[::-1], top, side)
    m.cap(ring, top, above, [hole])
    k = len(m.faces)
    m.cap(ring, z, under, [hole])
    m.faces[k:] = [(a, c, b, p) for a, b, c, p in m.faces[k:]]


def grid(m, wall, z, top, floors, bays, panes, skip=()):
    """Paired spandrel lines and slender mullions between the main piers."""
    if not m.detail:
        return
    rise, step = (top-z)/floors, wall.length/bays
    for j in range(floors):
        wall.panel(wall.length/2, z+j*rise+.06, wall.length, .17, LINE, .07)
        wall.panel(wall.length/2, z+j*rise+.92, wall.length, .1, LINE, .07)
    for i in range(bays*panes):
        if i % panes:
            wall.panel(i*step/panes, z, .1, top-z, LINE, .09)


def piers(m, wall, z, top, bays, size=.34, depth=.34, every=1):
    for i in range(bays+1):
        if i % every and not m.detail:
            continue
        s = min(max(i*wall.length/bays, size/2), wall.length-size/2)
        wall.box(s, z, size, depth, top-z, DARK, depth/2)


def street(m):
    """Recessed lobby and restaurant, second-floor terrace and wood soffit."""
    hall = [(W, -15.7), (17.2, -15.7), (17.2, -11.4), (26.4, -11.4),
            (26.4, WING_N), (E, WING_N), (E, N), (W, N)]
    m.prism(hall, -3, SOFFIT, glass("2f3d47"), cap=False)
    walls = m.walls(hall)
    # The lobby is a lantern at the corner. The restaurant stays mostly dark.
    for wall, a, b, n in [(walls[0], 32.2, 44.0, 4), (walls[2], .2, 9.1, 3),
                          (walls[3], .2, 13.2, 4)]:
        step = (b-a)/n
        for i in range(n):
            s = a+(i+.5)*step
            wall.panel(s, .25, step-.22, 8.7, warm("d49a58"), .05)
            if m.detail:
                wall.panel(s, .25, .09, 8.7, DARK, .1)
        for j in range(1, 6 if m.detail else 0):
            wall.panel((a+b)/2, .25+j*1.45, b-a, .1, DARK, .11)
    for i in range(8):
        s = 2.1+i*3.75
        for z, h, on in ((.3, 3.8, i in (1, 4, 5)), (5.4, 3.5, i in (2, 6))):
            if on or m.detail:
                walls[0].panel(s, z, 3.3, h, warm("b98550") if on else glass("445663"), .05)
    if m.detail:
        for i in range(8):
            walls[3].panel(15.0+i*1.8, .3, 1.5, 7.6, glass("445663"), .05)
    for i in range(6):
        m.box(W+.75+i*8.75, -18.4, -3, 1.25, 1.25, SOFFIT+3, DARK, top=False, bottom=False)
    for y in (-12.9, -3.2, 6.6, 16.2):
        m.box(27.3, y, -3, 1.1, 1.1, SOFFIT+3, DARK, top=False, bottom=False)
    m.box(23.6, -20.3, -3, .42, .42, 7.8, DARK, top=False, bottom=False)

    brow = [(W, -21.9), (30.6, -21.9), (30.6, WING_N), (W, WING_N)]
    slab(m, brow, [(20.2, -19.9), (27.2, -15.6), (20.2, -15.6)], SOFFIT-.1, SOFFIT+.55,
         DARK, WOOD, "68717a")
    deck = [(W, -20.6), (14.8, -20.6), (14.8, -21.7), (24.6, -21.7), (24.6, -15.7), (W, -15.7)]
    m.prism(deck, 4.6, 5.0, DARK, "a9a9a4", bottom=True)
    for a, b in zip(deck[:4], deck[1:5]):
        wall = m.wall(a, b)
        if wall.length < 2:
            continue
        wall.panel(wall.length/2, 6.04, wall.length, .1, DARK, -.08)
        if m.detail:
            for z in (5.3, 5.55, 5.8):
                wall.panel(wall.length/2, z, wall.length, .035, DARK, -.08)
            for i in range(round(wall.length/1.5)+1):
                wall.panel(i*wall.length/round(wall.length/1.5), 5, .06, 1.1, DARK, -.07)
    for i in range(7):
        m.tree(-22.6+i*6.3, -24.1, .15, 5.2+(i*3)%4*.35, "oak")
    # Low entrance canopy on Colorado.
    m.box(28.3, -7.6, 3.5, 3.6, 5.4, .3, DARK)
    if m.detail:
        for x in (19.5, 25.5):
            m.light(x, -17.2, 8.9, 7, "ffbd76")
        m.light(28.6, -7, 3.4, 5, "ffbd76")


def tower(m):
    lower, upper = glass("6f9fc2"), curtain("4c7697")
    body = rect(W, E, S, N)
    m.prism(body, SOFFIT+.4, PODIUM, lower, "a4a19a")
    m.prism(body, SKY, CROWN, upper, ROOF, bottom=True)
    # The sixteenth floor is cut back behind five south bays.
    cut = W+OPEN*BAY
    m.sides([(W, S+6), (cut, S+6), (cut, S), (E, S), (E, N), (W, N)], PODIUM,
            [(W, S+6), (cut, S+6), (cut, S), (E, S), (E, N), (W, N)], SKY, lower)
    m.quad((W, S+.1, SKY-.05), (W, S+6, SKY-.05), (cut, S+6, SKY-.05), (cut, S+.1, SKY-.05), WOOD)
    back = m.wall((W, S+6), (cut, S+6))
    for i in (1, 3):
        back.panel((i+.5)*BAY, PODIUM+.3, BAY-.5, 3.6, warm("bd8648"), .06)
    for i in range(OPEN):
        m.box(W+.4+i*BAY, S+.45, PODIUM, .7, .7, SKY-PODIUM, DARK, top=False, bottom=False)
    m.wall((W, S), (cut, S)).panel(OPEN*BAY/2, PODIUM, OPEN*BAY, 1.1, glass("7d9aa9"), -.06)

    south, east, north, west = m.walls(body)
    open_bay = m.wall((cut, S), (E, S))
    grid(m, open_bay, PODIUM, SKY, 1, BAYS-OPEN, 3)
    piers(m, open_bay, PODIUM, SKY, BAYS-OPEN)
    for z, top, floors in ((SOFFIT+.55, PODIUM, 13), (SKY, CROWN, 17)):
        grid(m, south, z, top, floors, BAYS, 3)
        grid(m, west, z, top, floors, 9, 3)
        grid(m, north, z, top, floors, BAYS, 3)
        piers(m, south, z, top, BAYS)
        piers(m, west, max(z, 11.8), top, 9, .24, .2, 3)
        piers(m, north, z, top, BAYS, .24, .2, 5)
    grid(m, north, PODIUM, SKY, 1, BAYS, 3)
    piers(m, north, PODIUM, SKY, BAYS, .24, .2, 5)
    side = m.wall((W, N), (W, S+6))
    grid(m, side, PODIUM, SKY, 1, 7, 3)
    piers(m, side, PODIUM, SKY, 7, .24, .2, 7)
    # A louvred slot separates the main shaft from the lower Colorado wing.
    for z, top in ((SOFFIT+.55, WING_TOP),):
        east.panel(4.05, z, 2.4, top-z, DARK, .13)
        if m.detail:
            for j in range(8):
                east.panel(1.45, z+j*(top-z)/8, .1, (top-z)/8, LINE, .09)
            for j in range(28):
                east.panel(1.4, z+(j+.5)*(top-z)/28, 2.8, .15, LINE, .08)

    # Crown: glass on three sides, a row of pale recessed screens to the south.
    m.sides(rect(W+.3, E-.3, S+1.5, N-.3), CROWN, rect(W+.3, E-.3, S+1.5, N-.3), DECK, DARK)
    m.cap(rect(W+.3, E-.3, S+1.5, N-.3), DECK, ROOF)
    pane = glass("6f9fc2")
    m.box((W+E)/2, N-.2, CROWN, E-W, .4, TOP-CROWN, pane, top=DARK)
    m.box(W+.2, (S+N)/2, CROWN, .4, N-S-.8, TOP-CROWN, pane, top=DARK)
    m.box(E-.2, (S+N)/2, CROWN, .4, N-S-.8, TOP-CROWN, pane, top=DARK)
    m.box((W+E)/2, S+.35, TOP-.65, E-W, .7, .65, DARK)
    south.panel(south.length/2, CROWN-.15, south.length, .5, DARK, .2)
    for i in range(BAYS+1):
        s = min(max(i*BAY, .3), south.length-.3)
        south.box(s, CROWN, .55, 1.3, TOP-CROWN-.1, DARK, -.45)
    for i in range(BAYS):
        south.box((i+.5)*BAY, CROWN+.4, BAY-.5, .16, 7.1, PALE, -1.3)
        if m.detail:
            for k in (1, 2):
                south.panel((i+k/3)*BAY, CROWN+.4, .07, 7.1, "aab0b0", -1.18)
    for wall, n in ((west, 9), (north, BAYS), (east, 9)):
        piers(m, wall, CROWN if wall is not east else WING_TOP, TOP-.02, n, .24, .2, 3)
        if m.detail:
            low = CROWN if wall is not east else WING_TOP
            for j in range(round((TOP-low)/3.9)):
                wall.panel(wall.length/2, low+j*3.9+.06, wall.length, .17, LINE, .07)
            for i in range(n*3):
                if i % 3:
                    wall.panel(i*wall.length/n/3, low, .1, TOP-low, LINE, .09)
    east.panel(21.3, WING_TOP, 1.1, TOP-WING_TOP, DARK, .24)


def wing(m):
    ring = rect(E, WING_E, WING_S, WING_N)
    m.prism(ring, SOFFIT+.4, SKY, glass("7dabc9"), cap=False)
    m.prism(ring, SKY, WING_TOP, curtain("5a87a8"), cap=False)
    m.cap(ring, WING_TOP-1.0, ROOF)
    walls = m.walls(ring)[:3]
    for wall, n in zip(walls, (6, 20, 6)):
        wall.panel(wall.length/2, WING_TOP-.3, wall.length, .3, DARK, .09)
        for s in (.09, wall.length-.09):
            wall.panel(s, SOFFIT+.55, .18, WING_TOP-SOFFIT-.55, DARK, .1)
        if m.detail:
            for j in range(1, 27):
                wall.panel(wall.length/2, SOFFIT+.55+j*(WING_TOP-SOFFIT-.55)/27,
                           wall.length, .13, LINE, .06)
            for i in range(1, n):
                wall.panel(i*wall.length/n, SOFFIT+.55, .08, WING_TOP-SOFFIT-.55, LINE, .08)


def roof(m):
    """White deck in three bands, with equipment wells either side."""
    m.box(-4.1, 5.0, DECK, 42.5, .35, 2.4, "c6c6bf", bottom=False)
    m.box(-4.1, -6.2, DECK, 42.5, .35, 2.4, "c6c6bf", bottom=False)
    for x in (-15.2, -3.8, 7.6):
        m.box(x, 11.5, DECK, .3, 12.6, 2.1, "c6c6bf", bottom=False)
        m.box(x, -11.8, DECK, .3, 10.8, 2.1, "c6c6bf", bottom=False)
    for x in (-9.5, 1.9):
        m.box(x, 9.2, DECK, 8.6, 5.4, 3.1, metal("8d9690"), top="6a716d", bottom=False)
        for i in (-1, 1):
            m.column(x+i*2.1, 9.2, DECK+3.1, 1.6, .5, "b3b8b2", 12 if m.detail else 6, cap="434b4c")
    m.box(2.0, -12.4, DECK, 6.4, 4.6, 2.2, "c9ccc8", bottom=False)
    m.box(12.6, -11.6, DECK, 5.0, 6.2, 2.6, metal("a7b1b4"), bottom=False)
    m.box(15.6, 1.2, DECK, 2.2, 6.0, 3.0, "bfc1bc", bottom=False)
    if m.detail:
        for x, y in ((-20.8, 11), (-20.8, -11.5), (-9.5, -12.5), (13, 12)):
            m.box(x, y, DECK, 1.7, 1.7, .9, "b1b5b2", bottom=False)
        for y in (-9, -3, 3, 9, 14):
            m.box(23.4, y, WING_TOP-1, 2.4, 2.0, .8, "b6bab7", bottom=False)


def build(m):
    street(m)
    tower(m)
    wing(m)
    roof(m)
