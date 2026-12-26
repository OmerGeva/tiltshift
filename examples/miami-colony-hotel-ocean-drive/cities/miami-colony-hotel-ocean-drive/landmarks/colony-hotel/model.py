"""Colony Hotel, 736 Ocean Drive, Miami Beach. Henry Hohauser, 1935.

The origin is the middle of the building. Ocean Drive is on the negative Y
side and the service lane, Ocean Court, on the positive Y side. Extents and
heights follow the 2024 federal lidar. Both signs are blank.
"""
from math import cos, pi, sin

from art import glass, leaf, lit, metal, warm

PLACE = dict(
    name="Colony Hotel",
    at=[-80.13159481, 25.77746144],
    angle=78.87,
    group="attraction",
    view=[0, -4, 5.5, 20.0, 61, -46],
    detail=60,
    replace=[[-6.05, -19.0, 6.05, 19.1]],
    lot=dict(ground=[-7.1, -21.1, 8.0, 19.13], surface="plaza"),
)

WALL = "b3d0e8"           # street front
PIER = "8db6dc"           # painted wall between the front windows
SIGN = "c3dbef"
SIDE = "dfe7ec"                   # plain stucco sides
COPING = "eef2f3"
NAVY = "34509a"
STRIPE = "3c5caa"
BLEND = "84a0cf"                  # the stripes seen from far away
TRIM = "f3f5f3"
ROOF = "a3a29d"
SHADE = "6f7c88"
PANE = glass("40525f")
LAMP = warm("40525f")
STEEL = metal("b4bbc0")
UNIT = metal("a5abad")
NEON = lit("3f7dff")

HALF, SOUTH, NORTH = 6.05, -19.0, 19.1     # outer walls, street to lane
DECK, TOP = 11.2, 12.4                     # roof and parapet
SILLS = (5.5, 8.4)                         # second and third floors
BROWS = (7.25, 10.17)                      # tops of the two eyebrows
MAST, NOSE = 12.9, -20.55                  # sign pylon top and front


def rounded(x, front, back, r, n):
    """A flat slab outline with two rounded corners on the street side."""
    ring = [(x, back), (-x, back)]
    for cx, start in ((-x + r, pi), (x - r, 1.5 * pi)):
        ring += [(cx + r * cos(start + pi * i / (2 * n)), front + r + r * sin(start + pi * i / (2 * n)))
                 for i in range(n + 1)]
    return ring


def shell(m):
    n = .6                                 # half width of the rear stair well
    ring = [(-HALF, SOUTH), (HALF, SOUTH), (HALF, NORTH), (n, NORTH), (n, 16.0), (-n, 16.0), (-n, NORTH), (-HALF, NORTH)]
    t = .25
    inner = [(-HALF + t, SOUTH + t), (HALF - t, SOUTH + t), (HALF - t, NORTH - t), (n + t, NORTH - t),
             (n + t, 16.0 - t), (-n - t, 16.0 - t), (-n - t, NORTH - t), (-HALF + t, NORTH - t)]
    pairs = list(zip(ring, ring[1:] + ring[:1]))
    for i, (a, b) in enumerate(pairs):
        m.quad((*a, 0), (*b, 0), (*b, TOP), (*a, TOP), PIER if i == 0 else SHADE if i in (3, 4, 5) else SIDE)
    for (a, b), (c, d) in zip(pairs, zip(inner, inner[1:] + inner[:1])):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), COPING)
        m.quad((*d, DECK), (*c, DECK), (*c, TOP), (*d, TOP), SIDE)
    m.cap(inner, DECK, ROOF)
    # The open escape stair drops toward the lane.
    m.quad((-n, 16.0, 10.9), (n, 16.0, 10.9), (n, NORTH, 8.4), (-n, NORTH, 8.4), "8d9499")
    m.quad((n, NORTH, 0), (-n, NORTH, 0), (-n, NORTH, 8.4), (n, NORTH, 8.4), SIDE)
    if m.detail:
        for i in range(9):
            y = 16.3 + i * .33
            m.box(0, y, 10.92 - (y - 16.0) * .806, 1.16, .16, .14, "b9bfc2", bottom=False)
        m.box(0, NORTH - .03, 9.4, 1.2, .05, .06, STEEL)


def sash(m, w, s, z, width, h, panes=2, on=False, out=.03):
    """One window. Its frame and bars appear only close up."""
    w.panel(s, z, width, h, LAMP if on else PANE, out + .02)
    if m.detail:
        w.panel(s, z - .07, width + .14, h + .14, TRIM, out)
        for i in range(1, panes):
            w.panel(s - width / 2 + width * i / panes, z, .055, h, TRIM, out + .04)
        w.panel(s, z + h * .74, width, .05, TRIM, out + .04)


def front(m):
    w = m.wall((-HALF, SOUTH), (HALF, SOUTH))
    mid = HALF
    n = 6 if m.detail else 3
    # Three broad bands step forward, with the striped middle left behind.
    for lo, hi in ((4.25, SILLS[0]), (BROWS[0], SILLS[1]), (BROWS[1], TOP)):
        for s in (-1, 1):
            m.box(s * 4.06, SOUTH - .06, lo, 4.0, .16, hi - lo, WALL)
            stripes(m, w, mid + s * 1.4, lo, hi)
    for z in SILLS:
        m.box(0, SOUTH - .06, z - .12, 2 * HALF + .1, .22, .13, NAVY)
    for top in BROWS:
        ring = rounded(6.72, -19.83, -16.2, .95, n)
        m.prism(ring, top - .19, top, NAVY, cap="d5e2ec", bottom=False)
        m.cap(ring[::-1], top - .19, "e6edf1")
    for k, z in enumerate(SILLS):
        h = BROWS[k] - .19 - z - .1
        for s in (-1, 1):
            on = (k, s) in ((0, 1),)
            for j, x in enumerate((3.83, 5.17)):
                sash(m, w, mid + s * x, z + .06, 1.27, h, 3, on and j == 0)
            sash(m, w, mid + s * 1.68, z + .06, .95, h, 2, (k, s) == (1, -1))
    if not m.detail:
        return
    for s in (-1, 1):
        w.box(mid + s * 4.06, TOP - .02, 4.0, .2, .1, COPING, .04)


def stripes(m, w, s, lo, hi):
    """Painted lines either side of the pylon."""
    if hi == TOP:
        if m.detail:
            for i in range(6):
                w.panel(s - .54 + i * .215, 11.72, .1, .62, STRIPE, .02)
        else:
            w.panel(s, 11.72, 1.2, .62, BLEND, .02)
        hi = 11.72
    lo, hi = max(lo, 4.65) + .1, hi - .14
    if not m.detail:
        w.panel(s, lo, 1.2, hi - lo, BLEND, .02)
        return
    count = round((hi - lo) / .18)
    for i in range(count):
        w.panel(s, lo + (hi - lo) * i / count, 1.2, .085, STRIPE, .02)


def street(m):
    """Glazed ground floor, entrance, steps and chrome rails."""
    w = m.wall((-HALF, SOUTH), (HALF, SOUTH))
    mid = HALF
    for s in (-1, 1):
        for j, x in enumerate((3.5, 4.98)):
            lamp = LAMP if (s, j) in ((-1, 0), (1, 1)) else PANE
            w.panel(mid + s * x, .55, 1.4, 2.1, lamp, .05)
            w.panel(mid + s * x, 3.05, 1.4, .98, PANE, .05)
        if m.detail:
            w.panel(mid + s * 4.24, .47, 3.0, 3.64, TRIM, .03)
            for x in (2.8, 3.5, 4.24, 4.98, 5.68):
                w.panel(mid + s * x, .55, .06, 3.5, TRIM, .07)
        w.box(mid + s * 4.24, 2.7, 3.3, .3, .24, NAVY, .1)
        w.panel(mid + s * 1.4, .3, .5, 2.35, PANE, .05)
        # Four rails turn the corner.
        for i in range(4):
            z, r, q = 3.36 + i * .25, .028, 4 if m.detail else 3
            y = SOUTH - .55
            m.beam((s * 2.6, y, z), (s * 6.55, y, z), r, STEEL, q)
            if m.detail:
                m.beam((s * 6.55, y, z), (s * 6.55, SOUTH + .9, z), r, STEEL, q)
        for x in (3.3, 5.0, 6.2) if m.detail else ():
            m.box(s * x, SOUTH - .28, 3.33, .05, .56, .8, STEEL)
    w.panel(mid, .3, 2.16, 2.85, TRIM, .04)
    for s in (-1, 1):
        w.panel(mid + s * .52, .42, .84, 2.15, LAMP, .07)
        w.panel(mid + s * .52, 2.72, .92, .36, PANE, .07)
        if m.detail:
            w.panel(mid + s * .14, 1.0, .04, .7, STEEL, .1)
    m.box(0, -19.6, 0, 3.9, 1.2, .3, "d2d4d0", bottom=False)
    m.box(0, -20.38, 0, 3.9, .36, .15, "c6c9c5", bottom=False)
    m.light(0, -20.2, 2.6, 4.4, "ffd09a")


def canopy(m):
    """The blank bowed sign panel above the entrance."""
    n = 18 if m.detail else 10
    ring = [(2.95, SOUTH), (-2.95, SOUTH)]
    for i in range(1, n):
        x = -2.95 * cos(pi * i / n)
        ring.append((x, SOUTH - 1.95 * (1 - (abs(x) / 2.95) ** 2.6) ** .5))
    m.prism(ring, 3.24, 4.56, SIGN, cap="dfe7ec")
    m.cap(ring[::-1], 3.24, warm("e8e6dc"))
    edge = [(x, y - .015) for x, y in ring[1:]] + [ring[0]]
    m.rail([(x, y, 4.56) for x, y in edge], .05, TRIM, 4 if m.detail else 3)
    m.rail([(x, y, 3.26) for x, y in edge], .035, NEON, 4 if m.detail else 3)


def pylon(m):
    """The tall blank sign, with its street edge curved into the top."""
    h, r, n = .75, .5, 6 if m.detail else 3
    back = -17.0
    side = [(NOSE, 4.5)]
    side += [(NOSE + r - r * cos(pi * i / (2 * n)), MAST - r + r * sin(pi * i / (2 * n))) for i in range(n + 1)]
    side += [(back, MAST), (back, 4.5)]
    for i in range(1, len(side) - 1):
        a, b, c = side[0], side[i], side[i + 1]
        m.tri((-h, *a), (-h, *b), (-h, *c), PIER)
        m.tri((h, *a), (h, *c), (h, *b), PIER)
    for i, (a, b) in enumerate(zip(side[:-1], side[1:])):
        m.quad((-h, *a), (h, *a), (h, *b), (-h, *b), SIDE if i > n else SIGN)
    # Raised border around the empty street face.
    for x in (-h + .06, h - .06):
        m.box(x, NOSE - .02, 4.6, .1, .07, 7.75, TRIM)
    for x in (-h - .03, h + .03):
        m.beam((x, NOSE - .02, 4.75), (x, NOSE - .02, 12.3), .035, NEON, 4 if m.detail else 3)


def neon(m):
    """Blue tubes on the parapet, and their wash over the front."""
    for s in (-1, 1):
        m.beam((s * 2.2, SOUTH - .22, 12.12), (s * 5.95, SOUTH - .22, 12.12), .05, NEON, 4 if m.detail else 3)
        for z, r in ((11.6, 3.0), (7.9, 2.7), (5.0, 2.9)):
            for x in (2.5, 5.0):
                m.light(s * x, SOUTH - .7, z, r, "2458ff")
        for z in (6.2, 8.9, 11.4):
            m.light(s * 1.35, NOSE + .5, z, 2.1, "2d66ff")
    for x in (-2, 0, 2):
        m.light(x, -21.0, 4.0, 2.4, "2d66ff")


def sides(m):
    """Bedroom windows along both narrow passages, and the lane front."""
    lights = {(-1, 1, 3), (-1, 2, 6), (-1, 1, 8), (1, 2, 2), (1, 1, 5), (1, 2, 8), (1, 0, 6)}
    for s in (-1, 1):
        w = m.wall((s * HALF, SOUTH if s > 0 else NORTH), (s * HALF, NORTH if s > 0 else SOUTH))

        def at(y):
            return y - SOUTH if s > 0 else NORTH - y
        for k, z in enumerate(SILLS):
            sash(m, w, at(-18.2), z + .06, 1.15, BROWS[k] - .35 - z, 2)     # the corner window turns
            w.panel(at(-17.6), z - .12, 2.8, .13, NAVY, .03)
        for f, z in enumerate((1.5, 5.75, 8.65)):
            for i in range(10):
                y = -14.3 + i * 3.42
                on = (s, f, i) in lights
                # The exhaust ducts rise in front of the south wall here.
                if s > 0 or i != 6:
                    sash(m, w, at(y + 1.62), z + .4, .5, .9, 1)
                if s < 0 and i == 7:
                    continue
                sash(m, w, at(y), z, 1.15, 1.3, 2, on)
                if m.detail:
                    w.box(at(y), z - .15, 1.4, .16, .09, COPING, .07)
        if m.detail:
            for y in (-12.7, -2.4, 7.9, 15.0):
                x = s * (HALF + .07)
                m.beam((x, y - .45, .2), (x, y - .45, 11.4), .045, SIDE, 4)
    w = m.wall((HALF, NORTH), (-HALF, NORTH))
    for f, z in enumerate((5.75, 8.65)):
        for x in (1.5, 4.2, 7.9, 10.6):
            sash(m, w, x, z, 1.1, 1.3, 2, (f, x) in ((0, 4.2), (1, 10.6)))
    for x, wide in ((2.0, 1.1), (4.4, 1.9), (8.4, 1.1), (10.4, 1.1)):
        w.panel(x, .05, wide, 2.2, "8b969d", .04)
    # Flat awning over the north passage.
    m.box(6.95, -15.9, 2.88, 1.75, 5.9, .1, "4a5f8d")
    for y in (-18.7, -13.1):
        m.box(7.7, y, 0, .08, .08, 2.88, STEEL, top=False)


def rooftop(m):
    x0 = -HALF + .02
    ring = [(x0, -14.5), (-1.35, -14.5), (-1.35, -11.8), (-.75, -11.8), (-.75, -9.2), (x0, -9.2)]
    m.prism(ring, DECK, 14.2, "e8edef", cap="c9cbc8")
    if m.detail:
        m.edge(ring, 14.2, .06, COPING, 4)
        m.box(-.74, -10.5, DECK, .06, .95, 2.05, "7d8a94")
        m.box(-3.4, -9.18, 12.3, 1.2, .06, .7, "56656f")
    # Two kitchen exhausts climb over the south parapet.
    for y, z, x, top in ((7.55, 12.12, -2.55, 13.5), (10.2, 12.48, -2.9, 13.9)):
        m.box((x - HALF - .3) / 2, y, z, x + HALF + .3, .62, .56, UNIT)
        m.box(-HALF - .34, y, 3.6, .56, .62, z - 3.04, UNIT)
        m.column(x, y, DECK, .34, top - DECK - .5, UNIT, 10 if m.detail else 6)
        m.column(x, y, top - .5, .6, .5, metal("8f979b"), 14 if m.detail else 8, .42)
    for i in range(4):
        box_unit(m, -4.85, .9 + i * 1.22, .8, .8, .85)
    box_unit(m, -4.9, -15.45, 1.5, .75, .95)
    box_unit(m, 1.75, 18.1, .95, 1.1, 2.25)
    box_unit(m, 3.5, 18.25, 1.0, .8, 1.0)
    m.box(1.08, 17.0, DECK, .45, 3.4, 1.2, "dfe4e5")
    if m.detail:
        for x, y in ((2.3, -.4), (4.3, 3.2), (-1.6, 4.4), (3.0, -13.2)):
            m.column(x, y, DECK, .09, .75, STEEL, 6)
        m.box(2.3, -.4, DECK, .7, .7, .12, "c8c9c5", bottom=False)
        for y in (-13.9, -4.0, 5.5, 13.0):
            m.box(1.2, y, DECK, 9.0, .04, .012, "9a9994", bottom=False)
        m.box(2.4, -15.4, DECK, 5.4, 4.4, .03, "bcb8ab", bottom=False)


def box_unit(m, x, y, w, d, h):
    m.box(x, y, DECK + .12, w, d, h - .12, UNIT)
    if m.detail:
        m.column(x, y, DECK + h, min(w, d) * .38, .05, "575f64", 10)


def terrace(m):
    """Planters and tables on the hotel's own strip in front of the wall."""
    for s in (-1, 1):
        for x in (2.5, 5.9):
            m.column(s * x, -20.45, 0, .24, .62, "f0f1ee", 10 if m.detail else 6, .3)
            m.dome(s * x, -20.45, .6, .46, 1.05, leaf("4f7c3e"), 8 if m.detail else 6, 4 if m.detail else 2)
        for x in (3.6, 4.9) if m.detail else ():
            m.box(s * x, -20.25, .7, .7, .7, .05, "f2f2ef")
            m.column(s * x, -20.25, 0, .05, .7, SHADE, 6, cap=False)
            for d in (-.5, .5):
                m.box(s * x + d, -20.25, .4, .36, .4, .06, "dcdcd4")
                m.box(s * x + d * 1.34, -20.25, .0, .05, .4, .85, "dcdcd4")


def build(m):
    shell(m)
    front(m)
    street(m)
    canopy(m)
    pylon(m)
    neon(m)
    sides(m)
    rooftop(m)
    terrace(m)
