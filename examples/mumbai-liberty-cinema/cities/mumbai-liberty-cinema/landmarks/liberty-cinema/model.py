"""Liberty Cinema, New Marine Lines, Mumbai. The street wing faces local -Y."""
from math import cos, sin, pi
from art import ashlar, glass, lit, metal, pavers, rectangle, warm, washed

PLACE = dict(name="Liberty Cinema", at=[72.82728357, 18.94158359], angle=112.69,
             group="attraction", view=[-3, 1, 12, 19.3, 57, -80], detail=60,
             replace=[[(-21.9, -6), (21.9, -6), (21.9, 6), (23.8, 6), (23.8, 24.9),
                       (-10.4, 24.9), (-10.4, 6), (-21.9, 6)]],
             lot=dict(ground=[(-22.9, -7), (22.3, -7), (22.3, 5.6), (24.1, 5.6), (24.1, 25.4), (-22.9, 25.4)],
                      surface="plaza"))

WALL = washed("bd9f83")
SHADE = washed("ae9078")
CREAM = washed("ead8a9")
CORNICE = ashlar("8d7263")
PLUM = metal("783a47")
RED = metal("ab2930")
SILVER = washed("d5dad7")
SEAM = metal("8b9291")
STONE = ashlar("cba987")
GLASS = glass("5d7f8e")
BLOCK = glass("5b7472")
DARK = glass("2f3135")
WOOD = metal("75452b")
FRAME = metal("cfc9b5")
ROOF = "a39b8f"  # paver paint fades into a lot, so roofs stay plain
LAMP = warm("918470")

FRONT = -5.8
BAND = 9.4            # top of the cinema floors
FLOORS = [10.35 + 3.25*i for i in range(4)]
EAVES = 23.6
BAYS = (-14, -10, -6, -2, 6, 10, 14, 18)
PILASTERS = (-12, -8, -4, 8, 12, 16)


def nose(x0, x1, front, back, n):
    """A slab with a half-round end toward the street."""
    x, r = (x0+x1)/2, (x1-x0)/2
    return [(x+r*cos(pi+pi*i/n), front+r+r*sin(pi+pi*i/n)) for i in range(n+1)] + [(x1, back), (x0, back)]


def strip(m, a, b, thick, tint):
    """Close the ribbon between two stations of (x, z, front, back)."""
    def corners(p):
        x, z, front, back = p
        return [(x, front, z), (x, back, z), (x, back, z-thick), (x, front, z-thick)]
    p, q = corners(a), corners(b)
    m.quad(p[0], q[0], q[1], p[1], tint)
    m.quad(p[3], p[2], q[2], q[3], tint)
    m.quad(p[0], p[3], q[3], q[0], tint)
    m.quad(p[1], q[1], q[2], p[2], tint)


def tower(m):
    n = 14 if m.detail else 7
    m.prism(nose(-22.5, -19.1, -7.0, -1.6, n), 4.6, BAND, WALL, cap=False)
    m.prism(nose(-22.75, -18.85, -7.25, -1.6, n), BAND, BAND+.55, PLUM, cap=CORNICE)
    m.prism(nose(-22.6, -19.0, -7.1, -1.6, n), BAND+.55, 11.4, WALL)
    m.prism(nose(-22.35, -19.25, -6.85, -1.6, n), 11.4, 26.7, SHADE)
    for z, grow, h, tint in ((26.7, -.12, .35, CREAM), (27.05, -.35, .6, WALL), (27.65, .02, .3, CREAM)):
        m.prism(nose(-22.35-grow, -19.25+grow, -6.85-grow, -3.4, n), z, z+h, tint)
    # The ribbon leaves a pointed prow above the drum and falls to the street fin.
    count = 10 if m.detail else 5
    points = [(-22.4, 28.75, -5.9, -4.5), (-20.8, 28.75, -7.35, -4.5)]
    for i in range(1, count+1):
        t = pi/2*i/count
        points.append((-20.8+3.05*sin(t), 24.1+4.65*cos(t), -7.35+.75*i/count, -4.5))
    points.append((-17.74, BAND+.5, -6.6, -4.5))
    for a, b in zip(points[:-2], points[1:-1]):
        strip(m, a, b, .34, CREAM)
    m.box(-17.9, -5.55, BAND+.5, .34, 2.1, 24.12-BAND-.5, CREAM)
    # Curved shoulder on the side elevation, solid down to the parapet.
    edge = [(-3.5, 23)] + [(-3.5+3.1*sin(pi/2*i/6), 24.3+3.0*cos(pi/2*i/6)) for i in range(7)] + [(-.4, 23)]
    for x, flip in ((-22.1, False), (-21.75, True)):
        for a, b in zip(edge[1:-1], edge[2:]):
            face = [(x, *edge[0]), (x, *a), (x, *b)]
            m.tri(*(reversed(face) if flip else face), WALL)
    for a, b in zip(edge[1:-2], edge[2:-1]):
        m.quad((-22.1, *a), (-21.75, *a), (-21.75, *b), (-22.1, *b), CREAM)
    # A blank ladder of pale glass stands beside the reeded shaft.
    side = m.wall((-22.35, -1.6), (-22.35, -6.85))
    side.box(1.0, 11.7, 1.75, .16, 12.3, CREAM)
    for i in range(13 if m.detail else 4):
        step = .92 if m.detail else 2.99
        side.panel(1.0, 11.95+i*step, 1.3, step-.2, glass("b8cbc3"), .2)
    if m.detail:
        ring = nose(-22.4, -19.2, -6.9, -3.6, 12)
        for x, y in ring[:13]:
            m.wire((x, y, 11.45), (x, y, 26.6), .04, washed("c9ad8d"))
        for i in range(7):
            path = nose(-22.55, -19.05, -7.05, -4.6, 8)[:9]
            for a, b in zip(path, path[1:]):
                m.wire((*a, 6.7+i*.27), (*b, 6.7+i*.27), .055, CORNICE)
    m.beam((-20.8, -4.9, 28.7), (-20.8, -4.9, 32.2), .06, FRAME, 4)


def marquee(m):
    x0, x1, y0, y1, r = -23.9, -5.2, -8.0, 2.6, 2.0
    steps = 6 if m.detail else 3
    arc = lambda x, y, a: [(x+r*cos(a+pi/2*i/steps), y+r*sin(a+pi/2*i/steps)) for i in range(steps+1)]
    front = [(x0, y1)] + arc(x0+r, y0+r, pi) + arc(x1-r, y0+r, 1.5*pi)
    ring = front + [(x1, FRONT), (-21.6, FRONT), (-21.6, y1)]
    m.prism(ring, 4.25, 4.55, RED, bottom=True)
    m.prism(ring, 4.55, 6.0, SILVER, cap=False)
    m.prism(ring, 6.0, 6.25, RED, cap=ROOF)
    if m.detail:
        for z in (4.79, 5.03, 5.27, 5.51, 5.75):
            for a, b in zip(front, front[1:]):
                m.wire((*a, z), (*b, z), .025, SEAM)
    for x in (-19, -13, -7):
        m.light(x, -7.6, 3.9, 6, "ffd196")


def occupied(face, bay, floor):
    return (face*5 + bay*7 + floor*11 + bay*floor*3) % 17 < 4


def windows(m, wall, s, width, bay, face, bars=4):
    for f, z in enumerate(FLOORS):
        on = occupied(face, bay, f)
        if on:
            # One room, not the whole ribbon, is occupied.
            wall.panel(s, z, width, 1.65, GLASS, .05)
            wall.panel(s-width/4, z+.05, width*.46, 1.52, LAMP, .09)
        else:
            wall.panel(s, z, width, 1.65, GLASS, .05)
        if m.detail:
            wall.box(s, z-.14, width+.16, .2, .14, CREAM)
            for i in range(1, bars):
                wall.panel(s-width/2+width*i/bars, z, .065, 1.65, FRAME, .12)
            wall.panel(s, z+1.18, width, .06, FRAME, .12)


def street(m):
    wall = m.wall((-21.9, FRONT), (21.9, FRONT))
    at = lambda x: x+21.9
    for i, x in enumerate(BAYS):
        windows(m, wall, at(x), 2.65, i, 0)
    n = 10 if m.detail else 6
    for x in PILASTERS:
        m.column(x, FRONT, 10.0, .67, .55, CORNICE, n)
        m.column(x, FRONT, 10.55, .55, 12.15, CREAM, n)
        m.column(x, FRONT, 22.7, .69, .3, CREAM, n)
    for x in (-15.75, -.3, 4.2, 19.75):
        wall.box(at(x), BAND+.5, .24, .22, 13.2, CREAM)
    for i in range(5 if m.detail else 3):
        x = .62+i*.68 if m.detail else .75+i*1.2
        m.column(x, FRONT-.05, BAND+.4, .32 if m.detail else .55, 14.9, CREAM, 8 if m.detail else 5)
    m.beam((2, FRONT, 24.6), (2, FRONT, 28.0), .05, FRAME, 4)
    # Narrow lights beside the ribbon, with one small attic opening.
    for f, z in enumerate(FLOORS):
        wall.panel(at(-16.7), z, .62, 1.65, GLASS, .05)
    wall.panel(at(-16.7), 23.75, .62, .7, GLASS, .05)
    for x in (-17.15, -16.25):
        wall.panel(at(x), BAND+.6, .12, 13, CREAM, .1)

    # First floor: blank billboard, round pier and three glass-block panels.
    wall.box(at(-15.3), 6.35, 5.6, .5, 2.8, CORNICE)
    wall.panel(at(-15.3), 6.5, 5.3, 2.5, metal("8e989c"), .54)
    if m.detail:
        for i in range(1, 6):
            wall.panel(at(-17.95+i*.883), 6.5, .06, 2.5, SEAM, .58)
    m.column(-11.8, FRONT, 5.2, .62, BAND-5.2, WALL, n, cap=False)
    for x in (-9, -5, -1):
        wall.box(at(x), 6.4, 2.5, .13, 2.5, CREAM)
        wall.panel(at(x), 6.72, 1.86, 1.86, PLUM, .17)
        wall.panel(at(x), 6.84, 1.62, 1.62, BLOCK, .21)
        if m.detail:
            wall.panel(at(x), 7.23, .84, .84, PLUM, .25)
            wall.panel(at(x), 7.33, .64, .64, BLOCK, .29)
        if m.detail and x < -1:
            for i in range(6):
                wall.panel(at(x+2), 7.0+i*.26, 1.4, .1, CORNICE, .05)
    for x in BAYS[4:]:
        for u in (-.8, 0, .8):
            wall.panel(at(x+u), 6.7, .55, 1.5, GLASS, .05)
        wall.box(at(x), 6.45, 2.7, .3, .2, CREAM)

    # Arcade doors below the canopy, then plain shopfronts.
    for x in (-19.6, -14.4, -9.2, -4.0):
        wall.box(at(x), 0, .85, .55, 4.25, STONE)
        if m.detail:
            for z in (3.45, 3.7, 3.95):
                wall.box(at(x), z, .95, .65, .1, PLUM)
    for x in (-17, -11.8):
        wall.panel(at(x), .15, 4.1, 3.0, WOOD, .06)
        wall.panel(at(x), 3.25, 4.1, .7, DARK, .06)
        for u in (-1.5, -.5, .5, 1.5) if m.detail else (-1, 1):
            wall.panel(at(x+u), .7, .42, 1.8, LAMP, .1)
    wall.panel(at(-6.6), .15, 3.6, 3.2, STONE, .06)
    for i, x in enumerate((-1, 6, 10, 14, 18)):
        wall.panel(at(x), .2, 3.3, 3.3, DARK, .06)
        if i in (1, 3):
            wall.panel(at(x-.7), .35, 1.3, 2.3, LAMP, .1)
        wall.box(at(x), 3.7, 3.6, .5, .8, SHADE)


def flanks(m):
    # Long shaded balconies return along the southern side.
    side = m.wall((-21.9, 6), (-21.9, -1.6))
    for f, z in enumerate(FLOORS):
        side.box(3.75, z-.95, 7.3, 1.15, .22, CREAM)
        side.box(3.75, z-.73, 7.3, .14, .7, WALL, 1.0)
        for b, s in enumerate((1.9, 5.3)):
            side.panel(s, z, 2.3, 1.65, GLASS, .05)
            if occupied(1, b, f):
                side.panel(s+.55, z+.05, 1.05, 1.5, LAMP, .09)
            if m.detail:
                for u in (-.58, 0, .58):
                    side.panel(s+u, z, .065, 1.65, FRAME, .12)
    side.box(3.75, 22.9, 7.3, 1.15, .25, CREAM)
    side.panel(6.1, 6.75, 1.6, 1.75, BLOCK, .08)
    # The north and rear elevations are plain estimated bays.
    north = m.wall((21.9, FRONT), (21.9, 6))
    for b, s in enumerate((3, 8.7)):
        windows(m, north, s, 1.7, b, 2, 3)
    back = m.wall((21.9, 6), (-21.9, 6))
    for b, s in enumerate((4, 10, 16, 22, 28, 35, 40)):
        for f, z in enumerate(FLOORS):
            if s < 32 and z < 18:
                continue
            on = occupied(3, b, f)
            back.panel(s, z, 1.8, 1.5, GLASS, .05)
            if on:
                back.panel(s, z+.05, .85, 1.4, LAMP, .09)


def massing(m):
    low = [(-19.4, FRONT), (21.9, FRONT), (21.9, 6), (-21.9, 6), (-21.9, -1.7), (-19.4, -1.7)]
    m.prism(low, 0, BAND, WALL, cap=False)
    cinema = [(-18.9, FRONT-.55), (.1, FRONT-.55), (.1, 0), (-18.9, 0)]
    m.prism(cinema, BAND, BAND+.5, PLUM, cap=CORNICE, bottom=True)
    m.box(11.1, FRONT, BAND, 21.9, .8, .4, CORNICE)
    tall = [(-18.07, FRONT), (21.9, FRONT), (21.9, 6), (-21.9, 6), (-21.9, -1.7), (-18.07, -1.7)]
    m.prism(tall, BAND, EAVES, WALL, cap=ROOF)
    # Parapets: a stepped block by the tower, then the long street cornice.
    m.box(1.0+2.2, FRONT-.15, 23.1, 37.4, 1.1, .3, CORNICE)
    for x, y, w, d in ((3.2, FRONT+.2, 37.4, .4), (21.7, .1, .4, 11.8), (0, 5.8, 43.8, .4), (-21.7, 2.15, .4, 7.7)):
        m.box(x, y, EAVES-.2, w, d, 1.1, WALL)
        if m.detail:
            m.box(x, y, EAVES+.9, w+.12, d+.12, .12, CREAM)
    m.box(-16.0, -3.4, EAVES, 4.1, 4.8, 1.7, WALL, top=ROOF)
    m.box(-9.4, -3.7, EAVES, 9.0, 3.4, 1.35, WALL, top=ROOF)
    # Lower auditorium shell. Its height and roof are estimates.
    m.prism([(-10.4, 6), (23.8, 6), (23.8, 24.9), (-10.4, 24.9)], 0, 16.4, SHADE, cap=ROOF)
    for x, y, w, d in ((6.7, 24.7, 34.2, .4), (-10.2, 15.4, .4, 18.8), (23.6, 15.4, .4, 18.8)):
        m.box(x, y, 16.2, w, d, .9, WALL)
    m.prism(rectangle(6.7, 15.4, 27, 13), 16.4, 17.4, metal("989488"),
            roof=rectangle(6.7, 15.4, 27, .5))
    for j, wall in enumerate(m.walls([(-10.4, 6), (23.8, 6), (23.8, 24.9), (-10.4, 24.9)])):
        if j:
            for i in range(1, 6 if j == 2 else 4):
                wall.box(wall.length*i/(6 if j == 2 else 4), 0, .6, .3, 15.8, WALL)


def paving(m):
    m.prism(PLACE["lot"]["ground"], 0, .06, pavers("c9b8a4"))


def build(m):
    massing(m)
    tower(m)
    marquee(m)
    street(m)
    flanks(m)
    paving(m)
