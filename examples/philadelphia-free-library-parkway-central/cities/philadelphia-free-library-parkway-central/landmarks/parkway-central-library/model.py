"""Parkway Central Library, 1901 Vine Street, Philadelphia. Opened in 1927.

The origin is the middle of the surveyed block, with Vine Street on the
negative Y side. Extents and heights follow the 2015 federal lidar, measured
above the sidewalk at the entrance. Openings and ornament are drawn by eye.
"""
from math import cos, sin, tau

from art import (ashlar, edges, glass, lit, metal, pavers, rectangle,
                 standing_seam, warm)

WING = 35.5                      # centre of each pedimented end


def ring(o):
    """The twelve-cornered outline, pushed out from the entablature face."""
    x, i, s, sm, n, nm = 45.9+o, 25-o, -31.9-o, -30.1-o, 31.7+o, 31+o
    return [(-x, s), (-i, s), (-i, sm), (i, sm), (i, s), (x, s),
            (x, n), (i, n), (i, nm), (-i, nm), (-i, n), (-x, n)]


PLACE = dict(
    name="Parkway Central Library",
    at=[-75.17103033, 39.95958794],
    angle=-9.25,
    group="attraction",
    view=[0, -4, 11, 18.45, 60, -22],
    anchor=[0, 0, 33],
    detail=70,
    replace=[ring(.85)],
    lot=dict(ground=[[-48.2, -34.4], [-15.4, -34.4], [-15.4, -36.8], [15.4, -36.8],
                     [15.4, -34.4], [48.2, -34.4], [48.2, 34], [-48.2, 34]],
             surface="plaza"),
)

STONE = ashlar("d9d0bf")
TRIM = "e2dacb"
SHADE = "b9b0a0"
RECESS = ashlar("b8ae9d")        # walls in the shadow of the columns
DEEP = "8f887b"
JOINT = "b3aa9a"
COPPER = standing_seam("8dbaa6")
TAR = "4b4e53"
GRAVEL = "aca596"
WHITE = "dcdcd8"
SEDUM = "7d7a69"
DECK = pavers("cfccc4")
UNIT = metal("a9afb2")
BRONZE = metal("4f4a40")
PANE = glass("35434c")
LAMP = warm("4a5254")             # dark glass by day, a lit room at night
GLOBE = lit("ffd9a0")

BELT, SPRING, FRIEZE, CORNICE, PARAPET = 8.95, 20.1, 21.65, 22.75, 24.45
RIDGE, SLOPE = 26.15, .45
FRONT = [4.25*i for i in range(-5, 6)]       # eleven bays between the loggia columns
SIDE = [4.45*i for i in range(-5, 6)]        # eleven bays on each flank
REAR = [4.85*i for i in range(-4, 5)]        # nine bays on the plain rear wall


# One row for each facade and floor. A hash marks an occupied room.
ROOMS = dict(
    front="#.......#.#", east="..#....#..#", west=".#...##....", rear="#...#..#.", ends="..##........",
    loggia=".##..#...#.", east_up="....#.##...", west_up="#..#....#..", rear_up=".#.#....#",
    porches="..#.#....#..",
)


def lamp(k, face):
    """The same scattered rooms are lit at both levels of detail."""
    return ROOMS[face][k] == "#"


def body():
    """Upper walls, set back behind the columns of all four fronts."""
    a, b, c = 45.8, WING+6.95, WING-6.95
    half = [(25, -26.9), (25, -31.8), (c, -31.8), (c, -30.5), (b, -30.5), (b, -31.8),
            (a, -31.8), (a, -25.5), (44.4, -25.5), (44.4, 25.3), (a, 25.3), (a, 31.6),
            (b, 31.6), (b, 30.6), (c, 30.6), (c, 31.6), (25, 31.6), (25, 30.9)]
    return half+[(-x, y) for x, y in half[::-1]]


def opening(m, w, s, z, width, h, on=False, across=3, up=4, out=.06, frame=.2):
    if m.detail:
        w.panel(s, z-frame/2, width+2*frame, h+1.5*frame, TRIM, out)
    w.panel(s, z, width, h, LAMP if on else PANE, out+.05)
    if m.detail:
        for i in range(1, across):
            w.panel(s-width/2+width*i/across, z, .09, h, BRONZE, out+.09)
        for z1 in ((.76,) if up == 4 else (.5,) if up == 2 else ()):
            w.panel(s, z+h*z1, width, .12, BRONZE, out+.1)


def arch(m, w, s, z, width, h, on=False, door=False):
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, z-.05, width+.75, h+.42, TRIM, .05, n)
    w.arch(s, z, width, h, LAMP if on else PANE, .1, n)
    if m.detail:
        w.panel(s, z+h-width/2-.09, width, .18, BRONZE, .14)
        for d in (-width/6, width/6):
            w.panel(s+d, z, .1, h-.2, BRONZE, .13)
        w.box(s, z+h+.05, .5, .3, .75, TRIM)
    if door:
        for d in (-1, 1):
            w.panel(s+d*width*.42, z, width*.15, h-width/2, BRONZE, .16)
        w.panel(s, z+2.75, width, .3, BRONZE, .17)


def column(m, x, y, axis=0):
    """Pedestal, shaft and a plain flared capital."""
    w, d = (1.3, 1.5) if axis == 0 else (1.5, 1.3)
    m.box(x, y, BELT, w, d, 1.05, TRIM, bottom=False)
    if m.detail:
        m.column(x, y, 10, .66, .3, TRIM, 10, upper=.56)
        m.column(x, y, 10.3, .53, 8.35, STONE, 12, upper=.46, cap=False)
        m.column(x, y, 18.65, .5, 1.15, TRIM, 8, upper=.8, cap=False)
        m.box(x, y, 19.8, 1.35, 1.35, .3, TRIM, top=False)
    else:
        m.column(x, y, 10, .54, 8.65, STONE, 5, upper=.48, cap=False)
        m.column(x, y, 18.65, .54, SPRING-18.65, TRIM, 4, upper=.9, cap=False, phase=.785)


def rail(m, w, a, b, n):
    """Balustrade between pedestals, with the gaps drawn as shaded slots."""
    m.box(*w.xy((a+b)/2, -.2), BELT, b-a, .36, .95, TRIM, w.angle, bottom=False)
    if m.detail:
        for i in range(n):
            w.panel(a+(b-a)*(i+.5)/n, BELT+.2, (b-a)/n*.45, .55, DEEP, .02)


def base(m):
    outline = ring(.6)
    m.prism(outline, 0, 8.35, STONE, cap=False)
    m.prism(ring(.85), 8.35, BELT, TRIM, bottom=m.detail)
    walls = m.walls(outline)
    if m.detail:
        m.prism(ring(.75), 0, .95, TRIM)
        for w in walls:
            if w.length < 3:
                continue
            for i in range(9):
                w.panel(w.length/2, 1.55+i*.75, w.length, .07, JOINT, .02)
    south, east, north, west = walls[2], walls[5], walls[8], walls[11]
    for i, x in enumerate(FRONT):
        door = abs(x) < 5
        z = .85 if door else 1.75
        arch(m, south, south.length/2+x, z, 2.6 if door else 2.3, 6.95-z,
             door or lamp(i, "front"), door)
    for face, w in enumerate((east, west)):
        for i, y in enumerate(SIDE):
            arch(m, w, w.length/2+y, 1.75, 2.3, 5.2, lamp(i, ("east", "west")[face]))
        for s in (3.6, w.length-3.6):
            opening(m, w, s, 1.7, 1.6, 2.5, across=2, up=2)
            opening(m, w, s, 5.7, 1.6, 1.2, across=2, up=0)
    for i, x in enumerate(REAR):
        opening(m, north, north.length/2+x, 3.1, 2.3, 4.2, lamp(i, "rear"))
    for k, w in enumerate((walls[0], walls[4], walls[6], walls[10])):
        for i in (-1, 0, 1):
            s = w.length/2+4.25*i
            opening(m, w, s, 1.7, 1.9, 2.7, lamp(i+1+3*k, "ends"), 2, 2)
            opening(m, w, s, 5.6, 1.9, 1.4, lamp(i+1+3*k, "ends"), 2, 0)


def upper(m):
    m.prism(body(), BELT, SPRING, STONE, cap=False)
    # Loggia on Vine Street.
    back = m.wall((-25, -26.9), (25, -26.9))
    back.panel(25, BELT, 50, SPRING-BELT, RECESS, .02)
    for i, x in enumerate(FRONT):
        opening(m, back, 25+x, 11.5, 2.5, 5.7, lamp(i, "loggia"))
    face = m.wall((-25, -29.0), (25, -29.0))
    spots = [4.25*(i-5.5) for i in range(12)]
    for x in spots:
        column(m, x, -29.35)
    for a, b in zip(spots, spots[1:]):
        rail(m, face, 25+a+.65, 25+b-.65, 7)
    # Both flanks.
    spots = [4.45*(i-5.5) for i in range(12)]
    for face, (w, x) in enumerate(((m.wall((44.4, -25.5), (44.4, 25.3)), 45.12),
                                   (m.wall((-44.4, 25.3), (-44.4, -25.5)), -45.12))):
        w.panel(w.length/2, BELT, w.length, SPRING-BELT, RECESS, .02)
        for y in spots:
            column(m, x, y-.1, 1)
        for i, y in enumerate(SIDE):
            opening(m, w, w.length/2+y, 12.05, 2.35, 5.1, lamp(i, ("east_up", "west_up")[face]))
            if m.detail:
                w.panel(w.length/2+y, 10.15, .8, .85, PANE, .05)
                rail(m, m.wall(*((w.xy(0, 1.1), w.xy(w.length, 1.1)))),
                     w.length/2+y-1.45, w.length/2+y+1.45, 6)
        for s in (-3.1, w.length+3.1):       # corner pier panel
            if m.detail:
                w.panel(s, 16.4, 2.5, 1.7, SHADE, 1.42)
                w.panel(s, 16.52, 2.26, 1.46, TRIM, 1.44)
    # Plain rear wall.
    w = m.wall((25, 30.9), (-25, 30.9))
    for i, x in enumerate(REAR):
        opening(m, w, 25+x, 12.4, 2.4, 5.1, lamp(i, "rear_up"))
        if m.detail:
            w.panel(25+x, 10.3, .6, .95, PANE, .05)
    # Four porches under the pediments.
    for k, (side, y0, y1, yc) in enumerate(((-1, -30.5, -31.8, -31.1), (1, -30.5, -31.8, -31.1),
                                            (-1, 30.6, 31.6, 31.0), (1, 30.6, 31.6, 31.0))):
        x = side*WING
        d = 6.95 if y0 < 0 else -6.95
        w = m.wall((x-d, y0), (x+d, y0))
        w.panel(6.95, BELT, 13.9, SPRING-BELT, RECESS, .02)
        for i in range(4):
            column(m, x+4.25*(i-1.5), yc)
        for i in (-1, 0, 1):
            opening(m, w, 6.95+4.25*i, 12.0, 2.4, 5.2, lamp(i+1+3*k, "porches"))
            if m.detail:
                w.panel(6.95+4.25*i, 10.2, .8, .8, PANE, .05)
        if m.detail and y0 < 0:
            f = m.wall((x-10, y1), (x+10, y1))
            for s in (1.35, 18.65):          # niche and blank medallion
                f.arch(s, 11.2, 1.7, 3.3, TRIM, .04, 6)
                f.arch(s, 11.35, 1.25, 2.95, DEEP, .07, 6)
                for r, tint, out in ((.95, SHADE, .04), (.72, TRIM, .07)):
                    c = f.pt(s, 17.1, out)
                    p = [f.pt(s+r*.85*cos(tau*j/10), 17.1+r*1.1*sin(tau*j/10), out) for j in range(10)]
                    for a, b in edges(p):
                        m.tri(c, a, b, tint)


def slab(m, o, z, top, tint, inner, cap=False):
    """A course around the building, open in the middle for the roof and courts."""
    a, b = ring(o), ring(inner)
    m.sides(a, z, a, top, tint)
    m.cap(a[::-1], z, tint, [b])
    if cap:
        m.cap(a, top, tint, [b[::-1]])


def crown(m):
    slab(m, 0, SPRING, FRIEZE, STONE, -4.6)
    if m.detail:
        slab(m, .12, 20.75, 20.93, TRIM, -.1, True)
        slab(m, .45, FRIEZE, 22.1, TRIM, -.1)
        for w in m.walls(ring(.45)):
            if w.length > 3:
                n = int(w.length/.95)
                w.row(n, 21.72, .3, .42, SHADE, 0, .03)
    slab(m, 1.1, 22.1 if m.detail else FRIEZE, CORNICE, TRIM, -.1, True)
    # Parapet with a real inner face around the sunken roof.
    a, b = ring(0), ring(-1.15)
    m.sides(a, CORNICE, a, PARAPET, STONE)
    m.cap(a, PARAPET, TRIM, [b[::-1]])
    m.sides(b[::-1], 21.8, b[::-1], PARAPET, SHADE)
    for sx in (-1, 1):                       # blocks beside the pediments
        for y in (-31.9, 31.7):
            d = 1 if y < 0 else -1
            for x, wide in ((44.65, 2.7), (26.35, 2.7)):
                m.box(sx*x, y+d*.55, CORNICE, wide, 1.3, 1.95, TRIM, bottom=False)
    if m.detail:
        walls = m.walls(a)
        for j, bays in ((2, 11), (5, 12), (8, 10), (11, 12)):
            w = walls[j]
            inset = 0 if j in (2, 8) else 6.6
            step = (w.length-2*inset)/bays
            for i in range(bays):
                for k in range(8):
                    w.panel(inset+step*(i+.18+.64*(k+.5)/8), 23.2, step*.043, .75, DEEP, .02)


def gable(m, x, half, y0, y1, foot):
    """A ridge along Y, closed at both ends down to the flat roof."""
    z = RIDGE-SLOPE*half
    a, b, r0, r1 = (x-half, x+half, (x, y0, RIDGE), (x, y1, RIDGE))
    m.quad((b, y0, z), (b, y1, z), r1, r0, COPPER)
    m.quad((a, y1, z), (a, y0, z), r0, r1, COPPER)
    for (p, q, s, t) in (((b, y0), (b, y1), z, z), ((a, y1), (a, y0), z, z)):
        m.quad((*p, foot), (*q, foot), (*q, t), (*p, s), SHADE)
    m.quad((a, y0, foot), (b, y0, foot), (b, y0, z), (a, y0, z), SHADE)
    m.tri((a, y0, z), (b, y0, z), r0, SHADE)
    m.quad((b, y1, foot), (a, y1, foot), (a, y1, z), (b, y1, z), SHADE)
    m.tri((b, y1, z), (a, y1, z), r1, SHADE)


def pediment(m, x, y, d):
    """Blank field and raking cornice. d is -1 on Vine Street and 1 behind."""
    half, top = 7.65, 26.2
    f = m.wall((x+d*half, y), (x-d*half, y))     # faces outward
    f.model.tri(f.pt(0, CORNICE, .12), f.pt(2*half, CORNICE, .12), f.pt(half, top, .12), STONE)
    t = .55
    for s0, s1 in ((0, half), (half, 2*half)):
        z0, z1 = (CORNICE, top) if s0 == 0 else (top, CORNICE)
        o = 1.05
        m.quad(f.pt(s0, z0, o), f.pt(s1, z1, o), f.pt(s1, z1+t*.35, o), f.pt(s0, z0+t*.35, o), TRIM)
        m.quad(f.pt(s0, z0+t*.35, o), f.pt(s1, z1+t*.35, o),
               f.pt(s1, z1+t*.35, -1), f.pt(s0, z0+t*.35, -1), TRIM)
        # The soffit drops back to a thinner bed moulding on the field.
        m.quad(f.pt(s0, z0, .12), f.pt(s1, z1, .12), f.pt(s1, z1, o), f.pt(s0, z0, o), SHADE)
        if m.detail:
            drop = .42
            a, b = (s0+drop/SLOPE, s1) if s0 == 0 else (s0, s1-drop/SLOPE)
            za, zb = (CORNICE, top-drop) if s0 == 0 else (top-drop, CORNICE)
            m.quad(f.pt(a, za, .4), f.pt(b, zb, .4), f.pt(s1, z1, .4), f.pt(s0, z0, .4), TRIM)


def well(m, x0, y0, x1, y1, tops):
    """An open light court seen from above."""
    low = 9.1                    # just above the belt slab, dark and out of sight
    r = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)[::-1]
    for (a, b), top in zip(edges(r), tops):
        m.quad((*a, low), (*b, low), (*b, top), (*a, top), DEEP)
    m.cap(r[::-1], low, TAR)


def block(m, x0, y0, x1, y1, z, top, roof=TAR, wall=SHADE):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, wall, top=roof, bottom=False)


def roof(m):
    flat = 22.9
    west, east = (-25.2, 0, -17.1, 10), (17.1, 0, 25.2, 10)
    holes = [rectangle((a+c)/2, (b+d)/2, c-a, d-b)[::-1] for a, b, c, d in (west, east)]
    m.cap(ring(-1.1), 21.9, GRAVEL, holes)
    # Raised middle roof, open at the two courts and the northeast sunk deck.
    deck = [(-25.6, -28.9), (25.2, -28.9), (25.2, 15.6), (20, 15.6), (20, 29.8), (-25.6, 29.8)]
    m.sides(deck, 21.9, deck, flat, SHADE)
    m.cap(deck, flat, GRAVEL, [rectangle((-25.2-17.1)/2, 5, 8.1, 9.8)[::-1],
                              rectangle((25-.1+17.1)/2, 5, 7.6, 9.8)[::-1]])
    m.cap(rectangle(-.1, -20.2, 28.6, 16.8), flat+.06, DECK)
    for x in (-20.6, 20.6):
        m.cap(rectangle(x, -19.9, 9.2, 17.2), flat+.06, SEDUM)
    for x in (-14.9, 15.1):
        block(m, x-.6, -28.3, x+.6, -11.7, flat, 24.4, TRIM)
    # Stack block with its shallow slopes and pyramid light.
    a = [(-17.1, -11.6), (17.1, -11.6), (17.1, 19), (-17.1, 19)]
    b = rectangle(-.2, 6.9, 6.4, 6.4)
    m.sides(a, flat, a, 26.8, SHADE)
    m.sides(a, 26.8, b, 27.5, TAR)
    m.sides(b, 27.5, b, 27.75, WHITE)
    for p, q in edges(b):
        m.tri((*p, 27.75), (*q, 27.75), (-.2, 6.9, 28.75), glass("8ea6a8"))
    # Links around the courts.
    block(m, -34.5, -1.9, -25.2, 11.9, flat-1, 26.3)
    block(m, -28.5, -10, -17.1, 0, flat-1, 26.2, WHITE)
    block(m, -26.9, 10, -17.1, 15.6, flat-1, 26.1, WHITE)
    block(m, 17.1, 10, 25.2, 15.6, flat, 23.8, WHITE)
    well(m, *west, (26.1, 26.8, 26.2, 26.3))
    well(m, *east, (23.8, 25.1, flat, 26.8))
    # Copper ridges on the wings, wider at the north end.
    gable(m, -WING, 4.4, -31.8, -6, 21.9)
    gable(m, -WING, 7.4, -6, 31.6, 21.9)
    gable(m, WING, 4.4, -31.8, 31.6, 21.9)
    for x0, x1, tint in ((25.3, 31.1, WHITE), (39.9, 41.4, TAR)):
        block(m, x0, -7.5, x1, 30.4, 21.9, 25.1, tint)
    for x in (-WING, WING):
        pediment(m, x, -31.9, -1)
        pediment(m, x, 31.7, 1)
    # Rooftop plant. The tallest pieces stay in the distant view.
    block(m, 11.2, 3.1, 17.0, 6.9, 26.8, 30.1, WHITE)
    block(m, 25.4, 5.6, 31, 9, 25.1, 29.4, TAR)
    block(m, 25.4, 9, 31, 11.9, 25.1, 27.9, TAR)
    block(m, 26.9, -1.9, 31, 1.9, 25.1, 28.3, UNIT)
    block(m, 18.4, -5, 24.1, -.6, flat, 29.3, UNIT, UNIT)
    block(m, 17.1, -9.75, 34.3, -7.7, flat, 24.9, WHITE)
    block(m, 17.1, -7.6, 28.6, -6.6, flat, 27, WHITE)
    block(m, 0, 15.1, 17, 17.4, 26.8, 27.8, "b9aaa0")
    for x, y, top in ((-7.9, -6, 28.2), (-1.1, -5.6, 28.8), (7.7, -5, 27.9)):
        block(m, x-.95, y-1.3, x+.95, y+1.3, 26.8, top, WHITE)
    for x in (-7.5, 7.5):
        block(m, x-5, 19.1, x+5, 24.9, flat, 23.4, WHITE)
    block(m, 28.2, 15.7, 32, 19.6, 25.1, 27.2, UNIT, UNIT)
    block(m, 28.4, 20.4, 31, 29, 25.1, 26, UNIT, UNIT)
    block(m, -44.2, 6.2, -42, 13.6, 21.9, 24.2, UNIT, UNIT)
    block(m, -44.2, -24, -40.6, -14, 21.9, 23.4, UNIT, UNIT)
    block(m, -44.2, -9, -42.6, 2, 21.9, 24.1, UNIT, UNIT)
    if m.detail:
        for x in (19.9, 22.6):               # cooling fans
            m.column(x, -2.8, 29.3, 1.1, .25, metal("3f4549"), 12)
        for y in (8, 11.7):
            m.column(-43.1, y, 24.2, .85, .2, metal("3f4549"), 10)
        for i in range(9):                   # glass rail across the terrace
            m.box(-12+3*i, -25.2, flat+.06, 2.7, .08, 1, metal("8f9698"), bottom=False)


def forecourt(m):
    m.box(0, -34.5, 0, 22, 4, .28, TRIM, bottom=False)
    for i in range(3):
        m.box(0, -32.05-.32*(2-i), .28+.19*i, 15.2, 2.6, .19, TRIM, bottom=False)
    for s in (-1, 1):
        m.prism([(s*12.9+x, -34.6+y) for x, y in
                 ((-1.9, -1.3), (1.2, -1.3), (2, -.6), (2, .6), (1.2, 1.3), (-1.9, 1.3))],
                0, 2.3, STONE, TRIM)
        x, y = s*7.45, -32.5
        m.box(x, y, 0, 1.7, 2.8, 1.5, STONE, bottom=False)
        m.column(x, y, 1.5, .34, .9, BRONZE, 6, upper=.2)
        m.column(x, y, 2.4, .16, 1.8, BRONZE, 6)
        m.column(x, y, 4.2, .22, .75, GLOBE, 6, upper=.36)
        m.column(x, y, 4.95, .42, .4, BRONZE, 6, upper=0)
        m.light(x, y, 4.6, 7, "ffc587")


def build(m):
    base(m)
    upper(m)
    crown(m)
    roof(m)
    forecourt(m)
