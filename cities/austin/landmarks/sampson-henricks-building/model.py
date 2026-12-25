"""Sampson-Henricks Building · 620 Congress Avenue, Austin, Texas."""
from math import cos, pi, sin
from art import brass, brick, glass, lit_stone, metal, warm
from details import archway, roundel

PLACE = {'name': 'Sampson-Henricks Building',
 'at': [-97.7429435, 30.2689575],
 'angle': -17.65,
 'group': 'building',
 'order': 58,
 'view': [3, 0, 7, 19.35, 54, 232],
 'detail': 58,
 'replace': [[0, 0, 3, 3]],
 'anchor': [6, -.8, 17.5]}

# Lidar edges and levels, metres from the median surveyed ground.
W, E, S, N = -24.45, 24.4, -7, 5.15
LEDGE, TOP = 14.75, 15.4
BELT, SILL, FRIEZE = 5.0, 9.15, 12.85
BAYS = [21.4, 17.1, 12.8, 8.5, 4.2, -.1, -4.6, -8.9, -13.1, -17.3, -21.6]

RUBBLE = brick("d8caa8")
SMOOTH = "e4d4b0"
TRIM = lit_stone("e8dab8")
SHADE = "b9a883"
DARK = glass("39474d")
ROOM = warm("6b5a43")
SASH = "b7a681"
WOOD = "74462f"
IRON = metal("6e6a61")


def ground(x):
    """The sidewalk on West 7th falls about a metre toward Congress."""
    return .18-.0265*x


def opening(m, w, s, z, width, h, pane, *, band=.27, trim=TRIM, door=False):
    """Round-headed opening, set back within a raised stone surround."""
    r = width/2
    if not m.detail:
        w.arch(s, z, width+2*band, h+band, trim, .05, 4)
        w.arch(s, z, width, h, pane, .1, 4)
        return
    w.arch(s, z, width, h, pane, .03, 10)
    spring = z+h-r
    archway(w, s, spring, r, band, .15, trim, trim, .15, 10)
    for side in (-1, 1):
        w.box(s+side*(r+band/2), z, band, .15, spring-z, trim, .075)
    if door:
        w.panel(s, z, width, h*.7, WOOD, .05)
        for side in (-1, 1):
            w.panel(s+side*width*.235, z+.75, width*.3, h*.7-1, DARK, .07)
        w.box(s, z+h*.7, width, .1, .13, SASH, .08)
        w.panel(s+.09, z+1.0, .05, .3, brass("cfb974"), .1)
    else:
        w.box(s, z-.13, width+2*band+.12, .26, .15, trim, .13)
        w.panel(s, z, .055, h-r, SASH, .06)
        w.panel(s, z+(h-r)*.5, width, .08, SASH, .065)
        w.panel(s, spring-.05, width, .1, SASH, .07)
        for k in (1, 2, 3):
            a = pi*k/4
            m.beam(w.pt(s, spring, .06), w.pt(s+r*cos(a), spring+r*sin(a), .06), .022, SASH, 3)
        for side in (-1, 1):
            w.panel(s+side*(r-.035), z, .07, h-r, SASH, .06)


def doors(m, w, s, z, width, h, pane):
    """Paired timber and glass doors under a plain lintel."""
    w.panel(s, z, width, h, WOOD, .04)
    for side in (-1, 1):
        w.panel(s+side*width*.24, z+.62, width*.36, h*.73-.7, pane, .07)
        w.panel(s+side*width*.24, z+h*.77, width*.36, h*.18, DARK, .07)
    if m.detail:
        w.panel(s, z, .06, h*.74, "52301f", .085)
        w.box(s, z+h*.735, width, .09, .1, WOOD, .07)
        w.box(s, z+h, width+.5, .16, .36, TRIM, .08)
        for side in (-1, 1):
            w.panel(s+side*.11, z+1.05, .045, .34, brass("cfb974"), .1)


def awning(m, w, s, z, r, out):
    """Plain navy barrel canopy over the upstairs lobby."""
    n = 10 if m.detail else 5
    navy = "263553"
    def at(i, d, k=1):
        return w.pt(s+r*k*cos(pi*i/n), z+.45+r*.72*k*sin(pi*i/n), d)
    for i in range(n):
        m.quad(at(i, out), at(i+1, out), at(i+1, 0), at(i, 0), navy)
        m.tri(w.pt(s, z+.45, out), at(i, out), at(i+1, out), "2d3e60")
    w.box(s, z, r*2, out, .45, navy, out/2)


def stair(m, a, b, x0, x1):
    """Steel flight between two (y, z) points, with treads and side rails."""
    n = 14 if m.detail else 1
    if m.detail:
        for i in range(n):
            t = (i+.5)/n
            m.box((x0+x1)/2, a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, x1-x0, abs(b[0]-a[0])/n+.02, .05, IRON)
    else:
        m.quad((x0, a[0], a[1]), (x1, a[0], a[1]), (x1, b[0], b[1]), (x0, b[0], b[1]), IRON)
        m.quad((x0, b[0], b[1]), (x1, b[0], b[1]), (x1, a[0], a[1]), (x0, a[0], a[1]), IRON)
    for x in (x0, x1):
        m.beam((x, *a), (x, *b), .09, IRON, 4)
        if m.detail:
            for h in (.5, 1.0):
                m.beam((x, a[0], a[1]+h), (x, b[0], b[1]+h), .025, IRON, 4)
            for i in range(5):
                t = i/4
                y, z = a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t
                m.beam((x, y, z), (x, y, z+1), .025, IRON, 4)


def landing(m, y0, y1, z, x0=-26.5):
    m.box((x0+W)/2, (y0+y1)/2, z-.14, W-x0, y1-y0, .14, IRON)
    for y in (y0+.12, y1-.12):
        if m.detail:
            m.beam((x0+.1, y, z-.14), (W, y, z-1.6), .05, IRON, 4)
    if m.detail:
        for h in (.5, 1.0):
            m.beam((x0, y0, z+h), (x0, y1, z+h), .025, IRON, 4)
        for y in (y0, (y0+y1)/2, y1):
            m.beam((x0, y, z), (x0, y, z+1), .025, IRON, 4)


def roof(m):
    a, b, c, d = W+.6, E-.45, S+.6, N-.55
    low, high = 14.42, 15.22
    m.quad((a, c, low), (b, c, high), (b, d, high), (a, d, low), "cbc8bd")
    outer = [(W, S), (E, S), (E, N), (W, N)]
    inner = [(a, c), (b, c), (b, d), (a, d)]
    m.cap(outer, TOP, "b5b2a6", [inner[::-1]])
    for k in range(4):
        (x, y), (u, v) = inner[(k+1) % 4], inner[k]
        z = lambda p: low+(high-low)*(p-a)/(b-a)-.02
        m.quad((x, y, z(x)), (u, v, z(u)), (u, v, TOP), (x, y, TOP), "c4c1b5")
    level = lambda x: low+(high-low)*(x-a)/(b-a)
    # Two gridded skylights, then the plant between them.
    for x, y, w, d in [(-9.9, -.25, 2.9, 2.6), (15.0, -.75, 2.9, 1.9)]:
        z = level(x)-.08
        m.box(x, y, z, w, d, .5, "dedbd0", top=glass("536b75"), bottom=False)
        if m.detail:
            for i in range(1, 3):
                m.box(x-w/2+i*w/3, y, z+.5, .09, d, .06, "e6e3d9", bottom=False)
            m.box(x, y, z+.5, w, .09, .05, "e6e3d9", bottom=False)
    for x, y, w, d, h in [(10.5, -2.6, 2.7, 2.6, 2.6), (7.6, -4.6, 2.9, 2.5, 1.2),
                          (5.9, -.9, 2.8, 1.7, .55), (-15.0, -3, 1.4, 1.5, 1.1)]:
        z = level(x)-.08
        m.box(x, y, z, w, d, h, metal("b9bbb5"), top="cdcdc6", bottom=False)
        if m.detail and h > .6:
            m.column(x, y, z+h, min(w, d)*.33, .13, "545c5e", 12)
            for k in range(1, 4):
                m.box(x, y, z+h*k/4, w+.05, d+.05, .05, "8f9490", top=False, bottom=False)
    if m.detail:
        m.box(8.8, -1.4, level(8.8), 1.2, .5, .55, metal("a9aca7"), bottom=False)
        for x, y, h in [(12.5, -4.5, 1.8), (4.4, -5.5, .9), (-4.5, -5.4, .9), (-20.5, -3.4, .35)]:
            m.column(x, y, level(x), .2, h, metal("aeb1ab"), 8)


def build(m):
    plan = [(W, S), (E, S), (E, N), (W, N)]
    south, east, north, west = m.walls(plan)
    for w, paint in ((south, RUBBLE), (east, SMOOTH), (north, RUBBLE), (west, RUBBLE)):
        m.quad(w.pt(0, -1.5), w.pt(w.length, -1.5), w.pt(w.length, TOP), w.pt(0, TOP), paint)
    roof(m)

    # Smooth frieze and dressed corner on West 7th, wrapping from the front.
    L, F = north.length, east.length
    north.panel(L/2, FRIEZE, L, LEDGE-FRIEZE, SMOOTH, .05)
    for s, width in ((.75, 1.5), (L-.6, 1.2)):
        north.panel(s, BELT, width, FRIEZE-BELT, SMOOTH, .05)
    for w, run in ((east, F), (north, L)):
        # The Congress course turns the street corner and stops at the party wall.
        for z, d, h, paint, top in [(BELT-.62, .12, .3, SMOOTH, None), (BELT-.12, .5, .24, TRIM, None),
                                    (SILL-.12, .18, .2, TRIM, None), (LEDGE-.62, .25, .28, SMOOTH, None),
                                    (LEDGE-.34, .65, .34, TRIM, "8f978f")]:
            turn = d if w is east else 0
            w.box((run+turn)/2, z, run+turn, d, h, paint, d/2, top=top)
    if m.detail:
        north.box(L/2, FRIEZE-.05, L, .1, .12, TRIM, .09)
        for i in range(98):
            north.box((i+.5)*L/98, LEDGE-.56, .17, .3, .22, TRIM, .36)
        for w, n in ((east, 38), (north, 150)):
            for i in range(n):
                w.panel((i+.5)*w.length/n, BELT-.31, .15, .18, TRIM, .1)

    # Four arched bays above the piers on Congress. Lit rooms match at both scales.
    step = F/4
    for i in range(4):
        s = (i+.5)*step
        opening(m, east, s, 5.55, 1.12, 3.05, ROOM if i == 1 else DARK, trim=SMOOTH if m.detail else TRIM)
        opening(m, east, s, SILL+.25, 1.12, 2.65, ROOM if i == 3 else DARK, trim=SMOOTH if m.detail else TRIM)
        doors(m, east, s, -.4, 1.75, 4.0, ROOM if i in (0, 3) else DARK)
        if m.detail:
            # Raised frame and tooth course beneath the frieze.
            east.panel(s, FRIEZE-.42, step, .1, SHADE, .05)
    for i in range(5):
        s = min(F-.42, max(.42, i*step))
        east.box(s, -1.2, .8, .3, BELT-1.2+.6, SMOOTH, .15)
        if m.detail:
            east.box(s, 3.95, .95, .4, .2, TRIM, .2)
            east.box(s, -.5, .92, .38, .35, SHADE, .19)
    for s in (.35, .95, 2.9, 5.0, 7.15, 9.25, F-.95, F-.35):
        # Scrolled brackets reduced to a deep upper and shallow lower block.
        east.box(s, LEDGE-.95, .3, .55, .61, TRIM, .275)
        east.box(s, LEDGE-1.4, .24, .28, .45, TRIM, .14)
    if m.detail:
        for z in (SILL-.34, FRIEZE-.3):
            for i in range(44):
                east.panel((i+.5)*F/44, z, .14, .16, TRIM, .08)
    for s in (.35, .95, L-.95, L-.35):
        north.box(s, LEDGE-.95, .3, .55, .61, TRIM, .275)
        north.box(s, LEDGE-1.4, .24, .28, .45, TRIM, .14)

    # Eleven bays of arched sash on West 7th, six east of the round vent.
    for i, x in enumerate(BAYS):
        s = E-x
        opening(m, north, s, 5.5, 1.08, 3.0, ROOM if i in (2, 3, 7) else DARK)
        opening(m, north, s, SILL+.2, 1.08, 2.65, ROOM if i in (5, 9) else DARK)
    roundel(north, E+2.35, 7.35, .5, DARK, TRIM, .09, .2, 14 if m.detail else 8)
    for i in (0, 1):
        doors(m, north, E-BAYS[i], ground(BAYS[i]), 1.8, 3.55, ROOM if i else DARK)
    for i, width in ((3, 1.25), (6, 1.15), (8, 1.4), (10, 1.75)):
        x = BAYS[i]
        opening(m, north, E-x, ground(x), width, 3.15, DARK, band=.33, trim=SMOOTH, door=True)
    s = E-2.05
    north.panel(s, ground(2), 1.7, 2.65, ROOM, .05)
    awning(m, north, s, ground(2)+2.35, 1.3, 1.25)
    m.light(*north.pt(s, 2.2, .8), 4.5, "ffd29a")
    for x in (-3.35, -23.0, 22.95):
        if m.detail:
            m.beam(north.pt(E-x, ground(x), .14), north.pt(E-x, FRIEZE+.1, .14), .07, "b3a37f", 5)

    # Service end: small segmental openings behind the steel escape stair.
    for y, z, width, h in [(3.4, 5.9, .95, 2.2), (-.6, 5.9, .95, 2.2), (3.4, 9.9, .95, 2.1),
                           (-3.6, 9.9, .95, 2.1), (4.0, 1.7, .8, 1.7)]:
        west.panel(N-y, z, width, h, DARK, .06)
        if m.detail:
            west.box(N-y, z+h, width+.3, .1, .2, SMOOTH, .05)
            west.box(N-y, z-.12, width+.24, .16, .12, SMOOTH, .08)
            west.panel(N-y, z+h*.5, width, .06, SASH, .08)
    west.panel(N+4.0, 5.32, 1.0, 2.3, "a59b84", .06)
    west.panel(N-1.4, 8.62, 1.0, 2.3, "a59b84", .06)
    landing(m, -5.1, -3.0, 5.3)
    landing(m, .4, 2.4, 8.6)
    stair(m, (3.7, .85), (-3.0, 5.3), -25.4, W-.1)
    stair(m, (-3.0, 5.3), (.4, 8.6), -26.45, -25.5)
    for y in (-5.0, -3.1):
        m.beam((-26.4, y, .3), (-26.4, y, 5.2), .07, IRON, 4)
