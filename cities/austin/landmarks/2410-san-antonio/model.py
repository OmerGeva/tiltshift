"""2410 San Antonio Street · painted brick shop building, Austin, Texas."""
from art import brick, glass, metal, warm, rectangle

PLACE = {'name': '2410 San Antonio Street',
 'at': [-97.7425772, 30.2881867],
 'angle': -4.55,
 'group': 'attraction',
 'view': [3, 0, 3.6, 20.05, 56, -78],
 'detail': 67,
 'replace': [[0, 0, 3, 3]],
 'anchor': [2, 0, 11]}

W, D = 22.25, 18.55          # surveyed outline
X, Y = W/2, D/2
WALL = brick("595c63")       # charcoal paint over brick
SILL = "393b40"
FRAME = metal("202226")
PANE = glass("3d4d5a")
LIT = warm("ffd9a0")
CANVAS = "25262a"
CONCRETE = "bdb5a7"
MEMBRANE = "dedfdc"


def deck(y):
    """The membrane falls about 0.7 m from north to south."""
    return 6.98 + .0367*y


def shell(m):
    """Level street parapet, side walls that follow the roof fall."""
    t = .3
    low, high = deck(-Y)+.06, 7.55
    east = 7.65
    west = lambda y: low+(high-low)*(y+Y)/D
    sw, se, ne, nw = (-X, -Y), (X, -Y), (X, Y), (-X, Y)
    z = -1.2
    def face(a, b, ta, tb):
        m.quad((*a, z), (*b, z), (*b, tb), (*a, ta), WALL)
    face(sw, (X-t, -Y), low, low)
    face((X-t, -Y), se, east, east)
    face(se, ne, east, east)
    face(ne, (X-t, Y), east, east)
    face((X-t, Y), nw, high, high)
    face(nw, sw, high, low)
    # Roof membrane and the exposed inner faces of the parapets.
    i, n = X-t, Y-t
    m.quad((-i, -Y, deck(-Y)+.05), (i, -Y, deck(-Y)+.05), (i, n, deck(n)), (-i, n, deck(n)), MEMBRANE)
    m.quad((i, Y, deck(n)-.1), (i, -Y, deck(-Y)-.1), (i, -Y, east), (i, Y, east), SILL)
    m.quad((-i, n, deck(n)), (i, n, deck(n)), (i, n, high), (-i, n, high), MEMBRANE)
    m.quad((-i, -Y, deck(-Y)), (-i, n, deck(n)), (-i, n, west(n)), (-i, -Y, low), MEMBRANE)
    # Copings close the wall tops.
    m.quad((i, -Y, east), (X, -Y, east), (X, Y, east), (i, Y, east), SILL)
    m.quad((-X, n, high), (i, n, high), (i, Y, high), (-X, Y, high), SILL)
    m.quad((-X, -Y, low), (-i, -Y, low), (-i, n, west(n)), (-X, n, west(n)), SILL)


def awning(m, w, a, b):
    """Shed canvas with closed ends and a short straight valance."""
    top, lip, hem, out = 3.5, 2.74, 2.48, 1.55
    p = lambda s, z, o: w.pt(s, z, o)
    m.quad(p(a, lip, out), p(b, lip, out), p(b, top, .04), p(a, top, .04), CANVAS)
    m.quad(p(a, hem, out), p(b, hem, out), p(b, lip, out), p(a, lip, out), "1d1e22")
    for s, flip in ((a, False), (b, True)):
        ring = [p(s, hem, .04), p(s, hem, out), p(s, lip, out), p(s, top, .04)]
        m.quad(*(ring[::-1] if flip else ring), "1d1e22")
    m.quad(p(a, hem+.02, .04), p(b, hem+.02, .04), p(b, hem+.02, out), p(a, hem+.02, out), "1d1e22")


def shopfront(m, w, a, b, cols, lit):
    """Broad steel window divided into small square lights, five rows high."""
    z, h, rows = .55, 2.2, 5
    c, width = (a+b)/2, b-a
    w.panel(c, .02, width+.16, z+h, FRAME, .05)
    w.panel(c, z, width, h, PANE, .08)
    dx, dz = width/cols, h/rows
    for i, j, n in lit:      # a few lights with the shop lamps behind them
        w.panel(a+(i+n/2)*dx, z+j*dz, n*dx, dz, LIT, .10)
    if m.detail:
        for i in range(1, cols):
            w.panel(a+i*dx, z, .045, h, FRAME, .125)
        for j in range(1, rows):
            w.panel(c, z+j*dz, width, .045, FRAME, .125)


def door(m, w, s, z, width, h, lit=False):
    w.panel(s, z, width+.24, h+.14, FRAME, .05)
    w.panel(s, z+.32, width-.16, h-.42, LIT if lit else PANE, .08)
    if m.detail:
        w.panel(s, z+.32, .05, h-.42, FRAME, .11)
        w.panel(s, z+1.12, width-.16, .05, FRAME, .11)


def upper(m, w, s, lit=False, width=.86, z=3.86, h=2.42):
    """Tall upstairs opening. Paired lights over a single lower pane."""
    w.panel(s, z, width+.14, h, FRAME, .04)
    w.panel(s, z+.07, width-.06, h-.14, LIT if lit else PANE, .07)
    if m.detail:
        w.panel(s, z+.74, width, .07, FRAME, .10)
        w.panel(s, z+.78, .055, h-.84, FRAME, .10)
        w.box(s, z-.17, width+.24, .16, .17, SILL, .06)


def rooftop(m):
    """Low rooftop plant at the positions and heights found in the survey."""
    unit, dark = metal("b9bdbd"), "6d7274"
    def box(x, y, w, d, h, tint=unit):
        m.box(x, y, deck(y)-.05, w, d, h+.05, tint, bottom=False)
    box(6.3, -1.55, 1.95, 5.3, .7)
    box(6.0, -1.35, .8, .9, 1.2, dark)
    box(3.8, -2.3, .85, .85, 1.72)
    box(-5.35, -1.0, .9, 1.0, 1.35)
    box(-3.65, -.6, .8, 1.1, 1.0)
    if m.detail:
        box(2.6, -2.35, .55, 1.6, .85, dark)
        box(-.3, -6.55, .6, .5, 1.0)
        for x, y, h in ((-5.2, 4.2, .4), (4.5, 2.3, .4), (7.3, 4.9, .35), (-6.9, -5.6, .4)):
            m.column(x, y, deck(y)-.03, .14, h, dark, 7)
        # Louvres on the largest cabinet.
        for i in range(5):
            m.box(6.3, -3.55+i*1.0, deck(-3.55+i)+.655, 1.5, .5, .04, dark, bottom=False)


def build(m):
    shell(m)
    south, east, north, west = m.walls(rectangle(0, 0, W, D))

    # San Antonio Street, measured from the south corner.
    door(m, east, 1.62, .06, .92, 2.4)
    shopfront(m, east, 2.5, 6.2, 11, ((1, 2, 2), (6, 1, 2), (7, 3, 3)))
    awning(m, east, .3, 6.4)
    shopfront(m, east, 11.25, 15.25, 11, ((4, 2, 3), (9, 1, 1)))
    awning(m, east, 10.75, 15.8)
    door(m, east, 8.7, .37, 1.65, 2.35, True)
    for i, s in enumerate((3.35, 7.05, 11.45, 15.15)):
        upper(m, east, s, lit=i == 2)
    east.box(8.7, -.7, 4.0, 1.75, 1.06, CONCRETE, .87)
    east.box(8.7, -.7, 4.0, .4, .88, CONCRETE, 1.94)

    # The rear and side openings are restrained estimates.
    for i, s in enumerate((2.6, 7.05, 11.5, 15.95)):
        upper(m, west, s, lit=i == 1)
    door(m, west, 9.3, 1.22, .95, 2.15)
    for s in (5.4, 16.6):
        upper(m, north, s)
    upper(m, south, 17.2)

    rooftop(m)
    m.light(*east.pt(8.7, 2.95, .55), 3.2, "ffd49a")
    if m.detail:
        east.box(8.7, 2.86, 2.1, .5, .12, FRAME, .25)
        east.panel(.62, 1.5, .5, .3, "2b2c30", .06)        # blank plaque
        east.box(2.18, 1.42, .3, .16, .3, FRAME, .1)       # mailbox
        for i in range(4):                                 # sidewalk cycle hoops
            s = 2.9+i*.85
            for o in (1.95, 2.55):
                m.beam(east.pt(s, -.1, o), east.pt(s, .72, o), .035, metal("a9adae"), 5)
            m.beam(east.pt(s, .72, 1.95), east.pt(s, .88, 2.1), .035, metal("a9adae"), 5)
            m.beam(east.pt(s, .88, 2.1), east.pt(s, .88, 2.4), .035, metal("a9adae"), 5)
            m.beam(east.pt(s, .88, 2.4), east.pt(s, .72, 2.55), .035, metal("a9adae"), 5)
