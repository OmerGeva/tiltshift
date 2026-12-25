"""Wisma Geylang Serai, two rows of kampung-roofed blocks around a covered street."""
from math import cos, hypot, pi, radians, sin

from art import (curtain, glass, leaf, metal, pavers, rectangle,
                 standing_seam, warm)

OUTLINE = [(-49, -41), (-37.5, -46), (-18, -43.6), (0, -40.5), (16, -37.6), (37.5, -31.2),
           (45.5, -20), (50, -5), (63.5, 4.5), (47.5, 30.5), (33, 23), (14, 22.5),
           (-14, 18.5), (-60.5, 8.5), (-54.5, -25)]
LOT = [(-51, -42), (-38, -47.5), (-18, -45), (0, -42), (16, -39), (39, -32.5),
       (47.5, -21), (51.5, -6), (65, 4), (48, 32.2), (33, 24.5), (14, 24),
       (-14, 20), (-62, 9.8), (-56, -26)]

PLACE = dict(name="Wisma Geylang Serai", at=[103.8967, 1.3165], angle=0,
             group="attraction", view=[2, -6, 11, 18.75, 57, -28], detail=60,
             replace=[OUTLINE], lot=dict(ground=LOT, surface="plaza"))

ROOF = standing_seam("7d7168")
SHELL = metal("6e6056")
RIM = metal("564b44")
TIMBER = "a65d33"
SLAT = "874621"
WHITE = "e9e7e1"
SHADE = "c9c7c0"
PANE = glass("3f6b7c")
DARK = glass("2b3a41")
LIT = warm("d9b98a")
STEEL = metal("4a4643")
GREEN = leaf("5d8046")

# Centre, width, length and turn follow the cited footprints. Heights are estimates.
#        x      y     w     l     turn  floor eaves  ridge
NORTH = [(-47.0, -6.5, 19.6, 31.5, 11.0, 13.2, 19.8, 24.8),
         (-10.0, 1.2, 19.0, 32.0, 10.7, 13.2, 19.8, 24.8),
         (22.6, 6.3, 14.6, 31.0, 13.0, 13.2, 20.0, 25.0),
         (47.6, 12.3, 14.8, 29.2, 31.0, 13.2, 20.8, 26.4)]
SOUTH = [(-38.5, -35.0, 8.6, 21.0, 26.5, 9.2, 14.2, 17.4),
         (-22.5, -33.0, 8.8, 20.0, 0.0, 9.2, 14.2, 17.4),
         (-6.5, -30.0, 8.2, 19.5, 20.0, 9.2, 14.2, 17.4),
         (11.5, -27.0, 8.4, 20.0, -3.0, 9.2, 14.2, 17.4),
         (30.0, -22.4, 8.4, 20.0, 20.0, 9.2, 14.2, 17.4)]

NORTH_BASE = [(-53.5, -20), (-35, -16.5), (-17, -11), (3, -7), (20, -5.5), (34, -4),
              (49, -2), (60.5, 5), (46.5, 28), (33.5, 20.5), (25, 20), (12, 17),
              (-4, 14.5), (-22, 11.5), (-40, 8.5), (-58.5, 5.5)]
SOUTH_BASE = [(-46, -36), (-36, -41), (-18, -39.5), (0, -36.5), (15, -34), (34, -28.5),
              (37, -21), (33.5, -15), (6, -20), (-13, -23.5), (-30, -26.5), (-47, -28)]
STAIR = (41.2, -19.4)


def facing(m, points, tint, out):
    """Wind a flat convex face toward `out`."""
    a, b, c = points[:3]
    u = [q-p for p, q in zip(a, b)]
    v = [q-p for p, q in zip(a, c)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    if sum(p*q for p, q in zip(n, out)) < 0:
        points = points[::-1]
    for i in range(1, len(points)-1):
        m.tri(points[0], points[i], points[i+1], tint)


def inset(ring, d):
    """Move every edge of a counterclockwise ring inward and rejoin the corners."""
    result = []
    for i, b in enumerate(ring):
        a, c = ring[i-1], ring[(i+1) % len(ring)]
        u, v = (b[0]-a[0], b[1]-a[1]), (c[0]-b[0], c[1]-b[1])
        lu, lv = hypot(*u), hypot(*v)
        n, k = (-u[1]/lu, u[0]/lu), (-v[1]/lv, v[0]/lv)
        s = d/(1+n[0]*k[0]+n[1]*k[1])
        result.append((b[0]+s*(n[0]+k[0]), b[1]+s*(n[1]+k[1])))
    return result


def gable(m, spec, seed, bays, grounded=False):
    """A long pentagonal tube with leaning sides and deep timber-lined mouths."""
    x, y, w, l, turn, z0, ze, zr = spec
    ca, sa = cos(radians(turn)), sin(radians(turn))
    big = w > 10
    lean = 0 if grounded else (1.05 if big else .62)
    rim, deep = (.55, 1.9) if big else (.34, 1.25)

    def at(u, v, z):
        return x+u*ca-v*sa, y+u*sa+v*ca, z

    def way(u, v, z=0):
        return u*ca-v*sa, u*sa+v*ca, z

    h = w/2
    outer = [(-h+lean, z0), (h-lean, z0), (h, ze), (0, zr), (-h, ze)]
    inner = [(-h+lean+rim, z0+rim), (h-lean-rim, z0+rim), (h-rim, ze-rim*.25),
             (0, zr-rim*1.2), (-h+rim, ze-rim*.25)]
    # Mouth leans out toward the ridge.
    def tip(z):
        return l/2-(ze-z)*.07 if z < ze else l/2+(z-ze)*.09

    tints = [SHADE, SHELL, ROOF, ROOF, SHELL]
    normals = [(0, 0, -1), way(1, 0), (0, 0, 1), (0, 0, 1), way(-1, 0)]
    for i in range(5):
        a, b = outer[i], outer[(i+1) % 5]
        facing(m, [at(a[0], -tip(a[1]), a[1]), at(b[0], -tip(b[1]), b[1]),
                   at(b[0], tip(b[1]), b[1]), at(a[0], tip(a[1]), a[1])], tints[i], normals[i])
    for e in (-1, 1):
        back = e*(l/2-deep)
        for i in range(5):
            j = (i+1) % 5
            a, b, c, d = outer[i], outer[j], inner[j], inner[i]
            facing(m, [at(p[0], e*tip(p[1]), p[1]) for p in (a, b, c, d)], RIM, way(0, e))
            mid = ((c[0]+d[0])/2, (c[1]+d[1])/2)
            inward = way(-mid[0], 0, (z0+zr)/2-mid[1])
            facing(m, [at(d[0], e*tip(d[1]), d[1]), at(c[0], e*tip(c[1]), c[1]),
                       at(c[0], back, c[1]), at(d[0], back, d[1])], TIMBER, inward)
        facing(m, [at(u, back, z) for u, z in inner], TIMBER, way(0, e))

        # Two rows of rooms below the slatted attic.
        top = ze-.5 if big else ze-.25
        low = z0+rim+.12
        span = w-2*lean-2*rim-.5
        rows = 2 if big else 1
        step, tall = span/bays, (top-low)/rows
        for r in range(rows):
            for b in range(bays):
                u = -span/2+(b+.5)*step
                key = (seed*7+b*5+r*3+(e > 0)*4) % 11
                if key == 1:
                    continue  # a solid timber leaf in the glazing
                tint = LIT if key in (4, 9) else PANE
                a, c = step*.43, low+r*tall
                facing(m, [at(u-a, back+e*.07, c), at(u+a, back+e*.07, c),
                           at(u+a, back+e*.07, c+tall-.16), at(u-a, back+e*.07, c+tall-.16)],
                       tint, way(0, e))
        if m.detail:
            n = 15 if big else 7
            for i in range(1, n):
                u = -h+rim+(w-2*rim)*i/n
                roof = zr-rim*1.2-(abs(u)/(h-rim))*(zr-ze-rim*.95)
                facing(m, [at(u-.09, back+e*.2, top+.1), at(u+.09, back+e*.2, top+.1),
                           at(u+.09, back+e*.2, roof), at(u-.09, back+e*.2, roof)],
                       SLAT, way(0, e))
            facing(m, [at(-span/2, back+e*.24, top-.1), at(span/2, back+e*.24, top-.1),
                       at(span/2, back+e*.24, top+.14), at(-span/2, back+e*.24, top+.14)],
                   RIM, way(0, e))
    if m.detail:
        for s in (-1, 1):       # ridge flashing and narrow roof lights
            for v in ((-.22, .2) if not big else (-.28,)):
                a, b = .34*h, .56*h
                za, zb = (zr-(zr-ze)*q/h+.06 for q in (a, b))
                facing(m, [at(s*a, v*l-.3, za), at(s*b, v*l-.3, zb),
                           at(s*b, v*l+.3, zb), at(s*a, v*l+.3, za)], DARK, (0, 0, 1))
        m.beam(at(0, -tip(zr), zr), at(0, tip(zr), zr), .11, RIM, 4)
    return at


def storeys(m, ring, levels, depth, seed):
    """Deep white balcony bands in front of recessed dark rooms."""
    core = inset(ring, depth)
    m.prism(core, 0, levels[-1], DARK, cap=False)
    for z in levels:
        last = z == levels[-1]
        m.prism(ring, z-.55, z+(.25 if last else .75), WHITE, SHADE, bottom=True)
    for j, wall in enumerate(m.walls(core)):
        n = max(1, round(wall.length/4.1))
        for f, z in enumerate([0]+levels[:-1]):
            top = levels[f]-.55
            base = z+(.8 if f else .15)
            for i in range(n):
                s = wall.length*(i+.5)/n
                key = (seed+j*7+i*5+f*11+i*f) % 13
                if key in (2, 7):
                    wall.panel(s, base, wall.length/n*.72, top-base-.2, LIT, .06)
                elif m.detail:
                    wall.panel(s, base, wall.length/n*.8, top-base-.12,
                               TIMBER if key in (4, 10) else PANE, .06)
    posts = inset(ring, .7)
    for wall in m.walls(posts):
        n = max(1, round(wall.length/(8.2 if m.detail else 16)))
        for i in range(n):
            px, py = wall.xy(wall.length*i/n)
            m.box(px, py, 0, .62, .62, levels[-1]-.5, WHITE, wall.angle, top=False, bottom=False)
    if m.detail:
        for z in levels[:-1]:
            for p, q in zip(ring, ring[1:]+ring[:1]):
                m.wire((*p, z+1.12), (*q, z+1.12), .045, STEEL)


def north_block(m):
    storeys(m, NORTH_BASE, [4.9, 9.1, 13.2], 2.1, 3)
    for i, spec in enumerate(NORTH):
        gable(m, spec, i+2, 6 if spec[2] > 16 else 5, grounded=i == 0)

    # The western block meets the ground behind a flush facade.
    x, y, w, l, turn = NORTH[0][:5]
    a = radians(turn)
    m.box(x, y, 0, w-.5, l-2.2, 13.25, WHITE, a, top=False, bottom=False)
    for wall in m.walls(rectangle(x, y, w-.5, l-2.2, a)):
        n = round(wall.length/3.2)
        for f, z in enumerate((.7, 5.4, 9.6)):
            for i in range(n):
                key = (i*5+f*8+round(wall.length)) % 13
                if m.detail or key in (3, 9):
                    tint = LIT if key in (3, 9) else TIMBER if key in (1, 6, 10) else PANE
                    wall.panel(wall.length*(i+.5)/n, z, wall.length/n*.84, 2.9, tint, .09)

    # Flat-topped lift and stair tower between the two western gables.
    m.box(-29.2, 2.4, 0, 10.2, 17.5, 21.6, WHITE, a, top=SHADE, bottom=False)
    for j, wall in enumerate(m.walls(rectangle(-29.2, 2.4, 10.2, 17.5, a))):
        if j in (0, 2):
            wall.panel(wall.length/2, 1, wall.length*.8, 19.4, curtain("527889"), .1)
            if m.detail:
                for f in range(1, 6):
                    wall.box(wall.length/2, 1+f*3.4, wall.length*.82, .16, .2, STEEL, .16)
                for i in range(1, 4):
                    wall.box(wall.length*(.1+.2*i), 1, .13, .16, 19.4, STEEL, .16)
        else:
            wall.panel(wall.length*.72, 5.2, wall.length*.42, 14.8, TIMBER, .1)
            if m.detail:
                for i in range(10):
                    wall.panel(wall.length*(.53+.042*i), 5.2, .14, 14.8, SLAT, .16)
    m.box(-30, 4.2, 21.6, 5.2, 6.4, 1.7, SHADE, a, bottom=False)
    m.box(-27.6, -2.6, 21.6, 3.2, 3, 1.1, STEEL, a, bottom=False)
    if m.detail:
        m.edge(rectangle(-29.2, 2.4, 9.8, 17.1, a), 22.5, .06, STEEL, 3)

    # Folded roof and glazed hall joining the two middle gables.
    hall = [(-1.5, -4), (17.5, 0), (15, 13.5), (-4, 10)]
    m.prism(hall, 13.4, 19.3, curtain("4d7080"), cap=False)
    eave = [(-2.6, -6, 22.2), (18.2, -1.2, 19.9), (15.6, 15, 22.2), (-5.4, 11.2, 19.9)]
    under = [(p[0], p[1], p[2]-.7) for p in eave]
    for tri in ((0, 1, 2), (0, 2, 3)):
        facing(m, [eave[i] for i in tri], ROOF, (0, 0, 1))
        facing(m, [under[i] for i in tri], TIMBER, (0, 0, -1))
    for i in range(4):
        j = (i+1) % 4
        p, q = eave[i], eave[j]
        facing(m, [p, q, under[j], under[i]], RIM, (q[1]-p[1], p[0]-q[0], 0))
    for p, q in zip(hall, under):   # close the wedge under the raised corners
        m.beam((*p, 13.4), (p[0], p[1], q[2]), .2, WHITE, 4)

    # Timber hall linking the eastern pair, then the solid eastern flank.
    m.prism([(28, 0), (42, 5), (37.5, 16.5), (25, 13)], 13.4, 17.9, TIMBER, SHADE)
    if m.detail:
        for wall in (m.wall((37.5, 16.5), (25, 13)), m.wall((28, 0), (42, 5))):
            wall.row(16, 13.6, 4.1, .17, SLAT)
    flank = m.wall((61.3, 6.3), (48.2, 28.2))
    flank.box(flank.length/2, 4.7, flank.length+1, 3.2, 10, WHITE, -1.1)
    flank.panel(flank.length*.3, 6.2, 8.2, 2.3, PANE, .56)
    flank.box(flank.length-1.6, 5, 5.4, 4.6, 8.4, TIMBER, -1.3)
    if m.detail:
        for i in range(14):
            flank.panel(flank.length-4.1+i*.385, 5.1, .16, 8.2, SLAT, 1.07)
        for z in (5.7, 9.7):
            flank.panel(flank.length-1.6, z, 3.4, 2.7, DARK, 1.04)

    # Drop-off canopy in the recess on the field side.
    m.box(5.5, 17.6, 4.1, 16, 5.6, .34, STEEL, a)
    m.light(5.5, 17.6, .3, 7, "ffd09a")


def south_block(m):
    storeys(m, SOUTH_BASE, [4.6, 8.9], 1.7, 8)
    for i, spec in enumerate(SOUTH):
        at = gable(m, spec, i+5, 3)
        half, end = spec[2]/2-.9, spec[3]/2
        for s in (-1, 1):       # inclined stilts below the street-facing mouths
            m.beam(at(s*half*.45, -end+2.4, 0), at(s*half, -end+1, 9.25), .17, WHITE,
                   6 if m.detail else 3)
        px, py, _ = at(0, -end+1, 0)
        m.light(px, py, .3, 4.5, "ffce92")
    # Planted terraces between the smaller roofs.
    for x, y, w, d in ((-30, -33.5, 3.2, 8), (-14.6, -31, 4, 8), (2.5, -28.5, 5.5, 8), (21, -25, 5, 7)):
        m.box(x, y, 9.1, w, d, .75, GREEN, bottom=False)


def street(m):
    """Curved decks, the round stair and the open lattice over the inner street."""
    decks = [(34, -18), (41, -16.2), (46.5, -11.5), (50, -5), (51, 1), (45, 1), (41.5, -6), (35, -11.5)]
    for z in (4.6, 8.9):
        m.prism(decks, z-.5, z+.8, WHITE, SHADE, bottom=True)
    m.box(38.5, -9.5, 9.7, 3, 5, .8, GREEN, .7, bottom=False)

    x, y = STAIR
    n = 20 if m.detail else 10
    m.column(x, y, 0, 3.1, 16.6, DARK, 12 if m.detail else 8, cap=False)
    for i in range(n):
        t = 2*pi*i/n
        m.box(x+3.65*cos(t), y+3.65*sin(t), .3, .34, .3 if m.detail else 1.15, 16.4, TIMBER, t,
              top=False, bottom=False)
    m.column(x, y, 16.6, 4.35, .75, WHITE, 20 if m.detail else 12)
    m.cap([(x+4.35*cos(-2*pi*i/12), y+4.35*sin(-2*pi*i/12)) for i in range(12)], 16.6, SHADE)
    if m.detail:
        for i in range(40):     # white flights climbing behind the slats
            a, b = 2*pi*i/10, 2*pi*(i+1)/10
            m.beam((x+3.25*cos(a), y+3.25*sin(a), .4+i*.4),
                   (x+3.25*cos(b), y+3.25*sin(b), .8+i*.4), .16, WHITE, 3)
    m.light(x, y, 8, 7, "ffc27c")

    # Lattice panels on a strip between the two rows.
    def over(s, t):
        south, north = (-31+s*70, -25+s*11), (-31+s*78, -15+s*14)
        return (*(p+(q-p)*t for p, q in zip(south, north)), 12.7)
    count = 26 if m.detail else 9
    for i in range(count):
        a, b = i/count, (i+1)/count
        m.wire(over(a, 0), over(b, 1), .13, STEEL)
        m.wire(over(b, 0), over(a, 1), .13, STEEL)
    for t in (0, 1):
        m.beam(over(0, t), over(1, t), .2, STEEL, 4)
    for s in (0, .25, .5, .75, 1):
        m.beam((*over(s, 0)[:2], 8.9), over(s, 0), .16, WHITE, 4)
        m.light(*over(s, .5)[:2], .3, 8, "ffcb8c")


def build(m):
    m.prism(LOT, 0, .14, pavers("b9b0a4"))
    north_block(m)
    south_block(m)
    street(m)
