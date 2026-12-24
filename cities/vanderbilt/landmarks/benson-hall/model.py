"""Benson Hall, Vanderbilt University. Science Hall (1880) joined to Old Central (about 1859).

Local axes follow the building, 25 degrees counterclockwise of east/north:
+X is the tower front, +Y the north end. Plan and roof levels come from USGS
lidar. Window, trim and porch sizes are estimates.
"""
from details import shrub
from art import ashlar, brick, convex_parts, glass, rectangle, shingle, standing_seam, window

PLACE = dict(name="Benson Hall", at=[-86.80208883, 36.14709081], angle=25,
             group="attraction", view=[-4, -1, 11, 19.1, 60, -92], detail=60,
             anchor=[11.45, -.9, 33.5], replace=[],
             area=[(16.1, -14.3), (16.1, 12.6), (-32.1, 12.6), (-32.1, -14.3)])

RED, OLD = brick("b3573c"), brick("a5553d")
STONE, TRIM, SHADE = ashlar("cdc5b3"), "ddd4c0", "b9ae98"
SLATE, RIB, DECK, TIN = shingle("7d8589"), "b2b5b1", "b4bbb6", standing_seam("9ba1a1")
SASH, DARK, LIT = "6f2a2b", glass("3a4a55"), window("e9b56b")

WALL = [(15.2, -13.4), (15.2, -2.6), (13.9, -2.6), (13.9, .8), (15.2, .8), (15.2, 11.8),
        (3.1, 11.8), (3.1, 4.6), (-14, 4.6), (-14, -6.15), (3.1, -6.15), (3.1, -13.4)]
EAVE = [(16.1, -14.3), (16.1, -1.9), (13.8, -1.9), (13.8, .1), (16.1, .1), (16.1, 12.6),
        (2.25, 12.6), (2.25, 5.45), (-14, 5.45), (-14, -7), (2.25, -7), (2.25, -14.3)]
LOW = [(15, -13.6), (15, -2.5), (13.5, -2.5), (13.5, .6), (15, .6), (15, 11.9),
       (2.9, 11.9), (2.9, 4.7), (-14, 4.7), (-14, -6.2), (2.9, -6.2), (2.9, -13.6)]
TOP = [(14.1, -12.7), (14.1, -3.6), (13, -3.6), (13, 1.7), (14.1, 1.7), (14.1, 11.1),
       (3.9, 11.1), (3.9, 3.5), (-14, 3.5), (-14, -5.1), (3.9, -5.1), (3.9, -12.7)]
CX, CY = 11.45, -.95                      # tower centre


def pane(key):
    """About one room in five is occupied. The same rooms at both scales."""
    return LIT if (key*37+key*key*11) % 23 in (1, 5, 8, 14) else DARK


def opening(w, s, z, wide, h, key, arched=False, head=0, tint=None):
    m, fill = w.model, tint or pane(key)
    if not m.detail:
        if head:
            w.panel(s, z+h-.25, wide+.6, .55, TRIM, .05)
        w.panel(s, z, wide, h, fill, .09)
        return
    shape = (lambda *a: w.arch(*a, n=6)) if arched else w.panel
    if head:
        if arched:
            w.arch(s, z+h*.62, wide+.56, h*.38+.3, TRIM, .06, 6)
        else:
            w.box(s, z+h-.42, wide+.72, .16, .8, TRIM, .05)
    shape(s, z-.05, wide+.16, h+.12, SASH if tint is None else TRIM, .14)
    shape(s, z+.04, wide-.08, h-.08, fill, .16)
    w.panel(s, z+.04, .06, h-.12, SASH, .175)
    w.panel(s, z+h*.5, wide-.08, .08, SASH, .175)
    w.box(s, z-.2, wide+.42, .3, .17, TRIM, .08)


def gable(m, x0, x1, y0, y1, z, top, along_x, ridge, tint, wall, hip0=0, hip1=0):
    """Pitched roof with a chosen ridge line. Either end can be hipped back."""
    if along_x:
        p, q = (x0+hip0, ridge, top), (x1-hip1, ridge, top)
        a, b, c, d = (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)
    else:
        p, q = (ridge, y0+hip0, top), (ridge, y1-hip1, top)
        a, b, c, d = (x1, y0, z), (x1, y1, z), (x0, y1, z), (x0, y0, z)
    m.quad(a, b, q, p, tint)
    m.quad(c, d, p, q, tint)
    m.tri(b, c, q, tint if hip1 else wall)
    m.tri(d, a, p, tint if hip0 else wall)


def soffit(m, ring, z):
    """Underside of an overhanging eave, facing down."""
    for part in convex_parts(ring):
        for i in range(1, len(part)-1):
            m.tri(*[(*part[j], z) for j in (0, i+1, i)], SHADE)


def dormer(m, w, s, wide, z=14.75, top=17.65, deep=1.9, key=0):
    """A pedimented window standing on the cornice, with side lights if wide."""
    mid = 1.75 if wide > 3 else wide
    spring = 16.7
    if wide > 3:
        w.box(s, z, wide, deep, spring-z-.12, TRIM, -deep/2+.12, top=RIB)
        w.box(s, spring-.2, wide+.35, deep, .2, SHADE if m.detail else TRIM, -deep/2+.2)
    w.box(s, z, mid, deep, spring-z, TRIM, -deep/2+.2)
    a, b, c = (w.pt(s-mid/2-.22, spring-.12, .42), w.pt(s+mid/2+.22, spring-.12, .42),
               w.pt(s, top, .42))
    d, e, f = (w.pt(s-mid/2-.22, spring-.12, -deep), w.pt(s+mid/2+.22, spring-.12, -deep),
               w.pt(s, top, -deep))
    m.tri(a, b, c, TRIM)
    m.quad(b, e, f, c, SLATE)
    m.quad(d, a, c, f, SLATE)
    m.quad(d, e, b, a, SHADE)
    if m.detail:
        w.arch(s, z+.4, .85, 1.75, pane(key), .26, 6)
        if wide > 3:
            for t in (-1.35, 1.35):
                w.panel(s+t, z+.45, .5, 1.1, pane(key+t), .17)
        for i, j in ((a, c), (c, b)):
            m.beam(i, j, .09, TRIM, 4)
    else:
        w.panel(s, z+.4, .8, 1.6, pane(key), .26)


def science_hall(m):
    # Rusticated basement, water table, brick storeys, frieze and deep eaves.
    base = [(x+(.12 if x > 9 else -.12)*(x != -14), y+(.12 if y > 0 else -.12)) for x, y in WALL]
    m.prism(base, -1.6, 3.0, STONE, TRIM)
    m.prism(WALL, 3.0, 13.55, RED, cap=False)
    m.prism(WALL, 13.55, 14.25, TRIM, cap=False)
    m.prism(EAVE, 14.25, 14.72, TRIM, bottom=False)
    soffit(m, EAVE, 14.25)
    walls = m.walls(WALL)
    if m.detail:
        for i, w in enumerate(walls):
            if i in (1, 2, 3, 8):
                continue
            n = round(w.length/.92)
            for j in range(n):
                w.box(w.length*(j+.5)/n, 13.8, .2, .72, .45, TRIM, .36)

    # The two front pavilions: three tall openings below a ganged group of four.
    for i, centre, key in ((0, 5.4, 1), (4, 5.5, 31)):
        w = walls[i]
        for j, t in enumerate((-3.6, 0, 3.6)):
            opening(w, centre+t, .55, 1.25, 1.85, key+j, True, tint=glass("5b3537"))
            opening(w, centre+t, 4.15, 1.3, 3.6, key+j+3, head=1)
        w.box(centre, 12.1, 8.1, .2, .85, TRIM, .06)
        w.box(centre, 8.62, 8.1, .42, .32, TRIM, .14)
        if m.detail:
            w.box(centre, 12.95, 8.3, .4, .16, TRIM, .12)
            for t in (-3.3, -1.1, 1.1, 3.3):
                w.box(centre+t, 13.2, 1.3, .06, .2, SHADE, .02)
            for t in (-3.4, -1.13, 1.13, 3.4):
                w.box(centre+t, 8.35, .3, .3, .28, TRIM, .12)
            for t in (-3.8, -1.9, 0, 1.9, 3.8):
                w.box(centre+t, 11.3, .56, .16, .8, TRIM, .06)
        for j, t in enumerate((-2.85, -.95, .95, 2.85)):
            opening(w, centre+t, 9.0, 1.1, 3.1, key+j+8)

    # Recessed entrance bay beneath the tower.
    w = walls[2]
    s = w.length/2
    w.panel(s, 13.5, w.length, 1.3, RED, .02)
    if m.detail:
        w.arch(s, 3.1, 2.75, 4.85, STONE, .08, 10)
        w.arch(s, 3.1, 1.75, 4.1, SASH, .16, 10)
        w.arch(s, 6.25, 1.5, .85, glass("6a5a4a"), .19, 8)
        for t in (-.4, .4):
            w.panel(s+t, 3.5, .56, 2.3, window("d59a59"), .19)
        w.arch(s, 11.2, 1.75, 2.05, TRIM, .07, 10)
        w.panel(s, 11.55, w.length, .3, TRIM, .06)
        w.arch(s, 8.9, 1.15, 2.5, SASH, .11, 8)
        w.arch(s, 9.0, .98, 2.35, pane(5), .14, 8)
        w.arch(s, 11.75, .95, .95, DARK, .14, 10)
        w.box(s, 8.6, 1.9, .3, .22, TRIM, .1)
    else:
        w.panel(s, 3.1, 2.6, 4.3, STONE, .07)
        w.panel(s, 3.1, 1.7, 3.8, SASH, .12)
        w.panel(s, 11.5, 1.9, 1.5, TRIM, .07)
        w.panel(s, 9.0, 1.0, 2.4, pane(5), .12)

    # Ends and rear. Arched sashes line up with the surveyed dormers.
    rows = ((.6, 1.7, False), (4.2, 3.1, True), (9.0, 2.9, True))
    plan = {11: (2.5, 9.3), 5: (2.8, 9.6), 6: (3.8,), 10: (4.1,),
            7: (3.6, 6.9, 10.2, 13.5), 9: (3.4, 6.7, 10.0, 13.3)}
    for i, places in plan.items():
        for j, s in enumerate(places):
            for k, (z, h, arched) in enumerate(rows):
                opening(walls[i], s, z, 1.05, h, i*13+j*5+k*3, True, head=arched)

    # Steep slate mansard around a pale, almost flat roof.
    for k in range(12):
        n = (k+1) % 12
        if k != 8:                       # the west end is a brick parapet
            m.quad((*LOW[k], 14.72), (*LOW[n], 14.72), (*TOP[n], 17.9), (*TOP[k], 17.9), SLATE)
    m.cap(TOP, 17.95, DECK)
    west = [(4.6, 13.5), (4.6, 14.95), (3.6, 18.15), (-5.2, 18.15), (-6.15, 14.95), (-6.15, 13.5)]
    for x, flip in ((-14.04, 0), (-13.6, 1)):
        pts = [(x, y, z) for y, z in west]
        for i in range(1, 5):
            m.tri(*((pts[0], pts[i], pts[i+1]) if not flip else (pts[0], pts[i+1], pts[i])), RED)
    for a, b in zip(west[1:4], west[2:5]):
        m.beam((-13.82, *a), (-13.82, *b), .26, TRIM, 4)
    if m.detail:
        for a, b in zip(TOP, TOP[1:]+TOP[:1]):
            if a[0] != -14 or b[0] != -14:
                m.beam((*a, 17.97), (*b, 17.97), .13, RIB, 4)
        for k in (0, 1, 4, 5, 6, 7, 10, 11):
            m.beam((*LOW[k], 14.72), (*TOP[k], 17.95), .12, RIB, 4)
    top = m.walls(WALL)
    dormer(m, top[0], 5.5, 3.8, key=3)
    dormer(m, top[4], 5.45, 3.8, key=7)
    for i, s, key in ((11, 2.5, 11), (11, 9.3, 12), (5, 2.8, 14), (5, 9.6, 15),
                      (6, 3.8, 17), (10, 4.1, 18), (7, 1.8, 20), (9, 15.3, 21)):
        dormer(m, top[i], s, 1.7, key=key)

    # Surveyed roof pieces: end stacks, monitor and the tall rear chimney.
    for y in (11.35, -13.0):
        m.box(9, y, 14.7, 2, .95, 3.75, RED, top=TRIM)
    m.box(-6.45, -.95, 17.95, 3.3, 2.1, .45, RIB)
    gable(m, -8.1, -4.8, -2, .1, 18.4, 18.85, True, -.95, glass("8296a0"), RIB)
    m.box(-12.35, -.95, 17.95, 1.75, 1.75, 4.45, RED, top=False)
    m.box(-12.35, -.95, 17.95, 2.05, 2.05, .7, RED, top=TRIM)
    m.box(-12.35, -.95, 22.4, 2.25, 2.25, .95, RED, top=False)
    m.box(-12.35, -.95, 23.35, 2.4, 2.4, .25, TRIM, top="4a4744")


def tower(m):
    side = 4.8
    front = m.walls(rectangle(CX+.05, CY, side, side))
    m.prism(rectangle(CX+.05, CY, side, side), 14.2, 21.0, RED, cap=False)
    m.prism(rectangle(CX+.05, CY, side, side), 21.0, 21.55, TRIM, cap=False)
    m.box(CX+.05, CY, 21.55, 5.5, 5.5, .25, SHADE, top=False)
    m.box(CX+.05, CY, 21.8, 6.05, 6.05, .38, TRIM)
    for f, w in enumerate(front):
        s = side/2
        w.box(s, 18.1, 3.5, .22, .2, TRIM, .06)
        w.panel(s, 18.3, 3.3, 2.7, TRIM, .05)
        for j, t in enumerate((-1.05, 0, 1.05)):
            w.panel(s+t, 18.45, .56, 2.3, pane(40+f*3+j), .1)
        if f == 1:                       # paired arches in the front stage
            for j, t in enumerate((-.85, .85)):
                if m.detail:
                    w.arch(s+t, 15.6, 1.6, 2.1, TRIM, .06, 8)
                    w.arch(s+t, 14.85, 1.0, 2.55, pane(52+j), .12, 8)
                else:
                    w.panel(s+t, 15.6, 1.5, 2.0, TRIM, .06)
                    w.panel(s+t, 14.85, .95, 2.4, pane(52+j), .11)
            w.panel(s, 15.6, side, .28, TRIM, .045)
        if m.detail:
            for t in (-2.15, -1.3, -.45, .45, 1.3, 2.15):
                w.box(s+t, 21.1, .2, .5, .5, TRIM, .25)
    # Straight tapering slate spire. The flat lantern cap is the survey's high point.
    m.prism(rectangle(CX, CY, 4.8, 4.8), 22.18, 30.35, SLATE, cap=False,
            roof=rectangle(CX, CY, 1.12, 1.12))
    m.box(CX, CY, 30.2, 1.45, 1.45, .3, TRIM)
    m.box(CX, CY, 30.5, 1.0, 1.0, 1.05, TRIM, top=False)
    m.box(CX, CY, 31.55, 1.4, 1.4, .25, TRIM)
    m.prism(rectangle(CX, CY, 1.1, 1.1), 31.8, 32.05, TRIM, roof=rectangle(CX, CY, .3, .3))
    m.column(CX, CY, 32.0, .14, .75, TRIM, 6, 0)
    for sx in (-1, 1):
        for sy in (-1, 1):
            x, y = CX+.05+sx*2.28, CY+sy*2.28
            m.box(x, y, 22.18, .8, .8, 1.75, TRIM)
            m.prism(rectangle(x, y, .8, .8), 23.93, 24.7, TRIM, roof=rectangle(x, y, .22, .22))
            m.column(x, y, 24.7, .16, 1.05, TRIM, 6, 0)
    for f, w in enumerate(front):
        s = side/2
        w.box(s, 22.18, 1.7, 1.9, 2.1, TRIM, -.8)
        a, b, c = w.pt(s-1.1, 24.1, .3), w.pt(s+1.1, 24.1, .3), w.pt(s, 25.8, .3)
        d, e, g = w.pt(s-1.1, 24.1, -1.7), w.pt(s+1.1, 24.1, -1.7), w.pt(s, 25.8, -1.7)
        m.tri(a, b, c, TRIM)
        m.quad(b, e, g, c, SLATE)
        m.quad(d, a, c, g, SLATE)
        if m.detail:
            w.arch(s, 22.5, .95, 2.35, pane(60+f), .33, 8)
            m.beam(a, c, .1, TRIM, 4)
            m.beam(c, b, .1, TRIM, 4)
        else:
            w.panel(s, 22.5, .85, 1.5, pane(60+f), .2)


def steps(m):
    """Broad straight flight to the raised front door, between sloping cheeks."""
    m.box(14.7, -.9, -1.2, 1.7, 4.2, 4.3, "d8cfbd")
    n = 18 if m.detail else 5
    for i in range(n):
        x0 = 15.5+5.4*i/n
        m.box(x0+2.7/n, -.9, -1.2, 5.4/n, 4.2, 1.2+3.1*(1-(i+.6)/n), "d8cfbd", bottom=False)
    for y in (-3.3, 1.5):
        ring = [(15.2, 3.45), (15.8, 3.45), (20.9, .6), (20.9, -1.2), (15.2, -1.2)]
        for d, flip in ((-.27, 0), (.27, 1)):
            p = [(x, y+d, z) for x, z in ring]
            for i in range(1, 4):
                m.tri(*((p[0], p[i+1], p[i]) if not flip else (p[0], p[i], p[i+1])), STONE)
        for (a, b), (c, d) in zip(ring, ring[1:3]+[ring[3]]):
            m.quad((a, y-.27, b), (c, y-.27, d), (c, y+.27, d), (a, y+.27, b), TRIM)


def planting(m):
    """Low shrubs that the survey records on both sides of the front stair."""
    for x, y, h in ((17.6, 2.9, .9), (18.9, 3.9, 1.0), (20.3, 3.0, 1.2), (17.5, 4.6, 1.1),
                    (17.4, -4.7, 1.3), (18.8, -4.6, 1.1)):
        shrub(m, x, y, -.1, h/1.5, "587f4b", 8 if m.detail else 5)


def old_central(m):
    """Low-roofed brick villa on higher ground, with its corner porch."""
    plan = [(-31.7, -6.6), (-25.7, -6.6), (-25.7, -5.6), (-22.2, -5.6), (-22.2, -2.2),
            (-16.4, -2.2), (-16.4, 12), (-21.9, 12), (-21.9, 5.6), (-29, 5.6),
            (-29, 7.7), (-31.7, 7.7)]
    roof = [(-32.1, -7), (-25.3, -7), (-25.3, -6), (-21.8, -6), (-21.8, -2.6), (-16, -2.6),
            (-16, 12.4), (-25.5, 12.4), (-25.5, 8.05), (-32.1, 8.05)]
    m.prism(plan, .6, 3.1, STONE, cap=False)
    m.prism(plan, 3.1, 11.0, OLD, cap=False)
    m.prism(roof, 11.0, 11.62, TRIM, TIN)
    soffit(m, roof, 11.0)
    gable(m, -32.1, -25.3, -7, 6.2, 11.62, 13.4, False, -28.8, TIN, OLD, hip1=4.4)
    gable(m, -28.8, -16, -2.6, 5.9, 11.62, 13.4, True, 1.5, TIN, OLD)
    gable(m, -22.2, -16, 1.5, 12.4, 11.62, 13.25, False, -19.1, TIN, OLD)
    for x, y, w, d in ((-28.4, -.1, 1.7, .8), (-19.6, 9.4, 1.1, .8), (-17.1, 1.0, .8, 1.2)):
        m.box(x, y, 11.7, w, d, 3.35, OLD, top=False)
        m.box(x, y, 15.05, w+.2, d+.2, .2, TRIM, top="4a4744")
    walls = m.walls(plan)
    if m.detail:
        for i in (0, 2, 4, 5, 6, 11):    # raking trim and paired eaves brackets
            w = walls[i]
            for s in (.35, w.length-.35):
                w.box(s, 10.45, .24, .4, .58, TRIM, .2)
        for y, x0, x1, xr, z in ((12.42, -16, -22.2, -19.1, 13.25), (-7.02, -32.1, -25.3, -28.8, 13.4)):
            m.beam((x0, y, 11.65), (xr, y, z), .16, TRIM, 4)
            m.beam((xr, y, z), (x1, y, 11.65), .16, TRIM, 4)
    layout = {0: (1.7, 4.3), 2: (1.75,), 4: (3.0,), 5: (5.0, 8.3, 11.6), 6: (2.75,),
              7: (3.0,), 8: (1.8, 5.2), 11: (2.0, 5.4, 8.9, 12.3)}
    for i, places in layout.items():
        for j, s in enumerate(places):
            for k, (z, h) in enumerate(((3.95, 2.7), (7.95, 2.2))):
                opening(walls[i], s, z, .95, h, 70+i*7+j*5+k*2, True, head=1)

    # Two-storey corner porch. Deck, posts, scalloped arches and balusters.
    deck = [(-25.2, 5.6), (-21.9, 5.6), (-21.9, 12), (-25.2, 12)]
    arm = [(-29, 5.6), (-25.2, 5.6), (-25.2, 7.8), (-29, 7.8)]
    for z, t in ((2.85, .3), (6.95, .35)):
        for r in (deck, arm):
            m.prism(r, z, z+t, TRIM, "a99e8b", bottom=z > 3)
    runs = [((-22.0, 11.85), (-25.05, 11.85), 2), ((-25.05, 11.85), (-25.05, 7.65), 3),
            ((-25.05, 7.65), (-28.9, 7.65), 3)]
    for a, b, bays in runs:
        w = m.wall(a, b)
        step = w.length/bays
        w.panel(w.length/2, 1.2, w.length, 1.65, "8d8475", .0)
        for floor, top, stage in ((3.15, 6.95, 0), (7.3, 11.0, 1)):
            for j in range(bays+1):
                if j or a == runs[0][0]:
                    w.box(j*step, floor, .24, .24, top-floor, TRIM)
            w.box(w.length/2, top-.4, w.length, .16, .4, TRIM)
            for j in range(bays):
                s = (j+.5)*step
                if stage == 0 and a == runs[1][0] and j == 1:
                    continue             # stair opening
                w.box(s, floor+.95, step-.24, .16, .12, TRIM)
                if m.detail:
                    w.box(s, floor+.12, step-.24, .12, .1, TRIM)
                    for q in range(5):
                        w.box(s+(q-2)*(step-.3)/5, floor+.2, .11, .11, .76, TRIM, top=False)
                else:
                    w.panel(s, floor+.35, step-.24, .35, TRIM, 0)
            if m.detail:
                for j in range(bays):
                    for sgn, end in ((1, j*step+.12), (-1, (j+1)*step-.12)):
                        p = [w.pt(end, top-.4), w.pt(end+sgn*.62, top-.4), w.pt(end, top-1.15)]
                        m.tri(*p, TRIM)
                        m.tri(*p[::-1], TRIM)
    for i in range(6 if m.detail else 3):
        n = 6 if m.detail else 3
        m.box(-25.35-(i+.5)*1.8/n, 9.75, .9, 1.8/n, 1.3, 2.2*(1-(i+.4)/n), "b9ae98", bottom=False)

    # Low link to Science Hall and the raised walk between the buildings.
    m.box(-15.2, -.75, .6, 2.6, 2.5, 10.2, OLD, top=False)
    m.box(-15.2, -.75, 10.8, 2.5, 2.8, .4, TRIM, top=TIN)
    m.box(-15.2, 5, .6, 2.4, 8, 2.5, STONE, top="b7a18e")
    m.box(-15.2, -4.6, .6, 2.4, 5, 2.55, STONE, top="b7a18e")


def build(m):
    science_hall(m)
    tower(m)
    steps(m)
    planting(m)
    old_central(m)
