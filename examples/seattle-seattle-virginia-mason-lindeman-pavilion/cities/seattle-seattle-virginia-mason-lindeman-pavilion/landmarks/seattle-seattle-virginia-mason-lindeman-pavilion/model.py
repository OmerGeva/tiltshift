"""Virginia Mason Lindeman Pavilion, 1201 Terry Avenue, Seattle, 1988.

Seneca Street is on the negative Y side and Terry Avenue on the positive X
side. Zero is the garden terrace on the west side, 85.7 m NAVD88. The plan,
roof levels, loggia and rooftop plant follow the 2021 federal lidar.
"""
from math import dist

from art import along, ashlar, brick, clay, glass, leaf, masonry, metal, pavers, rectangle, warm, window

PLACE = dict(
    name="Virginia Mason Lindeman Pavilion",
    at=[-122.3280825, 47.6104044],
    angle=31.4,
    group="attraction",
    view=[-2, -3, 17, 18.35, 60, 12],
    detail=60,
    replace=[[[-14.2, -20.8], [15.2, -20.8], [15.2, -17.9], [17.7, -17.9],
              [17.7, 20.8], [-17.7, 20.8], [-17.7, -17.9], [-14.2, -17.9]]],
    lot=dict(ground=[[-28.4, -21.7], [18.6, -21.7], [18.6, 21.1], [-18.4, 21.1],
                     [-18.4, 9.4], [-28.4, 9.4]], surface="plaza"),
)

WALL = brick("b9a48c")
PIER = brick("ad9880")
JOINT = "94816b"
CAST = ashlar("d9d0c0")
TRIM = "e6dfd1"
ROOF = "aaa79f"
PLANT = metal("aab3a4")                # pale green penthouse cladding
PLANT_TOP = "b9c0b0"
DUCT = metal("c9cdce")
GRILLE = "5b5349"
PANES = [glass("4f8a8e"), glass("457c83"), glass("5a9396")]
LOBBY = glass("3f7674")
NIGHT = [warm("4f8a8e"), window("4f8a8e")]
FRAME = metal("cfd3cd")
DARK = "3d3a36"

W, E, S, N = -17.7, 17.7, -20.8, 20.8
NOTCH = -17.9
PLAN = [(-14.2, S), (15.2, S), (15.2, NOTCH), (E, NOTCH), (E, N), (W, N), (W, NOTCH), (-14.2, NOTCH)]
LOW0, LOW1 = 6.3, 7.3                  # cast band over the street floor
MID0, MID1 = 11.5, 12.3                # cast band over the second floor
RISE = 3.64                            # five similar clinic floors
TOP0, TOP1 = 30.4, 31.2                # cast band below the top floor
BEAM, DECK, RIM = 35.6, 36.4, 37.2     # top floor lintel, roof and parapet
LOG0, LOG1, LOGX = -13.3, 3.4, -13.0   # the open loggia on the west side
DEEP = .95                             # reveal of the west window grid


def grow(ring, d):
    """Offset a right-angled outline outward by d."""
    out = []
    for i, (x, y) in enumerate(ring):
        (a, b), (c, e) = ring[i - 1], ring[(i + 1) % len(ring)]
        nx = ny = 0
        for (p, q), (r, s) in (((a, b), (x, y)), ((x, y), (c, e))):
            if abs(r - p) > abs(s - q):
                ny = -1 if r > p else 1
            else:
                nx = 1 if s > q else -1
        out.append((x + nx * d, y + ny * d))
    return out


def band(m, ring, z0, z1, d, tint):
    m.prism(grow(ring, d), z0, z1, tint, bottom=True)


def occupied(side, floor, bay):
    """The same scattered rooms stay on at both levels of detail."""
    k = (side * 53 + floor * 37 + bay * 71 + floor * bay * 13 + side * bay * 7) % 23
    return k in (1, 6, 11, 17)


def pane(side, floor, bay):
    if occupied(side, floor, bay):
        return NIGHT[(side + floor + bay) % 2]
    return PANES[(side + 2 * floor + bay) % 3]


def grid(m, w, s, z, width, h, across, up, out, t=.07):
    if m.detail:
        for i in range(1, across):
            w.panel(s - width / 2 + width * i / across, z, t, h, FRAME, out)
        for j in range(1, up):
            w.panel(s, z + h * j / up - t / 2, width, t, FRAME, out + .01)


def single(m, w, s, z, tint):
    """A square clinic window with a pale cast head and sill."""
    if m.detail:
        w.panel(s, z - .1, 1.66, 2.1, TRIM, .04)
        w.box(s, z + 1.92, 1.95, .24, .22, CAST, .1)
        w.box(s, z - .22, 1.85, .24, .18, CAST, .1)
    w.panel(s, z, 1.5, 1.9, tint, .08)


def double(m, w, s, z, side, floor, bay):
    if m.detail:
        w.panel(s, z - .15, 4.1, 2.35, PIER, .035)
    for i, c in enumerate((-.98, .98)):
        w.panel(s + c, z, 1.65, 1.95, pane(side, floor, bay + i), .08)


def grille(m, w, s, z, width, h):
    """Nested square lattice in a dark opening."""
    if not m.detail:
        w.panel(s, z, width, h, "857b6e", .05)
        return
    w.panel(s, z, width, h, GRILLE, .04)
    t = .075
    w.panel(s, z, t * 1.4, h, TRIM, .075)
    w.panel(s, z + h / 2 - t * .7, width, t * 1.4, TRIM, .08)
    for x in (-1, 1):
        w.panel(s + x * (width / 2 - t / 2), z, t, h, TRIM, .075)
        for k in (.17, .33):
            w.panel(s + x * width * k, z + h * (.5 - k), t, h * 2 * k, TRIM, .075)
    for y in (0, h - t):
        w.panel(s, z + y, width, t, TRIM, .08)
    for k in (.17, .33):
        for y in (.5 - k, .5 + k):
            w.panel(s, z + h * y - t / 2, width * 2 * k, t, TRIM, .08)


def spandrel(m, w, s, width):
    """Pale cast block that stands on the lower band under each window."""
    if m.detail:
        w.box(s, 7.3, width, .22, 1.05, CAST, .06)
    else:
        w.panel(s, 7.3, width, 1.05, CAST, .1)


def street_face(m, w, side, bays):
    """Seneca and Terry share one order: street floor, belt, five floors, attic."""
    for n, (kind, s, width) in enumerate(bays):
        # Street floor, glazed between brick piers.
        if kind == "service":
            if m.detail:
                w.panel(s - .9, .1, 2.0, 3.6, "8d7a65", .04)
                w.panel(s + 1.3, .1, 1.1, 2.5, "8c9294", .05)
        else:
            gw = width - 1.0
            w.panel(s, .5, gw, 5.2, LOBBY, .06)
            if (n * 5 + side) % 4 == 0:
                w.panel(s, .5, gw, 2.6, NIGHT[0], .075)
            grid(m, w, s, .5, gw, 5.2, 4 if width > 4 else 3, 4, .09)
            if kind == "door":
                w.box(s, 3.05, gw + .5, 1.3, .22, CAST, .65)
                if m.detail:
                    for c in (-.75, .75):
                        w.panel(s + c, .1, 1.4, 2.7, glass("2f5b5c"), .13)
                        w.panel(s + c * .12, 1.0, .05, .8, FRAME, .16)
        # Second floor, with cast spandrels standing on the lower band.
        if kind == "single":
            w.panel(s, 8.55, 1.6, 2.45, pane(side, 0, n), .08)
            spandrel(m, w, s, 2.3)
        else:
            for i, c in enumerate((-.98, .98)):
                w.panel(s + c, 8.55, 1.65, 2.45, pane(side, 0, n + 9 + i), .08)
            spandrel(m, w, s, 4.3)
        # Five clinic floors.
        for f in range(5):
            z = MID1 + f * RISE + .9
            if kind == "single":
                single(m, w, s, z, pane(side, f + 1, n))
            else:
                double(m, w, s, z, side, f + 1, n * 2)
            if m.detail and kind == "single" and f:
                w.panel(s, MID1 + f * RISE - .1, width - .15, .1, JOINT, .03)
        # Attic windows sit behind the line of the brick piers.
        gw = 2.15 if kind == "single" else 4.0
        w.panel(s, TOP1 + .15, gw, BEAM - TOP1 - .15, PANES[n % 3], -.42)
        if occupied(side, 6, n):
            w.panel(s - gw / (3 if gw > 3 else 4), TOP1 + .15, gw / (3 if gw > 3 else 2), 2.85, NIGHT[n % 2], -.40)
        grid(m, w, s, TOP1 + .15, gw, BEAM - TOP1 - .15, 2 if kind == "single" else 3, 3, -.38, .08)
    # Joints and attic piers fall between the bays.
    ends = [(s - width / 2, s + width / 2) for _, s, width in bays]
    if m.detail:
        for (kind, s, width), (a, b) in zip(bays, ends):
            for c in (a, b):
                w.panel(c, MID1, .1, TOP0 - MID1, JOINT, .034)
    solids = [0]
    for kind, s, width in bays:
        gw = 2.15 if kind == "single" else 4.0
        solids += [s - gw / 2, s + gw / 2]
    solids += [w.length]
    for a, b in zip(solids[::2], solids[1::2]):
        w.box((a + b) / 2, TOP1, b - a, .5, BEAM - TOP1, PIER, -.25)


def row(kinds, start):
    out, s = [], start
    for kind, width in kinds:
        out.append((kind, s + width / 2, width))
        s += width
    return out


def west_face(m, w):
    """s runs south from the north corner. The window grid is deeply recessed."""
    def s(y):
        return N - y
    # North return, simplified: a regular grid of the same clinic windows.
    for f in range(-1, 5):
        z = MID1 + f * RISE + .9 if f >= 0 else 8.6
        for n, y in enumerate((18.9, 15.8, 12.7, 9.6)):
            single(m, w, s(y), z, pane(3, f + 1, n))
        for n, y in enumerate((5.75, -15.6)):
            single(m, w, s(y), z, pane(4, f + 1, n * 5))
    # Two service bays where the drive from Seneca Street enters the building.
    for y in (16.4, 12.2):
        w.panel(s(y), .1, 3.4, 4.0, DARK, .05)
        if m.detail:
            w.box(s(y), 4.1, 3.9, .3, .3, CAST, .1)
            for k in range(1, 6):
                w.panel(s(y), 1.6 + .42 * k, 3.4, .05, "6d6a64", .07)
    # Terrace front: brick piers, tall glazing and a lattice between two tiers.
    bay = (LOG1 - LOG0) / 6
    for i in range(8):
        y = LOG1 + bay * 1.5 - (i + .5) * (LOG1 + bay * 1.5 - NOTCH - .5) / 8
        gw = 2.2
        w.panel(s(y), .3, gw, 3.0, NIGHT[0] if i in (2, 5) else LOBBY, .05)
        w.panel(s(y), 3.95, gw, 2.0, LOBBY, .05)
        w.panel(s(y), 3.3, gw, .65, GRILLE, .05)
        if m.detail:
            grid(m, w, s(y), .3, gw, 5.65, 3, 1, .08)
            for k in range(6):
                w.panel(s(y) - gw / 2 + gw * (k + .5) / 6, 3.4, .2, .45, "b9b2a5", .08)
                w.panel(s(y) - gw / 2 + gw * (k + .5) / 6, 3.49, .1, .27, GRILLE, .10)
            w.panel(s(y), 1.0, gw, .07, FRAME, .09)
    # Second floor glazing below the grid.
    for i in range(6):
        y = LOG1 - (i + .5) * bay
        w.panel(s(y), 8.4, 1.8, 2.5, pane(5, 0, i), .08)
        spandrel(m, w, s(y), 2.2)
    # Five floors of reveals, with a pale cross in the front plane.
    mid = s((LOG0 + LOG1) / 2)
    for i in range(7):
        y = LOG1 - i * bay
        w.box(s(y), MID1, .34, DEEP, TOP0 - MID1, WALL, -DEEP / 2 + .02)
    for f in range(5):
        z = MID1 + f * RISE
        w.box(mid, z, LOG1 - LOG0, DEEP, .42, WALL, -DEEP / 2)
        w.box(mid, z + 2.72, LOG1 - LOG0, .2, .15, TRIM, -.12)
        for i in range(6):
            y = LOG1 - (i + .5) * bay
            w.panel(s(y), z + .75, 2.1, 1.95, pane(5, f + 1, i), -DEEP + .06)
            if i in (2, 3):
                w.panel(s(y), z + 2.87, bay - .34, RISE - 2.87, GRILLE, -.1)
                if m.detail:
                    for k in range(7):
                        w.panel(s(y) - 1.05 + .35 * k, z + 2.93, .2, .62, "cbc3b4", -.07)
                        w.panel(s(y) - 1.05 + .35 * k, z + 3.13, .11, .2, GRILLE, -.05)
    for i in range(6):
        w.box(s(LOG1 - (i + .5) * bay), MID1, .15, .18, TOP0 - MID1, TRIM, -.11)
    # Loggia piers and the rooms behind them.
    for i in range(7):
        w.box(s(LOG1 - i * bay), TOP1, .5, .8, BEAM - TOP1, PIER, -.4)
    back = m.wall((LOGX, LOG1), (LOGX, LOG0))
    for i in range(6):
        back.panel((i + .5) * bay, TOP1, 2.1, 2.5, pane(6, 6, i), .06)
        grid(m, back, (i + .5) * bay, TOP1, 2.1, 2.5, 2, 1, .09)
    # Tall corner windows at each end of the loggia.
    for n, y in enumerate((5.75, -15.6)):
        w.panel(s(y), TOP1 + .1, 2.7, 4.1, pane(6, 7, n), .06)
        grid(m, w, s(y), TOP1 + .1, 2.7, 4.1, 3, 3, .09, .09)


def pipe(m, path, r, n):
    """Round duct. Each run passes a little beyond its bend to close the elbow."""
    for i, (a, b) in enumerate(zip(path, path[1:])):
        k = .42 * r / dist(a, b)
        start = along(a, b, -k) if i else a
        end = along(a, b, 1 + k) if i < len(path) - 2 else b
        m.beam(start, end, r, DUCT, n)


def roofscape(m):
    # Mechanical penthouses.
    m.box(-7.2, 14.4, DECK, 21.0, 12.6, 40.4 - DECK, WALL, top=ROOF, bottom=False)
    m.box(13.7, 6.15, DECK, 6.6, 9.3, 39.6 - DECK, PLANT, top=PLANT_TOP, bottom=False)
    m.box(5.9, -17.1, DECK, 9.4, 5.8, 39.7 - DECK, PLANT, top=PLANT_TOP, bottom=False)
    m.box(13.85, -14.0, DECK, 3.1, 4.4, 1.5, PLANT, top=PLANT_TOP, bottom=False)
    m.box(-2.4, -2.2, DECK, 6.8, 3.9, 41.6 - DECK, metal("8f9694"), top="7d8482", bottom=False)
    m.box(7.6, -1.6, DECK, 3.1, 3.3, 3.1, metal("9ca29d"), top="8a908b", bottom=False)
    m.column(7.9, -1.9, 39.5, .75, 1.3, DUCT, 12 if m.detail else 8, cap=DARK)
    sides = 8 if m.detail else 4
    z = 38.3
    runs = [
        (.65, [(1.4, -18.9), (-8.7, -18.9), (-9.4, -18.2), (-9.4, 6.5), (-8.8, 7.2), (-4.6, 7.2), (-4.2, 8.2)]),
        (.62, [(1.4, -16.0), (-7.4, -16.0), (-8.0, -15.4), (-8.0, 1.0), (-3.2, 6.3), (-3.2, 8.2)]),
        (.7, [(16.1, 1.6), (16.1, -3.7), (15.1, -4.8), (9.1, -4.8), (8.0, -4.1), (7.9, -3.1)]),
        (.5, [(10.5, 3.4), (7.8, 3.0), (6.9, 1.9), (6.9, 0)]),
    ]
    for r, path in runs:
        pipe(m, [(*p, z) for p in path], r, sides)
    if m.detail:
        pipe(m, [(*p, 37.1) for p in [(11.6, 1.6), (13.3, .4), (13.3, -1.1), (12.2, -2.0), (9.1, -2.0)]], .45, 7)
        for y in range(-16, 6, 4):
            m.box(-8.7, y, DECK, 2.2, .16, 1.35, DARK, top=False, bottom=False)
        for x in (-6, -2):
            m.box(x, -17.4, DECK, .16, 3.6, 1.35, DARK, top=False, bottom=False)
        for d in (0, .45):
            m.rail([(-3.0, -6.9 - d, 36.95), (15.7 - d, -6.9 - d, 36.95), (15.7 - d, -11.7, 36.95)], .14, DUCT, 5)
        # Louvres on the penthouses and fans on the cooling unit.
        for k in range(3):
            m.box(13.7, 11.05, 37.3 + .7 * k, 4.6, .7, .14, metal("596059"))
        for x in (-4.1, -.7):
            m.column(x, -2.2, 41.6, 1.25, .35, metal("b7bcba"), 12, cap=DARK)
        north = m.wall((3.3, 20.7), (-17.7, 20.7))
        north.panel(10.5, 37.7, 9, 1.8, "7c7367", .05)
        for x, y in ((9.5, 18), (6.5, 16.2)):
            m.box(x, y, DECK, 1.5, 1.3, .9, metal("b4b8b4"), bottom=False)


def crown(m):
    """One parapet ring around the roof and the openings over the loggia."""
    outer = grow(PLAN, .22)
    deck = [(-13.7, S + .5), (14.7, S + .5), (14.7, NOTCH + .5), (E - .5, NOTCH + .5),
            (E - .5, N - .5), (W + .5, N - .5), (W + .5, LOG1 + .5), (LOGX + .5, LOG1 + .5),
            (LOGX + .5, LOG0 - .5), (W + .5, LOG0 - .5), (W + .5, NOTCH + .5), (-13.7, NOTCH + .5)]
    wells = [rectangle((W + .8 + LOGX) / 2, y, LOGX - W - .8, 4.7) for y in (.85, -4.95, -10.75)]
    m.sides(outer, BEAM, outer, RIM, CAST)
    m.cap(outer, RIM, TRIM, [deck] + wells)
    m.sides(deck[::-1], DECK, deck[::-1], RIM, CAST)
    for ring in wells:
        m.sides(ring[::-1], BEAM, ring[::-1], RIM, CAST)
    m.cap(deck, DECK, ROOF)
    # Underside of the beams that cross the loggia.
    xs = (W, W + .8, LOGX)
    for x0, x1, y0, y1 in [(xs[0], xs[1], LOG0, LOG1), (xs[1], xs[2], -8.4, -7.3),
                           (xs[1], xs[2], -2.6, -1.5)]:
        m.quad((x0, y0, BEAM), (x0, y1, BEAM), (x1, y1, BEAM), (x1, y0, BEAM), CAST)
    if m.detail:
        m.prism(grow(PLAN, .32), BEAM + .55, BEAM + .72, CAST, cap=False)


def terrace(m):
    """The garden terrace between the building and the lower service drive."""
    m.box(-23.05, -5.25, 0, 10.5, 29.0, .1, pavers("cfc6b8"), bottom=False)
    for x, y, w, d in ((-28.1, -5.25, .4, 29.0), (-23.0, 9.05, 10.0, .4)):
        m.box(x, y, 0, w, d, .95, masonry("b8b1a6"), bottom=False)
    spots = [(-25.8, 5.6), (-25.8, .4), (-25.8, -4.8), (-25.8, -10.0), (-25.8, -15.2),
             (-20.6, 3.0), (-20.6, -8.0), (-20.6, -14.0)]
    n = 12 if m.detail else 5
    for i, (x, y) in enumerate(spots):
        m.column(x, y, .1, .85, .75, clay("b96f4d"), n, 1.05, cap=leaf("66794a"))
        if i % 3 != 2:
            m.tree(x, y, .8, 4.2 + (i % 2) * .6)
    if m.detail:
        for x, y in ((-23.2, -1.8), (-23.2, -12.2), (-23.2, 5.0)):
            m.box(x, y, .75, 1.9, .8, .09, "9a6b43")
            for d in (-.75, .75):
                m.box(x, y + d, .48, 1.9, .28, .07, "9a6b43")
            for u in (-.6, .6):
                m.box(x + u, y, .1, .1, 1.6, .65, DARK, top=False, bottom=False)


def build(m):
    # Masses. The west grid and the attic step in from the wall line.
    m.prism(PLAN, 0, MID1, WALL)
    grid_plan = PLAN[:6] + [(W, LOG1), (W + DEEP, LOG1), (W + DEEP, LOG0), (W, LOG0)] + PLAN[6:]
    m.prism(grid_plan, MID1, TOP1, WALL, cap="a59c8e")
    i = .5
    attic = [(-14.2, S + i), (15.2, S + i), (15.2, NOTCH), (E - i, NOTCH), (E - i, N), (W, N),
             (W, LOG1), (LOGX, LOG1), (LOGX, LOG0), (W, LOG0), (W, NOTCH), (-14.2, NOTCH)]
    m.prism(attic, TOP1, BEAM + .1, WALL, cap=False)
    band(m, PLAN, 0, .55, .07, CAST)
    band(m, PLAN, LOW0, LOW1, .16, CAST)
    band(m, PLAN, MID0, MID1, .16, CAST)
    band(m, PLAN, TOP0, TOP1, .2, CAST)
    if m.detail:
        band(m, PLAN, LOW1 - .25, LOW1 - .05, .28, CAST)
        band(m, PLAN, MID1 - .22, MID1 - .04, .28, CAST)
        band(m, PLAN, TOP1 - .25, TOP1 - .05, .34, CAST)
    crown(m)

    seneca = m.wall((-14.2, S), (15.2, S))
    street_face(m, seneca, 1, row([("wide", 5.2)] + [("single", 3.17)] * 6 + [("service", 5.2)], .1))
    terry = m.wall((E, NOTCH), (E, N))
    street_face(m, terry, 2, row([("service", 5.2)] + [("single", 3.2)] * 6 + [("door", 5.0)]
                                 + [("single", 3.2)] * 2, .5))
    west_face(m, m.wall((W, N), (W, NOTCH)))

    # Lattice panels line the notched corners.
    for a, b in (((15.2, S), (15.2, NOTCH)), ((15.2, NOTCH), (E, NOTCH)),
                 ((W, NOTCH), (-14.2, NOTCH)), ((-14.2, NOTCH), (-14.2, S))):
        w = m.wall(a, b)
        grille(m, w, w.length / 2, 8.2, 1.7, 2.7)
        for f in range(5):
            grille(m, w, w.length / 2, MID1 + f * RISE + .9, 1.45, 1.9)
        grille(m, w, w.length / 2, 32.3, 1.45, 1.9)

    # Upper north wall, above the attached Health Resources Building.
    north = m.wall((E, N), (W, N))
    for f in range(6):
        z = MID1 + f * RISE + .9 if f < 5 else 32.1
        for n in range(9):
            single(m, north, 3.7 + 3.5 * n, z, pane(7, f + 1, n))
    roofscape(m)
    terrace(m)
