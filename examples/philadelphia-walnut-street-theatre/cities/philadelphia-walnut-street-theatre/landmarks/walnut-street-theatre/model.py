"""Walnut Street Theatre, Ninth and Walnut Streets, Philadelphia.

The 1828 front faces -Y, Ninth Street is on -X and the five-storey annex at
825 Walnut Street is on +X. Extents and heights follow the 2015 federal lidar.
Window sizes, the portico and ornament are by eye. All sign panels are blank.
"""
from math import cos, pi, sin

from art import ashlar, brick, glass, metal, standing_seam, warm

PLACE = dict(
    name="Walnut Street Theatre",
    at=[-75.1555103, 39.9485107],
    angle=-9.2,
    group="attraction",
    view=[1, -6, 9, 19.0, 58, 34],
    detail=60,
    replace=[[[-14.9, -20.9], [14.9, -20.9], [14.9, -19.4], [22.4, -19.4], [22.4, 10.3],
              [20.8, 10.3], [20.8, 18.3], [22.3, 18.3], [22.3, 22.1], [14.5, 22.1],
              [14.5, 22.6], [-14.9, 22.6]]],
    lot=dict(ground=[[-15.9, -22.2], [15.9, -22.2], [15.9, -20.8], [23.4, -20.8],
                     [23.4, 22.9], [-15.9, 22.9]], surface="plaza"),
)

STUCCO = "cfcfcb"
SIDE = "bfc1c1"
MARBLE = ashlar("dcdcd9")
JOINT = "b4b6b6"
WHITE = "e3e2dc"
CREAM = "ddd2b3"
SHADOW = "8d9092"
NAVY = "2b3a68"
RED = "b0474c"
ROOF = standing_seam("bd705a")
DECK = "bd705a"
BRICK = brick("85705f")
TAN = ashlar("cdb692")
TERRA = ashlar("e2d6bc")
RELIEF = "c3b494"
GRAVEL = "75665e"
CEMENT = "b3b6b8"
IRON = metal("2a2c30")
STEEL = metal("c4c8ca")
PANE = glass("36424d")
LAMP = warm("36424d")           # the same glass by day, lit at night
GLOBE = warm("f3dfb4")

W, E = -14.9, 14.9              # the 1828 front
S, N = -20.95, 22.6
IN = S + .6                     # back of the front parapet
PORCH = 8.85                    # half width of the open colonnade
BACK = S + 1.65                 # door wall behind the columns
LINTEL, BELT = 4.15, 4.8
RIDGE = -2.6
BAYS = [-11.75, -7.0, -2.35, 2.35, 7.0, 11.75]
AW, AE, AS, AN = 14.5, 22.45, -19.4, 22.3   # annex
AX = (AW + AE) / 2


def slab(m, x0, x1, y0, y1, z0, z1, tint, top=None, bottom=False):
    m.box((x0 + x1) / 2, (y0 + y1) / 2, z0, x1 - x0, y1 - y0, z1 - z0, tint, top=top, bottom=bottom)


def extrude(m, prof, y0, y1, base, roof, end, front=True, back=True, west=True, east=True):
    """A roof profile of (x, z) points, west to east, carried along Y."""
    for (a, za), (b, zb) in zip(prof, prof[1:]):
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), roof)
        if front:
            m.quad((a, y0, base), (b, y0, base), (b, y0, zb), (a, y0, za), end)
        if back:
            m.quad((b, y1, base), (a, y1, base), (a, y1, za), (b, y1, zb), end)
    (a, za), (b, zb) = prof[0], prof[-1]
    if west and za > base:
        m.quad((a, y1, base), (a, y0, base), (a, y0, za), (a, y1, za), end)
    if east and zb > base:
        m.quad((b, y0, base), (b, y1, base), (b, y1, zb), (b, y0, zb), end)


def tall_window(m, w, s, lit):
    """Casement under a consoled lintel, set in a round-headed recess."""
    n = 10 if m.detail else 6
    w.arch(s, 5.25, 1.66, 4.05, CREAM, .03, n)
    w.panel(s, 5.35, 1.3, 2.55, LAMP if lit else PANE, .06)
    w.box(s, 7.92, 1.85, .22, .2, CREAM, .1)
    if not m.detail:
        return
    w.panel(s, 5.35, .1, 2.55, CREAM, .09)
    for i in (1, 2, 3):
        w.panel(s, 5.35 + i * .64, 1.3, .045, CREAM, .085)
    for d in (-.33, .33):
        w.panel(s + d, 5.35, .04, 2.55, CREAM, .085)
    for d in (-.78, .78):
        w.box(s + d, 7.55, .14, .2, .38, CREAM, .1)
    for i in range(8):                          # wreath
        a, b = i * pi / 4, (i + 1) * pi / 4
        m.beam(w.pt(s + .27 * cos(a), 8.6 + .27 * sin(a), .06),
               w.pt(s + .27 * cos(b), 8.6 + .27 * sin(b), .06), .045, RELIEF, 3)
    w.box(s, 5.13, 1.8, .2, .12, CREAM, .1)


def balusters(m, w, s):
    w.panel(s, 12.3, 1.75, .92, SHADOW, .02)
    if m.detail:
        for i in range(6):
            x, y = w.xy(s - .7 + i * .28, .05)
            m.lathe(x, y, [(.05, 12.38), (.105, 12.58), (.05, 12.95), (.09, 13.12)], CREAM, 5)
        w.panel(s, 13.1, 1.75, .12, CREAM, .1)
        w.panel(s, 12.3, 1.75, .09, CREAM, .1)
    else:
        for i in range(3):
            w.panel(s - .56 + i * .56, 12.3, .3, .92, CREAM, .04)


def column(m, x):
    y = S + .3
    n = 12 if m.detail else 6
    if m.detail:
        m.column(x, y, 1.2, .36, .14, MARBLE, n)
        m.column(x, y, 1.34, .27, 2.45, MARBLE, n, upper=.24, cap=False)
        m.column(x, y, 3.79, .26, .14, WHITE, n, upper=.36, cap=False)
        m.box(x, y, 3.93, .72, .72, .22, WHITE, top=False)
    else:
        m.column(x, y, 1.2, .27, 2.95, MARBLE, n, cap=False)


def wreath(m, x):
    y = S - .12
    if m.detail:
        for i in range(8):
            a, b = i * pi / 4, (i + 1) * pi / 4
            m.beam((x + .22 * cos(a), y, 4.5 + .22 * sin(a)),
                   (x + .22 * cos(b), y, 4.5 + .22 * sin(b)), .07, WHITE, 4)


def portico(m):
    slab(m, -PORCH, PORCH, S - .06, BACK, 0, .45, MARBLE)
    if m.detail:
        for x0, x1 in ((-8.0, -5.9), (-3.4, -1.3), (1.3, 3.4), (5.9, 8.0)):
            slab(m, x0, x1, S - .72, S - .06, 0, .15, MARBLE)
            slab(m, x0, x1, S - .39, S - .06, .15, .3, MARBLE)
    m.quad((-PORCH, BACK, .45), (PORCH, BACK, .45), (PORCH, BACK, LINTEL), (-PORCH, BACK, LINTEL), STUCCO)
    m.quad((-PORCH, IN, LINTEL), (-PORCH, BACK, LINTEL), (PORCH, BACK, LINTEL), (PORCH, IN, LINTEL), WHITE)
    for x in (-8.5, 8.5):
        slab(m, x - .35, x + .35, S - .03, S + .55, .45, LINTEL, MARBLE, top=False)
        wreath(m, x)
    for x in (-4.65, 0, 4.65):
        slab(m, x - 1.22, x + 1.22, S - .08, S + .72, .45, 1.2, MARBLE)
        for d in (-.83, .83):
            column(m, x + d)
            wreath(m, x + d)
        # Iron tripod lamps stand between each pair of columns.
        y = S + .35
        if m.detail:
            m.column(x, y, 1.2, .3, .12, IRON, 6)
            for dx, dy in ((-.2, -.12), (.2, -.12), (0, .2)):
                m.beam((x + dx, y + dy, 1.3), (x + dx * .35, y + dy * .35, 2.75), .03, IRON, 3)
            m.column(x, y, 2.75, .1, .2, IRON, 6, upper=.15)
            m.column(x, y, 3.33, .19, .16, IRON, 6, upper=.02)
        m.column(x, y, 2.95, .12, .38, GLOBE, 6, upper=.16, cap=False)
        m.light(x, y - .3, 3.0, 4.6, "ffc98a")
    door = m.wall((-PORCH, BACK), (PORCH, BACK))
    for i, x in enumerate((-6.95, -2.35, 2.35, 6.95)):
        s = x + PORCH
        door.panel(s, .45, 1.95, 3.15, WHITE, .03)
        door.panel(s, .45, 1.55, 2.92, LAMP if i in (0, 2) else PANE, .06)
        if m.detail:
            door.panel(s, .45, .09, 2.92, IRON, .09)
            for z in (.45, 1.35, 2.65):
                door.panel(s, z, 1.55, .13, IRON, .085)


def front(m):
    # The upper wall, its parapet and the marble ends carry one flat plane.
    slab(m, W, E, S, IN, LINTEL, 13.4, STUCCO, bottom=True)
    slab(m, W, -PORCH, S, BACK, 0, LINTEL, MARBLE, top=False)
    slab(m, PORCH, E, S, BACK, 0, LINTEL, MARBLE, top=False)
    w = m.wall((W, S), (E, S))
    c = w.length / 2
    # Marble frieze over the porch, belt course and main cornice.
    w.panel(c, LINTEL, w.length, BELT - LINTEL, MARBLE, .02)
    w.box(c, BELT, w.length + .16, .24, .26, CREAM, .04)
    w.box(c, 11.42, w.length + .35, .4, .16, WHITE, .1)
    w.box(c, 11.58, w.length + .75, .56, .26, WHITE, .16)
    w.box(c, 13.32, w.length + .1, .72, .12, WHITE, -.28)
    slab(m, W - .36, W, S + .1, S + 2.3, 11.58, 11.84, WHITE, bottom=True)
    if m.detail:
        slab(m, W - .16, W, S + .1, S + 2.3, 11.42, 11.58, WHITE, bottom=True)
        for i in range(74):                     # guilloche along the belt
            w.box(.4 + i * .398, BELT + .07, .2, .04, .12, RELIEF, .17)
    # The blank bunting band below the cornice.
    w.panel(c, 10.62, w.length - .3, .72, NAVY, .03)
    for side in (.17, .83):
        w.panel(w.length * side, 10.62, 7.8, .11, RED, .05)
        w.panel(w.length * side, 11.23, 7.8, .11, RED, .05)
    for i, x in enumerate(BAYS):
        tall_window(m, w, x + c, i in (1, 4))
        balusters(m, w, x + c)
    for x in (BAYS[0], BAYS[-1]):
        w.arch(x + c, 1.3, 1.24, 2.45, SHADOW, .03, 10 if m.detail else 6)
        w.panel(x + c, .22, 1.3, .72, IRON, .03)
        if m.detail:
            w.box(x + c, 1.18, 1.3, .16, .1, WHITE, .06)
    if m.detail:
        for i in range(1, 9):
            for a, b in ((0, 2.45), (3.85, W * -1 - PORCH)):
                z = .35 + i * .42
                for s in ((a + b) / 2, w.length - (a + b) / 2):
                    w.panel(s, z, b - a, .035, JOINT, .025)
    portico(m)


def ninth_street(m):
    """The plain stuccoed flank, with its coping and a few street openings."""
    w = m.wall((W, N), (W, S))
    w.panel(w.length / 2 - .2, 0, w.length - .8, .5, SHADOW, .02)
    slab(m, W - .06, W + .45, IN, N, 11.9, 13.0, SIDE, top="d6d7d4", bottom=True)
    L = w.length
    for s, width, h, tint in ((L - 4.6, 1.2, 2.5, IRON), (L - 7.6, 1.5, 2.5, PANE),
                              (L - 13.5, 1.7, 2.45, IRON), (L - 25.0, 2.7, 3.9, IRON),
                              (9.0, 1.2, 2.3, IRON), (4.0, 1.2, 2.3, IRON)):
        w.panel(s, .1, width + .24, h + .12, "a3a7a9", .035)
        w.panel(s, .1, width, h, tint, .06)
    for j, z in enumerate((4.4, 7.3)):
        for i, s in enumerate((3.2, 6.0, 8.8)):
            w.panel(s, z, 1.0, 1.7, "a3a7a9", .03)
            w.panel(s, z + .08, .84, 1.54, LAMP if (i + 2 * j) == 1 else PANE, .05)
            if m.detail:
                w.panel(s, z + .8, .84, .06, CREAM, .07)
    if m.detail:
        w.box(L - 7.6, 2.75, 1.9, .3, .16, IRON, .12)


def skylight(m, x, y, z0, z1, w=1.5, d=1.25):
    """A small pale rooflight standing on a pitched roof."""
    m.box(x, y, z0, w, d, z1 - z0, "d8d8d3", top="edece5", bottom=False)


def theatre(m):
    front(m)
    ninth_street(m)
    # Perimeter walls. The hidden east side is closed where it stands clear.
    m.quad((W, N, 0), (W, BACK, 0), (W, BACK, LINTEL), (W, N, LINTEL), SIDE)
    m.quad((W, N, LINTEL), (W, IN, LINTEL), (W, IN, 12), (W, N, 12), SIDE)
    m.quad((AW, N, 0), (W, N, 0), (W, N, 10), (AW, N, 10), BRICK)

    # Auditorium: shallow lower pitches, steep upper roof and a hipped front.
    wl, el, y1 = -8.8, 3.6, 3.8
    top = 16.75
    m.quad((W + .45, IN, 11.9), (wl, IN, 13), (wl, y1, 13), (W + .45, y1, 11.9), ROOF)
    m.quad((el, IN, 13), (9.0, IN, 12.2), (9.0, y1, 12.2), (el, y1, 13), ROOF)
    m.quad((wl, IN, 13), (RIDGE, -16.6, top), (RIDGE, y1, top), (wl, y1, 13), ROOF)
    m.quad((RIDGE, -16.6, top), (el, IN, 13), (el, y1, 13), (RIDGE, y1, top), ROOF)
    m.tri((wl, IN, 13), (el, IN, 13), (RIDGE, -16.6, top), ROOF)
    # Low walls left from the old front, and two raised ridge vents.
    slab(m, -13.1, -8.1, -17.5, -16.4, 11.9, 14.45, BRICK, top=DECK)
    slab(m, 1.7, 7.6, -17.5, -16.4, 12.1, 14.4, BRICK, top=DECK)
    extrude(m, [(-5.0, 17.15), (RIDGE, 18.05), (-.2, 17.15)], -8.7, -4.9, 14.9, ROOF, BRICK)
    extrude(m, [(-6.1, 17.1), (RIDGE, 18.85), (.9, 17.1)], -3.1, y1, 14.3, ROOF, BRICK, back=False)
    m.column(-1.9, -19.0, 13.4, .22, 1.35, IRON, 8 if m.detail else 5, cap=False)
    m.column(-1.9, -19.0, 14.75, .38, .3, IRON, 8 if m.detail else 5)

    # Roofs over the side passage between the auditorium and annex.
    m.quad((9.0, IN, 12.2), (AW, IN, 12.2), (AW, 10.4, 12.2), (9.0, 10.4, 12.2), GRAVEL)
    slab(m, 9.0, 10.2, -14, y1, 12.2, 13.5, BRICK, top=DECK)
    slab(m, 10.7, 13.9, -13.6, -7, 12.2, 13.0, "aeb5ae", top="cbd1c6")
    slab(m, 11.3, 14.2, -6.4, -1.1, 12.2, 14.15, STEEL)
    slab(m, 10.2, 12.8, .3, 4.9, 12.2, 14.45, "a99a8c", top="c9c5bb")
    if m.detail:
        for i in range(1, 7):
            slab(m, 10.7, 13.9, -13.6 + i * .94 - .04, -13.6 + i * .94 + .04, 13.0, 13.06, STEEL)
        for y in (-5.2, -2.6):
            m.column(12.7, y, 14.15, .65, .16, IRON, 10)

    # Stage house, with a slanting west side and a cut north-east corner.
    ys, ye, yn = 3.8, 7.2, 10.4
    prof = [(-10.6, 21.35), (RIDGE, 22.0), (4.9, 21.4), (9.8, 20.95)]
    extrude(m, [(-12.6, 14.2)] + prof, ys, ye, 11.9, ROOF, BRICK, back=False)
    m.quad((4.9, ye, 21.4), (9.8, ye, 20.95), (9.8, ye, 12.2), (4.9, ye, 12.2), BRICK)
    extrude(m, [(-12.6, 14.2)] + prof[:3] + [(7.1, 13.4)], ye, yn, 11.9, ROOF, BRICK, front=False)
    cope = [(x, z + .22) for x, z in prof]
    for (a, za), (b, zb) in zip(cope, cope[1:]):
        extrude(m, [(a, za), (b, zb)], ys - .08, ys + .3, min(za, zb) - .5, "b9b5ac", "a3a09a", west=a < -10, east=b > 9)
    for x in (-6.4, -2.9):
        skylight(m, x, 6.5, 21.4, 22.15 if x > -4 else 21.95, 1.7, 1.4)

    # Rear wing: a steep ridge roof with a long low shed to the east.
    m.quad((W + .45, ys, 11.9), (-12.6, ys, 12.05), (-12.6, yn, 12.05), (W + .45, yn, 11.9), ROOF)
    m.quad((W + .45, yn, 11.9), (-13.6, yn, 12.05), (-13.6, N, 12.05), (W + .45, N, 11.9), ROOF)
    m.quad((-13.6, N, 10), (W, N, 10), (W, N, 11.9), (-13.6, N, 12.05), BRICK)
    m.quad((7.1, ye, 12.2), (9.0, ye, 12.2), (9.0, yn, 12.2), (7.1, yn, 12.2), GRAVEL)
    extrude(m, [(-13.6, 12.05), (RIDGE, 19.35), (7.6, 12.6)], yn, N, 10, ROOF, BRICK, west=False)
    extrude(m, [(7.6, 12.0), (12.9, 10.05), (AW, 10.0)], yn, N, 9.9, ROOF, BRICK, front=False, west=False)
    m.quad((AW, yn, 9.9), (7.1, yn, 9.9), (7.1, yn, 12.2), (AW, yn, 12.2), BRICK)
    extrude(m, [(-5.2, 20.2), (RIDGE, 21.05), (-.4, 20.2)], 14.5, 17.8, 16.5, ROOF, BRICK)
    for x, z in ((-6.1, 17.0), (-.4, 17.9)):
        skylight(m, x, 12.4, z - 1, z + .55)


def annex_front(m):
    w = m.wall((AW, AS), (AE, AS))
    c = w.length / 2
    # Rusticated tan base around one broad entrance.
    w.panel(c, 0, w.length, 9.35, TAN, .02)
    for s in (.62, w.length - .62):
        w.box(s, 0, 1.0, .3, .95, "a99a86", .1)
        w.box(s, .95, .96, .22, 6.95, TAN, .08)
        w.box(s, 7.9, 1.06, .36, 1.0, TERRA, .1)
        if m.detail:
            for i in range(11):
                w.panel(s, 1.5 + i * .58, .96, .05, "9f8a69", .2)
    w.panel(c, 0, 5.5, 3.2, IRON, .05)
    for i in range(4):
        w.panel(c - 1.95 + i * 1.3, .1, 1.05, 2.5, LAMP if i in (1, 2) else PANE, .08)
    # Blank marquee band and blank poster panel.
    w.box(c, 3.2, 5.75, .3, .75, IRON, .12)
    w.panel(c, 3.32, 5.4, .5, "4a3f38", .29)
    w.panel(c, 4.05, 5.3, 1.05, "39424a", .06)
    if m.detail:
        for i in range(19):
            w.panel(c - 2.7 + i * .3, 3.12, .09, .09, GLOBE, .29)
    m.light(*w.xy(c, 1.0), 2.9, 5.2, "ffc98a")
    # The broad segmental window over the entrance.
    for i, (s, width) in enumerate(((c - 2.2, 1.35), (c, 2.55), (c + 2.2, 1.35))):
        h = 2.55 if i != 1 else 2.8
        w.panel(s, 5.3, width, h, LAMP if i == 2 else PANE, .06)
    if m.detail:
        for i in range(10):
            a, b = -3 + i * .6, -2.4 + i * .6
            za, zb = 8.3 - a * a * .05, 8.3 - b * b * .05
            m.beam(w.pt(c + a, za, .1), w.pt(c + b, zb, .1), .1, TERRA, 4)
        w.box(c, 8.15, .5, .3, .7, TERRA, .12)       # keystone, left plain
    w.box(c, 8.85, w.length + .2, .55, .5, TERRA, .2)

    # Three stacked window floors in a cream terracotta frame.
    w.panel(c, 9.35, w.length, 16.0, TERRA, .02)
    for f, (z, h) in enumerate(((9.5, 2.5), (13.4, 2.7), (17.5, 2.7), (21.9, 2.5))):
        for i, (d, width) in enumerate(((-2.23, 1.25), (0, 2.55), (2.23, 1.25))):
            w.panel(c + d, z, width, h, LAMP if (f, i) in ((0, 1), (2, 0), (3, 2)) else PANE, .05)
            if m.detail and f < 2:
                for k in range(3 if i != 1 else 6):
                    n = 3 if i != 1 else 6
                    w.box(c + d + (k - (n - 1) / 2) * .4, z + h + .35, .17, .08, .72, RELIEF, .05)
    if m.detail:
        for s in (-3.1, 3.1):
            w.box(c + s, 9.5, .17, .1, 11.1, RELIEF, .05)
        w.box(c, 20.5, 6.37, .1, .17, RELIEF, .05)
        w.box(c, 20.35, .55, .3, .75, TERRA, .1)
    w.box(c, 21.2, w.length + .06, .24, .3, TERRA, .06)
    for s in (.5, w.length - .5):                     # tall scrolled brackets
        w.box(s, 22.5, .62, .45, 2.75, TERRA, .16)
        if m.detail:
            w.box(s, 23.9, .7, .3, 1.2, RELIEF, .4)
    w.box(c, 25.2, w.length + .2, .66, .8, TERRA, .3)
    if m.detail:
        for i in range(11):
            w.box(c - 2.9 + i * .58, 24.85, .22, .4, .36, RELIEF, .2)
        w.box(c, 26.0, 1.5, .22, 1.7, TERRA, .08)   # plain cartouche outline


def annex(m):
    roof = 25.2
    ring = [(AW, AS), (AE, AS), (AE, 10.3), (20.8, 10.3), (20.8, 18.3), (AE, 18.3), (AE, AN), (AW, AN)]
    paint = [TERRA, CEMENT, BRICK, BRICK, BRICK, CEMENT, BRICK, BRICK]
    for (a, b), tint in zip(zip(ring, ring[1:] + ring[:1]), paint):
        z = 0
        m.quad((*a, z), (*b, z), (*b, roof + .4), (*a, roof + .4), tint)
    m.cap(ring, roof, GRAVEL)
    # Low coping round the back; high parapets round the front.
    t = .32
    slab(m, AW, AE, AS, AS + .65, roof + .4, 28.1, TERRA)
    slab(m, AE - .45, AE, AS + .65, -2.5, roof + .4, 28.0, CEMENT, top="d5d5cf", bottom=True)
    slab(m, AW, AW + .45, AS + .65, -.5, roof + .4, 27.9, BRICK, top="c9c4b8", bottom=True)
    slab(m, AE - t, AE, -2.5, 10.3, roof + .4, 25.7, "d5d5cf")
    slab(m, AW, AW + t, -.5, AN, roof + .4, 25.6, "c9c4b8")
    for a, b in ((-2.5, 10.3), (18.3, AN)):
        m.quad((AE - t, b, roof), (AE - t, a, roof), (AE - t, a, 25.7), (AE - t, b, 25.7), CEMENT)
    m.quad((AW + t, -.5, roof), (AW + t, AN, roof), (AW + t, AN, 25.6), (AW + t, -.5, 25.6), BRICK)
    # Lift house and cooling tower.
    slab(m, AW + .02, 18.3, -4.8, -.5, roof, 29.3, BRICK, top=GRAVEL)
    slab(m, 15.9, 17.2, -11.4, -5.6, roof, 26.1, STEEL)
    slab(m, 17.5, 20.1, -14, -8.6, 26.3, 29.05, STEEL)
    m.column(18.8, -12.4, 29.05, 1.15, .28, STEEL, 16 if m.detail else 8, cap=IRON)
    for x in (17.7, 19.9):
        slab(m, x - .12, x + .12, -18.4, -8.6, 26.05, 26.3, STEEL, bottom=True)
        if m.detail:
            for y in (-18.2, -13.6, -9.0):
                m.box(x, y, roof, .2, .2, .85, STEEL, top=False, bottom=False)
    if m.detail:
        for i in range(5):
            a = i * 2 * pi / 5
            m.beam((18.8, -12.4, 29.37), (18.8 + 1.0 * cos(a), -12.4 + 1.0 * sin(a), 29.37), .1, "e8e8e4", 3)
        for x, y in ((17.0, 5.5), (16.6, 14.5)):
            m.column(x, y, roof, .3, .8, STEEL, 8)
    # A louvre in the bare west wall, over the auditorium roof.
    w = m.wall((AW, AN), (AW, AS))
    w.panel(w.length - 9.5, 14.6, 1.5, 2.2, IRON, .04)
    annex_front(m)


def flags(m):
    """Four sidewalk staffs, with a loose flag on each."""
    for x, y in ((-7.6, -23.7), (-.1, -23.7), (7.4, -23.7), (15.0, -23.5)):
        m.column(x, y, 0, .1, 10.8, STEEL, 8 if m.detail else 4, upper=.05)
        if m.detail:
            m.ellipsoid(x, y, 10.9, .13, .13, .13, STEEL, 6, 4)
        n = 7 if m.detail else 3
        pts = [(x - .06 - 1.5 * i / 3, y + .13 * sin(i * 1.7), -.36 * i) for i in range(4)]
        for (ax, ay, az), (bx, by, bz) in zip(pts, pts[1:]):
            for k in range(n):
                z1, z0 = 10.45 - 1.5 * k / n, 10.45 - 1.5 * (k + 1) / n
                blue = ax > x - .5 and k < (4 if m.detail else 2)
                tint = NAVY if blue else (RED if k % 2 == 0 else "ece8e0")
                q = [(bx, by, z0 + bz), (ax, ay, z0 + az), (ax, ay, z1 + az), (bx, by, z1 + bz)]
                m.quad(*q, tint)
                m.quad(*q[::-1], tint)


def build(m):
    theatre(m)
    annex(m)
    flags(m)
