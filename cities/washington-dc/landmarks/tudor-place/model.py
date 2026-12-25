"""Tudor Place: five-part stucco villa with a domed temple porch set into its garden front."""
from math import cos, sin, pi
from art import rectangle, circle, warm, glass, shingle, brick, metal, standing_seam
from details import hip, shrub

PLACE = dict(
    name='Tudor Place',
    at=[-77.06306608, 38.91146658],
    angle=11.92,
    group='landmark',
    order=55,
    detail=62,
    replace=[[1.68, 1.15, 4, 4]],
    view=[.4, -.8, 4.2, 19.7, 45, -31],
)

STUCCO = "e2c9a0"
RECESS = "d3b88e"
BASE = "b9ae9b"
TRIM = "f3ecdd"
COLUMN = "eadcc0"
SLATE = shingle("73767d")
SEAM = standing_seam("a8a29f")
LEAD = metal("bdbdb9")
CHIMNEY = brick("a4583f")
DARK = glass("3f4d52")
ROOM = warm("3f4d52")
SKY = glass("5d777d")
GROUND = -1.2
FLOOR = .35


def block(x0, y0, x1, y1):
    return rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)


def opening(m, w, u, z, width, h, lit=False, cols=2, rows=4):
    """White-framed sash. Frame and glass stay in both levels, muntins only up close."""
    e = .1
    w.panel(u, z-e, width+2*e, h+2*e, TRIM, .05)
    w.panel(u, z, width, h, ROOM if lit else DARK, .12)
    if m.detail:
        w.box(u, z-.2, width+.42, .2, .13, TRIM, .1)
        for i in range(1, cols):
            w.panel(u-width/2+width*i/cols, z, .045, h, TRIM, .15)
        for i in range(1, rows):
            w.panel(u, z+h*i/rows-.02, width, .045, TRIM, .155)


def triple(m, w, u, z, h, lit, rows):
    """Wide centre sash and two narrow sidelights in a single white frame."""
    w.panel(u, z-.12, 2.66, h+.24, TRIM, .05)
    pane = ROOM if lit else DARK
    for du, width in ((-.96, .42), (0, 1.12), (.96, .42)):
        w.panel(u+du, z, width, h, pane, .12)
    if m.detail:
        w.box(u, z-.24, 2.9, .24, .14, TRIM, .12)
        for i in (-1, 1):
            w.panel(u+i*.187, z, .045, h, TRIM, .15)
        for i in range(1, rows):
            w.panel(u, z+h*i/rows-.02, 2.34, .045, TRIM, .155)


def eaves(m, box, z, h, rise):
    """Cornice, thin gutter and hipped slate roof on the surveyed roof outline."""
    x0, y0, x1, y1 = box
    m.prism(block(x0+.14, y0+.14, x1-.14, y1-.14), z-h, z-.08, TRIM, cap=False)
    m.prism(block(x0, y0, x1, y1), z-.08, z, "85807a", cap=False)
    hip(m, (x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, rise, SLATE)


def stack(m, x, y, z, top, tint=CHIMNEY, length=1.35):
    m.box(x, y, z, .66, length, top-z, tint, bottom=False)
    if m.detail:
        m.box(x, y, top-.26, .8, length+.14, .14, tint)


def plinth(w):
    w.panel(w.length/2, GROUND, w.length, FLOOR-GROUND, BASE, .035)


def main_block(m):
    box = (-5.32, -5.38, 12.15, 8.07)
    x0, y0, x1, y1 = box[0]+.5, box[1]+.5, box[2]-.5, box[3]-.5
    cx, r = 3.415, 2.6
    niche = [(cx-r*cos(pi*i/5), y0+r*sin(pi*i/5)) for i in range(6)]
    lower = [(x0, y0), *niche, (x1, y0), (x1, y1), (x0, y1)]
    m.prism(lower, GROUND, 5.55, STUCCO, cap=False)
    m.prism(block(x0, y0, x1, y1), 5.55, 8.5, STUCCO, cap=False)
    eaves(m, box, 8.75, .42, 3.25)
    walls = m.walls(lower)
    for i in (0, 6, 7, 8, 9):
        plinth(walls[i])
    # Curved, glazed back of the temple: a central door between two windows.
    for i in (2, 3, 4):
        w = walls[i]
        opening(m, w, w.length/2, .5, 1.12, 3.5, i == 3, 3, 5)

    south, east, north, west = m.walls(block(x0, y0, x1, y1))
    c = south.length/2
    for s in (-1, 1):
        u = c+s*5.35
        south.arch(u, 3.9, 2.6, 1.65, RECESS, .045, 12 if m.detail else 6)
        triple(m, south, u, .62, 3.4, s < 0, 6)
        triple(m, south, u, 6.05, 1.95, s > 0, 4)
    for j in (-1, 0, 1):
        opening(m, north, c+j*4.7, 5.75, 1.12, 2.1, j == 1, 3, 4)
        if j:
            opening(m, north, c+j*4.7, 1.0, 1.2, 2.75, j == -1, 3, 6)
    north.arch(c, FLOOR, 1.95, 3.65, TRIM, .06, 12 if m.detail else 6)
    north.arch(c, FLOOR, 1.3, 3.3, ROOM, .12, 10 if m.detail else 6)
    north.panel(c, FLOOR, 1.18, 2.35, "34434a", .17)
    if m.detail:
        north.box(c, 2.72, 2.2, .3, .16, TRIM, .12)
        for i in range(1, 4):
            a = pi*i/4
            m.beam(north.pt(c, 3.0, .17), north.pt(c+.62*cos(a), 3.0+.62*sin(a), .17), .022, TRIM, 4)
    for depth, top in ((2.1, .17), (1.5, .33)):
        north.box(c, GROUND, 3.1, depth, top-GROUND, "c9bfae", depth/2)
    opening(m, east, east.length-2.4, 5.95, 1.0, 1.9, False, 3, 4)
    opening(m, west, 2.4, 5.95, 1.0, 1.9, True, 3, 4)

    for x in (-4.45, 11.28):
        for y in (2.75, -1.75):
            stack(m, x, y, 8.95, 12.2)
    # One small skylight on each end slope.
    k = 3.25/6.725
    for edge, s in ((box[0], 1), (box[2], -1)):
        ring = []
        for dx, y in ((2.1, 0), (3.1, 0), (3.1, 1.3), (2.1, 1.3)):
            ring.append((edge+s*dx, y, 8.75+dx*k+.1))
        m.quad(*(ring if s > 0 else ring[::-1]), SKY)

    temple(m, cx, y0)


def temple(m, x, y):
    n = 32 if m.detail else 18
    m.column(x, y, GROUND, 3.42, .17-GROUND, "bfb3a1", n)
    m.column(x, y, .17, 3.12, FLOOR-.17, "d2c6b2", n)
    for a in (-148, -109, -71, -32):
        a *= pi/180
        u, v = x+2.68*cos(a), y+2.68*sin(a)
        m.column(u, v, FLOOR, .29, 5.2, COLUMN, 12 if m.detail else 6, .24, cap=False)
        if m.detail:
            m.column(u, v, FLOOR, .38, .2, COLUMN, 12)
            m.column(u, v, 5.2, .26, .2, TRIM, 12, .38, cap=False)
            m.box(u, v, 5.4, .76, .76, .15, TRIM, a)
    # Responds where the colonnade meets the wall.
    for s in (-1, 1):
        m.box(x+s*2.8, y-.12, FLOOR, .42, .26, 5.2, COLUMN)
    ring = circle(x, y, 2.98, n)
    if m.detail:
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.tri((x, y, 5.55), (*b, 5.55), (*a, 5.55), TRIM)
    m.column(x, y, 5.55, 2.98, .4, TRIM, n, cap=False)
    m.column(x, y, 5.95, 3.0, .1, TRIM, n, 3.2, cap=False)
    m.column(x, y, 6.05, 3.2, .13, TRIM, n)
    m.column(x, y, 6.18, 2.8, .14, LEAD, n, cap=False)
    m.dome(x, y, 6.32, 2.8, 1.96, LEAD, n, 8 if m.detail else 5)
    if m.detail:
        m.beam((x, y-.9, 5.55), (x, y-.9, 4.75), .02, "3a3d3c", 4)
        m.column(x, y-.9, 4.2, .13, .5, warm("d8c48f"), 6, .19)
        m.column(x, y-.9, 4.7, .22, .16, "3a3d3c", 6, .03)
    m.light(x, y-.9, 4.2, 3.6, "d99a58")


def wing(m, box, side):
    x0, y0, x1, y1 = box
    plan = block(x0+.35, y0+.35, x1-.35, y1-.35)
    m.prism(plan, GROUND, 6.3, STUCCO, cap=False)
    eaves(m, box, 6.5, .3, 1.8)
    walls = m.walls(plan)
    for w in walls:
        plinth(w)
    for i in (0, 2):
        w = walls[i]
        c = w.length/2
        if m.detail:
            w.panel(c, 3.42, w.length, .1, TRIM, .05)
        for j in (-1, 1):
            for floor, z in enumerate((1.0, 4.05)):
                lit = (j+floor+i//2+side) % 4 == 1
                opening(m, w, c+j*1.42, z, 1.0, 1.75, lit, 3, 4)
    if side > 0:
        # Garden door and side windows. Only the outer wing has an exposed end.
        w = walls[1]
        c = w.length/2
        opening(m, w, c-.3, .5, 1.15, 2.45, False, 2, 4)
        w.box(c-.3, GROUND, 2, 1.1, .35-GROUND, BASE, .55)
        for u, z, lit in ((c-3.4, 1, True), (c+3.4, 1, False),
                          (c-3.4, 4.05, False), (c+3.4, 4.05, True)):
            opening(m, w, u, z, 1.0, 1.75, lit, 3, 4)
        stack(m, x1-1.15, 1.3, 6.9, 8.95, STUCCO, 1.2)
        stack(m, x0+1.2, .6, 6.9, 8.95)
    else:
        stack(m, x0+1.05, -.5, 6.9, 8.95, CHIMNEY, 1.75)


def hyphen(m, x0, x1, y0, y1, side):
    """Low connector: glazed garden front, white balustrade and pale metal roof."""
    plan = block(x0, y0, x1, y1)
    m.prism(plan, GROUND, 4.45, STUCCO, cap=False)
    m.prism(block(x0, y0-.12, x1, y1+.2), 4.45, 4.62, TRIM, SEAM)
    walls = m.walls(plan)
    south, north = walls[0], walls[2]
    plinth(south)
    plinth(north)
    # The roof rises gently from the north eave to a low deck behind the rail.
    a, b, c, d = (x0, y0+.75, 5.02), (x1, y0+.75, 5.02), (x1, y1+.18, 4.66), (x0, y1+.18, 4.66)
    m.quad(a, b, c, d, SEAM)
    m.quad((x0, y0+.75, 4.62), (x1, y0+.75, 4.62), b, a, TRIM)
    mid = (x0+x1)/2
    m.box(mid, 2.2, 4.75, 1.5, 1.5, .48, TRIM, top=SKY, bottom=False)
    m.column(mid+.1, -.3, 4.8, .34, .3, LEAD, 10 if m.detail else 6)

    n = south.length
    south.panel(n/2, 3.85, n, .6, TRIM, .09)
    for j in range(3):
        u = n*(j+.5)/3
        if side > 0 or j == 1:
            opening(m, south, u, .55, 1.16, 3.05, j == 1, 3, 6)
        else:
            south.panel(u, .55, 1.12, 3.1, RECESS, .05)
    for j in range(4):
        u = .16+(n-.32)*j/3
        south.box(u, FLOOR, .26, .2, 3.5, TRIM, .08)
        south.box(u, 4.62, .28, .28, 1.0, TRIM, -.12)
    if m.detail:
        south.box(n/2, 5.44, n, .24, .12, TRIM, -.12)
        south.box(n/2, 4.7, n, .2, .1, TRIM, -.12)
        for i in range(21):
            u = .16+(n-.32)*(i+.5)/21
            south.box(u, 4.8, .1, .1, .64, TRIM, -.12)
    else:
        # Same height and outline without individual balusters.
        south.box(n/2, 4.62, n, .2, .94, TRIM, -.12)

    n = north.length
    for s in (-1, 1):
        opening(m, north, n/2+s*1.15, 3.0, .95, .9, s == side, 3, 2)
        door = s == side
        opening(m, north, n/2+s*1.15, .45 if door else 1.0, .95,
                2.05 if door else 1.45, False, 1 if door else 3, 3)


def kitchen(m):
    """One-storey western service range, stepped like the surveyed outline."""
    main = [(-22.35, -1.5), (-17, -1.5), (-17, 6.55), (-20.28, 6.55), (-20.28, 4.75), (-22.35, 4.75)]
    m.prism(main, GROUND, 3.65, STUCCO, cap=False)
    m.prism(main, 3.65, 3.95, TRIM, "8d8a86")
    m.prism(block(-24, .18, -22.35, 2.82), GROUND, 2.4, STUCCO, cap=False)
    m.quad((-24.15, .03, 2.4), (-22.35, .03, 3.1), (-22.35, 2.97, 3.1), (-24.15, 2.97, 2.4), SLATE)
    for y, flip in ((.18, 0), (2.82, 1)):
        t = [(-24, y, 2.4), (-22.35, y, 2.4), (-22.35, y, 3.05)]
        m.tri(*(t[::-1] if flip else t), STUCCO)
    walls = m.walls(main)
    for u, lit in ((1.1, True), (4.1, False)):
        opening(m, walls[0], u, .95, .95, 1.9, lit, 3, 4)
    opening(m, walls[2], 1.6, 1.2, .9, 1.5, False, 3, 4)
    opening(m, walls[4], 1.0, 1.2, .9, 1.5, False, 3, 4)
    stack(m, -21.75, 1.6, 3.95, 5.35, CHIMNEY, 1.0)


def build(m):
    main_block(m)
    wing(m, (-17.26, -5.19, -10.2, 7.34), -1)
    wing(m, (16.96, -5.18, 24.15, 7.46), 1)
    hyphen(m, -10.6, -4.8, -4.6, 6.7, -1)
    hyphen(m, 11.6, 17.4, -4.35, 7.2, 1)
    kitchen(m)
    with m.drape():
        for x, r in ((-15.9, .5), (-13.7, .62), (-12.5, .5), (-3.6, .42), (10.4, .42), (20.6, .55)):
            shrub(m, x, -5.75, .04, r)
