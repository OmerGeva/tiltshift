"""One New Change, City of London. Faceted glass block split by a cut toward St Paul's."""
from math import cos, sin, tau, hypot

from art import (clear_glass, curved_glass, edges, glass, leaf, metal, pavers, turf,
                 warm, washed)

# Generalized outline, counterclockwise from the Cheapside / Bread Street corner.
# Third value is the eaves height, estimated under the published 34 m limit.
OUTLINE = [
    (70.8, 42.1, 33.6), (-39.8, 42.2, 33.6), (-57.8, 43.7, 28.4), (-73.0, 21.0, 27.5),
    (-73.0, 13.5, 27.5), (-58.5, 1.3, 27.6), (-47.9, -11.0, 27.4), (-31.7, -11.6, 27.6),
    (5.5, -3.9, 27.8), (21.5, 1.2, 27.8), (22.9, -3.2, 27.8), (7.4, -8.6, 28.9),
    (-29.3, -23.1, 28.0), (-34.8, -26.7, 27.4), (-21.9, -60.0, 27.4), (-9.1, -56.0, 27.6),
    (15.2, -55.8, 28.0), (24.9, -54.7, 28.6), (69.1, -54.4, 33.6),
]
LAND = [(72.2, 43.5), (-40, 43.6), (-58.6, 45.1), (-74.4, 21.4), (-74.4, 12.9),
        (-59.5, .3), (-48.9, -12.2), (-36.2, -27.2), (-22.8, -61.6), (-8.9, -57.4),
        (24.9, -56.1), (70.5, -55.8)]

PLACE = dict(name="One New Change", at=[-0.0957, 51.5139], angle=-14.5,
             group="attraction", view=[-8, -6, 15, 17.75, 54, 62], detail=150,
             replace=[[(x, y) for x, y, _ in OUTLINE]],
             lot=dict(ground=LAND, surface="plaza"))

DECK = 27.0          # public terrace
TOP = 33.6

GLASS = glass("4b545a")
SHOP = glass("5d6264")
BLACK = metal("2b2c2f")
FIN = metal("6f6865")
TAUPE = metal("a08579")
GREY = metal("747b80")
RED = metal("a92c3b")
PALE = metal("b5b1af")
ROOF = metal("8f7c73")
ROOF2 = metal("867369")
ROOF3 = metal("978479")
SEAM = metal("6d5e58")
HAZE = metal("a39a95")
SLATE = glass("414d59")
WINE = glass("8c2438")
RAIL = clear_glass("b9d2d6")
STEEL = metal("a9b0b3")
STONE = pavers("c3b39b")
PAVE = pavers("a9a59d")
SEDUM = turf("74804a")

FLOORS = [11.4 + 4.05*i for i in range(6)]


def inset(ring, d):
    """Miter a counterclockwise ring inward."""
    out = []
    n = len(ring)
    for i in range(n):
        (ax, ay), (bx, by), (cx, cy) = ring[i-1], ring[i], ring[(i+1) % n]
        l1, l2 = hypot(bx-ax, by-ay), hypot(cx-bx, cy-by)
        n1, n2 = ((ay-by)/l1, (bx-ax)/l1), ((by-cy)/l2, (cx-bx)/l2)
        k = d/max(.45, 1+n1[0]*n2[0]+n1[1]*n2[1])
        out.append((bx+(n1[0]+n2[0])*k, by+(n1[1]+n2[1])*k))
    return out


class Face:
    """One leaning facade. The foot is set back from the eaves."""
    def __init__(self, m, foot_a, foot_b, a, b):
        self.m, self.a0, self.b0, self.a, self.b = m, foot_a, foot_b, a, b
        self.length = hypot(b[0]-a[0], b[1]-a[1])
        self.nx, self.ny = (b[1]-a[1])/self.length, (a[0]-b[0])/self.length

    def eave(self, s):
        return self.a[2]+(self.b[2]-self.a[2])*s/self.length

    def pt(self, s, z, out=0):
        t = s/self.length
        u, v = z/self.a[2], z/self.b[2]
        p = [(f0+(f1-f0)*u)*(1-t)+(g0+(g1-g0)*v)*t
             for f0, f1, g0, g1 in zip(self.a0, self.a, self.b0, self.b)]
        return (p[0]+self.nx*out, p[1]+self.ny*out, z)

    def panel(self, s, t, z, top, tint, out=.09):
        self.m.quad(self.pt(s, z, out), self.pt(t, z, out),
                    self.pt(t, min(top, self.eave(t)-.02), out),
                    self.pt(s, min(top, self.eave(s)-.02), out), tint)


def mix(a, b, t):
    pair = zip(*[[int(p.color[i:i+2], 16) for i in (0, 2, 4)] for p in (a, b)])
    return metal("".join(f"{round(x+(y-x)*t):02x}" for x, y in pair))


def frit(i, x, y, t):
    """Taupe toward the cathedral, red above the passage, grey to the east."""
    if i == 0:
        if x > 50: return GREY
        if x > 37: return mix(GREY, RED, .3)
        if x > 33: return mix(GREY, RED, .72)
        if x > 7: return RED
        if x > 2: return mix(TAUPE, RED, .62)
        return mix(TAUPE, RED, .2) if x > -3 else TAUPE
    if i in (18, 17):
        return GREY if x > 48 or i == 18 else mix(TAUPE, GREY, .5)
    # The ceramic coating fades to pale glass at the middle of the west fronts.
    if i in (4, 13):
        k = 1-abs(t-.5)*2
        return mix(TAUPE, PALE, .75*k)
    return TAUPE


PORTALS = {0: (50.8, 9.0, 10.4), 16: (None, 0, 0), 17: (5.0, 6.4, 8.6), 18: (59.0, 10.0, 9.6)}
COURT = (8, 9, 10)


def facade(m, i, f):
    n = max(1, round(f.length/2.75))
    step = f.length/n
    door = PORTALS.get(i, (None, 0, 0))
    inside = lambda s: door[0] is not None and abs(s-door[0]) < door[1]/2+.05
    m.quad(f.pt(0, 0), f.pt(f.length, 0), f.pt(f.length, f.b[2]), f.pt(0, f.a[2]), GLASS)

    def runs(z, top, tint, out):
        """Continuous band, interrupted at a street portal."""
        cuts = [(0, f.length)]
        if door[0] is not None and z < door[2]:
            cuts = [(0, door[0]-door[1]/2), (door[0]+door[1]/2, f.length)]
        for a, b in cuts:
            f.panel(a, b, z, top, tint, out)

    runs(4.7, 5.7, BLACK, .14)
    runs(10.35, 11.05, BLACK, .16)
    if m.detail:
        runs(0, .35, BLACK, .16)
        runs(5.7, 6.15, GREY if i in (0, 18) else TAUPE, .14)
    # Spandrels. Merge neighbours of the same shade.
    chunks = max(1, round(f.length/(5.5 if m.detail else 11)))
    for k, z in enumerate(FLOORS):
        if z > min(f.a[2], f.b[2])-.5 and z > 27:
            if max(f.a[2], f.b[2]) < 30: continue
        bands = []
        for c in range(chunks):
            t = (c+.5)/chunks
            x, y, _ = f.pt(f.length*t, 20)
            tint = frit(i, x, y, t)
            if bands and bands[-1][2] == tint: bands[-1][1] = c+1
            else: bands.append([c, c+1, tint])
        for a, b, tint in bands:
            a, b = a*f.length/chunks, b*f.length/chunks
            if z+.4 < min(f.eave(a), f.eave(b)):
                f.panel(a, b, z, z+1.62, tint, .1)
    # A shallow coping under the roof keeps the folded eaves crisp.
    m.quad(f.pt(0, f.a[2]-.62, .12), f.pt(f.length, f.b[2]-.62, .12),
           f.pt(f.length, f.b[2], .12), f.pt(0, f.a[2], .12),
           frit(i, *f.pt(f.length*.8, 20)[:2], .1))
    # Occupied rooms stay the same at both distances.
    for j in range(n):
        s = (j+.5)*step
        if inside(s): continue
        if (j*7+i*5) % 11 < (5 if i not in COURT else 3):
            f.panel(s-step*.41, s+step*.41, .55, 4.35, warm("9f8a6c"), .07)
        if (j*5+i*3) % 13 < 3:
            f.panel(s-step*.41, s+step*.41, 6.6, 10.0, warm("877b69"), .07)
        for k, z in enumerate(FLOORS):
            if z+3.95 > f.eave(s): continue
            if (j*11+k*17+i*7+j*k) % 23 < 3:
                f.panel(s-step*.41, s+step*.41, z+1.85, z+3.75, warm("7e7a70"), .07)
    if m.detail:
        for j in range(n+1):
            s = j*step
            low = door[2] if inside(s) else .35
            m.quad(f.pt(s-.045, low, .19), f.pt(s+.045, low, .19),
                   f.pt(s+.045, f.eave(s)-.05, .19), f.pt(s-.045, f.eave(s)-.05, .19), FIN)
    if door[0] is not None:
        portal(m, f, *door)
    if i in (2, 3, 4, 5, 13, 14, 15):
        canopy(m, f)


def portal(m, f, s, w, h):
    """Dark folded mouth of a covered passage. Its nameplate stays blank."""
    a, b = s-w/2, s+w/2
    f.panel(a, b, 0, h, BLACK, .2)
    f.panel(a+w*.13, b-w*.13, 0, 4.6, glass("1f2022"), .24)
    # Sloping polished soffit seen beyond the opening.
    m.quad(f.pt(a+w*.13, 4.6, .26), f.pt(b-w*.13, 4.6, .26), f.pt(b-w*.02, h-.3, .26),
           f.pt(a+w*.02, h-.3, .26), metal("4b3a39"))
    for t in ((.25, .75) if not m.detail else (.2, .4, .6, .8)):
        f.panel(a+w*t-.3, a+w*t+.3, 4.8, 5.05, warm("ffd69a"), .3)
    m.light(*f.pt(s, 0, 1.3)[:2], 3.4, 8, "ffd19a")


def canopy(m, f):
    n = max(1, round(f.length/5.5))
    m.quad(f.pt(.3, 5.35, .15), f.pt(f.length-.3, 5.35, .15),
           f.pt(f.length-.3, 5.85, 1.75), f.pt(.3, 5.85, 1.75), RAIL)
    if m.detail:
        m.beam(f.pt(.3, 5.85, 1.75), f.pt(f.length-.3, 5.85, 1.75), .07, STEEL, 4)
        for j in range(n+1):
            s = .3+(f.length-.6)*j/n
            m.beam(f.pt(s, 5.25, .12), f.pt(s, 5.8, 1.75), .07, STEEL, 4)


# Roof nodes. Heights follow the folded planes seen from the cathedral.
V = {i: p for i, p in enumerate(OUTLINE)}
V.update(
    a=(-32, 23.6, TOP), b=(-18, 16.6, 33.2), c=(34, 20.2, TOP),       # upper ridge
    d=(-43.5, 22, DECK+1.1), e=(-19, 10.8, DECK), f=(34, 15.4, DECK),    # its foot
    g=(-53, 37, DECK+1.2), h=(-60, 21.5, DECK+1.2),                    # planted triangle
    i=(-51, 11.6, 29.1), j=(-27, 7.6, 29.2), k=(-13, .6, 28.5),       # terrace lip
    p=(24, -21.3, 33.0), q=(50, -41.0, TOP),                         # diagonal spine
    r=(-17, -31, 30.8), s=(-3, -21, 31.6), t=(12, -28, 33.1), u=(25, -39.5, 32.9),
    v=(14, -46, 31.2), w=(-9, -45, 30.8),                           # sunken court rim
    x=(50, 20.2, TOP), y=(50, 42.1, TOP),
)
FACETS = [
    (ROOF, [(1, 2, "g"), (1, "g", "d"), (1, "d", "a")]),
    (ROOF3, [("a", "d", "e"), ("a", "e", "b")]),
    (ROOF, [("b", "e", "f"), ("b", "f", "c")]),
    (ROOF2, [(2, 3, "h"), (2, "h", "g")]),
    (ROOF, [(3, 4, "h"), (4, "i", "h"), (4, 5, "i")]),
    (ROOF3, [(5, 6, "j"), (5, "j", "i")]),
    (ROOF, [(6, 7, "k"), (6, "k", "j"), (7, 8, "k")]),
    (ROOF, [(11, 12, "s"), (12, "r", "s"), (12, 13, "r")]),
    (ROOF3, [(13, 14, "r"), (14, "w", "r")]),
    (ROOF2, [(14, 15, "w"), (15, 16, "w"), (16, "v", "w")]),
    (ROOF, [(16, 17, "v"), (17, "u", "v")]),
    (GREY, [(17, 18, "u"), (18, "q", "u")]),
    (ROOF3, [("q", "p", "u"), ("p", "t", "u")]),
    (ROOF, [("p", "s", "t"), ("p", 11, "s")]),
]
PLATEAU = [V[k] for k in ("y", 1, "a", "b", "c", "x")]
EAST = [V[k] for k in (0, "y", "x", "q", 18)]
GARDEN = [V[k] for k in ("x", "c", "f")] + [(33, -5, 31), V["p"], V["q"]]


def flat(names):
    return [V[k][:2] for k in names]


def height(x, y):
    for _, group in FACETS:
        for tri in group:
            (ax, ay, az), (bx, by, bz), (cx, cy, cz) = (V[k] for k in tri)
            d = (bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
            u = ((x-ax)*(cy-ay)-(cx-ax)*(y-ay))/d
            v = ((bx-ax)*(y-ay)-(x-ax)*(by-ay))/d
            if u >= -1e-6 and v >= -1e-6 and u+v <= 1.000001:
                return az+u*(bz-az)+v*(cz-az)
    raise ValueError((x, y))


def slope(m, tri, tint):
    a, b, c = (V[k] for k in tri)
    if (b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1]) < 0:
        b, c = c, b
    m.tri(a, b, c, tint)


def seams(m, tri, angle, gap=2.75):
    """Regular glass joints across one folded plane."""
    a, b, c = (V[k] for k in tri)
    ux, uy = -sin(angle), cos(angle)
    lift = lambda p, q, t: tuple(p[i]+(q[i]-p[i])*t+(.06 if i == 2 else 0) for i in range(3))
    d = [p[0]*ux+p[1]*uy for p in (a, b, c)]
    for k in range(int(min(d)//gap)+1, int(max(d)//gap)+1):
        hits = []
        for (p, dp), (q, dq) in edges([(a, d[0]), (b, d[1]), (c, d[2])]):
            if (dp > k*gap) != (dq > k*gap):
                hits.append(lift(p, q, (k*gap-dp)/(dq-dp)))
        if len(hits) == 2 and hypot(hits[0][0]-hits[1][0], hits[0][1]-hits[1][1]) > .5:
            m.wire(*hits, .035, SEAM)


def cloud(m, x, y, rx, ry, a):
    """Oval of clear roof glass within the ceramic coating."""
    for k, tint, dz in ((1.35, HAZE, .08), (1, glass("687780"), .14)):
        n = 16 if m.detail else 8
        ring = []
        for i in range(n):
            u, v = rx*k*cos(tau*i/n), ry*k*sin(tau*i/n)
            px, py = x+u*cos(a)-v*sin(a), y+u*sin(a)+v*cos(a)
            ring.append((px, py, height(px, py)+dz))
        centre = (x, y, height(x, y)+dz)
        for p, q in edges(ring):
            m.tri(centre, p, q, tint)
    if m.detail:
        # Opaque louvres break the clear oval into short lengths.
        for i in range(-2, 3):
            u, v = rx*i/3, ry*(1-(i/3)**2)**.5
            ends = [(x+u*cos(a)-w*sin(a), y+u*sin(a)+w*cos(a)) for w in (-v, v)]
            m.wire(*[(px, py, height(px, py)+.18) for px, py in ends], .11, HAZE)


def skirt(m, points, bottom, tint):
    """Upstand visible from the right of its path."""
    for a, b in zip(points, points[1:]):
        m.quad((*a[:2], bottom), (*b[:2], bottom), b, a, tint)


def roof(m):
    angles = (1.1, .62, .12, .98, 2.2, 2.25, 1.35, .45, 1.95, 1.6, 1.2, 1.2, .9, .9)
    for (tint, group), angle in zip(FACETS, angles):
        for tri in group:
            slope(m, tri, tint)
            if m.detail: seams(m, tri, angle)
    m.cap([p[:2] for p in PLATEAU], TOP-.45, metal("5b6063"))
    m.cap([p[:2] for p in EAST], TOP-.45, metal("596066"))
    skirt(m, [V[0], V[1]], TOP-.45, FIN)
    skirt(m, [V["a"], V["b"], V["c"]], TOP-.45, FIN)

    # Terrace, planted triangle, central arrival and the roof of the restaurant.
    terrace = flat(["d", "h", "i", "j", "k", 8, 9, 10, 11, "p"]) + [(33, -5)] + flat(["f", "e"])
    m.cap(terrace, DECK, STONE)
    m.cap(flat(["g", "h", "d"]), DECK+.12, SEDUM)
    skirt(m, [V["i"], V["h"]], DECK, ROOF2)
    skirt(m, [V["k"], V["j"], V["i"]], DECK, ROOF2)
    skirt(m, [V[8], V["k"]], DECK, ROOF2)
    skirt(m, [V["p"], V[11]], DECK, GREY)
    skirt(m, [(33, -5, 31), V["p"]], DECK, GLASS)
    skirt(m, [(34, 15.4, 31), (33, -5, 31)], DECK, GLASS)
    skirt(m, [V["h"], V["g"]], DECK, ROOF2)
    m.column(-53.3, 26.2, DECK+.16, 2.5, .22, metal("c8c1b5"), 20 if m.detail else 10)

    # Middle roof between the diagonal, plant deck and eastern range.
    m.cap([p[:2] for p in GARDEN], 31, metal("4e5356"))
    m.cap([(37.5, 18.5), (36.5, -4), (30.5, -20), (47.8, -34), (47.8, 18.5)], 31.08, SEDUM)
    skirt(m, [V["q"], V["x"]], 31, GREY)
    skirt(m, [V["x"], V["c"]], 31, GREY)
    skirt(m, [V["p"], V["q"]], 31, GREY)
    skirt(m, [(34, 20.2, TOP), (34, 15.4, 31)], DECK, GREY)
    m.box(42.5, -8, 31.08, 9.5, 5.4, 1.35, metal("656c70"), top=SLATE, bottom=False)

    # South court sunk behind the folded roof.
    m.cap(flat(["r", "w", "v", "u", "t", "s"]), DECK+.4, STONE)
    skirt(m, [V[k] for k in ("r", "s", "t", "u", "v", "w", "r")], DECK+.4, GLASS)
    m.cap([(-15, -33), (-8.6, -43.5), (-4.4, -43.7), (-4.4, -23.5)], DECK+.5, SEDUM)
    m.cap([(12.5, -31.5), (22.8, -39.4), (14, -44.4)], DECK+.5, SEDUM)
    m.prism([(-3.6, -43.5), (8, -44), (8, -29), (-3.6, -23.8)], DECK+.4, 30.2,
            GLASS, SLATE, roof=[(-2.6, -42), (7, -42.6), (7, -30.4), (-2.6, -26)])
    if m.detail:
        for y in (-39.5, -35.5, -31.5):
            m.beam((-2.7, y, 30.22), (7.1, y, 30.22), .09, STEEL, 4)

    # Long glazed plant screens. The Cheapside red wraps up over them.
    rows = ((25.2, 30.7), (31.3, 36.0), (36.6, 41.3))
    for y0, y1 in rows:
        for x0, x1, tint in ((-30.5 if y0 > 30 else -29.5, -3, SLATE), (-2.4, 6.4, SLATE),
                             (7, 33.4, WINE), (34, 49.4, SLATE)):
            west = max(x0, -32-(y0-23.6)*.42+1.3) if x0 < -20 else x0
            m.quad((west, y0, 33.42), (x1, y0, 33.42), (x1, y1, 33.42),
                   (west-(y1-y0)*.42 if x0 < -20 else x0, y1, 33.42), tint)
    m.box(12, 21.9, 33.15, 72, 1.5, .28, metal("aaa395"), bottom=False)
    for x, y, w in ((-20, 33.8, 5.5), (1.8, 38.8, 4), (17, 33.6, 4.5), (24.5, 28, 5), (42, 33.8, 6)):
        m.box(x, y, 33.4, w, 2.3, .38, metal("c2c3c0"), top=metal("696d6f"), bottom=False)
    for i in range(14):
        y = 38.2-6.25*i
        right = 69.7
        left = 52.5 if y > -39 else 50+(-41-y)*1.42+3
        if left < right-2:
            m.quad((left, y-2.35, 33.42), (right, y-2.35, 33.42), (right, y+2.35, 33.42),
                   (left, y+2.35, 33.42), SLATE)
            if m.detail:
                m.box((left+right)/2, y+3.12, 33.2, right-left, .3, .42, STEEL, bottom=False)
    if m.detail:
        for x in range(-27, 50, 4):
            m.box(x, 33.3, 33.4, .12, 16, .16, STEEL, bottom=False)
        for i in range(28):
            x = -37+i*3.9
            m.box(x, 41.9, 33.55, .14, .14, .4, STEEL, bottom=False)
        m.beam((-39, 41.9, 33.92), (70, 41.9, 33.92), .06, STEEL, 4)

    cloud(m, -56, 6.4, 2.6, 1.7, -.65)
    cloud(m, -26.5, 16.2, 3.4, .8, -.42)
    cloud(m, -17.5, -52.2, 2.1, 1.3, .3)
    cloud(m, 11, -16.6, 5.4, 1.0, -.62)
    # Red coating fades down the terrace slope, close to the central lifts.
    for x0, x1, tint in ((3, 9, mix(TAUPE, RED, .4)), (9, 32.5, metal("b03a50"))):
        def low(x): return 10.8+(x+19)*4.6/53+.35
        def high(x): return 16.6+(x+18)*3.6/52-.35
        ring = [(x0, low(x0)), (x1, low(x1)), (x1, high(x1)), (x0, high(x0))]
        m.quad(*[(x, y, height(x, y)+.12) for x, y in ring], tint)
    terrace_life(m)


def terrace_life(m):
    for x, y in ((24.5, 10.5), (28.7, 10.7), (24.8, 6.3), (29, 6.5)):
        if m.detail:
            m.column(x, y, DECK, .06, 2.4, STEEL, 5, cap=False)
        m.column(x, y, DECK+2.35, 1.85, .8, washed("eee8dc"), 8 if m.detail else 4, 0)
    for x, y, a in ((-7, 5.5, .1), (2, 6.5, .1), (11, 7.5, .1), (-33, 13.4, -.4)):
        m.box(x, y, DECK, 4.2, 1.0, .5, metal("6e6961"), a, top=leaf("687747"), bottom=False)
    m.light(20, 8, DECK+1.2, 9, "ffcf96")
    m.light(-24, 9.5, DECK+1, 6, "ffcf96")
    if m.detail:
        path = [(5.5, -3.9), (21.5, 1.2), (22.9, -3.2), (7.4, -8.6)]
        for a, b in zip(path, path[1:]):
            m.quad((*a, DECK), (*b, DECK), (*b, DECK+1.2), (*a, DECK+1.2), RAIL)
            m.beam((*a, DECK+1.2), (*b, DECK+1.2), .05, STEEL, 4)


def cut(m):
    """Open passage on the cathedral axis, ending at the panoramic lifts."""
    m.cap([(-49.5, -10.6), (-37, -27), (-29, -24), (8, -9.4), (23.8, -3.5), (22, 2),
           (5, -3), (-31.6, -10.7)], .07, PAVE)
    ux, uy = .952, .304
    a = .309
    cx, cy = 17.7, -2.45
    for s in (-1.55, 1.55):
        x, y = cx+s*ux, cy+s*uy
        m.box(x, y, .1, 2.5, 2.5, 31.6, clear_glass("9fb9c2"), a, top=BLACK, bottom=False)
        z = 9.5 if s < 0 else 20.5
        m.box(x, y, z, 1.9, 1.9, 2.6, curved_glass("8ba0a8"), a, bottom=True)
        m.box(x, y, z+2.6, 2.0, 2.0, .16, warm("ffdca8"), a)
        for du, dv in ((-1.25, -1.25), (1.25, -1.25), (1.25, 1.25), (-1.25, 1.25)):
            px, py = x+du*ux-dv*uy, y+du*uy+dv*ux
            m.box(px, py, .1, .17, .17, 31.8, STEEL, a, bottom=False)
        if m.detail:
            for k in range(1, 8):
                m.box(x, y, 4*k, 2.62, 2.62, .16, STEEL, a, top=False, bottom=False)
    m.box(cx, cy, 31.7, 6.2, 3.1, .5, BLACK, a)
    # Galleries join the lift lobby at each upper floor.
    for z in (5.6, 11.2, 15.3, 19.4, 23.4, DECK-.3):
        m.box(21.3, -1.2, z, 2.2, 3.7, .3, GREY, a)
    # Glass lantern above the escalators at the New Change entrance.
    m.box(-34, -18, .1, 7.2, 3, 1.15, RAIL, .33, top=BLACK, bottom=False)
    if m.detail:
        m.box(-34, -18, 1.25, 7.3, 3.1, .1, STEEL, .33, top=RAIL, bottom=False)
    for x, y in ((-38, -17), (-18, -14), (1, -7)):
        m.light(x, y, 3, 9, "ffd6a4")


def build(m):
    ring = [p[:2] for p in OUTLINE]
    feet = inset(ring, .85)
    for i, ((a, b), (fa, fb)) in enumerate(zip(edges(OUTLINE), edges(feet))):
        facade(m, i, Face(m, fa, fb, a, b))
    roof(m)
    cut(m)
