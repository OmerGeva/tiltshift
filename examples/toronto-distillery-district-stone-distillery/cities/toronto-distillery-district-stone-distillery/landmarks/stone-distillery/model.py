"""Stone Distillery, Gooderham & Worts, with its low stone cellar and brick boiler house."""
from math import cos, sin, pi, tau

from art import ashlar, brick, glass, metal, pavers, shingle, warm

SOUTH, NORTH, WEST, EAST = -12.78, 2.92, -2.58, 45.95
EAVE, RIDGE = 18.1, 22.8
MID = (SOUTH+NORTH)/2
PITCH = (RIDGE-EAVE)/(MID-SOUTH)
BAY = (25.48, 30.97)
GROUND = [(-45.5, -13.7), (24.6, -14), (47.3, -14), (47.3, 16.6), (39.9, 17.8),
          (15.8, 17.8), (15.8, 13.7), (-45.5, 13.4)]

PLACE = dict(name="Stone Distillery", at=[-79.3602097, 43.649809], angle=-1.75,
             group="attraction", view=[4, 0, 9, 18.45, 56, 28], detail=70,
             replace=[[(-45.5, -12.36), (25.48, -12.79), (30.97, -13.1), (45.95, -12.79),
                       (46.25, 15.52), (38.87, 16.7), (17.1, 16.7), (16.8, 12.6), (-45.5, 12.25)]],
             lot=dict(ground=GROUND, surface="plaza"))

STONE = ashlar("c4b69e")
PALE = "cfc4ae"
ARCH = "a4978a"
GREEN = metal("24493c")
TRIM = "2d5645"
ROOF = shingle("4b4b4f")
FLAT = "55565a"
BRICK = brick("8f4636")
BAND = "a5583f"
PANE = glass("36434a")
GLOW = warm("f4c27c")
DUCT = metal("a9adae")

LEVELS = [5.35, 9.6, 13.85]          # stone string courses
ROWS = [(6.0, 2.25), (10.25, 2.25), (14.5, 2.2)]


def opening(m, w, s, z, width, h, lamp=False, rise=.28, surround=ARCH, frame=TRIM):
    """Segmental sash window. Lit rooms stay the same at both levels."""
    pane = GLOW if lamp else PANE
    top = z+h-rise
    if m.detail:
        def crown(grow, out, tint):
            a = width/2+grow
            pts = [(s+a*(1-2*i/4), top+(rise+grow)*sin(pi*i/4)) for i in range(5)]
            for p, q in zip(pts, pts[1:]):
                m.tri(w.pt(s, top, out), w.pt(*p, out), w.pt(*q, out), tint)
        crown(.32, .05, surround)
        crown(0, .1, frame)
        w.panel(s, z, width, h-rise, frame, .1)
        w.panel(s, z+.14, width-.28, (h-rise)*.5-.18, pane, .15)
        w.panel(s, z+(h-rise)*.5+.04, width-.28, (h-rise)*.5, pane, .15)
        w.box(s, z-.2, width+.5, .3, .2, PALE, .1)
    else:
        w.panel(s, z, width, h-.1, pane, .12)


def door(m, w, s, width, h, lamp=False, surround=ARCH):
    n = 8 if m.detail else 4
    if m.detail:
        w.arch(s, 0, width+.8, h+.4, surround, .05, n)
    w.arch(s, 0, width, h, TRIM, .11, n)
    if m.detail:
        for side in (-1, 1):
            w.panel(s+side*width*.22, .9, width*.32, h-width/2-1.1, GLOW if lamp else PANE, .17)
        w.arch(s, h-width/2+.12, width-.4, width/2-.3, GLOW if lamp else PANE, .17, n)


def slab(m, a, b, c, d, tint=ROOF, t=.24, edge=GREEN):
    """Roof plane a-b along the eave, c-d along the ridge, with painted edges."""
    m.quad(a, b, c, d, tint)
    def low(p):
        return p[0], p[1], p[2]-t
    m.quad(low(a), low(b), b, a, edge)
    m.quad(low(b), low(c), c, b, edge)
    m.quad(low(d), low(a), a, d, edge)
    if m.detail:
        m.quad(low(d), low(c), low(b), low(a), edge)


def dormer(m, at, width, lamp):
    """at(u, v, z) maps along the eave and inward from the wall face."""
    v, h = .75, 1.45
    z = EAVE+v*PITCH
    a, top = width/2, z+h
    peak = top+.62
    def back(level):
        return (level-EAVE)/PITCH
    m.quad(at(-a, v, z), at(a, v, z), at(a, v, top), at(-a, v, top), TRIM)
    m.tri(at(-a, v, top), at(a, v, top), at(0, v, peak), TRIM)
    m.tri(at(-a, v, top), at(-a, back(top), top), at(-a, v, z), TRIM)
    m.tri(at(a, v, z), at(a, back(top), top), at(a, v, top), TRIM)
    o, f, drop = a+.28, v-.35, .17
    m.quad(at(-o, f, top-drop), at(0, f, peak+.06), at(0, back(peak), peak+.06),
           at(-o, back(top-drop), top-drop), ROOF)
    m.quad(at(0, f, peak+.06), at(o, f, top-drop), at(o, back(top-drop), top-drop),
           at(0, back(peak), peak+.06), ROOF)
    if m.detail:
        for side in (-1, 1):
            ends = [(side*o, top-drop), (0, peak+.06)][::side*-1]
            (p, h1), (q, h2) = ends
            m.quad(at(p, f, h1-.2), at(q, f, h2-.2), at(q, f, h2), at(p, f, h1), GREEN)
    pane = GLOW if lamp else PANE
    g, e = v-.06, .43
    if m.detail:
        pts = [(e*cos(pi*i/6), z+1.0+e*sin(pi*i/6)) for i in range(7)]
        m.quad(at(-e, g, z+.22), at(e, g, z+.22), at(e, g, z+1), at(-e, g, z+1), pane)
        for p, q in zip(pts, pts[1:]):
            m.tri(at(0, g, z+1), at(p[0], g, p[1]), at(q[0], g, q[1]), pane)
    else:
        m.quad(at(-e, g, z+.22), at(e, g, z+.22), at(e, g, z+1.3), at(-e, g, z+1.3), pane)


def anchors(m, w, spots, z):
    for s in spots:
        pts = [w.pt(s+.23*cos(tau*i/6), z+.23*sin(tau*i/6), .12) for i in range(6)]
        for i in range(1, 5):
            m.tri(pts[0], pts[i], pts[i+1], TRIM)


def quoins(m, w, s, high, z=0):
    while z < high-.5:
        long = int(z/.72) % 2
        width = 1.05 if long else .65
        w.panel(width/2 if s == 0 else w.length-width/2, z, width, .6, PALE, .07)
        z += .72


def strings(m, w, levels=LEVELS):
    for z in levels:
        if m.detail:
            w.box(w.length/2, z, w.length, .3, .26, PALE, .08)
        else:
            w.panel(w.length/2, z, w.length, .26, PALE, .12)


def main_block(m):
    body = [(WEST, SOUTH), (EAST, SOUTH), (EAST, NORTH), (WEST, NORTH)]
    m.prism(body, 0, EAVE, STONE, cap=False)
    for x, flip in ((WEST, 1), (EAST, 0)):
        a, b = ((NORTH, SOUTH) if flip else (SOUTH, NORTH))
        m.tri((x, a, EAVE), (x, b, EAVE), (x, MID, RIDGE), STONE)
    south, east, north, west = m.walls(body)
    o = .42
    low = EAVE-o*PITCH+.14
    x0, x1, top = WEST-.32, EAST+.32, RIDGE+.14
    slab(m, (x0, SOUTH-o, low), (x1, SOUTH-o, low), (x1, MID, top), (x0, MID, top))
    slab(m, (x1, NORTH+o, low), (x0, NORTH+o, low), (x0, MID, top), (x1, MID, top))

    # Eight bays west of the pediment, four to the east.
    left = [1.75+3.5*i for i in range(8)]
    right = [35.35+3.55*i for i in range(4)]
    for w in (south, east, west):
        strings(m, w)
    for i, s in enumerate(left+right):
        for floor, (z, h) in enumerate(ROWS):
            lamp = (i*5+floor*7) % 11 in (1, 4)
            broad = floor == 0 and i in (4, 5, 6)
            opening(m, south, s, z, 2.55 if broad else 1.15, h, lamp)
            if broad and m.detail:
                for t in (-.42, .42):
                    south.panel(s+t, z, .1, h-.3, TRIM, .19)
        if i in (1, 5, 10):
            door(m, south, s, 2.1, 4.0, i != 5)
        else:
            opening(m, south, s, 1.15, 1.15, 1.95, i in (3, 8), .08)
        dormer(m, lambda u, v, z, s=s: (WEST+s+u, SOUTH+v, z), 1.55, i in (2, 9))
    # Plain sign board over the three broad windows.
    south.box(left[5], 8.55, 10, .2, 1.0, "26302f", .2)

    for i, s in enumerate((3.6, 7.85, 12.1)):
        for floor, (z, h) in enumerate(ROWS+[(18.3, 1.75)]):
            if floor < 3 or i == 1:
                zz = 18.65 if floor == 3 else z
                opening(m, east, s, zz, 1.15, h, (i*3+floor*5) % 7 == 1)
            else:
                opening(m, east, s, 17.95, 1.1, 1.6, False)
            if floor:
                zz = (17.95 if i != 1 else 18.65) if floor == 3 else z
                opening(m, west, s, zz, 1.1, 1.6 if floor == 3 else h, (i+floor*3) % 7 == 4)
        if i == 1:
            door(m, east, s, 1.9, 4.1, True)
        else:
            opening(m, east, s, 1.15, 1.15, 1.95, False, .08)
    for i in range(9):
        s = 2.2+3.8*i
        opening(m, north, s, 14.5, 1.1, 2.1, i in (2, 7))

    if m.detail:
        gaps = [3.5*i for i in range(1, 8)]+[37.12, 40.67, 44.22]
        for z in (4.6, 8.95, 13.15, 17.25):
            anchors(m, south, [g for g in gaps if not (z == 8.95 and 13 < g < 25)], z)
            anchors(m, east, (1.4, 5.7, 10, 14.3), z)
        for w in (south, east, west):
            for s in (0, 1):
                quoins(m, w, s, EAVE, 6 if w is west else 0)
        for s in (.35, 14, 27.65, 34, 47.9):
            south.box(s, .2, .16, .16, 17.7, TRIM, .17)
        south.box(14, EAVE-.45, 28, .3, .3, PALE, .1)
        south.box(41.1, EAVE-.45, 14.8, .3, .3, PALE, .1)


def pediment(m):
    x0, x1 = BAY
    y, mid, peak = -13.1, (x0+x1)/2, 20.75
    m.prism([(x0, y), (x1, y), (x1, SOUTH+.3), (x0, SOUTH+.3)], 0, EAVE, STONE, cap=False)
    m.tri((x0, y, EAVE), (x1, y, EAVE), (mid, y, peak), STONE)
    w = m.wall((x0, y), (x1, y))
    strings(m, w)
    o, f, k = .3, y-.3, (peak-EAVE)/((x1-x0)/2)
    side, top = EAVE-o*k+.2, peak+.2
    def back(z):
        return SOUTH+max(0, (z-EAVE-.14)/PITCH)
    slab(m, (x0-o, back(side), side), (x0-o, f, side), (mid, f, top), (mid, back(top), top), edge=PALE)
    slab(m, (x1+o, f, side), (x1+o, back(side), side), (mid, back(top), top), (mid, f, top), edge=PALE)
    c = w.length/2
    door(m, w, c, 1.5, 3.7, True)
    opening(m, w, c, 6.0, 1.45, 3.35, True, .7)
    opening(m, w, c, 10.4, 1.15, 2.1)
    opening(m, w, c, 14.5, 1.15, 2.1)
    n = 10 if m.detail else 6
    for r, out, tint in ((.72, .06, ARCH), (.48, .13, PANE)):
        pts = [w.pt(c+r*cos(tau*i/n), 18.55+r*sin(tau*i/n), out) for i in range(n)]
        for i in range(1, n-1):
            m.tri(pts[0], pts[i], pts[i+1], tint)
    if m.detail:
        for s in (0, 1):
            quoins(m, w, s, EAVE)


def stone_wing(m):
    """The return of the tall stone block, running north from its west end."""
    x0, x1, y1 = WEST, 9.2, 12.64
    mid, top = (x0+x1)/2, 22.4
    k = (top-EAVE)/(x1-mid)
    ring = [(x0, NORTH), (x1, NORTH), (x1, y1), (x0, y1)]
    m.prism(ring, 0, EAVE, STONE, cap=False)
    m.tri((x1, y1, EAVE), (x0, y1, EAVE), (mid, y1, top), STONE)
    o = .4
    side, high = EAVE-o*k+.14, top+.14
    valley = NORTH-(top-EAVE)/PITCH
    end = y1+.32
    slab(m, (x0-o, end, side), (x0-o, NORTH+.42, side), (mid, valley, high), (mid, end, high))
    slab(m, (x1+o, NORTH+.42, side), (x1+o, end, side), (mid, end, high), (mid, valley, high))
    _, east, north, west = m.walls(ring)
    for w in (north, west, east):
        strings(m, w, LEVELS[2:] if w is east else LEVELS)
    for i, s in enumerate((2.6, 7.1)):
        for floor, (z, h) in enumerate(ROWS):
            if floor:
                opening(m, west, s, z, 1.15, h, i == 0 and floor == 2)
            if floor == 2:
                opening(m, east, s, z, 1.15, h)
        dormer(m, lambda u, v, z, s=s: (x0+v, y1-s-u, z), 1.55, i == 1)
    for i, s in enumerate((2.4, 5.9, 9.4)):
        for floor, (z, h) in enumerate(ROWS):
            opening(m, north, s, z, 1.15, h, (i+floor*2) % 5 == 3)
        if i == 1:
            door(m, north, s, 1.9, 3.8, True)
        else:
            opening(m, north, s, 1.15, 1.15, 1.95, False, .08)
    if m.detail:
        for s in (0, 1):
            quoins(m, north, s, EAVE)


def cellar(m):
    """Long single-storey fermenting cellar."""
    x0, x1, y0, y1 = -45.5, WEST, -12.36, 12.25
    eave, ridge = 5.0, 10.4
    ring = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    m.prism(ring, 0, eave, STONE, cap=False)
    mid = (y0+y1)/2
    m.tri((x0, y1, eave), (x0, y0, eave), (x0, mid, ridge), STONE)
    k, o = (ridge-eave)/(mid-y0), .45
    low, high = eave-o*k+.14, ridge+.14
    e = x1-.02
    slab(m, (x0, y0-o, low), (e, y0-o, low), (e, mid, high), (x0, mid, high))
    slab(m, (e, y1+o, low), (x0, y1+o, low), (x0, mid, high), (e, mid, high))
    south, _, north, _ = m.walls(ring)
    for w, doors in ((south, (4, 10)), (north, (3, 8, 12))):
        for i in range(14):
            s = w.length*(i+.5)/14
            if i in doors:
                door(m, w, s, 1.7, 3.2, i != 4)
            else:
                opening(m, w, s, 1.2, 1.15, 2.0, i in (1, 7), .12)
    # Roof hatches and small ridge vents.
    for x, y, w, d, h in ((-33, 2.4, 3.8, 3.2, 1.7), (-32.8, -1.6, 2.5, 2.6, 1.5), (-39.6, -1.6, 2.4, 2.5, 1.4)):
        base = ridge-abs(y-mid)*k
        m.box(x, y, base-1, w, d, h+1, FLAT, bottom=False)
    for x in (-38.8, -24.5, -17.6, -10.2):
        m.column(x, mid+.2, ridge, .4, .8, GREEN, 6, .28)


def boiler_house(m):
    # Middle bay, north range, terrace and street range, from the survey plan.
    mid = [(9.2, NORTH), (26.38, NORTH), (26.38, 11.12), (25.18, 12.33), (9.2, 12.33)]
    north = [(16.8, 12.33), (25.18, 12.33), (26.38, 11.12), (26.38, 8.91), (38.87, 8.91),
             (38.87, 15.6), (38.1, 16.73), (17.9, 16.73), (16.8, 15.6)]
    terrace = [(26.38, NORTH), (38.87, NORTH), (38.87, 8.91), (26.38, 8.91)]
    front = [(38.87, NORTH), (46.25, NORTH), (46.25, 15.52), (38.87, 15.52)]
    m.prism(mid, 0, 11.6, BRICK, FLAT)
    m.prism(north, 0, 7.1, BRICK, metal("70767a"))
    m.prism(terrace, 0, 8.2, BRICK, "8d7a66")
    m.prism(front, 0, 8.6, BRICK, cap=False)
    m.cap(front, 8.15, FLAT)
    # Lean-to roof behind the street parapet.
    m.quad((45.8, NORTH, 8.3), (45.8, 15.2, 8.3), (38.95, 15.2, 10.4), (38.95, NORTH, 10.4), ROOF)
    m.quad((38.95, 15.2, 8), (38.95, NORTH, 8), (38.95, NORTH, 10.4), (38.95, 15.2, 10.4), BRICK)
    m.tri((45.8, 15.2, 8.3), (38.95, 15.2, 8.15), (38.95, 15.2, 10.4), BRICK)

    _, east, back, _ = m.walls(front)
    door(m, east, 6.3, 3.9, 5.1, True, BAND)
    for s in (1.7, 10.9):
        opening(m, east, s, 1.5, 1.05, 2.1, False, .25, BAND)
    opening(m, back, 3.7, 1.5, 1.05, 2.1, True, .25, BAND)
    for w in (east, back):
        w.box(w.length/2, 8.4, w.length+.3, .55, .35, BAND, .1)
        if m.detail:
            w.box(w.length/2, 6.1, w.length, .25, .25, BAND, .08)
            w.box(w.length/2, 0, w.length, .2, .7, PALE, .06)
            count = round(w.length/.9)
            for i in range(count):
                w.box(w.length*(i+.5)/count, 7.75, .34, .3, .62, BAND, .1)
            for s in (.35, w.length-.35):
                w.box(s, .7, .7, .3, 7.7, BRICK, .1)
    rear = m.wall((38.1, 16.73), (17.9, 16.73))
    rear.box(rear.length/2, 6.95, rear.length, .4, .3, GREEN, .08)
    for i in range(6):
        s = 1.9+3.3*i
        if i in (1, 4):
            door(m, rear, s, 2.1, 4.2, i == 4, BAND)
        else:
            opening(m, rear, s, 1.5, 1.2, 2.5, i == 3, .3, BAND)
    # Terrace rail and rooftop machinery.
    if m.detail:
        m.rail([(26.6, 8.8, 9.25), (38.7, 8.8, 9.25)], .06, GREEN, 4)
        for i in range(7):
            m.box(26.7+i*1.98, 8.8, 8.2, .09, .09, 1.05, GREEN, bottom=False)
    for x, y, w, d, h in ((11.2, 7.4, 3.0, 6.0, 1.7), (14.6, 8.2, 2.3, 5.6, 2.3), (20.6, 8.1, 1.4, 1.3, .9)):
        m.box(x, y, 11.6, w, d, h, DUCT, bottom=False)
        if m.detail:
            m.box(x, y, 11.6+h, w*.65, d*.75, .18, FLAT, bottom=False)
    m.box(17.8, 12.2, 11.6, 17.2, .3, .35, BAND, bottom=False)

    # Tapered square stack, surveyed at 3.4 m across. Its cap sets the top height.
    x, y = 28.08, 14.22
    def square(half):
        return [(x-half, y-half), (x+half, y-half), (x+half, y+half), (x-half, y+half)]
    m.prism(square(1.7), 0, 30.6, BRICK, cap=False, roof=square(1.42))
    for half, z, h, tint in ((1.56, 30.6, .5, BAND), (1.7, 31.1, .55, BRICK), (1.8, 31.65, .55, BAND), (1.55, 32.2, .5, BRICK)):
        m.prism(square(half), z, z+h, tint, bottom=True)
    m.box(x, y, 32.7, 2, 2, .001, "2b2828", bottom=False)
    if m.detail:
        for w in m.walls(square(1.62)):
            w.arch(w.length/2, 13.5, 1.5, 14.5, "733a2e", .1, 8)


def rooftop(m):
    # Vents, hatch and lift housing on the high roof.
    def at(y):
        return RIDGE-abs(y-MID)*PITCH
    m.box(EAST-1.1, MID, RIDGE-.5, 1.3, 1.7, 1.15, GREEN, bottom=False)
    for x in (2.1, 7.2):
        m.column(x, MID+.2, RIDGE-.2, .45, 1.15, GREEN, 6, .3)
    m.box(28.4, MID+2.4, at(MID+2.4)-1, 3, 3.2, 2.2, FLAT, bottom=False)
    m.box(31.6, MID+1.5, at(MID+1.5)-1, 2.8, 2.4, 1.9, FLAT, bottom=False)
    if m.detail:
        for x in (20.5, 23.7):
            y, h = MID+4.4, .22
            z0, z1 = at(y-.5)+.2+h, at(y+.5)+.2+h
            m.quad((x-.45, y-.5, z0), (x+.45, y-.5, z0), (x+.45, y+.5, z1), (x-.45, y+.5, z1), PANE)


def build(m):
    m.prism(GROUND, 0, .06, pavers("a5705c"))
    cellar(m)
    main_block(m)
    pediment(m)
    stone_wing(m)
    boiler_house(m)
    rooftop(m)
    # Shaded lamps beside the working doors wash the lower stonework.
    for x, y, z, r in ((2.7, -14.3, 4.4, 5), (28.2, -14.4, 4.6, 5), (34.3, -14.3, 4.4, 5),
                       (47.2, -9, 5, 6), (47.2, -1, 5, 6), (47.4, 9.2, 5, 6), (29, 17.7, 4.5, 5), (-13.3, -13.6, 2.6, 2.6)):
        m.light(x, y, z, r, "ffbd78")
