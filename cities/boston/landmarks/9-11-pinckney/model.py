"""9-11 Pinckney Street, Beacon Hill. A mirrored pair of 1820s brick houses
with recessed arched entries at the two ends, a low arched passage between
them, and a U-shaped rear wing around a small raised courtyard.

Plan and roof tiers follow Boston 3D. Laser returns place the chimneys,
dormers, court and mast. The ornament and rear windows are illustrative.
"""
from math import pi, cos, sin
from art import (earcut, np, along, edges, ashlar, brick, glass, metal,
                 pavers, shingle, window)

PLACE = dict(name="9–11 Pinckney Street", at=[-71.065435, 42.3590534], angle=0,
             group="building", view=[-.6, -14.6, 9.4, 20.35, 42, 19], detail=62,
             anchor=[-.6, -13.4, 21.6],
             # The rear wing is its own survey record. The street pair is part
             # of one multi-lot record, so clip only this parcel out of it.
             replace=[[0, 0, 2, 2]],
             buildingCut=[[(-7.29, -19.7), (6.14, -19.7), (6.31, -7.8), (-7.12, -7.7)],
                          [(-7.4, -10.6), (6.84, -10.6), (6.89, 1.25), (6.87, 6.95), (-7.1, 6.95)],
                          [(6.4, -7.4), (7.1, -7.4), (7.1, 1.24), (6.4, 1.24)]])

BRICK = brick("b47361")
REAR = brick("b07b69")
STACK = brick("a5634f")
BROWNSTONE = "71564c"
GRANITE = ashlar("bdb8ae")
SLATE = shingle("656d76")
FLAT = "858b90"
COPING = "bfc0ba"
CREAM = "ece4d4"
SASH = "4b3a34"
DARK = glass("34434d")
ROOM = window("ffc981")
DOOR = "2f3b3a"
IRON = metal("2e3537")
COPPER = metal("7d5c4c")

EAVE, RIDGE = 15.7, 19.4
SW, SE, NE, NW = (-7.33, -19.05), (6.08, -19.24), (6.25, -7.85), (-7.16, -7.66)
# Survey outline of the wing. The legs run south to the back of the houses.
WING = [(-6.95, -7.67), (-4.38, -7.70), (-4.18, -6.37), (-2.18, -4.85), (-2.30, -1.73),
        (-3.30, -.69), (-3.30, 1.13), (2.90, 1.13), (2.86, -7.80), (6.62, -7.85),
        (6.86, 1.25), (6.86, 6.70), (-6.78, 4.90)]
COURT = [(-4.38, -7.70), (2.86, -7.80), (2.90, 1.13), (-3.30, 1.13), (-3.30, -.69),
         (-2.30, -1.73), (-2.18, -4.85), (-4.18, -6.37)]
WING_TOP, COURT_Z = 10.1, 4.25

BAYS = (3.25, 5.25, 8.16, 10.16)          # windows, metres from the west corner
DOORS = (1.12, 12.29)                     # entries of 11 and 9
MIDDLE = 6.705                            # passage to 9 1/2
FLOORS = ((4.55, 2.35), (8.2, 2.6), (12.05, 1.95))
BLIND = {(2, 0), (2, 3)}                  # bricked-up third floor openings
LIT = {(0, 1), (1, 3), (2, 2)}


def slope(y):
    """Height of the gable roof at a northing."""
    return RIDGE-abs(y+13.45)*(RIDGE-EAVE)/5.7


def rect(s, z, w, h):
    return [(s-w/2, z), (s+w/2, z), (s+w/2, z+h), (s-w/2, z+h)]


def arch(s, z, w, h, n=10):
    top = z+h-w/2
    return [(s-w/2, z), (s+w/2, z)]+[(s+w/2*cos(pi*i/n), top+w/2*sin(pi*i/n)) for i in range(n+1)]


def pierced(w, outline, holes, paint):
    """One wall face with real openings, without a second skin behind it."""
    pts = outline+[p for h in holes for p in h]
    ends = np.cumsum([len(outline)]+[len(h) for h in holes], dtype=np.uint32)
    for tri in earcut.triangulate_float64(np.array(pts, dtype=np.float64), ends).reshape(-1, 3):
        a, b, c = (pts[i] for i in tri)
        if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]) < 0:
            b, c = c, b
        w.model.tri(w.pt(*a), w.pt(*b), w.pt(*c), paint)


def reveal(w, hole, depth, paint):
    for p, q in edges(hole):
        w.model.quad(w.pt(*p), w.pt(*q), w.pt(*q, -depth), w.pt(*p, -depth), paint)


def pane(w, s, z, wide, h, on, out, bars=True):
    """Double-hung sash. The same rooms are lit in both levels of detail."""
    if not w.model.detail:
        w.panel(s, z, wide, h, ROOM if on else DARK, out)
        return
    w.panel(s, z, wide, h, SASH, out)
    for base in (z+.08, z+h/2+.03):
        w.panel(s, base, wide-.16, h/2-.11, ROOM if on else DARK, out+.02)
    if bars:
        for u in (-1, 1):
            w.panel(s+u*(wide-.16)/6, z+h/2+.03, .035, h/2-.11, SASH, out+.035)
        w.panel(s, z+h*.75-.03, wide-.16, .035, SASH, out+.035)


def opening(w, s, z, wide, h, on, lintel=BROWNSTONE):
    pane(w, s, z, wide, h, on, .045)
    if w.model.detail:
        w.box(s, z+h, wide+.3, .14, .27, lintel, .03)
        w.box(s, z-.15, wide+.22, .2, .15, lintel, .06)


def front(m):
    w = m.wall(SW, SE)
    outline = [(0, 0), (w.length, 0), (w.length, EAVE), (0, EAVE)]
    windows = [(f, b, rect(s, z, 1.08, h)) for f, (z, h) in enumerate(FLOORS)
               for b, s in enumerate(BAYS)]
    windows += [(2, 4+i, rect(s, 12.05, 1.08, 1.95)) for i, s in enumerate(DOORS)]
    windows += [(1, 4+i, rect(s, 8.2, 1.08, 2.6)) for i, s in enumerate(DOORS)]
    doors = [arch(s, 3.1, 1.5, 4.1) for s in DOORS]
    passage = arch(MIDDLE, 1.2, 1.25, 2.55)
    if m.detail:
        pierced(w, outline, [h for *_, h in windows]+doors+[passage], BRICK)
    else:
        pierced(w, outline, [], BRICK)
    for f, b, hole in windows:
        s = (hole[0][0]+hole[1][0])/2
        z, h = hole[0][1], hole[2][1]-hole[0][1]
        blind = (f, b) in BLIND
        if m.detail:
            reveal(w, hole, .13, STACK if blind else BRICK)
            if blind:
                w.panel(s, z, 1.08, h, BRICK, -.13)
            else:
                pane(w, s, z, 1.08, h, (f, b) in LIT, -.13)
            # Flared brownstone lintel and a deep sill.
            a = [w.pt(s-.6, z+h, .025), w.pt(s+.6, z+h, .025),
                 w.pt(s+.74, z+h+.33, .025), w.pt(s-.74, z+h+.33, .025)]
            m.quad(*a, BROWNSTONE)
            w.box(s, z-.17, 1.34, .24, .17, BROWNSTONE, .05)
        elif not blind:
            pane(w, s, z, 1.08, h, (f, b) in LIT, .04)
    for i, (s, hole) in enumerate(zip(DOORS, doors)):
        if m.detail:
            reveal(w, hole, .95, CREAM)
            back = m.wall(w.xy(0, -.95), w.xy(w.length, -.95))
            pierced(back, hole, [], CREAM)
            back.panel(s, 3.1, 1.02, 2.3, DOOR, .03)
            for k in (0, 1):
                for u in (-.24, .24):
                    back.panel(s+u, 3.36+k*1.02, .34, .8, "415150", .045)
            back.panel(s, 5.52, 1.02, .4, ROOM if i else DARK, .03)
        else:
            w.arch(s, 3.1, 1.5, 4.1, CREAM, .04, 6)
            w.panel(s, 3.1, 1.02, 2.3, DOOR, .08)
        # Granite steps down to the brick sidewalk.
        n = 5
        for k in range(n):
            w.box(s, 1.0, 1.75, .28*(n-k), .9+.3*k, GRANITE, .14*(n-k))
        if m.detail:
            for u in (-.84, .84):
                foot, head = w.pt(s+u, 2.5, 1.42), w.pt(s+u, 4.05, .1)
                m.beam(foot, head, .035, IRON, 4)
                for t in (0, .33, .66, 1):
                    x, y, z = along(foot, head, t)
                    m.beam((x, y, z-1.0), (x, y, z+.04), .025, IRON, 4)
    # Granite basement course, broken by the passage and the two stoops.
    for a, b in ((1.99, MIDDLE-.86), (MIDDLE+.86, 11.42)):
        w.box((a+b)/2, 0, b-a, .12, 3.42, GRANITE, .06)
        if m.detail:
            for s in BAYS:
                if a < s < b:
                    w.panel(s, 1.95, .98, .95, SASH, .14)
                    w.panel(s, 2.03, .82, .79, DARK, .155)
    if m.detail:
        reveal(w, passage, 1.1, STACK)
        back = m.wall(w.xy(0, -1.1), w.xy(w.length, -1.1))
        pierced(back, passage, [], "221d1c")
        for u in range(5):
            m.beam(w.pt(MIDDLE-.5+u*.25, 1.3, -.2), w.pt(MIDDLE-.5+u*.25, 3.1+.18*(2-abs(u-2)), -.2), .022, IRON, 4)
        # Rowlock ring around the low arch.
        for i in range(12):
            def at(j, r):
                return w.pt(MIDDLE+r*cos(pi*j/12), 3.125+r*sin(pi*j/12), .03)
            m.quad(at(i, .625), at(i, .86), at(i+1, .86), at(i+1, .625), "8c4a39" if i % 2 else "b8705a")
    else:
        w.arch(MIDDLE, 1.2, 1.25, 2.55, "2a2322", .04, 6)
    # Corbelled brick cornice below the gutter, plus the two copper leaders.
    w.box(w.length/2, 15.02, w.length, .16, .3, STACK, .08)
    w.box(w.length/2, 15.42, w.length, .34, .3, BROWNSTONE, .17)
    if m.detail:
        for i in range(44):
            w.box((i+.5)*w.length/44, 15.3, .15, .13, .13, BRICK, .2)
        for s in (4.28, 9.17):
            w.box(s, 1.5, .11, .11, 13.9, COPPER, .1)
        # Low iron fence at the areaway.
        for a, b in ((2.1, MIDDLE-.72), (MIDDLE+.72, 11.3)):
            for z in (1.85, 2.5):
                m.beam(w.pt(a, z, .98), w.pt(b, z, .98), .025, IRON, 4)
            n = round((b-a)/.29)
            for i in range(n+1):
                s = a+(b-a)*i/n
                m.beam(w.pt(s, 1.3, .98), w.pt(s, 2.68, .98), .017, IRON, 3)


def roofs(m):
    # Gable, brick east end and a raised coping above the lower wood house.
    def p(x, y, dz=0):
        return x, y, slope(y)+dz
    mw, me = (-7.245, -13.36), (6.165, -13.55)
    top = lambda q: (*q, RIDGE)
    foot = lambda q: (*q, EAVE)
    m.quad(foot(SW), foot(SE), top(me), top(mw), SLATE)
    m.quad(foot(NE), foot(NW), top(mw), top(me), SLATE)
    m.quad((*SE, 0), (*NE, 0), foot(NE), foot(SE), BRICK)
    m.tri(foot(SE), foot(NE), top(me), BRICK)
    m.quad((*NW, 0), (*SW, 0), foot(SW), foot(NW), BRICK)
    m.tri(foot(NW), foot(SW), top(mw), BRICK)
    for a, b in ((SE, me), (me, NE)):
        za, zb = (RIDGE if q is me else EAVE for q in (a, b))
        lo = [(a[0]-.24, a[1], za), (a[0]+.03, a[1], za), (b[0]+.03, b[1], zb), (b[0]-.24, b[1], zb)]
        hi = [(x, y, z+.26) for x, y, z in lo]
        m.quad(*hi, COPING)
        m.quad(lo[1], lo[2], hi[2], hi[1], STACK)
        m.quad(lo[3], lo[0], hi[0], hi[3], STACK)
        if a is SE:
            m.quad(lo[0], lo[1], hi[1], hi[0], COPING)
        else:
            m.quad(lo[2], lo[3], hi[3], hi[2], COPING)

    # Wide street dormers with a ribbon of sashes. Flat roofs at 18.5.
    for x0, x1, n, on in ((-6.75, -.85, 5, (3,)), (.72, 5.0, 4, (1,))):
        y0, y1 = -17.93, -14.84
        m.box((x0+x1)/2, (y0+y1)/2, 16.1, x1-x0, y1-y0, 2.32, SLATE, top=False, bottom=False)
        m.box((x0+x1)/2, (y0+y1)/2-.06, 18.38, x1-x0+.16, y1-y0+.12, .14, COPING, top=FLAT)
        w = m.wall((x0, y0), (x1, y0))
        w.panel(w.length/2, 16.58, w.length, 1.78, CREAM, .03)
        for i in range(n):
            step = w.length/n
            pane(w, (i+.5)*step, 16.85, step-.3, 1.3, i in on, .055)
    # West rear dormer is flush with the back wall, so the wall rises with it.
    x0, x1 = -7.16, -.42
    back = m.wall(NE, NW)
    m.prism([(x0, -11.72), (x1, -11.72), back.xy(NE[0]-x1), NW], 15.5, 18.36, REAR, cap=False)
    m.prism([(x0, -11.72), (x1+.05, -11.72), back.xy(NE[0]-x1-.05, .07), back.xy(back.length, .07)],
            18.36, 18.5, COPING, cap=FLAT)
    m.box(2.52, -10.55, 16.1, 4.74, 3.16, 2.3, SLATE, top=False, bottom=False)
    m.box(2.52, -10.55, 18.4, 4.86, 3.24, .14, COPING, top=FLAT)
    w = m.wall((4.89, -8.97), (.15, -8.97))
    w.panel(w.length/2, 16.75, w.length-.1, 1.55, CREAM, .03)
    for i in range(3):
        pane(w, (i+.5)*w.length/3, 16.95, 1.1, 1.2, i == 0, .055)

    # Chimneys from the laser returns, on and beside the party walls.
    for x, y, a, b, top_z, pots in ((-.02, -10.35, 1.05, 1.9, 21.1, 4), (-.08, -15.52, 1.05, 1.85, 21.15, 4),
                                   (-6.9, -16.95, .74, 1.85, 21.5, 3), (5.3, -12.4, .72, .72, 20.05, 1)):
        m.box(x, y, slope(y)-1.4, a, b, top_z-slope(y)+1.22, STACK, top=False, bottom=False)
        m.box(x, y, top_z-.2, a+.14, b+.14, .2, BROWNSTONE)
        if m.detail:
            for i in range(pots):
                m.column(x, y+(i-(pots-1)/2)*b/pots, top_z-.02, .12, .3, "b57558", 8, .1, "3d2f2b")
    m.column(-6.05, -12.2, 18.3, .17, 1.25, metal("9aa2a5"), 8)
    # Slender receiving mast beside the west stack, 23.5 m over the datum.
    m.beam((-6.45, -15.8, 17), (-6.45, -15.8, 23.45), .045, IRON, 4)
    a, b = (-7.1, -16.4, 23.45), (-5.85, -15.25, 23.45)
    m.beam(a, b, .035, IRON, 4)
    if m.detail:
        for t in (.04, .27, .5, .73, .96):
            x, y, z = along(a, b, t)
            k = .52-.2*t
            m.beam((x-k*.68, y+k*.74, z), (x+k*.68, y-k*.74, z), .018, IRON, 3)


def rear(m):
    # Back of the street houses above the wing and court.
    w = m.wall(NE, NW)
    w.model.quad(w.pt(0, 0), w.pt(w.length, 0), w.pt(w.length, EAVE), w.pt(0, EAVE), REAR)
    w.box(3.3, 15.45, 6.5, .16, .25, BROWNSTONE, .08)
    for f, (z, h) in enumerate(((10.95, 1.75), (13.35, 1.75))):
        for i, s in enumerate((1.6, 3.55, 5.5, 7.9, 9.85, 11.8)):
            opening(w, s, z, 1, h, (f, i) in {(0, 4), (1, 1)})
    for i, s in enumerate((7.9, 9.85, 11.8)):
        opening(w, s, 16.2, 1, 1.5, i == 2)
    for i, s in enumerate((4.6, 6.7, 8.8)):
        opening(w, s, 7.4, 1, 1.75, i == 1)

    # Rear wing. One skin outside and inside, with the court cut into its plan.
    for i, (a, b) in enumerate(edges(WING)):
        if i in (0, 8):
            continue
        q = m.wall(a, b)
        low = COURT_Z if i in range(1, 8) else 0
        m.quad((*a, low), (*b, low), (*b, WING_TOP), (*a, WING_TOP), REAR)
        rows = {11: ((1.5, 1.6), (4.5, 1.6), (7.5, 1.65)), 12: (), 9: ((7.45, 1.6),), 10: ()}.get(i, ((4.75, 1.75), (7.6, 1.6)))
        n = {3: 1, 4: 0, 1: 0, 2: 0, 5: 0, 6: 3, 7: 4, 11: 6, 9: 3}.get(i, 0)
        for f, (z, h) in enumerate(rows):
            for k in range(n):
                opening(q, (k+.5)*q.length/n, z, .92, h, (i, f, k) in {(6, 1, 0), (7, 0, 2), (11, 1, 4), (11, 2, 1)})
    m.cap(WING, WING_TOP, FLAT)
    for a, b in edges(WING):
        q = m.wall(a, b)
        if m.detail:
            q.box(q.length/2, WING_TOP-.1, q.length, .2, .3, COPING, -.1)
    m.box(-3.05, 3.55, WING_TOP-.05, .85, .95, 1.15, metal("d8dbd8"))
    if m.detail:
        for x, y in ((-5.2, -2.2), (.6, 3.6), (4.8, 2.8)):
            m.column(x, y, WING_TOP-.02, .1, .55, metal("a5abad"), 8)

    # The enclosed court stands above the low ground to the north.
    m.cap(COURT, COURT_Z, pavers("a78672"))
    m.box(-.2, -2.1, COURT_Z, 2.3, 2.7, .3, GRANITE, top="556c42", bottom=False)
    m.tree(-.2, -2.0, COURT_Z+.25, 3.7, "dogwood")


def build(m):
    front(m)
    roofs(m)
    rear(m)
