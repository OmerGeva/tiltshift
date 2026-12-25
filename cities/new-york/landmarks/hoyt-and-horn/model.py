"""A pale brick slab rising between two charcoal warehouse-like wings."""
from art import brick, glass, metal, pavers, rectangle, turf, warm, window
from details import planter, shrub

PLACE = dict(name="Hoyt & Horn", at=[-73.98564, 40.68920], angle=-27.7,
             group="tower", order=188, detail=84, view=[-4, 0, 36, 17.75, 54, 66],
             anchor=[-8, 0, 78], replace=[[0, 0, 9, 9]])

# City footprint, turned to the street grid.
SW, SE, NE, NW = (-21.33, -25.26), (23.66, -24.76), (20.47, 27.08), (-20.91, 27.13)
NOTCH = [(23.55, 8.34), (20.53, 8.46)]
SITE = [SW, SE, *NOTCH, NE, NW]

# Floor 1, floor 2, then 23 equal storeys to the recorded 250 ft roof.
COURT, DECK, ROOF = 4.9, 8.9, 76.2
RISE = (ROOF-DECK)/23
NORTH, SOUTH = DECK+12*RISE, DECK+6*RISE
X0, X1, Y0, Y1 = -17.5, 1.1, -21.8, 23.6   # pale slab
YN, YS = 8.46, -13.8                      # inner faces of the two wings
XW = -21.06                               # Hoyt Street line at YN

PALE, DARK = brick("ded5c4"), brick("7a7c81")
COPING, FRAME = "3b4048", metal("30363c")
STONE, TERRACE = "c3bfb7", pavers("d3ccbf")
PANES = [glass("4c6a73"), glass("567780"), glass("435d67")]


def pane(i, floor, face):
    """Scattered occupied rooms, identical at both levels of detail."""
    k = (i*73+floor*151+face*379+i*floor*29+(i*i)*17) % 101
    if k < 9:
        return warm("6d7470")
    if k < 18:
        return window("657780")
    return PANES[k % 3]


def windows(w, n, z, floors, face, first=0, wide=2.05, ends=False, only=None, sill=STONE):
    """Broad casements. Corner bays run right to the edge of the pale slab."""
    step = w.length/n
    for i in only if only is not None else range(n):
        s, width = step*(i+.5), wide
        if ends and i in (0, n-1):
            width = step-(step-wide)/2-.06
            s = width/2+.06 if i == 0 else w.length-width/2-.06
        for j in range(floors):
            b, f = z+j*RISE+.62, first+j
            tint = pane(i, f, face)
            if not w.model.detail:
                w.panel(s, b, width, 1.94, tint, .07)
                continue
            w.panel(s, b, width, 1.94, FRAME, .05)
            w.panel(s, b+.1, width-.2, 1.74, tint, .08)
            w.panel(s-width*.17, b, .09, 1.94, FRAME, .11)
            w.panel(s, b+1.3, width, .085, FRAME, .125)
            if sill:
                w.panel(s, b-.15, width+.16, .13, sill, .09)


def railing(m, path, z, loop=False):
    if not m.detail:
        return
    m.rail([(*p, z+1.02) for p in path], .045, FRAME, 3, loop)
    for a, b in zip(path, path[1:]+(path[:1] if loop else [])):
        w = m.wall(a, b)
        n = max(1, round(w.length/2.4))
        for i in range(n):
            w.panel(w.length*i/n+.04, z, .06, 1.02, FRAME, 0)


def hedge(m, x, y, z, w, d, h=.85):
    m.box(x, y, z, w, d, .5, "646a6c", bottom=False)
    m.box(x, y, z+.5, w-.16, d-.16, h-.3, turf("66894f"), bottom=False)


def podium(m):
    m.prism(SITE, -3, COURT, DARK, cap=False)
    m.cap([(X1, YS), (23.61, YS), *NOTCH, (X1, YN)], COURT, pavers("b8a497"))
    upper = [SW, SE, (23.61, YS), (X1, YS), (X1, YN), NOTCH[1], NE, NW]
    m.prism(upper, COURT, DECK, DARK, TERRACE)

    dark, louver = glass("34444b"), metal("3b4147")
    hoyt = m.wall(NW, SW)
    livingston = m.wall(NE, NW)
    schermerhorn = m.wall(SW, SE)

    def bay(w, s, width, low, high, ground=.35):
        w.panel(s, ground, width, 3.75, low, .07)
        w.panel(s, 5.15, width, 2.95, high, .07)
        if m.detail:
            for z, h in ((ground, 3.75), (5.15, 2.95)):
                w.panel(s, z+h*.7, width, .12, FRAME, .12)
                w.panel(s, z, .1, h, FRAME, .11)
            w.panel(s, 4.94, width+.2, .13, STONE, .1)

    # Hoyt Street, with the tall lobby in the middle of the retail bays.
    n = 15
    step = hoyt.length/n
    for i in range(n):
        s, lobby = step*(i+.5), 7 <= i <= 9
        if i == n-1:
            bay(hoyt, s+.1, step-.45, dark, dark)
        else:
            bay(hoyt, s, 2.35, warm("747067") if lobby or i in (2, 3, 12) else dark,
                warm("747067") if lobby else dark)
    door = step*8.5
    hoyt.box(door, 3.55, 4.6, 1.7, .34, metal("292f34"), .85)
    m.light(*hoyt.xy(door, 1.7), 3.3, 5, "ffc98a")

    # Shops keep the twelve structural bays of the Livingston Street wall.
    step = livingston.length/12
    for i in range(12):
        bay(livingston, step*(i+.5), 2.55,
            warm("707775") if i in (1, 2, 5, 8, 9) else dark,
            window("667780") if i in (4, 9) else dark)

    # Schermerhorn: slab bays, station entrance, then three broad service bays.
    for i, s in enumerate((2, 6.1, 9.4, 12.8, 16.2, 19.5)):
        if i in (3, 4):
            continue
        bay(schermerhorn, s, 3.3 if i == 0 else 2.35, dark, dark)
    for s in (12.8, 16.2):
        schermerhorn.panel(s, 5.15, 2.55, 2.95, dark, .07)
        if m.detail:
            schermerhorn.panel(s, 7.2, 2.55, .12, FRAME, .12)
            schermerhorn.panel(s, 5.15, .1, 2.95, FRAME, .11)
    schermerhorn.panel(14.5, .1, 5.6, 3.2, "2b3034", .05)
    for k in (-1, 0, 1):
        schermerhorn.panel(14.5+k*1.8, .1, 1.45, 2.5, warm("625d53"), .08)
    schermerhorn.box(14.5, 3.3, 6, .45, .75, metal("252b30"), .2)
    m.light(*schermerhorn.xy(14.5, 1.3), 3, 4.5, "ffd29a")
    for i in range(3):
        s = 26.3+i*7.15
        schermerhorn.panel(s, 5.15, 6, 3.05, louver, .07)
        schermerhorn.panel(s, .1 if i == 2 else .35, 6, 4, "22282d" if i == 2 else dark, .07)
        if m.detail:
            for j in range(1, 8):
                schermerhorn.panel(s, 5.15+j*.38, 6, .07, "555d63", .11)
            if i < 2:
                for k in (-1, 1):
                    schermerhorn.panel(s+k, .35, .1, 4, FRAME, .11)


def wings(m):
    # Fourteen floors on Livingston Street, wrapping the Hoyt Street corner.
    north = [(XW, YN), (20.53, YN), NE, NW]
    m.prism(north, DECK, NORTH, DARK, TERRACE)
    back, party, front, side = m.walls(north)
    windows(front, 12, DECK, 12, 1)
    windows(side, 5, DECK, 12, 2)
    windows(m.wall((XW, YN), (X0, YN)), 1, DECK, 12, 3, wide=1.75)
    windows(m.wall((X1, YN), (20.53, YN)), 5, DECK, 12, 4, wide=2.35)
    # The party wall stays blank except for one stack beside the street.
    windows(party, 6, DECK, 12, 5, only=[5], wide=1.8)
    if m.detail:
        for s in (5.1, 10.2):
            party.panel(s, DECK, .07, NORTH-DECK, "8a8d94", .04)

    # Eight floors on Schermerhorn Street.
    south = [(X1, -25.01), SE, (23.61, YS), (X1, YS)]
    m.prism(south, DECK, SOUTH, DARK, pavers("c9c0b1"))
    windows(m.walls(south)[0], 6, DECK, 6, 6)
    windows(m.wall((X1, Y0), (X1, -25.01)), 1, DECK, 6, 7, wide=1.75)
    windows(m.walls(south)[2], 6, DECK, 6, 8, wide=2.35)

    for ring, z in ((north, NORTH), (south, SOUTH)):
        for w in m.walls(ring):
            w.box(w.length/2, z, w.length, .3, .38, COPING, -.16)


def slab(m):
    low = [(X0, Y0), (X1, Y0), (X1, YN), (X0, YN)]
    s, e, _, w = m.walls(low)
    for wall in (s, e, w):
        wall.panel(wall.length/2, DECK, wall.length, NORTH-DECK, PALE, 0)
    high = [(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)]
    m.prism(high, NORTH, ROOF, PALE, pavers("d8d1c4"))
    south, east, north, west = m.walls(high)
    windows(south, 6, DECK, 23, 9, ends=True, sill=None)
    windows(north, 6, NORTH, 11, 10, 12, ends=True, sill=None)
    # Fifteen bays on each long side. The wings cover some of the lower bays.
    windows(east, 15, NORTH, 11, 11, 12, ends=True, sill=None)
    windows(west, 15, NORTH, 11, 12, 12, ends=True, sill=None)
    windows(west, 15, DECK, 12, 12, ends=True, only=range(5, 15), sill=None)
    windows(east, 15, DECK, 12, 11, only=range(3, 10), sill=None)
    windows(east, 15, SOUTH, 6, 11, 6, ends=True, only=range(3), sill=None)
    m.edge(high, ROOF+.08, .13, COPING, 4)


def screen(m, x0, x1, y0, y1, h, tint, well):
    """Roof plant sits below the rim of an open enclosure."""
    ring = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0, y1-y0)
    t = .35
    inner = rectangle((x0+x1)/2, (y0+y1)/2, x1-x0-2*t, y1-y0-2*t)
    m.prism(ring, ROOF, ROOF+h, tint, cap=False)
    m.cap(ring, ROOF+h, "e6e1d8", [inner[::-1]])
    m.sides(inner[::-1], ROOF+h-well, inner[::-1], ROOF+h, "bcb8b0")
    m.cap(inner, ROOF+h-well, "8b9091")


def roofs(m):
    # Main deck: open to the west and south of the two plant enclosures.
    tall, short = 10.2, 5.6
    screen(m, -10.6, -.4, 5, 22.1, tall, "dedad2", 3.2)
    screen(m, -9.6, -.4, -6.1, 5, short, PALE, 2.4)
    # Equipment centres and plan sizes follow the city's cooling-tower survey.
    z = ROOF+tall-3.2
    m.box(-3.78, 18.63, z, 5.47, 4.35, 2.4, metal("a9b1b2"), bottom=False)
    m.box(-7.65, 7.45, z, 1.24, 2.37, 1.5, metal("b7bdbc"), bottom=False)
    low = ROOF+short-2.4
    m.box(-4.52, .69, low, 3.76, 2.63, 1.9, "e4e4df", bottom=False)
    m.box(-3.38, -3.67, low, 2.6, 2.25, 1.3, metal("aeb5b5"), bottom=False)
    if m.detail:
        for x in (-5.15, -2.41):
            m.column(x, 18.63, z+2.4, 1.15, .3, "4d575b", 12)
            m.column(x, 18.63, z+2.7, .36, .1, "c2c8c7", 8)
        for x in (-5.4, -3.6):
            for y in (.1, 1.3):
                m.column(x, y, low+1.9, .43, .12, "586266", 8)
        # A stair core and ducts divide the tall well.
        m.box(-5.3, 12.4, z, 9, .3, 3, "cbc7bf", bottom=False)
        m.box(-7.8, 14.2, z, 3.4, 2.1, 2.9, "d3cfc7", bottom=False)
        m.box(-4.2, 10, z, 4.6, 1.2, 1.1, metal("9ca5a7"), bottom=False)
        w = m.wall((-.4, -6.1), (-.4, 5))
        w.panel(8.9, ROOF+.9, 2.6, 1.6, "5b6265", .05)
    m.box(-11.5, -4.3, ROOF, 1.2, 5, 1.5, metal("a5adae"), bottom=False)
    for x, y, w, d in ((-15, -6.8, 4.1, .8), (-9.9, -14.5, .8, 5), (-7.3, -20, 4.2, .8),
                       (-2.9, -17.8, .8, 5), (-1.3, -10.3, .8, 4.6), (-7.9, -8.3, .8, 2.6),
                       (-5, -8.3, .8, 2.6)):
        hedge(m, x, y, ROOF, w, d)
    if m.detail:
        for x, y in ((-6.8, -12.4), (-4.4, -13.4)):
            m.box(x, y, ROOF, 2, 1.1, .75, metal("9da5a7"), bottom=False)
    railing(m, [(X0+.2, Y0+.2), (X1-.2, Y0+.2), (X1-.2, Y1-.2), (X0+.2, Y1-.2)], ROOF, True)

    # Fifteenth-floor terrace, split by a timber-coloured planter screen.
    z = NORTH
    railing(m, [(X1, YN+.35), (20.15, YN+.35), (20.1, 26.75), (-20.55, 26.78), (XW+.35, YN+.35)],
            z+.3)
    m.box(5.8, 17.6, z, .35, 16.6, 1.6, "8b6957", bottom=False)
    for x, y, w, d in ((3.6, 9.5, 3.4, .9), (18.7, 13, 1, 4), (18.7, 20.6, 1, 2.2),
                       (13.3, 25.5, 4.2, 1), (16.5, 9.6, 2.8, .9)):
        hedge(m, x, y, z, w, d, 1)
    for x, y in ((18.7, 14), (14, 25.5), (17, 9.6)):
        m.tree(x, y, z+.5, 3.3, "birch")

    # Ninth-floor roof: garden near the slab and a quiet expanse to the east.
    z = SOUTH
    railing(m, [(X1, -24.65), (23.3, -24.4), (23.26, YS-.35), (X1, YS-.35)], z+.3)
    m.box(8.8, -19.4, z, .3, 10, 1.5, "8b6957", bottom=False)
    m.box(6.4, -16.2, z, 2.4, 2.4, 2.2, "a9745a", bottom=False)
    hedge(m, 4.9, -23.9, z, 6.6, .9)
    hedge(m, 15.5, -24, z, 11, .8)

    # Narrow private terraces on top of the street base.
    z = DECK
    for w in (m.wall((XW, YN), SW), m.wall(SW, (X1, -25.01))):
        w.box(w.length/2, z, w.length, .28, .32, COPING, -.15)
    railing(m, [(XW+.3, YN), (-20.98, -24.92), (X1, -24.68)], z+.3)
    if m.detail:
        for i in range(5):
            m.box(-19.25, 2.5-i*6.05, z, 2.7, .16, 1.45, "9a7057", bottom=False)
        for i in range(3):
            m.box(-14.4+i*6.2, -23.3, z, .16, 2.4, 1.45, "9a7057", bottom=False)

    # Second-floor courtyard, enclosed on three sides.
    z = COURT
    for x, y, w, d in ((8, 4, 8, 1.8), (17.6, 3.4, 5, 1.8), (6, -4, 1.8, 7), (13.5, -2.5, 6, 2),
                       (20.3, -5.5, 1.8, 7), (11.5, -9.6, 7, 1.6)):
        hedge(m, x, y, z, w, d, 1)
    for x, y in ((6, 4), (10, 4), (17.5, 3.4), (6, -5), (14, -2.5), (20.3, -6)):
        m.tree(x, y, z+.5, 4.6, "birch")
    for x, y in ((9.6, .7), (16.6, -6.6)):
        m.light(x, y, z+1.1, 4, "ffc684")
        if m.detail:
            m.box(x, y, z, 2.6, .8, .45, "b99c80", bottom=False)
    e = m.wall((X1, YS), (X1, YN))
    for i in range(7):
        e.panel(1.7+i*3.1, z+.1, 2.2, 2.7, warm("77705f") if i in (2, 3, 5) else PANES[1], .07)
    b = m.wall((X1, YN), NOTCH[1])
    for i in range(5):
        b.panel(b.length*(i+.5)/5, z+.1, 2.3, 2.7, warm("77705f") if i == 1 else PANES[0], .07)


def build(m):
    podium(m)
    wings(m)
    slab(m)
    roofs(m)
