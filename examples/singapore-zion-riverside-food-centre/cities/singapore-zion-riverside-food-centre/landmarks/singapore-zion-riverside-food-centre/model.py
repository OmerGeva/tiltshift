"""Zion Riverside Food Centre, a single-storey hawker centre on Zion Road.

Two low sheds meet in an L around a dining court beside the canal. Each metal
roof is lowest behind the stalls and climbs towards the court. Zion Road is on
the negative Y side. Plan from one Open Buildings outline; heights estimated.
"""
from math import cos, pi, sin

from art import glass, leaf, metal, pavers, standing_seam, turf, warm

ROAD = -22.99                       # eave of the road wing
WEST, EAST = -15.08, 15.08          # canal end and outer eave of the long wing
INNER, COURT = 3.77, -9.65          # the two court edges of the L
NORTH, STEP = 20.22, 23.03          # far end of the long wing, with its step
WALK = (7.2, 12.28, -31.42)         # vaulted walkway: two sides and outer end

PLACE = dict(
    name="Zion Riverside Food Centre",
    at=[103.83119582615177, 1.2923838604999578],
    angle=123.3365,
    group="attraction",
    view=[0, -5, 2, 19.7, 57, 206],
    detail=60,
    replace=[[[WEST, ROAD], [EAST, ROAD], [EAST, NORTH], [12.28, NORTH], [12.28, STEP],
              [INNER, STEP], [INNER, COURT], [WEST, COURT]]],
    lot=dict(ground=[[-16.6, -31.9], [16.2, -31.9], [16.2, 24.2], [-9.5, 24.2], [-16.6, 6]],
             driveway=dict(path=[[9.74, -23.2], [9.74, -31.8]], width=3.6, color="b9b1a4")),
)

ROOF = standing_seam("a9614b")
TRIM = "8f4637"
GUTTER = "e6e0d4"
SOFFIT = "b9b8b0"
CREAM = "ebe3cd"
TILE = "9c4f40"
DOOR = "ddd8c2"
SLAT = "bdb8a4"
YELLOW = "e8aa2c"
WALL = "ecc950"
GREEN = "2f6144"
STEEL = metal("b9bec0")
MESH = "aaa699"
VENT = metal("b26a58")
AWNING = metal("6d747b")
DARK = "3c3f40"
FLOOR = pavers("93a6a6")
EDGE = "c8b183"
DECK = pavers("77706a")
HATCH = glass("33383a")
SIGNS = ("b83b30", "3a6f9c", "d8b64a", "d9d2c0", "a8472f")
LAMP = warm("f3dfae")

EAVE, FALL = 3.75, .2
MAIN = [(INNER, 5.6), (5.4, 6.0), (EAST, EAVE)]            # section across X
WING = [(ROAD, EAVE), (-11.3, 5.55), (COURT, 5.2)]         # section across Y


def height(section, s):
    for (a, p), (b, q) in zip(section, section[1:]):
        if a <= s <= b:
            return p + (q - p) * (s - a) / (b - a)


def slab(m, corners, thick=FALL):
    """A sloping sheet, seen from both sides. Corners run counterclockwise."""
    m.quad(*corners, ROOF)
    m.quad(*[(x, y, z - thick) for x, y, z in corners[::-1]], SOFFIT)


def fascia(m, a, b, h=.34, tint=TRIM):
    """An upright edge board, its outside to the right of a to b."""
    low = lambda p: (p[0], p[1], p[2] - h)
    m.quad(low(a), low(b), b, a, tint)
    m.quad(low(b), low(a), a, b, tint)


def roofs(m):
    # Long wing. The far end steps back by the outer 2.8 m.
    zs = height(MAIN, 12.28)
    for (a, p), (b, q), far in (((INNER, 5.6), (5.4, 6.0), STEP), ((5.4, 6.0), (12.28, zs), STEP),
                                ((12.28, zs), (EAST, EAVE), NORTH)):
        slab(m, [(a, ROAD, p), (b, ROAD, q), (b, far, q), (a, far, p)])
        fascia(m, (a, ROAD, p), (b, ROAD, q))
        fascia(m, (b, far, q), (a, far, p))
    fascia(m, (12.28, NORTH, zs), (12.28, STEP, zs))
    fascia(m, (EAST, ROAD, EAVE), (EAST, NORTH, EAVE))
    fascia(m, (INNER, STEP, 5.6), (INNER, ROAD, 5.6))
    # Road wing, with a slightly bowed canal end.
    def west(y):
        t = (y - ROAD) / (COURT - ROAD)
        return WEST + .9 * (2 * t - 1) ** 2
    ys = [ROAD, -20, -15.5, -11.3, COURT]
    for c, d in zip(ys, ys[1:]):
        p, q = height(WING, c), height(WING, d)
        slab(m, [(west(c), c, p), (INNER, c, p), (INNER, d, q), (west(d), d, q)])
        fascia(m, (west(d), d, q), (west(c), c, p))
    fascia(m, (west(ROAD), ROAD, EAVE), (INNER, ROAD, EAVE))
    fascia(m, (INNER, COURT, 5.2), (west(COURT), COURT, 5.2))
    # Pale gutters under both low eaves.
    m.box((WEST + .9 + INNER) / 2, ROAD + .22, EAVE - .56, INNER - WEST - 1, .3, .24, GUTTER)
    m.box(EAST - .22, (ROAD + NORTH) / 2, EAVE - .56, .3, NORTH - ROAD - .1, .24, GUTTER)


def exhaust(m, x, y, z, turn=0):
    """A screened kitchen extract, standing on the slope."""
    w, d = (2.3, 1.15) if not turn else (1.15, 2.3)
    m.box(x, y, z - .35, w, d, 1.3, MESH)
    if m.detail:
        m.box(x, y, z + .95, w + .1, d + .1, .07, "9b978b")
        m.box(x, y, z - .3, w + .06, d + .06, .28, TRIM, top=False, bottom=False)


def ventilator(m, x, y, z):
    n = 9 if m.detail else 5
    m.column(x, y, z - .2, .3, .55, VENT, n, cap=False)
    m.lathe(x, y, [(.34, z + .3), (.5, z + .55), (.36, z + .8), (0, z + .9)], VENT, n)


def equipment(m):
    for i, x in enumerate((-12.2, -7.6, -3, 1.4)):
        exhaust(m, x, -18.2, height(WING, -18.2))
        if i < 3:
            ventilator(m, x + 2.3, -17.2, height(WING, -17.2))
    for y in (-17, -9.5, -2, 5.5, 13):
        exhaust(m, 10.7, y, height(MAIN, 10.7), 1)
        ventilator(m, 9.6, y + 3.6, height(MAIN, 9.6))


def stalls(m, a, b, n, lit, skip=()):
    """A row of kitchens from a to b, with their backs to the right."""
    w = m.wall(a, b)
    bay = w.length / n
    depth = 3.1
    w.box(w.length / 2, .15, w.length, depth, .95, TILE, out=-depth / 2, top=CREAM)
    w.panel(w.length / 2, 1.1, w.length, .3, CREAM, .02)
    # Dark kitchens above the counters, with a lintel at the front.
    w.box(w.length / 2, 1.1, w.length - .1, depth - .9, 1.75, DARK, out=-depth / 2, top=False)
    front = m.wall(b, a)
    for i in range(n):
        s = bay * (i + .5)
        # Unlettered menu boards. A few stay lit after dark.
        k = n - 1 - i
        f = front.length - s
        on = i in lit
        front.panel(f, 2.32, bay * .84, .56, LAMP if on else SIGNS[(i * 3 + n) % 5], depth + .04)
        if i not in skip:
            w.panel(s + bay * .16, .22, bay * .5, 1.12, DOOR, .05)
        if m.detail:
            front.panel(f, 1.25, bay * .8, .9, HATCH, depth - .4)
            front.box(f, 1.02, bay * .92, .5, .08, STEEL, out=depth - .1)
            w.box(bay * i + .06, 1.1, .12, depth - .2, 1.95, CREAM, out=-depth / 2)
            w.panel(s, 1.55, bay * .72, .62, STEEL, -.4)
            if i not in skip:
                for z in (.42, .62, .82, 1.02):
                    w.panel(s + bay * .16, z, bay * .42, .07, SLAT, .07)
    # Tilted sunshades hang under the eave, one to each bay.
    for i in range(n):
        s0, s1 = bay * i + .06, bay * (i + 1) - .06
        p = [w.pt(s0, 2.72, 1.08), w.pt(s1, 2.72, 1.08), w.pt(s1, 3.12, .05), w.pt(s0, 3.12, .05)]
        m.quad(*p, AWNING)
        m.quad(*p[::-1], AWNING)


def table(m, x, y, turn=0):
    w, d = (1.7, .75) if not turn else (.75, 1.7)
    m.box(x, y, .82, w, d, .07, GREEN)
    m.box(x, y, .15, .16, .16, .67, DARK, top=False, bottom=False)
    for s in (-1, 1):
        dx, dy = (0, .68 * s) if not turn else (.68 * s, 0)
        m.box(x + dx, y + dy, .52, w if not turn else .3, .3 if not turn else d, .06, GREEN)


def umbrella(m, x, y, tint):
    m.column(x, y, .1, .05, 2.5, STEEL, 5, cap=False)
    m.column(x, y, 2.35, 1.6, .65, tint, 8, upper=.06)
    if m.detail:
        m.cap([(x + 1.6 * cos(-i * pi / 4), y + 1.6 * sin(-i * pi / 4)) for i in range(8)], 2.36, tint)


def posts(m):
    n = 9 if m.detail else 5
    for y in (-22.2, -16, -8.8, -2.6, 3.6, 9.8, 16, 22.3):
        m.column(4.5, y, .1, .19, 5.45, YELLOW if y < -10 else GREEN, n, cap=False)
    for x in (-13.6, -9.2, -4.8, -.4):
        m.column(x, -10.5, .1, .19, 5.0, YELLOW, n, cap=False)
    for x in (-12.9, -8.2, -3.5, 1.2):
        m.column(x, -22.35, .1, .16, 3.3, YELLOW, n, cap=False)
    for y in (-14, -7, 0, 7, 14, 19.9):
        m.column(14.45, y, .1, .16, 3.3, YELLOW, n, cap=False)
    if m.detail:
        for y in (-16, -8.8, -2.6, 3.6, 9.8, 16):           # rafters over the hall
            m.beam((4.5, y, 5.45), (14.6, y, 3.5), .09, GREEN, 4)
        for i in range(8):                                  # pendants
            x, y = 7.6, -19 + 5.4 * i
            m.beam((x, y, 3.6), (x, y, 5.2), .02, DARK, 3)
            m.column(x, y, 3.25, .17, .36, DARK, 6)
            m.box(x, y, 3.1, .3, .3, .16, LAMP)


def walkway(m):
    """The barrel-vaulted link from the pavement to the end of the hall."""
    a, b, out = WALK
    x, r, back = (a + b) / 2, (b - a) / 2, ROAD + .1
    n = 10 if m.detail else 6
    arc = [(x - r * cos(pi * i / n), 2.95 + .95 * sin(pi * i / n)) for i in range(n + 1)]
    for (x0, z0), (x1, z1) in zip(arc, arc[1:]):
        m.quad((x0, out, z0), (x1, out, z1), (x1, back, z1), (x0, back, z0), ROOF)
        m.quad((x0, back, z0 - .1), (x1, back, z1 - .1), (x1, out, z1 - .1), (x0, out, z0 - .1), SOFFIT)
        m.quad((x0, out, z0 - .16), (x1, out, z1 - .16), (x1, out, z1), (x0, out, z0), TRIM)
    for s in (a + .12, b - .12):
        m.box(s, (out + back) / 2, 2.8, .16, back - out, .18, YELLOW)
        for y in (out + .3, out + 4.2, back - .3):
            m.column(s, y, .1, .13, 2.75, YELLOW, 8 if m.detail else 5, cap=False)
    m.box(x, (out + ROAD) / 2 - .2, .02, 3.6, ROAD - out - .5, .1, "b9b1a4")


def louvres(m):
    """Tilted blades close the tall road end of the hall, above the entry."""
    for i in range(4):
        z = 4.05 + i * .42
        right = 5.4 + (6.0 - z - .55) / (6.0 - EAVE) * (EAST - 5.4)
        m.quad((4.6, ROAD + .3, z), (right, ROAD + .3, z), (right, ROAD + .55, z + .34),
               (4.6, ROAD + .55, z + .34), AWNING)


def sign(m):
    """The roadside board, left blank."""
    y = -29.2
    for x in (-6.1, -.7):
        m.box(x, y, .05, .16, .16, 3.0, GUTTER)
    m.box(-4.1, y, 2.05, 3.9, .16, .9, "b5342c")
    m.box(-1.75, y, 1.5, 2.1, .14, .5, "8d9698")
    m.box(-3.4, y, 1.98, 5.4, .12, .07, GUTTER)


def grounds(m):
    m.prism([(WEST + .7, ROAD + .3), (EAST - .4, ROAD + .3), (EAST - .4, NORTH - .2), (12, NORTH - .2),
             (12, STEP - .2), (INNER - .2, STEP - .2), (INNER - .2, COURT + .2), (WEST + .7, COURT + .2)],
            0, .12, EDGE, FLOOR)
    m.prism([(-14.3, COURT + .3), (INNER - .3, COURT + .3), (INNER - .3, 22.6), (-8.6, 22.6), (-14.3, 6)],
            0, .08, EDGE, DECK)
    m.prism([(-15.8, -30.9), (7.7, -30.9), (7.7, -24.1), (-15.8, -24.1)], 0, .05, turf("6f9150"))
    # Spider lilies along the drain behind the road stalls.
    for i in range(11 if m.detail else 5):
        k = 1.8 if m.detail else 4
        m.box(-13.6 + k * i, -24.6, .04, k * .86, .8, .5 + .12 * (i % 3), leaf("5b8446"))
    for x, y, h, kind in ((-9.6, -28.2, 11.5, ""), (3.2, -27.6, 10.5, ""), (-13.6, -26.9, 6.5, "palm"),
                          (-9.6, 1.5, 7.5, ""), (-8.2, 14.5, 8, "")):
        m.tree(x, y, .05, h, kind)


def build(m):
    grounds(m)
    roofs(m)
    equipment(m)
    posts(m)
    stalls(m, (-13.4, -21.75), (3.0, -21.75), 8, {1, 4, 6})
    stalls(m, (13.75, -17.6), (13.75, 19.4), 18, {0, 3, 4, 8, 11, 15})
    # Tray return and wash area in the painted end bay.
    m.box(13.5, -20.3, .12, 1.9, 4.6, 3.0, WALL)
    louvres(m)
    walkway(m)
    sign(m)
    for x, y, tint in ((-11.4, -6, "4a4648"), (-5.4, -4.6, "4a4648"), (-.6, 2.4, "8c3a3c"),
                       (-3.6, 9.2, "4a4648"), (-.4, 17.6, "8c3a3c")):
        umbrella(m, x, y, tint)
        if m.detail:
            table(m, x, y + .55)
    if m.detail:
        for i in range(12):
            for x in (6.6, 9.0):
                table(m, x, -18.6 + 3.3 * i)
        for i in range(6):
            for y in (-16.4, -13.4):
                table(m, -12.2 + 2.6 * i, y, 1)
    # Lamps on the court posts. Their pools stay on the paving, clear of the roof.
    for x, y in ((INNER - .25, -2.6), (INNER - .25, 9.8), (-9.2, COURT + .25), (-.4, COURT + .25)):
        m.box(x, y, 3.3, .3, .3, .4, LAMP)
    for x, y in ((-.4, -2.6), (-.4, 9.8), (-8.4, -5.4), (-7.4, 7)):
        m.light(x, y, 1.2, 3.6, "ffc98a")
