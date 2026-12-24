"""Franklin School. A mansard pavilion between two flat wings and six towers."""
from math import cos, sin, pi, tau
from art import brick, metal, warm, rectangle, shingle, glass, edges

PLACE = dict(
    name='Planet Word',
    at=[-77.029306, 38.90213155],
    angle=0,
    group='museum',
    order=36,
    detail=62,
    replace=[[0.19, -0.03, 4, 4]],
    view=[-1.62, 0.0, 13.19, 19.066, 52, 61],
)

RED = brick("a9523f")
DEEP = brick("8e4335")
WHITE = "e9e1ce"
BAND = "c3b48e"
STONE = "bfb08b"
SLATE = shingle("4b6378")
TILE = "8fa3ad"
CAP = "c6bfa6"
IRON = "59625f"
DARK = glass("3c4c58")
ROOM = warm("4a565b")
DOOR = "8c3450"

BASE = -3
SILLS = (3.6, 8.2, 12.8)
WING, EAVE, DECK = 17.9, 21.7, 27.8
# Outline of the pavilion and the two wings, from the footprint record.
WEST, EAST = -11.31, 12.05
SOUTH, NORTH = -11.0, 10.9


def extrude(w, points, back, front, tint):
    """A convex profile in the wall plane with a front face and thickness."""
    a = [w.pt(s, z, front) for s, z in points]
    b = [w.pt(s, z, back) for s, z in points]
    for i in range(1, len(a)-1):
        w.model.tri(a[0], a[i], a[i+1], tint)
    for (p, q), (u, v) in zip(edges(a), edges(b)):
        w.model.quad(q, p, u, v, tint)


def hood(w, s, z, r, tint, out=.2, thick=.24):
    """Projecting round moulding over a window, with short drops."""
    n = 6
    def at(j, k):
        return w.pt(s+k*cos(pi*j/n), z+k*sin(pi*j/n), out)
    for j in range(n):
        w.model.quad(at(j, r), at(j, r+thick), at(j+1, r+thick), at(j+1, r), tint)
    for k in (-1, 1):
        w.panel(s+k*(r+thick/2), z-.42, thick, .42, tint, out)
    w.panel(s, z+r+thick, .2, .3, tint, out)


def opening(w, s, z, width, h, seed, arched=True):
    """The same rooms stay lit at both detail levels."""
    pane = ROOM if (seed*2654435761 >> 11) % 9 < 2 else DARK
    n = 6 if w.model.detail else 4
    if arched:
        w.arch(s, z, width+.3, h+.15, WHITE, .1, n)
        w.arch(s, z+.1, width, h-.1, pane, .15, n)
    else:
        w.panel(s, z, width+.3, h+.15, WHITE, .1)
        w.panel(s, z+.1, width, h-.1, pane, .15)
    if w.model.detail:
        w.panel(s, z+.1, .1, h-.2, WHITE, .19)
        w.panel(s, z+h*.5, width, .1, WHITE, .2)
        if arched:
            hood(w, s, z+h-width/2, width/2+.24, WHITE)
        else:
            w.panel(s, z+h+.15, width+.55, .18, WHITE, .17)


def courses(w, a, b, tall=False):
    """Sill courses at every floor, then thin stone bands between them."""
    c, width = (a+b)/2, b-a
    for z in SILLS:
        w.panel(c, z-.36, width, .32, WHITE, .07)
    if not w.model.detail:
        return
    for j, z in enumerate(SILLS):
        for k in range(4 if tall and j == 2 else 3):
            w.panel(c, z+.62+k*1.18, width, .24, BAND, .05)


def corbels(w, a, b, z, pitch=.95):
    if not w.model.detail:
        w.panel((a+b)/2, z, b-a, .8, DEEP, .06)
        return
    n = max(1, round((b-a)/pitch))
    for i in range(n):
        w.box(a+(b-a)*(i+.5)/n, z, .4, .3, .82, DEEP, .15)


def tower(m, x, y, r, top):
    """Octagonal ventilation shaft. The corbelled head flares at the cornice."""
    p = pi/8
    m.column(x, y, BASE, r+.16, 2.9-BASE, RED, 8, cap=False, phase=p)
    m.column(x, y, 2.9, r+.24, .34, WHITE, 8, cap=m.detail and None, phase=p)
    m.column(x, y, 3.24, r, top-4.6, RED, 8, cap=False, phase=p)
    m.column(x, y, top-1.36, r, .5, DEEP, 8, r+.3, cap=False, phase=p)
    m.column(x, y, top-.86, r+.3, .86, DEEP, 8, cap=False, phase=p)
    if m.detail:
        m.column(x, y, top-2.4, r+.07, .2, WHITE, 8, phase=p)
        for i in range(8):
            a = tau*i/8
            k = (r+.3)*cos(p)+.09
            m.box(x+k*cos(a), y+k*sin(a), top-.9, .18, .36, .6, WHITE, a)


def finial(m, x, y, z, h):
    m.lathe(x, y, [(.13, z), (.27, z+h*.3), (.08, z+h*.52), (0, z+h)],
            metal("6d6a58"), 6 if m.detail else 4)


def corner(m, x, y):
    tower(m, x, y, 1.32, 18.3)
    m.column(x, y, 18.3, 1.86, .3, CAP, 8, phase=pi/8)
    m.dome(x, y, 18.6, 1.52, 1.85, CAP, 8, 5 if m.detail else 3)
    finial(m, x, y, 20.4, 1.15)


def belfry(m, x, y):
    p = pi/8
    tower(m, x, y, 1.68, 22.3)
    m.column(x, y, 22.3, 2.12, .3, WHITE, 8, phase=p)
    m.column(x, y, 22.6, 2.0, .8, WHITE, 8, 1.72, phase=p)
    m.column(x, y, 23.4, 1.46, 4.5, STONE, 8, cap=False, phase=p)
    ring = [(x+1.46*cos(p+tau*i/8), y+1.46*sin(p+tau*i/8)) for i in range(8)]
    for w in m.walls(ring):
        w.arch(w.length/2, 24.3, .66, 2.45, "2f3432", .04, 5 if m.detail else 3)
    if m.detail:
        for i in range(8):
            a = p+tau*i/8
            m.column(x+1.55*cos(a), y+1.55*sin(a), 23.4, .17, 4.2, STONE, 5, cap=False)
        m.column(x, y, 23.4, 1.8, .55, STONE, 8, 1.72, phase=p)
        m.column(x, y, 27.2, 1.76, .22, WHITE, 8, phase=p)
    m.column(x, y, 27.6, 1.55, .5, STONE, 8, 2.12, cap=False, phase=p)
    m.column(x, y, 28.1, 2.2, .28, CAP, 8, phase=p)
    m.dome(x, y, 28.38, 1.6, 1.75, CAP, 8, 5 if m.detail else 3)
    finial(m, x, y, 30.08, 1.6)


def entrance(w, s, side):
    """Arched iron surround. The stair runs along the wall to the centre."""
    m = w.model
    w.arch(s, 1.5, 3.05, 5.35, WHITE, .16, 8 if m.detail else 5)
    w.arch(s, 1.5, 2.1, 4.7, DARK, .22, 8 if m.detail else 5)
    w.panel(s, 1.5, 1.95, 3.25, DOOR, .27)
    w.panel(s, 4.75, 2.1, .2, WHITE, .28)
    w.box(s, BASE, 3.5, 1.7, 1.5-BASE, STONE, .85)
    n = 6 if m.detail else 3
    for j in range(n):
        w.box(s+side*(1.75+2.4*(j+.5)/n), BASE, 2.4/n, 1.35,
              1.25*(1-j/n)-BASE, STONE, 1.0)
    if m.detail:
        w.panel(s, 1.5, .08, 3.25, "642439", .3)
        for k in (-1, 1):
            m.column(*w.xy(s+k*1.32, .34), 1.5, .13, 3.6, WHITE, 6)
        a, b = s-side*1.7, s+side*1.75
        path = [w.pt(a, 2.45, 1.62), w.pt(b, 2.45, 1.62), w.pt(b+side*2.4, 1.1, 1.62)]
        m.rail(path, .05, IRON, 4)
        for q in path:
            m.beam((q[0], q[1], q[2]-.98), q, .045, IRON, 4)
    m.light(*w.xy(s, 1.2), 4.2, 4.5, "ffbd82")


def dormer(w, s):
    """Stone attic front with two lights, a blank medallion and split gable."""
    m = w.model
    z = 22.4
    w.box(s, z, 6.3, 2.2, 3.5, STONE, -1.05)
    w.box(s, z+3.5, 6.9, 2.4, .3, WHITE, -1.0)
    for k in (-1, 1):
        points = [(s+k*3.45, z+3.8), (s+k*.55, z+3.8), (s+k*.55, z+5.0), (s+k*3.45, z+3.95)]
        extrude(w, points if k < 0 else points[::-1], -2.6, .16, STONE)
        w.panel(s+k*2.0, z+.75, 1.15, 2.2, WHITE, .09)
        w.panel(s+k*2.0, z+.87, .86, 1.95, DARK, .13)
        if m.detail:
            m.beam(w.pt(s+k*3.5, z+4.0, .16), w.pt(s+k*.5, z+5.07, .16), .11, WHITE, 4)
            w.panel(s+k*2.0, z+1.8, .86, .09, WHITE, .17)
            for j in (1.13, 2.92):
                w.box(s+k*j, z, .3, .2, 3.5, WHITE, .12)
    # A plain head and shoulders mark the 1869 portrait bust.
    x, y = w.xy(s, -.25)
    m.column(x, y, z+3.8, .42, .75, STONE, 6)
    m.ellipsoid(x, y, z+4.55, .36, .5, .55, STONE, 6, 4)
    m.ellipsoid(x, y, z+5.0, .27, .27, .7, STONE, 6, 4)
    if m.detail:
        ring = [w.pt(s+.72*cos(tau*i/12), z+1.9+.72*sin(tau*i/12), .12) for i in range(12)]
        for a, b in edges(ring):
            m.tri(w.pt(s, z+1.9, .12), a, b, WHITE)


def roof(m):
    """Patterned slate slopes below a pale membrane deck."""
    x, y = (WEST+EAST)/2, (SOUTH+NORTH)/2
    w, d, inset = EAST-WEST, NORTH-SOUTH, 2.1
    low, high = rectangle(x, y, w, d), rectangle(x, y, w-2*inset, d-2*inset)
    m.prism(low, EAVE+.6, DECK, SLATE, cap="dddcd5", roof=high)
    for wall, upper in zip(m.walls(low), m.walls(high)):
        c = wall.length/2
        wall.box(c, EAVE, wall.length+.5, .9, .7, WHITE, -.2)
        upper.box(upper.length/2, DECK-.12, upper.length+.24, .3, .3, WHITE)
    for a, b in zip(low, high):
        m.beam((*a, EAVE+.65), (*b, DECK), .14, WHITE, 4)
    if not m.detail:
        return
    rise = DECK-EAVE-.6
    for i, wall in enumerate(m.walls(low)):
        def slope(s, t):
            return wall.pt(s, EAVE+.6+rise*t+.02, .05-inset*t)
        n = 15
        for j in range(n):
            s = 2.7+(wall.length-5.4)*(j+.5)/n
            if i == 3 and abs(s-wall.length/2) < 3.9:
                continue
            t = .36 if j % 2 else .6
            m.quad(slope(s, t-.15), slope(s+.48, t), slope(s, t+.15), slope(s-.48, t), TILE)
    for wall in m.walls(high):
        count = round(wall.length/1.5)
        top = DECK+.95
        m.beam(wall.pt(0, top, 0), wall.pt(wall.length, top, 0), .045, WHITE, 4)
        for j in range(count):
            s, half = wall.length*(j+.5)/count, wall.length/count/2
            m.beam(wall.pt(s-half, DECK+.18), wall.pt(s, top+.2), .035, WHITE, 3)
            m.beam(wall.pt(s, top+.2), wall.pt(s+half, DECK+.18), .035, WHITE, 3)
    for u, v, a, b, h in ((-3.1, 4.4, .9, 2.2, .7), (-3.1, -6.1, .9, 1.9, .7),
                          (4.1, -6.1, .8, 1.6, .7), (6.3, 2.2, 2.9, 1.0, .9),
                          (7.4, -1.2, .8, .8, .6), (4.8, 6.4, 1.1, .9, .5)):
        m.box(u, v, DECK, a, b, h, "c5c8c6", bottom=False)


def chimneys(m):
    for x in (-5.6, .4, 6.4):
        for y in (SOUTH-.5, NORTH+.5):
            m.box(x, y, 17.4, 1.05, 1.0, 9.4, RED, bottom=False)
            m.box(x, y, 26.3, 1.4, 1.35, 1.1, DEEP)
            m.column(x, y, 27.4, .7, .5, CAP, 6, .2)
            if m.detail:
                m.box(x, y, 24.9, 1.2, 1.15, .22, WHITE)
                finial(m, x, y, 27.85, .75)


def wing(m, y0, y1, north):
    """Flat roof with a sedum border, sunk behind the pale coping."""
    x0, x1 = -11.12, 11.65
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, BASE, WING, RED, cap="7f9358")
    end = 2 if north else 0
    for i, w in enumerate(m.walls(ring)):
        if i == (0 if north else 2):
            continue
        w.box(w.length/2, WING-.1, w.length, .85, .72, WHITE, -.2)
        w.panel(w.length/2, 2.9, w.length, .32, WHITE, .09)
        corbels(w, 1.2, w.length-1.2, WING-1.0)
        if i == end:
            mid = w.length/2
            courses(w, 1.5, w.length-1.5)
            w.box(mid, BASE, 1.0, .3, WING-1.0-BASE, RED, .1)
            spots = [mid+k*4.75+j*2.3 for k in (-1, 1) for j in (-1, 0, 1)]
        else:
            # Outer towers and belfries cover both ends of the street wall.
            west = i == 3
            towards = (north and west) or (not north and not west)
            mid = w.length/2+(-.25 if towards else .25)
            courses(w, 1.2, w.length-1.2)
            spots = [mid-1.35, mid+1.35]
        for k, s in enumerate(spots):
            for j, z in enumerate(SILLS):
                opening(w, s, z, 1.37, 2.74, 11*i+5*k+3*j+(17 if north else 4), j < 2)
            if m.detail:
                w.panel(s, .55, 1.25, 1.75, WHITE, .06)
                w.panel(s, .65, 1.0, 1.5, DARK, .1)
    c = (y0+y1)/2
    if north:
        m.box(1.6, c-1.6, WING, 12.6, 6.0, .16, "c9c5b8", bottom=False)
        if m.detail:
            m.box(-3.2, c-3.4, WING+.16, 1.1, 1.8, 2.0, "8b8e88", bottom=False)
    else:
        # Louvred screen around the cooling plant.
        ring = rectangle(2.1, c+1.2, 14.2, 7.2)
        m.cap(ring, WING+.12, "b9b1a3")
        for w in m.walls(ring):
            w.box(w.length/2, WING, w.length, .16, 1.75, "a2a7a4")
        m.box(4.6, c+1.9, WING+.12, 6.0, 2.7, 1.5, "8d9593", bottom=False)
        m.box(-2.6, c+1.4, WING+.12, 1.5, 4.6, 1.3, "c8cac5", bottom=False)
        if m.detail:
            for i in range(5):
                for k in (-.65, .65):
                    m.column(2.2+i*1.2, c+1.9+k, WING+1.62, .46, .12, "3f4746", 8)
            for i in range(4):
                m.box(.2+i*2.2, c-1.35, WING+.12, 1.7, 1.0, 1.1, "d0d1cb", bottom=False)


def pavilion(m):
    ring = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    m.prism(ring, BASE, EAVE, RED, cap=False)
    for i, w in enumerate(m.walls(ring)):
        c = w.length/2
        corbels(w, 1.6, w.length-1.6, EAVE-.95)
        if i in (0, 2):
            continue
        w.panel(c, 2.9, w.length, .32, WHITE, .09)
        for a, b in ((-9.0, -5.4), (-4.3, 4.3), (5.4, 9.0)):
            courses(w, c+a, c+b, True)
            if m.detail:
                w.panel(c+(a+b)/2, 17.75, b-a, .24, BAND, .05)
        for k in (-1, 1):
            w.box(c+k*4.85, BASE, 1.1, .34, 20.4-BASE, RED, .1)
            if m.detail:
                w.panel(c+k*7.2, 18.75, 3.0, .75, BAND, .06)
        for k, s in enumerate((-7.2, -2.6, 0, 2.6, 7.2)):
            for j, z in enumerate(SILLS):
                if i == 3 and j == 0 and k in (0, 4):
                    entrance(w, c+s, 1 if k == 0 else -1)
                    continue
                opening(w, c+s, z, 1.52 if j == 2 else 1.37,
                        4.27 if j == 2 else 2.74, 13*i+4*k+7*j)
            if m.detail and k in (1, 2, 3):
                w.panel(c+s, .55, 1.25, 1.75, WHITE, .06)
                w.panel(c+s, .65, 1.0, 1.5, DARK, .1)
        if i == 3:
            dormer(w, c)


def build(m):
    wing(m, -22.13, SOUTH, False)
    wing(m, NORTH, 22.1, True)
    pavilion(m)
    roof(m)
    chimneys(m)
    for x, y in ((-10.85, -21.6), (11.52, -21.6), (11.5, 21.65), (-10.85, 21.65)):
        corner(m, x, y)
    for y in (-11.1, 10.85):
        belfry(m, -11.02, y)
