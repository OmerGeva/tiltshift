"""41-45 Essex Street at Harrison Avenue. A two-storey 1899 corner block, painted
bright blue and violet over dark stone, with a low rear extension."""
from art import ashlar, glass, metal, rectangle, warm, window

PLACE = dict(name="41 Essex Street", group="detail",
             at=[-71.061557, 42.3523606], angle=8.24,
             view=[.6, -.6, 3.6, 20.65, 41, -154], replace=[[0, -.6, 8, 8]], detail=60)

# Survey outline, squared to the street. Walls run counterclockwise from the southwest.
W, E, S, N, NX, NY = -6.65, 7.94, -7.11, 5.83, 2.20, -2.98
PLAN = [(W, S), (NX, S), (NX, NY), (E, NY), (E, N), (W, N)]
T = .28
INNER = [(W+T, S+T), (NX-T, S+T), (NX-T, NY+T), (E-T, NY+T), (E-T, N-T), (W+T, N-T)]
ROOF, TOP = 8.75, 9.12
STONE_TOP, SIGN_TOP = 4.2, 5.5

BLUE, VIOLET = "3f9fcb", "5a5478"
STONE = ashlar("414a4a")
RED = "8a4a3e"
BROWN = "554744"
GRAY = ashlar("a5a7a4")
BLACK = "272b30"
FRAME = metal("30343a")
DARK = glass("3c4852")
SHADE = window("8d8674")
DIM = glass("8d8674")
SHOP = warm("4b4a44")
MEMBRANE = "6d7276"
UNIT = "a4a8a4"
DUCT = "868d8c"


def panes(m, w, s, z, width, height, n, tints, out=.05):
    """A glazed opening with a thin dark surround."""
    w.panel(s, z, width, height, FRAME, out)
    step = (width-.10)/n
    for i in range(n):
        w.panel(s-width/2+.05+step*(i+.5), z+.07, step-.08, height-.14,
                tints[i % len(tints)], out+.04)


def belt(w, z, height, depth, tint):
    w.box(w.length/2, z, w.length+2*depth, 2*depth, height, tint)


def upper(m, w, paint, groups):
    # Continuous lintel and sill, with the windows set back between the piers.
    belt(w, 7.62, .17, .15, BROWN)
    belt(w, 5.50, .17, .15, BROWN)
    for s, width, n, tints in groups:
        panes(m, w, s, 5.67, width, 1.95, n, tints)
        if m.detail:
            for side in (-1, 1):
                w.box(s+side*(width/2+.05), 5.67, .10, .18, 1.95, BROWN)


def entrance(m, w, s):
    # Gray stone jambs and a clipped head around a dark recessed door.
    def poly(points, tint, out):
        a = w.pt(*points[0], out)
        for p, q in zip(points[1:], points[2:]):
            m.tri(a, w.pt(*p, out), w.pt(*q, out), tint)
    poly([(s-1.5, -.1), (s+1.5, -.1), (s+1.5, 3.05), (s+.85, 3.78),
          (s-.85, 3.78), (s-1.5, 3.05)], GRAY, .10)
    poly([(s-1.08, .05), (s+1.08, .05), (s+1.08, 2.75), (s+.62, 3.24),
          (s-.62, 3.24), (s-1.08, 2.75)], BLACK, .15)
    for d, tint in ((-.44, SHOP), (.44, DARK)):
        w.panel(s+d, .15, .76, 2.3, tint, .19)
    if m.detail:
        w.box(s, 3.24, .30, .26, .54, RED)
        for side in (-1, 1):
            w.box(s+side*1.29, 1.42, .42, .25, .2, RED)
            w.box(s+side*1.29, 2.35, .14, .34, .28, FRAME)
        w.box(s, -.1, 3.0, .7, .16, "8c8d89")


def condenser(m, x, y, z, w=.46, d=.95, h=.88):
    m.box(x, y, z, w, d, h, UNIT, bottom=False)
    if m.detail:
        m.box(x+w/2+.012, y, z+.18, .02, d*.68, h*.6, "646d72")


def shell(m):
    walls = m.walls(PLAN)
    for i, w in enumerate(walls):
        c = w.length/2
        front = i in (3, 4)
        paint = VIOLET if i in (4, 5) else BLUE
        base = STONE_TOP if front else -.9
        if front:
            w.panel(c, -.9, w.length, STONE_TOP+.9, STONE, 0)
        w.panel(c, base, w.length, TOP-base, paint, 0)
    for a, b, c, d in zip(PLAN, PLAN[1:]+PLAN[:1], INNER, INNER[1:]+INNER[:1]):
        m.quad((*d, ROOF), (*c, ROOF), (*c, TOP), (*d, TOP), MEMBRANE)
        m.quad((*a, TOP), (*b, TOP), (*d, TOP), (*c, TOP), FRAME)
    m.cap(INNER, ROOF, MEMBRANE)
    return walls


def harrison(m, w):
    upper(m, w, BLUE, [(2.36, 2.36, 2, (SHADE, DIM)), (6.52, 2.36, 2, (DIM, DIM))])
    # A plain board stands in for the sign. No lettering or artwork.
    w.box(w.length/2, STONE_TOP+.1, w.length-.06, .16, 1.22, BLACK)
    entrance(m, w, 2.95)
    panes(m, w, 5.72, 1.42, 1.9, 1.65, 2, (DARK, DARK))
    panes(m, w, 7.68, 1.42, 1.46, 1.65, 1, (SHOP,))
    belt(w, STONE_TOP, .1, .06, RED)
    if m.detail:
        for z in (1.18, 3.17):
            w.box(6.63, z, 4.32, .07, .08, RED)
            w.box(.72, z, 1.36, .07, .08, RED)
        w.box(.72, 1.75, 1.0, .16, .92, BLACK)
        for s in (.8, 3.1, 5.4, 7.7):
            w.box(s, 5.36, .1, .5, .07, FRAME)
        m.light(*w.xy(2.95, 1.1), 2.7, 3.6, "e6a45f")


def essex(m, w):
    upper(m, w, VIOLET, [(2.45, 3.05, 2, (DIM, DARK)), (6.95, 3.05, 2, (DARK, SHADE)),
                         (11.45, 3.05, 2, (DARK, DARK))])
    belt(w, STONE_TOP, .1, .06, RED)
    for i, s in enumerate((1.25, 4.45, 7.65, 10.85)):
        panes(m, w, s, 1.42, 1.9, 1.65, 2, (SHOP, DARK) if i in (0, 2) else (DARK, DARK))
    if m.detail:
        # Slim uprights divide the dark stone, and a drain crosses the painted wall.
        for s in (2.85, 6.05, 9.25, 12.45):
            w.box(s, .2, .16, .12, 3.85, "596160")
        w.box(4.7, 4.3, .09, .14, 1.2, FRAME)
        w.box(13.95, .1, .24, .3, 2.9, "713136")
        w.box(13.85, 3.0, .75, .5, .45, "713136")
        for s in (3.6, 7.3, 11.0):
            w.box(s, TOP-.02, .1, .6, .09, FRAME)


def extension(m):
    x, y = (W+NX)/2, S-1.10
    plan = rectangle(x, y, NX-W, 2.20)
    for w in m.walls(plan)[:2] + m.walls(plan)[3:]:
        w.panel(w.length/2, -.9, w.length, 5.25, BLUE, 0)
        w.box(w.length/2, 4.35, w.length, .22, .08, "b9bcb8", -.11)
        w.panel(w.length/2, 4.0, w.length, .35, MEMBRANE, -.22)
    m.cap(plan, 4.0, MEMBRANE)
    for u in (-5.5, -2.2, -.2, 1.25):
        condenser(m, u, y, 4.0, .95, .75, 1.4)


def plant(m):
    # Three packaged units from the city survey, each with ducts running south.
    for x, y, w, d in ((-4.78, -1.39, 2.68, 1.52), (-1.91, -1.76, 1.93, 2.40),
                       (4.01, .95, 2.17, 1.29)):
        m.box(x, y, ROOF, w, d, 1.36, UNIT, bottom=False)
        if m.detail:
            m.box(x, y, ROOF, w+.12, d+.12, .12, DUCT, bottom=False)
            m.column(x-w*.26, y, ROOF+1.36, .36, .09, "596269", 12)
            m.box(x+w*.18, y-d/2-.015, ROOF+.28, w*.42, .03, .75, "8b9390")
    for x, y, length in ((-4.78, -3.75, 3.2), (-1.91, -4.20, 2.5)):
        for side in (-.36, .36):
            m.box(x+side, y, ROOF+.38, .42, length, .42, DUCT)
        m.box(x, y-length/2-.45, ROOF, 1.3, .9, 1.1, DUCT, bottom=False)
    m.box(4.06, -.95, ROOF+.3, .5, 2.5, .42, DUCT)
    for x, y in ((-3.47, 2.22), (-1.79, .87), (-.28, -.05), (.66, -.10), (2.27, 1.69), (2.11, .55)):
        condenser(m, x, y, ROOF)
    m.box(-2.78, 3.84, ROOF, .62, .62, 1.12, "7b655d", bottom=False)
    if m.detail:
        m.column(-4.9, 3.0, ROOF, .42, .10, "a3a9a8", 12)
        for x, y in ((1.1, 2.7), (5.9, 3.9), (.4, -4.8)):
            m.column(x, y, ROOF, .11, .55, DUCT, 7)


def build(m):
    walls = shell(m)
    harrison(m, walls[3])
    essex(m, walls[4])
    extension(m)
    plant(m)
