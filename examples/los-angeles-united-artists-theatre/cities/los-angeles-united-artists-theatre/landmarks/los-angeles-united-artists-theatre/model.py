"""The former United Artists Theatre and Texaco office tower, 929-937 South Broadway.

Survey coordinates run u north-east along Broadway and v back toward the alley.
P() moves them to the middle of the lot, so Broadway lies on negative Y.
"""
from art import ashlar, ceramic, glass, lit_stone, metal, pavers, warm, washed, water


def P(u, v):
    return (u-12.9, v-33.)


OUTLINE = [P(-10.2, 10.3), P(33.9, 10.3), P(33.9, 15.3), P(35.8, 15.3), P(36, 54.1),
           P(25.5, 54.5), P(21, 56), P(-10.2, 56)]

PLACE = dict(name="United Artists Theatre", at=[-118.256998689, 34.041872399],
             angle=52.5, group="attraction", view=[0, -10, 34, 18.85, 52, -94], detail=60,
             replace=[OUTLINE],
             lot=dict(ground=[P(-10.35, 9.3), P(37, 9.3), P(37, 56.15), P(-10.35, 56.15)], surface="plaza"))

TERRA = ashlar("dcc29d")
PALE = "ead6b4"
CARVED = "c2a47c"
CORAL = ceramic("cf7f5b")
PAINTED = "d2b6a0"
SIDE = "cfb898"
ROOF = "bdb9ae"
DECK = pavers("a99c8a")
WHITE = lit_stone("eee6d4")
LATTICE = "e0d7c4"
VOID = glass("3b4147")
PANE = glass("4a565d")
SHOP = glass("32383b")
IRON = metal("3b3c3d")
RUST = metal("9c4c37")
BLANK = washed("ece4d2")
BOARD = "cfc6b4"

# Twelve piers. The middle four climb past the parapet to hold the crown.
PIERS = [-9.5, -5.79, -2.08, 1.64, 5.35, 9.6, 13.85, 18.1, 21.87, 25.65, 29.42, 33.2]
FIRST, STOREY = 14.3, 3.45


def occupied(face, bay, floor):
    return (face*37+bay*bay*7+floor*17+bay*floor*5) % 29 in (2, 7, 13, 21)


def pane(face, bay, floor):
    return warm("a08a68") if occupied(face, bay, floor) else PANE


def block(m, u0, v0, u1, v1, z0, z1, tint, top=None, bottom=False):
    x, y = P((u0+u1)/2, (v0+v1)/2)
    m.box(x, y, z0, u1-u0, v1-v0, z1-z0, tint, top=top, bottom=bottom)


def strip(w, a, b, half, tint, out):
    """A flat bar between two (along, height) points on a wall."""
    (s, z), (t, y) = a, b
    n = ((t-s)**2+(y-z)**2)**.5
    p, q = -(y-z)/n*half, (t-s)/n*half
    w.model.quad(w.pt(s-p, z-q, out), w.pt(t-p, y-q, out),
                 w.pt(t+p, y+q, out), w.pt(s+p, z+q, out), tint)


def lancet(w, s, z, width, h, tint, out, lattice=None, n=6):
    """A pointed opening, optionally filled with diamond tracery."""
    m, r = w.model, width/2
    spring = z+h-width*.95
    w.panel(s, z, width, spring-z, tint, out)
    m.quad(w.pt(s-r, spring, out), w.pt(s+r, spring, out),
           w.pt(s+r*.62, spring+width*.56, out), w.pt(s-r*.62, spring+width*.56, out), tint)
    m.tri(w.pt(s-r*.62, spring+width*.56, out), w.pt(s+r*.62, spring+width*.56, out),
          w.pt(s, z+h, out), tint)
    if lattice and m.detail:
        step = (spring-z)/n
        for i in range(n):
            a, b = z+i*step, z+(i+1)*step
            strip(w, (s-r, a), (s+r, b), .085, lattice, out+.05)
            strip(w, (s+r, a), (s-r, b), .085, lattice, out+.08)
        w.panel(s, z, .13, h-.3, lattice, out+.11)


def gable(w, s, z, half, h, tint, out):
    """Ogee hood drawn as two slender mouldings."""
    for d in (-1, 1):
        strip(w, (s+d*half, z), (s+d*half*.45, z+h*.52), .13, tint, out)
        strip(w, (s+d*half*.45, z+h*.52), (s, z+h), .13, tint, out)


def shell(m):
    ring = [P(*p) for p in [(-10.2, 10.4), (34, 10.4), (34, 15.3), (35.8, 15.3), (35.8, 28.4), (23.75, 28.4),
                            (23.75, 24.4), (2.2, 24.4), (2.2, 28.7), (-10.2, 28.7)]]
    paints = [TERRA, TERRA, SIDE, SIDE] + [PAINTED]*5 + [SIDE]
    for w, paint in zip(m.walls(ring), paints):
        w.panel(w.length/2, 0, w.length, 48.3, paint, 0)
    m.cap(ring, 48.3, DECK)
    # Parapet, with the higher northern deck and rooms set just behind it.
    block(m, -10.2, 10.4, 4.7, 11, 48.3, 49, CARVED)
    block(m, 18.8, 10.4, 34, 11, 48.3, 49, CARVED)
    block(m, -10.2, 11.9, -6.2, 27.6, 48.3, 51.5, SIDE, ROOF)
    block(m, 2.9, 11.9, 4.7, 23, 48.3, 50.4, SIDE, ROOF)
    block(m, 18.8, 11.9, 29.5, 21.6, 48.3, 50.7, IRON, DECK)
    block(m, 29.5, 15.3, 35.8, 28.4, 48.3, 52.2, SIDE, ROOF)
    block(m, 31, 18, 35, 22.5, 52.2, 55, metal("a7a9a5"))
    block(m, 23.75, 27.9, 29.5, 28.4, 48.3, 49.3, PAINTED)
    block(m, -6.2, 28.2, 2.2, 28.7, 48.3, 49.2, PAINTED)
    # Rooftop pool beside the tower.
    block(m, -3.7, 14.7, .5, 19.9, 48.3, 48.55, PALE)
    x, y = P(-1.6, 17.3)
    m.quad((x-1.8, y-2.3, 48.6), (x+1.8, y-2.3, 48.6), (x+1.8, y+2.3, 48.6), (x-1.8, y+2.3, 48.6), water("5fa9b5"))
    if m.detail:
        for u0, v0, u1, v1, z in ((19, 12, 29.4, 12, 50.7), (29.4, 12, 29.4, 15.3, 50.7), (-6, 11.4, 4.6, 11.4, 48.3)):
            a, b = P(u0, v0), P(u1, v1)
            for h in (.55, 1.1):
                m.wire((*a, z+h), (*b, z+h), .035, IRON)
        for u in (21, 24, 27):
            x, y = P(u, 16)
            m.box(x, y, 50.7, 1.7, .9, .7, "6f7a57")
        for u, v in ((32.4, 25.4), (-8.3, 24.4), (-8.2, 15)):
            x, y = P(u, v)
            z = 52.2 if u > 0 else 51.5
            m.box(x, y, z, 1.8, 2.3, .9, metal("9fa3a1"))


def front(m):
    w = m.wall(P(-10.2, 10.4), P(34, 10.4))
    def at(u): return u+10.2
    for i, u in enumerate(PIERS):
        middle = 4 <= i <= 7
        wide, top = (1.35, 57.4) if middle else (1.1, 50.4)
        base = 13.7 if i in (1, 2) else 10.1
        w.box(at(u), base, wide, .95, top-base, TERRA, .03, PALE)
        if i not in (1, 2):
            w.box(at(u), 0, wide+.1, .75, base, TERRA, .02, CARVED)
        if m.detail:
            # Canopied niches and corbels keep their mass. Figures are left out.
            w.box(at(u), base, wide+.24, .62, .5, CARVED, .4)
            w.box(at(u), base+3, wide*.62, .5, 1.1, PALE, .42)
            w.panel(at(u), base+4.1, .16, top-base-5, PALE, .53)
            w.box(at(u), top-.55, wide+.12, 1.05, .2, PALE, .03)
            if i > 2:
                w.box(at(u), 8.7, wide+.35, .95, .75, CARVED, .13)
    for bay, (a, b) in enumerate(zip(PIERS, PIERS[1:])):
        s, inner = at((a+b)/2), b-a-1.12
        middle = 4 <= bay <= 6
        w.panel(s, 13.6, inner, 34.1, CORAL, .04)
        w.box(s, 13.6, .27, .3, 34.3, PALE, .1)
        for f in range(10):
            z = FIRST+f*STOREY
            arched = f in (7, 9)
            for d in (-1, 1):
                t = s+d*inner*.262
                paint = pane(0, bay*2+(d > 0), f)
                if arched and m.detail:
                    lancet(w, t, z, inner*.41, 2.35, paint, .1)
                else:
                    w.panel(t, z, inner*.41, 2.05, paint, .1)
                if m.detail:
                    w.panel(t, z+1.02, inner*.41, .07, IRON, .13)
                    if arched:
                        w.panel(t, z+2.38, inner*.46, .52, CARVED, .16)
            if m.detail:
                w.panel(s, z-.17, inner, .15, PALE, .08)
        for z in (41.05, 47.75):
            w.panel(s, z, inner, .75 if z < 45 else 1.25, CARVED, .19)
            if m.detail:
                for d in (-1, 1):
                    gable(w, s+d*inner*.25, z, inner*.23, .72, PALE, .23)
        if middle:
            # Pierced tracery between the tall piers.
            w.panel(s, 49, inner, 7.5, CARVED, .02)
            for d in (-1, 1):
                lancet(w, s+d*inner*.25, 50, inner*.38, 5.7, VOID, .07, PALE, 5)
            w.box(s, 49, .22, .3, 7.5, PALE, .1)
        if bay > 2:
            arcade(m, w, bay, s, b-a)
    portal(m, w, at)


def arcade(m, w, bay, s, width):
    """Shopfront, broad mezzanine arch, then paired lancets under carved hoods."""
    inner = width-1.15
    if bay == 5:
        w.panel(s, 0, inner, 6.1, CARVED, .1)
        lancet(w, s, .05, 1.85, 5.1, VOID, .16)
        gable(w, s, 3.7, 1.25, 2.2, PALE, .25)
    else:
        w.panel(s, .15, inner, 4.9, SHOP, .08)
        w.box(s, 5.05, inner, .35, 1, IRON, .16)
        y = inner/2
        m.quad(w.pt(s-y, 3.75, 1.35), w.pt(s+y, 3.75, 1.35), w.pt(s+y, 4.75, .15), w.pt(s-y, 4.75, .15), IRON)
        if m.detail:
            for t in (-inner*.17, inner*.17):
                w.panel(s+t, .15, .1, 3.7, IRON, .13)
            w.panel(s, .1, inner, .5, IRON, .12)
        if bay in (3, 6, 7, 9):
            w.panel(s, .75, inner*.3, 2.6, warm("b18c5e"), .11)
    w.panel(s, 6.1, inner, 7.5, TERRA, .05)
    lancet(w, s, 6.25, inner*.95, 3.25, VOID if bay not in (4, 8) else warm("a08a68"), .11)
    gable(w, s, 8.55, inner*.52, 2.15, PALE, .3)
    for d in (-1, 1):
        lancet(w, s+d*inner*.24, 10.75, inner*.34, 2.55, pane(1, bay*2+(d > 0), 1), .12)
        if m.detail:
            gable(w, s+d*inner*.24, 12.35, inner*.24, 1.5, PALE, .22)
            for t in (-.18, .18):
                w.panel(s+d*inner*t, 6.4, .09, 2.25, IRON, .16)
    if m.detail:
        w.panel(s, 9.9, inner, .16, CARVED, .17)


def portal(m, w, at):
    s = at(-3.93)
    w.panel(s, 6.3, 10, 7.4, CORAL, .05)
    w.panel(s, 0, 10, 4.2, VOID, .06)
    w.panel(s, 4.2, 10, 2.1, TERRA, .07)
    lancet(w, s, 6.4, 7.3, 6.5, PALE, .1)
    lancet(w, s, 6.6, 6.3, 5.5, VOID, .16)
    for t in (-2.1, -.7, .7, 2.1):
        w.box(s+t, 6.6, .19, .22, 3.5 if abs(t) > 1 else 4.8, PALE, .22)
    gable(w, s, 9.9, 3.75, 4.3, PALE, .34)
    w.box(s, 13.6, .45, .45, 1.9, PALE, .3)
    for d in (-1, 1):
        w.box(s+d*4.2, 6.4, .5, .5, 6.2, PALE, .25)
    if m.detail:
        w.panel(s, 9.2, 6, .16, PALE, .24)
        for t in (-3, -1, 1, 3):
            w.panel(s+t, .15, 1.65, 2.7, glass("5d5140"), .12)
            w.panel(s+t, .15, .08, 2.7, metal("b99a5e"), .16)
    # Marquee. All advertising faces are intentionally blank.
    ring = [P(*p) for p in [(-9.4, 9.9), (-8.6, 7.3), (-6, 6.1), (-1.9, 6.1), (.7, 7.3), (1.5, 9.9)]]
    m.prism(ring, 4.1, 6.45, RUST, cap=metal("8d8f8c"))
    m.cap(ring[::-1], 4.08, warm("d8a468"))
    for face in m.walls(ring)[:-1]:
        face.panel(face.length/2, 4.42, face.length-.24, 1.65, BLANK, .05)
    # Blade sign, also blank inside its frame.
    x, y = P(-9.55, 9.05)
    m.box(x, y, 15, .5, 1.55, 25.2, RUST)
    m.column(x, y, 40.2, .3, .8, RUST, 6, .05)
    for a, b in ((P(-9.29, 8.45), P(-9.29, 9.65)), (P(-9.81, 9.65), P(-9.81, 8.45))):
        face = m.wall(a, b)
        face.panel(.6, 15.7, .96, 23.8, metal("7e4434"), .03)
    m.light(*P(-4, 7.4), 3.7, 8, "ffd391")
    m.light(*P(11.7, 9), 3.2, 5, "ffcf8d")


def tower(m):
    block(m, 4.7, 10.4, 18.8, 24.3, 48.3, 55.7, SIDE, ROOF)
    for u0, v0, u1, v1 in ((4.7, 10.4, 18.8, 11), (4.7, 23.7, 18.8, 24.3), (4.7, 11, 5.3, 23.7), (18.2, 11, 18.8, 23.7)):
        block(m, u0, v0, u1, v1, 55.7, 56.5, CARVED)
    # Buttresses return around both flanks of the shoulder.
    for w in (m.wall(P(18.8, 10.4), P(18.8, 24.3)), m.wall(P(4.7, 24.3), P(4.7, 10.4))):
        for i in range(4):
            w.box(1+i*3.95, 48.3, 1.15, .75, 9.1, TERRA, .02, PALE)
        for i in range(3):
            s = 2.98+i*3.95
            w.panel(s, 50.9, 2.7, 5.5, CARVED, .03)
            lancet(w, s, 51.2, 1.7, 4.7, VOID, .07, PALE, 4)

    u, v, half, deep = 12, 17.2, 4.25, 4.55
    for u0, v0, u1, v1 in ((-half, -deep, half, -deep+.7), (-half, deep-.7, half, deep),
                           (-half, -deep+.7, -half+.7, deep-.7), (half-.7, -deep+.7, half, deep-.7)):
        block(m, u+u0, v+v0, u+u1, v+v1, 55.7, 70.3, WHITE)
    a, b, c, d = P(u-half, v-deep), P(u+half, v-deep), P(u+half, v+deep), P(u-half, v+deep)
    for w in m.walls([a, b, c, d]):
        mid = w.length/2
        gap = w.length/3.35
        w.box(mid, 59.1, w.length+.3, .3, .35, WHITE, .1)
        w.box(mid, 69.2, w.length+.3, .3, .3, WHITE, .1)
        for i in (-1, 0, 1):
            lancet(w, mid+i*gap, 60.1, 1.55, 8.6, VOID, .06, LATTICE, 7)
            if m.detail:
                gable(w, mid+i*gap, 67.6, .95, 2.5, WHITE, .16)
            x, y = w.xy(mid+i*gap, -.1)
            m.column(x, y, 70.3, .3, 1.55, WHITE, 4, 0)
        for i in (-1.5, -.5, .5, 1.5):
            s = mid+i*gap
            w.box(s, 56.6, .62, .7, 13.9, WHITE, .18)
            x, y = w.xy(s, .05)
            m.column(x, y, 70.5, .4, 2.1, WHITE, 4, 0)
            if m.detail:
                m.column(x, y, 71.05, .36, .22, WHITE, 4, .12)
                w.panel(s, 57.4, .16, 12.6, LATTICE, .56)
    for x, y in (a, b, c, d):
        m.box(x, y, 56.6, .95, .95, 13.9, WHITE, .785)
        m.column(x, y, 70.5, .5, 2.1, WHITE, 4, 0)
    for dx, dy in ((-6, 0), (6, 0), (0, -6), (0, 6)):
        m.light(*P(u+dx, v+dy), 57.2, 8, "ffe1b0")


def flanks(m):
    # Balconies in the notch at the northern end of the Broadway front.
    block(m, 34, 10.5, 35.75, 15.3, 0, 6.5, TERRA)
    w = m.wall(P(34, 10.4), P(34, 15.3))
    for f in range(10):
        z = FIRST-.45+f*STOREY
        if f < 9:
            block(m, 34, 10.65, 35.65, 15.1, z-.2, z, CARVED, bottom=True)
        for i, s in enumerate((1.35, 3.6)):
            w.panel(s, z+.1, 1.15, 2.4, pane(2, i, f), .05)
        if m.detail and f < 9:
            block(m, 34, 10.55, 35.7, 10.68, z-.65, z+.95, CARVED, bottom=True)
            for h in (.5, 1):
                m.wire((*P(35.62, 10.7), z+h), (*P(35.62, 15.1), z+h), .035, IRON)
            for i in range(8):
                p = P(35.62, 10.9+i*.58)
                m.wire((*p, z), (*p, z+1), .022, IRON)
    side = m.wall(P(35.8, 15.3), P(35.8, 28.4))
    for f in range(11):
        side.panel(2.1, 10.85+f*STOREY, .7, 1.7, pane(3, 0, f), .05)
    if m.detail:
        for z in (13.6, 47.6):
            side.panel(side.length/2, z, side.length, .22, CARVED, .04)
    # Plain hotel windows look over the auditorium.
    rear = [(m.wall(P(35.8, 28.4), P(23.75, 28.4)), 4), (m.wall(P(23.75, 24.4), P(2.2, 24.4)), 7),
            (m.wall(P(2.2, 28.7), P(-10.2, 28.7)), 4)]
    for j, (w, n) in enumerate(rear):
        for f in range(6):
            for i in range(n):
                s = w.length*(i+.5)/n
                w.panel(s, FIRST+(f+4)*STOREY, 1.25, 1.95, pane(4+j, i, f), .05)
                if m.detail:
                    w.panel(s, FIRST+(f+4)*STOREY-.15, 1.45, .14, PALE, .07)


def auditorium(m):
    ring = [P(*p) for p in [(-10.2, 26.9), (36, 26.9), (36, 54.1), (25.5, 54.5), (21, 56), (-10.2, 56)]]
    m.sides(ring, 0, ring, 22.3, PAINTED)
    # Shallow crowned roof, sampled at three stations across the hall.
    rows = [(26.9, 22.3, 22.3), (31, 23.8, 24.2), (36, 24.8, 26), (41, 25.2, 26.6),
            (46, 24.8, 26), (51, 23.6, 24.3), (55.6, 22.3, 22.3)]
    for (v0, a, b), (v1, c, d) in zip(rows, rows[1:]):
        for u0, u1, p, q, r, s in ((-4.6, 10, a, b, d, c), (10, 24, b, a, c, d)):
            m.quad((*P(u0, v0), p), (*P(u1, v0), q), (*P(u1, v1), r), (*P(u0, v1), s), ROOF)
    block(m, -10.2, 28.7, -4.6, 36, 22.3, 26.4, PAINTED, ROOF)
    block(m, -10.2, 36, -5.2, 56, 22.3, 29, PAINTED, ROOF)
    m.prism([P(*p) for p in [(24, 26.9), (36, 26.9), (36, 54.1), (25.5, 54.5), (24, 55)]], 22.3, 24.4, PAINTED, ROOF)
    block(m, 27.8, 43, 34, 53.4, 24.4, 28.6, PAINTED, ROOF)
    block(m, 35.6, 28.4, 36, 54, 24.4, 25.4, PAINTED)
    # Two blank bands stand for the surviving rooftop sign and its steel frame.
    for z, h in ((31.6, 4), (37, 4.4)):
        block(m, 24.8, 37.2, 35.7, 37.45, z, z+h, RUST, bottom=True)
        if m.detail:
            for a, b in ((P(25.1, 37.2), P(35.4, 37.2)), (P(35.4, 37.45), P(25.1, 37.45))):
                w = m.wall(a, b)
                w.panel(w.length/2, z+.3, w.length, h-.6, BOARD, .04)
    for u in (26.4, 30.3, 34.2):
        x, y = P(u, 37.6)
        m.box(x, y, 24.4, .28, .28, 16.6, IRON, bottom=False)
        if m.detail:
            m.beam((x, y, 33), (x, y+3.4, 24.4), .1, IRON, 4)
    if not m.detail:
        return
    for u, v, z in ((-7.6, 44, 29), (-7.6, 51, 29), (30.8, 46, 28.6), (28, 33, 24.4), (32.5, 40.6, 24.4)):
        x, y = P(u, v)
        m.box(x, y, z, 2.2, 1.7, 1.05, metal("a5aaa8"))
    w = m.wall(P(21, 56), P(-10.2, 56))
    # Alley doors and the four-level exit stair.
    for s in (5, 9, 25):
        w.panel(s, .05, 2.1, 2.7, IRON, .05)
    for i in range(4):
        z, s = 3.4+i*3.3, 16+(i % 2)*3.4
        w.box(s, z, 2.2, 1.15, .14, IRON, .6)
        w.panel(s, z+.2, 1, 2.1, IRON, .05)
        m.wire(w.pt(s-1.1, z+1.1, 1.15), w.pt(s+1.1, z+1.1, 1.15), .04, IRON)
        if i:
            t = 16+((i-1) % 2)*3.4
            for out in (.3, .9):
                m.beam(w.pt(t, z-3.3, out), w.pt(s, z, out), .07, IRON, 4)


def build(m):
    shell(m)
    front(m)
    tower(m)
    flanks(m)
    auditorium(m)
