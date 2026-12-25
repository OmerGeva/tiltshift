"""A narrow 1905 loft: bowed metal window bay between pale brick piers,
with a balcony and recessed top floor beneath one broad arch."""
from math import cos, pi, sin, sqrt
from art import brick, glass, metal, rectangle, warm, window

PLACE = dict(name="42 East 23rd Street", at=[-73.98727569, 40.7402902],
             angle=-28.94, group="detail", detail=60,
             view=[0, 9, 18, 20.15, 58, 168], anchor=[0, 8, 33],
             replace=[[0, 0, 4, 4]])

# +Y is the 23rd Street front. The narrow gaps keep party walls from coinciding.
W, FRONT, REAR = 7.42, 13.31, -13.28
X = W/2
ROOF = 30.54            # 100.2 ft survey roof
PIER = 1.02
PALE = brick("d9c39c")
SIDE = brick("b39a80")
STONE = "c3b395"
TERRA = "96806c"
IRON = metal("60424a")
IRON_DARK = metal("49333a")
PANE = glass("4d5c62")
ROOMS = window("6b6a60")
SPRING, CROWN = 27.75, 29.35
FLOORS = [9.55, 12.82, 16.09, 19.36]     # sills of storeys three to six
LIT = {(0, 2), (1, 0), (2, 3), (3, 1)}   # storey, pane


def shopfront(m, f):
    f.panel(W/2, 0, W, 4.95, STONE, -.3)
    f.panel(W/2, .55, W-1.5, 3.35, PANE, -.25)
    f.panel(W/2, 0, W-1.5, .55, IRON_DARK, -.25)
    f.panel(5.55, .1, 1.05, 2.5, warm("8d7552"), -.2)
    for s in (.36, W-.36):
        f.box(s, 0, .72, .5, 4.2, STONE, -.22)
    f.box(W/2, 3.95, W-.12, .5, .72, IRON_DARK, -.02)
    f.box(W/2, 4.67, W, .75, .28, STONE, 0)
    if m.detail:
        for s in (.8, 2.35, 3.9, 4.95, 6.15, 6.62):
            f.box(s, 0, .1, .16, 3.95, IRON, -.18)
        f.box(W/2, 2.75, W-1.5, .14, .1, IRON, -.18)


def second(m, f):
    f.panel(W/2, 4.95, W, 4.4, STONE, -.22)
    for j, (s, w) in enumerate(((1.95, 1.45), (3.71, 1.75), (5.47, 1.45))):
        f.panel(s, 5.35, w, 2.55, ROOMS if j == 2 else PANE, -.17)
        if m.detail:
            f.box(s, 6.6, w, .08, .08, IRON_DARK, -.14)
    for s in (2.76, 4.66):
        f.box(s, 5.25, .18, .24, 2.7, STONE, -.12)
    for s in (.6, W-.6):
        f.box(s, 4.95, 1.15, .3, 4.05, STONE, -.12)
        if m.detail:
            for i in range(8):
                f.panel(s, 5.35+i*.34, .72, .1, TERRA, .05)
            f.box(s, 8.25, .62, .1, .5, TERRA, .05)
    if m.detail:
        # Upright fluting above the three-part window.
        for i in range(17):
            f.panel(1.4+i*.289, 8.1, .1, .72, TERRA, -.16)
    f.box(W/2, 9, W+.06, .75, .35, STONE, 0)


def bay(m, f):
    z0, z1 = 9.35, 22.6
    stops = [(PIER, -.5), (2.72, -.12), (4.70, -.12), (W-PIER, -.5)]
    pane = 0
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        w = m.wall(f.xy(*a), f.xy(*b))
        w.panel(w.length/2, z0, w.length, z1-z0, IRON, 0)
        cells = 2 if i == 1 else 1
        cw = w.length/cells
        for j in range(cells):
            for k, z in enumerate(FLOORS):
                w.panel((j+.5)*cw, z, cw-.2, 2.17,
                        ROOMS if (k, pane) in LIT else PANE, .03)
                if m.detail:
                    w.box((j+.5)*cw, z+1.05, cw-.2, .07, .08, IRON_DARK, .05)
            pane += 1
        if m.detail:
            for z in FLOORS[1:]:
                w.panel(w.length/2, z-.86, w.length-.34, .58, IRON_DARK, .03)
                w.panel(w.length/2, z-.78, w.length-.5, .42, IRON, .05)
                w.box(w.length/2, z-.15, w.length, .14, .1, IRON, .06)
    for s, out in stops[1:3]:
        f.box(s, z0, .17, .2, z1-z0, IRON, out+.04)
        if m.detail:
            for z in FLOORS[1:]:
                f.box(s, z-1.04, .27, .3, .16, IRON_DARK, out+.05)


def arched_floor(m, f):
    f.box(W/2, 22.6, W+.04, .72, .28, STONE, -.06)
    f.box(W/2, 22.88, W-.06, .62, .72, TERRA, -.16)
    f.box(W/2, 23.6, W+.16, .85, .24, STONE, .06)
    if m.detail:
        for i in range(17):
            f.box(.45+i*(W-.9)/16, 23.05, .22, .08, .36, STONE, .17)
    f.panel(W/2, 23.84, W-2*PIER, 2.66, IRON, -.5)
    for i in range(5):
        s = PIER+(W-2*PIER)*(i+.5)/5
        f.arch(s, 24.02, .82, 2.02, ROOMS if i == 3 else PANE, -.44,
               n=8 if m.detail else 4)
        if m.detail:
            f.box(s, 24.95, .82, .06, .07, IRON_DARK, -.42)


def balcony(m, f):
    n = 12 if m.detail else 6
    left, right = PIER+.02, W-PIER-.02

    def edge(t):
        return left+(right-left)*t, -.35+1.05*sin(pi*t)**.65

    points = [edge(i/n) for i in range(n+1)]
    # Reversed because wall positions run opposite to local +X.
    ring = [f.xy(*p) for p in points] + [f.xy(right, -1.55), f.xy(left, -1.55)]
    m.prism(ring, 26.38, 26.58, IRON, bottom=True)
    for a, b in zip(points, points[1:]):
        m.beam(f.pt(a[0], 27.38, a[1]-.06), f.pt(b[0], 27.38, b[1]-.06), .055, IRON, 4)
        m.beam(f.pt(a[0], 26.95, a[1]-.06), f.pt(b[0], 26.95, b[1]-.06),
               .035 if m.detail else .09, IRON, 4)
    count = 26 if m.detail else 6
    for i in range(count+1):
        s, out = edge(i/count)
        m.beam(f.pt(s, 26.58, out-.06), f.pt(s, 27.38, out-.06), .026, IRON, 3)
    for t in (.2, .4, .6, .8):
        s, out = edge(t)
        m.beam(f.pt(s, 25.75, -.42), f.pt(s, 26.38, out-.12), .085, IRON, 4)


def loggia(m, f):
    # Back wall, side returns and vaulted soffit form an actual recess.
    f.panel(W/2, 26.5, W-2*PIER, ROOF-26.5, IRON_DARK, -1.52)
    for i in range(4):
        s = PIER+(W-2*PIER)*(i+.5)/4
        f.panel(s, 26.75, 1.05, 1.95, ROOMS if i == 1 else PANE, -1.47)
        if m.detail:
            f.box(s, 27.75, 1.05, .06, .07, IRON, -1.45)
    n = 20 if m.detail else 10
    half = W/2-PIER
    arc = []
    for i in range(n+1):
        t = -cos(pi*i/n)
        arc.append((W/2+half*t, SPRING+(CROWN-SPRING)*sqrt(max(0, 1-t*t))))
    top = 29.62
    for (a, za), (b, zb) in zip(arc, arc[1:]):
        m.quad(f.pt(a, za, -.05), f.pt(b, zb, -.05),
               f.pt(b, top, -.05), f.pt(a, top, -.05), TERRA)
        m.quad(f.pt(b, zb, -.05), f.pt(a, za, -.05),
               f.pt(a, za, -1.55), f.pt(b, zb, -1.55), STONE)
        m.beam(f.pt(a, za, -.02), f.pt(b, zb, -.02), .1, STONE, 4)
    for s in (PIER/2, W-PIER/2):
        f.box(s, SPRING, PIER, 1.5, top-SPRING, TERRA, -.8)
        f.box(s, SPRING-.32, PIER+.12, .6, .32, STONE, -.18)
        if m.detail:
            for z in (28.05, 28.6, 29.15):
                f.box(s, z, .5, .07, .3, STONE, -.02)
    if m.detail:
        for s in (1.4, 1.8, W-1.8, W-1.4):
            f.box(s, 29.17, .24, .07, .24, STONE, -.02)


def piers(m, f):
    for s in (PIER/2, W-PIER/2):
        f.box(s, 9.35, PIER, .62, 13.25, PALE, -.33)
        f.box(s, 23.84, PIER, 1.5, SPRING-23.84, PALE, -.8)
        f.box(s, 9.35, PIER+.08, .66, .32, STONE, -.29)
        f.box(s, 21.9, PIER+.08, .66, .7, STONE, -.29)


def cornice(m, f):
    f.box(W/2, 29.62, W, 1.6, .72, IRON, -.72)
    f.box(W/2, 30.34, W+.04, 1.95, .32, IRON_DARK, -.55)
    f.box(W/2, 30.66, W+.1, 2.2, .44, IRON, -.42)
    if m.detail:
        for s in (.15, 2.5, 4.92, W-.15):
            f.box(s, 29.66, .26, .2, 1.18, IRON_DARK, .16)
        for i in range(22):
            f.box(.3+i*(W-.6)/21, 30.16, .14, .16, .18, IRON_DARK, .1)


def roof(m):
    deck = "a6a49c"
    m.cap(rectangle(0, (FRONT-1.45+REAR)/2, W, FRONT-1.45-REAR), ROOF, deck)
    mid = (FRONT-1.5+REAR)/2
    length = FRONT-1.5-REAR
    for x in (-X+.13, X-.13):
        m.box(x, mid, ROOF, .26, length, .48, SIDE, top="b8b0a2", bottom=False)
    m.box(0, REAR+.13, ROOF, W-.52, .26, .48, SIDE, top="b8b0a2", bottom=False)
    # Low cross curb, small hatch and slatted rooftop platform.
    m.box(.3, .2, ROOF, W-1.2, .3, .3, "b8b0a2", bottom=False)
    m.box(-2.1, 1.35, ROOF, 1.5, 1.7, 1.45, SIDE, top="8b8b86", bottom=False)
    m.box(-1.5, -2.8, ROOF+.45, 2.8, 3, .25, metal("77818a"))
    if m.detail:
        for x in (-2.7, -.3):
            for y in (-4.1, -1.5):
                m.box(x, y, ROOF, .16, .16, .45, metal("5b6469"), bottom=False)
        for i in range(8):
            m.box(-1.5, -4.05+i*.36, ROOF+.7, 2.7, .13, .1, metal("a7afb1"), bottom=False)
        for x, y, h in ((2.4, 7.4, .8), (2.7, -4.6, 1), (-2.9, 6.1, .65)):
            m.column(x, y, ROOF, .13, h, metal("8a9294"), 6)
    # Rear stair enclosure supports the timber water tank.
    x, y = -1.45, -10.55
    m.box(x, y, ROOF, 3.6, 4.1, 2.75, SIDE, top=deck, bottom=False)
    if m.detail:
        m.wall((x+1.8, y-2), (x+1.8, y+2)).panel(2, ROOF+.05, .95, 2.05, IRON_DARK, .04)
    z = ROOF+2.75
    for dx in (-1, 1):
        for dy in (-1, 1):
            m.beam((x+dx, y+dy, z), (x+dx, y+dy, z+1.25), .1, IRON_DARK, 4)
        m.box(x+dx, y, z+1.15, .18, 2.8, .2, IRON_DARK)
    if m.detail:
        for a in (-1, 1):
            m.beam((x+a, y-1, z), (x+a, y+1, z+1.15), .045, IRON_DARK, 3)
            m.beam((x-1, y+a, z), (x+1, y+a, z+1.15), .045, IRON_DARK, 3)
    n = 18 if m.detail else 10
    m.column(x, y, z+1.35, 1.5, 2.7, "86684f", n, upper=1.44)
    m.cap([(x+1.5*cos(-2*pi*i/n), y+1.5*sin(-2*pi*i/n)) for i in range(n)], z+1.35, "594638")
    m.column(x, y, z+4.05, 1.62, .85, "6a5a4e", n, upper=0)
    if m.detail:
        for dz in (.25, .7, 1.2, 1.75, 2.35):
            m.column(x, y, z+1.35+dz, 1.53, .05, IRON_DARK, n)


def rear(m):
    w = m.wall((-X, REAR), (X, REAR))
    for k in range(1, 8):
        z = 5.75+(k-1)*3.42
        for j in range(3):
            s = W*(j+.5)/3
            w.panel(s, z, 1.2, 1.95, ROOMS if (k*5+j*3) % 11 == 2 else PANE, .035)
            if m.detail:
                w.box(s, z-.14, 1.4, .16, .14, STONE, .06)
                w.box(s, z+.94, 1.2, .06, .07, IRON_DARK, .06)


def build(m):
    f = m.wall((X, FRONT), (-X, FRONT))
    # Body is stepped back at the top so the loggia is open behind the arch.
    lower = [(-X, REAR), (X, REAR), (X, FRONT-.55), (-X, FRONT-.55)]
    upper = [(-X, REAR), (X, REAR), (X, FRONT-1.54), (-X, FRONT-1.54)]
    m.prism(lower, 0, 26.4, SIDE, "8d8379")
    m.prism(upper, 26.4, ROOF, SIDE, cap=False)
    for s in (.02, W-.02):
        f.box(s, 0, .04, .6, 9.35, STONE, -.3)
    shopfront(m, f)
    second(m, f)
    piers(m, f)
    bay(m, f)
    arched_floor(m, f)
    balcony(m, f)
    loggia(m, f)
    cornice(m, f)
    roof(m)
    rear(m)
