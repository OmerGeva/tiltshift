"""75 First Street, the low retail pavilion of 50 Fremont Center. Metres.

+X runs north-east from First Street. +Y runs north-west along First Street.
Pier rhythm, roof, parapet and equipment come from laser returns. See source.json.
"""
from art import glass, metal, warm, window

W, S, N = 19.2, -8.95, 8.45            # half length, party wall, courtyard face
BAY = 4.55                             # pier spacing on every front
END, BACK = 40.2, -17.5                # screen wall end and courtyard side
LEDGE, SILL, ROOF, TOP = 5.75, 6.05, 6.45, 7.5
FOOT = -.6
RIM = .95

PLACE = dict(name="75 First Street", at=[-122.39776354, 37.79033681], angle=44.82,
             group="building", view=[-3, 7, 3.5, 19.45, 48, 28], detail=50,
             anchor=[0, 0, 9.5],
             replace=[[(-W, S+.1), (W, S+.1), (W, N+.4), (-W, N+.4)]])

STONE, LIGHT, GROOVE = "ddd1be", "e8decd", "a99c89"
CONCRETE, COPING = "cbc1b1", "e0d8ca"
DECK, FRAME, BAND = "9c8c80", metal("7d8589"), metal("a9b0b5")
PANES = [glass(c) for c in ("4b6263", "526a69", "45595c")]
ROOMS = [window(c) for c in ("c9a878", "b99c72")]
# Occupied shop bays: (front, bay, upper pane).
LIT = {(0, 1, 0), (0, 1, 1), (1, 2, 0), (1, 5, 0), (1, 5, 1), (1, 6, 0), (2, 1, 0)}
DOORS = {(0, 1), (1, 2), (1, 5)}


def oblong(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def block(m, x0, y0, x1, y1, z, top, paint, cap=None, bottom=False):
    m.prism(oblong(x0, y0, x1, y1), z, top, paint, cap, bottom=bottom)


def pilaster(m, wall, s):
    """Raised centre of a pier, with its slim light."""
    wall.box(s, FOOT, .95, .1, LEDGE-FOOT, LIGHT, -.05, False)
    wall.panel(s, 3.65, .2, .85, warm("8d8d86"), .03)
    if m.detail:
        for side in (-1, 1):
            wall.panel(s+side*.53, .65, .07, 4.25, GROOVE, -.07)
        wall.panel(s, 2.55, .95, .035, GROOVE, .015)
        wall.panel(s, 4.98, .95, .035, GROOVE, .015)


def notches(m, wall, stations):
    """Upright breaks in the concrete parapet above the piers."""
    if m.detail:
        for s in stations:
            for side in (-1, 1):
                wall.panel(s+side*.27, SILL, .08, TOP-SILL, GROOVE, .02)


def front(m, wall, index, piers):
    """Stone piers with recessed two-level shopfronts between them."""
    for s in piers:
        wall.box(s, FOOT, 1.8, .55, LEDGE-FOOT, STONE, -.375, False)
        pilaster(m, wall, s)
    for bay, (a, b) in enumerate(zip(piers, piers[1:])):
        s, w = (a+b)/2, b-a-1.8
        wall.box(s, 4.42, w, .4, .5, LIGHT, -.38, False)
        wall.panel(s, 4.92, w, LEDGE-4.92, CONCRETE, -.185)
        wall.panel(s, FOOT, w, .42-FOOT, FRAME, -.54)
        for level, z, h in ((0, .42, 2.14), (1, 3.06, 1.36)):
            room = (index, bay, level) in LIT
            paint = ROOMS[(bay+level) % 2] if room else PANES[(index+bay*2+level) % 3]
            wall.panel(s, z, w, h, paint, -.55)
        # A plain metal band where shop names would hang.
        wall.box(s, 2.56, w, .14, .5, BAND, -.5)
        if m.detail:
            for t in (-.38, .38):
                wall.panel(s+t*w, .42, .06, 4, FRAME, -.51)
            if (index, bay) in DOORS:
                wall.panel(s, .1, .07, 2.46, FRAME, -.5)
                wall.panel(s, 1.05, .76*w, .06, FRAME, -.49)
    notches(m, wall, piers)


def build(m):
    # Solid body behind the shopfronts and the shared ledge.
    block(m, -W+.6, S, W-.6, N-.6, FOOT, LEDGE, CONCRETE, False)
    street, walk, rear = m.wall((-W, N), (-W, S)), m.wall((W, N), (-W, N)), m.wall((W, S), (W, N))
    front(m, street, 0, [N-7.4+BAY*i for i in range(4)])
    front(m, walk, 1, [W-18.2+BAY*i for i in range(9)])
    front(m, rear, 2, [7.4-S-BAY*i for i in range(3, -1, -1)])
    # Short stone returns close the last part bay against 440 Mission Street.
    for x in (-W+.35, W-.35):
        block(m, x-.25, S, x+.25, -7.1, FOOT, LEDGE, STONE, False)

    lip = .22
    outer, inner = oblong(-W, S, W, N), oblong(-W+RIM, S+.75, W-RIM, N-RIM)
    brim = oblong(-W-lip, S, W+lip, N+lip)
    m.sides(brim, LEDGE, brim, SILL, COPING)
    m.cap(brim[::-1], LEDGE, CONCRETE)
    m.cap(brim, SILL, COPING, [outer])
    m.sides(outer, SILL, outer, TOP, CONCRETE)
    m.sides(inner[::-1], ROOF, inner[::-1], TOP, CONCRETE)
    m.cap(outer, TOP, COPING, [inner])
    m.cap(inner, ROOF, DECK)

    # The open screen wall carries the same piers and parapet up First Street.
    block(m, -W, N, BACK, END, SILL, TOP, CONCRETE, COPING)
    block(m, -W-lip, N+lip, BACK+lip, END+lip, LEDGE, SILL, COPING, bottom=True)
    west, east = m.wall((-W, END), (-W, N)), m.wall((BACK, N), (BACK, END))
    rows = [7.4+BAY*i for i in range(1, 8)]
    for y in rows:
        block(m, -W+.1, y-.9, BACK-.1, y+.9, FOOT, LEDGE, STONE, False)
        pilaster(m, west, END-y)
        pilaster(m, east, y-N)
    for y in [7.4]+rows[:-1]:
        block(m, -W+.35, y+.9, BACK-.35, y+BAY-.9, 4.42, LEDGE, LIGHT, False, True)
    notches(m, west, [END-y for y in rows])
    notches(m, east, [y-N for y in rows])

    # Two long skylights and the grouped vents and air handlers.
    for y in (3.45, -2.5):
        block(m, -12.9, y-1, 12.9, y+1, ROOF, 7.02, metal("b7b4ac"))
        block(m, -12.7, y-.5, 12.7, y+.5, 7.02, 7.17, glass("46525a"))
        if m.detail:
            for i in range(1, 17):
                m.box(-12.7+25.4*i/17, y, 7.17, .07, 1, .04, FRAME, bottom=False)
    grey, pale = metal("a5aaa9"), metal("c3c6c2")
    for x, y, w, d, top, paint in (
            (-1, .4, 1.8, 1.9, 7.75, pale), (3.2, -.7, 2.1, 1.5, 8.0, pale),
            (9.1, .1, 2.9, 1.8, 8.05, pale), (6.1, -6.35, 3.9, 2.9, 8.2, grey),
            (9.3, -5, 2.5, 1.5, 7.95, pale), (2.2, -7.4, 2.8, 1, 7.2, grey)):
        m.box(x, y, ROOF, w, d, top-ROOF, paint, bottom=False)
        if m.detail and top > 7.7:
            m.column(x, y, top, min(w, d)*.34, .06, metal("5d676b"), 12)
