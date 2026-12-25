"""Original simplified model of the Los Angeles Central Library.

Local frame: +X along Fifth Street toward Grand Avenue, +Y toward Fifth Street.
Heights are above a flat datum 92 m up in the USGS survey. Plate edges and
heights are lidar measurements. Window sizes, rhythm and trim are estimates.
"""
from math import cos, sin, pi, tau
from shapely.geometry import box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from art import ceramic, curved_glass, glass, metal, warm, washed, window, brass

STUCCO, TRIM, ROOF = "d6c5a4", "c6b592", "b9b1a1"
STONE = "c9bda4"
GREEN, TERRA = metal("577f73"), "71927e"
IRON = "4d5852"
DARK = glass("33434a")
HX, HY = -40.5, 1.65   # tower axis

PLACE = dict(
    name="Los Angeles Central Library", at=[-118.255, 34.0503], angle=-37.5,
    group="attraction", view=[-10, 0, 14, 18.3, 57, 146], detail=52,
    replace=[
        [[-81, -31.5], [-65, -31.5], [-65, -27.5], [-17, -27.5], [-17, -31.5], [-9, -35.5],
         [23.5, -35.5], [23.5, -27], [45, -27], [45, -35.5], [70.6, -35.5], [70.6, 33],
         [47.5, 33], [47.5, 29], [23.5, 29], [23.5, 15], [-3.5, 15], [-3.5, 29], [-28, 29],
         [-28, 33.6], [-52.5, 33.6], [-52.5, 29], [-76, 29], [-76, 22.5], [-81, 22.5]],
    ],
    lot=dict(ground=[[-82, -32.5], [-10, -32.5], [-10, -36.5], [71.6, -36.5], [71.6, 34.6],
                     [-77, 34.6], [-77, 23.4], [-82, 23.4]], surface="plaza"),
)


def plate(m, rects, top, z0=0., lip=.6, wall=STUCCO, roof=ROOF):
    """One roof level from abutting survey rectangles, with a parapet."""
    shape = unary_union([box(a, c, b, d) for a, b, c, d in rects])
    path = lambda r: [tuple(p) for p in r.coords[:-1]]
    for poly in getattr(shape, "geoms", [shape]):
        poly = orient(poly.simplify(.001))
        inner = orient(poly.buffer(-.45, join_style=2))
        for r in (poly.exterior, *poly.interiors):
            m.sides(path(r), z0, path(r), top+lip, wall)
        rim = poly.difference(inner)
        for q in getattr(rim, "geoms", [rim]):
            m.cap(path(q.exterior), top+lip, TRIM, [path(h) for h in q.interiors])
        for r in (inner.exterior, *inner.interiors):
            m.sides(path(r)[::-1], top, path(r)[::-1], top+lip, wall)
        m.cap(path(inner.exterior), top, roof, [path(h) for h in inner.interiors])


def lamp(key, share):
    """The same rooms are occupied at both levels of detail."""
    return (key*7919 % 104729)*31 % 100 < share


def pane(m, w, s, z, wide, high, key, nx=2, nz=2, share=20, frame=GREEN, out=.05):
    on = lamp(key, share)
    w.panel(s, z, wide, high, (warm if key % 2 else window)("a99468") if on else DARK, out)
    if m.detail:
        for i in range(1, nx):
            w.panel(s-wide/2+wide*i/nx, z, .11, high, frame, out+.05)
        for j in range(1, nz):
            w.panel(s, z+high*j/nz-.055, wide, .11, frame, out+.05)


def pier(m, w, s, z, wide, high, deep=.5, tint=STUCCO):
    a, b = s-wide/2, s+wide/2
    p = lambda t, h, o: w.pt(t, h, o)
    m.quad(p(a, z, deep), p(b, z, deep), p(b, z+high, deep), p(a, z+high, deep), tint)
    m.quad(p(a, z, 0), p(a, z, deep), p(a, z+high, deep), p(a, z+high, 0), tint)
    m.quad(p(b, z, deep), p(b, z, 0), p(b, z+high, 0), p(b, z+high, deep), tint)
    m.quad(p(a, z+high, deep), p(b, z+high, deep), p(b, z+high, 0), p(a, z+high, 0), TRIM)


def bays(m, w, at, rows, key, piers=(), top=16.4, base=4.6, wide=1.25, tint=STUCCO, share=20):
    for i, s in enumerate(at):
        for j, (z, width, high, nx, nz) in enumerate(rows):
            pane(m, w, s, z, width, high, key+i*13+j*5, nx, nz, share)
    for s in piers:
        pier(m, w, s, base, wide, top-base, tint=tint)


def even(length, n, margin=0):
    step = (length-2*margin)/n
    return [margin+step*(i+.5) for i in range(n)], [margin+step*i for i in range(n+1)]


def goodhue(m):
    # Principal reading room blocks around the tower.
    plate(m, [(-76, -56.5, -23, 29), (-56.5, -47.6, 17.6, 29),
              (-28.3, -3.5, 21.5, 29), (-12.5, -7.6, -23, 21.5)], 16.9)
    plate(m, [(-33, -12.5, 12.5, 21.5), (-24, -12.5, -13.5, 12.5)], 17.6, lip=.3)
    plate(m, [(-56.5, -24, -20.5, -10.5), (-24.5, -16, -27, -13.5), (-65.5, -57, -27, -20.5)], 16.3)
    plate(m, [(-16, -12.5, -23, -13.5)], 16.9)
    # Lower roofs, light wells and the inscribed south front, left blank.
    plate(m, [(-56.5, -24, -5, 12.8), (-56.5, -47.6, 12.8, 17.6), (-47.6, -33, 12.8, 16.4)], 12.2, 8, lip=.2)
    plate(m, [(-47.6, -33, 16.4, 21.5)], 9.5, 8, lip=0)
    plate(m, [(-76, -65.5, -31.3, -23), (-16, -5, -31.6, -23)], 12.3)
    plate(m, [(-57, -24.5, -26.6, -20.5)], 12.3, lip=1.5)
    # Fifth Street pavilion.
    plate(m, [(-47.5, -33, 21.5, 33)], 18.2)
    plate(m, [(-52.3, -47.5, 21.5, 33.6), (-33, -28.3, 21.5, 33.6)], 19.3, lip=.2)
    # West porch and northwest stair pier.
    plate(m, [(-80.8, -76, -1.2, 5)], 12.3, lip=.3, wall=STONE)
    plate(m, [(-80.3, -76, 16.3, 22.4)], 17, lip=.8)

    west = m.wall((-76, 29), (-76, -23))
    rows = [(1.2, 1.7, 2.1, 3, 2), (6.1, 2.5, 4.4, 4, 4), (12.4, 1.8, 2.2, 3, 3)]
    bays(m, west, [3.2, 15.4, 20.7], rows, 11, [.7, 5.9, 13, 18.1, 23.2], 17.5)
    bays(m, west, [33.9, 38.6, 43.3, 48], rows, 71, [31.4, 36.2, 40.9, 45.6, 51.2], 17.5)
    # Entry arch with a plain stone surround and balcony panel.
    portal = m.wall((-80.8, 5), (-80.8, -1.2))
    portal.arch(3.1, .4, 2.5, 4.6, DARK, .06, 8 if m.detail else 5)
    portal.box(3.1, 8.2, 2.7, .7, 2.3, TRIM, .3)
    for s in (.65, 5.55):
        pier(m, portal, s, 0, 1.1, 12.9, .45, STONE)
    for z in (.0, .2) if m.detail else (.0,):
        m.box(-81.05+z, 1.9, z, 1.5-2*z, 5.2, .2, TRIM, bottom=False)

    north = m.wall((-52.3, 29), (-76, 29))
    at, edge = even(north.length, 5, .4)
    bays(m, north, at, rows, 131, edge, 17.5)
    north = m.wall((-3.5, 29), (-28.3, 29))
    at, edge = even(north.length, 5, .4)
    bays(m, north, at, rows, 211, edge, 17.5)
    front = m.wall((-33, 33), (-47.5, 33))
    at, edge = even(front.length, 5, .7)
    bays(m, front, at, [(6, 1.6, 5.6, 2, 5), (13.2, 1.3, 2, 2, 2)], 307, edge, 18.6, wide=.8)
    front.arch(front.length/2, .1, 2.2, 3.8, DARK, .06, 8 if m.detail else 4)
    for a, b in ((-28.3, -33), (-47.5, -52.3)):
        w = m.wall((a, 33.6), (b, 33.6))
        pane(m, w, w.length/2, 6.2, 1.8, 3.6, int(-a*9), 3, 4)
        pane(m, w, w.length/2, 12.6, 1.6, 2.1, int(-a*9)+4, 3, 3)
        w.box(w.length/2, 5.7, 2.8, 1, .3, IRON, .5)
    side = m.wall((-3.5, 15), (-3.5, 29))
    bays(m, side, [4, 10], rows, 353, [1, 7, 13.2], 17.5)

    # South reading room between unlettered piers.
    south = m.wall((-57, -26.6), (-24.5, -26.6))
    at, edge = even(south.length, 7)
    bays(m, south, at, [(1.1, 1.7, 1.9, 3, 2), (5.1, 2.8, 5.4, 4, 5)], 401, edge[1:-1], 14.1, wide=1.1)
    south.panel(south.length/2, .1, 2.2, 3.3, DARK, .09)
    upper = m.wall((-57, -20.5), (-24.5, -20.5))
    if m.detail:
        bays(m, upper, at, [(14.6, 1.1, 1, 2, 2)], 433)
    for a, b, y in ((-65.5, -57, -27), (-24.5, -16, -27), (-76, -65.5, -31.3), (-16, -5, -31.6)):
        w = m.wall((a, y), (b, y))
        n = 1 if y == -27 else 2
        at, _ = even(w.length, n)
        bays(m, w, at, [(1.2, 1.8, 2.1, 3, 2), (6, 2.1, 4.2, 3, 4)], int(500-a), [])
        if n == 1:
            pane(m, w, w.length/2, 12.3, 1.7, 2, int(533-a), 3, 3)
            w.box(w.length/2, 5.6, 3, 1, .3, IRON, .5)
    w = m.wall((-76, -23), (-76, -31.3))
    bays(m, w, [4.1], [(1.2, 1.8, 2.1, 3, 2), (6, 2.3, 4.2, 3, 4)], 571)


def tower(m):
    # The survey resolves two stepped shoulders below the square shaft.
    plate(m, [(-55.5, -24.7, -10.5, -4.7)], 20.7, 16, lip=1)
    plate(m, [(-52.5, -28.5, -4.7, 8.2), (-47.5, -33.5, -10.1, 13.2)], 26.1, 12, lip=.5)
    plate(m, [(-34.1, -31.3, 8.2, 11.6)], 28.9, 26, lip=.3)
    if m.detail:
        for a, b in (((-33.5, 13.2), (-47.5, 13.2)), ((-47.5, -10.1), (-33.5, -10.1))):
            w = m.wall(a, b)
            for s in (3.4, 7, 10.6):
                for d in (-.6, .6):
                    pane(m, w, s+d, 23.2, .7, 1.4, int(1700+s*3), 1, 2, 0)
    # Broad corner piers around a recessed centre.
    m.box(HX, HY, 26, 12.3, 12.3, 10.9, washed(STUCCO), top=TRIM, bottom=False)
    for i in (-1, 1):
        for j in (-1, 1):
            m.box(HX+i*4.68, HY+j*4.68, 26, 4.14, 4.14, 11.8, washed(STUCCO), top=TRIM, bottom=False)
    h = 6.15
    c = [(HX-h, HY-h), (HX+h, HY-h), (HX+h, HY+h), (HX-h, HY+h)]
    for k in range(4):
        w = m.wall(c[k], c[(k+1) % 4])
        for i in range(5):
            s = h+(i-2)*.99
            w.panel(s, 27, .6, 6.9, warm("94835f") if (i*3+k) % 5 == 0 else DARK, .06)
            w.panel(s, 29.2, .6, .9, GREEN, .1)
            if m.detail:
                for z in (28.1, 31.2, 32.3):
                    w.panel(s, z, .6, .08, GREEN, .1)
        if m.detail:
            w.panel(h, 34.4, 4.9, .95, TRIM, .06)
    lantern(m)


def lantern(m):
    """Blue tiled drum, geometric sunburst pyramid and the raised torch."""
    e, low, eave, peak = 5.85, 36.8, 40.05, 47.4
    c = [(HX-e, HY-e), (HX+e, HY-e), (HX+e, HY+e), (HX-e, HY+e)]
    blue, white = ceramic("3f62a8"), ceramic("e9e8dc")
    for a, b in zip(c, c[1:]+c[:1]):
        w = m.wall(a, b)
        w.panel(e, low, 2*e, eave-low, blue, 0)
        w.panel(e, eave-.75, 2*e, .55, ceramic("4f8c70"), .05)
        w.panel(e, eave-.2, 2*e, .2, white, .07)
        for i in range(12 if m.detail else 0):
            w.panel(.12+i*(2*e-.24)/11, low, .2, eave-.75-low, white, .05)
        for i in range(2, 9):
            w.panel(.12+(i+.5)*(2*e-.24)/11, 37.95, .4, .9, DARK, .05)

        # u runs along the eave from -1 to 1, t up the slope from 0 to 1.
        def at(u, t, lift=0., w=w):
            x, y = w.xy(e+u*e*(1-t))
            x, y = HX+(x-HX)*(1-t) if abs(w.cs) < .5 else x, HY+(y-HY)*(1-t) if abs(w.cs) > .5 else y
            nx, ny = w.sn, -w.cs
            return (x+nx*lift*.78, y+ny*lift*.78, eave+(peak-eave)*t+lift*.62)
        m.tri(at(-1, 0), at(1, 0), at(0, 1), ceramic("cfb873"))
        def tri(t0, t1, k, tint, lift):
            m.tri(at(-k, t0, lift), at(k, t0, lift), at(0, t1, lift), tint)
        if m.detail:
            tri(.015, .985, .97, ceramic("8fa886"), .03)
            tri(.05, .94, .9, ceramic("cfb873"), .05)
        tri(.09, .86, .8, ceramic("c39680"), .07)
        # Disc in the plane of the tiles, then plain alternating rays.
        def spot(a, r, lift):
            t = .335+.235*r*sin(a)
            return at(.40*r*cos(a)/(1-t), t, lift)
        n = 20 if m.detail else 10
        for r, tint, lift in ((1.07, "d9b457", .1), (1, "6a86ad", .13)):
            if r > 1 and not m.detail:
                continue
            for i in range(n):
                m.tri(spot(0, 0, lift), spot(tau*i/n, r, lift), spot(tau*(i+1)/n, r, lift), ceramic(tint))
        rays = 16 if m.detail else 8
        for i in range(rays):
            a, d = tau*i/rays, tau/rays*.3
            m.tri(spot(a-d, .3, .17), spot(a, .9, .17), spot(a+d, .3, .17), ceramic("e4c98b"))
        for i in range(8):
            m.tri(spot(0, 0, .2), spot(tau*i/8, .36, .2), spot(tau*(i+1)/8, .36, .2), ceramic("c8764f"))
    if m.detail:
        for x, y in c:
            m.beam((x, y, eave), (HX, HY, peak), .1, white, 4)
    # Simplified torch only, without a hand or figure.
    n = 8 if m.detail else 5
    m.column(HX, HY, peak-.3, .3, .7, brass("c79b45"), n, .2)
    m.column(HX, HY, peak+.4, .16, 1.3, metal("5d8b79"), n, .24)
    m.column(HX, HY, peak+1.7, .3, .9, brass("e2b04c"), n, 0)


def stacks(m):
    """The line of rooftop rooms that joins the old building to the new."""
    plate(m, [(-7.6, 8.5, -27, 16)], 17.5)
    if m.detail:
        plate(m, [(-6.6, 6.6, -19, 15.4)], 17.6, 17.5, lip=1.0)
    for a, b, c, d, h in ((-4.5, 4.3, -13, -5.5, 21.7), (-3.5, 2.5, -4.1, -1.3, 21.4), (-3.5, 2.5, 1.4, 4.6, 21.4),
                          (-4.5, 4.4, 5.8, 13.7, 21.5), (-3.5, 2, -16.7, -13.6, 21.4)):
        m.box((a+b)/2, (c+d)/2, 17.4, b-a, d-c, h-17.4, STUCCO, top=ROOF, bottom=False)
    if m.detail:
        for x, y in ((-1.5, -9.2), (1.8, -9.2), (0, 9.7)):
            m.box(x, y, 21.6, 1.7, 1.7, .6, metal("a3a69f"), bottom=False)
        m.box(0, 9.3, 21.5, 2.2, 1.1, 1.6, metal("a3a69f"), bottom=False)


def bradley(m):
    plate(m, [(8.5, 62, -27, -6)], 17.4)
    plate(m, [(62, 70.4, -32.3, -9.7), (45.2, 62, -32.3, -27)], 13.3)
    plate(m, [(45, 70.4, -35.5, -32.3)], 9.4, lip=.3)
    plate(m, [(-9, 23.5, -35.5, -26.8)], 10.1)
    plate(m, [(60.5, 70.5, -9.7, 11.3)], 17.2)
    plate(m, [(47.5, 67, 9.4, 29)], 13.4)
    plate(m, [(47.5, 70.5, 29, 33), (67, 70.5, 11.3, 29)], 9.4, lip=.3)
    plate(m, [(8.5, 60.5, -6, 9.4)], 13.2, 0, lip=.1)
    # Garden court wings and low terrace on the Fifth Street side.
    plate(m, [(9.5, 47.5, 9.4, 14.8)], 4.5, lip=.4)
    plate(m, [(23.5, 28.5, 14.8, 29), (40.7, 47.5, 14.8, 29)], 6.8, lip=.3)
    m.box(34.6, 28.7, 0, 12.2, .5, 3.3, STUCCO, bottom=False)

    # Glazed atrium roof. The cross-section follows the survey points.
    arc = [(-5.6, 13.3), (-4.4, 16), (-2.6, 18), (-1.5, 19.3), (3.6, 19.3), (4.9, 18), (6.4, 16), (8, 13.3)]
    n = 26
    x0, x1 = 8.6, 60.5
    for i in range(n):
        a, b = x0+(x1-x0)*i/n, x0+(x1-x0)*(i+1)/n
        for j, (p, q) in enumerate(zip(arc, arc[1:])):
            on = lamp(700+i*17+j*3, 10)
            m.quad((a, *p), (b, *p), (b, *q), (a, *q), warm("84917f") if on else curved_glass("536e6b"))
    for x, order in ((x0, 1), (x1, -1)):
        cap = [(x, *p) for p in arc][::order]
        for i in range(1, len(cap)-1):
            m.tri(cap[0], cap[i+1], cap[i], STUCCO)
    if m.detail:
        for i in range(0, n+1, 2):
            x = x0+(x1-x0)*i/n
            for p, q in zip(arc, arc[1:]):
                m.beam((x, *p), (x, *q), .09, GREEN, 3)
        for p in arc[1:-1]:
            m.beam((x0, *p), (x1, *p), .07, GREEN, 3)

    # Grand Avenue: tall central bay and green glazed piers.
    rows = [(1.2, 2.1, 2.2, 3, 2), (5.1, 2.1, 2.6, 3, 3)]
    grand = m.wall((70.5, -9.7), (70.5, 11.3))
    at, edge = even(grand.length, 5, 1.6)
    bays(m, grand, at, [(1, 2.3, 3.4, 3, 3), (5.7, 2.3, 4.2, 3, 4), (11.2, 2.3, 3.6, 3, 3)], 811, edge, 16, .2, .8, TERRA)
    for a, b in ((-35.5, -9.7), (11.3, 33)):
        w = m.wall((70.5, a), (70.5, b))
        at, edge = even(w.length, 5, 1)
        bays(m, w, at, rows, int(900+a), edge, 8.8, .2, .8, TERRA)
    for a, b, y, z in ((45, 70.4, -35.5, 9.4), (23.5, 45.2, -27, 17.4), (-9, 23.5, -35.5, 10.1)):
        w = m.wall((a, y), (b, y))
        n = max(4, round(w.length/4.6))
        at, edge = even(w.length, n, .7)
        tall = rows+([(9.2, 2.1, 2.6, 3, 3), (13.1, 2.1, 2.4, 3, 2)] if z > 15 else [])
        bays(m, w, at, tall, int(1100+a*3), edge, z-.5, .2, .8, TERRA)
    w = m.wall((70.5, 33), (47.5, 33))
    at, edge = even(w.length, 5, .7)
    bays(m, w, at, rows, 1300, edge, 8.8, .2, .8, TERRA)
    for a, b, y, z, rise in ((8.5, 45.2, -27, 0, 0), (47.5, 67, 29, 10.1, 13)):
        if z:
            w = m.wall((b, y), (a, y))
            at, _ = even(w.length, 5, .7)
            bays(m, w, at, [(z, 1.7, 2.1, 3, 2)], 1400)
    # Court elevations.
    w = m.wall((47.5, 9.4), (8.5, 9.4))
    at, edge = even(w.length, 9)
    bays(m, w, at, [(6.2, 2.5, 4.6, 3, 4)], 1500, edge, 12.4, 5, .7, TERRA)
    for a, b in ((28.5, 23.5), (47.5, 40.7)):
        w = m.wall((a, 29), (b, 29))
        pane(m, w, w.length/2, 1.2, 2.4, 3.6, int(1600+a), 3, 3)


def build(m):
    goodhue(m)
    tower(m)
    stacks(m)
    bradley(m)
    # Trees in the open northeast garden, with crown heights from the survey.
    for x, y, h in ((1.5, 25, 8.5), (7, 28.5, 9), (12, 24.5, 9.5), (17.5, 21.5, 6.5)):
        m.tree(x, y, 0, h)
    for x, y in ((-79.3, 9), (-79.3, -6), (4, 20)):
        m.light(x, y, 3.2, 7, "ffbf84", True)
        m.beam((x, y, 0), (x, y, 3), .09, metal("39433e"), 4)
