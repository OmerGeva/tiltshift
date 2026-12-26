"""Dadar station, Central Railway side: the long east range and its entrance portico.

The origin is the centre of the long range. X runs along the tracks towards the
footbridge, and the taxi forecourt is on the negative Y side. The plan of the
range follows a machine-inferred footprint. The portico and heights are estimates.
"""
from art import glass, metal, pavers, rectangle, standing_seam, warm

PLACE = dict(
    name="Dadar Station (Central Railway)",
    at=[72.8435471, 19.0175572],
    angle=56.9,
    group="attraction",
    view=[5, -4, 3.5, 19.15, 57, -52],
    detail=52,
    replace=[[-52.6, -4.5, 52.1, 4.5], [21, -12.5, 45, -4.5]],
    lot=dict(ground=[[-53.4, -14], [52.2, -14], [52.2, 5.2], [-53.4, 5.2]], surface="plaza"),
)

WALL = "b9bcbe"
PIER = "8f979f"
BLUE = "64809c"
NAVY = "33485f"
PLINTH = "777b7d"
LEDGE = metal("a93f42")
ROOF = standing_seam("ad4349")
RIDGE = "94383e"
CLAD = metal("a4adb3")
TRIM = metal("668fae")
COPING = "d3d3ca"
DECK = "8a8b85"
DARK = "2b3036"
FLOOR = "93918a"
BOARD = metal("a9adab")
SIGN = "a9b0b4"
FRAME = "5b6266"
PANE = glass("2f3d49")
LAMP = warm("3b4650")
TUBE = warm("e8e8dc")
PAVE = pavers("a5a099")

WEST, EAST = -52.4, 52.0
FRONT, BACK = -4.35, 4.35
LEDGE_Z, EAVE, REAR = 3.75, 5.85, 5.65
STEP = -30.0                      # the roof drops a little west of here
P0, P1, PF = 21.5, 44.5, -12.1    # entrance portico
SOFFIT, FASCIA, NECK, TOP = 3.9, 5.45, 6.05, 7.25
BAYS = 10
PITCH = (P0 - WEST) / BAYS
LIT = {(1, 0), (4, 1), (6, 0), (7, 0), (9, 1)}
REAR_LIT = {2, 5, 6, 11}


def roof(m, a, b, ridge, start=WALL):
    """One length of the red sheet roof, with closed ends."""
    f, k, r = -4.5, 4.5, .9
    m.quad((a, f, EAVE), (b, f, EAVE), (b, r, ridge), (a, r, ridge), ROOF)
    m.quad((b, k, REAR), (a, k, REAR), (a, r, ridge), (b, r, ridge), ROOF)
    m.tri((b, f, EAVE), (b, k, REAR), (b, r, ridge), WALL)
    m.tri((a, k, REAR), (a, f, EAVE), (a, r, ridge), start)
    if m.detail:
        m.box((a + b) / 2, r, ridge - .05, b - a, .36, .14, RIDGE, bottom=False)


def wing(m):
    """The ticket and office range: blue below, pale panels above, a red ledge between."""
    m.prism(rectangle((WEST + EAST) / 2, 0, EAST - WEST, BACK - FRONT), 0, REAR, WALL, cap=False)
    m.quad((WEST, FRONT, REAR), (EAST, FRONT, REAR), (EAST, FRONT, EAVE), (WEST, FRONT, EAVE), WALL)
    roof(m, WEST - .2, STEP, 7.15)
    roof(m, STEP, EAST + .1, 7.6, RIDGE)
    w = m.wall((WEST, FRONT), (P0, FRONT))
    w.panel(w.length / 2, .75, w.length, LEDGE_Z - .75, BLUE, .03)
    w.panel(w.length / 2, 0, w.length, .75, PLINTH, .05)
    w.box(w.length / 2, LEDGE_Z, w.length, .7, .16, LEDGE, .3)
    w.box(w.length / 2, EAVE - .2, w.length, .5, .24, LEDGE, .2)
    for i in range(BAYS):
        s = PITCH * (i + .5)
        for j, side in enumerate((-1, 1)):
            at = s + side * 1.75
            if m.detail:
                w.panel(at, 1.4, 2.15, 1.75, NAVY, .05)
            w.panel(at, 1.52, 1.9, 1.5, LAMP if (i, j) in LIT else PANE, .08)
            if m.detail:
                w.panel(at, 1.52, .06, 1.5, PIER, .11)
                w.panel(at, 2.45, 1.9, .05, PIER, .11)
        # The posters above the ledge stay blank.
        w.panel(s, 4.2, 4.1, 1.25, SIGN, .06)
        if m.detail:
            w.box(s, 4.12, 4.25, .08, .07, FRAME, .06)
            w.box(s, 5.46, 4.25, .08, .07, FRAME, .06)
    for i in range(BAYS):
        w.box(PITCH * i + .15, 0, .3, .22, EAVE - .2, PIER, .08)
    if m.detail:
        for i in range(5):       # floodlights along the eave
            x = WEST + PITCH * (2 * i + 1)
            m.beam((x, FRONT - .1, EAVE), (x, FRONT - .1, EAVE + .9), .035, FRAME, 4)
            m.box(x, FRONT - .25, EAVE + .85, .45, .3, .2, FRAME)
    # Short plain length between the portico and the footbridge.
    e = m.wall((P1, FRONT), (EAST, FRONT))
    e.panel(e.length / 2, 0, e.length, 3.5, BLUE, .03)
    e.panel(e.length / 2 + .4, 0, 2.6, 2.7, DARK, .06)
    e.box(e.length / 2, EAVE - .2, e.length, .5, .24, LEDGE, .2)
    # Low roof vent, seen on the front slope.
    m.box(-9, -1.4, 6.6, 1.3, 1.1, .85, DARK, bottom=False)


def rear(m):
    """Platform side. The layout of its openings is an estimate."""
    w = m.wall((EAST, BACK), (WEST, BACK))
    w.panel(w.length / 2, 0, w.length, 1.3, BLUE, .03)
    n = 14
    for i in range(n):
        s = w.length * (i + .5) / n
        if i % 4 == 1:
            w.panel(s, 0, 3.2, 3.1, DARK, .06)
        else:
            w.panel(s, 1.5, 2.2, 1.5, LAMP if i in REAR_LIT else PANE, .06)
            if m.detail:
                w.panel(s, 1.5, .06, 1.5, PIER, .09)
                w.box(s, 1.38, 2.5, .16, .1, PIER, .06)
        if m.detail:
            w.box(w.length * i / n + .15, 0, .3, .2, REAR - .15, PIER, .07)
    w.box(w.length / 2, REAR - .2, w.length, .3, .2, LEDGE, .12)
    for a, b in (((WEST, BACK), (WEST, FRONT)), ((EAST, FRONT), (EAST, BACK))):
        g = m.wall(a, b)
        g.panel(g.length / 2, 0, g.length, 3.3, BLUE, .03)


def outline(g):
    """Portico ring, pushed out by g on the three open sides."""
    return [(P0 - g, PF - g), (P1 + g, PF - g), (P1 + g, FRONT), (P0 - g, FRONT)]


def portico(m):
    mid, width = (P0 + P1) / 2, P1 - P0
    # Fascia, dark recess and flared parapet, stacked so each face has one owner.
    m.sides(outline(0), SOFFIT, outline(.12), FASCIA, CLAD)
    m.quad(*[(x, y, SOFFIT) for x, y in outline(0)[::-1]], "c3c1b7")
    m.cap(outline(.12), FASCIA, TRIM)
    m.sides(outline(-.45), FASCIA, outline(-.45), NECK, NAVY)
    m.sides(outline(-.45), NECK, outline(.2), NECK + .2, TRIM)
    m.sides(outline(.2), NECK + .2, outline(.5), TOP, CLAD)
    # Parapet top and the sunken deck behind it.
    o, i = outline(.5), outline(.1)
    for a, b in ((0, 1), (1, 2), (3, 0)):
        m.quad((*o[a], TOP), (*o[b], TOP), (*i[b], TOP), (*i[a], TOP), COPING)
        m.quad((*i[b], TOP - .75), (*i[a], TOP - .75), (*i[a], TOP), (*i[b], TOP), COPING)
    m.cap(i, TOP - .75, DECK)
    m.quad((P0 - .5, FRONT, EAVE), (P0 - .5, FRONT, TOP), (P1 + .5, FRONT, TOP), (P1 + .5, FRONT, EAVE), WALL)
    m.quad((P0 - .5, FRONT, EAVE), (P1 + .5, FRONT, EAVE), (P1 + .5, FRONT, TOP), (P0 - .5, FRONT, TOP), WALL)
    front = m.wall((P0, PF), (P1, PF))
    front.box(width / 2, SOFFIT - .16, width + .2, .3, .2, TRIM, .05)
    for a, b in (((P0, FRONT), (P0, PF)), ((P1, PF), (P1, FRONT))):
        s = m.wall(a, b)
        s.box(s.length / 2, SOFFIT - .16, s.length, .3, .2, TRIM, .05)
    # Raised concourse and steps under cover.
    for k in range(3):
        y = -8.0 + .36 * k
        m.box(mid, (y + FRONT) / 2, .15 * k, width - .8, FRONT - y, .15, FLOOR, bottom=False)
    for x in (P0 + .5, P0 + 6.2, P0 + 12, P0 + 17.6, P1 - .5):
        m.box(x, PF + .7, 0, .55, .55, SOFFIT, BLUE, top=False, bottom=False)
        if m.detail:
            m.box(x, PF + .7, 0, .72, .72, .5, PLINTH, bottom=False)
    # Way through to the platforms, partly closed by ticket windows.
    w = m.wall((P0, FRONT), (P1, FRONT))
    w.panel(width / 2, .45, width, SOFFIT - .45, BLUE, .03)
    for i in range(5):
        s = 2.4 + i * 4.55
        w.panel(s, .45, 3.7, 2.75, DARK, .06)
        if i in (0, 3):
            w.panel(s, 1.2, 2.6, 1.1, LAMP, .09)
    # Small white cabin at the footbridge end.
    m.box(P1 - 2.3, PF + 2.1, 0, 2.7, 1.9, 2.7, "d7d8d2", bottom=False)
    c = m.wall((P1 - 3.65, PF + 1.15), (P1 - .95, PF + 1.15))
    for s in (.75, 1.95):
        c.panel(s, .1, .85, 1.95, DARK, .03)
    for x in (P0 + 3.3, P0 + 9.1, P0 + 14.8, P0 + 20.2):   # tube lights under the soffit
        m.box(x, -8.4, SOFFIT - .12, 1.5, .22, .08, TUBE)
    if m.detail:
        for x in (P0 + 3.3, P0 + 9.1, P0 + 14.8, P0 + 20.2):
            front.box(x - P0, SOFFIT + .22, .22, .2, .22, FRAME, .12)
        for z in (4.42, 4.95):
            front.panel(width / 2, z, width, .035, PIER, .115 if z > 4.6 else .075)
        for i in range(1, 12):
            m.quad(*[(P0 + width * i / 12 + d, PF - g, z) for d, g, z in
                     ((-.02, .33, NECK + .3), (.02, .33, NECK + .3), (.02, .54, TOP - .05), (-.02, .54, TOP - .05))], PIER)
    # Two blank boards on frames above the roof.
    for x in (P0 + 4.0, P0 + 8.8):
        m.box(x, -6.0, 8.0, 2.4, .12, .95, BOARD)
        for d in (-.95, .95):
            m.beam((x + d, -5.9, TOP - .75), (x + d, -5.9, 8.4), .05, FRAME, 4)


def build(m):
    # A thin apron that fades into the forecourt on the live map.
    m.cap(PLACE["lot"]["ground"], .03, PAVE)
    wing(m)
    rear(m)
    portico(m)
