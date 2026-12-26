"""Bush Hotel, 1915, on the corner of Jackson Street and Maynard Avenue.

The origin is the center of the main block. Jackson Street is north, Maynard
Avenue is east and Hing Hay Park is south. Extents and heights follow the 2021
federal lidar. The base is level with the middle of the Jackson Street front.
"""
from art import glass, metal, warm, washed, window

W, S, E, N = -18.27, -16.05, 18.27, 16.05

PLACE = dict(
    name="Bush Hotel",
    at=[-122.32543239, 47.59891662],
    angle=0,
    group="attraction",
    view=[0, 0, 9.5, 19.05, 57, 214],
    detail=58,
    replace=[[[W, S], [-9.5, S], [-9.5, -20.25], [7.2, -20.25], [7.2, S], [E, S], [E, N], [W, N]]],
)

WALL = washed("e6c37f")
SHADE = washed("d3ae6d")          # light wells
SILL = "efe6d2"
MAROON = "6d3040"                 # cornice, belt course and trim
DEEP = "542534"
WOOD = "70402f"
TILE = "8c3432"
MURAL = washed("ccd2c9")          # blank field, artwork left out
ROOF = "d9d8d2"
GREY = metal("a9adac")
IRON = metal("2b2b2e")
PANE = glass("4c5b66")
SHADEUP = "d8d2c2"                # drawn blind behind the upper sash
LIT = window("6b6a60")
SHOP = glass("36434b")
SHOPLIT = warm("55605f")

FLOORS = [5.72 + 3.02 * i for i in range(5)]
BELT = 4.72
SOFFIT = 20.55
EAVE = 21.9
PARAPET = 22.5
WELL = 6.7                        # floor of both light wells
WELLS = [(-8.78, -5.78), (3.48, 6.73)]
BACK = 5.15                       # north end of the light wells

# Window centers measured along each wall, left to right from outside.
JACKSON = [(3.05, 2), (8.4, 1), (13.1, 2), (18.3, 1), (23.4, 2), (28.1, 1), (33.5, 2)]
MAYNARD = [2.9, 7.0, 9.6, 12.9, 16.3, 19.2, 22.6, 25.05, 26.9, 30.2]


def occupied(face, floor, bay):
    return (face * 37 + floor * 23 + bay * 41 + floor * bay * 7) % 11 < 2


def sash(m, w, s, z, face, floor, bay, width=1.12, h=1.9):
    lit = occupied(face, floor, bay)
    w.panel(s, z, width, h, LIT if lit else PANE, .05)
    if not m.detail:
        return
    if not lit and (floor * 5 + bay * 3 + face) % 4 == 0:
        w.panel(s, z + h * .52, width - .14, h * .44, SHADEUP, .075)
    w.panel(s, z + h / 2 - .04, width, .08, WOOD, .1)
    for d in (-1, 1):
        w.panel(s + d * (width / 2 - .03), z, .07, h, WOOD, .1)
    w.box(s, z - .15, width + .24, .3, .15, SILL, .06)


def shop(m, w, s, width, z=.0, h=4.1, lit=False, door=False):
    """Timber shopfront: tiled base, display panes and a transom row."""
    w.panel(s, z, width, h, WOOD, .04)
    if not door:
        w.panel(s, z + .1, width - .16, .5, TILE, .07)
    base = z + (.1 if door else .7)
    glassy = SHOPLIT if lit else SHOP
    w.panel(s, base, width - .24, 3.0 + z - base, glassy, .08)
    w.panel(s, z + 3.14, width - .24, h - 3.26, SHOP, .08)
    if m.detail:
        n = max(2, round(width / 1.25))
        for i in range(1, n):
            w.panel(s - width / 2 + width * i / n, base, .08, z + h - base - .1, WOOD, .11)


def shell(m):
    a, b = WELLS
    # One E-shaped roof edge. Wells are open above their raised floor.
    outer = [(W, S), (a[0], S), (a[0], BACK), (a[1], BACK), (a[1], S),
             (b[0], S), (b[0], BACK), (b[1], BACK), (b[1], S), (E, S), (E, N), (W, N)]
    for i, (p, q) in enumerate(zip(outer, outer[1:] + outer[:1])):
        well = i in (1, 2, 3, 5, 6, 7)
        top = PARAPET if i in (9, 10, 11) else 21.7
        m.quad((*p, WELL if well else 0), (*q, WELL if well else 0), (*q, top), (*p, top),
               SHADE if well else WALL)
    for l, r in WELLS:
        m.quad((l, S, 0), (r, S, 0), (r, S, WELL), (l, S, WELL), WALL)
        m.quad((l, S, WELL), (r, S, WELL), (r, BACK, WELL), (l, BACK, WELL), "a8a49a")
        w = m.wall((l, S), (r, S))
        w.panel(w.length / 2, WELL + .9, w.length, .09, IRON, .03)
        if m.detail:
            for i in range(13):
                w.panel(.08 + (w.length - .16) * i / 12, WELL, .045, .95, IRON, .02)

    # Roof falls gently from the front to the three rear wings.
    def deck(x0, x1, y0, y1):
        def z(y):
            return 21.03 + (y - S) * .0245
        m.quad((x0, y0, z(y0)), (x1, y0, z(y0)), (x1, y1, z(y1)), (x0, y1, z(y1)), ROOF)
    deck(W, E, BACK, N)
    for l, r in ((W, a[0]), (a[1], b[0]), (b[1], E)):
        deck(l, r, S, BACK)
    # Raised parapets on the two street fronts and the alley, low curbs elsewhere.
    t = .4
    m.box(0, N - t / 2, 20.9, E - W, t, PARAPET - 20.9, WALL, top=MAROON, bottom=False)
    m.box(E - t / 2, -t / 2, 20.9, t, N - S - t, PARAPET - 20.9, WALL, top=MAROON, bottom=False)
    m.box(W + t / 2, -t / 2, 20.9, t, N - S - t, PARAPET - 20.9, WALL, top=MAROON, bottom=False)
    for l, r in ((W + t, a[0]), (a[1], b[0]), (b[1], E - t)):
        m.box((l + r) / 2, S + .15, 20.9, r - l, .3, .84, WALL, top=MAROON, bottom=False)
    for l, r in WELLS:
        for x in (l - .13, r + .13):
            m.box(x, (S + .3 + BACK) / 2, 20.9, .26, BACK - S - .3, .82, WALL, top=MAROON, bottom=False)
        m.box((l + r) / 2, BACK + .13, 20.9, r - l + .52, .26, .82, WALL, top=MAROON, bottom=False)


def cornice(m):
    """Deep sheet-metal cornice on both streets, with short returns."""
    out = 1.35
    back = 1.7
    # Tiers: frieze, dentil course, bracket zone, projecting crown.
    for z, h, d, tint in ((SOFFIT - .55, .22, .16, MAROON), (SOFFIT - .33, .33, .3, DEEP),
                          (SOFFIT, .62, .42, MAROON), (21.17, .33, 1.15, MAROON), (21.5, .4, out, MAROON)):
        m.box((W - d + E + d) / 2, N + d / 2, z, E - W + 2 * d, d, h, tint)
        m.box(E + d / 2, 0, z, d, N - S, h, tint)
        m.box(W - d / 2, N - back / 2, z, d, back, h, tint)
        m.box(E - back / 2 + d / 2, S - d / 2, z, back + d, d, h, tint)
    north, east = m.wall((E, N), (W, N)), m.wall((E, S), (E, N))
    for w, n in ((north, 40), (east, 35)):
        step = 1 if m.detail else 2
        for i in range(0, n, step):
            s = w.length * (i + .5) / n
            if m.detail:
                w.box(s, 20.67, .3, .72, .5, DEEP, .76)
            else:
                w.panel(s, 20.6, .5, .55, DEEP, .47)
        if m.detail:
            for i in range(n * 3):
                w.panel(w.length * (i + .5) / (n * 3), SOFFIT - .28, .15, .22, "8a4a5a", .33)


def belt(m, w, a, b):
    w.box((a + b) / 2, BELT, b - a, .55, .2, DEEP, .27)
    w.box((a + b) / 2, BELT + .2, b - a, 1.0, .28, MAROON, .5)
    if m.detail:
        n = round((b - a) / .42)
        for i in range(n):
            w.panel(a + (b - a) * (i + .5) / n, BELT + .02, .2, .15, "8a4a5a", .57)


def jackson(m):
    w = m.wall((E, N), (W, N))
    for f, z in enumerate(FLOORS):
        k = 0
        for s, pair in JACKSON:
            for d in ((-.86, .86) if pair == 2 else (0,)):
                sash(m, w, s + d, z, 0, f, k)
                k += 1
    belt(m, w, -1.0, 15.2)
    belt(m, w, 25.5, w.length)
    for i, (s, width) in enumerate(((3.0, 4.3), (8.35, 4.3), (13.2, 3.6), (17.6, 3.2),
                                    (24.8, 3.2), (28.9, 3.3), (33.4, 4.4))):
        shop(m, w, s, width, lit=i in (1, 4))
    shop(m, w, 21.2, 2.6, lit=True, door=True)
    # Flat entrance canopy on wall rods, stepped forward in the center.
    ring = [(-7.2, N), (-7.2, N + 2.5), (-5.2, N + 2.5), (-4.6, N + 3.5), (.4, N + 3.5),
            (1.0, N + 2.5), (3.0, N + 2.5), (3.0, N)][::-1]
    m.prism(ring, 3.95, 4.3, MAROON, cap="8d8a84", bottom=True)
    for x in (-6.9, -3.7, -.5, 2.7):
        m.beam((x, N + .05, 6.9 if m.detail else 6.6), (x, N + 2.3, 4.3), .05, IRON, 4 if m.detail else 3)
    m.light(-2.1, N + 1.6, 3.7, 6.5, "ffcf94")


def maynard(m):
    w = m.wall((E, S), (E, N))
    wide = (12.9, 9.6)
    for f, z in enumerate(FLOORS):
        for i, s in enumerate(MAYNARD):
            if f == 0 and s in wide:
                continue
            sash(m, w, s, z, 1, f, i, 1.35 if i == 9 else 1.05)
    w.panel(11.2, FLOORS[0] - .1, 3.3, 1.85, WOOD, .04)
    w.panel(11.2, FLOORS[0], 3.1, 1.65, SHOP, .07)
    if m.detail:
        for d in (-.52, .52):
            w.panel(11.2 + d, FLOORS[0], .08, 1.65, WOOD, .1)
    belt(m, w, 0, 10.2)
    belt(m, w, 19.7, w.length + 1.0)
    for i, (s, width) in enumerate(((2.3, 3.2), (6.6, 4.0), (11.5, 4.2), (23.4, 4.6), (29.1, 4.6))):
        shop(m, w, s, width, lit=i in (1, 4))
    # Recessed entrance shown as a shaded opening with glazed doors.
    w.panel(17.1, 0, 4.0, 3.9, "9c7d4c", .03)
    w.panel(17.5, 0, 2.9, 3.0, WOOD, .06)
    w.panel(17.5, .1, 2.6, 2.75, SHOPLIT, .09)
    if m.detail:
        for d in (-.65, 0, .65):
            w.panel(17.5 + d, .1, .09, 2.75, WOOD, .12)
    # Fire escape landing outside the second-floor pair.
    c = (MAYNARD[7] + MAYNARD[8]) / 2
    w.box(c, FLOORS[0] - .3, 4.4, 1.05, .12, IRON, .54)
    for z in (.45, .85) if m.detail else (.75,):
        w.panel(c, FLOORS[0] + z, 4.4, .07, IRON, 1.06)
    if m.detail:
        for i in range(23):
            w.panel(c - 2.2 + 4.4 * i / 22, FLOORS[0] - .2, .045, 1.1, IRON, 1.05)
        for side in (-2.2, 2.2):
            for z in (.45, .85):
                a, b = w.pt(c + side, FLOORS[0] + z, .05), w.pt(c + side, FLOORS[0] + z, 1.06)
                m.beam(a, b, .035, IRON, 4)
        for side in (-.25, .25):
            m.beam(w.pt(c + side, 2.7, .62), w.pt(c + side, FLOORS[0] - .3, .62), .03, IRON, 4)
        for i in range(8):
            m.beam(w.pt(c - .25, 2.9 + i * .32, .62), w.pt(c + .25, 2.9 + i * .32, .62), .02, IRON, 3)


def rear(m):
    """Three plain wings above the park, with the light wells between them."""
    w = m.wall((W, S), (E, S))
    bays = [(3.5, 1.15, 1.9), (5.2, 1.0, 1.05), (8.2, 1.15, 1.9), (15.2, 1.1, 1.9), (17.1, 1.1, 1.9),
            (19.0, 1.1, 1.9), (28.0, 1.1, 1.9), (30.3, 1.0, 1.05), (34.8, 1.1, 1.9)]
    # A blank painted field stands in for the park mural.
    w.panel(30.77, .1, 11.4, 8.0, MURAL, .025)
    for f, z in enumerate(FLOORS):
        for i, (s, width, h) in enumerate(bays):
            sash(m, w, s, z + 1.9 - h, 2, f, i, width, h)
    # Sunroom on the park terrace.
    x0, x1, y = -9.5, 7.2, -20.25
    m.box((x0 + x1) / 2, (y + S) / 2, 0, x1 - x0, S - y, 3.1, WOOD, top=False, bottom=False)
    m.box((x0 + x1) / 2, (y + S) / 2 - .15, 3.1, x1 - x0 + .5, S - y + .3, .4, TILE, top="b9b5ab")
    for k, f in enumerate((m.wall((x0, y), (x1, y)), m.wall((x1, y), (x1, S)), m.wall((x0, S), (x0, y)))):
        n = 8 if k == 0 else 2
        for i in range(n):
            p = f.length / n
            f.panel(p * (i + .5), .55, p - .22, 2.4, SHOPLIT if k == 0 and i in (2, 5) else SHOP, .04)
            if m.detail:
                f.panel(p * (i + .5), 2.2, p - .22, .08, WOOD, .07)
        f.panel(f.length / 2, .03, f.length, .42, TILE, .05)
    # Downspouts at the wing corners.
    if m.detail:
        for x in (-9.15, -5.4, 3.1, 7.1):
            m.beam((x, S - .1, .2 if x < x0 or x > x1 else 3.5), (x, S - .1, 21.2), .07, WALL, 5)


def alley(m):
    w = m.wall((W, N), (W, S))
    for f, z in enumerate(FLOORS):
        for i, s in enumerate((3.6, 8.0, 10.0, 14.6, 18.8, 20.8, 25.4, 29.4)):
            sash(m, w, s, z, 3, f, i, 1.05)
    # Rooms on the light wells.
    for k, (l, r) in enumerate(WELLS):
        sides = (m.wall((l, S), (l, BACK)), m.wall((r, BACK), (r, S)))
        for j, side in enumerate(sides):
            for f, z in enumerate(FLOORS[1:]):
                for i, s in enumerate((3.0, 7.2, 11.4, 15.6)):
                    lit = occupied(4 + 2 * k + j, f, i)
                    side.panel(s, z, 1.0, 1.8, LIT if lit else PANE, .04)
        back = m.wall((l, BACK), (r, BACK))
        for f, z in enumerate(FLOORS[1:]):
            back.panel(back.length / 2, z, 1.0, 1.8, PANE, .04)


def rooftop(m):
    m.box(.6, 5.0, 21.2, 5.6, 6.7, 3.7, WALL, top=ROOF, bottom=False)
    m.box(.6, 5.0, 24.9, 5.8, 6.9, .14, MAROON, top="78827d")
    w = m.wall((-2.2, 1.65), (3.4, 1.65))
    w.panel(1.4, 21.4, .95, 2.05, "7d7468", .04)
    w.panel(4.0, 22.6, 1.1, 1.0, PANE, .04)
    m.box(11.0, -11.1, 21.0, 2.2, 2.9, 2.9, GREY, bottom=False)
    m.box(14.5, 8.0, 21.4, 2.6, 1.7, 2.9, WALL, top=ROOF, bottom=False)
    m.box(-3.7, -6.25, 21.1, .8, .9, 2.5, GREY, bottom=False)
    m.box(-1.3, -9.05, 21.1, 1.0, 2.1, 1.85, GREY, bottom=False)
    # Kitchen flue climbs the west light well, then crosses the center wing.
    m.box(-6.15, -11.6, WELL, .55, .55, 15.6, GREY, bottom=False)
    m.box(-.9, -1.25, 23.0, 7.4, .45, .4, GREY)
    for x in (-4.2, 2.4):
        m.box(x, -1.25, 21.3, .2, .3, 1.7, GREY, bottom=False)
    if m.detail:
        for x, y in ((-14, 9), (-14, -2), (-12.5, -10), (8, 11), (12, 0), (15, -5), (-6, 11.5)):
            m.column(x, y, 21.2, .16, .85, GREY, 6)


def build(m):
    shell(m)
    cornice(m)
    jackson(m)
    maynard(m)
    rear(m)
    alley(m)
    rooftop(m)
