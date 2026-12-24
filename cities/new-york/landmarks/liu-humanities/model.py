"""The brick loft at LIU Brooklyn, with sawtooth skylights and a glazed campus bridge."""
from art import brick, glass, metal, warm, window, edges

PLACE = dict(name="LIU Humanities Building", at=[-73.9812478, 40.6914153], angle=6.5,
             group="building", detail=66, view=[1, -5, 20, 18.25, 56, -31],
             anchor=[0, 0, 48], replace=[[0, 0, 5, 5]])

FLOOR = 4.59
ROOF = 41.31                      # surveyed roof, nine even storeys
SHADE = brick("8c766b")           # window walls
FACE = brick("a78b7d")            # stair towers and entrance bay
STONE = "cdbfae"
PANE = glass("536f80")
SMOKE = glass("33434e")
STEEL = metal("7b8f8b")
TAR = "555a61"


def box(x0, x1, y0, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def occupied(i, j, side):
    """The same scattered rooms at both levels of detail."""
    return (i*i*5 + i*3 + j*j*2 + j*7 + side*4) % 17 in (1, 6)


def coping(m, ring, z, tint=STONE):
    for a, b in edges(ring):
        w = m.wall(a, b)
        w.panel(w.length/2, z-.42, w.length, .42, tint, .07)


def window_wall(m, a, b, side, bays=5):
    """Broad loft openings between brick piers, one per bay and storey."""
    w = m.wall(a, b)
    step = (w.length-1.5)/bays
    for i in range(bays):
        s = .75+step*(i+.5)
        for j in range(9):
            z = j*FLOOR+1.25
            tint = window("e6bd83") if occupied(i, j, side) else PANE
            w.panel(s, z, step-1.35, 2.35, tint, .09)
            if m.detail:
                w.panel(s, z-.2, step-1.1, .2, STONE, .16)
                for k in (-1, 1):
                    w.panel(s+k*(step-1.35)/6, z, .11, 2.35, "39434a", .15)
                w.panel(s, z+1.62, step-1.35, .09, "39434a", .14)
    if m.detail:
        for i in range(bays+1):
            w.box(.75+step*i, 0, .62, .3, ROOF-.5, SHADE, .15)


def stair_tower(m, ring, top):
    m.prism(ring, -3, top, FACE, TAR)
    for i, w in enumerate(m.walls(ring)):
        if i == 2:
            continue
        for j in range(1, 10):
            w.panel(w.length/2, j*FLOOR-.17, w.length, .34, STONE, .07)
    coping(m, ring, top)


def ribbon(m, w, z, h, n, lights=()):
    """A long opening with individual panes. Only named panes are occupied."""
    width = w.length-.7
    w.panel(w.length/2, z, width, h, SMOKE, .08)
    for i in lights:
        w.panel(.35+width*(i+.5)/n, z+.12, width/n-.16, h-.24, window("dfc99d"), .13)
    if m.detail:
        for i in range(n+1):
            w.panel(.35+width*i/n, z, .1, h, STEEL, .17)
        for y in (z-.12, z+h):
            w.panel(w.length/2, y, width+.2, .12, STEEL, .17)


def entrance_bay(m):
    # The upper bay projects above a recessed, double-height glass entrance.
    ring = box(-5.5, 4.9, -24, -14.6)
    m.prism(ring, 8.6, 45.2, FACE, TAR, bottom=True)
    coping(m, ring, 45.2)
    w = m.wall(ring[0], ring[1])
    ribbon(m, w, 35.4, 3.2, 9, (3, 6))
    ribbon(m, w, 32.4, 1.3, 9, (1,))
    ribbon(m, w, 21.7, 3, 10, (7,))
    ribbon(m, w, 14.7, 1.3, 9, (4,))
    w.panel(5.2, 8.6, 10.4, .38, STONE, .07)

    m.prism(box(-5.5, 4.9, -22.3, -20), -3, 8.6, FACE, cap=False)
    d = m.wall((-5, -22.3), (4.4, -22.3))
    d.panel(4.7, .05, 9.4, 8.2, SMOKE, .06)
    for i in (1, 2, 3):
        d.panel(9.4*(i+.5)/5, .15, 1.55, 2.6, warm("8c7656"), .1)
    d.panel(4.7, 3.05, 9.4, .85, glass("86aaa6"), .12)
    if m.detail:
        for i in range(6):
            d.panel(.06+9.28*i/5, .05, .12, 8.2, "b9c1c0", .17)
        for z in (2.85, 3.95, 5.35, 6.8, 8.13):
            d.panel(4.7, z, 9.4, .12, "b9c1c0", .19)


def skylights(m):
    # Four north-facing lights. Each dark slope rises away from the south.
    x0, x1, low, high = -11.2, 11.2, ROOF+.35, 44.75
    for i in range(4):
        y0, y1 = -14.2+i*7.1, -8.9+i*7.1
        m.prism(box(x0, x1, y0, y1), ROOF, low, "77736f", cap=False)
        m.quad((x0, y0, low), (x1, y0, low), (x1, y1, high), (x0, y1, high), "4b515b")
        m.tri((x1, y0, low), (x1, y1, low), (x1, y1, high), "777876")
        m.tri((x0, y1, low), (x0, y0, low), (x0, y1, high), "777876")
        w = m.wall((x1, y1), (x0, y1))
        w.panel(11.2, low, 22.4, high-low, PANE, 0)
        for k in range(8):
            if (k*5+i*3) % 11 == 2:
                w.panel(2.8*(k+.5), low+.25, 2.45, high-low-.6, window("d8bd8c"), .05)
        m.box(0, y1, high-.1, 22.7, .34, .22, "b8bab7")
        if m.detail:
            for k in range(9):
                w.panel(.06+22.28*k/8, low, .12, high-low, "9aa19f", .1)
            for x in (x0, x1):
                m.beam((x, y0, low+.04), (x, y1, high+.04), .13, "b8bab7", 4)


def rooftop(m):
    # Plant sits inside the chamfered screen at the Willoughby Street end.
    x0, x1, y0, y1, c = -7.9, 7.4, 15.1, 21.6, 1.7
    pen = [(x0+c, y0), (x1-c, y0), (x1, y0+c), (x1, y1-c),
           (x1-c, y1), (x0+c, y1), (x0, y1-c), (x0, y0+c)]
    m.prism(pen, 42.3, 46.2, FACE, "777b7e")
    for a, b in edges(pen):
        w = m.wall(a, b)
        w.box(w.length/2, 46.2, w.length, .2, 1.1, "a9aaa7", -.1)
    for x, y, w, d, h, tint in ((-4.2, 18.4, 3.1, 3.2, .95, "d1d5d2"),
                                (-.2, 18.1, 3.5, 2.7, .8, "8c969a"),
                                (4, 18.6, 2.7, 3.3, .92, "bcc4c3")):
        m.box(x, y, 46.2, w, d, h, metal(tint), bottom=False)
    # Low equipment and the pale hatch on the narrow western roof.
    m.box(-14.4, -9.3, ROOF, 1.8, 2.7, 1.5, "d8dad5", bottom=False)
    if m.detail:
        for y in (-4.6, -1.2, 3.1, 8.7):
            m.box(-13.2, y, ROOF, .8, .8, .75, "a0a5a4", bottom=False)
        for y in (-7.4, 1.8, 9.6):
            m.column(14.6, y, ROOF, .24, .85, "9ba09f", 7)


def bridge(m):
    # A glazed walk between the surveyed east shoulder and south landing.
    x0, x1, north, south, z = 13.95, 16.85, -16.55, -61.9, 8.6
    y, length = (north+south)/2, north-south
    m.box(15.4, y, z, x1-x0, length, .55, STEEL)
    m.box(15.4, y, z+.55, x1-x0-.12, length, 2.75, glass("7b9a9d"), top=False, bottom=False)
    m.box(15.4, y, z+3.3, x1-x0+.1, length, .42, STEEL, top="e1e3dd")
    n = 14
    for a, b, side in (((x0, north), (x0, south), 0), ((x1, south), (x1, north), 1)):
        w = m.wall(a, b)
        for i in range(n+1):
            if m.detail or i % 2 == 0:
                w.panel(.1+(w.length-.2)*i/n, z+.55, .2, 2.75, STEEL, .03)
        if m.detail:
            w.panel(w.length/2, z+1.45, w.length, .12, STEEL, .05)


def build(m):
    body = box(-17.62, 17.68, -16, 14.3)
    m.prism(body, -3, ROOF, SHADE, "716d6b")
    coping(m, body, ROOF+.02)
    window_wall(m, (17.68, -16), (17.68, 14.3), 0)
    window_wall(m, (-17.62, 14.3), (-17.62, -16), 1)
    # Sparse openings on the south ends of the two long wings.
    w = m.wall((-17.62, -16), (17.68, -16))
    for s, side in ((1.85, 0), (33.4, 1)):
        for j in (3, 8):
            w.panel(s, j*FLOOR+1.2, 2, 2.4, SMOKE, .09)

    # Dark glass separates the masonry stairs from the entrance bay.
    m.prism(box(-11.3, 11.4, -20.6, -15.9), -3, ROOF, SMOKE, TAR)
    if m.detail:
        for x, width in ((-6.55, 2), (5.7, 1.5)):
            for j in range(1, 9):
                m.wall((x-width/2, -20.6), (x+width/2, -20.6)).panel(
                    width/2, j*FLOOR, width, .4, "4d5455", .06)
    stair_tower(m, box(-13.9, -7.6, -21.8, -17.6), 43.3)
    stair_tower(m, box(6.5, 13.4, -21.8, -17.8), 43.3)
    entrance_bay(m)

    m.prism(box(-11, 11.2, 14.3, 21.1), -3, ROOF, SHADE, TAR)
    m.prism(box(-7.9, 7.4, 14.45, 23.62), -3, 42.3, FACE, TAR)
    for ring in (box(-14.2, -10.2, 15.6, 22.2), box(9.7, 13.6, 15.5, 22.2)):
        m.prism(ring, -3, 45.4, FACE, TAR)
        coping(m, ring, 45.4)
    # Upper stair landings overlook the low student building to the north.
    w = m.wall((7.4, 23.62), (-7.9, 23.62))
    for j in range(3, 9):
        for k in range(3):
            tint = window("dcb981") if (j, k) in ((4, 2), (7, 0)) else SMOKE
            w.panel(2.55+5.1*k, j*FLOOR+1.2, 2.7, 1.9, tint, .08)
    coping(m, box(-7.9, 7.4, 14.45, 23.62), 42.3)

    skylights(m)
    rooftop(m)
    bridge(m)
