"""Infinity at Brickell, 60 SW 13th Street, Miami.

Local frame: +Y runs up the long side of the block toward SW 13th Street.
Levels and outlines come from the federal laser survey, less a .5 m grade offset.
"""
from math import hypot
from art import glass, metal, pavers, turf, warm, water

PLACE = dict(name="Infinity at Brickell", at=[-80.194355081, 25.761069962],
             group="building", angle=1.97, view=[0, 0, 88, 17.45, 60, 128], detail=52,
             anchor=[0, 28, 183],
             replace=[[(-20.1, -41.8), (22.6, -41.8), (22.6, 28), (20.5, 40.9), (-20.1, 40.9)]],
             lot=dict(ground=[-20.6, -42.3, 23.1, 41.5], surface="plaza"))

WHITE = "e9ebe8"
BAND = "f1f2ef"
SOFFIT = "c3cacd"
NAVY = "2c4157"
DEEP = "213247"
PANE = glass("42657d")
SHOP = glass("2e4450")
SLOT = glass("27343e")
LOUVER = "bcc3c4"
MULLION = "8398a5"
ROOF = "d5d2c8"
DECK = pavers("d3c5ac")
STEEL = metal("98a2a6")
LAMP = warm("90806a")

POOL_DECK = 43.4
FIRST, STOREY = 46.7, 3.045    # balcony slab tops, 42 of them to the main roof
LOWER_TOP, UPPER_TOP = 37, 41


def level(k):
    return FIRST+k*STOREY


# The round north end, counterclockwise from the east face, and the south prow.
NOSE = [(4.3, 21.9), (6.6, 25.8), (7.4, 30), (6.7, 33.8), (4, 37), (-.2, 38.5), (-3.5, 37.9), (-6.5, 36.5)]
PROW = [(8.4, -39.3), (7.1, -33), (5.6, -28.5), (4.4, -24.5)]
SOUTH = [(-16.5, -34), (-7.8, -34), (-2, -35.8), (3, -37.6)]
CURVE = [(-16.5, -8.5), (-12, -8.3), (-7.5, -7.3), (-4, -5.4), (0, -2.8), (4.3, 1.7)]
NW = [(-7.1, 38.1), (-16.5, 38.2)]
# The crown is a teardrop: plan points with the surveyed height of the rim.
CROWN = [(-17.3, 27.9, 176.7), (-13, 24.8, 176.8), (-8, 21.2, 177), (-5.5, 19.6, 177.3), (-2.6, 18.8, 177.7),
         (1, 19.5, 178.6), (4, 21.9, 179.6), (6.6, 25.8, 180.7), (7.4, 30, 181.6), (6.7, 33.8, 182.2),
         (4, 37, 182.3), (-.2, 38.5, 181.7), (-3.5, 37.9, 181.1), (-6.5, 36.5, 180.3), (-11, 32.9, 178.8)]
PODIUM = [(-20.1, -41.8), (20.4, -41.8), (20.4, -38.5), (22.6, -38.5), (22.6, -23.6), (19.8, -23.6),
          (19.8, -15), (22.6, -14.5), (22.6, -6.6), (19.8, -6), (19.8, 18), (22.6, 19.5), (22.6, 28),
          (20.4, 34.5), (20.4, 40.9), (14.8, 40.9), (11.3, 40.4), (6.7, 38.8), (2.9, 40.3), (-.2, 41),
          (-4.1, 40.3), (-6.8, 39), (-7, 40.9), (-20.1, 40.9), (-20.1, 10.6), (-17.6, 10.6),
          (-17.6, 2.7), (-20.1, 2.7)]


def smooth(points, steps):
    """Pass a gentle curve through open points of any dimension."""
    if steps == 1:
        return list(points)
    out = []
    for i in range(len(points)-1):
        p0, p1, p2, p3 = (points[max(0, min(len(points)-1, i+j))] for j in (-1, 0, 1, 2))
        for s in range(steps):
            t = s/steps
            out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
                             for a, b, c, d in zip(p0, p1, p2, p3)))
    return out+[tuple(points[-1])]


def inset(ring, d):
    """Move every side of a counterclockwise ring inward by d."""
    out = []
    n = len(ring)
    for i in range(n):
        a, b, c = ring[i-1], ring[i], ring[(i+1) % n]
        ux, uy = b[0]-a[0], b[1]-a[1]
        vx, vy = c[0]-b[0], c[1]-b[1]
        p, q = hypot(ux, uy), hypot(vx, vy)
        n1, n2 = (-uy/p, ux/p), (-vy/q, vx/q)
        k = d/max(.3, 1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((b[0]+k*(n1[0]+n2[0]), b[1]+k*(n1[1]+n2[1])))
    return out


def ribbon(m, path, z, top, tint, thick=.3, rim=True):
    """A thin upright wall along an open path. The outside lies to the right."""
    tops = [p[2] if len(p) > 2 else top for p in path]
    inner = []
    for i, p in enumerate(path):
        a, b = path[max(0, i-1)], path[min(len(path)-1, i+1)]
        length = hypot(b[0]-a[0], b[1]-a[1])
        inner.append((p[0]-(b[1]-a[1])/length*thick, p[1]+(b[0]-a[0])/length*thick))
    for i in range(len(path)-1):
        a, b, c, d = path[i][:2], path[i+1][:2], inner[i+1], inner[i]
        s, t = tops[i], tops[i+1]
        m.quad((*a, z), (*b, z), (*b, t), (*a, s), tint)
        if rim:
            m.quad((*c, z), (*d, z), (*d, s), (*c, t), tint)
            m.quad((*a, s), (*b, t), (*c, t), (*d, s), tint)


def occupied(face, bay, k):
    """The same scattered homes are lit at both scales."""
    return (face*37+bay*17+k*29+(face+bay)*k*5) % 41 in (3, 11, 24, 30)


def wall_bays(m, ring, low, high, base):
    """Navy piers between glass bays, with a few rooms lit on each floor.

    The ring is the plain one at both scales, so the same rooms stay lit.
    """
    for i, w in enumerate(m.walls(ring)):
        if w.length < 2.1:
            continue
        n = max(1, round(w.length/3.7))
        step = w.length/n
        east = w.b[1]-w.a[1] > 9
        if m.detail and w.length > 6:
            for j in range(n+1):
                w.box(j*step, base, .42 if j % 3 else 1.05, 1.15 if east else .5, level(high)-base-.3,
                      NAVY, .1, top=False)
        for k in range(low, high):
            for j in range(n):
                if occupied(i, j, k):
                    w.panel((j+.5)*step, level(k)+.2, step-1.35, 2.25, LAMP, .34 if w.length < 6 else .06)


def balcony(m, x0, x1, y0, y1, z):
    if m.detail:
        m.box((x0+x1)/2, (y0+y1)/2, z-.32, x1-x0, y1-y0, 1.15, BAND, top=SOFFIT)
        return
    low, top = z-.32, z+.83
    m.quad((x0, y0, top), (x1, y0, top), (x1, y1, top), (x0, y1, top), SOFFIT)
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    side = (2 if y0 > 30 else 0) if x1-x0 > 4 else (3 if x0 < 0 else 1)
    a, b = ring[side], ring[(side+1) % 4]
    m.quad((*a, low), (*b, low), (*b, top), (*a, top), BAND)


def terrace_band(m, ring, rounded, z, raised, roof):
    """A continuous slab, with a white upstand around the curved ends."""
    top = {p: z+.62 if raised and p in rounded else z for p in ring}
    for a, b in zip(ring, ring[1:]+ring[:1]):
        h = min(top[a], top[b])
        m.quad((*a, z-.42), (*b, z-.42), (*b, h), (*a, h), BAND)
    m.cap(ring, z, roof)


def tower(m):
    steps = 2 if m.detail else 1
    nose, prow = smooth(NOSE, steps), smooth(PROW, steps)
    lower = SOUTH+prow+nose+NW
    upper = CURVE+nose+NW
    body, cap = inset(lower, 1.35), inset(upper, 1.35)
    m.prism(body, POOL_DECK, level(LOWER_TOP)-.1, PANE, cap=False)
    m.prism(cap, level(LOWER_TOP)-.1, level(UPPER_TOP)-.1, PANE, cap=False)
    wall_bays(m, inset(SOUTH+PROW+NOSE+NW, 1.35), 0, LOWER_TOP, POOL_DECK)
    wall_bays(m, inset(CURVE+NOSE+NW, 1.35), LOWER_TOP, UPPER_TOP, level(LOWER_TOP))

    if m.detail:                         # slim frames, continuous behind the slabs
        for ring, z, top in ((body, POOL_DECK, level(LOWER_TOP)), (cap, level(LOWER_TOP), level(UPPER_TOP))):
            for w in m.walls(ring):
                n = max(1, round(w.length/3.7)) if w.length > 6 else max(1, round(w.length/1.9))
                for j in range(n):
                    w.panel((j+.5)*w.length/n, z, .13, top-z-.2, MULLION, .09)

    for k in range(UPPER_TOP+1):
        z = level(k)
        ring = lower if k <= LOWER_TOP else upper
        # Upstairs, continuous terraces alternate with short projecting ones.
        if k < 14 or k % 2 or k in (LOWER_TOP, UPPER_TOP):
            roof = ROOF if k >= LOWER_TOP else SOFFIT
            if not m.detail:
                terrace_band(m, ring, nose+(prow if k < LOWER_TOP else []), z, k < UPPER_TOP, roof)
                continue
            m.prism(ring, z-.42, z, BAND, cap=roof, bottom=True)
            if k < UPPER_TOP:
                ribbon(m, nose, z, z+.62, BAND, .2)
                if k <= LOWER_TOP-1:
                    ribbon(m, prow, z, z+.62, BAND, .2)
            continue
        west = [(23, 33), (11.2, 15.7), (-2.3, 2.2)]
        if k < LOWER_TOP:
            west += [(-19.7, -10), (-27.7, -23.7), (-34, -31.4)]
        if k in (22, 24, 26):
            west = [(11.2, 38), (-34, 2.2)]
        for a, b in west:
            balcony(m, -16.5, -15.1, a, b, z)
        balcony(m, -15, -8, 36.8, 38.2, z)
        balcony(m, -6.4, 0, 36.6, 38.2, z)
        if k < LOWER_TOP:
            balcony(m, -16.5, -7.8, -34, -32.6, z)
            for a, b in ((-18.5, -12.2), (-8, -3.7), (5.5, 11)):
                balcony(m, 2.9, 4.4, a, b, z)
        else:
            balcony(m, 2.9, 4.4, 5.5, 11, z)


def core(m):
    """The navy elevator shaft reaches the ground on the west side."""
    m.box(-8, 6.8, 0, 20, 9.2, 176.2, NAVY, top=ROOF, bottom=False)
    for x, y, w, d in ((-17.8, 6.8, .4, 9.2), (1.8, 6.8, .4, 9.2), (-8, 11.2, 19.2, .4), (-8, 2.4, 19.2, .4)):
        m.box(x, y, 176.2, w, d, 1.3, NAVY, bottom=False)
    face = m.wall((-18, 11.4), (-18, 2.2))
    face.panel(4.6, 8, 1.15, 164, BAND, .05)
    for k in range(-12, UPPER_TOP):
        lit = k % 9 == 4
        if m.detail or lit:
            face.panel(4.6, level(k)+.45, .8, 1.85, LAMP if lit else SLOT, .1)
    if m.detail:
        m.box(-13, 7.5, 176.2, 5, 3.4, 1.7, STEEL)
        m.box(-3.5, 7.2, 176.2, 3.2, 2.6, 1.2, "bfc3c1")


def crown(m):
    steps = 2 if m.detail else 1
    loop = [p for p in CROWN]
    rim = loop[:4]+smooth(loop[3:13], steps)[1:]+loop[13:]+loop[:1]
    low = level(UPPER_TOP)-.35
    ribbon(m, rim, low, 0, WHITE, .42)
    # The southwest half has a high roof. Cooling plant sits in the open well beyond it.
    half = [(-16.3, 27.9), (-13, 25.4), (-8, 21.8), (-5.3, 20.1), (-2.5, 19.3), (.9, 20), (3.3, 22), (-6.4, 35.9)]
    m.prism(half, low, 175.4, WHITE, cap=ROOF)
    for x, y in ((-1.1, 33.4), (2.9, 29)):
        m.box(x, y, 171.6, 4.7, 4.4, 7.2, STEEL, -.84, bottom=False)
        m.column(x, y, 178.8, 1.62, .2, metal("6c7679"), 12 if m.detail else 6)
        if m.detail:
            m.column(x, y, 179, .45, .16, STEEL, 6)
            for a in (0, 1.05, 2.09):
                m.box(x, y, 179.01, 2.9, .24, .06, BAND, a, bottom=False)
    # The point of the teardrop runs down the west face as a white blade.
    m.box(-16.75, 28, 128, 1.3, 1.7, 48.6, WHITE)
    # Grille under the tall side of the rim.
    for w in m.walls([p[:2] for p in rim[:-1]]):
        x, y = w.xy(w.length/2)
        if x > -1 and y > 29:
            w.panel(w.length/2, 172.9, w.length-.06, 1.35, SLOT, .05)


def roofs(m):
    main, south = level(UPPER_TOP), level(LOWER_TOP)
    m.box(-4.8, 15.4, main, 4.4, 8, 175.5-main, WHITE, top=ROOF, bottom=False)
    m.box(-6, -18, south, 3, 24, 165.4-south, WHITE, top=ROOF, bottom=False)
    m.box(2.6, -16.5, south, 3.4, 13, 163.4-south, WHITE, top="b9c8d2", bottom=False)
    m.box(-.3, -21, south, 7.6, 4.6, 163.5-south, WHITE, top=ROOF, bottom=False)
    m.box(.2, -26.8, south, 8.4, 6.8, 166.6-south, WHITE, top=ROOF, bottom=False)
    m.box(-14.6, -28.4, south, 3.4, 11, 3.1, PANE, top="c4d3dc", bottom=False)
    # Curved parapet over the south prow.
    sweep = [(-1.7, -14.2, 168.2), (1.5, -19.5, 168.7), (4, -24.5, 169.1), (5.6, -28.5, 169.3),
             (7.1, -33, 169.6), (8.4, -39.3, 170)]
    edge = smooth(sweep, 2 if m.detail else 1)[::-1]
    front = [(-8, -30.3, 168.9), (-7.8, -34, 169.1), (-2, -35.8, 169.3), (3, -37.6, 169.7), (8.4, -39.3, 170)]
    ribbon(m, front, south+2.7, 0, WHITE, .4)
    ribbon(m, edge, south+2.7, 0, WHITE, .4)
    ribbon(m, [(-7.3, -33.2), (-1.8, -34.9), (3, -36.6), (7.5, -38.2)], south, south+2.7, PANE, .2)
    ribbon(m, [(7.5, -38.2), (6.4, -33), (4.9, -28.5), (3.4, -24.5), (.9, -19.5), (-2.2, -14.2)],
           south, south+2.7, PANE, .2)
    ribbon(m, [(-4.6, -33.6), (-1, -33), (3, -31.7), (6, -30)], south, 168.5, WHITE, .3)
    if m.detail:
        for x, y, w, d in ((-12, 34, 3, 2), (-12, 16, 2.4, 3.2), (-11, -3.5, 3.4, 2), (0, 0, 2, 2)):
            m.box(x, y, main, w, d, 1.1, STEEL, bottom=False)
        for y in (-13, -16, -19, -22):
            m.box(-10, y, south, 1.9, .7, .45, BAND, bottom=False)
        m.box(-11.5, -10.4, south, 7, 1, .9, turf("66784d"), bottom=False)


def podium(m):
    m.prism(PODIUM, -.5, POOL_DECK, WHITE, cap=DECK)
    pitch = 3.017
    rows = [7.35+pitch*r for r in range(12)]
    sides = m.walls(PODIUM)

    def bands(w, a, b, posts=(), tint=SLOT):
        """Open bays: a dark slot on each floor behind bold navy posts."""
        for r, z in enumerate(rows):
            w.panel((a+b)/2, z+.95, b-a, 1.75, tint, .05)
            if m.detail:
                w.box((a+b)/2, z-.2, b-a+.3, .5, .3, BAND, .18)
            if (r*5+int(abs(w.a[0])*3+abs(w.a[1]))+len(posts)) % 7 == 1:
                w.panel(a+(b-a)*(.25+(r*3 % 6)/10), z+1.05, min(1.9, (b-a)*.4), 1.5, LAMP, .1)
        for s in posts:
            w.box(s, 0, .95, .9, POOL_DECK+.6, DEEP, .2)

    def grid(w, a, b, columns, louvers=()):
        """Small square openings in pale masonry, with grilles between."""
        for j, s in enumerate(columns):
            if not m.detail:
                w.panel(s, rows[0]+.6, .75, 35, SLOT, .05)
                continue
            for z in rows:
                w.panel(s, z+.8, 1.15, 1.6, SLOT, .05)
        if m.detail:
            for s, width in louvers:
                for z in rows:
                    w.panel(s, z+.6, width, 1.9, LOUVER, .05)

    south, north_west, west_north, west_south = sides[0], sides[22], sides[23], sides[27]
    bands(south, .3, 10.2, (3.6, 10.4))
    grid(south, 11, 38, (12.8, 17.2, 19.4, 23.8, 26, 34.8), ((15, 2.6), (21.6, 2.6), (28.6, 3), (32, 3)))
    bands(north_west, .4, 12.7, (3.4, 9.6))
    bands(west_north, .4, 8.6, (4.4, 9.2))
    grid(west_north, 10, 30, (12, 14.4, 18.4, 20.8, 24.8, 27.2), ((16.4, 2.2), (22.8, 2.2)))
    grid(west_south, 0, 26, (3, 5.4, 9.4, 11.8, 15.8, 18.2, 22), ((7.4, 2.2), (13.8, 2.2)))
    bands(west_south, 27.6, 44.2, (26.6, 33.6, 40.6))
    for i in range(14, 22):              # sweeping bay beneath the round tower end
        w = sides[i]
        if w.length > 1.5:
            bands(w, .03, w.length-.03)
    for i in (3, 5, 7, 9, 11):           # quiet party side facing the adjoining tower
        w = sides[i]
        grid(w, 0, w.length, [w.length*t for t in ((.3, .7) if w.length < 10 else (.15, .27, .73, .85))],
             ((w.length/2, w.length*.2),))
    # Street level glazing on both frontages.
    for w, a, b in ((south, 11.5, 38.5), (north_west, .8, 12.3), (sides[14], .3, 5.3), (sides[15], .2, 3.4),
                    *((sides[i], .1, sides[i].length-.1) for i in range(16, 21))):
        w.panel((a+b)/2, .3, b-a, 5.2, SHOP, .06)
        n = max(1, round((b-a)/4.4))
        for j in range(n):
            s = a+(b-a)*(j+.5)/n
            if j % 3 == 1:
                w.panel(s, .5, 2.6, 3.2, LAMP, .1)
            if m.detail:
                w.box(a+(b-a)*j/n, .2, .4, .4, 5.4, BAND, .12)
    for x, y in ((-13, 42), (2, 41.8), (4, -42.6)):
        m.light(x, y, 3.4, 8, "ffd49a")


def terrace(m):
    for a, b in zip(PODIUM, PODIUM[1:]+PODIUM[:1]):
        w = m.wall(a, b)
        if w.length > 1.2:
            w.box(w.length/2, POOL_DECK, w.length, .3, 1.05, BAND, -.16)
    for x, y, w, d in ((21.1, 24.4, 2.6, 8.8), (21.1, -35, 2.6, 6.6)):
        m.box(x, y, POOL_DECK, w, d, 3.3, WHITE, top=ROOF, bottom=False)
    pool = [(9.3, -28), (15.6, -28), (16.4, -22), (16.8, -15), (16.3, -8), (15.4, -2.5), (14.6, 1), (8, 1)]
    m.prism(inset(pool, -.45), POOL_DECK, POOL_DECK+.14, BAND)
    m.cap(pool, POOL_DECK+.2, water("4fb9cb"))
    m.column(-15.7, -36.2, POOL_DECK, 1.35, .4, BAND, 12 if m.detail else 6)
    m.column(-15.7, -36.2, POOL_DECK+.4, 1.05, .04, water("4fb9cb"), 12 if m.detail else 6)
    for x, y, h in ((13.8, 35.5, 5), (14.2, 29.8, 5.4), (14.8, 23.4, 6), (15, 18.6, 6.2), (15.2, 12.2, 6),
                    (19, 2.4, 7.3), (18.7, -5.2, 7), (18.7, -16, 7.6), (18.6, -23, 6.2), (18.6, -31.6, 7)):
        m.tree(x, y, POOL_DECK, h, "palm")
    if m.detail:
        m.box(10.5, 25, POOL_DECK, 1.6, 17, .8, turf("5f7a4c"), bottom=False)
        for y in (-25, -21, -17, -13, -9):
            m.box(18.2, y, POOL_DECK, 1.9, .7, .4, BAND, bottom=False)
        for y in (-22.5, -16, -9.5, 14, 20, 26, 32):   # frames over the west ledge
            m.box(-18.3, y, POOL_DECK+.5, 3.2, .35, .45, BAND)
    for x, y in ((12, 28), (12, 14), (12, -33), (-12, -38)):
        m.light(x, y, POOL_DECK+2.2, 7, "ffcf94")
    m.light(12.6, -13, POOL_DECK+1, 9, "8fe6ee")


def build(m):
    podium(m)
    terrace(m)
    tower(m)
    core(m)
    roofs(m)
    crown(m)
