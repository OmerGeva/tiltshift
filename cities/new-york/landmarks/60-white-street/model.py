"""60 White Street, the 1869 cast-iron store and loft in Tribeca East.

Local X runs east along White Street and Y runs back from the street. The
facade stands on the survey line and the lot is 6.82 by 31.42 metres.
"""
from math import cos, pi, sin
from art import brick, glass, leaf, metal, rectangle, warm, window

PLACE = dict(name="60 White Street", at=[-74.0035223, 40.7184997], angle=-31.08,
             group="building", view=[0, -11, 14, 20.05, 43, 48],
             anchor=[0, -12, 28], detail=46, replace=[[0, 0, 3, 8]])

W, FRONT, BACK = 6.82, -15.71, 12.5
END = 15.71
IRON = "e9e1cf"
SHADE = "d3c9b4"
PALE = "f3ecdc"
SASH = metal("716454")
BRICK = brick("a87560")
ROOF = "b3aa9b"
WOOD = "a08468"
SLAT = "7c6149"
PANEL = metal("5d5047")
GREY = metal("aaa99f")
RAIL = metal("35383a")
FLOORS = (5.9, 10.4, 14.6, 18.5, 22.25)
BAYS = [W/2 + (i-1)*1.93 for i in range(3)]


def pane(floor, bay, rear=False):
    """The same rooms are occupied at both levels of detail."""
    if (floor, bay) in (((0, 2), (3, 1)) if rear else ((0, 2), (1, 0), (3, 1))):
        return warm("8b8f8a") if bay else window("8a9290")
    return glass(("43535c", "394a55", "4d5b61")[(floor*2+bay) % 3])


def block(m, x0, x1, y0, y1, z, top, paint, cap=None):
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, top-z, paint, top=cap, bottom=False)


def balcony(m, w, z):
    # One small fire balcony at the middle bay of each upper floor.
    s, half, out = BAYS[1], 1.12, 1.18
    w.box(s, z, 2*half, .9, .09, PALE, .75)
    def rail(a, b, r=.028):
        m.wire(w.pt(*a), w.pt(*b), r, PALE)
    for h in (.5, .95) if m.detail else (.95,):
        rail((s-half, z+h, out), (s+half, z+h, out))
        for side in (-half, half):
            rail((s+side, z+h, .3), (s+side, z+h, out))
    if m.detail:
        for i in range(4):
            x = s-half+i*2*half/3
            rail((x, z, out), (x, z+.95, out))
            if i < 3:
                y = x+2*half/3
                rail((x, z+.09, out), (y, z+.95, out), .02)
                rail((x, z+.95, out), (y, z+.09, out), .02)


def loft_floor(m, w, floor):
    z, top = FLOORS[floor], FLOORS[floor+1]
    sill, head = z+.62, top-.72
    for i, s in enumerate(BAYS):
        w.panel(s, sill, 1.42, head-sill, pane(floor, i), .05)
        # Rounded upper corners are small iron fillets over the sash.
        for side in (-1, 1):
            a, b, c = (w.pt(s+side*.71, head, .09), w.pt(s+side*.35, head, .09),
                       w.pt(s+side*.71, head-.32, .09))
            m.tri(*((a, b, c) if side > 0 else (a, c, b)), IRON)
        if m.detail:
            w.panel(s, sill, .055, head-sill, SASH, .08)
            w.panel(s, (sill+head)/2-.05, 1.42, .1, SASH, .1)
            for side in (-1, 1):
                w.panel(s+side*.68, sill, .07, head-sill, SASH, .075)
            w.box(s, head+.04, 1.62, .16, .13, PALE, .3)
            for side in (-1, 1):
                w.box(s+side*.83, head-.19, .12, .14, .24, PALE, .3)
            w.panel(s, z+.36, 1.2, .16, SHADE, .235)
    # Spandrel, pilasters and stacked end piers stand proud of the panes.
    w.box(W/2, z, W-.9, .22, sill-z, IRON, .11)
    w.box(W/2, head, W-.9, .22, top-head, IRON, .11)
    for s in (BAYS[0]+.965, BAYS[1]+.965):
        w.box(s, sill, .42, .3, head-sill, IRON, .15)
        if m.detail:
            w.box(s, head-.3, .54, .4, .16, PALE, .2)
            w.box(s, sill, .52, .38, .2, PALE, .19)
    for s in (.27, W-.27):
        w.box(s, z, .54, .34, top-z, IRON, .17)
        if m.detail:
            w.panel(s, z+.75, .27, top-z-1.5, SHADE, .35)
            w.box(s, (z+top)/2-.16, .32, .08, .32, PALE, .37)
    w.box(W/2, top-.24, W, .62, .24, PALE, .31) if floor < 3 else None
    balcony(m, w, z+.12)


def storefront(m, w):
    w.panel(W/2, 0, W-.5, 5, SASH, .02)
    w.panel(BAYS[0], 1.15, 1.42, 2.65, warm("9a9486"), .06)
    w.panel(BAYS[1], .72, 1.3, 2.75, glass("3b474c"), .06)
    w.panel(BAYS[2], .55, 1.1, 2.6, glass("35434a"), .06)
    for s in BAYS:
        w.panel(s, 4, 1.42, .78, glass("4b5a60"), .06)
    # Iron vault steps lead to the centre pair of doors.
    w.box(BAYS[1], 0, 1.62, 1.1, .3, "77736c", .55)
    w.box(BAYS[1], .3, 1.62, .7, .3, "85817a", .35)
    if m.detail:
        w.panel(BAYS[1], .72, .1, 2.75, SASH, .1)
        for s in (BAYS[0]-.36, BAYS[0]+.36):
            w.box(s, .42, .58, .06, .42, IRON, .08)
        for s in BAYS:
            w.box(s, 3.78, 1.5, .14, .14, IRON, .1)
    for s in (BAYS[0]+.965, BAYS[1]+.965):
        x, y = w.xy(s, .2)
        m.box(x, y, 0, .5, .4, .55, IRON, bottom=False)
        m.column(x, y, .55, .17, 3.6, IRON, 10 if m.detail else 6, .145, cap=False)
        m.column(x, y, 4.15, .16, .6, PALE, 8 if m.detail else 6, .27, cap=False)
        m.box(x, y, 4.75, .56, .42, .25, PALE)
    for s in (.27, W-.27):
        w.box(s, 0, .54, .38, 5, IRON, .19)
        if m.detail:
            w.panel(s, .8, .27, 3.2, SHADE, .39)
            w.box(s, 4.3, .6, .46, .5, PALE, .23)
    w.box(W/2, 5, W, .36, .66, IRON, .18)
    w.box(W/2, 5.66, W, .74, .24, PALE, .37)
    if m.detail:
        for i in range(21):
            w.box(.3+i*(W-.6)/20, 5.5, .13, .16, .16, PALE, .43)


def pediment(m, w):
    # The arched centre has a sheet-metal back that falls to the roof shelf.
    s, z, r, inner = W/2, 24.3, 1.5, 1.14
    n = 12 if m.detail else 8
    arc = [(cos(pi*i/n), sin(pi*i/n)*.965) for i in range(n+1)]
    def at(i, radius, out):
        c, h = arc[i]
        return w.pt(s+c*radius, z+h*radius, out)
    for i in range(n):
        j = i+1
        m.quad(at(i, inner, 1.15), at(i, r, 1.15), at(j, r, 1.15), at(j, inner, 1.15), PALE)
        m.quad(at(i, r, 1.15), at(i, r, .1), at(j, r, .1), at(j, r, 1.15), IRON)
        m.quad(at(i, inner, .5), at(i, inner, 1.15), at(j, inner, 1.15), at(j, inner, .5), SHADE)
        m.tri(w.pt(s, z, .5), at(i, inner, .5), at(j, inner, .5), IRON)
        a, b = (w.pt(s+arc[k][0]*r, z, -1.15) for k in (i, j))
        m.quad(at(i, r, .1), a, b, at(j, r, .1), GREY)
    # A compact original urn and scroll suggest the iron finial.
    x, y = w.xy(s, .8)
    crown = z+r*.965
    m.box(x, y, crown-.08, .82, .24, .2, PALE)
    m.column(x, y, crown+.1, .22, .42, PALE, 6, .09, cap=False)
    m.column(x, y, crown+.5, .1, .26, PALE, 6, .2, cap=False)
    m.column(x, y, crown+.76, .2, 26.92-crown-.76, PALE, 6, 0)
    for side in (-1, 1):
        m.ellipsoid(x+side*.35, y, crown+.18, .15, .11, .16, PALE, 6, 4)
        m.ellipsoid(x+side*.25, y, crown+.62, .14, .1, .13, PALE, 6, 4)


def cornice(m, w):
    w.box(W/2, 22.25, W, .36, 1.6, IRON, .18)
    w.box(W/2, 22.25, W, .5, .14, PALE, .25)
    for s in (1.135, W-1.135):
        w.box(s, 23.85, 2.27, 1.12, .45, PALE, .56)
    # Pediment tympanum and its two supporting brackets.
    w.box(W/2, 22.4, 2.28, .5, 1.9, IRON, .25)
    for s in (W/2-1.28, W/2+1.28):
        w.box(s, 22.1, .33, .55, 1.4, PALE, .4)
        w.box(s, 23.5, .58, 1.16, .8, PALE, .6)
    for s in (.25, W-.25):
        w.box(s, 22, .42, .62, 1.85, PALE, .42)
        w.box(s, 23.85, .5, 1.24, .62, PALE, .62)
    if m.detail:
        for s in (1.05, W-1.05):
            w.panel(s, 22.65, 1.05, .72, SHADE, .37)
            w.box(s, 22.83, .36, .08, .36, PALE, .39)
        for s in (.72, 1.08, 1.44):
            for side in (s, W-s):
                w.box(side, 23.54, .2, .5, .31, PALE, .6)
        for i in range(17):
            w.box(.62+i*(W-1.24)/16, 22.08, .17, .1, .17, PALE, .44)
    pediment(m, w)


def rear(m):
    w = m.wall((W/2, BACK), (-W/2, BACK))
    for floor in range(4):
        z = FLOORS[floor]
        for i, s in enumerate(BAYS):
            w.panel(s, z+.75, 1.12, 2.35, pane(floor, i, True), .05)
            if m.detail:
                w.panel(s, z+1.87, 1.12, .09, SASH, .08)
                w.box(s, z+.6, 1.35, .16, .15, SHADE, .08)
                w.box(s, z+3.1, 1.35, .1, .22, SHADE, .05)
    # Low rear extension, with a parapet around its skylit roof.
    x = W/2
    block(m, -x, x, BACK, END, 0, 4.1, BRICK, ROOF)
    block(m, -x, x, END-.3, END, 4.1, 4.75, BRICK, SHADE)
    for a, b in ((-x, -x+.28), (x-.28, x)):
        block(m, a, b, BACK, END-.3, 4.1, 5.1, BRICK, SHADE)
    block(m, -2.35, 2.35, BACK+.55, END-.85, 4.1, 4.42, GREY, glass("6e8790"))


def rooftop(m):
    x = W/2
    y0, y1 = -9.6, 9
    # A solid cornice shelf hides the front terrace from White Street.
    block(m, -x, x, FRONT+.35, -13.85, 23.1, 24.3, GREY, "d8d2c4")
    for a, b in ((-13.85, y0), (y1, BACK-.25)):
        block(m, -x, -x+.32, a, b, 23.1, 24.9, BRICK, SHADE)
        block(m, x-.2, x, a, b, 23.1, 24.05, PANEL)
    block(m, -x, x, BACK-.25, BACK, 23.1, 24.2, BRICK, SHADE)
    block(m, -x, x, y0, y1, 23.1, 26.3, WOOD, ROOF)
    # The one-storey addition carries a low coping and dark roof rail.
    for a, b, c, d in ((-x, x, y0, y0+.25), (-x, x, y1-.25, y1),
                       (-x, -x+.25, y0+.25, y1-.25)):
        block(m, a, b, c, d, 26.3, 26.52, PANEL)
    for a, b, width in (((-x, y0), (x, y0), W), ((x, y1), (-x, y1), W)):
        w = m.wall(a, b)
        for i, s in enumerate((1.75, 3.05, 4.35)):
            w.panel(s, 23.18, 1.2, 2.25,
                    warm("9b9182") if a[1] < 0 and i == 2 else glass("4a5c63"), .05)
        if m.detail:
            for i in range(8):
                w.panel(width/2, 25.5+i*.1, width, .035, SLAT, .03)
            for s in (1.1, 2.4, 3.7, 5):
                w.panel(s, 23.15, .11, 2.32, SLAT, .09)
    for a, b in (((-x+.2, y0+.5), (x-.1, y0+.5)), ((-x+.2, y0+.5), (-x+.2, -1))):
        m.wire((*a, 27.35), (*b, 27.35), .03, RAIL)
        for i in range(5 if m.detail else 0):
            p = tuple(u+(v-u)*i/4 for u, v in zip(a, b))
            m.wire((*p, 26.4), (*p, 27.35), .025, RAIL)
    # Lidar shows these enclosures continuing east beyond the lot line.
    block(m, 2.55, x, -8.45, -3.6, 26.3, 28.3, PANEL, "c5c1b4")
    block(m, 2.45, x, -3.6, 4.9, 26.3, 28.85, PANEL, "85837d")
    block(m, -2.35, .95, 1.2, 5.7, 26.3, 28.4, GREY, "c9c8ba")
    block(m, .1, .75, -8, 1.2, 26.3, 26.75, GREY)
    block(m, -2.9, .1, -5.2, -3.8, 26.3, 27.1, GREY)
    if m.detail:
        w = m.wall((-2.35, 1.2), (.95, 1.2))
        for i in range(5):
            w.panel(1.65, 26.65+i*.32, 2.9, .13, RAIL, .03)
        for y in (2.35, 4.45):
            m.column(-.7, y, 28.4, .62, .1, RAIL, 12)
        # Terrace planting follows the inside of the street parapet.
        m.box(-.2, -13.6, 23.1, 5.6, .45, .62, WOOD, bottom=False)
        for i in range(7):
            m.ellipsoid(-2.65+i*.82, -13.6, 23.68, .36, .23, .45+.06*(i % 3),
                        leaf("7b8b58"), 6, 4)
        m.box(-1.2, -11.7, 23.1, 1.8, .85, .42, WOOD, bottom=False)


def build(m):
    core = rectangle(0, (FRONT+.35+BACK)/2, W, BACK-FRONT-.35)
    m.prism(core, 0, 23.1, BRICK, cap="a9aaa4")
    w = m.wall((-W/2, FRONT+.35), (W/2, FRONT+.35))
    # Iron returns close the sides of the relief against its brick shell.
    w.panel(W/2, 0, W, 24.3, IRON, .01)
    storefront(m, w)
    for floor in range(4):
        loft_floor(m, w, floor)
    cornice(m, w)
    rear(m)
    rooftop(m)
