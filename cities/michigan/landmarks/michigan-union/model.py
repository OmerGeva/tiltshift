"""Michigan Union, Ann Arbor. Original geometry in metres.

Plan positions are written in the pack's survey frame (east, north of the
city origin) and moved to the local origin by X and Y. Heights are above
267.0 m, the surveyed grade at the anchor.
"""
from art import (brick, ashlar, glass, window, warm, shingle, metal, silvered,
                 pavers)

X, Y = 288, 200
PLACE = dict(name="Michigan Union", at=[-83.74149131, 42.27519947], angle=0,
             group="attraction", view=[10, -2, 11, 18.45, 57, -62], detail=52,
             anchor=[31.5, 0, 33], replace=[])

BASE = -3.6
RED = brick("80594c")
DARK = brick("745146")
STONE = ashlar("d8cfba")
TRIM = "ddd5c2"
SLATE = shingle("727c80")
FLAT = "8d9090"
DECK = "74787a"
PANE = glass("4b6470")
LAMP = window("64798a")


def ring(x0, x1, y0, y1):
    return [(x0+X, y0+Y), (x1+X, y0+Y), (x1+X, y1+Y), (x0+X, y1+Y)]


def block(m, x0, x1, y0, y1, top, roof=FLAT, paint=RED, z=BASE):
    m.prism(ring(x0, x1, y0, y1), z, top, paint, cap=roof)


def face(m, side, at, lo, hi):
    """A facade, walked so that positive depth points outdoors."""
    a, b = dict(e=((at, lo), (at, hi)), w=((at, hi), (at, lo)),
                s=((lo, at), (hi, at)), n=((hi, at), (lo, at)))[side]
    return m.wall((a[0]+X, a[1]+Y), (b[0]+X, b[1]+Y))


def wing(m, lo, hi, section, along="y", roof=SLATE, paint=RED, ends=(1, 1), z=BASE):
    """Extrude a surveyed roof section. Sections run west-east or south-north."""
    def p(u, t, h):
        return (u+X, t+Y, h) if along == "y" else (t+X, u+Y, h)
    flip = along == "x"
    for (u, a), (v, b) in zip(section, section[1:]):
        q = [p(u, lo, a), p(v, lo, b), p(v, hi, b), p(u, hi, a)]
        m.quad(*(q[::-1] if flip else q), roof)
        for t, near in ((lo, True), (hi, False)):
            if ends[0 if near else 1]:
                e = [p(u, t, z), p(v, t, z), p(v, t, b), p(u, t, a)]
                m.quad(*(e if near != flip else e[::-1]), paint)
    for (u, h), first in ((section[0], True), (section[-1], False)):
        s = [p(u, hi, z), p(u, lo, z), p(u, lo, h), p(u, hi, h)]
        m.quad(*(s if first != flip else s[::-1]), paint)
    if m.detail:
        for t, on in zip((lo, hi), ends):
            if on:
                m.rail([p(u, t, h+.1) for u, h in section], .2, TRIM, 4)


def occupied(i, floor, seed):
    """The same sparse rooms at both levels of detail."""
    n = (i*73856093) ^ (floor*19349663) ^ (seed*83492791)
    return (n ^ n >> 7) % 11 < 2


def opening(m, w, s, z, width, h, panes=3, lit=False, frame=True, out=0):
    """Stone surround, a few tall lights and a transom."""
    paint = LAMP if lit else PANE
    if frame:
        w.panel(s, z-.22, width+.44, h+.44, TRIM, out+.06)
    if not m.detail:
        w.panel(s, z, width, h, paint, out+.12)
        return
    pitch = width/panes
    for i in range(panes):
        c = s-width/2+pitch*(i+.5)
        # One sash of an occupied room is curtained.
        dark = lit and i == panes-1 and panes > 2
        w.panel(c, z, pitch-.18, h, PANE if dark else paint, out+.12)
    if h > 2.1:
        w.panel(s, z+h*.66, width, .13, TRIM, out+.17)


def low_arch(m, w, s, z, width, h, lit=False):
    """Shallow Tudor head: straight jambs and a flattened crown."""
    n = 6 if m.detail else 4

    def shape(k, out, tint):
        half, top, spring = width/2+k, z+h+k, z+h-width*.27
        w.panel(s, z-k, 2*half, spring-z+k, tint, out)
        pts = [(-half+2*half*i/n, spring+(top-spring)*max(0, 1-abs(-1+2*i/n)**2.2))
               for i in range(n+1)]
        for (a, p), (b, q) in zip(pts, pts[1:]):
            m.quad(w.pt(s+a, spring, out), w.pt(s+b, spring, out),
                   w.pt(s+b, q, out), w.pt(s+a, p, out), tint)
    shape(.26, .06, TRIM)
    shape(0, .12, LAMP if lit else PANE)
    if m.detail:
        for d in (-width/6, width/6):
            w.panel(s+d, z, .17, h-width*.05, TRIM, .17)
        w.panel(s, z+h*.45, width, .16, TRIM, .18)
        w.panel(s, z+h*.7, width, .13, TRIM, .18)


def courses(w, levels, h=.24):
    for z in levels:
        w.panel(w.length/2, z, w.length, h, TRIM, .035)


def plinth(w, top=2.7):
    w.panel(w.length/2, BASE, w.length, top-BASE, STONE, .03)


def gable(m, w, s, width, z, eave, peak, depth):
    """Brick wall dormer below a stone-edged triangular head."""
    a, b, o = s-width/2, s+width/2, .1
    m.quad(w.pt(a, z, o), w.pt(b, z, o), w.pt(b, eave, o), w.pt(a, eave, o), RED)
    m.tri(w.pt(a, eave, o), w.pt(b, eave, o), w.pt(s, peak, o), RED)
    m.quad(w.pt(a, eave, o), w.pt(s, peak, o), w.pt(s, peak, -depth), w.pt(a, eave, -depth), SLATE)
    m.quad(w.pt(s, peak, o), w.pt(b, eave, o), w.pt(b, eave, -depth), w.pt(s, peak, -depth), SLATE)
    m.quad(w.pt(a, z, -depth), w.pt(a, z, o), w.pt(a, eave, o), w.pt(a, eave, -depth), RED)
    m.quad(w.pt(b, z, o), w.pt(b, z, -depth), w.pt(b, eave, -depth), w.pt(b, eave, o), RED)
    if m.detail:
        m.rail([w.pt(a-.1, eave, o), w.pt(s, peak+.08, o), w.pt(b+.1, eave, o)], .17, TRIM, 4)
        w.panel(s, eave-.05, width, .2, TRIM, .15)


def dormer(m, w, s, z, lit=False, width=1.9, h=1.6, back=2.6, out=-.7):
    """Small lead-sided dormer standing in a slate slope."""
    w.box(s, z, width, back, h, "646c70", out-back/2, top="777e80")
    w.panel(s, z+.35, width-.5, h-.6, LAMP if lit else PANE, out+.05)


def rows(m, w, centres, floors, seed, width=3.1, panes=3):
    for f, (z, h) in enumerate(floors):
        for i, s in enumerate(centres):
            opening(m, w, s, z, width, h, panes, occupied(i, f, seed))


def even(w, n, margin=1.):
    return [margin+(w.length-2*margin)*(i+.5)/n for i in range(n)]


def masses(m):
    # Roof sections and extents were read from the lidar surface.
    # State Street front, north of the tower.
    wing(m, -194.4, -180.4, [(-273.5, 18.2), (-270.5, 20.9), (-258, 20.9), (-253.7, 17.6)])
    block(m, -275, -261.6, -202.8, -194.35, 21.8, DECK)
    # Front, south of the tower. A long light well divides its broad deck.
    wing(m, -229.8, -202.75, [(-267, 18.5), (-257.6, 18.5), (-254, 15.2)], ends=(1, 0))
    wing(m, -229.8, -202.8, [(-281, 16), (-278, 18.45), (-271, 18.45)], ends=(1, 0), roof=FLAT)
    block(m, -271, -267, -229.7, -223.2, 18.4)
    block(m, -271, -267, -223.2, -202.75, 14.9, DECK)
    # Cross wings facing the north and south lawns.
    wing(m, -244.3, -229.7, [(-282, 15.5), (-279.6, 16.75), (-275.8, 16.6), (-272, 13.8)])
    wing(m, -194.4, -165.6, [(-281.4, 15.4), (-278.3, 18.25), (-276.7, 18.25), (-273.6, 14.8)])
    # South range and the low west side of the courtyard.
    wing(m, -308.5, -281.9, [(-244.6, 13.7), (-239.6, 17.3), (-237.4, 16.3), (-233, 14.2)], along="x")
    wing(m, -233.1, -217.4, [(-309.6, 12), (-306, 14), (-304.4, 14), (-301, 11.3)], ends=(0, 0))
    block(m, -301.1, -281, -233.1, -229.6, 9.5, DECK)
    # Central range and its two inset roof levels.
    wing(m, -308.2, -281, [(-210.8, 15.4), (-207.9, 18.5), (-202.8, 18.5)], along="x", roof=FLAT)
    block(m, -304.3, -281, -215.2, -210.7, 11.4)
    block(m, -301, -279, -202.8, -198.3, 14.9, DECK)
    block(m, -279.1, -274.9, -202.9, -194.3, 18.9)
    block(m, -308.4, -304.2, -217.5, -210.7, 15)
    block(m, -304.3, -300.9, -217.5, -215.1, 11.4)
    block(m, -308.6, -301, -202.8, -191.2, 15.9, DECK)
    wing(m, -295.3, -281, [(-198.3, 18.5), (-189, 18.5), (-186.7, 16.6)], along="x", roof=FLAT)
    block(m, -306, -295.2, -198.2, -183, 22.55, DECK, DARK)
    block(m, -281.1, -276.8, -197.7, -191.4, 22.55, DECK, DARK)
    # West range, then the later low service additions and ballroom block.
    wing(m, -217.6, -183, [(-324.6, 14.8), (-319, 18), (-315.4, 19.95), (-312.2, 18.9), (-308.2, 18.3)])
    block(m, -317.2, -313.4, -189.4, -182.7, 21.25, "b3afa5")
    block(m, -324.4, -309.2, -183.1, -166.8, 7.7, DECK, DARK)
    block(m, -321.8, -312.4, -166.9, -163, 7.7, DECK, DARK)
    block(m, -309.3, -305.9, -183.1, -170.8, 10.2, DECK, DARK)
    block(m, -306, -281.3, -183, -166.2, 15)
    block(m, -295.4, -281.3, -186.8, -182.9, 7.7, DECK)
    wing(m, -170.9, -162.9, [(-312.6, 14.6), (-309.7, 18), (-308.6, 18), (-305.6, 14.6)])
    # Low terraces and service roofs, all visible in the survey.
    block(m, -305, -273.7, -166.3, -160.6, 2.6, pavers("a9a294"), STONE)
    block(m, -331.6, -324.5, -197.6, -175.4, 2.9, DECK, DARK)
    block(m, -318, -309.5, -232.8, -217.5, 3.1, DECK, DARK)
    block(m, -322.2, -318, -223, -217.5, 10.35, DECK)


def tower(m):
    # Shallow chamfers stand in for the bundled brick corner piers.
    x0, x1, y0, y1, c = -261.6, -251.5, -204.6, -194.3, .55

    def plan(k=0):
        a, b, p, q = x0+X+k, x1+X-k, y0+Y+k, y1+Y-k
        return [(a+c, p), (b-c, p), (b, p+c), (b, q-c), (b-c, q), (a+c, q), (a, q-c), (a, p+c)]
    m.prism(plan(), BASE, 24.2, RED, cap=False)
    m.prism(plan(), 24.2, 24.5, TRIM, cap=False, roof=plan(.18))
    m.prism(plan(.18), 24.5, 29.4, RED, cap=DECK)
    m.prism(plan(-.05), BASE, 2.9, STONE, cap=TRIM)
    for z in (17.8, 20.9):
        m.prism(plan(-.05), z, z+.26, TRIM)
    if m.detail:
        for z in (3.4, 25.35, 26.2, 27.4, 28.6):
            m.prism(plan(-.05 if z < 24 else .13), z, z+.24, TRIM)
    # Corner parapets and the raised, pitched centre on every face.
    for x, u in ((x0+.2, 1), (x1-.2, -1)):
        for y, v in ((y0+.2, 1), (y1-.2, -1)):
            m.box(x+X+u*1.25, y+Y+v*.25, 29.35, 2.5, .5, 1.05, RED, top=TRIM, bottom=False)
            m.box(x+X+u*.25, y+Y+v*1.5, 29.35, .5, 2, 1.05, RED, top=TRIM, bottom=False)
    for seed, (side, at, lo, hi) in enumerate((("e", x1, y0, y1), ("s", y0, x0, x1),
                                               ("w", x0, y0, y1), ("n", y1, x0, x1))):
        w = face(m, side, at, lo, hi)
        mid, o = w.length/2, -.2
        pts = [(2.7, 29.95), (mid-.55, 31.15), (mid+.55, 31.15), (w.length-2.7, 29.95)]
        for (a, p), (b, q) in zip(pts, pts[1:]):
            m.quad(w.pt(a, 29.3, o), w.pt(b, 29.3, o), w.pt(b, q, o), w.pt(a, p, o), RED)
            m.quad(w.pt(b, 29.3, -.7), w.pt(a, 29.3, -.7), w.pt(a, p, -.7), w.pt(b, q, -.7), RED)
            m.quad(w.pt(a, p, o), w.pt(b, q, o), w.pt(b, q, -.7), w.pt(a, p, -.7), TRIM)
        # Paired sashes in two bays, with pale chequered strips between them.
        for f, z in enumerate((18.6, 21.5, 24.65)):
            if side == "w" and f < 2:
                continue
            for i, s in enumerate((mid-1.55, mid+1.55)):
                opening(m, w, s, z, 2.05, 1.95, 2, occupied(i, f, seed+1))
        if m.detail:
            for s in (mid-2.75, mid-1.55, mid-.42, mid+.42, mid+1.55, mid+2.75):
                for z, h in ((23.72, .45), (26.9, .45), (27.75, .75), (28.95, .35)):
                    w.panel(s, z, .26, h, "c4a48c", .04 if z < 24 else -.12)
            for s in (1.5, w.length-1.5):
                w.panel(s, 27, .42, 2.3, TRIM, -.08)
    # One flagpole at its measured place. The flag is left plain.
    px, py = -256.7+X, -199.8+Y
    m.beam((px, py, 29.4), (px, py, 39.8), .11, metal("d6d9d8"), 5, .06)
    for a, b, d, e in ((.05, 1.3, 0, .3), (1.3, 2.6, .3, -.05)):
        q = [(px+d, py-a, 37.8), (px+e, py-b, 37.65), (px+e, py-b, 39.3), (px+d, py-a, 39.5)]
        m.quad(*q, "24437f")
        m.quad(*q[::-1], "24437f")


def entrance(m):
    # Stone oriel and deep portal on the tower's east face.
    y, x = -199.45+Y, -251.5+X

    def bay(w, d, k=.95):
        return [(x-.3, y-w/2), (x, y-w/2), (x+d, y-w/2+k), (x+d, y+w/2-k), (x, y+w/2), (x-.3, y+w/2)]
    m.prism(bay(5.4, 1.35), 6.9, 17.9, STONE, cap=TRIM)
    if m.detail:
        for z in (9.75, 13.35, 17.35):
            m.prism(bay(5.6, 1.45), z, z+.3, TRIM)
    fronts = [m.wall(*bay(5.4, 1.35)[i:i+2]) for i in (1, 2, 3)]
    for f, (z, h) in enumerate(((7.55, 1.8), (10.35, 2.45), (13.95, 2.9))):
        for k, w in enumerate(fronts):
            if f or k == 1:
                opening(m, w, w.length/2, z, 2.6 if k == 1 else .95, h, 2 if k == 1 else 1,
                        (f, k) in ((1, 1), (2, 0)), frame=False)
    # Plain pedestals keep the stepped outline. The figures are omitted.
    for d in (-2.75, 2.75):
        m.box(x+.55, y+d, 6.9, 1.1, 1.1, 1.0, STONE, bottom=False)
    a, b, front = y-3.75, y+3.75, x+1.65
    w = m.wall((front, a), (front, b))
    mid, half, spring, crown = 3.75, 2.1, 3.9, 5.35
    for s in ((mid-half)/2, w.length-(mid-half)/2):
        w.panel(s, .2, mid-half, 6.7, STONE, 0)
    n = 10 if m.detail else 6
    pts = [(mid-half+2*half*i/n, spring+(crown-spring)*(1-abs(-1+2*i/n)**2.2)) for i in range(n+1)]
    for (s, p), (t, q) in zip(pts, pts[1:]):
        m.quad(w.pt(s, p), w.pt(t, q), w.pt(t, 6.9), w.pt(s, 6.9), STONE)
        m.quad(w.pt(s, p, -1.2), w.pt(t, q, -1.2), w.pt(t, q), w.pt(s, p), TRIM)
        m.quad(w.pt(s, 1.5, -1.2), w.pt(t, 1.5, -1.2), w.pt(t, q, -1.2), w.pt(s, p, -1.2),
               warm("a97a45") if abs((s+t)/2-mid) < .9 else "3b2c25")
    m.quad(w.pt(mid-half, 1.5, -1.2), w.pt(mid-half, spring, -1.2), w.pt(mid-half, spring),
           w.pt(mid-half, 1.5), TRIM)
    m.quad(w.pt(mid+half, 1.5), w.pt(mid+half, spring), w.pt(mid+half, spring, -1.2),
           w.pt(mid+half, 1.5, -1.2), TRIM)
    m.quad((x-.1, a, .2), (front, a, .2), (front, a, 6.9), (x-.1, a, 6.9), STONE)
    m.quad((front, b, .2), (x-.1, b, .2), (x-.1, b, 6.9), (front, b, 6.9), STONE)
    m.cap([(x-.1, a), (front, a), (front, b), (x-.1, b)], 6.9, TRIM)
    if m.detail:
        for k in range(4):
            w.panel(mid-1.5+k, 1.5, .85, 2.25, "6e4530", -1.12)
            w.panel(mid-1.5+k, 2.5, .5, 1., PANE, -1.06)
        w.panel(mid, 3.8, 2*half, .14, "2f3030", -1.05)
        for s in (.5, 1.65, 2.7, mid, 4.8, 5.85, 7):
            w.panel(s, 5.75, .24, .85, "bfb39b", .04)
        w.panel(mid, 6.7, w.length, .2, TRIM, .06)
    # Broad steps to State Street. The landing height comes from the survey.
    stone = pavers("aaa79f")
    steps = [(-1.3, 3.2, 1.5), (3.2, 3.65, 1.33), (3.65, 4.1, 1.16), (4.1, 7.2, 1.0),
             (7.2, 7.65, .83), (7.65, 8.1, .66), (8.1, 8.55, .5)]
    if not m.detail:
        steps = [(-1.3, 3.4, 1.5), (3.4, 7.4, 1.0), (7.4, 8.55, .6)]
    for p, q, z in steps:
        m.prism([(front+p, y-4.4), (front+q, y-4.4), (front+q, y+4.4), (front+p, y+4.4)], -.8, z, stone)
    # Short front walk, laid on the grade as far as the street edge.
    with m.drape():
        m.cap([(front+8.5, y-4.4), (X-227.3, y-4.4), (X-227.3, y+4.4), (front+8.5, y+4.4)], .15, pavers("b9b5aa"))
    iron = metal("3e4a50")
    for d in (-5, 5):
        m.box(front+3.75, y+d, -.8, 7.5, .6, 2.5, STONE, top=TRIM, bottom=False)
        for u in (.8, 7.4):
            m.box(front+u, y+d, -.8, 1.35, 1.35, 2.8, STONE, top=TRIM, bottom=False)
            m.column(front+u, y+d, 2, .16, 3, iron, 6, .1)
            m.box(front+u, y+d, 4.7, .18, 1.5, .12, iron, bottom=False)
            for e, z in ((-.68, 5.0), (0, 5.35), (.68, 5.0)):
                m.ellipsoid(front+u, y+d+e, z, .23, .23, .23, warm("fff0d2"), 5, 4 if m.detail else 2)
            m.light(front+u, y+d, 4.9, 6, "ffd49a")


def front(m):
    # Two tall reading-room bays north of the tower.
    w = face(m, "e", -253.7, -194.3, -180.4)
    plinth(w, 2.9)
    courses(w, (3.2, 14.35, 15.05, 15.75, 16.45) if m.detail else (3.2, 14.35, 15.75))
    for i, s in enumerate((3.75, 10.1)):
        gable(m, w, s, 4.5, 14.62, 17.7, 19.6, 3.6)
        for d in (-.95, .95):
            opening(m, w, s+d, 15.05, 1.25, 1.65, 1, (i, d) in ((0, .95), (1, -.95)), out=.1)
        low_arch(m, w, s, 8.3, 3.5, 5.0, i == 1)
        opening(m, w, s, 3.85, 3.4, 3.1, 3, i == 0)
        opening(m, w, s, 1.0, 2.9, 1.2, 3)
        if m.detail:
            for d in (-2, -1, 0, 1, 2):
                w.box(s+d, 13.9, .28, .24, .42, TRIM, .1)
    for s in (.75, 6.95, 13.2):
        w.box(s, BASE, 1.1, .35, 18.0-BASE, RED, .17, top=TRIM)
        w.panel(s, BASE, 1.1, 2.9-BASE, STONE, .37)
        if m.detail:
            w.panel(s, 12.1, .42, 2.25, TRIM, .4)
            for z in (14.35, 15.05, 15.75):
                w.panel(s, z, 1.1, .24, TRIM, .38)
    # Quieter bays to the south, plus the wall gable beside the tower.
    w = face(m, "e", -254, -229.8, -204.6)
    plinth(w, 2.9)
    courses(w, (3.2, 14.05))
    bays = [2.7, 7.7, 12.7, 17.7, 22.4]
    for i, s in enumerate(bays):
        low_arch(m, w, s, 3.75, 3.1, 3.2, i in (1, 4))
        opening(m, w, s, 1.0, 2.6, 1.15, 3)
    rows(m, w, bays, ((7.95, 2.35), (11.35, 2.25)), 2, 3.0)
    gable(m, w, bays[-1], 4.5, 14.35, 16.9, 18.75, 3.6)
    for d in (-.95, .95):
        opening(m, w, bays[-1]+d, 14.75, 1.2, 1.55, 1, d < 0, out=.1)
    for i, s in enumerate(bays[:-1]):
        dormer(m, w, s, 15.65, i == 2)
    if m.detail:
        for a, b in zip(bays, bays[1:]):
            s = (a+b)/2
            w.box(s, BASE, .9, .24, 14.05-BASE, RED, .12, top=TRIM)
            w.panel(s, BASE, .9, 2.9-BASE, STONE, .26)
            w.panel(s, 12, .34, 1.8, TRIM, .27)


def other_sides(m):
    storeys = ((3.7, 2.5), (7.4, 2.4), (11, 2.2))
    # North end of the front, with a stone bay between broad windows.
    w = face(m, "n", -180.4, -273.4, -253.7)
    plinth(w)
    courses(w, (3.2, 14.35, 15.75))
    mid = w.length/2
    m.prism([w.xy(mid+3, -.2), w.xy(mid-3, -.2), w.xy(mid-2.1, 1.1), w.xy(mid+2.1, 1.1)],
            BASE, 14.2, STONE, cap=TRIM)
    bay = m.wall(w.xy(mid-2.1, 1.1), w.xy(mid+2.1, 1.1))
    opening(m, bay, 2.1, 3.7, 3, 2.9, 3, False, frame=False)
    opening(m, bay, 2.1, 8.2, 3, 4.6, 3, True, frame=False)
    rows(m, w, (3.3, w.length-3.3), storeys, 1)
    # Facing walls of the two cross wings.
    lower = ((3.7, 2.4), (7.2, 2.2), (10.5, 1.9))
    for at, lo, hi, floors, z, seed in ((-273.6, -180.4, -165.6, storeys, 15.4, 3),
                                        (-272, -244.3, -229.8, lower, 14.4, 5)):
        w = face(m, "e", at, lo, hi)
        plinth(w)
        courses(w, (3.2,))
        rows(m, w, even(w, 3), floors, seed)
        for i, s in enumerate(even(w, 2)):
            dormer(m, w, s, z, i == 1)
    for side, at, lo, hi, seed in (("n", -165.6, -281.4, -273.6, 4), ("s", -244.3, -282, -272, 7)):
        w = face(m, side, at, lo, hi)
        plinth(w)
        courses(w, (3.2, 13.4))
        rows(m, w, (w.length/2,), storeys[:2]+((10.8, 2),), seed, 3.8)
    w = face(m, "s", -229.8, -271.9, -254)
    plinth(w)
    courses(w, (3.2, 14.05))
    rows(m, w, even(w, 4, .8), storeys, 6)
    # North ballroom block above its terrace.
    w = face(m, "n", -166.2, -305.6, -281.4)
    courses(w, (6.9, 14.5))
    for i, s in enumerate(even(w, 5)):
        opening(m, w, s, 3.5, 3, 2.5, 3, i == 3)
        low_arch(m, w, s, 7.8, 3.1, 4.9, i in (1, 2))
    # South range and its regular dormers.
    w = face(m, "s", -244.6, -308.5, -282)
    plinth(w)
    courses(w, (3.2,))
    rows(m, w, even(w, 6), ((3.7, 2.2), (7.2, 2.1), (10.5, 1.9)), 8, 2.5, 2)
    for i, s in enumerate(even(w, 5)):
        dormer(m, w, s, 14.35, i == 1)
    # Service lane: long slate range, central gable and restrained windows.
    w = face(m, "w", -324.6, -217.6, -183)
    courses(w, (3.1, 13.6))
    west = [3, 8.2, 13.2, 17.3, 21.6, 26.4, 31.4]
    rows(m, w, west, ((3.6, 2.3), (7.2, 2.3), (10.8, 2.2)), 3, 2.6, 2)
    gable(m, w, 17.3, 5.6, 14.0, 15.4, 18.1, 5.2)
    opening(m, w, 17.3, 14.5, 1.8, 1.5, 2, out=.1)
    for i, s in enumerate((4.6, 10, 24.4, 29.6)):
        dormer(m, w, s, 15.4, i == 2)
    w = face(m, "w", -324.4, -183, -166.8)
    rows(m, w, even(w, 4), ((3.6, 2.2),), 6, 2.4, 2)
    w = face(m, "n", -163, -321.8, -312.6)
    rows(m, w, even(w, 2), ((.6, 2), (4, 2)), 5, 2.6, 2)
    w = face(m, "n", -162.9, -312.6, -305.6)
    plinth(w)
    courses(w, (3.2, 13.6))
    rows(m, w, (3.5,), storeys, 2)
    w = face(m, "w", -309.6, -233, -217.5)
    rows(m, w, even(w, 4), ((4.4, 2), (8.2, 2)), 9, 2.2, 2)
    w = face(m, "s", -217.6, -324.6, -309.6)
    rows(m, w, (10.8,), ((7.2, 2.2), (10.8, 2.1)), 4, 2.6, 2)


def courtyard(m):
    # A light glazed hip over the measured courtyard opening. This roof is
    # newer than the survey, so its eave line and bars are estimates.
    m.cap(ring(-301, -281, -229.6, -215.2), 2.9, pavers("b9b0a0"))
    x0, x1, y0, y1, e, top = -300.3+X, -281.7+X, -228.9+Y, -215.9+Y, 11.0, 13.9
    cx, cy = (x0+x1)/2, (y0+y1)/2
    lo, hi = (cx-2.4, cy, top), (cx+2.4, cy, top)
    A, B, C, D = (x0, y0, e), (x1, y0, e), (x1, y1, e), (x0, y1, e)
    sheet = silvered("608096")
    m.quad(A, B, hi, lo, sheet)
    m.quad(C, D, lo, hi, sheet)
    m.tri(B, C, hi, sheet)
    m.tri(D, A, lo, sheet)
    bar = metal("dfe4e4")
    m.rail([A, B, C, D], .16, bar, 4, True)
    for p, q in ((A, lo), (D, lo), (B, hi), (C, hi), (lo, hi)):
        m.beam(p, q, .12, bar, 4)
    for x in (x0, x1):
        for y in (y0, y1):
            m.beam((x, y, 2.9), (x, y, e), .16, bar, 4)
    if m.detail:
        def mix(p, q, t):
            return tuple(a+(b-a)*t for a, b in zip(p, q))
        for t in (.2, .4, .6, .8):
            for p, q in ((A, B), (D, C)):
                m.beam(mix(p, q, t), mix(lo, hi, t), .055, bar, 4)
        for t in (.25, .5, .75):
            m.beam(mix(A, D, t), lo, .055, bar, 4)
            m.beam(mix(B, C, t), hi, .055, bar, 4)
    m.light(cx, cy, 6, 12, "ffc98a")
    # Dormers looking onto the court from the central range.
    w = face(m, "s", -210.8, -304, -282)
    for i, s in enumerate(even(w, 4)):
        dormer(m, w, s, 15.7, i == 2, 1.7, 1.4, 2.2, -.5)
        opening(m, w, s, 12, 2.2, 1.9, 2, i in (0, 3))
    for side, at in (("e", -301), ("w", -281)):
        w = face(m, side, at, -229.4, -215.4)
        rows(m, w, even(w, 4), ((3.9, 2.2), (7.1, 2.1)), 4 if side == "e" else 7, 1.9, 2)


def roofs(m):
    # Equipment clusters seen in the 2022 overhead view. Sizes are estimated.
    for x, y, z, w, d, h in ((-296.5, -200.5, 14.9, 4, 2.3, 1.7), (-291.6, -200.5, 14.9, 3.4, 2.4, 2.1),
                             (-287.1, -200.4, 14.9, 3, 2.2, 1.6), (-292.6, -175.8, 15, 1.6, 1.6, .8)):
        m.box(x+X, y+Y, z, w, d, h, metal("aeb5b6"), bottom=False)
    # Measured stack on the south range and vents on the front deck.
    m.box(-285.0+X, -236.6+Y, 14, 3.4, 3.8, 5.85, DARK, top="9fb0a5", bottom=False)
    for y in (-185.5, -191):
        m.box(-264.4+X, y+Y, 20.9, 2.2, 1.6, .7, "9a9d9c", bottom=False)
    if m.detail:
        # Low stone copings around broad decks.
        for x0, x1, y0, y1, z in ((-306, -295.2, -198.2, -183, 22.55), (-306, -281.5, -183, -166.2, 15),
                                  (-275, -261.7, -202.8, -194.35, 21.8), (-324.4, -309.3, -183, -166.8, 7.7)):
            m.edge(ring(x0+.15, x1-.15, y0+.15, y1-.15), z+.06, .15, TRIM, 4)


def build(m):
    masses(m)
    tower(m)
    entrance(m)
    front(m)
    other_sides(m)
    courtyard(m)
    roofs(m)
