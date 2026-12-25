"""Magen David Synagogue, Byculla, 1864, with its four-column porch and clock tower.

The origin is the middle of the main block. The front faces east, which is the
negative Y side here, so local +X is north. The plan follows one machine
inferred footprint. Every height is an estimate by eye.
"""
from math import cos, pi, sin, tau

from art import glass, metal, rectangle, standing_seam, warm, washed

HALF, DEEP = 8.5, 14.15           # main block
PORCH = 16.9                      # front edge of the porch roof
WING, WING_END = 11.25, -6.05     # low south wing, set back from the front

PLACE = dict(
    name="Magen David Synagogue",
    at=[72.8321142, 18.966952],
    angle=90.5,
    group="attraction",
    view=[0, -4, 10, 20.1, 62, -62],
    detail=60,
    replace=[[[-5.1, -16.9], [5.1, -16.9], [5.1, -14.15], [8.5, -14.15], [8.5, 14.15],
              [-11.25, 14.15], [-11.25, -6.05], [-8.5, -6.05], [-8.5, -14.15], [-5.1, -14.15]]],
    lot=dict(ground=[-12.3, -18.6, 9.6, 15.2], surface="plaza"),
)

BLUE = washed("86bfdb")
DEEPER = washed("6eabcb")
WHITE = washed("eef0ec")
STEP = "d9d6cd"
SHUTTER = "7d3f2d"
SLAT = "65301f"
FRAME = "8a4a34"
PANE = glass("43332f")
LAMP = warm("5b4238")
ROOF = standing_seam("8b9ca4")
DECK = "b9bdba"
IRON = metal("4a4d50")

FLOOR = .5
WALL = 9.6                        # underside of the main cornice
RAIL = 11.0                       # top of the parapet
SIDE = [-11.9, -7.95, -3.97, 0, 3.97, 7.95, 11.9]


def band(m, x, y, w, d, z, h, tint, out=0., top=None):
    m.box(x, y, z, w + 2 * out, d + 2 * out, h, tint, top=top)


def arched(m, w, s, z, width, h, lit=False):
    """Round-headed shuttered window in a square white surround."""
    n = 10 if m.detail else 4
    w.panel(s, z - .2, width + .62, h + .62, WHITE, .05)
    if m.detail:
        w.panel(s, z - .02, width + .36, h + .46, BLUE, .07)
        w.arch(s, z - .02, width + .3, h + .17, WHITE, .09, n)
    w.arch(s, z, width, h, LAMP if lit else PANE, .12, n)
    if m.detail:
        w.box(s, z - .3, width + .8, .24, .14, WHITE, .06)
        spring = h - width / 2
        for u in (-width / 2 + .05, 0, width / 2 - .05):
            w.panel(s + u, z, .1, spring, FRAME, .15)
        for v in (0, spring * .48, spring - .1):
            w.panel(s, z + v, width, .1, FRAME, .16)


def door(m, w, s, z, width, h, open_=False, hood=False):
    w.panel(s, z, width + .44, h + .24, WHITE, .05)
    w.panel(s, z, width, h, LAMP if open_ else SHUTTER, .09)
    if hood:
        w.box(s, z + h + .5, width + .9, .4, .16, WHITE, .1)
        w.panel(s, z + h + .24, width + .5, .26, BLUE, .06)
    if not m.detail:
        return
    if open_:
        w.panel(s, z + h - .95, width, .95, FRAME, .11)
        w.panel(s, z + h - 1.02, width, .1, SLAT, .13)
        for side in (-1, 1):
            w.panel(s + side * (width / 2 - .16), z, .32, h - .95, SHUTTER, .11)
    else:
        w.panel(s, z, .07, h, SLAT, .12)
        for i in range(1, 9):
            w.panel(s, z + h * i / 9, width - .2, .09, SLAT, .115)


def pilaster(m, w, s, z, top, width=.86, leafy=True):
    """White-edged blue strip with a tall leafy capital, kept as plain blocks."""
    w.box(s, z, width, .24, top - z, BLUE, .05)
    if m.detail:
        w.box(s, z, width + .26, .4, .5, WHITE, .05)
        for side in (-1, 1):
            w.panel(s + side * (width / 2 - .09), z + .5, .1, top - z - 1.5, WHITE, .19)
        w.panel(s, top - 1.1, width - .08, .1, WHITE, .19)
    if leafy:
        w.box(s, top - .95, width + .1, .34, .72, DEEPER, .06)
        w.box(s, top - .23, width + .4, .5, .23, WHITE, .06)
        if m.detail:
            for i in range(3):
                w.box(s + (i - 1) * .3, top - .85, .18, .12, .42, BLUE, .26)


def column(m, x, y, z, top):
    """Slender fluted shaft, white necking and a spreading capital."""
    m.box(x, y, z, 1.06, 1.06, .3, WHITE, bottom=False)
    n = 24 if m.detail else 8
    r0, r1 = .43, .36

    def ring(r):
        cut = .92 if m.detail else 1
        return [(x + r * (cut if i % 2 else 1) * cos(tau * i / n),
                 y + r * (cut if i % 2 else 1) * sin(tau * i / n)) for i in range(n)]

    m.prism(ring(r0), z + .3, top - .5, BLUE, cap=False, roof=ring(r1))
    if m.detail:
        m.lathe(x, y, [(.5, z + .3), (.52, z + .42), (.43, z + .55)], WHITE, 14)
        m.lathe(x, y, [(.37, top - 1.35), (.46, top - 1.25), (.46, top - 1.15), (.37, top - 1.05)], WHITE, 14)
        for side in (-1, 1):
            m.beam((x + side * .42, y - .42, top - .33), (x + side * .42, y + .42, top - .33), .15, BLUE, 8)
    m.column(x, y, top - .5, .37, .3, WHITE, 12 if m.detail else 6, upper=.56, cap=False)
    m.box(x, y, top - .2, 1.12, 1.12, .2, WHITE)


def front(m):
    y = -DEEP
    w = m.wall((-HALF, y), (HALF, y))
    for x in (-8.02, -4.8, -1.55, 1.55, 4.8, 8.02):
        pilaster(m, w, HALF + x, FLOOR, 8.2)
    for x in (-6.42, -3.15, 0, 3.15, 6.42):
        arched(m, w, HALF + x, 5.15, 1.25, 2.35, lit=x in (0, 3.15))
        inner = abs(x) < 4
        door(m, w, HALF + x, FLOOR if inner else .15, 1.55 if inner else 1.75,
             3.0 if inner else 3.35, open_=x in (-3.15, 0), hood=inner)
    if m.detail:
        w.panel(HALF, 4.72, 2 * HALF - .4, .13, WHITE, .04)
        for x in (-6.42, 6.42):
            w.panel(HALF + x, 4.28, 2.1, .1, WHITE, .045)


def porch(m):
    y0, y1 = -PORCH, -DEEP
    mid, d = (y0 + y1) / 2, y1 - y0
    m.box(0, mid - .05, 0, 10.4, d + .1, FLOOR, STEP, bottom=False)
    for i in range(2):
        m.box(0, y0 - .25 - .3 * (1 - i) / 2, 0, 9.4, .5 + .3 * (1 - i), FLOOR * (i + 1) / 3, STEP, bottom=False)
    for x in (-4.6, -1.55, 1.55, 4.6):
        column(m, x, y0 + .56, FLOOR, 8.2)
    # Flat roof. The upper blue band is left as a blank sign panel.
    m.box(0, mid, 8.2, 10.2, d, .85, WHITE, top=False)
    m.box(0, mid - .04, 9.05, 10.36, d + .08, .12, WHITE)
    m.box(0, mid, 9.17, 10.2, d, 1.13, BLUE, top=False, bottom=False)
    m.box(0, mid + .2, 10.3, 10.75, d + .95, .16, WHITE)
    m.box(0, mid + .2, 10.46, 10.5, d + .7, .16, WHITE, top=DECK)
    w = m.wall((-5.1, y0), (5.1, y0))
    if m.detail:
        w.panel(5.1, 8.6, 10.2, .06, "cfd6d4", .02)
    # Blank twin round-headed tablets, without any inscription.
    for side in (-1, 1):
        w.arch(5.1 + side * .31, 8.35, .6, 1.05, WHITE, .2, 8 if m.detail else 4)
    if m.detail:
        w.box(5.1, 8.27, 1.4, .3, .1, WHITE, .1)
        w.box(5.1, 8.37, 1.22, .19, .72, "d3d8d4", .09)
    m.light(0, -15.4, 7.6, 6, "ffd9a0")


def body(m):
    m.box(0, 0, 0, 2 * HALF, 2 * DEEP, WALL, BLUE, top=False, bottom=False)
    band(m, 0, 0, 2 * HALF, 2 * DEEP, 0, FLOOR, WHITE, .1)
    band(m, 0, 0, 2 * HALF, 2 * DEEP, 8.2, .62, WHITE, .16)
    band(m, 0, 0, 2 * HALF, 2 * DEEP, WALL - .02, .2, WHITE, .62)
    band(m, 0, 0, 2 * HALF, 2 * DEEP, WALL + .18, .16, WHITE, .76)
    if m.detail:
        band(m, 0, 0, 2 * HALF, 2 * DEEP, 8.95, .1, WHITE, .1)
        for i in range(27):
            y = -13.6 + 27.2 * i / 26
            for side in (-1, 1):
                m.box(side * (HALF + .3), y, 9.26, .6, .3, .32, WHITE, top=False)
        for i in range(16):
            x = -8.0 + 16 * i / 15
            m.box(x, DEEP + .3, 9.26, .3, .6, .32, WHITE, top=False)
            if abs(x) > 5.3:
                m.box(x, -DEEP - .3, 9.26, .3, .6, .32, WHITE, top=False)
    # Parapet, open to the pitched roof behind it.
    t = .4
    low = WALL + .34
    for x, y, w, d in ((0, -DEEP + t / 2, 2 * HALF, t), (0, DEEP - t / 2, 2 * HALF, t),
                       (-HALF + t / 2, 0, t, 2 * DEEP - 2 * t), (HALF - t / 2, 0, t, 2 * DEEP - 2 * t)):
        m.box(x, y, low, w, d, RAIL - .16 - low, BLUE, top=False, bottom=False)
        m.box(x, y, RAIL - .16, w + (.2 if w > 1 else .1), d + (.2 if d > 1 else .1), .16, WHITE)
    if m.detail:
        for x in (-1, 1):
            for y in (-1, 1):
                m.box(x * (HALF - .35), y * (DEEP - .35), low, .8, .8, RAIL - low + .06, WHITE)
    # Low hipped roof, broken in front by the tower.
    a, b, ridge = HALF - t, DEEP - t, 12.7
    z = 10.1
    c = [(-a, -b), (a, -b), (a, b), (-a, b)]
    p, q = (0, -b + 7), (0, b - 7)
    m.quad((*c[1], z), (*c[2], z), (*q, ridge), (*p, ridge), ROOF)
    m.quad((*c[3], z), (*c[0], z), (*p, ridge), (*q, ridge), ROOF)
    m.tri((*c[0], z), (*c[1], z), (*p, ridge), ROOF)
    m.tri((*c[2], z), (*c[3], z), (*q, ridge), ROOF)
    if m.detail:
        m.beam((*p, ridge), (*q, ridge), .1, "a3b1b7", 5)


def sides(m):
    """Regular bays that repeat the front. Their real count is not known."""
    north = m.wall((HALF, -DEEP), (HALF, DEEP))
    south = m.wall((-HALF, DEEP), (-HALF, -DEEP))
    west = m.wall((HALF, DEEP), (-HALF, DEEP))
    for w, facing in ((north, 1), (south, -1)):
        for i, y in enumerate(SIDE):
            s = DEEP + facing * y
            arched(m, w, s, 5.15 if facing > 0 or y < -7 else 5.6, 1.25,
                   2.35 if facing > 0 or y < -7 else 1.95, lit=(facing, i) in ((1, 1), (1, 4), (-1, 2), (-1, 5)))
            if facing > 0 or y < -9:
                door(m, w, s, .5, 1.45, 2.9)
        for i in range(8):
            y = -13.7 + 27.4 * i / 7
            s = DEEP + facing * y
            clear = facing > 0 or y < -7
            pilaster(m, w, s, FLOOR if clear else 5.3, 8.2, .7)
        if m.detail and facing > 0:
            w.panel(DEEP, 4.72, 2 * DEEP - .4, .13, WHITE, .04)
    for i, x in enumerate((-6.4, 6.4)):
        arched(m, west, HALF + x, 5.15, 1.25, 2.35, lit=i == 1)
        door(m, west, HALF + x, .5, 1.45, 2.9)
    for x in (-8.02, -4.4, 4.4, 8.02):
        pilaster(m, west, HALF + x, FLOOR, 8.2, .7)


def wing(m):
    x0, x1 = -WING, -HALF
    x, w = (x0 + x1) / 2, x1 - x0
    y, d = (WING_END + DEEP) / 2, DEEP - WING_END
    m.box(x, y, 0, w, d, 4.1, BLUE, top=False, bottom=False)
    m.box(x - .05, y, 0, w + .1, d + .2, .4, WHITE, bottom=False)
    m.box(x - .15, y, 3.95, w + .3, d + .6, .2, WHITE)
    m.box(x, y, 4.15, w, d, .75, BLUE, top=False, bottom=False)
    m.box(x - .06, y, 4.9, w + .12, d + .24, .14, WHITE, top=DECK)
    f = m.wall((x0, WING_END), (x1, WING_END))
    door(m, f, w / 2 + .1, .15, 1.25, 2.95)
    pilaster(m, f, .3, .4, 3.95, .5, False)
    s = m.wall((x0, DEEP), (x0, WING_END))
    for i in range(5):
        door(m, s, d * (i + .5) / 5, .4, 1.3, 2.7)
    for i in range(6):
        pilaster(m, s, .35 + (d - .7) * i / 5, .4, 3.95, .5, False)


def stage(m, y, z, top, half, eave, cap=.42):
    """One tower stage with corner strips and a projecting cornice."""
    m.box(0, y, z, 2 * half, 2 * half, top - z, BLUE, top=False, bottom=False)
    m.box(0, y, top - .28, 2 * half + .24, 2 * half + .24, .28, WHITE, top=False)
    m.box(0, y, top, 2 * (half + eave), 2 * (half + eave), cap * .55, BLUE)
    m.box(0, y, top + cap * .55, 2 * (half + eave) + .16, 2 * (half + eave) + .16, cap * .45, WHITE)
    ring = rectangle(0, y, 2 * half, 2 * half)
    walls = m.walls(ring)
    e = half * .3
    for w in walls:
        for s in (e / 2 + .04, 2 * half - e / 2 - .04):
            w.panel(s, z, e, top - z - .28, WHITE, .05)
            if m.detail:
                w.panel(s, z + .35, e * .56, top - z - .95, DEEPER, .08)
    return walls


def tower(m):
    y = -DEEP + 2.5               # just behind the front wall
    m.box(0, y, 9.9, 4.5, 4.5, 1.5, WHITE, bottom=False)
    faces = stage(m, y, 11.4, 16.2, 2.1, .42, .55)
    for i, w in enumerate(faces):
        w.panel(2.1, 11.5, 2.2, 4.0, WHITE, .05)
        w.panel(2.1, 11.6, 1.86, 3.66, BLUE, .08)
        w.panel(2.1, 11.75, 1.36, 3.0, LAMP if i == 0 else PANE, .12)
        if m.detail:
            for u in (-.64, -.22, .22, .64):
                w.panel(2.1 + u, 11.75, .08, 3.0, FRAME, .15)
            for v in range(6):
                w.panel(2.1, 11.75 + v * .584, 1.36, .08, FRAME, .16)
    # White corner and centre blocks stand on each cornice.
    def blocks(z, reach, size, h):
        for a in (-1, 1):
            for b in (-1, 1):
                m.box(a * reach, y + b * reach, z, size, size, h, WHITE, bottom=False)
    blocks(16.75, 2.02, .55, .55)
    faces = stage(m, y, 16.75, 19.8, 1.6, .34)
    for w in faces:
        w.box(1.6, 16.75, .8, .5, .6, WHITE, .2)
        if m.detail:
            w.clock(1.6, 18.35, .62, .1, face=washed("f4f1e6"), ink="3a3f44", hour=3, minute=30)
        else:
            w.panel(1.6 , 17.8, 1.1, 1.1, "e4e2d8", .1)
    blocks(20.22, 1.52, .42, .4)
    faces = stage(m, y, 20.22, 22.5, 1.25, .28, .36)
    for w in faces:
        w.panel(1.25, 20.75, 1.0, 1.2, WHITE, .06)
        w.panel(1.25, 20.8, .8, 1.05, "2f3439", .1)
    blocks(22.86, 1.12, .42, .62)
    m.box(0, y, 22.86, 1.7, 1.7, .5, BLUE, bottom=False)
    m.box(0, y, 23.36, .95, .95, 1.15, WHITE, bottom=False)
    if m.detail:
        for w in m.walls(rectangle(0, y, .95, .95)):
            w.panel(.475, 23.5, .5, .85, BLUE, .03)
    m.box(0, y, 24.51, 1.3, 1.3, .16, WHITE)
    m.prism(rectangle(0, y, 1.1, 1.1), 24.67, 24.95, DEEPER, cap=False, roof=[(0, y)] * 4)
    m.beam((0, y, 24.85), (0, y, 26.3), .045 if m.detail else .07, IRON, 5 if m.detail else 3)


def build(m):
    body(m)
    front(m)
    porch(m)
    sides(m)
    wing(m)
    tower(m)
