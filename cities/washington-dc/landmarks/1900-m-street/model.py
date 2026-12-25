"""Mirrored office block with a wedge carved out of its street corner."""
from art import ashlar, glass, lit, metal, warm

PLACE = dict(
    name="1900 M Street",
    at=[-77.04387, 38.90537],
    angle=0,
    group="building",
    detail=60,
    replace=[[-.2, 1.9, 4, 4]],
    view=[-2, 1, 13, 18.95, 58, 222],
)

BASE, ROOF, LIP = 4.9, 27.9, 28.2
FLOORS = 7
RISE = (LIP-BASE)/FLOORS
VISION = 2.05              # tall pane below a shorter spandrel pane
DEPTH = 2.6                # retreat of the corner wedge at its foot

GLASS = glass("86a0ab")
WEDGE = glass("6d8fa1")
FOLD = glass("a3bbc3")
FRAME = "59544d"
INK = "23282b"
WOOD = "b87a48"
TAN = ashlar("bba88c")
COPING = "a3a49e"
GRAVEL = "8d8c85"
SCREEN = "6e665b"
ROOM = [warm("829aa4"), warm("8a9da3"), warm("7b949f")]
SHOP = [warm("8d7a60"), glass("33444b"), warm("7c705d"), glass("3a4a4f")]

# Survey roof outline, without the low corner pavilion that has since gone.
A, B, C, C2 = (.1, -19.5), (19.8, -19.5), (19.8, 9.7), (18.9, 9.7)
D2, D, E, F, G = (10.6, 18.1), (10.6, 19.1), (-27.4, 19.1), (-27.4, -6.9), (.1, -6.9)
PLAN = [A, B, C, C2, D2, D, E, F, G]


def occupied(bay, floor, side):
    """Small groups of rooms, identical at both detail levels."""
    pair = (bay//2*7 + floor*11 + side*5 + bay//2*floor*3) % 23
    return pair == 9 or (bay*bay*3 + bay*floor*5 + floor*7 + side) % 19 == 4


def inset(ring, d):
    out = []
    for i, (x, y) in enumerate(ring):
        (px, py), (qx, qy) = ring[i-1], ring[(i+1) % len(ring)]
        lines = []
        for ax, ay, bx, by in ((px, py, x, y), (x, y, qx, qy)):
            n = ((bx-ax)**2 + (by-ay)**2)**.5
            nx, ny = (ay-by)/n, (bx-ax)/n
            lines.append((nx, ny, nx*x + ny*y + d))
        (a, b, e), (f, g, h) = lines
        det = a*g - b*f
        out.append(((e*g - b*h)/det, (a*h - e*f)/det))
    return out


def rimmed(m, ring, z, floor, lip, side, top, width=.36):
    """Walls, a coping and the roof sunk behind it."""
    inner = inset(ring, width)
    if side:
        m.prism(ring, z, lip, side, cap=False)
    m.cap(ring, lip, COPING, [inner[::-1]])
    m.sides(inner[::-1], floor, inner[::-1], lip, COPING)
    m.cap(inner, floor, top)


def street(m, a, b, bays, side):
    w = m.wall(a, b)
    mid, step = w.length/2, w.length/bays
    w.panel(mid, BASE, w.length, LIP-BASE, GLASS, 0)
    for f in range(FLOORS):
        z = BASE + f*RISE
        for j in range(bays):
            if occupied(j, f, side):
                w.panel((j+.5)*step, z+.12, step-.18, VISION-.2,
                        ROOM[(j+f) % 3], .035)
        if m.detail:
            w.panel(mid, z+VISION, w.length, .09, FRAME, .07)
        if f:
            w.panel(mid, z-.05, w.length, .1, FRAME, .07)
    if m.detail:
        for j in range(1, bays):
            w.panel(j*step, BASE, .085, LIP-BASE, FRAME, .085)
    for s in (.1, w.length-.1):
        w.panel(s, BASE, .2, LIP-BASE, metal("8f8b82"), .1)

    # Shops beneath the slatted timber band.
    shops = round(w.length/4.8)
    run = w.length/shops
    for j in range(shops):
        w.panel((j+.5)*run, 0, run, 3.3, SHOP[(j*3+side) % 4], 0)
    for j in range(shops+1):
        s = min(max(j*run, .38), w.length-.38)
        w.box(s, 0, .7, .34, 3.3, "b8b4aa", .02)
    if m.detail:
        w.box(mid, 0, w.length, .24, .22, INK, .05)
        for j in range(shops):
            w.box((j+.5)*run, .22, .1, .14, 3.08, INK, .05)
    w.box(mid, 3.3, w.length, .5, BASE-3.3, INK if m.detail else WOOD, .2, top=WOOD)
    if m.detail:
        for j in range(8):
            w.panel(mid, 3.41+j*.182, w.length-.1, .14, WOOD, .5)
        for j in range(shops*2+1):
            s = min(max(j*run/2, .06), w.length-.06)
            w.panel(s, 3.3, .11, BASE-3.3, INK, .54)


def corner(m):
    """The central plane leans inward as it falls, between two folded facets."""
    w = m.wall(C2, D2)
    L = w.length

    def at(edge, z, out=0):
        """Four vertical folds, counted along the corner."""
        t = (LIP-z)/(LIP-BASE)
        side = .025 + .225*t
        s = (0, side*L, (1-side)*L, L)[edge]
        return s, out - (DEPTH*t if edge in (1, 2) else 0)

    def point(u, z, out=0):
        """u runs 0..1 on the first facet, 1..2 in the middle, 2..3 on the last."""
        k = min(int(u), 2)
        (a, p), (b, q) = at(k, z, out), at(k+1, z, out)
        return w.pt(a+(b-a)*(u-k), z, p+(q-p)*(u-k))

    def patch(u, v, z, top, tint, out=0):
        m.quad(point(u, z, out), point(v, z, out),
               point(v, top, out), point(u, top, out), tint)

    # Outer returns shown in the survey plan.
    for a, b in ((C, C2), (D2, D)):
        r = m.wall(a, b)
        r.panel(r.length/2, 0, r.length, LIP, GLASS, 0)

    for f in range(FLOORS):
        z = BASE+f*RISE
        for k in range(3):
            patch(k, k+1, z, z+RISE, WEDGE if k == 1 else FOLD, 0)
            if f:
                patch(k, k+1, z-.05, z+.05, FRAME, .08)
            if m.detail:
                patch(k, k+1, z+VISION, z+VISION+.09, FRAME, .08)

    # Upright mullions of the middle plane stop where they meet a fold.
    bays = 8
    for j in range(1, bays):
        s = L*j/bays
        edge = min(s, L-s)/L
        z = max(BASE, LIP-(edge-.025)/.225*(LIP-BASE))
        def on(ds, h):
            return w.pt(s+ds, h, .1-DEPTH*(LIP-h)/(LIP-BASE))
        if m.detail and z < LIP-.4:
            m.quad(on(-.045, z), on(.045, z), on(.045, LIP), on(-.045, LIP), FRAME)
    for f in range(FLOORS):
        z = BASE+f*RISE
        for j in range(2, bays-2):
            if occupied(j, f, 3):
                def pane(ds, h):
                    return w.pt(L*(j+.5)/bays+ds, h, .045-DEPTH*(LIP-h)/(LIP-BASE))
                d = L/bays/2-.09
                m.quad(pane(-d, z+.12), pane(d, z+.12),
                       pane(d, z+VISION-.08), pane(-d, z+VISION-.08), ROOM[(j+f) % 3])
    if m.detail:
        for k in (0, 2):
            for u in (.33, .67):
                m.quad(point(k+u-.02, BASE, .08), point(k+u+.02, BASE, .08),
                       point(k+u+.02, LIP, .08), point(k+u-.02, LIP, .08), FRAME)

    # Dark fascia, blade canopy and lobby follow the foot of the wedge.
    foot = [w.xy(*at(k, BASE)) for k in range(4)]
    for k, (a, b) in enumerate(zip(foot, foot[1:])):
        r = m.wall(a, b)
        r.panel(r.length/2, 3.3, r.length, BASE-3.3, INK, 0)
        r.panel(r.length/2, 0, r.length, 3.3,
                warm("a98558") if k == 1 else glass("405057"), 0)
        if m.detail:
            r.box(r.length/2, 0, r.length, .16, .16, INK, .05)
            for j in range(1, 5 if k == 1 else 2):
                r.box(r.length*j/(5 if k == 1 else 2), .16, .09, .14, 3.1, INK, .05)
    for s in (.27, .73):
        w.box(s*L, 0, .85, .8, 3.3, "aaa294", -DEPTH+.4)
    blade = [w.xy(.3, .35), w.xy(L*.5, -.15), w.xy(L-.3, .35),
             w.xy(L*.75, -DEPTH+.05), w.xy(L*.25, -DEPTH+.05)]
    m.prism(blade, 3.35, 3.62, "a39b8b", bottom=True)
    if m.detail:
        for s in (.36, .5, .64):
            w.box(s*L, 3.31, .9, .16, .05, lit("ffcf91"), -1.35)
    m.light(*w.xy(L/2, -.6), 2.9, 6, "ffc27e")


def rear(m):
    """Plain service elevations. Openings here are estimates."""
    for a, b, bays, side in ((E, F, 0, 5), (F, G, 7, 6), (G, A, 3, 7), (A, B, 0, 8)):
        w = m.wall(a, b)
        w.panel(w.length/2, 0, w.length, LIP, TAN, 0)
        for f in range(FLOORS):
            z = BASE+f*RISE+.7
            for j in range(bays):
                tint = ROOM[(j+f) % 3] if occupied(j, f, side) else glass("35454d")
                w.panel((j+.5)*w.length/bays, z, 2.2, 1.65, tint, .04)
                if m.detail:
                    w.box((j+.5)*w.length/bays, z-.16, 2.4, .16, .14, "a89a82", .06)
        if side == 6:
            for s in (5, 12, 19):
                w.panel(s, 0, 3.6, 3.2, "6c6b66", .04)


def rooftop(m):
    rimmed(m, PLAN, 0, ROOF, LIP, None, GRAVEL)
    # Broad plant storey, chamfered in step with the entrance below.
    house = [(-17.5, -6.5), (.5, -6.5), (.5, -9.5), (13.2, -9.5),
             (13.2, 6.4), (7.3, 12.4), (-17.5, 12.4)]
    rimmed(m, house, ROOF, 33.3, 33.6, SCREEN, "94938c", .28)
    # Fan well at the south-east corner of the upper roof.
    m.box(10.5, -7, 33.3, 4.4, 3.8, .12, "3a3d3f", bottom=False)
    m.box(10.2, -7, 33.42, 2.5, 3.2, .75, metal("a9adad"), bottom=False)
    for y in (-7.8, -6.2):
        m.column(10.2, y, 34.17, .68, .14, "2d3132", 12 if m.detail else 6)
    # Loose units sit at a slight angle to the roof grid.
    m.box(-8, -2.4, 33.3, 2.1, 1.9, .9, "d5d4cd", bottom=False)
    for x, y, d, a in ((-2.1, 3.7, 1.8, .8), (-2.1, 1.5, 1.8, -.75), (.3, 1.2, 1.7, .55)):
        m.box(x, y, 33.3, d, .95, .6, "cbcbc4", a, bottom=False)
    m.box(-.2, -2.7, 33.3, 1.1, 1, .5, "cbcbc4", .7, bottom=False)
    if m.detail:
        m.box(-5, -3.9, 33.3, 1.1, 1.5, .25, "9a573f", bottom=False)
        m.box(10.2, -1.2, 33.3, 1.2, 2.8, .28, metal("777c7d"), bottom=False)
        m.beam((1, .7, 33.5), (7.8, .1, 33.5), .07, "b5b6b1", 4)
        for a, b in zip(house, house[1:]+house[:1]):
            w = m.wall(a, b)
            n = max(1, round(w.length/2.4))
            for j in range(1, n):
                w.panel(j*w.length/n, ROOF, .08, 5.55, "575047", .04)


def build(m):
    street(m, B, C, 18, 1)
    street(m, D, E, 23, 2)
    corner(m)
    rear(m)
    rooftop(m)
