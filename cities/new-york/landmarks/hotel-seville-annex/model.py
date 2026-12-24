"""The slim, I-shaped Hotel Seville annex, with metal bays between two streets."""
from art import ashlar, brick, edges, glass, metal, window

PLACE = dict(name="Hotel Seville Annex", at=[-73.9859664, 40.7445338], angle=-29.15,
             group="landmark", anchor=[0, 0, 42], view=[-3, -12, 19, 18.95, 47, 63],
             detail=70, replace=[[0, 0, 7, 12]])

RED = brick("a4503f")
PAINTED = brick("9c4a3d")
STRIPE = brick("a9503f")
STONE = ashlar("dccdb2")
TRIM = "e2d4bb"
GREEN = metal("43534f")
RAISED = metal("596a64")
IRON = metal("2f3937")
ROOF = "95806a"
SLATE = "5a595b"
PLANT = metal("a3a6a4")
DARK = glass("46545d")
ROOM = window("847d6e")

TOP = 39.39
DECK = 38.75
FLOOR = 3.35

# Survey outline, squared to the street grid. Counterclockwise from 28th Street.
PLAN = [(-7.65, -30.28), (7.5, -30.28), (7.5, -19), (5.1, -19), (5.1, 21.7),
        (7.45, 21.7), (7.45, 30.4), (-7.83, 30.4), (-7.83, 18.8), (-4.65, 18.8),
        (-4.65, -19), (-7.65, -19)]


def level(k):
    """Floor heights shared by both fronts. The two lowest storeys are taller."""
    return 8.2 + FLOOR*(k-3) if k > 2 else 4.9


def pane(k, bay, side):
    key = (k*127 + bay*59 + side*83) % 509
    return ROOM if (key*key + 23*key) % 97 < 21 else DARK


def sash(m, wall, s, z, w, h, tint, frame=None, out=.05):
    """One opening, with a meeting rail and an optional stone surround."""
    if frame:
        wall.panel(s, z-.3, w+.62, h+.72, frame, out)
        out += .04
    wall.panel(s, z, w, h, tint, out)
    if m.detail:
        wall.panel(s, z+h*.5-.04, w, .08, IRON, out+.03)
        if frame:
            wall.box(s, z+h+.2, w+.9, .32, .2, TRIM, .16)
        wall.box(s, z-.2, w+(.7 if frame else .24), .24, .18, TRIM, .12)


def bay(m, wall, s, width, depth, first, last, number, side, bowed=False):
    """A stack of projecting metal windows. Each storey belongs to one room."""
    shape = ([(-.5, 0), (-.41, .6), (-.18, 1), (.18, 1), (.41, .6), (.5, 0)] if bowed
             else [(-.5, 0), (-.27, 1), (.27, 1), (.5, 0)])
    ring = [wall.xy(s+u*width, v*depth) for u, v in shape]
    bottom, top = level(first)-.35, level(last)+3.12
    m.prism(ring, bottom, top, GREEN, bottom=True)
    faces = [m.wall(a, b) for a, b in zip(ring, ring[1:])]
    panes = faces[1:-1] if bowed else faces
    for k in range(first, last+1):
        z = level(k)
        tint = pane(k, number, side)
        for face in panes:
            w = face.length - .34
            face.panel(face.length/2, z+.72, w, 1.93, tint, .04)
            if m.detail:
                face.panel(face.length/2, z+1.64, w, .08, IRON, .07)
                face.panel(face.length/2, z-.12, w-.08, .56, RAISED, .04)
        if m.detail:
            rim = [wall.xy(s+u*(width+.16), v*(depth+.1)) for u, v in shape]
            m.prism(rim, z+.5, z+.63, RAISED, bottom=True)
    if bowed:
        # Curved cornices divide the 29th Street bays into stacked groups.
        for k in (4, 6, 9):
            rim = [wall.xy(s+u*(width+.6), v*(depth+.38)) for u, v in shape]
            m.prism(rim, level(k)-.36, level(k)-.06, GREEN, bottom=True)


def quoins(m, wall, s, z, top, width=.5):
    wall.panel(s, z, width, top-z, STONE, .04)
    if m.detail:
        n = int((top-z)/.67)
        for i in range(0, n, 2):
            wall.panel(s, z+i*.67, width+.36, .67, STONE, .06)


def cornice(m, wall, dentils):
    n = wall.length
    wall.box(n/2, 38.02, n, .34, .5, GREEN, .19)
    wall.box(n/2, 38.52, n+.1, .92, .4, GREEN, .48)
    wall.box(n/2, 38.92, n+.1, 1.22, .5, RAISED, .63)
    if m.detail:
        for i in range(17):
            wall.box((i+.5)*n/17, 38.24, .3, .5, .28, RAISED, .6)
        if dentils:
            wall.row(34, 37.76, .24, .24, RAISED, out=.1)


def south(m):
    """East 28th Street: rebuilt stone base below nine red-brick storeys."""
    wall = m.wall(PLAN[0], PLAN[1])
    n = wall.length
    wall.panel(n/2, 0, n, 7.6, STONE, .06)
    wall.box(n/2, 7.5, n, .34, .36, TRIM, .19)
    for i, (s, w) in enumerate([(3.1, 2.7), (7.3, 2.5), (11.6, 2.7)]):
        wall.panel(s, .45, w, 6.2, ROOM if i == 1 else DARK, .1)
        wall.panel(s, 3.45, w, .65, IRON, .13)
        if m.detail:
            for t in (-w/6, w/6):
                wall.panel(s+t, .45, .09, 6.2, IRON, .15)
    wall.panel(14.15, 0, 1.15, 3, IRON, .1)
    if m.detail:
        wall.panel(n/2, 0, n, .4, "343536", .15)
        for i in range(1, 11):
            for a, b in ((0, 1.7), (4.5, 6), (8.6, 10.2), (13, n)):
                if b < n or i > 4:
                    wall.panel((a+b)/2, i*.67, b-a, .05, "b7a78e", .09)
    for i, s in enumerate((3.1, 12.1)):
        bay(m, wall, s, 3.2, .85, 3, 11, i, 0)
        for t in (-1.9, 1.9):
            quoins(m, wall, s+t, 7.86, 38)
    for s in (.27, n-.27):
        quoins(m, wall, s, 7.86, 38, .45)
    for k in range(3, 12):
        z = level(k)
        sash(m, wall, 7.45, z+.72, 1.35, 1.93, pane(k, 2, 0), TRIM)
        if k > 4:
            sash(m, wall, 9.32, z+1.15, .52, 1.35, DARK, TRIM if m.detail else None)
    cornice(m, wall, False)


def north(m):
    """East 29th Street: arches and striped base, bowed bays, single crown storey."""
    wall = m.wall(PLAN[6], PLAN[7])
    n = wall.length
    left, middle, right = 4.35, 8.35, 12.35
    wall.panel(n/2, 0, n, 11.15, STONE, .05)
    wall.box(n/2, .95, n, .22, .24, TRIM, .12)
    # Red courses run in the stone field between the bays and at both ends.
    for i in range(7):
        z = 5.75 + i*.72
        for a, b in ((.75, 2.45), (6.15, 7.2), (9.5, 10.55), (14.2, 14.75)):
            wall.panel((a+b)/2, z, b-a, .32, STRIPE, .08)
    for i, s in enumerate((left, middle, right)):
        wall.arch(s, 1.45, 2.75, 3.4, TRIM, .09, 10 if m.detail else 6)
        wall.arch(s, 1.45, 2.05, 2.98, ROOM if i < 2 else DARK, .13, 10 if m.detail else 6)
        wall.panel(s, .18, 1.6, .62, DARK, .1)
        if m.detail:
            wall.box(s, 4.35, .42, .4, .65, TRIM, .2)
            wall.panel(s, 3.05, 2.05, .1, IRON, .16)
            wall.box(s, 1.3, 2.5, .3, .2, TRIM, .17)
    for s, w in ((left, 4), (middle, 2.4), (right, 4)):
        deep = .75 if s == middle else 1.35
        wall.box(s, 4.95, w, deep, .22, TRIM, deep/2+.03)
        wall.panel(s, 5.17, w-.1, .72, metal("6f7774") if not m.detail else IRON, deep-.04)
        if m.detail:
            for i in range(int(w/.2)):
                wall.panel(s-w/2+.15+i*.2, 5.22, .1, .58, STONE, deep-.01)
    # Plain oval bosses stand in for the carved cartouches.
    if m.detail:
        for s in (6.65, 10.05):
            m.ellipsoid(*wall.xy(s, .08), 8.75, .46, .22, 1.7, TRIM, 10, 6, wall.angle)
    wall.box(n/2, 11.05, n, .7, .34, TRIM, .36)
    if m.detail:
        wall.row(30, 10.8, .25, .22, TRIM, out=.12)
    for i, s in enumerate((left, right)):
        bay(m, wall, s, 3.25, 1.05, 2, 11, i, 1, True)
        for t in (-1.9, 1.9):
            quoins(m, wall, s+t, 11.39, 37.7)
    for s in (.27, n-.27):
        quoins(m, wall, s, 11.39, 37.7, .45)
    for k in range(2, 12):
        z = level(k)
        sash(m, wall, middle, z+.72, 1.4, 1.93, pane(k, 2, 1), TRIM, .1 if k < 4 else .05)
        sash(m, wall, 1.55, z+1.15, .5, 1.35, DARK, TRIM if m.detail else None,
             .1 if k < 4 else .05)
    # The top storey is set apart by a flat stone course.
    for a, b in ((.5, 2.2), (6.5, 10.2), (14.5, n-.5)):
        wall.panel((a+b)/2, level(11)-.12, b-a, .32, TRIM, .15)
    cornice(m, wall, True)


def flank(m, a, b, bays, singles, pairs, side):
    """Painted light-court wall with angled bays and plain stone-silled windows."""
    wall = m.wall(a, b)
    for i, s in enumerate(bays):
        bay(m, wall, s, 3.5, .8, 2 if side == 2 else 3, 11, i, side)
    for k in range(1, 12):
        z = level(k) if k > 1 else .9
        for i, s in enumerate(singles):
            sash(m, wall, s, z+.75, 1.15, 1.85, pane(k, 5+i, side))
        for s in pairs:
            for t in (-.55, .55):
                sash(m, wall, s+t, z+1.1, .56, 1.4, DARK)


def roof(m):
    inner = []
    for i, (x, y) in enumerate(PLAN):
        (px, py), (nx, ny) = PLAN[i-1], PLAN[(i+1) % len(PLAN)]
        # Inward normals of the two adjoining, axis-aligned edges.
        dx = -1 if y > py else 1 if y < py else -1 if ny > y else 1
        dy = 1 if x > px else -1 if x < px else 1 if nx > x else -1
        inner.append((x+dx*.3, y+dy*.3))
    m.cap(inner, DECK, ROOF)
    for (a, b), (c, d) in zip(edges(PLAN), edges(inner)):
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), TRIM)
        m.quad((*d, DECK), (*c, DECK), (*c, TOP), (*d, TOP), PAINTED)
    # Party parapet across the waist, stair heads, lift room and plant.
    m.box(.22, .85, DECK, 9.1, .3, .75, TRIM, bottom=False)
    for x, y, w, d, h, tint, top in [
            (-1.25, 17.1, 2.2, 3.1, 2.7, PAINTED, SLATE),
            (3.45, 18.9, 2.6, 2.6, 2.5, PAINTED, SLATE),
            (-1.1, -22.4, 2.2, 3.9, 2.7, PAINTED, SLATE),
            (-1.95, -2.0, 4.6, 4.1, 1.5, PAINTED, SLATE),
            (-1.9, -8.2, 2.6, 1.7, 1.3, PLANT, PLANT),
            (-1.4, -11.2, 3.0, 1.9, 1.5, PLANT, PLANT),
            (-1.5, 26.3, 3.1, 1.3, 1.2, PLANT, PLANT),
            (2.0, 26.6, 3.0, 1.3, 1.1, PLANT, PLANT),
            (1.55, -14.2, .5, 17.5, .6, metal("7f6c61"), metal("8d7a6c"))]:
        m.box(x, y, DECK, w, d, h, tint, top=top, bottom=False)
        if m.detail and tint is PAINTED:
            m.box(x, y, DECK+h, w+.2, d+.2, .12, TRIM, top=SLATE)
    if m.detail:
        for x in (-2.5, -1.3):
            m.column(x, -8.2, DECK+1.3, .48, .1, IRON, 12)
        m.box(-1.25, 15.5, DECK, .9, .12, 2.05, IRON)
        m.box(-1.1, -20.4, DECK, .9, .12, 2.05, IRON)
    for x, y in [(-.8, 6.4), (1.5, 6.0), (-4.6, -25.4), (2.8, -25.2), (-.9, -16.7)]:
        m.column(x, y, DECK, .16, 1.0, PLANT, 6)
        if m.detail:
            m.column(x, y, DECK+1, .3, .2, PLANT, 8)


def build(m):
    m.prism(PLAN, 0, TOP, PAINTED, cap=False)
    # Unpainted facing on the two street fronts.
    for a, b in ((PLAN[0], PLAN[1]), (PLAN[6], PLAN[7])):
        wall = m.wall(a, b)
        wall.panel(wall.length/2, 7.6, wall.length, 30.6, RED, .02)
    south(m)
    north(m)
    # Distances run south along the plaza side and north along the hotel side.
    flank(m, PLAN[9], PLAN[10], (5.8, 17.3, 28.8), (13.6, 24.2, 35.4), (9.8, 21.7, 32.6), 2)
    flank(m, PLAN[3], PLAN[4], (9.1, 28.0), (4.3, 15.4, 22.4, 34.5), (12.6, 18.9, 31.4), 3)
    roof(m)
