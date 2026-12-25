"""Lincoln Theatre, 541 Lincoln Road, Miami Beach. Art Deco, 1936.

Lincoln Road is on the negative Y side and Pennsylvania Avenue on negative X.
Masses, eaves, the auditorium roof and rooftop equipment follow federal lidar.
Sign faces and the relief panels are left blank or carry a plain fan pattern.
"""
from bisect import bisect_right
from math import cos, hypot, pi, sin

from art import glass, leaf, metal, warm

PLACE = dict(
    name="Lincoln Theatre", at=[-80.133965, 25.790875], angle=1.4, group="attraction",
    view=[-6, -4, 7.5, 19.75, 62, 30], detail=62,
    replace=[[[-26.95, -10], [-25.8, -11.9], [-23, -12.85], [18.3, -12.85], [18.3, 18.9],
              [-23.2, 18.9], [-25.9, 17.7], [-26.95, 15.2]]],
    lot=dict(ground=[[-28.2, -17.9], [18.5, -17.9], [18.5, 20.1], [-28.2, 20.1]], surface="plaza"),
)

WHITE = "f2efe7"
EDGE = "fbf9f3"
SHADE = "d9d6cd"
FLUTE = "c9c6bd"
RELIEF = "e9e4cc"
FAN = "f6f2e0"
GROOVE = "cfcab0"
ROOF = "e9e9e5"
DECK = "dddcd6"
STEEL = metal("a9adaf")
RIB = metal("737b82")
GRANITE = metal("202226")
FRAME = metal("8d9499")
PANE = glass("38444c")
SHOP = glass("46535a")
LAMP = warm("4a5358")
DOOR = metal("a7adb1")
GEAR = "cdd0cf"
DARK = metal("4d5357")

EAVES = (9.0, 12.14, 15.3)
TOP = 16.42                                  # office roof
SOUTH, EAST = -12.75, 18.45
LEFT, RIGHT = (-21.9, -20.3), (-15.9, -14.1)  # sign pylons
SET, STEP = -10.3, -.45                      # the fourth floor steps back east of the pylons
PITCH = (EAST - RIGHT[1]) / 5                # five shop bays

# Auditorium roof heights by X and Y, medians of the lidar returns.
XS = [-26.5, -25, -23, -20.5, -16, -12, -8, -4, 0, 4, 8, 11, 13.5, 15.5, 18.5]
YS = [1, 3, 5, 7, 10, 13, 15, 17, 18.6]
ZS = [[11.6, 11.5, 11.5, 11.4, 11.1, 10.7, 10.4, 10.2, 10.0, 9.8, 9.6, 9.5, 9.4, 9.3, 9.2],
      [12.0, 12.1, 12.2, 12.3, 12.0, 11.8, 11.5, 11.1, 10.9, 10.7, 10.5, 10.3, 10.0, 9.6, 9.2],
      [12.1, 12.3, 12.8, 13.1, 12.8, 12.4, 12.1, 12.0, 11.8, 11.6, 11.4, 11.0, 10.6, 9.8, 9.2],
      [12.2, 12.4, 13.1, 13.7, 13.3, 13.0, 12.7, 12.5, 12.4, 12.2, 12.0, 11.6, 11.1, 10.3, 9.2],
      [12.2, 12.5, 13.3, 14.0, 13.6, 13.3, 13.0, 12.8, 12.7, 12.5, 12.3, 11.9, 11.5, 10.7, 9.3],
      [12.2, 12.4, 13.0, 13.7, 13.3, 12.9, 12.6, 12.4, 12.3, 12.1, 12.0, 11.5, 11.1, 10.3, 9.3],
      [12.1, 12.3, 12.6, 13.0, 12.6, 12.2, 12.0, 11.8, 11.6, 11.4, 11.2, 10.9, 10.5, 9.8, 9.2],
      [11.8, 12.0, 11.9, 12.0, 11.6, 11.2, 11.0, 10.9, 10.8, 10.7, 10.4, 9.9, 9.5, 9.1, 9.0],
      [11.3, 11.3, 11.4, 11.1, 10.7, 10.3, 10.1, 9.9, 9.8, 9.6, 9.4, 9.0, 8.8, 8.7, 8.7]]


def bow(x, y):
    i = min(max(bisect_right(XS, x) - 1, 0), len(XS) - 2)
    j = min(max(bisect_right(YS, y) - 1, 0), len(YS) - 2)
    u = min(max((x - XS[i]) / (XS[i + 1] - XS[i]), 0), 1)
    v = min(max((y - YS[j]) / (YS[j + 1] - YS[j]), 0), 1)
    return ((ZS[j][i] * (1 - u) + ZS[j][i + 1] * u) * (1 - v)
            + (ZS[j + 1][i] * (1 - u) + ZS[j + 1][i + 1] * u) * v)


def ledge(x):
    return 8.84 - 1.24 * min(max((x + 22) / 40.5, 0), 1)


class Face:
    """A wall that follows a bent line. Outside is on the right of the walk."""

    def __init__(self, m, points):
        self.m, self.p, self.s = m, points, [0]
        steps = []
        for a, b in zip(points, points[1:]):
            d = hypot(b[0] - a[0], b[1] - a[1])
            self.s.append(self.s[-1] + d)
            steps.append(((b[1] - a[1]) / d, -(b[0] - a[0]) / d))
        self.n = []
        for a, b in zip(steps[:1] + steps, steps + steps[-1:]):
            k = 1 + a[0] * b[0] + a[1] * b[1]
            self.n.append(((a[0] + b[0]) / k, (a[1] + b[1]) / k))
        self.length = self.s[-1]

    def at(self, s, out=0):
        i = min(max(bisect_right(self.s, s) - 1, 0), len(self.p) - 2)
        t = (s - self.s[i]) / (self.s[i + 1] - self.s[i])
        a, b = [(p[0] + out * n[0], p[1] + out * n[1]) for p, n in zip(self.p[i:i + 2], self.n[i:i + 2])]
        return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t

    def line(self, a, b, out=0):
        return [self.at(s, out) for s in [a] + [v for v in self.s if a + .01 < v < b - .01] + [b]]

    def panel(self, a, b, z, top, tint, out=.05):
        row = self.line(a, b, out)
        for p, q in zip(row, row[1:]):
            self.m.quad((*p, z), (*q, z), (*q, top), (*p, top), tint)

    def slab(self, a, b, z, top, out, tint, inner=0, cap=None, under=None, ends=True):
        m, near, far = self.m, self.line(a, b, inner), self.line(a, b, out)
        for (p, q), (u, v) in zip(zip(near, near[1:]), zip(far, far[1:])):
            m.quad((*u, z), (*v, z), (*v, top), (*u, top), tint)
            m.quad((*u, top), (*v, top), (*q, top), (*p, top), cap or tint)
            m.quad((*p, z), (*q, z), (*v, z), (*u, z), under or tint)
        if ends:
            m.quad((*near[0], z), (*far[0], z), (*far[0], top), (*near[0], top), tint)
            m.quad((*far[-1], z), (*near[-1], z), (*near[-1], top), (*far[-1], top), tint)


def arc(x, y, rx, ry, start, stop, n):
    return [(x + rx * cos(start + (stop - start) * i / n), y + ry * sin(start + (stop - start) * i / n))
            for i in range(n + 1)]


def sash(m, w, s, z, width, h, lit=False, across=2):
    w.panel(s - width / 2 - .07, s + width / 2 + .07, z - .07, z + h + .05, FRAME, .035)
    w.panel(s - width / 2, s + width / 2, z, z + h, LAMP if lit else PANE, .07)
    if m.detail:
        for i in range(1, across):
            t = s - width / 2 + width * i / across
            w.panel(t - .045, t + .045, z, z + h, FRAME, .10)
        w.panel(s - width / 2, s + width / 2, z + h * .7, z + h * .7 + .05, FRAME, .10)
        w.slab(s - width / 2 - .15, s + width / 2 + .15, z - .2, z - .07, .13, EDGE)


def flutes(m, w, a, b, z, top, n, out=.05):
    w.slab(a, b, z, top, out, WHITE)
    if m.detail:
        for i in range(1, n):
            t = a + (b - a) * i / n
            w.panel(t - .035, t + .035, z, top, FLUTE, out + .025)


def fans(m, w, a, b, z, top, n, rows, out):
    """A framed cream panel with an original pattern of overlapping plain fans."""
    w.panel(a, b, z, top, RELIEF, out)
    if not m.detail:
        return
    step, rise = (b - a) / n, (top - z) / rows
    for r in range(rows - 1, -1, -1):
        for i in range(n):
            c, base = a + step * (i + .5), z + rise * r + .04
            wide, tall, d = step * .46, rise * .84, out + .03
            for k in range(5):
                t0, t1 = pi * (k + .1) / 5, pi * (k + .9) / 5
                m.tri((*w.at(c, d), base), (*w.at(c + wide * cos(t0), d), base + tall * sin(t0)),
                      (*w.at(c + wide * cos(t1), d), base + tall * sin(t1)), FAN if k % 2 else GROOVE)


def eave(m, w, a, b, top, reach=1.35, ends=True):
    if m.detail:
        w.slab(a, b, top - .3, top - .12, reach - .1, WHITE, ends=ends)
        w.slab(a, b, top - .12, top, reach, EDGE, ends=ends)
    else:
        w.slab(a, b, top - .3, top, reach, EDGE, ends=ends)


def shell(m):
    """The upper office walls, from the avenue around the drum to the east end."""
    drum = arc(-23.05, -9.6, 3.15, 3.15, pi, 1.5 * pi, 8)
    return Face(m, [(-26.2, .6)] + drum + [(EAST, SOUTH)])


def street(m):
    """The lower walls: rear lane, avenue, corner and Lincoln Road."""
    rear = arc(-23.2, 15.2, 3.75, 3.9, pi / 2, pi, 7)
    corner = arc(-23.05, -9.6, 3.9, 3.15, pi, 1.5 * pi, 8)
    return Face(m, [(18.6, 19.1)] + rear + corner + [(EAST, SOUTH)])


def offices(m):
    w = shell(m)
    south = lambda x: w.length - (EAST - x)
    a, b, c = south(RIGHT[1]), south(STEP), w.length
    w.panel(0, a, 8.7, TOP, WHITE, 0)
    w.panel(a, b, 8.7, 13.5, WHITE, 0)
    w.panel(b, c, 8.7, TOP, WHITE, 0)

    # Roofs, back walls and the open fourth-floor terrace.
    front = [w.at(0)] + w.line(0, a)[1:]
    m.cap(front + [(RIGHT[1], .6)], TOP, ROOF)
    m.cap([(RIGHT[1], SET), (STEP, SET), (STEP, -1.65), (RIGHT[1], -1.65)], TOP, ROOF)
    m.cap([(STEP, SOUTH), (EAST, SOUTH), (EAST, -4.2), (12, -4.2), (12, -1.65), (STEP, -1.65)], TOP, ROOF)
    m.cap([(RIGHT[1], SOUTH), (STEP, SOUTH), (STEP, SET), (RIGHT[1], SET)], 12.6, DECK)
    m.box((RIGHT[1] + STEP) / 2, SOUTH + .12, 12.6, STEP - RIGHT[1], .24, .92, WHITE, top=EDGE, bottom=False)
    back = Face(m, [(RIGHT[1], SET), (STEP, SET)])
    back.panel(0, back.length, 12.6, TOP, WHITE, 0)
    eave(m, back, 0, back.length, EAVES[2], .95, False)
    for i, x in enumerate((-12.5, -9.25, -6, -2.75)):
        sash(m, back, x - RIGHT[1], 13.05, 1.9, 1.7, i == 2)
    for x, d in ((RIGHT[1], 1), (STEP, -1)):
        m.quad((x, SOUTH, 12.6), (x, SET, 12.6), (x, SET, TOP), (x, SOUTH, TOP), WHITE)
    planter = leaf("71875a")
    for x, l in ((-11.6, 3.2), (-6.2, 3.8)):
        m.box(x, SOUTH + .85, 12.6, l, .8, .95, DECK, top=planter, bottom=False)
    for ring in ([(-10.2, -1.65), (12, -1.65)], [(12, -1.65), (12, -4.2)], [(12, -4.2), (EAST, -4.2)]):
        (x0, y0), (x1, y1) = ring
        m.quad((x1, y1, 12.7), (x0, y0, 12.7), (x0, y0, TOP), (x1, y1, TOP), WHITE)
    m.quad((-10.2, .6, 10), (-26.2, .6, 10), (-26.2, .6, TOP), (-10.2, .6, TOP), WHITE)
    m.cap([(RIGHT[1], -1.65), (-10.2, -1.65), (-10.2, .6), (RIGHT[1], .6)], TOP, ROOF)
    m.quad((-10.2, -1.65, 10), (-10.2, .6, 10), (-10.2, .6, TOP), (-10.2, -1.65, TOP), WHITE)
    # Party wall. The shop next door hides most of it.
    m.quad((EAST, SOUTH, 0), (EAST, -4.2, 0), (EAST, -4.2, TOP), (EAST, SOUTH, TOP), WHITE)
    m.quad((EAST, -4.2, 0), (EAST, .9, 0), (EAST, .9, 12.8), (EAST, -4.2, 12.8), WHITE)

    # Low roof rim with a second step behind the pylons.
    for p, q in ((0, south(LEFT[0])), (b, c)):
        w.slab(p, q, TOP - .5, 16.78, .06, WHITE, inner=-.22, cap=EDGE)
    w.slab(south(-24.3), south(LEFT[0]), 16.78, 17.08, .0, WHITE, inner=-.22, cap=EDGE)

    # Broad eyebrows over every upper floor.
    for n, top in enumerate(EAVES):
        eave(m, w, 0, south(LEFT[0]), top)
        if n < 2:
            eave(m, w, a, c, top)
    eave(m, w, b, c, EAVES[2])
    if m.detail:
        for top in EAVES[:2]:
            for p, q in ((0, south(LEFT[0])), (a, c)):
                w.panel(p, q, top + .86, top + .92, SHADE, .02)
        w.panel(0, south(LEFT[0]), 16.1, 16.16, SHADE, .075)

    for floor, base in enumerate((7.22, 10.42, 13.56)):
        if floor:
            for i, (s, width) in enumerate(((1.3, .85), (3.0, .85), (5.0, 1.9), (7.2, .85), (9.2, .85),
                                            (12.55, 2.0), (south(-22.5), .72))):
                sash(m, w, s, base, width, 1.42, (floor * 5 + i * 7) % 11 == 2, 2 if width > 1 else 1)
        for i in range(5):
            mid = a + PITCH * (i + .5)
            for side in (-1, 1):
                x = RIGHT[1] + PITCH * (i + .5) + side * 1.6
                if floor == 2 and x < STEP + 1.2:
                    continue
                sash(m, w, mid + side * 1.6, base, 1.95, 1.42,
                     (floor * 7 + i * 5 + side * 2) % 13 in (3, 9), 3)
            if floor == 0:
                flutes(m, w, mid - .52, mid + .52, base, 8.7, 6)
                if i:
                    fans(m, w, a + PITCH * i - .5, a + PITCH * i + .5, base, 8.7, 1, 2, .05)
    # The lowest office floor sits over the wider street wall on the avenue side.
    v = street(m)
    end = v.length - (EAST - LEFT[0])
    for i, (s, width) in enumerate(((-13.9, .85), (-12.2, .85), (-10.2, 1.9), (-8.0, .85), (-6.0, .85),
                                    (-3.0, 2.0), (-.6, .72))):
        sash(m, v, end + s, 7.22, width, 1.42, i == 5, 2 if width > 1 else 1)


def pylons(m):
    """Fluted fins with blank sign panels, and the tall bay between them."""
    y = -13.45
    for x0, x1 in (LEFT, RIGHT):
        c = (x0 + x1) / 2
        m.box(c, (y + SOUTH) / 2 + .2, 4.9, x1 - x0, SOUTH - y + .4, 13.05, WHITE, top=EDGE, bottom=False)
        m.box(c, y + .1, 4.9, .9, .5, 13.35, WHITE, top=EDGE, bottom=False)
        w = Face(m, [(c - .45, y - .15), (c + .45, y - .15)])
        w.slab(.03, .87, 7.6, 14.3, .13, EDGE)
        if m.detail:
            for t in (.15, .3, .45, .6, .75):
                w.panel(t - .02, t + .02, 14.5, 18.1, FLUTE, .02)
            for t in (x0 + .12, x0 + .26, x1 - .26, x1 - .12):
                m.box(t, y - .01, 7, .05, .05, 10.9, FLUTE, top=False, bottom=False)
    w = Face(m, [(LEFT[1], SOUTH - .12), (RIGHT[0], SOUTH - .12)])
    n = w.length
    w.panel(0, n, 6.2, 18.4, WHITE, 0)
    m.box(n / 2 + LEFT[1], SOUTH + .1, 15.3, n, .45, 3.08, RELIEF, top=EDGE, bottom=False)
    fans(m, w, .08, n - .08, 15.65, 18.25, 6, 4, .03)
    flutes(m, w, 0, n, 15.2, 15.6, 22, .28)
    for floor, base in enumerate((7.22, 10.42, 13.56)):
        for i, (s, width) in enumerate(((.42, .72), (n / 2, 1.5), (n - .42, .72))):
            sash(m, w, s, base, width, 1.5, floor * 3 + i in (1, 5), 2 if width > 1 else 1)
    for s in (1.12, n - 1.12):
        flutes(m, w, s - .3, s + .3, 6.9, 14.55, 5, .14)
        w.slab(s - .33, s + .33, 14.55, 15.2, .2, RELIEF)


def shops(m):
    w = street(m)
    south = lambda x: w.length - (EAST - x)
    w.panel(0, w.length, 0, 7.0, WHITE, 0)
    corner = w.length - (EAST + 23.05) - 5.55
    w.panel(corner - 9.6, south(LEFT[0]), 7, 8.72, WHITE, 0)
    w.panel(south(RIGHT[1]), w.length, 7, 8.72, WHITE, 0)
    # Five bays: granite base, display glass, metal canopy and stepped upper lights.
    for i in range(5):
        a = south(RIGHT[1]) + PITCH * i
        mid = a + PITCH / 2
        lamp = i in (0, 2, 3)
        w.panel(mid - 2.65, mid + 2.65, 0, .55, GRANITE, .03)
        w.panel(mid - 2.65, mid + 2.65, .55, 3.15, SHOP, .03)
        w.panel(mid - 2.65, mid + 2.65, 3.45, 4.75, SHOP, .03)
        w.panel(mid - 2.25, mid + 2.25, 4.75, 5.2, SHOP, .03)
        w.panel(mid - 1.95, mid + 1.95, 5.2, 5.65, SHOP, .03)
        if lamp:
            w.panel(mid - .85, mid + .85, 1.0, 2.45, LAMP, .05)
        w.panel(mid - 2.65, mid + 2.65, 3.15, 3.45, DOOR, .05)
        if i:
            w.slab(mid - 2.95, mid + 2.95, 3.2, 3.36, 1.5, DOOR)
            fans(m, w, mid - 1.95, mid + 1.95, 5.8, 6.95, 5, 2, .06)
        for s in (a, a + PITCH):
            if s < w.length - .1:
                w.slab(s - .55, s + .55, 0, 6.95, .22, WHITE, ends=True)
                w.panel(s - .55, s + .55, 0, .95, GRANITE, .24)
        if m.detail:
            for t in (-.9, .9):
                w.panel(mid + t - .04, mid + t + .04, .55, 3.15, FRAME, .08)
            w.panel(mid - 2.65, mid + 2.65, 2.55, 2.62, FRAME, .08)
            for t in (-1.95, -.65, .65, 1.95):
                w.panel(mid + t - .04, mid + t + .04, 3.45, 5.2 if abs(t) > 1 else 5.65, FRAME, .08)
            for side in (-1, 1):
                for k, (u, z) in enumerate(((2.45, 4.6), (2.1, 5.05), (1.8, 5.5))):
                    w.slab(mid + side * u - .2, mid + side * u + .2, z, z + .5, .13, WHITE)
                if i:
                    m.wire((*w.at(mid + side * 2.8, 1.35), 3.34), (*w.at(mid + side * 2.8, .24), 5.2), .035, FRAME)
        if i:
            m.light(*w.at(mid, 1.0), 1.1, 2.1, "ffd9a0")
    # Entrance under the marquee.
    mid, half = south(-18.1), 2.15
    w.panel(mid - half, mid + half, 0, 2.75, SHOP, .04)
    w.panel(mid - half, mid + half, 2.75, 3.4, DOOR, .05)
    w.panel(mid - half, mid + half, 3.4, 4.5, LAMP, .04)
    for s in (mid - half - .75, mid + half + .75):
        w.slab(s - .7, s + .7, 0, 4.9, .3, WHITE)
        w.panel(s - .7, s + .7, 0, .95, GRANITE, .32)
    if m.detail:
        for t in (-2.1, -1.4, -.7, 0, .7, 1.4, 2.1):
            w.panel(mid + t - .05, mid + t + .05, 0, 2.75, DOOR, .08)
            w.panel(mid + t - .035, mid + t + .035, 3.4, 4.5, FRAME, .08)
        w.panel(mid - half, mid + half, 0, .22, DOOR, .08)
        for side in (-1, 1):
            for k in range(4):
                t = mid + side * (half - .15 - .3 * k)
                w.slab(t - .15, t + .15, 3.75 + .22 * k, 4.75, .34 - .05 * k, WHITE)
    # Curved corner window.
    a, b = corner - 1.2, south(-22.5)
    w.panel(a, b, 0, .55, GRANITE, .04)
    w.panel(a, b, .55, 4.75, SHOP, .04)
    w.panel(a + 2.4, a + 4.0, .9, 2.5, LAMP, .06)
    w.panel(a, b, 3.1, 3.35, DOOR, .07)
    if m.detail:
        for i in range(8):
            t = a + (b - a) * i / 7
            w.panel(t - .04, t + .04, .55, 4.75, FRAME, .09)
    # Avenue side: service doors, louvres and a few small windows.
    for s, z, width, h, tint in ((corner - 4.4, 0, 1.1, 2.3, FRAME), (corner - 6.6, 0, 1.1, 2.3, FRAME),
                                 (corner - 12, 0, 2.6, 2.7, DARK), (corner - 21, 0, 1.2, 2.3, FRAME),
                                 (corner - 14.8, 5.0, 1.4, 2.5, DARK)):
        w.panel(s - width / 2, s + width / 2, z, z + h, tint, .04)
        if m.detail and tint is DARK:
            for k in range(1, 6):
                w.panel(s - width / 2, s + width / 2, z + h * k / 6, z + h * k / 6 + .05, FRAME, .07)
    for i in range(4):
        sash(m, w, corner - 17.2 - 1.55 * i, 5.4, .7, 1.2, i == 2, 1)
    # Rear lane: loading and exit doors in an otherwise plain wall.
    for s, width, h in ((5, 1.1, 2.3), (12, 3.2, 3.2), (22, 1.1, 2.3), (33, 1.1, 2.3)):
        w.panel(s - width / 2, s + width / 2, 0, h, FRAME, .04)


def auditorium(m):
    w = street(m)
    last = w.length - (EAST + 23.05) - 5.55 - 9.6
    # Lower wall up to a shallow ledge that falls with the roof toward the east.
    near, far = w.line(0, last, -.5), w.line(0, last, .55)
    wall = w.line(0, last)
    for i in range(len(wall) - 1):
        a, b, p, q, u, v = wall[i], wall[i + 1], near[i], near[i + 1], far[i], far[i + 1]
        za, zb = ledge(a[0]), ledge(b[0])
        if i == 0:
            za = ledge(18.6)
        m.quad((*a, 6.95), (*b, 6.95), (*b, zb - .75), (*a, za - .75), WHITE)
        m.quad((*a, za - .75), (*b, zb - .75), (*v, zb - .2), (*u, za - .2), WHITE)
        m.quad((*u, za - .2), (*v, zb - .2), (*v, zb), (*u, za), EDGE)
        m.quad((*u, za), (*v, zb), (*q, zb), (*p, za), DECK)
    m.quad((18.6, .9, 0), (18.6, 19.1, 0), (18.6, 19.1, 9.2), (18.6, .9, 9.2), WHITE)
    m.quad((18.6, 19.1, 7.4), (18.6, 18.6, 7.4), (18.6, 18.6, 8.7), (18.6, 19.1, 7.5), WHITE)

    # The bowed roof, sampled as a light mesh. Its edge is the top of the wall.
    turn = [(-23.2 - 3.3 * cos(t), 15.2 + 3.4 * sin(t)) for t in (0, pi / 8, pi / 4, 3 * pi / 8, pi / 2)]
    cols = turn + [(x, 18.6) for x in (-20.5, -16, -8, 0, 8, 13.5, 16, 18.6)]
    rows = [0, .14, .26, .38, .54, .7, .85, 1]
    mesh = [[(x, .6 + (y - .6) * t, bow(x, .6 + (y - .6) * t)) for t in rows] for x, y in cols]
    for a, b in zip(mesh, mesh[1:]):
        for i in range(len(rows) - 1):
            m.quad(a[i], b[i], b[i + 1], a[i + 1], ROOF)
        p, q = a[-1], b[-1]
        m.quad((*q[:2], ledge(q[0]) - .1), (*p[:2], ledge(p[0]) - .1), p, q, WHITE)
    for p, q in zip(mesh[0], mesh[0][1:]):
        m.quad((*q[:2], 8.7), (*p[:2], 8.7), p, q, WHITE)
    m.quad((EAST, .9, 0), (18.6, .9, 0), (18.6, .9, 9.2), (EAST, .9, 9.2), WHITE)
    # Parapet to the shops next door.
    m.box(18.5, 10.0, 8.6, .3, 18, 1.2, WHITE, bottom=False)


def equipment(m):
    # Narrow plant deck between the offices and the auditorium.
    m.box((-10.2 + EAST) / 2, -.38, 9.2, EAST + 10.2, 2.55, 3.58, WHITE, top=DECK, bottom=False)
    m.box(15.22, -2.93, 9.2, 6.45, 2.55, 3.58, WHITE, top=DECK, bottom=False)
    m.box((-10.2 + EAST) / 2, .78, 12.78, EAST + 10.2, .24, .45, WHITE, bottom=False)
    m.box(13.4, 2.8, 8.9, 10.0, 4.2, 2.5, WHITE, top=ROOF, bottom=False)
    for x in (11.9, 13.9):
        m.box(x, 3.0, 11.4, 1.1, 1.1, 1.0, GEAR, bottom=False)
    for x in (-8, -6.5, -4.1, 1.3, 2.6, 5.8, 9.6) if m.detail else (-7.2, 2, 7.6):
        m.box(x, -.6, 12.78, 1.0, .85, .75, GEAR, bottom=False)
    # Stair and lift houses.
    m.box(7.35, -6.05, TOP, 11.3, 8.7, 2.9, WHITE, top=ROOF, bottom=False)
    m.box(3.95, -3.7, TOP, 4.6, 4.3, 8.02, WHITE, top=ROOF, bottom=False)
    m.box(15.0, -5.2, TOP, 4.0, 1.8, 2.68, WHITE, top=ROOF, bottom=False)
    m.box(15.9, -7.3, TOP, 1.9, 2.4, 1.2, GEAR, bottom=False)
    m.box(11.1, -10.9, TOP, 1.8, 1.0, 1.85, GEAR, bottom=False)
    m.box(1.0, -4.5, TOP, 1.3, 2.4, 2.3, WHITE, bottom=False)
    # Large ducts, air handlers and the cooling tower.
    m.box(-14.85, -1.25, TOP, 9.3, 2.1, 1.75, GEAR, bottom=False)
    m.box(-12.8, .9, 10.5, 5.2, 2.2, 7.9, GEAR, bottom=False)
    m.prism([(-15.3, 2), (-10.2, 2), (-10.2, 4.1), (-15.3, 4.1)], 11.4, 14.0, GEAR)
    m.prism([(-15.2, -2.3), *arc(-15.2, -2.3, 4.2, 3.7, -pi / 2, 0, 6)], TOP, 18.1, GEAR)
    m.box(-17.6, -3.6, TOP, 4.7, 2.75, 3.35, WHITE, top=ROOF, bottom=False)
    m.box(-17.0, -8.0, TOP, 4.3, 2.7, 2.38, WHITE, top=ROOF, bottom=False)
    m.box(-23.0, -2.9, TOP, 2.0, 4.1, 1.0, WHITE, top=ROOF, bottom=False)
    m.box(-9.0, -4.4, TOP, 3.4, 2.5, 2.5, GEAR, bottom=False)
    m.column(-9.0, -4.4, TOP + 2.5, 1.0, 1.25, GEAR, 12, cap=DARK)
    # Roof vents over the auditorium.
    for x, y, r, h in ((-19.7, 10.5, .85, 1.75), (-7.2, 16.2, .5, 1.1), (3.7, 16.2, .5, 1.1),
                       (-7.4, 3.2, .5, 1.1), (3.7, 3.4, .5, 1.1), (7.3, 10.3, .35, .8)):
        z = bow(x, y)
        m.column(x, y, z - .15, r * .7, h - .2, GEAR, 8, cap=False)
        m.column(x, y, z + h - .4, r, .4, GEAR, 10 if m.detail else 8)
    if m.detail:
        for y in (-6.5, -7.2, -7.9):
            m.box(-7.0, y, TOP + .35, 11.5, .16, .16, GEAR)
        for x0, x1, y in ((-13.6, -.6, -9.9), (13.6, 18, -11.8)):
            for z in (.55, 1.05):
                m.wire((x0, y, TOP + z), (x1, y, TOP + z), .03, FRAME)
            for i in range(6):
                x = x0 + (x1 - x0) * i / 5
                m.wire((x, y, TOP), (x, y, TOP + 1.05), .03, FRAME)


def marquee(m):
    """Ribbed steel canopy with rounded ends. The long sign face stays blank."""
    n, r = 7, 2.5
    pts = ([(-27.2, -8.8)] + arc(-24.7, -15, r, r, pi, 1.5 * pi, n)
           + arc(-12.5, -15, r, r, 1.5 * pi, 2 * pi, n) + [(-10, SOUTH)])
    w = Face(m, pts)
    z, top = 4.8, 6.98
    m.prism(pts, z, 6.33, STEEL, cap=DECK, bottom=True)
    w.slab(0, w.length, 6.33, top, 0, STEEL, inner=-.18, ends=False)
    a, b = w.s[1 + n] + .3, w.s[2 + n] - .3
    w.slab(a, b, 5.62, 6.82, .16, STEEL)
    for k in range(5):
        h = z + .06 + k * .43
        for p, q in ((0, a), (b, w.length)):
            w.slab(p, q, h, h + .3, .14, STEEL, ends=False) if m.detail else w.panel(p, q, h + .28, h + .4, RIB, .03)
        if m.detail and k < 2:
            w.slab(a, b, h, h + .3, .1, STEEL)
    for x, y in ((-24, -14.8), (-20, -15), (-16, -15), (-12.3, -14.8)):
        m.light(x, y, 1.9, 2.8, "ffd29a")
        if m.detail:
            m.box(x, y, 4.74, .7, .7, .05, warm("e8dfca"))


def build(m):
    shops(m)
    auditorium(m)
    offices(m)
    pylons(m)
    marquee(m)
    equipment(m)
