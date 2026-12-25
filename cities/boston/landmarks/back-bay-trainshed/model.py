"""The east trainshed of Back Bay station, between Columbus Avenue and Berkeley Street.

+X runs east along the tracks and +Y north. Heights in the notes are NAVD88
metres from public lidar. H() moves them to the map's ground, 0.45 m up.
Roof and wall tops keep those heights. The map leaves out the rail trench and
the raised street approaches, so tracks, doors and wall bases meet its ground.
"""
from art import brick, metal, standing_seam, lit, glass, rectangle, edges
import mapbox_earcut as earcut
import numpy as np

# The city model joins the brick block to rowhouses south of it. These convex
# cuts stop at the shared wall, so the rowhouses stay in the survey.
PLACE = dict(name="Back Bay Station Trainshed", group="station", order=45,
             at=[-71.0722821, 42.3474773], angle=0,
             view=[2, 1, 6, 17.95, 56, 152], detail=70,
             buildingCut=[
                 [(-69.4, -9.4), (-67.3, -16), (60.1, -9.8), (56.4, 1.1), (52.5, 11.9),
                  (-52, 11.2), (-54.1, 10), (-65.3, -1.3)],
                 [(47.6, -12.3), (60.8, -12.3), (59.9, -9.3), (47.6, -9.3)],
                 [(62.95, -17.85), (80.3, -11.65), (73.6, 7.35), (71.85, 11.9), (52.4, 11.75)]])

BRICK = brick("a4523f")
BRICK2 = brick("944737")
COPE = "bdb7a9"
CONCRETE = "a9a69d"
STEEL = "4b5056"
SEAM = standing_seam("a3a9a8")
SEAM_EDGE = metal("8f9797")
SOFFIT = "b9b09a"
GREEN = "56705f"
SLAT = "6f8a78"
BRONZE = metal("5b5148")
DARK = "33363a"
FRAMES = [9*i for i in range(-5, 7)]


def H(z): return z-.45


STREET = 2.45      # map sidewalk on Columbus Avenue, model metres


# Fold lines in plan, fitted to the lidar along the whole roof.
def north(x): return 11.6+.01*x
def valley(x): return 2.79+.031*x
def ridge(x): return -4.74+.031*x
def south(x): return ridge(x)-5.6
def lip(x): return valley(x)-2.1-.0066*(x+50)
def east(y): return 56.3-(y-1.1)*.3545


def roof(x, y):
    v, r = valley(x), ridge(x)
    if y >= v:
        return H(6.55+4.22*(y-v)/(north(x)-v))
    if y >= r:
        return H(6.55+2.6*(v-y)/(v-r))
    return H(9.15-.45*(r-y))


def sheet(m, ring, paint, under=SOFFIT, thick=.24):
    """A sloping metal roof with a real underside and edge."""
    idx = earcut.triangulate_float64(np.array(ring, dtype=np.float64),
                                    np.array([len(ring)], dtype=np.uint32)).reshape(-1, 3)
    top = [(x, y, roof(x, y)) for x, y in ring]
    low = [(x, y, z-thick) for x, y, z in top]
    for i, j, k in idx:
        m.tri(top[i], top[j], top[k], paint)
        m.tri(low[k], low[j], low[i], under)
    for (a, b), (c, d) in zip(edges(low), edges(top)):
        m.quad(a, b, d, c, SEAM_EDGE)


def louver(m, w, s, z, width, h, slats):
    w.panel(s, z, width, h, GREEN, .09)
    w.box(s, z-.16, width+.3, .24, .16, COPE, .08)
    if m.detail:
        for i in range(slats):
            w.panel(s, z+(i+.25)*h/slats, width-.12, h/slats*.42, SLAT, .14)


def exit_house(m, ring, door):
    """A brick exit with an open roof well and a reused metal canopy."""
    street, top = STREET, H(11.2)
    well = rectangle(sum(p[0] for p in ring)/4, sum(p[1] for p in ring)/4, 4.9, 4.55, .035)
    m.prism(ring, 0, top, BRICK, cap=False)
    m.cap(ring, top, COPE, [well[::-1]])
    m.sides(well[::-1], H(10.34), well[::-1], top, BRICK2)
    m.cap(well, H(10.34), "77736a")
    w = m.walls(ring)[door]
    c = w.length/2
    w.panel(c, street, 3.7, 3.5, DARK, .05)
    w.panel(c, street+5.75, 4.2, .85, "d6d3cb", .1)      # blank sign
    for s in (.42, w.length-.42):
        w.box(s, 0, .72, .34, H(10.6), BRICK2, .14)
    # The canopy slopes away from the wall over a deep bronze edge.
    z, out, half = street+3.7, 2.05, 2.5
    a, b = w.pt(c-half, z+.42, out), w.pt(c+half, z+.42, out)
    d, e = w.pt(c+half, z+1.05, .08), w.pt(c-half, z+1.05, .08)
    m.quad(a, b, d, e, GREEN)
    w.box(c, z, 2*half, out, .42, BRONZE, out/2)
    m.tri(w.pt(c+half, z+.42, .08), d, b, BRONZE)
    m.tri(e, w.pt(c-half, z+.42, .08), a, BRONZE)
    if m.detail:
        for s in (-half, half):
            w.box(c+s, z-.08, .42, .42, .72, metal("6d6658"), out)
        for i in range(1, 8):
            s = c-half+i*2*half/8
            m.beam(w.pt(s, z+1.08, .1), w.pt(s, z+.45, out), .035, SLAT, 3)
        for i in range(9):
            w.panel(c-1.72+i*.43, street, .055, 3.45, metal("777a78"), .09)
        w.panel(c, street+1.35, 3.7, .08, metal("777a78"), .1)
        w.panel(c, z-.03, .8, .1, lit("ffe0ad"), .12)
    x, y = w.xy(c, 1.2)
    m.light(x, y, z-.1, 3, "ffc98d")


def shed(m):
    # Roof planes. The slope between the valley and ridge is open for 106 m.
    sheet(m, [(-54.1, valley(-54.1)), (east(4.4), valley(55)), (east(north(53)), north(53)),
              (-45.8, north(-45.8)), (-45.8, 4.9), (-51, 4.5)], SEAM)
    sheet(m, [(-50, lip(-50)), (56.2, lip(56.2)), (east(4.4), valley(55)), (-50, valley(-50))], SEAM)
    sheet(m, [(-58.4, ridge(-58.4)), (-50, ridge(-50)), (-50, valley(-50)),
              (-54.1, valley(-54.1)), (-58.4, -3.8)], SEAM)
    sheet(m, [(-58.7, south(-58.7)), (59.7, south(59.7)), (57.7, ridge(57.7)),
              (-58.7, ridge(-58.7))], SEAM)
    sheet(m, [(-66.7, south(-66.7)), (-58.7, south(-58.7)), (-58.7, -9.3), (-66.7, -9.6)], SEAM)
    # Raised edges around the slot and the deep fascia over the tracks.
    for f, z, r in ((lip, .1, .13), (ridge, .2, .2)):
        ends = [(x, f(x), roof(x, f(x)+(.001 if f is ridge else 0))+z) for x in (-50, 56)]
        m.beam(*ends, r, metal("a9afae"), 4)
    m.beam((-45.8, north(-45.8)+.05, H(10.62)), (52.6, north(52.6)+.05, H(10.62)), .3, metal("737b7f"), 4)

    # Steel frames, 9 m apart in the lidar, with concrete feet on the north edge.
    for x in FRAMES:
        q = min(x, 52)                         # the last bent meets the block
        n, v, r, s = north(q)-.25, valley(x), ridge(x), south(x)+.25
        m.box(q, n, 0, .36, .36, H(10.5), STEEL, bottom=False)
        points = [(q, n, H(10.25)), (x, v, H(6.02)), (x, r, H(8.75)), (x, s, H(6.25))]
        for a, b in zip(points, points[1:]):
            m.beam(a, b, .24, STEEL, 4)
        m.box(x, v, H(3.2), .34, .34, 2.95, STEEL, bottom=False)
        m.column(x, v, .4, .42, H(3.2)-.4, CONCRETE, 8)
    if m.detail:
        for x, u in zip(FRAMES, FRAMES[1:-1]+[52]):
            a, b = (north(x)-.2, north(u)-.2)
            m.beam((x, a, 1.75), (u, b, H(10.1)), .045, STEEL, 3)
            m.beam((u, b, 1.75), (x, a, H(10.1)), .045, STEEL, 3)
        # Steel purlins read through the open north side.
        for t in (.28, .52, .76):
            y = [valley(x)+t*(north(x)-valley(x)) for x in (-45, 53)]
            m.beam((-45, y[0], roof(-45, y[0])-.34), (53, y[1], roof(53, y[1])-.34), .08, STEEL, 3)

    # Concrete barrier beside the Orange Line and the long wall to the yards.
    m.prism([(-51, 10.75), (52.4, 11.8), (52.4, 12.25), (-51, 11.2)], 0, 1.65, CONCRETE)
    wall = [(-66.8, south(-66.8)-.35), (59.8, south(59.8)-.35),
            (59.7, south(59.7)+.05), (-66.8, south(-66.8)+.05)]
    m.prism(wall, 0, H(6.42), BRICK, cap=COPE)
    m.wall(*wall[:2]).panel(63.4, 0, 126.6, 1.1, CONCRETE, .04)
    m.wall(wall[2], wall[3]).panel(63.2, 0, 126.4, H(6.3), CONCRETE, .04)
    # Brick returns close the low corner beside the south exit house.
    y = south(-66.8)-.35
    m.prism([(-66.8, y), (-66.4, y), (-66.4, -9.4), (-66.8, -9.4)], 0, H(8.05), BRICK, cap=COPE)
    m.prism([(-66.8, -9.7), (-64.3, -9.6), (-64.3, -9.2), (-66.8, -9.3)], 0, H(8.05), BRICK, cap=COPE)
    if m.detail:
        w = m.wall(*wall[:2])
        for i in range(1, 14):
            w.panel(i*9.05, 1.1, .14, H(6.4)-1.1, BRICK2, .04)

    # Platforms and three tracks follow the map ground.
    with m.drape():
        def strip(a, b, z, h, paint):
            m.prism([(-52, a(-52)), (55.5, a(55.5)), (55.5, b(55.5)), (-52, b(-52))], z, z+h, paint)
        strip(lambda x: south(x)+.1, lambda x: south(x)+3.6, .02, .5, "97958e")
        strip(lambda x: south(x)+3.6, lambda x: valley(x)-1.6, .04, .08, "5f5b55")
        strip(lambda x: valley(x)-1.6, lambda x: valley(x)+3, .02, .5, "97958e")
        strip(lambda x: valley(x)+3, lambda x: north(x)-.7, .04, .08, "5f5b55")
        if m.detail:
            for f in (lambda x: south(x)+3.4, lambda x: valley(x)-1.4, lambda x: valley(x)+2.8):
                strip(lambda x: f(x)-.16, lambda x: f(x)+.16, .5, .05, "d1ab45")
            for f in (lambda x: south(x)+5.3, lambda x: south(x)+9.2, lambda x: valley(x)+4.7):
                for s in (-.72, .72):
                    strip(lambda x: f(x)+s-.05, lambda x: f(x)+s+.05, .12, .12, metal("a7a39b"))
    # Small, separate platform lamps. The roof itself stays dark.
    for i, x in enumerate(FRAMES):
        for f, y in ((south, 1.2), (valley, .8)):
            if (i+(f is valley)) % 2 == 0:
                q = x+1.2
                m.box(q, f(x)+y, H(4.55), .9, .24, .14, lit("ffe3b2"))
                m.light(q, f(x)+y, H(4.4), 3.2, "ffd09a")


def columbus(m):
    """Brick exits and the angled wall on Columbus Avenue."""
    a, b = (-51.3, 4.75), (-58.95, -3.85)
    w = m.wall(a, b)
    ring = [a, b, w.xy(w.length, -.45), w.xy(0, -.45)]
    m.prism(ring, 0, H(8.5), BRICK, cap=COPE)
    w.box(w.length/2, H(8.5), w.length, .62, .17, COPE, -.22)
    w.panel(w.length/2, 0, w.length, STREET+.75, CONCRETE, .05)
    w.panel(w.length/2, STREET+2.1, 4.6, 1.35, "c9c0ad", .06)    # blank stone panel
    exit_house(m, [(-51.7, 5), (-45.8, 5.2), (-45.9, 10.9), (-51.9, 10.7)], 3)
    exit_house(m, [(-64.4, -9.5), (-58.6, -9.2), (-58.9, -3.6), (-64.7, -3.9)], 2)


def block(m, ring, top, deck):
    inner = [tuple(p) for p in inset(ring, .38)]
    m.prism(ring, 0, H(top), BRICK, cap=False)
    m.cap(ring, H(top), COPE, [inner[::-1]])
    m.sides(inner[::-1], H(deck), inner[::-1], H(top), COPE)
    m.cap(inner, H(deck), "b5b4ae")


def inset(ring, d):
    n = len(ring)
    out = []
    for i in range(n):
        p, q, r = (np.array(ring[j % n]) for j in (i-1, i, i+1))
        u, v = (q-p)/np.linalg.norm(q-p), (r-q)/np.linalg.norm(r-q)
        a, b = np.array([-u[1], u[0]]), np.array([-v[1], v[0]])
        out.append(q+d*(a+b)/(1+a@b))
    return out


def berkeley(m):
    """Louvered brick block. The street face is an estimate in the same language."""
    low = [(56.3, 1.1), (73.5, 7.3), (71.9, 11.75), (52.5, 11.65)]
    high = [(63, -17.8), (80.2, -11.6), (73.5, 7.3), (56.3, 1.1)]
    block(m, low, 11.4, 10.92)
    block(m, high, 16.62, 16.25)
    lows, highs = m.walls(low), m.walls(high)
    w = lows[2]                                  # over the tracks
    w.panel(w.length/2, 0, w.length, H(4.2), CONCRETE, .07)
    w.box(w.length/2, H(5.65), w.length, .25, .16, COPE, .06)
    for i in range(3):
        louver(m, w, w.length*(i+.5)/3, H(6.2), 4.9, 3.75, 13)
    w = highs[1]                                 # Berkeley Street
    w.panel(w.length/2, 0, w.length, 1.3, CONCRETE, .06)
    lows[1].panel(lows[1].length/2, 0, lows[1].length, 1.3, CONCRETE, .06)
    for i in range(4):
        s = w.length*(i+.5)/4
        w.panel(s, 2, 3.7, H(14.9)-2, BRICK2, .05)
        louver(m, w, s, H(11.7), 3.1, 2.7, 9)
    w.panel(w.length*3.5/4, 0, 1.6, 2.6, metal("55615b"), .1)
    for w in (highs[2], highs[3]):               # above the lower roofs
        base = H(11.5) if w is highs[2] else H(10.6)
        for i in range(4):
            w.panel(w.length*(i+.5)/4, base+.7, 3.6, H(15.1)-base-.7, BRICK2, .05)
    for q, top in ((lows[1:3], 11.4), (highs[1:], 16.62)):
        for w in q:
            w.box(w.length/2, H(top)-.55, w.length, .16, .22, BRICK2, .05)
            if m.detail:
                for i in range(int(w.length/.75)):
                    w.panel((i+.5)*w.length/int(w.length/.75), H(top)-.82, .3, .26, BRICK2, .07)
    for x, y in ((59.8, .1), (65, -14.4)):       # two small roof hoods
        m.column(x, y, H(16.25), .42, .65, metal("7b8182"), 8)
        m.column(x, y, H(16.9), .62, .28, metal("9ba1a0"), 8, .2)


def build(m):
    shed(m)
    columbus(m)
    berkeley(m)
