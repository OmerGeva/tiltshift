"""Engine Company 2, the cast-concrete firehouse at 5th, 6th and F Streets."""
from art import glass, warm, metal, pavers

PLACE = dict(
    name='Engine Company 2',
    at=[-77.0195193, 38.8970859],
    angle=0,
    group='civic',
    detail=62,
    replace=[[0, 0, 5, 5]],
    view=[-3, -1, 4.2, 19.35, 56, 128],
)

concrete = "cdbb98"
pale = "d9cbad"
shade = "b3a283"
joint = "a99a7e"
soffit = "a39880"
red = "b5202b"
dark = glass("27313a")
bronze = metal("3b3732")
room = warm("575148")
steel = metal("a9afb0")

SLAB, DECK, EAVE, ROOF, RIM = 5.2, 5.95, 8.3, 9.72, 9.96
FOOT = -1.6
OUTLINE = [(-18.32, -18.52), (7.9, -18.5), (7.9, -.1), (26.22, -.1),
           (26.22, 14.26), (-18.34, 14.2)]
INNER = [(-17.96, -18.16), (7.54, -18.14), (7.54, .26), (25.86, .26),
         (25.86, 13.9), (-17.98, 13.84)]


def doors(m, w, s, width, height, occupied=()):
    """Four red folding leaves, each with two dark lights."""
    w.panel(s, 0, width, height, red, .05)
    leaf = width/4
    for k in range(4):
        u = s+(k-1.5)*leaf
        w.panel(u, height*.5, leaf*.62, height*.41, room if k in occupied else dark, .09)
        if m.detail:
            w.panel(u, height*.14, leaf*.62, height*.26, dark, .09)
            if k:
                w.panel(u-leaf/2, 0, .05, height, "7d1620", .12)


def loggia(m, front, back, sign, lit_bays):
    """Three apparatus bays below a balcony. 'sign' points to the street."""
    a, b = (-.3, -18.0) if sign < 0 else (-18.0, -.3)
    wall = m.wall((back, a), (back, b))
    def at(y):
        return abs(y-a)
    mid, width = (front+back)/2, abs(front-back)
    m.box(mid, -9.2, SLAB, width, 17.8, DECK-SLAB, concrete, top=pale)
    m.box(front-sign*.16, -9.2, 6.58, .3, 17.8, .36, pale)
    if m.detail:
        for i in range(7):
            m.box(front-sign*.16, -.8-i*2.8, DECK, .2, .18, .63, pale)
    for i, y in enumerate((-3.05, -8.65, -14.45)):
        doors(m, wall, at(y), 3.5, 3.72, (1, 2) if i in lit_bays else ())
        wall.panel(at(y), DECK, 3.4 if i != 1 else 1.7, 2.3,
                   room if i == 2 and sign < 0 else dark, .06)
        if m.detail:
            for k in (-1, 0, 1):
                wall.panel(at(y)+k*.82, DECK, .07, 2.3, bronze, .1)
        m.light(front-sign*1.5, y, 4.8, 3.4, "ffcf94")
    for y in (-5.75, -11.6, -17.45):
        m.column(front-sign*.72, y, FOOT, .4, EAVE-FOOT, pale,
                 14 if m.detail else 8, cap=False)


def build(m):
    # A deep roof fascia joins the F Street range and the apparatus wing.
    m.sides(OUTLINE, EAVE, OUTLINE, RIM, concrete)
    m.cap(OUTLINE[::-1], EAVE, soffit)
    m.cap(OUTLINE, RIM, "e4ded0", holes=[INNER])
    m.sides(INNER[::-1], ROOF, INNER[::-1], RIM, pale)
    m.cap(INNER, ROOF, "cfcabd")

    # The lower walls step back behind the F Street arcade.
    lower = [(-18.1, -.3), (7.6, -.3), (7.6, 2.6), (24.2, 2.6), (24.2, 11),
             (-18.1, 11), (-18.1, 6.5), (-17.35, 6.5), (-17.35, 2.3), (-18.1, 2.3)]
    upper = [(-18.1, -.3), (7.6, -.3), (7.6, 1.05), (24.2, 1.05),
             (24.2, 12.7), (-18.1, 12.7)]
    m.prism(lower, FOOT, SLAB, concrete, cap=False)
    m.sides(upper, SLAB, upper, EAVE, concrete)
    m.cap(upper[::-1], SLAB, soffit)
    m.prism([(-15.2, -18), (4.8, -18), (4.8, -.3), (-15.2, -.3)],
            FOOT, EAVE, shade, cap=False)

    with m.drape():
        for x, y, w, d in ((3.9, 12.6, 44.2, 3.1), (-16.7, -9.3, 3, 17.8)):
            m.quad((x-w/2, y-d/2, .06), (x+w/2, y-d/2, .06),
                   (x+w/2, y+d/2, .06), (x-w/2, y+d/2, .06), pavers("94604c"))

    loggia(m, -18.1, -15.2, -1, (1,))
    loggia(m, 7.7, 4.8, 1, ())

    # The single 6th Street bay under a pair of narrow windows.
    recess = m.walls(lower)[7]
    doors(m, recess, 2.1, 3.7, 3.9)
    west = m.walls(upper)[5]
    for y, paint in ((5.72, room), (3.08, dark)):
        west.panel(12.7-y, DECK, 1.42, EAVE-DECK, paint, .05)
        if m.detail:
            west.panel(12.7-y, 6.9, 1.42, .09, bronze, .08)

    # Round concrete columns carry the upper storey above the sidewalk.
    n = 14 if m.detail else 8
    xs = [-17.45+6.05*i for i in range(8)]
    for x in xs:
        m.column(x, 12.94, FOOT, .42, EAVE-FOOT, pale, n, cap=False)
    m.column(24.9, 1.15, FOOT, .42, EAVE-FOOT, pale, n, cap=False)
    m.column(24.2, 6.95, FOOT, .42, EAVE-FOOT, pale, n, cap=False)

    north, street = m.walls(upper)[4], m.walls(lower)[4]
    for i, x in enumerate(xs[:-1]):
        for k in (-1, 1):
            s = 24.2-(x+3.02+k*1.3)
            north.panel(s, DECK, 1.35, 2.15, room if (i, k) in ((1, 1), (4, -1)) else dark, .05)
            if m.detail:
                north.panel(s, 6.9, 1.35, .09, bronze, .08)
        if i in (2, 5):
            street.panel(24.2-(x+3.02), 0, 2, 2.55, dark if i == 2 else room, .05)
        if i % 2:
            m.light(x+3, 12.1, 4.7, 3.2, "ffcf94")
    rear = m.walls(upper)[2]
    for i, s in enumerate((3, 5.6, 10.6, 13.2)):
        rear.panel(s, DECK, 1.35, 2.15, room if i == 2 else dark, .05)
    m.walls(lower)[2].panel(3.4, 0, 1.3, 2.4, red, .05)

    # The upper louvers face the small plaza on 5th Street.
    east = m.walls(upper)[3]
    east.panel(3.2, 6.55, 4.2, 1.6, bronze, .05)
    if m.detail:
        for j in range(6):
            east.box(3.2, 6.66+j*.26, 4.2, .1, .07, shade, .08)
        # Form joints in the poured walls, away from the openings.
        for w, spots in ((west, (3.1, 9.7+2.1)), (east, (8.6,)),
                         (m.walls(lower)[5], (1.6, 3.1)), (m.walls(lower)[3], (1.6, 6.2))):
            for s in spots:
                w.panel(s, SLAB if w in (west, east) else 0, .05,
                        EAVE-SLAB if w in (west, east) else SLAB, joint, .02)
        for w in m.walls(OUTLINE):
            w.panel(w.length/2, 9.0, w.length, .05, joint, .02)
            c = max(1, round(w.length/6))
            for j in range(1, c):
                w.panel(w.length*j/c, EAVE, .05, RIM-EAVE, joint, .02)
        south = m.wall((-15.2, -18), (4.8, -18))
        for s in (5, 10, 15):
            south.panel(s, 0, .05, EAVE, joint, .02)
        south.panel(10, SLAB, 20, .05, joint, .02)

    # Condenser with fans, a low pipe frame, an antenna frame and two hatches.
    m.box(21.9, 8.6, ROOF, 2.2, 2.3, 1.7, steel, top="7f8786")
    m.box(-9.1, 11.1, ROOF, .9, .8, .75, "a3483b")
    for x, y in ((25, 13), (-17, 13), (-17, -17.2)):
        m.box(x, y, ROOF, .9, .9, .32, "8b8b84")
    corners = [(-12.7, 10.2), (-10.5, 10.2), (-10.5, 12.3), (-12.7, 12.3)]
    for p in corners:
        m.beam((*p, ROOF), (*p, 11.25), .06, steel, 4)
    m.edge(corners, 11.2, .06, steel, 4)
    if m.detail:
        for i in range(4):
            m.column(21.4+(i % 2), 8.05+i//2*1.1, 11.42, .4, .05, "3f474a", 10)
        m.rail([(x, y, ROOF+.4) for x, y in ((20.8, 7), (19.3, 7), (19.3, 9), (20.8, 9))],
               .07, steel, 4)
        for x, y in ((20.1, 7), (19.3, 8)):
            m.beam((x, y, ROOF), (x, y, ROOF+.4), .05, steel, 4)
        for x, y in ((-3, 2), (2, 9), (6.4, 6), (13, 8), (-12, -11), (1, -11)):
            m.column(x, y, ROOF, .16, .5, "7c7c76", 8)
