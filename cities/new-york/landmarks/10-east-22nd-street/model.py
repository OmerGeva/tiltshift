"""Five-story loft row building with a glazed third floor and roof garden."""
from art import ashlar, brick, glass, leaf, metal, warm, window

# Local +Y faces East 22nd Street, +X points toward 12 East 22nd Street.
PLACE = dict(name="10 East 22nd Street", at=[-73.9889203, 40.7401478],
             angle=-29.5, group="building", view=[0, 10, 11, 20.75, 36, -158],
             detail=52, replace=[[0, 0, 4, 14]])

HALF = 4.02        # half the measured 8.09 m frontage, just inside the party walls
FRONT = 15.05      # lot line on the street
WALL = 13.0        # recessed plane of floors four and five
REAR = -8.7        # back of the full-height block
YARD = -14.9       # back of the two-story extension
TERRACE = 10.9     # fourth-floor balcony, over the glazed third floor
UPPER = 14.3       # fifth-floor balcony
ROOF = 18.35
DECK = 19.2
CORNICE = 19.92

STONE = ashlar("d3cbb8")
PLAIN = "cfc6b1"
CREAM = "d5c7a5"
IRON = metal("2b2d32")
SASH = metal("24272b")
DARK = glass("3f4d55")
SHADE = glass("9aa5a6")


def base(m):
    m.box(0, (WALL + FRONT) / 2, -.5, 2 * HALF, FRONT - WALL, 8.25, STONE, top=False, bottom=False)
    # Shop on the east side, residents' entrance on the west.
    m.box(1.45, FRONT, .75, 2.45, .10, 2.05, warm("d9b98c"), bottom=False)
    m.box(3.12, FRONT, .12, .78, .10, 2.68, DARK, bottom=False)
    m.box(-2.35, FRONT, .12, 1.9, .10, 2.35, DARK, bottom=False)
    m.box(-2.35, FRONT, 2.52, 1.9, .10, .42, warm("e0a868"), bottom=False)
    # A plain sloping awning, without its lettering.
    a, b, y, z = .1, 3.62, FRONT, 3.62
    m.quad((b, y + .04, z), (a, y + .04, z), (a, y + 1, z - .52), (b, y + 1, z - .52), IRON)
    m.quad((b, y + 1, z - .52), (a, y + 1, z - .52), (a, y + 1, z - .74), (b, y + 1, z - .74), IRON)
    for x, flip in ((a, 1), (b, 0)):
        p = [(x, y + .04, z), (x, y + .04, z - .74), (x, y + 1, z - .74), (x, y + 1, z - .52)]
        m.quad(*(p if flip else p[::-1]), IRON)
    # The entrance canopy is a shallow metal arc.
    n = 6 if m.detail else 3
    arc = [(-3.55 + 2.4 * i / n, 3.12 + .36 * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]
    for (x, z), (u, w) in zip(arc, arc[1:]):
        m.quad((x, y + 1.05, z), (u, y + 1.05, w), (u, y, w), (x, y, z), IRON)
        m.quad((u, y + 1.05, w - .13), (u, y + 1.05, w), (x, y + 1.05, z), (x, y + 1.05, z - .13), IRON)
        m.quad((x, y, z - .13), (u, y, w - .13), (u, y + 1.05, w - .13), (x, y + 1.05, z - .13), IRON)
    for i, x in enumerate((-2.62, 0, 2.62)):
        m.box(x, FRONT, 4.75, 1.18, .08, 1.85, window("8c8370") if i == 1 else DARK, bottom=False)
        m.box(x, FRONT + .12, 4.52, 1.34, .34, .23, IRON)
        if m.detail:
            m.box(x, FRONT + .02, 6.6, 1.5, .16, .2, PLAIN)
            m.box(x, FRONT + .05, 5.68, 1.18, .06, .06, SASH)
            for s in (-.59, .59):
                m.box(x + s, FRONT + .05, 4.75, .07, .08, 1.85, SASH)
    if m.detail:
        # Raised corner piers and the rusticated courses between openings.
        for s in (-1, 1):
            for k in range(13):
                m.box(s * 3.66, FRONT + .03, .2 + k * .58, .7, .12, .51, PLAIN, bottom=False)
            m.box(-2.35 + s * 1.3, FRONT + .13, 2.12, .16, .2, .38, IRON)
            m.column(-2.35 + s * 1.42, FRONT + .52, 0, .24, .62, PLAIN, 8, .34)
            m.ellipsoid(-2.35 + s * 1.42, FRONT + .52, .88, .32, .32, .32, leaf("55753f"), 7, 4)
        m.box(-2.35, FRONT + .05, .12, .07, .08, 2.35, SASH)
        m.box(2.73, FRONT + .05, .12, .09, .08, 2.7, SASH)
        m.light(-2.35, FRONT + .8, 2.6, 2.4, "ffbf84")


def solarium(m):
    """Nine metal-framed bays fill the third floor between plain end piers."""
    m.box(0, (WALL + FRONT) / 2, 7.75, 2 * HALF, FRONT - WALL, TERRACE - 7.75, PLAIN, bottom=False)
    m.box(0, FRONT, 7.88, 7.34, .10, 2.4, SASH)
    widths = [.72] * 4 + [1.2] + [.72] * 4
    x = -sum(widths) / 2
    for i, w in enumerate(widths):
        lit_bay = i in (5, 6)
        pane = window("a9a593") if lit_bay else SHADE
        for z, h in ((7.97, 1.58), (9.65, .52)):
            m.box(x + w / 2, FRONT + .04, z, w - .1, .06, h, pane, bottom=False, top=False)
        x += w


def railing(m, z):
    y, x = FRONT + .02, HALF - .05
    m.box(0, y, z + 1.0, 2 * x, .07, .07, IRON)
    for s in (-1, 1):
        m.box(s * x, (WALL + y) / 2, z + 1.0, .07, y - WALL, .07, IRON)
    if m.detail:
        m.box(0, y, z + .1, 2 * x, .05, .05, IRON)
        m.box(0, y, z + .84, 2 * x, .04, .04, IRON)
        for i in range(37):
            thick = .07 if i % 4 == 0 else .03
            m.box(-x + 2 * x * i / 36, y, z, thick, thick, 1.0, IRON, top=False, bottom=False)
        for s in (-1, 1):
            for i in range(6):
                m.box(s * x, WALL + .3 + i * .33, z, .03, .03, 1.0, IRON, top=False, bottom=False)
    else:
        for i in range(10):
            m.box(-x + 2 * x * i / 9, y, z, .08, .05, 1.0, IRON, top=False, bottom=False)


def upper(m):
    # Fourth-floor doors, sheltered by the balcony above.
    for x, w, pane in ((-2.42, 1.06, DARK), (0, 1.3, DARK), (2.42, 1.06, window("9a8a6c"))):
        m.box(x, WALL, TERRACE + .06, w, .1, 2.3, pane, bottom=False)
        if m.detail:
            m.box(x, WALL + .05, TERRACE + .06, .07, .08, 2.3, SASH)
            m.box(x, WALL + .03, TERRACE + 2.36, w + .24, .14, .16, PLAIN)
    # Fifth-floor balcony slab on four tapering ribs.
    depth = FRONT - WALL
    m.box(0, WALL + depth / 2, UPPER - .32, 2 * HALF, depth, .32, PLAIN)
    for x in (-3.86, -1.3, 1.3, 3.86):
        t, z = .11, UPPER - .32
        for s in (-1, 1):
            p = [(x + s * t, WALL, z - .85), (x + s * t, FRONT - .15, z - .08), (x + s * t, FRONT - .15, z), (x + s * t, WALL, z)]
            m.quad(*(p if s > 0 else p[::-1]), PLAIN)
        m.quad((x - t, WALL, z - .85), (x + t, WALL, z - .85), (x + t, FRONT - .15, z - .08), (x - t, FRONT - .15, z - .08), PLAIN)
    for x, pane in ((-2.35, window("9a8a6c")), (0, DARK), (2.35, DARK)):
        if x:
            m.box(x, WALL, UPPER + .05, 1.15, .1, 2.2, pane, bottom=False)
            if m.detail:
                m.box(x, WALL + .05, UPPER + .05, .07, .08, 2.2, SASH)
                m.box(x, WALL + .05, UPPER + 1.7, 1.15, .08, .06, SASH)
    railing(m, TERRACE)
    railing(m, UPPER)
    # Container shrubs on the fifth-floor balcony.
    for x, r in ((-3.35, .42), (0, .4), (3.35, .42)):
        m.box(x, FRONT - .55, UPPER, .75, .5, .45, IRON, bottom=False)
        m.ellipsoid(x, FRONT - .55, UPPER + .8, r + .12, r, .5, leaf("66804a"), 6, 4)


def cornice(m):
    """The black sheet-metal cornice throws a full metre over the balcony."""
    m.box(0, WALL + .11, 17.25, 2 * HALF, .22, .28, IRON)
    m.box(0, WALL + .06, 17.53, 2 * HALF, .12, 1.2, IRON, bottom=False, top=False)
    m.box(0, WALL + .19, 18.1, 2 * HALF, .38, .16, IRON)
    lower = [(-HALF, WALL), (HALF, WALL), (HALF, WALL + .32), (-HALF, WALL + .32)]
    outer = [(-HALF, WALL), (HALF, WALL), (HALF, WALL + 1.0), (-HALF, WALL + 1.0)]
    m.prism(lower, 18.7, 19.5, IRON, cap=False, roof=outer)
    m.box(0, WALL + .36, 19.5, 2 * HALF, 1.4, CORNICE - 19.5, IRON)
    if m.detail:
        for i in range(13):
            x = -3.78 + i * .63
            m.box(x, WALL + .58, 19.06, .2, .72, .42, metal("41444a"), top=False)
        for i in range(26):
            m.box(-3.85 + i * .308, WALL + .25, 17.95, .14, .16, .15, metal("41444a"), top=False)


def garden(m):
    """Planted deck at the front of the roof. Crowns follow the 2017 heights."""
    m.box(0, 7.1, ROOF, 7.6, 10.4, DECK - ROOF, "9c8567", bottom=False)
    if m.detail:
        for i in range(12):
            m.box(0, 2.6 + i * .8, DECK + .012, 7.5, .035, .012, "806b52", bottom=False)
    plants = [(-3.05, 11.2, 1.0, 24.6), (-3.05, 8.6, .95, 24.0), (-3.1, 6.1, .85, 23.4),
              (3.0, 10.1, .95, 23.4), (3.0, 7.6, 1.05, 24.8), (2.95, 5.4, 1.0, 25.2),
              (-.9, 11.9, .7, 22.0), (1.4, 11.9, .7, 21.8)]
    for i, (x, y, r, top) in enumerate(plants):
        m.box(x, y, DECK, 1.1, 1.1, .62, "71675c", bottom=False)
        tall = top - DECK
        z = DECK + .62
        rz = (tall - .62) * (.5 if tall < 3.5 else .38)
        if tall >= 3.5:
            m.column(x, y, z, .09, top - 2 * rz - z + .4, "65503c", 5, cap=False)
        m.ellipsoid(x, y, top - rz, r, r, rz, leaf(("5d7b42", "6d8a4c", "54713e")[i % 3]),
                    9 if m.detail else 6, 6 if m.detail else 4, i * .7)
    if m.detail:
        m.box(.1, 8.1, DECK + .68, 1.0, 1.9, .07, "b6a27f")
        for dx in (-.4, .4):
            for dy in (-.8, .8):
                m.box(.1 + dx, 8.1 + dy, DECK, .07, .07, .68, "8c7859", top=False, bottom=False)
        for s in (-1, 1):
            m.box(.1 + s * .85, 8.1, DECK, .42, 1.7, .42, "8c7859", bottom=False)


def roof(m):
    m.cap([(-HALF, REAR), (HALF, REAR), (HALF, WALL), (-HALF, WALL)], ROOF, "8b8a86")
    # Low masonry parapets. The rear one is the tallest.
    for s in (-1, 1):
        m.box(s * (HALF - .11), (REAR + WALL) / 2, ROOF, .22, WALL - REAR, .92, brick("9a7362"), bottom=False)
    m.box(0, REAR + .15, ROOF, 2 * HALF - .44, .3, 2.1, brick("9a7362"), bottom=False)
    # Roof stair and elevator housings, at two slightly different heights.
    m.box(1.78, 2.25, ROOF, 3.9, 2.8, 21.9 - ROOF, "b9b2a4", bottom=False)
    m.box(1.78, 2.25, 21.9, 4.05, 2.95, .1, "77756f")
    m.box(-1.55, 1.4, ROOF, 1.9, 4.4, 21.6 - ROOF, brick("a37a67"), bottom=False)
    m.box(-1.55, 1.4, 21.6, 2.05, 4.55, .1, "77756f")
    m.box(1.0, 3.67, DECK, .95, .08, 2.05, DARK, bottom=False)
    m.box(2.6, 3.67, DECK + .9, 1.1, .08, 1.0, DARK, bottom=False)
    # Mechanical platform, bent supply duct and condensers behind them.
    duct = metal("a9adae")
    m.box(1.6, -2.9, 19.3, 4.0, .75, .5, duct)
    m.box(-1.75, -4.75, 19.3, .95, 4.45, .5, duct)
    m.quad((-2.225, -2.525, 19.79), (-2.225, -3.4, 19.79), (-.4, -3.275, 19.79), (-.4, -2.525, 19.79), duct)
    m.box(-1.31, -2.9, 19.3, 1.83, .75, .48, duct)
    m.box(1.75, -5.4, 18.6, 3.0, 2.9, .14, metal("6f7375"))
    for x, y in ((.95, -4.75), (2.5, -4.75), (1.72, -6.15)):
        m.box(x, y, 18.74, 1.1, .95, .72, metal("b9bdbb"), bottom=False)
        if m.detail:
            m.column(x, y, 19.46, .36, .06, metal("4b5053"), 12)
    if m.detail:
        for x in (.2, 1.7, 3.2):
            m.box(x, -2.9, ROOF, .1, .5, .95, IRON, top=False, bottom=False)
        for y in (-3.6, -5.2, -6.7):
            m.box(-1.75, y, ROOF, .7, .1, .95, IRON, top=False, bottom=False)


def rear(m):
    """The upper loft floors stop short of the yard above a low extension."""
    right = 2.4
    width = right + HALF
    x = (right - HALF) / 2
    m.box(x, (REAR + YARD) / 2, -.5, width, REAR - YARD, 7.7, brick("a48371"), top="8e8c86", bottom=False)
    for y, w, d, at in ((YARD + .1, width, .2, x), ((REAR + YARD) / 2, .2, REAR - YARD, right - .1),
                        ((REAR + YARD) / 2, .2, REAR - YARD, .1 - HALF)):
        m.box(at, y, 7.2, w, d, .95, brick("a48371"), bottom=False)
    for level, z in enumerate((8.05, 11.5, 14.9)):
        for bay, px in enumerate((-2.55, 0, 2.55)):
            pane = window("a08f70") if (level, bay) in ((0, 1), (2, 0)) else DARK
            m.box(px, REAR, z, 1.25, .1, 2.0, pane, bottom=False)
            if m.detail:
                m.box(px, REAR - .06, z - .14, 1.45, .2, .14, PLAIN)
                m.box(px, REAR - .05, z, .06, .07, 2.0, SASH)
    for px in (-2.4, .7):
        for z in (1.0, 4.4):
            m.box(px, YARD, z, 1.25, .1, 1.7, DARK, bottom=False)


def build(m):
    # Solid loft block behind the street bays, open at the top for the roof cap.
    m.box(0, (REAR + WALL) / 2, -.5, 2 * HALF, WALL - REAR, ROOF + .5, CREAM, top=False, bottom=False)
    base(m)
    solarium(m)
    upper(m)
    cornice(m)
    roof(m)
    garden(m)
    rear(m)
