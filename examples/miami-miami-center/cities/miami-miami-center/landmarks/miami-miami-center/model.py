"""Citigroup Center, formerly Miami Center: a travertine slab on Biscayne Boulevard."""
from art import glass, metal, warm

PLACE = dict(name="Citigroup Center", at=[-80.186786016, 25.772239271], angle=1.9,
             group="attraction", view=[0, 0, 70, 17.8, 60, 150],
             replace=[[(-25.3, -29.3), (20.3, -29.3), (20.3, 28.45), (16.4, 34.3),
                       (-16.4, 34.3), (-25.3, 28.5)]],
             lot=dict(ground=[(-31.6, -30.3), (21.2, -30.3), (21.2, 35.4),
                              (-29, 35.4), (-31.6, 32)], surface="plaza"))

# Tower outline and levels, metres above the boulevard.
W, S, E, N = -20.3, -28.45, 20.3, 28.45
SOFFIT, ROOF, TOP = 9.2, 144.6, 145.7
FLOOR, SILL, ROWS = 3.92, 13.7, 30
WELL = [(-16.2, 9.8), (-3.4, 9.8), (-3.4, 12.4), (2.8, 12.4), (2.8, 25), (-12.6, 25), (-16.2, 21.4)]
SLOTS = [(-7.9, -18.3, 2.2, 9.8), (7.4, -19.7, 2, 10.6), (12.6, 15.2, 2.2, 4.9)]

STONE = "d6cab9"
JOINT = "c4b6a3"
EDGE = "e0d6c6"
BASE = "b9aa97"
PANE = glass("3e4d59")
ROOM = warm("747873")
FRAME = metal("5a6063")
LOUVRE = "8b8a83"
FROST = glass("c3d6d8")
WHITE = "d8dbd7"
SHOP = glass("33434c")
DECK = "c9c5bb"
PIT = "77766f"


def ring(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def slab(m, w, s, e, n, z, top, paint, cap=None):
    m.prism(ring(w, s, e, n), z, top, paint, cap)


def occupied(face, row, bay):
    """The same scattered rooms at both levels of detail."""
    return (face*17 + row*13 + bay*7 + row*bay*5 + row*row*3) % 29 < 5


def shaft(m):
    outline = ring(W, S, E, N)
    m.prism(outline, SOFFIT, TOP, STONE, cap=False)
    m.cap(outline[::-1], SOFFIT, BASE)
    # South, east, north and west. Seven bays on the ends, ten on the long sides.
    for f, face in enumerate(m.walls(outline)):
        bays = 10 if f % 2 else 7
        step = face.length/bays
        width = step*.67
        if m.detail:
            # Broad panel joints at each floor and between bays of the top band.
            for i in range(ROWS+4):
                z = SILL-.7+i*FLOOR
                if z < TOP-.5:
                    face.panel(face.length/2, z, face.length, .07, JOINT, .03)
            for b in range(1, bays):
                face.panel(b*step, 134.5, .07, 10.9, JOINT, .035)
        # The hotel podium stands against the lowest storeys on the east.
        for r in range(2 if f == 1 else 0, ROWS+1):
            tall = r == ROWS
            z, h = (131, 2.95) if tall else (SILL+r*FLOOR, 1.85)
            vent = f == 3 and r < 3
            for b in range(bays):
                s = (b+.5)*step
                lamp = not vent and occupied(f, r, b)
                face.panel(s, z, width, h, LOUVRE if vent else ROOM if lamp else PANE, .06)
                if m.detail:
                    if not vent:
                        for t in (-1/6, 1/6):
                            face.panel(s+t*width, z, .1, h, FRAME, .1)
                    face.panel(s, z+h, width+.12, .16, BASE, .09)


def roof(m):
    inner = ring(W+.8, S+.8, E-.8, N-.8)
    m.cap(ring(W, S, E, N), TOP, EDGE, [inner[::-1]])
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, EDGE)
    slots = [ring(x-w/2, y-d/2, x+w/2, y+d/2) for x, y, w, d in SLOTS]
    m.cap(inner, ROOF, DECK, [WELL[::-1]]+[s[::-1] for s in slots])
    m.sides(WELL[::-1], 137.3, WELL[::-1], ROOF, BASE)
    m.cap(WELL, 137.3, PIT)
    for (x, y, w, d), s in zip(SLOTS, slots):
        m.sides(s[::-1], 141.8, s[::-1], ROOF, BASE)
        m.cap(s, 141.8, "4b4c4a")
        if m.detail and d > 6:
            for i in range(1, 6):
                m.box(x, y-d/2+i*d/6, ROOF-.35, w, .28, .4, LOUVRE, bottom=False)
    # Three cooling fans in the well.
    m.box(-6.8, 17.5, 137.3, 14.2, 6.7, 7.2, metal("8f9288"), top="a9aaa0", bottom=False)
    for x in (-11.5, -6.8, -2.1):
        n = 16 if m.detail else 8
        m.column(x, 17.5, 144.5, 2.05, .4, metal("b8bab2"), n, cap="3d4143")
        if m.detail:
            for a in range(3):
                m.box(x, 17.5, 144.94, 3.7, .42, .07, metal("c7c9c2"), a*1.0472, bottom=False)
            m.column(x, 17.5, 144.95, .42, .16, LOUVRE, 8)
    slab(m, 1.2, -14.2, 6.8, -8.2, ROOF, 145.5, EDGE, DECK)
    slab(m, 3.1, -12.8, 6.8, -8.3, 145.5, 147.6, STONE, DECK)
    if m.detail:
        # Raised deck joints, kerbs and small plant seen from above.
        m.box(5.4, 1.2, ROOF, 23.5, .5, .42, EDGE, bottom=False)
        for x in (-16.9, 16.9):
            m.box(x, -9.5, ROOF, .3, 34, .24, EDGE, bottom=False)
        m.box(0, -26.2, ROOF, 33.6, .3, .24, EDGE, bottom=False)
        m.box(1.4, 14.2, ROOF, 2.4, 3.4, .55, WHITE, bottom=False)
        for x, y, w, d in ((-2.6, -17, 2.5, 4.6), (-8.2, -4.4, 1.6, 3), (-3.5, -8.4, 2, 1.8)):
            m.box(x, y, ROOF, w, d, .5, LOUVRE, bottom=False)
        for a, b in zip(WELL, WELL[1:]+WELL[:1]):
            m.wire((*a, 145.5), (*b, 145.5), .05, WHITE)


def lobby(m):
    """Stone piers and recessed glazing, then the frosted screens added in front."""
    slab(m, -25.3, -29.2, 20.3, 28.45, 0, 1.2, BASE, EDGE)
    slab(m, -20.3, 28.45, 16.4, 34.3, 0, 1.2, BASE, EDGE)
    # Glazed on the north and west, stone toward the garage and hotel.
    room = ring(-16.6, S, E, 24.7)
    for f, face in enumerate(m.walls(room)):
        glazed = f > 1
        face.panel(face.length/2, 1.2, face.length, SOFFIT-1.2, SHOP if glazed else STONE, 0)
        if glazed:
            n = 9 if f == 2 else 13
            for i in range(n):
                if (i*5+f) % 7 < 2:
                    face.panel((i+.5)*face.length/n, 1.7, face.length/n*.72, 3.1, warm("8a8478"), .06)
            if m.detail:
                for i in range(1, n):
                    face.panel(i*face.length/n, 1.2, .14, 8, WHITE, .1)
                face.panel(face.length/2, 5.1, face.length, .16, WHITE, .1)
    for i in range(8):
        x = W+.85+i*(E-W-1.7)/7
        m.box(x, N-.85, 1.2, 1.7, 1.7, SOFFIT-1.2, STONE, top=False, bottom=False)
    for i in range(10):
        y = S+.85+i*(N-S-1.7)/10
        m.box(W+.85, y, 1.2, 1.7, 1.7, SOFFIT-1.2, STONE, top=False, bottom=False)

    # Low wings, west and north.
    slab(m, -24.8, -29.1, W, 23.6, 1.2, 10, SHOP, WHITE)
    slab(m, -15.6, N, 9.4, 33.7, 1.2, 10, SHOP, WHITE)
    # Freestanding screens rise above the wing roofs and leave the corner open.
    slab(m, -25.3, 7.2, -24.9, 28.3, 4.7, 11.85, FROST, WHITE)
    m.cap(ring(-25.3, 7.2, -24.9, 28.3)[::-1], 4.7, WHITE)
    slab(m, -25.3, -9, -24.9, 7.2, 4.7, 10.7, FROST, WHITE)
    slab(m, -25.3, -29.2, -24.9, -9, 4.7, 10.7, WHITE)
    slab(m, -16.4, 33.9, 16.4, 34.3, 4.7, 11.85, FROST, WHITE)
    m.cap(ring(-16.4, 33.9, 16.4, 34.3)[::-1], 4.7, WHITE)
    west = m.wall((-25.3, 28.3), (-25.3, -29.2))
    north = m.wall((16.4, 34.3), (-16.4, 34.3))
    for face, n, end in ((west, 20, 53), (north, 12, 33)):
        step = face.length/n
        for i in range(n):
            s = (i+.5)*step
            if s < end and (i*7+n) % 11 < 3:
                face.panel(s, 1.6, step*.74, 2.8, warm("8a8478"), -.3 if face is north else -.42)
            if m.detail:
                s = i*step
                face.box(s, 1.2, .16, .16, 3.6, WHITE, -.2)
                if s < 37.3:
                    face.panel(s, 4.7, .07, 7.15 if face is north or s < 21 else 6, WHITE, .04)
    if m.detail:
        for z in (6.5, 8.3, 10.1):
            face = west
            face.panel(18.6, z, 37.2, .06, WHITE, .05)
            north.panel(16.4, z, 32.8, .06, WHITE, .05)
        # Horizontal louvres at the service end.
        for i in range(10):
            west.panel(47.4, 4.95+i*.57, 20, .2, LOUVRE, .05)
    # Entrance canopies: the drop-off on the north and the boulevard door.
    slab(m, -3.7, 34.4, 14, 39.2, 5.75, 6.3, WHITE)
    m.cap(ring(-3.7, 34.4, 14, 39.2)[::-1], 5.75, WHITE)
    slab(m, -28.6, 10.6, -25.4, 22.8, 4.95, 5.45, WHITE)
    m.cap(ring(-28.6, 10.6, -25.4, 22.8)[::-1], 4.95, WHITE)
    for y in (11.4, 22):
        m.box(-28.1, y, 0, .35, .35, 4.95, WHITE, top=False, bottom=False)
    if m.detail:
        for i in range(1, 4):
            m.box(-26.4-.45*i+.45, 16.7, 0, .9, 10.6, 1.2-.3*i, EDGE, bottom=False)
            m.box(5.1, 34.15+.3*i, 0, 15, .6, 1.2-.3*i, EDGE, bottom=False)
    m.light(5, 37, 5.4, 9, "ffd9a6")
    m.light(-27, 16.7, 4.6, 7, "ffd9a6")
    m.light(-22.5, 26.2, 5, 8, "ffdcae")


def planting(m):
    slab(m, -31, -28.4, -27.6, 5.6, 0, .55, BASE, "6f7d52")
    for i, (y, h) in enumerate(((-5, 6.1), (-10.8, 6.6), (-15.6, 6), (-20.2, 6), (-24.6, 6.2))):
        m.tree(-29.6, y, .5, h, "palm")


def build(m):
    shaft(m)
    roof(m)
    lobby(m)
    planting(m)
