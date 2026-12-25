"""The Clevelander, Ocean Drive, Miami Beach. Hotel of 1938, curved annex and pool court.

The origin is the middle of the five-storey block. Ocean Drive is on the
negative Y side, 10th Street on negative X. Extents follow the 2018 federal lidar.
"""
from math import cos, pi, sin, tau

from art import circle, glass, metal, rectangle, warm, water

HW, FRONT, BACK = 6.25, -19.4, 19.2            # hotel walls
ARC = [(-33.8, 4.6), (-31.4, 5.6), (-29, 6.25), (-26.5, 6.85), (-24, 7.2), (-21.5, 7.3),
       (-19, 7.2), (-16.5, 6.8), (-14, 6.2), (-12, 5.65), (-10.2, 5.2)]
GROUND = [(-37.2, -14.5), (-31, -20.2), (-27, -21.5), (7, -21.5), (7, 19.25), (-37.2, 19.25)]
# Low roof along 10th Street, on the lidar at 3.5 m.
WALK = [(-36.6, -4), (-36.2, -13.4), (-33.4, -14.2), (-33.2, -5), (-32.6, 3.8), (-35, 6.3), (-36.6, 6.3)]

PLACE = dict(
    name="The Clevelander", at=[-80.13086136, 25.78083667], angle=78.75, group="attraction",
    view=[-13, -4, 7, 19.35, 60, -47], detail=60,
    replace=[[-HW, FRONT, HW, BACK],
             [(-36.7, 7.2)] + ARC + [(-8.8, 8.4), (-HW, 8.4), (-HW, 18.8), (-36.7, 18.8)], WALK],
    lot=dict(ground=GROUND, surface="plaza"),
)

WALL, TRIM, SHADE = "f1ede3", "fbf8f0", "d9d3c6"
DECK, TILE, DARK = "c9c4b8", "c9b598", "50555b"
CORAL, CORALSIDE = "dd9189", "c97770"
PANE, LAMP = glass("34444f"), warm("34444f")
STEEL, WOOD = metal("a9b0b5"), "8a5233"
HEADS = [7.15, 10.5, 13.5, 16.5]               # undersides of the measured sunshades
WIN = 1.8


def occupied(*key):
    n = 7
    for k in key:
        n = (n * 31 + k * 17 + 5) % 101
    return n % 9 < 2


def window(m, w, s, z, width, h, parts, on, out=.05):
    """Steel-look sash: heavy mullions and thin glazing bars. Same light at both levels."""
    if m.detail:
        w.panel(s, z - .07, width + .16, h + .14, TRIM, out)
    w.panel(s, z, width, h, LAMP if on else PANE, out + .03)
    if m.detail:
        for i in range(1, parts):
            w.panel(s - width / 2 + width * i / parts, z, .075, h, TRIM, out + .06)
        w.panel(s, z + h / 2 - .035, width, .07, TRIM, out + .063)
        for q in (.25, .75):
            w.panel(s, z + h * q - .015, width, .03, TRIM, out + .057)


def shade(m, w, s, z, width, depth):
    """A thin slab projecting from the wall face."""
    w.box(s, z, width, depth, .2, TRIM, depth / 2 - .02)


def front(m):
    w = m.wall((-HW, FRONT), (HW, FRONT))
    for x in (-4.12, 4.12):
        for f, z in enumerate(HEADS):
            window(m, w, HW + x, z - WIN - .08, 2.75, WIN, 3, occupied(1, f, int(x)))
            shade(m, w, HW + x, z, 3.15, .62)
            if m.detail and f < 3:                  # shallow fluting between floors
                for d, h in ((-.24, .9), (0, 1.02), (.24, .9)):
                    w.panel(HW + x + d, z + .24, .15, h, SHADE if d == 0 else TRIM, .03)
        w.box(HW + x, HEADS[3] - WIN - .72, 2.95, .34, .56, TRIM, .14)
        if m.detail:
            for d in (-.24, 0, .24):
                w.panel(HW + x + d, 16.75, .15, 1.62, SHADE if d == 0 else TRIM, .03)
    # The center bay stands slightly forward and climbs in steps above the roof.
    m.box(0, FRONT - .05, 4.45, 3.7, .34, 14.35, WALL, bottom=False)
    c = m.wall((-HW, FRONT - .22), (HW, FRONT - .22))
    for f, z in enumerate(HEADS):
        window(m, c, HW, z - WIN - .08, 2.6, WIN, 3, occupied(2, f))
        if f:
            c.box(HW, z - WIN - .78, 2.85, .24, .6, TRIM, .1)
            if m.detail:
                y = z - WIN - .48
                for d in (-.93, .93):
                    c.panel(HW + d, y - .15, .78, .3, SHADE, .24)
                m.quad(*[c.pt(HW + u, y + v, .24) for u, v in ((-.36, 0), (0, -.17), (.36, 0), (0, .17))], SHADE)
    shade(m, c, HW, HEADS[3], 3.0, .6)
    y, d = FRONT + .1, .62
    m.box(0, y, 18.3, 5.2, d, 1.05, WALL)
    m.box(0, y - .03, 18.3, 3.0, d + .1, 1.3, WALL)
    m.box(0, y - .06, 18.3, 1.9, d + .2, 1.45, WALL)
    m.box(0, y - .1, 17.0, .66, d + .34, 2.92, SHADE)
    if m.detail:
        for side in (-1, 1):
            # Each strip sits on the face of its own step.
            for i, (u, top, out) in enumerate(((.53, 19.7, .18), (.78, 19.7, .18), (1.12, 19.55, .1),
                                               (1.36, 19.55, .1), (1.75, 19.3, .03), (2.0, 19.3, .03), (2.3, 19.3, .03))):
                c.panel(HW + side * u, 18.4, .13, top - 18.4, TRIM if i % 2 else SHADE, out)


def porch(m):
    """Recessed ground floor behind piers, under the full-width canopy."""
    y = FRONT + 2.4
    w = m.wall((-HW, y), (HW, y))
    m.quad((-HW, y, 0), (HW, y, 0), (HW, y, 4.0), (-HW, y, 4.0), WALL)
    m.quad((-HW, FRONT, .12), (HW, FRONT, .12), (HW, y, .12), (-HW, y, .12), "a9b8a4")
    m.quad((-HW, FRONT, 4.0), (-HW, y, 4.0), (HW, y, 4.0), (HW, FRONT, 4.0), TRIM)
    m.quad((HW, y, 0), (HW, FRONT, 0), (HW, FRONT, 4), (HW, y, 4), WALL)
    for x in (-5.85, -2.0, 2.0, 5.85):
        m.box(x, FRONT + .4, 0, .75, .75, 4.0, WALL, top=False, bottom=False)
    for x in (-4.0, 4.0):
        window(m, w, HW + x, .75, 2.9, 2.5, 3, True)
    w.panel(HW, .12, 2.9, 3.4, "d8c6a4", .04)
    w.panel(HW, .12, 1.75, 2.75, WOOD, .08)
    for d in (-.42, .42):
        w.panel(HW + d, .5, .58, 1.6, LAMP, .11)
    w.panel(HW, 2.25, 1.5, .48, LAMP, .11)
    if m.detail:                                    # stone roundels around the door
        for x, z in [(s * 1.17, z) for s in (-1, 1) for z in (.7, 1.45, 2.2, 2.9)] + [(-.45, 3.17), (.45, 3.17)]:
            a = [w.pt(HW + x + .13 * cos(tau * i / 8), z + .13 * sin(tau * i / 8), .12) for i in range(8)]
            for i in range(1, 7):
                m.tri(a[0], a[i], a[i + 1], "a5705c")
    m.box(-.15, FRONT - .85, 4.02, 13.5, 1.95, .4, TRIM)
    # Blank rail where the sign stands. No lettering.
    m.box(0, FRONT - 1.5, 4.42, 6.2, .1, .5, STEEL)
    m.light(0, FRONT - .4, 3.4, 6.5, "ffd2a0")
    m.light(-4.2, FRONT - .4, 3.4, 4.5, "ffb7a0")


# Distance from the street front, width and sash count along the sides.
SOUTH = [(1.55, 1.15, 1), (6.2, 1.2, 1), (9.1, .75, 1), (12.6, 2.1, 2), (17.6, 1.9, 2), (20.8, .75, 1),
         (23.4, 1.8, 2), (27.0, 1.8, 2), (29.9, .75, 1), (32.8, 1.8, 2), (36.8, 1.3, 1)]
NORTH = [(2.2, 1.2, 1), (6.4, 1.8, 2), (10.2, .75, 1), (13.8, 1.8, 2), (18.4, 1.8, 2),
         (22.2, .75, 1), (25.6, 1.8, 2), (29.6, 1.8, 2), (33, .75, 1), (36.4, 1.5, 2)]


def sides(m):
    length = BACK - FRONT
    south = m.wall((-HW, BACK), (-HW, FRONT))
    north = m.wall((HW, FRONT), (HW, BACK))
    for f, z in enumerate(HEADS):
        for w, bays, j in ((south, SOUTH, 3), (north, NORTH, 4)):
            at = (lambda d: length - d) if j == 3 else (lambda d: d)
            for i, (d, width, parts) in enumerate(bays):
                if j == 3 and d > 28 and f < 2:     # the annex stands here
                    continue
                h = WIN if width > 1 else 1.2
                window(m, w, at(d), z - h - .08, width, h, parts, occupied(j, f, i))
            # Continuous sunshades double as string courses.
            shade(m, w, length / 2, z, length - .5, .48)
    for i, d in enumerate((7.2, 10.6, 14, 17.4, 20.8, 24.2)):
        window(m, south, length - d, .9, 1.9, 2.1, 2, i in (0, 1, 3))
    rear = m.wall((HW, BACK), (-HW, BACK))
    for f, z in enumerate(HEADS):
        for i, s in enumerate((2, 6.25, 10.5)):
            window(m, rear, s, z - 1.6, 1.3, 1.5, 2, occupied(5, f, i))


def parapet(m, ring, z, top, t=.3, tint=WALL):
    """A thin wall on the inside of a counterclockwise roof edge, one box per side."""
    for (a, b), (c, d) in zip(ring, ring[1:] + ring[:1]):
        w = m.wall((a, b), (c, d))
        w.box(w.length / 2, z, w.length, t, top - z, tint, -t / 2 - .004)


def hotel(m):
    ring = rectangle(0, (FRONT + BACK) / 2, 2 * HW, BACK - FRONT)
    m.quad((-HW, FRONT, 4.0), (HW, FRONT, 4.0), (HW, FRONT, 17.55), (-HW, FRONT, 17.55), WALL)
    m.quad((HW, FRONT, 4.0), (HW, BACK, 4.0), (HW, BACK, 17.55), (HW, FRONT, 17.55), WALL)
    m.quad((HW, FRONT + 2.4, 0), (HW, BACK, 0), (HW, BACK, 4.0), (HW, FRONT + 2.4, 4.0), WALL)
    m.quad((HW, BACK, 0), (-HW, BACK, 0), (-HW, BACK, 17.55), (HW, BACK, 17.55), WALL)
    m.quad((-HW, BACK, 0), (-HW, FRONT + 2.4, 0), (-HW, FRONT + 2.4, 4.0), (-HW, BACK, 4.0), WALL)
    m.quad((-HW, BACK, 4.0), (-HW, FRONT, 4.0), (-HW, FRONT, 17.55), (-HW, BACK, 17.55), WALL)
    m.cap(ring, 17.55, DECK)
    parapet(m, ring, 17.55, 18.45)
    front(m)
    porch(m)
    sides(m)


def rooftop(m):
    z = 17.55
    # Stair and elevator tower, with the lower rooms and shelter toward the street.
    m.box(2.5, -4.55, z, 7.4, 3.7, 7.3, WALL)
    m.box(4.4, -7.1, z, 3.6, 1.4, 7.3, WALL)
    m.box(.65, -7.1, z, 3.7, 1.4, 2.95, SHADE)
    m.box(2.5, -9.0, z, 7.4, 2.4, 4.6, WALL)
    m.quad((-1.1, -13.2, 20.25), (6.1, -13.2, 20.25), (6.1, -10.2, 20.95), (-1.1, -10.2, 20.95), TRIM)
    m.quad((-1.1, -13.2, 20.13), (-1.1, -10.2, 20.83), (6.1, -10.2, 20.83), (6.1, -13.2, 20.13), SHADE)
    for x in (-.95, 2.5, 5.95):
        m.box(x, -13.05, z, .16, .16, 2.62, TRIM)
    # Mast and its cage.
    m.beam((4.35, -7.4, 24.85), (4.35, -7.4, 30.4), .075, STEEL, 5)
    m.box(4.35, -7.4, 24.85, .5, .5, .5, STEEL)
    # Rear penthouse and the long screen in front of the machinery.
    m.box(0, 17.05, z, 12.1, 4.0, 2.95, WALL)
    m.box(-.1, 17.5, 20.5, 3.4, 2.6, 1.4, SHADE)
    m.box(-.8, 14.4, z, 4.6, 1.3, 2.95, WALL)
    m.box(.55, 5.7, z, .5, 16, 2.05, WALL)
    m.quad((.85, -2.6, z + .03), (5.9, -2.6, z + .03), (5.9, 14.9, z + .03), (.85, 14.9, z + .03), DARK)
    for y, d in ((.6, 1.6), (4.2, 3.4), (8.4, 2.4), (12, 2)):
        m.box(3.7, y, z + .03, 1.9, d, 1.75, "a4a9aa")
        if m.detail:
            for k in range(max(1, int(d / 1.1))):
                m.column(3.7, y - d / 2 + .6 + k * 1.1, z + 1.78, .4, .08, DARK, 10)
    # Guard rail above the parapet.
    path = [(-6.1, 14.8), (-6.1, -19.2), (-2.75, -19.2)]
    path2 = [(2.75, -19.2), (6.1, -19.2), (6.1, -10.4)]
    for p in (path, path2):
        for a, b in zip(p, p[1:]):
            m.wire((*a, 19.05), (*b, 19.05), .035, STEEL)
            if m.detail:
                m.wire((*a, 18.75), (*b, 18.75), .025, STEEL)
                n = max(1, round(abs(b[0] - a[0] + b[1] - a[1]) / 2))
                for i in range(n + 1):
                    x, y = a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n
                    m.wire((x, y, 18.45), (x, y, 19.05), .03, STEEL)
    if m.detail:
        for i in range(8):                          # terrace seating and planters
            y = 11.5 - i * 3
            m.box(-5.35, y, z, .5, 1.5, .75, "5f7d4f")
            m.box(-3.5, y, z, 1.7, .65, .35, TRIM)
        m.box(-2.9, -16.6, z, 2.2, .7, 1.05, DARK)
    m.light(-3, -8, 18.4, 6, "ffc58c")


def annex(m):
    """The low wing: three floors with a front that bends round the pool."""
    # Behind the arc the roof steps up to open mechanical screens at the 10th Street end.
    body = ARC + [(-8.8, 8.4), (-8.8, 18.8), (-36.7, 18.8), (-36.7, 7.2), (-33.8, 7.2)]
    m.prism(body, 0, 11.4, WALL, cap="a9b1bd")
    link = [(-8.8, 8.4), (-HW, 8.4), (-HW, 18.8), (-8.8, 18.8)]
    m.prism(link, 0, 12.4, WALL, cap=DECK)
    w = m.wall((-8.8, 8.4), (-HW, 8.4))
    for i in range(3):                              # glazed stair
        window(m, w, w.length / 2, .8 + i * 3.7, 1.9, 2.9, 3, i == 1)
    for i, (a, b) in enumerate(zip(ARC, ARC[1:])):
        w = m.wall(a, b)
        s = w.length / 2
        w.box(s, 11.4, w.length + .1, .6, .55, TRIM, .12)
        for z in (3.6, 7.15):
            w.box(s, z, w.length + .1, .7, .22, TRIM, .3)
        for f, z in enumerate((.6, 4.75, 8.3)):
            if m.detail or occupied(6, f, i):
                window(m, w, s, z, w.length - .55, 1.9 if f else 2.6, 2, occupied(6, f, i))
        if not m.detail:                            # keep the dark bands far away
            for f, z in enumerate((.6, 4.75, 8.3)):
                if not occupied(6, f, i):
                    w.panel(s, z, w.length - .55, 1.9 if f else 2.6, PANE, .08)
    high = [(-36.7, 7.2), (-26.8, 9.2), (-23.7, 9.2), (-23.7, 13), (-20.4, 13), (-20.4, 18.8), (-36.7, 18.8)]
    m.sides(high, 11.4, high, 14.8, WALL)
    m.cap(high, 14.8, DARK)
    parapet(m, high, 14.8, 15.35, .25)
    m.box(-24.9, 16.3, 14.8, 8.9, 4.7, 2.4, WALL)
    m.box(-35.0, 11.4, 14.8, 1.6, 6.6, 1.7, "a4a9aa")
    for x, y, a, b in ((-31.8, 15.8, 2.6, 2.2), (-31.8, 11.2, 2.4, 3), (-27.6, 11.4, 2, 2.2)):
        m.box(x, y, 14.8, a, b, 1.25, "a4a9aa")
        if m.detail:
            for k in (-.5, .5):
                m.column(x + k, y, 16.05, .42, .08, DARK, 10)
    m.quad((-20.2, 16.9, 11.43), (-9, 16.9, 11.43), (-9, 18.6, 11.43), (-20.2, 18.6, 11.43), "7f9470")
    for i in range(4):
        m.box(-18.6 + 2.6 * i, 17.8, 11.4, 1.3, 1.1, 1.5, "5f7d4f")
    end = m.wall((-36.7, 18.8), (-36.7, 7.2))
    back = m.wall((-8.8, 18.8), (-36.7, 18.8))
    for f, z in enumerate((4.75, 8.3, 11.9)):
        for i, s in enumerate((2.2, 5.8, 9.4)):
            window(m, end, s, z, 1.7, 1.7, 2, occupied(7, f, i))
        for i in range(8):
            if f < 2 or i > 3:
                window(m, back, 1.8 + 3.45 * i, z, 1.5, 1.5, 2, occupied(8, f, i))
    if m.detail:
        for i in range(7):
            x = -21 + i * 1.75
            m.box(x, 13.2 if i % 2 else 9.6, 11.4, .65, 1.8, .32, TRIM)
        for (a, b), (c, d) in zip(ARC[3:], ARC[4:]):
            m.wire((a, b + .1, 12.5), (c, d + .1, 12.5), .03, STEEL)


def slab(m, ring, z, h, top, side):
    m.prism(ring, z, z + h, side, cap=top, bottom=True)


def ellipse(x, y, a, b, n, turn=0):
    return [(x + a * cos(tau * i / n) * cos(turn) - b * sin(tau * i / n) * sin(turn),
             y + a * cos(tau * i / n) * sin(turn) + b * sin(tau * i / n) * cos(turn)) for i in range(n)]


def court(m):
    n = 20 if m.detail else 12
    deck = [(-36.9, -14), (-30.8, -19.6), (-26.9, -20.9), (-6.9, -20.9), (-6.9, 8), (-10, 5.2)] + ARC[::-1][1:] + [(-36.9, 6.8)]
    m.cap(deck, .06, TILE)
    # Two overlapping rounded pools with a pale rim.
    for x, y, a, b, tint in ((-12.9, 1.0, 3.6, 4.0, "2c6f96"), (-13.0, -5.4, 3.5, 4.4, "58b9c4")):
        m.cap(ellipse(x, y, a + .4, b + .4, n), .1 if y > 0 else .13, CORAL)
        m.cap(ellipse(x, y, a, b, n), .16 if y > 0 else .19, water(tint))
    # Canopy that sweeps from the hotel corner across the court.
    outer = [(-21.5, -13.9), (-16, -15.0), (-11, -16.7), (-6.95, -18.9)]
    inner = [(-6.95, -15.6), (-11, -13.6), (-16, -12.1), (-21.5, -11.0)]
    slab(m, outer + inner, 3.1, .32, CORAL, CORALSIDE)
    slab(m, [(-11, -13.6), (-6.95, -15.6), (-6.95, -9.6), (-9.6, -11.4)], 3.1, .24, TRIM, TRIM)
    slab(m, WALK, 3.2, .32, CORAL, CORALSIDE)
    for x, y in [(-20, -12.6), (-16, -13.5), (-12, -14.9), (-8.4, -16.8), (-35, -12.4), (-35, -8), (-35, -3.5), (-34.9, 1), (-34.9, 5)]:
        for d in (-.4, .4):
            m.beam((x, y, .06), (x + d, y, 3.12), .075, CORALSIDE, 4)
    # Round bar roof on blue pylons, and a plain white shade over the terrace.
    bar = ellipse(-24.7, -12.4, 3.6, 3.0, n)
    m.prism(bar, 3.3, 3.8, "2f4a6b", roof=ellipse(-24.7, -12.4, 4.1, 3.45, n), cap="38557a", bottom=True)
    m.prism(ellipse(-24.7, -12.4, 2.4, 1.9, n), .06, 1.15, "8fb7bf", cap="dfe6e2")
    for d in (-1.1, 1.1):
        m.column(-24.7 + d, -12.4, 1.15, .38, 2.2, "3f74a8", 8, cap=False)
    m.prism(ellipse(-25.4, .3, 5.2, 3.3, n), 3.0, 3.35, TRIM, roof=ellipse(-25.4, .3, 4.6, 2.8, n), bottom=True)
    for i in range(4):
        m.beam((-25.4 + (4 if i % 2 else -4), .3 + (1.6 if i > 1 else -1.6), .06),
               (-25.4 + (4 if i % 2 else -4), .3 + (1.6 if i > 1 else -1.6), 3.05), .07, STEEL, 5)
    for x, y in ((-8.2, 5.4), (-8.2, 1.6), (-18.4, 3.6), (-18.2, -.6), (-18.3, -4.9), (-17.9, -9), (-30.3, -8.2)):
        m.column(x, y, 2.25, 1.5, .55, "e8b3b0", 8, upper=.06, cap=False)
        m.column(x, y, 2.24, 1.5, .01, "d99c99", 8)
        m.beam((x, y, .06), (x, y, 2.5), .04, STEEL, 4)
        if m.detail:
            m.box(x, y, .06, .9, .9, .7, TRIM)
            for d in (-1, 1):
                m.box(x + d, y, .06, .5, .55, .45, "4a92a8")
    # Hedge between the canopy and the sidewalk.
    for a, b, d in ((-20.5, -16.8, 1.6), (-15.6, -18.1, 1.6), (-10.6, -19.6, 1.3)):
        m.box(a, b, .06, 4.2, d, .85, "4d7a48")
    for x, y, h in ((-26.6, -4.6, 11), (-22, -6, 10.4), (-19.2, -8.2, 10), (-19.6, -10.2, 10), (-32, -11.5, 10),
                    (-31, .5, 10.3), (-32.5, -16.6, 11.5), (-24.5, -18, 10.2), (-18.2, -18.4, 9.8), (-11.5, -20.2, 10.8)):
        m.tree(x, y, .06, h, "palm")
    m.light(-13, -5, .6, 7, "62d5e8")
    m.light(-14, -13.8, 2.9, 7, "ff9a9a")
    m.light(-24.7, -12.4, 3, 6, "9ab8ff")
    m.light(-34.8, -4, 2.9, 6, "ff9a9a")


def build(m):
    hotel(m)
    rooftop(m)
    annex(m)
    court(m)
