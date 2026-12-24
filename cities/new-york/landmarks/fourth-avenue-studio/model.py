"""Fourth Avenue Studio, 1875. Local west faces Park Avenue South, north East 25th."""
from math import cos, pi, sin
from art import brick, curtain, glass, metal, standing_seam, window

E, N = 9.84, 7.34           # half the surveyed plan
SITE = [(-E, -N), (E-.05, -N), (E-.05, N), (-E, N)]
PLACE = dict(name="Fourth Avenue Studio", at=[-73.9852654, 40.7412405], angle=-28.7,
             group="building", view=[-1, 0, 8, 19.85, 46, 163], detail=60,
             anchor=[0, 0, 18.3], replace=[[(-9.3, -6.8), (9.3, -6.8), (9.3, 6.8), (-9.3, 6.8)]])

TOP = 16.18                 # surveyed roof, 53.08 ft
RED = brick("ad5a44")
ARCH = brick("9b4330")
SAND = "c3a37d"
SILL = "8f7d69"
CORNICE = "a2967f"
SOOT = "4a443d"
SASH = metal("2b2d30")
DARK = [glass(c) for c in ("4c5b64", "3d4a53", "5b6a70", "46525a")]
ROOM = window("8b949a")
PALE = metal("dcdcd6")
GRANITE = "4d5250"
SHOP = glass("3b4a55")
DECK = "b9b5aa"
STEEL = metal("b7bbba")

# Sill and head of the three brick storeys. The top floor has flat heads.
FLOORS = [(4.95, 7.55), (8.65, 11.3), (12.55, 14.95)]
# Distance from the street corner, width.
WEST = [(1.55, 1.2), (4.5, 1.2), (7.0, 1.02), (8.5, 1.02), (10.95, 1.15), (13.3, 1.1)]
NORTH = [[(1.45, 1.05), (4.2, 1.75), (7.1, 1.05), (10.3, 1.75), (14.6, 1.0), (17.6, 1.0)],
         [(1.45, 1.05), (4.2, 1.75), (7.1, 1.05), (10.3, 1.75), (15.9, 1.75)],
         [(1.45, 1.05), (4.2, 1.05), (7.1, 1.05), (10.3, 1.05), (14.4, 1.0), (17.6, 1.0)]]
OCCUPIED = {("w", 0, 1), ("w", 0, 4), ("w", 1, 3), ("w", 2, 0), ("w", 2, 4),
            ("n", 0, 1), ("n", 1, 3), ("n", 1, 0), ("n", 2, 2), ("n", 2, 4)}


def rise(width, arched):
    return width*.2 if arched else 0


def pane(w, s, z, width, top, arched, tint, out):
    """A panel with an optional segmental head, crown at top."""
    m, r = w.model, rise(width, arched)
    w.panel(s, z, width, top-r-z, tint, out)
    if arched:
        n = 6 if m.detail else 3
        curve = [(s+width/2*cos(pi*i/n), top-r+r*sin(pi*i/n)) for i in range(n+1)]
        for (a, b), (c, d) in zip(curve[1:-1], curve[2:]):
            m.tri(w.pt(*curve[0], out), w.pt(a, b, out), w.pt(c, d, out), tint)


def voussoirs(w, s, width, top):
    """The darker rubbed-brick arch around each segmental head."""
    m, r, n = w.model, rise(width, True), 6
    ring = []
    for i in range(n+1):
        c, q = cos(pi*i/n), sin(pi*i/n)
        ring.append(((s+width/2*c, top-r+r*q), (s+(width/2+.2)*c, top-r+.04+(r+.34)*q)))
    for (a, b), (c, d) in zip(ring, ring[1:]):
        m.quad(w.pt(*a, .055), w.pt(*b, .055), w.pt(*d, .055), w.pt(*c, .055), ARCH)


def opening(w, s, width, low, top, arched, lit, studio=False):
    m = w.model
    if m.detail:
        if arched:
            voussoirs(w, s, width, top)
        pane(w, s, low, width, top, arched, SASH, .075)
        pane(w, s, low+.1, width-.2, top-.1, arched, ROOM if lit else DARK[int(s*7+low*3) % 4], .105)
        w.box(s, low+(top-low)*.5, width-.12, .08, .1, SASH, .12)
        w.box(s, low-.15, width+.34, .2, .15, SILL, .1)
        if studio:
            w.panel(s, low+.1, .1, top-low-.2, SASH, .135)
            w.box(s, top, width+.5, .34, .2, SILL, .16)
    else:
        pane(w, s, low, width, top, arched, ROOM if lit else DARK[1], .09)


def storeys(m, w, key, bays, at):
    """at(u) turns distance from the corner into distance along the wall."""
    mid = w.length/2
    # Continuous sandstone courses run behind the windows.
    for low, top in FLOORS[:2]:
        w.panel(mid, low+.5, w.length, .34, SAND, .035)
        w.panel(mid, top-.72, w.length, .52, SAND, .035)
    for z in (4.6, 8.42, 12.32):
        w.panel(mid, z, w.length, .2, SAND, .045)
    w.panel(mid, 14.95, w.length, .32, SAND, .035)
    for floor, (low, top) in enumerate(FLOORS):
        for i, (u, width) in enumerate(bays[floor]):
            studio = key == "n" and floor < 2 and i in (1, 3)
            opening(w, at(u), width, low-(.2 if studio else 0), top+(.22 if studio else 0),
                    floor < 2 and not studio, (key, floor, i) in OCCUPIED, studio)


def cornice(m):
    # An L-shaped projection shared by the two street fronts.
    def band(out, z, top, tint):
        ring = [(-E-out, -N), (-E+.12, -N), (-E+.12, N-.12), (E-.05, N-.12), (E-.05, N+out), (-E-out, N+out)]
        m.prism(ring, z, top, tint, bottom=out > .3)
    band(.12, 15.27, 15.78, CORNICE)
    band(.62, 15.78, TOP-.12, CORNICE)
    band(.72, TOP-.12, TOP, "6d6557")
    if m.detail:
        for i in range(25):
            m.box(-E-.33, -N+.3+i*(2*N+.02)/25, 15.47, .44, .23, .31, CORNICE, top=False)
        for i in range(33):
            m.box(-E+.05+i*(2*E-.35)/32, N+.33, 15.47, .23, .44, .31, CORNICE, top=False)


def storefront(m, west, north):
    """The remodelled ground floor, with plain unlettered sign fields."""
    # Park Avenue South: s runs from the 25th Street corner.
    west.box(4.95, 3.4, 9.9, .3, 1.15, PALE, .15)
    west.box(12.3, 3.4, 4.8, .3, 1.15, "ebe9e2", .15)
    west.panel(4.95, 0, 9.9, 3.4, SASH, .04)
    west.panel(12.3, 0, 4.8, 3.4, "dedbd2", .04)
    for i, (s, width) in enumerate(((2.05, 1.95), (4.65, 1.6), (6.6, 1.6), (8.7, 1.6))):
        west.panel(s, .3 if i else .05, width, 2.95 if i else 3.2, curtain("5f7078") if i in (0, 2) else SHOP, .08)
    for i, s in enumerate((11.0, 12.5, 13.9)):
        west.panel(s, .3, 1.15, 2.85, ROOM if i == 1 else SHOP, .08)
    for s, width in ((.45, .9), (3.45, .55), (5.65, .3), (7.65, .3), (9.7, .4)):
        west.box(s, 0, width, .26, 3.4, GRANITE, .13)
    L = north.length
    # East 25th Street: the sign wraps the corner, then plain brick resumes.
    north.box(L-3.2, 3.4, 6.4, .3, 1.15, PALE, .15)
    north.box(L-.4, 0, .8, .26, 3.4, GRANITE, .13)
    north.panel(L-1.85, .75, 1.75, 2.55, SHOP, .08)
    north.panel(L-4.6, 1.2, .95, 1.95, SHOP, .08)
    # A stone portal marks the former studio entrance.
    north.box(L-10.9, 0, 3.0, .16, 3.95, SAND, .08)
    pane(north, L-10.9, .05, 2.05, 3.3, True, SASH, .2)
    north.panel(L-10.45, .2, .8, 2.3, ROOM, .23)
    for u in (8.0, 14.3, 17.2):
        north.panel(L-u, 1.15, .95, 2.0, SHOP, .08)
        if m.detail:
            north.box(L-u, 1.0, 1.25, .18, .15, SAND, .09)
            north.panel(L-u, 3.45, .8, .5, SASH, .06)
    if m.detail:
        # Blank rounded awnings over the corner tenant.
        for w, s, width in ((west, 5.1, 8.8), (north, L-3.4, 5.4)):
            curve = [(.31+.42*sin(pi*i/6), 3.55+.43*(1-cos(pi*i/6))) for i in range(7)]
            for (a, z), (b, top) in zip(curve, curve[1:]):
                m.quad(w.pt(s-width/2, z, a), w.pt(s+width/2, z, a),
                       w.pt(s+width/2, top, b), w.pt(s-width/2, top, b), metal("48718f"))
            for q, order in ((s-width/2, 1), (s+width/2, -1)):
                for p, r in zip(curve[1:], curve[2:]):
                    tri = [w.pt(q, z, a) for a, z in (curve[0], p, r)][::order]
                    m.tri(*tri, PALE)
        west.panel(2.05, .05, .08, 3.1, SASH, .11)
        west.panel(2.05, 2.35, 1.95, .1, SASH, .11)
        m.beam((E-.35, N+.1, .1), (E-.35, N+.1, 15.4), .07, SOOT, 5)


def chimney(m, x, y):
    m.box(x, y, 15.9, .95, 1.75, .75, "d3cec2")
    m.box(x, y, 16.65, .8, 1.55, 1.35, RED, top=False)
    m.box(x, y, 18.0, .98, 1.72, .22, ARCH)
    if m.detail:
        for dy in (-.5, -.17, .17, .5):
            for side in (-1, 1):
                m.box(x+side*.405, y+dy, 17.3, .03, .17, .6, SOOT, top=False, bottom=False)


def skylight(m, x):
    """Sloped studio glazing that opens to the north light."""
    lo, hi, front, back = 16.12, 17.35, N-.4, N-3.3
    a, b = x-1.35, x+1.35
    glazing = glass("8fa3aa")
    m.quad((b, front, lo), (a, front, lo), (a, back, hi), (b, back, hi), glazing)
    m.quad((a, back, 15.98), (b, back, 15.98), (b, back, hi), (a, back, hi), STEEL)
    m.quad((b, front, 15.98), (a, front, 15.98), (a, front, lo), (b, front, lo), STEEL)
    m.quad((a, front, 15.98), (a, back, 15.98), (a, back, hi), (a, front, lo), STEEL)
    m.quad((b, back, 15.98), (b, front, 15.98), (b, front, lo), (b, back, hi), STEEL)
    if m.detail:
        for i in range(7):
            q = a+.05+i*2.6/6
            m.beam((q, front, lo+.03), (q, back, hi+.03), .045, PALE, 4)


def roof(m):
    m.cap(SITE, 15.98, DECK)
    # Low party-wall copings on the south and east.
    m.box(0, -N+.17, 15.9, 2*E-.1, .3, .28, SILL)
    m.box(E-.2, 0, 15.9, .3, 2*N-.8, .28, SILL)
    for y in (4.35, -3.9):
        chimney(m, -E+1.15, y)
    for x in (-4.3, 1.1, 6.6):
        skylight(m, x)
    # Raised hatch and cooling plant, placed by eye from the overhead view.
    m.box(-4.9, -3.7, 15.95, 3.0, 3.4, .75, STEEL)
    for x, y, w, d, h in ((1.6, -2.6, 2.3, 1.5, 1.35), (4.5, -3.0, 1.5, 1.5, 1.1), (6.9, -4.9, 1.8, 1.3, 1.25)):
        m.box(x, y, 16.12, w, d, h, STEEL)
        if m.detail:
            m.box(x, y, 15.98, w-.3, d-.3, .14, SOOT, top=False, bottom=False)
            m.column(x, y, 16.12+h, .48, .07, SOOT, 12)
            m.box(x, y+d/2+.012, 16.32, w-.3, .024, h-.4, SOOT)
    if m.detail:
        for a, b in (((2.8, -2.6), (3.75, -3)), ((5.25, -3.2), (6.4, -4.25))):
            m.beam((*a, 16.3), (*b, 16.3), .1, STEEL, 5)
        # Corner guard rail beside the skylights and chimneys.
        path = [(-E+2.2, -5.9), (-E+2.2, N-.75), (-6.1, N-.75)]
        for z in (16.55, 17.0):
            m.rail([(*p, z) for p in path], .022, SOOT, 3)
        for i in range(8):
            m.beam((-E+2.2, -5.9+i*12.49/7, 15.98), (-E+2.2, -5.9+i*12.49/7, 17.0), .022, SOOT, 3)
        m.beam((-6.1, N-.75, 15.98), (-6.1, N-.75, 17.0), .022, SOOT, 3)


def build(m):
    m.prism(SITE, -.6, 15.98, RED, cap=False)
    _, _, north, west = m.walls(SITE)
    storeys(m, west, "w", [WEST]*3, lambda u: u)
    storeys(m, north, "n", NORTH, lambda u: north.length-u)
    cornice(m)
    storefront(m, west, north)
    roof(m)
