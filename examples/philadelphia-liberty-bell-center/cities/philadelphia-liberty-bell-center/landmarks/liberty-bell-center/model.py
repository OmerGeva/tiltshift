"""Liberty Bell Center, Independence Mall: a long brick and glass hall, a low
curved link and the tapered glass chamber that turns toward Independence Hall.

The long axis is Y, with Market Street to the north and Chestnut to the south.
Roof outlines and heights follow federal lidar. Zero is the middle grade of a
site that rises about 1.2 m from north to south.
"""
from math import hypot

from art import (ashlar, brass, brick, clear_glass, glass, metal,
                 standing_seam, warm, washed)

CHAMBER = [(-9.5, -47.4), (-1.9, -60.1), (7.7, -57.0), (3.1, -41.77)]
LINK = [(4.9, -36.9), (-7.2, -36.9), (-8.7, -39.0), (-10.3, -41.0), (-12.0, -43.0), (-13.2, -45.2),
        (-14.0, -47.0), (-14.1, -49.5), (-13.6, -51.6), (-12.2, -51.2), (-8.45, -49.15),
        (-9.5, -47.4), (3.1, -41.77), (3.95, -41.4)]
HALL = [-7.95, -36.9, 7.95, 33.05]

PLACE = dict(
    name="Liberty Bell Center", at=[-75.15020781, 39.94997803], angle=-9.58, group="attraction",
    view=[1, -18, 3, 19.0, 57, -46], detail=60,
    replace=[[(HALL[0], HALL[1]), (HALL[2], HALL[1]), (HALL[2], HALL[3]), (HALL[0], HALL[3])],
             LINK[::-1], CHAMBER],
    lot=dict(ground=[(-11.7, 34.2), (-11.7, -38.5), (-15.2, -44.5), (-15.2, -62.8), (-1.5, -64.0), (9.3, -60.4),
                     (9.3, -45.0), (11.6, -44.6), (11.6, 34.2)], surface="plaza"),
)

BRICK = brick("a06d58")
SHADE = brick("845a4a")
GRANITE = ashlar("8f9494")
COPING = ashlar("b5b6b0")
ROOF = standing_seam("7d8b7d")
RIDGE = metal("93a094")
RIM = metal("a7afa5")
STEEL = metal("d6d9d6")
FRAME = metal("a9b0b1")
WOOD = "9b7050"
PANE = glass("4d6168")
LAMP = warm("56676b")
BACK = glass("3a4b52")
CLEAR = clear_glass("b6d2d3")
MARBLE = washed("e6dfd0")
CEILING = washed("a87a52")
INSIDE = washed("b9b2a4")
BRONZE = brass("6d5138")

EAVE, PEAK, SPRING = 6.92, 8.2, 4.25
STEP = 5.90
FRAMES = [30.58 - STEP * k for k in range(12)]
OPEN = FRAMES[2] - STEP / 2           # the north bays are an outdoor room
RIM_Z = 10.7


def up(a, b, z, top, tint, m):
    m.quad((*a, z), (*b, z), (*b, top), (*a, top), tint)


def lit_room(side, k, part):
    """The same occupied rooms at each level of detail."""
    return (k * 7 + (3 if side > 0 else 0) + part * 5) % 11 < 2


def hall_side(m, side):
    """One long front. Local wall distance runs along the frames."""
    x = side * 6.75
    south, north = HALL[1] + .6, OPEN
    a, b = ((x, south), (x, north)) if side > 0 else ((x, north), (x, south))
    w = m.wall(a, b)

    def at(y):
        return y - south if side > 0 else north - y
    w.panel(w.length / 2, 0, w.length, SPRING, PANE if side > 0 else SHADE, 0)
    # Clerestory above the trellis, set back under the eaves.
    w.panel(w.length / 2, SPRING, w.length, EAVE - SPRING, BACK, 0)
    w.box(w.length / 2, SPRING - .28, w.length, .34, .34, STEEL, .14)
    for k, y in enumerate(FRAMES):
        inside = y < OPEN
        if inside:
            top = 3.9
            w.box(at(y), 0, 1.75, 1.05, top, BRICK, .3)
            if m.detail:
                w.panel(at(y), SPRING, .2, EAVE - SPRING, STEEL, .05)
            if k < 11 and y - STEP / 2 > south:
                mid = at(y - STEP / 2)
                if side > 0:
                    for j in (-1, 0, 1):
                        if lit_room(side, k, j + 1):
                            w.panel(mid + j * 1.36, .12, 1.25, 2.7, LAMP, .03)
                    if m.detail:
                        w.panel(mid, 2.86, 4.2, .11, STEEL, .06)
                    for j in (-.68, .68) if m.detail else ():
                        w.panel(mid + j, 0, .09, SPRING - .3, STEEL, .07)
                elif k % 3 != 1:
                    for j in (-1.6, 1.6):
                        w.panel(mid + j, .5, .7, 3.0, LAMP if lit_room(side, k, int(j)) else PANE, .04)
                for j in (-1, 0, 1):
                    if lit_room(side, k + 4, j + 1):
                        w.panel(mid + j * 1.95, SPRING + .2, 1.8, 2.1, LAMP, .03)
                    if m.detail and j:
                        w.panel(mid + j * .98, SPRING, .08, EAVE - SPRING, STEEL, .06)
        else:
            m.box(side * 7.05, y, 0, 1.05, 1.75, 3.9, BRICK)
            m.box(side * 6.75, y, 3.9, .22, .22, EAVE - 3.95, STEEL)
    if side > 0:
        w.box(w.length / 2, 0, w.length, .22, .18, GRANITE, .08)
    m.box(side * 6.9, (OPEN + HALL[3] - .5) / 2, SPRING - .28, .34, HALL[3] - .5 - OPEN, .34, STEEL)


def trellis(m, side, south, north, arms, reach):
    """White steel sunshade: paired arms with long slats across them."""
    for y in arms:
        for d in (-.28, .28) if m.detail else (0,):
            m.box(side * (7.0 + reach) / 2, y + d, 4.02, reach - 7.0, .1 if m.detail else .26, .17, STEEL)
        if m.detail:
            m.beam((side * 7.2, y, 3.0), (side * 9.6, y, 4.03), .05, STEEL, 4)
    rails = 7 if m.detail else 3
    for i in range(rails):
        x = side * (8.25 + (reach - 8.45) * i / (rails - 1))
        m.box(x, (south + north) / 2, 4.2, .13 if m.detail else .3, north - south, .08, STEEL, bottom=m.detail)


def hall(m):
    w, s, e, n = HALL
    for side in (-1, 1):
        hall_side(m, side)
    # Two broad seamed slopes over a pale wood soffit.
    m.quad((e, s, EAVE), (e, n, EAVE), (0, n, PEAK), (0, s, PEAK), ROOF)
    m.quad((w, n, EAVE), (w, s, EAVE), (0, s, PEAK), (0, n, PEAK), ROOF)
    m.quad((w, n, EAVE - .2), (0, n, PEAK - .2), (0, s, PEAK - .2), (w, s, EAVE - .2), WOOD)
    m.quad((0, n, PEAK - .2), (e, n, EAVE - .2), (e, s, EAVE - .2), (0, s, PEAK - .2), WOOD)
    m.box(0, (s + n) / 2, PEAK - .03, .36, n - s, .1, RIDGE)
    up((e, s), (e, n), EAVE - .2, EAVE, RIM, m)
    up((w, n), (w, s), EAVE - .2, EAVE, RIM, m)
    for y, flip in ((s, 1), (n, -1)):
        for a, za, b, zb in ((w, EAVE, 0, PEAK), (0, PEAK, e, EAVE)):
            q = [(a, y, za - .2), (b, y, zb - .2), (b, y, zb), (a, y, za)]
            m.quad(*(q if flip > 0 else q[::-1]), RIM)
    # South gable and the wall behind the outdoor room, both facing out.
    for y, sign, base in ((s + .6, 1, SHADE), (OPEN, -1, BRICK)):
        a, b = (-6.75 * sign, y), (6.75 * sign, y)
        up(a, b, 0, SPRING, base, m)
        up(a, b, SPRING, EAVE, BACK, m)
        m.tri((*a, EAVE), (*b, EAVE), (0, y, PEAK - .22), BACK)
        face = m.wall(a, b)
        face.box(6.75, SPRING - .1, 13.5, .3, .22, STEEL, .1)
        for j in range(1, 6) if m.detail else (3,):
            face.panel(13.5 * j / 6, SPRING, .1, EAVE - SPRING, STEEL, .05)
    north = m.wall((6.75, OPEN), (-6.75, OPEN))
    north.panel(6.75, 0, 4.4, 2.9, PANE, .05)
    north.panel(6.0, .1, 1.35, 2.6, LAMP, .08)
    north.panel(6.75, 2.9, 4.6, .14, STEEL, .09)
    if m.detail:
        for j in (-2.2, -.75, .75, 2.2):
            north.panel(6.75 + j, 0, .1, 2.95, STEEL, .1)
    # Low plinths where the open bays meet the walk.
    m.box(-6.95, (OPEN + n) / 2, 0, .5, n - OPEN - 1.5, .55, GRANITE)
    for y in (FRAMES[0], FRAMES[2]):
        m.light(0, y, 1.8, 4.6, "ffd6a0")


def link(m):
    ring = LINK[::-1]
    m.prism(ring, 4.6, 4.88, RIM, "89877c", bottom=True)
    # Glass strip above a battered granite wall that curves out into the garden.
    inner = [(4.3, -36.9), (3.3, -41.4), (-9.3, -47.0), (-8.6, -49.0), (-12.0, -50.6), (-13.2, -51.2),
             (-13.1, -47.2), (-12.3, -45.4), (-11.2, -43.4), (-9.6, -41.4), (-8.0, -39.3), (-6.6, -36.9)]
    m.prism(inner[::-1], 0, 4.62, BACK, cap=False)
    path = [(-6.9, -36.9), (-8.3, -39.3), (-9.9, -41.5), (-11.5, -43.5), (-12.6, -45.5), (-13.1, -47.3),
            (-13.1, -51.4), (-13.0, -56.0), (-13.1, -61.7)]
    for a, b in zip(path, path[1:]):
        w = m.wall(b, a)
        w.box(w.length / 2, 0, w.length + .12, .55, 3.42, GRANITE)
        w.box(w.length / 2, 3.42, w.length + .14, .75, .18, COPING)
    m.box(-10.9, -51.9, 3.35, 3.9, 1.5, .24, RIM, -.5)
    east = m.wall((3.3, -41.4), (4.3, -36.9))
    east.box(1.0, 0, 1.4, .8, 4.4, BRICK, .15)
    east.panel(3.1, .1, 1.7, 2.7, LAMP, .06)


def screen(m, w):
    """Brick piers below, horizontal louvers above and between them."""
    n = 5
    length = w.length
    w.panel(length / 2, 0, length, RIM_Z - .3, BACK, 0)
    for i in range(n):
        s = 1.35 + (length - 3.7) * i / (n - 1)
        w.box(s, 0, 1.25, .75, 4.75, BRICK, .2)
    rows = 17 if m.detail else 8
    height = 5.55
    for i in range(rows):
        z = 4.95 + height * i / rows
        w.box(length / 2, z, length - .9, .16, height / rows * (.42 if m.detail else .5), STEEL, .62)
    if m.detail:
        for i in range(8):
            w.panel(length / 2, .7 + i * .5, length - 1.2, .13, STEEL, .12)
    for i in range(n + 1) if m.detail else (0, n):
        s = .45 + (length - .9) * i / n
        w.box(s, 4.7, .16, .24, 5.85, FRAME, .48)
    w.box(length / 2, 4.68, length - .5, .5, .2, FRAME, .45)


def fins(m, w):
    """Tall paired steel posts at each side of the Bell window."""
    for s, d in ((-.35, -1), (w.length + .35, 1)):
        w.box(s, 0, .42, .5, 10.95, FRAME, .1)
        w.box(s, 0, .34, .42, 11.5, FRAME, 1.85)
        for z in (4.9, 7.8, 10.35) if m.detail else (4.9, 10.35):
            w.box(s, z, .5, 2.5, .16, STEEL, 1.05)
        rows = 13 if m.detail else 4
        for i in range(rows):
            w.box(s, 5.2 + 5.0 * i / rows, .1, 1.35, .17 if m.detail else .55, STEEL, .98)
        w.box(s + d * .25, 11.0, .3, .9, .14, STEEL, 2.0)


def bell_window(m, w):
    """Point-fixed clear glass, below an open grille that shades the Bell."""
    length = w.length
    w.panel(length / 2, .3, length - .4, 9.5, CLEAR, 0)
    w.box(length / 2, 0, length, .5, .3, GRANITE, .05)
    w.box(length / 2, 9.8, length, .4, .9, RIM, 0)
    for i in range(1, 6):
        w.box(length * i / 6, .3, .05 if m.detail else .08, .06, 9.5, FRAME, .06)
    for i in range(1, 5) if m.detail else ():
        w.box(length / 2, .3 + 1.9 * i, length - .4, .05, .04, FRAME, .07)
    # Sloping arms with slats, open to the sky between them.
    for i in range(6):
        s = .3 + (length - .6) * i / 5
        m.beam(w.pt(s, 10.5, .1), w.pt(s, 10.2, 2.65), .1, STEEL, 4)
    count = 11 if m.detail else 5
    for i in range(count):
        t = (i + .5) / count
        w.box(length / 2, 10.58 - .3 * t, length, .11 if m.detail else .2, .07, STEEL, .15 + 2.5 * t)


def bell(m):
    """A plain small Bell with its timber yoke, between two steel stands."""
    x, y, base = 1.4, -53.9, 1.0
    n = 16 if m.detail else 8
    profile = [(.6, 0), (.58, .1), (.47, .26), (.4, .5), (.36, .75), (.29, .88), (0, .94)]
    if not m.detail:
        profile = [profile[i] for i in (0, 2, 4, 6)]
    m.lathe(x, y, [(r, base + z) for r, z in profile], BRONZE, n)
    m.box(x, y, base + .96, 1.55, .3, .42, "4a372b", .32)
    for d in (-.88, .88):
        m.box(x + d * .95, y + d * .315, 0, .1, .16, base + 1.3, STEEL, .32)


def chamber(m):
    west, south, east, north = m.walls(CHAMBER)
    m.cap(CHAMBER, .12, "bdb7aa")
    for w in (west, east):
        screen(m, w)
        # Interior face, visible through the Bell window.
        a, b = w.xy(.2, -.25), w.xy(w.length - .2, -.25)
        up(b, a, .12, RIM_Z - .5, INSIDE, m)
    a, b = north.xy(0, -.25), north.xy(north.length, -.25)
    up(b, a, .12, 4.8, INSIDE, m)
    up(b, a, 4.8, RIM_Z - .5, BACK, m)
    north.panel(north.length / 2, 4.88, north.length, RIM_Z - 5.18, PANE, 0)
    for i in range(8):
        north.panel(.15 + (north.length - .3) * i / 7, 4.88, .16, RIM_Z - 4.95, STEEL, .06)
    for z in (5.0, 7.7, 10.35):
        north.panel(north.length / 2, z, north.length, .15, STEEL, .07)
    # Two tall marble walls embrace the Bell.
    for pts in ([(-3.9, -50.2), (-2.7, -53.2), (-.75, -56.2)], [(3.0, -48.6), (4.0, -51.6), (4.7, -54.9)]):
        for a, b in zip(pts, pts[1:]):
            m.wall(a, b).box(hypot(b[0]-a[0], b[1]-a[1]) / 2, .12, hypot(b[0]-a[0], b[1]-a[1]) + .1, .35, 4.45, MARBLE)
    bell(m)
    bell_window(m, south)
    fins(m, south)
    # Flat metal rim and a shallow hipped roof behind it.
    cx, cy = -.4, -51.7
    inner = [(cx + (x - cx) * .87, cy + (y - cy) * .89) for x, y in CHAMBER]
    m.sides(CHAMBER, RIM_Z - .3, CHAMBER, RIM_Z, RIM)
    m.cap(CHAMBER, RIM_Z, RIM, [inner[::-1]])
    ceiling = [(*p, RIM_Z - .5) for p in CHAMBER]
    m.quad(*ceiling[::-1], CEILING)
    a, b, c, d = [(*p, RIM_Z) for p in inner]
    p, q = (-1.9, -48.0, 11.6), (.1, -52.1, 11.6)
    m.quad(a, b, q, p, ROOF)
    m.tri(b, c, q, ROOF)
    m.quad(c, d, p, q, ROOF)
    m.tri(d, a, p, ROOF)
    for e, f in ((a, p), (d, p), (b, q), (c, q), (p, q)) if m.detail else ():
        m.beam(e, f, .08, RIDGE, 4)
    m.light(1.4, -54.2, 3.0, 7.5, "ffe2b8")
    m.light(*south.xy(south.length / 2, 1.5), .8, 6.5, "ffdcae")


def build(m):
    hall(m)
    trellis(m, 1, -43.4, 32.8, FRAMES + [FRAMES[-1] - STEP], 10.5)
    for x in (8.4, 10.1):
        m.column(x, FRAMES[-1] - STEP, 0, .09, 4.05, STEEL, 6)
    for south, north in ((15.9, 32.8), (-2.0, 9.8), (-19.7, -8.0), (-37.2, -26.0)):
        count = round((north - south) / (STEP / 2))
        arms = [south + .6 + (north - south - 1.2) * i / count for i in range(count + 1)]
        trellis(m, -1, south, north, arms if m.detail else arms[::3], 10.4)
    for i in (3, 6, 9):
        m.light(8.4, FRAMES[i], 2.6, 4.2, "ffd29a")
    link(m)
    chamber(m)
