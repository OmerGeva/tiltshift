"""280 Park Avenue, looking across the low bridge toward Park."""
from art import curtain, glass, metal, rectangle, warm

PLACE = dict(name="280 Park Avenue", at=[-73.9755, 40.75665], angle=-29.05,
             group="tower", detail=90, view=[13, -5, 83, 17.38, 46, -115],
             anchor=[-8, -5, 169.2], replace=[[-5, -4, 10, 10], [41, -5, 10, 10]])

PEWTER = metal("9babb1")
IVORY = metal("d6d4c8")
INK = metal("29343e")
DECK = "777e81"


def offices(m, x, y, w, d, base, top, rows, bays, east=False, wells=()):
    ring = rectangle(x, y, w, d, 0)
    frame = IVORY if east else PEWTER
    crown = top - (10 if top > 100 else 1.6)
    m.prism(ring, base, crown, curtain("567183" if east else "385164"), cap=False)
    m.prism(ring, crown, top, INK, cap=False)
    m.cap(rectangle(x, y, w+.68, d+.68), top, DECK, [rim for rim, floor in wells])
    for rim, floor in wells:
        m.sides(rim[::-1], floor, rim[::-1], top, INK)
        m.cap(rim, floor, "37444c")
    for i, wall in enumerate(m.walls(ring)):
        n = bays[i % 2]
        span = wall.length
        # Deep pale reveals on Park, narrow aluminum blades on the west slab.
        for j in range(n + 1):
            s = span * j / n
            if m.detail:
                wall.box(s, base, .32 if east else .15, .34, top-base, frame, .14)
            else:
                wall.panel(s, base, .30 if east else .15, top-base, frame, .23)
        for j in range(rows + 1):
            z = base + (crown-base)*j/rows
            wall.panel(span/2, z, span, .48 if east else .26, frame if east else INK, .09)
        if m.detail:
            for j in range(1, int((top-crown)*2)):
                wall.panel(span/2, crown+j*.5, span, .095, metal("596670"), .07)
    m.box(x, y, top-.3, w+.68, d+.68, .3, frame, top=False, bottom=False)


def build(m):
    # Ground-floor glazing and the Park Avenue entrance.
    for x, w, depth in [(-8.4, 31.4, 46.7), (41.35, 33.1, 53)]:
        m.box(x, -4.9, 0, w-.6, depth-.6, 7.7, glass("49626e"), top=False)
        m.box(x, -4.9, 7.7, w, depth, .7, INK, top=False)
        for wall in m.walls(rectangle(x, -4.9, w, depth, 0)):
            n = round(wall.length/7)
            for j in range(n+1):
                wall.box(j*wall.length/n, 0, .54, .7, 7.7, INK)
            if m.detail:
                wall.row(n, 0, 7.7, .11, PEWTER, out=-.18)
                wall.panel(wall.length/2, 3.2, wall.length, .14, INK, -.13)
    for j in range(3):
        m.box(59.4-j*.4, -4.9, .16*j, 3.6-.8*j, 24, .16, "b8b8b2")
        y = -4.9+(j-1)*53/8
        m.box(57.68, y, .48, .10, 5.9, 6.96, warm("b7b5a3"))
        m.box(57.9, y, .48, .46, 2.9, 3.6, glass("445d67"))
        m.box(58, y, 4.08, .75, 3.2, .18, PEWTER)
    west = court(-6.9, -5.3, 21.5, 22)
    east = court(46, -4.9, 9, 17)
    inner = court(32.1, -4.9, 11, 17)
    offices(m, -8.4, -4.9, 31.4, 46.7, 8.4, 165.8, 38, (16, 24), wells=[(west, 159.8)])
    offices(m, 41.35, -4.9, 33.1, 53, 8.4, 61.9, 14, (16, 26), True)
    offices(m, 39.9, -4.9, 29.2, 23.5, 61.9, 125.8, 14, (14, 12), True, [(east, 115.8), (inner, 115.8)])

    # Glass link and west service wing.
    m.box(16.05, -5, 0, 17.5, 22, 44.3, curtain("7799a6"), top=DECK)
    m.box(-28.9, 9.9, 0, 9.6, 13.6, 68, curtain("546773"), top=DECK)
    for side in (-1, 1):
        for j in range(1, 12):
            m.box(16.05, -5+side*11, j*3.68, 17, .32, .22, PEWTER)
        if m.detail:
            for j in range(1, 10):
                m.box(7.3+1.75*j, -5+side*11, 0, .12, .44, 44.3, PEWTER)

    m.box(-13, -5.3, 159.8, 9, 17.5, 4.2, PEWTER, top=DECK)
    m.box(-13, -10.4, 164, 9, 5.6, 5.2, metal("879196"), top="b6b9b7")
    if m.detail:
        for x, z in [(-2.5, 159.8), (32, 115.8), (46, 115.8)]:
            for j in (-1, 0, 1):
                y = -4.9 + j*4.6
                m.box(x, y, z, 5, 4, 3.5, PEWTER)
                m.column(x, y, z+3.5, 1.65, .28, INK, 12)


def court(x, y, w, d):
    a, b = w/2, d/2
    return [(x+i, y+j) for i, j in [(-a+2, -b), (a-2, -b), (a, -b+2), (a, b-2),
                                    (a-2, b), (-a+2, b), (-a, b-2), (-a, -b+2)]]
