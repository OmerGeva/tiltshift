"""College Hall. Metres in the building's own frame: +x along the long axis,
+y toward the north front. Heights H are read above 17.8 m NAVD88 in the USGS
survey, then the finished mesh is lowered to the map's ground at the anchor.
"""
from art import Paint, ashlar, glass, metal, shingle, standing_seam, warm, window

PLACE = dict(name="College Hall", at=[-75.19376595, 39.95147764], angle=-9,
             group="attraction", view=[0, 1, 11, 18.85, 62, 156],
             anchor=[0, 10, 33], detail=52, replace=[])

DROP = 17.8 - 18.53          # survey datum to map ground at the anchor
FOOT, TABLE, EAVE, ROOF = -3.2, 5.0, 14.9, 19.7

GREEN = ashlar("9bb088")     # serpentine
SCHIST = ashlar("77786f")    # basement
SAND = "cbb891"
TRIM = "a5523f"              # red-brown painted wood and metal
SLATE = shingle("59626c")
RED = standing_seam("ab625b")
RED_FLAT = "a55b54"
PANE = glass("33434c")
LAMP = window("6b5f49")

# Half of the wing outline at the wall face, from the east side.
EAST = [(8.1, -19.3), (8.1, -7.8), (20.0, -7.8), (20.0, -14.3), (27.9, -14.3),
        (27.9, -19.2), (39.2, -19.2), (39.2, 13.6), (21.6, 13.6), (21.6, 11.8)]
WINGS = EAST + [(-x, y) for x, y in EAST[::-1]]
CENTRE = [(-13.2, 2.3), (13.2, 2.3), (13.2, 18.5), (5.7, 18.5), (5.7, 19.4),
          (-5.7, 19.4), (-5.7, 18.5), (-13.2, 18.5)]


def grow(ring, d):
    """Offset a right-angled counterclockwise ring outward by d."""
    out = []
    n = len(ring)
    for i, (x, y) in enumerate(ring):
        dx = dy = 0
        for (a, b), (c, e) in ((ring[i-1], (x, y)), ((x, y), ring[(i+1) % n])):
            if abs(e-b) > abs(c-a):
                dx = d if e > b else -d
            else:
                dy = d if c < a else -d
        out.append((x+dx, y+dy))
    return out


def fan(m, w, pts, tint, out):
    p = [w.pt(s, z, out) for s, z in pts]
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def occupied(w, s, z):
    """A repeatable scatter. The same rooms are lit at both detail levels."""
    x, y = w.xy(s)
    k = (int(x*7+400)*73 + int(y*5+300)*151 + int(z*3)*37) % 101
    return k % 9 < 2


def lancet(m, w, s, z, width, h, trim=.28, tint=None, pointed=True):
    """Pointed opening with a pale stone surround and a red mullion."""
    paint = tint or (LAMP if occupied(w, s, z) else PANE)
    if not m.detail:
        w.panel(s, z, width, h*(.9 if pointed else 1), paint, .06)
        return
    def shape(half, low, high):
        if not pointed:
            return [(s-half, low), (s+half, low), (s+half, high-half*.45),
                    (s, high), (s-half, high-half*.45)]
        spring = high-half*1.75
        return [(s-half, low), (s+half, low), (s+half, spring),
                (s+half*.68, spring+half*1.05), (s, high),
                (s-half*.68, spring+half*1.05), (s-half, spring)]
    fan(m, w, shape(width/2+trim, z-.2, z+h+trim*1.9), SAND, .05)
    if pointed:
        fan(m, w, shape(width/2, z, z+h), paint, .1)
    else:
        w.panel(s, z, width, h-.05, paint, .1)
    w.panel(s, z, .13, h-(.35 if pointed else .05), TRIM, .15)
    if not pointed:
        w.panel(s, z+h*.5, width, .12, TRIM, .14)


def dormer(m, w, s, z, width, h, rise, face, out, back, light=None):
    """Gabled dormer standing on an eave, running back into the slate slope."""
    a, b = s-width/2, s+width/2
    e, t = z+h, z+h+rise
    fan(m, w, [(a, z), (b, z), (b, e), (s, t), (a, e)], face, out)
    p = lambda q, k, o: w.pt(q, k, o)
    m.quad(p(a, z, out-back), p(a, z, out), p(a, e, out), p(a, e, out-back), face)
    m.quad(p(b, z, out), p(b, z, out-back), p(b, e, out-back), p(b, e, out), face)
    c, d, o = a-.16, b+.16, out+.14
    m.quad(p(c, e-.12, out-back), p(c, e-.12, o), p(s, t+.12, o), p(s, t+.12, out-back), SLATE)
    m.quad(p(d, e-.12, o), p(d, e-.12, out-back), p(s, t+.12, out-back), p(s, t+.12, o), SLATE)
    paint = light or (LAMP if occupied(w, s, z) else PANE)
    if m.detail:
        k = width*.27
        fan(m, w, [(s-k, z+.3), (s+k, z+.3), (s+k, e-.2), (s, e+rise*.36), (s-k, e-.2)], paint, out+.05)
        w.panel(s, z+.3, .1, h+rise*.2, TRIM, out+.1)
    else:
        w.panel(s, z+.3, width*.54, h-.3, paint, out+.06)


def hip(m, x0, x1, y0, y1, z, a, b, tint):
    """Sloping roof from a rectangle to a ridge. a and b are ridge ends."""
    p = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    if a[0] == b[0]:                       # ridge runs north, a is south
        m.tri(p[0], p[1], a, tint)
        m.quad(p[1], p[2], b, a, tint)
        m.tri(p[2], p[3], b, tint)
        m.quad(p[3], p[0], a, b, tint)
    else:                                  # ridge runs east, a is west
        m.quad(p[0], p[1], b, a, tint)
        m.tri(p[1], p[2], b, tint)
        m.quad(p[2], p[3], a, b, tint)
        m.tri(p[3], p[0], a, tint)


def gable_block(m, a, b, depth, z, eave, peak, wall, roof, lip=.25):
    """A gabled front from a to b. The ridge runs back from the face."""
    w = m.wall(a, b)
    n, mid = w.length, w.length/2
    fan(m, w, [(0, z), (n, z), (n, eave), (mid, peak), (0, eave)], wall, 0)
    p = w.pt
    m.quad(p(0, z, -depth), p(0, z, 0), p(0, eave, 0), p(0, eave, -depth), wall)
    m.quad(p(n, z, 0), p(n, z, -depth), p(n, eave, -depth), p(n, eave, 0), wall)
    m.quad(p(-lip, eave-.1, -depth), p(-lip, eave-.1, -.1), p(mid, peak+.12, -.1), p(mid, peak+.12, -depth), roof)
    m.quad(p(n+lip, eave-.1, -.1), p(n+lip, eave-.1, -depth), p(mid, peak+.12, -depth), p(mid, peak+.12, -.1), roof)
    if m.detail:                           # raised stone coping and finial
        for q in (0, n):
            m.beam(p(q, eave, .05), p(mid, peak+.2, .05), .2, SAND, 4)
        m.column(*w.xy(mid, .05), peak+.2, .16, .9, SAND, 5, .05)
    return w


def chimney(m, x, y, w, d, top, z=ROOF-.6):
    m.box(x, y, z, w, d, top-z-.35, SAND, bottom=False, top=False)
    m.box(x, y, top-.35, w+.35, d+.35, .35, "b7a785")


def buttress(m, w, s, top, width=1.05, depth=.75):
    """Stepped masonry pier with a sloped sandstone cap."""
    x = depth/2
    w.box(s, FOOT, width+.2, depth+.3, TABLE-FOOT, SCHIST, x, SAND)
    w.box(s, TABLE, width, depth, top-TABLE, GREEN, x, False)
    p = w.pt
    a, b = s-width/2-.08, s+width/2+.08
    m.quad(p(a, top, depth+.1), p(b, top, depth+.1), p(b, top+1.3, 0), p(a, top+1.3, 0), SAND)
    m.tri(p(a, top, 0), p(a, top, depth+.1), p(a, top+1.3, 0), SAND)
    m.tri(p(b, top, depth+.1), p(b, top, 0), p(b, top+1.3, 0), SAND)


def storeys(m, w, stations, low=True, wide=1.25):
    """Three levels of openings, aligned bay by bay."""
    south = w.a[1] < -5 or w.a[0] > 38
    for s in stations:
        if low:
            if south:
                lancet(m, w, s, .9, wide, 2.6, .2, pointed=False)
            elif m.detail:
                w.panel(s, 3.0, wide, 1.3, PANE, .07)
        lancet(m, w, s, 6.0, wide, 2.9, .25, pointed=False)
        lancet(m, w, s, 10.5, wide, 2.9, .25)


def bands(m, ring, levels):
    for z, h, out, tint in levels:
        r = grow(ring, out)
        m.sides(r, z, r, z+h, tint)


def wings(m):
    m.prism(WINGS, FOOT, TABLE, SCHIST, cap=False)
    m.prism(WINGS, TABLE, EAVE-.75, GREEN, cap=False)
    eave = grow(WINGS, .32)
    m.prism(WINGS, EAVE-.75, EAVE-.2, SAND, cap=False, roof=eave)
    m.sides(eave, EAVE-.2, eave, EAVE, TRIM)
    top = grow(WINGS, -.65)
    m.sides(eave, EAVE, top, ROOF-.45, SLATE)
    lip = grow(WINGS, -.45)
    m.prism(lip, ROOF-.45, ROOF, TRIM, cap=RED_FLAT)
    if m.detail:
        bands(m, WINGS, [(TABLE-.15, .35, .14, SAND), (9.75, .28, .09, SAND)])

    walls = m.walls(WINGS)
    # Edge number: stations along it, dormer stations, stone middle dormer.
    # Edges 0-9 and 10-18 are the mirrored courts, ends and long sides.
    plan = {
        0: ([2.2, 5.2, 8.2], [2.4, 6.4]),                        # south block, east side
        1: ([1.7, 4.6, 7.5, 10.4], [2.2, 9.7]),                  # east court
        2: ([1.8, 4.7], [3.3]),
        3: ([1.5, 4.0, 6.5], [2.3, 5.7]),
        4: ([2.45], [2.45]),
        5: ([1.4, 10.0], []),                                    # east pavilion, south end
        6: ([2.3, 5.2, 8.1, 11.0, 14.0, 24.4, 27.3, 30.3], [3.0, 12.4, 25.6, 30.0]),
        7: ([2.2, 13.0, 15.4], [1.9, 14.7]),                     # north end
        9: ([], []),
    }
    for i, (openings, tops) in plan.items():
        for k in {i, 18-i}:
            w = walls[k]
            mirror = (lambda s, L=w.length: L-s) if k != i else (lambda s: s)
            storeys(m, w, [mirror(s) for s in openings])
            for s in tops:
                dormer(m, w, mirror(s), EAVE, 1.75, 1.9, 1.35, TRIM, .12, 1.6)
    # Two taller stone dormers in the south courts.
    for k, s in ((1, 6.0), (17, walls[17].length-6.0)):
        dormer(m, walls[k], s, EAVE, 2.7, 2.1, 2.3, GREEN, .2, 1.8)

    # North connectors between the centre and the end pavilions.
    for side in (-1, 1):
        a, b = sorted((side*13.2, side*21.6))
        w = m.wall((b, 11.8), (a, 11.8))
        storeys(m, w, [1.6, 4.2, 6.8])
        dormer(m, w, 4.2, EAVE, 2.7, 2.2, 2.3, GREEN, .2, 1.8)
        for s in (1.5, 6.9):
            dormer(m, w, s, EAVE, 1.5, 1.8, 1.25, TRIM, .12, 1.6)

    # Low roofs above the slate, matched to the survey ridges.
    for q in (-1, 1):
        def body(u0, u1, v0, v1, z, a, b):
            x0, x1 = sorted((q*u0, q*u1))
            ends = sorted(((q*a[0], a[1], a[2]), (q*b[0], b[1], b[2])))
            hip(m, x0, x1, v0, v1, z, *ends, RED)
        body(28.6, 38.5, -18.4, 12.8, ROOF+.04, (33.7, -14.5, 21.6), (33.7, 9.5, 21.6))
        body(20.8, 38, -13.6, -.8, ROOF+.03, (25.2, -7.2, 21.35), (33.6, -7.2, 21.35))
        body(22.4, 38, 3.2, 12.7, ROOF+.03, (27, 8, 21.15), (33.6, 8, 21.15))
    hip(m, -7.3, 7.3, -18.5, 4, ROOF+.05, (0, -15, 21.6), (0, 2.6, 21.6), RED)
    for x in (-5.6, 5.6):
        chimney(m, x, -1.9, 2.3, 1.1, 21.9)
    chimney(m, 28.7, -7.5, 1.1, 4.6, 22.9)


def centre(m):
    m.prism(CENTRE, FOOT, TABLE, SCHIST, cap=False)
    m.prism(CENTRE, TABLE, 18.7, GREEN, cap=False)
    eave = grow(CENTRE, .5)
    m.sides(CENTRE, 18.7, eave, 19.6, SAND)
    m.sides(eave, 19.6, eave, 19.95, TRIM)
    if m.detail:
        bands(m, CENTRE, [(TABLE-.15, .4, .16, SAND), (10.2, .32, .1, SAND), (15.0, .24, .07, SAND)])

    # Slate mansards, flat wings and the higher middle roof.
    low = [(-13.5, 2.1), (13.5, 2.1), (13.5, 18.8), (-13.5, 18.8)]
    m.prism(low, 19.95, 25.35, SLATE, cap=False, roof=[(-11.9, 3.0), (11.9, 3.0), (11.9, 17.5), (-11.9, 17.5)])
    m.box(0, 10.25, 25.35, 24.3, 15.0, .6, TRIM, top=RED_FLAT)
    mid = [(-6.1, 2.0), (6.1, 2.0), (6.1, 19.7), (-6.1, 19.7)]
    m.prism(mid, 19.95, 26.8, SLATE, cap=False, roof=[(-5.35, 2.85), (5.35, 2.85), (5.35, 18.1), (-5.35, 18.1)])
    m.box(0, 10.5, 26.8, 11.2, 15.7, .6, TRIM, top=RED_FLAT)

    north = m.wall((13.2, 18.5), (-13.2, 18.5))
    front = m.wall((5.7, 19.4), (-5.7, 19.4))
    # Tall chapel windows over the paired first-floor openings.
    for s in (2.2, 4.9, 21.5, 24.2):
        lancet(m, north, s, 11.1, 1.35, 5.7, .3)
        lancet(m, north, s, 6.0, 1.45, 3.1, .25, pointed=False)
        lancet(m, north, s, 2.9, 1.35, 1.4, .1, PANE, False)
    lancet(m, front, 5.7, 11.1, 3.3, 6.4, .5, PANE)
    if m.detail:
        for s in (4.9, 6.5):
            front.panel(s, 11.1, .13, 5.2, TRIM, .15)
        front.panel(5.7, 15.0, 3.0, .15, TRIM, .16)
    for s in (1.9, 9.5):
        lancet(m, front, s, 11.1, 1.4, 5.0, .3)
        for d in (-.62, .62):
            lancet(m, front, s+d, 6.0, .9, 3.0, .2)

    # Stone gables in the north mansard.
    dormer(m, front, 5.7, 19.3, 5.5, 3.0, 4.3, GREEN, .3, 2.9, PANE)
    for s in (3.55, 22.85):
        dormer(m, north, s, 19.6, 3.2, 2.7, 2.5, GREEN, .3, 2.4)
    if m.detail:
        for t in ((5.7, 27.0, front), (3.55, 25.0, north), (22.85, 25.0, north)):
            m.column(*t[2].xy(t[0], .3), t[1]-.3, .17, .8, SAND, 5, .05)

    # Paired red turrets, the clearest part of the skyline.
    for x in (-5.75, 5.75):
        y = 18.45
        m.box(x, y, 19.95, 2.1, 2.1, 2.7, TRIM, bottom=False, top=False)
        a = [(x-1.05, y-1.05), (x+1.05, y-1.05), (x+1.05, y+1.05), (x-1.05, y+1.05)]
        b = [(x-.62, y-.62), (x+.62, y-.62), (x+.62, y+.62), (x-.62, y+.62)]
        m.sides(a, 22.65, b, 28.1, TRIM)
        m.box(x, y, 28.1, 1.6, 1.6, .38, "bc6a48")
        c = [(x-.6, y-.6), (x+.6, y-.6), (x+.6, y+.6), (x-.6, y+.6)]
        m.prism(c, 28.48, 29.9, TRIM, cap=False, roof=[(x, y)]*4)
        t = m.wall((x+1.05, y+1.05), (x-1.05, y+1.05))
        lancet(m, t, 1.05, 20.3, .95, 2.6, .12, PANE)
        if m.detail:
            fan(m, t, [(.05, 22.7), (2.05, 22.7), (1.05, 25.0)], "b7644a", .12)
            outer = m.wall((x+1.05, y-1.05), (x+1.05, y+1.05)) if x > 0 else m.wall((x-1.05, y+1.05), (x-1.05, y-1.05))
            lancet(m, outer, 1.05, 20.3, .95, 2.6, .12, PANE)

    # Sides and rear of the mansard.
    for a, b in (((13.2, 2.3), (13.2, 18.5)), ((-13.2, 18.5), (-13.2, 2.3))):
        w = m.wall(a, b)
        for s in (4.4, 11.8):
            dormer(m, w, s, 19.95, 1.9, 2.0, 1.6, TRIM, .35, 1.9)
        f = (lambda s: s) if a[0] > 0 else (lambda s: 16.2-s)
        for s in (11.6, 13.7):
            lancet(m, w, f(s), 11.1, 1.2, 5.3, .28)
            lancet(m, w, f(s), 6.0, 1.2, 2.9, .22, pointed=False)
    rear = m.wall((-13.2, 2.3), (13.2, 2.3))
    for s in (3.0, 10.8, 15.6, 23.4):
        dormer(m, rear, s, 20.6, 1.8, 1.6, 1.5, TRIM, .1, 2.0)

    if m.detail:
        for s in (.55, 7.5):
            buttress(m, north, s, 13.6)
            buttress(m, north, 26.4-s, 13.6)
        # Rooftop lights. Their plan size is estimated.
        for x, y, w, d in ((-2.7, 15.4, 2.6, 1.9), (2.6, 14.6, 2.6, 1.9),
                           (-1.9, 11.1, 1.7, 1.1), (2.3, 8.3, 2.1, 1.1), (4.2, 8.2, 1.0, 1.0)):
            m.box(x, y, 27.4, w, d, .4, "dfe5e4", bottom=False)
    m.column(0, 10.1, 27.4, .11, 10.6, metal("d5d8d8"), 6, .05)


def entrances(m):
    # North porch, sandstone with an open pointed arch and side piers.
    w = gable_block(m, (2.7, 22.6), (-2.7, 22.6), 3.3, TABLE, 9.4, 13.6, SAND, "b9a780")
    m.box(0, 21.0, FOOT, 5.9, 3.5, TABLE-FOOT, SCHIST, top=SAND, bottom=False)
    lancet(m, w, 2.7, TABLE+.05, 2.7, 5.3, .3, warm("a3764a"))
    if m.detail:
        for x in (-2.7, 2.7):
            m.box(x, 22.65, TABLE, .8, .9, 5.7, "d3c19b", bottom=False)
            m.column(x, 22.65, TABLE+5.7, .5, 2.3, "d3c19b", 4, .06, phase=.785)
        for a, b in (((2.7, 19.4), (2.7, 22.6)), ((-2.7, 22.6), (-2.7, 19.4))):
            lancet(m, m.wall(a, b), 1.5, TABLE+.9, 1.5, 2.9, .2, PANE)
        for i in range(9):
            m.box(0, 22.95+i*.38, FOOT, 3.6, .38, TABLE-.15-i*.41-FOOT, "d9d4c6", bottom=False)
        for x in (-2.1, 2.1):
            p = [(x-.3, 22.75), (x+.3, 22.75), (x+.3, 26.3), (x-.3, 26.3)]
            m.sides(p, FOOT, p, 1.9, "cfc9b9")
            m.quad((x-.3, 26.3, 1.9), (x-.3, 22.75, 5.5), (x+.3, 22.75, 5.5), (x+.3, 26.3, 1.9), "ddd8ca")
            for q, order in ((x+.3, 1), (x-.3, -1)):
                t = [(q, 22.75, 1.9), (q, 26.3, 1.9), (q, 22.75, 5.5)][::order]
                m.tri(*t, "cfc9b9")
        m.light(0, 22.9, 8.2, 5, "ffc98a")
    else:
        w2 = m.wall((1.8, 26.2), (-1.8, 26.2))
        p = w2.pt
        m.quad(p(0, 1.2, 0), p(3.6, 1.2, 0), p(3.6, TABLE, -3.5), p(0, TABLE, -3.5), "d9d4c6")

    # South entrance under its steep slate roof.
    w = gable_block(m, (-3.8, -22.8), (3.8, -22.8), 3.6, FOOT, 8.4, 14.1, GREEN, SLATE)
    for s in (1.7, 3.8, 5.9):
        lancet(m, w, s, 6.3, 1.1, 2.7 if s != 3.8 else 3.2, .2)
    w.panel(3.8, -.6, 2.6, 3.4, warm("9a7048"), .07)
    if m.detail:
        w.panel(3.8, -.6, .14, 3.4, TRIM, .12)
        for s in (.7, 6.9):
            w.panel(s, 0, .8, 2.6, PANE, .07)
        w.box(3.8, TABLE-.1, 7.8, .2, .35, SAND)
    # Shouldered chimney gable above the south wall.
    m.box(0, -18.7, EAVE, 4.8, 1.3, 4.6, GREEN, bottom=False, top=SAND)
    m.box(0, -18.7, EAVE+4.6, 3.3, 1.2, 2.0, GREEN, bottom=False, top=SAND)
    m.box(0, -18.7, 21.5, 2.1, 1.1, 2.8, SAND, bottom=False)
    m.box(0, -18.7, 24.3, 2.5, 1.5, .4, "b7a785")
    end = m.wall((-8.1, -19.3), (8.1, -19.3))
    storeys(m, end, [2.2, 14.0])
    for s in (3.2, 13.0):
        dormer(m, end, s, EAVE, 1.9, 1.9, 1.4, TRIM, .12, 1.6)

    # Tall gabled entrances in the middle of the east and west sides.
    for q in (-1, 1):
        a, b = ((40.4, -2.9), (40.4, 2.9)) if q > 0 else ((-40.4, 2.9), (-40.4, -2.9))
        w = gable_block(m, a, b, 7.0, FOOT, 21.8, 26.5, GREEN, SLATE)
        lancet(m, w, 2.9, 10.6, 2.7, 8.4, .45, PANE)
        lancet(m, w, 2.9, -.2 if q > 0 else 1.2, 2.3, 5.9 if q > 0 else 4.7, .5, warm("93694a"))
        # Inner end of the roof is exposed above the pavilion.
        m.tri((q*33.4, q*2.9, 21.75), (q*33.4, -q*2.9, 21.75), (q*33.4, 0, 26.6), GREEN)
        if m.detail:
            for s in (2.2, 3.6):
                w.panel(s, 10.6, .13, 6.8, TRIM, .15)
            for s in (.1, 5.7):
                buttress(m, w, s, 16.5, .95, .7)
            for z in (TABLE, 9.8, 20.4):
                w.box(2.9, z, 5.9, .24, .3, SAND)
    # The two low rooms on the east side only.
    for y0, y1 in ((6.0, 9.9), (-13.0, -8.4)):
        r = [(39.1, y0), (41.9, y0), (41.9, y1), (39.1, y1)]
        m.prism(r, FOOT, TABLE, SCHIST, cap=False)
        m.prism(r, TABLE, 10.7, GREEN, cap=RED_FLAT)
        w = m.wall(r[1], r[2])
        for s in (w.length*.3, w.length*.7):
            lancet(m, w, s, 6.2, 1.1, 3.0, .2)


def bays(m):
    for q in (-1, 1):
        # Half-octagon bay and stone gable on each north end.
        c = q*31.3
        r = [(c+3.1, 13.6), (c+3.1, 14.7), (c+1.55, 16.5), (c-1.55, 16.5), (c-3.1, 14.7), (c-3.1, 13.6)]
        m.prism(r, FOOT, TABLE, SCHIST, cap=False)
        m.prism(r, TABLE, 14.4, GREEN, cap=False)
        k = [(c+(x-c)*1.09, y+(.28 if y > 14 else 0)) for x, y in r]
        m.prism(k, 14.4, 15.25, "5c5d55", cap=RED_FLAT)
        for i in (1, 2, 3):
            w = m.wall(r[i], r[i+1])
            for z in (6.0, 10.4):
                lancet(m, w, w.length/2, z, 1.2, 3.0, .2, pointed=z < 7)
            if m.detail:
                w.panel(w.length/2, 2.8, 1.2, 1.4, PANE, .06)
                w.box(w.length/2, 9.75, w.length, .2, .28, SAND)
                w.box(w.length/2, TABLE-.1, w.length, .24, .3, SAND)
        w = m.wall((c+2.5, 13.75), (c-2.5, 13.75))
        dormer(m, w, 2.5, EAVE, 4.6, 2.5, 4.1, GREEN, 0, 7)
        for d in (-3.15, 3.15):
            chimney(m, c+d, 13.1, 1.15, 1.15, 22.7, EAVE)

        # Rectangular bay, sloped roof and gable on each south end.
        c = q*33.55
        x0, x1 = c-2.95, c+2.95
        r = [(x0, -22.3), (x1, -22.3), (x1, -19.1), (x0, -19.1)]
        m.prism(r, FOOT, TABLE, SCHIST, cap=False)
        m.prism(r, TABLE, 14.3, GREEN, cap=False)
        m.quad((x0-.25, -22.55, 14.35), (x1+.25, -22.55, 14.35), (x1+.25, -19.1, 15.3), (x0-.25, -19.1, 15.3), RED)
        for x, order in ((x0-.25, -1), (x1+.25, 1)):
            m.tri(*[(x, -22.55, 14.35), (x, -19.1, 14.35), (x, -19.1, 15.3)][::order], SAND)
        w = m.wall(r[0], r[1])
        for s in (.95, 2.28, 3.62, 4.95):
            lancet(m, w, s, 10.4, .85, 2.8, .18)
        for s in (1.4, 4.5):
            lancet(m, w, s, 6.0, 1.2, 2.9, .22, pointed=False)
            lancet(m, w, s, .9, 1.2, 2.6, .2, pointed=False)
        if m.detail:
            w.box(2.95, 9.75, 6.0, .22, .28, SAND)
            w.box(2.95, TABLE-.1, 6.0, .26, .3, SAND)
        w = m.wall((c-3, -19.35), (c+3, -19.35))
        dormer(m, w, 3, EAVE, 4.6, 2.3, 3.6, GREEN, 0, 6)

        # Little pyramidal stair roof in the inner corner of each south court.
        x, y = q*26.4, -15.5
        a = [(x-1.45, y-1.3), (x+1.45, y-1.3), (x+1.45, y+1.3), (x-1.45, y+1.3)]
        m.prism(a, FOOT, 5.9, GREEN, cap=False)
        m.prism(a, 5.9, 8.8, SLATE, cap=False, roof=[(x, y+.5)]*4)

    if m.detail:
        for a, b in (((39.2, 13.6), (21.6, 13.6)), ((-21.6, 13.6), (-39.2, 13.6)),
                     ((27.9, -19.2), (39.2, -19.2)), ((-39.2, -19.2), (-27.9, -19.2))):
            w = m.wall(a, b)
            for s in (.5, w.length-.5):
                buttress(m, w, s, 10.0, .9, .6)


def build(m):
    wings(m)
    centre(m)
    entrances(m)
    bays(m)
    # Move everything from the survey datum to the map ground in one place.
    m.faces = [tuple((x, y, z+DROP) for x, y, z in f[:3])+(f[3],) for f in m.faces]
    m.lights = [(x, y, z+DROP, *rest) for x, y, z, *rest in m.lights]
