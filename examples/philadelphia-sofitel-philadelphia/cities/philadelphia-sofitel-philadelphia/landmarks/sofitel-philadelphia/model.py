"""Sofitel Philadelphia at Rittenhouse Square, the former Stock Exchange.

Sansom Street is on the negative Y side and 17th Street on the positive X side.
Heights and plan lines come from USGS lidar. Window heads, mullions, the glazed
ground floor and colors are estimates. Sign panels stay blank.
"""
from art import glass, metal, pavers, warm

# Outer faces of the walls
W, E, S, N = -47.2, 47.4, -6.35, 14.05
NOTCH_X, NOTCH_Y = 42.3, 8.15  # the tower steps back at the northeast alley corner
MAIN_X, MAIN_XN, MAIN_Y = -21.9, -16.7, 8.6  # west edge of the high roof
FOOTPRINT = [(W, S), (E, S), (E, NOTCH_Y), (NOTCH_X, NOTCH_Y), (NOTCH_X, N), (W, N)]

PLACE = dict(
    name="Sofitel Philadelphia at Rittenhouse Square",
    at=[-75.1696, 39.9509],
    angle=-8.95,
    group="attraction",
    view=[2, 0, 25, 18.3, 60, -38],
    detail=60,
    replace=[[list(p) for p in FOOTPRINT]],
    lot=dict(
        # The rear wall stands on the alley line, so the paving stops there.
        ground=[(W - .1, S - 1), (E + 1, S - 1), (E + 1, NOTCH_Y + .5), (NOTCH_X + .1, NOTCH_Y + .5),
                (NOTCH_X + .1, N + .01), (W - .1, N + .01)],
        surface="plaza",
    ),
)

STONE = "cbbba3"
LEDGE = "d8cab3"
SHADE = "a8987f"
RECESS = "91836f"
SIDE = "b9aa93"
RIM = "ddd2be"
ROOF = "5b5a55"
WELL = "6d6b65"
PANE = glass("2f4355")
LOBBY = glass("2b3238")
MULLION = metal("aeb4b5")
STEEL = metal("9a9e9c")
SCREEN = metal("a4b1a6")
DARK = metal("4c5053")
FASCIA = metal("27344a")
AWNING = "2f6ea6"
LIT = ("ffd9a0", "ffcb87", "f6dfb8")

PITCH = 3.66
SILL = 11.4       # lowest window ledge
BAY = 7.03
PIERS = [3.6 + BAY * k for k in range(-7, 7)]
SX, GX = -4.95, 46.35  # window planes on Sansom and 17th Streets
NY = 13.35             # window plane on the alley
HIGH, DECK = 58.4, 57.95
LOW_DECK = 51.5


def occupied(row, bay, seed):
    """A fixed, irregular choice of lit rooms, about one in five."""
    return (row * 37 + bay * 53 + row * bay * 11 + seed * 29) % 23 < 5


def tone(row, bay):
    return warm(LIT[(row * 5 + bay * 3) % 3])


def south(m):
    left, right = PIERS[0], PIERS[-1]
    mid, width = (left + right) / 2, right - left
    for row in range(10):
        z = SILL + PITCH * row
        # Each floor has a ledge, a flat stone face and a soffit that slopes in.
        bottom = z - 1.6 if row else 5.5
        m.quad((left, -6, z), (right, -6, z), (right, SX, z), (left, SX, z), LEDGE)
        m.quad((left, -6, bottom), (right, -6, bottom), (right, -6, z), (left, -6, z), STONE)
        back = bottom - .45 if row else 5.5
        m.quad((left, SX, back), (right, SX, back), (right, -6, bottom), (left, -6, bottom), SHADE)
        head = z + PITCH - 2.05 if row < 9 else 47.9
        m.quad((left, SX - .03, z), (right, SX - .03, z), (right, SX - .03, head), (left, SX - .03, head), PANE)
        if m.detail:
            m.box(mid, SX - .07, head - .1, width, .08, .1, MULLION, top=False)
            m.box(mid, SX - .07, z, width, .08, .1, MULLION, bottom=False)
        for bay in range(13):
            x = PIERS[bay] + BAY / 2
            if m.detail:
                for dx in (-1.35, 0, 1.35):
                    m.quad(*[(x + dx + q, SX - .11, h) for q, h in
                             ((-.055, z), (.055, z), (.055, head), (-.055, head))], MULLION)
            for half in (0, 1):
                if occupied(row, bay * 2 + half, 3):
                    c = x + (1.36 if half else -1.36)
                    top = min(head, z + 1.61) - .12
                    m.quad((c - 1.1, SX - .06, z + .1), (c + 1.1, SX - .06, z + .1),
                           (c + 1.1, SX - .06, top), (c - 1.1, SX - .06, top), tone(row, bay))
    # Blank attic
    m.quad((left, SX, 47.9), (right, SX, 47.9), (right, S, 48.3), (left, S, 48.3), SHADE)
    m.quad((W, S, 48.3), (MAIN_X, S, 48.3), (MAIN_X, S, 51.8), (W, S, 51.8), STONE)
    m.quad((MAIN_X, S, 48.3), (E, S, 48.3), (E, S, HIGH), (MAIN_X, S, HIGH), STONE)
    # Full-height piers
    for i, x in enumerate(PIERS):
        half = .68
        a, b = (W, x + half) if i == 0 else (x - half, GX if i == 13 else x + half)
        m.box((a + b) / 2, (S + SX) / 2, 0, b - a, SX - S, 48.3, STONE, top=False, bottom=False)
    for bay in range(13):
        x = PIERS[bay] + BAY / 2
        # Street windows sit deep behind the piers.
        m.quad((x - 2.7, SX - .04, .45), (x + 2.7, SX - .04, .45),
               (x + 2.7, SX - .04, 5), (x - 2.7, SX - .04, 5), LOBBY)
        if bay in (3, 5, 8, 9, 11):
            m.quad((x - 2.3, SX - .08, .8), (x - .2, SX - .08, .8),
                   (x - .2, SX - .08, 3.2), (x - 2.3, SX - .08, 3.2), warm("e8b878"))
        if m.detail:
            for dx in (-1.8, -.6, .6, 1.8):
                m.quad(*[(x + dx + q, -6.03, h) for q, h in
                         ((-.13, 6.3), (.13, 6.3), (.13, 10.1), (-.13, 10.1))], RECESS)
            for dx in (-2.7, -.9, .9, 2.7):
                m.box(x + dx, SX - .09, .4, .09, .1, 4.6, MULLION, top=False, bottom=False)
            m.box(x, SX - .1, 3.4, 5.4, .1, .12, MULLION, bottom=False)
        if bay in (4, 5, 6, 8, 9, 10, 11):
            awning(m, x)


def awning(m, x):
    a, b, y0, y1 = x - 2.65, x + 2.65, -6.02, -7.6
    m.quad((a, y1, 3.35), (b, y1, 3.35), (b, y0, 4.25), (a, y0, 4.25), AWNING)
    m.quad((a, y1, 3.08), (b, y1, 3.08), (b, y1, 3.35), (a, y1, 3.35), AWNING)
    m.quad((b, y1, 3.3), (a, y1, 3.3), (a, y0, 4.2), (b, y0, 4.2), "23537d")
    m.tri((a, y0, 3.35), (a, y1, 3.35), (a, y0, 4.25), AWNING)
    m.tri((b, y1, 3.35), (b, y0, 3.35), (b, y0, 4.25), AWNING)


def band(m, out, inner, z, top, tint):
    """A chamfered stone band on 17th Street between two plan lines."""
    m.quad((*out[0], z), (*out[1], z), (*out[1], top), (*out[0], top), tint)
    m.quad((*inner[0], z), (*out[0], z), (*out[0], top), (*inner[0], top), tint)
    m.quad((*out[1], z), (*inner[1], z), (*inner[1], top), (*out[1], top), tint)


def east(m):
    out = [(E, -5.1), (E, 7.35)]
    inner = [(GX, -5.75), (GX, 8)]
    for row in range(11):
        z = SILL + PITCH * row
        bottom = z - 1.6 if row else 5.5
        band(m, out, inner, bottom, z, STONE)
        m.quad((*inner[0], z), (*out[0], z), (*out[1], z), (*inner[1], z), LEDGE)
        head = z + 1.61
        if row:
            m.quad((*inner[0], bottom - .45), (*inner[1], bottom - .45), (*out[1], bottom), (*out[0], bottom), SHADE)
        m.quad((GX + .03, -4.8, z), (GX + .03, 7.6, z), (GX + .03, 7.6, head), (GX + .03, -4.8, head), PANE)
        # The strip turns the corner for one short window at the north end.
        m.quad((GX - .1, 8.03, z), (44.6, 8.03, z), (44.6, 8.03, head), (GX - .1, 8.03, head), PANE)
        for bay in range(6):
            y = -4.8 + 12.4 * (bay + .5) / 6
            if m.detail:
                m.box(GX + .07, y - 1.03, z, .1, .11, head - z, MULLION, top=False, bottom=False)
            if occupied(row, bay, 8):
                m.quad((GX + .06, y - .88, z + .1), (GX + .06, y + .88, z + .1),
                       (GX + .06, y + .88, head - .1), (GX + .06, y - .88, head - .1), tone(row, bay))
        if m.detail:
            m.box(GX + .07, 1.4, z, .1, 12.5, .1, MULLION, bottom=False)
            m.box(GX + .07, 1.4, head - .1, .1, 12.5, .1, MULLION, top=False)
    if m.detail:
        for z in (7.1, 9.4):
            m.quad((E + .02, -5.1, z), (E + .02, 7.35, z), (E + .02, 7.35, z + .05), (E + .02, -5.1, z + .05), SHADE)
    # Blank attic above the last strip
    m.quad((GX, S, 49.6), (GX, NOTCH_Y, 49.6), (E, NOTCH_Y, 50.05), (E, S, 50.05), SHADE)
    m.quad((E, S, 50.05), (E, NOTCH_Y, 50.05), (E, NOTCH_Y, HIGH), (E, S, HIGH), STONE)
    m.tri((GX, S, 48.3), (E, S, 48.3), (E, S, 50.05), STONE)
    m.quad((E, NOTCH_Y, 49.8), (NOTCH_X, NOTCH_Y, 49.8), (NOTCH_X, NOTCH_Y, HIGH), (E, NOTCH_Y, HIGH), SIDE)
    # Solid pier beside the recessed north corner
    m.box(43.4, NOTCH_Y - .4, 0, 2.2, .8, 49.8, SIDE, top=False, bottom=False)
    x = NOTCH_X
    m.quad((x, NOTCH_Y, 0), (x, N, 0), (x, N, HIGH), (x, NOTCH_Y, HIGH), SIDE)
    for row in range(11):
        z = SILL + PITCH * row
        m.quad((x + .04, 10.2, z), (x + .04, 11.2, z), (x + .04, 11.2, z + 1.6), (x + .04, 10.2, z + 1.6), PANE)


def north(m):
    step, count = 4.48, 20
    first = -45.0
    # Continuous stone bands with deep bays between the ribs.
    for row in range(11):
        z = SILL + PITCH * row
        m.quad((NOTCH_X, N - .2, z - 1.7), (W, N - .2, z - 1.7), (W, N - .2, z), (NOTCH_X, N - .2, z), SIDE)
        m.quad((NOTCH_X, N - .2, z), (W, N - .2, z), (W, NY, z), (NOTCH_X, NY, z), LEDGE)
        m.quad((NOTCH_X, NY + .03, z), (W, NY + .03, z), (W, NY + .03, z + 1.96), (NOTCH_X, NY + .03, z + 1.96), PANE)
        for bay in range(count):
            if occupied(row, bay, 15):
                x = first + step * bay
                m.quad((x + .62, NY + .07, z + .12), (x - .62, NY + .07, z + .12),
                       (x - .62, NY + .07, z + 1.8), (x + .62, NY + .07, z + 1.8), tone(row, bay))
    m.quad((NOTCH_X, N, 0), (W, N, 0), (W, N, SILL - 1.7), (NOTCH_X, N, SILL - 1.7), SIDE)
    m.quad((NOTCH_X, N, SILL - 1.7), (W, N, SILL - 1.7), (W, N - .2, SILL - 1.7), (NOTCH_X, N - .2, SILL - 1.7), SIDE)
    edges = [W] + [first + step * i + s for i in range(count) for s in (-.75, .75)] + [NOTCH_X]
    for a, b in zip(edges[::2], edges[1::2]):
        m.box((a + b) / 2, (N + NY) / 2, SILL - 1.7, b - a, N - NY, 50 - SILL + 1.7, SIDE, top=False, bottom=False)
    top = [(NOTCH_X, HIGH), (MAIN_XN, HIGH), (W, 55.7)]
    for (a, h), b in zip(top[:1] + [(MAIN_XN, 55.7)], (MAIN_XN, W)):
        m.quad((a, N, 49.98), (b, N, 49.98), (b, N, h), (a, N, h), SIDE)
    m.quad((NOTCH_X, NY, 50), (W, NY, 50), (W, N, 50), (NOTCH_X, N, 50), SHADE)
    # Service doors on the alley
    for x, w in ((-30, 4.2), (-22, 4.2), (6, 1.4), (27, 3.4)):
        m.quad((x + w / 2, N + .04, .1), (x - w / 2, N + .04, .1),
               (x - w / 2, N + .04, 3.4), (x + w / 2, N + .04, 3.4), DARK)


def shell(m):
    # Window plane behind the south and east stonework, and the west party wall.
    m.quad((W, SX, 0), (GX, SX, 0), (GX, SX, 48.3), (W, SX, 48.3), RECESS)
    m.quad((GX, S, 5.5), (GX, NOTCH_Y, 5.5), (GX, NOTCH_Y, 49.7), (GX, S, 49.7), RECESS)
    m.quad((GX, 8, 0), (NOTCH_X, 8, 0), (NOTCH_X, 8, 49.8), (GX, 8, 49.8), RECESS)
    m.quad((W, N, 0), (W, S, 0), (W, S, 51.8), (W, N, 51.8), SIDE)
    if m.detail:
        for z in range(15, 51, 6):
            m.quad((W - .02, N, z), (W - .02, S, z), (W - .02, S, z + .06), (W - .02, N, z + .06), SHADE)
    # Glazed lobby set back below the first stone panel on 17th Street
    x = 44.4
    m.quad((x, SX, 0), (x, 8, 0), (x, 8, 5.5), (x, SX, 5.5), LOBBY)
    m.quad((x, NOTCH_Y, 5.5), (E, NOTCH_Y, 5.5), (E, S, 5.5), (x, S, 5.5), SHADE)
    for y in (-2.6, .3, 4.9):
        m.quad((x + .05, y - .85, .3), (x + .05, y + .85, .3),
               (x + .05, y + .85, 3.6), (x + .05, y - .85, 3.6), warm("f2bd7a"))
    for y in (-2.1, 4.1):
        m.column(46.7, y, 0, .32, 5.5, STEEL, 12 if m.detail else 6, cap=False)
    if m.detail:
        for i in range(8):
            m.box(x + .1, -4.7 + i * 1.78, 0, .1, .1, 5.5, MULLION, top=False, bottom=False)
        m.box(x + .1, 1.5, 3.8, .12, 12.8, .14, MULLION)


def canopies(m):
    # 17th Street: a long stone-edged slab over the pavement, hung on four rods
    m.box(51.2, .62, 5.1, 7.6, 15.25, .62, RIM, top="bfb6a5")
    m.quad((47.5, 8.15, 5.07), (54.9, 8.15, 5.07), (54.9, -6.9, 5.07), (47.5, -6.9, 5.07), "7d756a")
    for z in ((5.24,) if m.detail else ()):
        m.box(55.03, -1.2, z, .08, 11.2, .4, FASCIA)
        m.box(52.4, -7.04, z, 5, .08, .4, FASCIA)
    if not m.detail:
        m.quad((55.06, -6.8, 5.24), (55.06, 4.4, 5.24), (55.06, 4.4, 5.64), (55.06, -6.8, 5.64), FASCIA)
    for y in (-5.3, 6.6):
        for y0 in (.9, 1.7):
            m.wire((E + .1, y0, 12.05), (54.2, y, 5.75), .045, STEEL)
    m.box(E + .12, 1.3, 11.75, .3, 1.1, .5, STEEL)
    for x, y in ((49.5, -4), (49.5, 1), (49.5, 6), (53, -4), (53, 1), (53, 6)):
        if m.detail:
            m.box(x, y, 5, .34, .34, .05, warm("ffd9a0"), top=False)
    m.light(50.5, -2.5, 4.6, 6, "ffcf92")
    m.light(50.5, 4, 4.6, 6, "ffcf92")
    # Sansom Street entrance
    m.box(6.45, -8.05, 5.02, 7.8, 3.4, .53, RIM, top="bfb6a5")
    m.quad((2.6, -9.79, 5.12), (10.3, -9.79, 5.12), (10.3, -9.79, 5.44), (2.6, -9.79, 5.44), FASCIA)
    m.light(6.45, -8, 4.5, 5, "ffcf92")


def rim(m, ring, holes, z, tint=RIM):
    m.cap(ring, z, tint, holes)


def inside(m, ring, z, top, tint):
    m.sides(ring[::-1], z, ring[::-1], top, tint)


def high_roof(m):
    outer = [(MAIN_X, S), (E, S), (E, NOTCH_Y), (NOTCH_X, NOTCH_Y), (NOTCH_X, N),
             (MAIN_XN, N), (MAIN_XN, MAIN_Y), (MAIN_X, MAIN_Y)]
    deck = [(-21.5, -5.95), (30.8, -5.95), (30.8, 5.6), (39.9, 5.6), (39.9, 8.5), (41.9, 8.5),
            (41.9, 13.65), (-16.3, 13.65), (-16.3, 8.2), (-21.5, 8.2)]
    well = [(31.2, -5.8), (46.9, -5.8), (46.9, 7.7), (40.3, 7.7), (40.3, 5.2), (31.2, 5.2)]
    rim(m, outer, [deck, well], HIGH)
    m.cap(deck, DECK, ROOF)
    inside(m, deck, DECK, HIGH, SHADE)
    m.cap(well, 51.7, WELL)
    inside(m, well, 51.7, HIGH, SHADE)
    # The high block steps up above the west roof.
    m.quad((MAIN_X, MAIN_Y, LOW_DECK), (MAIN_X, S, LOW_DECK), (MAIN_X, S, HIGH), (MAIN_X, MAIN_Y, HIGH), SIDE)
    m.quad((MAIN_XN, MAIN_Y, LOW_DECK), (MAIN_X, MAIN_Y, LOW_DECK), (MAIN_X, MAIN_Y, HIGH), (MAIN_XN, MAIN_Y, HIGH), SIDE)
    m.quad((MAIN_XN, N, LOW_DECK), (MAIN_XN, MAIN_Y, LOW_DECK), (MAIN_XN, MAIN_Y, HIGH), (MAIN_XN, N, HIGH), SIDE)
    # Exhaust curb, access hatches and dish frame
    m.box(1.75, 1.35, DECK, 3.4, 3.4, 1.02, metal("c9cbc7"))
    if m.detail:
        for i in range(5):
            m.box(1.75, .05 + i * .65, 58.98, 3.1, .12, .06, DARK)
    for x, y in ((8.5, 6.6), (15.2, 6.3)):
        m.box(x, y, DECK, 3.1, 2, .27, "77766f")
    m.box(1.5, 5.3, DECK, 4.8, 1.1, .3, STEEL)
    for x, h in ((-.5, 59), (1.4, 59.4), (3.3, 59.2)):
        m.beam((x, 5.4, DECK), (x, 5.4, h - .5), .07, STEEL, 4)
        m.ellipsoid(x, 5.25, h - .35, .62, .16, .55, metal("d5d6d2"), 8 if m.detail else 5, 4 if m.detail else 2)
    if m.detail:
        for x, y in ((21, 6.6), (27.5, 6.8), (-8, 10.4), (12, -1.8), (24.5, 11)):
            m.box(x, y, DECK, .8, .8, .3, "8a887f")


def tower_plant(m):
    """Two cooling towers on a steel frame in the open 17th Street well."""
    m.box(44.9, 1, 51.7, 2.6, 12.5, 1.45, "8fa295")
    m.box(39.8, .9, 53.2, 5, 8.4, .35, DARK)
    for x in (37.6, 42):
        for y in (-3, .9, 4.8):
            m.box(x, y, 51.7, .22, .22, 1.5, STEEL, top=False, bottom=False)
    m.box(39.5, .9, 53.55, 4.4, 8.2, 3.6, metal("8b908d"))
    for y in (-1.15, 2.95):
        n = 16 if m.detail else 8
        m.column(39.5, y, 57.15, 1.6, .45, metal("a5aaa6"), n, cap="33373a")
        if m.detail:
            for dx, dy in ((1, 0), (0, 1)):
                m.box(39.5, y, 57.61, .26 + 2.7 * dx, .26 + 2.7 * dy, .05, metal("b9beba"))
    m.box(41.5, -1.1, 53.55, 1.1, 2.2, 5.35, STEEL)
    m.box(34, 4.2, 51.7, 3, 1.4, 1.42, STEEL)
    if m.detail:
        for z in (54.4, 55.2, 56):
            for x in (37.27, 41.73):
                m.box(x, .9, z, .06, 7.8, .3, DARK)


def west_roof(m):
    deck = [(W + .4, SX - .5), (MAIN_X, SX - .5), (MAIN_X, MAIN_Y), (MAIN_XN, MAIN_Y),
            (MAIN_XN, N - .4), (W + .4, N - .4)]
    m.cap(deck, LOW_DECK, ROOF)
    m.box((W + MAIN_X) / 2, -5.9, 51.4, MAIN_X - W, .9, .4, RIM, bottom=False)
    # Solid west and north parapets
    m.box(W + .2, (N - 5.6) / 2, 51.4, .4, N + 5.6, 4.5, SIDE, top=RIM, bottom=False)
    m.box((W + MAIN_XN) / 2, N - .2, 51.4, MAIN_XN - W, .38, 4.3, SIDE, top=RIM, bottom=False)
    # Metal screen above Sansom Street
    mid, width = (W + MAIN_X) / 2, MAIN_X - W
    m.box(mid, -5.5, 51.8, width, .2, 4.1, SCREEN, bottom=False)
    for x in (-46.4, -41, -32, -23.2):
        m.box(x, -5.62, 51.8, .7, .62, 4.55, STONE, top=RIM, bottom=False)
    if m.detail:
        for i in range(8):
            m.box(mid, -5.63, 52.1 + i * .47, width, .05, .1, metal("85948a"), bottom=False)
    # Elevator house, bracing, air handlers and the long duct
    m.box(-29.4, 4.45, LOW_DECK, 5, 7.3, 4.38, SIDE, top="86837a")
    m.box(-29.2, 3.2, 55.88, 1.6, 4, .95, STEEL)
    for a, b in (((-26.9, 1.2), (-22, -3.6)), ((-26.9, 7.4), (-22, -3.6)), ((-31.9, 1.2), (-41, -5.2))):
        m.beam((*a, 53), (*b, 53), .16, STEEL, 5 if m.detail else 3)
    m.box(-43.8, 3.7, LOW_DECK, 3.6, 5, 3.4, metal("a7aba8"))
    m.box(-44.3, 9.9, LOW_DECK, 2, 2.4, 2.9, metal("c0c3bf"))
    m.box(-36, 4.6, LOW_DECK, 3.2, 2.4, 1.6, metal("a7aba8"))
    m.box(-27.3, 9.6, 52.75, 20.8, 1.05, 1.02, metal("cfd2ce"))
    if m.detail:
        for x in (-36, -30, -24, -18.4):
            m.box(x, 9.6, LOW_DECK, .15, 1.2, 1.25, STEEL, top=False, bottom=False)
        for i in range(4):
            m.box(-41.97, 1.9 + i * 1.2, 52, .06, .9, 2.4, DARK)


def build(m):
    m.cap(PLACE["lot"]["ground"], .04, pavers("b9b2a5"))
    shell(m)
    south(m)
    east(m)
    north(m)
    canopies(m)
    high_roof(m)
    tower_plant(m)
    west_roof(m)
