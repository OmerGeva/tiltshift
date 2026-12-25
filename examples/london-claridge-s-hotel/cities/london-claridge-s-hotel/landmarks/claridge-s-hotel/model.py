"""Claridge's, Mayfair. Brook Street is on -Y, Davies Street on +X, Brook's Mews on +Y.

Original massing. The block corner, street bearing and depth come from the
cited survey. Storey heights, bay widths and roof steps are estimates.
"""
from math import cos, sin, pi
from art import brick, ashlar, glass, warm, metal, shingle, leaf, water, lit, circle

PLACE = dict(
    name="Claridge's",
    at=[-0.1475486, 51.5125288],
    angle=198.385,
    group="attraction",
    view=[6, -2, 15, 18.15, 60, 122],
    replace=[[(-37.5, -24.05), (37.5, -24.05), (37.5, 24.05), (-37.5, 24.05)]],
    lot=dict(ground=[-37.7, -27.0, 40.2, 24.7], surface="plaza"),
)

BRICK = brick("c4684a")
BAND = "ae5840"
BROWN = brick("9c6249")
STONE = ashlar("d8cfbd")
CREAM = "e4d9c4"
WHITE = "f1eee6"
SLATE = shingle("62636c")
LEAD = metal("8b9094")
IRON = "24282b"
POT = "bb6444"
ROOF = "a9a79e"
HEDGE = leaf("4d6b3c")
AWNING = "2c5a4b"

X0, X1, EAST = -14.5, 37.5, -37.5   # Victorian wing, then the 1930-31 wing
Y = 24.05
FLOORS = (7.2, 10.95, 14.7, 18.45)  # tall floors above ground and mezzanine
EAVE, DECK = 22.4, 32.3
TIERS = ((22.5, 3.15), (25.8, 3.05), (29.05, 2.95))


def inset(z):
    return .9 + (z-EAVE)/(DECK-EAVE)*5.4


def pane(*key):
    """The same occupied rooms at both detail levels."""
    n = 17
    for k in key:
        n = (n*31 + int(k*10) + 7) % 9973
    n = (n*n + 131*n) % 9973
    return warm("ddb27a" if n % 2 else "c9a579") if n % 100 < 24 else glass("4b5963")


def window(m, w, s, z, width, height, key, frame=WHITE, out=0.):
    w.panel(s, z, width, height, frame, out+.05) if m.detail else None
    w.panel(s, z+.1, width-.26, height-.22, pane(*key), out+.11)
    if m.detail:
        w.panel(s, z+.1, .1, height-.22, frame, out+.16)
        w.panel(s, z+height*.66, width-.26, .09, frame, out+.16)


def couple(m, w, s, d, z, width, height, keys, out=0.):
    """Two sashes. The overview joins them when both rooms are dark."""
    tints = [pane(*k) for k in keys]
    if not m.detail and tints[0] == tints[1] == glass("4b5963"):
        w.panel(s, z+.1, 2*d+width-.3, height-.22, tints[0], out+.11)
        return
    for e, k in zip((-d, d), keys):
        window(m, w, s+e, z, width, height, k, out=out)


def balcony(m, path, z):
    """Iron rail along an open path of plan points, outward to the right."""
    legs = list(zip(path, path[1:]))
    if not m.detail and len(legs) == 3:
        legs = legs[1:2]
    for a, b in legs:
        w = m.wall(a, b)
        n = w.length
        if not m.detail:
            w.panel(n/2, z-.1, n, .42, IRON, .02)
            continue
        w.panel(n/2, z-.18, n, .2, BAND, .02)
        for h, t in ((.08, .06), (.62, .05), (.96, .08)):
            w.panel(n/2, z+h, n, t, IRON, .02)
        k = max(2, round(n/.42))
        for i in range(k):
            w.panel(n*(i+.5)/k, z+.1, .065, .88, IRON, .025)


def canted(w, s, width, front, out):
    """Four plan points of a canted bay."""
    return [w.xy(s-width/2, 0), w.xy(s-front/2, out), w.xy(s+front/2, out), w.xy(s+width/2, 0)]


def bay(m, w, s, top, tag, width=3.9, front=2.3, out=1.05, floors=FLOORS):
    pts = canted(w, s, width, front, out)
    ring = pts
    m.prism(ring, floors[0]-.25, top, BRICK, cap=LEAD, bottom=m.detail)
    faces = [m.wall(a, b) for a, b in zip(pts, pts[1:])]
    for f, z in enumerate(floors):
        if z+2.5 > top:
            continue
        window(m, faces[1], front/2, z+.15, 1.75, 2.75, (tag, s, f))
        for i in (0, 2):
            if not m.detail and pane(tag, s, f).kind == 66:
                continue
            window(m, faces[i], faces[i].length/2, z+.15, .78, 2.75, (tag, s, f))
        if m.detail:
            faces[1].box(front/2, z+2.98, front, .16, .2, BAND, .06)
        balcony(m, canted(w, s, width+.5, front+.5, out+.42), z)
    balcony(m, canted(w, s, width+.1, front+.1, out+.05), top)


def pair(m, w, s, floors, tag, gap=1.9, width=1.12):
    for f, z in enumerate(floors):
        couple(m, w, s, gap/2, z+.15, width, 2.7, [(tag, s, f)]*2)
        balcony(m, [w.xy(s-gap/2-.8, 0), w.xy(s-gap/2-.8, .42), w.xy(s+gap/2+.8, .42), w.xy(s+gap/2+.8, 0)][1:3], z)


def tower(m, x, y, top, faces, tag, floors):
    """Octagonal corner. `faces` are the sides with bowed stone windows."""
    ring = circle(x, y, 5.35, 8, pi/8)
    m.prism(ring, 0, top, BRICK, cap=ROOF)
    for z in (6.75, 14.4, top-1.0, top-.3):
        r = circle(x, y, 5.35+.22, 8, pi/8)
        if m.detail or z == top-.3:
            m.prism(r, z, z+.28, BAND, bottom=True)
    # Side k runs from corner k to corner k+1.
    for k in range(8):
        a, b = ring[k], ring[(k+1) % 8]
        w = m.wall(a, b)
        if k in faces:
            for f, z in enumerate(floors):
                pts = canted(w, w.length/2, 3.3, 1.9, .55)
                m.prism(pts, z-.1, z+3.15, STONE if m.detail else CREAM, cap=BAND, bottom=m.detail)
                for i, (p, q) in enumerate(zip(pts, pts[1:])):
                    if not m.detail and i != 1 and pane(tag, k, f).kind == 66:
                        continue
                    v = m.wall(p, q)
                    window(m, v, v.length/2, z+.1, v.length*.84, 2.75, (tag, k, f), WHITE)
                balcony(m, canted(w, w.length/2, 3.9, 2.4, .95), z)
            window(m, w, w.length/2, 1.1, 1.8, 2.5, (tag, k, 9))
    return ring


def dormer(m, w, s, tier, tag):
    z, h = TIERS[tier]
    a, b = inset(z), inset(z+h)
    wide = (2.85, 2.65, 2.45)[tier]
    tint = BRICK if tier == 0 else WHITE
    # Cheeks are triangles that meet the slate exactly.
    l, q, up = s-wide/2, s+wide/2, z+h
    w.panel(s, z, wide, h, tint, -a)
    m.tri(w.pt(l, z, -a), w.pt(l, up, -a), w.pt(l, up, -b), tint)
    m.tri(w.pt(q, z, -a), w.pt(q, up, -b), w.pt(q, up, -a), tint)
    m.quad(w.pt(l, up, -a), w.pt(q, up, -a), w.pt(q, up, -b), w.pt(l, up, -b), LEAD)
    couple(m, w, s, .52, z+.25, .92, 2.15, [(tag, s, tier)]*2, out=-a)
    # Pedimented heads. The middle tier is triangular, the top tier curved.
    rise = (.0, .5, .42)[tier]
    if tier:
        n = 1 if not m.detail or tier == 1 else 3
        pts = [(s+wide/2*cos(pi*i/(n+1))*1.05, z+h+rise*sin(pi*i/(n+1))) for i in range(n+2)]
        for (p, u), (q, v) in zip(pts, pts[1:]):
            m.tri(w.pt(s, z+h-.02, -a+.06), w.pt(p, u, -a+.06), w.pt(q, v, -a+.06), WHITE)
            m.quad(w.pt(p, u, -a+.06), w.pt(p, u, -b), w.pt(q, v, -b), w.pt(q, v, -a+.06), LEAD)
    if m.detail:
        w.box(s, z+h-.28, wide+.22, .24, .24, BAND if tier == 0 else WHITE, -a)
    if tier < 2:
        q = -a+.02
        balcony(m, [w.xy(s-wide/2, -b), w.xy(s-wide/2, q), w.xy(s+wide/2, q), w.xy(s+wide/2, -b)], z+h+(rise if tier else 0))


def chimney(m, w, s, z=28.2, top=35.1, out=None):
    out = -inset(30.2) if out is None else out
    x, y = w.xy(s, out)
    m.box(x, y, z, 1.25, 2.5, top-z, BRICK, w.angle, bottom=False)
    if m.detail:
        m.box(x, y, top-.5, 1.5, 2.75, .28, BAND, w.angle)
        for i in range(5):
            m.column(*w.xy(s, out+(i-2)*.47), top, .17, .75, POT, 5)
    else:
        m.box(x, y, top, .34, 2.2, .75, POT, w.angle, bottom=False)


def flag(m, w, s, z, reach=2.4):
    tip = w.pt(s, z+1.5, reach)
    m.beam(w.pt(s, z, 0), tip, .05, WHITE, 4 if m.detail else 3)
    # Hanging cloth, seen from both sides. Plain fields and a simple cross.
    def cloth(t0, t1, d0, d1, tint, off):
        def p(t, d):
            x, y, h = w.pt(s+off, z+1.5*t-d, reach*t)
            return x, y, h
        q = [p(t0, d1), p(t1, d1), p(t1, d0), p(t0, d0)]
        m.quad(*(q if off > 0 else q[::-1]), tint)
    for side in (1, -1):
        cloth(.42, .98, .05, 1.95, "26406f", .03*side)
        if m.detail:
            cloth(.61, .79, .05, 1.95, WHITE, .05*side)
            cloth(.42, .98, .7, 1.3, WHITE, .05*side)
        cloth(.65, .75, .05, 1.95, "b8343a", .07*side)
        cloth(.42, .98, .85, 1.15, "b8343a", .07*side)


def base(m, w, stops, tag):
    """Ground and mezzanine openings on the rusticated base."""
    for i, s in enumerate(stops):
        window(m, w, s, 1.0, 1.15, 2.35, (tag, i, 1))
        window(m, w, s, 4.75, 1.05, 1.45, (tag, i, 2))


def cornice(m, w, z, h=.3, out=.18, tint=BAND, a=0, b=None):
    b = w.length if b is None else b
    if not m.detail:
        w.panel((a+b)/2, z, b-a, h, tint, out)
        m.quad(w.pt(a, z+h, out), w.pt(b, z+h, out), w.pt(b, z+h, 0), w.pt(a, z+h, 0), tint)
        return
    w.box((a+b)/2, z, b-a, out*2, h, tint)


def loggia(m, w, a, b):
    """Black iron canopy below the eaves, with its slim posts."""
    if m.detail:
        w.box((a+b)/2, 21.75, b-a, 1.5, .2, IRON, .75)
    else:
        m.quad(w.pt(a, 21.95, 1.5), w.pt(b, 21.95, 1.5), w.pt(b, 21.95, 0), w.pt(a, 21.95, 0), IRON)
    w.panel((a+b)/2, 21.35, b-a, .42, IRON, 1.5)
    if m.detail:
        n = round((b-a)/2.12)
        for i in range(n+1):
            x, y = w.xy(a+(b-a)*i/n, 1.42)
            m.box(x, y, 18.45, .09, .09, 3.1, IRON, w.angle, bottom=False)


def arch_bay(m, w, s, tag, width=2.5):
    w.arch(s, 11.1, width+.6, 7.7, BAND, .06, 10 if m.detail else 5)
    w.arch(s, 11.1, width, 7.3, "6d3427", .12, 10 if m.detail else 5)
    for f, z in enumerate(FLOORS[1:3]):
        window(m, w, s, z+.15, 1.6, 2.6, (tag, s, f), out=.12)
        balcony(m, [w.xy(s-width/2, .45), w.xy(s+width/2, .45)], z)
    window(m, w, s, FLOORS[0]+.15, 1.6, 2.7, (tag, s, 7))


def victorian(m):
    # The octagons form the west corners, so the main walls stop inside them.
    body = [(X0, -Y), (X1-5, -Y), (X1, -Y+5), (X1, Y-5), (X1-5, Y), (X0, Y)]
    m.prism(body, 0, EAVE, BRICK, cap=ROOF)
    low = [(X0, -Y+.9), (X1-.9-2, -Y+.9), (X1-.9, -Y+.9+2), (X1-.9, Y-.9), (X0, Y-.9)]
    high = [(X0, -Y+6.3), (X1-6.3-1, -Y+6.3), (X1-6.3, -Y+6.3+1), (X1-6.3, Y-6.3), (X0, Y-6.3)]
    m.prism(low, EAVE, DECK, SLATE, cap=ROOF, roof=high)
    north = m.wall((X0, -Y), (X1, -Y))
    west = m.wall((X1, -Y), (X1, Y))
    south = m.wall((X1, Y), (X0, Y))

    # Corner towers. The mews corner carries two more brick floors.
    cx, cy = X1-4.15, -Y+4.15
    tower(m, cx, cy, 23.1, (5, 7), 1, FLOORS)
    balcony(m, (lambda r: r+r[:1])(circle(cx, cy, 5.2, 8, pi/8)), 23.1)
    for r, z0, z1, tint, tag in ((4.15, 23.1, 26.2, BRICK, 2), (3.75, 26.2, 29.7, WHITE, 3)):
        ring = circle(cx, cy, r, 8, pi/8)
        m.prism(ring, z0, z1, tint, cap=LEAD)
        for k in (4, 5, 6, 7, 0):
            w = m.wall(ring[k], ring[(k+1) % 8])
            window(m, w, w.length/2, z0+.35, 1.75, 2.3, (tag, k))
        if m.detail or r < 4:
            m.prism(circle(cx, cy, r+.22, 8, pi/8), z1-.32, z1, BAND if r > 4 else WHITE, bottom=True)
    m.column(cx, cy, 29.7, 3.95, .75, LEAD, 8, upper=1.6, phase=pi/8)
    tower(m, X1-4.15, Y-4.15, 29.6, (7, 1), 4, FLOORS+(22.2, 25.75))
    m.prism(circle(X1-4.15, Y-4.15, 5.0, 8, pi/8), 29.6, 30.3, HEDGE)

    # Brook Street
    base(m, north, (2.8, 6.4, 8.6, 11.5, 29.4, 31.9, 34.4, 36.7, 39.6), 10)
    bay(m, north, 2.8, 22.2, 11, floors=FLOORS)
    for s in (7.8, 29.8, 39.6):
        bay(m, north, s, 18.3, 11)
    for s in (11.9, 34.7):
        pair(m, north, s, FLOORS[:3], 12, gap=1.7 if s < 20 else 2.3)
    for s in (7.8, 11.9, 29.8, 34.7, 39.6):
        couple(m, north, s, .95, 18.6, 1.1, 2.6, [(13, s, d) for d in (-.95, .95)])
    for s in (16.4, 24.6):
        arch_bay(m, north, s, 14)
    for f, z in enumerate(FLOORS):
        window(m, north, 20.5, z+.15, 1.5, 2.7, (15, f))
    for s in (16.4, 18.6, 22.4, 24.6):
        window(m, north, s, 19.3, 1.0, 1.9, (16, s))
    # Cross gable over the three central bays
    a, c, b, low, peak = 15.3, 20.5, 25.7, 22.2, 28.6
    m.tri(north.pt(a, low, .1), north.pt(b, low, .1), north.pt(c, peak, .1), BRICK)
    for s0, s1, z0, z1 in ((a, c, low, peak), (c, b, peak, low)):
        m.quad(north.pt(s0, z0+.1, .5), north.pt(s1, z1+.1, .5), north.pt(s1, z1+.1, -5.6), north.pt(s0, z0+.1, -5.6), SLATE)
        m.beam(north.pt(s0, z0, .35), north.pt(s1, z1, .35), .2, BAND, 4 if m.detail else 3)
    for s, z in ((18.9, 22.8), (22.1, 22.8), (20.5, 25.2)):
        north.arch(s, z, .95, 1.75, pane(17, s), .2, 6 if m.detail else 3)

    # Davies Street
    stops = [11.3, 15.55, 19.8, 28.3, 32.55, 36.8]
    base(m, west, (11.3, 14.2, 17.0, 19.8), 20)
    for s in stops:
        bay(m, west, s, 18.3, 21)
        couple(m, west, s, .95, 18.6, 1.1, 2.6, [(22, s, d) for d in (-.95, .95)])
    arch_bay(m, west, 24.05, 23, 2.7)
    west.box(24.05, 18.9, 5.2, 1.1, 4.3, BRICK, .3, top=LEAD)
    west.box(24.05, 23.0, 5.6, 1.4, .3, CREAM, .3)
    for d in (-1.3, 0, 1.3):
        window(m, west, 24.05+d, 19.5, .95, 2.0, (24, d), out=.85)
    for s in (28.7, 31.9, 35.1, 38.3):
        window(m, west, s, .9, 2.3, 3.5, (25, s))
        # Restaurant awnings
        m.quad(west.pt(s-1.45, 3.1, 1.75), west.pt(s+1.45, 3.1, 1.75), west.pt(s+1.45, 4.6, .08), west.pt(s-1.45, 4.6, .08), CREAM)
        west.panel(s, 2.8, 2.9, .3, CREAM, 1.75)

    # Brook's Mews, plainer, with three stacks of bays and a tall octagonal flue
    m.column(*south.xy(11.2, .2), 0, 1.35, 32.2, BRICK, 8, phase=pi/8)
    m.column(*south.xy(11.2, .2), 32.2, 1.55, .5, BAND, 8, phase=pi/8)
    for s in (16.2, 30.6, 44.8):
        bay(m, south, s, 18.3, 31)
    for s in (20.6, 25.4, 35.2, 40.0, 49.4):
        pair(m, south, s, FLOORS, 32, gap=1.8, width=.95)
    for i in range(11):
        window(m, south, 15+i*3.4, .8, 1.9, 4.1, (33, i))

    for w in (north, west, south):
        spans = {id(north): ((0, 13.4), (27.6, 43)), id(west): ((9.2, 21.2), (26.9, 39)), id(south): ((13, 52),)}[id(w)]
        for a, b in spans:
            if m.detail:
                cornice(m, w, 6.8, a=a, b=b)
                cornice(m, w, 14.35, .2, .1, a=a, b=b)
            loggia(m, w, a+(4.9 if w is north and a == 0 else 0), b)
            cornice(m, w, 22.1, .35, .22, a=a, b=b)
        # Continuous first balcony ties the bays together.
        for a, b in spans if w is not south else ():
            balcony(m, [w.xy(a, .55), w.xy(b, .55)], FLOORS[0])

    # Three stepped tiers of dormers
    rows = ((north, (3.2, 7.5, 11.8, 16.1, 24.9, 29.2, 33.5, 37.8, 42.1), 41),
            (west, (11.3, 15.55, 19.8, 24.05, 28.3, 32.55, 36.8), 42),
            (south, (14.6, 19.2, 23.8, 28.4, 33.0, 37.6, 42.2, 46.8), 43))
    for w, places, tag in rows:
        for t in range(3):
            for s in places:
                if w is north and t == 0 and 14 < s < 27:
                    continue
                if w is north and t == 2 and s > 42:
                    continue
                dormer(m, w, s, t, tag)
        gaps = [(p+q)/2 for p, q in zip(places, places[1:])]
        for i, s in enumerate(gaps):
            if i % 2 == 0 or (w is north and i in (3, 5)):
                chimney(m, w, s)


def milne_wing(m):
    """The 1930-31 brick wing on the east side."""
    steps = ((0, 22.6, 0), (22.6, 29.1, 1.7), (29.1, 32.5, 3.2), (32.5, 36.0, 4.5))
    for z0, z1, d in steps:
        ring = [(EAST, -Y+d), (X0, -Y+d), (X0, Y-d), (EAST, Y-d)]
        m.prism(ring, z0, z1, BROWN if z0 < 30 else brick("b0644a"), cap=ROOF)
        rim = [(EAST-.15, -Y+d-.3), (X0+.15, -Y+d-.3), (X0+.15, Y-d+.3), (EAST-.15, Y-d+.3)]
        m.prism(rim, z1-.45, z1+.05, CREAM, cap=ROOF, bottom=m.detail)
    for side, (a, b) in enumerate((((EAST, -Y), (X0, -Y)), ((X0, Y), (EAST, Y)))):
        w = m.wall(a, b)
        w.box(11.5, 0, 23, .5, 5.7, STONE, .1)
        if m.detail:
            for z in (12.9, 19.6):
                cornice(m, w, z, .22, .1, CREAM)
        for i in range(5):
            s = 2.7+i*4.4
            window(m, w, s, .5, 2.5, 4.1, (50+side, i), frame="3a3c3c", out=.36)
            for f in range(5):
                couple(m, w, s, .85, 6.7+f*3.2, 1.15, 2.05, [(52+side, i, f, d+1) for d in (-.85, .85)])
            for f, z, d in ((6, 23.4, 1.7), (7, 26.4, 1.7), (8, 29.7, 3.2), (9, 33.1, 4.5)):
                if f < 8:
                    couple(m, w, s, .85, z, 1.15, 1.95, [(54+side, i, f, e+1) for e in (-.85, .85)], out=-d)
                else:
                    window(m, w, s, z, 2.8, 1.95, (54+side, i, f, 1), out=-d)
        if side == 0:
            w.box(11.5, 4.0, 8.5, 2.3, .35, IRON, 1.45)
            w.panel(11.5, .3, 6.2, 3.4, lit("e9bd7c"), .52)
            for d in (-2.07, 0, 2.07):
                w.box(11.5+d, .1, .22, .1, 3.7, IRON, .56)
            for s in (4.9, 18.1):
                flag(m, w, s, 8.6)
        balcony(m, [w.xy(.3, -.05), w.xy(22.7, -.05)], 22.65)


def penthouse(m):
    # A low glazed house along the east of the roof, facing a pool terrace.
    x0, x1, y0, y1 = X0, 11.5, -11.5, 13.5
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], DECK, 35.6, glass("6f8489"), cap=False)
    m.prism([(x0+.1, y0-.9), (x1+1.4, y0-.9), (x1+1.4, y1+.9), (x0+.1, y1+.9)], 35.55, 36.05, WHITE, cap=ROOF, bottom=True)
    for w in (m.wall((x0, y0), (x1, y0)), m.wall((x1, y0), (x1, y1)), m.wall((x1, y1), (x0, y1))):
        n = 8
        for i in range(n):
            s = w.length*(i+.5)/n
            if i in (1, 2, 5):
                w.panel(s, DECK+.25, w.length/n-.3, 2.8, warm("dcb987"), .06)
            if m.detail:
                w.box(w.length*i/n, DECK, .22, .22, 3.3, WHITE, .1)
            else:
                w.panel(w.length*i/n, DECK, .22, 3.3, WHITE, .1)
    # Nine rooflights
    for i in range(9):
        x, y = (-31+i % 3*6.2, -9+i//3*8.5) if i < 6 else (-9+(i-6)*7, 1)
        m.prism([(x-1.4, y-1.4), (x+1.4, y-1.4), (x+1.4, y+1.4), (x-1.4, y+1.4)], 36.05, 37.2, glass("8fa3a8"), roof=[(x-.1, y-.1), (x+.1, y-.1), (x+.1, y+.1), (x-.1, y+.1)])
    m.box(-26, 13.5, 36.05, 9, 4, 1.1, brick("b0644a"), top=LEAD, bottom=False)
    for x, y in ((-21.7, -15.2), (4, 10.5)):
        m.box(x, y, 36.05, 4.2, 1.7, 1.0, brick("b0644a"), top=LEAD, bottom=False)
    if m.detail:
        # Joints in the flat membrane
        for x in (-33, -28.4, -23.8, -19.2, -5.3, -.7, 3.9):
            half = 18.6 if x < X0 else 11.4
            m.cap([(x-.05, -half), (x+.05, -half), (x+.05, half), (x-.05, half)], 36.09, "918f87")
    # Terrace, pool and planting
    m.box(21.6, 0, DECK, 16.6, 31, .16, "cdc6b6", bottom=False)
    m.box(22, 0, DECK+.16, 7.4, 13.4, .3, STONE, bottom=False)
    m.box(22, 0, DECK+.46, 6.6, 12.6, .05, water("4d9ba8"), bottom=False)
    for x, y, w, d in ((30.2, 0, 1.0, 33), (8, -16.6, 43, 1.1), (8, 16.6, 43, 1.1)):
        m.box(x, y, DECK, w, d, .95, HEDGE, bottom=False)
    # White cylindrical flues on the mews side
    for x in (-12.4, -8.8, -1.8, 1.8):
        m.column(x, 15.2, DECK, .95, 2.7, WHITE, 14 if m.detail else 6)
        m.column(x, 15.2, DECK+2.7, 1.2, .45, WHITE, 14 if m.detail else 6, cap="595c5d")


def porch(m, w, s, width, out, doors):
    """Portland stone two-storey entrance under a dark metal canopy."""
    x = width/2-.8
    for d in (-x, x):
        w.box(s+d, 0, 1.6, out, 7.2, STONE, out/2)
        w.box(s+d, 7.2, 1.0, 1.0, .75, CREAM, out-.7)
        m.column(*w.xy(s+d, out-.7), 7.95, .5, .8, HEDGE, 6 if m.detail else 4, upper=.25)
    w.box(s, 4.6, width-3.2, out-.3, 2.6, STONE, out/2-.15)
    for i in range(doors):
        q = s+(i-(doors-1)/2)*(width-3.8)/doors
        window(m, w, q, 4.95, 1.5, 1.75, (60, s, i), frame=IRON, out=out-.28)
        w.panel(q, .15, (width-4.4)/doors-.2, 3.5, lit("e6b877") if i % 2 == doors//2 % 2 else glass("51412f"), .2)
    w.box(s, 3.85, width+.6, 2.2, .34, IRON, out-.2)
    if m.detail:
        w.box(s, 4.19, width+.2, .12, .22, "8a7a55", out+.75)
        for i in range(2):
            m.light(*w.pt(s+(i-.5)*width*.5, 3.4, out-.4), 3.2, "ffc98a")
    balcony(m, [w.xy(s-width/2+1.6, out-.1), w.xy(s+width/2-1.6, out-.1)], 7.25)


def street_edge(m):
    m.box(1.25, -25.5, .02, 77.9, 2.9, .07, "b8b2a6", bottom=False)
    m.box(38.85, .25, .02, 2.7, 48.6, .07, "b8b2a6", bottom=False)
    north, west = m.wall((X0, -Y), (X1, -Y)), m.wall((X1, -Y), (X1, Y))
    porch(m, north, 20.5, 13.6, 2.2, 3)
    porch(m, west, 24.05, 5.6, 1.7, 1)
    for s in (14.6, 18.6, 22.4, 26.4):
        flag(m, north, s, 9.3)
    for s in (22.2, 25.9):
        flag(m, west, s, 8.8)
    for w, runs in ((north, ((.6, 12.8), (28.4, 48.5))), (west, ((3.8, 20.6), (27.5, 45)))):
        for a, b in runs:
            c, n = (a+b)/2, b-a
            w.box(c, .05, n, .3, .5, WHITE, 2.25)
            w.box(c, .3, n, .75, 1.35, HEDGE, 1.7)
            if m.detail:
                w.panel(c, 1.5, n, .07, IRON, 2.34)
                k = round(n/.5)
                for i in range(k):
                    w.panel(a+n*(i+.5)/k, .5, .05, 1.2, IRON, 2.33)
    # Green terrace awning between the entrance and the corner
    m.quad(north.pt(28.2, 2.5, 1.45), north.pt(43.5, 2.5, 1.45), north.pt(43.5, 3.6, .08), north.pt(28.2, 3.6, .08), AWNING)
    north.panel(35.85, 2.2, 15.3, .3, AWNING, 1.45)


def build(m):
    victorian(m)
    milne_wing(m)
    penthouse(m)
    street_edge(m)
