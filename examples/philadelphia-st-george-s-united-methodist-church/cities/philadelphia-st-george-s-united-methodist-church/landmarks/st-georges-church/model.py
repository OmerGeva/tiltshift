"""Old St. George's, 1763-69, on its raised terrace beside the Ben Franklin Bridge.

The west gable faces Fourth Street on the negative Y side, so +X is south. The
origin is on the ridge, near the middle of the church. Heights are above Fourth
Street and follow the 2015 federal lidar. The garden and terrace stand one
storey up because the street was lowered around the church.
"""
from math import hypot

from art import (ashlar, brick, glass, metal, shingle, turf, warm, washed)

PLACE = dict(
    name="St. George's United Methodist Church",
    at=[-75.14592753, 39.95523607],
    angle=-99.7,
    group="attraction",
    view=[-1, -2, 8, 19.85, 60, 122],
    detail=56,
    replace=[[-8.1, -12.75, 8.1, 11.85]],
    lot=dict(ground=[[-15.7, -14.1], [-9.2, -14.1], [-9.2, -16.7], [3, -16.7], [5.6, -15.6], [8, -13.9],
                     [10.9, -10.6], [10.9, 14.9], [-5.6, 14.9], [-5.6, 12.6], [-8.7, 12.6], [-8.7, 9.4],
                     [-15.7, 9.4]], surface="plaza"),
)

FRONT, SIDES, BACK = brick("b07c66"), brick("9a6653"), brick("9a6653")
PIER = brick("a47059")
ARCH = "85574a"
TRIM, SHADOW = "f1eee6", "d5d1c7"
STUCCO = "cfc8b8"
ROOF = shingle("5a554f")
TERRACE = ashlar("77756f")            # dark rubble along Fourth Street
GARDEN = ashlar("a29d92")             # paler granite around the lawn
COPING, PAVING, STEP = "b9b4a9", "b3ada1", "8d6456"
IRON = metal("22262a")
PANE, LAMP = glass("3a4853"), warm("3a4853")
DOOR = "e6e3da"

HALF, WEST, EAST = 8.1, -12.75, 11.85      # wall faces
EAVE, ROOF_W, ROOF_E = 8.5, -13.1, 12.15   # roof edges
RIDGE, PITCH = 19.23, .64
DECK = 3.1                                 # terrace and garden level
BAYS = [-9.9, -5.2, -.45, 4.3, 9.0]        # side windows, west to east

# Outer edge of the terrace, from the stair around the corner to the back.
WALL = [(-2.5, -16.05), (2.2, -16.05), (3.6, -15.7), (4.7, -15.25), (5.8, -14.7), (6.9, -14.0),
        (8.1, -12.9), (9.3, -11.6), (10.2, -10.2), (10.2, 14.2), (-5, 14.2)]
LAWN = [(-15.1, -13.3), (-11, -13.3), (-11, -8), (-HALF, -8), (-HALF, 8.8), (-15.1, 8.8)]


def top(x):
    return RIDGE - PITCH * abs(x)


def sash(m, w, s, z, width, h, rows, lit=False, lintel=False):
    """Double-hung window, five panes across, in a plank frame."""
    w.panel(s, z - .1, width + .3, h + .24, TRIM, .05)
    w.panel(s, z, width, h, LAMP if lit else PANE, .09)
    w.panel(s, z + h / 2 - .04, width, .08, TRIM, .12)
    if not m.detail:
        return
    for i in range(1, 5):
        w.panel(s - width / 2 + width * i / 5, z, .035, h, TRIM, .115)
    for i in range(1, 2 * rows):
        if i != rows:
            w.panel(s, z + h * i / (2 * rows) - .018, width, .036, TRIM, .12)
    w.box(s, z - .22, width + .5, .3, .14, TRIM)
    if lintel:
        w.panel(s, z + h + .16, width + .5, .34, ARCH, .02)


def raked(m, y0, y1, high, low):
    """A box cornice up both slopes of a gable, between two depths below the roof."""
    a, b = min(y0, y1), max(y0, y1)
    for side in (-1, 1):
        e = side * EAVE
        for y, flip in ((a, side < 0), (b, side > 0)):
            p = [(0, y, RIDGE - low), (e, y, top(e) - low), (e, y, top(e) - high), (0, y, RIDGE - high)]
            m.quad(*(p[::-1] if flip else p), TRIM)
        p = [(0, a, RIDGE - low), (0, b, RIDGE - low), (e, b, top(e) - low), (e, a, top(e) - low)]
        m.quad(*(p if side > 0 else p[::-1]), SHADOW)


def shell(m):
    for y, tint, face in ((WEST, FRONT, 1), (EAST, BACK, -1)):
        p = [(-HALF, y, 0), (HALF, y, 0), (HALF, y, top(HALF) - .1), (0, y, RIDGE - .1), (-HALF, y, top(HALF) - .1)]
        p = p if face > 0 else p[::-1]
        for i in (1, 2, 3):
            m.tri(p[0], p[i], p[i + 1], tint)
    for x in (-HALF, HALF):
        a, b = (WEST, EAST) if x > 0 else (EAST, WEST)
        m.quad((x, a, 0), (x, b, 0), (x, b, 13.8), (x, a, 13.8), SIDES)
    # Two roof planes with a thin eave edge.
    e, z = EAVE, top(EAVE)
    m.quad((0, ROOF_W, RIDGE), (e, ROOF_W, z), (e, ROOF_E, z), (0, ROOF_E, RIDGE), ROOF)
    m.quad((-e, ROOF_W, z), (0, ROOF_W, RIDGE), (0, ROOF_E, RIDGE), (-e, ROOF_E, z), ROOF)
    m.beam((0, ROOF_W, RIDGE - .04), (0, ROOF_E, RIDGE - .04), .07, "6b665f", 4)
    mid, length = (ROOF_W + ROOF_E) / 2, ROOF_E - ROOF_W
    for side in (-1, 1):
        m.box(side * 8.28, mid, z - .32, .5, length - .3, .3, PIER, top=False)
        m.box(side * 8.5, mid, z - .16, .16, length - .1, .15, IRON)
    # Box cornices on both gables, with the level member closing the pediment.
    for y, out in ((WEST, -1), (EAST, 1)):
        edge = ROOF_W if out < 0 else ROOF_E
        raked(m, edge, y, .03, .42)
        raked(m, y + out * .17, y, .42, .86)
        m.box(0, (edge + y - out * .1) / 2, 13.28, 2 * EAVE, abs(edge - y) + .1, .34, TRIM)
        m.box(0, y + out * .07, 12.9, 2 * HALF + .3, .3, .38, TRIM, top=False)
        for x in (-1, 1):
            # The level cornice returns a short way along each side.
            m.box(x * 8.3, y - out * .3, 12.95, .5, .75, .67, TRIM)
            m.box(x * (HALF - .42), y + out * .04, 0, .94, .2, 12.9, PIER, top=False, bottom=False)
            m.box(x * (HALF + .03), y - out * .42, 0, .14, .9, 12.95, PIER, top=False, bottom=False)
    # Chimney on the south eave.
    m.box(7.8, -2.45, 13.2, 1.1, .8, 4.0, PIER, bottom=False)
    m.box(7.8, -2.45, 17.0, 1.26, .96, .3, "8a5f50")
    m.box(7.8, -2.45, 17.3, .8, .5, .2, "3a3634")


def west(m):
    w = m.wall((-HALF, WEST), (HALF, WEST))
    c = HALF
    for i, x in enumerate((-4.6, 0, 4.6)):
        sash(m, w, c + x, 6.25, 1.5, 2.65, 3, lit=i != 0, lintel=True)
        sash(m, w, c + x, 10.45, 1.5, 1.95, 2, lit=i == 1)
    # Blank stone tablet and arched recess. Their lettering is left out.
    w.panel(c, 9.5, 1.2, .55, "d8d3c6", .05)
    n = 12 if m.detail else 6
    w.arch(c, 15.0, 2.1, 1.1, TRIM, .05, n)
    w.arch(c, 15.12, 1.76, .92, "59605f", .08, n)
    # Two pairs of doors share one white surround.
    w.panel(c, DECK, 5.0, 2.45, TRIM, .06)
    w.box(c, DECK + 2.45, 5.2, .36, .18, TRIM)
    for x in (-1.5, 1.5):
        w.panel(c + x, DECK + .05, 1.7, 2.2, DOOR, .1)
        w.panel(c + x, DECK + .05, .05, 2.2, "77746d", .13)
        if m.detail:
            for d in (-.43, .43):
                for z, h in ((.25, .75), (1.2, .9)):
                    w.panel(c + x + d, DECK + z, .56, h, SHADOW, .125)
            for d in (-.87, .87):
                w.panel(c + x + d, DECK, .04, 2.3, "8f8b82", .13)
    w.panel(c, DECK + .55, .95, 1.4, "4c4a45", .1)
    # Bricked-up openings on either side.
    for x in (-4.6, 4.6):
        w.panel(c + x, DECK + .1, 1.6, 2.35, ARCH, .02)
        w.panel(c + x, DECK + .75, .95, 1.35, "55534e", .06)
    if m.detail:
        w.panel(c, DECK + .02, 2 * HALF - 2, .16, PIER, .03)
        for x in (-7.05, 7.05):
            m.beam((x, WEST - .1, DECK), (x, WEST - .1, 12.9), .055, IRON, 4)
    # Stuccoed base, exposed beside the stair.
    m.box(-6.9, WEST - .08, 0, 2.7, .34, 3.2, STUCCO, bottom=False)
    m.box(-HALF - .05, -10.4, 0, .3, 5.0, 3.2, STUCCO, bottom=False)


def flanks(m):
    for side in (-1, 1):
        x = side * HALF
        w = m.wall((x, WEST if side > 0 else EAST), (x, EAST if side > 0 else WEST))
        for i, y in enumerate(BAYS):
            s = (y - WEST) if side > 0 else (EAST - y)
            seed = (i * 3 + (side > 0)) % 5
            sash(m, w, s, 3.75, 1.4, 1.5, 2, lit=seed == 1)
            sash(m, w, s, 6.25, 1.5, 2.65, 3, lit=seed in (0, 3, 4))
            sash(m, w, s, 10.45, 1.5, 1.95, 2, lit=seed in (2, 3))
        for y in (-7.55, 6.65) if m.detail else ():
            m.beam((x + side * .09, y, DECK), (x + side * .09, y, 13.4), .055, IRON, 4)
    w = m.wall((HALF, EAST), (-HALF, EAST))
    for i, x in enumerate((-4.6, 0, 4.6)):
        sash(m, w, HALF + x, 6.25, 1.5, 2.65, 3, lit=i == 2)
        sash(m, w, HALF + x, 10.45, 1.5, 1.95, 2, lit=i == 0)


def fence(m, path, z, h=1.05):
    """Iron railing. The overview keeps the rails and drops the pickets."""
    for a, b in zip(path, path[1:]):
        for t in (.12, h):
            m.beam((*a, z + t), (*b, z + t), .028, IRON, 3)
        d = hypot(b[0] - a[0], b[1] - a[1])
        n = max(1, round(d / .42))
        for i in range(n if m.detail else 0):
            x, y = (p + (q - p) * i / n for p, q in zip(a, b))
            m.beam((x, y, z), (x, y, z + h + .1), .016, IRON, 3)


def coping(m, path, z, width=.42, h=.18):
    for a, b in zip(path, path[1:]):
        w = m.wall(a, b)
        w.box(w.length / 2, z, w.length + .12, width, h, COPING, out=-.15)


def grounds(m):
    m.prism(WALL + [(-5, 11), (-2.5, 11)], 0, DECK, TERRACE, cap=PAVING)
    m.prism(LAWN, 0, DECK, GARDEN, cap=turf("6d8450"))
    # A low parapet around the terrace, then the lawn's granite curb.
    front, south = WALL[:9], WALL[8:]
    for a, b in zip(front, front[1:]):
        w = m.wall(a, b)
        w.box(w.length / 2, DECK, w.length + .06, .34, .2, TERRACE, out=-.17)
    coping(m, front, DECK + .2)
    coping(m, south, DECK)
    fence(m, [(x * .985, y + .16) for x, y in front], DECK + .38)
    fence(m, [(10.05, -10.1), (10.05, 14.05), (-4.9, 14.05)], DECK + .18)
    edge = [(-15.1, 8.8), (-15.1, -13.3), (-11, -13.3), (-11, -8)]
    coping(m, edge, DECK)
    fence(m, [(-14.95, 8.7), (-14.95, -13.15), (-11.15, -13.15), (-11.15, -8.1)], DECK + .18)

    # Main stair, climbing south along the front to the terrace.
    n = 15 if m.detail else 5
    run, x0 = 5.7 / n, -8.2
    y0, y1 = -15.6, WEST - .24
    for i in range(n):
        x, z = x0 + i * run, DECK * (i + 1) / n
        m.quad((x, y1, 0), (x, y0, 0), (x, y0, z), (x, y1, z), STEP)
        m.quad((x, y0, z), (x + run, y0, z), (x + run, y1, z), (x, y1, z), STEP)
    # Its sloping street wall.
    a, b, c = -8.35, -7.5, -2.5
    for y, flip in ((-16.05, False), (-15.6, True)):
        p = [(a, y, 0), (c, y, 0), (c, y, 3.4), (b, y, .75), (a, y, .75)]
        p = p[::-1] if flip else p
        for i in (1, 2, 3):
            m.tri(p[0], p[i], p[i + 1], TERRACE)
    m.quad((a, -15.6, 0), (a, -16.05, 0), (a, -16.05, .75), (a, -15.6, .75), TERRACE)
    m.quad((a, -16.05, .77), (b, -16.05, .77), (b, -15.6, .77), (a, -15.6, .77), COPING)
    m.quad((b, -16.05, .77), (c, -16.05, 3.42), (c, -15.6, 3.42), (b, -15.6, .77), COPING)
    for y in (-15.8, WEST - .5) if m.detail else (-15.8,):
        m.beam((b, y, 1.75), (c, y, 4.4), .03, IRON, 4)
        for i in range(8 if m.detail else 0):
            x = b + (c - b) * i / 7
            low = .75 + 2.65 * i / 7
            m.beam((x, y, low - .1), (x, y, low + 1.0), .02, IRON, 3)

    # Side steps to the garden, between the church and the granite wall.
    n = 10 if m.detail else 4
    for i in range(n):
        y, d, z = -12.4 + 4.4 * i / n, 4.4 / n, .4 + (DECK - .4) * (i + 1) / n
        low = z - (DECK - .4) / n if i else 0
        m.quad((-11, y, low), (-HALF, y, low), (-HALF, y, z), (-11, y, z), COPING)
        m.quad((-11, y, z), (-HALF, y, z), (-HALF, y + d, z), (-11, y + d, z), PAVING)

    for x in (-2.1, 3.0):
        m.column(x, -15.3, DECK, .12, .4, IRON, 6)
        m.beam((x, -15.3, DECK), (x, -15.3, DECK + 2.75), .05, IRON, 5)
        m.column(x, -15.3, DECK + 2.75, .12, .42, warm("f2dfb8"), 6, .2)
        m.column(x, -15.3, DECK + 3.17, .25, .2, IRON, 6, 0)
        m.light(x, -15.3, DECK + 2.95, 4.2, "ffcb8a", True)

    # Flagpole, bench-high shrubs and two trees in the garden.
    m.beam((-12.4, -9.4, DECK), (-12.4, -9.4, DECK + 8.6), .06, "e8e8e4", 6, .035)
    m.ellipsoid(-12.4, -9.4, DECK + 8.7, .11, .11, .11, "d8d3c0", 6, 4)
    for i in range(9 if m.detail else 0):
        m.ellipsoid(-9.2 - .2 * (i % 2), -6.9 + i * 1.75, DECK + .4, .62, .72, .55 + .1 * (i % 3),
                    "4f6a3c", 7, 4)
    m.tree(-12.7, 4.0, DECK, 8.2, "honeylocust")
    m.tree(-12.9, -2.6, DECK, 6.2, "honeylocust")


def build(m):
    shell(m)
    west(m)
    flanks(m)
    grounds(m)
