"""Axis Brickell South Tower, 79 SW 12th Street, Miami.

A thin slab of continuous white balconies. The west balcony edge swells and
recedes by over a metre as it climbs, and the glass crown falls from west to
east. Local -Y faces SW 12th Street, -X faces SW 1st Avenue.
"""
from art import clear_glass, glass, leaf, metal, pavers, rectangle, warm, washed

BODY = [[-32.5, -12.45], [-27.6, -12.45], [-27.6, -14.5], [40, -14.5],
        [40, 14.5], [-27.6, 14.5], [-27.6, 12.45], [-32.5, 12.45]]

PLACE = dict(name="Axis Brickell South Tower", at=[-80.194722, 25.762751], angle=1.95,
             group="building", view=[0, 0, 56, 17.55, 58, 38], detail=62,
             anchor=[-12, 0, 126], replace=[BODY],
             lot=dict(ground=[-33.6, -15.6, 41, 15.6], surface="plaza"))

WHITE = washed("f1f1ec")
SLAB = "e9eae5"
WALL = "c9c6b9"
PIER = "dcd9ce"
GLASS = [glass("3f7078"), glass("4b7f85"), glass("37646e")]
LIT = [warm("a8a48c"), warm("94a19a")]
FRAME = metal("a9b9b9")
RAIL = clear_glass("a4d3d3")
CROWN = clear_glass("b4dcda")
LOUVRE = "9a9fa1"
SHADE = "6d7376"
ROOF = "d9d8d0"
PLANT = metal("c4c7c5")
DARK = metal("4a5052")
HEDGE = leaf("5f8545")

DECK = 20.3                      # garden level over the garage
RISE = 2.997                     # typical storey
FLOORS = [24.55+RISE*i for i in range(30)]
TOP = 114.75                     # main roof
E, S, N = 32.3, -12.45, 12.45    # balcony edges
GW, GE, GS, GN = -30.2, 30.2, -10.4, 10.4   # glass line
# Surveyed west balcony edge on each floor, from the lowest up.
WEST = [32.3, 32.85, 33.1, 33.6, 33.3, 33.1, 32.8, 32.5, 32.6, 32.9, 33.1, 33.4,
        33.6, 33.45, 33.25, 33.05, 32.8, 32.5, 32.3, 32.4, 32.6, 32.95, 33.3, 33.6,
        33.5, 33.45, 33.2, 33.0, 32.75, 32.55]


def block(m, w, s, e, n, z, top, tint, cap=None, bottom=False):
    m.box((w+e)/2, (s+n)/2, z, e-w, n-s, top-z, tint, top=cap, bottom=bottom)


def faces(m):
    """South, east, north and west walls of the glass box."""
    return m.walls([(GW, GS), (GE, GS), (GE, GN), (GW, GN)])


def balconies(m):
    for z, west in zip(FLOORS, WEST):
        block(m, -west, S, E, N, z-.27, z, WHITE, SLAB, True)
        rail = [(-west+.08, S+.08), (E-.08, S+.08), (E-.08, N-.08), (-west+.08, N-.08)]
        m.sides(rail, z+.06, rail, z+1.06, RAIL)
        if m.detail:
            for a, b in zip(rail, rail[1:]+rail[:1]):
                m.wire((*a, z+1.09), (*b, z+1.09), .035, FRAME)


def rooms(m):
    m.prism([(GW, GS), (GE, GS), (GE, GN), (GW, GN)], DECK, TOP, WALL, ROOF)
    levels = [DECK]+FLOORS
    for j, face in enumerate(faces(m)):
        n = 16 if j % 2 == 0 else 6
        bay = face.length/n
        for i in range(n):
            s = bay*(i+.5)
            wide = bay*(.84 if (i*3+j) % 4 else .6)
            face.panel(s, DECK+.1, wide, TOP-DECK-.4, GLASS[(i*5+j) % 3], .04)
            if m.detail:
                for t in ((-.25, .25) if wide > 3 else (0,)):
                    face.panel(s+t*wide, DECK+.1, .09, TOP-DECK-.4, FRAME, .1)
            for f, z in enumerate(levels):
                room = (i*37+f*61+j*23+i*f*7+f*f*3) % 101
                if room < 21:
                    # One leaf of the window wall, never the whole bay.
                    side = (-.25, .25)[room % 2]*wide
                    face.panel(s+side, z+.25, wide*.42, 2.25, LIT[room % 2], .075)
                elif m.detail and room > 88:
                    face.panel(s, z+.2, wide*.9, 2.3, GLASS[(i+f) % 3], .065)
        # Party screens between the apartments' terraces.
        for i in range(2, n, 4 if n > 6 else 2):
            face.box(bay*i, DECK, .16, 1.3, TOP-DECK-.3, PIER, .65, top=False)


def crown(m):
    """Slab rings stop one by one; the glass screen slopes through them."""
    for z, east in ((114.52, E), (117.45, 26.0), (120.45, 1.6)):
        west = -32.2
        for s, n in ((S, -10.3), (10.3, N)):
            block(m, west, s, east, n, z-.3, z, WHITE, SLAB, True)
        block(m, west, -10.3, -31.3, 10.3, z-.3, z, WHITE, SLAB, True)
        if east == E:
            block(m, 31.1, -10.3, E, 10.3, z-.3, z, WHITE, SLAB, True)

    def top(x): return 124.6-(x+31.2)*(7.5/62.3)

    corners = [(-31.2, -10.25), (31.1, -10.25), (31.1, 10.25), (-31.2, 10.25)]
    for a, b in zip(corners, corners[1:]+corners[:1]):
        low, high = [(*p, TOP-.2) for p in (a, b)], [(*p, top(p[0])) for p in (a, b)]
        m.quad(low[0], low[1], high[1], high[0], CROWN)
        m.quad(low[1], low[0], high[0], high[1], CROWN)
        m.beam(high[0], high[1], .13, WHITE, 4)
        count = 20 if abs(a[1]-b[1]) < 1 else 7
        for i in range(count):
            if not m.detail and i % 5:
                continue
            t = i/count
            x, y = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
            m.beam((x, y, TOP-.2), (x, y, top(x)), .075, FRAME, 4)


def equipment(m):
    block(m, -14.9, -.6, -5.1, 3.6, TOP, 121.2, WHITE, ROOF)
    block(m, -7.8, -4.5, 5.8, 2.5, TOP, 118.7, PIER, ROOF)
    block(m, 4.1, -.9, 13, 3.8, TOP, 121.2, WHITE, ROOF)
    block(m, -20.2, -.4, -14.9, 2.4, TOP, 118, PIER, ROOF)
    block(m, 12.2, -5.1, 25.1, -2.2, 116.3, 117.4, PLANT, bottom=True)
    # Cooling towers on their steel dunnage.
    block(m, -27.3, -6.8, -22.2, 2.3, 117.2, 120.2, PLANT, DARK, True)
    for x in (-26.9, -22.6):
        for y in (-6.4, 1.9):
            block(m, x-.15, y-.15, x+.15, y+.15, TOP, 117.2, DARK)
    for y in (-4.5, 0):
        m.column(-24.75, y, 120.2, 1.7, .75, PLANT, 16 if m.detail else 8, cap=DARK)
    if m.detail:
        for y in (-4.5, 0):
            m.column(-24.75, y, 120.96, .4, .12, PLANT, 8)
        for y in (-6.1, -5.6):
            m.beam((-21, y, 115.7), (3, y, 115.7), .17, PLANT, 5)
        for x in (15, 19, 23):
            block(m, x-.12, -4.9, x+.12, -2.4, TOP, 116.3, DARK)
            m.column(x, 2.2, TOP, .55, 1.4, PLANT, 8)
        for x, y in ((-3, 6.4), (6, -7.4), (17, 7)):
            block(m, x-.7, y-.7, x+.7, y+.7, TOP, TOP+.9, PLANT)


def screen(m, a, b, points):
    """Louvred garage wall, folded into tall triangles by white struts."""
    w = m.wall(a, b)
    low, high = 5.9, DECK+.7
    w.panel(w.length/2, low, w.length, high-low, LOUVRE, .05)
    if m.detail:
        z = low+.4
        while z < high-.3:
            w.panel(w.length/2, z, w.length-.2, .2, "b9bdbd", .08)
            z += .72
    for s, half in points:
        m.tri(w.pt(s-half, low, .12), w.pt(s+half, low, .12), w.pt(s, high, .12), SHADE)
        if m.detail:
            for k in range(-3, 4):
                t = k/4*half
                m.wire(w.pt(s+t, low, .17), w.pt(s+t, high-(high-low)*abs(k)/4, .17), .04, LOUVRE)
        for side in (-half, half):
            m.beam(w.pt(s+side, low, .2), w.pt(s, high, .2), .2, WHITE, 4)
    w.box(w.length/2, high, w.length, .5, .3, WHITE, .05)
    w.box(w.length/2, low-.4, w.length, .6, .4, WHITE, .05)


def shops(m, a, b, n, z=.25, h=4.7, seed=0):
    w = m.wall(a, b)
    bay = w.length/n
    for i in range(n):
        lit = (i*5+seed) % 7 < 3
        w.panel(bay*(i+.5), z, bay*.88, h, warm("a5a08a") if lit else GLASS[i % 3], .06)
        if m.detail:
            w.panel(bay*(i+.5), z, .1, h, FRAME, .12)
            w.panel(bay*(i+.5), z+h*.68, bay*.88, .1, FRAME, .12)


def garage(m):
    # Solid body, held back so each face below is drawn once.
    block(m, -27.6, -13.7, 40, 14.5, 0, DECK, LOUVRE, pavers("d5d0c2"))
    levels = (5.5, 8.45, 11.45, 14.05, 16.85, DECK)
    # The division from the shared garage. Plain floor lines, nothing invented.
    north = m.wall((40, 14.5), (-27.6, 14.5))
    for z in levels[:-1]:
        north.panel(north.length/2, z-.3, north.length, .3, SLAB, .05)
    # The tower's west end comes down to the avenue as glazed floors.
    block(m, -30.3, -10.9, -27.6, 10.9, 0, DECK, WALL)
    for k, z in enumerate(levels):
        block(m, -32.5 if k < 5 else -32.6, S, -27.6, N, z-.3, z, WHITE, SLAB, True)
        base = 0 if k == 0 else levels[k-1]
        h = z-base-.45
        for j, (a, b, n) in enumerate((((-30.3, 10.9), (-30.3, -10.9), 6),
                                       ((-30.3, -10.9), (-27.6, -10.9), 1),
                                       ((-27.6, 10.9), (-30.3, 10.9), 1))):
            shops(m, a, b, n, base+.1, h, k*3+j+1)
    for y in (-11.6, -3.9, 3.9, 11.6):
        m.column(-31.6, y, 0, .42, 5.2, PIER, 10 if m.detail else 6, cap=False)
    # South front: open parking decks to the west, a recessed lobby, then louvres.
    for w, e in ((-27.6, -12), (-12, 3.5)):
        front = -14.45 if w < -20 else -14.0
        for z in levels:
            block(m, w, front, e, -13.7, z-.32, z, WHITE, SLAB, True)
        wall = m.wall((w, -13.7), (e, -13.7))
        for z, up in zip(levels, levels[1:]):
            wall.panel(wall.length/2, z+1.05, wall.length-.4, up-z-1.45, SHADE, .05)
            if m.detail:
                for t in range(1, 5):
                    wall.panel(wall.length*t/5, z, .4, up-z-.3, PIER, .1)
    block(m, 3.5, -14.4, 40, -13.7, 5.5, DECK, LOUVRE, SLAB, True)
    screen(m, (3.5, -14.4), (40, -14.4), ((5.2, 3.3), (16, 4.1), (25.4, 3), (33, 3.1)))
    screen(m, (40, -14.4), (40, 14.5), ((4.4, 3), (13.6, 4.1), (23.6, 3.4)))
    shops(m, (-27.6, -13.7), (-12, -13.7), 4, seed=2)
    shops(m, (-12, -13.7), (3.5, -13.7), 4, seed=0)
    shops(m, (3.5, -13.7), (40, -13.7), 9, seed=4)
    block(m, -10.4, -14.5, 1.9, -13.7, 5.15, 5.75, WHITE, SLAB, True)
    for x in (3.9, 12.8, 21.7, 30.6, 39.5):
        block(m, x-.35, -14.35, x+.35, -13.72, 0, 5.5, PIER, False)
    m.light(-4.2, -14.2, 3.4, 8, "ffd49a")
    m.light(-31.8, 0, 3.2, 8, "ffd49a")


def garden(m):
    z = DECK
    # Low parapet at the garage edge where no screen rises.
    block(m, -27.6, 14.2, 40, 14.5, z, z+.9, WHITE)
    block(m, -27.6, -14.4, 3.5, -14.1, z, z+1.0, WHITE)
    block(m, 37.3, -13.2, 39.3, 13.4, z, z+1.5, SLAB, HEDGE)
    block(m, 34.2, 6.6, 37.3, 13.4, z, z+1.1, SLAB, HEDGE)
    for x, y, h in ((38.2, -8.5, 7), (38.1, -4.4, 6.4), (36.6, 3.6, 6.8), (38.3, 7.6, 5.7),
                    (35.6, 10.6, 6.1), (38.4, 12, 5.3)):
        m.tree(x, y, z+.8, h, "palm")
    if m.detail:
        for x in range(-24, 30, 9):
            block(m, x, 12.95, x+5.5, 13.8, z, z+1.0, SLAB, HEDGE)


def build(m):
    garage(m)
    garden(m)
    rooms(m)
    balconies(m)
    crown(m)
    equipment(m)
