"""Redpath Sugar Refinery, 95 Queens Quay East: the 1950s refining building.

The frame turns the street front to negative Y. X runs west along Queens Quay
and Y runs south to the harbour. Outlines follow the City of Toronto massing
survey, which records one height, the 41.8 m roof of the silo headhouse.
Heights of the other parts are estimates. The painted name is left out.
"""
from math import cos, pi, sin

from art import brick, glass, metal, standing_seam, warm

PLACE = dict(
    name="Redpath Sugar Refinery",
    at=[-79.37088, 43.64288999],
    angle=206.582,
    group="attraction",
    view=[4, 4, 17, 17.75, 60, 142],
    detail=60,
    anchor=[0, -9, 37],
    replace=[
        [-21.9, -17.06, 22.46, 18.4],          # refining block and its court
        [-29.52, -11.42, -21.9, 18.39],        # annex
        [22.44, -17.13, 64.33, -1.0],          # office and museum
        [-19.54, 18.36, -6.6, 54.5],           # silo house and loading shed
        [5.8, 18.46, 21.12, 43.15],            # process house
        [14.81, 27.05, 34.6, 49.4],            # boiler house
        [-33.5, 26.1, -19.5, 54.4],            # silos
        [36.9, 27.0, 51.0, 48.2],              # tank yard and chimney
    ],
    lot=dict(
        ground=[[-31, -18.3], [21.2, -18.3], [21.2, -19.7], [66.9, -19.7], [66.9, 7], [52, 7],
                [52, 50.6], [-5, 50.6], [-5, 55.7], [-34.7, 55.7], [-34.7, 20], [-31, 20]],
        surface="plaza",
    ),
)

WHITE = brick("dedcd3")
SHADE = brick("c9c7bf")
SPANDREL = brick("e6e4dc")
COPING = "f0efe9"
JOINT = "a9a8a2"
ROOF = "77736e"
GRAVEL = "8a857d"
YARD = "cbc8c1"
RUST = standing_seam("9a5a41")
SHEET = standing_seam("c3c6c5")
SIDING = standing_seam("b4b5b0")
CONCRETE = "8f8b82"
RIM = "a39f95"
STACK = brick("6f574a")
SOOT = "3a3331"
PIPE = metal("b7bbbb")
STEEL = metal("7f8483")
YELLOW = "d2a631"
BLUE = "26356f"
DARK = "3b3f40"
PANE = glass("4f6c74")
ROOM = warm("5f7f86")
SKY = glass("3f6f8c")
SKYLIT = warm("3f6f8c")
FRAME = "2f7d7a"

E, W, N, S = -21.9, 22.46, -17.06, 18.4     # refining block
COURT, LEG = -.84, -4.02                    # inner faces of its two wings
TOP = 36.5
WELL = 22.0                                 # roof of the equipment court


def busy(i, floor, every=4):
    """The same scattered occupied rooms at both detail levels."""
    return (i * 7 + floor * 5 + i * i * 3) % 11 < 11 / every


def ring(w, s, e, n):
    return [(w, s), (e, s), (e, n), (w, n)]


def slab(m, shape, z, top, tint, roof=ROOF, lip=.45, coping=True):
    """Walls with a raised parapet around a sunk flat roof."""
    m.prism(shape, z, top, tint, cap=False)
    m.cap(shape, top - lip, roof)
    # The inner parapet face, so that the wall never shows through.
    for a, b in zip(shape, shape[1:] + shape[:1]):
        m.quad((*b, top - lip), (*a, top - lip), (*a, top), (*b, top), COPING)
    if coping:
        for w in m.walls(shape):
            w.box(w.length / 2, top - .3, w.length + .16, .16, .36, COPING, .04)


def louvre(m, w, s, z, width, h):
    w.panel(s, z, width, h, DARK, .06)
    if m.detail:
        for i in range(1, int(h / .3)):
            w.panel(s, z + i * .3, width, .07, "8d908e", .09)


def hole(m, w, s, z, lit=False, width=.8, h=1.0):
    w.panel(s, z, width, h, ROOM if lit else PANE, .06)
    if m.detail:
        w.panel(s, z - .14, width + .2, .12, COPING, .09)


def block(m):
    shape = [(E, N), (W, N), (W, COURT), (LEG, COURT), (LEG, S), (E, S)]
    slab(m, shape, 0, TOP, WHITE)
    north, west, inner, leg, south, east = m.walls(shape)
    if m.detail:
        # Movement joints divide the blank brick walls.
        for i in range(1, 8):
            north.panel(north.length * i / 8, .3, .13, TOP - .6, JOINT)
        west.panel(7.1, .3, .16, TOP - .6, "77787a")
        for w, k in ((east, 6), (south, 3), (leg, 3), (inner, 4)):
            for i in range(1, k):
                w.panel(w.length * i / k, WELL if w in (leg, inner) else .3, .12,
                        TOP - .4 - (WELL if w in (leg, inner) else .3), JOINT)
    # Queens Quay: a nearly windowless wall with a few stair lights.
    for i, (s, z) in enumerate(((36.2, 18.6), (34.4, 12.6), (36.2, 13.6), (30.4, 6.4), (41.2, 4.4), (14.2, 9.8))):
        hole(m, north, s, z, i in (1, 3))
    for i, z in enumerate((14.4, 19.8, 25.4, 31.6)):
        if i == 3:
            hole(m, west, 11.2, z, True, 1.25, .95)
        else:
            louvre(m, west, 11.2, z, 1.25, .9)
    louvre(m, west, 5.2, 21.4, 3.2, 1.6)
    # Clerestory bands above the court.
    for w, a, b, z in ((inner, 9.0, 25.0, 30.9), (leg, 2.0, 15.0, 30.9), (leg, 2.0, 17.0, 25.4)):
        n = round((b - a) / 1.6)
        w.panel((a + b) / 2, z, b - a, 1.1, PANE, .05)
        for i in range(n):
            s = a + (b - a) * (i + .5) / n
            if busy(i, int(z), 3.5):
                w.panel(s, z + .06, 1.35, .98, ROOM, .09)
            if m.detail and i:
                w.panel(a + (b - a) * i / n, z, .12, 1.1, COPING, .11)
    # Loading and plant openings on the yard side.
    for s in (5, 11, 17, 23):
        louvre(m, east, s, 8.5 if s < 12 else 13.5, 1.8, 1.2)
    hole(m, south, 5, 24, True, 1.6, 1.1)
    hole(m, south, 12, 29.5, False, 1.6, 1.1)
    # Roof vents, hatches and the thin guyed flue.
    z = TOP - .45
    for x, y, r, h in ((6.5, -11.2, .75, 1.5), (8.2, -9.4, .75, 1.5), (-9, -6.5, .7, 1.4),
                       (-10.6, -4.9, .7, 1.4), (-12, 6, .65, 1.2)):
        m.column(x, y, z, r, h, PIPE, 10 if m.detail else 5)
    for x, y, a, b, h in ((14.6, -8.6, 2.4, 1.8, 1.0), (0, -13.4, 1.6, 1.6, .9), (-15.5, -12, 1.7, 1.7, 1.0),
                          (-7.2, 14.8, 2.0, 2.0, 1.2), (18.4, -3.2, 3.2, 2.0, 1.0)):
        m.box(x, y, z, a, b, h, STEEL)
    m.beam((14, -13.6, z), (14, -13.6, TOP + 5.2), .22, PIPE, 6 if m.detail else 4)
    m.beam((14.55, -13.6, z), (14.55, -13.6, TOP + 5.2), .22, PIPE, 6 if m.detail else 4)
    if m.detail:
        for dx, dy in ((-3, -1.8), (3, -1.8), (0, 3.4)):
            m.wire((14.25, -13.6, TOP + 3.6), (14.25 + dx, -13.6 + dy, z), .02, DARK)


def court(m):
    """The process court: a lower brick house carrying tanks and ducts."""
    m.quad((W, COURT, 0), (W, S, 0), (W, S, WELL), (W, COURT, WELL), WHITE)
    m.quad((W, S, 0), (LEG, S, 0), (LEG, S, WELL), (W, S, WELL), WHITE)
    m.quad((LEG, COURT, WELL), (W, COURT, WELL), (W, S, WELL), (LEG, S, WELL), "8d5f4c")
    w = m.wall((W, COURT), (W, S))
    for i, (s, z) in enumerate(((3.2, 19.6), (6.5, 17), (11.8, 17), (15.5, 17), (3.2, 13.2), (6.5, 13.2), (13, 12))):
        hole(m, w, s, z, i in (2, 4), 1.5, .95)
    w = m.wall((W, S), (LEG, S))
    for i in range(5):
        hole(m, w, 3 + i * 5, 17, i == 1, 1.5, .95)
    m.box(17.8, 4.6, WELL, 7.0, 6.4, 3.6, SIDING, top=SHEET)
    n = 16 if m.detail else 8
    for x, y, r, h in ((10.2, 13.2, 2.1, 6.4), (4.6, 13.6, 1.9, 5.4), (4.4, 4.2, 1.5, 7.6)):
        m.column(x, y, WELL, r, h, PIPE, n)
    m.box(11.2, 5.4, WELL, 3.6, 5.4, 2.4, STEEL)
    k = 8 if m.detail else 4
    for path, r in (([(9.6, 1.4, WELL), (9.6, 1.4, 34.2), (9.6, -.7, 34.2)], .5),
                    ([(6.8, 1.6, WELL), (6.8, 1.6, 32.6), (2.0, 1.6, 32.6), (2.0, -.7, 32.6)], .42),
                    ([(12.9, 1.3, WELL), (12.9, 1.3, TOP + 1.7)], .4),
                    ([(14.4, 1.3, WELL), (14.4, 1.3, TOP + 1.7)], .4),
                    ([(-3, 10, 28.6), (.6, 10, 28.6), (.6, 10, WELL)], .55)):
        m.rail(path, r, PIPE, k)
    for x in (12.9, 14.4):
        m.column(x, 1.3, TOP + 1.7, .75, .3, STEEL, k)
    if m.detail:
        edge = [(LEG, S), (W, S), (W, COURT)]
        for z in (.55, 1.1):
            m.rail([(x, y, WELL + z) for x, y in edge], .04, YELLOW, 3)
        for i in range(12):
            m.box(LEG + 1 + i * 2.3, S - .06, WELL, .07, .07, 1.1, YELLOW, bottom=False)
        for i in range(8):
            m.box(W - .06, i * 2.4 + .5, WELL, .07, .07, 1.1, YELLOW, bottom=False)


def annex(m):
    """East strip, with a tall corner of blue glass at its top."""
    w0, e0, n0, s0, top = -29.52, E, -11.42, 18.39, TOP - .6
    slab(m, ring(w0, n0, e0, s0), 0, top, WHITE)
    sill, end = 27.6, 5.85
    north = m.wall((w0, n0), (e0, n0))
    east = m.wall((w0, s0), (w0, n0))
    a = s0 - end
    for w, lo, hi, n in ((north, 0, 7.55, 5), (east, a, east.length, 11)):
        w.panel((lo + hi) / 2, sill, hi - lo, top - sill - .5, SKY, .06)
        step = (hi - lo) / n
        for i in range(n):
            for f in range(3):
                if busy(i, f + n, 5):
                    w.panel(lo + step * (i + .5), sill + .12 + f * 2.6, step - .2, 2.35, SKYLIT, .1)
        if m.detail:
            for i in range(n + 1):
                w.panel(min(max(lo + step * i, .06), w.length - .06), sill, .1, top - sill - .5, FRAME, .13)
            for f in range(4):
                w.panel((lo + hi) / 2, sill + f * 2.6, hi - lo, .1, FRAME, .13)
    if m.detail:
        for i in range(1, 5):
            east.panel(east.length * i / 5, .3, .12, sill - .8, JOINT)
    for i, s in enumerate((4, 9)):
        hole(m, east, s, 30 - 7 * i, i == 0, 1.4, 1.1)
        louvre(m, east, s + 8, 18 - 5 * i, 1.6, 1.2)
    m.box(-25.7, 11, top - .45, 2.4, 3.2, 1.2, STEEL)


def office(m):
    """Three storeys of white brick bands, with a glazed floor at the west end."""
    n0, s0, w1 = -17.13, -1.0, 64.33
    core = [(W, n0), (w1, n0), (w1, s0), (50.82, s0), (50.82, -6.7), (34.63, -6.7), (34.63, s0), (W, s0)]
    roof = 15.4
    m.prism(core, 0, roof - .4, PANE, cap=GRAVEL)
    # Bands project past the glass, and stop at the entrance recess.
    bands = ((4.3, 1.9), (8.3, 1.9), (12.5, 2.9))
    for z, h in bands:
        for a, b in ((22.5, 51.15), (56.84, 65.73)):
            m.box((a + b) / 2, (n0 - 18.55) / 2, z, b - a, 18.55 + n0, h, SPANDREL, top=COPING)
        m.box((51.15 + 56.84) / 2, n0 - .12, z, 5.7, .26, h, SPANDREL, top=COPING)
        m.box((w1 + 65.73) / 2, (n0 - 6.85) / 2, z, 65.73 - w1, -6.85 - n0, h, SPANDREL, top=COPING)
        for a, b, y in ((W, 34.63, s0), (50.82, w1, s0), (34.63, 50.82, -6.7)):
            m.box((a + b) / 2, y + .12, z, b - a, .24, h, SPANDREL, top=COPING)
        for x, d in ((34.63, 1), (50.82, -1)):
            m.box(x + d * .12, (s0 - 6.7) / 2, z, .24, 5.7, h, SPANDREL, top=COPING)
    north = m.wall((W, n0), (w1, n0))
    west = m.wall((w1, n0), (w1, s0))
    south = m.wall((34.63, s0), (W, s0))
    mid = m.wall((50.82, -6.7), (34.63, -6.7))
    for f, (z, h) in enumerate(((6.2, 2.1), (10.2, 2.3))):
        for w, n in ((north, 28), (west, 7), (south, 8), (mid, 11)):
            length = 10.28 if w is west else w.length
            step = length / n
            for i in range(n):
                if busy(i, f + n, 3.2):
                    w.panel(step * (i + .5), z + .04, step - .1, h - .08, ROOM, .05)
                if m.detail:
                    w.panel(step * i + .05, z, .1, h, "aeb8b8", .08)
    # Dark ground floor behind a teal frame.
    for w, n in ((north, 14), (west, 6)):
        step = w.length / n
        for i in range(n):
            if i in ((4, 9, 12) if w is north else (1,)):
                w.panel(step * (i + .5), .7, step - .2, 3.4, ROOM, .05)
            if m.detail:
                w.panel(step * i + .06, 0, .13, 4.3, FRAME, .09)
        w.panel(w.length / 2, 0, w.length, .65, FRAME, .07)
    # Full-height curtain wall at the south-west corner, then the glazed top floor.
    top = 20.0
    m.prism(ring(49.52, n0 + .1, w1, s0), roof - .4, top - .5, SKY, cap=False)
    m.prism(ring(49.4, n0, w1 + .12, s0 + .1), top - .5, top, COPING, cap=GRAVEL, bottom=True)
    upper = m.wall((49.52, n0 + .1), (w1, n0 + .1))
    side = m.wall((w1, n0 + .1), (w1, s0))
    back = m.wall((w1, s0), (49.52, s0))
    front = m.wall((49.52, s0), (49.52, n0 + .1))
    for w, n in ((upper, 10), (side, 11), (back, 10), (front, 11)):
        step = w.length / n
        for i in range(n):
            if busy(i, n + 2, 3.5):
                w.panel(step * (i + .5), roof + .1, step - .16, 3.9, SKYLIT, .06)
            if m.detail:
                w.panel(step * i + .05, roof - .4, .1, top - roof - .1, FRAME, .1)
        if m.detail:
            w.panel(w.length / 2, roof + 1.9, w.length, .1, FRAME, .1)
    a = 10.28
    side.panel((a + side.length) / 2, .4, side.length - a, roof - .8, SKY, .07)
    for f in range(4):
        if f in (0, 2):
            side.panel(a + 1.5, 1 + f * 3.7, 1.4, 3.2, SKYLIT, .1)
        if m.detail:
            side.panel((a + side.length) / 2, 4.1 + f * 3.7, side.length - a, .1, FRAME, .12)
    if m.detail:
        for i in range(4):
            side.panel(a + .06 + i * 1.9, .4, .1, roof - .8, FRAME, .12)
    # Lift and plant house, roof units, and the low rear wing.
    m.box(56.85, -2.75, top, 2.8, 3.4, 3.1, SIDING, top=SHEET)
    m.box(57.6, -8.6, top, 3.0, 2.2, 1.5, STEEL)
    m.box(38.5, -9.6, roof - .4, 8.2, 2.6, 1.3, SHEET)
    m.box(25.6, -2.6, roof - .4, 6.1, 3.1, 2.4, SIDING, top=SHEET)
    m.box(26.6, -11.5, roof - .4, 3.0, 5.0, 1.8, STEEL)
    m.box(58.2, 2.2, 0, 14.5, 6.4, 4.2, SPANDREL, top=GRAVEL)
    w = m.wall((65.45, -1), (65.45, 5.4))
    w.panel(3.2, .3, 4.6, 2.6, PANE, .06)


def houses(m):
    """Lower process, boiler and silo houses behind the refining block."""
    slab(m, ring(14.81, 27.05, 34.6, 49.4), 0, 21.2, WHITE, "cfcfca")
    west = m.wall((34.6, 27.05), (34.6, 49.4))
    for i, s in enumerate((4, 9, 14, 19)):
        louvre(m, west, s, 17.2, 2.2, 1.6)
        hole(m, west, s, 12, i == 2, 1.4, 1.1)
        hole(m, west, s, 6.5, i == 0, 1.4, 1.1)
    if m.detail:
        for i in range(1, 4):
            west.panel(west.length * i / 4, .3, .12, 20.4, JOINT)
    south = m.wall((34.6, 49.4), (14.81, 49.4))
    for i in range(4):
        louvre(m, south, 2.5 + i * 5, 14, 2.0, 1.5)
    for x, y in ((21, 34), (28.5, 33), (21, 43), (28.5, 43)):
        m.box(x, y, 20.75, 2.2, 3.4, 1.3, RUST, top=RUST)
    slab(m, ring(5.8, 18.46, 21.1, 27.05), 0, 14.6, SHADE, GRAVEL)
    slab(m, ring(5.8, 27.05, 14.81, 43.15), 0, 14.6, SHADE, GRAVEL)
    m.box(10.4, 34.6, 14.15, 6.2, 9.0, 3.2, SIDING, top=SHEET)
    m.box(10.2, 22.6, 14.15, 5.2, 4.6, 4.6, SIDING, top=SHEET)
    slab(m, ring(-19.54, 18.4, -6.7, 35.2), 0, 12.6, SHADE, GRAVEL)
    slab(m, ring(-19.33, 35.2, -6.6, 54.5), 0, 9.0, SIDING, RUST, .25, False)
    w = m.wall((-6.6, 54.5), (-19.33, 54.5))
    for i in range(3):
        w.panel(2.2 + i * 4.1, .1, 3.2, 4.4, DARK, .06)
        w.panel(2.2 + i * 4.1, 4.9, 3.4, .5, YELLOW, .08)
    m.box(-12.9, 52, 8.75, 12.6, 6.2, 3.8, SHEET)
    # White sloping gallery from the silo house to the loading shed.
    chute(m, (-17.6, 19.5, 24.5), (-15.2, 50.5, 12.9), 2.4, 2.4, "e4e4df")
    for y, z in ((27.5, 21.4), (39.5, 17)):
        m.box(-17 + (y - 27) * .09, y, 8.7, .5, .5, z - 8.7, STEEL, bottom=False)
    n = 14 if m.detail else 7
    for i in range(5):
        r = (1.7, 1.7, 1.9, 1.9, 2.5)[i]
        m.column(-3.2, 23.6 + i * 5.1, 0, r, 13.5, PIPE, n, cap=False)
        m.column(-3.2, 23.6 + i * 5.1, 13.5, r, 1.1, STEEL, n, .3)
    rack = [(-.4, 19, 11.2), (-.4, 45, 11.2)]
    for x in (0, .8, 1.6):
        m.beam((rack[0][0] + x, 19, 11.2), (rack[1][0] + x, 45, 11.2), .28, PIPE, 6 if m.detail else 3)
    for y in (22, 30, 38, 45):
        m.box(.4, y, 0, 2.8, .3, 10.9, STEEL, bottom=False)


def chute(m, a, b, width, height, tint, top=None):
    """A box gallery between two points of its floor line."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = (dx * dx + dy * dy) ** .5
    nx, ny = dy / length * width / 2, -dx / length * width / 2
    p = [(a[0] + nx, a[1] + ny, a[2]), (b[0] + nx, b[1] + ny, b[2]),
         (b[0] - nx, b[1] - ny, b[2]), (a[0] - nx, a[1] - ny, a[2])]
    q = [(x, y, z + height) for x, y, z in p]
    m.quad(p[0], p[1], q[1], q[0], tint)
    m.quad(p[2], p[3], q[3], q[2], tint)
    m.quad(p[1], p[2], q[2], q[1], tint)
    m.quad(p[3], p[0], q[0], q[3], tint)
    m.quad(q[0], q[1], q[2], q[3], top or tint)
    m.quad(p[3], p[2], p[1], p[0], DARK)


def silos(m):
    """Two concrete silos under the surveyed headhouse and its lattice tower."""
    n = 32 if m.detail else 16
    x, rim, r = -26.48, 35.4, 7.0
    for y in (33.05, 47.25):
        m.column(x, y, 0, r, rim - .7, CONCRETE, n, cap=False)
        m.column(x, y, rim - .7, r + .25, .7, RIM, n, cap="6d6a65")
        if m.detail:
            for i in range(6):
                a = pi * i / 3 + .5
                m.box(x + 5 * cos(a), y + 5 * sin(a), rim, .5, 2.2, .7, SHEET, a)
    m.box(-26.5, 40.24, rim, 3.7, 11.36, 41.8 - rim, SIDING, top=ROOF)
    w = m.wall((-28.35, 45.92), (-28.35, 34.56))
    for i in range(4):
        w.panel(1.7 + i * 2.7, rim + 3.2, 1.3, 1.1, ROOM if i == 1 else PANE, .06)
    # Enclosed bridge back to the refining block.
    chute(m, (-20.05, 18.2, 32.2), (-26.5, 34.7, 36.8), 3.6, 3.4, SHEET, SIDING)
    # Open steel tower with its elevator leg.
    x0, x1, y0, y1, z0, z1 = -28.9, -24.1, 41, 45.4, 41.8, 57
    k = 5 if m.detail else 3
    posts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    for p in posts:
        m.beam((*p, z0 - 6.4), (*p, z1), .16, STEEL, k)
    levels = 5 if m.detail else 2
    step = (z1 - z0) / levels
    for i in range(levels):
        z = z0 + step * i
        for a, b in zip(posts, posts[1:] + posts[:1]):
            m.beam((*a, z), (*b, z + step), .09, STEEL, 3)
            m.beam((*a, z + step), (*b, z + step), .11, YELLOW if m.detail else STEEL, 3)
    m.box(-26.5, 43.2, z1 - .2, 5.6, 5.2, .2, STEEL)
    m.box(-25.2, 43.2, z0, 1.1, 1.5, z1 - z0 + 1.2, PIPE)
    if m.detail:
        for z in (z1 + .5, z1 + 1):
            m.edge(ring(-29.2, 40.7, -23.8, 45.7), z, .04, YELLOW, 3)


def conveyor(m):
    """Raw sugar rises beside Queens Quay on blue steel trestles."""
    a, b, y = -103.8, E - .02, -14.3
    lo, hi = 4.0, 26.5
    chute(m, (a, y, lo), (b, y, hi), 3.0, 2.9, SIDING, SHEET)
    slope = (hi - lo) / (b - a)
    if m.detail:
        for i in range(1, 27):
            x = a + (b - a) * i / 27
            z = lo + slope * (x - a)
            for s in (-1.54, 1.54):
                m.beam((x, y + s, z), (x, y + s, z + 2.9), .045, "8b8d89", 3)
    for x in (-34, -58, -80):
        z = lo + slope * (x - a)
        for s in (-1.75, 1.75):
            m.box(x, y + s, 0, .7, .4, z + 2.4, BLUE, bottom=False)
        for h in (.45, .8) if x == -34 else (.7,):
            m.box(x, y, z * h, .5, 3.2, .6, BLUE)


def stack(m):
    """Tapered brick chimney, tank farm and the long flue behind it."""
    n = 24 if m.detail else 12
    x, y = 40.4, 44.4
    m.column(x, y, 0, 2.75, 50, STACK, n, 1.95, cap=False)
    m.column(x, y, 50, 1.95, 12, SOOT, n, 1.72, cap="171515")
    if m.detail:
        for i in range(1, 12):
            z = i * 5
            m.column(x, y, z, 2.8 - .0162 * z, .16, DARK, n, cap=False)
        m.beam((x + 2.85, y, 2), (x + 1.82, y, 61), .09, STEEL, 3)
    k = 10 if m.detail else 5
    m.rail([(8, 45.2, 10.5), (15, 50.3, 10.5), (32, 50.3, 10.5), (36, 47, 10.5), (36, 44.4, 12.5), (39.6, 44.4, 12.5)],
           .95, PIPE, k)
    n = 20 if m.detail else 10
    for x, y, r, h, tint in ((44.6, 33.4, 3.3, 8.5, "a9b7ac"), (39.0, 32.0, 1.8, 7, "c9cbc6"),
                             (48.3, 40.6, 2.3, 6, STEEL), (45.6, 45.6, 2.2, 6, STEEL)):
        m.column(x, y, 0, r, h, tint, n, cap=False)
        m.column(x, y, h, r, .6, tint, n, .2)


def yard(m):
    """Plain service paving between the houses, flat and inside the lot line."""
    m.cap([(21.5, -1.5), (66, -1.5), (66, 6.4), (51.4, 6.4), (51.4, 50), (-5.6, 50), (-5.6, 55.1),
           (-34.1, 55.1), (-34.1, 20.6), (-30.4, 20.6), (-30.4, 17), (21.5, 17)], .13, YARD)


def lamps(m):
    for x, y, z in ((43, 3, 4.5), (-13, 55.2, 5), (58, 6.2, 4), (48, 26, 5)):
        m.light(x, y, z, 5, "ffcf94")


def build(m):
    block(m)
    court(m)
    annex(m)
    office(m)
    houses(m)
    silos(m)
    conveyor(m)
    stack(m)
    yard(m)
    lamps(m)
