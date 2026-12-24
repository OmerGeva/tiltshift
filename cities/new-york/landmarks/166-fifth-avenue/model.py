"""166 Fifth Avenue, a Parfitt Brothers store and loft of 1900.
Local +x faces Fifth Avenue and +y faces West 22nd Street."""
from math import cos, sin, pi
from art import brick, glass, metal, standing_seam, warm, window

PLACE = dict(name="166 Fifth Avenue", group="detail", order=80,
             at=[-73.9906158, 40.7407179], angle=-29.0,
             replace=[[0, 0, 9, 4]], anchor=[15, 0, 24],
             view=[16, 0, 13.6, 20.65, 57, -52], detail=24)

FRONT, SIDE, REAR = 16.6, 3.86, -5.3       # facade, half width, loft rear
CORNICE, DECK, TOP = 18.25, 23.5, 27.4     # surveyed roof levels
FOOT, HEAD = 15.95, 13.1                    # mansard run
CREAM, SHADE, CARVED = "ece7dc", "d5cfc3", "aaa59b"
BLACK, FRAME = "2b2a2e", "303036"
GREY, RED = "b5aea6", "966a56"
SLATE, TAR, GRAVEL = standing_seam("4b4341"), "57514e", "a39d94"
PANE = glass("4d5c68")
BAYS = (1.55, 3.86, 6.17)
PIERS = (.40, 2.705, 5.015, 7.32)
# Occupied rooms, shared by both levels of detail.
LIT = {(0, 1), (1, 2), (2, 0), (3, 1), (4, 2)}


def fan(m, w, pts, out, tint, back=False):
    p = [w.pt(s, z, out) for s, z in pts]
    if back:
        p.reverse()
    for i in range(1, len(p)-1):
        m.tri(p[0], p[i], p[i+1], tint)


def slab(m, w, pts, back, front, tint, rim=None, rear=False):
    """Extrude a convex outline drawn on a wall, counterclockwise."""
    fan(m, w, pts, front, tint)
    if rear:
        fan(m, w, pts, back, tint, True)
    for (a, b), (c, d) in zip(pts, pts[1:]+pts[:1]):
        m.quad(w.pt(a, b, back), w.pt(c, d, back), w.pt(c, d, front),
               w.pt(a, b, front), rim or tint)


def arc(s, z, rx, rz, n, start=0., end=pi):
    return [(s+rx*cos(start+(end-start)*i/n), z+rz*sin(start+(end-start)*i/n))
            for i in range(n+1)]


def band(m, w, inner, outer, out, tint):
    for a, b, c, d in zip(inner, inner[1:], outer[1:], outer):
        m.quad(*[w.pt(*p, out) for p in (d, c, b, a)], tint)


def room(row, bay):
    return window("7d8890") if (row, bay) in LIT else PANE


def urn(m, w, s, z, out, size=1.):
    n = 8 if m.detail else 5
    x, y = w.xy(s, out)
    m.box(x, y, z, .3*size, .3*size, .14*size, CREAM, w.angle, bottom=False)
    m.lathe(x, y, [(.07*size, z+.14*size), (.19*size, z+.42*size),
                   (.12*size, z+.55*size), (0, z+.8*size)], CREAM, n)


def shopfront(m, w):
    w.panel(SIDE, 0, 7.66, 3.62, "666a71", .04)
    w.box(SIDE, 3.6, 7.68, .34, 1.42, BLACK, .12)
    w.panel(1.55, .12, 1.4, 2.55, warm("6e6456"), .08)
    w.panel(4.72, .42, 2.62, 2.32, warm("8c7c65"), .08)
    w.panel(6.6, .1, 1.02, 2.64, warm("6e6456"), .08)
    # Sloping awning over the shop, with closed ends.
    lo, hi, near, far = 2.76, 3.52, .07, 1.05
    a, b = 3.25, 7.3
    m.quad(w.pt(a, lo, far), w.pt(b, lo, far), w.pt(b, hi, near), w.pt(a, hi, near), "77777b")
    m.quad(w.pt(a, hi-.06, near), w.pt(b, hi-.06, near), w.pt(b, lo-.06, far), w.pt(a, lo-.06, far), "5b5b5f")
    m.tri(w.pt(a, lo, near), w.pt(a, lo, far), w.pt(a, hi, near), "69696d")
    m.tri(w.pt(b, lo, far), w.pt(b, lo, near), w.pt(b, hi, near), "69696d")
    if not m.detail:
        return
    w.panel((a+b)/2, lo-.17, b-a, .18, "67676b", far)
    for s in (.86, 1.55, 2.24, 3.4, 6.05, 7.12):
        w.box(s, .08, .07, .1, 2.68, FRAME, .1)
    for s, wide in ((1.55, 1.45), (4.72, 2.7), (6.6, 1.1)):
        w.box(s, 2.66, wide, .1, .09, FRAME, .1)
    w.box(4.72, .3, 2.7, .16, .12, FRAME, .1)
    for s in (2.0, 3.86, 5.7):                 # joints between the metal panels
        w.panel(s, 3.64, .025, 1.34, "49474c", .3)
    m.light(*w.xy(4.9, 1.2), 2.5, 4.2, "ffd6a0")


def pier(m, w, s, z, h, carved):
    """A pedestal, panelled pilaster and simplified leafy capital."""
    if not m.detail:
        w.panel(s, z, .54, h+.3, CREAM, .17)
        return
    w.box(s, z, .52, .3, h, CREAM, .1)
    w.box(s, z, .58, .4, .22, CREAM, .1)
    w.box(s, z+h-.32, .58, .4, .12, CARVED, .1)
    w.box(s, z+h-.2, .64, .46, .16, SHADE, .1)
    w.box(s, z+h, .6, .42, .3, CREAM, .1)
    low, high = z+.4, z+h-.48
    fan(m, w, [(s, low), (s+.1, low+.18), (s+.05, (low+high)/2), (s+.1, high-.13), (s, high),
               (s-.1, high-.13), (s-.05, (low+high)/2), (s-.1, low+.18)], .262, CARVED)


def loft(m, w, row, z, h, spandrel):
    """One floor of three wide windows, then its brick spandrel."""
    for i, s in enumerate(BAYS):
        if m.detail:
            w.panel(s, z, 1.7, h, FRAME, .05)
            for side in (-1, 1):
                for a, b in ((.07, h*.47), (h*.53, h-.08)):
                    w.panel(s+side*.4, z+a, .69, b-a, room(row, i), .085)
        else:
            w.panel(s, z+.05, 1.58, h-.1, room(row, i), .085)
    for s in PIERS:
        pier(m, w, s, z, h, True)
    w.box(SIDE, z+h+.02, 7.5, .24, .24, CREAM, .06)
    if m.detail:
        w.panel(SIDE, z+h+.1, 7.42, .05, CARVED, .19)
        for s in PIERS:
            w.box(s, z+h+.3, .46, .18, spandrel-.5, brick(GREY), .05)
    w.box(SIDE, z+h+spandrel-.22, 7.7, .34, .2, CREAM, .1)
    if m.detail:
        for s in PIERS:
            w.box(s, z+h+spandrel-.23, .7, .52, .21, CREAM, .12)


def arches(m, w, z):
    n = 10 if m.detail else 6
    spring = z+.98
    for i, s in enumerate(BAYS):
        outline = [(s-.83, z), (s+.83, z)] + arc(s, spring, .83, .66, n)
        fan(m, w, outline, .05, FRAME if m.detail else room(3, i))
        band(m, w, arc(s, spring, .84, .67, n), arc(s, spring, 1.12, .93, n), .13, CREAM)
        if not m.detail:
            continue
        tint = room(3, i)
        for side in (-1, 1):
            for a, b in ((.06, .46), (.53, .93)):
                w.panel(s+side*.62, z+a, .29, b-a, tint, .085)
        w.panel(s, z+.06, .82, .87, tint, .085)
        fan(m, w, [(s-.41, spring+.02), (s+.41, spring+.02)]+arc(s, spring+.02, .41, .27, 6), .085, tint)
        for k in range(6):                      # radiating upper lights
            a, b = pi*k/6+.06, pi*(k+1)/6-.06
            fan(m, w, [(s+.47*cos(a), spring+.33*sin(a)+.02), (s+.77*cos(a), spring+.6*sin(a)+.01),
                       (s+.77*cos(b), spring+.6*sin(b)+.01), (s+.47*cos(b), spring+.33*sin(b)+.02)],
                .085, tint)
        w.box(s, spring+.68, .13, .2, .36, CREAM, .1)
        for side in (-1, 1):                    # carved corner panels
            fan(m, w, [(s+side*q, spring+t) for q, t in
                       ([(.72, .86), (1.02, .56), (1.02, .86)] if side > 0 else
                        [(.72, .86), (1.02, .86), (1.02, .56)])], .12, CARVED)
    for s in PIERS:
        if m.detail:
            w.box(s, z, .5, .28, .98, CREAM, .1)
            w.box(s, z, .58, .36, .2, CREAM, .1)
            w.box(s, z+.86, .6, .4, .14, CREAM, .1)
            w.panel(s, z+.32, .22, .42, CARVED, .255)
        else:
            w.panel(s, z, .54, .98, CREAM, .17)


def cornice(m, w):
    w.box(SIDE, 16.62, 7.74, .5, .42, BLACK, .15)
    w.box(SIDE, 17.02, 7.7, .4, .75, "232226", .12)
    slab(m, w, [(-.13, 17.72), (7.85, 17.72), (7.85, CORNICE), (-.13, CORNICE)], -.45, .98, BLACK)
    if m.detail:
        w.box(SIDE, 17.66, 7.8, 1.0, .1, "3b393d", .32)
        for i in range(19):
            big = i % 6 == 0
            w.box(.3+i*7.12/18, 17.02 if big else 17.2, .17 if big else .12,
                  .64 if big else .54, .68 if big else .48, "3a383d", .42)


def gable(m, w):
    """The two-stage terracotta gable, standing ahead of the mansard."""
    z = CORNICE-.05
    rear, face = -.5, -.08
    slab(m, w, [(1.12, z), (6.6, z), (6.6, 20.3), (1.12, 20.3)], rear, face, CREAM, rear=True)
    for s, wide, i in ((2.22, .82, 0), (3.86, 1.2, 1), (5.5, .82, 2)):
        if m.detail:
            w.panel(s, z+.1, wide, 1.75, FRAME, face+.02)
        w.panel(s, z+.18, wide-.12, 1.6, room(4, i), face+.05)
    for s in (1.32, 1.67, 2.94, 4.78, 6.05, 6.4) if m.detail else (1.5, 2.94, 4.78, 6.22):
        w.box(s, z, .27 if m.detail else .5, .26, 1.95, CREAM, face+.05)
        if m.detail:
            w.box(s, z+1.72, .33, .34, .13, SHADE, face+.05)
            w.box(s, z+.62, .32, .32, .1, CREAM, face+.05)
            w.panel(s, z+.84, .13, .76, SHADE, face+.2)
    w.box(3.86, 20.12, 5.6, .52, .3, CREAM, -.2)
    w.box(3.86, 20.42, 5.86, .78, .2, CREAM, -.2)
    # Low shoulders with rounded, carved crests.
    for side in (-1, 1):
        def at(u):
            return SIDE+side*u
        pts = [(2.7, z), (3.74, z), (3.74, 18.95), (3.4, 18.95)] + \
              [(2.7+.7*cos(pi*k/8), 18.95+.72*sin(pi*k/8)) for k in range(1, 5)]
        ring = [(at(u), v) for u, v in pts]
        slab(m, w, ring if side > 0 else ring[::-1], rear, face-.04, CREAM, rear=True)
        if m.detail:
            crest = [(at(2.78), 18.9)]+[(at(2.78+.44*cos(pi*k/8)), 18.93+.47*sin(pi*k/8)) for k in range(5)]
            fan(m, w, crest if side > 0 else crest[::-1], face+.0, CARVED)
        w.box(at(3.56), z, .38, .42, .98, CREAM, -.22)
        urn(m, w, at(3.56), 19.17, -.22, .95)
        urn(m, w, at(2.34), 20.62, -.2)
        # A scroll buttress: a sweeping web between two rolled volutes.
        web = [(1.05, 20.62), (2.0, 20.62), (1.98, 20.82), (1.6, 20.9), (1.36, 21.2), (1.3, 21.75), (1.05, 21.85)]
        for tri in ((0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6)):
            ring = [(at(web[k][0]), web[k][1]) for k in tri]
            fan(m, w, ring if side > 0 else ring[::-1], -.12, CREAM)
            fan(m, w, ring if side > 0 else ring[::-1], -.36, SHADE, True)
        for u, v, r in ((1.83, 20.84, .22), (1.27, 21.76, .2)):
            k = 10 if m.detail else 6
            slab(m, w, arc(at(u), v, r, r, k, 0, 2*pi)[:-1], -.34, -.08, CREAM, rear=True)
            if m.detail:
                fan(m, w, arc(at(u), v, r*.72, r*.72, 10, 0, 2*pi)[:-1], -.065, SHADE)
                fan(m, w, arc(at(u), v, r*.38, r*.38, 8, 0, 2*pi)[:-1], -.05, CREAM)
    # Aedicule and round window.
    slab(m, w, [(2.78, 20.6), (4.94, 20.6), (4.94, 22.12), (2.78, 22.12)], rear, face, CREAM, rear=True)
    for s in (3.0, 4.72):
        w.box(s, 20.6, .34, .32, 1.52, CREAM, face)
        if m.detail:
            w.box(s, 21.66, .42, .42, .13, SHADE, face)
            w.panel(s, 20.9, .16, .62, SHADE, face+.18)
    n = 20 if m.detail else 8
    hole = arc(3.86, 21.3, .4, .4, n, 0, 2*pi)
    fan(m, w, hole[:-1], face+.03, PANE)
    band(m, w, hole, arc(3.86, 21.3, .56, .56, n, 0, 2*pi), face+.07, SHADE)
    if m.detail:
        band(m, w, arc(3.86, 21.3, .3, .3, n, 0, 2*pi), arc(3.86, 21.3, .4, .4, n, 0, 2*pi), face+.05, CREAM)
    w.box(3.86, 22.1, 2.5, .66, .26, CREAM, -.22)
    # Scallop shell in a half-round pediment, crowned by a palmette.
    n = 14 if m.detail else 8
    slab(m, w, arc(3.86, 22.34, 1.06, 1.0, n), rear, -.12, SHADE, CREAM, rear=True)
    band(m, w, arc(3.86, 22.34, .82, .78, n), arc(3.86, 22.34, 1.07, 1.01, n), -.02, CREAM)
    if m.detail:
        for k in range(9):
            a, t = pi*(k+.5)/9, .12
            fan(m, w, [(3.86, 22.36), (3.86+.76*cos(a-t), 22.36+.7*sin(a-t)),
                       (3.86+.8*cos(a), 22.36+.74*sin(a)),
                       (3.86+.76*cos(a+t), 22.36+.7*sin(a+t))], -.07, CREAM)
        for s in (2.74, 4.98):
            slab(m, w, [(s-.16, 22.36), (s+.16, 22.36), (s+.13, 22.62), (s, 22.74), (s-.13, 22.62)],
                 -.36, -.1, CREAM, rear=True)
    for a, r in ((0, .68), (-.62, .54), (.62, .54), (-1.2, .42), (1.2, .42)) if m.detail else ((0, .68),):
        width = .1 if m.detail else .32
        def leaf(q, t):
            return (3.86+q*cos(a)+t*sin(a), 23.3-q*sin(a)+t*cos(a))
        slab(m, w, [leaf(-.05, 0), leaf(.05, 0), leaf(width, r*.62), leaf(0, r), leaf(-width, r*.62)],
             -.36, -.12, CREAM, rear=True)


def dormer(m, y):
    x, z, h = 15.45, 19.75, 2.62
    m.box((x+13.2)/2, y, z, x-13.2, 1.24, h, SLATE, top=False)
    w = m.wall((x, y-.62), (x, y+.62))
    w.panel(.62, z, 1.24, h, CREAM, .03)
    w.box(.62, z, 1.5, .3, .26, CREAM, .08)
    w.panel(.62, z+.85, .84, 1.33, FRAME, .06)
    w.panel(.62, z+.92, .7, 1.2, PANE, .09)
    w.box(.62, z+h-.2, 1.44, .36, .2, CREAM, .06)
    slab(m, w, [(-.12, z+h), (1.36, z+h), (.62, z+h+.44)], -2.4, .22, CREAM, SLATE)
    if m.detail:
        fan(m, w, [(.16, z+h+.07), (1.08, z+h+.07), (.62, z+h+.34)], .235, SHADE)
        for s in (.08, 1.16):
            w.box(s, z+.55, .17, .14, 1.85, CREAM, .07)
        for k in range(1, 5):
            w.panel(.62-.35+k*.14, z+.92, .022, 1.2, BLACK, .13)


def rooftop(m):
    # Dark stair and lift bulkhead against the south party wall.
    m.box(11.05, -1.62, DECK, 3.2, 4.38, TOP-DECK-.1, "5c5350", top=TAR, bottom=False)
    m.box(11.05, -1.62, TOP-.1, 3.32, 4.46, .1, metal("6f6c6b"))
    m.box(13.0, -3.45, 22, .55, .6, 3, brick(RED), top=TAR, bottom=False)
    m.box(5.0, -3.5, DECK, 1.1, .62, 2.4, brick(RED), top=TAR, bottom=False)
    m.box(4.9, 2.95, DECK, .8, 1.1, 1.05, metal("a9aaa7"), bottom=False)
    m.box(-13.6, 2.6, 8.2, 1.7, 1.5, 1.7, metal("a5a8a6"), bottom=False)
    m.box(-9, -1.4, 8.2, 1.1, 1.3, 1.1, metal("b0b0ab"), bottom=False)
    if not m.detail:
        return
    m.wall((12.65, -2.7), (12.65, -1.4)).panel(.65, DECK, .9, 2.05, "3d3837", .03)
    door = m.wall((11, .57), (10, .57))
    door.panel(.5, DECK+.05, .9, 2.05, "77716c", .04)
    for z in (DECK+.55, DECK+1.05):
        m.beam((13, .8, z), (13, 3.5, z), .028, BLACK, 4)
    for k in range(6):
        m.beam((13, .8+.54*k, DECK), (13, .8+.54*k, DECK+1.05), .025, BLACK, 4)
    for x, y in ((8.2, 1.7), (6.8, -1.4), (3.6, .8)):
        m.column(x, y, DECK, .13, .65, metal("979590"), 7)
    m.column(-13.6, 2.6, 9.9, .5, .1, "4c4d4d", 10)


def build(m):
    S, F = SIDE, FRONT
    wall = brick(RED) if m.detail else RED
    # The rear store extension, loft shaft and stepped rear roof.
    m.box((REAR-16.6)/2, 0, 0, REAR+16.6, 2*S, 8.2, wall, top=GRAVEL, bottom=False)
    m.box((REAR+F)/2, 0, 0, F-REAR, 2*S-.04, 18.2, wall, top=TAR, bottom=False)
    x0, x1 = REAR, 1.95
    eave, high = 19.95, 22.05
    back = [(S, 18.2), (S, eave), (0, high), (-S, high), (-S, 18.2)]
    for a, b in zip(back, back[1:]):
        m.quad((x0, *a), (x1, *a), (x1, *b), (x0, *b),
               wall if a[0] == b[0] else GRAVEL)
    pts = [(x0, *p) for p in back]
    for i in range(1, 4):
        m.tri(pts[0], pts[i], pts[i+1], wall)
    m.box((x0+x1)/2, S-.12, eave, x1-x0, .24, 1.2, wall, top=SHADE, bottom=False)
    # Upper loft and dark mansard, enclosed by raked party walls.
    w = m.wall((0, -S), (1, -S))
    rake = [(x1, 18.2), (FOOT, 18.2), (HEAD, DECK), (x1, DECK)]
    fan(m, w, rake, 0, wall)
    fan(m, w, rake, -2*S, wall, True)
    m.quad((x1, S, 18.2), (x1, -S, 18.2), (x1, -S, DECK), (x1, S, DECK), wall)
    m.quad((x1, -S, DECK), (HEAD, -S, DECK), (HEAD, S, DECK), (x1, S, DECK), GRAVEL)
    m.quad((FOOT, -S, 18.2), (FOOT, S, 18.2), (HEAD, S, DECK), (HEAD, -S, DECK), SLATE)
    for out in (.02, -2*S+.28):
        slab(m, w, [(FOOT, 18.2), (FOOT+.32, 18.25), (HEAD+.12, DECK+.3), (HEAD, DECK)],
             out-.3, out, CREAM, rear=True)
        slab(m, w, [(x1, DECK), (HEAD, DECK), (HEAD+.12, DECK+.3), (x1, DECK+.3)],
             out-.3, out, SHADE, rear=True)
    m.box(HEAD+.02, 0, DECK, .16, 2*S-.56, .14, TAR, bottom=False)

    f = m.wall((F, -S), (F, S))
    f.panel(SIDE, 5, 7.72, 11.7, brick(GREY) if m.detail else GREY, .02)
    shopfront(m, f)
    loft(m, f, 0, 5.08, 2.12, 1.4)
    loft(m, f, 1, 8.48, 1.72, 1.38)
    loft(m, f, 2, 11.58, 1.68, 1.38)
    f.panel(SIDE, 14.6, 7.6, 2.05, CREAM, .035)
    arches(m, f, 14.64)
    cornice(m, f)
    gable(m, f)
    for y in (-2.5, 2.5):
        dormer(m, y)
    rooftop(m)
    # Plain rear openings, estimated from the surveyed storeys.
    r = m.wall((REAR, S), (REAR, -S))
    for j, z in enumerate((9.2, 12.2, 15.2, 18.0)):
        for i, s in enumerate((1.4, 3.86, 6.3)):
            if m.detail:
                r.panel(s, z-.12, 1.46, .12, SHADE, .06)
                r.panel(s, z, 1.38, 1.75, FRAME, .03)
            r.panel(s, z+.07, 1.24, 1.61, window("6d7779") if (j, i) in ((1, 0), (2, 2)) else PANE, .06)
    # A flat skylight on the north-draining rear roof.
    def slope(x, y, up):
        return (x, y, high+y*(eave-high)/S+up)
    m.quad(slope(-2.2, .7, .12), slope(.2, .7, .12), slope(.2, 2.6, .12), slope(-2.2, 2.6, .12), glass("53626a"))
    if m.detail:
        ring = [(-2.2, .7), (.2, .7), (.2, 2.6), (-2.2, 2.6)]
        for a, b in zip(ring, ring[1:]+ring[:1]):
            m.beam(slope(*a, .1), slope(*b, .1), .07, SHADE, 4)
        w.panel(8.6, 20.6, .85, 1.7, PANE, .04)
        w.panel(8.6, 20.5, 1.0, .1, SHADE, .05)
        for y in (-S+.1, S-.1):
            m.box((REAR-16.6)/2, y, 8.2, REAR+16.6, .2, .28, SHADE, bottom=False)
        m.box(-16.5, 0, 8.2, .2, 2*S-.4, .28, SHADE, bottom=False)
