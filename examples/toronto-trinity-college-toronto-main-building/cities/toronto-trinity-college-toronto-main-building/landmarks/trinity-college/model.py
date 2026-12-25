"""Trinity College, 6 Hoskin Avenue, Toronto.

Local axes follow the surveyed wings: Hoskin Avenue lies on the south (-Y) side.
Plan breaks follow City massing record 724. Upper stages are visual estimates.
"""
from math import cos, hypot, pi, sin, tau
from art import (ashlar, circle, glass, metal, pavement, pavers, rectangle, shingle,
                 standing_seam, warm)

GRADE = .1
WALK = "b9b2a3"

SOUTH = [(-32.4, -34.7), (-28.2, -34.7), (-28.2, -37.1), (-20.8, -37.1), (-20.8, -34.7),
         (-8.2, -34.7), (-8.2, -37.05), (12.15, -37.05), (12.15, -34.7), (24.2, -34.7),
         (24.2, -37.5), (32.5, -37.5), (32.5, -35.4), (43.1, -35.4), (43.1, -32.45),
         (45.5, -32.45), (45.5, -26.25), (43.85, -26.25), (43.85, -23.5), (7.6, -23.5),
         (7.6, -21.1), (-3.85, -21.1), (-3.85, -23.7), (-32.4, -23.7)]
CHAPEL = [(-47.45, -61.2), (-42.4, -61.2), (-40.6, -64.4), (-39.2, -65.25), (-35.3, -65.25), (-33.9, -64.4),
          (-32.1, -61.2), (-32.1, -52.8), (-27.3, -52.8), (-27.3, -47.2), (-32.4, -47.2),
          (-32.4, -23.6), (-42.4, -23.6), (-42.4, -43.8), (-47.45, -43.8)]
CONNECTOR = [(-41, -23.6), (-27.8, -23.6), (-27.8, -20), (-25.2, -20), (-25.2, -14.6),
             (-28.1, -14.6), (-28.1, -6.5), (-41, -6.5)]
HALL = [(-47.2, -6.5), (-21.5, -6.5), (-21.5, -2.6), (-24.1, -2.6), (-23.8, 19.2),
        (-21, 19.2), (-21, 23.3), (-25.1, 23.3), (-25.1, 29.7), (-27.1, 29.7),
        (-27.1, 33.5), (-47, 33.5)]
NORTH = [(-47, 33.5), (33.3, 33.2), (33.3, 44.9), (-47, 45.2)]
EAST = [(17.1, -23.5), (29.2, -23.5), (29.2, -15.2), (31, -15.2), (31, 10.3), (27.9, 10.3),
        (27.9, 33.2), (18.5, 33.2), (18.4, 17.5), (16.3, 17.5), (16.3, 9.3), (17.5, 9.3)]

PLACE = dict(name="Trinity College", at=[-79.3957, 43.6654], angle=16.4, group="attraction",
             view=[0, -12, 8, 18.3, 55, -28], detail=95,
             replace=[SOUTH, CHAPEL, CONNECTOR, HALL, NORTH, EAST],
             lot=dict(ground=[-48.2, -68, 46.6, 46.4],
                      driveway=dict(path=[[1.9, -39.8], [1.9, -67.9]], width=4.2, color="b9b2a3")))

STONE = ashlar("8f8370")
DARK = ashlar("6f675b")
TRIM = ashlar("c9b994")
PALE = ashlar("aaa18d")
SLATE = shingle("76857b")
COPPER = standing_seam("70b49a")
VERDIGRIS = metal("7cc3aa")
LOUVRE = metal("2f5148")
PANE = glass("3b4852")
LEAD = metal("55585a")
FLAT = "8b8983"
WOOD = metal("6d4429")


def lamp(seed):
    """The same scattered rooms are occupied near and far."""
    return (seed*37+seed*seed*11) % 29 < 5


def window(m, wall, s, z, w, h, seed, out=.09, lights=2, trim=TRIM):
    if m.detail:
        wall.panel(s, z-.17, w+.38, h+.36, trim, out-.045)
    wall.panel(s, z, w, h, warm("777264") if lamp(seed) else PANE, out)
    if m.detail:
        for i in range(1, lights):
            wall.panel(s-w/2+w*i/lights, z, .11, h, trim, out+.035)
        if h > 1.7:
            wall.panel(s, z+h*.58, w, .11, trim, out+.035)


def bays(m, a, b, spots, floors, seed, lights=2):
    wall = m.wall(a, b)
    for f, (z, w, h) in enumerate(floors):
        for i, s in enumerate(spots):
            window(m, wall, s, z, w, h, seed+f*13+i*5, lights=lights)
    return wall


def even(length, n, margin=1.2):
    return [margin+(length-2*margin)*(i+.5)/n for i in range(n)]


def ridge(m, x0, y0, x1, y1, eave, top, axis, tint=STONE, ends=(True, True), over=.32):
    """Gabled slate roof with masonry verges and a copper ridge roll."""
    if axis == "x":
        c, half, lo, hi = (y0+y1)/2, (y1-y0)/2, x0, x1
        p = lambda t, s, z: (t, c+s, z)
    else:
        c, half, lo, hi = (x0+x1)/2, (x1-x0)/2, y0, y1
        p = lambda t, s, z: (c-s, t, z)
    e, drop = half+over, over*(top-eave)/half
    m.quad(p(lo, -e, eave-drop), p(hi, -e, eave-drop), p(hi, 0, top), p(lo, 0, top), SLATE)
    m.quad(p(hi, e, eave-drop), p(lo, e, eave-drop), p(lo, 0, top), p(hi, 0, top), SLATE)
    if ends[0]:
        m.tri(p(lo, half, eave), p(lo, -half, eave), p(lo, 0, top), tint)
    if ends[1]:
        m.tri(p(hi, -half, eave), p(hi, half, eave), p(hi, 0, top), tint)
    if m.detail:
        m.beam(p(lo, 0, top+.03), p(hi, 0, top+.03), .13, VERDIGRIS, 3)
        for t, end in ((lo, ends[0]), (hi, ends[1])):
            if end:
                for s in (-half, half):
                    m.beam(p(t, s, eave+.05), p(t, 0, top+.12), .2, TRIM, 4)


def shell(m, ring, top, tint=STONE, cap=False):
    m.prism(ring, 0, top, tint, cap=cap)
    if m.detail:
        for wall in m.walls(ring):
            wall.panel(wall.length/2, 0, wall.length, .62, DARK, .05)


def pinnacle(m, x, y, z, h, r=.42, tint=DARK):
    n = 4 if not m.detail else 6
    m.column(x, y, z, r, h*.42, tint, n, cap=False)
    m.column(x, y, z+h*.42, r*1.15, h*.58, tint, n, 0)
    if m.detail:
        m.box(x, y, z+h*.86, r*1.15, r*1.15, r*.6, tint)


def turret(m, x, y, r, shaft, top, base=0):
    """Octagonal stair turret with the college's swelling stone cap."""
    n = 8 if m.detail else 6
    m.column(x, y, base, r, shaft-base, STONE, n, cap=False, phase=pi/8)
    h = top-shaft
    m.lathe(x, y, [(r*1.16, shaft), (r*1.12, shaft+h*.17), (r*.74, shaft+h*.5), (r*.2, shaft+h*.8)], DARK, n)
    m.box(x, y, shaft+h*.78, r*.5, r*.5, h*.22, DARK)
    if m.detail:
        m.column(x, y, shaft-.2, r*1.24, .28, TRIM, 8, phase=pi/8)
        for i in range(8):
            a = tau*i/8
            m.box(x+r*.95*cos(a), y+r*.95*sin(a), shaft-2.5, .08, r*.34, 1.8, PANE, a)


def chimney(m, x, y, z, top, w=1.3, d=1.9):
    m.box(x, y, z, w, d, top-z, STONE, bottom=False)
    if m.detail:
        m.box(x, y, top-.35, w+.3, d+.3, .3, TRIM)
        for t in (-.5, .5):
            m.column(x, y+t, top, .22, .55, DARK, 6)


def dormer(m, x, y, z, side, axis="x", w=1.5, h=1.45, d=2.6, seed=0):
    """Copper-cheeked attic window. side is the outward direction on the other axis."""
    if axis == "x":
        a, b = ((x-w/2, y), (x+w/2, y)) if side < 0 else ((x+w/2, y), (x-w/2, y))
        cx, cy, bw, bd = x, y-side*d/2, w, d
    else:
        a, b = ((x, y-w/2), (x, y+w/2)) if side > 0 else ((x, y+w/2), (x, y-w/2))
        cx, cy, bw, bd = x-side*d/2, y, d, w
    m.box(cx, cy, z, bw, bd, h, COPPER, top=SLATE, bottom=False)
    m.wall(a, b).panel(w/2, z+.28, w-.4, h-.5, warm("777264") if lamp(seed) else PANE, .05)


def wall_gable(m, a, b, z, rise, out=.25):
    """Stone gable raised through the eaves, with its slate return."""
    wall = m.wall(a, b)
    L, back = wall.length, -3.1
    wall.box(L/2, 0, L, .5, z, STONE, out, top=False)
    p, q, apex = wall.pt(0, z, out+.25), wall.pt(L, z, out+.25), wall.pt(L/2, z+rise, out+.25)
    m.tri(p, q, apex, STONE)
    inner = wall.pt(L/2, z+rise, back)
    m.quad(p, apex, inner, wall.pt(0, z, back), SLATE)
    m.quad(apex, q, wall.pt(L, z, back), inner, SLATE)
    if m.detail:
        m.beam(p, apex, .15, TRIM, 4)
        m.beam(q, apex, .15, TRIM, 4)
        x, y, _ = apex
        pinnacle(m, x, y, z+rise-.15, 1.35, .2, TRIM)


def main_tower(m):
    x, y = 1.9, -28.6
    m.box(x, y, 11, 6.7, 6.7, 6, STONE, top=DARK, bottom=False)
    m.column(x, y, 17, 2.75, 7.2, DARK, 8, cap=False, phase=pi/8)
    m.column(x, y, 23.7, 2.2, 3.1, LOUVRE, 8, cap=False, phase=pi/8)
    for i in range(8):
        a = tau*(i+.5)/8
        u, v = cos(a), sin(a)
        m.box(x+2.8*u, y+2.8*v, 16.8, .72, .62, 7.6, DARK, a)
        px, py = x+2.8*u, y+2.8*v
        m.column(px, py, 24.4, .42, 2.3, DARK, 4, 0, phase=a)
        m.box(x+2.2*u, y+2.2*v, 24.1, .34, .34, 2.75, VERDIGRIS, a, bottom=False)
        b = tau*i/8
        wall = m.wall((x+2.55*cos(b)+.5*sin(b), y+2.55*sin(b)-.5*cos(b)),
                      (x+2.55*cos(b)-.5*sin(b), y+2.55*sin(b)+.5*cos(b)))
        if m.detail:
            wall.arch(.5, 18.2, 1.12, 4.7, TRIM, .02, 4)
            wall.arch(.5, 18.4, .8, 4.3, PANE, .07, 4)
            for z in (24.35, 24.95, 25.55, 26.15):
                m.wall((x+2.03*cos(b)+.6*sin(b), y+2.03*sin(b)-.6*cos(b)),
                       (x+2.03*cos(b)-.6*sin(b), y+2.03*sin(b)+.6*cos(b))).panel(.6, z, 1.2, .2, VERDIGRIS, .08)
    dome(m, x, y, 26.8, 2.55, 3.3, 31.5)


def dome(m, x, y, z, r, h, top):
    n = 8
    profile = [(r, z), (r*.94, z+h*.28), (r*.72, z+h*.6), (r*.36, z+h*.87), (r*.15, z+h)]
    m.lathe(x, y, profile, COPPER, n)
    # The turned and leafed terminal is reduced to a plain drum, cap and point.
    m.column(x, y, z+h-.05, r*.1, (top-z-h)*.55, VERDIGRIS, 6)
    m.column(x, y, z+h+(top-z-h)*.45, r*.18, (top-z-h)*.55, VERDIGRIS, 6, 0)
    if m.detail:
        for i in range(n):
            a = tau*i/n
            for (r1, z1), (r2, z2) in zip(profile, profile[1:]):
                m.beam((x+r1*cos(a), y+r1*sin(a), z1), (x+r2*cos(a), y+r2*sin(a), z2), .085, VERDIGRIS, 3)
                if r1 > r*.5:
                    m.box(x+(r1+.08)*cos(a), y+(r1+.08)*sin(a), z1, .2, .2, .22, VERDIGRIS, a)


def lantern(m, x, y):
    """Slim open copper lantern on each end pavilion."""
    m.box(x, y, 13.8, 3.6, 3.6, 2.1, COPPER, bottom=False)
    m.column(x, y, 15.9, 1.35, 4.2, LOUVRE, 8, cap=False, phase=pi/8)
    for i in range(8):
        a = tau*(i+.5)/8
        m.box(x+1.42*cos(a), y+1.42*sin(a), 15.9, .27, .3, 4.5, VERDIGRIS, a, bottom=False)
        if m.detail:
            m.column(x+1.42*cos(a), y+1.42*sin(a), 20.4, .2, 1, VERDIGRIS, 4, 0)
    dome(m, x, y, 20.1, 1.65, 2.6, 24.3)


def south_wing(m):
    shell(m, SOUTH, 10.4)
    ridge(m, -32.4, -34.7, 43.85, -23.5, 10.4, 15.3, "x")
    # Entrance range: parapeted shoulders, a high cross gable and two great turrets.
    m.box(1.98, -30.7, 10.4, 20.35, 12.7, 2.7, STONE, top=FLAT, bottom=False)
    m.prism([(-4.4, -37.35), (8.1, -37.35), (8.1, -21.05), (-4.4, -21.05)], 0, 13.2, STONE, cap=False)
    ridge(m, -4.4, -37.35, 8.1, -21.05, 13.2, 20.1, "y")
    for x in (-4.4, 8.1):
        turret(m, x, -37.6, 1.12, 17.2, 23)
    for x in (-7.9, 11.85):
        pinnacle(m, x, -36.8, 12.6, 5.2, .55)
    pinnacle(m, 1.85, -37.35, 19.7, 2.7, .3, TRIM)
    front = m.wall((-4.4, -37.35), (8.1, -37.35))
    for s, z, w, h in ((5.35, 14.5, .95, 1.75), (7.15, 14.5, .95, 1.75), (6.25, 10.3, 2.2, 2),
                       (2.35, 10.3, 1.2, 1.8), (10.15, 10.3, 1.2, 1.8)):
        window(m, front, s, z, w, h, int(s*7+z))
    # Two-storey smooth stone portal projecting 2.35 m beyond the shoulders.
    m.box(1.85, -38.4, 0, 6.3, 2, 9, TRIM, bottom=False)
    porch = m.wall((-1.3, -39.4), (5, -39.4))
    window(m, porch, 3.15, 5.3, 2.7, 2.85, 3, lights=4)
    porch.arch(3.15, GRADE, 2.7, 3.7, WOOD, .06, 8 if m.detail else 3)
    if m.detail:
        porch.panel(3.15, GRADE, .06, 3.4, DARK, .1)
        for s in (.25, 1.35, 4.95, 6.05):
            porch.box(s, 0, .45, .4, 9.7, TRIM, .12)
            pinnacle(m, *porch.xy(s, .12), 9.7, 1.25, .24, TRIM)
        porch.box(3.15, 4.55, 5.9, .3, .3, TRIM, .1)
    m.light(1.85, -40.4, 2.7, 6, "ffc98a")
    for x0, seed in ((-8.2, 4), (8.1, 8)):
        w = 3.8 if x0 < 0 else 4.05
        bays(m, (x0, -37.05), (x0+w, -37.05), [w/2], [(1.5, 1.7, 2.1), (6, 1.6, 3.6)], seed)
    main_tower(m)

    # Matching end pavilions, each a gable held between slim turrets.
    for x0, x1, y, seed in ((-28.2, -20.8, -37.1, 2), (24.2, 32.5, -37.5, 6)):
        c = (x0+x1)/2
        ridge(m, x0, y, x1, -29, 10.4, 15.7, "y", ends=(True, False))
        for x in (x0+.2, x1-.2):
            turret(m, x, y-.05, .72, 14, 18)
        pinnacle(m, c, y, 15.5, 2, .25, TRIM)
        wall = m.wall((x0, y), (x1, y))
        for z, w, h in ((1.5, 2.6, 2.2), (5.7, 2.9, 3.2), (11.2, 1.4, 1.5)):
            window(m, wall, wall.length/2, z, w, h, seed+int(z), lights=3)
        lantern(m, c, -29.1)

    # Two tall storeys to the west, three residential storeys to the east.
    west = [(1.4, 1.75, 2.1), (5.7, 1.75, 3.4)]
    east = [(1.4, 1.5, 1.95), (4.7, 1.5, 1.95), (7.9, 1.4, 1.65)]
    bays(m, (-20.8, -34.7), (-8.2, -34.7), [1.8, 10.8], west, 11)
    wall_gable(m, (-16.6, -34.7), (-12.4, -34.7), 10.7, 2.1, .55)
    bays(m, (-16.6, -35.5), (-12.4, -35.5), [2.1], [(1.4, 2.5, 2.2), (5.5, 2.7, 3.9)], 19, 3)
    bays(m, (12.15, -34.7), (24.2, -34.7), [1.6, 10.4], east, 23)
    wall_gable(m, (15.9, -34.7), (20.4, -34.7), 10.7, 2.2, .55)
    bays(m, (15.9, -35.5), (20.4, -35.5), [2.25], east, 31, 3)
    bays(m, (32.5, -35.4), (43.1, -35.4), [1.7, 5, 8.4], east, 37)
    m.box(37.8, -34.9, 10.3, 10.6, 1.1, .35, TRIM, bottom=False)
    # The east gable keeps its full-height stone bay and four corner shafts.
    m.box(44.55, -29.35, 10.4, 1.9, 6.2, 1.7, STONE, top=FLAT, bottom=False)
    bays(m, (45.5, -32.45), (45.5, -26.25), [3.1], [(1.4, 2.8, 2.6), (5.7, 2.8, 3.3)], 43, 4)
    for x, y in ((45.4, -32.3), (45.4, -26.4), (43.1, -35.2), (43.8, -23.7)):
        turret(m, x, y, .66, 13.1, 16.8)
    # Quadrangle face with its projecting central gable.
    bays(m, (17.1, -23.5), (7.6, -23.5), [2, 4.8, 7.5], east, 51)
    bays(m, (-3.85, -23.7), (-27.8, -23.7), [2.2, 6, 14.7, 18.5, 22], west, 57)
    wall_gable(m, (-11.9, -23.7), (-15.9, -23.7), 10.7, 2, .3)
    bays(m, (-11.9, -23.15), (-15.9, -23.15), [2], [(1.4, 1.8, 2), (5.6, 2.5, 3.7)], 63, 3)
    rear = m.wall((8.1, -21.05), (-4.4, -21.05))
    for s, z, w, h in ((3, 5.4, 1.5, 2.5), (9.5, 5.4, 1.5, 2.5), (6.25, 5.2, 2.8, 3), (6.25, 10.2, 2.2, 2.2),
                       (3, 1.4, 1.3, 1.9), (9.5, 1.4, 1.3, 1.9), (6.25, 14.6, 1.4, 1.7)):
        window(m, rear, s, z, w, h, int(s*3+z*5))
    rear.arch(6.25, GRADE, 2.3, 3.3, WOOD, .07, 6 if m.detail else 3)
    for x, y, z in ((-17.8, -26.8, 16.8), (-9.7, -31.8, 17.6), (14, -31.8, 17.6), (22, -31.6, 17.3),
                    (22.6, -26.5, 17), (36.8, -28.4, 17.8)):
        chimney(m, x, y, 11, z)
    for i, x in enumerate((13.7, 22.4, 34.6, 40.6)):
        dormer(m, x, -33.3, 10.9, -1, seed=i+3)
    for i, x in enumerate((10.4, 14.4, 34, 39.5)):
        dormer(m, x, -24.9, 10.9, 1, seed=i+9)
    bays(m, (43.85, -23.5), (31, -23.5), [2.4, 6, 9.6], east, 71)


def lancet(m, wall, s, z, w, h, seed):
    """Tall pointed chapel light with restrained vertical tracery."""
    def shape(width, bottom, height, out, tint):
        spring = height-width*.85
        pts = [(-width/2, 0), (width/2, 0), (width/2, spring), (width*.31, spring+width*.5),
               (0, height), (-width*.31, spring+width*.5), (-width/2, spring)]
        p = [wall.pt(s+u, bottom+v, out) for u, v in pts]
        for i in range(1, 6):
            m.tri(p[0], p[i], p[i+1], tint)
    if m.detail:
        shape(w+.5, z-.25, h+.5, .05, TRIM)
    shape(w, z, h, .1, warm("777264") if lamp(seed) else PANE)
    if m.detail:
        for t in (-.18, .18):
            wall.panel(s+t*w, z, .12, h*.77, TRIM, .14)
        wall.panel(s, z+h*.42, w, .12, TRIM, .14)


def chapel(m):
    nave = [(-42.4, -61.2), (-40.5, -64.3), (-39.2, -65.25), (-35.3, -65.25), (-34, -64.3),
            (-32.1, -61.2), (-32.1, -23.6), (-42.4, -23.6)]
    c, apex, eave, top = -37.25, -60.2, 12.7, 17.2
    shell(m, nave, eave+.7, PALE)
    # Polygonal slate apse turns out of the long roof without a break.
    for a, b in zip(nave[:5], nave[1:6]):
        m.tri((*a, eave), (*b, eave), (c, apex, top), SLATE)
    for side, x in ((-1, -42.4), (1, -32.1)):
        a, b = (x, -61.2, eave), (x, -23.6, eave)
        far = (c, -23.6, top)
        if side > 0:
            m.quad(a, b, far, (c, apex, top), SLATE)
        else:
            m.quad(b, a, (c, apex, top), far, SLATE)
    m.tri((-32.1, -23.6, eave), (-42.4, -23.6, eave), (c, -23.6, top), PALE)
    if m.detail:
        m.beam((c, apex, top), (c, -23.6, top), .13, VERDIGRIS, 3)
        for x, y in nave[:6]:
            m.beam((x, y, eave+.05), (c, apex, top), .1, VERDIGRIS, 3)
    # Crossing arms.
    m.box(-44.9, -50, 0, 5.1, 5.6, 12, PALE, top=False, bottom=False)
    m.box(-29.75, -50, 0, 4.9, 5.6, 12, PALE, top=False, bottom=False)
    ridge(m, -47.45, -52.8, c, -47.2, 12, 16.1, "x", PALE, (True, False))
    ridge(m, c, -52.8, -27.3, -47.2, 12, 16.1, "x", PALE, (False, True))
    lancet(m, m.wall((-27.3, -52.8), (-27.3, -47.2)), 2.8, 4.2, 2.8, 7.6, 7)
    lancet(m, m.wall((-47.45, -47.2), (-47.45, -52.8)), 2.8, 6.5, 2.5, 5.3, 8)
    # Low side aisles on the driveway side.
    m.box(-44.9, -57, 0, 5.1, 8.4, 6.2, PALE, top=FLAT, bottom=False)
    m.box(-44.9, -45.5, 0, 5.1, 3.4, 6.2, PALE, top=FLAT, bottom=False)
    for y in (-59, -55):
        window(m, m.wall((-47.45, y+1), (-47.45, y-1)), 1, 2, 1.1, 2.4, int(-y))
    for i, (a, b) in enumerate(zip(nave[:5], nave[1:6])):
        if i in (0, 2, 4):
            wall = m.wall(a, b)
            lancet(m, wall, wall.length/2, 3.3, 2.5, 8.6, i+7)
    lancet(m, m.wall((-32.1, -61.2), (-32.1, -52.8)), 4.2, 3.6, 2.6, 8, 3)
    for i, y in enumerate((-43.5, -38.4)):
        lancet(m, m.wall((-32.1, y-1.7), (-32.1, y+1.7)), 1.7, 4.4, 2.2, 7.1, i+2)
    for i, y in enumerate((-39.2, -34.2, -29.2)):
        lancet(m, m.wall((-42.4, y+1.7), (-42.4, y-1.7)), 1.7, 4.4, 2.2, 7.1, i+11)
    if m.detail:
        for x, y in nave[:6]:
            m.box(x, y, 0, .85, .85, 13.9, TRIM, bottom=False)
        for x, ys in ((-42.4, (-41.7, -36.7, -31.7, -26.5)), (-32.1, (-46.1, -41, -35.9))):
            for y in ys:
                m.box(x, y, 0, .9, .75, 12.2, PALE, bottom=False)
    # Small bell turret at the northwest shoulder.
    m.column(-42.4, -42.6, 6, 1, 10.2, PALE, 8, cap=False)
    m.column(-42.4, -42.6, 16.2, 1.2, 2.1, VERDIGRIS, 8, 0)


def west_range(m):
    shell(m, CONNECTOR, 10.2)
    ridge(m, -41, -23.6, -28, -6.5, 10.2, 15.3, "y", ends=(False, False))
    ridge(m, -34, -20, -25.2, -14.6, 10.2, 13.4, "x", ends=(False, True))
    floors = [(1.4, 1.5, 1.95), (4.8, 1.5, 2), (7.9, 1.4, 1.6)]
    bays(m, (-25.2, -20), (-25.2, -14.6), [2.7], floors, 5, 3)
    bays(m, (-28.1, -14.6), (-28.1, -6.5), [2.2, 5.8], floors, 15)
    bays(m, (-41, -6.5), (-41, -23.6), [2.6, 6.6, 10.6, 14.5], floors, 25)

    # Strachan Hall stands higher than the adjoining student rooms.
    m.prism([(-37, -6.5), (-24.1, -6.5), (-23.85, 23.3), (-37, 23.3)], 0, 11.3, STONE, cap=False)
    ridge(m, -37, -6.5, -24, 23.3, 11.3, 17.4, "y")
    court = m.wall((-24, -2.6), (-24, 19.2))
    for i, s in enumerate(even(21.8, 6, .4)):
        window(m, court, s, 4.6, 1.95, 5.2, i*4+2, .17, 3)
        if m.detail:
            window(m, court, s, 1.2, 1.4, 1.4, i+70, .17)
            if i:
                court.box(s-1.75, 0, .65, .9, 8.8, STONE, .3)
    for y0, y1 in ((-6.5, -2.6), (19.2, 23.3)):
        m.box(-22.8, (y0+y1)/2, 0, 3.5, y1-y0, 11.7, STONE, top=FLAT, bottom=False)
        bays(m, (-21.05, y0), (-21.05, y1), [(y1-y0)/2], [(1.4, 1.7, 2.1), (5.1, 2, 4.6)], int(y1)+30, 3)
    m.column(-30.5, 8.4, 16.8, .85, 2.1, metal("d7dcd5"), 8, cap=False)
    m.column(-30.5, 8.4, 18.9, 1.05, 1.1, metal("aebdb5"), 8, 0)
    # Kitchens and service roof on the west side.
    m.box(-42.1, 8.4, 0, 10.2, 29.8, 7.2, STONE, top=FLAT, bottom=False)
    m.box(-42.1, 14, 7.2, 4, 5, 1.6, metal("a5a7a4"), bottom=False)
    m.box(-43, 3, 7.2, 3.2, 3.2, 1.3, metal("c5c7c3"), bottom=False)
    bays(m, (-47.2, 23.3), (-47.2, -6.5), even(29.8, 6), [(1.5, 1.6, 1.7), (4.5, 1.6, 1.5)], 35)
    m.box(-41.7, 28.4, 0, 10.6, 10.2, 4, STONE, top=FLAT, bottom=False)
    # Return block between the hall and north range.
    m.prism([(-36.4, 23.3), (-25.1, 23.3), (-25.1, 33.5), (-36.4, 33.5)], 0, 10.3, STONE, cap=False)
    ridge(m, -36.4, 23.3, -25.1, 39, 10.3, 15, "y", ends=(False, False))
    bays(m, (-25.1, 23.3), (-25.1, 33.3), [2.8, 6.8], floors, 45)
    dormer(m, -26.4, 28.2, 10.9, 1, "y", seed=5)


def north_range(m):
    shell(m, NORTH, 10.4)
    parts = [(-47, -23), (-23, 9), (9, 33.3)]
    for i, (a, b) in enumerate(parts):
        ridge(m, a, 33.35, b, 45.05, 10.4 if i != 1 else 10.9, 15.2 if i != 1 else 15.9, "x")
    floors = [(1.4, 1.5, 1.9), (4.7, 1.5, 1.9), (7.8, 1.4, 1.65)]
    bays(m, (33.3, 45), (9, 45), even(24.3, 6), floors, 3)
    bays(m, (-23, 45.1), (-47, 45.2), even(24, 6), floors, 17)
    bays(m, (-25, 33.4), (-23, 33.4), [1], floors[1:], 29)
    bays(m, (9, 33.3), (18.4, 33.3), [2.1, 5.4], floors, 33)
    bays(m, (33.3, 33.2), (33.3, 44.9), [3.3, 8.3], floors, 39)
    bays(m, (-47, 45.2), (-47, 33.5), [3.3, 8.3], floors[1:], 47)
    # A close cadence of small stone gables marks the middle of the range.
    for k, x in enumerate((-20.4, -15.2, -10, -4.8, .4, 5.6)):
        wall_gable(m, (x-1.45, 33.33), (x+1.45, 33.33), 11.3, 1.55, .12)
        bays(m, (x-1.45, 32.95), (x+1.45, 32.95), [1.45], floors, 53+k*3, 2)
        wall_gable(m, (x+1.45, 45.08), (x-1.45, 45.08), 11.3, 1.55, .12)
        bays(m, (x+1.45, 45.46), (x-1.45, 45.46), [1.45], floors, 67+k*3, 2)
    m.wall((6.2, 33.3), (9, 33.3)).arch(1.7, GRADE, 1.8, 3, WOOD, .08, 4)
    for x in (-23, 9):
        m.box(x, 39.2, 10.2, 1.1, 3.4, 7.2, STONE, top=TRIM, bottom=False)
    for i, x in enumerate((-43.2, -39.4, -35.6, -31.8, -28, 13, 17.2, 21.4, 25.6, 29.8)):
        dormer(m, x, 43.7, 10.95, 1, seed=i+2)
    for i, x in enumerate((-43.2, -39.4, 11.8, 16)):
        dormer(m, x, 34.7, 10.95, -1, seed=i+21)


def east_range(m):
    shell(m, EAST, 10.4)
    ridge(m, 17.3, -29, 29.2, -13, 10.4, 15.1, "y", ends=(False, True))
    ridge(m, 17.4, -13, 31, 9.4, 10.4, 15.1, "y", ends=(True, False))
    ridge(m, 18.45, 17.4, 27.9, 39, 10.4, 14.5, "y", ends=(False, False))
    # Battlemented residence tower interrupts both slate roofs.
    x, y, w, d = 22.1, 13.4, 11.6, 8.2
    m.box(x, y, 0, w, d, 17, STONE, top=FLAT, bottom=False)
    ring = rectangle(x, y, w, d)
    for wall in m.walls(ring):
        wall.box(wall.length/2, 17, wall.length, .4, .65, STONE, -.2)
        if m.detail:
            wall.panel(wall.length/2, 16.6, wall.length, .25, TRIM, .06)
            for s in even(wall.length, 5, .1):
                wall.box(s, 17.65, .95, .4, .65, TRIM, -.2)
    m.box(x+.5, y+.3, 17, 3.7, 3, 1.35, COPPER, bottom=False)
    chimney(m, x-1.6, y+3, 17, 19.6, 2.6, 1)
    floors = [(1.4, 1.45, 1.9), (4.7, 1.45, 1.9), (7.8, 1.4, 1.65)]
    tall = floors[1:]+[(10.9, 1.4, 1.7), (13.9, 1.4, 1.7)]
    bays(m, (16.3, 17.5), (16.3, 9.3), [2.4, 5.8], tall, 7)
    bays(m, (27.9, 9.3), (27.9, 17.5), [2.4, 5.8], tall, 19)
    m.wall((16.3, 17.5), (16.3, 9.3)).arch(4.1, GRADE, 2, 3.1, WOOD, .08, 5 if m.detail else 3)
    bays(m, (17.45, 9.3), (17.15, -23.5), even(32.8, 9), floors, 27)
    bays(m, (18.5, 33.2), (18.4, 17.5), even(15.7, 4), floors, 41)
    bays(m, (31, -15.2), (31, 9.3), even(24.5, 7), floors, 55)
    bays(m, (27.9, 17.5), (27.9, 33.2), even(15.7, 4), floors, 69)
    bays(m, (29.2, -23.5), (29.2, -15.2), [2.8, 5.8], floors, 77)
    for i, yy in enumerate((-19.6, -16, -10.4, -5.6, -.8, 4)):
        dormer(m, 18.7, yy, 10.9, -1, "y", seed=i+4)
        dormer(m, 29.7 if yy > -13 else 27.9, yy, 10.9, 1, "y", seed=i+12)
    for i, yy in enumerate((21, 25, 29)):
        dormer(m, 19.5, yy, 10.9, -1, "y", seed=i+24)
        dormer(m, 26.8, yy, 10.9, 1, "y", seed=i+31)
    chimney(m, 23.8, -13, 13, 17.6, 1.8, 1.2)


def slab(m, x0, y0, x1, y1, tint, z=GRADE):
    m.quad((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z), tint)


def grounds(m):
    # Only private walks and lawns. The public sidewalk remains on the live map.
    walk = pavement(WALK)
    slab(m, -.2, -67.9, 4, -39.4, walk)
    slab(m, -.1, -21, 3.7, 32.9, walk)
    slab(m, -19, -4.1, 14.8, -1.9, walk)
    slab(m, -19, -19.6, 14.8, -17.4, walk)
    slab(m, -19, 14.6, 14.8, 16.6, walk)
    slab(m, -19, 28.6, 14.8, 30.8, walk)
    slab(m, -21, -19.6, -19, 30.8, walk)
    slab(m, 12.8, -17.4, 14.8, 28.6, walk)
    # The modern lawn is represented by a neutral path grid, not its knot artwork.
    if m.detail:
        for y in (3.6, 9):
            slab(m, -8, y, 12.8, y+.65, walk, .11)
        for x in (-8, 8):
            slab(m, x, -1.9, x+.65, 14.6, walk, .11)
    # Low retaining walls, divided at the entrance walk.
    for x0, x1, y in ((-24, -.9, -50.8), (4.7, 34, -50.8), (-24, -.9, -66.6), (4.7, 45, -66.6)):
        m.box((x0+x1)/2, y, 0, x1-x0, .55, .85, TRIM, bottom=False)
    for x in (-1.1, 4.9):
        m.box(x, -50.8, 0, 1.1, 1.1, 1.65, TRIM, bottom=False)
        m.light(x, -49.7, 2.1, 4, "ffc98a")
    for x, y, h in ((-15, 23, 12), (-14, 10, 13), (-14, 0, 12), (-13, -10, 11), (7.8, 23, 11), (9, 11, 12),
                    (8.5, -9, 9), (-5, -46, 8), (8, -47, 8), (21, -45, 9), (-9, -59, 9), (15, -60, 8),
                    (29, -58, 11), (37, -59, 11), (45, -57, 10), (38, 4, 12), (39, 18, 12)):
        m.tree(x, y, 0, h, "Acer")


def build(m):
    grounds(m)
    south_wing(m)
    chapel(m)
    west_range(m)
    north_range(m)
    east_range(m)
