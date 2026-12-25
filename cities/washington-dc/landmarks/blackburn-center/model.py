"""Howard's student union: a brick hall under a deep concrete roof, between the Yard and the reservoir."""
from math import pi, sin

from art import brick, metal, glass, window, warm, ceramic, pavers, rectangle
from details import cafe, planter

# The survey plan squares up when the local axes turn 6.69 degrees with the building.
PLACE = dict(
    name="Blackburn University Center",
    at=[-77.01918, 38.92408],
    angle=6.69,
    group="attraction",
    order=99,
    detail=56,
    replace=[[0, -4, 16, 16]],
    view=[-3, -5, 5, 18.85, 62, 104],
)

red = brick("9c5b44")
dark_red = brick("87503f")
concrete = "d3cbbb"
shade = "aaa396"
soffit = "bdb5a6"
membrane = "e6e5df"
bronze = metal("35332f")
pane = glass("35434a")
blind = glass("8fa5a4")
panel = metal("263140")
paving = pavers("ddd6c9")
terrace = pavers("9d6756")

E = 1.8         # entrance and east terrace
DECK = 5.75     # upper floor, balconies and north roof terrace
EAVE = 11.05
ROOF = 12.75
BASE = -5


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def slab(m, r, z, top, paint, cap=None, bottom=False):
    m.prism(rect(*r), z, top, paint, cap, bottom=bottom)


def glazing(m, w, a, b, z, h, n, paint, lit, out=.04, rail=None):
    """One dark sheet, single occupied bays and slim bronze mullions."""
    step = (b-a)/n
    w.panel((a+b)/2, z, b-a, h, paint, out)
    for j, tint in lit.items():
        w.panel(a+step*(j+.5), z+.12, step-.2, h-.24, tint, out+.05)
    if m.detail:
        for j in range(n+1):
            w.box(a+step*j, z, .14, .2, h, bronze, out+.08, top=False)
        for u in (z, z+h-.16) + ((rail,) if rail else ()):
            w.panel((a+b)/2, u, b-a, .16, bronze, out+.13)


def balcony(m, x0, x1, y0, y1, front):
    """Cast parapet with the long row of small square openings."""
    slab(m, (x0, y0, x1, y1), DECK-.55, DECK, concrete, shade, True)
    if front < 0:
        rail = rect(x0, y0, x0+.32, y1)
        w = m.wall((x0, y1), (x0, y0))
    else:
        rail = rect(x1-.32, y0, x1, y1)
        w = m.wall((x1, y0), (x1, y1))
    m.prism(rail, DECK, DECK+.95, concrete)
    for y in (y0, y1-.32):
        lo, hi = (x0+.32, x1) if front < 0 else (x0, x1-.32)
        slab(m, (lo, y, hi, y+.32), DECK, DECK+.95, concrete)
    if m.detail:
        n = 24
        for j in range(n):
            w.panel(w.length*(j+.5)/n, DECK+.3, .6, .4, "554f49", .03)
        w.panel(w.length/2, DECK-.02, w.length, .08, shade, .035)


def hall(m):
    # The outer walls stand well inside the roof edge. Each long front has
    # two brick ends and a glazed bay set deeper under the soffit.
    x0, x1, y0, y1 = -20.7, 22.1, -29.3, 2.3
    a, b = -23.2, -4.0
    d = 1.6
    plan = [(x0, y0), (x1, y0), (x1, a), (x1-d, a), (x1-d, b), (x1, b),
            (x1, y1), (x0, y1), (x0, b), (x0+d, b), (x0+d, a), (x0, a)]
    m.prism(plan, BASE, EAVE, red, cap=False)
    west = m.wall((x0+d, b), (x0+d, a))
    east = m.wall((x1-d, a), (x1-d, b))
    glazing(m, west, 0, b-a, DECK+.1, EAVE-DECK-.1, 9, pane,
            {2: warm("a98b62"), 6: window("7d7768")}, rail=DECK+1.15)
    glazing(m, east, 0, b-a, DECK+.1, EAVE-DECK-.1, 9, pane,
            {1: window("7d7768"), 5: warm("a98b62")}, rail=DECK+1.15)
    # The ground floor glass runs past the southern brick end.
    low = m.wall((x0, b), (x0, y0+1.2))
    glazing(m, low, 0, low.length, E+.05, DECK-.6-E, 11, blind,
            {1: warm("b7a07c"), 4: warm("b7a07c"), 8: window("a5a693")}, .06)
    low = m.wall((x1, a-3), (x1, b+3))
    glazing(m, low, 0, low.length, E+.05, DECK-.6-E, 12, pane,
            {2: warm("a98b62"), 7: warm("a98b62"), 10: window("7d7768")}, .06)
    # Service door in the brick end beside the glass, and side windows.
    door = m.wall((x0, y1), (x0, b))
    door.panel(3.7, E, 1.9, 2.45, bronze, .05)
    south = m.wall((x0, y0), (x1, y0))
    for s in (12, 21, 30):
        south.panel(s, 7.4, 4.6, 2, pane, .05)
        if m.detail:
            for k in (-1, 0, 1):
                south.box(s+k*1.5, 7.4, .12, .16, 2, bronze, .1, top=False)


def roof(m):
    r = (-23.08, -30.57, 24.54, 3.53)
    slab(m, r, EAVE, ROOF, concrete, membrane, True)
    ring = rect(*r)
    for w in m.walls(ring):
        w.panel(w.length/2, ROOF-.3, w.length, .3, metal("77766f"), .05)
    if m.detail:
        # Deep ribs under the overhang, clear of the walls and glass.
        for x in (-21.95, 23.4):
            for j in range(10):
                m.box(x, -28.4+j*3.3, EAVE-.3, 1.9, .42, .3, soffit, top=False)
    # Four long solar arrays, with the wider service aisle at the centre.
    for x0, x1, rise in ((-20.6, -10.8, 1), (-10.4, -.6, -1), (1.0, 10.8, 1), (11.2, 21, -1)):
        lo, hi = (.28, .62) if rise > 0 else (.62, .28)
        a, b = -27.1, .5
        pts = [(x0, a, ROOF+lo), (x1, a, ROOF+hi), (x1, b, ROOF+hi), (x0, b, ROOF+lo)]
        m.quad(*pts, panel)
        base = [(x, y, ROOF+.01) for x, y, _ in pts]
        for i in range(4):
            k = (i+1) % 4
            m.quad(base[i], base[k], pts[k], pts[i], "6c7072")
        if m.detail:
            def z(x):
                return ROOF+lo+(hi-lo)*(x-x0)/(x1-x0)+.035
            for j in range(1, 14):
                y = a+(b-a)*j/14
                m.quad((x0, y-.05, z(x0)), (x1, y-.05, z(x1)), (x1, y+.05, z(x1)), (x0, y+.05, z(x0)), "738090")
            for j in range(1, 5):
                x = x0+(x1-x0)*j/5
                m.quad((x-.04, a, z(x)), (x+.04, a, z(x)), (x+.04, b, z(x)), (x-.04, b, z(x)), "738090")
    if m.detail:
        for x, y in ((-15.2, 1.75), (13.2, 1.75), (-15.4, -28.7), (10.2, -28.7)):
            m.box(x, y, ROOF, 4.2, 1.2, .75, "77675b", bottom=False)


def north_wing(m):
    x0, x1, y0, y1 = -15.07, 16.52, 2.3, 37.19
    wing = rect(x0, y0, x1, y1)
    m.prism(wing, BASE, DECK-.6, dark_red, cap=False)
    m.prism(wing, DECK-.6, DECK, concrete, pavers("b9b6ad"))
    # Parapet around the roof terrace.
    for r in ((x0, y0+1.3, x0+.35, y1), (x1-.35, y0+1.3, x1, y1), (x0+.35, y1-.35, x1-.35, y1)):
        slab(m, r, DECK, DECK+.95, concrete)
    west = m.wall((x0, y1), (x0, 3.53))
    glazing(m, west, 20, 32.6, E, 3.2, 6, pane, {1: warm("a98b62"), 4: window("7d7768")})
    west.box(26.3, E+3.2, 13.4, 1.5, .3, concrete, .7)
    for s in (5, 11):
        glazing(m, west, s-1.7, s+1.7, 2.6, 1.9, 2, pane, {})
    east = m.wall((x1, 3.53), (x1, y1))
    glazing(m, east, 11, 31, 1.9, 2.4, 8, pane, {2: window("7d7768"), 6: warm("a98b62")})
    north = m.wall((x1, y1), (x0, y1))
    glazing(m, north, 2, 29.6, 1.9, 2.4, 11, pane, {3: warm("a98b62"), 8: window("7d7768")})
    # Low service bay at the foot of the north wall.
    slab(m, (-6.33, 37.19, 7.59, 41.4), BASE, 1.2, dark_red, membrane)
    # Set-back upper storey, with rooftop plant in an open well.
    a, b, c, d = -8.8, 13.2, 2.3, 26.6
    top = 9.75
    upper = rect(a, c, b, d)
    m.prism(upper, DECK, top-.85, red, cap=False)
    m.prism(rect(a-.35, c, b+.35, d+.35), top-.85, top, concrete, cap=False, bottom=True)
    well = rect(-3.2, 9.8, 8.4, 19.4)
    m.cap(rect(a-.35, c, b+.35, d+.35), top, membrane, [well])
    m.sides(well[::-1], top-1.7, well[::-1], top, shade)
    m.cap(well, top-1.7, "a6a49d")
    m.box(4.6, 15, top-1.7, 6.2, 5.2, 1.8, metal("b4b9b8"), top="969d9d", bottom=False)
    m.box(-1, 12.6, top-1.7, 2.2, 3.2, 1.3, metal("c4c5be"), bottom=False)
    if m.detail:
        for x in (3.2, 6):
            m.column(x, 15.4, top+.1, 1.05, .16, "4b555a", 12)
    for w, s0, s1, n, lit in ((m.wall((a, d), (a, 3.53)), 2, 21, 7, {1: warm("a98b62"), 5: window("7d7768")}),
                              (m.wall((b, d), (a, d)), 1.6, 20.4, 7, {2: warm("a98b62"), 4: window("7d7768")}),
                              (m.wall((b, 3.53), (b, d)), 2, 21, 7, {3: warm("a98b62")})):
        glazing(m, w, s0, s1, DECK+.1, 2.85, n, pane, lit)


def grounds(m):
    # Entrance plaza and shallow pool on the Yard side.
    slab(m, (-35.6, -40.4, -15.07, 3.6), -1.5, E-.05, shade, paving)
    slab(m, (-34.8, -25.7, -25.2, -1.5), E-.05, E+.18, concrete)
    m.cap(rect(-34.5, -25.45, -25.45, -1.77), E+.22, ceramic("3d4a78"))
    # South wing below the main roof.
    slab(m, (-15.0, -36.04, 16.51, -29.3), BASE, 5.3, red, membrane)
    w = m.wall((-15.0, -36.04), (16.51, -36.04))
    glazing(m, w, 3, 28.5, E+.1, 2.5, 9, pane, {2: warm("a98b62"), 6: window("7d7768")})
    w.panel(w.length/2, 4.85, w.length, .45, concrete, .06)
    # Raised dining terrace, continuing around the south side.
    slab(m, (-15.07, -40.47, 32.2, 2.3), -4.6, E, dark_red, terrace)
    slab(m, (16.52, 2.3, 32.2, 13.4), -4.6, E, dark_red, terrace)
    # The east parapet bends gently back and forth.
    n = 24 if m.detail else 8
    ys = [-40.47+53.87*j/n for j in range(n+1)]
    outer = [(32.75+.32*sin(2*pi*(y+40)/17), y) for y in ys]
    ring = outer + [(x-.5, y) for x, y in outer[::-1]]
    m.prism(ring, -4.6, E+1.0, dark_red, concrete)
    slab(m, (-15.07, -40.8, 32.3, -40.4), -4.6, E+1.0, dark_red, concrete)
    slab(m, (18.7, 13.35, 32.3, 13.75), -4.6, E+1.0, dark_red, concrete)
    # Garden stair from the terrace, beside the north wing.
    slab(m, (16.52, 13.4, 18.6, 21.6), -4.6, E, dark_red, paving)
    k = 12 if m.detail else 4
    for j in range(k):
        slab(m, (18.6+3.6*j/k, 17.4, 18.6+3.6*(j+1)/k, 21.6), -4.6, E-2.4*(j+1)/k, shade, concrete)
    slab(m, (22.2, 17.4, 27, 21.6), -4.6, E-2.4, dark_red, terrace)


def furnishing(m):
    for y in (-27.8, 1.2):
        m.light(-29, y, E+3.6, 7, "f7bd80")
    for y in (-26, -13, 0):
        m.light(29.6, y, E+3.2, 6.5, "f7bd80")
    if not m.detail:
        return
    for i, y in enumerate((-36, -29.5, -23, -16.5, -10, -3.5, 3, 9.2)):
        cafe(m, 29.8-(i % 2)*1.1, y, E, ("45505a", "2f5f9e")[i % 2], i*.8, ("b8443a", "2f5f9e")[i % 2])
    for i, (x, y) in enumerate(((-12, 8), (-12, 16), (-12, 24), (-10, 32), (-2, 32.2), (6, 32), (13, 32))):
        cafe(m, x, y, DECK, "4b5359" if i % 2 else None, i, "2f5f9e")
    for y in (2.6, 1.0, -.6):
        planter(m, -31.2, y, E-.05, .85, "263657", bloom="c23b3b")


def build(m):
    hall(m)
    balcony(m, -25.45, -19.1, -27.3, .26, -1)
    balcony(m, 20.5, 26.92, -27.24, .31, 1)
    roof(m)
    north_wing(m)
    grounds(m)
    furnishing(m)
