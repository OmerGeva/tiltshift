"""St Stanislaus High School, Bandra West, Mumbai.

A long gabled wing over an open arcade, with a taller block at its west end
and a cross wing that runs north to St Peter's Church. +X follows the long
wing, about 7.9 degrees south of east. The playground is on the +Y side.
The plan is approximate. All heights are estimates from public photographs.
"""
from art import clay, glass, metal, shingle, warm

# Plan, from one machine-inferred outline
WEST, STEP, EAST = -28.2, -9.95, 48.65      # long wing, and where its roof drops
SOUTH, NORTH = -11.7, 1.4
CW, CE, CN = -36.1, -20.3, 23.7             # cross wing. The church starts beyond CN
BAY = (EAST - CE) / 20                      # 17 low bays and 3 tall ones

# Estimated levels
PLINTH, AWNING, GALLERY, UPPER, EAVE, HIGH = .45, 3.0, 5.1, 8.5, 12.4, 15.5
LOW_RIDGE, RIDGE = 16.2, 18.9
MID = (SOUTH + NORTH) / 2

PLACE = dict(
    name="St Stanislaus High School",
    at=[72.82973121, 19.05431308],
    angle=-7.9,
    view=[6, 2, 7, 18.75, 60, 216],
    detail=70,
    replace=[[[WEST, SOUTH], [EAST, SOUTH], [EAST, NORTH], [CE, NORTH],
              [CE, CN], [CW, CN], [CW, NORTH], [WEST, NORTH]]],
    lot=dict(surface="plaza",
             ground=[[-29.4, -18.5], [49.9, -18.5], [49.9, 2.9], [-19.1, 2.9],
                     [-19.1, 24], [-37.3, 24], [-37.3, .2], [-29.4, .2]]),
)

CREAM = "ecd59c"
PALE = "e9dcc4"
PINK = "d3a08c"
GREEN = "2f6243"
RED = "8c3830"
GOLD = "d9ae57"
LATTICE = "e8dfc4"
SHADOW = "3b3a35"
STONE = "a39482"
SHEET = shingle("8a786d")
TILE = clay("9c5a4a")
AWN = "b08f86"
DARK = glass("33413f")
LAMP = warm("4d5148")


def occupied(floor, i, face):
    mix = (i * 37 + floor * 101 + face * 53 + 375) * 2654435761 & 0xffffffff
    return (mix >> 13) % 6 == 0


def frame(w, s, z, width, height, tint, r=.09, out=.05):
    """A flat border made from four strips."""
    w.panel(s, z, width, r, tint, out)
    w.panel(s, z + height - r, width, r, tint, out)
    for side in (-1, 1):
        w.panel(s + side * (width - r) / 2, z + r, r, height - 2 * r, tint, out)


def opening(m, w, s, z, width, height, floor, i, face, rail=False):
    """One window. The same panes stay lit at both detail levels."""
    w.panel(s, z, width, height, LAMP if occupied(floor, i, face) else DARK, .05)
    if m.detail:
        frame(w, s, z - .08, width + .2, height + .16, GREEN, .11, .09)
        w.panel(s, z, .09, height, GREEN, .085)
        if rail:
            w.panel(s, z, width, .72, LATTICE, .12)
            for k in (-1, 0, 1):
                w.panel(s + k * width * .3, z + .12, .1, .48, SHADOW, .14)


def screen(m, w, s, z, width, height):
    """A pierced ventilation panel."""
    w.panel(s, z, width, height, GOLD, .06)
    if m.detail:
        for k in range(3):
            w.panel(s + (k - 1) * width * .3, z + .1, width * .2, height - .2,
                    "8a6a35", .08)


def balustrade(m, w, s, z, width):
    w.box(s, z, width, .12, .95, LATTICE, out=-.06)
    w.panel(s, z + .87, width, .13, GREEN, .04)
    if m.detail:
        n = 7
        for k in range(n):
            w.panel(s + width * ((k + .5) / n - .5), z + .2, width / n * .5, .5,
                    "8e8468", .03)


def classroom(m, w, s, floor, i, z=UPPER):
    """Tall cream bay: pierced panel, green bracket lines, window and rail."""
    screen(m, w, s, z + .32, 1.2, .5)
    if m.detail:
        w.panel(s, z + 1.02, 2.1, .1, GREEN, .05)
        for side in (-1, 1):
            w.panel(s + side * 1.0, z + .3, .1, .72, GREEN, .05)
        w.panel(s, z + 1.28, 1.9, .1, GREEN, .05)
    opening(m, w, s, z + 1.5, 1.25, 2.05, floor, i, 0, rail=True)


def arcade_front(m):
    """The playground side of the long wing, seen from the north."""
    w = m.wall((EAST, NORTH), (CE, NORTH))
    span = EAST - CE
    mid = span / 2
    back = 3.0
    # Open ground floor under a red band, with stone steps
    w.box(mid, 0, span, 1.5, .24, STONE, out=.15)
    w.box(mid, 0, span, back + .3, PLINTH, STONE, out=-back / 2 - .1)
    m.quad(w.pt(0, PLINTH, -back), w.pt(span, PLINTH, -back),
           w.pt(span, GALLERY, -back), w.pt(0, GALLERY, -back), "4a4336")
    w.box(mid, AWNING + .25, span, .3, GALLERY - AWNING - .25, RED, out=-.95)
    m.quad(w.pt(0, AWNING, .2), w.pt(span, AWNING, .2),
           w.pt(span, AWNING + .5, -.8), w.pt(0, AWNING + .5, -.8), AWN)
    m.quad(w.pt(span, AWNING - .02, .2), w.pt(0, AWNING - .02, .2),
           w.pt(0, AWNING + .48, -.8), w.pt(span, AWNING + .48, -.8), SHADOW)
    # Verandah floor and the recessed first-floor wall
    w.box(mid, GALLERY, span, 1.9, .26, GREEN, out=-.92)
    m.quad(w.pt(0, GALLERY + .26, -1.8), w.pt(span, GALLERY + .26, -1.8),
           w.pt(span, UPPER, -1.8), w.pt(0, UPPER, -1.8), CREAM)
    m.quad(w.pt(span, UPPER, 0), w.pt(0, UPPER, 0),
           w.pt(0, UPPER, -1.8), w.pt(span, UPPER, -1.8), "b9a679")
    for i in range(21):
        s = min(max(i * BAY, .2), span - .2)
        w.box(s, PLINTH, .52, .52, 2.75, GREEN, out=-.62)
        w.box(s, PLINTH, .6, .6, .8, RED, out=-.62)
        w.box(s, GALLERY + .2, .24, .24, UPPER - GALLERY - .2, GREEN, out=-.14)
    inner = m.wall(w.xy(0, -1.8), w.xy(span, -1.8))
    red = m.wall(w.xy(0, -.8), w.xy(span, -.8))
    for i in range(20):
        s = (i + .5) * BAY
        screen(m, red, s, AWNING + .95, 1.15, .72)
        balustrade(m, w, s, GALLERY + .26, BAY - .24)
        inner.panel(s, GALLERY + .3, 1.15, 2.5,
                    LAMP if occupied(1, i, 0) else DARK, .04)
        if m.detail:
            frame(inner, s, GALLERY + .3, 1.35, 2.6, GREEN, .12, .07)
            inner.panel(s, GALLERY + .3, 1.15, 1.05, "6d7a5c", .06)
        classroom(m, w, s, 2, i)
    # Green posts and bands on the upper wall
    for i in range(21):
        w.panel(min(max(i * BAY, .08), span - .08), UPPER, .15, EAVE - UPPER, GREEN, .055)
    w.box(mid, UPPER - .12, span, .22, .3, GREEN, out=.04)
    # The tall west bays carry an open top gallery
    left = EAST - STEP
    length = span - left
    w.box(left + length / 2, EAVE - .1, length, .24, .26, GREEN, out=.05)
    for i in range(17, 20):
        s = (i + .5) * BAY
        balustrade(m, w, s, EAVE + .16, BAY - .24)
        w.panel(s, EAVE + 1.25, BAY - .5, 1.5, DARK, .05)
        if i == 18:
            w.panel(s + .72, EAVE + 1.3, 1.3, 1.4, LAMP, .065)
        w.panel((i + 1) * BAY - .1, EAVE, .18, HIGH - EAVE, GREEN, .09)
        if m.detail:
            w.panel(s, EAVE + 1.25, .1, 1.5, GREEN, .08)


def side_openings(m):
    """South and west faces. No clear public view, so a plain repeat."""
    south = m.wall((WEST, SOUTH), (EAST, SOUTH))
    n = 22
    step = south.length / n
    for i in range(n):
        s = (i + .5) * step
        for floor, z, h in ((0, 1.4, 1.7), (1, GALLERY + 1, 1.8), (2, UPPER + 1.3, 1.9)):
            opening(m, south, s, z, 1.3, h, floor, i, 1)
        if s < STEP - WEST:
            opening(m, south, s, EAVE + 1, 1.3, 1.5, 3, i, 1)
        if i:
            south.panel(i * step, GALLERY, .14, EAVE - GALLERY, GREEN, .05)
    for z in (GALLERY, UPPER):
        south.panel(south.length / 2, z - .12, south.length, .24, GREEN, .06)
    west = m.wall((CW, CN), (CW, NORTH))
    for i in range(6):
        s = (i + .5) * west.length / 6
        for floor, z in enumerate((1.4, 5.4, 9.3, 12.9)):
            opening(m, west, s, z, 1.3, 1.6, floor, i, 2)
    for z in (4.2, 8.2, EAVE):
        west.panel(west.length / 2, z - .1, west.length, .2, GREEN, .06)


def east_gable(m):
    """The gable that faces the hockey ground, split by a green post."""
    depth = NORTH - SOUTH
    w = m.wall((EAST, SOUTH), (EAST, NORTH))
    c = depth / 2
    w.panel(c - 1.5, 0, depth - 3, AWNING + 1.9, RED, .03)
    w.box(c, GALLERY - .1, depth, .3, .3, GREEN, out=.06)
    w.box(c, UPPER - .12, depth, .3, .3, GREEN, out=.06)
    w.panel(c, UPPER, .16, LOW_RIDGE - UPPER - .6, GREEN, .05)
    for s in (.1, c - 3.3, c, c + 3.3, depth - .1):
        w.panel(s, GALLERY, .16, UPPER - GALLERY, GREEN, .05)
    for s in (.1, depth - .1):
        w.panel(s, UPPER, .16, EAVE - UPPER, GREEN, .05)
    for i, s in enumerate((c - 4.9, c - 1.7, c + 1.7, c + 4.9)):
        opening(m, w, s, GALLERY + 1.1, 1.3, 1.6, 1, i, 3)
    for i, s in enumerate((c - 2.7, c + 2.7)):
        screen(m, w, s, UPPER + .3, 1.3, .5)
        if m.detail:
            w.panel(s, UPPER + 1.05, 2.4, .1, GREEN, .05)
            w.panel(s, UPPER + 1.35, 2.4, .1, GREEN, .05)
        opening(m, w, s, UPPER + 2.3, 1.2, 1.9, 2, i, 3)
        opening(m, w, c + (s - c) * .37, UPPER + 5.0, .95, 1.1, 3, i, 3)


def cross_front(m):
    """The courtyard face of the cross wing beside the church."""
    w = m.wall((CE, NORTH), (CE, CN))
    n = 6
    step = w.length / n
    mid = w.length / 2
    w.panel(mid, 0, w.length, 4.0, PINK, .02)
    for z in (4.1, 8.2, EAVE):
        w.box(mid, z - .12, w.length, .26, .26, GREEN if z > 5 else PALE, out=.05)
    for i in range(n):
        s = (i + .5) * step
        opening(m, w, s, 1.3, 1.3, 1.7, 0, i, 4)
        opening(m, w, s, 5.2, 1.3, 1.9, 1, i, 4)
        opening(m, w, s, 9.2, 1.7, 2.1, 2, i, 4)
        balustrade(m, w, s, EAVE + .16, step - .2)
        w.panel(s, EAVE + 1.25, step - .55, 1.5, DARK, .05)
        if i in (1, 4):
            w.panel(s + .75, EAVE + 1.3, 1.35, 1.4, LAMP, .065)
        if i:
            w.panel(i * step, 0, .16, EAVE, GREEN, .055)
        w.panel(i * step + .1, EAVE, .18, HIGH - EAVE, GREEN, .09)


def shell(m):
    # Long wing above the arcade, then its solid rear rooms
    low = [(STEP, SOUTH), (EAST, SOUTH), (EAST, NORTH), (STEP, NORTH)]
    tall = [(WEST, SOUTH), (STEP, SOUTH), (STEP, NORTH), (WEST, NORTH)]
    m.prism([(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH - 3), (WEST, NORTH - 3)],
            0, UPPER, CREAM, cap=False)
    m.prism(low, UPPER, EAVE, CREAM, cap=False)
    m.prism(tall, UPPER, HIGH, CREAM, cap=False)
    # End cheek of the arcade and verandah on the hockey-ground side
    m.box(EAST - .15, NORTH - 1.5, GALLERY, .3, 3, UPPER - GALLERY, CREAM)
    # Cross wing, from the back of the long wing to the church
    m.prism([(CW, NORTH), (CE, NORTH), (CE, CN), (CW, CN)], 0, HIGH, PALE, cap=False)
    m.box((WEST + CE) / 2, NORTH - 1.5, 0, CE - WEST, 3, UPPER, CREAM, top=False)


def roofs(m):
    o, h = .6, (NORTH - SOUTH) / 2
    # Low wing: weathered sheet with a row of small vents
    drop = (LOW_RIDGE - EAVE) / h * o
    a, b = STEP, EAST + .45
    m.quad((a, SOUTH - o, EAVE - drop), (b, SOUTH - o, EAVE - drop),
           (b, MID, LOW_RIDGE), (a, MID, LOW_RIDGE), SHEET)
    m.quad((b, NORTH + o, EAVE - drop), (a, NORTH + o, EAVE - drop),
           (a, MID, LOW_RIDGE), (b, MID, LOW_RIDGE), SHEET)
    m.tri((EAST, SOUTH, EAVE), (EAST, NORTH, EAVE), (EAST, MID, LOW_RIDGE), CREAM)
    for y in (SOUTH - o, NORTH + o):
        m.box((a + b) / 2, y, EAVE - drop - .16, b - a, .12, .2, GREEN)
        m.beam((b, y, EAVE - drop), (b, MID, LOW_RIDGE), .13, GREEN, 4)
        # Undersides, so the eaves stay closed from the ground
        inner = SOUTH if y < MID else NORTH
        p = [(a, y, EAVE - drop - .1), (b, y, EAVE - drop - .1),
             (b, inner, EAVE - drop - .1), (a, inner, EAVE - drop - .1)]
        m.quad(*(p[::-1] if y < MID else p), GREEN)
    m.beam((a, MID, LOW_RIDGE), (b, MID, LOW_RIDGE), .14, "766860", 4)
    for k in range(7):
        x = STEP + 5 + k * 8.2
        for side in (-1, 1):
            y = MID + side * h * .55
            m.box(x, y, EAVE + (LOW_RIDGE - EAVE) * .45 - .1, .5, .5, .5, "6c5f57")

    # Tall block and cross wing share one ridge height and meet in a valley
    half = (CE - CW) / 2
    cx = (CW + CE) / 2
    q = o * half / h
    fall = (RIDGE - HIGH) / h * o
    z = HIGH - fall
    e = STEP + .45
    m.quad((WEST - .4, SOUTH - o, z), (e, SOUTH - o, z), (e, MID, RIDGE),
           (WEST - .4, MID, RIDGE), TILE)
    m.quad((e, NORTH + o, z), (CE + q, NORTH + o, z), (cx, MID, RIDGE), (e, MID, RIDGE), TILE)
    m.quad((CE + q, NORTH + o, z), (CE + q, CN, z), (cx, CN, RIDGE), (cx, MID, RIDGE), TILE)
    m.quad((CW - q, CN, z), (CW - q, NORTH - .4, z), (cx, NORTH - .4, RIDGE), (cx, CN, RIDGE), TILE)
    # Gables: the big one over the low roof, the church end and the south-west corner
    m.tri((STEP, SOUTH, HIGH), (STEP, NORTH, HIGH), (STEP, MID, RIDGE), CREAM)
    m.tri((CE, CN, HIGH), (CW, CN, HIGH), (cx, CN, RIDGE), PALE)
    m.tri((CW, NORTH, HIGH), (cx, NORTH, HIGH), (cx, NORTH, RIDGE), PALE)
    m.quad((WEST, NORTH, HIGH), (WEST, SOUTH, HIGH), (WEST, MID, RIDGE), (WEST, NORTH, RIDGE), CREAM)
    for y in (SOUTH - o, NORTH + o):
        m.beam((e, y, z), (e, MID, RIDGE), .14, GREEN, 4)
    m.box((WEST + e) / 2, SOUTH - o, z - .16, e - WEST, .12, .2, GREEN)
    m.box((CE + q + e) / 2, NORTH + o, z - .16, e - CE - q, .12, .2, GREEN)
    m.box(CE + q, (NORTH + o + CN) / 2, z - .16, .12, CN - NORTH - o, .2, GREEN)
    m.box(CW - q, (NORTH + CN) / 2, z - .16, .12, CN - NORTH, .2, GREEN)
    m.beam((e, MID, RIDGE), (cx, MID, RIDGE), .15, "85493d", 4)
    m.beam((cx, MID, RIDGE), (cx, CN, RIDGE), .15, "85493d", 4)
    w = m.wall((STEP, SOUTH), (STEP, NORTH))
    for i, s in enumerate((h - 1.7, h + 1.7)):
        opening(m, w, s, HIGH - .1, 1.0, 1.1, 3, i, 5)
    for s in (h - 5.3, h + 5.3):
        opening(m, w, s, HIGH - 1.6, .9, 1.1, 3, 1, 5)
    # Flat-topped stair or tank room behind the tall gable
    m.box(-23.4, SOUTH + 2.4, HIGH, 5.2, 4.2, 2.7, PALE)
    m.box(-23.4, SOUTH + 2.4, HIGH + 2.7, 5.5, 4.5, .18, STONE)


def build(m):
    shell(m)
    arcade_front(m)
    side_openings(m)
    east_gable(m)
    cross_front(m)
    roofs(m)
    for i in (3, 9, 15):
        m.light(EAST - (i + .5) * BAY, NORTH - 1.6, 2.7, 3.2, "ffc98a")
    # Palms stand behind the long wing in the photographs. Spots are estimates.
    for x, y, h in ((-4, -15.6, 17), (3, -16.4, 19), (17, -15.4, 18), (24, -16.2, 16), (41, -15.8, 18)):
        m.tree(x, y, 0, h, "palm")
