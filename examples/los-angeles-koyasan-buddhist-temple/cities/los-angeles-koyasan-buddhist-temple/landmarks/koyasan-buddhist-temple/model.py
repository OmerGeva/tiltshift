"""Koyasan Buddhist Temple, Little Tokyo, 1940.

The hall faces a courtyard on the negative Y side, reached from First Street
through a passage between two shops. Zero height is the courtyard paving.
Extents and roof heights follow the 2023 federal lidar. X runs northwest.
"""
from math import cos, pi, sin

from art import clay, curtain, glass, metal, warm, washed

PLACE = dict(
    name="Koyasan Buddhist Temple",
    at=[-118.24029888, 34.0492337],
    angle=143.5,
    group="attraction",
    view=[-3, -7, 4, 19.7, 48, 238],
    detail=60,
    replace=[[[-17.95, -10.4], [5.2, -10.4], [5.2, -21.9], [12.8, -21.9], [12.8, -23.6],
              [17, -23.6], [17, -21.9], [18, -21.9], [18, 12.8], [-17.95, 12.8]]],
    lot=dict(
        ground=[[-18.15, 13.1], [-18.15, -22.2], [-9.1, -22.2], [-9.1, -25.6],
                [6, -25.6], [6, -24], [18.8, -24], [18.8, 13.1]],
        surface="plaza",
    ),
)

ASPHALT = "7d7f80"
WALL = washed("eeebe2")
PLAIN = "eeebe2"                 # unlit walls away from the courtyard
TRIM = washed("f6f3ea")
LINE = "cfccc3"
TILE = clay("656b74")
RIDGE = "555b64"
DARK = "343a40"
IRON = metal("25282b")
ROOF = "a7afad"
UNIT = "bfc3c1"
BASE = "4b4e51"
WOOD = "6e3429"
DOOR = "7a392b"
GOLD = "c79a43"
STONE = "aaa598"
PANE = glass("39444c")
ROOM = warm("39444c")
LAMP = warm("f3dfb4")

WEST, EAST = -17.95, 18.0
FRONT, REAR = -5.9, 12.8          # main hall walls
AISLE = -10.2                     # wall of the low front aisle
SIDE, NORTH = 5.2, -21.8          # courtyard corner of the annex
PORCH = -10.7                     # center line of door, porch and passage
PILASTERS = [-17.6, -13.3, -7.4, -1.5, 4.4]
BAYS = [-15.7, -4.45, 1.45]       # upper windows beside the porch
FLOOR = .8


def up(m, a, b, c, d, tint):
    """A roof or paving face, wound to look at the sky."""
    p = [a, b, c, d]
    area = sum(p[i][0] * p[(i + 1) % 4][1] - p[(i + 1) % 4][0] * p[i][1] for i in range(4))
    m.quad(*(p if area > 0 else p[::-1]), tint)


def vault(x, y):
    """The low bowstring roof over the hall, bent down at both ends."""
    z = 9.0 - .0215 * (y - 3.3) ** 2
    end = (x + 12.2) * .42 + 9.0 if x < -12.2 else 9.0
    if x < -16.4:
        end = 7.2
    if x > 12.6:
        end = 9.0 - (x - 12.6) * .27
    return min(z, end)


def crown(x, y):
    """The shallow roof of the annex."""
    return min(9.42 - .038 * (x - 11.4) ** 2, 9.42 - max(0, y + 11.5) * .27, 9.42 - max(0, -18 - y) * .25)


def sheet(m, xs, ys, height, tint):
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            up(m, *[(x, y, height(x, y)) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], tint)


def slope(m, x0, x1, low, high, eave=.16):
    """A tiled slope between (y, z) at the eave and (y, z) at the wall."""
    (ya, za), (yb, zb) = low, high
    up(m, (x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb), TILE)
    m.box((x0 + x1) / 2, ya + .05, za - eave, x1 - x0, .1, eave, DARK)
    m.quad((x0, yb, za - eave), (x1, yb, za - eave), (x1, ya + .1, za - eave), (x0, ya + .1, za - eave), PLAIN)
    if not m.detail:
        return
    n = round((x1 - x0) / .42)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        # Rounded cover tiles, drawn as a ridge with two faces.
        p, q = (x, ya - .03, za + .1), (x, yb, zb + .08)
        m.quad((x - .1, ya - .03, za), p, q, (x - .1, yb, zb), RIDGE)
        m.quad(p, (x + .1, ya - .03, za), (x + .1, yb, zb), q, RIDGE)


def rafters(m, x0, x1, y, z):
    if m.detail:
        n = round((x1 - x0) / .62)
        for i in range(n):
            m.box(x0 + (x1 - x0) * (i + .5) / n, y, z, .12, .5, .13, TRIM, top=False)


def disc(m, x, y, z, r, tint):
    n = 12 if m.detail else 8
    ring = [(x + r * cos(2 * pi * i / n), y, z + r * sin(2 * pi * i / n)) for i in range(n)]
    for i in range(1, n - 1):
        m.tri(ring[0], ring[i], ring[i + 1], tint)


def opening(m, w, s, z, width, height, lit=False, panes=3, grille=False):
    """One dark or occupied room window. The same rooms light at both levels."""
    w.panel(s, z, width, height, ROOM if lit else PANE, .05)
    if not m.detail:
        return
    for a in (-1, 1):
        w.panel(s + a * width / 2, z - .05, .09, height + .1, IRON, .08)
    w.panel(s, z + height - .03, width + .1, .08, IRON, .08)
    w.box(s, z - .1, width + .22, .14, .09, TRIM, .04)
    for i in range(1, panes):
        w.panel(s - width / 2 + width * i / panes, z, .035, height, IRON, .075)
    if grille:
        for i in (1, 2):
            w.panel(s, z + height * i / 3, width, .035, IRON, .09)


def hall(m):
    m.quad((WEST, FRONT, 0), (EAST, FRONT, 0), (EAST, FRONT, 7.3), (WEST, FRONT, 7.3), WALL)
    ys = [-1.9, 0, 3.3, 6.6, 8.8, 11, REAR] if m.detail else [-1.9, .7, 3.3, 7.5, REAR]
    xs = [WEST, -16.4, -12.2, 12.6, EAST]
    sheet(m, xs, ys, vault, ROOF)
    # Behind the annex the membrane carries on down to the valley.
    sheet(m, [SIDE + .5, 12.6, EAST], [-5.0, -3.4, -1.9], vault, ROOF)
    for x, out in ((WEST, -1), (EAST, 1)):
        for a, b in zip(ys, ys[1:]):
            p = [(x, a, 0), (x, b, 0), (x, b, vault(x, b)), (x, a, vault(x, a))]
            m.quad(*(p if out > 0 else p[::-1]), PLAIN)
        p = [(x, FRONT, 0), (x, -1.9, 0), (x, -1.9, vault(x, -1.9)), (x, FRONT, 7.2)]
        m.quad(*(p if out > 0 else p[::-1]), PLAIN)
    m.quad((EAST, REAR, 0), (WEST, REAR, 0), (WEST, REAR, 7.2), (EAST, REAR, 7.2), PLAIN)
    m.box(.02, REAR - .1, 6.9, EAST - WEST, .24, .42, PLAIN)
    for x in (WEST + .13, EAST - .13):
        m.box(x, 5.4, 7.0, .26, 14.6, .65, PLAIN)

    # Upper front slope, its ridge band and the end gable.
    slope(m, WEST + .4, SIDE + .55, (-6.75, 7.28), (-2.25, 8.9), .2)
    m.box(-6.1, -2.1, 8.5, 23.6, .3, .62, "c3c7c5", top=DARK)
    for x, wide in ((WEST + .25, .5), (SIDE + .7, .36)):
        for (a, za), (b, zb) in (((-6.7, 7.8), (-2.2, 9.5)), ((-2.2, 9.5), (-.2, 9.7))):
            l, r = x - wide / 2, x + wide / 2
            m.quad((l, b, 7), (l, a, 7), (l, a, za), (l, b, zb), WALL)
            m.quad((r, a, 7), (r, b, 7), (r, b, zb), (r, a, za), WALL)
            m.quad((l, a, za), (r, a, za), (r, b, zb), (l, b, zb), DARK)
        m.quad((x - wide / 2, -6.7, 7), (x + wide / 2, -6.7, 7), (x + wide / 2, -6.7, 7.8), (x - wide / 2, -6.7, 7.8), WALL)
        m.quad((x + wide / 2, -.2, 7), (x - wide / 2, -.2, 7), (x - wide / 2, -.2, 9.7), (x + wide / 2, -.2, 9.7), WALL)
    m.box(WEST + .25, -6.55, 7.3, .6, .4, .85, TRIM)
    rafters(m, WEST + .6, SIDE - .1, -6.3, 6.95)

    w = m.wall((WEST, FRONT), (SIDE, FRONT))
    for x in PILASTERS:
        w.box(x - WEST, 4.4, .5, .16, 2.75, TRIM, .04)
    if m.detail:
        for z in (5.62, 6.86):
            w.panel((SIDE - WEST) / 2, z, SIDE - WEST, .05, LINE, .02)
        for x in (-13.75, -1.95):
            m.beam((x, -6.12, 4.5), (x, -6.12, 7.15), .07, DARK, 5)
    for i, x in enumerate(BAYS):
        opening(m, w, x - WEST, 4.72, 1.65, .82, lit=i == 1, panes=4)
        disc(m, x, FRONT - .05, 6.25, .34, DARK)
    disc(m, PORCH, FRONT - .05, 6.4, .34, DARK)


def aisle(m):
    m.quad((WEST, AISLE, 0), (SIDE, AISLE, 0), (SIDE, AISLE, 3.4), (WEST, AISLE, 3.4), WALL)
    m.quad((WEST, FRONT, 0), (WEST, AISLE, 0), (WEST, AISLE, 3.3), (WEST, FRONT, 4.5), WALL)
    slope(m, WEST, SIDE, (-11.0, 3.36), (FRONT, 4.5))
    rafters(m, WEST + .1, PORCH - 3.2, -10.6, 3.07)
    rafters(m, PORCH + 3.2, SIDE - .1, -10.6, 3.07)
    w = m.wall((WEST, AISLE), (SIDE, AISLE))
    w.box(3.6, 0, 7.2, .14, .5, STONE, .04)
    w.box(16.6, 0, 13.1, .14, .5, STONE, .04)
    for x in (-17.6, -14.2, -6.4, -3.5, -.6, 2.3, 4.9):
        w.box(x - WEST, .5, .3, .14, 2.75, TRIM, .03)
    if m.detail:
        for a, b in ((WEST, PORCH - 2), (PORCH + 2, SIDE)):
            w.panel((a + b) / 2 - WEST, 2.72, b - a, .045, LINE, .02)
    for i, x in enumerate((-15.9, -5, -2.05, .85, 3.6)):
        opening(m, w, x - WEST, 1.25, 1.35, 1.2, lit=i in (1, 3), panes=5, grille=True)
    # Blank notice case beside the entrance.
    w.box(PORCH + 2.65 - WEST, 1.3, .75, .1, 1.25, DARK, .05)


CURVE = [(0, 5.72), (.6, 5.55), (1.2, 5.2), (1.8, 4.8), (2.4, 4.45), (3, 4.2), (3.45, 4.16)]


def porch(m):
    """The entrance roof has a bowed crest and lifted eaves, a karahafu."""
    half = CURVE if m.detail else [CURVE[i] for i in (0, 1, 3, 5, 6)]
    line = [(PORCH - x, z) for x, z in half[::-1]] + [(PORCH + x, z) for x, z in half[1:]]
    y0, y1 = -12.0, FRONT
    for (a, za), (b, zb) in zip(line, line[1:]):
        m.quad((a, y0, za), (b, y0, zb), (b, y1, zb), (a, y1, za), TILE)
        # Dark tile edge over a deep, pale bargeboard.
        m.quad((a, y0, za - .16), (b, y0, zb - .16), (b, y0, zb), (a, y0, za), RIDGE)
        ta, tb = [.42 + .1 * (1 - abs(v - PORCH) / 3.45) for v in (a, b)]
        m.quad((a, y0 + .1, za - ta - .16), (b, y0 + .1, zb - tb - .16),
               (b, y0 + .1, zb - .16), (a, y0 + .1, za - .16), TRIM)
        m.quad((a, y1, za - ta - .16), (b, y1, zb - tb - .16),
               (b, y0 + .1, zb - tb - .16), (a, y0 + .1, za - ta - .16), PLAIN)
    for side in (-1, 1):
        x, z = PORCH + side * 3.45, 4.16
        p = [(x, y0, z - .56), (x, y1, z - .56), (x, y1, z), (x, y0, z)]
        m.quad(*(p if side > 0 else p[::-1]), DARK)
        m.box(x, y0 + .12, z - .02, .24, .3, .24, RIDGE)
    if m.detail:
        # Cover tiles run down from the crest, following the curve.
        for i in range(12):
            y = y0 + .16 + i * .52
            for (a, za), (b, zb) in zip(line, line[1:]):
                m.quad((a, y - .09, za + .01), (b, y - .09, zb + .01), (b, y, zb + .1), (a, y, za + .1), RIDGE)
                m.quad((a, y, za + .1), (b, y, zb + .1), (b, y + .09, zb + .01), (a, y + .09, za + .01), RIDGE)
    m.box(PORCH, (y0 + y1) / 2, 5.66, .34, y1 - y0, .22, RIDGE)
    # Plain ridge-end block, with no crest.
    m.box(PORCH, y0 + .3, 5.7, .84, .44, .72, RIDGE)
    m.box(PORCH, y0 + .3, 6.42, 1.0, .52, .12, DARK)
    for x in (-.4, 0, .4) if m.detail else (0,):
        m.box(PORCH + x, y0 + .3, 6.54, .22 if m.detail else .9, .56, .2, RIDGE)
    for side in (-1, 1):
        for a, z, h in ((.62, 5.6, .5), (1.05, 5.4, .28)):
            m.box(PORCH + side * a, y0 + .3, z, .42, .3, h, RIDGE)

    # Landing, steps and cheek walls.
    m.box(PORCH, (AISLE - 11.3) / 2, 0, 4.6, 11.3 + AISLE, FLOOR, BASE, bottom=False)
    for i in range(4):
        m.box(PORCH, -11.3 - .34 * (i + .5), 0, 4.4, .34, FLOOR - .16 * (i + 1), BASE, bottom=False)
    for side in (-1, 1):
        x = PORCH + side * 2.35
        l, r = x - .16, x + .16
        m.quad((l, -12.85, .12), (r, -12.85, .12), (r, -11.3, .95), (l, -11.3, .95), STONE)
        for e, s in ((l, -1), (r, 1)):
            p = [(e, -12.85, 0), (e, -11.3, 0), (e, -11.3, .95), (e, -12.85, .12)]
            m.quad(*(p if s > 0 else p[::-1]), STONE)
        m.box(x, -11.2, 0, .3, .3, 1.75, TRIM)
        m.box(x, -11.2, 1.75, .36, .36, .16, DARK)
        m.box(PORCH + side * 1.8, -10.98, FLOOR, .3, .3, 2.95, TRIM)
        m.box(PORCH + side * 1.8, -10.98, FLOOR, .4, .4, .14, DARK)
        m.box(PORCH + side * 2.12, -10.98, 3.42, .5, .14, .2, GOLD)
        if m.detail:
            x = PORCH + side * 1.95
            m.rail([(x, -12.75, .1), (x, -12.65, 1.05), (x, -11.5, 1.7), (x, -11.3, 1.7), (x, -11.3, .8)], .03, IRON, 5)
    # Blank name board between the posts.
    m.box(PORCH, -11.1, 3.5, 2.85, .12, .86, GOLD)
    m.box(PORCH, -11.18, 3.6, 2.6, .1, .66, WOOD)
    m.box(PORCH, -10.98, 3.34, 3.7, .2, .16, TRIM)
    # Paneled double doors.
    w = m.wall((PORCH - 1.8, AISLE), (PORCH + 1.8, AISLE))
    w.panel(1.8, FLOOR, 2.75, 2.65, TRIM, .04)
    w.panel(1.8, FLOOR, 2.45, 2.5, DOOR, .07)
    if m.detail:
        w.panel(1.8, FLOOR, .05, 2.5, DARK, .1)
        for s in (1.19, 2.41):
            w.panel(s, 2.7, .84, .42, PANE, .1)
            for i in range(5):
                w.panel(s - .34 + i * .17, 2.7, .04, .42, DOOR, .12)
            for z in (.96, 1.62, 2.54):
                w.panel(s, z, 1.0, .04, "552519", .1)
        for s in (1.69, 1.91):
            w.panel(s, 1.72, .05, .28, GOLD, .13)
        w.box(1.8, 3.38, .5, .2, .1, LAMP, .2)
    m.light(PORCH, -11.7, 3.1, 4.5, "ffca8c")


def annex(m):
    ring = [(SIDE, NORTH), (EAST, NORTH), (EAST, -5.0), (SIDE, -5.0)]
    walls = m.walls(ring)
    for i in (0, 1, 3):
        w = walls[i]
        w.panel(w.length / 2, 0, w.length, 8.0, PLAIN, 0)
    xs = [SIDE, 7.6, 10, 12.8, 15.4, EAST] if m.detail else [SIDE, 8, 11.4, 14.8, EAST]
    ys = [NORTH, -18, -11.5, -8, -5.0]
    sheet(m, xs, ys, crown, ROOF)
    # Walls continue to a coping of nearly even height.
    t = .26
    for x, y, a, b, top in ((11.6, NORTH + t / 2, 12.8, t, 8.8), (EAST - t / 2, -16, t, 11.6, 9.45),
                            (EAST - t / 2, -7.6, t, 5.2, 8.4), (SIDE + t / 2, -13.4, t, 6.4, 9.2),
                            (SIDE + t / 2, -19.2, t, 5.2, 8.35), (SIDE + t / 2, -7.6, t, 5.2, 8.7)):
        m.box(x, y, 7.9, a, b, top - 7.9, PLAIN, top="dcd9d0")
    # Openings away from public photographs are kept simple.
    court = walls[3]                          # runs from the hall to the street end
    for i, s in enumerate((5.6 + 2.0, 11.0, 14.4)):
        opening(m, court, s, 5.1, 1.5, 1.35, lit=i == 1)
        opening(m, court, s, 1.3, 1.5, 1.35, lit=i == 2)
    for i, s in enumerate((2.2, 5.4)):
        opening(m, walls[0], s, 5.1, 1.5, 1.35, lit=i == 0)
        opening(m, walls[0], s, 1.3, 1.5, 1.35)
    opening(m, walls[0], 10.2, 6.75, 1.2, .8)
    for w in (court, walls[0]):
        w.box(w.length / 2, 4.05, w.length, .1, .2, PLAIN, .03)
        w.box(w.length / 2, 0, w.length, .1, .45, STONE, .03)
    # Low service bay at the back corner.
    m.box(14.9, -22.7, 0, 4.2, 1.8, 6.3, PLAIN, top=ROOF, bottom=False)


def equipment(m):
    """Ducts and units placed from the lidar heights."""
    boxes = [(6.3, 6.0, 8.0, 1.0, 8.2, 1.78), (8.3, 1.9, 8.6, 5.0, .9, 1.2), (10.4, 3.0, 8.6, .9, 2.4, 1.2),
             (15.0, 5.2, 7.8, 2.2, 3.6, 2.0), (15.6, 8.7, 7.4, 3.6, 3.4, 2.45), (8.5, -.8, 8.4, 1.2, 1.8, 1.95),
             (-14.1, 11.1, 6.9, 4.0, 2.9, 2.8),
             (13.8, -19.4, 8.7, 2.2, 2.0, 1.4), (13.8, -15.4, 8.8, 6.0, .7, 1.4), (10.8, -15.4, 8.9, 1.8, .9, 2.1),
             (10.2, -19.5, 8.7, 1.0, 1.4, 1.65), (10.8, -4.9, 7.4, 1.6, 1.0, 3.2)]
    for x, y, z, w, d, h in boxes:
        m.box(x, y, z, w, d, h, UNIT, top="cfd2d0", bottom=False)
    for x in (-9.5, -4.5, .4):
        for y in (-.4, 8.0):
            z = vault(x, y) - .1
            m.column(x, y, z, .22, .8, UNIT, 8 if m.detail else 5)


def lantern(m, x, y):
    """A plain garden lantern of stacked stone."""
    n = 6
    m.column(x, y, 0, .38, .25, STONE, n)
    m.column(x, y, .25, .16, .75, STONE, n)
    m.column(x, y, 1.0, .33, .16, STONE, n)
    m.column(x, y, 1.16, .2, .34, LAMP, n)
    m.column(x, y, 1.5, .5, .22, STONE, n, upper=.14)
    m.column(x, y, 1.72, .12, .22, STONE, n, upper=.03)


def court(m):
    m.box((WEST + SIDE) / 2, -16.2, 0, SIDE - WEST, 12, .07, ASPHALT, bottom=False)
    for a, b in ((WEST + .1, -13.6), (-7.8, SIDE - .1)):
        m.box((a + b) / 2, -10.95, 0, b - a, 1.3, .13, "7b7566", bottom=False)
    if m.detail:
        for i in range(5):
            m.box(-5.6 + 2.6 * i, -19.6, .07, .1, 4.4, .02, "dedfda", bottom=False)
    for side in (-1, 1):
        lantern(m, PORCH + side * 3.2, -12.0)
        # Small roofed lantern posts frame the steps.
        x = PORCH + side * 3.75
        m.box(x, -11.5, 0, .1, .1, 3.0, TRIM)
        for s in (-1, 1):
            up(m, (x, -11.95, 3.15), (x, -11.05, 3.15), (x + s * .7, -11.05, 2.82), (x + s * .7, -11.95, 2.82), DARK)
            m.quad(*[(x, -11.95, 3.11), (x + s * .7, -11.95, 2.78), (x + s * .7, -11.05, 2.78), (x, -11.05, 3.11)][::s], PLAIN)
    for x, h in ((-16.6, 2.9), (-5.3, 2.2), (-2.4, 2.6), (2.2, 2.3)):
        m.tree(x, -11.3, .1, h)


def build(m):
    hall(m)
    aisle(m)
    porch(m)
    annex(m)
    equipment(m)
    court(m)
