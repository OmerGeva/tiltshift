"""Rankin Chapel: a steep slate nave, tiled gables and a copper-capped entry tower."""
from art import ashlar, brick, glass, rectangle, shingle, standing_seam, warm

PLACE = dict(
    name='Andrew Rankin Memorial Chapel',
    at=[-77.020544, 38.922146],
    angle=4.46,
    group='landmark',
    order=97,
    detail=62,
    replace=[[-1.6, .4, 5, 5]],
    view=[.5, -1.5, 5.5, 19.75, 53, 9],
)

RED = brick("9a5140")
TILE = shingle("7b4a40")
SLATE = shingle("5d5759")
COPPER = standing_seam("6f9f8d")
SEAM = "8bb09f"
STONE = ashlar("a88872")
SILL = "b39780"
WOOD = "4a322b"
GUTTER = "d2cdc2"
DARK = glass("3d4a55")
LOUVER = "39443f"
STAINED = [glass("4f6b7d"), glass("6a5562"), glass("557168")]
GLOW = warm("86654f")

# Survey roof line, in the frame of the nave. The ridge runs north and south.
WEST, EAST, RIDGE = -10.82, 4.55, -3.13
SOUTH, NORTH, WING = -13.94, 15.85, 19.46
EAVE, PITCH, FOOT = 4.3, 1.144, -6
TOP = EAVE + (RIDGE-WEST)*PITCH


def pane(k):
    return GLOW if k % 7 in (2, 5) else STAINED[k % 3]


def lights(w, s, z, width, h, n, k, fill=None):
    """A timber group of narrow lights over a stone sill."""
    m = w.model
    tint = fill or pane(k)
    if not m.detail:
        w.panel(s, z, width, h, tint, .07)
        return
    w.panel(s, z-.1, width+.26, h+.22, WOOD, .06)
    step = width/n
    for j in range(n):
        u = s+(j-(n-1)/2)*step
        w.panel(u, z, step-.13, h, tint, .1)
        w.panel(u, z+h*.68, step-.13, .06, WOOD, .125)
    w.box(s, z-.24, width+.4, .24, .15, SILL, .07)


def arched(w, s, z, width, h, k):
    """The broad round-headed window high in each end gable."""
    n = 12 if w.model.detail else 6
    w.arch(s, z-.12, width+.42, h+.33, WOOD, .06, n)
    w.arch(s, z, width, h, pane(k), .11, n)
    w.panel(s, z+h-width/2-.07, width, .15, WOOD, .14)
    if w.model.detail:
        for u in (-1, 1):
            w.panel(s+u*width/6, z, .12, h-width/2, WOOD, .14)
        w.panel(s, z+(h-width/2)*.62, width, .08, WOOD, .14)


def pointed(w, s, z, width, h, tint, out):
    """A broad arch that rises to a point."""
    m, r, rise = w.model, width/2, width*.72
    w.panel(s, z, width, h-rise, tint, out)
    n = 5 if m.detail else 2
    side = [(r*(1-(j/n)**2), rise*j/n) for j in range(n+1)]
    path = [(s+u, z+h-rise+v) for u, v in side]+[(s-u, z+h-rise+v) for u, v in side[-2::-1]]
    for a, b in zip(path, path[1:]):
        m.tri(w.pt(s, z+h-rise, out), w.pt(*a, out), w.pt(*b, out), tint)


def tiles(w, s, z, half, top):
    """A few weathered slates break up the red fish-scale cladding."""
    if not w.model.detail:
        return
    for j in range(5):
        level = z+.35+j*.95
        reach = half*(top-level)/(top-z)-.75
        for i in range(-6, 7):
            u = i*1.03+(j % 2)*.5
            if abs(u) < reach and abs(u) > 1.95 and (3*i+5*j) % 4:
                w.panel(s+u, level, .5, .3, "8e5b4a" if (i+j) % 3 else "5c4c50", .035)


def gable(m, w, s, k):
    """Tile above brick, with exposed framing under the peak."""
    half, z = w.length/2, 4.6
    m.tri(w.pt(0, z), w.pt(w.length, z), w.pt(s, TOP-.1), TILE)
    w.box(s, z-.4, w.length, .3, .3, WOOD, .06)
    tiles(w, s, z, half, TOP)
    arched(w, s, 4.95, 2.9, 4.35, k)
    beam = 10.1
    reach = half*(TOP-beam)/(TOP-z)
    w.box(s, beam, 2*reach-.7, .28, .24, WOOD, .12)
    if m.detail:
        for u in (-1.5, -.75, 0, .75, 1.5):
            w.box(s+u, beam+.24, .15, .2, max(.2, (reach-abs(u))*PITCH-.4), WOOD, .08)


def buttress(w, s, z):
    w.box(s, FOOT, .62, .82, z-1.55-FOOT, RED, .3, SILL)
    w.box(s, z-1.55, .56, .48, 1.55, RED, .16, SILL)


def slope(m, outer, inner, y0, y1, tint):
    """One roof plane between two (x, z) lines, wound to face up."""
    (a, z), (b, t) = outer, inner
    if a > b:
        m.quad((a, y0, z), (a, y1, z), (b, y1, t), (b, y0, t), tint)
    else:
        m.quad((a, y1, z), (a, y0, z), (b, y0, t), (b, y1, t), tint)


def nave(m):
    x0, x1, y0, y1 = WEST+.37, EAST-.35, SOUTH+.39, NORTH-.4
    m.prism(rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0), FOOT, 4.6, RED, cap=False)
    slope(m, (WEST, EAVE), (RIDGE, TOP), SOUTH, NORTH, SLATE)
    slope(m, (EAST, EAVE), (RIDGE, TOP), SOUTH, NORTH, SLATE)
    m.box(RIDGE, (SOUTH+NORTH)/2, TOP-.08, .3, NORTH-SOUTH, .2, "87574a", bottom=False)
    # Bargeboards, omitting the length hidden behind the northwest wing.
    for y, left in ((SOUTH, WEST), (NORTH, -6.9)):
        z = TOP-(RIDGE-left)*PITCH
        m.beam((left, y, z-.1), (RIDGE, y, TOP-.1), .15, WOOD, 4)
        m.beam((RIDGE, y, TOP-.1), (EAST, y, EAVE-.1), .15, WOOD, 4)

    south = m.wall((x0, y0), (x1, y0))
    north = m.wall((x1, y1), (x0, y1))
    gable(m, south, RIDGE-x0, 2)
    gable(m, north, x1-RIDGE, 5)
    c = RIDGE-x0
    lights(south, c, 1.25, 2.6, 2.3, 3, 4)
    for u in (-4.4, 4.4):
        lights(south, c+u, 1.25, 1.5, 2.1, 2, 6)
    # Two small south doors share the slope, one up a short brick stair.
    south.panel(c-.95, -2.1, 1.15, 2.3, WOOD, .06)
    south.panel(c+.95, -1, 1.15, 1.95, WOOD, .06)
    south.panel(c+.95, .16, .8, .68, DARK, .1)
    south.box(c+.95, FOOT, 1.7, 1.3, -1.03-FOOT, RED, .65, SILL)
    for j in range(3 if m.detail else 1):
        south.box(c+.95, FOOT, 1.7, .4, -1.24-.21*j-FOOT, RED, 1.5+.4*j, SILL)
    # North service door and short brick stoop.
    north.panel(3.2, 1.05, 1.4, 2.65, WOOD, .06)
    if m.detail:
        north.panel(3.2, 1.12, 1.08, 2.42, "392823", .1)
    north.box(3.2, -1.5, 2.2, .9, 2.52, RED, .45, SILL)
    north.box(3.2, -1.5, 2.2, .5, 2.2, RED, 1.15, SILL)

    # Seven bays on the downhill side, including the short northwest wing.
    west = m.wall((x0, WING-.36), (x0, y0))
    step = west.length/7
    for j in range(7):
        lights(west, (j+.5)*step, 1.25, 2.55, 2.35, 3, j)
        if j > 1:  # The hill covers the lower storey at the north end.
            lights(west, (j+.5)*step, -1.8, 1.75, 1.5, 2, j, GLOW if j == 4 else DARK)
    for j in range(8):
        buttress(west, min(max(j*step, .31), west.length-.31), 3.75)
    if m.detail:
        west.box(west.length/2, .45, west.length-1, .16, .16, SILL, .04)
    east = m.wall((x1, -2.81), (x1, y1))
    step = east.length/5
    for j in range(5):
        lights(east, (j+.5)*step, 1.25, 2.1, 2.35, 3, j+3)
        buttress(east, min((j+1)*step, east.length-.31), 3.75)
    m.box(WEST-.02, (SOUTH+WING)/2, EAVE-.17, .2, WING-SOUTH, .17, GUTTER)
    m.box(EAST+.02, (-2.81+NORTH)/2, EAVE-.17, .2, NORTH+2.81, .17, GUTTER)


def wing(m):
    """The west slope carries on past the north gable, over a small offset peak."""
    x0, x1, y0, y1 = WEST+.37, -4.85, NORTH-.4, WING-.36
    peak, high = -6.9, EAVE+(-6.9-WEST)*PITCH
    low = high-(-4.53-peak)*PITCH
    slope(m, (WEST, EAVE), (peak, high), NORTH, WING, SLATE)
    slope(m, (-4.53, low), (peak, high), NORTH, WING, SLATE)
    m.quad((x0, y1, FOOT), (x0, y0, FOOT), (x0, y0, 4.6), (x0, y1, 4.6), RED)
    side = m.wall((x1, y0), (x1, y1))
    front = m.wall((x1, y1), (x0, y1))
    for w in (side, front):
        w.panel(w.length/2, FOOT, w.length, 4.6-FOOT, RED, 0)
        w.box(w.length/2, 4.44, w.length, .2, .26, WOOD, .04)
    side.panel(side.length/2, 4.6, side.length, low-4.3, TILE, 0)
    at = lambda x, z: (x, y1, z)
    m.quad(at(x1, 4.6), at(x0, 4.6), at(peak, high-.06), at(x1, low+.3), TILE)
    m.beam((WEST, WING, EAVE-.1), (peak, WING, high-.1), .13, WOOD, 4)
    m.beam((peak, WING, high-.1), (-4.53, WING, low-.1), .13, WOOD, 4)
    side.panel(1.3, .75, 1.15, 2.35, WOOD, .06)
    for u in (1.7, 3.6):
        front.panel(u, 1.5, .42, 1.65, DARK, .06)
        front.box(u, 1.36, .66, .2, .14, SILL, .05)


def porch(m):
    y0, y1, ridge = -8.75, -3.15, -5.59
    out, high = 8.05, 7.9
    m.box(5.95, (y0+y1)/2, FOOT, 3.5, y1-y0, 4.6-FOOT, RED, top=False, bottom=False)
    meet = lambda z: RIDGE+(TOP-z)/PITCH
    for y in (-2.81, -8.37):
        a, b = (out, y, EAVE), (out, ridge, high)
        c, d = (meet(high), ridge, high), (meet(EAVE), y, EAVE)
        m.quad(*((a, d, c, b) if y < ridge else (a, b, c, d)), SLATE)
        m.beam((out, y, EAVE-.1), (out, ridge, high-.1), .14, WOOD, 4)
    m.beam((meet(high), ridge, high), (out, ridge, high), .11, "87574a", 5)
    w = m.wall((7.7, y0), (7.7, y1))
    c = ridge-y0
    m.tri(w.pt(.38, 4.5), w.pt(w.length, 4.5), w.pt(c, high-.1), RED)
    pointed(w, c, -.4, 3.7, 4.75, STONE, .1)
    pointed(w, c, -.4, 2.45, 3.75, "2c2625", .16)
    w.panel(c, -.2, 1.75, 2.35, warm("71543f"), .2)
    w.panel(c, 5, .5, 1.45, LOUVER, .08)
    if m.detail:
        w.panel(c, -.2, .1, 2.35, WOOD, .24)
        w.panel(c, 2.15, 1.9, .13, WOOD, .24)
        # Rough voussoirs stand proud at uneven depths.
        for j in range(5):
            for sign in (-1, 1):
                w.box(c+sign*1.53, -.3+j*.48, .57, .2+.07*(j % 2), .43, STONE, .16)
        w.box(c, 4.88, .78, .2, .13, SILL, .06)
    w.box(c, -1.5, 3.9, 1.1, 1.2, "9b7564", .6, SILL)
    m.light(*w.xy(c, 1.2), 2.7, 5.5, "ffbf80")


def tower(m):
    x, y, size, top = 5.6, -10.9, 4.3, 9.1
    plan = rectangle(x, y, size, size)
    m.prism(plan, FOOT, top, RED, cap=False)
    for k, w in enumerate(m.walls(plan)):
        c = size/2
        w.box(c, top-.4, size+.4, .3, .4, WOOD, .08)
        if k != 3:
            w.box(c, 4.35, size+.12, .16, .2, SILL, .03)
        for s in (c-.62, c+.62):
            if k in (0, 1):
                w.panel(s, 1.2, .82, 2.1, GLOW if (k, s < c) == (1, True) else DARK, .08)
                if m.detail:
                    w.box(s, 3.3, 1.12, .18, .34, STONE, .05)
                    w.box(s, 1.02, 1.05, .22, .16, SILL, .06)
                    w.panel(s, 2.3, .82, .08, WOOD, .11)
            if k != 3:
                if m.detail:
                    w.arch(s, 5.5, 1.16, 2.55, STONE, .06, 8)
                w.arch(s, 5.55, .82, 2.3, DARK, .11, 8 if m.detail else 3)
    # Square copper spire with a bell-cast foot, hip rolls and four louvred lucarnes.
    levels = [(top, 2.6), (top+.85, 1.95), (15.95, .06)]
    for (z, r), (h, s) in zip(levels, levels[1:]):
        m.prism(rectangle(x, y, 2*r, 2*r), z, h, COPPER, cap=False, roof=rectangle(x, y, 2*s, 2*s))
        for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            m.beam((x+i*r, y+j*r, z), (x+i*s, y+j*s, h), .07, SEAM, 4)
    m.column(x, y, 15.8, .07, .46, SEAM, 6)
    for w in m.walls(rectangle(x, y, 3.7, 3.7)):
        c, z, h = 1.85, top+.8, 1.35
        w.box(c, z, 1.15, 1.3, h, COPPER, -.65, False)
        w.panel(c, z+.18, .78, h-.24, LOUVER, .05)
        m.tri(w.pt(c-.57, z+h), w.pt(c+.57, z+h), w.pt(c, z+h+1.25), COPPER)
        front, back = w.pt(c, z+h+1.3, .16), w.pt(c, z+h+1.3, -1.6)
        a, b = w.pt(c-.74, z+h-.12, .16), w.pt(c-.74, z+h-.12, -1.6)
        d, e = w.pt(c+.74, z+h-.12, .16), w.pt(c+.74, z+h-.12, -1.6)
        m.quad(a, front, back, b, COPPER)
        m.quad(d, e, back, front, COPPER)
        if m.detail:
            m.beam(front, back, .055, SEAM, 4)
            for j in range(4):
                w.box(c, z+.3+j*.25, .78, .1, .06, SEAM, .08)


def build(m):
    nave(m)
    wing(m)
    porch(m)
    tower(m)
