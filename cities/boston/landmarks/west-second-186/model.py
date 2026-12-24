"""186 West Second Street, South Boston. Nine flats over a garage, built 2017.

Local X runs along the street toward the southeast, Y runs into the block.
Wall lines, bays, boxes, decks and bulkheads follow 2021 public lidar.
"""
from art import (brick, clear_glass, edges, glass, lit, metal,
                 rectangle, window)

PLACE = dict(name="186 West Second Street", at=[-71.0512135, 42.3416431], angle=-41,
             group="building", view=[1, -2, 5, 19.35, 57, 68], detail=40,
             replace=[[0, 0, 9, 9]])

SAGE = "b9c4ae"
LAP = "a3af98"
SHINGLE = brick("dcdfda")
GOLD = "dfbf88"
BASE = brick("655a5c")
CONCRETE = "a7a8a3"
TRIM = "cfd5c8"
FRAME = "25292e"
STEEL = metal("848d92")
ROOF = "5d6467"
DECK = "b3afa5"
DARK = glass("4b616d")
ROOM = window("5c6a6c")
FROST = glass("a9bab6")

F2, F3, EAVE, FIELD, RIM = 3.55, 7.0, 10.1, 10.36, 10.6

# Roof outline, counterclockwise. The small bites are real light slots.
BAYS = [(-8.6, -3.1), (5.9, 10.95)]
ROOFLINE = [(-9, -12.65), (-8.6, -12.65), (-8.6, -13.7), (-3.1, -13.7), (-3.1, -12.65),
            (5.9, -12.65), (5.9, -13.7), (10.95, -13.7), (10.95, -12.65), (11.75, -12.65), (11.75, .35),
            (11.05, .35), (11.05, 2.4), (11.75, 2.4), (11.75, 9.9), (10.85, 9.9),
            (10.85, 11.75), (2.2, 11.75),
            (2.2, 14.75), (-9, 14.75), (-9, -2.65), (-8.35, -2.65), (-8.35, -6.7), (-9, -6.7)]
EAST = [(11.75, -12.65), (11.75, .35), (11.05, .35), (11.05, 2.4),
        (11.75, 2.4), (11.75, 9.9), (10.85, 9.9), (10.85, 11.75)]
PORCH = [(8.7, 11.75), (8.7, 10.2), (4.9, 10.2), (4.9, 11.75)]
SIDE = [(-9, -2.65), (-7.5, -2.65), (-7.5, -6.7), (-9, -6.7)]
BACK = [(2.2, 11.75), (2.2, 14.75), (-9, 14.75)]


def front(a, b, depth):
    return [(a, -12.65), (a, depth), (b, depth), (b, -12.65)]


GROUND = ([(-9, -12.65), (-2.9, -12.65), (-2.9, -10.4), (1.95, -10.4), (1.95, -12),
           (5.6, -12), (5.6, -12.65)] + EAST + BACK)
SECOND = [(-9, -12.65)] + front(-2.5, 1.8, -11) + EAST + PORCH + BACK + SIDE
THIRD = [(-9, -12.65)] + front(2.35, 5.65, -11) + EAST + PORCH + BACK + SIDE

# Raised deck platforms and the four stair bulkheads beside them.
DECKS = [(-7.3, -2.5, 2, 8.6), (-7.1, -2.3, -8.7, .9), (3, 7.6, 3.5, 10.2), (2.8, 7.7, -7, 0)]
STEPS = [(-2.5, -.2, .3, 1.7), (1.4, 3, 8.6, 10.2), (.2, 2.8, -1.7, 0)]
HATCHES = [(-2, -.6, 2, 5.4), (-2.1, -.6, -4.5, -1.5), (1.4, 2.8, 5.2, 8.5), (.8, 2.2, -5.1, -2)]
UNITS = [(-1.3, 6.3), (.3, 4), (.3, 2.9), (-1.4, -5.6), (.1, -4.2), (.1, -3), (2, 4), (1.5, -6)]


def inset(ring, d):
    """Move each edge of a square-cornered outline inward by d."""
    out = []
    for i, p in enumerate(ring):
        a, b = ring[i-1], ring[(i+1) % len(ring)]
        x, y = p
        for q, r in ((a, p), (p, b)):
            if abs(q[0]-r[0]) < 1e-6:
                x += -d if r[1] > q[1] else d
            else:
                y += d if r[0] > q[0] else -d
        out.append((x, y))
    return out


def block(m, a, b, c, d, z, top, tint, cap=None, bottom=False):
    m.box((a+b)/2, (c+d)/2, z, b-a, d-c, top-z, tint, top=cap, bottom=bottom)


def opening(m, w, s, z, width, h, on, out=.04, pair=False):
    """Black framed sash. The same rooms are occupied at both scales."""
    pane = ROOM if on else DARK
    if not m.detail:
        w.panel(s, z, width, h, pane, out)
        return
    w.panel(s, z, width, h, FRAME, out)
    n = 2 if pair else 1
    for i in range(n):
        x = s+(i-(n-1)/2)*width/n
        pw = width/n-.16
        w.panel(x, z+.08, pw, h*.5-.12, pane, out+.03)
        w.panel(x, z+h*.5+.04, pw, h*.5-.12, pane, out+.03)


def slider(m, w, s, z, on):
    opening(m, w, s, z+.05, 1.7, 2.25, on, pair=True)


def guard(m, a, b, z, glazed=True):
    """Balcony or deck guard with a continuous top rail."""
    w = m.wall(a, b)
    s = w.length/2
    w.box(s, z+1.02, w.length, .06, .06, STEEL)
    if not m.detail:
        return
    n = max(1, round(w.length/1.7))
    for i in range(n+1):
        w.box(w.length*i/n, z, .05, .05, 1.02, STEEL)
    if glazed:
        w.panel(s, z+.12, w.length-.12, .82, clear_glass("b9d5d8"), 0)
    else:
        for h in (.28, .54, .8):
            w.box(s, z+h, w.length, .025, .025, STEEL)


def laps(m, ring, z, top):
    """A few widely spaced siding shadows, enough for the horizontal grain."""
    for w in m.walls(ring):
        if w.length < 1.2:
            continue
        for i in range(1, int((top-z)/.58)+1):
            y = z+i*.58
            if y < top-.1:
                w.panel(w.length/2, y, w.length, .045, LAP, .012)


def body(m):
    m.prism(GROUND, -.9, F2, SAGE, cap=DECK)
    m.prism(SECOND, F2, F3, SAGE, cap=DECK, bottom=True)
    m.prism(THIRD, F3, EAVE, SAGE, cap=False, bottom=True)
    # Edge board, low rim and membrane.
    m.prism(ROOFLINE, EAVE, RIM, TRIM, cap=False, bottom=True)
    inner = inset(ROOFLINE, .22)
    m.cap(ROOFLINE, RIM, STEEL, holes=[inner])
    m.sides(inner[::-1], FIELD, inner[::-1], RIM, STEEL)
    m.cap(inner, FIELD, ROOF)
    # Brick plinth on the street, concrete garage curb around the lot.
    for a, b in ((-9.06, -2.84), (5.54, 11.81)):
        block(m, a, b, -12.71, -12.4, -.9, 1.12, BASE, TRIM)
    block(m, -2.95, -2.84, -12.6, -10.45, -.9, 1.12, BASE, TRIM)
    for a, b, c, d in ((-9.05, -8.9, -12.4, 14.8), (11.7, 11.8, -12.4, .35), (11.7, 11.8, 2.4, 9.9),
                       (-9, 2.25, 14.7, 14.8), (2.2, 10.85, 11.7, 11.8)):
        block(m, a, b, c, d, -.9, .55, CONCRETE)
    if m.detail:
        laps(m, GROUND, .55, F2)
        laps(m, SECOND, F2, F3)
        laps(m, THIRD, F3, EAVE)
        for x, y in ((-9, 14.75), (2.2, 14.75), (11.75, -12.65), (-9, -12.65), (11.75, 9.9)):
            m.box(x, y, .55, .16, .16, EAVE-.55, TRIM, top=False, bottom=False)


def street(m):
    # Two shingled bays hang one storey above the sidewalk.
    for k, (a, b) in enumerate(BAYS):
        block(m, a, b, -13.7, -12.6, 3.48, EAVE, SHINGLE, None, True)
        w = m.wall((a, -13.7), (b, -13.7))
        for f, z in enumerate((F2, F3)):
            for i in range(3):
                opening(m, w, w.length*(i+.5)/3, z+.72, 1.02, 2.02, (k, f, i) in ((0, 0, 1), (1, 1, 0), (1, 1, 1)))
            for q in (m.wall((a, -12.65), (a, -13.7)), m.wall((b, -13.7), (b, -12.65))):
                opening(m, q, .5, z+.72, .6, 2.02, False)
    # Two warm panel boxes step diagonally across the middle.
    for a, b, z, top, c, on in ((-2.6, 2.2, 6.62, 9.85, -12.6, False), (1.9, 5.55, 3.02, 6.96, -12.0, True)):
        block(m, a, b, -13.02, c, z, top, GOLD, None, True)
        w = m.wall((a, -13.02), (b, -13.02))
        opening(m, w, w.length/2, max(z, F2)+1.02, 1.95, 1.78, on, pair=True)
        if m.detail:
            for s in (w.length*.18, w.length*.82):
                w.panel(s, z+.03, .025, top-z-.06, "b3925a", .012)
    # Open balconies take the other two quarters.
    for a, b, z in ((-2.5, 1.8, F2), (2.35, 5.65, F3)):
        slider(m, m.wall((a, -11), (b, -11)), (b-a)/2, z, z == F3)
        guard(m, (a, -12.58), (b, -12.58), z)
    # Glazed garage door and lobby below.
    w = m.wall((-2.9, -10.4), (1.95, -10.4))
    w.panel(2.42, 0, 4.2, 2.75, FRAME, .04)
    if m.detail:
        for i in range(4):
            for j in range(5):
                w.panel(.92+i*1.0, .1+j*.53, .9, .43, FROST, .08)
    else:
        w.panel(2.42, .1, 3.9, 2.55, FROST, .08)
    w = m.wall((1.95, -12), (5.6, -12))
    w.panel(1.82, .05, 3.5, 2.95, FRAME, .04)
    for s, width, pane in ((.45, .55, DARK), (1.32, .95, DARK), (2.36, .95, DARK), (3.2, .5, ROOM)):
        w.panel(s, .22, width, 1.98, pane, .08)
        w.panel(s, 2.36, width, .5, ROOM if m.detail and pane is ROOM else DARK, .08)
    m.wall((1.95, -10.4), (1.95, -12)).panel(1.05, .2, .9, 2.6, DARK, .04)
    for a, b, rooms in (((-9, -12.65), (-2.9, -12.65), (1.5, 3.05, 4.6)),
                        ((5.6, -12.65), (11.75, -12.65), (2.4, 3.7, 5))):
        w = m.wall(a, b)
        for i, s in enumerate(rooms):
            opening(m, w, s, 1.2, .92, 1.75, a[0] < 0 and i == 2)
    if m.detail:
        for x in (2.7, 4.8):
            m.column(x, -12.65, 2.98, .09, .03, lit("ffe0a8"), 8)
            m.light(x, -12.75, .15, 2.6, "ffcf8c")
        m.light(-.5, -11.6, .15, 2.4, "ffcf8c")


def flank(m, a, b, bays, occupied, small=()):
    w = m.wall(a, b)
    for f, z in enumerate((F2, F3)):
        for i, (s, width) in enumerate(bays):
            opening(m, w, s, z+.76, width, 1.88, (f, i) in occupied, pair=width > 1.3)
    for s in small:
        opening(m, w, s, 2.05, .7, .65, False)


def sides(m):
    # Counterclockwise walls put the lot on the right hand side.
    flank(m, (-9, 14.75), (-9, -2.65), ((2, .95), (4.9, 1.75), (8.4, 1.75), (11.7, .95), (15, 1.75)),
          {(0, 1), (1, 3)}, (3, 7, 11, 15))
    flank(m, (-9, -6.7), (-9, -12.65), ((1.5, .95), (4, 1.75)), {(1, 1)})
    flank(m, (11.75, -12.65), (11.75, .35), ((1.9, .95), (4.7, 1.75), (8.1, 1.75), (11.1, .95)),
          {(0, 2)}, (3.3, 6.5, 9.7))
    flank(m, (11.05, .35), (11.05, 2.4), ((1.02, .8),), {(1, 0)})
    flank(m, (11.75, 2.4), (11.75, 9.9), ((1.9, 1.75), (5.4, 1.75)), {(1, 0)}, (2, 5.4))
    flank(m, (2.2, 14.75), (-9, 14.75), ((1.8, .95), (5.6, 1.75), (9.2, 1.75)), {(0, 2)}, (2.5, 5.6, 8.7))
    flank(m, (4.9, 11.75), (2.2, 11.75), ((1.3, .95),), set())
    flank(m, (10.85, 11.75), (8.7, 11.75), ((1.1, .95),), {(0, 0)})
    for z in (F2, F3):
        slider(m, m.wall((-7.5, -2.65), (-7.5, -6.7)), 2.02, z, z == F2)
        guard(m, (-8.96, -2.7), (-8.96, -6.65), z)
        slider(m, m.wall((8.7, 10.2), (4.9, 10.2)), 1.9, z, z == F3)
        guard(m, (8.65, 11.7), (4.95, 11.7), z)


def roof(m):
    top = 10.67
    for a, b, c, d in DECKS+STEPS:
        block(m, a, b, c, d, FIELD, top, DECK)
    if m.detail:
        for a, b, c, d in DECKS:
            for i in range(1, 6):
                x = a+(b-a)*i/6
                m.quad((x-.018, c, top+.012), (x+.018, c, top+.012),
                       (x+.018, d, top+.012), (x-.018, d, top+.012), "959188")
    for a, b, c, d in DECKS:
        ring = rectangle((a+b)/2, (c+d)/2, b-a-.1, d-c-.1)
        # Leave the side toward the stair open.
        gap = 1 if a < 0 else 3
        for i, (p, q) in enumerate(edges(ring)):
            if i != gap:
                guard(m, p, q, top, False)
    for a, b, c, d in HATCHES:
        block(m, a, b, c, d, FIELD, 11.38, STEEL, "bfc3c3")
        if m.detail:
            block(m, a-.05, b+.05, c-.05, d+.05, 11.38, 11.45, "bfc3c3")
    for i, (x, y) in enumerate(UNITS):
        m.box(x, y, FIELD, .8, .72, .82, metal("c4c8c6"), top="8b9192", bottom=False)
        if m.detail:
            m.column(x, y, 11.185, .27, .02, FRAME, 10)


def build(m):
    body(m)
    street(m)
    sides(m)
    roof(m)
