"""The Sanctuary, the former First United Methodist Church in Seattle, 1910.

The origin is under the dome. Fifth Avenue is on the negative Y side and
Marion Street on the positive X side. Zero is the Fifth Avenue sidewalk.
Extents and heights follow the 2021 federal lidar.
"""
from math import cos, pi, sin, sqrt, tau

from art import (ashlar, brick, circle, clay, edges, glass, metal, rectangle, warm)

PLACE = dict(
    name="The Sanctuary",
    at=[-122.33127368, 47.60548203],
    angle=121.4,
    group="attraction",
    view=[1, -1, 9, 19.35, 50, -149],
    detail=60,
    replace=[[-15.3, -15.6, 15.5, 17.9]],
    lot=dict(ground=[-15.6, -19.5, 16.2, 18.3], surface="plaza"),
)

BRICK = brick("b8a08d")
SHADE = brick("a28a79")
CREAM = "ddcebb"                     # terra cotta
STONE = ashlar("d5c5b2")
VINE = "b09b87"                      # shadowed relief on the cornices
GRANITE = ashlar("bdb6ac")
TILE = clay("8f4a3c")
COPPER = "7fa394"
PIPE = "5f7d72"
DECK = "a39d95"
PLANT = "92938f"
OLIVE = "6c6a3e"
PANE = glass("4d5a5e")
STAIN = glass("6d7c78")
LAMP = warm("7b8078")                # the same art glass, lit from the hall

EAST, WEST = -15.6, 17.9             # faces of the long arm
NORTH, SOUTH = 15.5, -15.4
ARM = 8.9                            # half the width of each arm
LANDING = 2.2
ROOF, SHOULDER, PEAK = 15.7, 16.5, 17.7
LOW, PARAPET = 10.2, 10.5            # corner pavilions


def grown(r, d):
    a, b, c, e = r
    return [(a - d, b - d), (c + d, b - d), (c + d, e + d), (a - d, e + d)]


def tray(m, ring, inner, z, top, roof, tint, cope=CREAM):
    """Walls, a parapet with real thickness, and the roof sunk behind it."""
    m.sides(ring, z, ring, top, tint)
    m.cap(ring, top, cope, [inner[::-1]])
    m.sides(inner[::-1], roof, inner[::-1], top, SHADE)
    m.cap(inner, roof, DECK)


def cross(d=0):
    a = ARM + d
    e, w, n, s = EAST - d, WEST + d, NORTH + d, SOUTH - d
    return [(-a, e), (a, e), (a, -a), (n, -a), (n, a), (a, a), (a, w), (-a, w), (-a, a), (s, a), (s, -a), (-a, -a)]


def segment(m, w, s, z, width, spring, rise, tint, out, a=None, b=None, n=8):
    """A panel, or a slice of one, under a segmental arch centred on s."""
    half = width / 2
    a, b = -half if a is None else a, half if b is None else b
    r = (half * half + rise * rise) / (2 * rise)

    def top(x):
        return spring + rise - r + sqrt(r * r - x * x)
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    for p, q in zip(xs, xs[1:]):
        m.quad(w.pt(s + p, z, out), w.pt(s + q, z, out), w.pt(s + q, top(q), out), w.pt(s + p, top(p), out), tint)


def leading(m, w, s, z, width, h, out):
    """The border and centre panel shared by all the art glass."""
    if not m.detail:
        return
    for x in (-width * .32, width * .32):
        w.panel(s + x, z, .05, h, "4b463d", out)
    for k in (.16, .5, .84):
        w.panel(s, z + h * k, width, .05, "4b463d", out + .004)


BAYS = ((-2.95, 1.7), (0, 2.75), (2.95, 1.7))


def great_window(m, w, s, doors, lit):
    """Three bays on two levels in one broad arch, framed in terra cotta."""
    n = 10 if m.detail else 4
    segment(m, w, s, LANDING + .7 if not doors else LANDING, 9.0, 11.6, 1.35, CREAM, .1, n=n)
    segment(m, w, s, LANDING + .7 if not doors else LANDING, 7.9, 11.25, 1.05, SHADE, .13, n=n)
    for i, (x, width) in enumerate(BAYS):
        paint = LAMP if i in lit[0] else STAIN
        segment(m, w, s, 8.05, 7.6, 11.05, .95, paint, .17, x - width / 2, x + width / 2, 4 if m.detail else 2)
        leading(m, w, s + x, 8.05, width, 2.95, .2)
        if doors:
            w.panel(s + x, LANDING, width, 2.95, OLIVE, .17)
            w.panel(s + x, 4.35, width - .3, .65, LAMP if i in lit[1] else STAIN, .2)
            leaves = 4 if i == 1 else 2
            for j in range(leaves):
                q = s + x + (width - .1) * ((j + .5) / leaves - .5)
                w.panel(q, 3.15, width / leaves - .26, .85, PANE, .2)
                if m.detail:
                    w.panel(q, 2.4, width / leaves - .26, .5, "55542f", .2)
        else:
            w.panel(s + x, 3.75, width, 2.75, LAMP if i in lit[1] else STAIN, .17)
            leading(m, w, s + x, 3.75, width, 2.75, .2)
            w.panel(s + x, 2.95, width, .7, CREAM, .17)
    head = 5.15 if doors else 6.5
    w.box(s, head, 7.9, .5, .55, CREAM)
    w.box(s, head + .55, 8.1, .74, .2, CREAM)
    w.box(s, 7.75, 7.9, .5, .3, CREAM)
    for x, width in BAYS:                      # carved spandrel panels
        w.panel(s + x, head + .85, width - .2, 7.65 - head - .9, VINE, .18)
    for x in (-1.75, 1.75):
        w.box(s + x, LANDING if doors else 2.9, .5, .56, head - (LANDING if doors else 2.9), STONE)
        w.box(s + x, 8.05, .42, .5, 3.85, STONE)
        w.box(s + x, head + .75, .5, .5, 7.75 - head - .75, STONE)
        if m.detail:
            w.box(s + x, head - .3, .66, .72, .3, CREAM)
            w.box(s + x, LANDING if doors else 2.9, .66, .72, .4, CREAM)
    if doors:                                  # low pediment over the middle doors
        a, b, c = (s - 2.35, 5.9), (s + 2.35, 5.9), (s, 7.1)
        m.tri(w.pt(*a, .4), w.pt(*b, .4), w.pt(*c, .4), VINE)
        for p, q in ((a, c), (c, b)):
            m.beam(w.pt(*p, .34), w.pt(*q, .34), .13, CREAM, 4)
    if m.detail:
        for i in range(27):
            w.box(s - 3.8 + 7.6 * i / 26, head + .43, .13, .62, .12, CREAM)


def arm_face(m, w, s, spread, thick=.9):
    """Gabled parapet and the bands that cross the end of one arm."""
    outline = [(-5.6, SHOULDER), (-1.0, PEAK - .16), (-.9, PEAK), (.9, PEAK), (1.0, PEAK - .16), (5.6, SHOULDER)]
    for (a, za), (b, zb) in zip(outline, outline[1:]):
        m.quad(w.pt(s + a, SHOULDER, .012), w.pt(s + b, SHOULDER, .012), w.pt(s + b, zb, .012), w.pt(s + a, za, .012), BRICK)
        m.quad(w.pt(s + b, SHOULDER, -thick), w.pt(s + a, SHOULDER, -thick), w.pt(s + a, za, -thick), w.pt(s + b, zb, -thick), SHADE)
        m.quad(w.pt(s + a, za, .012), w.pt(s + b, zb, .012), w.pt(s + b, zb, -thick), w.pt(s + a, za, -thick), CREAM)
        if m.detail:
            m.beam(w.pt(s + a, za - .1, .04), w.pt(s + b, zb - .1, .04), .13, CREAM, 4)
    if m.detail:
        for x in (-spread + .35, spread - .35):
            a, b = w.pt(s + x, .3, .12), w.pt(s + x, 14.2, .12)
            m.beam(a, b, .08, PIPE, 5)
            w.box(s + x, 14.2, .34, .36, .45, PIPE)


def body(m):
    ring = cross()
    tray(m, ring, cross(-.5), 0, SHOULDER, ROOF, BRICK)
    for d, z, h, tint in ((.16, 13.9, .28, STONE), (.3, 14.55, .24, CREAM), (.2, 14.79, .3, STONE), (.07, 16.2, .32, CREAM)):
        r = cross(d)
        m.sides(r, z, r, z + h, tint)
        m.cap(r, z + h, tint, [cross(-.2)[::-1]])
        m.cap(r[::-1], z, tint, [cross(-.2)])
    for d, z, h, tint in ((.14, 0, 1.75, GRANITE), (.24, 1.75, .45, STONE), (.1, 2.2, .5, CREAM)):
        r = cross(d)
        m.sides(r, z, r, z + h, tint)
        m.cap(r, z + h, tint, [cross(-.2)[::-1]])


PAVILIONS = {                              # west, south, east and north in the model frame
    "NE": (8.4, -15.2, 15.1, -8.4), "SE": (-15.05, -15.2, -8.4, -8.4),
    "NW": (8.4, 8.4, 15.1, 17.72), "SW": (-15.05, 8.4, -8.4, 17.72),
}


def pavilion(m, r):
    ring = grown(r, 0)
    tray(m, ring, grown(r, -.42), 0, PARAPET, LOW - .15, BRICK)
    for d, z, h, tint in ((.12, 0, 1.75, GRANITE), (.2, 1.75, .45, STONE), (.08, 2.2, .5, CREAM),
                          (.045, 7.55, .5, CREAM), (.14, 8.75, .25, CREAM), (.3, 9.0, .5, VINE), (.42, 9.5, .22, CREAM)):
        if not m.detail and z in (8.75, 1.75):
            continue
        q = grown(r, d)
        m.sides(q, z, q, z + h, tint)
        hole = grown(r, -.2)
        m.cap(q, z + h, tint, [hole[::-1]])
        if z > 3:
            m.cap(q[::-1], z, tint, [hole])
    if m.detail:                           # leaf relief along the corona
        for w in m.walls(grown(r, .3)):
            n = round(w.length / .5)
            for i in range(n):
                w.panel(w.length * (i + .5) / n, 9.09, .24, .32, CREAM, .03)


def small_window(m, w, s, z, width, h, lit=False, stone=True):
    w.panel(s, z - .3, width + .7, h + .65, CREAM, .06)
    if stone:
        w.box(s, z + h + .3, width + .9, .34, .18, CREAM)
    w.panel(s, z, width, h, LAMP if lit else PANE, .1)
    if m.detail:
        w.panel(s, z + h / 2 - .03, width, .06, CREAM, .13)
        w.panel(s, z, .06, h, CREAM, .134)
        w.box(s, z - .36, width + .8, .3, .14, CREAM)


def side_door(m, w, s, z, h):
    """Vine-carved surround with a low pointed head."""
    a, b = 1.3, 1.02
    m.quad(w.pt(s - a, z, .1), w.pt(s + a, z, .1), w.pt(s + a, z + h, .1), w.pt(s - a, z + h, .1), VINE)
    m.tri(w.pt(s - a, z + h, .1), w.pt(s + a, z + h, .1), w.pt(s, z + h + .4, .1), VINE)
    for p, q in (((-a, h), (0, h + .4)), ((0, h + .4), (a, h))):
        m.beam(w.pt(s + p[0], z + p[1], .12), w.pt(s + q[0], z + q[1], .12), .12, CREAM, 4)
    for x in (-a, a):
        w.box(s + x, z, .18, .32, h, CREAM)
    w.panel(s, z, 2 * b - .3, h - .75, CREAM, .13)
    w.panel(s, z, 1.6, 2.35, OLIVE, .16)
    for x in (-.4, .4):
        w.panel(s + x, z + 1.45, .56, .6, PANE, .19)
        if m.detail:
            w.panel(s + x, z + .3, .56, .8, "55542f", .19)


def facades(m):
    front = m.wall((-ARM, EAST), (ARM, EAST))
    north = m.wall((NORTH, -ARM), (NORTH, ARM))
    south = m.wall((SOUTH, ARM), (SOUTH, -ARM))
    west = m.wall((ARM, WEST), (-ARM, WEST))
    great_window(m, front, ARM, True, ((1,), (0, 1, 2)))
    great_window(m, north, ARM, False, ((0, 1), (2,)))
    great_window(m, south, ARM, False, ((1,), (0,)))
    for w in (front, north, south, west):
        arm_face(m, w, ARM, ARM)
    for x in (-3.3, -1.1, 1.1, 3.3):       # basement windows on Marion Street
        north.panel(ARM + x, .35, 1.25, 1.35, CREAM, .17)
        north.panel(ARM + x, .5, .85, 1.1, PANE, .2)
    for x in (-5, 0, 5):                   # plain wall behind the organ
        small_window(m, west, ARM + x, 3.4, 1.0, 1.7, stone=False)

    e, n, s = -15.2, 15.1, -15.05
    side_door(m, m.wall((ARM, e), (n, e)), 3.15, LANDING, 3.4)
    side_door(m, m.wall((s, e), (-ARM, e)), 3.0, .02, 4.4)
    small_window(m, m.wall((n, e), (n, -ARM)), 3.1, 4.1, 1.05, 1.6, True)
    small_window(m, m.wall((s, -ARM), (s, e)), 3.2, 4.1, 1.05, 1.6)
    back = m.wall((n, ARM), (n, 17.72))
    side_door(m, back, 6.9, .02, 2.95)
    for x, z, h, lit in ((2.2, 3.6, 1.5, False), (6.9, 4.4, 1.9, True), (2.2, 8.0 - 1.9, 1.0, False)):
        small_window(m, back, x, z, .95, h, lit, False)
    back = m.wall((s, 17.72), (s, ARM))
    for x, z, h, lit in ((2.0, 3.6, 1.6, True), (6.2, 3.6, 1.6, False), (2.0, 6.0, 1.1, False), (6.2, 6.0, 1.1, False)):
        small_window(m, back, x, z, .95, h, lit, False)


def rotunda(m):
    n = 64 if m.detail else 24
    r = 10.2
    m.column(0, 0, ROOF - .05, r, 4.45, BRICK, n, cap=False)
    for z, h, d, tint in ((16.75, .3, .1, CREAM), (19.35, .3, .1, CREAM), (19.95, .3, .3, CREAM), (20.25, .6, .48, VINE), (20.85, .3, .72, CREAM)):
        m.column(0, 0, z, r + d, h, tint, n, cap=False)
        m.lathe(0, 0, [(r - .1, z), (r + d, z)], tint, n)
        m.lathe(0, 0, [(r + d, z + h), (r - .1, z + h)], tint, n)
    for i in range(16):
        a = tau * i / 16
        half, d = 1.15, r + .02
        c, s = cos(a), sin(a)
        w = m.wall((d * c + half * s, d * s - half * c), (d * c - half * s, d * s + half * c))
        w.panel(half, 17.1, 2.3, 2.2, CREAM, .1)
        for j, (x, width) in enumerate(((-.72, .44), (0, .78), (.72, .44))):
            w.panel(half + x, 17.25, width, 1.35, LAMP if i in (1, 4, 6, 9, 13, 14) else PANE, .14)
            if m.detail:
                w.panel(half + x, 18.7, width, .42, PANE, .14)
    if m.detail:                           # scrolled relief around the drum cornice
        for i in range(80):
            a = tau * (i + .5) / 80
            d = r + .48
            c, s = cos(a), sin(a)
            w = m.wall((d * c + .2 * s, d * s - .2 * c), (d * c - .2 * s, d * s + .2 * c))
            w.panel(.2, 20.36, .4, .36, CREAM, .05)
    # A pale skirt behind the cornice, then the red tile dome.
    m.lathe(0, 0, [(10.92, 21.15), (10.25, 21.5), (9.25, 22.07), (8.25, 22.57), (7.4, 23.0)], "b5a797", n)
    m.lathe(0, 0, [(7.4, 23.0), (7.4, 23.14)], CREAM, n)
    shell = [(7.4, 23.14), (6.75, 23.53), (6.25, 23.92), (5.25, 24.65), (4.25, 25.23), (3.25, 25.65), (2.25, 25.93), (1.5, 26.05)]
    m.lathe(0, 0, shell, TILE, n)
    k = 16 if m.detail else 12
    m.lathe(0, 0, [(1.75, 26.0), (1.75, 26.2), (1.3, 26.25), (1.3, 26.85), (1.55, 26.88), (1.55, 27.02), (1.2, 27.1), (0, 27.22)], COPPER, k)
    if m.detail:
        for i in range(12):
            a = tau * i / 12
            m.column(1.38 * cos(a), 1.38 * sin(a), 26.22, .07, .66, "5d8173", 4, cap=False)


def plant(m):
    """Rooftop equipment that the survey shows behind the parapets."""
    for a, b, c, d, top in ((-14.4, -2, -11, 7.9, 18.7), (-11, 4.6, -9.6, 7.9, 18.7),
                            (-4.9, 11, -.2, 15, 18.3), (1.1, 11, 6.1, 14, 18.45),
                            (-7.9, 10.2, -5.4, 15, 17.4), (1.1, 14.4, 6.1, 16.3, 17.1)):
        m.box((a + c) / 2, (b + d) / 2, ROOF, c - a, d - b, top - ROOF, PLANT, bottom=False)
        if m.detail:
            for w in m.walls([(a, b), (c, b), (c, d), (a, d)]):
                for k in range(3):
                    w.panel(w.length / 2, ROOF + (top - ROOF) * (.3 + .2 * k), w.length - .5, .09, "74766f", .03)
    path = [(7.6, 10.4), (9.6, 8.1), (11.9, 5.2), (12.4, 2.4)]
    for (x, y), (p, q) in zip(path, path[1:]):
        w = m.wall((x, y), (p, q))
        w.box(w.length / 2, ROOF, w.length + .5, 1.25, 1.35, PLANT)
    # The added block on the southwest pavilion.
    m.box(-11.9, 11.5, LOW - .15, 5.2, 4.6, 13.1 - LOW + .15, STONE, bottom=False, top=DECK)


def approach(m):
    """The raised Fifth Avenue landing, with a flight at each end."""
    m.box(.3, -.6, 0, 31.8, 37.8, .06, "b9b3aa", bottom=False)
    a, b, y0, y1 = -4, 13.4, -19.1, EAST + .1
    mid, depth = (y0 + y1) / 2, y1 - y0
    m.box((a + b) / 2, mid, .05, b - a, depth, LANDING - .05, GRANITE, bottom=False, top="c3bcb1")
    south, north = 12 if m.detail else 5, 7 if m.detail else 4
    for i in range(south):
        w = 6 / south
        m.box(a - w * (i + .5), mid, .05, w, depth, (LANDING - .1) * (south - i - .5) / south, GRANITE, bottom=False)
    for i in range(north):
        w = 2.6 / north
        m.box(b + w * (i + .5), mid, .05, w, depth, .7 + (LANDING - .9) * (north - i - .5) / north, GRANITE, bottom=False)
    m.box((a + b) / 2, y0 + .13, LANDING, b - a, .26, .95, BRICK, top=CREAM, bottom=False)
    for x in (-6.9, 7.1):                  # small lanterns either side of the arch
        m.box(x, EAST - .22, 5.6, .3, .3, .6, LAMP)
    m.light(0, EAST - 1.8, 4.6, 6, "ffc987")
    if m.detail:
        for y in (y0 + .15, y1 - .5):
            m.beam((a - 6, y, 1.0), (a, y, LANDING + .95), .04, "3c3f40", 4)
            for k in range(5):
                x = a - 5.95 + 1.475 * k
                m.beam((x, y, .05), (x, y, 1.0 + (LANDING - .05) * (k * 1.475 + .05) / 6), .035, "3c3f40", 4)


def build(m):
    approach(m)
    body(m)
    for r in PAVILIONS.values():
        pavilion(m, r)
    facades(m)
    rotunda(m)
    plant(m)
