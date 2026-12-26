"""Telok Ayer Chinese Methodist Church. White arcaded hall, corner towers, Chinese roof pavilion.

The narrow pavilion front faces south, the covered walkway faces Telok Ayer Street to the west.
"""
from math import cos, sin, pi
from art import Wall, along, ashlar, brick, clay, glass, warm

# South front 13.5 m, north end 17.5 m, 26 m deep. Rounded estimates.
SW, SE, NE, NW = (-6.75, -13), (6.75, -13), (8.75, 13), (-8.75, 13)
RING = [SW, SE, NE, NW]

PLACE = dict(name="Telok Ayer Chinese Methodist Church", at=[103.847, 1.27847], angle=0,
             group="attraction", view=[0, 0, 8.5, 19.2, 60, 42], detail=70,
             replace=[RING],
             lot=dict(ground=[(-7.75, -14), (7.75, -14), (9.75, 14), (-9.75, 14)], surface="plaza"))

WHITE = "eee9de"
SHADE = "d5cec1"
BEIGE = "d3c7b5"
TRIM = "f7f3ea"
MAROON = "6b2b2d"
LOUVRE = "8c3536"
DARK = "3c2b2b"
TILE = clay("b9573f")
ROOF = clay("9c4636")
EAVE = "5d2629"
BRICK = brick("7d3a35")
PANE = glass("4d4238")
AMBER = "c28f35"
LIT = warm("f0b45c")

HALL, ATTIC, TOWER, ANNEX = 9.7, 12.3, 14.8, 17.2
WALK = 4.7          # top of the arcade
REAR, HALL_N, HALL_S = 9.2, 3.8, -7.6  # y of annex, rear block and south towers


def half(y, inset=0):
    return 6.75 + (y+13)/26*2 - inset


def slab(y0, y1, inset=0):
    return [(-half(y0, inset), y0), (half(y0, inset), y0),
            (half(y1, inset), y1), (-half(y1, inset), y1)]


def disc(w, s, z, r, paint, out, n):
    c = w.pt(s, z, out)
    p = [w.pt(s+r*cos(2*pi*i/n), z+r*sin(2*pi*i/n), out) for i in range(n)]
    for a, b in zip(p, p[1:]+p[:1]):
        w.model.tri(c, a, b, paint)


def arched_face(w, s0, s1, count, spring, top, width, n, depth=.45):
    """A wall strip with open round arches. Piers continue to the ground."""
    pitch, r, m = (s1-s0)/count, width/2, w.model
    for i in range(count):
        c = s0+pitch*(i+.5)
        for a, b in ((c-pitch/2, c-r), (c+r, c+pitch/2)):
            w.panel((a+b)/2, spring, b-a, top-spring, WHITE, 0)
        curve = [(c-r*cos(pi*j/n), spring+r*sin(pi*j/n)) for j in range(n+1)]
        for (a, h), (b, k) in zip(curve, curve[1:]):
            m.quad(w.pt(a, h), w.pt(b, k), w.pt(b, top), w.pt(a, top), WHITE)
            if m.detail:
                m.quad(w.pt(a, h, -depth), w.pt(b, k, -depth), w.pt(b, k), w.pt(a, h), SHADE)


def awning(w, s, width, z, reach=1.5):
    """Hipped terracotta hood on two corbelled brick brackets."""
    m = w.model
    a, b = s-width/2, s+width/2
    lo = [w.pt(a, z, 0), w.pt(a, z, reach), w.pt(b, z, reach), w.pt(b, z, 0)]
    hi = [w.pt(a+.55, z+1.05, .02), w.pt(b-.55, z+1.05, .02)]
    m.quad(lo[1], lo[2], hi[1], hi[0], TILE)
    m.tri(lo[0], lo[1], hi[0], TILE)
    m.tri(lo[2], lo[3], hi[1], TILE)
    m.quad(lo[3], lo[2], lo[1], lo[0], EAVE)
    if m.detail:
        w.box(s, z-.22, width-.2, .14, .24, EAVE, reach-.12)
        for e in (a+.5, b-.5):
            w.box(e, z-1.05, .42, .5, .85, BRICK, .25)
            w.box(e, z-.5, .42, .95, .3, BRICK, .48)


def roundel(w, s, z, fill, cross=False):
    n = 20 if w.model.detail else 10
    disc(w, s, z, .98, BRICK, .05, n)
    disc(w, s, z, .66, BRICK if cross else fill, .09, n)
    if cross:
        w.panel(s, z-.68, .3, 1.36, TRIM, .13)
        w.panel(s, z-.15, 1.36, .3, TRIM, .135)
    elif w.model.detail:
        w.panel(s, z-.64, .07, 1.28, MAROON, .12)
        w.panel(s, z-.035, 1.28, .07, MAROON, .125)


def tower_top(w, s, columns, lit=()):
    """Paired casements under louvred transoms, with a small brick motif above."""
    m = w.model
    for i in range(columns):
        x = s+(i-(columns-1)/2)*.92
        w.panel(x, 10.1, .66, 1.3, LIT if i in lit else PANE, .05)
        w.panel(x, 11.62, .66, .72, LOUVRE, .05)
        if m.detail:
            w.panel(x, 10.1, .06, 1.3, MAROON, .08)
            w.panel(x, 10.72, .66, .06, MAROON, .085)
    wide = columns*.92+.2
    if m.detail:
        w.box(s, 9.9, wide, .28, .14, TILE, .13)
        for i in range(columns*2):
            x = s+(i-(columns*2-1)/2)*wide/(columns*2)
            for z in (13.2, 13.62):
                w.panel(x, z, .28, .2, BRICK, .04)
    else:
        w.panel(s, 13.3, wide-.3, .4, "b58f86", .04)


def small_windows(w, s, lit=False):
    """Square light over two ventilation slots, repeated beside each tower stair."""
    for i, x in enumerate((s-1.15, s+1.15)):
        w.panel(x, 6.55, .78, .85, LIT if lit and i else PANE, .05)
        for k in (-.24, .24):
            w.panel(x+k, 5.35, .27, .85, DARK, .05)


def hall_side(m, w, s0, s1, lit):
    """Three broad blind arches, each with a tall and two shorter shutters."""
    bay = (s1-s0)/3
    for i in range(3):
        c = s0+bay*(i+.5)
        if m.detail:
            pts = [(c-1.5*cos(pi*j/12), 7.45+1.5*sin(pi*j/12)) for j in range(13)]
            for (a, h), (b, k) in zip(pts, pts[1:]):
                m.quad(w.pt(a, h, .07), w.pt(b, k, .07),
                       w.pt(c+(b-c)*1.07, 7.45+(k-7.45)*1.07, .07),
                       w.pt(c+(a-c)*1.07, 7.45+(h-7.45)*1.07, .07), SHADE)
        for x, h in ((-.92, 1.75), (0, 2.65), (.92, 1.75)):
            w.arch(c+x, 6.05, .62, h, LIT if (i, x) in lit else LOUVRE, .05, 6 if m.detail else 3)
        for z in (4.8, 5.85):
            w.box(c, z, bay-.35, .14, .16, BRICK, .07)
        for k in range(6 if m.detail else 0):
            w.panel(c+(k-2.5)*.5, 5.02, .25, .76, DARK, .045)
        # Gallery shutters sit back between short columns.
        w.panel(c, 10.1, bay-.65, 1.85, LOUVRE, -.3)
        for k in range(1, 5 if m.detail else 1):
            w.panel(c-(bay-.65)/2+k*(bay-.65)/5, 10.1, .09, 1.85, MAROON, -.27)
    for i in (1, 2):
        x = s0+bay*i
        m.column(*w.xy(x, -.12), HALL, .17, ATTIC-HALL, TRIM, 8 if m.detail else 4, cap=False)
        # Rainwater heads and pipes mark the bays.
        w.box(x, 0, .16, .16, 8.7, TRIM, .1)
        w.box(x, 8.7, .55, .4, .5, TRIM, .2)
        if m.detail:
            w.box(x, 9.2, .62, .46, .14, BRICK, .23)
    w.box((s0+s1)/2, HALL-.02, s1-s0, .26, .14, TILE, .1)


def pavilion(m):
    x0, y0, y1 = 3.25, -12.0, -5.9
    ring = [(-x0, y0), (x0, y0), (x0, y1), (-x0, y1)]
    m.prism(ring, ATTIC, 16.7, WHITE, cap=False)
    for k, w in enumerate(m.walls(ring)):
        for i in range(3):
            s = w.length*(i+.5)/3
            w.arch(s, 13.3, 1.15, 2.6, LIT if (k, i) == (0, 1) else LOUVRE,
                   .05, 8 if m.detail else 4)
            if m.detail:
                w.panel(s, 13.3, .08, 2.5, MAROON, .08)
                for d in (-.6, 0, .6):
                    w.panel(s+d, 16.15, .3, .17, BRICK, .05)
    # Hipped sweep: the eave climbs toward four upturned corners.
    yc, hx, hy = (y0+y1)/2, x0+1.25, (y1-y0)/2+1.25
    n = 8 if m.detail else 4

    def eave(side, t, drop=0):
        u = 2*t-1
        flare = abs(u)**3
        x, y = ((u*hx, -hy), (hx, u*hy), (-u*hx, hy), (-hx, -u*hy))[side]
        return x*(1+.05*flare), yc+y*(1+.05*flare), 16.75+.85*flare-drop

    def ridge(side, t):
        u = 2*t-1
        return ((u*1.9, yc, 19.35), (1.9, yc, 19.35), (-u*1.9, yc, 19.35), (-1.9, yc, 19.35))[side]

    def mid(side, t):
        a, b = eave(side, t), ridge(side, t)
        x, y, z = along(a, b, .5)
        return x, y, z-.33
    for side in range(4):
        for i in range(n):
            a, b = i/n, (i+1)/n
            m.quad(eave(side, a), eave(side, b), mid(side, b), mid(side, a), ROOF)
            m.quad(mid(side, a), mid(side, b), ridge(side, b), ridge(side, a), ROOF)
            m.quad(eave(side, a, .32), eave(side, b, .32), eave(side, b), eave(side, a), EAVE)
            p, q = eave(side, a, .32), eave(side, b, .32)
            m.quad((p[0]*.72, yc+(p[1]-yc)*.72, 16.6), (q[0]*.72, yc+(q[1]-yc)*.72, 16.6), q, p, EAVE)
        # Hip ribs end in the lifted corners.
        m.beam(eave(side, 0), mid(side, 0), .13, EAVE, 4)
        m.beam(mid(side, 0), ridge(side, 0), .13, EAVE, 4)
    m.box(0, yc, 19.25, 4.1, .26, .35, EAVE)


def build(m):
    curve = 8 if m.detail else 4
    south, east, north, west = m.walls(RING)
    L = west.length
    k = L/26                        # wall metres per metre of depth
    at = lambda y: (13-y)*k         # station along the west wall
    et = lambda y: (y+13)*k         # and the east wall
    m.cap([(-7.7, -13.95), (7.7, -13.95), (9.7, 13.95), (-9.7, 13.95)], .04, "b9b3a8")

    # Ground storey: the west side is an open covered walkway.
    a, b = at(HALL_N), at(HALL_S)
    inner = [(-half(HALL_S)+2.3, HALL_S), (half(HALL_S), HALL_S),
             (half(HALL_N), HALL_N), (-half(HALL_N)+2.3, HALL_N)]
    m.prism(inner, 0, WALK, SHADE, cap=False)
    m.prism(slab(-13, HALL_S), 0, WALK, WHITE, cap=False)
    m.prism(slab(HALL_N, 13), 0, WALK, WHITE, cap=False)
    m.cap(slab(HALL_S, HALL_N)[::-1], WALK, SHADE)
    m.prism(RING, WALK, HALL, WHITE, cap=False)

    arched_face(west, a, b, 6, 2.9, WALK, 1.52, curve)
    pitch = (b-a)/6
    for i in range(7):
        s = a+pitch*i
        x, y = west.xy(s, -.23)
        if i in (0, 6):
            continue
        if i % 2:
            m.column(x, y, 0, .23, 2.5, TRIM, 10 if m.detail else 5, .19, cap=False)
            if m.detail:
                m.column(x, y, 0, .33, .4, TRIM, 10)
        else:
            west.box(s, 0, .42, .44, 2.5, WHITE, -.23)
        west.box(s, 2.5, .52, .5, .4, TRIM, -.2)
    back = Wall(m, inner[3], inner[0])
    for i in range(6):
        back.panel(back.length*(i+.5)/6, 1.1, .95, 2.2, LIT if i in (1, 4) else PANE, .05)

    # West elevation, from the south tower to the north bay.
    st, nt = (at(-13)+b)/2, (a+at(REAR))/2
    for s in (st, nt):
        west.panel(s, 0, 2.7, 3.15, DARK, .04)
        awning(west, s, 4.3, 3.45)
        small_windows(west, s, s == nt)
    roundel(west, st, 8.5, PANE)
    roundel(west, nt, 8.5, None, True)
    hall_side(m, west, a, b, {(0, 0), (2, .92)})

    # The east side was not photographed. A quiet version of the same rhythm.
    ea, eb = et(HALL_S), et(HALL_N)
    east.panel((ea+eb)/2, 0, eb-ea, WALK, WHITE, .015)
    for i in range(3):
        c = ea+(eb-ea)*(i+.5)/3
        east.arch(c, 6.05, 1.3, 2.5, LIT if i == 1 else LOUVRE, .05, curve)
        east.panel(c, 1.2, 1.4, 2.1, PANE, .05)
        east.panel(c, 10.1, 3.1, 1.85, LOUVRE, -.3)

    # South front: broad hood, slotted band and four amber lights.
    mid = south.length/2
    awning(south, mid, 6.1, 3.45)
    for i, x in enumerate((-2.1, -.7, .7, 2.1)):
        south.panel(mid+x, 0, .95, 3.1, LIT if i == 2 else (DARK if i == 1 else LOUVRE), .04)
        south.arch(mid+x, 7.0, .78, 1.6, LIT if i in (0, 2) else AMBER, .05, 6 if m.detail else 3)
        for d in (-.23, .23):
            south.panel(mid+x+d, 4.95, .23, 1.75, DARK, .05)
    if m.detail:
        for z in (8.95, 9.55):
            south.box(mid, z, 6.0, .14, .1, TRIM, .06)
        for i in range(9):
            south.panel(mid+(i-4)*.64, 9.18, .24, .22, BRICK, .05)
    for s in (1.85, south.length-1.85):
        roundel(south, s, 8.3, AMBER)
        south.panel(s, 0, 1.6, 2.9, DARK, .04)

    # Attic gallery behind the towers, then a low tiled roof.
    m.prism(slab(HALL_S, HALL_N, .32), HALL, ATTIC, WHITE, cap=False)
    m.prism([(-3.1, -12.68), (3.1, -12.68), (3.1, HALL_S), (-3.1, HALL_S)], HALL, ATTIC, WHITE, cap=False)
    for x in (-2.05, 0, 2.05):
        south.panel(mid+x, 10.1, 1.75, 1.85, LOUVRE, -.27)
    for x in (-1.02, 1.02):
        m.column(x, -12.85, HALL, .15, ATTIC-HALL, TRIM, 8 if m.detail else 4, cap=False)
    m.cap(slab(HALL_S, HALL_N), HALL, SHADE)
    m.cap([(-3.1, -13), (3.1, -13), (3.1, HALL_S), (-3.1, HALL_S)], HALL, SHADE)
    for e in (-1, 1):
        p = [(e*(half(HALL_S)+.45), HALL_S), (e*(half(HALL_N)+.45), HALL_N)]
        lo, hi = [(*q, ATTIC) for q in p], [(0, HALL_S, 14.3), (0, HALL_N, 14.3)]
        roof = (lo[0], lo[1], hi[1], hi[0])
        m.quad(*(roof if e > 0 else roof[::-1]), ROOF)
        under = [(e*(half(y)-.32), y, ATTIC) for y in (HALL_N, HALL_S)]
        soffit = (lo[1], lo[0], under[1], under[0])
        m.quad(*(soffit if e > 0 else soffit[::-1]), EAVE)
        m.beam(lo[0], lo[1], .13, EAVE, 4)
    m.quad((-3.1, -13.6, 12.2), (3.1, -13.6, 12.2), (3.1, -11.9, 13.05), (-3.1, -11.9, 13.05), TILE)
    m.quad((-3.1, -12.6, 12.2), (3.1, -12.6, 12.2), (3.1, -13.6, 12.2), (-3.1, -13.6, 12.2), EAVE)
    m.beam((-3.1, -13.6, 12.2), (3.1, -13.6, 12.2), .11, EAVE, 4)

    # Two south towers and the full-width rear block.
    for e in (-1, 1):
        ring = [(e*3.1, -13), (e*half(-13), -13), (e*half(HALL_S), HALL_S), (e*3.1, HALL_S)]
        if e < 0:
            ring.reverse()
        m.prism(ring, HALL, TOWER, WHITE, cap="c9c2b5")
        if m.detail:
            m.edge(ring, TOWER, .1, TRIM, 4)
    tower_top(west, st, 3, (1,))
    tower_top(west, nt, 3, (2,))
    tower_top(east, et(-10.3), 3, (0,))
    tower_top(east, et(6.5), 3)
    tower_top(south, 1.85, 2, (0,))
    tower_top(south, south.length-1.85, 2)

    rear = slab(HALL_N, REAR)
    m.prism(rear, HALL, TOWER, WHITE, cap="c9c2b5")
    if m.detail:
        m.edge(rear, TOWER, .1, TRIM, 4)
    lo = slab(HALL_N+.5, REAR-.05, 1.5)
    hi = [(-4, 6.4), (4, 6.4), (4, 6.8), (-4, 6.8)]
    m.prism(lo, TOWER+.02, 16.3, ROOF, roof=hi)

    # The north bay carries the taller recent block, seen in an October 2025 view.
    white = [(-half(REAR), REAR), (1.2, REAR), (1.2, 13), (-half(13), 13)]
    tan = [(1.2, REAR), (half(REAR), REAR), (half(12.5), 12.5), (1.2, 12.5)]
    m.prism(white, HALL, ANNEX, WHITE, cap="c9c2b5")
    m.prism(tan, HALL, ANNEX-.5, BEIGE, cap="c9c2b5")
    m.cap([(1.2, 12.5), (half(12.5), 12.5), (half(13), 13), (1.2, 13)], HALL, TRIM)
    s = at(REAR)/2
    west.panel(s, 5.0, 3.0, 11.7, LOUVRE, .06)
    for i in range(15 if m.detail else 0):
        west.panel(s, 5.4+i*.76, 3.0, .12, MAROON, .09)
    west.arch(s, 0, 2.3, 4.1, DARK, .05, curve)
    west.panel(s, .1, 1.1, 2.4, LIT, .08)
    north.panel(north.length-1.9, 0, 1.7, 3.1, DARK, .05)
    north.panel(north.length-7.6, 10.2, .9, 2.4, SHADE, .05)
    back = Wall(m, (half(12.5), 12.5), (1.2, 12.5))
    back.box(back.length/2, HALL+.6, .16, .1, 5.2, MAROON, .06)
    back.box(back.length/2, 13.6, 2.2, .1, .16, MAROON, .07)

    pavilion(m)
