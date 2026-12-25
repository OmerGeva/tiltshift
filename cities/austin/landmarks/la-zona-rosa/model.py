"""LZR, the former La Zona Rosa music hall · 612 West Fourth Street, Austin."""
from art import ashlar, brick, glass, lit, metal, rectangle, standing_seam, window

PLACE = {'name': 'LZR (La Zona Rosa)',
 'at': [-97.749812, 30.2682871],
 'angle': -17.92,
 'group': 'attraction',
 'view': [-1, -4, 2.4, 20.05, 57, 47],
 'detail': 60,
 # Inside the survey outline on every side. The neighbours are 20 m away.
 'replace': [[(-16, -19), (7.5, -19), (7.5, -5), (20, -5), (20, 14.5), (-16, 14.5)]],
 'anchor': [-3, -6, 8.5]}

BASE = -1.6
WEST, EAST, SOUTH, NORTH = -18.1, 22.0, -22.0, 17.2
JOINT, STEP, WING = -8.9, -.25, 9.75     # roof divisions, west to east
HALL, PATIO = -3.9, -7.9                 # south edges of the hall and the short wing

PAINTED = brick("e9e5da")
BLOCK = "ddd8cb"
COPING = "f2f0ea"
MEMBRANE = "c9c8c3"
WEATHERED = "aaa9a5"
SEAM = standing_seam("aab0b3")
DARK = metal("2b2e31")
PANE = glass("33424a")
ROOMS = [window("574634"), window("4e4a40")]


def glazing(m, wall, s, z, w, h, cols, rows, occupied=(), out=.05):
    """Dark steel grid. A few separate panes are lit, the same ones at any scale."""
    wall.panel(s, z, w, h, PANE, out)
    cw, rh = w/cols, h/rows
    for n, (i, j) in enumerate(occupied):
        wall.panel(s-w/2+cw*(i+.5), z+rh*j+.05, cw-.1, rh-.1, ROOMS[n % 2], out+.03)
    if not m.detail:
        return
    for i in range(cols+1):
        wall.panel(s-w/2+cw*i, z, .09, h, DARK, out+.06)
    for j in range(rows+1):
        wall.panel(s, z+rh*j-.04, w+.09, .08, DARK, out+.065)
    wall.box(s, z-.13, w+.24, .2, .1, COPING, .07)


def doors(m, wall, s, z, w, h, leaves, occupied=()):
    """Glazed leaves under a transom."""
    glazing(m, wall, s, z, w, h, leaves, 1, (), .05)
    leaf = w/leaves
    for n, i in enumerate(occupied):
        wall.panel(s-w/2+leaf*(i+.5), z+.35, leaf-.24, h-1.05, ROOMS[n % 2], .08)
    if m.detail:
        wall.panel(s, z+h-.6, w, .1, DARK, .12)
        wall.panel(s, z, w, .27, DARK, .115)
        for i in range(1, leaves, 2):
            wall.box(s-w/2+leaf*i, z+.95, .22, .07, .5, metal("b9bab5"), .15)


def canopy(m, wall, a, b, z, depth, *, posts=0, near=0, far=0, lamps=0):
    """Thin seamed sheet on a dark frame. near and far set mitred outer corners."""
    ring = [wall.xy(a-near, depth), wall.xy(b+far, depth), wall.xy(b, .02), wall.xy(a, .02)]
    m.sides(ring, z-.2, ring, z, DARK)
    m.cap(ring, z, SEAM)
    m.quad(*[(*p, z-.2) for p in ring[::-1]], metal("3a3b3b"))
    for k in range(posts):
        lo, hi = a+max(.5, .3-near), b+min(-.5, far-.3)
        x, y = wall.xy(lo+(hi-lo)*k/(posts-1), depth-.2)
        m.box(x, y, -.6, .13, .13, z+.42, DARK, bottom=False)
    if m.detail:
        if not posts:                    # tie rods to the parapet
            n = max(2, round((b-a)/4))
            for k in range(n):
                s = a+.5+(b-a-1)*k/(n-1)
                m.wire(wall.pt(s, z+.02, depth-.18), wall.pt(s, z+.95, .05), .018, DARK)
        for k in range(1, round((b-a)/1.5)):   # purlins below the sheet
            wall.box(a+1.5*k, z-.31, .08, depth-.16, .1, DARK, depth/2)
    for k in range(lamps):
        x, y = wall.xy(a+(b-a)*(k+.5)/lamps, depth*.55)
        m.light(x, y, z-1.5, 2.9, "ffc27a")


def parapet(m, points, thick, base, paint, axis):
    """Upright wall with a varying top line. points are (distance, height)."""
    if axis == 'x':
        y, points = points
        def at(s, z, side): return (s, y+side, z)
    else:
        x, points = points
        def at(s, z, side): return (x-side, s, z)
    points = sorted(points)             # one winding for every run
    lo, hi = -thick/2, thick/2
    for (a, p), (b, q) in zip(points, points[1:]):
        m.quad(at(a, base, lo), at(b, base, lo), at(b, q, lo), at(a, p, lo), paint)
        m.quad(at(b, base, hi), at(a, base, hi), at(a, p, hi), at(b, q, hi), paint)
        m.quad(at(a, p, lo-.05), at(b, q, lo-.05), at(b, q, hi+.05), at(a, p, hi+.05), COPING)
        if m.detail:
            m.quad(at(a, p-.16, lo-.05), at(b, q-.16, lo-.05), at(b, q, lo-.05),
                   at(a, p, lo-.05), COPING)
    for (s, p), sign in ((points[0], 1), (points[-1], -1)):
        u, v = (hi, lo) if sign > 0 else (lo, hi)
        m.quad(at(s, base, u), at(s, base, v), at(s, p, v), at(s, p, u), paint)


def slope(m, x0, x1, y0, y1, corners, paint):
    a, b, c, d = corners                # south-west, south-east, north-east, north-west
    m.quad((x0, y0, a), (x1, y0, b), (x1, y1, c), (x0, y1, d), paint)


def shell(m):
    """Exterior walls first, then one owner for each roof surface."""
    def wall(a, b, top, paint):
        z0, z1 = top if isinstance(top, tuple) else (top, top)
        m.quad((*a, BASE), (*b, BASE), (*b, z1), (*a, z0), paint)
    # Street brick ends under the parapet pieces, which continue the same plane.
    wall((WEST, NORTH), (WEST, SOUTH), 4.4, PAINTED)
    wall((WEST, SOUTH), (WING, SOUTH), 3.7, PAINTED)
    wall((WING, SOUTH), (WING, PATIO), 3.2, "e2d6bd")
    wall((WING, PATIO), (EAST, PATIO), 3.2, "e2d6bd")
    wall((EAST, PATIO), (EAST, HALL), 3.2, BLOCK)
    wall((EAST, HALL), (EAST, 10.3), (4.45, 5.45), BLOCK)
    wall((EAST, 10.3), (EAST, 16), (5.45, 5.02), BLOCK)
    wall((EAST, 16), (14.2, 16), 5.02, BLOCK)
    wall((14.2, 16), (14.2, NORTH), (5.02, 4.93), BLOCK)
    wall((14.2, NORTH), (JOINT, NORTH), 4.93, BLOCK)
    wall((JOINT, NORTH), (WEST, NORTH), 4.4, PAINTED)

    # West range falls gently toward Rio Grande. The hall is a wide, low gable.
    slope(m, WEST, JOINT, SOUTH, NORTH, (4.52, 4.92, 4.92, 4.52), WEATHERED)
    slope(m, JOINT, EAST, HALL, 10.3, (4.45, 4.45, 5.45, 5.45), MEMBRANE)
    slope(m, JOINT, 14.2, 10.3, NORTH, (5.45, 5.45, 4.93, 4.93), MEMBRANE)
    slope(m, 14.2, EAST, 10.3, 16, (5.45, 5.45, 5.02, 5.02), MEMBRANE)
    # Centre roof is level, then a half-metre riser and a long fall to the patio.
    slope(m, JOINT, STEP, SOUTH, HALL, (3.92,)*4, "999894")
    slope(m, STEP, WING, SOUTH, HALL, (4.43, 3.33, 3.33, 4.43), MEMBRANE)
    slope(m, WING, EAST, PATIO, HALL, (3.32,)*4, "b8b7b0")
    m.quad((STEP, HALL, 3.92), (STEP, SOUTH, 3.92), (STEP, SOUTH, 4.43), (STEP, HALL, 4.43), COPING)
    m.quad((JOINT, HALL, 3.3), (EAST, HALL, 3.3), (EAST, HALL, 4.45), (JOINT, HALL, 4.45), BLOCK)
    m.quad((JOINT, SOUTH, 3.9), (JOINT, HALL, 3.9), (JOINT, HALL, 4.8), (JOINT, SOUTH, 4.8), PAINTED)


def roofline(m):
    t = .3
    # Two low gables on Fourth, with a lower centre bay.
    front = [(WEST, 5.35), (-13.5, 6.1), (JOINT, 5.35)]
    parapet(m, (SOUTH+t/2, front), t, 3.7, PAINTED, 'x')
    parapet(m, (SOUTH+t/2, [(JOINT, 4.5), (STEP, 4.5)]), t, 3.7, PAINTED, 'x')
    parapet(m, (SOUTH+t/2, [(STEP, 4.95), (4.6, 5.7), (WING, 5.0)]), t, 3.7, PAINTED, 'x')
    parapet(m, (WEST+t/2, [(NORTH, 5.05), (SOUTH+t, 5.05)]), t, 4.4, PAINTED, 'y')
    parapet(m, (JOINT-.17, [(NORTH-t, 5.1), (10.3, 5.6), (3.5, 5.22), (SOUTH+t, 5.2)]), .34, 4.8, COPING, 'y')
    parapet(m, (NORTH-t/2, [(JOINT, 5.1), (WEST, 5.1)]), t, 4.4, PAINTED, 'x')
    parapet(m, (WING-t/2, [(SOUTH+t, 5.0), (PATIO, 5.0)]), t, 3.2, "e6e2d7", 'y')
    parapet(m, (PATIO+t/2, [(WING-t, 5.0), (EAST, 5.0)]), t, 3.2, "e6e2d7", 'x')
    parapet(m, (EAST-t/2, [(PATIO+t, 5.0), (HALL, 5.0)]), t, 3.2, BLOCK, 'y')
    # Metal gutter along the alley eave.
    m.box((JOINT+14.2)/2, NORTH+.08, 4.66, 14.2-JOINT, .22, .3, COPING)
    m.box((14.2+EAST)/2, 16.08, 4.74, EAST-14.2, .22, .3, COPING)


def equipment(m):
    # Long packaged unit in the well behind the patio parapet, four fans at its east end.
    m.box(15.6, -5.9, 3.62, 7.1, 2.45, 2.58, "d6d8d5", top="e3e4e0")
    m.box(15.6, -5.9, 3.32, 6.6, 1.9, .31, DARK, top=False, bottom=False)
    m.box(.7, -5.3, 3.9, 1.4, 2.6, 1.5, "898d8d", top="a3a6a4")
    if not m.detail:
        return
    for x in (17.35, 18.45):
        for y in (-6.45, -5.35):
            m.column(x, y, 6.2, .43, .13, "4a5054", 12, cap="2f3437")
    for x in (12.9, 14.3, 15.7):
        m.box(x, -7.14, 4.0, 1.1, .05, 1.75, "aeb3b2")
    m.box(-10.7, 11.4, 4.8, 1.1, .8, .95, "8f9493")
    for x, y, z in ((3.6, 11.5, 5.39), (9.8, 11.7, 5.37), (-2.6, 6.2, 5.1), (-.8, 1.2, 4.8), (6, 3, 4.93)):
        m.column(x, y, z-.05, .2, .55, "777d7f", 8)
        m.column(x, y, z+.5, .32, .14, "5f6568", 8)
    # Membrane laps.
    for x in (-1.5, 6.3, 14.1):
        m.quad((x, HALL+.1, 4.475), (x+.12, HALL+.1, 4.475), (x+.12, 10.2, 5.462), (x, 10.2, 5.462), "b1b1ac")


def fronts(m):
    rio = m.wall((WEST, NORTH), (WEST, SOUTH))      # s runs south from the alley
    fourth = m.wall((WEST, SOUTH), (WING, SOUTH))   # s runs east from the corner
    g, f = -.05, -.5
    # Rio Grande: roll-up glazing beneath the taller north canopy, then steel sash.
    for k, s in enumerate((3.3, 7.7, 12.1)):
        glazing(m, rio, s, g+.1, 3.5, 3.0, 4, 5, [(1, 2), (2, 2)] if k == 1 else [(3, 1)] if k == 2 else [])
    doors(m, rio, 15.0, g, 1.5, 2.9, 2, [1])
    glazing(m, rio, 19.0, .55, 2.8, 2.2, 3, 3, [(0, 1)])
    doors(m, rio, 22.7, g-.1, 2.1, 2.8, 2, [0])
    for k, s in enumerate((27.7, 31.5, 35.8)):
        glazing(m, rio, s, .55, 2.5, 2.1, 3, 3, [(1, 1), (2, 0)] if k == 1 else [])
    canopy(m, rio, 1.1, 16.4, 3.67, 1.9, lamps=3)
    canopy(m, rio, 16.7, 24.7, 3.22, 1.85, lamps=2)
    canopy(m, rio, 25.4, rio.length, 3.23, 1.9, far=1.9, lamps=3)
    # Fourth Street: brick corner, recessed centre entrance, garage doors by the patio.
    glazing(m, fourth, 2.7, .3, 2.7, 2.1, 3, 3, [(2, 1)])
    glazing(m, fourth, 6.6, .3, 2.7, 2.1, 3, 3)
    doors(m, fourth, 13.3, f, 3.5, 3.0, 4, [1, 2])
    glazing(m, fourth, 10.6, .4, 1.1, 2, 2, 3)
    glazing(m, fourth, 16.2, .4, 1.1, 2, 2, 3)
    for k, s in enumerate((20.2, 23.9)):
        glazing(m, fourth, s, f+.15, 3.05, 2.95, 3, 5, [(0, 2), (1, 2)] if k == 0 else [(2, 3)])
    canopy(m, fourth, 0, 8.8, 3.24, 1.9, near=1.9, lamps=2)
    canopy(m, fourth, 9.6, 17.1, 3.27, 1.9, lamps=2)
    canopy(m, fourth, 18.1, fourth.length, 3.3, 1.9, far=2.1, lamps=2)
    # Alley: blank block, one small sash in the old brick, conduit at the joint.
    alley = m.wall((14.2, NORTH), (WEST, NORTH))
    glazing(m, alley, 27.2, 1.35, 1.35, 1.25, 1, 2)
    if m.detail:
        alley.box(23.05, .1, .13, .13, 4.7, COPING, .1)
        for s in (24.2, 24.5):
            alley.box(s, .1, .07, .07, 5.6, metal("8d9191"), .1)
        for s in (3.5, 12, 20.5):
            alley.box(s, 4.35, .3, .4, .16, DARK, .3)
    side = m.wall((EAST, HALL), (EAST, 16))
    side.panel(6.4, -.2, 1.1, 2.25, metal("6c7375"), .04)
    side.panel(12.2, -.2, 2.9, 2.9, metal("80878a"), .04)


def patio(m):
    left = m.wall((WING, SOUTH), (WING, PATIO))
    back = m.wall((WING, PATIO), (EAST, PATIO))
    for k, (s, w) in enumerate(((2.4, 2.7), (6.2, 2.0), (9.5, 1.7))):
        glazing(m, left, s, .5, w, 1.95, 3 if w > 2 else 2, 3, [(1, 1)] if k != 1 else [])
    doors(m, left, 12.4, .32, 2.2, 2.6, 2, [0])
    doors(m, back, 2.1, .32, 2.4, 2.6, 3, [1])
    doors(m, back, 7.4, .32, 4.4, 2.6, 4, [0, 3])
    canopy(m, left, 0, left.length, 3.3, 2.1, near=1.9, far=-2.1, posts=5, lamps=2)
    canopy(m, back, 0, 11.6, 3.3, 2.1, near=-2.1, posts=4, lamps=2)
    # Deck, low stage and slatted steel fence.
    deck = "9b8672"
    m.box(16.15, -14.6, -.9, 12.7, 13.2, 1.2, deck, bottom=False)
    m.box(18.6, -11.9, .3, 4.4, 3.2, .34, "86715e", bottom=False)
    rust, slat = metal("7d4a34"), metal("3d3b39")
    for a, b in (((WING+.1, -21.4), (22.6, -21.4)), ((22.6, -21.4), (22.6, -8.1))):
        w = m.wall(a, b)
        n = max(3, round(w.length/2.4))
        step = w.length/n
        for k in range(n):
            weathering = k % 3 == 1
            w.box(step*(k+.5), .06, step-.08, .07, 1.95, rust if weathering else slat)
            if m.detail:
                if not weathering:
                    for j in range(5):
                        w.box(step*(k+.5), .25+.36*j, step-.1, .14, .2, "5b5550")
                w.box(step*k, -.6, .12, .16, 2.7, DARK)
    # Paired shade sails tied back to the parapet, with catenary bulbs across the deck.
    cloth = "b9b7ae"
    high = (15.2, -8.0, 5.25)
    low = [(WING+1.9, -17.6, 3.7), (17.5, -16.8, 3.9), (18.3, -16.0, 4.0), (21.6, -9.7, 3.75)]
    for a, b in ((low[0], low[1]), (low[2], low[3])):
        m.tri(high, a, b, cloth)
        m.tri(high, b, a, "95938b")
    for x, y, z in (low[1], low[3]):
        m.column(x, y, 0, .08, z, DARK, 6, cap=False)
    if m.detail:
        for y in (-18.9, -13.4):
            pts = [(WING+.1+12.6*k/6, y, 3.75-.75*(1-((k-3)/3)**2)) for k in range(7)]
            for a, b in zip(pts, pts[1:]):
                m.wire(a, b, .02, DARK)
            for p in pts[1:-1]:
                m.light(*p, .9, "ffc98a", True)
        for x, y in ((12.6, -11.0), (12.5, -15.2), (20.6, -20.2)):
            m.column(x, y, .3, .24, .8, "8d8c86", 9, .38)
            agave(m, x, y, 1.1, .62)
    m.light(16, -15, 2.8, 8, "ffbe78")
    m.tree(24.6, 8.2, -.2, 11.6)         # crown measured beside the east wall


def agave(m, x, y, z, r):
    from math import cos, sin, tau
    for i in range(9):
        a = tau*i/9+.3
        side = r*.13
        tip = (x+r*cos(a), y+r*sin(a), z+r*(1.05 if i % 2 else .7))
        p = (x-side*sin(a), y+side*cos(a), z)
        q = (x+side*sin(a), y-side*cos(a), z)
        m.tri(q, p, tip, "7f9c82")
        m.tri(p, q, tip, "6b8a73")


def planting(m):
    """Narrow dry bed along Rio Grande, seen under the canopies."""
    for y0, y1, z in ((-17.5, -7.6, -.06), (8.6, 15.4, .12)):
        m.box(-20.75, (y0+y1)/2, -.9, 1.1, y1-y0, z+.9, "a8937a", bottom=False)
        if m.detail:
            n = round((y1-y0)/1.9)
            for k in range(n):
                y = y0+(y1-y0)*(k+.5)/n
                if k % 3 == 2:
                    m.dome(-20.75, y, z-.02, .48, .62, "66844f", 8, 3)
                else:
                    agave(m, -20.75, y, z-.02, .75 if k % 3 else .58)


def build(m):
    shell(m)
    roofline(m)
    equipment(m)
    fronts(m)
    patio(m)
    planting(m)
