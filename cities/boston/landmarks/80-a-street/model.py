"""80 A Street, also 50-52 Athens Street. Loft condominiums in two joined wings.

+X runs along Athens Street toward A Street, +Y northeast along A Street.
Heights are metres above the local lidar grade. Facade divisions are by eye.
"""
from art import ashlar, brick, edges, glass, metal, warm, window

PLACE = dict(name="80 A Street", at=[-71.0551954, 42.3424736], angle=-41.2,
             group="building", view=[6, 1, 7, 19.45, 60, -16], detail=60,
             anchor=[12, 1, 18],
             replace=[[0, 0, 3, 3]],
             buildingCut=[[13.05, 2.95, 16.5, 20.9]])

SLATE = "737c7c"
LAP = "616a6b"
WHITE = "e9ebe7"
JOINT = "c6cbc9"
BLOCK = ashlar("cdbd9c")
CMU = "c9beaa"
WOOD = "a96f42"
ROOF = "59605f"
DECK = "8d7a69"
STEEL = metal("a9b1b3")
RUST = metal("6d5546")
DARK = "3b4143"
PANE = glass("5f7c88")
DOOR = "c9552d"

X0, X1, XN = -9.35, 20.85, 8.9       # west end, A Street, north return
Y0, Y1, YR = -7.05, 13.35, 5.8       # Athens Street, north end, rear wall
BASE, DECKZ, CAP = 3.6, 12.4, 13.5   # block, terrace, siding top


class Face:
    """An outside plane read left to right. along(s) is a real local coordinate."""
    def __init__(self, m, side, at):
        self.m, self.side, self.at = m, side, at

    def pt(self, s, z, out):
        return {"s": (s, self.at-out, z), "e": (self.at+out, s, z),
                "n": (s, self.at+out, z), "w": (self.at-out, s, z)}[self.side]

    def panel(self, a, b, z, top, paint, out=.04):
        if self.side in "nw":
            a, b = b, a
        self.m.quad(self.pt(a, z, out), self.pt(b, z, out),
                    self.pt(b, top, out), self.pt(a, top, out), paint)

    def box(self, a, b, z, top, inner, outer, paint):
        p, q = self.pt(a, z, inner), self.pt(b, z, outer)
        self.m.box((p[0]+q[0])/2, (p[1]+q[1])/2, z,
                   abs(p[0]-q[0]), abs(p[1]-q[1]), top-z, paint)

    def window(self, a, b, z, top, light=None, rail=0, cols=1):
        m = self.m
        paint = PANE if not light else (warm if light == 1 else window)("66818b")
        if m.detail:
            self.panel(a-.11, b+.11, z-.11, top+.11, WHITE, .045)
        self.panel(a, b, z, top, paint, .085)
        if m.detail:
            for t in ([z+rail] if rail else []):
                self.panel(a, b, t-.04, t+.04, WHITE, .11)
            for i in range(1, cols):
                x = a+(b-a)*i/cols
                self.panel(x-.05, x+.05, z, top, WHITE, .115)

    def laps(self, spans, z, top):
        if self.m.detail:
            for a, b in spans:
                for i in range(1, int((top-z)/.62)):
                    self.panel(a, b, z+i*.62, z+i*.62+.045, LAP, .03)

    def shade(self, a, b, z):
        """Slatted metal sunshade. Lidar puts all of them close to 8 m."""
        if self.m.detail:
            for k in range(5):
                self.box(a, b, z, z+.09, .1+k*.2, .2+k*.2, RUST)
            for x in (a, b-.08):
                self.box(x, x+.08, z-.1, z, .04, .98, RUST)
        else:
            self.box(a, b, z-.02, z+.09, 0, .98, RUST)

    def tall(self, a, b, lights):
        """Two columns of stacked living-room glazing."""
        mid = a+(b-a)*.38
        if self.m.detail:
            self.panel(a-.12, b+.12, 4.05, 7.87, WHITE, .045)
        for i, (p, q) in enumerate(((a, mid-.05), (mid+.05, b))):
            for j, (z, top) in enumerate(((4.17, 4.95), (5.07, 6.4), (6.52, 7.75))):
                lamp = lights if (i, j) in ((1, 1), (1, 2)) else None
                self.panel(p, q, z, top, warm("66818b") if lamp else PANE, .085)


def footprint():
    """Main footprint with the three recessed entrance bays. Paint per edge."""
    return [
        ((X0, Y0), SLATE), ((-4.2, Y0), WHITE), ((-4.2, -6.5), WHITE), ((-1.5, -6.5), WHITE),
        ((-1.5, Y0), SLATE), ((8.6, Y0), WHITE), ((8.6, -6.4), WHITE), ((10.25, -6.4), WHITE),
        ((10.25, Y0), SLATE), ((X1, Y0), SLATE), ((X1, 5.6), WHITE), ((20.35, 5.6), WHITE),
        ((20.35, 8.25), WHITE), ((X1, 8.25), SLATE), ((X1, Y1), CMU), ((XN, Y1), SLATE),
        ((XN, 9.2), SLATE), ((10.25, 9.2), SLATE), ((10.25, YR), SLATE), ((X0, YR), CMU)]


def band(m, items, z, top, paint=None):
    pts = [p for p, _ in items]
    for ((a, b), (_, tint)) in zip(edges(pts), items):
        m.quad((*a, z), (*b, z), (*b, top), (*a, top), paint or tint)


def overhang(m, side, a, b, inner, outer, low, high):
    """The roof runs out over a terrace. Timber soffit, thin pale edge.
    The wedge is deepest at the glass and thins toward the street.
    """
    def p(s, d, z):
        return (d, s, z) if side == "e" else (s, d, z)
    under, lip = low-.85, high-.27
    m.quad(p(a, inner, low), p(a, outer, high), p(b, outer, high), p(b, inner, low), ROOF) \
        if side == "e" else \
        m.quad(p(a, outer, high), p(b, outer, high), p(b, inner, low), p(a, inner, low), ROOF)
    m.quad(p(a, inner, under), p(b, inner, under), p(b, outer, lip), p(a, outer, lip), WOOD)
    m.quad(p(a, outer, lip), p(b, outer, lip), p(b, outer, high), p(a, outer, high), WHITE)
    m.quad(p(a, inner, under), p(a, outer, lip), p(a, outer, high), p(a, inner, low), WHITE)
    m.quad(p(b, outer, lip), p(b, inner, under), p(b, inner, low), p(b, outer, high), WHITE)


def massing(m):
    main = footprint()
    pts = [p for p, _ in main]
    band(m, main, -.7, BASE, BLOCK)
    band(m, main, BASE, DECKZ)
    m.cap(pts, DECKZ, DECK)

    # Athens Street wing: glass line at -4.5, ridge at 1.8, two rear slopes.
    z0, z1, zl, zr = 15.2, 16.05, 15.2, 15.98
    ys, yp, step, xe = -4.5, 1.8, -3.0, 9.8
    d = DECKZ
    m.quad((X0, ys, d), (xe, ys, d), (xe, ys, z0), (X0, ys, z0), WHITE)
    m.quad((xe, ys, d), (xe, yp, d), (xe, yp, z1), (xe, ys, z0), WHITE)
    m.quad((xe, yp, d), (xe, YR, d), (xe, YR, zr), (xe, yp, z1), WHITE)
    m.quad((xe, YR, d), (step, YR, d), (step, YR, zr), (xe, YR, zr), SLATE)
    m.quad((step, YR, d), (X0, YR, d), (X0, YR, zl), (step, YR, zl), SLATE)
    m.quad((X0, YR, d), (X0, yp, d), (X0, yp, z1), (X0, YR, zl), CMU)
    m.quad((X0, yp, d), (X0, ys, d), (X0, ys, z0), (X0, yp, z1), CMU)
    m.quad((X0, ys, z0), (xe, ys, z0), (xe, yp, z1), (X0, yp, z1), ROOF)
    m.quad((step, yp, z1), (xe, yp, z1), (xe, YR, zr), (step, YR, zr), ROOF)
    m.quad((X0, yp, z1), (step, yp, z1), (step, YR, zl), (X0, YR, zl), ROOF)
    m.tri((step, yp, z1), (step, YR, zr), (step, YR, zl), WHITE)

    # A Street wing: the roof climbs gently to the street.
    xw, xm, xf = 10.25, 14, 19.2
    a, b, c, n = 15.4, 15.82, 15.93, 15.2
    m.quad((xf, Y0, d), (xf, Y1, d), (xf, Y1, c), (xf, Y0, c), WHITE)
    for p, q, zp, zq in ((xw, xm, a, b), (xm, xf, b, c)):
        m.quad((p, Y0, d), (q, Y0, d), (q, Y0, CAP), (p, Y0, CAP), SLATE)
        m.quad((p, Y0, CAP), (q, Y0, CAP), (q, Y0, zq), (p, Y0, zp), WHITE)
        m.quad((q, Y1, d), (p, Y1, d), (p, Y1, zp), (q, Y1, zq), CMU)
        m.quad((p, Y0, zp), (q, Y0, zq), (q, Y1, zq), (p, Y1, zp), ROOF)
    m.quad((xw, 9.2, d), (xw, Y0, d), (xw, Y0, a), (xw, 9.2, a), WHITE)
    m.quad((XN, 9.2, d), (xw, 9.2, d), (xw, 9.2, a), (XN, 9.2, n), SLATE)
    m.quad((XN, Y1, d), (XN, 9.2, d), (XN, 9.2, n), (XN, Y1, n), SLATE)
    m.quad((xw, Y1, d), (XN, Y1, d), (XN, Y1, n), (xw, Y1, a), CMU)
    m.quad((XN, 9.2, n), (xw, 9.2, a), (xw, Y1, a), (XN, Y1, n), ROOF)

    # Five tilted roof projections shelter parts of the terraces.
    for p, q in ((Y0, -2.1), (0, 4.6), (9.4, Y1)):
        overhang(m, "e", p, q, xf, 20.95, c, 16.02)
    for p, q in ((-5.3, .2), (6.8, xe)):
        overhang(m, "s", p, q, ys, -5.75, z0, 15.25)

    # Terrace fronts. The entrance bays have open rails at the same height.
    w = .2
    for p, q in ((X0, -4.2), (-1.5, 8.6)):
        m.box((p+q)/2, Y0+w/2, DECKZ, q-p, w, CAP-DECKZ, SLATE, top=WHITE, bottom=False)
    m.box(X0+w/2, (Y0+w+ys)/2, DECKZ, w, ys-Y0-w, CAP-DECKZ, CMU, top=WHITE, bottom=False)
    for p, q in ((Y0, 5.6), (8.25, Y1)):
        m.box(X1-w/2, (p+q)/2, DECKZ, w, q-p, CAP-DECKZ, SLATE, top=WHITE, bottom=False)
    m.box((xf+X1-w)/2, Y0+w/2, DECKZ, X1-w-xf, w, CAP-DECKZ, SLATE, top=WHITE, bottom=False)
    m.box((xf+X1-w)/2, Y1-w/2, DECKZ, X1-w-xf, w, CAP-DECKZ, CMU, top=WHITE, bottom=False)

    # Rear ledges and the separate low stair volume from the survey.
    m.box((X0+10.25)/2, 6.45, -.7, 10.25-X0, 1.3, 9.7, SLATE, top=ROOF, bottom=False)
    m.box((X0+4.7)/2, 7.75, -.7, 4.7-X0, 1.3, 3.72, BLOCK, top=ROOF, bottom=False)
    r = [(5.25, 7.1), (8.9, 7.1), (8.9, 10.8), (5.25, 10.8)]
    h = (11.1, 11.9, 11.9, 11.1)
    for i in range(4):
        j = (i+1) % 4
        m.quad((*r[i], -.7), (*r[j], -.7), (*r[j], h[j]), (*r[i], h[i]), CMU)
    m.quad(*[(*r[i], h[i]) for i in range(4)], ROOF)


def athens(m):
    f = Face(m, "s", Y0)
    f.laps(((X0, -4.2), (-1.5, 8.6), (10.25, X1)), BASE, 13.2)
    for a, b, on in ((-6.1, -4.55, 0), (1.25, 2.75, 1), (7.0, 8.4, 0)):
        f.tall(a, b, on)
        f.shade(a-.15, b+.1, 7.95)
    # Living rooms and bedrooms.
    for a, b, light in ((-8.7, -7.8, 0), (-.7, .1, 0), (5.3, 6.1, 2)):
        f.window(a, b, 4.4, 6.9, light, .65)
    for a, b, light in ((-8.6, -7.7, 1), (-6.1, -5.2, 0), (-.8, .1, 0), (1.7, 2.6, 0),
                        (4.4, 5.2, 0), (5.7, 6.5, 0), (7.1, 7.9, 1)):
        f.window(a, b, 9.35, 11.8, light, .65)
    # The south end of the A Street wing.
    for x, bottom, top, light in ((12.9, 4.9, 5.8, 0), (15.6, 5.0, 5.9, 0), (12.9, 7.4, 8.3, 2),
                                  (15.6, 7.7, 8.6, 0), (12.9, 9.9, 10.8, 0), (15.6, 10.2, 11.1, 0)):
        f.window(x-.42, x+.42, bottom, top, light)
    f.window(18.0, 18.9, 9.35, 11.8, 0, .65)
    f.window(12.8, 13.6, 13.8, 15.0, 1)
    f.window(16.4, 17.0, 14.1, 15.0, 0)
    # Corner bay continues around to A Street.
    f.tall(18.95, X1-.12, 1)
    f.shade(18.7, X1, 7.95)
    # White entrance bays, canopies, doors and openings in the block base.
    for a, b, y, top, door in ((-4.2, -1.5, .55, 3.58, -3.1), (8.6, 10.25, .65, 4.14, 9.4)):
        g = Face(m, "s", Y0+y)
        g.panel(a+.1, b-.1, -.2, 2.95, DARK, .03)
        g.panel(door-.5, door+.5, -.1, 2.35, warm("a67f52"), .06)
        f.box(a, b+.6, top-.2, top, -y+.02, .95, STEEL)
        g.window(door+.05, door+.65, 7.1, 7.9, 0)
        g.window(door-.4, door+.2, 10.2, 11.0, 0)
        if m.detail:
            for z in (5.4, 7.4, 9.4, 11.4):
                g.panel(a, b, z, z+.05, JOINT, .02)
            g.panel((a+b)/2+.15, (a+b)/2+.2, 4.2, DECKZ, JOINT, .024)
    f.panel(3.9, 6.6, .05, 2.6, WHITE)
    for a, b in ((-8.2, -6.8), (1.0, 2.4), (13.9, 16.4)):
        f.panel(a, b, .6, 2.6, "8b8778")
        if m.detail:
            for i in range(6):
                f.panel(a+.05, b-.05, .75+i*.31, .87+i*.31, "68675e", .06)
    f.box(3.45, 3.57, .3, 13.3, 0, .12, STEEL)


def a_street(m):
    f = Face(m, "e", X1)
    f.laps(((Y0, 5.6), (8.25, Y1)), BASE, 13.2)
    for a, b, on in ((Y0+.12, -4.75, 1), (.1, 2.3, 0), (8.6, 10.75, 1)):
        f.tall(a, b, on)
        f.shade(a-.2, b+.2, 8.0)
    for a, b, light in ((-3.2, -2.3, 0), (3.6, 4.5, 2), (11.7, 12.6, 0)):
        f.window(a, b, 4.4, 6.9, light, .65)
    for a, b, light in ((-6.1, -5.2, 0), (-4.65, -3.75, 1), (-3.2, -2.3, 0),
                        (.6, 1.5, 0), (3.2, 4.1, 0), (9.0, 9.9, 0), (11.7, 12.6, 2)):
        f.window(a, b, 9.35, 11.8, light, .65)
    # Garage, service door, orange entrance and the north recess.
    f.panel(.2, 3.0, .35, 3.0, WHITE)
    f.panel(3.2, 4.3, .4, 3.0, "ddd9cf")
    f.panel(10.9, 12.9, .4, 3.15, "a99a7d")
    f.panel(11.8, 12.7, .4, 2.75, "c5b797", .07)
    g = Face(m, "e", 20.35)
    g.panel(5.7, 8.15, .35, 3.5, DARK, .03)
    g.panel(6.1, 7.9, .4, 3.0, DOOR, .06)
    for a in (6.3, 7.15):
        g.panel(a, a+.55, .75, 2.75, warm("b58b59"), .09)
    f.box(5.75, 8.35, 4.18, 4.4, -.48, 1.0, WHITE)
    g.window(5.9, 6.6, 7.0, 7.9, 0)
    g.window(7.1, 7.8, 10.2, 11.1, 0)
    if m.detail:
        for i in range(8):
            f.panel(.3, 2.9, .65+i*.32, .69+i*.32, JOINT, .06)
        for z in (5.4, 7.4, 9.4, 11.4):
            g.panel(5.6, 8.25, z, z+.05, JOINT, .02)
        g.panel(6.85, 6.9, 4.5, DECKZ, JOINT, .024)
        m.beam((20.4, 6.0, 7.0), (21.75, 6.0, 4.4), .025, STEEL, 4)
        m.beam((20.4, 8.1, 7.0), (21.75, 8.1, 4.4), .025, STEEL, 4)
        m.light(21.3, 7.0, 3.9, 3.2, "ffca8d")
    for y in (-1.35, 13.0):
        f.box(y-.06, y+.06, .5, 13.3, 0, .12, STEEL)


def upper(m):
    """Set-back terrace glazing and open rails above the entrance bays."""
    f, g = Face(m, "s", -4.5), Face(m, "e", 19.2)
    for a, b, light in ((-8.6, -6.4, 0), (-4.4, -2.2, 1), (1.6, 4.0, 0), (6.0, 8.2, 0)):
        f.window(a, b, 12.55, 14.3, light, 0, 2)
    for a, b, light in ((-6.2, -3.8, 0), (-1.0, 1.4, 0), (2.8, 5.2, 1), (9.8, 12.2, 0)):
        g.window(a, b, 12.55, 14.7, light, 0, 2)
    for face, a, b in ((Face(m, "s", -6.5), -4.2, -1.5), (Face(m, "s", -6.4), 8.6, 10.25),
                       (Face(m, "e", 20.35), 5.6, 8.25)):
        face.box(a, b, 13.4, 13.47, -.08, 0, STEEL)
        if m.detail:
            for z in (12.7, 12.95, 13.18):
                face.box(a, b, z, z+.03, -.05, -.02, STEEL)
            for i in range(4):
                x = a+.04+(b-a-.08)*i/3
                face.box(x-.03, x+.03, 12.4, 13.4, -.07, -.01, STEEL)


def rear(m):
    # No street photograph shows these sides. Openings are restrained estimates.
    f = Face(m, "n", YR)
    for i, x in enumerate((-7.6, -5.0, -1.4, 1.2, 3.8, 6.6)):
        f.window(x-.5, x+.5, 9.6, 11.6, 1 if i == 3 else 0, .5)
        f.window(x-.5, x+.5, 12.9, 14.5, 2 if i == 1 else 0, .5)
    g = Face(m, "n", 7.1)
    for i, x in enumerate((-7.6, -5.0, -1.4, 1.2, 3.8)):
        g.window(x-.5, x+.5, 5.4, 7.6, 1 if i == 0 else 0, .5)


def roof(m):
    # Lidar returns locate the two equipment rows, about 0.8 m tall.
    for x in (-.5, .95, 2.5, 4.4, 5.6, 7.3):
        m.box(x, 2.95, 15.95, .82, .78, .93, "c5cac7", top="868e8c", bottom=False)
    for y in (-1, .55, 2.0, 3.6, 5.2, 7.5):
        m.box(12.95, y, 15.55, .78, .82, 1.0, "c5cac7", top="868e8c", bottom=False)
    # Skylights, set by eye. The curb is pale and the glass dark.
    for x, y, w, d, z in ((-3.9, .4, .85, 1.3, 15.75), (-2.8, .4, .85, 1.3, 15.75),
                          (8.4, .45, 1.0, 1.2, 15.75), (15.2, 6.7, 1.3, .85, 15.7),
                          (15.2, 7.8, 1.3, .85, 15.7), (15.1, -.7, 1.2, 1.0, 15.7)):
        m.box(x, y, z, w, d, .36, "d6dad5", top=glass("526a73"), bottom=False)
    m.box(9.4, 9.75, 15, .9, .9, 1.7, brick("a5543f"), top=DARK, bottom=False)
    if m.detail:
        for x, y, z in ((-2.4, 4.2, 15.9), (8.4, 4.2, 15.9), (11.6, 7.7, 15.5), (12.6, -2.6, 15.6)):
            m.column(x, y, z, .24, .6, "e1e4df", 8)
        for x, y, z in ((-7.4, .9, 15.8), (-6.2, .6, 15.8), (-5.1, .5, 15.8), (3.0, .2, 15.7),
                        (4.1, .1, 15.7), (13.4, -4.2, 15.7), (13.6, -5.4, 15.7), (14.4, 11.3, 15.8)):
            m.column(x, y, z, .09, .5, "d6dad5", 6)


def build(m):
    massing(m)
    athens(m)
    a_street(m)
    upper(m)
    rear(m)
    roof(m)
