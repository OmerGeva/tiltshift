"""First Precinct station house and stable, Ericsson Place and Varick Street."""
from art import ashlar, brick, glass, lit, metal, warm, window

PLACE = dict(name="First Precinct Station House", at=[-74.0071006, 40.7202528],
             angle=-7.47, group="building", view=[1, 0, 7, 19.35, 54, 222],
             anchor=[0, 9, 18], replace=[[0, 0, 9, 9]])

STONE = ashlar("c9c1ac")
TRIM = "d9d1bc"
SHADE = "b3ab98"
BLOCK = "d0c8b3"
YELLOW = brick("c2ab83")
COPPER = metal("2f6a58")
COPPER_DARK = metal("23503f")
FRAME = metal("373533")
BLUE = "2f73ad"
BLUE_DARK = "225684"
ROOF = "8f8e85"
PALE = "b7b1a3"
DUCT = metal("b4babb")
PANES = ("3f4d58", "4a5963", "36434f")

# Footprint in metres along the two streets. The open court pierces the plan.
W, E, S, N = -16.51, 16.79, -15.61, 15.15
CW, CE, CS, CN = -4.44, 6.7, -7.85, 4.97
STEP = -8.6                 # South end of the three-storey wing
EAVE, RIDGE = 15.75, 16.6
LOW = 10.7                  # Roof of the two-storey stable and west wing


def pane(seed):
    n = (seed*seed*7 + seed*31) % 29
    return warm("c79d63") if n < 5 else window("98a5a4") if n == 11 else glass(PANES[n % 3])


def sash(m, wall, s, z, w, h, seed, street=True, unit=False):
    if m.detail:
        if street:
            wall.panel(s, z-.05, w+.5, h+.3, TRIM, .03)
        wall.panel(s, z, w+.1, h+.05, FRAME, .055)
        wall.box(s, z-.2, w+.4, .3, .17, TRIM, .1)
    wall.panel(s, z+.07, w-.12, h-.12, pane(seed), .085)
    if m.detail:
        wall.panel(s, z+h*.5, w-.1, .09, FRAME, .11)
        if unit:
            wall.box(s, z+.05, .75, .5, .46, metal("8d8e89"), .27)


def plaque(m, wall, s):
    wall.panel(s, 9.72, 1.5, .53, SHADE, .045)
    if m.detail:
        path = [wall.pt(s+x, 10.12-y, .1) for x, y in
                ((-.58, 0), (-.3, .2), (0, .27), (.3, .2), (.58, 0))]
        m.rail(path, .06, TRIM, 4)


def arch_bay(m, wall, s, width, seed):
    """Two-storey blind arch shared by the entrances and carriage doors."""
    n = 12 if m.detail else 8
    wall.arch(s, 1.35, width+.5, 8.15, TRIM, .04, n)
    wall.arch(s, 1.35, width, 7.9, SHADE, .07, n)
    if m.detail:
        wall.arch(s, 6.05, 1.55, 2.7, FRAME, .1, 8)
        wall.box(s, 5.87, 1.9, .3, .17, TRIM, .14)
    wall.arch(s, 6.13, 1.32, 2.5, pane(seed), .13, 8 if m.detail else 6)
    if m.detail:
        wall.panel(s, 7.2, 1.36, .09, FRAME, .16)


def entrance(m, wall, s, seed):
    arch_bay(m, wall, s, 3.3, seed)
    wall.box(s, 0, 2.75, .42, 4.35, TRIM, .2)
    wall.box(s, 4.35, 3.25, .8, .34, TRIM, .36)
    wall.panel(s, .35, 1.75, 3.45, BLUE_DARK, .44)
    if m.detail:
        for side in (-1, 1):
            wall.panel(s+side*.42, .42, .76, 2.55, BLUE, .47)
            for z in (.65, 1.55):
                wall.panel(s+side*.42, z, .5, .68, BLUE_DARK, .5)
        wall.panel(s, 3.05, 1.5, .6, warm("d2b47e"), .47)
        wall.box(s, 0, 3.1, .5, .17, SHADE, .62)
        wall.box(s, .17, 2.5, .3, .17, SHADE, .53)
    # The green lamps mark a station house after dark.
    for side in (-1, 1):
        x = s+side*2.12
        wall.box(x, 3.05, .38, .38, .72, lit("2f9d6b"), .48)
        if m.detail:
            wall.box(x, 3.77, .5, .5, .13, FRAME, .48)
            wall.box(x, 2.92, .44, .44, .13, FRAME, .48)
            m.beam(wall.pt(x, 2.6, .02), wall.pt(x, 2.95, .48), .045, FRAME, 4)


def carriage(m, wall, s, width, seed):
    arch_bay(m, wall, s, width+.7, seed)
    wall.panel(s, .05, width+.24, 4.45, BLUE_DARK, .1)
    wall.panel(s, .1, width-.2, 3.05, BLUE, .14)
    wall.panel(s, 3.4, width-.2, .85, glass("4c6475"), .14)
    if m.detail:
        for i in range(1, 6):
            wall.panel(s, .1+i*.5, width-.2, .05, BLUE_DARK, .16)
        for i in (-1, 0, 1):
            wall.panel(s+i*width*.23, 3.4, .08, .85, BLUE, .17)


def quoins(m, wall, s, top):
    if m.detail:
        z = 1.55
        while z+.5 < top:
            if not 10.1 < z+.25 < 10.95:
                wall.box(s, z, 1.5, .18, .5, BLOCK, .02, top=False)
            z += .59
    else:
        wall.panel(s, 1.4, 1.5, top-1.4, BLOCK, .05)


def courses(m, wall, long):
    """Water table, stringcourse and green modillioned cornice."""
    mid = long/2
    wall.box(mid, 0, long, .3, 1.35, SHADE, .02, top=TRIM)
    wall.box(mid, 10.36, long, .36, .3, TRIM, .06)
    if m.detail:
        wall.box(mid, 10.66, long, .22, .16, SHADE, .05)
        wall.box(mid, 5.2, long, .12, .14, TRIM, .02)
    wall.box(mid, 14.4, long, .3, .7, COPPER_DARK, .1)
    if m.detail:
        n = round(long/.72)
        for i in range(n):
            wall.box((i+.5)*long/n, 14.78, .3, .66, .3, COPPER, .4, top=False)


def streets(m):
    # Ericsson Place is symmetrical. Closely spaced pairs flank the shield.
    north = m.wall((E, N), (W, N))
    mid = north.length/2
    courses(m, north, north.length)
    for sign in (-1, 1):
        for i, d in enumerate((1.45, 4.0, 13.0)):
            s = mid+sign*d
            for f, (z, h) in enumerate(((1.75, 2.75), (6.1, 2.75), (11.45, 2.35))):
                sash(m, north, s, z, 1.3, h, 17+i*5+f*11+sign*3,
                     unit=f and (i+f+sign) % 3 == 0)
            if m.detail:
                north.panel(s, 4.95, 1.25, .85, SHADE, .06)
        entrance(m, north, mid+sign*8.45, 40+sign)
        sash(m, north, mid+sign*8.45, 11.45, 1.3, 2.35, 54+sign*7)
        plaque(m, north, mid+sign*8.45)
        plaque(m, north, mid+sign*13)
        quoins(m, north, mid+sign*(mid-.78), 14.5)
    # Blank name frieze and a plain shield. The incised lettering is omitted.
    north.panel(mid, 9.72, 10.6, .5, TRIM, .045)
    north.box(mid, 9.45, .75, .3, 1.25, SHADE, .22)
    if m.detail:
        north.box(mid, 9.62, .5, .14, .9, TRIM, .4)
        north.box(mid, 9.2, .4, .25, .25, SHADE, .2)

    east = m.wall((E, STEP), (E, N))
    courses(m, east, east.length)
    for i, s in enumerate((6.55, 9.65, 12.85, 16.35, 19.85)):
        for f, (z, h) in enumerate(((1.75, 2.75), (6.1, 2.75), (11.45, 2.35))):
            sash(m, east, s, z, 1.5, h, 71+i*7+f*13, unit=f == 1 or (f == 0 and i == 1))
        if m.detail:
            east.panel(s, 4.95, 1.4, .85, SHADE, .06)
        plaque(m, east, s)
    carriage(m, east, 3.15, 2.75, 90)
    sash(m, east, 3.15, 11.45, 1.35, 2.35, 97)
    plaque(m, east, 3.15)
    quoins(m, east, .78, 14.5)
    quoins(m, east, east.length-.78, 14.5)

    stable = m.wall((E, S), (E, STEP))
    stable.box(3.5, 0, 7.01, .3, 1.35, SHADE, .02, top=TRIM)
    carriage(m, stable, 3.45, 2.35, 103)
    stable.box(3.5, 10.36, 7.01, .4, .3, TRIM, .08)
    quoins(m, stable, .65, 10.3)


def flag(m):
    x, y = .14, N
    a, b = (x, y+.1, 11.2), (x, y+3.7, 13.9)
    m.beam(a, b, .055, metal("d8d5cb"), 5)

    def cloth(u, v, top, bottom, tint):
        # A resting banner below the sloping staff, visible from both sides.
        p = [(x, y+.1+3.6*t, 11.2+2.7*t-d) for t, d in
             ((u, top), (v, top), (v, bottom), (u, bottom))]
        m.quad(*p, tint)
        m.quad(*p[::-1], tint)

    for i in range(7):
        cloth(.54, .74 if i < 4 else .97, i*.21, (i+1)*.21, "b73d43" if i % 2 == 0 else "f1ecdf")
    for i in range(4):
        cloth(.74, .97, i*.21, (i+1)*.21, "31466f")


def court(m):
    """The later garage roof fills the lower part of the open court."""
    m.cap([(CW, CS), (CE, CS), (CE, CN), (CW, CN)], 4.7, "85837b")
    m.box(1.2, -3.1, 4.7, 2.5, 2, .7, metal("9ea3a2"), top=glass("76909a"), bottom=False)
    m.box(-1.2, 2.2, 4.7, 1.5, 1.1, .9, metal("a4a7a2"), bottom=False)
    sides = (m.wall((CE, CN), (CW, CN)), m.wall((CE, CS), (CE, CN)),
             m.wall((CW, CN), (CW, CS)))
    for side, wall in enumerate(sides):
        for i in range(3):
            s = wall.length*(i+.5)/3
            if side == 1 and i == 2:
                continue
            for z in ((6.2, 11.45) if side < 2 else (6.2,)):
                sash(m, wall, s, z, 1.25, 2.1, 121+side*19+i*5+int(z)*3, street=False)


def roofs(m):
    # Low planes rise from the street cornice and court to a bent ridge.
    x, y = E+.85, N+.85
    a, b = (W, y, EAVE), (x, y, EAVE)
    c, d = (x, STEP-.15, EAVE), (CE-.1, STEP-.15, EAVE)
    f, g = (CE-.1, CN-.1, EAVE), (W, CN-.1, EAVE)
    ry, rx = (y+CN-.1)/2, (x+CE-.1)/2
    p, j, q = (W+4, ry, RIDGE), (rx, ry, RIDGE), (rx, STEP+4, RIDGE)
    m.quad(b, a, p, j, ROOF)
    m.quad(g, f, j, p, "99978d")
    m.quad(c, b, j, q, "96948b")
    m.quad(f, d, q, j, ROOF)
    m.tri(a, g, p, ROOF)
    m.tri(d, c, q, "99978d")

    # Copper edge below the eaves. The two street strips meet at the corner.
    m.box((W+x)/2, N+.425, 15.08, x-W, .85, EAVE-15.08, COPPER, top=False)
    m.box(E+.425, (STEP-.15+N)/2, 15.08, .85, N-STEP+.15, EAVE-15.08, COPPER, top=False)
    m.box((W+CE)/2, CN-.05, 15.55, CE-W, .12, .2, TRIM, top=False)
    m.box(CE-.05, (STEP+CN)/2, 15.55, .12, CN-STEP, .2, TRIM, top=False)
    m.box((CE+E)/2, STEP-.08, 15.55, E-CE, .15, .2, COPPER, top=False)
    if m.detail:
        m.beam(f, j, .075, TRIM, 4)

    # Roof features visible in the public overhead views. Heights are estimates.
    m.box(5.95, 3.45, 4.7, 1.35, 1.35, 13.1, brick("a0705a"), top="4b4541", bottom=False)
    m.box(5.95, 3.45, 17.8, 1.55, 1.55, .2, TRIM, top="4b4541")
    m.box(-9.8, 8.3, 16, 1.15, 1.1, .8, metal("777a77"), bottom=False)
    m.column(-.6, 8.2, 16, .24, .85, metal("686a67"), 7)
    m.column(14.1, 7.7, 16, .2, .7, metal("686a67"), 7)
    m.column(12.9, -3.8, 16, .24, .85, metal("686a67"), 7)

    # Parapets and equipment on the lower stable and west wing.
    def coping(x, y, w, d, h=.42):
        m.box(x, y, LOW, w, d, h, STONE, top=TRIM, bottom=False)
    coping(E-.18, (S+STEP)/2, .36, STEP-S, .75)
    coping((W+E)/2-.18, S+.15, E-W-.36, .3)
    coping((CW+CE)/2, CS-.12, CE-CW, .24)
    coping(CW-.12, (CS+CN)/2, .24, CN-CS)
    for x, y, w, d in ((-5.1, -10.3, .65, 1.5), (-3.55, -9.85, 2.45, .65),
                       (-2.65, -11.35, .65, 2.35), (.35, -12.2, 5.35, .65),
                       (2.7, -11.05, .65, 1.65)):
        m.box(x, y, LOW+.3, w, d, .65, DUCT)
    for x in (-.9, 4.1):
        m.box(x, CS+.3, 4.7, .42, .42, 7.3, DUCT, bottom=False)
        m.box(x, CS-.3, 11.58, .42, .8, .42, DUCT)
    m.box(11.2, -12.1, LOW, 1.8, 1.7, .65, metal("88857d"), top=glass("70878f"), bottom=False)
    m.box(-9.6, 2.9, LOW, .9, .9, .7, metal("858781"), bottom=False)


def build(m):
    tall = [(CE, STEP), (E, STEP), (E, N), (W, N), (W, CN), (CE, CN)]
    lower = [(W, S), (E, S), (E, STEP), (CE, STEP), (CE, CS), (CW, CS), (CW, CN), (W, CN)]
    for i, wall in enumerate(m.walls(tall)):
        paint = STONE if i in (1, 2) else YELLOW
        wall.panel(wall.length/2, -.25, wall.length, EAVE+.25, paint, 0)
    for i, wall in enumerate(m.walls(lower)):
        if i not in (2, 3, 7):
            wall.panel(wall.length/2, -.25, wall.length, LOW+.25,
                       STONE if i == 1 else YELLOW, 0)
    m.cap(lower, LOW, PALE)
    streets(m)
    court(m)
    roofs(m)
    flag(m)
